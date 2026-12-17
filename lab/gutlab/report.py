"""End-of-day reports.

* Operational sections (invocations by provider/model, usage REPORTED vs ESTIMATED, PRs,
  SHAs, failures, provider states, deferred tasks) are generated deterministically from
  the state DB — they are facts, not model output.
* Scientific sections are drafted by a fresh Claude reporter session from the day's
  structured results and reviews, then secret/protected-scanned.
* Two outputs: a detailed local report (LAB_HOME/reports) and a sanitized repository copy
  (reports/daily/YYYY-MM-DD.md) suitable for GPT-6.2 review.
"""

from __future__ import annotations

import datetime as dt
import json
from collections import Counter, defaultdict
from pathlib import Path

from . import paths, workspace
from .state import State


def operational(state: State, day: str) -> str:
    inv = state.invocations_for_day(day)
    tasks = state.tasks_for_day(day)
    by = Counter((i["provider"], i["model"] or "?", i["status"]) for i in inv)
    tok = defaultdict(lambda: {"reported": 0, "none": 0})
    cost = defaultdict(float)
    for i in inv:
        tok[i["provider"]]["reported" if i["usage_kind"] == "reported" else "none"] += 1
        if i["cost_estimate"]:
            cost[i["provider"]] += i["cost_estimate"]
    runs = [dict(r) for r in state.conn.execute("SELECT * FROM runs WHERE day=? ORDER BY started", (day,))]
    L = [f"## Operations — {day}", "", "### Runs"]
    for r in runs:
        dur = ((r["ended"] or r["started"]) - r["started"]) / 60
        L.append(f"- `{r['id']}` {r['status']} ({dur:.0f} min){' DRY-RUN' if r['dry_run'] else ''} "
                 f"policy `{(r['policy_sha'] or '')[:12]}` — {r['note'] or ''}")
    L += ["", "### Agent invocations (provider · model · status → count)"]
    L += [f"- {p} · {m} · {s}: {n}" for (p, m, s), n in sorted(by.items())] or ["- none"]
    L += ["", "### Usage",
          "Counts below are invocation counts (estimated consumption). Token usage is "
          "*provider-reported* only where the CLI emitted it; cost figures are Claude Code client-side "
          "estimates, not billing data, and do not apply to subscription quotas."]
    for p, d in sorted(tok.items()):
        L.append(f"- {p}: {d['reported']} invocations with reported token usage, {d['none']} without"
                 + (f"; client estimate ${cost[p]:.2f}" if cost[p] else ""))
    L += ["", "### Provider availability"]
    for n in ("claude", "codex", "antigravity"):
        p = state.provider(n)
        ra = dt.datetime.fromtimestamp(p["retry_after"]).isoformat(timespec="minutes") if p["retry_after"] else "-"
        rep = p.get("reported") or "not exposed by provider"
        L.append(f"- {n}: **{p['state']}** {p['reason'][:120]} · retry after {ra} · reported limits: {rep}")
    L += ["", "### Tasks"]
    for t in tasks:
        rv = t.get("review") or {}
        L.append(f"- `{t['id']}` [{t['track']}] {t['title']} — **{t['status']}** "
                 f"(author {t['author']}, reviewer {t.get('reviewer') or '-'}"
                 f"{' — ' + rv.get('_independence', '') if rv else ''}) "
                 f"{t.get('pr_url') or ''} {('`' + t['commit_sha'][:12] + '`') if t.get('commit_sha') else ''}")
        if t.get("outcome"):
            # Rejection reasons name closed gates; the shared report states only the class of rule.
            oc = ("rejected by the policy screen (closed-gate or path rule); details in the local log"
                  if t["status"] == "REJECTED" else t["outcome"][:300])
            L.append(f"  - {oc}")
    fails = [i for i in inv if i["status"] != "OK"]
    L += ["", "### Failures, interruptions, deviations"]
    fl = [f"- run `{r['id']}` ended {r['status']}: {(r['note'] or '')[:300]}"
          for r in runs if r["status"] in ("ERROR", "INTERRUPTED")]   # a crash is a failure even with no failed invocation
    fl += [f"- invocation {i['id']} {i['provider']}/{i['role']}: {i['status']} — {(i['error'] or '')[:200]}"
           for i in fails]
    for r in state.conn.execute("SELECT task_id, data FROM events WHERE kind='task_held' "
                                "AND date(t,'unixepoch','localtime')=? ORDER BY id", (day,)):
        fl.append(f"- task {r['task_id']} HELD for recovery: {json.loads(r['data']).get('reason', '')[:300]}")
    L += fl or ["- none"]
    L += ["", "### Advisor guidance (GPT-6.2)"]
    gl = [dict(r) for r in state.conn.execute(
        "SELECT e.kind, e.data FROM events e WHERE e.kind IN ('guidance_processed','guidance_disposition',"
        "'owner_decision_opened') AND date(e.t,'unixepoch','localtime')=? ORDER BY e.id", (day,))]
    for g in gl:
        d = json.loads(g["data"])
        if g["kind"] == "guidance_processed":
            # Only accepted files are named; others are described neutrally (their names or reasons
            # could carry restricted markers and would block publication of the whole report).
            if d["verdict"] == "ACCEPTED":
                L.append(f"- received `{d['path']}` (blob `{d['blob'][:12]}`): **ACCEPTED**"
                         + (f" — {'; '.join(d['notes'])}" if d["notes"] else ""))
            else:
                L.append(f"- a guidance file (blob `{d['blob'][:12]}`) was **{d['verdict']}**; "
                         "details in the local log")
        elif g["kind"] == "guidance_disposition":
            L.append(f"- {d['disposition'].upper()}: {d['recommendation'][:200]} — {d['reason'][:300]}")
        else:
            L.append(f"- owner decision opened: {d['id']} {d['question']}")
    if not gl:
        L.append("- no new advisor guidance processed today")
    deferred = [t for t in state.open_tasks() if t["status"] == "DEFERRED"]
    L += ["", "### Deferred (awaiting provider / independent review)"]
    L += [f"- `{t['id']}` {t['title']} — {t['outcome']}" for t in deferred] or ["- none"]
    return "\n".join(L) + "\n"


