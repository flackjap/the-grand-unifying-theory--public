#!/usr/bin/env python3
"""Deterministic secret / personal-data scan of git history (added lines only).

Prints ONLY: pattern name, commit (10 hex), path, and a masked match (first 4 chars + length).
Never prints file content. Usage:
  python3 -I tools/release/scan_history.py REPO [--paths-hidden|--counts-only] REF [REF ...]
--paths-hidden replaces paths with a hash; --counts-only prints only per-pattern counts.

OWNER-OPERATED scan of protected refs (prints nothing scientific; safe to share with any agent):
  python3 -I tools/release/scan_history.py . --counts-only \
      refs/remotes/origin/stage1/gpt6-j2-python refs/remotes/origin/stage1/antigravity-j2-cpp --not refs/remotes/origin/main
Only the owner runs this, in the owner checkout. Agents must not run it on protected refs.
"""
import collections, hashlib, re, subprocess, sys

PATTERNS = {
    "private-key": r"-----BEGIN (?:RSA |EC |OPENSSH |DSA |PGP )?PRIVATE KEY",
    "github-token": r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{36}\b|\bgithub_pat_[A-Za-z0-9_]{60,}",
    "anthropic-key": r"\bsk-ant-[A-Za-z0-9_-]{20,}",
    "openai-key": r"\bsk-(?:proj-)?[A-Za-z0-9_-]{32,}",
    "google-api-key": r"\bAIza[0-9A-Za-z_-]{35}\b",
    "google-oauth-token": r"\bya29\.[0-9A-Za-z_-]{20,}",
    "aws-access-key": r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b",
    "slack-token": r"\bxox[abprs]-[0-9A-Za-z-]{10,}",
    "jwt": r"\beyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}",
    "password-assignment": r"(?i)\b(?:password|passwd|secret|api_key|apikey|access_token|auth_token)\s*[:=]\s*['\"][^'\"\s]{8,}['\"]",
    "email": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
    "home-path": r"/Users/[A-Za-z0-9._-]+|/home/[A-Za-z0-9._-]+",
    "claude-session-link": r"claude\.ai/(?:code/session_|share/|chat/)[A-Za-z0-9_-]+",
    "chatgpt-share-link": r"chatgpt\.com/(?:share|c|g)/[A-Za-z0-9_-]+",
    "private-ip": r"\b(?:10\.\d{1,3}|192\.168|172\.(?:1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}\b",
}
RX = {k: re.compile(v) for k, v in PATTERNS.items()}
BENIGN_EMAIL = re.compile(r"noreply@anthropic\.com|@users\.noreply\.github\.com|gutlab@localhost|^t@t$|^g@g$|example\.(com|org)")

def mask(s): return f"{s[:4]}…({len(s)})"

def main():
    repo, args = sys.argv[1], sys.argv[2:]
    hide = "--paths-hidden" in args
    counts = "--counts-only" in args
    refs = [a for a in args if a not in ("--paths-hidden", "--counts-only")]
    p = subprocess.Popen(["git", "-C", repo, "log", "-p", "--no-color", "--no-ext-diff", "--format=COMMIT %H", *refs],
                         stdout=subprocess.PIPE, text=True, errors="replace")
    commit = path = None
    hits = collections.OrderedDict()
    for line in p.stdout:
        if line.startswith("COMMIT "):
            commit = line.split()[1][:10]; continue
        if line.startswith("+++ "):
            path = line[6:].strip() if line.startswith("+++ b/") else None; continue
        if not line.startswith("+") or line.startswith("+++"):
            continue
        for name, rx in RX.items():
            for m in rx.finditer(line):
                v = m.group(0)
                if name == "email" and BENIGN_EMAIL.search(v):
                    continue
                shown = hashlib.sha256(path.encode()).hexdigest()[:10] if (hide and path) else path
                key = (name, shown, mask(v) if name not in ("home-path",) else v)
                hits.setdefault(key, []).append(commit)
    if counts:
        c = collections.Counter()
        for (name, _p, _v), cs in hits.items():
            c[name] += len(cs)
        for name in PATTERNS:
            print(f"{name:22s} {c.get(name, 0)}")
    else:
        for (name, pth, val), cs in hits.items():
            print(f"{name:22s} {val:28s} {pth}  [{len(cs)}x, first {cs[-1]}]")
    print(f"# {len(hits)} distinct findings over refs: {' '.join(refs)}", file=sys.stderr)

main()
