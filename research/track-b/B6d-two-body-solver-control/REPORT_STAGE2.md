# B6d stage 2a — converged σ-solves on the B6C-12 grid set (G_ref, G_h32, G_h16, G_r80), $R_0\in\{24,30,36\}$

**Date:** 2026-12-10 · **Role:** research author (claude) · **Task:** `.lab/TASK.json` (track B, B6d stage 2a)
**Pre-registration:** [`PREREG_STAGE2.md`](PREREG_STAGE2.md), frozen at **2026-12-10T08:51:43Z** with SHA-256 `99aaeb27fc36c6b1146df623798b432f77e4196b59d3fd8470346738cd39e066` ([`PREREG_STAGE2.sha256.txt`](PREREG_STAGE2.sha256.txt)). That was before any stage-2 build or run. It was re-hashed unchanged at the end (L14).
**Code:** [`sim/lab/b6d/stage2/run_stage2.py`](../../../sim/lab/b6d/stage2/run_stage2.py) ([README](../../../sim/lab/b6d/stage2/README.md)). The solver is the **unchanged** stage-1 source `sim/lab/b6d/e7_two_body_b6d.cpp`.
**Data:** [`data/lab/b6d/stage2/`](../../../data/lab/b6d/stage2/)
**Revision r1 (2026-12-10, cross-provider review findings R1–R5).** The frozen pre-registration is unchanged; its hash was re-checked. The analyzer now enforces the PREREG §3/§7 eligibility rules before it scores anything (R1). Eleven failure-path controls and one baseline control check this (`controls.txt`, 12/12 pass). Pilot and ladder launch guards were added (R5). Residual and geometric-tail statements are restated as diagnostics or conditional estimates (R2). The scope status of the r0 repository checks is documented, and the r1 checks were run in a scratch copy (R3). Interpretations that went beyond the data were corrected (R4). On the committed CSVs the revised analyzer gives every r0 number and every r0 verdict unchanged. A full scratch re-run of the revised driver on the real solver gives byte-identical `verdict.csv`, `summary.txt`, `horder.csv` and `gate.csv`, and identical `ladder.csv` and `diagnostics.csv` apart from wall times (§9, §13). Changes relative to r0 are listed in §9.
**Revision r2 (2026-12-10, second cross-provider review, findings R1–R5).** Workflow only; no scientific number or verdict changes. The frozen pre-registration is unchanged (`99aaeb27…e066`, re-checked), and so is the solver source. The changes are:
- *R1: gate receipt.* `gate` exits non-zero on any failed or killed gate process. `collect` fails every comparison whose process failed, was killed or printed no DONE marker. `analyze` validates the receipt before it scores anything: exactly the nine expected comparisons, all identical, a consistent summary row, and five clean gate process records in `timing.csv`. Otherwise it writes UNCERTIFIED and computes nothing.
- *R2: budget and job status.* Every solver phase runs under a monotonic deadline of min(520 s, remaining − 2 s reserve), including gate and pilot. Per-job process status enters eligibility: a timed-out job gives "timed out", a crashed job gives "job failed", and the PREREG §5 final-checkpoint exception is kept. Secondary commands enforce the 15-minute invocation condition.
- *R3: wording and labels.* Flip eligibility is now distinguished from conditional bound estimates, and fits to unconverged checkpoints are labelled as diagnostics.
- *R4: definitions.* D₂ is described as a diagnostic, the $p$ interval is separated from the ratio interval, and the claim labels are consistent.
- *R5: r0 scope.* The r0 make-scope uncertainty is kept on record.

Results: `controls.txt` shows 29/29. On the committed CSVs the r2 analyzer gives byte-identical `verdict.csv`, `summary.txt` and `horder.csv`. A full real-solver re-run of the r2 driver in scratch reproduces them byte for byte (§13, T1–T3).

**Revision r3 (2026-12-10, third cross-provider review, findings R2-01 to R2-04).** Workflow and wording only; no scientific number or verdict changes. The frozen pre-registration (`99aaeb27…e066`) and the solver source (`2f876b86…b4a4`) are unchanged and were re-checked. The changes are:
- *R2-01: stale gate receipt.* Each `gate` invocation now has its own attempt id. Before anything else, the new attempt deletes all earlier gate raw logs and the earlier `gate.csv`. The raw logs, process records, `gate.csv` and `timing.csv` all carry the id. `collect` certifies only the current attempt, and only if its status is `ran-ok`. `analyze` also requires the receipt's id to be the latest gate attempt (§9 item 16).
- *R2-02: failed pilot.* Only a successful pilot can authorize GO or PARTIAL-GO. A failed or skipped pilot gives `NO-GO (pilot failed)` and exit 4, and `ladder` launches nothing without an authorizing pilot receipt (§9 item 17).
- *R2-03: (a2) spread.* (a2) is now the pre-registered $\max\lvert F\rvert/\min\lvert F\rvert-1$ over magnitudes, so mixed signs are handled. $\min\lvert F\rvert=0$ is scored as an infinite spread. All observed forces are attractive, so no output changes (§9 item 18).
- *R2-04: wording.* §11 no longer lists $D_2$ among (a1) cells. §8 and §11 separate the pre-registered four-quantity verdict from the narrower registered B6C-07 text. The C11–C13 aggregate statement is corrected, and the headline table carries claim labels and command IDs (§9 item 19).

Results (§13, U0–U6):
- `controls.txt` shows 37/37, including the reviewer's three failing scenarios as controls G4–G6, P5 and C15.
- On the committed CSVs the r3 analyzer gives byte-identical `verdict.csv`, `summary.txt` and `horder.csv`.
- A full real-solver re-run of the r3 driver in scratch (161.3 s of compute) reproduces them byte for byte. On a copy of that run, the reviewer's scenario now fails closed: 1799 s charged, then gate, collect and analyze.

> **Scope of this whole report (N3).** Every statement below concerns one configuration: the in-phase S1+S1 constrained adiabatic-superposition configuration of the M-FLS model, with only σ relaxed. It holds on six axisymmetric finite-difference grids: the binding grids G_ref, G_h32, G_h16, G_r80 and the secondary grids G_r52, G_z60. It uses the origin-centred Robin σ boundary and the analytic exterior monopole tail. The solver is this SOR solver, run to max-update $<10^{-11}$. Only $R_0\in\{24,30,36\}$ is covered, with central differences at $R_0\pm1$. The configuration is not a stationary two-body solution. Nothing here concerns discretization or box limits beyond these grids, other configurations, ansätze or model classes, a continuum force law, gravity, or the foundational Dynamic-Space Hypothesis. No novelty is claimed.

Labels: **[EST]** ESTABLISHED · **[MA]** MODEL_ASSUMPTION · **[DER]** DERIVATION · **[CC]** CONDITIONAL_CONSTRUCTION · **[NUM]** NUMERICAL_OBSERVATION · **[HYP]** HYPOTHESIS · **[OQ]** OPEN_QUESTION. Command IDs (L*, R*, T*, U*) refer to §13.

---

## 0. Short answer

Every row is a mechanical output of the pre-registered rules applied to the committed CSVs. **Scope (N3):** this configuration, these grids, this solver and its stopping rule.

| Question | Label | Pre-registered verdict | Deciding numbers | Commands |
|---|---|---|---|---|
| Regression gate | **[NUM]** | **PASS** | 8/8 G_ref converged and checkpoint rows and 1/1 G_h16 capped row identical in every printed field except `wall_s` (`gate.csv`) | L2, L3; re-run R2, T2, U2 |
| Q1: B6C-12 bound $\lvert F_{\rm corr}/F_N-1\rvert\le1\%$ | **[NUM]** | **BOUND-HOLDS** (12/12 cells) | max 0.9346% (G_h16, $R_0=36$); margin **0.065 pp** | L4–L6, L10, L11 |
| Q1: B6C-12 bound $\lvert F_{\rm raw}/F_{\rm mono,trunc}-1\rvert\le1.1\%$ | **[NUM]** | **BOUND-HOLDS** (12/12) | max 1.0892% (G_h32, $R_0=36$); margin **0.011 pp** | L4–L6, L10, L11 |
| Q1: B6C-12 bound $\lvert D_1/F_{\rm corr}-1\rvert\le1.9\%$ | **[NUM]** | **BOUND-HOLDS** (12/12) | max 1.8918% (G_h32, $R_0=36$); margin **0.008 pp** | L4–L6, L10, L11 |
| Q2: test flips on the binding grids | **[NUM]** | **no flip** in (a1), (a2-restricted), (a3) incl. $h$-Richardson, (b), (c); at cell and aggregate level | all 54 binding test cells (12+3+12+3+12+12) pass both capped and converged | L4–L6, L10, L11 |
| Q2: review finding F1 | **[NUM]** | **CONFIRMED** (on the secondary grid G_r52, as F1 is stated) | G_r52, $R_0=36$: $F_{\rm corr}/F_N-1$ = +1.9932% capped → **+2.0065%** converged (threshold 2%) | L8, L10, L11 |
| Q3: B6C-07, pre-registered four-quantity criterion (PREREG §7 (iii)) | **[NUM]** verdict; the registered HYPOTHESIS text is narrower (§8) | **NOT-SUPPORTED** | Converged, a fitted order $p$ is admissible for 9 of 12 (quantity, $R_0$) pairs; capped, for 0 of 12. $p(F_{\rm corr})$ is inadmissible at all three $R_0$, although all $h$-cells converged | L4–L6, L10, L11 |
| Control | **[NUM]** | **discriminating** | 11 of 12 binding cells; largest $\lvert\Delta(5000)\rvert$ = 0.5485 pp ($D_1/F_{\rm corr}$, G_h16, $R_0=36$) | L11 |
| Failure-path controls (r1–r3) | **[NUM]** (workflow, not physics) | **37/37 controls pass** | `controls.txt`. An invalid gate receipt gives UNCERTIFIED, exit 9, and nothing scored. Invalid receipts covered: summary FAIL; gate.csv or timing.csv missing; a contradictory or incomplete receipt; a failed gate process; a stand-in replaying matching checkpoints with exit 1 or without DONE; the budget exhausted before the gate. Also covered (r3): an earlier PASS followed by a budget-skipped or failed new attempt; a restored stale receipt; a legacy receipt that is not byte-identical or is followed by a later attempt. Missing, timed-out and crashed inputs give NOT-RUN or the matching operational NOT-DETERMINED label, and unconverged inputs give NOT-DETERMINED (unconverged); unconverged bound cells keep the PREREG §7 conditional branch, labelled conditional. A failed or budget-starved pilot gives NO-GO, and a later ladder command launches nothing. Commands are skipped, or killed within the 1800 s total, at the remaining budget. Secondary commands require the invocation-time condition | R1, T1, U1 |
| Compute | **[NUM]** | — | r0: 152.4 s (longest command 25.8 s). r1 scratch re-run: 156.5 s (longest 26.3 s). r2 scratch re-run: 158.2 s (longest 26.9 s). r3 scratch re-run: 161.3 s (longest 27.0 s). Total 628.4 s ≤ 1800 s | `timing.csv` (r0); §13 |

