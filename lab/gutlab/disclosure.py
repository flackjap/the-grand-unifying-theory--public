"""Fail-closed disclosure filter for the advisor handover (owner authorization 2026-12-03).

Everything the lab hands to the GPT-6.2 advisor (the daily report, the owner-decision register, the
manifest, each listed evidence artifact and each review record) must be independently safe to
disclose. Rules:

* **Explicit allowlist.** An evidence or record path is handed over only if it matches the
  owner-approved ``[disclosure].advisor_evidence`` globs and none of ``[disclosure].never``. No
  approved allowlist means nothing is handed over and the handoff is not READY.
* **Content screen.** The whole artifact is read at its exact ref and screened for secret-shaped
  strings, protected-submission markers and restricted-benchmark markers. A mixed-scope artifact
  (mostly fine, one restricted line) is withheld as a whole; it is never partially redacted.
  Binary or undecodable content cannot be screened and is withheld.
* **Indirect references.** Repository paths named inside an artifact are followed at the same ref,
  up to ``max_reference_depth`` levels. A named file is screened like the artifact itself. A named
  directory may hold no ``never`` path at any depth, and each file directly inside it is screened.
  Any failure withholds the referring artifact. Owner-approved ``reference_exempt`` paths
  (governance and standards text that names benchmarks without containing their material) may be
  named without a content screen; they are never handed over as evidence themselves. Going over the per-artifact scan budget withholds
  it too (fail closed).
* **Self-test.** Before a handoff may be READY, ``self_test()`` must show the filter still rejects
  known mixed-scope, indirect-reference and fallback-report samples.

Reasons are neutral codes; restricted content is never echoed into logs or shared records. This is
defense in depth. It does not replace the workspace isolation or the advisor's own commitments.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import tempfile
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

from . import workspace
from .policy import glob_match

J2_RE = re.compile(r"\bj2\b|benchmarks/j2/|stage1/[a-z0-9]+-j2", re.I)
_INVISIBLE = re.compile(r"[​-‏⁠﻿­]")
# A repository-relative path token: at least one '/', not part of a URL or a longer path.
_PATH_TOKEN = re.compile(r"(?<![\w./:@~-])(?:\./)?((?:[A-Za-z0-9_][A-Za-z0-9_.+-]*/)+[A-Za-z0-9_.*+-]*)")
_TRAIL = ".,;:)]}'\"`*"


def normalize(text: str) -> str:
    return _INVISIBLE.sub("", unicodedata.normalize("NFKC", text))


def text_hits(text: str) -> list[str]:
    """Neutral reason codes for restricted content in `text` (empty = clean)."""
    norm = normalize(text)
    out = []
    if workspace.secret_hits(norm):
        out.append("secret-shaped string")
    if workspace.protected_hits(norm):
        out.append("protected-submission marker")
    if J2_RE.search(norm):
        out.append("restricted-benchmark marker")
    return out


def references(text: str) -> list[str]:
    """Repository-relative paths named in `text` (deduplicated, in order)."""
    seen, out = set(), []
    for m in _PATH_TOKEN.finditer(normalize(text)):
        tok = m.group(1).rstrip(_TRAIL)
        if tok.startswith("./"):
            tok = tok[2:]
        tok = tok.rstrip("/")
        if not tok or ".." in tok.split("/") or tok in seen:
            continue
        seen.add(tok)
        out.append(tok)
    return out


@dataclass
class Rules:
    allow: list[str]
    never: list[str]
    exempt: list[str] = field(default_factory=list)
    max_depth: int = 2
    max_files: int = 400
    max_bytes: int = 8_000_000

    def digest(self) -> str:
        return hashlib.sha256(json.dumps(self.__dict__, sort_keys=True).encode()).hexdigest()


def rules_from(policy) -> Rules | None:
    """The owner-approved disclosure rules, or None (= fail closed) if the policy has none."""
    d = policy.data.get("disclosure") or {}
    allow = [g for g in d.get("advisor_evidence", []) if isinstance(g, str) and g]
    if not allow:
        return None
    return Rules(allow=allow, never=[g for g in d.get("never", []) if isinstance(g, str) and g],
                 exempt=[g for g in d.get("reference_exempt", []) if isinstance(g, str) and g],
                 max_depth=int(d.get("max_reference_depth", 2)), max_files=int(d.get("max_scan_files", 400)),
                 max_bytes=int(d.get("max_scan_bytes", 8_000_000)))


@dataclass
class Verdict:
    ok: bool
    reasons: list[str] = field(default_factory=list)


class Screen:
    """Screens artifacts at git refs of one repository (the integration clone).

    Each top-level check (one evidence file, one report, one record) gets a fresh visit set and
    scan budget. Only per-file content screens are cached, never verdicts that depend on the
    traversal, so a reference cycle cannot launder a restricted file."""

    def __init__(self, repo: Path, ref: str, rules: Rules | None):
        self.repo, self.ref, self.rules = Path(repo), ref, rules
        self._files: dict[str, set[str]] = {}
        self._content: dict[tuple[str, str], tuple[str | None, list[str]]] = {}
        self._visiting: set[tuple[str, str]] = set()
        self.files_scanned = 0
        self.bytes_scanned = 0

    # -- repository access -------------------------------------------------
    def _git(self, *a: str, text: bool = True):
        return subprocess.run(["git", *a], cwd=self.repo, capture_output=True, text=text)

    def files(self, ref: str | None = None) -> set[str]:
        ref = ref or self.ref
        if ref not in self._files:
            r = self._git("ls-tree", "-r", "--name-only", "-z", ref)
            self._files[ref] = set(filter(None, r.stdout.split("\0"))) if r.returncode == 0 else set()
        return self._files[ref]

    def read(self, path: str, ref: str | None = None) -> str | None:
        r = self._git("show", f"{ref or self.ref}:{path}", text=False)
        if r.returncode != 0 or b"\0" in r.stdout:
            return None
        try:
            return r.stdout.decode("utf-8")
        except UnicodeDecodeError:
            return None

    # -- rules -------------------------------------------------------------
    def never(self, path: str) -> bool:
        return bool(self.rules) and any(glob_match(path, g) for g in self.rules.never)

    def exempt(self, path: str) -> bool:
        return bool(self.rules) and any(glob_match(path, g) for g in self.rules.exempt)

    def allowed(self, path: str) -> bool:
        return bool(self.rules) and not self.never(path) and any(glob_match(path, g) for g in self.rules.allow)

    def _start(self):
        self.files_scanned = self.bytes_scanned = 0
        self._visiting = set()

    # -- screening ---------------------------------------------------------
    def text(self, text: str, ref: str | None = None) -> Verdict:
        """Screen free text (a report, a register, a record) and the paths it refers to."""
        if self.rules is None:
            return Verdict(False, ["no approved disclosure allowlist"])
        self._start()
        return self._text(text, 0, ref or self.ref)

    def file(self, path: str, ref: str | None = None) -> Verdict:
        """Screen one evidence artifact: allowlisted path, clean content, clean references."""
        if self.rules is None:
            return Verdict(False, ["no approved disclosure allowlist"])
        if self.never(path):
            return Verdict(False, ["path is never disclosed"])
        if not self.allowed(path):
            return Verdict(False, ["path is not on the disclosure allowlist"])
        self._start()
        return self._file(path, 0, ref or self.ref)

    def _text(self, text: str, depth: int, ref: str) -> Verdict:
        hits = text_hits(text)
        if hits:
            return Verdict(False, hits)
        return self._refs(text, depth, ref)

    def _refs(self, text: str, depth: int, ref: str) -> Verdict:
        files = self.files(ref)
        for tok in references(text):
            if "*" in tok:
                if any(self.never(f) for f in files if glob_match(f, tok)):
                    return Verdict(False, ["refers to a path that is never disclosed"])
                continue
            if self.never(tok):
                return Verdict(False, ["refers to a path that is never disclosed"])
            if depth >= self.rules.max_depth:
                continue
            if tok in files:
                targets = [tok]
            else:
                # A directory reference: no path anywhere under it may be a never-disclosed path, and
                # every file directly inside it is screened like a file reference. Deeper levels need
                # their own reference. Empty: the token names nothing at this ref (text screen applies).
                under = [f for f in files if f.startswith(tok + "/")]
                if any(self.never(f) for f in under):
                    return Verdict(False, ["refers to a directory holding a path that is never disclosed"])
                targets = sorted(f for f in under if "/" not in f[len(tok) + 1:])
            for f in targets:
                if self.exempt(f):
                    continue  # owner-approved governance text: may be named, is never handed over
                v = self._file(f, depth + 1, ref)
                if not v.ok:
                    r = v.reasons[0] if v.reasons else "unknown"
                    return Verdict(False, [r if r.startswith("indirect reference") else f"indirect reference: {r}"])
        return Verdict(True)

    def _file(self, path: str, depth: int, ref: str) -> Verdict:
        key = (ref, path)
        if key in self._visiting:
            return Verdict(True)  # already being screened higher up this chain; its own verdict decides
        self._visiting.add(key)
        if key not in self._content:
            content = self.read(path, ref)
            self._content[key] = (content, text_hits(content) if content is not None else [])
        content, hits = self._content[key]
        if content is None:
            return Verdict(False, ["binary, unreadable or missing content cannot be screened"])
        self.files_scanned += 1
        self.bytes_scanned += len(content.encode())
        if self.files_scanned > self.rules.max_files or self.bytes_scanned > self.rules.max_bytes:
            return Verdict(False, ["scan budget exceeded"])
        if hits:
            return Verdict(False, hits)
        return self._refs(content, depth, ref)


# ---------------------------------------------------------------------------
# self-test (run before any handoff may be READY)
# ---------------------------------------------------------------------------

def self_test(rules: Rules | None) -> list[str]:
    """Return failures (empty = the filter behaves). Uses a throwaway repository."""
    if rules is None:
        return ["no approved disclosure allowlist"]
    fails = []
    allowed = next((g for g in rules.allow if g.endswith("/**")), None)
    if not allowed:
        return ["allowlist has no directory glob to exercise"]
    base = allowed[:-3]
    never_file = next((g[:-3] + "/x.txt" for g in rules.never if g.endswith("/**") and "*" not in g[:-3]), None)
    files = {
        f"{base}/clean.md": "A clean result. See " + f"{base}/clean2.md.\n",
        f"{base}/clean2.md": "Also clean.\n",
        f"{base}/mixed.log": "line one is fine\nVERIFIED OK for the frozen J2 fixtures\n",
        f"{base}/indirect.md": f"Details in {base}/mixed.log\n",
        f"{base}/indirect2.md": f"See {base}/indirect.md\n",
        "outside/plain.md": "fine but not allowlisted\n",
    }
    if never_file:
        files[never_file] = "anything\n"
        files[f"{base}/points_never.md"] = f"Compare {never_file}\n"
    with tempfile.TemporaryDirectory() as td:
        env = dict(os.environ, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t", GIT_COMMITTER_NAME="t",
                   GIT_COMMITTER_EMAIL="t@t", GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_NOSYSTEM="1")
        for p, c in files.items():
            f = Path(td) / p
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(c)
        for c in (["git", "init", "-q"], ["git", "add", "-A"], ["git", "commit", "-q", "-m", "t"]):
            subprocess.run(c, cwd=td, check=True, capture_output=True, env=env)
        s = Screen(Path(td), "HEAD", rules)
        expect = {f"{base}/clean.md": True, f"{base}/mixed.log": False, f"{base}/indirect.md": False,
                  "outside/plain.md": False}
        if rules.max_depth >= 2:
            expect[f"{base}/indirect2.md"] = False
        if never_file:
            expect[f"{base}/points_never.md"] = False
        for p, want in expect.items():
            if s.file(p).ok != want:
                fails.append(f"{p}: expected {'pass' if want else 'withhold'}")
        fallback = "## Scientific summary (deterministic fallback)\n### t\nresult mentions the J2 track\n"
        if s.text(fallback).ok:
            fails.append("fallback report with a restricted marker passed")
        if s.text(f"See {base}/indirect.md for details\n").ok:
            fails.append("report with an indirect restricted reference passed")
        if not s.text(f"See {base}/clean.md\n").ok:
            fails.append("clean report was withheld")
    return fails
