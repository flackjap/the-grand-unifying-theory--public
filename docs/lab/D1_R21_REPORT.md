# D1 r21 + D2 r28 — 32 unmapped review records accounted for; 5 lexical-guard failures adjudicated (task t1223-f3de27, 2026-12-23)

Author: Claude (research-author role). Same-provider review only; nothing here is a cross-provider result. Correction and provenance only: no computation, no status change, no promotion.

- Full report: `research/track-d/D1-r21-records-t1223-f3de27/REPORT.md`.
- Pre-registration: `PREREG.md` in the same directory, SHA-256 `b9d85793ab7c274e49357a8ffaf7035a72f35729e2da081fc9c56f4cfa64f503`. It was sealed before the first publication or checker edit and is unchanged at the end.

## Records (NUMERICAL_OBSERVATION, `classify_records.py` and `tally_check.py`)

All 54 record files of the 32 tasks were read. The per-record table is `data/lab/d1_r21_records-t1223-f3de27/records.csv`. An independent tally agrees.

| Category | Tasks |
|---|---|
| DRAFT-OR-AUDIT-REVIEW-NO-ENTRY | 31 |
| OD-BLOCKED | 1: t1217-ccc35d, which bears on B6D-29 … B6D-37 only through OD-010 |
| PROMOTION-CANDIDATE | 0 |
| NOT-ACCEPTING | 0 |

- **DERIVATION.** No PROMOTION-CANDIDATE is possible: none of the 32 task IDs is the producing task of any mapped registered artifact (r2–r10), so the unchanged rule (a) cannot count their records.
- Four tasks have no title and are named in no committed text. Their reviewed artifact is marked *inferred*, and their category does not depend on it.
- OD-015, which the task names, is absent from this snapshot's decision register.

## Mapping and checker

- `sim/lab/d1_register/review_mapping_r12.json` holds only `other_records` (32 lines, each ending "r21 applies no promotion.").
- `check_register.py` gains one 12-line loader block that mirrors the r10 loader. The diff is in `data/lab/d1_r21_records-t1223-f3de27/check_register_diff.txt`.

## Guards (§7.12 rows U7-23, U7-36, U7-37)

All five failure lines are **DEFECT-CORRECTED**, and none is a false positive:

- U7-23 and U7-36 each deny a `dgeev` split-type attribution without stating, in the same sentence, that such an attribution is conditional on the cluster-correspondence premise.
- U7-37 lost its premise phrase when D2 r23 split it.

Each correction only adds "conditional on the cluster-correspondence premise", in the wording of U7-47. No label, fact, premise or guard changed.

## Checks

- Checker after the edits: `RESULT: PASS (all numeric tokens mapped and matched)`; before: `RESULT: FAIL (37 problems)`.
- Status cells: 297 rows, 0 differences (`status_cells_before_after.csv`).
- Negative controls (i)–(v), with (iv) run in two variants: `CONTROLS: ALL DISCRIMINATE`.
- `make verify` on a scratch copy: `SUMMARY: 30 passed, 0 failed`.
- Of 23 committed draft and register checkers, only `check_register.py` changes result.

## Open questions

- (OD-010) Whether t1217-ccc35d could count for B6D-29 … B6D-37, or for B6D-21 … B6D-28, under an amended rule.
- Whether any record reviews an unmapped registered artifact.
- Whether a per-claim cross-provider audit such as t1222-755f26 (E2S-01 … E2S-08) may ever count.

> **N3 scope sentence.** Provenance accounting and wording for three §7.12 rows about the classical M-FLS finite-model B4k artifacts and the historical E2 computations, under the unchanged rule (a). It bears on no physics claim and neither for nor against the foundational Dynamic-Space Hypothesis.