Every one of the 60 reference solves (6 grids × 10) reached max-update $<10^{-11}$, the pre-registered stopping rule. The geometric-tail branch of PREREG §7 was therefore never used. "Converged" here means only that the stopping rule was met; it is not a bound on the algebraic error (§7).

## 1. Question, success and failure conditions

The questions, the verdict categories, the gate, the projection formula, the GO rule, the time rules and the control rule were fixed in `PREREG_STAGE2.md` before any run. They are not restated here.

**Timeline (UTC, 2026-12-10).** It is taken from `timing.csv` and `pilot.csv`.

| Time | Event |
|---|---|
| 08:51:43 | PREREG_STAGE2 frozen (hash recorded) |
| 08:53:43 | build (unchanged stage-1 source) |
| 08:53:44 | regression gate (7.6 s) |
| 08:53:57 | pilot (G_h16 single0, 16.8 s) |
| 08:54:14 | **decision GO** recorded in `pilot.csv` |
| 08:54:14 – 08:56:09 | binding ladder: six commands |
| 08:56:09 – 08:56:32 | secondary G_r52 and G_z60 (rule satisfied: 132 s used ≤ 1200 s; > 15 min of invocation left) |
| 09:16 – 09:18 (r1) | revised analyzer run on the committed CSVs; failure-path controls (no solver) |
| 09:19:33 – 09:22:16 (r1) | full scratch re-run of the revised driver (build, gate, pilot, 8 ladder commands, collect, analyze, diag) into `$LAB_SCRATCH/rerun`; committed data not touched |

## 2. Regression gate (PREREG §3)

- **[NUM]** **G1.** The rebuilt stage-1 binary reproduces the stage-1 G_ref rows for single0 and $R=29,30,31$ at both checkpoints (5000 and final). The final checkpoints reach convergence after 15,984, 18,628, 18,697 and 18,770 iterations. All 43 compared fields (every CK field except `wall_s`, plus `max_iter`) are string-identical to `data/lab/b6d/ladder.csv`. (L1–L3; `gate.csv`)
- **[NUM]** **G2.** `one G_h16 64 80 0.16 two 30 5000 1e-11 5000` reproduces the B6c raw `ROW,two,G_h16,…,R=30` line in all 30 fields except `wall_s`. (L2–L3)
- **[NUM]** **Non-gating consistency check.** All 53 cap-5000 checkpoints produced in stage 2 are identical to the corresponding B6c raw `ROW` in all 30 fields except `wall_s`. They span 5 grids (G_h32, G_h16, G_r80, G_r52, G_z60) and the new G_ref $R=23,24,25$. (L10; `timing.csv` row `CHECK`) Therefore every "capped" value below **is** the B6c value.

**Gate: PASS.** Converged verdicts are interpreted.

## 3. Pilot and projection (PREREG §4)

- **[NUM]** The pilot was the G_h16 single0 solve, run with the ladder arguments. It took $t_p=16.75$ s and converged after 31,424 iterations, i.e. 0.533 ms per iteration with one process. (L4; `pilot.csv`)
- **[DER]** Premises: PREREG §4 formula, $S=\kappa=1.5$, cell ratios from the grid table. Result: $T_{\rm proj}=214.8$ s ≤ 1500 s, hence **GO**. The per-command projections are in `pilot.csv`.
- **[NUM]** The six binding commands actually used 6.2 + 23.3 + 24.9 + 25.8 + 22.7 + 4.9 = 107.8 s, i.e. 0.50 × the projection. (L5–L6)
- **[NUM]** (r1, R5.) The r0 driver's GO condition checked $T_{\rm proj}$, the kill flag and the presence of a final checkpoint. It did not check the convergence flag, the DONE marker or the exit code. For the r0 pilot these were in fact satisfied: `pilot.csv` records `pilot_killed=0` and `pilot_final_converged=1` at $n=31{,}424$, the process exited 0 (`timing.csv` row `pilot,G_h16__single0_0,…,16.753,0,False`), and the raw log had the DONE marker (`ladder.csv` rows `stage2_pilot` with `job_done=1`). The r0 GO decision therefore also meets the stricter r1 rule. The r1 driver requires all four conditions. The r1 scratch re-run recorded `pilot_ok=1`, $t_p=16.58$ s, $T_{\rm proj}=212.5$ s and GO (R1–R3 in §13). Controls P1–P3 in `controls.txt` show that a pilot with no output, with exit 1, or with an unconverged final checkpoint does not produce GO.

## 4. Per-grid capped vs converged table

Each cell is $(X-1)$ in %, written capped → converged. $X_1=F_{\rm corr}/F_N$, $X_2=F_{\rm raw}/F_{\rm mono,trunc}$, $X_3=D_1/F_{\rm corr}$. Source: `summary.txt` and `verdict.csv` section `cell` (L11).

| Grid | $R_0$ | max iters | $X_1-1$ | $X_2-1$ | $X_3-1$ | $E^Q_{\rm int}$ |
|---|---|---|---|---|---|---|
| G_ref | 24 | 18610 | +0.7016 → +0.7023 | +0.7552 → +0.7550 | +1.4782 → +1.5175 | −2.1325258 → −2.1333067 |
| G_ref | 30 | 18770 | +0.2962 → +0.3009 | +0.3330 → +0.3372 | −0.7153 → −0.7887 | −1.7049091 → −1.7057916 |
| G_ref | 36 | 19210 | +0.9195 → +0.9302 | +1.0751 → +1.0866 | −1.7007 → −1.8365 | −1.4225756 → −1.4237342 |
| G_h32 | 24 | 12282 | +0.6966 → +0.6968 | +0.7537 → +0.7536 | +1.4776 → +1.4858 | −2.1324215 → −2.1325980 |
| G_h32 | 30 | 12380 | +0.2965 → +0.2976 | +0.3372 → +0.3382 | −0.8220 → −0.8384 | −1.7050641 → −1.7052640 |
| G_h32 | 36 | 12633 | +0.9254 → +0.9280 | +1.0865 → +1.0892 | −1.8616 → −1.8918 | −1.4230920 → −1.4233533 |
| G_h16 | 24 | 39522 | +0.7081 → +0.7101 | +0.7603 → +0.7603 | +1.3593 → +1.5433 | −2.1307743 → −2.1338057 |
| G_h16 | 30 | 39910 | +0.2899 → +0.3066 | +0.3242 → +0.3405 | −0.4523 → −0.7458 | −1.7027244 → −1.7061204 |
| G_h16 | 36 | 41080 | +0.8951 → +0.9346 | +1.0446 → +1.0882 | −1.2394 → −1.7879 | −1.4194137 → −1.4239253 |
| G_r80 | 24 | 22586 | +0.5662 → +0.5660 | +0.5976 → +0.5962 | +1.5831 → +1.7058 | −2.1317957 → −2.1324753 |
| G_r80 | 30 | 21829 | −0.0150 → −0.0123 | −0.0105 → −0.0088 | −0.3053 → −0.3197 | −1.7040284 → −1.7045522 |
| G_r80 | 36 | 22125 | +0.3453 → +0.3513 | +0.3872 → +0.3925 | −0.8487 → −0.8928 | −1.4211763 → −1.4217782 |
| *G_r52 (sec.)* | 24 | 15765 | +0.9854 → +0.9868 | +1.0935 → +1.0944 | +1.0961 → +1.0833 | −2.1341429 → −2.1348967 |
| *G_r52 (sec.)* | 30 | 16160 | +0.9079 → +0.9139 | +1.0661 → +1.0725 | −1.7319 → −1.8318 | −1.7075391 → −1.7085319 |
| *G_r52 (sec.)* | 36 | 16566 | +1.9932 → +2.0065 | +2.5038 → +2.5198 | −3.7164 → −3.8895 | −1.4270977 → −1.4284514 |
| *G_z60 (sec.)* | 24 | 14974 | +0.7289 → +0.7293 | +0.7830 → +0.7829 | +1.3897 → +1.4397 | −2.1336054 → −2.1338455 |
| *G_z60 (sec.)* | 30 | 14422 | +0.3550 → +0.3567 | +0.3971 → +0.3982 | −1.0143 → −1.0120 | −1.7065857 → −1.7067434 |
| *G_z60 (sec.)* | 36 | 14426 | +1.0250 → +1.0277 | +1.1966 → +1.1992 | −2.3911 → −2.3903 | −1.4253492 → −1.4255020 |

