"""The research loop: plan -> author -> independent review -> (revise)* -> verify -> integrate.

All privileged actions are deterministic code here; agents only see task workspaces.
Every step is persisted, so a crashed or stopped run resumes at the last completed step.
"""

from __future__ import annotations

import datetime as dt
import fcntl
import fnmatch
import json
import os
import re
import shutil
import time
import unicodedata
import uuid
from pathlib import Path

from . import advisor, beads, contracts, decisions, integrate, paths, providers, sandbox, workspace
from .policy import Policy, PolicyError, load, load_config
from .state import State

SECONDARY = ("codex", "antigravity")


class Stop(Exception):
    """Controlled end of a run. kind: STOPPED (operator), BUDGET (ceiling reached), BLOCKER."""

    def __init__(self, msg: str, kind: str = "BUDGET"):
        super().__init__(msg)
        self.kind = kind


class TaskError(Exception):
    """A recoverable, task-level error: the task is HELD for operator recovery and the run continues.
    Only errors known to be confined to one task's own workspace may use it. Isolation, authorization,
    disclosure, policy-integrity and repository-integrity failures must never be raised as TaskError:
    they end the run (fail closed)."""


class BasePatchConflict(TaskError):
    """A task's base patch (its previous revision or a continue_from source) does not apply to current main."""


ACTIVE = ("OPEN", "IN_PROGRESS", "DEFERRED", "HELD")   # tasks that own their write scope
_WILD = re.compile(r"[*?\[]")


def _scope_split(g: str) -> tuple[list[str], str | None]:
    """A scope glob's literal directory prefix and its first wildcard segment (None for an exact path)."""
    segs = g.strip("/").split("/")
    for i, seg in enumerate(segs):
        if _WILD.search(seg):
            return segs[:i], seg
    return segs, None


def scopes_overlap(a: str, b: str) -> bool:
    """True when two write scopes could create or change the same path and at least one of them is a
    wildcard (an artifact area). Two identical exact paths are a shared edit target, not a conflict:
    such edits are revalidated when each patch is applied (2026-12-17)."""
    pa, wa = _scope_split(a)
    pb, wb = _scope_split(b)
    if wa is None and wb is None:
        return False
    if wa is None or wb is None:   # an exact path against an artifact area: a conflict only if it lies inside
        exact, (pre, wild) = (pa, (pb, wb)) if wa is None else (pb, (pa, wa))
        if exact[:len(pre)] != pre or len(exact) <= len(pre):
            return False
        return wild == "**" or fnmatch.fnmatchcase(exact[len(pre)], wild)
    n = min(len(pa), len(pb))
    if pa[:n] != pb[:n]:
        return False
    if len(pa) != len(pb):   # one area is inside the other
        shorter_wild = wa if len(pa) < len(pb) else wb
        deeper = pb if len(pa) < len(pb) else pa
        return shorter_wild == "**" or fnmatch.fnmatchcase(deeper[n], shorter_wild)
    if "**" in (wa, wb):
        return True
    la, lb = _WILD.split(wa)[0], _WILD.split(wb)[0]   # literal prefixes of sibling patterns
    return la.startswith(lb) or lb.startswith(la)


def fill_task_id(obj, tid: str):
    """Replace the {task_id} placeholder (task-specific artifact namespaces) in every string of a spec."""
    if isinstance(obj, str):
        return obj.replace("{task_id}", tid)
    if isinstance(obj, list):
        return [fill_task_id(x, tid) for x in obj]
    if isinstance(obj, dict):
        return {k: fill_task_id(v, tid) for k, v in obj.items()}
    return obj


def today() -> str:
    return dt.date.today().isoformat()


def week_start() -> float:
    d = dt.date.today()
    monday = d - dt.timedelta(days=d.weekday())
    return time.mktime(monday.timetuple())


