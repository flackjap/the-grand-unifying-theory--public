"""OS-enforced worker isolation on macOS.

Three layers, none of which depends on the model obeying a prompt:

1. Seatbelt (sandbox-exec) profile around the WHOLE worker process tree (the agent CLI
   itself and every command it runs): the real home directory and the project tree
   (owner repo + its .git object store + every worktree) are unreadable; only the task
   workspace, the provider's own lab HOME and read-only tool install paths are visible.
2. Network: all outbound IP traffic is denied except to the runner's local CONNECT proxy,
   which allowlists host suffixes per provider (model API + literature) and always refuses
   GitHub. No worker can fetch a branch, even with a stolen token.
3. Credential tools (gh, ssh, /usr/bin/security, git credential helpers) cannot be executed.

The agent CLIs' own sandboxes cannot nest inside Seatbelt (sandbox_apply: Operation not
permitted), so inside this boundary their internal sandboxes are switched off; this outer
profile is the single, testable enforcement layer.
"""

from __future__ import annotations

import json
import os
import select
import signal
import socket
import socketserver
import subprocess
import threading
import time
import uuid
from dataclasses import dataclass, field
from pathlib import Path

from . import paths

DENY_EXEC = [
    ("subpath", "/opt/homebrew/Cellar/gh"),
    ("literal", "/opt/homebrew/bin/gh"),
    ("literal", "/usr/bin/security"),
    ("literal", "/usr/bin/ssh"),
    ("literal", "/usr/bin/scp"),
    ("literal", "/usr/bin/sftp"),
    ("literal", "/usr/bin/ssh-agent"),
    ("literal", "/usr/bin/ssh-add"),
    ("regex", r"credential"),           # any git credential helper, incl. renamed copies matching the name
    ("literal", "/usr/bin/osascript"),
    ("literal", "/usr/bin/open"),       # LaunchServices could start processes outside the sandbox
    ("literal", "/bin/launchctl"),
    ("literal", "/usr/bin/pbcopy"),
    ("literal", "/usr/bin/pbpaste"),
]

# Mach services a worker never needs and that would open side channels (clipboard, DNS outside
# the proxy, LaunchServices, keychain daemon access is NOT blocked because some CLIs need TLS
# trust evaluation via trustd/securityd; credential reads are prevented by exec + proxy rules).
DENY_MACH = ["com.apple.pasteboard.1", "com.apple.mDNSResponder", "com.apple.coreservices.launchservicesd",
             "com.apple.lsd.mapdb", "com.apple.lsd.modifydb"]


def _q(s: str) -> str:
    return '"' + str(s).replace("\\", "\\\\").replace('"', '\\"') + '"'


