# Operations report, 2026-12-17: the 12-16 run failure, owner decisions and budgets

Coordination session on the night of 12-16 to 12-17, for the consolidated owner and advisor handoff. This report separates four kinds of item: what has been **merged**, what is **activated**, what is only **proposed**, and what **needs the owner**. Commit references are in §9.

## 1. State found

- **Repository.** Main is at `833bf23`, the 12-16 READY manifest. The runner's checkout was 49 commits behind main because the runner does not pull. Every commit since 12-12 is research output, so the runner had been executing the 12-12 code.
- **Policy.** v0.6 is approved (sha `8f6527f7…`) and matches the repository copy.
  - Ceilings: 9 iterations and 40 invocations a day.
  - Per provider a day: Claude 26, Codex 6, Antigravity 6.
  - Config weekly caps: Codex 24, Antigravity 24.
  - Claude reporter reserve: 2.
- **Scheduler.** launchd runs at 08:00, and research ends at 16:00.
- **Runs.**

  | Day | Result |
  |---|---|
  | 12-13 | BLOCKER: the Claude daily cap was reached. |
  | 12-14 | COMPLETED: the coordinator stopped because the iteration budget was used. |
  | 12-15 | BLOCKER: the Claude daily cap was reached. |
  | 12-16 | ERROR at 08:23. See §5. |

- **Finishing focus.** The operator note of 12-12 was consumed on 12-13. Since then the coordinator has planned only finishing work:
  - technical report sections 3 (the B4k part), 6, 8, 10 and 11;
  - register mappings D1 r6 to r9;
  - a correction to D3;
  - seven independent cross-provider verifications (B4k steps 4 and 5, 3c, B6d stage 2b, B6, and the corrections to the A–B report).
- **Open tasks.**
  - t1215-023286: IN_PROGRESS at AUTHORING, revision 1. See §6.
  - t1215-70327a: DEFERRED. This is technical report Section 2.

## 2. Owner decisions OD-005 to OD-009

All five are still OPEN in the register. They are recorded only through `labctl decide`, which requires an interactive terminal and a typed confirmation. I have not touched the register.

The register accepts **one option per decision**. The owner chose "A and C" for OD-008, so the commands below record A and put C in the note. C itself takes effect through the budget changes in §3.

Run these from `~/projects/the-grand-unifying-theory/repo/lab`, in your own terminal. A `!` command in the Claude session is not a TTY.

```
./labctl decide OD-005 --choice 2 --note "Owner 2026-12-14: option B. Only the 3 settings that pass the original strict step-1 tolerance are reported as proven under that rule; the other 9 are reported separately as passing the prospectively registered, print-aware tolerance; both criteria and their results are disclosed. No verdict, threshold or preregistered protocol is changed."
./labctl decide OD-006 --choice 1 --note "Owner 2026-12-14: option A. Additive LF-normalized SHA-256 manifest beside the untouched original. First verify and document that every discrepancy is line-ending normalization only and verify the committed bytes; stop and report if any discrepancy is not. Review before any affected claim is promoted."
./labctl decide OD-007 --choice 1 --note "Owner 2026-12-14: option A, conditional. Release only after establishing exact correspondence to the reviewed artifact and revision, authentic reviewer identity, provider, session, verdict and text, compliance with disclosure and blindness rules, and provenance sufficient for D1. If any condition fails, fall back to option B (a fresh independent cross-provider review). Never reconstruct a missing record."
./labctl decide OD-008 --choice 1 --note "Owner 2026-12-14: options A and C. Order: B4k steps 4 and 5 and their headline implications; B6d stages 2b to 2d for the boundary-sensitivity qualifications; independent review of the article; technical report sections by importance. Take account of the B4k step-3c finishing work. C: Codex 12/day (policy v0.7, pending approval), weekly caps Codex 64 and Antigravity 32, milestone period only."
./labctl decide OD-009 --choice 3 --note "Owner 2026-12-14: option C. Cross-provider review is required for sections with headline claims, in particular 3, 4 and 7. Other sections may enter the 12-28 package with explicit same-provider labels. The distinction is preserved, and no claim is promoted because its surrounding document was reviewed."
```