- **[NUM]** The cap affects the finest grid most. On G_h16, convergence moves $D_1/F_{\rm corr}-1$ by 0.18, 0.29 and 0.55 pp at $R_0$ = 24, 30, 36, and $E^Q_{\rm int}$ by about $-3$ to $-4.5\times10^{-3}$. On G_ref the moves are 0.04–0.14 pp, on G_h32 0.008–0.03 pp, and on G_r80 0.01–0.12 pp. The force ratios $X_1$ and $X_2$ move by at most 0.044 pp on any grid (G_h16, $R_0=36$). (L11)
- **[NUM]** The direction of the change is the same on all four binding grids: converging makes $E^Q_{\rm int}$ more negative and moves $D_1/F_{\rm corr}$ away from 1, at all three $R_0$. The secondary grids do not all follow this: G_r52 at $R_0=24$ and G_z60 at $R_0=30,36$ move slightly toward 1. (L11)

## 5. Q1 — B6C-12 bound verdicts (PREREG §7 (i))

All 12 binding cells are converged, so $r_k=0$ everywhere. Source: `verdict.csv` section `bound` (L11).

| Bound | Verdict | Max converged value | Location | Margin | Next-closest cells (margin) |
|---|---|---|---|---|---|
| $\lvert X_1-1\rvert\le1\%$ | **BOUND-HOLDS** | 0.9346% | G_h16, 36 | 0.0654 pp | G_ref 36 (0.070), G_h32 36 (0.072) |
| $\lvert X_2-1\rvert\le1.1\%$ | **BOUND-HOLDS** | 1.0892% | G_h32, 36 | 0.0108 pp | G_h16 36 (0.012), G_ref 36 (0.013) |
| $\lvert X_3-1\rvert\le1.9\%$ | **BOUND-HOLDS** | 1.8918% | G_h32, 36 | 0.0082 pp | G_ref 36 (0.064), G_h16 36 (0.112) |

- **[NUM]** All three B6C-12 bounds hold in all 12 binding cells (4 grids × 3 $R_0$) with converged σ-solves. The binding margins are thin: 0.065, 0.011 and 0.008 pp, all at $R_0=36$. (L11)
- **[NUM]** The binding cell of the 1.9% bound is G_h32 at $R_0=36$. There the converged value −1.8918% is 0.030 pp further from 1 than the capped −1.8616%. (L11)
- **[DER]** Premises: the B6C-12 bounds are rounded-up maxima of the capped values (register line 431), and the converged maxima above. Result: on these grids, B6C-12 needs **no** change to its numbers when "the capped solver" is replaced by "the converged solver". The bounds are not conservative: every margin is below 0.07 pp.

## 6. Q2 — test flips and F1 (PREREG §7 (ii))

**Binding grids (G_ref, G_h32, G_h16, G_r80).** Every cell is converged. Source: `verdict.csv` section `test` (L11).

| Test | Cells | Capped | Converged | Flips | Closest converged value to threshold |
|---|---|---|---|---|---|
| (a1) $F_{\rm corr}<0$, $D_1<0$ | 12 | 12 P | 12 P | 0 | — |
| (a2, restricted to 4 grids) | 3 | 3 P | 3 P | 0 | $R_0=36$: 0.577% (thr 2%) |
| (a3) per grid | 12 | 12 P | 12 P | 0 | G_h16 36: +0.935% |
| (a3) $h$-Richardson | 3 | 3 P | 3 P | 0 | extrapolated values +0.732%, +0.403%, +0.938% at $R_0$ = 24/30/36 (thr 2%) |
| (b) | 12 | 12 P | 12 P | 0 | G_h32 36: +1.089% |
| (c), $T$ recomputed | 12 | 12 P | 12 P | 0 | G_h32 36: −1.892% (T = 2%) |

- **[NUM]** No B6c test outcome flips on the binding grid set, at cell or at aggregate level. (L11)
- **[NUM]** $T(R_0)$ recomputed from the converged $h$-spread stays at 2% for every $R_0$. The combined spread $s$ shrinks from 0.112/0.257/0.444% (capped) to 0.033/0.049/0.054% (converged) at $R_0$ = 24/30/36. (L11; `verdict.csv` rows `T(R0)`)
- **[NUM]** The $h$-Richardson (a3) estimate uses $p_{\rm obs}$ of $X_1$ where it is defined: 0.690 at $R_0=24$ and 0.130 at $R_0=30$ (converged). At $R_0=36$ the fallback $p=2$ is used. The capped labels are 0.999, 2 and 2. (L11; `verdict.csv` rows `a3R`)
- **[DER]** (r1, R4.) The Richardson pass is decided by the extrapolated values themselves, not by the three inputs. A Richardson value can lie outside the range of its inputs, because $X^{\rm Rich}=X_{.16}+(X_{.16}-X_{.25})\,a(p)$ with $a(p)=1/((0.25/0.16)^p-1)$. Premises: PREREG §6 (a3) and the values in `verdict.csv`. The amplification factors are $a=2.77$, $16.7$ and $0.694$ for $p$ = 0.690, 0.130 and 2. The extrapolated converged $X_1-1$ values are +0.7318%, +0.4026% and +0.9377% at $R_0$ = 24/30/36. Each satisfies $\lvert X^{\rm Rich}-1\rvert\le2\%$, the smallest margin being 1.06 pp at $R_0=36$. The capped values are +0.7195%, +0.2856% and +0.8782%. The pass at $R_0=30$ rests on an extrapolation that amplifies the $h_{.25}\to h_{.16}$ difference 16.7-fold. It is a pass under the pre-registered rule, not evidence of an asymptotic regime.

**F1** (record t1130-15b529 / r0-claude-inv48: "with a converged sigma solver (a3) at G_r52, R0 = 36 becomes 2.0065% and fails").

- **[NUM]** On the secondary grid G_r52 at $R_0=36$, all four solves converged (≤ 16,566 iterations). $\lvert F_{\rm corr}/F_N-1\rvert$ is 1.9932% capped (a pass by 0.007 pp) and **2.0065%** converged (a fail by 0.0065 pp). That is exactly the value F1 quotes. **F1: CONFIRMED.** (L8, L11; `verdict.csv` section `F1`)
- **[NUM]** Consequence for the **six-grid retest set** (G_ref, G_h32, G_h16, G_r52, G_r80, G_z60 at $R_0\in\{24,30,36\}$; secondary, not binding): test (a) flips from PASS (capped) to **FAIL** (converged), only through (a3) at G_r52, $R_0=36$ (`verdict.csv`, `secondary,full-set,ALL,a_aggregate(a1&a2&a3)`: FLIP, capped=PASS converged=FAIL). On this set (a2) stays a pass, with 0.413/0.921/1.644% at $R_0$ = 24/30/36. Tests (b) and (c) fail both capped and converged at the same points as in B6c: (b) at G_r52 36 (+2.520%); (c) at G_r52 36 (−3.890%) and G_z60 36 (−2.390%). They do not flip. (L11; `verdict.csv` section `secondary`)
- **[NUM]** (r1, R4; corrected in r2.) The six-grid retest set is smaller than B6c's historical attraction domain. B6c's (a1) uses $F_{\rm corr}$ and $D_1$ only (B6c PLAN §5; `sim/lab/b6c/analyze.py` line 281). It is evaluated on every B6c grid, including G_r40, and at every $R_0\in\{20,24,30,36\}$. Neither G_r40 nor $R_0=20$ was rerun here (§10). The $\Delta R=2$ difference $D_2$ is a B6c diagnostic (PLAN §2: "reported, but none of them decides the verdict"), not part of (a1). The r1 text wrongly placed it there. Hence "test (a) fails with converged solves" is established for the six-grid retest set only. The (a3) failure at G_r52, $R_0=36$ is enough to make the conjunction fail on any larger set containing that cell, provided the converged G_r52 value stays above 2%. The parts of test (a) outside the retest set, namely (a1) on G_r40 and at $R_0=20$, were not recomputed.
- **[NUM]** On the binding grids alone, test (a) at $R_0=36$ passes both capped and converged. F1 is therefore a statement about the $L_\rho=52$ box. (L11)

## 7. Diagnostics: residuals, contraction, geometric tail

Source: `diagnostics.csv` (L12). The max of each quantity is taken over the 10 solves per grid.

| Grid | iters to tol (min–max) | max-update @5000 | res_max @5000 → final | res_L2 @5000 → final | rho1 (final) |
|---|---|---|---|---|---|
| G_ref | 15,984–19,210 | 1.23e-8 | 7.84e-7 → 6.40e-10 | 9.68e-4 → 7.90e-7 | 0.99950–0.99952 |
| G_h32 | 10,892–12,633 | 4.69e-9 | 1.83e-7 → 3.90e-10 | 2.27e-4 → 4.83e-7 | 0.99919–0.99923 |
| G_h16 | 31,424–41,080 | 2.10e-8 | 3.28e-6 → 1.56e-9 | 3.75e-3 → 1.93e-6 | 0.99979–0.99980 |
| G_r80 | 19,722–22,586 | 7.07e-9 | 4.52e-7 → 6.40e-10 | 6.93e-4 → 9.80e-7 | 0.99963–0.99964 |
| G_r52 (sec.) | 13,202–16,566 | 1.82e-8 | 1.17e-6 → 6.40e-10 | 1.15e-3 → 6.30e-7 | 0.99935–0.99938 |
| G_z60 (sec.) | 13,716–14,974 | 4.59e-9 | 2.94e-7 → 6.40e-10 | 3.14e-4 → 6.84e-7 | 0.99939–0.99942 |