def day_payload(state: State, day: str) -> dict:
    tasks = state.tasks_for_day(day)
    inv = [{k: i[k] for k in ("id", "task_id", "role", "provider", "model", "status", "exit_code", "usage_kind",
                              "error")} for i in state.invocations_for_day(day)]
    for i in inv:
        i["error"] = (i["error"] or "")[:300]
    events = [dict(r) for r in state.conn.execute(
        "SELECT e.t, e.task_id, e.kind, e.data FROM events e JOIN runs r ON e.run_id=r.id WHERE r.day=? ORDER BY e.id",
        (day,))]
    runs = [{k: r[k] for k in ("id", "status", "note", "dry_run")} for r in
            state.conn.execute("SELECT * FROM runs WHERE day=? ORDER BY started", (day,))]
    provs = {n: {k: state.provider(n).get(k) for k in ("state", "reason", "retry_after", "reported")}
             for n in ("claude", "codex", "antigravity")}
    return {"day": day,
            "note": ("'author'/'reviewer' on a task are the providers actually used; the spec holds the planned "
                     "assignment. Reassignments and stops are recorded in events/invocations/runs."),
            "tasks": [{k: t.get(k) for k in ("id", "track", "title", "status", "step", "author", "reviewer",
                                             "spec", "result", "review", "outcome", "pr_url", "commit_sha")}
                      for t in tasks],
            "invocations": inv, "events": events, "runs": runs, "providers": provs}


WITHHELD_SECTION = ("(withheld: this task's section failed the disclosure screen; nothing from it is shown. "
                    "The owner has the local copy.)")


def _task_section(t: dict) -> str:
    """One task's recorded results, complete. Nothing is truncated and no caveat is dropped."""
    res = t.get("result") or {}
    rv = t.get("review") or {}
    L = [f"### {t['title']}",
         f"- status {t['status']} / {t['step']}; author {t['author']}; review: "
         + (f"{rv.get('verdict')} by {rv.get('_reviewer', '?')} ({rv.get('_independence', '')})" if rv else "none yet"),
         "", "Author summary:", "", res.get("summary") or "(no result)", ""]
    claims = res.get("claims") or []
    if claims:
        L.append("Claims as recorded by the author (kind; scope; confidence; evidence):")
        for c in claims:
            L.append(f"- {c.get('kind', '?')}: {c.get('statement', '')} — scope: {c.get('scope', '')}; "
                     f"confidence: {c.get('confidence', '')}; evidence: {c.get('evidence', '')}")
        L.append("")
    for title, key in (("Negative results", "negative_results"), ("Open questions", "open_questions")):
        if res.get(key):
            L += [f"{title}:"] + [f"- {x}" for x in res[key]] + [""]
    if res.get("blocker"):
        L += [f"Blocker: {res['blocker']}", ""]
    if rv:
        L += ["Reviewer summary:", "", rv.get("summary") or "(none)", ""]
        fs = rv.get("findings") or []
        if fs:
            L.append("Reviewer findings (severity; target; requested action):")
            for f in fs:
                L.append(f"- [{f.get('severity', '?')}] {f.get('id', '')} {f.get('target', '')}: {f.get('finding', '')} "
                         f"Evidence: {f.get('evidence', '')} Requested: {f.get('requested_action', '')} "
                         f"(confidence {f.get('confidence', '')})")
            L.append("")
    return "\n".join(L)


