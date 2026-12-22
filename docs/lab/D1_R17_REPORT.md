# D1 r17: E2S register notes from the cross-provider E2 audit t1222-755f26, and the column-invariance check

Author: Claude (research-author role), 2026-12-22. Tasks: t1222-d23a88 (the edits, revisions 0–3) and t1222-c2141f (revision 4: verification and this report). Companion report: `docs/lab/D2_R24_REPORT.md`, which has the full dispositions, the re-check and the checker. Status: UNREVIEWED until this task's cross-provider review.

**N3 scope sentence.** Every statement here concerns the register text and the historical finite E2 causal-set tests: fixed-count uniform sprinklings of the stated flat windows at E2's historical parameters, as replayed on the audit's recorded host and toolchain. Nothing is generalized to causal sets in general, other models, physical spacetime or the Dynamic-Space Hypothesis.

## 1. What changed in `publication/2026-12/CLAIMS_REGISTER.md`

Revision 4 changes no register text. The current file (SHA-256 `65b1d02d4ad682eae5eba6c4433db3cbfcd5147f923fd72a97619bc429bd485c`) is identical to the revision-3 state recorded in `PREREG_REV3.sha256.txt` and `PREREG_REV4.sha256.txt`. The pre-task base is `c2b537924155aa61b3b669550b33a057d4096be4f8d568befe16f8ae0d88c1ab` (`PREREG.sha256.txt`). `sim/lab/d2_report/r24_s6_s10-t1222-d23a88/recon_base_register.py` rebuilds that base exactly by deleting the two r17 insertions.

The only differences from the base are two insertions of dated notes:

| Register lines (current) | Unit | Content (summary; verbatim text in the register) | Primary source |
|---|---|---|---|
| 34–39 | "D1 r17 revision note" (6 lines, inserted before the D1 r16 note) | The audit t1222-755f26 is "an audit of the historical E2 computations and of the drafts, not a review of register entries". It confirms E2S-01, -02, -03, -05, -07 and -08. It gives CONFIRMED-WITH-CORRECTION for E2S-04 and E2S-06. The r17 notes "are qualification notes, not review dispositions". | `research/track-c/E2-section6-xverify-t1222-755f26/REPORT.md:18, :20`; `data/lab/e2_xverify_t1222-755f26/findings.csv:5, :7` |
| 1426–1433 (appended) | "Per-entry notes, r17" with r17/E2S-04, r17/E2S-06, r17/E2S-07, r17/E2S-08 | **04:** the three omitted T-f typicality rows (archived ordering fractions TYPICAL, quantiles 0.5725, 0.2350, 0.1325) and ordering-fraction $z$ = +0.31, −0.64, +0.03. **06:** the frozen K=400 paired verdict (INCONSISTENT with zero, $z$ = +3.27) is kept as of record. Beside it is the independent K=200 paired classification (CONSISTENT, $z$ = +2.66 and +1.49), which neither replicates nor refutes it. **07:** on the fixed truncated domain, the rest-versus-boost comparison cannot isolate a Lorentz-covariance violation (change-of-variables DERIVATION). **08:** S1 and S2 UNSUPPORTED, S3 SUPPORTED for the supplied window law only, S4 NOT-ASSESSED. Λ and entanglement are not assessed. | `data/lab/e2_xverify_t1222-755f26/verdicts.csv:22–24` (T-f2…T-f4), `:25–45` (C- rows), `:46–49` (S1–S4); `data/lab/e2_xverify_t1222-755f26/mc_summary.csv`; `data/lab/e2_xverify_t1222-755f26/quadrature.csv:5`; `research/track-c/E2-section6-xverify-t1222-755f26/REPORT.md` V6 (S3 "for the supplied window law only"; "Lambda and entanglement NOT-ASSESSED") |

Every number in these notes is recomputed from its data file by `check_r24.py` (C3, C8). The ordered attributions (quantile order d=2,3,4; zero versus finite target; frozen versus independent ensemble; rest versus boost Simpson pair) are bound by C8, which since revision 4 includes C8d. NUMERICAL_OBSERVATION: `data/lab/d2_report/r24_s6_s10-t1222-d23a88/check_v5.log`.

## 2. Column-invariance check (Kind, Status, Reviews, verdict labels)

- **NUMERICAL_OBSERVATION** (command: `CHECK_R24_FIELDLOG=<scratch>/fields_v5.log python3 -I sim/lab/d2_report/r24_s6_s10-t1222-d23a88/check_r24.py --base-report <approx> --base-register <exact base>`). The register has 305 entry rows, none added or deleted. Every entry's ID, Kind, Status, Reviews, Claim, Scope and Source cell is IDENTICAL to the base (`check_v5.log` lines 3–5). The per-entry field log of this run is byte-identical (`cmp`) to the committed `data/lab/d2_report/r24_s6_s10-t1222-d23a88/register_fields.log`, which lists all 305 entries with Kind and Status and the word IDENTICAL.
- No verdict label in any entry row or earlier dated note changed. The frozen K=400 labels in the E2S-06 claim cell are unchanged. The negative control "frozen K=400 verdict relabelled in E2S-06 claim cell" fails C1 as required (`negative_controls_v5.log`).
- The audit raises no register status. D1 status rule (a) is unchanged, and OD-010 is open.

## 3. Line-number accounting

The 6-line revision note was inserted at base line 34, so every register line from base 34 onward moved by +6. The notes appended at the end move nothing. The live drafts cite register line numbers in three places, all in `TECHNICAL_REPORT.md`:
- Lines 194 and 199 cite `CLAIMS_REGISTER.md:106` for "register-wide N3". That locator was **already stale before r17**. Base line 106 is a summary-table row (`| B4k-audit | 0 → 1 | …`), and the "N3 for the whole register" sentence was at base line 385 (now 391).
- Line 852 has `:292` inside a quoted historical error message, so it is not a live locator.
So r17 neither caused nor repaired the stale locator. It lies outside this task's sections and is left as an OPEN_QUESTION for a later report task (D2_R24_REPORT §12).

## 4. Classification

| Statement | Class | Evidence |
|---|---|---|
| No register Kind, Status, Reviews, Claim, Scope or Source cell changed (305 entries) | NUMERICAL_OBSERVATION | `check_v5.log` C1; `register_fields.log` (byte-identical re-run) |
| The r17 notes match the audit's per-entry decisions (04 and 06 CONFIRMED-WITH-CORRECTION; S1, S2 UNSUPPORTED; S3 SUPPORTED for the supplied window law only; S4, Λ and entanglement NOT-ASSESSED) | NUMERICAL_OBSERVATION (text against record) | `verdicts.csv:22–24, :46–49`; `REPORT.md:18, :20`, V6 |
| An audit is not a review of register entries and raises no status | MODEL_ASSUMPTION (task rule; D1 status rule (a)) | task assumptions; register line 36 |
| Whether an independent K=400 ensemble would reproduce the frozen paired INCONSISTENT verdict | OPEN_QUESTION | — |
| Owner acceptance of the retrospective input hashes of the original registration (review R1) | OPEN_QUESTION | `PREREG_REV1.md:7–16` |

## 5. Model assumptions register

The model assessed is unchanged from `docs/lab/D2_R24_REPORT.md` §6: historical E2, a fixed-count uniform sprinkling into given flat windows, with the embedding `INHERITED` and the procedure `IMPOSED`. The excitation ladder is NOT APPLICABLE. This report introduces no model.
