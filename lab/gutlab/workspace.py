"""Protected-free integration clone, sanitized task snapshots, patch extraction & checks.

* The integration clone is a single-branch clone of origin/main made by the runner. It is
  never a worktree or local clone of the owner repository (whose object store also holds
  protected Stage 1 commits). Only refs allowed by policy [git].fetch_allow are fetched.
* A task workspace is `git archive` output of permitted trees, re-initialized as a fresh
  one-commit git repository, so the worker's object store contains nothing else.
"""

from __future__ import annotations

import fnmatch
import hashlib
import io
import os
import re
import stat
import shutil
import subprocess
import tarfile
import time
from dataclasses import dataclass
from pathlib import Path

from . import paths
from .policy import Policy, PolicyError


# Transient network failures (DNS, connection resets, remote hang-ups) are retried with backoff before a
# network git operation fails. 2026-12-07: one DNS failure at publish time lost a whole daily handoff.
NETWORK_ERROR_RE = re.compile(
    r"could not resolve hostname|could not read from remote|connection (timed out|reset|refused|closed)"
    r"|operation timed out|network is unreachable|temporary failure in name resolution|unable to access"
    r"|the remote end hung up|early eof|kex_exchange_identification|ssl_error|broken pipe", re.I)
NET_DELAYS = (15, 30, 60, 120, 240)   # seconds between attempts (about 8 minutes in all)


def is_network_error(text: str) -> bool:
    return bool(NETWORK_ERROR_RE.search(text or ""))


def net_git(*args, cwd: Path, env=None) -> subprocess.CompletedProcess:
    """Run a network git command, retrying transient network failures. Returns the last result."""
    for delay in (*NET_DELAYS, None):
        r = subprocess.run(["git", *args], cwd=cwd, check=False, text=True, capture_output=True, env=env)
        if r.returncode == 0 or delay is None or not is_network_error(r.stderr):
            return r
        time.sleep(delay)
    return r


def git(*args, cwd: Path, check=True, capture=True, env=None) -> str:
    r = subprocess.run(["git", *args], cwd=cwd, check=False, text=True,
                       capture_output=capture, env=env)
    if check and r.returncode != 0:
        raise RuntimeError(f"git {' '.join(args[:3])} failed: {r.stderr.strip()[:400]}")
    return (r.stdout or "").strip()


# ---------------------------------------------------------------------------
# Integration clone
# ---------------------------------------------------------------------------

def ensure_integration_clone(policy: Policy) -> Path:
    repo = paths.INTEGRATION
    url = policy.data["git"]["remote_url"]
    if not (repo / ".git").exists():
        repo.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["git", "clone", "--quiet", "--no-tags", "--single-branch", "--branch", "main",
                        url, str(repo)], check=True)
        git("config", "remote.origin.tagOpt", "--no-tags", cwd=repo)
        git("config", "--replace-all", "remote.origin.fetch", "+refs/heads/main:refs/remotes/origin/main", cwd=repo)
    assert_clean_refs(policy, repo)
    return repo


def fetch(policy: Policy, refs: list[str]) -> None:
    repo = paths.INTEGRATION
    for ref in refs:
        if not policy.fetch_allowed(ref):
            raise PolicyError(f"fetch of {ref!r} not allowed by policy")
    specs = []
    for ref in refs:
        if ref.startswith("refs/heads/"):
            specs.append(f"+{ref}:refs/remotes/origin/{ref[len('refs/heads/'):]}")
        else:
            specs.append(f"{ref}:{ref}")
    r = net_git("fetch", "--quiet", "--no-tags", "origin", *specs, cwd=repo)
    if r.returncode != 0:
        raise RuntimeError(f"git fetch --quiet --no-tags failed: {r.stderr.strip()[:400]}")
    assert_clean_refs(policy, repo)


def assert_clean_refs(policy: Policy, repo: Path) -> None:
    """Fail closed if the integration clone ever holds a ref outside the allowlist."""
    out = git("for-each-ref", "--format=%(refname)", cwd=repo)
    for ref in out.splitlines():
        norm = ref
        if ref.startswith("refs/remotes/origin/"):
            norm = "refs/heads/" + ref[len("refs/remotes/origin/"):]
        if norm in ("refs/heads/HEAD",) or ref == "refs/remotes/origin/HEAD":
            continue
        if ref.startswith("refs/heads/") and (ref == "refs/heads/main" or ref.startswith("refs/heads/lab/")):
            continue
        if not policy.fetch_allowed(norm):
            raise PolicyError(f"integration clone holds disallowed ref {ref}; refusing")


