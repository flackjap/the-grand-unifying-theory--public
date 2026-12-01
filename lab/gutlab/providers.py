"""Agent CLI adapters: command construction, output parsing, availability classification.

Each provider runs under its own lab identity (separate HOME / config dir), so no shared
history, memories, plugins, MCP servers or saved permission rules from the owner's normal
sessions are visible. Usage is recorded as provider-REPORTED only when the CLI emits it;
everything else is an ESTIMATE (invocation counts, token counts), and is labeled so.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import time
from dataclasses import dataclass, field
from pathlib import Path

from . import paths, workspace


@dataclass
class Outcome:
    ok: bool
    structured: dict | None
    text: str
    session_id: str | None = None
    model: str | None = None
    usage: dict | None = None
    usage_kind: str = "estimated"          # "reported" | "estimated" | "none"
    cost_estimate: float | None = None
    rate_limit: dict | None = None         # provider-reported limit info, if any
    provider_state: str | None = None      # suggested new availability state
    retry_after: float | None = None
    error: str | None = None


def _x(p: str) -> Path:
    return Path(os.path.expanduser(p))


def lab_home(name: str) -> Path:
    h = paths.HOMES / name
    h.mkdir(parents=True, exist_ok=True)
    return h


def keychain_secret(service: str) -> str | None:
    """Runner-side (unsandboxed) read of a lab credential stored by `labctl set-claude-token`."""
    r = subprocess.run(["/usr/bin/security", "find-generic-password", "-s", service, "-a", "gutlab", "-w"],
                       capture_output=True, text=True)
    return r.stdout.strip() or None if r.returncode == 0 else None


# ---------------------------------------------------------------------------
# error classification shared by providers
# ---------------------------------------------------------------------------

LIMIT_PATTERNS = [
    (re.compile(r"weekly (usage )?limit|weekly quota|exhausted your quota", re.I), "WEEKLY_LIMIT_REACHED"),
    (re.compile(r"session limit|usage limit|rate.?limit|too many requests|\b429\b|resets? (at|in)|try again (at|in)", re.I), "RATE_LIMITED"),
    (re.compile(r"unauthenticated|\b401\b|not logged in|please (log ?in|sign ?in)|invalid (api key|token)|oauth token|authentication (failed|required)|/login", re.I), "AUTHENTICATION_REQUIRED"),
    # A configured model the CLI does not know: retrying cannot help, so the provider is parked
    # until the configuration changes (owner instruction 2026-12-01).
    (re.compile(r"not recognized as a known model|invalid model selection|unknown model|model .{0,40}"
                r"(not found|does not exist|is not supported|not available)", re.I), "CONFIGURATION_INVALID"),
    (re.compile(r"\b5\d\d\b|overloaded|capacity|temporarily unavailable|ECONN|network error|timed out", re.I), "TEMPORARILY_UNAVAILABLE"),
]


def classify(text: str) -> str | None:
    for pat, state in LIMIT_PATTERNS:
        if pat.search(text or ""):
            return state
    return None


def _jsonl(path: Path) -> list[dict]:
    out = []
    try:
        for line in path.read_text(errors="replace").splitlines():
            line = line.strip()
            if line.startswith("{"):
                try:
                    out.append(json.loads(line))
                except ValueError:
                    pass
    except FileNotFoundError:
        pass
    return out


# ---------------------------------------------------------------------------
# Providers
# ---------------------------------------------------------------------------

class Provider:
    name = "base"
    cross_provider_family = "base"

    def __init__(self, cfg: dict):
        self.cfg = cfg

    def home(self) -> Path:
        return lab_home(self.name)

    def read_only_paths(self) -> list[Path]:
        return []

    def path_dirs(self) -> list[str]:
        return []

    def env_extra(self) -> dict:
        return {}

    def ready(self) -> tuple[bool, str]:
        return True, ""

    # Files/dirs through which one session could plant instructions or context for a later one
    # (R6). Removed from the lab home before every invocation; auth state is kept.
    SCRUB = ["CLAUDE.md", "AGENTS.md", "AGENTS.override.md", "GEMINI.md", "skills", "plugins", "hooks",
             "commands", "agents", "rules", "memories", "memories_v2", "knowledge", "brain",
             "conversations", "conversation_summaries.db", "history.jsonl", "sessions", "projects",
             "annotations", "settings.local.json"]

    # Config files that steer the CLI (hooks, MCP servers, permissions). Runner keeps a pinned copy
    # outside the worker-writable home (LAB_HOME/pinned/<provider>/) and restores it before every
    # invocation; files without a pinned copy are deleted.
    PINNED = {"claude": [".claude/settings.json", ".claude/.mcp.json", ".claude.json", ".mcp.json"],
              "codex": [".codex/config.toml", ".codex/AGENTS.md", ".codex/hooks.json"],
              "antigravity": [".gemini/settings.json", ".gemini/antigravity-cli/settings.json",
                              ".gemini/antigravity-cli/mcp.json", ".gemini/mcp.json"]}

    def pin_dir(self) -> Path:
        return paths.LAB_HOME / "pinned" / self.name

    def pin(self) -> list[str]:
        """Owner/operator: record the current (trusted) config files as the pinned copies."""
        done = []
        for rel in self.PINNED.get(self.name, []):
            src = self.home() / rel
            dst = self.pin_dir() / rel
            if src.is_file() and not src.is_symlink():
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(src, dst)
                done.append(rel)
        return done

    def restore_pinned(self) -> list[str]:
        changed = []
        for rel in self.PINNED.get(self.name, []):
            cur, pin = self.home() / rel, self.pin_dir() / rel
            if cur.is_symlink() or cur.is_dir():
                shutil.rmtree(cur) if cur.is_dir() and not cur.is_symlink() else cur.unlink()
            if pin.is_file():
                if not cur.exists() or cur.read_bytes() != pin.read_bytes():
                    cur.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(pin, cur)
                    changed.append(f"restored {rel}")
            elif cur.exists():
                cur.unlink()
                changed.append(f"removed unpinned {rel}")
        return changed

    def scrub_home(self) -> list[str]:
        removed = self.restore_pinned()
        for root, dirs, files in os.walk(self.home(), topdown=True, followlinks=False):
            for name in list(dirs) + files:
                if name in self.SCRUB:
                    full = Path(root) / name
                    if full.is_symlink() or full.is_file():
                        full.unlink(missing_ok=True)
                    elif full.is_dir():
                        shutil.rmtree(full)
                    removed.append(str(full.relative_to(self.home())))
                    if name in dirs:
                        dirs.remove(name)
        return removed

    def command(self, prompt: str, schema: Path, ws: Path, role: str, out_dir: Path) -> list[str]:
        raise NotImplementedError

    def parse(self, stdout: Path, stderr: Path, out_dir: Path, exit_code: int | None) -> Outcome:
        raise NotImplementedError


class Claude(Provider):
    name = "claude"
    cross_provider_family = "anthropic"

    def binary(self) -> Path:
        return _x(self.cfg["binary"]).resolve()

    def read_only_paths(self):
        b = self.binary()
        return [b.parent, _x("~/.local/bin")]

    def env_extra(self):
        home = self.home()
        env = {"CLAUDE_CONFIG_DIR": str(home / ".claude"), "CLAUDE_CODE_DISABLE_AUTO_MEMORY": "1",
               "DISABLE_AUTOUPDATER": "1", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1"}
        tok = keychain_secret("gutlab-claude-oauth")
        if tok:
            env["CLAUDE_CODE_OAUTH_TOKEN"] = tok
        return env

    def ready(self):
        if not keychain_secret("gutlab-claude-oauth"):
            return False, "no lab Claude token (owner: `claude setup-token`, then `labctl set-claude-token`)"
        return True, ""

    def command(self, prompt, schema, ws, role, out_dir):
        model = self.cfg["reviewer_model"] if role == "reviewer" else self.cfg["model"]
        tools = ",".join(self.cfg["allowed_tools"])
        ws_rules = [f"Edit(/{ws}/**)", f"Write(/{ws}/**)", "Bash(*)"]
        return [str(self.binary()), "-p", prompt, "--add-dir", str(ws),
                "--output-format", "stream-json", "--verbose",
                "--model", model, "--effort", self.cfg.get("effort", "high"),
                "--json-schema", schema.read_text(),
                "--permission-mode", "acceptEdits", "--tools", tools,
                "--allowedTools", tools, *ws_rules,
                "--disallowedTools", "mcp__*",
                "--strict-mcp-config", "--setting-sources", "", "--disable-slash-commands",
                "--no-session-persistence", "--max-turns", str(self.cfg.get("max_turns", 200))]

    def parse(self, stdout, stderr, out_dir, exit_code):
        events = _jsonl(stdout)
        res = next((e for e in reversed(events) if e.get("type") == "result"), None)
        rl = [e.get("rate_limit_info") for e in events if e.get("type") == "rate_limit_event"]
        rl_info = rl[-1] if rl else None
        model = next((e.get("model") for e in events if e.get("type") == "system" and e.get("model")), None)
        err_text = (stderr.read_text(errors="replace")[-3000:] if stderr.exists() else "")
        if res is None:
            st = classify(err_text) or "TEMPORARILY_UNAVAILABLE"
            return Outcome(False, None, "", model=model, error=f"no result event; {err_text[-400:]}",
                           provider_state=st, rate_limit=rl_info, usage_kind="none")
        text = res.get("result") or ""
        so = res.get("structured_output")
        ok = (exit_code == 0 and not res.get("is_error") and isinstance(so, dict))
        err = None
        st = None
        if not ok:
            blob = " ".join([text, " ".join(res.get("errors") or []), err_text])
            err = f"{res.get('subtype')}: {blob[-600:]}"
            st = classify(blob)
        retry_after = None
        if rl_info and rl_info.get("status") == "rejected":
            st = st or "RATE_LIMITED"
            r = rl_info.get("resetsAt")
            if isinstance(r, (int, float)):
                retry_after = r / 1000 if r > 1e12 else r
        return Outcome(ok, so if isinstance(so, dict) else None, text, session_id=res.get("session_id"),
                       model=model, usage=res.get("usage"), usage_kind="reported" if res.get("usage") else "none",
                       cost_estimate=res.get("total_cost_usd"), rate_limit=rl_info, provider_state=st,
                       retry_after=retry_after, error=err)


class Codex(Provider):
    name = "codex"
    cross_provider_family = "openai"

    def node_dir(self) -> Path:
        return _x(self.cfg["node_dir"])

    def read_only_paths(self):
        return [self.node_dir()]

    def path_dirs(self):
        return [str(self.node_dir() / "bin"), str(self.node_dir() / "codex-path")]

    def codex_home(self) -> Path:
        h = self.home() / ".codex"
        h.mkdir(parents=True, exist_ok=True)
        return h

    def env_extra(self):
        return {"CODEX_HOME": str(self.codex_home())}

    def ready(self):
        if not (self.codex_home() / "auth.json").exists():
            return False, f"lab Codex identity not signed in (owner: CODEX_HOME={self.codex_home()} codex login)"
        return True, ""

    def command(self, prompt, schema, ws, role, out_dir):
        cmd = [str(_x(self.cfg["binary"])), "exec", "--json", "--skip-git-repo-check", "--ephemeral",
               "--ignore-user-config", "--ignore-rules",
               # The outer Seatbelt profile is the enforced boundary (Codex's own sandbox cannot nest).
               "--dangerously-bypass-approvals-and-sandbox",
               "-c", "features.memories=false", "-c", "memories.use_memories=false",
               "-c", "memories.generate_memories=false", "-c", 'history.persistence="none"',
               "-C", str(ws), "--output-schema", str(schema), "-o", str(out_dir / "last_message.json")]
        if self.cfg.get("model"):
            cmd += ["-m", self.cfg["model"]]
        return cmd + [prompt]

    def parse(self, stdout, stderr, out_dir, exit_code):
        events = _jsonl(stdout)
        usage = None
        for e in events:
            if e.get("type") == "turn.completed" and e.get("usage"):
                usage = e["usage"]
        errs = [e.get("message") or json.dumps(e.get("error", e))[:500] for e in events
                if e.get("type") in ("error", "turn.failed")]
        tid = next((e.get("thread_id") for e in events if e.get("type") == "thread.started"), None)
        so = None
        text = workspace.safe_read(out_dir / "last_message.json", out_dir) or ""
        try:
            so = json.loads(text) if text.strip() else None
        except ValueError:
            so = None
        err_text = stderr.read_text(errors="replace")[-3000:] if stderr.exists() else ""
        ok = exit_code == 0 and isinstance(so, dict) and not errs
        blob = " ".join(errs) + " " + err_text
        return Outcome(ok, so if isinstance(so, dict) else None, text, session_id=tid, usage=usage,
                       usage_kind="reported" if usage else "none",
                       provider_state=None if ok else classify(blob),
                       error=None if ok else (blob.strip()[-600:] or "no structured output"))


class Antigravity(Provider):
    name = "antigravity"
    cross_provider_family = "google"

    def read_only_paths(self):
        return [_x(self.cfg["binary"]).resolve()]

    def ready(self):
        g = self.home() / ".gemini"
        if not g.exists() or not any(g.iterdir()):
            return False, f"lab Antigravity identity not signed in (owner: HOME={self.home()} SSH_CONNECTION=1 agy)"
        return True, ""

    def command(self, prompt, schema, ws, role, out_dir):
        return [str(_x(self.cfg["binary"]).resolve()), "-p", prompt, "--output-format", "json",
                "--model", self.cfg["model"], "--json-schema", str(schema),
                # Outer Seatbelt profile is the boundary; agy approvals off inside it.
                "--dangerously-skip-permissions", "--disable-slash-commands",
                "--print-timeout", self.cfg.get("print_timeout", "40m"),
                "--log-file", str(out_dir / "agy.log")]

    def parse(self, stdout, stderr, out_dir, exit_code):
        events = _jsonl(stdout)
        d = events[-1] if events else {}
        err_text = stderr.read_text(errors="replace")[-3000:] if stderr.exists() else ""
        so = d.get("structured_output")
        if so is None and d.get("response"):
            try:
                so = json.loads(d["response"])
            except ValueError:
                so = None
        ok = (exit_code == 0 and d.get("status") == "SUCCESS" and isinstance(so, dict) and not d.get("error"))
        blob = f"{d.get('error') or ''} {d.get('finished_reason') or ''} {err_text}"
        return Outcome(ok, so if isinstance(so, dict) else None, d.get("response") or "",
                       session_id=d.get("conversation_id"), model=self.cfg["model"], usage=d.get("usage"),
                       usage_kind="reported" if d.get("usage") else "none",
                       provider_state=None if ok else classify(blob),
                       error=None if ok else (blob.strip()[-600:] or f"status={d.get('status')}"))


class Fake(Provider):
    """Deterministic stand-in used by --dry-run and tests: runs lab/tests/fake_agent.py
    inside the same sandbox, consuming no quota."""
    name = "fake"
    cross_provider_family = "fake"

    def __init__(self, cfg: dict, impersonate: str = "claude"):
        super().__init__(cfg)
        self.impersonate = impersonate

    def home(self):
        return lab_home("fake")

    def command(self, prompt, schema, ws, role, out_dir):
        # The lab source tree lives inside the (denied) project tree, so copy the stub in.
        stub = ws / ".lab" / "fake_agent.py"
        workspace.write_input(ws / ".lab", "fake_agent.py", (paths.LAB_SRC / "tests" / "fake_agent.py").read_text())
        mode = paths.LAB_HOME / "fake" / f"{role}.mode"
        if mode.exists():
            workspace.write_input(ws / ".lab", "FAKE_MODE", mode.read_text())
        return [sys.executable, "-I", str(stub),
                "--role", role, "--schema", str(schema), "--out", str(out_dir / "fake_result.json"),
                "--as", self.impersonate]

    def parse(self, stdout, stderr, out_dir, exit_code):
        raw = workspace.safe_read(out_dir / "fake_result.json", out_dir)
        try:
            so = json.loads(raw) if raw else None
        except ValueError:
            so = None
        err = stderr.read_text()[-500:] if stderr.exists() else ""
        ok = exit_code == 0 and isinstance(so, dict)
        return Outcome(ok, so, json.dumps(so) if so else "", session_id=f"fake-{time.time_ns()}",
                       model="fake", usage={"invocations": 1}, usage_kind="none",
                       provider_state=None if ok else (classify(err) or "TEMPORARILY_UNAVAILABLE"),
                       error=None if ok else (err or "fake agent failed"))


def make(name: str, cfg: dict, dry_run: bool = False) -> Provider:
    if dry_run:
        return Fake(cfg.get("providers", {}).get(name, {}), impersonate=name)
    pc = cfg["providers"][name]
    return {"claude": Claude, "codex": Codex, "antigravity": Antigravity}[name](pc)
