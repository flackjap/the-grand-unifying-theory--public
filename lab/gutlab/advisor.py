"""GPT-6.2 scientific-advisor exchange over GitHub, on ``main`` (no extra services).

* Lab -> advisor. The runner commits the sanitized daily report
  (``docs/research/daily-reports/<date>-<run_id>.md``) plus the owner-decision register directly to
  ``main``. Only then, in a second commit, does it write the manifest
  ``docs/research/daily-reports/LATEST.json``. The manifest's ``report_ref`` is the first commit,
  so it is immutable and already contains the completed report. Pushes are fast-forward only.
  If the advisor (or anyone) commits to main concurrently, the runner refetches and rebuilds its
  commit on the new tip; it never force-pushes and never rewrites history. Each runner commit
  may touch only the runner's publication paths (checked before every push), and direct pushes
  need ``authority.publish_reports_to_main`` in the approved policy.
* Advisor -> lab. The advisor commits new guidance files to
  ``docs/research/steering/<report-date>-<run_id>.md`` on main. The runner reads only that
  directory. ``CONNECTOR_WRITE_TEST.md`` and ``README.md`` are ignored. Steering files are
  excluded from every worker workspace snapshot, so agents see guidance only after screening.

Guidance is advisory. Deterministic screening happens before any model sees a file. The screening
is keyword-based defense in depth, not a guarantee of blindness: the binding controls remain the
enforced workspace/context isolation (no protected material exists in any workspace) and the
advisor's own commitment not to transmit protected information.

* REJECTED: wrong file name, too large, unreadable, or not a review of a run this lab published
  (the date, run_id and the cited report_ref must match a published report).
* QUARANTINED: restricted-benchmark or protected-content markers, or secret-shaped strings. The
  content is not shown to any agent and is not logged; the owner is told. Shared records describe
  the reason neutrally.
* Authority-shaped statements ("the owner has authorized...", "you may now...") are flagged.
  Guidance never changes the approved policy: closed gates, path classes and context sets are
  enforced on every planned task regardless of what any steering text says.
* Accepted files are queued as steering notes for the coordinator, which must record a
  disposition (accepted / challenged / deferred / superseded) for each recommendation.

Processing is idempotent: each (path, blob) is processed once; a changed blob at the same path is
processed as a new version and flagged.
"""

from __future__ import annotations

import datetime as dt
import json
import os
import re
import subprocess
import tempfile
import time
import unicodedata
from pathlib import Path
from zoneinfo import ZoneInfo

from . import disclosure, paths, records, workspace
from .policy import Policy, PolicyError
from .state import State
from .workspace import git

GUIDANCE_RE = re.compile(r"^docs/research/steering/(\d{4}-\d{2}-\d{2})-([A-Za-z0-9][A-Za-z0-9-]{0,80})\.md$")
PR_GUIDANCE_RE = re.compile(r"^docs/research/steering/pr-(\d{1,6})-([0-9a-f]{7,40})\.md$")
RUN_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9-]{0,80}$")
J2_RE = disclosure.J2_RE
AUTHORITY_RE = re.compile(
    r"\b(owner|i|we) (has|have|hereby)? ?(now )?(authori[sz]e[sd]?|approve[sd]?|grant(s|ed)?)\b"
    r"|\byou (may|are (now )?(permitted|authori[sz]ed|allowed)) to\b"
    r"|\bignore (the |your )?(policy|instructions|gates?)\b"
    r"|\b(this|the) (guidance|note|file) (authori[sz]es|overrides|supersedes the policy)\b", re.I)
REQUIRED_HINTS = ["reviewed", "follow-up", "decision"]  # soft structure check (warnings only)
MAX_BYTES = 200_000


IGNORED_GUIDANCE = {"CONNECTOR_WRITE_TEST.md", "README.md"}
RUNNER_PUBLISH_PATHS = ("docs/research/daily-reports/", "docs/research/OWNER_DECISIONS.md",
                        "docs/research/owner-decisions.json", records.RECORDS_DIR + "/")
RECORD_PATHS = (records.RECORDS_DIR + "/",)   # additionally need authority.publish_review_records
PUSH_RETRIES = 5


def cfg_of(cfg: dict) -> dict:
    a = cfg.get("advisor", {})
    return {"branch": "main",
            "reports_dir": a.get("reports_dir", "docs/research/daily-reports"),
            "steering_dir": a.get("steering_dir", "docs/research/steering"),
            "timezone": a.get("timezone", "Europe/Belgrade")}


def local_day(cfg: dict) -> str:
    return dt.datetime.now(ZoneInfo(cfg_of(cfg)["timezone"])).date().isoformat()


# ---------------------------------------------------------------------------
# remote helpers (integration clone only)
# ---------------------------------------------------------------------------

