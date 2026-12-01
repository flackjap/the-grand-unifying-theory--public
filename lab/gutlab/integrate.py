"""Repository integration: branch, exact-commit verification, PR, and the delegated-merge
gate. Runs only as deterministic runner code in the protected-free integration clone."""

from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys
import tarfile
import io
from pathlib import Path

from . import paths, sandbox, workspace
from .policy import Policy
from .workspace import git

CHECK_SUMMARY = re.compile(r"(SUMMARY: .*|REPLAY REGRESSION CHECKS: \d+ passed, \d+ failed|BOUNDARY SELF-TEST SUMMARY: .*|"
                           r"VERIFIED OK .*?:|NEGATIVE CONTROL PASS \(optimize=\d\)|\[PASS\] --self-test-fail.*)")


# Measured 2026-11-30 in the verification sandbox (OD-001): replay-check's silent `--check` step takes
# 300 s at normal priority and 1124 s under launchd's Background throttling (taskpolicy -b); verify
# and stage0-verify take <20 s either way. 3600 s is 12x / 3.2x headroom. The old 900 s stall rule
# SIGTERMed the silent step (exit -15). No check is skipped or shortened.
VERIFY_TIMEOUT_S = 3600


# Local-only commits (verification merge candidates) use the lab identity.
LAB_GIT_ENV = {"GIT_AUTHOR_NAME": "gutlab", "GIT_AUTHOR_EMAIL": "gutlab@localhost",
               "GIT_COMMITTER_NAME": "gutlab", "GIT_COMMITTER_EMAIL": "gutlab@localhost"}
# Pushed task commits use the owner's GitHub noreply identity (owner instruction 2026-12-01), never
# the owner's global git config: GitHub's email privacy rule rejects pushes that carry the private
# address (GH007). Provenance (author agent, reviewer, run) is in the commit trailers.
DEFAULT_COMMIT_NAME = "flackjap"
DEFAULT_COMMIT_EMAIL = "1690227+flackjap@users.noreply.github.com"
NOREPLY_EMAIL = re.compile(r"^(\d+\+)?[A-Za-z0-9-]+@users\.noreply\.github\.com$")


def commit_env(cfg: dict) -> dict:
    """Identity for task commits pushed to GitHub. Fails closed unless it is a GitHub noreply address."""
    g = cfg.get("git") or {}
    name = g.get("commit_name") or DEFAULT_COMMIT_NAME
    email = g.get("commit_email") or DEFAULT_COMMIT_EMAIL
    if not NOREPLY_EMAIL.match(email):
        raise RuntimeError(f"[git] commit_email must be a GitHub noreply address, got {email!r}")
    return {"GIT_AUTHOR_NAME": name, "GIT_AUTHOR_EMAIL": email,
            "GIT_COMMITTER_NAME": name, "GIT_COMMITTER_EMAIL": email}


class VerificationInterrupted(RuntimeError):
    """A check was killed by the timeout: an infrastructure problem, not evidence against the work."""


def pinned_python(cfg: dict) -> Path:
    """The interpreter every `python3` in a verification resolves to.

    `[verify] python` in config.toml, else the interpreter running the runner (launchd starts it
    by full path, e.g. /opt/homebrew/opt/python@3.14/bin/python3.14). This keeps a Homebrew
    upgrade of the unversioned `python3` from silently changing the toolchain of a verification."""
    p = (cfg.get("verify") or {}).get("python") or sys.executable
    return Path(p).expanduser()


def _python_shim(dest: Path, py: Path) -> Path:
    """A bin dir, first on PATH, whose python3/python are the pinned interpreter."""
    d = dest / ".lab" / "pybin"
    d.mkdir(parents=True, exist_ok=True)
    for name in ("python3", "python"):
        (d / name).unlink(missing_ok=True)
        (d / name).symlink_to(py)
    return d