- **[NUM]** All 60 reference solves met the stopping rule (max-update $<10^{-11}$), so PREREG §7 sets $r_k=0$ for every cell. The geometric-tail branch was not used. **No reference is unconverged** in the stopping-rule sense. (L11, L12)
- **[NUM]** At cap 5000 the G_h16 solves are the least converged. Their final residual is the largest (res_max 1.6e-9), and they need 6.3–8.2× the cap. This is consistent with stage-1 REPORT P2: a larger cap bias on the finest grid. (L12)
- **[NUM]** The `sigma_err_est` contraction-based estimate at the final checkpoint is ≤ 9.8e-8 on every grid. (L12)
- **[DER]** (r1, R2: what these diagnostics do and do not establish.) Neither the residuals nor `sigma_err_est` bounds the algebraic error of σ or of the force and energy ratios. Converting a residual $r$ into an error bound requires an estimate of $\lVert A^{-1}\rVert$ for the discrete operator, since $\lVert e\rVert\le\lVert A^{-1}\rVert\,\lVert r\rVert$. No such estimate was computed. The PREREG §7 tail expression $r_k=\lvert\Delta_k(5000)\rvert\,q/(1-q)$, with $q=\rho^{\,n-5000}$, is exact only under a premise that was not tested. That premise is that the error in the observable $X_k$ decays as a single geometric mode with the same factor $\rho$ over the measured interval and over all later iterations. Here $\rho$ is `rho1`, measured from the field-update norm. That measurement does not establish the premise for a force or energy ratio: two decaying modes can partly cancel between the measured checkpoints and leave a nonzero error at the final one. Stage 1 states this premise explicitly (stage-1 REPORT D3). **Status:** the residual, `sigma_err_est` and the tail expression are **diagnostics** or **conditional estimates**, not certified bounds. The frozen PREREG §7 wording is not edited. The r1 analyzer adds the suffix "[conditional: single-mode geometric-tail premise not established]" to any bound verdict that relies on $r_k>0$ (control C3 in `controls.txt`). The stage-2 bound verdicts are evaluated at the stopping rule only and do not use this branch.
- **[OQ]** How large is the algebraic error at max-update $10^{-11}$ in terms of $X_k$? The reviewer's tighter-tolerance control ($10^{-13}$, two cells: G_r52 $X_1-1=+2.0065006\%$, G_h32 $X_3-1=-1.8918378\%$) differs from the committed $10^{-11}$ values (+2.0064900%, −1.8918307%) by $1.1\times10^{-5}$ and $7\times10^{-6}$ pp respectively. Both cells therefore keep their outcome. This is the reviewer's observation; it was not rerun here, and two cells do not establish a bound for the others.
- **[NUM]** **Discriminating control:** the ladder is discriminating. 11 of 12 binding cells have $\max_k\lvert\Delta_k(5000)\rvert\ge0.01$ pp together with a strictly smaller final res_max in every solve. G_h32 $R_0=24$ is the exception, at 0.008 pp. (L11)

## 8. Q3 — B6C-07: observed $h$-order, capped vs converged (PREREG §7 (iii))

`order_p` is taken verbatim from `sim/lab/b6c/analyze.py`, with $h$ = 0.32, 0.25, 0.16. $r=(x_{.32}-x_{.25})/(x_{.25}-x_{.16})$. Source: `horder.csv` (L11).

**[DER]** (r2, R4.) There are two intervals here, and they must be kept apart. Premise: `order_p` solves $g(p)=r$ with $g(p)=(0.32^p-0.25^p)/(0.25^p-0.16^p)$, by bisection for $p$ on the **search interval** $(10^{-6},8)$, and returns None unless $g(10^{-6})<r<g(8)$. Evaluating $g$ at the endpoints gives the **admissible ratio interval** $r\in(0.553142,\,6.385495)$. This is computed by `python3 -c` (T5). A fitted order is admissible exactly when $x_{.25}\ne x_{.16}$ and $r$ lies in that ratio interval. A negative $r$ (non-monotone sequence) and a positive $r$ below 0.553142 are both inadmissible.

| Quantity | $R_0$ | $r$ capped | $p$ capped | $r$ converged | $p$ converged | Richardson($p$) converged |
|---|---|---|---|---|---|---|
| $E^Q_{\rm int}$ | 24 | −0.0595 | undef. | 1.4205 | 2.854 | −2.1339995 |
| $E^Q_{\rm int}$ | 30 | 0.0709 | undef. | 1.6043 | 3.243 | −1.7062215 |
| $E^Q_{\rm int}$ | 36 | 0.1633 | undef. | 1.9939 | 3.951 | −1.4239648 |
| $D_1$ | 24 | −0.0180 | undef. | 1.0661 | 1.956 | −0.0908779 |
| $D_1$ | 30 | 0.4036 | undef. | 1.0655 | 1.955 | −0.0566293 |
| $D_1$ | 36 | 0.3478 | undef. | 1.0631 | 1.948 | −0.0391581 |
| $D_1/F_{\rm corr}$ | 24 | −0.0047 | undef. | 1.2243 | 2.386 | 1.0155691 |
| $D_1/F_{\rm corr}$ | 30 | 0.4058 | undef. | 1.1572 | 2.210 | 0.9927974 |
| $D_1/F_{\rm corr}$ | 36 | 0.3488 | undef. | 1.1377 | 2.157 | 0.9824208 |
| $F_{\rm corr}$ | 24 | 0.2975 | undef. | 0.2695 | **undef.** | — |
| $F_{\rm corr}$ | 30 | 0.4810 | undef. | −0.2592 | **undef.** | — |
| $F_{\rm corr}$ | 36 | 0.3672 | undef. | −1.1131 | **undef.** | — |

- **[NUM]** With converged solves, a fitted order is admissible under `order_p` (ratio $r$ inside the admissible ratio interval $(0.553142,6.385495)$, equivalently $p\in(10^{-6},8)$) for $E^Q_{\rm int}$, $D_1$ and $D_1/F_{\rm corr}$ at every $R_0$. $p(D_1)$ is 1.95–1.96; $p(D_1/F_{\rm corr})$ is 2.16–2.39; $p(E^Q_{\rm int})$ is 2.85–3.95 and grows with $R_0$. With capped solves, none of these 9 is admissible. (L11)
- **[NUM]** $p(F_{\rm corr})$ stays undefined at all three $R_0$, although all $h$-cells are converged. The converged $F_{\rm corr}$ varies over the three $h$ by at most $5.7\times10^{-6}$ absolute. The relative spread is $6.4\times10^{-5}$ at $R_0=24$, $3.0\times10^{-5}$ at $R_0=30$ and $1.9\times10^{-5}$ at $R_0=36$. It is non-monotone in $h$ at $R_0=30$ and 36 ($r<0$). At $R_0=24$ it is monotone, but $r=0.2695$ lies below the admissible ratio interval $(0.553142,6.385495)$, so no $p\in(10^{-6},8)$ fits. (L11; `horder.csv`)
- **Verdict (pre-registered): B6C-07 NOT-SUPPORTED.** One of the four pre-registered quantities ($F_{\rm corr}$) still has undefined $p$ at $R_0$ values where convergence was reached.
- **[NUM]** Stated alongside the verdict, which it does not change. For the three energy-based quantities, fitted-order eligibility changes in the direction B6C-07 predicts: an admissible fitted order exists in 0 of 9 cases capped and in 9 of 9 converged.
- **[DER]** (r3, R2-04: two different objects are being assessed.) Premises: the task text and PREREG §7 (iii) define the stage-2 criterion over four quantities ($E^Q_{\rm int}$, $D_1$, $D_1/F_{\rm corr}$, $F_{\rm corr}$). The registered HYPOTHESIS B6C-07 (`publication/2026-12/CLAIMS_REGISTER.md` line 248) reads "the non-asymptotic $h$-behaviour of the interaction energy and its derivative is likely dominated by the capped σ-SOR rather than by truncation error". Conclusions:
  1. The verdict **NOT-SUPPORTED** belongs to the pre-registered four-quantity criterion, an operationalization that is broader than the registered text. It is not a refutation of the registered sentence.
  2. For the two quantities the registered text names, $E^Q_{\rm int}$ and $D_1$, an admissible fitted order exists in 0 of 6 cases capped and 6 of 6 converged (`horder.csv`). That is evidence about fit admissibility only, and it is consistent with the registered sentence.
  3. It does not test "dominated by". Admissibility of a three-point fit cannot separate a solver-error contribution from a truncation-error contribution (next item).
  4. No verdict on the narrower registered sentence was pre-registered, so none is issued here.
