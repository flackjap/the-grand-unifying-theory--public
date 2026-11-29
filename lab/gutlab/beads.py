"""Thin, deterministic Beads wrapper. Runs `bd` in the owner repository (where the
embedded Dolt DB lives) as actor `gutlab`. Agents never call bd directly.

Only neutral administrative text is written: task title, track, question, and PR links.
Beads failures are logged but never block research (Beads is the operational backlog,
GitHub is the scientific record)."""

from __future__ import annotations

import json
import re
import subprocess

from . import paths, workspace

ACTOR = "gutlab"
STATUS = {"DONE": "closed", "REJECTED": "closed", "FAILED": "open", "DEFERRED": "open",
          "BLOCKED": "blocked", "IN_PROGRESS": "in_progress", "OPEN": "open"}


def _bd(*args: str) -> tuple[int, str]:
    try:
        r = subprocess.run(["bd", "--actor", ACTOR, *args], cwd=paths.OWNER_REPO, capture_output=True,
                           text=True, timeout=60)
        return r.returncode, (r.stdout or "") + (r.stderr or "")
    except (OSError, subprocess.TimeoutExpired) as e:
        return 1, repr(e)


def _neutral(text: str) -> str:
    if workspace.protected_hits(text) or workspace.secret_hits(text):
        return "[withheld: failed neutrality/secret scan]"
    return text


def create(task: dict, tid: str) -> str | None:
    desc = _neutral(f"Lab task {tid} (track {task['track']}).\n\nQuestion: {task['question']}\n\n"
                    f"Objective: {task['objective']}\n\nAuthor: {task['author']} · Reviewer: {task['reviewer']}")
    acc = _neutral("; ".join(task["success_criteria"])[:1500])
    code, out = _bd("create", _neutral(f"[lab] {task['title']}")[:180], "-d", desc, "--acceptance", acc,
                    "-l", f"lab,track-{task['track']}", "-a", task["author"], "--json")
    if code != 0:
        return None
    try:
        return json.loads(out[out.index("{"):])["id"]
    except (ValueError, KeyError):
        return None


BEADS_ID = re.compile(r"^repo-[a-z0-9]+(\.[0-9]+)*$")


def sync(t: dict) -> None:
    bid = t.get("beads_id")   # set only by create() above, never by a planner
    if not bid or not BEADS_ID.match(bid):
        return
    note = _neutral(f"{t['id']} {t['status']}: {t.get('outcome') or ''}"[:900])
    st = STATUS.get(t["status"], "open")
    if st == "closed":
        _bd("close", "--force", "--reason", note, "--", bid)
    else:
        _bd("update", "-s", st, "--append-notes", note, "--", bid)


def ready_text() -> str:
    code, out = _bd("ready")
    return _neutral(out if code == 0 else "(bd unavailable)")[:6000]