def verify_commit(sha: str, run_id: str, cfg: dict) -> dict:
    """Run the AGENTS.md checks on a clean export of exactly `sha`, sandboxed, no network."""
    dest = paths.RUNS / run_id / f"verify-{sha[:12]}"
    if dest.exists():
        subprocess.run(["rm", "-rf", str(dest)], check=True)
    dest.mkdir(parents=True)
    data = subprocess.run(["git", "archive", "--format=tar", sha], cwd=paths.INTEGRATION, check=True,
                          capture_output=True).stdout
    with tarfile.open(fileobj=io.BytesIO(data)) as tf:
        tf.extractall(dest, filter="data")
    results, ok = [], True
    py = pinned_python(cfg)
    expected_py = subprocess.run([str(py), "--version"], capture_output=True, text=True).stdout.strip()
    env = sandbox.worker_env(dest / ".lab" / "home", dest, None, [str(_python_shim(dest, py))])
    (dest / ".lab" / "home").mkdir(parents=True, exist_ok=True)
    # The toolchain as the checks see it: same PATH, same sandbox.
    probe = sandbox.run_sandboxed(["sh", "-c", "c++ --version | head -1; python3 --version"], cwd=dest, env=env,
                                  sb_profile=sandbox.profile(dest, None, None),
                                  log_dir=dest.parent / f"verify-{sha[:12]}-logs" / "toolchain", timeout_s=120, stall_s=120)
    tool = [ln.strip() for ln in probe.stdout_path.read_text(errors="replace").splitlines() if ln.strip()]
    if not expected_py or expected_py not in tool:
        # Fail closed: never verify with an interpreter other than the pinned one.
        return {"sha": sha, "ok": False, "toolchain": tool,
                "results": [{"check": "pinned python", "exit_code": 1, "passed": False, "seconds": 0, "killed": False,
                             "summary": [f"expected {expected_py or 'a working ' + str(py)}, sandbox has {tool}"]}]}
    for check in cfg_checks(cfg):
        log_dir = dest.parent / f"verify-{sha[:12]}-logs" / check.replace(" ", "_")
        rr = sandbox.run_sandboxed(check.split(), cwd=dest, env=env,
                                   sb_profile=sandbox.profile(dest, None, None), log_dir=log_dir,
                                   timeout_s=VERIFY_TIMEOUT_S, stall_s=VERIFY_TIMEOUT_S)  # checks may be silent for minutes
        out = rr.stdout_path.read_text(errors="replace") + rr.stderr_path.read_text(errors="replace")
        lines = sorted(set(m.group(0).strip() for m in CHECK_SUMMARY.finditer(out)), key=out.find)
        passed = rr.exit_code == 0 and not rr.timed_out
        ok &= passed
        results.append({"check": check, "exit_code": rr.exit_code, "passed": passed, "summary": lines[-8:],
                        "seconds": round(rr.seconds), "killed": bool(rr.timed_out or rr.stalled)})
    return {"sha": sha, "ok": ok, "results": results, "toolchain": tool}


def cfg_checks(cfg: dict) -> list[str]:
    return ["make verify", "make replay-check", "make stage0-verify"]


def _render_verify(v: dict) -> str:
    lines = [f"Head `{v['sha']}`; clean sandboxed export (no network); toolchain: {', '.join(v['toolchain'])}"]
    for r in v["results"]:
        lines.append(f"- `{r['check']}`: exit {r['exit_code']} ({r['seconds']} s)")
        lines += [f"  - {s}" for s in r["summary"]]
    return "\n".join(lines)