- *Scope:* this configuration, these three $h$-grids at one box, this solver and stopping rule.
- **[DER]** (r1, R4.) What this split shows and does not show. Premises: `order_p` returns a value exactly when the three-point sequence is monotone and its ratio lies in the admissible range; the converged inputs meet the stopping rule. Conclusion: the cap is sufficient to make the energy-based fitted orders inadmissible in this test. A three-point fit with one free exponent always matches three admissible points exactly. Admissibility therefore does not show that the $h$-dependence is asymptotic or of the fitted order, nor that the cap accounts for the whole non-asymptotic behaviour. The spread of $p(E^Q_{\rm int})$ from 2.85 to 3.95 across $R_0$ points the same way.
- **[NUM]** (r1, R4.) Every ladder row prints `z_mid` = 0 (all 120 rows of `ladder.csv`), so the force midplane lies on a grid node on every grid. The r0 report listed the "$z$-placement of the plane relative to the nodes" as a candidate cause of the inadmissible $p(F_{\rm corr})$. That candidate is withdrawn: it is inconsistent with this observation.
- **[HYP]** The inadmissible $p(F_{\rm corr})$ is not caused by the solver cap in this test, since all $h$-cells met the stopping rule. One candidate mechanism: on these grids the $h$-variation of the midplane force estimator is at the $10^{-5}$–$10^{-4}$ relative level, where error terms of different sign could make a three-point order estimate meaningless. Possible terms are the radial quadrature over the midplane and the box-dependent truncation of the tail. Neither was isolated or tested. *Scope:* this estimator, these three grids.
- **[NUM]** (Post-hoc, no verdict use.) The converged $p$-Richardson values of $D_1/F_{\rm corr}-1$ are +1.557%, −0.720% and −1.758% at $R_0$ = 24/30/36. All lie within the 1.9% B6C-12 bound. This is a three-point extrapolation at one box ($L_\rho=64$, $L_z=80$) and is not a continuum statement. (`horder.csv`)

## 9. Deviations from PREREG_STAGE2 and from the task text

1. **Driver edited after the first `analyze`.** Two additions were made, then `analyze` was rerun (L11):
   - a `diag` phase that writes `diagnostics.csv` for §7;
   - a `capped_label` note on the (a3)-Richardson rows of `verdict.csv`.

   Neither touches any threshold, definition or verdict rule. The verdict columns are unchanged between the two runs, because the same inputs feed the same code path.
2. **Several ladder commands per tool call.** The six binding commands ran as two shell invocations, and the two secondary commands as one. Each command was a separate foreground process with its own 520 s hard cap. The invocations took ≈ 59 s, ≈ 56 s and ≈ 23 s (the last including `collect`), all below 540 s. "One command per grid, or per $R_0$ for G_h16" holds at the level of driver commands.
3. **`collect` was run once after the gate and before the pilot**, to read the gate result. This is the order in the README. The final `collect` (L10) overwrote its partial `ladder.csv` and `timing.csv`.
4. **G_ref stage-1 rows reused** for single0 and $R\in\{29,30,31,35,36,37\}$, as pre-registered (PREREG §2). Only the $R_0=30$ part of them is re-derived by the gate. The $R_0=36$ G_ref rows (35, 36, 37) are not re-derived in stage 2; they rely on stage-1 provenance. **[NUM]** Their cap-5000 rows were checked against B6c in stage 1 (`data/lab/b6d/reguard.csv`).
5. No C++ change, no change of kernel, tolerance, boundary, ansatz or estimator. The binary is built from `sim/lab/b6d/e7_two_body_b6d.cpp` exactly as committed (stage-1 hash `2f876b86…b4a4`, re-checked in L14).

**Revision r1 deviations (made after all stage-2 results were known; none changes a threshold, definition, verdict category or projection rule of the frozen PREREG):**

6. **Analyzer eligibility enforcement (R1).** The r0 analyzer did not implement the PREREG §3/§7 failure-path semantics. The reviewer found five cases: an exception on a single-only ladder; PASS from an empty `all()` when R0=36 stencils were missing; aggregate no-flip with an unconverged required row; unqualified no-flip on identical checkpoints; and PASS lines with exit 0 after a forced gate failure. The r1 analyzer applies these rules before scoring:
   - gate FAIL or missing → every non-cell verdict is `UNCERTIFIED`, stdout and `summary.txt` contain no verdict token, exit code 9;
   - a missing input → `NOT-RUN (operational)`;
   - an unconverged input → `NOT-DETERMINED (unconverged)` for **flip and test cells** and for every test aggregate, F1 and the (a) at $R_0=36$ line;
   - **bound cells are the exception** (r2 correction, R3). Here PREREG §7 (i) prescribes the geometric-tail branch for an unconverged cell that has a final checkpoint. The analyzer applies it and returns HOLDS or EXCEEDED with the suffix `[conditional: single-mode geometric-tail premise not established]`, or NOT-DETERMINED. The per-bound aggregate inherits the suffix. Control C3 shows exactly this: three conditional HOLDS cells and three conditional BOUND-HOLDS aggregates. Such a verdict is a **conditional estimate**, not an unconditional bound verdict. The r1 wording, "a cell or aggregate with any … unconverged input → NOT-DETERMINED", was wrong for bounds and is withdrawn;
   - a non-discriminating control → every no-flip carries `[non-discriminating ladder]`.

   It also adds `a_aggregate(a1&a2&a3)` rows for the binding set and the six-grid retest set. On the committed CSVs every r0 number and verdict is unchanged (`horder.csv` byte-identical; `verdict.csv` differs only by added labels and rows, checked key by key). Controls C0–C6 in `controls.txt` test each path. This was a reported deviation in r0 terms ("where the two differ, PREREG governs"): the r0 code was the one that departed from PREREG §3/§7, and r1 brings it into line.
7. **Conditional label on tail-based bound verdicts (R2).** PREREG §7 defines HOLDS/EXCEEDED for unconverged cells through $r_k$. The r1 analyzer keeps that rule and adds the suffix "[conditional: single-mode geometric-tail premise not established]" to such verdicts and to any aggregate that depends on them. This labelling is conservative: it changes no category, and no stage-2 cell uses it.
8. **Launch guards (R5).** GO requires a successful pilot: exit 0, not killed, DONE marker, final checkpoint `converged=1` at `max_iter`=10⁶. Every ladder command, binding or secondary and under GO or PARTIAL-GO, is skipped if the compute used plus its projection exceeds 1800 s. Its hard deadline is min(520 s, remaining budget). Skips are logged as `SKIP(command)`; failures and timeouts are reported with exit 8. Controls P1–P3, L1 and L2 in `controls.txt` test this. The committed `pilot.csv`, `ladder.csv` and `timing.csv` come from the r0 driver (SHA-256 `f988b35a…d9b5`). Under the r1 rules the r0 run would have taken the same decisions (§3). The r1 driver re-ran the whole ladder in scratch and reproduced every committed number (§13, R1–R4).
9. **Execution scope of the r0 repository checks (R3).** In r0, `make verify` and `make replay-check` were run in the working tree. The Makefile (`verify: sim/verify_regressions`, `replay-check: sim/replay_f1_h1_i1_fixed_tqli`, rule `sim/%: sim/%.cpp`) builds those two executables when they are absent or stale. Neither exists in this snapshot, and no record shows that either existed in the r0 workspace. The r0 commands therefore most probably wrote `sim/verify_regressions` and `sim/replay_f1_h1_i1_fixed_tqli` outside `scope_paths`. That cannot be confirmed from here. Neither file was part of the r0 patch (14 files, all in scope). **Recorded as an execution-scope deviation of r0.** In r1 both checks ran in a scratch copy (`$LAB_SCRATCH/mk/repo`, made by `rsync` without `data/lab/scratch` and `.lab`). Afterwards the working tree was checked and neither executable exists (§14).

**Revision r2 deviations.** These were made after all results were known. None changes a threshold, definition, verdict category or projection rule of the frozen PREREG, and all are conservative.

10. **Gate receipt validated before scoring (R1).** The reviewer showed two defects in r1. First, a stand-in that replayed matching checkpoints but exited 1 still gave GATE PASS. Second, a gate.csv with a failed detail row under a PASS summary still gave BOUND-HOLDS. The cause was that r1 trusted field equality and the summary row, and applied UNCERTIFIED only after scoring. The r2 rules:
    - `gate` returns 8 unless all five processes exit 0 unkilled, and 3 if the budget leaves no deadline.
    - `collect` appends `proc:exit=…`, `proc:killed` or `proc:no-DONE` to any comparison whose process was not clean, which sets `identical=0`.
    - `analyze` starts with `gate_receipt()`. That check requires exactly the nine expected (check, kind, R, cap) comparisons, each `identical=1` with an empty mismatch and the expected field count. It also requires exactly one summary row with PASS that is consistent with those comparisons, and a clean `timing.csv` record (exit 0, not killed) for each of the five gate processes. If any part fails, `analyze` writes only UNCERTIFIED rows and the reasons, overwrites `horder.csv` with an UNCERTIFIED marker, and exits 9. No quantity is computed.

    Controls C7–C10 and G0–G3 test these paths. G0 is the positive control: the same replay with exit 0 and DONE gives GATE PASS. The committed r0 receipt passes the stricter check, so the committed verdicts are unchanged.
11. **Budget and deadlines (R2).** The r1 deadline used `time.time()`, was checked only after a 0.1 s sleep and poll, and did not apply to gate or pilot. Control L2 overshot to 1800.131 s. In r2:
    - every solver phase (gate, pilot, ladder, secondary) gets the deadline min(520 s, 1800 s − used − 2 s) on `time.monotonic()`;
    - the deadline is checked before each poll, and the sleep never extends past it;
    - the 2 s reserve absorbs kill, wait and bookkeeping;
    - a phase whose deadline would be ≤ 0 is skipped and logged.

    Control L2 now ends at 1798.1 s (wall 1.095 s including cleanup). L3 and P4 skip without launching. G3 skips the gate, which then fails.
