#!/usr/bin/env python3
"""Export a sanitized snapshot of the private research repository's main to the public repository.

One-way and history-free:
* The tree of one private commit is taken with `git archive`. It carries no history and no other
  branches, so protected branches and old commit metadata never leave the private repo.
* Excluded paths are dropped (advisor traffic and unreleased publications; see EXCLUDE). Any path with a `.github`
  component (workflows, actions, CI config) is never exported, so nothing can run on the
  public repository.
* Every file is scanned. Any secret-shaped string, any email address other than known-safe
  addresses, or the committer's own configured email aborts the export. Nothing is pushed.
* The snapshot is committed in the public clone as a single commit whose author and committer
  are the GitHub noreply identity. Commit identities are verified before pushing.
* Pushes are fast-forward only (never forced).
* The public side is treated as untrusted: before building on public main, every commit on it
  must be one of this tool's own snapshots (noreply identity, snapshot subject). Anything else
  (a web edit, a collaborator push) stops the export for the owner to inspect. Git hooks are
  disabled for every command run in the public clone, and no public content is ever read back
  into the private repository or any agent.

Usage:
  python3 -I tools/release/export_public.py --private REPO --public CLONE [--ref origin/main]
         [--mode push|pr|dry-run]
"""
from __future__ import annotations

import argparse
import datetime as dt
import io
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

NOREPLY_NAME = "flackjap"
NOREPLY_EMAIL = "1690227+flackjap@users.noreply.github.com"
EXCLUDE = (
    "docs/research/steering/",                   # advisor traffic: the only outside-written text
    # Unreleased article candidate (owner, 2026-12-31): on main so it can be reviewed, not public.
    # Remove these three lines only on the owner's explicit approval to publish the article.
    "publication/2026-12/article-release/",
    "sim/lab/article_release/",
    "data/lab/article_release/",
)
NEVER_COMPONENTS = {".github"}                   # workflows/actions/CI: never exported, at any depth
SNAPSHOT_SUBJECT = re.compile(r"^Snapshot of research main [0-9a-f]{12} \(\d{4}-\d{2}-\d{2}\)$")
MERGE_SUBJECT = re.compile(r"^Merge pull request #\d+ from flackjap/sync/[0-9-]+-[0-9a-f]{7}$")
SAFE_GIT = ("-c", "core.hooksPath=/dev/null", "-c", "commit.gpgsign=false", "-c", "core.fsmonitor=false")
BLOCK = {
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
    "email": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}\b",
}
SAFE_EMAIL = re.compile(r"(noreply@anthropic\.com|^noreply@github\.com|@users\.noreply\.github\.com|gutlab@localhost|"
                        r"^git@github\.com$|@example\.(com|org))$")
SNAPSHOT_NOTE = """# Public snapshot

This repository is a **public, history-free snapshot** of the project's private research
repository. Each commit is one snapshot of the research `main` branch; the source commit is
named in the commit message.

* Research records are **provisional** unless the claims register says otherwise.
* Links to `github.com/flackjap/the-grand-unifying-theory` (issues, PRs, branches) point to the
  private research repository and are not publicly accessible.
* Licensing: see `LICENSE` (CC0 1.0) and `NOTICE.md` for exceptions.
"""


def sh(*a, cwd=None, env=None, check=True) -> str:
    r = subprocess.run(a, cwd=cwd, env=env, capture_output=True, text=True)
    if check and r.returncode:
        sys.exit(f"command failed: {' '.join(a[:4])}: {r.stderr.strip()[:300]}")
    return r.stdout.strip()


def own_emails() -> set[str]:
    """The machine's configured personal emails: never allowed anywhere in the snapshot."""
    out = set()
    for scope in ("--global", "--system"):
        v = subprocess.run(["git", "config", scope, "--get", "user.email"], capture_output=True, text=True).stdout.strip()
        if v and not SAFE_EMAIL.search(v):
            out.add(v.lower())
    return out


def scan_tree(root: Path) -> list[str]:
    rx = {k: re.compile(v) for k, v in BLOCK.items()}
    personal = own_emails()
    problems = []
    for p in sorted(root.rglob("*")):
        if not p.is_file() or p.is_symlink():
            continue
        rel = p.relative_to(root).as_posix()
        data = p.read_bytes()
        text = data.decode("utf-8", errors="replace")
        low = text.lower()
        for e in personal:
            if e in low:
                problems.append(f"{rel}: contains the configured personal email")
        for name, r in rx.items():
            for m in r.finditer(text):
                v = m.group(0)
                if name == "email":
                    if SAFE_EMAIL.search(v):
                        continue
                    # code false positives such as `x@np.linalg` / `T@vec.py`: require a real TLD-ish host
                    if not re.search(r"\.(com|org|net|io|edu|gov|me|dev|ai|rs|de|uk|eu)$", v, re.I):
                        continue
                problems.append(f"{rel}: {name} ({v[:4]}…)")
    return problems


