"""Durable lab state in SQLite: runs, tasks, invocations, provider availability, events.

Every state transition is committed immediately so a crash or kill loses at most the
in-flight invocation, which recovery marks INTERRUPTED.
"""

from __future__ import annotations

import json
import os
import sqlite3
import time
from contextlib import contextmanager
from pathlib import Path

from . import paths

SCHEMA = """
CREATE TABLE IF NOT EXISTS runs(
  id TEXT PRIMARY KEY, day TEXT, started REAL, ended REAL, status TEXT,
  dry_run INTEGER, policy_sha TEXT, pid INTEGER, note TEXT);
CREATE TABLE IF NOT EXISTS tasks(
  id TEXT PRIMARY KEY, created REAL, updated REAL, run_id TEXT, track TEXT, title TEXT,
  status TEXT, step TEXT, spec TEXT, author TEXT, reviewer TEXT, revision INTEGER DEFAULT 0,
  context_set TEXT, result TEXT, review TEXT, patch_sha TEXT, branch TEXT, pr_url TEXT,
  commit_sha TEXT, beads_id TEXT, outcome TEXT, error TEXT);
CREATE TABLE IF NOT EXISTS invocations(
  id INTEGER PRIMARY KEY AUTOINCREMENT, run_id TEXT, task_id TEXT, role TEXT, provider TEXT,
  model TEXT, started REAL, ended REAL, status TEXT, exit_code INTEGER, pid INTEGER,
  session_id TEXT, usage TEXT, usage_kind TEXT, cost_estimate REAL, error TEXT, log_dir TEXT);
CREATE TABLE IF NOT EXISTS providers(
  name TEXT PRIMARY KEY, state TEXT, reason TEXT, retry_after REAL, updated REAL,
  reported TEXT);
CREATE TABLE IF NOT EXISTS guidance(
  path TEXT, blob TEXT, commit_sha TEXT, verdict TEXT, notes TEXT, processed REAL,
  PRIMARY KEY(path, blob));
CREATE TABLE IF NOT EXISTS events(
  id INTEGER PRIMARY KEY AUTOINCREMENT, t REAL, run_id TEXT, task_id TEXT, kind TEXT, data TEXT);
"""

# Task lifecycle (resumable at each step).
STEPS = ["PLANNED", "AUTHORING", "AUTHORED", "REVIEWING", "REVIEWED", "VERIFYING",
         "INTEGRATING", "DONE"]
TERMINAL = {"DONE", "FAILED", "REJECTED", "BLOCKED"}   # DEFERRED is resumable, not terminal

PROVIDER_STATES = ["AVAILABLE", "QUOTA_LOW", "RATE_LIMITED", "WEEKLY_LIMIT_REACHED",
                   "AUTHENTICATION_REQUIRED", "TEMPORARILY_UNAVAILABLE",
                   "MANUAL_EXECUTION_REQUIRED", "CONFIGURATION_INVALID"]