12. **Job status carried into eligibility (R2).** `analyze` reads the last per-job process record in `timing.csv`. A killed job without its final checkpoint gives NOT-DETERMINED (operational: timed out) rather than NOT-RUN. A killed job whose final checkpoint was printed is scored, as the PREREG §5 exception requires. A non-zero exit, a missing DONE marker or a missing process record gives NOT-DETERMINED (operational: job failed). Every operational cell is excluded from all scoring. Controls C11–C13 test this. `collect` also prints every unclean job. **[NUM]** (r3 correction, R2-04.) The aggregate outcomes differ between the three controls. In C11 (killed before the final checkpoint) and C13 (exit 1), the affected cells are operational NOT-DETERMINED, and so are the bound and test aggregates. In C12 (killed **after** the final checkpoint) the solve is scored under the PREREG §5 exception, and `verdict.csv`, `summary.txt` and `horder.csv` are identical to the committed baseline verdicts. The r2 structured claim that all three controls give NOT-DETERMINED aggregates was wrong for C12 and is withdrawn.
13. **Secondary invocation-time condition enforced (R2).** In r0 this condition was checked by hand. Now `ladder r52` and `ladder z60` run only if the operator sets `B6D2_INVOCATION_LEFT_MIN` ≥ 15 (README). Controls S1–S3 test this.
14. **Unconverged h-order fits labelled (R3).** In r1, fits to unconverged final checkpoints went into the `converged_*` columns of `horder.csv`. Now those columns are filled only when all three $h$-cells meet the stopping rule. Otherwise `converged_*` is NA, and the final-checkpoint fit appears only in `verdict.csv` section `B6C-07-diagnostic`, labelled "diagnostic only (unconverged final checkpoint)" (control C14). On the committed data every $h$-set is converged, so `horder.csv` is byte-identical.
15. **r0 make-scope (R5).** Item 9 stands unchanged. No receipt available in this snapshot resolves whether the r0 `make` runs created `sim/verify_regressions` and `sim/replay_f1_h1_i1_fixed_tqli`. The r0 workspace state is not part of the snapshot, and the r1 and r2 `.lab` records hold only later results. **[OQ]** It therefore remains open. The r2 checks were again run in a scratch copy (§14).

**Revision r3 deviations.** These were made after all results were known. None changes a threshold, definition, verdict category or projection rule of the frozen PREREG, and all are conservative.

16. **Gate attempts bound to one receipt (R2-01).** The reviewer copied a successful run, charged 1799 s to its ledger, and ran gate, collect and analyze. The gate was skipped (exit 3). `collect` nevertheless printed GATE PASS, and `analyze` issued all three BOUND-HOLDS verdicts. The cause was that the receipt readers dropped SKIP records and reused earlier per-job successes and raw logs. The r3 rules:
    - `gate` first makes a new attempt id (UTC, pid, monotonic ns). It then deletes every `gate__*` raw log and the earlier `gate.csv`, writes `gate_attempt.json` with status `started`, and logs an `ATTEMPT(gate)` record. Only after that does it check the budget. The final status is `skipped-budget`, `ran-ok` or `ran-failed`.
    - Each gate raw log starts with `ATTEMPT,<id>`, and each gate process record carries the id.
    - `collect` certifies only the current attempt, and only if its status is `ran-ok`. It uses only process records with that id and requires every raw log to carry it. Otherwise it appends `attempt:<status>` or `raw:attempt-mismatch` to each comparison. It writes the id into every `gate.csv` row and an `attempt` column into `timing.csv`.
    - `analyze` requires a single id across the receipt, equal to the **latest** `ATTEMPT(gate)` record in `timing.csv`, and reads only the gate process records of that id.
    - A receipt without ids is accepted only if it is byte-identical to the pinned r0 receipt (SHA-256 `cb04f52c…29b0`, as listed in `SHA256SUMS.txt` since r0) **and** `timing.csv` records no id-carrying gate attempt. This is what keeps the committed r0 receipt valid. Any re-run of `gate` replaces it with an id-carrying receipt.

    Controls G4–G6, C16 and C17 test these paths. G4 also runs `analyze` straight after the skipped attempt, without `collect`, and gets UNCERTIFIED because `gate.csv` was deleted. **[NUM]** On a copy of the real r3 re-run (U2), the reviewer's sequence now gives gate skipped, collect exit 9 (`attempt:skipped-budget`), and analyze UNCERTIFIED exit 9 (U3).
17. **A failed pilot authorizes nothing (R2-02).** In r2 a failed pilot still wrote `PARTIAL-GO` with a finite runtime, and `ladder` checked only for NaN, so ten stand-in processes were launched. PREREG §4 projects from the timed **converged** single-soliton solve and says nothing about a failed one. r3 reads it fail-closed:
    - without a successful pilot there is no projection, so `pilot` writes `decision = NO-GO (pilot failed)` and exits 4;
    - `pilot` deletes the earlier `pilot.csv` before it starts;
    - `ladder` launches nothing unless `pilot.csv` has `pilot_ok=1` and decision GO or PARTIAL-GO.

    Control P5 (exit-1 stand-in, then `ladder h32`) launches no process and writes no raw log. P6 is the positive control, and P1–P4 now expect NO-GO and exit 4. The real pilot succeeded in r0–r3, so no committed decision changes.
18. **(a2) over magnitudes (R2-03).** r2 computed $\lvert\min F\rvert/\lvert\max F\rvert-1$ over the signed extrema. That equals the pre-registered $\max\lvert F\rvert/\min\lvert F\rvert-1$ only when all forces are negative. r3 takes the extrema of $\lvert F\rvert$ and scores $\min\lvert F\rvert=0$ as an infinite spread (fail). (a1) remains the separate attraction test. For all-negative inputs the two expressions are the same floating-point operations on the same numbers, so the committed outputs are byte-identical (U0). Control C15 is the reviewer's case: forces −2, −1, +2, −2 give a spread of 1 (100%) and a capped-pass to converged-fail FLIP. (a1) flips separately on the positive cell.
19. **Wording (R2-04).** The §11 B6C-02 entry no longer lists $D_2$ among (a1) cells, consistent with §6. §8 and §11 separate the pre-registered four-quantity B6C-07 verdict from the narrower registered sentence. §9 item 12 corrects the C11–C13 aggregate statement. The §0 table now carries labels and command IDs.

## 10. Limitations and negative results

- **[NUM] Negative result.** HYPOTHESIS B6C-07, as pre-registered over four quantities, is **NOT-SUPPORTED**: $p(F_{\rm corr})$ stays undefined after convergence.
- **[NUM] Negative result.** F1 is confirmed. With converged solves, test (a) on the six-grid retest set fails, by 0.0065 pp at G_r52, $R_0=36$. The B6C-02 "marginal pass" does not survive convergence on that set (§6).
- **[NUM] Negative result (r1).** The r0 analyzer did not enforce the pre-registered failure-path semantics (R1). It produced correct verdicts on the actual ladder only because every gate, convergence and control condition happened to be met. It would have produced unqualified or wrong verdicts on a partial, unconverged, non-discriminating or uncertified ladder (§9 item 6).
- **[NUM] Negative result (r2).** The r1 driver could still certify a gate whose processes had failed. It could score a contradictory gate receipt, overshoot the compute cap by about 0.13 s in a synthetic control, and report a timed-out solve as NOT-RUN (§9 items 10–12, reviewer evidence). On the actual ladder none of these paths was taken: the committed receipt, process records and deadlines all pass the r2 checks.
- **[NUM] Negative result (r3).** The r2 driver could certify a gate from an earlier attempt's raw logs and process records after a budget-skipped retry. A failed pilot could authorize ladder launches. (a2) understated the pre-registered spread for mixed-sign forces (§9 items 16–18, reviewer evidence). None of these paths was taken on the actual ladder: one gate attempt, a successful pilot, and attractive forces in every cell.
- **[NUM]** The B6C-12 bounds survive, but two of three margins are ≈ 0.01 pp. A different, equally defensible choice could move a value across a bound. Examples: another midplane estimator, tolerance $10^{-13}$, or a two-centre exterior boundary (stage 2b). **[OQ]** Whether the bounds survive the stage-2b boundary change is open.
- **[MA]** "Converged" means SOR max-update $<10^{-11}$, a stopping rule. The algebraic error is **not bounded**. The residuals and `sigma_err_est` are diagnostics, and the geometric-tail expression is conditional on an untested single-mode premise (§7). Discretization error ($h$) and box error ($L_\rho$, $L_z$) are **not** controlled. Three $h$ values at one box, and two box sizes per direction, do not establish asymptotic convergence.
- **[MA]** The configuration is a constrained adiabatic superposition. It is not a stationary two-body solution, and $D_1$ is a central difference with $\Delta R=1$ only. $R_0=20$ and G_r40 were not rerun, so B6c's (a1) cells there are not covered. The $\Delta R=2$ diagnostic $D_2$ was not recomputed either; it enters no B6c test.
- **[NUM]** Wall times are machine-dependent. All other printed fields reproduce bit-for-bit (§2).

## 11. Implications for register entries (proposals only; the register is not edited)

Each entry states the classification of its basis and of the proposal. The proposals are **[DER]** recommendations from the stated numbers, not register changes. No claim is promoted.