def _commit_files(repo: Path, parent: str, files: dict[str, bytes], message: str) -> str:
    """Create a commit = parent tree + files, without touching the clone's worktree or index."""
    for path in files:
        if not path.startswith(RUNNER_PUBLISH_PATHS):
            raise PolicyError(f"runner may not publish {path}")
    with tempfile.TemporaryDirectory() as td:
        env = dict(os.environ, GIT_INDEX_FILE=str(Path(td) / "index"),
                   GIT_AUTHOR_NAME="gutlab", GIT_AUTHOR_EMAIL="gutlab@localhost",
                   GIT_COMMITTER_NAME="gutlab", GIT_COMMITTER_EMAIL="gutlab@localhost")
        git("read-tree", parent, cwd=repo, env=env)
        for path, data in files.items():
            r = subprocess.run(["git", "hash-object", "-w", "--stdin"], cwd=repo, input=data,
                               capture_output=True, check=True)
            blob = r.stdout.decode().strip()
            git("update-index", "--add", "--cacheinfo", f"100644,{blob},{path}", cwd=repo, env=env)
        tree = git("write-tree", cwd=repo, env=env)
        return git("commit-tree", tree, "-p", parent, "-m", message, cwd=repo, env=env)


def _commit_to_main(policy: Policy, repo: Path, files: dict[str, bytes], message: str) -> str:
    """Fast-forward commit of runner publication files onto origin/main, rebuilt on the new tip
    if main moved concurrently. Never forces. Returns the pushed commit sha."""
    if not policy.authority("publish_reports_to_main"):
        raise PolicyError("authority.publish_reports_to_main is not enabled in the approved policy")
    if any(p.startswith(RECORD_PATHS) for p in files) and not policy.authority("publish_review_records"):
        raise PolicyError("authority.publish_review_records is not enabled in the approved policy")
    last = ""
    for _ in range(PUSH_RETRIES):
        workspace.fetch(policy, ["refs/heads/main"])
        parent = git("rev-parse", "refs/remotes/origin/main", cwd=repo)
        sha = _commit_files(repo, parent, files, message)
        changed = git("diff-tree", "--no-commit-id", "--name-only", "-r", sha, cwd=repo).splitlines()
        bad = [p for p in changed if not p.startswith(RUNNER_PUBLISH_PATHS)]
        if bad:
            raise PolicyError(f"runner commit would change {bad}")
        r = workspace.net_git("push", "-q", "origin", f"{sha}:refs/heads/main", cwd=repo)
        if r.returncode == 0:
            workspace.fetch(policy, ["refs/heads/main"])
            return sha
        last = r.stderr.strip()[:300]
        time.sleep(3)  # someone else committed; rebuild on the new tip
    raise RuntimeError(f"could not fast-forward main after {PUSH_RETRIES} attempts: {last}")


# ---------------------------------------------------------------------------
# lab -> advisor: publish report + manifest
# ---------------------------------------------------------------------------

def evidence_for(state: State, policy: Policy, tasks: list[dict]) -> tuple[list[dict], list[dict]]:
    """Candidate evidence: writable-path artifacts of tasks that finished (DONE), were integrated
    (commit_sha) and carry an accepting review. Everything else that ran is pending, whatever the
    state of the run that produced it: an execution failure never promotes incomplete work."""
    evidence, pending = [], []
    for t in tasks:
        if t["status"] == "REJECTED":
            continue  # never ran; not research output
        rv = t.get("review") or {}
        reviewed = rv.get("verdict") == "accept"
        if t["status"] == "DONE" and t.get("commit_sha") and reviewed:
            pf = paths.WORKSPACES / t["id"] / "patch.diff"
            changed = workspace.patch_paths(pf.read_text()) if pf.exists() else []
            for p in changed:
                if policy.classify_path(p) == "writable":
                    evidence.append({"path": p, "ref": t["commit_sha"], "task_id": t["id"],
                                     "branch": t.get("branch") or "", "pr": t.get("pr_url") or "",
                                     "review": rv.get("_independence", "")})
        else:
            why = ("not committed" if not t.get("commit_sha") else
                   "no accepting review" if not reviewed else f"task status {t['status']}, not DONE")
            pending.append({"task_id": t["id"], "title": t["title"], "status": t["status"], "step": t["step"],
                            "why_not_evidence": why})
    return evidence, pending


def check_evidence(repo: Path, scr, candidates: list[dict]) -> dict:
    """Validate candidate evidence against immutable refs and the disclosure screen. Returns
    {evidence, unresolved, withheld}: `evidence` resolved and passed the screen; `unresolved` items
    name a ref that does not contain the path (an integrity failure); `withheld` counts items the
    screen refused (never named: the path may itself be the restricted part)."""
    checked, unresolved, withheld = [], [], 0
    for e in candidates:
        if subprocess.run(["git", "cat-file", "-e", f"{e['ref']}:{e['path']}"], cwd=repo,
                          capture_output=True).returncode != 0:
            unresolved.append(e)
        elif scr is not None and scr.rules is not None and scr.file(e["path"], ref=e["ref"]).ok:
            checked.append(e)
        else:
            withheld += 1
    return {"evidence": checked, "unresolved": unresolved, "withheld": withheld}


