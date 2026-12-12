# B6d stage 2c: pre-registration (size-bounded)

**Status:** frozen when its SHA-256 is written to [`PREREG_STAGE2C.sha256.txt`](PREREG_STAGE2C.sha256.txt). That happens before any new solve and before the solver copy is built in this invocation. The file is not edited after freezing. Where the driver `sim/lab/b6d/stage2c/run_stage2c.py` differs from this file, this file governs and `REPORT_STAGE2C.md` lists the difference as a deviation.
**Author:** claude (research-author role). **Task:** `.lab/TASK.json` (track B, B6d stage 2c).
**Solver:** `sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp`, unmodified (SHA-256 `6e55f910…72f5`, as in `data/lab/b6d/stage2b/SHA256SUMS.txt`). It is built with `g++ -O3 -std=c++17 -Wall` into `$LAB_SCRATCH`. The 11th argument `bc=origin` or `bc=two` selects the exterior condition. Stage-2b gate GA showed that the option-off path reproduces stage 2a as strings. `sim/lab/b6d/e7_two_body_b6d.cpp` is re-hashed and is not run.

## 1. Questions

- **Q-L (limit).** At $R_0=24$, does $X_3=D_1/F_{\rm corr}$ have a joint $(L,h)$ limit under each exterior condition $c\in\{\mathrm{or},\mathrm{tc}\}$, and does that limit satisfy the B6C-12 bound $|X_3-1|\le1.9\%$?
- **Q-BC.** Are the two limits consistent within the pre-registered uncertainty?
- **Q-T (tolerance proxy).** By how much do $X_1,X_2,X_3$ change when the tolerance goes from $10^{-11}$ to $10^{-13}$, at the $R_0=24$ cells of G_ref and G_h16 under both conditions?
- **Q-R (re-scoring).** Under the two-centre condition, on the six-grid retest set (G_ref, G_h32, G_h16, G_r80, G_r52, G_z60) at $R_0\in\{24,30,36\}$, what are the verdicts of B6c tests (a1), (a2), (a3), (b), (c) and of the F1 cell?

**Scope (N3).** Every answer concerns only the in-phase S1+S1 constrained adiabatic superposition of M-FLS with only σ relaxed, on the axisymmetric finite-difference grids listed here, with this red-black SOR solver, the analytic two-monopole exterior tail in $F_{\rm corr}$, and the two **computational** exterior conditions (origin-centred and two-centre Robin, B6D-19). Neither condition is the correct one. Agreement of the limits is evidence about the infinite-domain value only within the tested ladder. Nothing here concerns gravity, a continuum force law, other configurations, other model classes or the foundational Dynamic-Space Hypothesis.

## 2. Estimators (unchanged)

$F_N$, $F_{\rm corr}$, $F_{\rm raw}$, $F_{\rm mono,trunc}$, $E^Q_{\rm int}$, $D_1$ and $X_1=F_{\rm corr}/F_N$, $X_2=F_{\rm raw}/F_{\rm mono,trunc}$, $X_3=D_1/F_{\rm corr}$ are defined exactly as in `PREREG_STAGE2.md` §6. The code is copied verbatim from `run_stage2b.py` `X()`. A cell (grid, $R_0$, condition) uses `single0` and `two` at $R_0-1,R_0,R_0+1$, and is **converged** if all four solves have `converged=1` at the final checkpoint. Otherwise it is NOT-DETERMINED.

## 3. Run matrix

**Box family.** $(L_\rho,L_z)=s\,(64,80)$ with $s\in\{1,1.25,1.5\}$. **Spacings.** $h\in\{0.25,0.20,0.16\}$. All $L/h$ and $2L_z/h$ are integers, so the midplane row lies at $z=0$ and $N_r=L_\rho/h$, $N_z=2L_z/h+1$ exactly. Grid id: `S<s*100>_H<h*100>`, e.g. `S100_H25` = G_ref and `S100_H16` = G_h16.

| s | $L_\rho$ | $L_z$ | h=0.25 ($N_r\times N_z$) | h=0.20 | h=0.16 |
|---|---|---|---|---|---|
| 1 | 64 | 80 | 256×641 | 320×801 | 400×1001 |
| 1.25 | 80 | 100 | 320×801 | 400×1001 | 500×1251 |
| 1.5 | 96 | 120 | 384×961 | 480×1201 | 600×1501 |

Per grid and condition: `single0`, `two` $R\in\{23,24,25\}$, `max_iter` $=10^6$, tol $=10^{-11}$, checkpoints `5000,1000000`. That makes 9 grids × 2 conditions × 4 solves = 72 solves. The s=1, h∈{0.25,0.16} cells are taken from the reproduction runs (§5).

**Tolerance control (§6):** S100_H25 and S100_H16, $R_0=24$, both conditions, tol $=10^{-13}$, `max_iter` $=400000$, checkpoints `5000,400000`. That is 16 solves.

## 4. Pilot, sizing rule and time rules