- **B6C-02** (test (a) passes marginally, capped). **[NUM]** basis, **[DER]** proposal (premises: the F1 numbers and the B6c conjunction rule): **qualify**. With converged σ-solves, (a3) at G_r52, $R_0=36$ is 2.0065% > 2%, so test (a) on the six-grid retest set **fails** (F1 CONFIRMED, §6). The capped pass depends on the 5000-iteration cap, at a 0.0065 pp margin. Within the retest set, (a1) and (a2) do not flip. B6c's (a1) cells outside the retest set (G_r40 at every $R_0$, and every grid at $R_0=20$; (a1) uses $F_{\rm corr}$ and $D_1$ only, §6) were not recomputed. The $\Delta R=2$ diagnostic $D_2$ is not part of (a1) (r3 correction, R2-04). Scope: this configuration, these grids, this solver and stopping rule.
- **B6C-05** (all 140 solves capped). **[NUM]** basis (§4, §6), **[DER]** proposal: **keep, and add the quantified effect on the B6C-12 and secondary grids.** Every solve converges in 10,892–41,080 iterations (2.2–8.2× the cap). The cap changes $X_1$ and $X_2$ by ≤ 0.044 pp and $X_3$ by ≤ 0.55 pp; the largest change is on G_h16. It also changes $E^Q_{\rm int}$ by up to $4.5\times10^{-3}$. Within the six grids, no pre-registered B6c test flips except F1 (§4, §6).
- **B6C-06** (observed $h$-order undefined for four quantities). **[NUM]** basis (§8), **[DER]** proposal: **qualify as a capped-solver observation.** With converged solves, a fitted order is admissible for $E^Q_{\rm int}$, $D_1$ and $D_1/F_{\rm corr}$ at all $R_0$, and is still inadmissible for $F_{\rm corr}$ (§8).
- **B6C-07** (HYPOTHESIS: the non-asymptotic $h$-behaviour is dominated by the capped SOR). **[NUM]** verdict (pre-registered rule, §8); **[DER]** reading of the split (premises in §8); the cause of the inadmissible $F_{\rm corr}$ order stays **[HYP]**/**[OQ]**. Proposal: record the pre-registered verdict **NOT-SUPPORTED** as the verdict of the stage-2 four-quantity criterion, explicitly not as a verdict on the narrower registered sentence about the interaction energy and its derivative (r3, R2-04; §8). For that sentence, record only the fit-admissibility observation for $E^Q_{\rm int}$ and $D_1$: 0/6 capped, 6/6 converged. That observation is consistent with the sentence, but it does not test "dominated by". Keep the entry a HYPOTHESIS. Also record the split result stated as fitted-order eligibility. For the energy and its derivative, the cap is sufficient to make the fitted order inadmissible in this test: 0/9 admissible capped, 9/9 converged. Three-point admissibility does not establish that the cap accounts for all of the non-asymptotic $h$-behaviour (§8). The inadmissible order of $F_{\rm corr}$ is not explained by the cap. Do not promote. Any restatement restricted to the energy quantities would be a post-hoc narrowing and needs its own review.
- **B6C-12** (CONDITIONAL_CONSTRUCTION, "capped solver"). **[NUM]** basis (§5); **[DER]** proposal (premises: §5 maxima, register line 431); the stage-2b boundary question is **[OQ]**. Proposal: the three bounds **hold unchanged** with converged σ-solves on all four grids and all three $R_0$. The margins are 0.065 / 0.011 / 0.008 pp (§5). The conditioning clause "the capped solver" may be replaced by "the capped solver or the solver run to the max-update $<10^{-11}$ stopping rule". This is a stopping rule, not a certified algebraic-error bound (§7). The note that the margins are ≈ 0.01 pp should be kept. Nothing here supports promotion beyond CONDITIONAL_CONSTRUCTION. The exterior-boundary question (stage 2b) remains open.

## 12. Model-assumptions register

### Model assumptions register — M-FLS in-phase S1+S1 constrained adiabatic superposition, σ-SOR convergence control (`sim/lab/b6d/e7_two_body_b6d.cpp`, `sim/lab/b6d/stage2/run_stage2.py`)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Two coupled continuous fields $(\sigma,\psi)$ of the M-FLS model; σ is the "space" field, ψ the matter field | `IMPOSED` | `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md` §4.1 |
| Mathematical model | Two copies of the radial S1 soliton ($\omega=0.66397$) placed at $\pm R/2$ on the axis, in phase; ψ fixed (adiabatic superposition); σ relaxed by SOR | `IMPOSED` (ansatz); not a stationary two-body solution | B6c PLAN §2; stage-1 REPORT |
| Discretization | Axisymmetric FD, $h\in\{0.32,0.25,0.16\}$; boxes $L_\rho\in\{52,64,80\}$, $L_z\in\{60,80\}$ | `COMPUTATIONAL` | PREREG_STAGE2 §2 |
| Regulator / cutoff | Finite box; analytic exterior monopole tail added to the midplane force (`F_tail`) | `COMPUTATIONAL` + `IMPOSED` (tail model) | B6c PLAN §2 |
| Boundary conditions | Origin-centred Robin condition for σ at the box edge | `IMPOSED` (to be varied in stage 2b) | stage-1 REPORT |
| Other numerical choices | SOR $w=1.95$, tol $10^{-11}$ on max-update, cap $10^6$; estimators $F_{\rm corr}$, $F_{\rm raw}$, $E^Q_{\rm int}$ with $\omega_{\rm ad}=(1-C/R)\omega$, $D_1$ with $\Delta R=1$ | `COMPUTATIONAL` | PREREG_STAGE2 §6 |
| Excitation ladder X0–X5 | X0: axisymmetric two-centre superposition of the X1 S1 soliton · X1: S1 existence under the radial ansatz (inherited from Phase A–B) · X2: not addressed · X3: not addressed (no dynamics) · X4, X5: not addressed | mixed | §4.1 of the standard |
| Geometric facets | dimensionality: 3D reduced to 2D axisymmetric · topology: $\mathbb R^3$ · adjacency: FD stencil · background: flat · effective metric: not used | `IMPOSED` / `COMPUTATIONAL` | — |
| Result type | Numerical convergence control of a conditional construction (B6C-12) | | |
| Scope sentence (N3) | "These results hold for the in-phase S1+S1 constrained adiabatic superposition of M-FLS, with only σ relaxed, on the six listed axisymmetric FD grids with origin-centred Robin σ boundary and analytic exterior tail, with SOR converged to max-update $<10^{-11}$, at $R_0\in\{24,30,36\}$." | | |

## 13. Commands (IDs)

All commands were run from the repository root with `LAB_SCRATCH=data/lab/scratch`. Exit codes are in `timing.csv`.

| ID | Command | Result |
|---|---|---|
| L0 | `shasum -a 256 research/track-b/B6d-two-body-solver-control/PREREG_STAGE2.md` (freeze) | `99aaeb27…e066`, 08:51:43Z |
| L1 | `python3 -I sim/lab/b6d/stage2/run_stage2.py build` | exit 0 |
| L2 | `python3 -I sim/lab/b6d/stage2/run_stage2.py gate` | 7.6 s, all exits 0 |
| L3 | `python3 -I sim/lab/b6d/stage2/run_stage2.py collect` (after gate) | GATE PASS |
| L4 | `python3 -I sim/lab/b6d/stage2/run_stage2.py pilot` | $t_p$ = 16.75 s, $T_{\rm proj}$ = 214.8 s, GO |
| L5 | `… ladder h32`, `… ladder h16_24`, `… ladder h16_30` | 6.2 / 23.3 / 24.9 s, exits 0 |
| L6 | `… ladder h16_36`, `… ladder r80`, `… ladder ref_24` | 25.8 / 22.7 / 4.9 s, exits 0 |
| L8 | `… ladder r52`, `… ladder z60` (secondary) | 11.0 / 9.2 s, exits 0 |
| L10 | `python3 -I sim/lab/b6d/stage2/run_stage2.py collect` | GATE PASS; 53 cap-5000 rows vs B6c raw, 0 mismatches |
| L11 | `python3 -I sim/lab/b6d/stage2/run_stage2.py analyze` | `verdict.csv`, `horder.csv`, `summary.txt` |
| L12 | `python3 -I sim/lab/b6d/stage2/run_stage2.py diag` | `diagnostics.csv` |
| L13 | `make verify`; `make replay-check` | see §14 |
| L14 | `shasum -a 256 -c` over `data/lab/b6d/stage2/SHA256SUMS.txt`; PREREG re-hash | PREREG unchanged |

**Revision r1 commands** (repository root, `LAB_SCRATCH=$PWD/data/lab/scratch`):

| ID | Command | Result |
|---|---|---|
| R0 | `python3 -I sim/lab/b6d/stage2/run_stage2.py analyze` (revised analyzer, committed CSVs) | exit 0; all r0 numbers and verdicts unchanged; `verdict.csv`, `summary.txt` rewritten (labels and rows added) |
| R1 | `python3 -I sim/lab/b6d/stage2/controls.py` | `controls.txt`: **12/12 controls pass** (C0–C6 analyzer, P1–P3 pilot, L1–L2 ladder); solver not run; ≈ 5 s |
| R2 | with `LAB_SCRATCH=$PWD/data/lab/scratch/rerun B6D2_OUT=$PWD/data/lab/scratch/rerun/out`: `run_stage2.py build`, `gate`, `collect`, `pilot`, `ladder {h32,h16_24,h16_30}` | GATE PASS; pilot `pilot_ok=1`, $t_p$=16.58 s, $T_{\rm proj}$=212.5 s, GO (09:19:59Z); ladders 6.5 / 24.2 / 25.1 s, all exits 0 |
| R3 | same environment: `ladder {h16_36,r80,ref_24,r52,z60}`, `collect`, `analyze`, `diag` | 26.3 / 23.4 / 4.9 / 12.0 / 9.9 s, all exits 0; 53 cap-5000 rows vs B6c raw, 0 mismatches; total compute 156.5 s |
| R4 | comparison of the R3 outputs with the committed files | `verdict.csv`, `summary.txt`, `horder.csv`, `gate.csv` byte-identical; `ladder.csv` (120 rows) and `diagnostics.csv` identical except wall-time fields |
| R5 | `rsync -a --exclude data/lab/scratch --exclude .lab ./ $LAB_SCRATCH/mk/repo/`, then `make verify` and `make replay-check` inside that copy | see §14 |
| R6 | `shasum -a 256 -c` over the updated `SHA256SUMS.txt`; PREREG re-hash | PREREG unchanged (`99aaeb27…e066`) |

**Revision r2 commands** (repository root):

| ID | Command | Result |
|---|---|---|
| T0 | `python3 -I sim/lab/b6d/stage2/run_stage2.py analyze` (r2 analyzer, committed CSVs) | exit 0; `verdict.csv`, `summary.txt`, `horder.csv` byte-identical to r1 |
| T1 | `python3 -I sim/lab/b6d/stage2/controls.py` | `controls.txt`: **29/29 controls pass** (C0–C14, P1–P4, L1–L3, S1–S3, G0–G3); solver not run; ≈ 8 s |
| T2 | with `LAB_SCRATCH=$PWD/data/lab/scratch/rerun2 B6D2_OUT=$PWD/data/lab/scratch/rerun2/out`: `build`, `gate`, `collect`, `pilot`, `ladder {h32,h16_24,h16_30,h16_36,r80,ref_24}`, `B6D2_INVOCATION_LEFT_MIN=20 ladder {r52,z60}`, `collect`, `analyze`, `diag` (one foreground call, 09:45:45–09:48:25Z) | gate 7.9 s, all 5 exits 0, gate exit 0, GATE PASS; pilot `pilot_ok=1`, $t_p$=16.61 s, $T_{\rm proj}$=212.9 s, GO (09:46:11Z); ladders 6.5 / 24.3 / 25.7 / 26.9 / 23.4 / 5.0 / 11.8 / 10.1 s, all exits 0; 53 cap-5000 rows vs B6c raw, 0 mismatches; compute 158.2 s |
| T3 | comparison of the T2 outputs with the committed files | `verdict.csv`, `summary.txt`, `horder.csv`, `gate.csv` byte-identical; `ladder.csv` (120 rows) and `diagnostics.csv` identical except wall-time fields |
| T4 | `rsync -a --exclude data/lab/scratch --exclude .lab ./ $LAB_SCRATCH/mk2/repo/`, then `make verify` and `make replay-check` inside that copy | see §14 |
| T5 | `python3 -c "g=lambda p:(0.32**p-0.25**p)/(0.25**p-0.16**p); print(g(1e-6), g(8.0))"` | 0.553142, 6.385495 (admissible ratio interval, §8) |
| T6 | `shasum -a 256 -c` over the updated `SHA256SUMS.txt`; PREREG re-hash | PREREG unchanged (`99aaeb27…e066`) |

**Revision r3 commands** (repository root):

| ID | Command | Result |
|---|---|---|
| U0 | `LAB_SCRATCH=$PWD/data/lab/scratch/r3chk B6D2_OUT=…/r3chk/out python3 -I sim/lab/b6d/stage2/run_stage2.py analyze` on copies of the committed `gate,ladder,timing,pilot.csv` | exit 0; `verdict.csv`, `summary.txt`, `horder.csv` byte-identical (`cmp`) to the committed files |
| U1 | `python3 -I sim/lab/b6d/stage2/controls.py` | `controls.txt`: **37/37 controls pass** (C0–C17, P1–P6, L1–L3, S1–S3, G0–G6); solver not run; ≈ 13 s |
| U2 | with `LAB_SCRATCH=$PWD/data/lab/scratch/rerun3 B6D2_OUT=$PWD/data/lab/scratch/rerun3/out`: `build`, `gate`, `collect`, `pilot`, `ladder {h32,h16_24,h16_30,h16_36,r80,ref_24}`, `B6D2_INVOCATION_LEFT_MIN=30 ladder {r52,z60}`, `collect`, `analyze`, `diag` (one foreground call, 10:10:03–10:12:47Z) | all exits 0; gate 7.8 s, attempt `gate-20261210T101004…`, status `ran-ok`, GATE PASS; pilot `pilot_ok=1`, $t_p$=16.68 s, $T_{\rm proj}$=213.8 s, GO (10:10:29Z); ladders 6.4 / 24.5 / 26.0 / 27.0 / 24.8 / 5.2 / 12.4 / 10.4 s; 53 cap-5000 rows vs B6c raw, 0 mismatches; compute 161.3 s. `verdict.csv`, `summary.txt`, `horder.csv` byte-identical to committed; `ladder.csv` (120 rows) and `diagnostics.csv` identical except wall-time fields; `gate.csv` identical except the added `attempt` column |
| U3 | copy of U2 to `rerun3b`; append a 1799 s `ALL(command)` record to its `timing.jsonl`; `gate`, `collect`, `analyze` | gate skipped (budget; attempt status `skipped-budget`); collect exit 9, GATE FAIL, every comparison `missing;attempt:skipped-budget;raw:attempt-mismatch;…`; analyze exit 9, UNCERTIFIED, nothing scored |
| U4 | `rsync -a --exclude data/lab/scratch --exclude .lab ./ $LAB_SCRATCH/mk3/repo/`, then `make verify` and `make replay-check` inside that copy | see §14 |
| U5 | `shasum -a 256 -c` over the updated `SHA256SUMS.txt`; PREREG and solver re-hash | PREREG unchanged (`99aaeb27…e066`); solver source unchanged (`2f876b86…b4a4`) |
| U6 | `cut` of `horder.csv` columns `quantity,R0,capped_p,converged_p` | $E^Q_{\rm int}$ and $D_1$: capped NA at all $R_0$ (0/6), converged defined at all $R_0$ (6/6) (§8) |

Total compute (sum of command wall times that ran the solver binary): r0 **152.4 s** (L2, L4–L8), r1 **156.5 s** (R2–R3), r2 **158.2 s** (T2) and r3 **161.3 s** (U2), together **628.4 s** ≤ 1800 s. U3 ran no solver: the gate was skipped. The longest single solver command took 27.0 s, and the longest tool call was U2 at 164 s, both ≤ 540 s. No background jobs were run. Control L2 ran a 30 s `sleep` stand-in that was killed at 3 s; it does not run the solver and is not counted.

## 14. Repository checks

**r0.** These checks were run in the working tree after all stage-2 artifacts were written (toolchain: Apple clang 21.0.0, Python 3.14.8). They were not run on a clean commit. They most probably built two executables outside `scope_paths` (§9 item 9).

- `make verify`: `SUMMARY: 30 passed, 0 failed` (exit 0)
- `make replay-check`: `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`; `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`; the negative control fails 1/82 as required (exit 0)

**r1 (R5 in §13).** Both checks were run in a scratch copy of the revised workspace, `$LAB_SCRATCH/mk/repo`. Every build happened inside that copy. Afterwards `ls sim/verify_regressions sim/replay_f1_h1_i1_fixed_tqli` in the working tree reported "No such file or directory" for both.

- `make verify`: `SUMMARY: 30 passed, 0 failed` (exit 0)
- `make replay-check`: `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`; `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`; `--self-test-fail` gives 81 passed, 1 failed, and exits with status 1 as required (target exit 0)

**r2 (T4 in §13).** Both checks were again run in a fresh scratch copy, `$LAB_SCRATCH/mk2/repo` (Apple clang 21.0.0, Python 3.14.8). Afterwards `ls` in the working tree again reported both executables absent.

- `make verify`: `SUMMARY: 30 passed, 0 failed` (exit 0)
- `make replay-check`: target exit 0; `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`; the `--self-test-fail` step reports `81 passed, 1 failed` as required. The output was filtered to its last five summary lines, so the `--check` line (82 passed, 0 failed in r1 and in the reviewer's run) was **not captured** in r2. The target's exit 0 means the `--check` step did not fail, because the target is fail-closed.
- Operational note: an attempt to print that line by running the scratch-copy replay binary directly, without arguments, started a long run. That run was moved to the background by the tool runner and killed after about 2 min without output. It wrote nothing outside the scratch copy and is not counted as a check.

**r3 (U4 in §13).** Both checks were run in a fresh scratch copy, `$LAB_SCRATCH/mk3/repo` (same toolchain). Afterwards `ls` in the working tree reported both executables absent.

- `make verify`: `SUMMARY: 30 passed, 0 failed` (exit 0)
- `make replay-check`: target exit 0; `--check`: `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`; `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`; `--self-test-fail`: `81 passed, 1 failed`, status 1 as required

The runner re-runs all three mandatory checks at integration on the exact head. `make stage0-verify` was not run, because this change touches no benchmark file.

## 15. References

Administrative note (not a claim): no external literature is used. All definitions are internal to the repository:
  - `research/track-b/B6c-two-body-force-convergence/PLAN.md` §2, §5;
  - `sim/lab/b6c/analyze.py` (`order_p`, `richardson`, test code);
  - `publication/2026-12/CLAIMS_REGISTER.md`: B6C-02, B6C-05, B6C-06, B6C-07, B6C-12; review map lines 498–500;
  - `docs/research/review-records/t1130-15b529/r0-claude-inv48.json`: finding F1.