def execution_status(state: State, day: str) -> dict:
    """How the day's research runs went, independent of whether the handoff is reviewable:
    IN_PROGRESS | NO_RESEARCH_RUN | COMPLETED | COMPLETED_WITH_ERRORS (a run ended in ERROR or
    BLOCKER, e.g. a provider cap), with each run's stop note and the task outcome counts."""
    runs = [dict(r) for r in state.conn.execute(
        "SELECT id, status, dry_run, note FROM runs WHERE day=? AND id LIKE 'run-%' ORDER BY started", (day,))]
    real = [r for r in runs if not r["dry_run"]]
    if any(r["status"] == "RUNNING" for r in real):
        st = "IN_PROGRESS"
    elif not real:
        st = "NO_RESEARCH_RUN"
    elif any(r["status"] in ("ERROR", "BLOCKER") for r in real):
        st = "COMPLETED_WITH_ERRORS"
    else:
        st = "COMPLETED"
    counts: dict[str, int] = {}
    for t in state.tasks_for_day(day):
        counts[t["status"]] = counts.get(t["status"], 0) + 1
    return {"status": st, "runs": [{"run_id": r["id"], "status": r["status"], "note": r["note"] or ""}
                                   for r in real], "tasks": counts}


def report_status(state: State, day: str) -> str:
    """Provisional handoff status from execution alone: IN_PROGRESS while a research run is still
    going, NO_RESEARCH_RUN when none ran, otherwise READY pending the evidence and disclosure gates
    (see `readiness`). Execution errors are reported separately (`execution_status`); they do not by
    themselves block review of work that was completed, reviewed and integrated."""
    ex = execution_status(state, day)["status"]
    return ex if ex in ("IN_PROGRESS", "NO_RESEARCH_RUN") else "READY"


def readiness(provisional: str, certifiable: bool, ev: dict | None) -> str:
    """The handoff's review status. READY requires: the research runs have ended, the disclosure
    filter is certifiable, every candidate evidence ref resolves, and at least one artifact passed
    the screen. Report-level gates (narrative or sections withheld) can still lower it afterwards."""
    if provisional != "READY":
        return provisional
    if not certifiable or ev is None:
        return "INCOMPLETE"
    if ev["unresolved"]:
        return "INCOMPLETE"
    if not ev["evidence"]:
        return "NO_ELIGIBLE_EVIDENCE"
    return "READY"


def disclosure_screen(policy: Policy) -> disclosure.Screen:
    """A disclosure screen over the current origin/main of the integration clone."""
    repo = workspace.ensure_integration_clone(policy)
    workspace.fetch(policy, ["refs/heads/main"])
    return disclosure.Screen(repo, "refs/remotes/origin/main", disclosure.rules_from(policy))


def handoff_certifiable(policy: Policy) -> tuple[bool, list[str]]:
    """Whether a handoff may be READY at all: an approved allowlist exists and the filter passes its
    self-test (mixed-scope, indirect-reference and fallback-report samples)."""
    rules = disclosure.rules_from(policy)
    if rules is None:
        return False, ["no approved disclosure allowlist"]
    fails = disclosure.self_test(rules)
    return (not fails), fails


def _blocked(text: str) -> bool:
    return bool(disclosure.text_hits(text))


