# D1 r25 report: r13 record accounting and the applicable C2 r3 Lin–Zeng corrections (task t1227-9152cc, 2026-12-27)

Author: Claude (research-author role). **UNREVIEWED.** The intended review is a same-provider (fresh Claude) session. Correction and provenance only: no Kind, Status, Reviews or verdict change, and no promotion.

- Full report: `research/track-d/D1-r25-records-c2r3-t1227-9152cc/REPORT.md`.
- Pre-registration: `PREREG.md` (SHA-256 `902c2aa1…15f5`, sealed before any publication or checker edit) and `PREREG_AMENDMENT_1.md`.

**Scope (N3).** This concerns review-record provenance and Lin & Zeng citation wording in the register and the article only. It has no bearing on physics, on any model class or on the foundational hypothesis.

## Results

- **Register checker: `RESULT: FAIL (24 problems)` → `RESULT: PASS`.** [NUMERICAL_OBSERVATION]
  - The 24 record tasks (43 record files) are accounted for in `sim/lab/d1_register/review_mapping_r13.json`, which holds `other_records` only. Each line ends "r25 applies no promotion."
  - `check_register.py` gains one 12-line loader block that is an exact mirror of the r12 block.
  - Category tally: DRAFT-OR-AUDIT-REVIEW-NO-ENTRY = 24, with no PROMOTION-CANDIDATE, OD-BLOCKED or NOT-ACCEPTING. The independent tally agrees.
  - 297/297 register rows are unchanged in every cell.
- **C2 r3 proposals applied verbatim (5):** PC-02a, PC-02b, PC-03a, PC-06 (register r7-note lines 1350 and 1353) and PC-04c (article line 81). Each had uniqueness count 1. Article word count 4992 → 4998, and the article checker passes. Article controls 51/52 before and after (C33 only, OD-011).
- **Deferred (4 register proposals):** PC-01a, PC-04a, PC-05a and PC-08 edit the Claim cells of B4K-22, 24, 28 and 25. Applying them makes the register checker fail on its row-snapshot checks R14/R17/R19/R23/R32, and PC-05a also fails R1 on the token "2.2". Avoiding those failures would mean editing existing checks or snapshot files, which the task forbids. **The B4K-25 "nonzero" defect therefore persists in the register.**
- **Deferred (8 report proposals):** PC-01b, 02c, 03b, 04b, 04d, 05b, 05c and 07a. They would make `line_diff.py` fail (OD-016). The technical report is byte-identical (`2ae5bb61…d6e1`), and `line_diff.py` gives PASS.
- **Negative controls: 9 of 10 discriminate.**
  - The preregistered `--drop-record` variant of control (i) does **not** discriminate. The flag cannot affect an `other_records` task (a derivation from the checker source, in REPORT §5). Its replacement, which removes the task from the r13 mapping, discriminates.
  - Diagnostic: the register checker does not detect a revert of the r7-note corrections. Only this task's `check_applied.py` does.
- **Divergence created or left:**
  - Register note 1350 now differs from TR:230 (new).
  - Article line 81 now discloses more than register B4K-24 and TR:268/1059 (new).
  - Register B4K-25 lacks "nonzero", unlike TR:269 and the article (pre-existing).
  - REPORT §6 lists all of these.
- **Operational incident:** after the seal, a failed shell edit briefly applied all nine proposals in the workspace. Both files were restored at once and confirmed byte-identical to their pre-task hashes. Details in REPORT §10.

## Open questions

- Should a successor to the row-snapshot checks be created so that PC-01a/04a/05a/08 can be applied? This is an owner decision, analogous to OD-016.
- Should the r7-note corrections get a register-checker rule?
- Is the article-versus-register B4K-24 disclosure asymmetry acceptable for 12-28?

## Mandatory checks (scratch copy of the final tree; g++ = Apple clang 21.0.0, Python 3.14.8)

- `make verify`: SUMMARY: 30 passed, 0 failed
- `make replay-check`: REPLAY REGRESSION CHECKS: 82 passed, 0 failed; BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed; self-test-fail exited 1 as required
- `make stage0-verify`: VERIFIED OK, both optimization levels