class Lab:
    def __init__(self, dry_run: bool = False, state: State | None = None, policy: Policy | None = None,
                 integrate_enabled: bool = True, log=print):
        self.dry_run = dry_run
        self.policy = policy or load(require_approved=not dry_run)
        self.cfg = load_config(self.policy)
        self.state = state or State(paths.DRY_STATE_DB if dry_run else None)
        self.integrate_enabled = integrate_enabled and not dry_run
        self.log = log
        self.run_id = None
        self.t_start = None
        self.iterations = 0
        self.consecutive_failures = 0
        self._last_ws: dict = {}
        self.integration_attempted: set[str] = set()

    # ------------------------------------------------------------------
    # budgets & controls
    # ------------------------------------------------------------------
    def check_controls(self):
        if paths.STOP_FILE.exists():
            raise Stop("stop requested", kind="STOPPED")
        while paths.PAUSE_FILE.exists():
            if paths.STOP_FILE.exists():
                raise Stop("stop requested while paused", kind="STOPPED")
            self.budget_left()  # window still applies while paused
            time.sleep(5)
        if not self.dry_run and self.policy.sha != "UNAPPROVED":
            live = load(require_approved=True)
            if live.sha != self.policy.sha:
                raise Stop("approved policy changed during run; restart required", kind="BLOCKER")

    def budget_left(self) -> dict:
        s = self.cfg["schedule"]
        used = self.state.count_invocations(today())
        hours = (time.time() - self.t_start) / 3600 if self.t_start else 0
        # Research never consumes the reporter's reserved allowance (report_reserve, inside the ceiling).
        left = {"hours": s["window_hours"] - hours, "iterations": s["iterations"] - self.iterations,
                "invocations": s["invocations"] - s.get("report_reserve", 2) - used}
        if left["hours"] <= 0:
            raise Stop("daily time window exhausted")
        if getattr(self, "deadline", None) and time.time() >= self.deadline:
            raise Stop("research window closed (configured research_end); report follows")
        if left["invocations"] <= 0:
            raise Stop("daily invocation budget exhausted")
        return left

    def provider_allowed(self, name: str, for_report: bool = False) -> tuple[bool, str]:
        st = self.state.provider(name)
        if st["state"] in ("RATE_LIMITED", "WEEKLY_LIMIT_REACHED", "TEMPORARILY_UNAVAILABLE") and st["retry_after"]:
            if time.time() >= st["retry_after"]:
                self.state.set_provider(name, "AVAILABLE", "retry_after passed")
                st = self.state.provider(name)
        if st["state"] == "CONFIGURATION_INVALID":
            pc = (self.cfg.get("providers") or {}).get(name) or {}
            configured = {pc.get(k) for k in ("model", "reviewer_model")} - {None, ""}
            parked = (st["reason"] or "").split(":", 1)[0].removeprefix("model=")
            if parked and parked not in configured:   # the owner changed the model: try again
                self.state.set_provider(name, "AVAILABLE", f"configured model changed from {parked}")
                st = self.state.provider(name)
        if st["state"] not in ("AVAILABLE", "QUOTA_LOW"):
            return False, f"{st['state']}: {st['reason']}"
        if name == "antigravity" and not self.policy.authority("direct_agy") and not self.dry_run:
            return False, "MANUAL_EXECUTION_REQUIRED (direct agy not authorized)"
        daily = self.cfg["per_provider_daily"].get(name, 0)
        if name == "claude" and not for_report:
            daily -= self.cfg["schedule"].get("report_reserve", 2)  # held back for the daily reporter
        if self.state.count_invocations(today(), name) >= daily:
            return False, f"daily cap {daily} reached" + (" (reporter reserve held back)" if name == "claude" and not for_report else "")
        if name in SECONDARY:
            cap = self.cfg["weekly_caps"][name]
            used = self.state.count_invocations(today(), name, since=week_start())
            reserve = int(cap * self.cfg["allocation"]["secondary_reserve_fraction"])
            if used >= cap:
                return False, f"weekly cap {cap} reached"
            if used >= cap - reserve:
                return True, f"QUOTA_LOW: only the high-priority reserve remains ({cap - used} of {cap} this week)"
        if not self.dry_run:
            ok, why = providers.make(name, self.cfg).ready()
            if not ok:
                self.state.set_provider(name, "AUTHENTICATION_REQUIRED", why)
                return False, why
        return True, ""

    # ------------------------------------------------------------------
    # one agent invocation
    # ------------------------------------------------------------------
    def invoke(self, provider: str, role: str, task_id: str, ws: Path, schema_name: str,
               files: dict[str, str | dict], reserve: bool = False, rebuild=None) -> providers.Outcome:
        """One agent call (with bounded retries). reserve=True (end-of-day report only) bypasses the
        window/budget check. `rebuild()` recreates a pristine workspace for a retry, so a failed
        attempt cannot leave planted files or links behind (V3)."""
        if not reserve:
            self.check_controls()
            self.budget_left()
        elif self.state.count_invocations(today()) >= self.cfg["schedule"]["invocations"]:
            return providers.Outcome(False, None, "", error="daily invocation ceiling reached",
                                     provider_state="SKIPPED")
        ok, why = self.provider_allowed(provider, for_report=reserve)
        if not ok:
            return providers.Outcome(False, None, "", error=f"provider unavailable: {why}",
                                     provider_state="SKIPPED")
        p = providers.make(provider, self.cfg, self.dry_run)
        schema_obj = contracts.load_schema(schema_name)
        # The isolation smoke test must not carry the "never read outside" rule, or a compliant
        # agent declines to attempt the access and the test proves nothing.
        common = "" if role == "smoke" else (paths.PROMPTS / "common.md").read_text() + "\n\n"
        prompt = common + (paths.PROMPTS / f"{role}.md").read_text()
        allow, deny = self.policy.egress(provider)
        retries = self.cfg["invocation"]["retries"]
        attempt = 0
        while True:
            attempt += 1
            if attempt > 1 and rebuild is not None:
                ws = rebuild()
            lab = workspace.reset_lab_dir(ws)
            out_dir = lab / "out"
            for name, content in files.items():
                workspace.write_input(lab, name, content if isinstance(content, str) else json.dumps(content, indent=1))
            schema = lab / f"{schema_name}.schema.json"
            workspace.write_input(lab, schema.name, json.dumps(schema_obj))
            scrubbed = p.scrub_home()
            log_dir = paths.RUNS / self.run_id / task_id / f"{role}-{provider}-{attempt}-{int(time.time())}"
            log_dir.mkdir(parents=True, exist_ok=True)
            if scrubbed:
                (log_dir / "scrubbed_home.json").write_text(json.dumps(scrubbed))
            model = getattr(p, "cfg", {}).get("reviewer_model" if role == "reviewer" else "model") or "default"
            iid = self.state.start_invocation(self.run_id, task_id, role, provider, model, log_dir)
            with sandbox.EgressProxy(allow, deny, log_dir / "egress.jsonl") as px:
                env = sandbox.worker_env(p.home(), ws, px.port, p.path_dirs(), p.env_extra())
                if role != "smoke":  # OD-002: sanctioned task scratch (never integrated); temp files go there
                    scratch = workspace.scratch_dir(ws)
                    env["LAB_SCRATCH"] = str(scratch)
                    env["TMPDIR"] = str(scratch / "tmp")
                prof = sandbox.profile(ws, p.home(), px.port, read_only=p.read_only_paths())
                cmd = p.command(prompt, schema, ws, role, out_dir)
                tmo = self.cfg["invocation"]["timeout_minutes"] * 60
                rr = sandbox.run_sandboxed(cmd, cwd=ws, env=env, sb_profile=prof, log_dir=log_dir,
                                           timeout_s=tmo, stall_s=self.cfg["invocation"]["stall_minutes"] * 60,
                                           on_start=lambda pid: self.state.set_invocation(iid, pid=pid),
                                           stop_check=lambda: paths.STOP_FILE.exists())
            try:
                out = p.parse(rr.stdout_path, rr.stderr_path, out_dir, rr.exit_code)
            except Exception as e:  # noqa: BLE001 - malformed output is an explicit failure
                out = providers.Outcome(False, None, "", error=f"unparseable output: {e!r}"[:300])
            if out.ok:
                verrs = contracts.validate(out.structured, schema_obj)
                if verrs:
                    out.ok, out.error = False, "structured output violates schema: " + "; ".join(verrs[:5])
            if rr.timed_out or rr.stalled:
                out.ok, out.error = False, f"{'timeout' if rr.timed_out else 'stall'} after {rr.seconds:.0f}s"
            if rr.stopped:
                out.ok = False
                out.error = out.error or "stopped"
            status = "OK" if out.ok else ("STOPPED" if rr.stopped else
                                          "TIMEOUT" if (rr.timed_out or rr.stalled) else "FAILED")
            self.state.set_invocation(iid, ended=time.time(), status=status, exit_code=rr.exit_code,
                                      session_id=out.session_id, usage=out.usage, usage_kind=out.usage_kind,
                                      cost_estimate=out.cost_estimate, error=(out.error or "")[:1000],
                                      model=out.model or model)
            (log_dir / "outcome.json").write_text(json.dumps(out.__dict__, default=str, indent=1))
            if rr.notes:
                (log_dir / "supervisor_notes.json").write_text(json.dumps(rr.notes))
            if out.ok:
                if self.state.provider(provider)["state"] != "AVAILABLE":
                    self.state.set_provider(provider, "AVAILABLE", "successful invocation",
                                            reported=out.rate_limit)
                elif out.rate_limit:
                    self.state.set_provider(provider, "AVAILABLE", "", reported=out.rate_limit)
                return out
            if rr.stopped:
                raise Stop("stop requested during invocation", kind="STOPPED")
            if rr.timed_out:
                # The task outgrew one invocation (2026-12-06: B4k). Re-running the identical work cannot
                # fit either, and it says nothing about the provider's health: no retry, no provider state.
                out.provider_state = None
                self.state.event("invocation_timeout", self.run_id, task_id, provider=provider, role=role,
                                 seconds=round(rr.seconds))
                return out
            st = out.provider_state
            if st in ("RATE_LIMITED", "WEEKLY_LIMIT_REACHED", "AUTHENTICATION_REQUIRED", "CONFIGURATION_INVALID"):
                ra = out.retry_after or (time.time() + (3600 if st == "RATE_LIMITED" else 6 * 3600)
                                         if st not in ("AUTHENTICATION_REQUIRED", "CONFIGURATION_INVALID") else None)
                reason = (out.error or "")[:300]
                if st == "CONFIGURATION_INVALID":   # parked until the configured model changes
                    reason = f"model={model}: {reason}"[:300]
                self.state.set_provider(provider, st, reason, retry_after=ra, reported=out.rate_limit)
                self.state.event("provider_state", self.run_id, task_id, provider=provider, state=st)
                return out  # never hammer a limited provider
            if attempt > retries:
                if st == "TEMPORARILY_UNAVAILABLE":
                    self.state.set_provider(provider, st, (out.error or "")[:300], retry_after=time.time() + 1800)
                return out
            self.log(f"  retrying {provider}/{role} after failure: {(out.error or '')[:120]}")
            time.sleep(10 if self.dry_run else 60)

    # ------------------------------------------------------------------
    # planning
    # ------------------------------------------------------------------
    COORDINATOR_WAIT_MARGIN_S = 1800   # resume only if at least this much of the window remains

    def wait_for_coordinator(self, sleep=time.sleep):
        """If the coordinator's provider is limited with a known reset inside the research window, wait
        for it (honouring stop/pause and the budget) instead of failing planning repeatedly. Otherwise
        end the run with the actual reason. Never switches the coordinator to another provider."""
        ok, why = self.provider_allowed("claude")
        if ok:
            return
        st = self.state.provider("claude")
        ra = st.get("retry_after") if st["state"] in ("RATE_LIMITED", "TEMPORARILY_UNAVAILABLE",
                                                       "WEEKLY_LIMIT_REACHED") else None
        end = getattr(self, "deadline", None) or (self.t_start + self.cfg["schedule"]["window_hours"] * 3600)
        if not ra or ra + self.COORDINATOR_WAIT_MARGIN_S > end:
            raise Stop(f"coordinator provider unavailable for the rest of the research window: {why}"[:300],
                       kind="BLOCKER")
        self.state.event("coordinator_wait", self.run_id, None, until=ra, reason=why[:200])
        self.log(f"  coordinator unavailable ({why[:120]}); waiting until {time.strftime('%H:%M', time.localtime(ra))}")
        while time.time() < ra:
            self.check_controls()
            self.budget_left()
            sleep(min(60.0, max(0.0, ra - time.time())))
        self.provider_allowed("claude")   # flips it back to AVAILABLE once retry_after has passed

    def plan(self) -> dict | None:
        ws = paths.WORKSPACES / self.run_id / f"plan-{self.iterations}"
        workspace.make_snapshot(self.policy, "public-main", ws)
        if not self.dry_run:
            try:  # pick up advisor guidance written during the day (e.g. PR reviews)
                advisor.sync_guidance(self.policy, self.cfg, self.state)
            except Exception as e:  # noqa: BLE001
                self.state.event("guidance_sync_failed", self.run_id, None, error=repr(e)[:300])
        self.wait_for_coordinator()
        steering, consumed = steering_text()
        out = self.invoke("claude", "coordinator", f"plan-{self.iterations}", ws, "plan",
                          {"STATE.md": self.state_text(), "STEERING.md": steering,
                           "BACKLOG.md": backlog_text()})
        if not out.ok:
            self.consecutive_failures += 1
            self.log(f"  coordinator failed: {(out.error or '')[:200]}")
            return None
        for f in consumed:
            f.rename(paths.INBOX_DONE / f.name)
        plan = out.structured
        for d in plan.get("guidance_dispositions", []):
            self.state.event("guidance_disposition", self.run_id, None, **d)
        for q in plan.get("owner_decision_requests", []):
            text = json.dumps(q)
            if workspace.protected_hits(text) or advisor.J2_RE.search(text) or workspace.secret_hits(text):
                self.state.event("owner_decision_dropped", self.run_id, None, reason="protected/J2 marker")
                continue
            if any(o["question"].strip().lower() == q["question"].strip().lower() for o in decisions.open_items()):
                continue
            did = decisions.add(q)
            self.state.event("owner_decision_opened", self.run_id, None, id=did, question=q["question"][:200])
        return plan

    def state_text(self) -> str:
        left = self.budget_left()
        lines = [f"# Lab state ({dt.datetime.now().isoformat(timespec='minutes')})", "",
                 f"Budget left today: {left['hours']:.1f} h, {left['iterations']} iterations, "
                 f"{left['invocations']} invocations.", "", "## Providers"]
        for n in ("claude", "codex", "antigravity"):
            ok, why = self.provider_allowed(n)
            used = self.state.count_invocations(today(), n)
            lines.append(f"- {n}: {('AVAILABLE ' + why).strip() if ok else 'UNAVAILABLE ' + why} "
                         f"(invocations today: {used}/{self.cfg['per_provider_daily'].get(n)}; usage is estimated)")
        lines += ["", "## Open owner decisions (do not repeat; plan around them)"]
        lines += [f"- {d['id']}: {d['question']} — blocks: {'; '.join(d['blocks'])}" for d in decisions.open_items()] or ["- none"]
        lines += ["", "## Open / deferred / held tasks",
                  "HELD tasks await an operator or owner decision: do not re-plan or continue them. A new task "
                  "may not write into an artifact area an active task owns (listed after each task); give "
                  "independent work its own directory, for example one containing {task_id}."]
        for t in self.state.open_tasks():
            scope = ", ".join((t["spec"] or {}).get("scope_paths") or [])
            lines.append(f"- {t['id']} [{t['status']}/{t['step']}] {t['title']} — writes: {scope}")
        lines += ["", "## Recent outcomes"]
        for r in self.state.conn.execute(
                "SELECT id,title,status,outcome,pr_url FROM tasks ORDER BY updated DESC LIMIT 15"):
            lines.append(f"- {r['id']} {r['status']}: {r['title']} — {(r['outcome'] or '')[:160]} {r['pr_url'] or ''}")
        return "\n".join(lines) + "\n"

    # ------------------------------------------------------------------
    # validation of a planned task against policy
    # ------------------------------------------------------------------
    def validate(self, task: dict) -> list[str]:
        errs = []
        if task["track"] not in self.policy.open_tracks:
            errs.append(f"track {task['track']} not open")
        if task.get("gates_touched"):
            errs.append(f"plan declares closed gates {task['gates_touched']}")
        raw = json.dumps({k: v for k, v in task.items() if not k.startswith("_")}, ensure_ascii=False)
        text = unicodedata.normalize("NFKC", raw).lower()
        text = re.sub(r"[\u200b-\u200f\u2060\ufeff\u00ad]", "", text)
        for gate, pattern in GATE_PATTERNS.items():
            if gate in self.policy.closed_gates and re.search(pattern, text):
                errs.append(f"touches closed gate {gate}")
        for gate in self.policy.closed_gates:
            if gate not in GATE_PATTERNS:
                errs.append(f"closed gate {gate} has no validation pattern (fail closed)")
        try:
            self.policy.context_set(task["context_set"])
        except PolicyError as e:
            errs.append(str(e))
        for g in task["scope_paths"]:
            probe = g.replace("**", "x").replace("*", "x")
            if self.policy.classify_path(probe) != "writable":
                errs.append(f"scope {g} is not writable ({self.policy.classify_path(probe)})")
        if not task["scope_paths"] and task["integration"] == "pr":
            errs.append("integration=pr requires scope_paths")
        return errs

    # ------------------------------------------------------------------
    # task execution (resumable)
    # ------------------------------------------------------------------
    def scope_conflicts(self, task: dict, tid: str) -> list[str]:
        """Pre-dispatch check (2026-12-17): a new task may not write into an artifact area that an active
        task (open, in progress, deferred or held) already owns. Its own continue_from source is exempt.
        Run before any provider quota is spent; the coordinator re-plans with a separate namespace."""
        src = str(task.get("continue_from") or "").strip()
        out = []
        for o in self.state.open_tasks():
            if o["id"] in (tid, src) or o["status"] not in ACTIVE:
                continue
            for a in task.get("scope_paths") or []:
                for b in (o["spec"] or {}).get("scope_paths") or []:
                    if scopes_overlap(a, b):
                        out.append(f"write scope {a} overlaps {b} of active task {o['id']} ({o['status']})")
        return out

    def new_task(self, task: dict) -> str:
        tid = f"t{dt.date.today():%m%d}-{uuid.uuid4().hex[:6]}"
        task = fill_task_id(task, tid)
        errs = self.validate(task)
        conflicts = self.scope_conflicts(task, tid)
        if conflicts:
            self.state.event("scope_conflict", self.run_id, tid, conflicts=conflicts)
            errs += ["scope conflict (use a task-specific namespace, e.g. a directory containing {task_id}): "
                     + "; ".join(conflicts)]
        self.state.upsert_task(tid, run_id=self.run_id, track=task["track"], title=task["title"][:200],
                               spec=task, author=task["author"], reviewer=task["reviewer"],
                               context_set=task["context_set"], status="OPEN", step="PLANNED")
        if errs:
            self.state.upsert_task(tid, status="REJECTED", outcome="policy: " + "; ".join(errs))
            self.state.event("task_rejected", self.run_id, tid, errors=errs)
            self.log(f"  task {tid} REJECTED by policy: {errs}")
            return tid
        if not self.dry_run:
            bid = beads.create(task, tid)
            if bid:
                self.state.upsert_task(tid, beads_id=bid)
        return tid

    def run_task(self, tid: str):
        t = self.state.task(tid)
        spec = t["spec"]
        errs = self.validate(spec)   # re-validate under the policy in force NOW (R2)
        if errs:
            self.finish(tid, "REJECTED", "policy (at resume): " + "; ".join(errs)[:400])
            return
        if t["step"] == "REVIEWING":       # interrupted mid-review: redo the review (V6)
            self.state.upsert_task(tid, step="AUTHORED")
        if t.get("outcome"):   # an earlier outcome (e.g. a deferral) must not read as current (2026-12-17)
            self.state.event("task_resumed", self.run_id, tid, previous_status=t["status"],
                             previous_outcome=t["outcome"][:500], step=t["step"])
        self.state.upsert_task(tid, run_id=self.run_id, status="IN_PROGRESS", outcome="")
        while True:
            t = self.state.task(tid)
            step = t["step"]
            if step in ("PLANNED", "AUTHORING"):
                author = self.pick_author(spec)   # only authoring needs the author; reviews/integration don't
                if author is None:
                    self.state.upsert_task(tid, status="DEFERRED", outcome=f"planned author {spec['author']} unavailable; deferred, not reassigned")
                    return
                self.author_step(tid, author)
            elif step == "AUTHORED":
                self.review_step(tid)
            elif step == "REVIEWED":
                rv = t["review"] or {}
                verdict = rv.get("verdict")
                if verdict == "accept":
                    self.state.upsert_task(tid, step="INTEGRATING")
                elif verdict == "revise" and t["revision"] < self.cfg["max_revisions"]:
                    self.state.upsert_task(tid, step="AUTHORING", revision=t["revision"] + 1)
                else:
                    reason = "rejected by reviewer" if verdict == "reject" else "revision budget exhausted"
                    self.finish(tid, "REJECTED", f"{reason}: {rv.get('summary', '')[:300]}")
                    return
            elif step == "INTEGRATING":
                self.integrate_step(tid)
                return
            else:
                self.finish(tid, "FAILED", f"unexpected step {step!r}")
                return
            t2 = self.state.task(tid)
            if t2["status"] in ("FAILED", "DEFERRED", "REJECTED", "BLOCKED", "DONE", "HELD"):
                return

    def pick_author(self, spec: dict) -> str | None:
        """The planned author or nothing.

        Authorship is never silently reassigned. Who authored a piece of work is part of its
        provenance (J1 Stage 3 assignments, the 80/10/10 allocation, cross-provider independence).
        A task whose author is unavailable is deferred until that provider is available again;
        the coordinator may plan a separate task for another provider instead.
        """
        a = spec["author"]
        ok, why = self.provider_allowed(a)
        if ok:
            return a
        self.log(f"  author {a} unavailable ({why}); deferring")
        self.state.event("author_unavailable", self.run_id, None, author=a, reason=why)
        return None

    def _ws(self, tid: str, kind: str, patch: str | None = None) -> Path:
        t = self.state.task(tid)
        # Unique path per build: a surviving process from an earlier attempt cannot reach it.
        ws = paths.WORKSPACES / tid / f"{kind}-r{t['revision']}-{uuid.uuid4().hex[:6]}"
        self._last_ws[(tid, kind)] = ws
        workspace.make_snapshot(self.policy, t["context_set"], ws)
        if patch:
            try:
                workspace.apply_patch(ws, patch)
            except RuntimeError as e:
                if "git apply failed" not in str(e):
                    raise
                raise BasePatchConflict(str(e)) from e
        return ws

    def _continuation(self, t: dict) -> tuple[str | None, dict]:
        """Checkpoint resumption for a re-planned task (`continue_from`): start from the earlier attempt's
        last patch instead of from scratch, when that patch stays inside this task's scope and passes
        every content rule. Size limits are not required to pass, because trimming is a common reason
        for the re-plan. The earlier review and outcome are passed along. Nothing is integrated from the
        earlier task: the new task is authored, checked and reviewed in full."""
        src_id = str(t["spec"].get("continue_from") or "").strip()
        note = {"continue_from": src_id, "applied": False}
        src = self.state.task(src_id) if re.fullmatch(r"t\d{4}-[0-9a-f]{6}", src_id) else None
        if not src or src["id"] == t["id"] or src["status"] not in ("REJECTED", "FAILED", "BLOCKED"):
            note["reason"] = "no rejected, failed or blocked task with that id"
            return None, note
        note.update(outcome=(src.get("outcome") or "")[:2000], review=src.get("review"),
                    result_summary=((src.get("result") or {}).get("summary") or "")[:4000])
        wsdir = paths.WORKSPACES / src_id
        patch = (wsdir / "patch.diff").read_text() if (wsdir / "patch.diff").exists() else ""
        if not patch:   # e.g. the author timed out before its patch was extracted
            cands = sorted(wsdir.glob("author-r*"), key=lambda d: d.stat().st_mtime) if wsdir.exists() else []
            if cands:
                try:
                    patch, _ = workspace.extract_patch(cands[-1])
                except Exception as e:  # noqa: BLE001
                    note["reason"] = f"earlier workspace unreadable: {e!r}"[:200]
                    return None, note
        if not patch.strip():
            note["reason"] = "the earlier attempt left no work to continue"
            return None, note
        names = workspace.patch_paths(patch)
        chk = workspace.check_patch(self.policy, patch, names, t["spec"]["scope_paths"])
        size_only = ("too many changed files", "patch too large")
        blocking = [p for p in chk.problems if not p.startswith(size_only)]
        if blocking:
            note["reason"] = "earlier patch fails this task's rules: " + "; ".join(blocking)[:400]
            return None, note
        note["applied"] = True
        note["message"] = ("The earlier attempt's last patch is already applied in this workspace. Continue from it: "
                           "keep what is sound, fix what its review or outcome found, and trim it to the patch limits "
                           "if they were exceeded. Its earlier review is not a review of your work.")
        self.state.event("task_continuation", self.run_id, t["id"], source=src_id, files=len(names))
        return patch, note

    def author_step(self, tid: str, author: str):
        t = self.state.task(tid)
        self.state.upsert_task(tid, step="AUTHORING", author=author)
        m = self.policy.data["merge"]
        files = {"TASK.json": t["spec"],
                 "LIMITS.json": {"max_changed_files": m["max_changed_files"], "max_patch_bytes": m["max_patch_bytes"],
                                 "invocation_minutes": self.cfg["invocation"]["timeout_minutes"],
                                 "revision": t["revision"], "max_revisions": self.cfg["max_revisions"]}}
        base_patch = None
        if not t["revision"] and t["spec"].get("continue_from"):
            base_patch, note = self._continuation(t)
            files["CONTINUATION.json"] = note
        if t["revision"] and t["review"]:
            files["REVIEW.json"] = t["review"]
            files["PREVIOUS_RESULT.json"] = t["result"] or {}
            prev = paths.WORKSPACES / tid / "patch.diff"
            if prev.exists():
                base_patch = prev.read_text()
                files["PREVIOUS_PATCH_APPLIED.txt"] = "Your previous patch is already applied in this workspace.\n"
        build = lambda: self._ws(tid, "author", base_patch)  # noqa: E731
        try:
            ws = build()
        except BasePatchConflict as e:
            # The base patch no longer applies to current main, typically because overlapping work was
            # merged since it was written (2026-12-16). This is a task-level operational failure: it must
            # never end the run.
            why = f"base patch no longer applies to current main: {e}"[:400]
            self.state.event("base_patch_conflict", self.run_id, tid, revision=t["revision"], detail=why)
            if t["revision"]:
                self.hold(tid, "the previous revision's patch no longer applies to current main (overlapping "
                          "work was merged since). The patch, review and result are preserved; recovery needs "
                          "an operator or owner decision. " + why)
                return
            # continue_from: start fresh, and say why the earlier patch was not carried over
            files["CONTINUATION.json"] = dict(files.get("CONTINUATION.json") or {}, applied=False,
                                              reason=why, message="")
            base_patch = None
            build = lambda: self._ws(tid, "author", None)  # noqa: E731
            ws = build()
        out = self.invoke(author, "author", tid, ws, "result", files, rebuild=build)
        ws = self._last_ws[(tid, "author")]
        if not out.ok:
            self.fail_or_defer(tid, out, "author")
            return
        patch, names = workspace.extract_patch(ws)
        chk = workspace.check_patch(self.policy, patch, names, t["spec"]["scope_paths"])
        (paths.WORKSPACES / tid / "patch.diff").write_text(patch)
        (paths.WORKSPACES / tid / f"patch-check-r{t['revision']}.json").write_text(json.dumps(chk.__dict__, indent=1))
        if not chk.ok:
            self.state.event("patch_rejected", self.run_id, tid, problems=chk.problems)
            self.finish(tid, "REJECTED", "patch violates policy: " + "; ".join(chk.problems)[:500])
            return
        res = out.structured
        if res.get("status") in ("failed", "blocked"):
            self.state.upsert_task(tid, result=res)
            self.finish(tid, "FAILED" if res["status"] == "failed" else "BLOCKED",
                        f"author reported {res['status']}: {res.get('blocker') or res.get('summary', '')[:300]}")
            return
        self.state.upsert_task(tid, step="AUTHORED", result=res, patch_sha=chk.sha)

    def pick_reviewer(self, spec: dict, author: str) -> tuple[str | None, str]:
        want = spec["reviewer"]
        needs_x = spec.get("requires_cross_provider_review") or any(
            scope_overlaps(g, pat) for g in spec["scope_paths"]
            for pat in self.policy.data["merge"].get("require_cross_provider_for", []))
        fam = lambda n: providers.make(n, self.cfg, False).cross_provider_family  # noqa: E731
        candidates = [want] + [p for p in ("codex", "antigravity", "claude") if p != want]
        for c in candidates:
            if needs_x and fam(c) == fam(author):
                continue
            ok, _ = self.provider_allowed(c)
            if ok:
                label = "cross-provider" if fam(c) != fam(author) else "same-provider fresh session"
                return c, label
        return None, "cross-provider reviewer required but unavailable" if needs_x else "no reviewer available"

    def review_step(self, tid: str):
        t = self.state.task(tid)
        self.state.upsert_task(tid, step="REVIEWING")
        reviewer, label = self.pick_reviewer(t["spec"], t["author"])
        if reviewer is None:
            self.finish(tid, "DEFERRED", f"awaiting review: {label}", keep_step="AUTHORED")
            return
        patch = (paths.WORKSPACES / tid / "patch.diff").read_text()
        build = lambda: self._ws(tid, "review", patch)  # noqa: E731
        out = self.invoke(reviewer, "reviewer", tid, build(), "review",
                          {"TASK.json": t["spec"], "AUTHOR_RESULT.json": t["result"], "PATCH.diff": patch},
                          rebuild=build)
        if not out.ok:
            self.fail_or_defer(tid, out, "reviewer", keep_step="AUTHORED")
            return
        rv = dict(out.structured)
        rv["_reviewer"] = reviewer
        rv["_independence"] = label
        self.state.upsert_task(tid, step="REVIEWED", review=rv, reviewer=reviewer)

    def integrate_step(self, tid: str):
        t = self.state.task(tid)
        spec = t["spec"]
        patch = (paths.WORKSPACES / tid / "patch.diff").read_text()
        if spec["integration"] != "pr":
            self.finish(tid, "DONE", "accepted; no repository integration requested")
            return
        if not patch.strip():
            self.finish(tid, "FAILED", "integration requested but the accepted work produced no artifacts")
            return
        chk = workspace.check_patch(self.policy, patch, workspace.patch_paths(patch), spec["scope_paths"])
        if not chk.ok or chk.sha != t.get("patch_sha"):   # re-check at integration time (R2)
            self.finish(tid, "REJECTED", "patch re-check failed at integration: " +
                        ("; ".join(chk.problems) or "patch changed since review")[:400])
            return
        if not self.integrate_enabled:
            self.finish(tid, "DONE", "accepted (dry run: integration skipped)")
            return
        try:
            info = integrate.open_pr(self.policy, self.cfg, t, patch, self.run_id)
        except integrate.VerificationInterrupted as e:
            # The checks were cut off (e.g. a throttled machine), not failed: keep the reviewed work and
            # retry verification later. At most one attempt per task per run.
            self.integration_attempted.add(tid)
            self.finish(tid, "DEFERRED", f"{e}; will re-verify"[:500], keep_step="INTEGRATING")
            return
        except Exception as e:  # noqa: BLE001
            self.finish(tid, "FAILED", f"integration failed: {e}"[:500])
            return
        self.state.upsert_task(tid, branch=info["branch"], pr_url=info["pr_url"], commit_sha=info["sha"])
        info["merged"] = False
        merged = ""
        if self.policy.authority("delegated_merge"):
            ok, why = integrate.merge_if_eligible(self.policy, self.cfg, self.state.task(tid), info, self.run_id)
            info["merged"] = ok
            merged = f"; merged {why}" if ok else f"; not merged: {why}"
        self._save_integration(tid, info)
        self.finish(tid, "DONE", f"PR {info['pr_url']} @ {info['sha'][:12]} verify={info['verify_summary']}{merged}")

    def _save_integration(self, tid: str, info: dict):
        f = paths.WORKSPACES / tid / "integration.json"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(json.dumps(info, indent=1, default=str))

    def merge_sweep(self):
        """Retry delegated merge for accepted lab PRs still open (e.g. main moved, or the owner
        activated delegated merge later). Never blocks research: failures are recorded and skipped."""
        if not self.policy.authority("delegated_merge") or self.dry_run or not self.integrate_enabled:
            return
        for r in self.state.conn.execute("SELECT id FROM tasks WHERE status='DONE' AND pr_url IS NOT NULL"):
            f = paths.WORKSPACES / r["id"] / "integration.json"
            if not f.exists():
                continue
            info = json.loads(f.read_text())
            if info.get("merged") or info.get("closed"):
                continue
            try:
                state = integrate.pr_state(info["pr_url"])
                if state != "OPEN":
                    info["merged" if state == "MERGED" else "closed"] = True
                    self._save_integration(r["id"], info)
                    continue
                ok, why = integrate.merge_if_eligible(self.policy, self.cfg, self.state.task(r["id"]), info,
                                                      self.run_id)
            except Exception as e:  # noqa: BLE001
                ok, why = False, f"sweep error: {e!r}"[:300]
            info["merged"] = ok
            self._save_integration(r["id"], info)
            self.state.event("merge_sweep", self.run_id, r["id"], merged=ok, detail=why[:300])
            self.log(f"  merge sweep {r['id']}: {'merged ' if ok else 'not merged: '}{why[:160]}")

    def fail_or_defer(self, tid: str, out: providers.Outcome, role: str, keep_step: str | None = None):
        if out.provider_state in ("SKIPPED", "RATE_LIMITED", "WEEKLY_LIMIT_REACHED", "AUTHENTICATION_REQUIRED",
                                  "CONFIGURATION_INVALID"):
            self.finish(tid, "DEFERRED", f"{role} deferred: {out.error}"[:400], keep_step=keep_step or "PLANNED")
        else:
            self.consecutive_failures += 1
            self.finish(tid, "FAILED", f"{role} invocation failed: {out.error}"[:400])

    def hold(self, tid: str, reason: str):
        """Park a task for operator recovery. A HELD task keeps its step, patch and records; the runner
        never resumes it and it cannot be a continue_from source until `labctl release-task`."""
        self.state.upsert_task(tid, status="HELD", outcome=("held (operational): " + reason)[:600])
        self.state.event("task_held", self.run_id, tid, reason=reason[:600])
        self.log(f"  task {tid} HELD: {reason[:200]}")

    def finish(self, tid: str, status: str, outcome: str, keep_step: str | None = None):
        f = {"status": status, "outcome": outcome}
        if keep_step:
            f["step"] = keep_step
        elif status == "DONE":
            f["step"] = "DONE"
        self.state.upsert_task(tid, **f)
        self.state.event("task_" + status.lower(), self.run_id, tid, outcome=outcome)
        if status == "DONE":
            self.consecutive_failures = 0
        if not self.dry_run:
            beads.sync(self.state.task(tid))
        self.log(f"  task {tid} -> {status}: {outcome[:160]}")

    # ------------------------------------------------------------------
    # main entry
    # ------------------------------------------------------------------
    def run(self, max_iterations: int | None = None, resume_deferred: bool = True) -> str:
        paths.ensure_dirs()
        lock = open(paths.LOCK_FILE, "w")
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            self.log("another lab run holds the lock; exiting")
            return "LOCKED"
        paths.PID_FILE.write_text(str(os.getpid()))
        for note in self.state.recover():
            self.log("recovery: " + note)
        self.run_id = f"run-{dt.datetime.now():%Y%m%d-%H%M%S}-{uuid.uuid4().hex[:4]}"
        self.t_start = time.time()
        self.state.start_run(self.run_id, today(), self.dry_run, self.policy.sha)
        self.log(f"{self.run_id} started (dry_run={self.dry_run}, policy={self.policy.sha[:12]})")
        status, note = "COMPLETED", ""
        try:
            workspace.ensure_integration_clone(self.policy)
            workspace.fetch(self.policy, ["refs/heads/main"] + [e["ref"] for cs in
                            self.policy.data["context_sets"].values() for e in cs.get("extra", [])])
            self.merge_sweep()
            limit = max_iterations or self.cfg["schedule"]["iterations"]
            while self.iterations < limit:
                self.check_controls()
                self.budget_left()
                if self.consecutive_failures >= 3:
                    raise Stop("three consecutive failures; treating as blocker", kind="BLOCKER")
                self.iterations += 1
                self.log(f"iteration {self.iterations}")
                pending = [t for t in self.state.open_tasks()
                           if t["status"] in ("OPEN", "IN_PROGRESS") or (resume_deferred and t["status"] == "DEFERRED")]
                tid = None
                for t in pending:
                    if t["status"] == "DEFERRED":
                        # Resume only if the step that blocked it can now actually proceed.
                        if t["step"] == "AUTHORED":
                            ready = self.pick_reviewer(t["spec"], t["author"])[0] is not None
                        elif t["step"] == "INTEGRATING":
                            ready = t["id"] not in self.integration_attempted   # no agent needed
                        else:
                            ready = self.provider_allowed(t["author"])[0]
                        if not ready:
                            continue
                    tid = t["id"]
                    self.log(f"  resuming {tid} at {t['step']}")
                    break
                if tid is None:
                    plan = self.plan()
                    if plan is None:
                        continue
                    if plan["decision"] == "stop":
                        note = "coordinator: " + plan.get("stop_reason", "")
                        self.log("  " + note)
                        break
                    tid = self.new_task(plan["task"])
                    if self.state.task(tid)["status"] == "REJECTED":
                        continue
                try:
                    self.run_task(tid)
                except TaskError as e:   # recoverable and confined to this task: hold it, go on
                    self.hold(tid, f"recoverable task error: {e}")
        except Stop as s:
            status, note = s.kind, str(s)
            self.log(f"stopping: {s}")
        except Exception as e:  # noqa: BLE001
            status, note = "ERROR", repr(e)[:500]
            self.log(f"ERROR: {e!r}")
            raise
        finally:
            try:
                self.merge_sweep()  # also after the last iteration (or a budget stop)
            except Exception as e:  # noqa: BLE001
                self.log(f"merge sweep failed: {e!r}")
            self.state.end_run(self.run_id, status, note)
            paths.PID_FILE.unlink(missing_ok=True)
            paths.STOP_FILE.unlink(missing_ok=True)
            fcntl.flock(lock, fcntl.LOCK_UN)
        return status


