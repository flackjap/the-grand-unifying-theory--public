# PREREG amendment REV3 — D2 r25 / D1 r18 (task t1222-1f7457), revision 3 after the third cross-provider review

Author: Claude (research-author role), 2026-12-23. Sealed by `PREREG_REV3.sha256.txt` **before** any revision-3 edit to `publication/2026-12/TECHNICAL_REPORT.md`, `publication/2026-12/CLAIMS_REGISTER.md`, `docs/lab/D2_R25_REPORT.md`, the checker files or the logs. `PREREG.md`, `PREREG_REV1.md` and `PREREG_REV2.md` stay unchanged. This amendment adds rules and controls and rewords one parenthesis of U10-23. It removes and weakens no rule.

## C0. Review findings addressed

- **F1 (major).** After the bound templates were blanked, K9 removed every remaining repository path and backticked file name from the residual text, and K10 only checked that they exist. So an existing but wrong file could replace a citation that sat outside any template. A probe run in the scratch area before this seal (a scratch copy of the checker, with residual paths reported instead of removed) found seven such citations in the current units: U-G3 `checks.csv` ("byte for byte"), U-G3 coverage.csv path, U-23 PREREG.md path, U-H PREREG.md path, U-H `docs/lab/D2_R25_REPORT.md`, U-H `verdicts.csv` (premise), U-RN `check.log` path.
- **F2 (minor).** The composition DERIVATION named `cmp_bracket.txt`, `cmp_summary.txt` and the two `bracket.csv` files as premises, beyond the four files that TASK.json names as the only evidence.

## C1. Units (same list; one text change)

The units are unchanged (U-H, U-G3, U-23, U-RN, r18/B4K-30, r18/B4K-31, checked header r18/header). The only text change in the report or register is in U10-23. Its premise parenthesis
"(premises: the committed `verdicts.csv`, `cmp_bracket.txt` and `cmp_summary.txt` of records t1221-0eef92 and t1222-5d975e, and the coverage rule P3 sealed in `research/track-d/D2-r25-g3-t1222-1f7457/PREREG.md`)"
becomes
"(premises: the committed `verdicts.csv` files and the REPORT §3 tables of records t1221-0eef92 and t1222-5d975e, and the coverage rule P3 sealed in `research/track-d/D2-r25-g3-t1222-1f7457/PREREG.md`; the records' `cmp_bracket.txt` and `cmp_summary.txt` serve only as supplementary consistency checks)".
`docs/lab/D2_R25_REPORT.md` §3 premises are restated in the same way, and a "Revision 3" section is added.

## C2. Governing versus supplementary derivation (F2)

- **Governing (primary) derivation, `coverage_primary`.** It reads only the four authorized files: both `verdicts.csv` files and both record REPORTs. Single-record items follow P3 R1/R2 from the `verdicts.csv` rows (result, and byte-equal reference strings for t1222-5d975e). For the span items C2 and C3, the parts come from the t1221-0eef92 `verdicts.csv` row: `reference` "rows A,B" or "6 lines", zipped with `observed` split on " / ". A part that is not IDENTICAL there is covered by t1222-5d975e only if its `verdicts.csv` has the matching row (C2 row B, setting B; C3 line 6, setting B) with result IDENTICAL. Each record's REPORT §3 table must also contain its corresponding C2/C3 row, exactly: t1221-0eef92 "| C2 `bracket.csv` non-T1 cells | row A IDENTICAL | row B NOT-DETERMINED |" and "| C3 `summary.txt` after T2 mask | lines 1–5 IDENTICAL | line 6 (BRACKET #B) NOT-DETERMINED |"; t1222-5d975e "| C2 `bracket.csv` row B, all non-T1 cells (header equal) | — | 0 cells differ | IDENTICAL |" and "| C3 `summary.txt` line 6 after T2 mask | — | equal | IDENTICAL |", under the table header "| Item | Reference (archive) | Re-execution | Result |".
- **Supplementary consistency check.** The existing `coverage` function (from `cmp_bracket.txt`, `cmp_summary.txt` and the archive and re-run `bracket.csv`) is kept unchanged.
- **New rule K6p.** The primary coverage must equal the supplementary coverage row by row and field by field. `coverage.csv` must equal the primary coverage. If the two disagree, the checker fails.

## C3. Added checker rule (F1)

- **K9d (no unbound citation).** After all bound templates of a unit are blanked, the residual text may contain no repository path (the K10 path pattern) and no backticked file name (the K10 bare-name pattern). Every citation must sit inside a template that fixes its context. K10 (existence) is unchanged.
- New templates, each with a data premise:
  - U-G3 "`<name>` byte for byte", where `<name>` is the file named in the t1221-0eef92 `verdicts.csv` item C1 ("C1 <name> byte identity"). Premise: that row's result is IDENTICAL.
  - U-G3 "recorded as a DERIVATION in row U10-23 (`data/lab/d2_report/r25_s10-t1222-1f7457/coverage.csv`)". Premise: the coverage file passed to the checker is that path and its rows equal the primary coverage.
  - U-23 "and the coverage rule P3 sealed in `research/track-d/D2-r25-g3-t1222-1f7457/PREREG.md`; the records' `cmp_bracket.txt` and `cmp_summary.txt` serve only as supplementary consistency checks)", plus the opening "(premises: the committed `verdicts.csv` files and the REPORT §3 tables of records t1221-0eef92 and t1222-5d975e". Premise: `PREREG.sha256.txt` verifies `PREREG.md`, and `PREREG.md` contains a "## P3." heading.
  - U-H "the per-item coverage rule sealed in `research/track-d/D2-r25-g3-t1222-1f7457/PREREG.md`" (same premise) and "(premises: the committed `verdicts.csv` of the two G3 re-execution records" (premise: both files exist and have an OVERALL row).
  - U-H "See `docs/lab/D2_R25_REPORT.md`." Premise: that file is the one K6 reads, and it contains the composition table.
  - U-RN "cell changes (`data/lab/d2_report/r25_s10-t1222-1f7457/check.log`)". Premise: that file exists and its last RESULT line is "RESULT: PASS".

## C4. Added negative controls (each must be rejected; c00 clean must pass; c01–c39 kept)

40. U-G3: "`checks.csv` byte for byte" → "`bracket.csv` byte for byte" (reviewer counterexample 1).
41. U-G3: the coverage.csv citation → `data/lab/d2_report/r25_s10-t1222-1f7457/negative_controls.log` (reviewer counterexample 2).
42. U-G3: "`checks.csv` byte for byte" → "`summary.txt` byte for byte".
43. U-H: "See `docs/lab/D2_R25_REPORT.md`." → "See `docs/lab/D2_R24_REPORT.md`." (an existing file).
44. U-RN: the check.log citation → `data/lab/d2_report/r25_s10-t1222-1f7457/negative_controls.log`.
45. U-23: PREREG.md → PREREG_REV1.md (an existing file).
46. U-H: the premise "`verdicts.csv`" → "`runs.json`".
47. U-23: the supplementary clause "; the records' `cmp_bracket.txt` and `cmp_summary.txt` serve only as supplementary consistency checks" removed.
48. U-23: "the REPORT §3 tables" → "the REPORT §5 tables".
49. U-23: the old revision-2 premise parenthesis restored (cmp files named as premises).

## C5. Unchanged

The question, the coverage rule P3, the 18-item list and its result, rules K0–K10 except as added above, the existing-checker protocol P6, and all failure criteria of `.lab/TASK.json`. No solver, certifier or bracket evaluation is run.
