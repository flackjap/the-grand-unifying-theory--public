"""Committed review records (owner decision OD-003, option A, 2026-12-03).

For every completed review of a task whose work reached the repository, the runner commits a
verbatim record to ``docs/research/review-records/<task_id>/``. Each record holds the reviewer's
provider, model and session, the exact revision it reviewed (the reviewed patch's SHA-256 and, for
the integrated revision, the task commit and PR), the verdict and the reviewer's structured output
verbatim. Records are built from the runner's own local logs (invocation table, ``outcome.json``,
``cmd.json``, ``patch-check-r<N>.json``, ``integration.json``), never from agent-written files.

Records:
* are append-only: an existing record path is never rewritten;
* go through the disclosure screen. A record that fails is replaced by a sanitized attestation
  (metadata, verdict, finding count and the SHA-256 of the withheld verbatim record), never a
  partial copy. The verbatim copy stays in the local log;
* change no claim status. The claims register is updated only by a reviewed lab PR.

The directory is an immutable path for agent patches and a runner publication path, enabled by
``authority.publish_review_records`` in the approved policy.
"""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import re
from pathlib import Path

from . import paths
from .state import State

RECORDS_DIR = "docs/research/review-records"
SCHEMA = "gutlab-review-record/1"
FAMILY = {"claude": "anthropic", "codex": "openai", "antigravity": "google"}
_REV = re.compile(r"/review-r(\d+)-[0-9a-f]+/?$")
NOTE = ("Recorded verbatim by the lab runner from its local invocation log, under owner decision OD-003 "
        "(option A). This record is provenance only. It does not change the status of any claim; "
        "claims-register updates require a reviewed lab PR.")


def _json(p: Path) -> dict | None:
    try:
        return json.loads(p.read_text())
    except (OSError, ValueError):
        return None


def independence(author: str, reviewer: str) -> str:
    if not author or not reviewer:
        return "unknown"
    return "cross-provider" if FAMILY.get(author, author) != FAMILY.get(reviewer, reviewer) else "same-provider"


def integrated_tasks(state: State) -> list[dict]:
    rows = state.conn.execute("SELECT id FROM tasks WHERE commit_sha IS NOT NULL AND commit_sha != '' ORDER BY created")
    return [state.task(r["id"]) for r in rows]


def build(state: State, task: dict) -> list[tuple[str, dict]]:
    """(repository path, record) for every successful review invocation of `task`, oldest first."""
    tid = task["id"]
    integ = _json(paths.WORKSPACES / tid / "integration.json") or {}
    out = []
    for inv in state.conn.execute(
            "SELECT * FROM invocations WHERE task_id=? AND role='reviewer' AND status='OK' ORDER BY id", (tid,)):
        inv = dict(inv)
        ld = Path(inv["log_dir"] or "")
        outcome = _json(ld / "outcome.json") or {}
        review = outcome.get("structured")
        cmd = _json(ld / "cmd.json") or {}
        m = _REV.search(cmd.get("cwd", ""))
        if not isinstance(review, dict) or not m:
            continue  # nothing verifiable to record
        rev = int(m.group(1))
        chk = _json(paths.WORKSPACES / tid / f"patch-check-r{rev}.json") or {}
        patch_sha = chk.get("sha")
        final = bool(patch_sha) and patch_sha == task.get("patch_sha")
        commit = task.get("commit_sha") if final else None
        rec = {
            "schema": SCHEMA,
            "task_id": tid,
            "task_title": task.get("title", ""),
            "track": task.get("track", ""),
            "task_author_provider": task.get("author", ""),
            "reviewer_provider": inv["provider"],
            "reviewer_model": outcome.get("model") or inv["model"],
            "reviewer_session": inv["session_id"] or outcome.get("session_id") or "",
            "invocation_id": inv["id"],
            "reviewed_at": dt.datetime.fromtimestamp(inv["started"]).astimezone().isoformat(timespec="seconds"),
            "independence": independence(task.get("author", ""), inv["provider"]),
            "revision": rev,
            "reviewed_patch_sha256": patch_sha,
            "integrated_revision": final,
            "commit_sha": commit,
            "pr": (task.get("pr_url") or integ.get("pr_url")) if final else None,
            "verdict": review.get("verdict"),
            "review": review,
            "note": NOTE,
        }
        if not final:
            rec["revision_note"] = ("This review is of an earlier revision whose patch is not the integrated one; "
                                    "the integrated revision has its own record.")
        out.append((f"{RECORDS_DIR}/{tid}/r{rev}-{inv['provider']}-inv{inv['id']}.json", rec))
    return out


def attestation(rec: dict, reasons: list[str]) -> dict:
    """Sanitized stand-in for a record that failed the disclosure screen."""
    verbatim = json.dumps(rec, sort_keys=True, ensure_ascii=False).encode()
    keep = {k: rec[k] for k in ("schema", "task_id", "track", "task_author_provider", "reviewer_provider",
                                "reviewer_model", "reviewer_session", "invocation_id", "reviewed_at", "independence",
                                "revision", "reviewed_patch_sha256", "integrated_revision", "commit_sha", "pr",
                                "verdict", "note")}
    keep["review"] = None
    keep["review_withheld"] = "the verbatim review failed the disclosure screen; the owner holds the local copy"
    keep["withheld_record_sha256"] = hashlib.sha256(verbatim).hexdigest()
    keep["finding_count"] = len((rec.get("review") or {}).get("findings") or [])
    keep["task_title"] = ""  # titles are free text: withheld with the content
    return keep


def render(rec: dict) -> bytes:
    return (json.dumps(rec, indent=2, ensure_ascii=False) + "\n").encode()


def pending_files(state: State, screen, existing: set[str], task_ids: list[str] | None = None) -> tuple[dict[str, bytes], list[str]]:
    """New record files to commit (never rewriting `existing` paths) and the paths that were attested
    instead of copied verbatim."""
    tasks = integrated_tasks(state)
    if task_ids is not None:
        tasks = [t for t in tasks if t["id"] in set(task_ids)]
    files, attested = {}, []
    for t in tasks:
        for path, rec in build(state, t):
            if path in existing:
                continue
            v = screen.text(json.dumps(rec, ensure_ascii=False))
            if not v.ok:
                rec = attestation(rec, v.reasons)
                attested.append(path)
                if not screen.text(json.dumps(rec, ensure_ascii=False)).ok:
                    continue  # even the metadata fails: publish nothing for this review
            files[path] = render(rec)
    return files, attested
