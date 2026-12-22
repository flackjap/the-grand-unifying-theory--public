# PREREG revision 3: D2 r24 / D1 r17 (task t1222-d23a88), written before any revision-3 edit

This file was written on 2026-12-22, before any revision-3 change to the report, the register, the checker, the controls or the logs. `PREREG_REV3.sha256.txt` holds the hashes of every input revision 3 reads and of the revision-2 state of every file it may edit. Those hashes were computed immediately after this file was written.

## Review findings addressed (cross-provider review of revision 2)

- **R1** (the checker accepts permuted attributions: E2-2a quantiles 0.5725 and 0.2350 swapped; independent paired z +2.66 and +1.49 swapped; G3 settings 0.90 and 0.30 swapped). Plan: check_r24 v4 adds rule **C8 (ordered attribution)**. C8 extracts each quoted value through a regular expression that fixes its scientific clause and position. It compares the ordered tuple with the ordered tuple recomputed from the data:
  - C8a: the E2-2a $f_{\rm meas}$ quantile triple, ordered (d=2, d=3, d=4), plus the full-precision d=4 quantile. On the report row and the register r17/E2S-04 note.
  - C8b: E2-3 paired comparisons, frozen K=400 and independent K=200. Each z value is bound to its target clause ("with zero" or "with the exact finite …"). Each verdict word must be the label given by the |z| ≤ 3 rule. That rule is first validated against every recorded label in `consistency.csv`. On the report E2-3 row, register r17/E2S-06 and report §10.5 U10-22.
  - C8c: G3. The setting quoted as completed with binding fields must be the setting of bracket row A, whose phase A completed with `timed_out` False in `runs.json`. The setting quoted as not completed or killed must be the setting of bracket row B, whose phase B has `timed_out` True. On the report §10.4 G3 row and §10.5 U10-20.
  - Each of the reviewer's three permutations becomes a discriminating negative control and must fail C8. No threshold or acceptance criterion changes: C1–C7 stay as they are, and C8 only adds failures.
- **R2** (the original pre-registration omitted four inputs). This cannot be repaired by the author. The original manifests and the PREREG_REV1 Q1 disclosure are kept unchanged. Owner disposition is requested again (OPEN_QUESTION). The status stays `partial` for this reason.
- **R3** (the base-independence conclusion is too broad). Plan: narrow the wording in `docs/lab/D2_R24_REPORT.md`. C1, C2 and the changed-line set of C6 consume the base. The tested result covers only the full-line numeric accounting of a fixed set of changed lines and the two tested G3 base alternatives. The exact-base result is stated separately, as reported by the reviewer.

## Disposition rubric (unchanged)

applied / applied-with-modification / rejected-with-reason.

## Fixed constraints

Revision 3 plans **no change to report or register prose**. It changes only the checker (v4), the control runner, the README, `docs/lab/D2_R24_REPORT.md` and new logs. Exception: if C8 shows that a quoted attribution is wrong, the wording is corrected and listed with before/after text. No Status, Kind, Reviews or Claim cell changes. No frozen verdict, rule or threshold changes. No pre-existing checker is edited. The v3 logs are kept as of record.
