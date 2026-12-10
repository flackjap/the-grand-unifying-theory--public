# B6d stage 2b — Pre-registration: two-centre exterior boundary condition for σ

**Status:** frozen when its SHA-256 is written to [`PREREG_STAGE2B.sha256.txt`](PREREG_STAGE2B.sha256.txt). That happens before any two-centre solve. No solver binary of any kind has been built or run in this invocation when this file is written. If a fact differs from what is assumed here, `REPORT_STAGE2B.md` reports it as a deviation. This file is not edited after freezing.
**Author:** claude (research-author role). **Task:** `.lab/TASK.json` (track B, B6d stage 2b).
**Reference (origin-centred) data, unchanged and not re-run:** `data/lab/b6d/stage2/ladder.csv` (final checkpoint rows, `cap=1000000`).
**Unchanged source:** `sim/lab/b6d/e7_two_body_b6d.cpp` (its SHA-256 is recorded at the start and re-checked at the end).
**New source copy:** `sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp`. **Driver:** `sim/lab/b6d/stage2b/run_stage2b.py` (standard library only, run as `python3 -I` from the repository root). Where the driver differs from this file, this file governs and the difference is a reported deviation.

## 1. Questions

- **Q1.** With the two-centre exterior condition (§2), do the three B6C-12 bounds hold on G_ref, G_h32, G_h16 and G_r80 at $R_0\in\{24,30,36\}$? The bounds are $B_1$: $\lvert X_1-1\rvert\le1\%$, $B_2$: $\lvert X_2-1\rvert\le1.1\%$, $B_3$: $\lvert X_3-1\rvert\le1.9\%$.
- **Q2.** Does the box drift of $X_2=F_{\rm raw}/F_{\rm mono,trunc}$ and $X_3=D_1/F_{\rm corr}$ across $L_\rho\in\{52,64,80\}$ and $L_z\in\{60,80\}$ shrink relative to stage 2a (B6c hypothesis B3, OQ2)?
- **Q3.** Per binding cell, does any of $X_1,X_2,X_3$ change between the two boundary conditions by more than its stage-2a margin?

**Scope (N3).** All answers concern only the in-phase S1+S1 constrained adiabatic superposition of M-FLS with only σ relaxed, on these six axisymmetric finite-difference grids, with this SOR solver, the analytic two-monopole exterior tail and the max-update $<10^{-11}$ stopping rule. The exterior condition is a COMPUTATIONAL choice. Neither condition is "the true one". No condition is selected by agreement with $F_N$. Nothing here concerns gravity, a continuum force law, other configurations or model classes, or the foundational Dynamic-Space Hypothesis.

## 2. The boundary condition under test

The existing code imposes, on each exterior face node $b$ with interior neighbour $b-1$ along the outward normal $n$,
$$\sigma_b-\sigma_{b-1}=\alpha_b\,(1-\sigma_b),\qquad \alpha_b=h\,\kappa(x_b),$$
with the origin-centred $\kappa_{\rm or}=-\partial_n\Phi_0/\Phi_0$, $\Phi_0=1/r$ ($m_\sigma=0$). The two-centre option replaces $\kappa$ by $\kappa_{\rm tc}=-\partial_n\Phi/\Phi$, $\Phi=1/r_A+1/r_B$, where $r_{A,B}$ are distances to the soliton centres $z_A,z_B$ on the axis. In code: $\alpha=w_A\alpha_A+w_B\alpha_B$, $w_X=(1/r_X)/\Phi$, with $\alpha_X$ the existing single-centre coefficient evaluated about centre $X$. For `single0` both centres are $z=0$. The derivation is in the report. Discretization, faces, sweep order and corner handling are unchanged.

## 3. Grids and solve set

| Grid | $L_\rho$ | $L_z$ | $h$ | role |
|---|---|---|---|---|
| G_ref | 64 | 80 | 0.25 | binding, box ladder |
| G_h32 | 64 | 80 | 0.32 | binding |
| G_h16 | 64 | 80 | 0.16 | binding |
| G_r80 | 80 | 80 | 0.25 | binding, box ladder |
| G_r52 | 52 | 80 | 0.25 | box ladder |
| G_z60 | 64 | 60 | 0.25 | box ladder |