Once the decisions are recorded, the work follows through the normal planning.

- **OD-006.** A preregistered task first shows the discrepancy is line endings only. If it is, the task adds the LF manifest. If it is not, the task stops and reports.
- **OD-007.** Before anything is released, the operator checks:
  - the record's task, revision and patch hash;
  - the reviewer invocation, provider, session and verdict, against the invocation log;
  - the disclosure screen.

  Only if all of these pass is the record committed with `labctl publish-review-records`. Otherwise the task falls back to a fresh cross-provider review.

## 3. Provider budgets

| Provider | Daily before | Weekly before | Daily after | Weekly after | State |
|---|---:|---:|---:|---:|---|
| Claude | 26, with 2 reserved for the reporter | none set | 26, with 2 reserved | none set | unchanged |
| Codex | 6 | 24 | **12** | **64** | the weekly cap is merged with the ops PR; the daily cap needs policy v0.7 to be approved |
| Antigravity | 6 | 24 | 6 | **32** | the weekly cap is merged with the ops PR; the daily cap was already 6 |

**Global limits.** These stay as they are: 40 invocations and 9 iterations a day, a 60-minute timeout, and concurrency 2. The per-provider maximums add up to 26 + 12 + 6 = 44, so they **cannot all be used on one day**. The 9 iterations, which means 9 tasks, usually bind first. Raising either global ceiling would need a separate owner authorization. The per-provider numbers are maximums, not targets. Nothing resets usage counters.

**Codex.** Codex shares one allowance with the owner's ChatGPT, so a higher Codex ceiling can draw on GPT-6.2 advisory capacity.

**Expiry.** These are milestone-period values. Please confirm the restoration date after 12-31. Until you do, the comments say they are not permanent.

To activate the Codex daily ceiling:
1. Merge the policy PR (§9). It is an owner-only path.
2. Run `git -C ~/projects/the-grand-unifying-theory/repo pull`.
3. Run `./labctl approve-policy` in an interactive terminal.

The runner keeps using the approved v0.6 until then. Merging the PR alone changes nothing.

## 4. Catch-up handoffs and advisor guidance

Open catch-up handoffs, all listed in LATEST.json:
- `catchup-20261212-0339-eb89`;
- `catchup-20261213-0800-fdf8`;
- `catchup-20261215-0800-f1f2`;
- `catchup-20261216-0800-518c`.

None has received guidance yet.

I audited the requirements independently, against the code and the published manifests.

**Implemented**
- Original immutable commit references are kept per item.
- Guidance must name a published run and its report_ref.
- Guidance is imported once per path and content blob, and a new blob is screened again.
- Evidence is deduplicated across READY handoffs. No evidence key appears twice in the six READY handoffs since 12-09.
- Catch-ups and guidance fail closed on the disclosure screen.
- A new daily manifest re-lists every open catch-up.

**Fixed in this session**
- A catch-up was treated as closed when *any* guidance had been processed at its path, including REJECTED or QUARANTINED guidance. It now closes only on ACCEPTED guidance, so a corrected version can still close it. A regression test covers this.

**Not yet implemented (proposed)**
1. **Pending guidance.** "Pending" is not tracked as an explicit state for daily handoffs.
2. **Coordinator dispositions.** They are logged with a free-text source. Nothing checks that every accepted recommendation got one, and inbox files are consumed even when no disposition was given.
3. **Left-out tasks.** Each catch-up re-scans the tasks it left out, and the list keeps growing: 5 tasks and 12 artifacts at first, now 9 tasks and 68 artifacts. Each catch-up's `covers` list also repeats earlier days.
4. **Non-READY daily reports.** They are committed after the report-level screen in `cli.publish_day`. The manifest itself gets only the marker scan.