- **Pilot (first new solve, after the freeze and after the reproduction command):** S150_H16 `two` $R=25$ `bc=two`, timed alone as $t_p$. Its output is that ladder cell's solve.
- **Cost model:** solve cost $\propto(N_rN_z)^{3/2}$, i.e. points × SOR iterations ∝ linear size. A command runs one grid under both conditions (8 solves, at most 4 concurrent). Its projected wall time is $\tau_g=\kappa\,t_p\,\lceil 8/4\rceil\,(N_g/N_p)^{3/2}$, with $\kappa=1.5$ for contention. The pilot grid's own command needs 7 solves.
- **GO rule:** $T_{\rm proj}=\sum_g\tau_g+\tau_{\rm tol}$, with $\tau_{\rm tol}=4\kappa t_p (N_{16}/N_p)^{3/2}$, must satisfy $T_{\rm proj}+t_{\rm used}\le1500$ s. Otherwise PARTIAL-GO: run commands in the order below while $t_{\rm used}+\tau_{\rm next}\le1500$ s. Cells not run are **NOT-RUN (operational)**.
- **Command order:** tolerance control, then S100_H20, S125_H25, S125_H20, S150_H25, S125_H16, S150_H20, S150_H16.
- **Hard limits:** each foreground command is killed at 540 s, and its unfinished solves are NOT-DETERMINED (operational: timed out). At most 4 concurrent solves. No background job batches. **Total solve wall-time budget:** 1500 s (25 min), summed over the wall times of the solver commands (reproduction + pilot + tolerance + ladder). A command is skipped if fewer than 12 minutes of the 60-minute invocation remain (operator input `B6D2C_LEFT_MIN`).

## 5. Reproduction check (before the pilot)

- **R-tc:** re-run the full four-solve cells (G_ref, 24), (G_h16, 24), (G_r80, 24) and (G_r52, 36), all with `bc=two`. Every CK field except `wall_s`, at both checkpoints, is compared as a string with the row of the same (id, kind, R, cap) in `data/lab/b6d/stage2b/ladder.csv`. **R-or:** re-run (G_ref, 24) and (G_h16, 24) with `bc=origin` and compare in the same way with `data/lab/b6d/stage2/ladder.csv`.
- **Reuse rule:** if every R-tc comparison is IDENTICAL, the committed stage-2b solves are reused for Q-R. If not, Q-R is scored only on the cells that were re-run, and the rest is NOT-RUN (operational). The s=1 ladder points at h∈{0.25,0.16} are taken from these re-runs.
- **Manifest comparison (read-only):** for each of the 9 data files listed in the first 9 lines of `data/lab/b6d/stage2b/SHA256SUMS.txt`, compute SHA-256 of the raw bytes and of the bytes with CRLF→LF, and compare with the manifest. The manifest is not edited.

## 6. Tolerance control (algebraic-error proxy)

$\Delta X_k=100\,(X_k^{10^{-13}}-X_k^{10^{-11}})$ pp, at the $R_0=24$ cells of G_ref and G_h16 under both conditions. If a $10^{-13}$ solve does not reach its tolerance by 400000 iterations, the value at the last checkpoint is reported as **not converged** and labelled so. This is a **proxy**, not a rigorous bound on the algebraic error. Reported: whether $|\Delta X_3|$ is below the 0.0015 pp G_ref excess of stage 2b. $u_{\rm alg}=\max|\Delta X_3|$ over the four cells (fraction units) enters the uncertainty rule in §7.

## 7. Extrapolation model, admissibility and uncertainty

For each condition $c$ separately, with $x=X_3$ at $R_0=24$:

1. **h-step (each s).** Model $x(h)=x_h^\infty(s)+A\,h^p$. $p$ is the observed three-point order on $h=(0.25,0.20,0.16)$, solved by bisection on $p\in(10^{-6},8)$ as in `order_p` (B6c). **Admissible** if the two differences $d_1=x_{0.25}-x_{0.20}$ and $d_2=x_{0.20}-x_{0.16}$ have the same sign and $p\in[0.5,4]$. **Flat exception:** if $|d_1|,|d_2|<10^{-5}$, the step is admissible with $x^\infty=x_{0.16}$. Then $x_h^\infty=x_{0.16}+(x_{0.16}-x_{0.20})/((0.20/0.16)^p-1)$, and $u_h(s)=|x_h^\infty-x_{0.16}|$, or $\max(|d_1|,|d_2|)$ in the flat case.
2. **L-step.** Model $x_h^\infty(s)=x^\infty+B\,s^{-q}$, the same three-point rule in the variable $1/s=(1,0.8,\bar 6)$, with $q\in(10^{-6},8)$. **Admissible** if the differences have the same sign and $q\in[0.5,6]$, with the same flat exception ($<10^{-5}$). Then $x^\infty$ is the Richardson value from $s=1.25,1.5$, and $u_L=|x^\infty-x_h^\infty(1.5)|$.
3. **Uncertainty:** $U_c=\max_s u_h(s)+u_L+u_{\rm alg}$, a linear sum (conservative, not statistical).
4. **Not extrapolable:** if any step for condition $c$ is inadmissible, or any of its 9 cells is not converged or not run, $c$ is NOT-EXTRAPOLABLE. A fallback value (the S150_H16 value, with the full span of all 9 values as its half-width) is then reported descriptively only.