def profile(workspace: Path, provider_home: Path | None, proxy_port: int | None,
            read_only: list[Path] = (), extra_rw: list[Path] = ()) -> str:
    """Build the SBPL profile text. Later rules override earlier ones."""
    home = paths.HOME
    user_tmp = _user_temp_root()   # /private/var/folders/xx/yy (owner's per-user temp + caches)
    lines = [
        "(version 1)",
        "(allow default)",
        # Writes: nothing outside the explicit allows below (no tampering with binaries the runner
        # later executes, e.g. user-owned /opt/homebrew, ~/Library, launchd agents).
        '(deny file-write* (subpath "/"))',
        # Devices: only the harmless ones; the owner's terminals (/dev/ttys*, pty*) are off-limits.
        '(deny file-read* file-write* (regex #"^/dev/(ttys|pty|tty[p-wP-W]|cu\\.|tty\\.)"))',
        '(allow file-write* (literal "/dev/null") (literal "/dev/zero") (literal "/dev/tty") '
        '(literal "/dev/dtracehelper") (subpath "/dev/fd"))',
        # PTYs the worker allocates itself (agy's shell tool): ptmx plus only those slave devices that
        # carry this sandbox's pty extension. The owner's existing terminals do not.
        "(allow pseudo-tty)",
        '(allow file-read* file-write* file-ioctl (literal "/dev/ptmx"))',
        '(allow file-read* file-write* file-ioctl (require-all (regex #"^/dev/ttys[0-9]+") '
        '(extension "com.apple.sandbox.pty")))',
        # Local services that act on the owner's behalf outside the file rules.
        "(deny user-preference-write)",
        "(deny appleevent-send)",
        "(deny process-info*)",
        "(allow process-info* (target same-sandbox))",
        "(deny signal)",
        "(allow signal (target same-sandbox))",
        '(deny file-read* file-write* (subpath "/private/var/tmp"))',
        f"(deny file-read* file-write* (subpath {_q(home)}))",
        '(deny file-read* file-write* (subpath "/Volumes"))',
        '(deny file-read* file-write* (subpath "/Users/Shared"))',
        f"(deny file-read* file-write* (subpath {_q(user_tmp)}))",   # owner's per-user TMPDIR and caches
        '(deny file-read* file-write* (subpath "/private/tmp"))',
    ]
    # Path traversal into allowed subtrees needs metadata on the parent dirs only.
    lines.append(f"(allow file-read-metadata (literal {_q(home)}))")
    for ro in read_only:
        lines.append(f"(allow file-read* (subpath {_q(Path(ro).resolve())}))")
    rw = [workspace] + ([provider_home] if provider_home else []) + list(extra_rw)
    for p in rw:
        lines.append(f"(allow file-read* file-write* (subpath {_q(Path(p).resolve())}))")
    # stat() (not readdir) on exact ancestor dirs, so tools can resolve/realpath allowed paths.
    anc = set()
    for p in list(rw) + list(read_only):
        for a in Path(p).resolve().parents:
            if str(a) == "/":
                break
            anc.add(a)
    for a in sorted(anc):
        lines.append(f"(allow file-read-metadata (literal {_q(a)}))")
    # Re-deny the project tree and lab control/state even if an allow above overlapped.
    for d in (paths.PROJECT_ROOT, paths.APPROVED, paths.STATE_DB.parent, paths.CONTROL,
              paths.INTEGRATION.parent, paths.INBOX.parent, paths.REPORTS, paths.LOGS):
        lines.append(f"(deny file-read* file-write* (subpath {_q(Path(d).resolve())}))")
    for kind, val in DENY_EXEC:
        lines.append(f"(deny process-exec ({kind} {_q(val)}))")
    for svc in DENY_MACH:
        lines.append(f'(deny mach-lookup (global-name {_q(svc)}))')
    lines.append("(deny network-outbound (remote ip))")
    lines.append("(deny network-outbound (remote unix-socket))")   # ssh-agent, launchd listeners, other daemons
    if proxy_port:
        lines.append(f'(allow network-outbound (remote ip "localhost:{proxy_port}"))')
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------
# Egress allowlist proxy (HTTP CONNECT only)
# ---------------------------------------------------------------------------

def host_allowed(host: str, allow: list[str], deny: list[str]) -> bool:
    h = host.lower().rstrip(".")
    suffix = lambda d: h == d or h.endswith("." + d)  # noqa: E731
    if any(suffix(d) for d in deny):
        return False
    return any(suffix(d) for d in allow)


class _Handler(socketserver.StreamRequestHandler):
    def handle(self):
        srv: EgressProxy = self.server.owner  # type: ignore[attr-defined]
        try:
            line = self.rfile.readline(8192).decode("latin-1").strip()
            while True:  # drain headers
                h = self.rfile.readline(8192)
                if h in (b"\r\n", b"\n", b""):
                    break
            parts = line.split()
            if len(parts) < 2 or parts[0].upper() != "CONNECT":
                srv.log("refused-method", line[:80])
                self.wfile.write(b"HTTP/1.1 405 Method Not Allowed\r\n\r\n")
                return
            host, _, port = parts[1].rpartition(":")
            if port != "443" or not host_allowed(host, srv.allow, srv.deny):
                srv.log("refused", f"{host}:{port}")
                self.wfile.write(b"HTTP/1.1 403 Forbidden\r\n\r\n")
                return
            upstream = socket.create_connection((host, 443), timeout=30)
            srv.log("allowed", host)
            self.wfile.write(b"HTTP/1.1 200 Connection Established\r\n\r\n")
            self.wfile.flush()
            _pipe(self.connection, upstream)
        except Exception as e:  # pragma: no cover - network errors
            srv.log("error", repr(e)[:120])


def _pipe(a: socket.socket, b: socket.socket):
    socks = [a, b]
    try:
        while True:
            r, _, x = select.select(socks, [], socks, 300)
            if x or not r:
                return
            for s in r:
                data = s.recv(65536)
                if not data:
                    return
                (b if s is a else a).sendall(data)
    finally:
        for s in socks:
            try:
                s.close()
            except OSError:
                pass


class _Server(socketserver.ThreadingTCPServer):
    daemon_threads = True
    allow_reuse_address = True