def open_pr(policy: Policy, cfg: dict, task: dict, patch: str, run_id: str) -> dict:
    repo = paths.INTEGRATION
    workspace.fetch(policy, ["refs/heads/main"])
    base = git("rev-parse", "refs/remotes/origin/main", cwd=repo)
    branch = f"{policy.data['git']['branch_prefix']}{task['id']}"
    git("switch", "-q", "--discard-changes", "-C", branch, base, cwd=repo)
    try:
        p = subprocess.run(["git", "apply", "--index", "-"], cwd=repo, input=patch, text=True, capture_output=True)
        if p.returncode != 0:
            raise RuntimeError(f"patch does not apply to origin/main {base[:12]}: {p.stderr[:300]}")
        spec, res, rv = task["spec"], task["result"] or {}, task["review"] or {}
        msg = (f"[lab][{spec['track']}] {spec['title']}\n\n{res.get('summary', '')[:1500]}\n\n"
               f"Lab-Task: {task['id']}\nLab-Author: {task['author']}\n"
               f"Lab-Reviewer: {rv.get('_reviewer')} ({rv.get('_independence')}), verdict {rv.get('verdict')}\n"
               f"Lab-Run: {run_id}\n")
        if task["author"] == "claude" or rv.get("_reviewer") == "claude":
            msg += "\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n"
        body_probe = pr_body(task, {"sha": "-", "toolchain": [], "results": []}, base)
        for blob in (msg, body_probe):   # scan BEFORE anything is committed or pushed (R1)
            if workspace.secret_hits(blob) or workspace.protected_hits(blob):
                raise RuntimeError("commit/PR text failed secret/protected scan")
        git("commit", "-q", "--no-verify", "-m", msg, cwd=repo, env=dict(os.environ, **commit_env(cfg)))
        sha = git("rev-parse", "HEAD", cwd=repo)
        v = verify_commit(sha, run_id, cfg)
        (paths.RUNS / run_id / f"verify-{sha[:12]}.json").write_text(json.dumps(v, indent=1))
        if not v["ok"]:
            if any(r.get("killed") for r in v["results"]) and all(r["passed"] or r.get("killed") for r in v["results"]):
                raise VerificationInterrupted("verification interrupted (timeout) on exact head: " +
                                              "; ".join(f"{r['check']}={r['exit_code']}" for r in v["results"]))
            raise RuntimeError("local verification failed on exact head: " +
                               "; ".join(f"{r['check']}={r['exit_code']}" for r in v["results"]))
        git("push", "-q", "origin", f"{sha}:refs/heads/{branch}", cwd=repo)
        body = pr_body(task, v, base)
        for blob in (body, msg):
            if workspace.secret_hits(blob) or workspace.protected_hits(blob):
                raise RuntimeError("PR text failed secret/protected scan")
        url = subprocess.run(["gh", "pr", "create", "--base", "main", "--head", branch, "--title",
                              f"[lab][{spec['track']}] {spec['title']}"[:240], "--body", body],
                             cwd=repo, capture_output=True, text=True, check=True).stdout.strip().splitlines()[-1]
        return {"branch": branch, "sha": sha, "base": base, "pr_url": url, "verify": v,
                "verify_summary": "PASS", "patch_sha": hashlib.sha256(patch.encode()).hexdigest()}
    finally:
        git("switch", "-q", "--discard-changes", "--detach", "refs/remotes/origin/main", cwd=repo, check=False)


def pr_body(task: dict, v: dict, base: str) -> str:
    spec, res, rv = task["spec"], task["result"] or {}, task["review"] or {}
    claims = "\n".join(f"- **{c['kind']}** ({c['confidence']}): {c['statement']} — *scope:* {c['scope']}"
                       for c in res.get("claims", [])[:25]) or "- (none)"
    neg = "\n".join(f"- {n}" for n in res.get("negative_results", [])) or "- (none)"
    finds = "\n".join(f"- [{f['severity']}] {f['finding']} → {f['requested_action']}"
                      for f in rv.get("findings", [])[:25]) or "- (none)"
    return f"""Automated research-lab PR (provisional research record — **not** a validated discovery).

**Task** `{task['id']}` · track {spec['track']} · Beads `{task.get('beads_id') or '-'}`
**Question:** {spec['question']}
**Author:** {task['author']} · **Reviewer:** {rv.get('_reviewer')} — {rv.get('_independence')} · verdict **{rv.get('verdict')}**
**Base:** `{base}`

## Summary
{res.get('summary', '')}

## Claims (classified)
{claims}

## Negative results
{neg}

## Review findings
{finds}

Independence note: {rv.get('independence_note', '')}

## Local verification (AGENTS.md)
{_render_verify(v)}

🤖 Generated with [Claude Code](https://claude.com/claude-code)
"""


# ---------------------------------------------------------------------------
# Delegated merge gate
# ---------------------------------------------------------------------------

def merge_eligibility(policy: Policy, task: dict, info: dict, changed: list[str],
                      pr: dict, main_now: str) -> list[str]:
    """Pure function: returns the list of reasons the PR is NOT eligible (empty = eligible)."""
    why = []
    if not policy.authority("delegated_merge"):
        why.append("delegated merge not activated by owner")
    if task["spec"]["integration"] != "pr":
        why.append("task did not request integration")
    for n in changed:
        if not policy.merge_eligible_path(n):
            why.append(f"path not merge-eligible: {n}")
    rv = task.get("review") or {}
    if rv.get("verdict") != "accept":
        why.append("no accepting independent review")
    if any(f.get("severity") in ("critical", "major") for f in rv.get("findings", [])):
        why.append("unresolved critical/major review finding")
    if rv.get("_reviewer") is None:
        why.append("no reviewer recorded")
    needs_x = task["spec"].get("requires_cross_provider_review") or any(policy.needs_cross_provider(n) for n in changed)
    if needs_x and rv.get("_independence") != "cross-provider":
        why.append("cross-provider review required")
    if not info.get("verify", {}).get("ok"):
        why.append("verification not passed on exact head")
    if pr.get("state") != "OPEN":
        why.append(f"PR state {pr.get('state')}")
    if pr.get("headRefOid") != info["sha"]:
        why.append("PR head moved since verification (stale head)")
    if pr.get("isDraft"):
        why.append("PR is draft")
    if pr.get("baseRefName") != "main":
        why.append(f"PR base is {pr.get('baseRefName')!r}, not main")
    if info.get("branch") and pr.get("headRefName") != info["branch"]:
        why.append("PR head branch does not match the lab branch")
    if task.get("patch_sha") and info.get("patch_sha") and task["patch_sha"] != info["patch_sha"]:
        why.append("integrated patch differs from the reviewed patch")
    if main_now not in (info["base"], info.get("verified_main")):
        why.append("main moved since verification; re-verify required")
    return why