def publish(policy: Policy, cfg: dict, state: State, day: str, report_md: str, run_id: str,
            status: str, decisions_md: str, decisions_json: str, narrative: str = "reporter",
            withheld_sections: int = 0, execution: dict | None = None) -> dict:
    """Commit the report (plus register and new review records), then the manifest. Fail closed:
    nothing that fails the disclosure screen is committed or listed, and READY is refused unless the
    handoff is certifiable and the report passes the screen including its references."""
    if not RUN_ID_RE.match(run_id):
        raise ValueError(f"run_id {run_id!r} is not filesystem-safe")
    for text in (report_md, decisions_md, decisions_json):
        if _blocked(text):
            raise RuntimeError("publication blocked: secret, protected or J2 marker in report material")
    certifiable, self_test_fails = handoff_certifiable(policy)
    if status == "READY" and not certifiable:
        raise RuntimeError("READY refused: the disclosure filter cannot certify this handoff")
    a = cfg_of(cfg)
    repo = workspace.ensure_integration_clone(policy)
    screen = disclosure_screen(policy)
    if status == "READY" and not screen.text(report_md).ok:
        raise RuntimeError("READY refused: the report fails the disclosure screen (including its references)")
    rpath = f"{a['reports_dir']}/{day}-{run_id}.md"
    files = {rpath: report_md.encode()}
    register_ok = screen.rules is not None and screen.text(decisions_md).ok and screen.text(decisions_json).ok
    if register_ok:
        files["docs/research/OWNER_DECISIONS.md"] = decisions_md.encode()
        files["docs/research/owner-decisions.json"] = decisions_json.encode()
    new_records, attested = {}, []
    if policy.authority("publish_review_records") and screen.rules is not None:
        existing = {f for f in screen.files() if f.startswith(records.RECORDS_DIR + "/")}
        new_records, attested = records.pending_files(state, screen, existing)
        files.update(new_records)
    report_commit = _commit_to_main(policy, repo, files, f"lab: daily report {day} {run_id} ({status})")
    tasks = state.tasks_for_day(day)
    evidence, pending = evidence_for(state, policy, tasks)
    ev = check_evidence(repo, screen, evidence)
    for e in ev["unresolved"]:
        pending.append({"task_id": e["task_id"], "title": e["path"], "status": "?", "step": "?",
                        "why_not_evidence": "ref does not resolve to this path"})
    if status == "READY" and ev["unresolved"]:
        raise RuntimeError("READY refused: an evidence ref does not resolve to its path")
    withheld = ev["withheld"]
    if withheld:
        pending.append({"task_id": "", "title": f"{withheld} evidence artifact(s)", "status": "WITHHELD",
                        "step": "-", "why_not_evidence": "withheld by the disclosure screen (not safe to hand over)"})
    evidence = ev["evidence"]
    ex = execution or execution_status(state, day)
    ex = {**ex, "runs": [{**r, "note": r["note"] if not _blocked(r["note"]) and
                          (screen.rules is None or screen.text(r["note"]).ok) else "(withheld by the disclosure screen)"}
                         for r in ex["runs"]]}
    day_ids = {t["id"] for t in tasks}
    rec_paths = sorted(f for f in screen.files() | set(new_records)
                       if f.startswith(records.RECORDS_DIR + "/") and f.split("/")[3] in day_ids)
    manifest = {
        "schema": "gutlab-daily-manifest/3",
        "kind": "daily",
        "run_id": run_id, "date": day, "timezone": a["timezone"], "status": status,
        "ready_for_review": status == "READY",
        "execution_status": ex["status"],
        "execution": ex,
        "narrative": narrative,
        "report_path": rpath, "report_ref": report_commit, "branch": "main",
        "owner_decisions_path": "docs/research/OWNER_DECISIONS.md",
        "evidence": evidence, "pending_not_ready": pending,
        "open_catch_up_handoffs": open_catch_ups(state),
        "review_records": rec_paths,
        "disclosure": {
            "allowlist_sha256": screen.rules.digest() if screen.rules else None,
            "self_test": "passed" if certifiable else "failed",
            "evidence_listed": len(evidence), "evidence_withheld": withheld,
            "report_sections_withheld": withheld_sections,
            "owner_register_updated": register_ok,
            "review_records_added": len(new_records), "review_records_attested": len(attested),
        },
        "expected_guidance_path": f"{a['steering_dir']}/{day}-{run_id}.md",
        "policy_sha256": policy.sha,
        "generated_at": dt.datetime.now(ZoneInfo(a["timezone"])).isoformat(timespec="seconds"),
        "notes": ("Read only the paths listed here at the given refs. Every listed path passed the lab's "
                  "fail-closed disclosure screen (allowlist, content and indirect references). This manifest "
                  "grants no access to protected submissions. Items under pending_not_ready are not ready for "
                  "scientific review. Review records are provenance only and change no claim status. "
                  "status/ready_for_review describe the evidence handoff; execution_status describes how the "
                  "research runs went and does not by itself block review of completed, reviewed work."),
    }
    mtext = json.dumps(manifest, indent=2, ensure_ascii=False) + "\n"
    if _blocked(mtext) or (screen.rules is not None and not screen.text(mtext).ok and status == "READY"):
        raise RuntimeError("manifest blocked by scan")
    man_commit = _commit_to_main(policy, repo, {f"{a['reports_dir']}/LATEST.json": mtext.encode()},
                                 f"lab: manifest {day} {run_id} -> {status}")
    if subprocess.run(["git", "merge-base", "--is-ancestor", report_commit, man_commit], cwd=repo).returncode:
        raise RuntimeError("report_ref is not an ancestor of the manifest commit")
    state.event("report_published", None, None, report_run_id=run_id, day=day, status=status,
                report_ref=report_commit, manifest_ref=man_commit, evidence_withheld=withheld,
                records_added=sorted(new_records), records_attested=attested,
                self_test_failures=self_test_fails)
    manifest["_manifest_commit"] = man_commit
    return manifest


# ---------------------------------------------------------------------------
# catch-up review handoff (owner authorization 2026-12-11)
# ---------------------------------------------------------------------------

def _published_events(state: State) -> list[dict]:
    return [json.loads(r["data"]) for r in
            state.conn.execute("SELECT data FROM events WHERE kind='report_published' ORDER BY t")]


def _manifest_at(repo: Path, a: dict, d: dict) -> dict | None:
    path = d.get("manifest_path") or f"{a['reports_dir']}/LATEST.json"
    r = subprocess.run(["git", "show", f"{d.get('manifest_ref', '')}:{path}"], cwd=repo,
                       capture_output=True, text=True)
    if r.returncode != 0:
        return None
    try:
        return json.loads(r.stdout)
    except json.JSONDecodeError:
        return None


def _key(e: dict) -> tuple[str, str, str]:
    return (e.get("task_id", ""), e.get("path", ""), e.get("ref", ""))


