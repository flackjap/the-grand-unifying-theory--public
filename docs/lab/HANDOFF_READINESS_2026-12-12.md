# Handoff readiness: root cause, fix and catch-up (2026-12-12)

Owner authorization of 2026-12-11 (forwarded advisor request): separate the execution status of a research day from the review readiness of its scientific handoff, recover the missed reviews, and keep every verification, disclosure and blindness safeguard.

## Confirmed root cause

The advisor suspected that failed or incomplete tasks were blocking the whole handoff. The code and the lab's run records show they were not.

- Failed, deferred, rejected and uncommitted tasks never affected the handoff status. They were already listed under `pending_not_ready` and excluded from evidence.
- The status was computed from the **runs** of the day alone. Any run that ended as `ERROR` or `BLOCKER` made the handoff `COMPLETED_WITH_ERRORS`, and `ready_for_review` was true only for `READY`.
- On 2026-12-10 and 2026-12-11 the one research run each day ended as `BLOCKER` with the note "coordinator provider unavailable for the rest of the research window: daily cap 24 reached (reporter reserve held back)". The coordinator had simply used its daily allowance after a productive day (six and five tasks integrated). That ordinary end of a day was classified as an error, and so the whole handoff was marked not ready.
- The same rule had already hidden evidence on 2026-12-07. That day's handoff was published late as a catch-up (`INCOMPLETE`) after a publication failure and was never reviewed. On 2026-12-05, 2026-12-06 and 2026-12-09 the rule also applied, but those handoffs listed no evidence.

Both affected manifests reported a passing disclosure self-test. Their listed evidence had passed the screen, and it was eligible on its merits.

## What changed

**Two independent properties.** Every daily manifest (schema `gutlab-daily-manifest/3`) now carries:

- `status` and `ready_for_review`, which describe the evidence handoff only;
- `execution_status` (`COMPLETED`, `COMPLETED_WITH_ERRORS`, `IN_PROGRESS`, `NO_RESEARCH_RUN`) and `execution` (each run's stop note, screened, and task outcome counts), which describe how the runs ended.

**READY now requires all of these, and nothing about the runs' stop reason:**

1. no research run of the day is still in progress;
2. the disclosure filter is certifiable (approved allowlist, passing self-test);
3. every candidate evidence ref resolves to its path (a broken ref makes the handoff `INCOMPLETE`, and the publisher refuses `READY` outright);
4. at least one artifact is listed; otherwise the status is `NO_ELIGIBLE_EVIDENCE`;
5. the whole report, including every path it names, passes the screen (the existing narrative and section gates still lower `READY` to `INCOMPLETE`).

**Evidence is stricter than before.** An artifact is a candidate only if its task finished (`DONE`), was integrated and has an accepting review. Before, a committed and accepted task in another state would have qualified. An execution failure can never promote incomplete work.

**Unchanged.** The disclosure allowlist, the self-test samples, whole-artifact screening, reference following, withholding without naming, the deterministic reporter fallback, the review-record rules, and the merge and verification gates are all exactly as before.

**Catch-up review handoffs.** A new command (`labctl review-catch-up`, which also runs automatically at the start of each daily run) collects evidence that an earlier non-READY daily handoff listed but no READY handoff ever listed. It applies these rules.

- Every item is re-checked: the task must still be `DONE` at the same integrated commit with an accepting review, the ref must resolve, and the artifact must pass today's screen.
- Artifacts withheld earlier were never listed, so they are never candidates.
- A task whose recorded results cannot be shown in full in the catch-up report is left out whole. No artifact is listed without the results and review it belongs to.
- The report and manifest go under `docs/research/daily-reports/catch-up/`. `LATEST.json` carries the catch-up manifest until the next daily handoff, which lists it under `open_catch_up_handoffs` until its guidance arrives.
- Each item keeps its original ref, research date, run id and report. Historical reports and manifests are never rewritten.
- A catch-up is published only when it is `READY`. An item handed over in a READY handoff is never offered again, which prevents duplicate reviews.

The advisor contract was updated accordingly.

## Regression tests

Eleven new tests in the lab suite (82 in total, all passing):

1. all tasks succeed, giving READY with execution COMPLETED;
2. a BLOCKER stop and a failed task, with one valid task, give READY with execution COMPLETED_WITH_ERRORS;
3. deferred, uncommitted and unreviewed tasks stay pending;
4. no eligible evidence gives NO_ELIGIBLE_EVIDENCE;
5. a missing allowlist or a failing self-test gives INCOMPLETE with no evidence;
6. mixed-scope and non-allowlisted content is withheld unnamed while clean evidence stays READY;
7. an unresolvable evidence ref gives INCOMPLETE, and the publisher refuses READY;
8. with the reporter unavailable, the deterministic fallback stays READY;
9. the catch-up recovers listed evidence exactly once, keeps withheld artifacts withheld, leaves history untouched, is listed by the next daily handoff, and accepts its guidance;
10. a catch-up re-checks the task records and publishes nothing unreviewable;
11. an execution failure never promotes committed but unfinished work, and a run in progress is never READY.

## Remaining limitations

- Five tasks from 2026-12-07 to 2026-12-11 are left out of the first catch-up (three claims-register revisions, the C1 novelty matrix revision and the technical-report Section 4 C1a part). Their recorded results reference files or directories that do not pass the disclosure screen as a whole, chiefly the claims register. Their artifacts did pass the screen individually, and the original daily reports (which did pass) describe them. Whether a narrower presentation is acceptable is a disclosure question for the owner. The lab does not decide it.
- A catch-up that a run's start publishes replaces `LATEST.json` only until that day's handoff, which then points to it. An advisor that reads only the newest manifest must follow `open_catch_up_handoffs`.
- `COMPLETED_WITH_ERRORS` still describes a run that ended on a provider cap. That is accurate but coarse, and the run notes give the reason.
