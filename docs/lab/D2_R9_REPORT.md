# D2 r9 — Technical report Section 8: methods, controls, error budgets (task report)

**Status:** the section is drafted and UNREVIEWED. Revision 1 (same day) answers a same-provider review (findings F1–F8). Revision 2 (same day) answers a second same-provider review (findings R1-F1 to R1-F6). At most a same-provider review has taken place, and a cross-provider read is needed before release (OD-008, OD-009). Scope: classical M-FLS model implementations only, on the stated grids, boxes, exterior conditions and tolerances (N3). Nothing here concerns the foundational hypothesis.

## Question
For each draft-cited threshold verdict, is the margin between value and cutoff larger than the error budget the project's own committed artifacts state? Which verdicts have no stated budget?

Success and failure conditions are those of `.lab/TASK.json`, fixed before any extraction. No registered verdict is changed or re-scored.

## Preregistration
- `data/lab/d2_report/section8/PREREG.md`, SHA-256 `108fb1763352729b8af732b7ef1187ee84640b000ab2df8c53c7ed106f10193a` (also in `PREREG.sha256.txt`). It was frozen at about 11:01 UTC on 2026-12-13, before the script extracted anything, and is unchanged in revisions 1 and 2.
- 29 items from Sections 3, 4 and 7. A frozen rule: $m=\lvert v-c\rvert$. The primary budget is the maximum stated figure of kinds G, S, P, L, F. The supplementary budget also admits R (precision-setting sensitivity) and X (exterior-condition difference).

