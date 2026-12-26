# D2 r31 + D1 r22 (task t1226-cf809a): B6d algebraic-error certificate wording applied to the technical report and the claims register (revision 1)

Author: Claude (research-author role). UNREVIEWED until the cross-provider review of this task. This is a correction only: no solver runs, no certificate computations, no Status, Kind, Reviews or label cell changed.

- Full record: `research/track-d/D2-r31-b6dalg-t1226-cf809a/REPORT.md`.
- PREREG SHA-256 `89b0035ed745681442f9f04b1a7a4fb65a5fed28331c471d28e413b4b842988d`, sealed 2026-12-26T07:13:52Z.
- Revision-1 addendum SHA-256 `fe2cf6cdef2ff9a5c8f9a85bcf13e52134f811c43ed05809d8dc3956ac07a9e2`, sealed 2026-12-26T07:44:47Z, before the revision-1 draft change.

## Summary

**`[NUMERICAL_OBSERVATION]` Dispositions** of the 24 proposals of inventory t1225-35a8c1 (`data/lab/d2_r31_b6dalg-t1226-cf809a/dispositions.csv`):

| Disposition | Count | Lines |
|---|---|---|
| APPLIED-MODIFIED | 12 | technical report line 378; the 11 register targets, each qualified by one row of the new section "Per-entry notes, r22: B6d algebraic-error certificates (qualifications of existing entries)" plus the D1 r22 revision note |
| DEFERRED-CHECKER-CONFLICT | 12 | technical report lines 440, 445, 477, 682, 683, 793, 814, 843, 1107, 1115, 1117, 1118 |
| CHALLENGED | 0 | — |

- The r31 report header note is also DEFERRED-CHECKER-CONFLICT. Each deferred edit would make the passing frozen checker `sim/lab/d2_report/foundfix-t1224-90a972/line_diff.py` fail ("rebuilt pre-task text does not match the recorded SHA-256").
- The report keeps 1154 lines, and only line 378 differs.
- In the register, the first 1484 lines are byte-identical and all 297 status rows are unchanged.
- Command: `python3 -I sim/lab/d2_r31_b6dalg-t1226-cf809a/evidence.py --out data/lab/d2_r31_b6dalg-t1226-cf809a` (`LINE_DIFF_R31: PASS`, `REGISTER_PREFIX: PASS`).

**`[NUMERICAL_OBSERVATION]` Conflict basis**, per edit (`isolate_edits.log`; `historical_checks.txt`):
- Line 378 and the register block: NO-CONFLICT.
- The twelve other report lines and the header note: CONFLICT, through the r30 line diff only.
- The r30 line diff passes on the after-text.

**`[NUMERICAL_OBSERVATION]` Ratio re-check.** The independent exact-rational B_tot/margin values are 0.391575 (P1), 0.321822 (S1), 0.033624 (S2), 0.039209 (S3) and 0.069249 (S4). Command: `python3 -I sim/lab/d2_r31_b6dalg-t1226-cf809a/ratio_recheck.py --out data/lab/d2_r31_b6dalg-t1226-cf809a/ratio_recheck.csv` → `RATIO_RECHECK: PASS (5/5 cells)`.

**`[NUMERICAL_OBSERVATION]` Task checker** (`checker.log`):
- `RESULT: PASS`
- `PRETASK_REPRODUCTION: PASS (24/24 targets)`
- `CONTROLS: 15/15 rejected -> PASS`

Tag audit: 0 mismatches before and after.

**`[NUMERICAL_OBSERVATION]` Existing checkers** (`existing_checkers_before_after.log`):
- 25 executed checkers keep their exit code and an identical normalised problem list. 22 of them also have byte-identical raw problem lines.
- The three raw differences are listed verbatim. They are an embedded digest, a register line total, and the NT6 list of IDs named on line 378, which gains B6D-31.
- `check_r24.py` and `check_r25.py` are NOT-EXECUTED in both states, because their historical base inputs cannot be rebuilt.

**`[DERIVATION]`** Premises: the certificates and per-cell premises as recorded; synthesis REPORT §5a; the re-check above.
- Under their per-cell premises, the two finite-grid R0=24 two-centre excesses at `G_ref` (P1) and `G_h16` (S1) are not artefacts of algebraic or floating-point evaluation error.
- S1 rests on A3–A6 of the stage-4b report. P1, S2, S3 and S4 rest on the stage-1 report §3 premises 1–4.
- Every other B6d solve keeps "not bounded".
- The test (a) row stays UNCERTIFIED: its converged side is covered only via synthesis derivation L7, and its capped side is unbounded.

**`[OPEN_QUESTION]`**
- The three MODERATE uncertified cells are open: `G_h16` and `G_ref` at R0=36 origin X2; `G_r80` at R0=24 two-centre X3.
- The joint-limit inputs are open. The R0=24 joint limit stays UNDECIDED (B6D-31).
- B6D-11, B6D-20 and B6D-28 are "partly answered" and stay OPEN_QUESTION.

**`[NUMERICAL_OBSERVATION]` Repository checks** on a scratch copy, summary lines only: `data/lab/d2_r31_b6dalg-t1226-cf809a/repo_checks.txt`. All three exit 0.

## N3 scope

Every corrected statement concerns only the five committed finite-grid discrete σ systems P1 and S1–S4 of the B6d M-FLS constrained adiabatic in-phase S1+S1 configuration, under their per-cell premises, and only algebraic plus floating-point evaluation error. Nothing here bears on discretisation, box, continuum or joint-limit error, on uncertified cells, on other models, or on the foundational hypothesis.

## Follow-ups (not edited here)

- **Owner decision.** The twelve deferred report lines still contradict, or fail to qualify against, the merged certificates. They are lines 440, 445, 477, 683, 793 and 1117 (the excess sentences) and lines 682, 814, 843, 1107, 1115 and 1118. Applying them, and the r31 header note, needs the frozen r30 `line_diff.py` to be superseded by an owner-authorised successor check. The proposed texts are ready in `sim/lab/d2_r31_b6dalg-t1226-cf809a/edits.py`. Until then the register r22 notes are the authoritative qualification.
- `research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md:53` needs the same five-cell qualification, under the section-2 checkers.
- No popular-article line needs the correction.