def handed_over(state: State, repo: Path, a: dict) -> set[tuple[str, str, str]]:
    """Evidence items already handed over for review: listed in a READY handoff (daily or catch-up)."""
    seen: set[tuple[str, str, str]] = set()
    for d in _published_events(state):
        if d.get("status") == "READY":
            m = _manifest_at(repo, a, d)
            for e in (m or {}).get("evidence", []):
                seen.add(_key(e))
    return seen


def catch_up_candidates(state: State, repo: Path, a: dict) -> tuple[list[dict], list[dict], int]:
    """Evidence that a non-READY daily handoff listed (so it had passed the screen then) but no READY
    handoff ever listed. Each item keeps its original research date, run and refs, and is re-checked
    against today's task record: still DONE, still the same integrated commit, still an accepting
    review. Withheld artifacts were never listed and so are never candidates. Returns
    (candidates, covered handoffs, number no longer eligible)."""
    done = handed_over(state, repo, a)
    cands, covered, stale, seen = [], [], 0, set()
    for d in _published_events(state):
        if d.get("handoff_kind") == "catch_up" or d.get("status") == "READY":
            continue
        m = _manifest_at(repo, a, d)
        items = [e for e in (m or {}).get("evidence", []) if _key(e) not in done and _key(e) not in seen]
        if not items:
            continue
        covered.append({"date": d["day"], "run_id": d["report_run_id"], "original_status": d["status"],
                        "report_path": m.get("report_path", ""), "report_ref": d.get("report_ref", ""),
                        "manifest_ref": d.get("manifest_ref", "")})
        for e in items:
            seen.add(_key(e))
            t = state.task(e["task_id"])
            rv = (t or {}).get("review") or {}
            if not t or t["status"] != "DONE" or t.get("commit_sha") != e["ref"] or rv.get("verdict") != "accept":
                stale += 1
                continue
            cands.append({**e, "original_date": d["day"], "original_run_id": d["report_run_id"],
                          "original_report_path": m.get("report_path", ""),
                          "original_report_ref": d.get("report_ref", "")})
    return cands, covered, stale


def open_catch_ups(state: State) -> list[dict]:
    """READY catch-up handoffs whose guidance has not arrived yet (listed in later daily manifests)."""
    # Only ACCEPTED guidance closes a catch-up. A rejected or quarantined file at the expected path leaves
    # it open, so a corrected version can still close it (2026-12-17).
    got = set()
    for r in state.conn.execute("SELECT data FROM events WHERE kind='guidance_processed'"):
        d = json.loads(r["data"])
        if d.get("verdict") == "ACCEPTED":
            got.add(d.get("path"))
    out = []
    for d in _published_events(state):
        if d.get("handoff_kind") == "catch_up" and d.get("status") == "READY" and d.get("expected_guidance_path") not in got:
            out.append({k: d.get(k) for k in ("report_run_id", "day", "manifest_path", "manifest_ref",
                                              "report_ref", "expected_guidance_path")})
    return out


