"""Filesystem layout. Everything mutable lives under LAB_HOME (default ~/gut-lab),
outside the project tree, so sandboxed workers can be denied the project tree wholesale."""

from __future__ import annotations

import os
from pathlib import Path

HOME = Path(os.path.expanduser("~")).resolve()
LAB_HOME = Path(os.environ.get("GUTLAB_HOME", HOME / "gut-lab")).expanduser().resolve()

# Code / config shipped in the repository (this file lives in <repo>/lab/gutlab/).
LAB_SRC = Path(__file__).resolve().parent.parent
CONFIG_FILE = Path(os.environ.get("GUTLAB_CONFIG", LAB_SRC / "config.toml"))
POLICY_SRC = LAB_SRC / "policy" / "policy.toml"
PROMPTS = LAB_SRC / "prompts"
SCHEMAS = LAB_SRC / "schemas"

# Owner's repository (Beads DB lives here; the runner never archives from it).
OWNER_REPO = Path(os.environ.get("GUTLAB_OWNER_REPO", HOME / "projects/the-grand-unifying-theory/repo"))
PROJECT_ROOT = OWNER_REPO.parent  # contains protected worktrees -> always denied to workers

APPROVED = LAB_HOME / "approved"
APPROVED_POLICY = APPROVED / "policy.toml"
APPROVED_SHA = APPROVED / "policy.sha256"
STATE_DB = LAB_HOME / "state" / "lab.sqlite"
DRY_STATE_DB = LAB_HOME / "state" / "dryrun.sqlite"
# Days whose handoff could not be published (e.g. network failure); the next run publishes them first.
PENDING_HANDOFFS = LAB_HOME / "state" / "pending-handoffs.json"   # dry runs never share state with real runs (R2)
LOGS = LAB_HOME / "logs"
RUNS = LAB_HOME / "runs"
WORKSPACES = LAB_HOME / "ws"
PRESERVED = LAB_HOME / "preserved"   # local archives, never committed (may hold withheld reviews)
HOMES = LAB_HOME / "homes"           # per-provider lab identities (separate HOME / config dirs)
INTEGRATION = LAB_HOME / "integration" / "repo"
INBOX = LAB_HOME / "inbox" / "steering"
INBOX_DONE = LAB_HOME / "inbox" / "steering-consumed"
# Operator notes for the next advisor handoff (screened like the rest of the report).
HANDOFF_NOTES = LAB_HOME / "inbox" / "handoff-notes"
HANDOFF_NOTES_DONE = LAB_HOME / "inbox" / "handoff-notes-published"
REPORTS = LAB_HOME / "reports"
CONTROL = LAB_HOME / "control"
PAUSE_FILE = CONTROL / "PAUSE"
STOP_FILE = CONTROL / "STOP"
LOCK_FILE = CONTROL / "run.lock"
PID_FILE = CONTROL / "run.pid"


def ensure_dirs() -> None:
    for d in (APPROVED, STATE_DB.parent, LOGS, RUNS, WORKSPACES, HOMES, INTEGRATION.parent,
              INBOX, INBOX_DONE, HANDOFF_NOTES, HANDOFF_NOTES_DONE, REPORTS, CONTROL):
        d.mkdir(parents=True, exist_ok=True)
