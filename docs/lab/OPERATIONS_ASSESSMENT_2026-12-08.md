# Lab operational and scientific health assessment — 2026-12-08

Requested by the owner on 2026-12-08, after the scientific advisor saw no new independently reviewable evidence for 2026-12-05 to 2026-12-07. The assessment covers 2026-12-04 to 2026-12-08. Sources:
- the runner's state database (runs, tasks, invocations, events);
- invocation logs and the launchd logs;
- `main` history.

**Confirmed** means the runner's logs or code show the cause directly. **Hypothesis** means it was inferred and not verified.

## 1. What happened each day

| Day | Run | Ended | Integrated work | Advisor handoff |
|---|---|---|---|---|
| 12-04 | started 08:00 | 11:21, after Claude's 5-hour usage limit stopped the coordinator | A1 J1.1 Stage 3 review (PR #51) | READY, published 11:21 |
| 12-05 | started 08:00 | 08:52, BLOCKER | none | COMPLETED_WITH_ERRORS, published 08:52 |
| 12-06 | started 08:00 | 09:31, BLOCKER | none | COMPLETED_WITH_ERRORS, published 09:31 |
| 12-07 | started 08:00 | 13:08, all 6 iterations used | D1 r2 (PR #55), D2 Section 3 (PR #56) | **not published** |
| 12-08 | started 08:00 | 13:46, all 6 iterations used | B4k steps 1, 2, 3a (PRs #58–#60), B6d stage 1 (PR #61) | READY, published 13:50 |

Every scheduled cycle started. Today's improvement came from the smaller, staged tasks and the 60-minute limit, both in place from 2026-12-07. The new evidence exists: **B4k and B6d produced reviewed, integrated results on 2026-12-08.**

## 2. Confirmed causes

1. **2026-12-07 handoff lost to one network failure.** *Confirmed* (launchd error log). Research finished and the reporter wrote the report. The first `git fetch` of the publish step then failed: `ssh: Could not resolve hostname github.com`. Network git operations had no retry. The exception ended the process, so no report, manifest or public snapshot was published. The integrated work of 12-07 is on `main` but was never handed to the advisor.
2. **2026-12-06 day lost to one oversized task.** *Confirmed.* The B4k author ran 45 minutes and timed out. The runner then re-ran the identical invocation, which timed out again, for 90 minutes in all. The timeout was classified as the provider being "temporarily unavailable", so Claude was parked for 30 minutes. The coordinator could not plan while Claude was parked, and its skipped attempts counted toward "three consecutive failures". The run stopped as BLOCKER at 09:31, with 6.5 hours of window left. In the author log, the author was polling long background eigen/inertia batches and running the full repository checks inside its own invocation.
3. **2026-12-05 day lost to Claude's 5-hour usage limit.** *Confirmed.* The limit was reached at 08:40 and reset at 12:10, inside the window. The run stopped as BLOCKER at 08:52 instead of waiting. The same limit stopped the 12-04 run at 11:20. *Hypothesis:* heavy Claude authoring early in the day (several 30–45-minute invocations) reaches the subscription's 5-hour window.
4. **D1 r2 deferred on 12-05, then rejected.** *Confirmed.* Both cross-provider reviewers had used their weekly allowance of 16 invocations. The task was later rejected for exceeding 2 MB.
5. **Patch-size rejections after complete work.** *Confirmed.*
   - D2 r1 was rejected after three revisions for having 66 changed files, against a limit of 60.
   - D1 r2 was rejected as too large.

   Authors were never told the limits, and the runner checks them only after the work is done.
6. **Planned tasks rejected by the closed-gate screen for naming a file.** *Confirmed.* A1 retry on 12-04 and D2 r0 on 12-07 named the repository's agent-instruction file when citing the mandatory checks. The screen rejects that by design, and correctly so. The coordinator was not told to avoid it.
7. **Work repeated instead of resumed.** *Confirmed.* A re-planned task always started from a fresh snapshot, even when the earlier attempt had sound work:
   - B4k step 1 was rejected because the revision budget ran out after the reviewer found it mostly sound (87 min). It was then redone from scratch.
   - D2 went through r0, r1 and r2.
   - B6d was attempted twice on 12-03.
8. **Unused window.** *Confirmed.* On 12-07 and 12-08 the run reached the policy ceiling of 6 iterations at about 13:00, with three hours of window left. On 12-08 an authored audit (t1208-cb1519) waited for review because both cross-provider reviewers had reached their policy ceiling of 4 invocations a day.

Not a cause: GitHub synchronization other than 12-07. The advisor guidance import and public snapshots worked on every other day.

## 3. Throughput, 2026-12-04 to 2026-12-08

Invocation-minutes come from the runner's start and end times. Token counts are provider-reported and are not comparable across providers. Codex counts cached context differently. No provider exposes remaining quota, so quota percentages are **not available** and are not estimated here.

| Provider | Kind of work | Invocations | Minutes |
|---|---|---|---|
| Claude | Track B science (author, reviewer) | 17 | 450 |
| Claude | Track D publication | 10 | 255 |
| Claude | Track A review science | 2 | 16 |
| Claude | coordination and reporting | 18 | 36 |
| Codex | review (B, D) | 10 | 80 |
| Antigravity | review and authoring (A, B, D) | 11 | 123 |

- **Total:** 68 invocations, about 960 invocation-minutes.
- **Orchestration (planning and reporting):** about 4% of the time. The lab is not spending disproportionately on orchestration.
- **Where the time went, by the task's final outcome:**

  | Outcome | Minutes | Share |
  |---|---|---|
  | integrated (DONE) | 492 | 51% |
  | later rejected | 305 | 32% |
  | failed | 102 | 11% |
  | deferred | 24 | |
  | orchestration | 36 | |

  More than half of the rejected time came from patch-size limits the authors had not been told about (about 187 min).
- **Integrated investigations:** 8 tasks:
  - B4s, authored on 12-03 and integrated on 12-04;
  - A1;
  - D1 r2;
  - D2 Section 3;
  - B4k steps 1, 2 and 3a;
  - B6d stage 1.
- **Reviews completed:** 22 (Codex 10, Antigravity 9, Claude fresh-session 3).
- **Failed or rejected:**

  | Task | What happened | Cause |
  |---|---|---|
  | B4k (t1205-1d74d1) | timeout | oversized task, operational |
  | D1 r2 (t1205-e2cc5c) | rejected | patch size |
  | D2 r0 (t1207-5cd314) | rejected | gate-screen wording |
  | D2 r0 re-plan (t1207-960766) | rejected by reviewer | the author's build wrote outside scope |
  | D2 r1 (t1207-9cd418) | rejected | patch size |
  | B4k step 1 (t1208-d48408) | rejected | revision budget exhausted |
  | A1 retry (t1204-a13dd2) | rejected | gate-screen wording |

  None of these is a negative scientific finding.

## 4. Scientific priorities and dependencies

The status table "Workstream status and order" in the lab backlog is the working version. In summary:

- **Can proceed now, independently:**
  - B6d stage 2: converged solves on the coarser and larger grids, then the two-centre exterior boundary.
  - D2 sections, one per task.
  - The D3 first draft.
  - The C1 novelty matrix.
  - D1 mapping as reviews land.
- **Waiting only for reviewer capacity:** the B4k→B4s consistency audit (t1208-cb1519). Its author result is 42 statements consistent, 7 needing qualification and 0 contradicted. B4k step 3b follows it: h=0.1, r_max=60, and the unexplained floating-pair rule (a) failure at N=599.
- **Sequenced after another result:** B6b, after B6d stage 2, because it combines the scalar force with the postulated tensor sector. It stays explicitly conditional on that postulated sector, and no sector or coupling may be added to obtain agreement. C2 reference verification comes once the drafts' references settle, before the 12-21 cutoff.
- **Genuinely blocked:** nothing. The ceilings in §5 limit speed, not feasibility.

## 5. Corrections

Merged with PR "lab: resilient execution and handoff" (owner merge required, because it changes runner code). Every correction has a regression test: 71 of 71 lab tests pass, 7 of them new.

| Problem | Correction | Test |
|---|---|---|
| Lost handoff on a network error (12-07) | Network git operations (fetch and push) retry transient failures with backoff, about 8 minutes in all. A handoff that still fails is queued and published at the start of the next run, before research, from the screened deterministic summary. That run's report lists it under "Catch-up handoffs". A failed public snapshot no longer ends the process. | network retry; queued handoff caught up; a still-failing one stays queued |
| Identical retry of a timed-out invocation and a provider parked for a timeout (12-06) | A wall-clock timeout is task-level: no identical retry, no change to the provider's state. Stalls (no output for 20 min) keep one retry. | timeout not retried, provider stays available |
| Day ended while the coordinator's provider was briefly limited (12-05, 12-06) | Before planning, the run waits for a known reset that falls inside the research window, honouring stop, pause and budget. Otherwise it ends with the actual reason. The coordinator is never switched to another provider. | waits for a reset inside the window; ends with the reason when outside |
| Work repeated after rejection or timeout | `continue_from` in the plan: the new task starts from the earlier attempt's last patch (taken from its workspace if it timed out), with its review and outcome. The patch must stay inside the new task's scope and pass every content rule; size limits are exempt, because trimming is often the point. Nothing is integrated without the new task's own full check and review. | applies the earlier patch; refuses an out-of-scope one; ignores unknown ids |
| Patch limits discovered after the work | Authors receive `.lab/LIMITS.json` (files, bytes, minutes, revision), are told to measure a small case before sizing a run, never to poll long background jobs, and to report `partial` rather than run out of time. The coordinator sizes tasks to the same limits. | covered by the loop tests |
| Gate-screen rejections from wording | The coordinator is told to name the check commands, never the agent-instruction files. The screen itself is unchanged. | n/a (instruction) |
| Reviews planned beyond capacity | The coordinator plans no more cross-provider reviews than the reviewers' daily capacity, and checks STATE.md for an existing answer before planning new work. | n/a (instruction) |
| Status reaching the advisor | `labctl handoff-note`: an operator note queued for the next handoff. It is screened with the report, published once, and withheld if unsafe. | screened, published once, unsafe note withheld |

Unchanged: scientific verification, the three mandatory checks at integration, independence requirements, preregistered acceptance criteria, the disclosure filter and the advisor contract. The contract gains one paragraph describing catch-up handoffs and operator notes.

## 6. Needs the owner

- **Merge the corrections PR** before the next 08:00 run (owner-only path).
- **OD-004 (open):** raise the policy's daily ceilings for the milestone period. The proposal is iterations 6→9, invocations 30→40, and Codex and Antigravity 4→6 a day each; Claude stays at 26. These ceilings are now the main limit on reviewed output. It needs a policy change and `labctl approve-policy`. Recommended: (a). Nothing is blocked if it is declined.

## 7. Plan to 2026-12-12

1. **12-09:** cross-provider review of the B4k→B4s audit. B6d stage 2. A D2 section (C1a or B6/B6c/B6d). The C1 novelty matrix. The 12-07 catch-up handoff is published at the start of the run.
2. **12-10 and 12-11:** B4k step 3b. The remaining D2 sections. The D3 first draft. D1 mapping of the new reviews.
3. **12-12:** internal assessment and initial drafts, as planned. The evidence cutoff remains 12-21.