### Deviations (disclosed)
1. **Not blind.** The items were chosen after reading draft sections that quote the values.
2. **Superseded pre-extraction hash.** An earlier hash (`066dbeeb…`) was recorded and then superseded within seconds, before any extraction, to repair a malformed regex for I01. The I01 locator, line and rule did not change.
3. **Parsing fix after the first run.** The first run stopped with an operational failure because a `[0-9.]+` capture included a sentence-final period. The script now strips one trailing `.` from each capture. No locator, item or rule changed.
4. **Disambiguation of the I29 rule after the first run.** `convergence.csv` has several $h=0.02$ rows at $\omega=0.75$ (box sizes R = 48, 64, 96, 128). The script now takes the row with the same R as the $h=0.01$ row (R = 64). The other R rows were not added as budget figures.
5. **Post-hoc side readings (revision 1, after all values and labels were seen).** `data/lab/d2_report/section8/POSTHOC.md` defines three readings, PH-A, PH-B and PH-C, in answer to review findings F1–F3. `section8_margins.py` computes them into `posthoc.csv`. They are shown next to the labels of record in §8.3a and do not replace them. `table.csv` is byte-identical to the pre-revision file.
6. **Post-hoc reading PH-D and PH-A+D (revision 2, after all values, labels and the reviewer's figures were seen).** These answer finding R1-F1. They add the committed adjacent-rung G and L figures of the value's own ladder cell, the construction the frozen assignment used for I23 and I24, to I03, I09, I10, I20, I21, I22, I25 and I26 (PH-D). They do the same for I16–I19 with S dropped (PH-A+D). Each figure is checked against the cell the value came from (anchor), and the script exits 1 on a mismatch. The construction rule is in `POSTHOC.md`. `table.csv` and `PREREG.md` are again byte-identical.

## Results (`table.csv`, `posthoc.csv`; both reproduced by `section8_margins.py --check`)
- Primary labels of record: **4 MARGIN-EXCEEDS-STATED-BUDGET** (I01 B1-04, I02 B1-05, I16 B6D-04 $X_1$, I23 B6D-16 `G_h16`), **9 MARGIN-WITHIN-STATED-BUDGET** (I11, I15, I17, I18, I19, I24, I27, I28, I29), and **16 NO-BUDGET-STATED**.
- **Within the stated budget, applicable without qualification** (not robust at that budget; **not refuted**):
  - I11 B4K-03 UNCERTIFIED: $m=10^{-10}$ against the 5e-8 print resolution.
  - I15 B6C-02 (a capped value): $m=0.007$ pp against the 0.044 pp cap effect. That cap effect is an empirical solver difference, not an error bound.
  - I24 B6D-16 `G_ref`: $m=0.0015$ pp against an $h$-rung of 0.0308 pp.
  - I27 and I28 B6D-30: $m$ is below the fitted $U$. This only restates the registered UNDECIDED.
- **Conditional labels (F1).** I16–I19 (B6D-04 $X_1,X_2,X_3$; B6D-05) are converged values. Their only primary figures are capped-versus-converged moves (S), and those describe the capped solves. The stage-2 preregistration sets $r_k=0$ for converged cells (`research/track-b/B6d-two-body-solver-control/PREREG_STAGE2.md:107`). Under PH-A (S dropped), all four become NO-BUDGET-STATED under the frozen assignment. Under PH-A+D (revision 2), they receive the committed adjacent-rung figures of their own cells; see below. The labels of record for I16–I19 (1 EXCEEDS, 3 WITHIN) are therefore conditional on admitting S, and this report does **not** say that B6D-04 or B6D-05 is non-robust. Revision 0 used the unqualified phrase "not robust at the project's own stated primary budget" for them; that wording is withdrawn.
- **Uninformative label (F3).** I29 C1A-03: the 5e-12 figure is a descriptive envelope written after the data were computed, not a pre-registered cutoff, so its margin carries no robustness information. The omitted truncation-radius figure ($\le5\times10^{-12}$, `AUDIT.md:695`) does not change the label (PH-C).
- I23 exceeds its single stated $h$-rung only barely: 0.0263 against 0.0248 pp.
- Supplementary reading: every audited B6d bound verdict lies within the exterior-condition change (X). This restates BOUNDARY-SENSITIVE (B6D-17) and selects neither condition.

## NO-BUDGET-STATED: assignment gaps, not verified absences (corrected in revision 2)
Revision 1 called the 16 NO-BUDGET-STATED items documentation gaps and stated that no committed artifact gives an error figure for the converged B6d values. **That was false** (finding R1-F1). NO-BUDGET-STATED reflects the frozen assignment only. Of the 16:
- **Assignment gaps, figure of the rule's own kinds committed (11 items):**
  - I12–I14 (B4k half printed unit, PH-B). Under PH-B, I12 has $m=6\times10^{-9}$ (5.98e-9 from the full-precision CSV value $\Delta$ = 4.020e-9) against 5e-9, so EXCEEDS. I13 ($m=1.73\times10^{-8}$, whose cutoff already contains the half unit) and I14 ($m=3.27\times10^{-8}$) are both WITHIN 5e-8. The frozen preregistration assigned this figure to I11 but not to I12–I14, an inconsistency disclosed here. Neither minK rule is adopted (OD-005).
  - I03, I09, I10, I20, I21, I22, I25, I26 (PH-D adjacent-rung figures). EXCEEDS: I03 B1-03 (0.00155 against the $dr$ rung 9.6e-8, which comes from the reproduction runs, while the value is from the archived output), I09 B4S-03 (1.0e-3 against 1.3e-7, a rounding-level zero-cluster value, B4S-04 and B4S-14), I21 and I22 B6D-15 (0.566 and 0.642 pp against $L_\rho$ rungs of 0.0146 and 0.0064 pp), I25 B6D-22 (0.0688 against 0.0297 pp), I26 B6D-23 (1.760 against 0.0121 pp). **WITHIN, not robust at that figure, not refuted:** I10 B4S-05 ($m$ = 4.86e-5 against the $r_{\max}$ rung 60 to 40 of 1.24e-4) and I20 B6D-14 (13.85 against the $h$-rung 23.18 of the residual ratio, a rung that moves the ratio away from the cutoff, to 47.0 at $h$ = 0.125).
- **Not swept (5 items):** I04–I08 (B2-01, B2-02, B2-03, B2-04, B2-20). The B2 files inspected give precision-setting figures (R) only. Whether another committed artifact states a G, L or F figure for them was not established. No absence is claimed and no budget is estimated.
- **I16–I19 under PH-A+D:** I16 ($m$ = 0.0654 against the $h$-rung 0.0044 pp) and I17 (0.0108 against 0.0026 pp) EXCEED. I18 (0.0082 against the $h$-rung `G_h32` to `G_ref` of 0.0553 pp) and I19 (0.0065 against the $L_\rho$ rung 52 to 64 of 1.076 pp) are WITHIN. Neither is refuted. Under this post-hoc reading only, the B6D-04 $X_3$ bound hold and the B6D-05 test (a) failure are not robust at the committed adjacent-rung figures of their own cells, while the $X_1$ and $X_2$ holds are. Whether any solver figure applies to converged values remains open (B6D-11).

## Review findings addressed (revision 1)
- F1: caveat bullet in §8.3, PH-A rows in §8.3a, reworded §8.4, results above.
- F2: PH-B rows, reworded gap bullet in §8.4, the assignment-gap paragraph above.
- F3: PH-C row, reworded C1a bullet in §8.4.
- F4: new checker rules T2k (budget-kind letters), T4 (post-hoc rows and disclosure), N1 (N3 overreach), E1 (error-bound / certified wording). New negative controls NC14–NC20 cover the reviewer's three corruptions and four more.
- F5: `make stage0-verify` was run in this revision (below).
- F6: the result's negative_results now match the table.
- F7: the method and rule statements (§8.2 first bullet, U8-1) are retagged MODEL_ASSUMPTION and described as procedural definitions.
- F8: discretisation lines added for B2 (solver and row groups; the adaptivity settings are not stated in the register), B4k (settings, matrix sizes N) and C1a (truncation radii).

## Review findings addressed (revision 2)
- R1-F1: deviation 6, PH-D and PH-A+D in `POSTHOC.md` and `posthoc.csv`, 12 new rows in §8.3a, the new "Scope of NO-BUDGET-STATED" caveat in §8.3, the rewritten §8.4 gap bullets, and the section above. The false wording is withdrawn. The labels of record are unchanged.
- R1-F2: new checker rules V1 (refutation wording), E2 (bounded-by / error-at-most wording), N2 (scope overreach without the N1 trigger words), K1 (required caveats) and S1 (editorial line). New negative controls NC21–NC29 include the reviewer's five corruptions (NC21–NC25). T4 now keys post-hoc rows by (reading, item).
- R1-F3: the Klein–Gordon figure 6.330e-15 is now cited to B4S-38, with pipeline-only scope.
- R1-F4: the B4s bullet is split into a B4S-15 MODEL_ASSUMPTION unit and a B4S-14 NUMERICAL_OBSERVATION unit. The §8.3a rows now cite U8-2 (NUMERICAL_OBSERVATION, recomputed figures) as well as U8-5.
- R1-F5: the check records below are for the head revision only. The statement about the reviewer's replay-check run is removed.
- R1-F6: a rounding note is added in §8.3.

## Checks (head revision, revision 2)
- `section8_margins.py --check`: REPRODUCED (table.csv), REPRODUCED (posthoc.csv).
- `check_section8.py`: 88 units, 0 failures -> PASS. The chained `check_section10.py` on the reconstructed pre-task copy exits 0.
- `run_negative_controls_section8.py`: PASS (29 of 29 corruptions exit 1; the unmodified report exits 0).
- `make verify`: SUMMARY: 30 passed, 0 failed.
- `make stage0-verify`: VERIFIED OK, both optimization levels; negative control PASS at both.
- `make replay-check`: **not run in revision 2** (a run takes more than 400 s, which did not fit the invocation). Revision 2 changes only Python and Markdown in the scope paths. The runner runs it at integration.

## Limitations
- Most applicable figures are empirical differences (cap, $h$-rung, box scale), not error bounds. A single $h$-rung estimates sensitivity at the last refinement only.
- An item gets a budget figure only where an artifact states one for the same quantity on a containing set. The applicability judgement was made by the author, in the preregistration and, post hoc, in `POSTHOC.md`. F1, F2 and R1-F1 show that this judgement is contestable for S figures on converged values, for print allowances, and in its omission of committed ladder rungs. PH-D is a single post-hoc construction (adjacent rungs of the value cell only). It does not use Richardson extrapolation or rungs further away.
- Section 10 items were not included.
- Model assumptions: no new model is introduced. The model-assumptions registers of §3.2, §4.2 and §4.17 apply unchanged.