def deterministic_sections(state: State, day: str, screen=None) -> tuple[str, int]:
    """Fallback when the Claude reporter is unavailable: the day's structured results and reviews,
    complete and uninterpreted. With a disclosure `screen`, each task section is screened on its own
    (content and references); a failing section is replaced as a whole by a neutral notice. Returns
    (text, number of withheld sections)."""
    L = ["## Scientific summary (deterministic fallback; no reporter narrative)", "",
         "The model reporter was unavailable. Below are the day's task results and reviews as recorded, "
         "complete and without further interpretation. Claims carry the author's own kind, scope and "
         "confidence; none is promoted by appearing here.", ""]
    withheld = 0
    for t in state.tasks_for_day(day):
        if t["status"] == "REJECTED":
            continue
        sec = _task_section(t)
        if screen is not None and not screen.text(sec).ok:
            withheld += 1
            sec = f"### A task section was withheld\n\n{WITHHELD_SECTION}\n"
        L += [sec, ""]
    return "\n".join(L) + "\n", withheld


def deterministic_scientific(state: State, day: str) -> str:
    return deterministic_sections(state, day)[0]


def scientific_from(struct: dict) -> str:
    sec = lambda title, items: f"### {title}\n" + ("\n".join(f"- {x}" for x in items) if items else "- none") + "\n"  # noqa: E731
    return "\n".join([
        "## Scientific summary", "", struct.get("learned", ""), "",
        sec("New or revised mathematical statements", struct.get("statements", [])),
        sec("Numerical experiments and outcomes", struct.get("experiments", [])),
        sec("Negative results and counterexamples", struct.get("negative_results", [])),
        sec("Adversarial review findings", struct.get("review_findings", [])),
        sec("Confidence, assumptions and scope", struct.get("confidence_notes", [])),
        sec("Literature and novelty", struct.get("literature", [])),
        "### Publication progress\n" + struct.get("publication_progress", "") + "\n",
        sec("Unresolved obstacles", struct.get("obstacles", [])),
        sec("Next day's prioritized plan", struct.get("next_day_plan", [])),
        sec("Decisions for the owner / principal advisor", struct.get("decisions_needed", [])),
        "### Contributions by agent\n" + struct.get("agent_contributions", "") + "\n",
        sec("Disagreements between agents", struct.get("disagreements", [])),
        "### Proposed allocation for the next research day\n" + struct.get("proposed_allocation", "") + "\n",
    ])


def _execution(state: State, day: str) -> str:
    from .advisor import execution_status  # local: advisor imports this module's neighbours
    return execution_status(state, day)["status"]


def compose(state: State, day: str, scientific: str, run_id: str = "", status: str = "") -> str:
    ops = operational(state, day)
    head = (f"# Daily research report — {day}\n\n"
            + (f"- run_id: `{run_id}`\n- status: **{status}** (review readiness of the evidence)\n"
               f"- execution_status: {_execution(state, day)} (how the research runs ended; reported "
               "separately and not a scientific result)\n\n" if run_id else "")
            + "> Provisional, auto-generated by the research lab. "
            "Not peer-reviewed; research records are provisional until reviewed. Claude-only reviews are "
            "not cross-provider validation.\n\n")
    return (head + scientific + "\n" + ops).replace(str(paths.HOME), "~")


def write(state: State, day: str, scientific: str, out_repo_dir: Path | None = None) -> tuple[Path, Path | None]:
    full = compose(state, day, scientific)
    local = paths.REPORTS / f"{day}.md"
    local.write_text(full + f"\n\n---\nLocal detail: runs under `{paths.RUNS}`\n")
    shared = None
    if out_repo_dir:
        if workspace.secret_hits(full) or workspace.protected_hits(full):
            raise RuntimeError("report failed secret/protected scan; not written to repository copy")
        shared = out_repo_dir / "reports" / "daily" / f"{day}.md"
        shared.parent.mkdir(parents=True, exist_ok=True)
        shared.write_text(full.replace(str(paths.HOME), "~"))
    return local, shared