class State:
    def __init__(self, db: Path | None = None):
        db = db or paths.STATE_DB
        db.parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(db, isolation_level=None, timeout=30)
        self.conn.row_factory = sqlite3.Row
        self.conn.execute("PRAGMA journal_mode=WAL")
        self.conn.executescript(SCHEMA)

    @contextmanager
    def tx(self):
        self.conn.execute("BEGIN IMMEDIATE")
        try:
            yield self.conn
            self.conn.execute("COMMIT")
        except BaseException:
            self.conn.execute("ROLLBACK")
            raise

    # ---- events ----------------------------------------------------------
    def event(self, kind: str, run_id: str | None = None, task_id: str | None = None, **data):
        self.conn.execute("INSERT INTO events(t,run_id,task_id,kind,data) VALUES(?,?,?,?,?)",
                          (time.time(), run_id, task_id, kind, json.dumps(data, default=str)))

    # ---- runs ------------------------------------------------------------
    def start_run(self, run_id: str, day: str, dry_run: bool, policy_sha: str):
        self.conn.execute("INSERT INTO runs(id,day,started,status,dry_run,policy_sha,pid) VALUES(?,?,?,?,?,?,?)",
                          (run_id, day, time.time(), "RUNNING", int(dry_run), policy_sha, os.getpid()))

    def end_run(self, run_id: str, status: str, note: str = ""):
        self.conn.execute("UPDATE runs SET ended=?, status=?, note=? WHERE id=?",
                          (time.time(), status, note, run_id))

    # ---- tasks -----------------------------------------------------------
    def upsert_task(self, tid: str, **f):
        f["updated"] = time.time()
        row = self.conn.execute("SELECT id FROM tasks WHERE id=?", (tid,)).fetchone()
        for k in ("spec", "result", "review"):
            if k in f and not isinstance(f[k], (str, type(None))):
                f[k] = json.dumps(f[k])
        if row is None:
            f.setdefault("created", time.time())
            cols = ["id", *f]
            self.conn.execute(f"INSERT INTO tasks({','.join(cols)}) VALUES({','.join('?' * len(cols))})",
                              (tid, *f.values()))
        else:
            sets = ",".join(f"{k}=?" for k in f)
            self.conn.execute(f"UPDATE tasks SET {sets} WHERE id=?", (*f.values(), tid))

    def task(self, tid: str) -> dict | None:
        r = self.conn.execute("SELECT * FROM tasks WHERE id=?", (tid,)).fetchone()
        if not r:
            return None
        d = dict(r)
        for k in ("spec", "result", "review"):
            if d.get(k):
                d[k] = json.loads(d[k])
        return d

    def open_tasks(self) -> list[dict]:
        rows = self.conn.execute(
            f"SELECT id FROM tasks WHERE status NOT IN ({','.join('?' * len(TERMINAL))}) ORDER BY created",
            tuple(TERMINAL)).fetchall()
        return [self.task(r["id"]) for r in rows]

    def tasks_for_day(self, day: str) -> list[dict]:
        rows = self.conn.execute(
            "SELECT t.id FROM tasks t JOIN runs r ON t.run_id=r.id WHERE r.day=? ORDER BY t.created",
            (day,)).fetchall()
        return [self.task(r["id"]) for r in rows]

    # ---- invocations -----------------------------------------------------
    def start_invocation(self, run_id, task_id, role, provider, model, log_dir) -> int:
        cur = self.conn.execute(
            "INSERT INTO invocations(run_id,task_id,role,provider,model,started,status,log_dir) VALUES(?,?,?,?,?,?,?,?)",
            (run_id, task_id, role, provider, model, time.time(), "RUNNING", str(log_dir)))
        return cur.lastrowid

    def set_invocation(self, iid: int, **f):
        if "usage" in f and not isinstance(f["usage"], (str, type(None))):
            f["usage"] = json.dumps(f["usage"])
        sets = ",".join(f"{k}=?" for k in f)
        self.conn.execute(f"UPDATE invocations SET {sets} WHERE id=?", (*f.values(), iid))

    def count_invocations(self, day: str, provider: str | None = None, since: float | None = None) -> int:
        q = "SELECT COUNT(*) FROM invocations i JOIN runs r ON i.run_id=r.id WHERE r.dry_run=0"
        args: list = []
        if since is not None:
            q += " AND i.started>=?"; args.append(since)
        else:
            q += " AND r.day=?"; args.append(day)
        if provider:
            q += " AND i.provider=?"; args.append(provider)
        return self.conn.execute(q, args).fetchone()[0]

    def invocations_for_day(self, day: str) -> list[dict]:
        return [dict(r) for r in self.conn.execute(
            "SELECT i.* FROM invocations i JOIN runs r ON i.run_id=r.id WHERE r.day=? ORDER BY i.id", (day,))]

    # ---- providers -------------------------------------------------------
    def provider(self, name: str) -> dict:
        r = self.conn.execute("SELECT * FROM providers WHERE name=?", (name,)).fetchone()
        if r:
            return dict(r)
        return {"name": name, "state": "AVAILABLE", "reason": "", "retry_after": None, "reported": None}

    def set_provider(self, name: str, state: str, reason: str = "", retry_after: float | None = None,
                     reported: dict | None = None):
        assert state in PROVIDER_STATES, state
        self.conn.execute(
            "INSERT INTO providers(name,state,reason,retry_after,updated,reported) VALUES(?,?,?,?,?,?) "
            "ON CONFLICT(name) DO UPDATE SET state=excluded.state, reason=excluded.reason, "
            "retry_after=excluded.retry_after, updated=excluded.updated, "
            "reported=COALESCE(excluded.reported, providers.reported)",
            (name, state, reason, retry_after, time.time(), json.dumps(reported) if reported else None))

    # ---- recovery --------------------------------------------------------
    def recover(self) -> list[str]:
        """Mark invocations/runs left RUNNING by a dead process as INTERRUPTED."""
        notes = []
        for r in self.conn.execute("SELECT id,pid FROM runs WHERE status='RUNNING'").fetchall():
            if not _alive(r["pid"]):
                self.end_run(r["id"], "INTERRUPTED", "recovered: process not alive")
                notes.append(f"run {r['id']} -> INTERRUPTED")
        for r in self.conn.execute("SELECT id,pid FROM invocations WHERE status='RUNNING'").fetchall():
            if not r["pid"] or not _alive(r["pid"]):
                self.set_invocation(r["id"], status="INTERRUPTED", ended=time.time(),
                                    error="recovered after crash/stop")
                notes.append(f"invocation {r['id']} -> INTERRUPTED")
        return notes


def _alive(pid) -> bool:
    if not pid:
        return False
    try:
        os.kill(int(pid), 0)
        return True
    except (ProcessLookupError, ValueError):
        return False
    except PermissionError:
        return True