Per grid: `single0` plus `two` at $R\in\{R_0-1,R_0,R_0+1\}$, $R_0\in\{24,30,36\}$ (10 solves), all with option `bc=two`, `max_iter` $=10^6$, tol $=10^{-11}$, checkpoints `5000,1000000`. The final checkpoint is the "converged" value; `converged=1` means max-update $<10^{-11}$. Estimators $F_N,F_{\rm corr},F_{\rm raw},F_{\rm mono,trunc},E^Q_{\rm int},D_1,X_1,X_2,X_3$ are exactly those of `PREREG_STAGE2.md` §6 and `run_stage2.py` `Q()`. They are computed identically for both boundary conditions. The origin values come from `data/lab/b6d/stage2/ladder.csv`.

## 4. Regression gate (before any two-centre solve)

The copy is built with `g++ -O3 -std=c++17 -Wall` into `$LAB_SCRATCH`.
- **GA (option off):** `one G_ref 64 80 0.25 {single0 0 | two 29 | two 30 | two 31} 1000000 1e-11 5000,1000000` (no 11th argument). Every CK field except `wall_s`, at both checkpoints, must equal as strings the rows with the same (kind, R, cap) for `id=G_ref` in `data/lab/b6d/stage2/ladder.csv`.
- **GB (option on, reduction):** the same `single0` command with 11th argument `bc=two`. Every CK field except `wall_s` must equal the GA single0 output, at both checkpoints. (This is a single-centre solve and runs after the freeze.)
- **GC (non-gating sanity):** the original stage-1/2a source is re-hashed and must equal the hash recorded before the copy was made.
- If GA or GB fails, the outcome is **UNCERTIFIED**: the analysis prints UNCERTIFIED in place of every verdict.

## 5. Discriminating control (before the pilot)

A `bccheck` mode of the copy (no solve) evaluates, on every exterior face node (lateral face $i=N_r-1$ for all $j$; axial faces $j=0$ and $j=N_z-1$ for all $i$), the residual
$$\rho_X(b)=(\sigma_b-\sigma_{b-1})-\alpha^X_b\,(1-\sigma_b),\qquad X\in\{\rm or,tc\},$$
for the analytic field $\sigma=1-C/r_A-C/r_B$, $C$ = S1 `C_1d`, using exactly the solver's $\alpha$ code. It is run at $R=36$ on G_ref ($h=0.25$) and on a control grid G_c125 ($L_\rho=64$, $L_z=80$, $h=0.125$).
- **K1 (truncation order):** with $M_X(h)=\max_b\lvert\rho_X(b)\rvert$, the observed order $p_{\rm tc}=\log_2[M_{\rm tc}(0.25)/M_{\rm tc}(0.125)]$ must lie in $[1.6,2.4]$, i.e. $\rho_{\rm tc}=O(h^2)$ (a first-order one-sided normal derivative times $h$).
- **K2 (discrimination):** $M_{\rm or}(0.25)\ge10\,M_{\rm tc}(0.25)$ on G_ref at $R=36$.
- If K1 or K2 fails, the outcome is **UNCERTIFIED** (same handling as §4).

## 6. Pilot, GO rule and time rules

- **Pilot:** G_h16 `two` $R=37$, `bc=two`, timed as $t_p$. Its output is the G_h16 $R=37$ ladder cell.
- **Projection:** $T_{\rm proj}=S\,\kappa\,t_p\sum_c\lceil n_c/4\rceil N_c/N_{h16}$, $S=1.5$, $\kappa=1.5$, over the remaining grid commands. **GO** if $T_{\rm proj}\le1500$ s. Otherwise PARTIAL-GO: run in the order below while compute used + projection of the next command $\le1800$ s.
- **Command order (one foreground command per grid, ≤ 4 concurrent solves):** G_ref, G_h32, G_r80, G_r52, G_z60, G_h16 (remaining 9 solves).
- **Per command:** hard wall cap 520 s. Solves still running at the cap are killed. Their cells are NOT-DETERMINED (operational: timed out) unless the final checkpoint was printed.
- **Compute total** (gate + pilot + ladder, wall time of solver commands) $\le1800$ s.
- A command is skipped if fewer than 10 min of the 60-min invocation remain (operator input). Skipped cells are NOT-RUN (operational).