def resolve(ref: str) -> str:
    return git("rev-parse", "--verify", f"{ref}^{{commit}}", cwd=paths.INTEGRATION)


# ---------------------------------------------------------------------------
# Snapshots
# ---------------------------------------------------------------------------

@dataclass
class Snapshot:
    root: Path
    base_sha: str
    extras: list[dict]
    manifest_sha: str


# Never materialized in a worker workspace: advisor guidance reaches agents only after the
# runner's deterministic screening (advisor.screen), never as raw files from main.
SNAPSHOT_EXCLUDE = ("docs/research/steering/",)


def _extract(commit: str, src_path: str | None, dest: Path, strip: str | None = None):
    args = ["archive", "--format=tar", commit] + ([src_path] if src_path else [])
    data = subprocess.run(["git", *args], cwd=paths.INTEGRATION, check=True, capture_output=True).stdout
    with tarfile.open(fileobj=io.BytesIO(data)) as tf:
        for m in tf.getmembers():
            name = m.name
            if strip:
                if not name.startswith(strip):
                    continue
                name = name[len(strip):].lstrip("/")
                if not name:
                    continue
            if m.issym() or m.islnk():
                continue  # no links out of the workspace
            if not strip and (name + "/").startswith(SNAPSHOT_EXCLUDE):
                continue
            m.name = name
            tf.extract(m, dest, filter="data")


def gitdir_for(ws: Path) -> Path:
    """Runner-owned git metadata for a workspace, OUTSIDE the worker-writable tree (V1):
    workers never control any .git the unsandboxed runner executes git against."""
    rel = Path(ws).resolve().relative_to(paths.WORKSPACES.resolve())
    return paths.LAB_HOME / "gitdirs" / "__".join(rel.parts)


# Hardened invocation: no hooks, no fsmonitor, no external diff/textconv, no attribute drivers,
# no global/system config, literal (unquoted) paths.
_HARD = ["-c", "core.fsmonitor=", "-c", "core.hooksPath=/dev/null", "-c", "core.quotePath=false",
         "-c", "diff.external=", "-c", "core.attributesFile=/dev/null", "-c", "core.autocrlf=false",
         "-c", "core.safecrlf=false", "-c", "core.symlinks=true"]


def _wsgit(ws: Path, *args, input=None, check=True) -> str:
    env = {"GIT_DIR": str(gitdir_for(ws)), "GIT_WORK_TREE": str(ws), "GIT_CONFIG_GLOBAL": "/dev/null",
           "GIT_CONFIG_NOSYSTEM": "1", "PATH": "/usr/bin:/bin", "GIT_ATTR_NOSYSTEM": "1",
           "GIT_AUTHOR_NAME": "gutlab", "GIT_AUTHOR_EMAIL": "gutlab@localhost",
           "GIT_COMMITTER_NAME": "gutlab", "GIT_COMMITTER_EMAIL": "gutlab@localhost"}
    r = subprocess.run(["/usr/bin/git", *_HARD, *args], cwd=ws, env=env, input=input, text=True,
                       capture_output=True)
    if check and r.returncode != 0:
        raise RuntimeError(f"git {args[0]} failed: {r.stderr.strip()[:300]}")
    return r.stdout