# main may move because of the advisor exchange alone (steering files, daily reports); those paths
# cannot affect any check, so they do not invalidate a verification.
EXCHANGE_PATHS = ("docs/research/steering/", "docs/research/daily-reports/", "docs/research/OWNER_DECISIONS.md",
                  "docs/research/owner-decisions.json")


def refresh_verification(policy: Policy, cfg: dict, info: dict, main_now: str, run_id: str) -> str:
    """If main moved since verification, decide whether the verification still holds. Sets
    info['verified_main'] when it does. Returns a short note."""
    repo = paths.INTEGRATION
    if main_now == info["base"]:
        return "main unchanged"
    moved = git("diff", "--name-only", f"{info['base']}..{main_now}", cwd=repo).splitlines()
    if all(p.startswith(EXCHANGE_PATHS) for p in moved):
        info["verified_main"] = main_now
        return "main moved only in advisor-exchange paths"
    # Re-verify the exact merge result GitHub would create.
    r = subprocess.run(["git", "merge-tree", "--write-tree", main_now, info["sha"]], cwd=repo,
                       capture_output=True, text=True)
    if r.returncode != 0:
        return "merge with current main conflicts"
    tree = r.stdout.split()[0]
    cand = git("commit-tree", tree, "-p", main_now, "-p", info["sha"], "-m", "lab: merge candidate (verification only)",
               cwd=repo, env=dict(os.environ, **LAB_GIT_ENV))
    v = verify_commit(cand, run_id, cfg)
    if not v["ok"]:
        return f"checks fail on the merge with current main ({cand[:12]})"
    info["verified_main"] = main_now
    info["merge_verify"] = {"candidate": cand, "results": v["results"]}
    return f"re-verified merge result {cand[:12]} on main {main_now[:12]}"


def pr_state(pr_url: str) -> str:
    out = subprocess.run(["gh", "pr", "view", pr_url, "--json", "state", "--jq", ".state"],
                         cwd=paths.INTEGRATION, capture_output=True, text=True, check=True).stdout
    return out.strip()


def merge_if_eligible(policy: Policy, cfg: dict, task: dict, info: dict, run_id: str = "merge") -> tuple[bool, str]:
    repo = paths.INTEGRATION
    workspace.fetch(policy, ["refs/heads/main"])
    main_now = git("rev-parse", "refs/remotes/origin/main", cwd=repo)
    note = refresh_verification(policy, cfg, info, main_now, run_id) if policy.authority("delegated_merge") else ""
    changed = git("diff", "--name-only", f"{info['base']}..{info['sha']}", cwd=repo).splitlines()
    pr = json.loads(subprocess.run(["gh", "pr", "view", info["pr_url"], "--json",
                                    "state,headRefOid,isDraft,baseRefName,headRefName"],
                                   cwd=repo, capture_output=True, text=True, check=True).stdout)
    why = merge_eligibility(policy, task, info, changed, pr, main_now)
    if why:
        return False, "; ".join(why) + (f" ({note})" if note else "")
    r = subprocess.run(["gh", "pr", "merge", info["pr_url"], "--merge", "--match-head-commit", info["sha"]],
                       cwd=repo, capture_output=True, text=True)
    if r.returncode != 0:
        return False, f"gh merge refused: {r.stderr.strip()[:200]}"
    workspace.fetch(policy, ["refs/heads/main"])
    merged = git("rev-parse", "refs/remotes/origin/main", cwd=repo)
    subprocess.run(["gh", "pr", "comment", info["pr_url"], "--body",
                    f"Merged under delegated authority (policy sha `{policy.sha[:16]}`), merge commit `{merged}`. "
                    f"Freshness: {note}."],
                   cwd=repo, capture_output=True)
    return True, f"as {merged[:12]}"