## 7. Verdicts

**Cell status.** A grid × $R_0$ cell is converged if all four solves entering it (single0, $R_0-1,R_0,R_0+1$) have `converged=1` at the final checkpoint. Unconverged, timed-out or missing solves make the cell NOT-DETERMINED. (No geometric-tail extrapolation is used here.)

**Q1.** $v_k=100\lvert X_k-1\rvert$. Cell: HOLDS if converged and $v_k\le B_k$; EXCEEDED if converged and $v_k>B_k$; else NOT-DETERMINED. Per bound: **BOUND-HOLDS** if all 12 binding cells HOLD; **BOUND-FAILS** if any cell is EXCEEDED; else **NOT-DETERMINED**. The maximum $v_k$, its location and the margin $B_k-v_k$ are reported.

**Q3 (boundary sensitivity).** $\Delta_k=100\lvert X_k^{\rm tc}-X_k^{\rm or}\rvert$ pp per binding cell, both converged. Stage-2a margins: $m_1=0.0654$, $m_2=0.0108$, $m_3=0.0082$ pp. Cell × $k$ is **SENSITIVE** if $\Delta_k>m_k$, else **INSENSITIVE**; NOT-DETERMINED if either cell is not converged. Per $k$: **B6C-12 BOUNDARY-SENSITIVE ($X_k$)** if any binding cell is SENSITIVE; **BOUNDARY-ROBUST ($X_k$)** if all 12 are INSENSITIVE; else NOT-DETERMINED. Also reported, not used for the verdict: the per-cell margin $B_k-v_k^{\rm or}$ and $\Delta_k$ divided by it.

**Q2 (box drift).** For each $X\in\{X_2,X_3\}$ (also $X_1$, reported but not in the verdict), each $R_0$ and each boundary condition $c$:
- $S^c_\rho=\max_g 100X_g-\min_g 100X_g$ over $g\in\{$G_r52, G_ref, G_r80$\}$ (pp);
- $S^c_z=100\lvert X_{\rm G\_ref}-X_{\rm G\_z60}\rvert$ (pp).

With $S^{\rm or}$, $S^{\rm tc}$ and $r=S^{\rm tc}/S^{\rm or}$, the classification is:
- **REDUCED** if $r\le0.5$ and $S^{\rm or}-S^{\rm tc}\ge0.02$ pp;
- **INCREASED** if $r\ge1.5$ and $S^{\rm tc}-S^{\rm or}\ge0.02$ pp;
- **UNCHANGED** otherwise;
- **NOT-DETERMINED** if any cell entering $S^{\rm tc}$ or $S^{\rm or}$ is not converged.

That gives 12 classifications (2 quantities × 2 directions × 3 $R_0$). B3/OQ2 verdict over the determined ones:
- **B3 SUPPORTED** if at least 75 % are REDUCED and none is INCREASED;
- **B3 NOT-SUPPORTED** if at most 25 % are REDUCED, or at least 25 % are INCREASED;
- **B3 PARTIAL** otherwise;
- **NOT-DETERMINED** if fewer than 6 are determined.

Also reported, descriptively and without a verdict: the per-grid shift $X^{\rm tc}-X^{\rm or}$ on the box-ladder grids.

## 8. Outputs

`data/lab/b6d/stage2b/`: `gate.csv`, `control.csv`, `pilot.csv`, `ladder.csv` (cap-5000 and final rows), `verdict.csv`, `drift.csv`, `timing.csv`, `summary.txt`, `SHA256SUMS.txt`. Raw logs stay in `$LAB_SCRATCH/b6d2b/raw`. The verdicts are recomputable with `python3 -I sim/lab/b6d/stage2b/run_stage2b.py analyze` from the committed CSVs plus `data/lab/b6d/stage2/ladder.csv`.

## 9. Failure of this stage

The gate or control fails (UNCERTIFIED); a two-centre solve precedes the hash; a command exceeds 520 s; compute total exceeds 1800 s; this file changes after freezing; any threshold here is altered after a stage-2b number is seen.