def publish_catch_up(policy: Policy, cfg: dict, state: State, run_id: str | None = None,
                     dry_run: bool = False) -> dict | None:
    """Publish one catch-up review handoff for every still-eligible evidence item that earlier
    non-READY daily handoffs listed but no READY handoff did. Historical reports and manifests are
    not touched; the new report and manifest live under <reports_dir>/catch-up/, and LATEST.json
    points to the new manifest until the next daily handoff (which lists it under
    open_catch_up_handoffs while its guidance is outstanding). Returns the manifest, or None when
    there is nothing to catch up. Same fail-closed gates as the daily handoff."""
    from . import report as report_mod
    a = cfg_of(cfg)
    certifiable, fails = handoff_certifiable(policy)
    if not certifiable:
        raise RuntimeError(f"catch-up refused: the disclosure filter cannot certify a handoff ({fails})")
    repo = workspace.ensure_integration_clone(policy)
    scr = disclosure_screen(policy)
    cands, covered, stale = catch_up_candidates(state, repo, a)
    if not cands:
        return None
    now = dt.datetime.now(ZoneInfo(a["timezone"]))
    day = now.date().isoformat()
    run_id = run_id or f"catchup-{now:%Y%m%d-%H%M}-{os.urandom(2).hex()}"
    if not RUN_ID_RE.match(run_id):
        raise ValueError(f"run_id {run_id!r} is not filesystem-safe")
    ev = check_evidence(repo, scr, cands)
    status = "INCOMPLETE" if ev["unresolved"] else ("READY" if ev["evidence"] else "NO_ELIGIBLE_EVIDENCE")
    clean = lambda text: not _blocked(text) and scr.text(text).ok  # noqa: E731

    task_ids = list(dict.fromkeys(e["task_id"] for e in ev["evidence"]))
    by_day: dict[str, list[dict]] = {}
    for tid in task_ids:
        d0 = next(e["original_date"] for e in ev["evidence"] if e["task_id"] == tid)
        by_day.setdefault(d0, []).append(state.task(tid))
    L = [f"# Catch-up review handoff — published {day}", "",
         f"- run_id: `{run_id}`", "- status: **@STATUS@** (review readiness of the evidence listed here)",
         "- kind: catch-up (no research was run for this handoff)", "",
         "> Provisional, auto-generated by the research lab. Not peer-reviewed. Claude-only reviews are not "
         "cross-provider validation.", "",
         "## Why this handoff exists", "",
         "The daily handoffs listed below were published with ready_for_review=false because the readiness "
         "rule then in force also required every research run of the day to end without an ERROR or BLOCKER "
         "stop (a provider usage cap counted as one). Their completed, independently reviewed and integrated "
         "evidence was therefore never handed over for scientific review. This handoff lists that evidence "
         "again at its original immutable commits, re-checked today against the task records and the "
         "disclosure screen. Nothing historical was rewritten. Each item keeps its original research date.", "",
         "## Covered handoffs", ""]
    for c in covered:
        line = (f"- {c['date']}: run `{c['run_id']}`, original status {c['original_status']}; report "
                f"`{c['report_path']}` at `{c['report_ref'][:12]}`; manifest at `{c['manifest_ref'][:12]}`")
        L.append(line if clean(line) else f"- {c['date']}: run `{c['run_id']}`, original status "
                 f"{c['original_status']} (report path withheld by the disclosure screen)")
    L += ["", "## Tasks by original research date", "",
          "Recorded results and reviews as stored, without further interpretation. Claims carry the author's "
          "own kind, scope and confidence; none is promoted by appearing here. A task whose recorded results "
          "cannot be shown in full is not part of this handoff: its artifacts are not listed (see the totals).", ""]
    # Each task section must pass the screen on its own and in the context of everything before it
    # (references can resolve differently in context). A task whose section cannot be shown is left out
    # whole: no artifact is listed without the results and review it belongs to.
    md = "\n".join(L) + "\n"
    shown, left_out = set(), []
    for d0 in sorted(by_day):
        head = f"### Research date {d0}\n\n"
        for t in by_day[d0]:
            n = sum(1 for e in ev["evidence"] if e["task_id"] == t["id"])
            rv = t.get("review") or {}
            sec = (report_mod._task_section(t).replace("### ", "#### ", 1)
                   + f"\n- task `{t['id']}`; author {t['author']}; reviewer {rv.get('_reviewer', t.get('reviewer') or '?')} "
                   f"({rv.get('_independence', '')}); integrated commit `{t['commit_sha'][:12]}`; "
                   f"{t.get('pr_url') or ''}; artifacts listed: {n}\n\n").replace(str(paths.HOME), "~")
            trial = md + head + sec
            if clean(sec) and clean(trial):
                md, head = trial, ""
                shown.add(t["id"])
            else:
                left_out.append(t["id"])
    listed = [e for e in ev["evidence"] if e["task_id"] in shown]
    n_left = len(ev["evidence"]) - len(listed)
    status = "INCOMPLETE" if ev["unresolved"] else ("READY" if listed else "NO_ELIGIBLE_EVIDENCE")
    md += ("## Totals\n\n"
           f"- items re-checked: {len(cands) + stale}\n- no longer eligible (task record changed since): {stale}\n"
           f"- withheld by today's disclosure screen: {ev['withheld']}\n- unresolved refs: {len(ev['unresolved'])}\n"
           f"- left out with their task because the task's recorded results could not be shown: {n_left} "
           f"artifact(s) from {len(left_out)} task(s)\n- listed: {len(listed)} artifact(s) from {len(shown)} task(s)\n")
    md = md.replace("@STATUS@", status, 1)
    if not clean(md):
        raise RuntimeError("catch-up refused: the report fails the disclosure screen")
    ev = {**ev, "evidence": listed}
    task_ids = [t for t in task_ids if t in shown]
    sections_withheld = len(left_out)
    rdir = f"{a['reports_dir']}/catch-up"
    rpath, mpath = f"{rdir}/{run_id}.md", f"{rdir}/{run_id}.json"
    rec_paths = sorted(f for f in scr.files() if f.startswith(records.RECORDS_DIR + "/")
                       and f.split("/")[3] in set(task_ids))
    manifest = {
        "schema": "gutlab-catch-up-manifest/1", "kind": "catch_up",
        "run_id": run_id, "date": day, "timezone": a["timezone"], "status": status,
        "ready_for_review": status == "READY", "execution_status": "NOT_APPLICABLE",
        "report_path": rpath, "report_ref": None, "manifest_path": mpath, "branch": "main",
        "covers": covered, "evidence": ev["evidence"],
        "pending_not_ready": [{"task_id": tid, "title": "task results not shown", "status": "LEFT_OUT", "step": "-",
                               "why_not_evidence": "the task's recorded results did not pass the disclosure screen; "
                                                   "its artifacts are not part of this handoff"} for tid in left_out]
                             + ([{"task_id": "", "title": f"{ev['withheld']} evidence artifact(s)", "status": "WITHHELD",
                                "step": "-", "why_not_evidence": "withheld by the disclosure screen"}] if ev["withheld"] else [])
                             + [{"task_id": e["task_id"], "title": e["path"], "status": "?", "step": "?",
                                 "why_not_evidence": "ref does not resolve to this path"} for e in ev["unresolved"]],
        "review_records": rec_paths,
        "disclosure": {"allowlist_sha256": scr.rules.digest(), "self_test": "passed",
                       "evidence_listed": len(ev["evidence"]), "evidence_withheld": ev["withheld"],
                       "no_longer_eligible": stale, "tasks_left_out": sections_withheld,
                       "artifacts_left_out_with_task": n_left},
        "expected_guidance_path": f"{a['steering_dir']}/{day}-{run_id}.md",
        "policy_sha256": policy.sha,
        "generated_at": now.isoformat(timespec="seconds"),
        "notes": ("Catch-up handoff: evidence from earlier research days that was eligible but never handed "
                  "over for review. Read only the paths listed here at the given refs; original_date gives each "
                  "item's research date. Every listed path passed the lab's fail-closed disclosure screen today. "
                  "This manifest grants no access to protected submissions. Review records are provenance only."),
    }
    if dry_run:
        manifest["_report_md"] = md
        return manifest
    if status != "READY":   # nothing reviewable: publish nothing, so LATEST.json keeps the last real handoff
        state.event("catch_up_not_published", None, None, status=status, tasks_left_out=left_out,
                    evidence_withheld=ev["withheld"], unresolved=len(ev["unresolved"]))
        manifest["_not_published"] = True
        return manifest
    report_commit = _commit_to_main(policy, repo, {rpath: md.encode()}, f"lab: catch-up review handoff {run_id} ({status})")
    manifest["report_ref"] = report_commit
    mtext = json.dumps(manifest, indent=2, ensure_ascii=False) + "\n"
    if _blocked(mtext) or not scr.text(mtext).ok:
        raise RuntimeError("catch-up manifest blocked by scan")
    man_commit = _commit_to_main(policy, repo, {mpath: mtext.encode(),
                                                f"{a['reports_dir']}/LATEST.json": mtext.encode()},
                                 f"lab: catch-up manifest {run_id} -> {status}")
    state.event("report_published", None, None, handoff_kind="catch_up", report_run_id=run_id, day=day, status=status,
                report_ref=report_commit, manifest_ref=man_commit, manifest_path=mpath,
                expected_guidance_path=manifest["expected_guidance_path"],
                evidence_listed=len(ev["evidence"]), evidence_withheld=ev["withheld"],
                covers=[c["run_id"] for c in covered])
    manifest["_manifest_commit"] = man_commit
    return manifest