def make_snapshot(policy: Policy, context_set: str, dest: Path, base_ref: str = "main") -> Snapshot:
    cs = policy.context_set(context_set)
    if dest.exists():
        shutil.rmtree(dest)
    gd = gitdir_for(dest)
    if gd.exists():
        shutil.rmtree(gd)
    gd.parent.mkdir(parents=True, exist_ok=True)
    dest.mkdir(parents=True)
    base_sha = resolve(f"refs/remotes/origin/{base_ref}" if base_ref == "main" else base_ref)
    _extract(base_sha, None, dest)
    extras = []
    for ex in cs.get("extra", []):
        got = resolve(ex["ref"])
        if got != ex["sha"]:
            raise PolicyError(f"{ex['ref']} resolves to {got}, policy pins {ex['sha']}")
        mount = dest / ex["mount"]
        mount.mkdir(parents=True, exist_ok=True)
        _extract(got, ex["path"], mount, strip=ex["path"])
        extras.append({"ref": ex["ref"], "sha": got, "mount": ex["mount"]})
    (dest / ".lab").mkdir(exist_ok=True)
    subprocess.run(["/usr/bin/git", "init", "-q", "--bare", str(gd)], check=True, capture_output=True,
                   env={"PATH": "/usr/bin:/bin", "GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_NOSYSTEM": "1"})
    (gd / "info").mkdir(exist_ok=True)
    (gd / "info" / "exclude").write_text(f"/.lab/\n/.git\n/{SCRATCH_REL}/\n")
    _wsgit(dest, "config", "core.bare", "false")
    _wsgit(dest, "add", "-A", "-f", "--", ".", ":(exclude).lab")
    _wsgit(dest, "commit", "-q", "--no-verify", "-m", f"snapshot {context_set} base {base_sha}")
    tree = _wsgit(dest, "rev-parse", "HEAD^{tree}").strip()
    return Snapshot(dest, base_sha, extras, tree)


# Owner decision OD-002 (option a, 2026-12-03): every task workspace has a sanctioned scratch area
# for intermediate files, inside the writable research roots. It is excluded from the patch, so its
# contents are never integrated, and writes there are not scope violations.
SCRATCH_REL = "data/lab/scratch"


def scratch_dir(ws: Path) -> Path:
    d = Path(ws) / SCRATCH_REL
    (d / "tmp").mkdir(parents=True, exist_ok=True)
    return d


def extract_patch(ws: Path) -> tuple[str, list[str]]:
    """Patch of the worker's changes, computed with runner-owned metadata. The path list is
    derived from the patch TEXT (what would actually be applied), not from a separate query."""
    # .lab and the task scratch area are excluded via runner-owned info/exclude; a scratch path that
    # still reaches the patch is rejected by check_patch.
    _wsgit(ws, "add", "-A", "--", ".")
    patch = _wsgit(ws, "diff", "--cached", "--binary", "--no-renames", "--no-ext-diff", "--no-textconv",
                   "--full-index", "HEAD")
    return patch, patch_paths(patch)


_DIFF_HDR = re.compile(r"^diff --git a/(.+?) b/(.+)$", re.M)
_MODE = re.compile(r"^(?:new file mode|deleted file mode|old mode|new mode|index [0-9a-f]+\.\.[0-9a-f]+) ?(\d{6})?$", re.M)


def patch_paths(patch: str) -> list[str]:
    names = []
    for m in _DIFF_HDR.finditer(patch):
        a, b = m.group(1), m.group(2)
        for n in (a, b):
            if n not in names:
                names.append(n)
    return names


def patch_modes(patch: str) -> set[str]:
    return {m.group(1) for m in _MODE.finditer(patch) if m.group(1)}


# ---------------------------------------------------------------------------
# Checks on agent output
# ---------------------------------------------------------------------------

SECRET_PATTERNS = [
    re.compile(r"gh[opsur]_[A-Za-z0-9]{30,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{40,}"),
    re.compile(r"sk-ant-[A-Za-z0-9_\-]{20,}"),
    re.compile(r"sk-(?:proj-)?[A-Za-z0-9]{32,}"),
    re.compile(r"AIza[0-9A-Za-z_\-]{35}"),
    re.compile(r"ya29\.[0-9A-Za-z_\-]{20,}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}"),
]

# Markers that must never appear in shared artifacts while J2 is protected.
PROTECTED_MARKERS = [
    re.compile(r"stage1/(gpt6|antigravity|anthropic)-j2", re.I),
    re.compile(r"benchmarks/j2/submissions/", re.I),
    re.compile(r"\b(35398b7|becbc14)"),
]


def secret_hits(text: str) -> list[str]:
    return [p.pattern for p in SECRET_PATTERNS if p.search(text)]


def protected_hits(text: str) -> list[str]:
    return [p.pattern for p in PROTECTED_MARKERS if p.search(text)]