class EgressProxy:
    def __init__(self, allow: list[str], deny: list[str], log_path: Path | None = None):
        self.allow, self.deny, self.log_path = allow, deny, log_path
        self.decisions: list[dict] = []
        self._srv = _Server(("127.0.0.1", 0), _Handler)
        self._srv.owner = self  # type: ignore[attr-defined]
        self.port = self._srv.server_address[1]
        self._lock = threading.Lock()

    def log(self, decision: str, target: str):
        rec = {"t": round(time.time(), 3), "decision": decision, "target": target}
        with self._lock:
            self.decisions.append(rec)
            if self.log_path:
                with open(self.log_path, "a") as f:
                    f.write(json.dumps(rec) + "\n")

    def __enter__(self):
        threading.Thread(target=self._srv.serve_forever, daemon=True).start()
        return self

    def __exit__(self, *exc):
        self._srv.shutdown()
        self._srv.server_close()


# ---------------------------------------------------------------------------
# Supervised execution
# ---------------------------------------------------------------------------

BASE_ENV_KEEP = ("LANG", "LC_ALL", "LC_CTYPE", "TERM")


def _user_temp_root() -> Path:
    try:
        t = os.confstr("CS_DARWIN_USER_TEMP_DIR")
    except (ValueError, OSError):
        t = None
    t = t or os.environ.get("TMPDIR") or ""
    p = Path(os.path.realpath(t)) if t else None
    if p and "/var/folders/" in str(p):
        return p.parent
    return Path("/private/var/folders")   # cannot identify the per-user folder: deny all of them


def _sdkroot() -> str:
    try:
        return subprocess.run(["/usr/bin/xcrun", "--show-sdk-path"], capture_output=True, text=True,
                              timeout=20).stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        return ""


def _developer_bin() -> str:
    try:
        d = subprocess.run(["/usr/bin/xcode-select", "-p"], capture_output=True, text=True, timeout=10).stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        d = ""
    return str(Path(d or "/Library/Developer/CommandLineTools") / "usr" / "bin")


def worker_env(provider_home: Path, workspace: Path, proxy_port: int | None,
               path_dirs: list[str], extra: dict | None = None) -> dict:
    env = {k: os.environ[k] for k in BASE_ENV_KEEP if k in os.environ}
    tmp = workspace / ".lab" / "tmp"
    tmp.mkdir(parents=True, exist_ok=True)
    env.update({
        "HOME": str(provider_home),
        "TMPDIR": str(tmp),
        "CLAUDE_CODE_TMPDIR": str(tmp),   # keep Claude Code out of the coordinator's /tmp/claude-<uid>
        # Real toolchain binaries first: the /usr/bin xcrun shims need a cache in the owner's
        # TMPDIR, which workers may not write (cache poisoning would redirect the owner's tools).
        # Order: Homebrew (python3 3.14 as in recorded verifications) before the CLT dir (whose
        # python3 is 3.9); real CLT binaries before the /usr/bin xcrun shims.
        "PATH": ":".join(path_dirs + ["/opt/homebrew/bin", _developer_bin(), "/usr/local/bin", "/usr/bin", "/bin",
                                      "/usr/sbin", "/sbin"]),
        "SDKROOT": _sdkroot(),            # computed runner-side; workers bypass the xcrun shims
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_CONFIG_GLOBAL": "/dev/null",
        "GIT_TERMINAL_PROMPT": "0",
        "NO_COLOR": "1",
    })
    if proxy_port:
        url = f"http://127.0.0.1:{proxy_port}"
        env.update({"HTTPS_PROXY": url, "https_proxy": url, "HTTP_PROXY": url, "http_proxy": url,
                    "ALL_PROXY": url, "NO_PROXY": "127.0.0.1,localhost", "no_proxy": "127.0.0.1,localhost"})
    env["GUTLAB_INV"] = uuid.uuid4().hex   # tags every process of this invocation for the exit sweep
    if extra:
        env.update(extra)
    # Never let an API key silently switch a subscription CLI to metered billing.
    for k in ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "GEMINI_API_KEY", "GOOGLE_API_KEY",
              "GH_TOKEN", "GITHUB_TOKEN", "SSH_AUTH_SOCK"):
        env.pop(k, None)
    return env


@dataclass
class RunResult:
    exit_code: int | None
    timed_out: bool = False
    stalled: bool = False
    stopped: bool = False
    seconds: float = 0.0
    pid: int | None = None
    stdout_path: Path | None = None
    stderr_path: Path | None = None
    notes: list[str] = field(default_factory=list)