None of these exposes withheld material or duplicates evidence. Items 2 and 3 matter most for the advisor's workload.

## 5. Root cause of the 12-16 failure

1. **Duplicate plan, 12-15.** At 12:01 the coordinator planned t1215-023286, an Antigravity verification of B4k step 3c. It already had t1215-a78a54, a Codex verification of the same items, writing to **identical** paths. Nothing checked write scopes between tasks.
2. **Deferral, 12-15.** t1215-023286 was reviewed, given the verdict *revise*, and deferred. Antigravity had used its local daily cap of 6.
3. **Merge, 12-16 at 08:23.** t1215-a78a54 merged (PR #99).
4. **Crash, 12-16.** t1215-023286 resumed for revision 1. The runner rebuilt its workspace from the new main and reapplied the revision-0 patch. `git apply` refused, because those files now existed. The error was raised in the workspace build, outside any task-level handler, so it ended the run 22 minutes in.

The report was still published, at 08:26.

**Why the whole run ended.** The only isolation was "an exception ends the run", which is correct for unknown errors. There was no class for errors known to be confined to one task.

**Integration.** It was not involved. `integrate_step` already turns its own failures into a FAILED task and keeps the patch.

**Provider-state inconsistency (§9 of the handoff).** The cause was a stale task outcome, not a bad transition. On 12-15 at 12:23 Antigravity really was at its local cap of 6, and the deferral text was written then. On 12-16 Antigravity was really AVAILABLE. When the task resumed, its old outcome was never cleared, and reports show outcomes without a timestamp. No provider quota or authentication failure was involved. The same report said "Failures: none", because that section listed only failed invocations.

## 6. t1215-023286: state and recovery plan (for the owner)

**State now.** Nothing was integrated. I have preserved everything:
- the revision-0 patch (14 files, 148,897 bytes, sha256 `687d90a4…`);
- the patch check;
- the full task record with its result and review;
- the task's events.

The copy is at `~/gut-lab/preserved/t1215-023286-20261217/`, with a SHA256SUMS file. The original workspace directories are untouched.

**Held on 12-17 at 00:20** with `labctl hold-task`. The runner then neither resumes it nor lets it be a `continue_from` source, and new tasks cannot write into its area.

**The review (Claude, revision 0) asked for revision, and its findings are still open.** The scientific content held up under independent re-derivation and a re-run.

| Finding | Severity | Issue |
|---|---|---|
| R1 | major | The integrity manifest does not verify: hashes were computed over CRLF bytes while the delivered files are LF. |
| R2 | minor | Provenance and text audits are labelled as numerical observations. |
| R3 | minor | Two overstatements: four sign agreements presented as validating Lemma B1, and a stated corruption-detection probability. |
| R4 | minor | B4K-35 wording. |
| R5 | minor | The preregistration timing is self-attested, and control fixtures were edited after a pilot. |

Relocating the files would solve the path collision but not R1. As it stands, the task is not acceptable.

**Options**

1. **Recover it.**
   - Move the artifacts to a task-namespaced directory (`…/xp-verify-step3c-t1215-023286/`).
   - Record the path change as a dated protocol deviation.
   - If the protocol text names its own paths, the change alters the protocol hash, and that needs your authorization as an amendment.
   - Regenerate the manifest over the delivered LF bytes and verify it.
   - Fix R2 to R5 and get a fresh Codex review.

   Cost: about 2 secondary invocations, plus a D1 mapping. Benefit: a second independent verification of B4K-29 to B4K-35, by a third provider family.
2. **Close it as superseded by PR #99.** The Codex verification of the same items is accepted and integrated. The Antigravity patch and review stay preserved, unintegrated, and are recorded as such. Cost: none.
3. **Keep it held until after 12-21,** and decide then.

**Recommendation: 2, or 3.** PR #99 already gives the cross-provider verification the drafts need. Cross-provider review capacity is the binding constraint before the cutoff, and option 1 spends it on redundancy and on a protocol amendment. If the two verifications disagree on any item, that disagreement should be recorded from the preserved report, not resolved by forcing a consensus. The 023286 review found no disagreement on the scientific content.

## 7. Operational fixes

All of these are merged with the ops PR (§9) and active from the next run.

- **Task-level isolation.**
  - A new `TaskError` class covers recoverable errors confined to one task. The task is HELD and the run continues.
  - A base patch that no longer applies raises `BasePatchConflict`, a TaskError.
    - In a revision round, the task is HELD with its patch, review and result kept.
    - For a `continue_from` task, it starts fresh, with `CONTINUATION.json` saying why.
  - Every other exception still ends the run. That includes isolation, authorization, disclosure, policy and repository-integrity failures. Errors are not swallowed unconditionally.
  - A HELD task is not retried, so a known failing integration is not attempted again.
- **Pre-dispatch scope check.**
  - A new task may not write into an artifact area (a wildcard scope) owned by an active task, whether open, in progress, deferred or held.
  - This covers exact-path and parent/child overlaps, and sibling patterns.
  - The plan is rejected before any author runs. The rejection costs only the coordinator's planning call.
  - A task's own `continue_from` source is exempt.
  - Identical exact files, such as the technical report, stay shared edit targets. This is how sections are written in parallel today, and each patch is revalidated when it is applied.
- **Task-specific namespaces.**
  - A `{task_id}` placeholder in a plan is replaced by the task's id.
  - The coordinator prompt asks for it for independent work on the same question.
  - STATE.md lists each active task's write scope and says HELD tasks must not be re-planned.
- **Operator commands.** `labctl hold-task <id> --reason …` and `labctl release-task <id> --reason …`.
- **Stale outcomes.** Resuming a task clears its earlier outcome and records it in a `task_resumed` event.
- **Report.** ERROR and INTERRUPTED runs, and held tasks, are listed under failures.
- **Catch-up closing rule.** See §4.
- **Weekly caps.** See §3.

**Not implemented: integration-time scope ownership.** At integration, ownership is enforced only indirectly: the patch is checked against its own scope, with a hash match to the reviewed patch, and the workspace build detects conflicts with the current main. A separate check for "this path was created by another task since review" is proposed, not implemented.

**Not implemented: provider diagnostics (proposed).**
- Give every provider-state transition a reason code: provider quota, provider rate limit, local daily cap, local weekly cap, reporter reserve, auth, config, transient, recovered, or operator reset.
- Record a `task_deferred` event with the reason code.
- Render provider rows as state, reason and since-time, with transitions shown per day.

Today, local cap exhaustion exists only as free text, and the providers table keeps no history.

## 8. Provenance of preregistration (prospective design; not implemented)

**Problem.** An author's workspace has no git history. So a claim that a protocol was frozen before computation is self-attested. The 023286 review (R5) and the 12-16 report both note this.

**Design**
1. **Two runner checkpoints** for tasks that declare a `protocol_path`.
   - **Freeze.** A first author invocation may write only the protocol. The runner extracts it and records a `protocol_frozen` event with:
     - the task;
     - the input commit;
     - the path;
     - the SHA-256;
     - the runner's timestamp.
   - **Compute.** A second invocation gets a workspace with the frozen protocol already applied. At the end, the runner checks the protocol bytes are unchanged. A change must be declared in a deviations file and is recorded as a `protocol_deviation` event.

   The order is then established by runner timestamps, not by the author.
2. **Artifact hashes at each stage.** The runner records the per-file SHA-256 at authoring (patch extraction), at review (the reviewed patch hash, which already exists), and at integration (the blob ids of the integrated commit).
3. **Optional provenance record.** A runner-written file per integrated task, `provenance/<task>.json`, summarizing items 1 and 2. Agents get no git history access.
4. **No retroactive certification.** Existing preregistrations stay "self-attested timing".

**Costs and approval.** The design costs one extra invocation per preregistered task. Making it mandatory, or using it as a publication gate, changes acceptance practice, and I would put that to you separately. As prospective infrastructure it can be built after 12-21 without affecting the release.

## 9. PRs and commits

| PR | Branch | Head | Content | State |
|---|---|---|---|---|
| #100 | `lab/focus-finishing-1221` | `87891f0`, merged as `ca1236e` | the finishing-focus document; the runner fixes in §7; weekly caps | **merged and active.** The runner's checkout was pulled to `ca1236e`. |
| policy | `lab/policy-v0.7-provider-budgets` | `20d8a1d` | policy v0.7: Codex 12 a day | **owner merge, then `labctl approve-policy`** |
| report | `lab/ops-report-2026-12-17` | this document | this report | merged after exact-head checks |

## 10. Tests

On the ops head there are 91 lab tests:
- 7 new in `ScopeAndRecoveryTests`;
- 2 for base-patch conflicts in `ResilienceTests`;
- 1 extended catch-up test.

The new tests reproduce the 12-16 collision and show it rejected before dispatch. They show that two independent tasks in `{task_id}` namespaces both integrate, and they cover:
- that a recoverable error holds the task while the run continues;
- that an unexpected error still ends the run;
- that a held task is neither resumed nor continued;
- that stale outcomes are cleared.

Both base-patch tests reproduce the production `git apply` error on the old code.

The isolation self-test was run against the real worker sandbox, without invoking any model. The dry-run pilot is the test suite's full fake-provider runs in an isolated lab home. `labctl daily --dry-run` was not run against the live lab home, because it imports advisor guidance into the live steering inbox.

## 11. Risks to the milestone

- **The claims register fails the disclosure screen as a whole.** Every daily handoff since 12-12 has been INCOMPLETE for this reason. The tasks left out of catch-ups grew from 5 to 9. This is the main obstacle to the 12-28 package and needs an owner disclosure decision.
- **Claude's daily cap.** It ended two of the four days at about 13:00.
- **Codex and Antigravity weekly caps.** Without the new caps they would have stopped by about 12-18.
- **OD-010 and OD-011 are open.** OD-010 decides whether the seven new independent verifications can count for the original entries, or only as entries of their own. OD-011 leaves one article control stale.
- **Technical report Section 2** is still deferred, and sections 1, 5 and 9 are unwritten.

## 12. OD-010 and OD-011 (open; no decision inferred)

**OD-010.** Can a cross-provider accepting record from a different task count toward an earlier artifact's register status, when hash checks prove the bytes are identical? This would apply to continuation records and independent verifications.
- **Recommendation: A.** Keep the rule. Independent verifications become register entries of their own, which the drafts cite beside the originals.
- **Why.** It changes no acceptance rule four days before the cutoff, and it keeps the distinction between reviewing an artifact and verifying it independently. The drafts get the same citable support.
- **Alternative: C.** Count continuation records only, because they share the artifact's lineage and their revision-label mismatch is bookkeeping. If you choose C, the amendment should be dated, and it should not apply to records written before it.

**OD-011.** C33, a negative control in the article checker, is stale.
- **Recommendation: A.** Make a dated, reviewed repair. The control's corruption would use a synthetic reference row in its own scratch copy, and before-and-after runs would show the repair matters. The checker's rule itself does not change.
- **Why.** B leaves the rule untested, and C marks the controls criterion as unmet in every D3 task until release.

## 13. Is the next unattended run safe?

Yes. All four conditions were met by 00:20:
1. PR #100 is merged after its exact-head checks.
2. The runner's checkout is at `ca1236e`.
3. t1215-023286 is HELD.
4. The isolation self-test passed 32 of 32.

The approved policy is still v0.6 (sha `8f6527f7…`). The effective limits for 12-17 are:
- per provider a day: Claude 26 (2 reserved), Codex 6, Antigravity 6;
- weekly: Codex 64, Antigravity 32;
- global: 9 iterations and 40 invocations a day.