def export(private: Path, ref: str) -> tuple[Path, str]:
    sha = sh("git", "rev-parse", ref, cwd=private)
    tmp = Path(tempfile.mkdtemp(prefix="public-export-"))
    data = subprocess.run(["git", "archive", "--format=tar", sha], cwd=private, check=True, capture_output=True).stdout
    with tarfile.open(fileobj=io.BytesIO(data)) as tf:
        for m in tf.getmembers():
            if m.issym() or m.islnk() or (m.name + "/").startswith(EXCLUDE) \
                    or NEVER_COMPONENTS & set(Path(m.name).parts):
                continue
            tf.extract(m, tmp, filter="data")
    (tmp / "PUBLIC_SNAPSHOT.md").write_text(SNAPSHOT_NOTE)
    return tmp, sha


def pub_git(pub: Path, *a, env=None, check=True) -> str:
    """git in the public clone, with hooks/fsmonitor disabled (the public side is untrusted)."""
    return sh("git", *SAFE_GIT, *a, cwd=pub, env=env, check=check)


def public_history_problems(pub: Path, ref: str) -> list[str]:
    """Every commit on public main must be one of this tool's snapshots (or a GitHub merge of a sync PR)."""
    bad = []
    for line in pub_git(pub, "log", "--format=%H%x00%ae%x00%ce%x00%s", ref).splitlines():
        h, ae, ce, subj = line.split("\0", 3)
        ok = ae == NOREPLY_EMAIL and (
            (ce == NOREPLY_EMAIL and SNAPSHOT_SUBJECT.match(subj))
            or (ce == "noreply@github.com" and MERGE_SUBJECT.match(subj)))
        if not ok:
            bad.append(f"{h[:12]} ({subj[:60]!r})")
    return bad


def sync_worktree(src: Path, clone: Path):
    for p in clone.iterdir():
        if p.name == ".git":
            continue
        shutil.rmtree(p) if p.is_dir() and not p.is_symlink() else p.unlink()
    for p in src.iterdir():
        dest = clone / p.name
        shutil.copytree(p, dest, symlinks=False) if p.is_dir() else shutil.copy2(p, dest)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--private", required=True, type=Path)
    ap.add_argument("--public", required=True, type=Path)
    ap.add_argument("--ref", default="origin/main")
    ap.add_argument("--mode", choices=["push", "pr", "dry-run"], default="dry-run")
    a = ap.parse_args()

    sh("git", "fetch", "-q", "origin", "main", cwd=a.private)
    tree, sha = export(a.private, a.ref)
    problems = scan_tree(tree)
    if problems:
        print("EXPORT BLOCKED by scan:\n  " + "\n  ".join(problems[:50]))
        shutil.rmtree(tree)
        return 1
    print(f"scan clean: {sum(1 for p in tree.rglob('*') if p.is_file())} files from {sha[:12]}")
    if a.mode == "dry-run":
        print(f"dry run: tree at {tree}")
        return 0

    pub = a.public
    pub_git(pub, "fetch", "-q", "origin", "+refs/heads/main:refs/remotes/origin/main", check=False)
    empty = pub_git(pub, "rev-parse", "--verify", "-q", "refs/remotes/origin/main", check=False) == ""
    if not empty:
        bad = public_history_problems(pub, "refs/remotes/origin/main")
        if bad:
            shutil.rmtree(tree)
            print("EXPORT BLOCKED: public main has commits not made by this exporter:\n  " + "\n  ".join(bad[:20]))
            return 1
        pub_git(pub, "checkout", "-q", "-f", "-B", "main", "refs/remotes/origin/main")
    branch = "main"
    if a.mode == "pr" and not empty:
        branch = f"sync/{dt.date.today().isoformat()}-{sha[:7]}"
        pub_git(pub, "checkout", "-q", "-B", branch)
    sync_worktree(tree, pub)
    shutil.rmtree(tree)
    leaked = [p for p in pub.rglob("*") if ".git" not in p.relative_to(pub).parts[:1]
              and NEVER_COMPONENTS & set(p.relative_to(pub).parts)]
    if leaked:
        sys.exit(f"refusing to commit: excluded path present: {leaked[0].relative_to(pub)}")
    pub_git(pub, "add", "-A")
    if pub_git(pub, "status", "--porcelain", check=False) == "":
        print("no changes since the last snapshot")
        return 0
    env = dict(os.environ, GIT_AUTHOR_NAME=NOREPLY_NAME, GIT_AUTHOR_EMAIL=NOREPLY_EMAIL,
               GIT_COMMITTER_NAME=NOREPLY_NAME, GIT_COMMITTER_EMAIL=NOREPLY_EMAIL)
    pub_git(pub, "commit", "-q", "--no-verify", "-m",
            f"Snapshot of research main {sha[:12]} ({dt.date.today().isoformat()})", env=env)
    bad = public_history_problems(pub, "HEAD")
    if bad:
        sys.exit("refusing to push: a commit is not a noreply snapshot: " + ", ".join(bad[:5]))
    if branch == "main":
        pub_git(pub, "push", "-q", "origin", "HEAD:refs/heads/main")   # fast-forward only
        print(f"pushed snapshot of {sha[:12]} to public main")
    else:
        pub_git(pub, "push", "-q", "-u", "origin", branch)
        url = sh("gh", "pr", "create", "--base", "main", "--head", branch, "--title",
                 f"Snapshot of research main {sha[:12]}", "--body",
                 "Automated history-free snapshot of the private research repository's main (scan clean).", cwd=pub)
        print(f"opened {url}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