**X3 limit verdict.** With $v_c=100|x_c^\infty-1|$ and $U_c$ in pp:
- **BOUND-HOLDS-IN-LIMIT** if both conditions are extrapolable and $v_c+U_c\le1.9$ for both;
- **BOUND-FAILS-IN-LIMIT** if both are extrapolable and $v_c-U_c>1.9$ for both;
- **NOT-EXTRAPOLABLE** if either condition is NOT-EXTRAPOLABLE;
- **UNDECIDED** otherwise, which covers intervals straddling 1.9 and conditions that disagree.

Per-condition sub-verdicts use the same rule with one condition.

**BC comparison.** If both are extrapolable: **BC-CONSISTENT-LIMIT** if $|x_{\rm tc}^\infty-x_{\rm or}^\infty|\le U_{\rm tc}+U_{\rm or}$, else **BC-INCONSISTENT-LIMIT**. If either is not extrapolable: **BC-NOT-DETERMINED**. The ratio $|\Delta|/(U_{\rm tc}+U_{\rm or})$ is also reported, so that a consistency that rests only on a large $U$ is visible. Descriptive, no verdict: the per-grid difference $100(X_3^{\rm tc}-X_3^{\rm or})$ against $s$ at each $h$.

$X_1$ and $X_2$ get the same extrapolation, reported descriptively with no verdict. $X_1$ at the F1 cell (G_r52, $R_0=36$) is scored in §8 only. Its $(L,h)$ limit is not part of this ladder, which is at $R_0=24$ only.

## 8. Re-scoring of B6c tests under the two-centre condition

The B6c definitions (`research/track-b/B6c-two-body-force-convergence/PLAN.md` §5 with amendment A1) are applied through the code of `sim/lab/b6d/stage2/run_stage2.py` `tests()` (the R2-03 magnitude form of (a2)), copied verbatim. The data are the converged final-checkpoint rows of `data/lab/b6d/stage2b/ladder.csv` (reuse rule §5), on the six-grid set at $R_0\in\{24,30,36\}$:
- (a1) $F_{\rm corr}<0$ and $D_1<0$ on every cell; (a2) $\max|F_{\rm corr}|/\min|F_{\rm corr}|-1\le2\%$ across the six grids at each $R_0$; (a3) $|X_1-1|\le2\%$ on every cell and for the h-Richardson ratio (observed $p$ if in $(0,8)$, else 2); test (a) = (a1)∧(a2)∧(a3);
- (b) $|X_2-1|\le2\%$ on every cell;
- (c) $|X_3-1|\le T(R_0)=\max(2\%,2s(R_0))$ on every cell, with $s(R_0)$ from G_h32, G_ref, G_h16 (strict-2% outcome also reported);
- **F1 cell:** (a3) at G_r52, $R_0=36$: PASS if $|X_1-1|\le2\%$.

Each is PASS, FAIL or NOT-DETERMINED (any input cell unconverged or missing). The same code is run on the origin-centred stage-2a data (`data/lab/b6d/stage2/ladder.csv`, cap $10^6$), and a test **changes verdict** if the two outcomes differ. The origin run is also a control: it must reproduce the registered F1 value 2.0065%. If it does not, the re-scoring is reported as UNCERTIFIED.

## 9. Discriminating control (no solver)

The §7 machinery is applied to synthetic 3×3 ladders with known answers, $x(h,s)=x^\infty+a h^2+b s^{-2}$:
- **C1:** tc $x^\infty=1.0200$, or $x^\infty=1.0170$, $a=0.005$, $b=0.001$, $u_{\rm alg}=0$ (also in C2–C4). Expected: BC-INCONSISTENT-LIMIT and UNDECIDED (one condition holds, one fails).
- **C2:** both $x^\infty=1.0230$. Expected: BC-CONSISTENT-LIMIT and BOUND-FAILS-IN-LIMIT.
- **C3:** both $x^\infty=1.0150$. Expected: BC-CONSISTENT-LIMIT and BOUND-HOLDS-IN-LIMIT.
- **C4:** C3 with the S125 row perturbed by $+5\times10^{-4}$ (non-monotone in $s$). Expected: NOT-EXTRAPOLABLE.

The control PASSES if all four return the expected categories. If it fails, every §7 verdict is reported as UNCERTIFIED.

## 10. Outputs

`data/lab/b6d/stage2c/`: `repro.csv`, `manifest_check.csv`, `pilot.csv`, `tolerance.csv`, `ladder.csv` (final-checkpoint rows of all new solves), `extrapolation.csv`, `rescore.csv`, `control.csv`, `timing.csv`, `summary.txt`, `SHA256SUMS.txt` (LF). Raw logs stay in `$LAB_SCRATCH/b6d2c/raw`.

## 11. Failure of this stage

A new solve runs before the hash is written. This file changes after freezing. A threshold or rule here changes after data are seen without being listed as a deviation. A solver source is modified. Total solve wall time exceeds 1500 s, or a command exceeds 540 s.