@dataclass
class PatchCheck:
    ok: bool
    problems: list[str]
    classes: dict[str, str]
    sha: str


def check_patch(policy: Policy, patch: str, names: list[str], allowed_globs: list[str]) -> PatchCheck:
    problems, classes = [], {}
    m = policy.data["merge"]
    if len(names) > m["max_changed_files"]:
        problems.append(f"too many changed files ({len(names)})")
    if len(patch.encode()) > m["max_patch_bytes"]:
        problems.append("patch too large")
    for n in names:
        if n == SCRATCH_REL or n.startswith(SCRATCH_REL + "/"):
            problems.append(f"{n}: task scratch content is never integrated")
            continue
        c = policy.classify_path(n)
        classes[n] = c
        if c != "writable":
            problems.append(f"{n}: {c}")
        elif allowed_globs and not any(fnmatch.fnmatchcase(n, g) or
                                       (g.endswith('/**') and n.startswith(g[:-3] + '/')) for g in allowed_globs):
            problems.append(f"{n}: outside task scope {allowed_globs}")
    bad_modes = patch_modes(patch) & {"120000", "160000"}
    if bad_modes:
        problems.append(f"symlink/gitlink entries not allowed (modes {sorted(bad_modes)})")
    if re.search(r"^GIT binary patch$|^Binary files .* differ$", patch, re.M):
        problems.append("binary content not allowed (cannot be secret-scanned); commit a generating script instead")
    if re.search(r"^(rename|copy) (from|to) ", patch, re.M):
        problems.append("rename/copy headers not allowed")
    if patch.strip():
        ns = subprocess.run(["/usr/bin/git", "apply", "--numstat", "-z", "-"], input=patch, text=True,
                            capture_output=True, cwd="/", env={"PATH": "/usr/bin:/bin", "GIT_CONFIG_NOSYSTEM": "1",
                                                              "GIT_CONFIG_GLOBAL": "/dev/null"})
        applied = {f.split("\t", 2)[-1] for f in ns.stdout.split("\0") if "\t" in f}
        if ns.returncode != 0 or not applied <= set(names):
            problems.append(f"patch paths disagree with header paths: {sorted(applied - set(names))[:5]}")
    if secret_hits(patch):
        problems.append("secret-shaped string in patch")
    if protected_hits(patch):
        problems.append("protected-content marker in patch")
    return PatchCheck(not problems, problems, classes, hashlib.sha256(patch.encode()).hexdigest())


def apply_patch(ws: Path, patch: str) -> None:
    if not patch.strip():
        return
    _wsgit(ws, "apply", "--index", "--whitespace=nowarn", "-", input=patch)


def safe_read(path: Path, root: Path) -> str | None:
    """Runner-side read of a worker-written file: refuses symlinks (any component), hard links
    and anything resolving outside `root` (V3)."""
    root = Path(root).resolve()
    p = Path(path)
    cur = root
    try:
        rel = p.relative_to(root) if p.is_absolute() else p
    except ValueError:
        return None
    for part in rel.parts:
        cur = cur / part
        try:
            st = os.lstat(cur)
        except FileNotFoundError:
            return None
        if stat.S_ISLNK(st.st_mode):
            return None
    try:
        fd = os.open(cur, os.O_RDONLY | os.O_NOFOLLOW)
    except OSError:
        return None
    with os.fdopen(fd, "rb") as f:
        st = os.fstat(f.fileno())
        if not stat.S_ISREG(st.st_mode) or st.st_nlink != 1 or st.st_size > 20_000_000:
            return None
        return f.read().decode("utf-8", errors="replace")


def reset_lab_dir(ws: Path) -> Path:
    """Recreate .lab (runner input/output area) without following worker-planted links."""
    lab = Path(ws) / ".lab"
    if lab.is_symlink() or (lab.exists() and not lab.is_dir()):
        lab.unlink()
    elif lab.exists():
        shutil.rmtree(lab)   # rmtree does not follow symlinks inside
    lab.mkdir()
    (lab / "out").mkdir()
    return lab


def write_input(lab: Path, name: str, content: str) -> None:
    fd = os.open(lab / name, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o644)
    with os.fdopen(fd, "w") as f:
        f.write(content)
