# PREREG — D1 r21 + D2 r28 (task t1223-f3de27)

Sealed before the first edit to any publication or checker file. Author: Claude (research-author role), 2026-12-23.
Correction and bookkeeping only. No new computation, no status change. Review of this task: same-provider (fresh Claude session). Nothing in it is presented as cross-provider.

## P0. Question

The unchanged checker `sim/lab/d1_register/check_register.py` fails with 37 problems at this snapshot:

- 32 lines say "review records of task … are not accounted for in the mapping file".
- 5 lines are R31/R31a/R31d lexical-guard failures on technical-report §7.12 rows U7-23 (line 796), U7-36 (line 811) and U7-37.

The task asks two things. First, classify each of the 32 record tasks and account for it additively in `review_mapping_r12.json`, with no promotion. Second, adjudicate each of the 5 guard lines.

## P1. Record-classification categories

Every record file of every task is read: all JSON fields, including `review` where it is present. Exactly one category is assigned per task, by the first matching test in this order:

1. **NOT-ACCEPTING.** The task has no record file that has both `verdict == "accept"` and `integrated_revision == true`.
2. **PROMOTION-CANDIDATE.** Under the unchanged status rule (a), the task's integrated accepting record counts for a registered artifact. That requires the task ID to equal the `task_id` of an artifact in a mapping file (r2–r10), and the record revision to match that artifact's revision label. The affected entry IDs are listed. No promotion is applied.
3. **OD-BLOCKED.** The record could bear on the review status of register entries that an *open* owner decision names in its "Blocks" line, and only through that decision's outcome. The decision ID is cited.
4. **DRAFT-OR-AUDIT-REVIEW-NO-ENTRY.** The record reviews draft text, an audit, a verification report, a re-execution record or a register/draft revision, and none of tests 1–3 applies.

An open decision that names the task without naming register entries (for example a review-package decision) does not make the task OD-BLOCKED. The link is recorded in a `notes` column.

Re-execution and audit records do not review register entries. This follows the restriction recorded by audit t1221-9da2ce, as stated in the task assumptions.

Independence and verdict are copied from the record fields `independence`, `verdict`, `revision` and `integrated_revision`. They are never inferred. Where the record's `task_title` is empty and its review is withheld, the reviewed artifact is identified from committed repository text that names the task ID, and the locator is cited. If no committed text identifies the artifact, the cell says so and the category rests on tests 1–3, which do not depend on the artifact's identity.

## P2. Guard-adjudication rule

For each flagged line, the flagged sentence is quoted as the checker's sentence splitter (`sentences()`) produces it.

- **DEFECT-CORRECTED** applies if the flagged sentence (or row) makes, denies or refers to a `dgeev` split-type attribution and does not itself affirmatively state that the attribution is conditional on the cluster-correspondence premise. The correction adds that premise in the wording of U7-47 ("conditional on the cluster-correspondence premise"). It removes no premise, no conditional and no fact. The row's classification label (`NEEDS-QUALIFICATION`, the bracketed Kind tags) stays unchanged.
- **FALSE-POSITIVE-RECORDED** applies if the match is on tokens that neither make, deny nor refer to a split-type attribution. Text and guard then stay unchanged.

The guard regexes, value maps and thresholds are never edited.

## P3. Success criteria

The success criteria are those of `.lab/TASK.json`:

- (S1) The PREREG hash is unchanged at the end.
- (S2) A 32-row CSV, and an independent tally script that agrees with it.
- (S3) r12 holds only `other_records`. The checker diff is one loader block that mirrors r10.
- (S4) There are 5 quoted adjudications.
- (S5) The Kind/Status/Reviews/Scope cells are identical before and after, across all rows.
- (S6) The checker passes, or each remaining failure is a recorded FALSE-POSITIVE.
- (S7) Negative controls (i)–(v) each exit 1 with a new FAIL line.
- (S8) `make verify` passes on a scratch copy.

The failure criteria are those of the task.

## P4. Fixed inputs

The status rule (a), every checker rule, regex, threshold, value map, baseline, row snapshot and earlier mapping file are fixed inputs. Their SHA-256 hashes before any edit are recorded in `data/lab/d1_r21_records-t1223-f3de27/inputs_sha256.txt`.

## P5. Scope (N3)

This is provenance and text bookkeeping about review records and draft wording for the classical M-FLS finite-model artifacts and the historical E2 computations. It bears on no physics claim and not on the foundational Dynamic-Space Hypothesis.