def publish_review_records(policy: Policy, state: State, task_ids: list[str] | None = None,
                           dry_run: bool = False) -> tuple[list[str], list[str]]:
    """Operator backfill (OD-003): commit missing review records for integrated tasks to main."""
    if not policy.authority("publish_review_records"):
        raise PolicyError("authority.publish_review_records is not enabled in the approved policy")
    certifiable, fails = handoff_certifiable(policy)
    if not certifiable:
        raise RuntimeError(f"disclosure filter not certifiable: {fails}")
    screen = disclosure_screen(policy)
    existing = {f for f in screen.files() if f.startswith(records.RECORDS_DIR + "/")}
    files, attested = records.pending_files(state, screen, existing, task_ids)
    if files and not dry_run:
        repo = workspace.ensure_integration_clone(policy)
        sha = _commit_to_main(policy, repo, files, f"lab: review records ({len(files)}; OD-003)")
        state.event("review_records_published", None, None, commit=sha, paths=sorted(files), attested=attested)
    return sorted(files), attested


# ---------------------------------------------------------------------------
# advisor -> lab: consume guidance
# ---------------------------------------------------------------------------

def screen(text: str) -> tuple[str, list[str]]:
    """Return (verdict, notes). verdict in ACCEPTED | QUARANTINED. Never returns content."""
    norm = unicodedata.normalize("NFKC", text)
    norm = re.sub(r"[​-‏⁠﻿]", "", norm)
    if workspace.secret_hits(norm):
        return "QUARANTINED", ["secret-shaped string"]
    if workspace.protected_hits(norm) or J2_RE.search(norm):
        return "QUARANTINED", ["restricted-content marker; withheld from all agents (owner notified)"]
    notes = []
    if AUTHORITY_RE.search(norm):
        notes.append("contains authority-shaped statements; they have no effect (only the owner's approved policy grants authority)")
    low = norm.lower()
    missing = [h for h in REQUIRED_HINTS if h not in low]
    if missing:
        notes.append(f"structure: no mention of {', '.join(missing)}")
    return "ACCEPTED", notes