def run_sandboxed(cmd: list[str], *, cwd: Path, env: dict, sb_profile: str, log_dir: Path,
                  timeout_s: float, stall_s: float, on_start=None,
                  stop_check=lambda: False) -> RunResult:
    log_dir.mkdir(parents=True, exist_ok=True)
    prof = log_dir / "sandbox.sb"
    prof.write_text(sb_profile)
    out_p, err_p = log_dir / "stdout.log", log_dir / "stderr.log"
    (log_dir / "cmd.json").write_text(json.dumps({"cmd": _redact_cmd(cmd), "cwd": str(cwd)}, indent=1))
    t0 = time.monotonic()
    # Workers get PIPES, not inherited file descriptors: the profile denies writes outside the
    # workspace, and some tools (clang, cat) re-check inherited file-backed fds against it.
    proc = subprocess.Popen(["/usr/bin/sandbox-exec", "-f", str(prof), *cmd], cwd=cwd, env=env,
                            stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                            start_new_session=True)
    if on_start:
        on_start(proc.pid)
    activity = [time.monotonic()]

    def pump(src, dst_path):
        with open(dst_path, "wb") as dst:
            for chunk in iter(lambda: src.read1(65536) if hasattr(src, "read1") else src.read(65536), b""):
                dst.write(chunk)
                dst.flush()
                activity[0] = time.monotonic()

    pumps = [threading.Thread(target=pump, args=(proc.stdout, out_p), daemon=True),
             threading.Thread(target=pump, args=(proc.stderr, err_p), daemon=True)]
    for t in pumps:
        t.start()
    res = RunResult(None, pid=proc.pid, stdout_path=out_p, stderr_path=err_p)
    while True:
        try:
            res.exit_code = proc.wait(timeout=2)
            break
        except subprocess.TimeoutExpired:
            pass
        now = time.monotonic()
        reason = None
        if now - t0 > timeout_s:
            res.timed_out, reason = True, "timeout"
        elif now - activity[0] > stall_s:
            res.stalled, reason = True, "stall"
        elif stop_check():
            res.stopped, reason = True, "stop requested"
        if reason:
            res.notes.append(reason)
            _kill_group(proc)
            res.exit_code = proc.returncode
            break
    res.seconds = time.monotonic() - t0
    # Kill anything the worker left behind (normal exit included; setsid escapes the process
    # group, so also sweep by the per-invocation environment token) BEFORE reading results.
    _kill_group(proc)
    survivors = sweep(env.get("GUTLAB_INV")) + sweep_cwd(cwd)
    for t in pumps:
        t.join(timeout=5)
    if survivors:
        res.notes.append(f"killed {survivors} lingering worker process(es)")
    return res


def sweep_cwd(root: Path) -> int:
    """Kill owner processes whose current directory is inside the workspace. Catches setsid
    survivors that hid the env token (sandboxed env is not visible to ps)."""
    root = str(Path(root).resolve())
    try:
        out = subprocess.run(["/usr/sbin/lsof", "-a", "-d", "cwd", "-u", str(os.getuid()), "-Fpn"],
                             capture_output=True, text=True, timeout=30).stdout
    except (OSError, subprocess.TimeoutExpired):
        return 0
    killed, pid = 0, None
    for line in out.splitlines():
        if line.startswith("p"):
            pid = int(line[1:])
        elif line.startswith("n") and pid and pid != os.getpid():
            if line[1:] == root or line[1:].startswith(root + "/"):
                try:
                    os.kill(pid, signal.SIGKILL)
                    killed += 1
                except ProcessLookupError:
                    pass
    return killed


def sweep(token: str | None) -> int:
    if not token:
        return 0
    killed = 0
    for _ in range(5):
        out = subprocess.run(["/bin/ps", "-Eww", "-axo", "pid=,command="], capture_output=True, text=True).stdout
        pids = [int(l.split()[0]) for l in out.splitlines() if f"GUTLAB_INV={token}" in l and l.split()[0].isdigit()]
        pids = [p for p in pids if p != os.getpid()]
        if not pids:
            break
        for pid in pids:
            try:
                os.kill(pid, signal.SIGKILL)
                killed += 1
            except ProcessLookupError:
                pass
        time.sleep(0.5)
    return killed


def _kill_group(proc: subprocess.Popen):
    if proc.poll() is not None:
        try:
            os.killpg(proc.pid, signal.SIGKILL)   # leader gone; reap remaining group members
        except (ProcessLookupError, PermissionError):
            pass
        return
    for sig, wait in ((signal.SIGTERM, 30), (signal.SIGKILL, 10)):
        try:
            os.killpg(proc.pid, sig)
        except ProcessLookupError:
            return
        try:
            proc.wait(timeout=wait)
            return
        except subprocess.TimeoutExpired:
            continue


def _redact_cmd(cmd: list[str]) -> list[str]:
    # Prompts can be long; keep logs readable. No secrets are ever passed on argv.
    return [c if len(c) < 400 else c[:200] + f"...<{len(c)} chars>" for c in cmd]
