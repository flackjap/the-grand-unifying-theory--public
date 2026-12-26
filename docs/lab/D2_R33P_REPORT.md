# D2 r33-prep (task t1226-c7633b): seven-cell restatement proposals — summary

Full record: `research/track-d/D2-r33p-b6d7cell-t1226-c7633b/REPORT.md`. The PREREG was sealed at 2026-12-26T11:06:34Z (SHA-256 `4d1a9305…3712`). Amendment A1 (ratio precision only) is `e2eb318d…48fb`. Author: Claude (research-author role). UNREVIEWED.

This package contains proposals only. No draft, register, article or earlier-checker file was changed. No solver, certificate or bound computation was run.

**Scope (N3).** The package covers wording proposals and checker outcomes about the recorded algebraic plus floating-point evaluation-error certificates of committed finite-grid discrete B6d σ systems. Each certificate applies under its own per-cell premises and to its own verdict row. Nothing is said about discretisation, box, continuum or joint-limit error, or about the foundational hypothesis.

## Results

- **CONDITIONAL_CONSTRUCTION.** There are 14 RESTATED proposals with exact replacement texts (`data/lab/d2_r33p_b6d7cell-t1226-c7633b/proposals.json`, `dispositions.csv`):
  - the twelve r31-deferred report lines: 440, 445, 477, 682, 683, 793, 814, 843, 1107, 1115, 1117 and 1118;
  - a restated header note for line 20;
  - `SECTION2_DRAFT.md:53`.

  Each carries the seven-cell block copied verbatim from the merged `TECHNICAL_REPORT.md:378`:
  - P1, S1–S4, C1 and C2 are BOUND-BELOW-MARGIN under per-cell premises;
  - the S1 and C2 `1e-10` allowance conditions are kept;
  - the C2 tolerance-proxy check is unavailable;
  - C3 is NOT-CERTIFIED, and its verdict is neither confirmed nor contradicted;
  - every other solve is not bounded;
  - the origin X2 aggregate is not covered (2/12);
  - there is no limit claim.

  All 14 comply with the frozen r31 `G_r80` "certified" rule.
- **NUMERICAL_OBSERVATION (fresh search, six documents).** The search found no further contradicting line in the report, the article or the Section 1/2/9 drafts. In the claims register there is one unqualified contradicting line, 1424 (r11/B6D-28 cross-verification row). It is OUT-OF-SCOPE and recorded for a follow-up. 25 register lines are already qualified by the r22/r23 notes.
- **NUMERICAL_OBSERVATION (successor check).** On the scratch-applied copy the result is `RESULT: PASS`, and two runs are byte-identical. The controls give 19/19 negative controls rejected, with the intended rule firing in each, and 3/3 benign controls passing.
- **NUMERICAL_OBSERVATION (existing checkers, scratch copies).** If the proposals were applied, four checkers would fail. In each case the failure is the target line-set or pinned hash, not the wording:
  - the r30 `line_diff.py` (rebuild mismatch);
  - `check_r31.py` (C1 for the 12 lines, C8′ for line 20, C4 for Section 2);
  - `check_r32.py` (R4 and R8);
  - `s1s2fix-t1224-14e4f8/line_diff.py` (D1 and D4 on S2:53). This is a fourth checker the task did not name; the owner decision OD-016 must also cover it.

  `check_r31.py --pretask` and the other 25 executed checkers are SAME after normalisation.
- **NUMERICAL_OBSERVATION.** The ratio re-check passes for all seven cells (after A1; the first run failed on a precision-format mismatch, which is disclosed). The seven drafts are byte-identical at start and end. The repository checks are in `data/lab/d2_r33p_b6d7cell-t1226-c7633b/repo_checks.txt`.
- **Deviation D1, disclosed.** A post-seal fix to the successor checker's inserted-span extraction. It was needed after control N5b was first accepted. The rules are unchanged.