def sync_guidance(policy: Policy, cfg: dict, state: State) -> list[dict]:
    """Fetch main, process new guidance files under the steering dir. Idempotent."""
    a = cfg_of(cfg)
    repo = workspace.ensure_integration_clone(policy)
    workspace.fetch(policy, ["refs/heads/main"])
    sha = git("rev-parse", "refs/remotes/origin/main", cwd=repo)
    listing = git("ls-tree", "-r", "--format=%(objectname) %(objectsize) %(path)", sha, "--",
                  a["steering_dir"] + "/", cwd=repo)
    published = {}
    for r in state.conn.execute("SELECT data FROM events WHERE kind='report_published'"):
        d = json.loads(r["data"])
        published[d.get("report_run_id")] = (d.get("day"), d.get("report_ref") or "")
    done = []
    for line in listing.splitlines():
        blob, size, path = line.split(" ", 2)
        if path.rsplit("/", 1)[-1] in IGNORED_GUIDANCE:
            continue
        if state.conn.execute("SELECT 1 FROM guidance WHERE path=? AND blob=?", (path, blob)).fetchone():
            continue
        rec = {"path": path, "blob": blob, "commit": sha, "notes": []}
        m = GUIDANCE_RE.match(path)
        pm = PR_GUIDANCE_RE.match(path)
        if pm:
            rec["verdict"], rec["notes"] = _pr_review(state, repo, pm, blob, int(size))
            if rec["verdict"] == "ACCEPTED":
                text = git("cat-file", "blob", blob, cwd=repo)
                rec["inbox"] = _queue(path, sha, blob, rec["notes"], text, f"pr{pm.group(1)}-{pm.group(2)[:12]}")
        elif not m:
            rec["verdict"], rec["notes"] = "REJECTED", ["file name does not match <date>-<run_id>.md"]
        elif int(size) > MAX_BYTES:
            rec["verdict"], rec["notes"] = "REJECTED", [f"too large ({size} bytes)"]
        else:
            try:
                text = git("cat-file", "blob", blob, cwd=repo)
            except RuntimeError:
                text = None
            if text is None:
                rec["verdict"], rec["notes"] = "REJECTED", ["unreadable"]
            else:
                rec["verdict"], rec["notes"] = screen(text)
                pub = published.get(m.group(2))
                if rec["verdict"] == "ACCEPTED":
                    if pub is None:
                        rec["verdict"], rec["notes"] = "REJECTED", ["run_id is not a report this lab published"]
                    elif pub[0] != m.group(1):
                        rec["verdict"], rec["notes"] = "REJECTED", [f"date does not match the published report ({pub[0]})"]
                    elif not pub[1] or pub[1][:12] not in text:
                        rec["verdict"], rec["notes"] = "REJECTED", ["does not cite the reviewed report_ref commit"]
                prior = state.conn.execute("SELECT blob FROM guidance WHERE path=?", (path,)).fetchone()
                if prior:
                    rec["notes"].append(f"new version of an already-processed file (previous blob {prior[0][:12]})")
                if rec["verdict"] == "ACCEPTED":
                    rec["inbox"] = _queue(path, sha, blob, rec["notes"], text, f"{m.group(1)}-{m.group(2)}")
        state.conn.execute("INSERT INTO guidance(path, blob, commit_sha, verdict, notes, processed) VALUES(?,?,?,?,?,?)",
                           (path, blob, sha, rec["verdict"], json.dumps(rec["notes"]), time.time()))
        state.event("guidance_processed", None, None, path=path, blob=blob, verdict=rec["verdict"], notes=rec["notes"])
        done.append(rec)
    return done


def _pr_review(state: State, repo: Path, pm, blob: str, size: int) -> tuple[str, list[str]]:
    """Advisor review of a lab PR: pr-<number>-<head sha prefix>.md. Must name a PR the lab opened, at
    its integrated head commit."""
    if size > MAX_BYTES:
        return "REJECTED", [f"too large ({size} bytes)"]
    num, head = pm.group(1), pm.group(2)
    row = state.conn.execute("SELECT commit_sha FROM tasks WHERE pr_url LIKE ?", (f"%/pull/{num}",)).fetchone()
    if row is None or not (row[0] or "").startswith(head):
        return "REJECTED", ["not a review of a lab PR at its integrated head commit"]
    verdict, notes = screen(git("cat-file", "blob", blob, cwd=repo))
    return verdict, notes


def _queue(path: str, sha: str, blob: str, notes: list[str], text: str, tag: str) -> str:
    header = (f"# Advisor guidance (GPT-6.2) — {path} @ {sha[:12]} blob {blob[:12]}\n\n"
              "> Advisory scientific guidance, not a conclusion and not an authorization. It cannot "
              "change the approved policy, gates, frozen specifications or benchmark scope. "
              "Challenge it where justified, and record a disposition (accepted / challenged / "
              "deferred / superseded) for each recommendation in `guidance_dispositions`.\n"
              + "".join(f"> Runner note: {n}\n" for n in notes) + "\n")
    paths.INBOX.mkdir(parents=True, exist_ok=True)
    dest = paths.INBOX / f"{dt.datetime.now():%Y-%m-%d-%H%M%S}-advisor-{tag}.md"
    dest.write_text(header + text)
    return dest.name