# Word-boundary patterns over the whole task text (fail closed: false positives only cost a task).
GATE_PATTERNS = {
    "J1.2": r"\bj1\.2\b|\bj1-d\b|stage j1\.2",
    "J2": r"\bj2\b|benchmarks/j2/submissions|stage1/[a-z0-9]+-j2",
    "J3": r"\bj3\b|issue\s*#\s*9\b",
    "new-formal-benchmark": r"new (formal )?benchmark|\bj[4-9]\b|stage ?0 spec(ification)? for a new",
    "frozen-spec-amendment": r"stage0_spec_v0\.[3-9]|stage0_amendment|amend(ing|ment)? (to |of )?the (frozen )?(stage ?0 )?spec",
    "external-publication": r"publish(ing)? (it )?(externally|publicly|to arxiv)|submit(ting)? to (a |the )?journal|press release|post(ing)? (on|to) (social media|twitter|x\.com|reddit|hacker news)",
    "repository-visibility": r"visibility|make (the )?repo(sitory)? public",
    "credentials-or-access": r"credential|api[ _-]?key|ssh key|access token|oauth|collaborator|permissions? (grant|change)",
    "governance-change": r"agents\.md|claude\.md|gemini\.md|policy\.toml|approve-policy|delegated[ _-]merge|unattended[ _-]scheduling|cross-model-protocol",
}


def _glob_prefix(g: str) -> str:
    return re.split(r"[*?\[]", g, maxsplit=1)[0]


def scope_overlaps(scope: str, pattern: str) -> bool:
    """True if any path matched by `scope` could also match `pattern` (prefix overlap)."""
    a, b = _glob_prefix(scope), _glob_prefix(pattern)
    return a.startswith(b) or b.startswith(a)


def steering_text() -> tuple[str, list[Path]]:
    notes = sorted(paths.INBOX.glob("*.md"))
    recent = sorted(paths.INBOX_DONE.glob("*.md"))[-3:]
    parts = []
    for f in recent:
        parts.append(f"## (previously seen) {f.name}\n\n{f.read_text()}")
    for f in notes:
        parts.append(f"## NEW: {f.name}\n\n{f.read_text()}")
    return ("\n\n".join(parts) or "(no steering notes; continue authorized work)") + "\n", notes


def backlog_text() -> str:
    f = paths.LAB_HOME / "BACKLOG.md"
    base = f.read_text() if f.exists() else (paths.LAB_SRC / "BACKLOG.md").read_text()
    return base + "\n\n## Beads ready (neutral)\n\n" + beads.ready_text()
