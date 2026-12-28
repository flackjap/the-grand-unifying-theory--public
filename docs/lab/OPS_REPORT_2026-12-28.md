# Operations report, 2026-12-28

Reconciliation of the owner handoff of 2026-12-26 with the lab's actual state at 14:30 on 2026-12-28 (main `b838bb7`, approved policy v0.6 `8f6527f7`). Terms: **approved** means the owner approved it in the handoff; **recorded** means it is RESOLVED in the decision register; **implemented** means the change is in main; **verified** means the mandatory checks passed on the exact commit.

## 1. Owner decisions

No decision OD-005 to OD-020 is recorded. All are OPEN in the register, so the runner still treats them as open. The handoff approvals become authority only when the owner records them with `labctl decide`, which needs the owner's own terminal and a typed confirmation. The commands are in §2.

| OD | Handoff approval | Register | Implementation state on main | Scope check |
|---|---|---|---|---|
| 005 | B | OPEN | Not applied. | The option text names "3 settings" and "the other 9". The note asks for counts from the register at the time of use. |
| 006 | A | OPEN | Not implemented: `data/lab/b6d/stage2b/` still has only the original `SHA256SUMS.txt`. B6D-13…B6D-20 are UNREVIEWED. | Unchanged. |
| 007 | A, B as fallback | OPEN | Not implemented: B6D-04…B6D-12 are UNREVIEWED. The stage 1/2a re-execution (row B6d-S1/2a) covers some of their tokens but credits no entry. | The 12-21 evidence cutoff has passed. A fresh review is a review, not new evidence, so the fallback still fits the backlog rule. |
| 008 | A + C | OPEN | The register takes one option, so A goes in `--choice` and C in the note. C was implemented only in part. The weekly caps were raised to Codex 64 and Antigravity 32 on 12-17. Codex 12 a day (policy v0.7, PR #101) was never approved, so Codex stayed at 6 a day. | **Expired.** Option C said "until 12-21". The weekly caps were restored to 24 and 24 on 12-28 (§3). PR #101 should be closed unmerged unless the owner re-authorizes it. |
| 009 | C | OPEN | Partly reflected: the drafts already label same-provider sections. | Unchanged. |
| 010 | A | OPEN | Already the lab's practice: the D1 rule (a) is unchanged and independent verifications produce new entries. | Unchanged. |
| 011 | A | OPEN | Not implemented. C33 is still stale. | Unchanged. |
| 012 | A, conditional | OPEN | Not implemented. | Unchanged. If the condition fails, the status stays qualified and is reported. |
| 013 | A | OPEN | Wording ready: report §10 row G7-2c already keeps NOT-REPRODUCED with the diagnosis beside it. Only "pending OD-013" needs replacing. | Unchanged. |
| 014 | C | OPEN | Not started. | Unchanged. Results stay out of the 12-31 release. |
| 015 | C | OPEN | Not implemented. Report row B6d-S1/2a says "6e-R1 owner question remains OPEN". The post-release re-execution is tracked as R1 in the backlog. | Unchanged. |
| 016 | A | OPEN | Not implemented. Twelve report lines and the r31 header note remain. | **Related open question:** OD-019 (the D1 r25 checker pins the whole report) blocks the same correction. Its option B is "fold into OD-016". The handoff does not answer OD-019, so a correction-only task under OD-016 may still fail the r25 pin. |
| 017–020 | none | OPEN | Raised by the lab on 12-27 and 12-28: register cell freeze, the Section 9 r3 controls, the report pin, and article sentences 57.2 and 91.3. | Need owner answers. OD-017, OD-019 and OD-020 all concern the same pattern (verified correction-only edits to pinned drafts), and OD-020's option C proposes one rule for all three. |

## 2. Commands for the owner

Run from `~/projects/the-grand-unifying-theory/repo/lab` in your own terminal. Each command asks for a typed confirmation. The notes carry the conditions from the handoff.

```sh
./labctl decide OD-005 --choice 2 --note "Owner 2026-12-14 (re-affirmed 2026-12-26): B. Report results proven under the strict step-1 rule separately from results passing only the prospective rule; take the counts from the register at the time of writing, do not hardcode them, and do not extend the decision beyond B4k INDEX-ZERO-PROVEN wording."
./labctl decide OD-006 --choice 1 --note "Owner 2026-12-14: A. Additive LF-normalised manifest beside the untouched original, only after verifying that every discrepancy is line-ending only; stop and report otherwise."
./labctl decide OD-007 --choice 1 --note "Owner 2026-12-14: A, conditional. Release the t1210-ec4131 review text only with verified exact-revision provenance, authentic reviewer identity and disclosure eligibility. If any condition fails, fall back to B: a fresh authorized cross-provider review within the evidence cutoff rules. Never reconstruct a missing record."
./labctl decide OD-008 --choice 1 --note "Owner 2026-12-14: A (headline-impact order) and C (temporary capacity). C as implemented: weekly caps Codex 64 and Antigravity 32 from 2026-12-17, restored to 24/24 on 2026-12-28 because the window expired; Codex 12/day (policy v0.7) was never activated. No authority is extended by this record."
./labctl decide OD-009 --choice 3 --note "Owner 2026-12-14: C. Cross-provider reads for headline sections (3, 4, 7); other sections enter the package with same-provider labels; claim-level requirements unchanged."
./labctl decide OD-010 --choice 1 --note "Owner 2026-12-26: A. Keep the D1 criteria. Independent verifications produce new citable entries; no retrospective promotion through another task's review; exact revision, provenance, coverage and independence requirements unchanged."
./labctl decide OD-011 --choice 1 --note "Owner 2026-12-26: A. Dated, reviewed repair of C33 with a synthetic below-content-checked row in a scratch copy of REFERENCES.md; show before/after; checker rule, acceptance criteria and earlier outcomes unchanged."
./labctl decide OD-012 --choice 1 --note "Owner 2026-12-26: A, conditional. Label 'non-blind (F1, timing self-attested)'; independently verify every applied correction against primary evidence; keep the audit and its limits; never present it as blind. If the conditions cannot be established, keep the review status qualified and report it."
./labctl decide OD-013 --choice 1 --note "Owner 2026-12-26: A. Keep NOT-REPRODUCED as the governing stage-2c verdict, with 'solver outputs reproduce; the wall-clock planning label differs' beside it. No reclassification of the decision field or of the criteria."
./labctl decide OD-014 --choice 3 --note "Owner 2026-12-26: C. Resume only B4k OQ5-1 with its size-bounded stage-1 preregistration, as resources permit, without taking independent-review capacity from the publication package. Results excluded from the 2026-12-31 release. Other threads stay parked."
./labctl decide OD-015 --choice 3 --note "Owner 2026-12-26: C. Accept for the provisional release labelled 'Owner-accepted despite recorded governance failure 6e-R1'. Keep the finding, records and limitations; never call it cured. A fresh preregistered full re-execution from an isolated scratch copy is a tracked post-release task (backlog R1)."
./labctl decide OD-016 --choice 1 --note "Owner 2026-12-26: A, high priority before the 12-28 review. Keep r30 line_diff.py unchanged; reconstruct and hash-verify its pre/post snapshots and show it still passes on them; add a successor line-diff check covering exactly the new edits; apply the twelve D2 r31 corrections and its header qualification in a correction-only task, reconciled with the B6d algebraic-error certificates and the register; independent review; all mandatory checks unchanged."
```

OD-017 to OD-020 have no answer from the owner and no command is prepared for them. If the owner wants OD-016 to proceed without hitting the D1 r25 report pin, OD-019 needs an answer too.

## 3. Provider budgets

| | Claude | Codex | Antigravity |
|---|---|---|---|
| Repository config, daily (`lab/config.toml`, clamped by policy) | 26 | 6 | 6 |
| Repository config, weekly | none | 24 (was 64 from 12-17 to 12-28) | 24 (was 32) |
| Approved policy v0.6 ceiling, daily | 26 | 6 | 6 |
| Effective at runtime | 24 research + 2 reporter | 6 a day, 24 a week | 6 a day, 24 a week |
| Provider-reported now | available | available (its ChatGPT usage limit lasted from 12-24 to 12-27 00:42) | available; two stalls today |
| Used this week (from Monday 12-28) | 20 | 6 | 6 |
| Left this week at the caps | 26 a day | 18 | 18 |

Global ceilings are unchanged: 9 iterations and 40 invocations a day. Policy v0.6 (OD-004) itself says its raised values last until 2026-12-31 and are then restored to 6 iterations, 30 invocations, and 4 a day for Codex and Antigravity. That restoration needs a new owner-approved policy version. Claude's budget was not touched.

The milestone-period increases: the weekly caps were implemented on 12-17 and restored on 12-28. Codex 12 a day was never activated.

**Does the coordinator cap stop authorized work?** It does. On 12-25, 12-26 and 12-27 the runs ended at "daily cap 24 reached", and tasks already planned were deferred, among them `t1228-1494b9` "awaiting review: cross-provider reviewer required but unavailable". The cause is planning a new task late in the day, which then uses Claude author invocations its review cannot follow. A prompt rule was added (finish in-flight work before starting more). A runner-level fix is proposed but not built: a completion reserve that refuses a new plan when the remaining Claude invocations are fewer than the expected author, review and revision cost of the tasks in progress. It would need a runner change and tests.

## 4. Advisor handoffs and disclosure

Of the 662 evidence files added or changed since 12-24, 144 fail the screen. All the exclusions are legitimate under the current rules, and almost all are avoidable at generation time:

- **Direct mentions, about 8 files.** Authors wrote the restricted benchmark's name or path in negations ("did not inspect…"), in grep filter patterns, or in a captured `make stage0-verify` command line.
- **The cascade, 133 files.** A task's `SHA256SUMS.txt` or `runs.json` lists one of those files, so the list fails, and so does every file that names the list. Hash lists over whole-repository files inherit any failing file.
- **The register and the technical report.** Both fail because they cite the D1 r20 check log (task t1223-6f190a) and the D2 r19 report. Those files contain the redaction note "path under <directory>/ redacted", naming the restricted top-level directory, and naming that directory counts as a reference to never-disclosed paths. Every artifact that hashes or cites the register then fails too.

What changed today: `lab/prompts/common.md` now names these patterns and tells authors to write "the restricted benchmark" and to hash only the files their task touches. The coordinator prompt says the same. The screen, its whole-artifact and indirect-reference rules, and all historical files are unchanged, and disclosure still fails closed.

Proposed, not done: the two historical files keep failing the register until either a dated successor citation replaces them in a future register revision, or the owner decides the redaction-note case. Both need an owner decision, because the second changes a disclosure rule.

Catch-ups: seven are open. The last advisor guidance arrived on 12-21 and was processed on 12-22. Guidance is keyed by path and blob, so a re-sent file is not processed twice. No handoff was marked reviewed.

## 5. Readiness

**12-28 independent review.** The package can be reviewed as it stands, but it is not the package the handoff described. OD-016, the C33 repair and the OD-012, OD-013 and OD-015 labels are not applied, because no decision is recorded. If the owner records them today, the 12-29 run can start OD-016 and the label edits. Cross-provider capacity left before the release is about 18 Codex and 18 Antigravity invocations, enough for perhaps 6 to 9 reviewed tasks.

**12-31 provisional release.** Realistic only with a narrowed scope. What can be done in three runs: OD-016 (if OD-019 does not block it), the three labels, C33, and the OD-006 manifest. The OD-007 fallback review of nine entries would compete for the same reviewers. Recommendation: release with the remaining open items listed as known limitations, or move the release by a few days. Lowering a standard is not an option.

## 6. Changes today

- Backlog: a publication-finish section (P0 to P2, in the handoff's order, gated on recorded decisions), standing task-selection principles, and tracked post-release follow-ups R1 to R5.
- Prompts: the in-flight rule and the disclosure rule.
- Config: weekly caps restored to 24 and 24.
- This report.
