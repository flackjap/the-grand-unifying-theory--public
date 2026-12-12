# B6d stage 2d: pre-registration (size-bounded)

**Status:** frozen when its SHA-256 is written to [`PREREG_STAGE2D.sha256.txt`](PREREG_STAGE2D.sha256.txt). That happens before the solver is built and before any solve in this invocation. The driver `build` phase asserts the hash and writes it into the first row of `data/lab/b6d/stage2d/timing.csv`, next to the build timestamp. This file is not edited after freezing. Where `sim/lab/b6d/stage2d/run_stage2d.py` differs from this file, this file governs and `REPORT_STAGE2D.md` lists the difference as a dated deviation with its effect.
**Author:** claude (research-author role). **Task:** `.lab/TASK.json` (track B, B6d stage 2d). **Date:** 2026-12-12.

## 0. Disclosure of prior knowledge

Before writing this file the author read the committed stage-2c outputs, including the six converged ladder grids in `data/lab/b6d/stage2c/ladder.csv`. From the $h=0.25$ row the author noted by hand that the three-point box order is roughly 2 for the two-centre condition and roughly 4 for the origin-centred condition. The derivation in §8 was written after this was seen. It is therefore **not blind** to those six grids. Its numbers are computed from the inputs listed in §8 (the S1 charge, one committed $C_{\rm tot}$ and one committed $F_{\rm corr}$ value, and the box geometry), not fitted to the ladder. No new grid (S125_H16, S150_H20, S150_H16) has been seen by anyone.

## 1. Questions

- **Q-L.** With the three missing grids added, does $X_3=D_1/F_{\rm corr}$ at $R_0=24$ have an admissible joint $(L,h)$ limit under each computational exterior condition (origin-centred `or`, two-centre `tc`)? Does it satisfy the B6C-12 bound $|X_3-1|\le1.9\%$?
- **Q-BC.** Are the two limits consistent under the frozen rule?
- **Q-D (derivation, descriptive).** Is the fitted box exponent $q$ of each condition close to the leading finite-box error order derived in §8 before any new solve?

**Scope (N3).** Every answer concerns only the in-phase S1+S1 constrained adiabatic superposition of M-FLS with only σ relaxed (not a stationary two-body solution, not gravitational dynamics), on the nine axisymmetric finite-difference grids of the stage-2c ladder, with the unmodified red-black SOR solver, the analytic two-monopole tail in $F_{\rm corr}$, and the two **computational** exterior conditions (B6D-19). Neither condition is the correct one. A consistent limit is evidence about the infinite-domain value only within the tested ladder. Nothing here concerns gravity, a continuum force law, other configurations, other model classes or the foundational Dynamic-Space Hypothesis.

## 2. Frozen rule (unchanged, imported)

The estimators (`Xcell`), the §7 extrapolation, admissibility and uncertainty rule (`step`, `order_p`, `extrapolate`), the verdict rules (`verdict_one`, `verdicts`) and the synthetic control (`control`) are **imported** at run time from `sim/lab/b6d/stage2c/run_stage2c.py`. That file is not edited or copied. Its SHA-256 is recorded in `timing.csv` at build time. The verdict categories, thresholds (1.9 pp; $p\in[0.5,4]$; $q\in[0.5,6]$; flat $<10^{-5}$), and $U_c=\max_s u_h(s)+u_L+u_{\rm alg}$ are exactly those of `PREREG_STAGE2C.md` §7. $u_{\rm alg}=1.702\times10^{-8}$ is the committed SUMMARY value of `data/lab/b6d/stage2c/tolerance.csv` (reused as committed).

## 3. Run matrix

Solver `sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp`, unmodified (SHA-256 `6e55f910…72f5`, checked by the driver), built with `g++ -O3 -std=c++17 -Wall` into `$LAB_SCRATCH/b6d2d/bin`.

| grid | $L_\rho$ | $L_z$ | $h$ | $N_r\times N_z$ |
|---|---|---|---|---|
| S125_H16 | 80 | 100 | 0.16 | 500×1251 |
| S150_H20 | 96 | 120 | 0.20 | 480×1201 |
| S150_H16 | 96 | 120 | 0.16 | 600×1501 |

Per grid and per condition (`bc=origin`, `bc=two`): `single0`, and `two` at $R\in\{23,24,25\}$; `max_iter` $=10^6$, tol $=10^{-11}$, checkpoints `5000,1000000`. That is 24 solves. The other six ladder grids are the committed stage-2c rows (`data/lab/b6d/stage2c/ladder.csv`), reused as committed.

## 4. Reproduction gate (before the pilot)

Re-run the committed S125_H25 cell under both conditions (8 solves). For each solve, every CK field except `wall_s` at the final checkpoint, and the two S1 fields, are compared as strings with the row of the same job name in `data/lab/b6d/stage2c/ck_rows.csv`. **PASS** only if all 8 are IDENTICAL. On any mismatch or failed job, no pilot and no ladder solve is run, no new cell is scored, and the stage is reported **UNCERTIFIED**. Output `gate.csv`.

## 5. Pilot, sizing and time rules

- **Pilot:** S150_H16 `two` $R=25$ `bc=two`, run alone and timed as $t_p$. Its output is that ladder cell's solve.
- **Projection:** command for grid $g$ with $n_g$ solves (7 for S150_H16, else 8): $\tau_g=\kappa\,t_p\,\lceil n_g/4\rceil\,(N_g/N_p)^{3/2}$, $\kappa=1.5$.
- **GO rule:** GO if the pilot converged and $\sum_g\tau_g+t_{\rm used}\le1800$ s. Otherwise PARTIAL-GO: run commands in the order S125_H16, S150_H20, S150_H16 while $t_{\rm used}+\tau_{\rm next}\le1800$ s. Cells not run are **NOT-RUN (operational)**. A pilot that does not converge gives NO-GO.
- **Hard limits:** total solve wall time (gate + pilot + ladder commands, summed from `timing.csv`) at most **1800 s**; each command killed at **720 s** (unfinished solves NOT-DETERMINED, operational); at most **4** concurrent solves; no background batches (each command is a foreground call). Any command is skipped once fewer than **15 minutes** of the 60-minute invocation remain (operator input `B6D2D_LEFT_MIN`, computed from the invocation start time).

## 6. Scoring

`analyze` builds the 3×3 table per condition from the six committed stage-2c rows and the three new grids (via the imported `Xcell` on the committed `data/lab/b6d/stage2d/ck_rows.csv`). It applies the imported `extrapolate` and `verdicts` to $X_3$, and to $X_1$, $X_2$ descriptively with $u_{\rm alg}=0$, as in stage 2c. It reports per condition $x_c^\infty$, $U_c$, the three $p$ values, $q$, the sub-verdict, the X3 limit verdict, the BC verdict and $|\Delta|/(U_{\rm tc}+U_{\rm or})$. Verdict categories: BOUND-HOLDS-IN-LIMIT, BOUND-FAILS-IN-LIMIT, UNDECIDED, NOT-EXTRAPOLABLE; BC-CONSISTENT-LIMIT, BC-INCONSISTENT-LIMIT, BC-NOT-DETERMINED. A NOT-EXTRAPOLABLE that comes from a NOT-RUN or unconverged cell is labelled operational and is not evidence about the limit. A NOT-EXTRAPOLABLE from an inadmissible step on a complete ladder is a scientific outcome of the rule and is reported with the failing step.

## 7. Discriminating control

The imported stage-2c `control()` (C1–C4) is run unchanged. Its output must be **byte-identical** to the committed `data/lab/b6d/stage2c/control.csv` and must report PASS. Otherwise every verdict in §6 is reported **UNCERTIFIED**. The gate (§4) failing also makes the verdicts UNCERTIFIED.

## 8. Derivation of the leading finite-box error order (written before any new solve)

**Premises.** (P1) $m_\sigma=0$: σ solves $\nabla^2\sigma=2\psi^2\sigma$ with ψ frozen and exponentially localized around $z=\pm R/2$, so σ is harmonic outside the two solitons. (P2) Symmetry $z\to-z$ of the in-phase configuration. (P3) Each frozen ψ blob is spherical about its centre. (P4) The infinite-domain exterior field is $\varphi_\infty=1-\sigma_\infty=\varphi_{\rm pair}+\varphi_{\rm ind}$, with $\varphi_{\rm pair}=C'/r_A+C'/r_B$ and $\varphi_{\rm ind}$ the moments induced by mutual polarization (even about the origin by P2; its size is **not** derived here, OPEN). (P5) The $h$-step is taken first, so the $L$-order refers to the continuum problem; boundary-discretization terms of mixed type $h^aL^{-b}$ are assumed removed by the $h$-step. (P6) First-order perturbation in the boundary-induced error $e=\sigma_{\rm box}-\sigma_\infty$.

**D1 (energy identity, from the solver source).** `E_int_pot + E_sig_exact` $=\int\sigma^2\psi^2+\int(1-\sigma)\sigma\psi^2=\int\sigma\psi^2$. So with ψ frozen, $\delta E=\int\psi^2 e\,dV$ exactly. $E_{\rm sig\_exact}$ is the all-space σ energy written as a source integral, so the box truncates no field energy directly: $L$ enters $D_1$ only through $e$ at the solitons.

**D2 (uniform response).** By linearity of $\nabla^2\sigma=2\psi^2\sigma$, a uniform background shift $a_0$ gives $e\simeq a_0\sigma_\infty$ near each soliton, so $\delta E=a_0\int\psi^2\sigma=4\pi C'a_0$ (using $4\pi C'=\int2\psi^2\sigma$ per soliton).

**D3 (boundary problem).** The solver imposes $\partial_n\sigma=\kappa_c(1-\sigma)$. Then $\partial_ne+\kappa_ce=G_c:=(\partial_n+\kappa_c)\varphi_\infty$ on $\partial\Omega$. For the origin-centred condition $\kappa_{\rm or}=\hat n\cdot\hat r/r$, so $\kappa_{\rm or}dS=r_b\,d\Omega$. Integrating over $\partial\Omega$, with $\oint\partial_n\varphi_\infty=-8\pi C'$ and $\oint\partial_n e=a_0\,8\pi C'$, gives the uniform-mode estimate
$$a_0^{\rm or}\simeq\frac{I}{K},\qquad I=\int r_b\,\varphi_{\rm pair}(r_b\hat\Omega)\,d\Omega-8\pi C',\qquad K=\int r_b\,d\Omega .$$
Expanding $\varphi_{\rm pair}=2C'/r+\tfrac12C'R^2P_2(\cos\theta)/r^3+O(R^4/r^5)$ gives $I\simeq\tfrac12C'R^2\int P_2\,r_b^{-2}d\Omega\propto R^2L^{-2}$ and $K\propto L$. This is nonzero for the cylinder ($\int P_2r_b^{-2}d\Omega=0$ only for special shapes such as a sphere). **Order (exact scaling, shape fixed):** $G_{\rm or}=C'R^2L^{-4}\hat g(x/L)+O(R^4L^{-6})$ and the Robin operator scales as $L^{-1}$, so $e=C'R^2L^{-3}\hat e(x/L)+O(R^4L^{-5})$. Hence $\delta D_1=-4\pi C'\,\partial_Ra_0\propto R\,L^{-3}$ and $\delta X_3^{\rm or}\simeq\delta D_1/F_{\rm corr}=O(L^{-3})$, unless $\hat e(0)=0$ (non-degeneracy premise). The uniform-mode coefficient neglects the coupling of the interior $l\ge2$ modes into $\oint\kappa e$. It is an $O(1)$-accurate estimate of the coefficient, not of the order. The $F$ side gets $\delta F=-\int\partial_\rho\sigma\,\partial_\rho e\,dS=O(L^{-4})$ (sub-leading).

**D4 (two-centre).** $\kappa_{\rm tc}=-\partial_n\Phi/\Phi$ with $\Phi=1/r_A+1/r_B$ is exact for $\varphi_{\rm pair}$ for any common $C'$. So $G_{\rm tc}=(\partial_n+\kappa_{\rm tc})\varphi_{\rm ind}$ only. The leading even piece of $\varphi_{\rm ind}$ about the origin is the $l=2$ moment of the two opposite induced dipoles, $Q_{\rm ind}\sim pR$. By the same scaling this gives $O(L^{-3})$ with amplitude ratio $Q_{\rm ind}/(\tfrac12C'R^2)$ relative to D3. This ratio is **not derived** (OPEN). The prediction below sets it to zero.

**D5 (tail-charge term, both conditions).** $F_{\rm corr}$ adds the analytic tail with $C_{\rm 1d}$, while the far-field charge per soliton is $C'=C_{\rm tot}/2$. With $\delta C=C'-C_{\rm 1d}$, the tail misses $-4\pi C\,\delta C/L_r^2$, so $\delta X_3=+4\pi C\,\delta C/(L_r^2|F_{\rm corr}|)=O(L^{-2})$. This is an estimator term, the same for both conditions.

**Claimed orders (pre-registered).**
- **tc:** leading order $q=2$ (D5), both asymptotically and in the tested range. The BC-specific term is $O(L^{-3})$ with an amplitude not fixed here.
- **or:** asymptotic leading order $q=2$ (D5). BC-specific order $q=3$ (D3) with a much larger coefficient, so the tested range is pre-asymptotic.

**Numbers** (`python3 -I sim/lab/b6d/stage2d/run_stage2d.py derive` → `derivation.csv`; inputs $C=C_{\rm 1d}=2.018029229$, and $\delta C$, $|F_{\rm corr}|$ from the committed stage-2c S125_H25 $R=24$ rows; $L_r=64s$):

| s | D5 tail term, tc (pp) | D5 tail term, or (pp) | D3 origin-BC term $B_{\rm or}$ (pp) | total or (pp) |
|---|---|---|---|---|
| 1 | +0.0113 | +0.0112 | −0.3331 | −0.3219 |
| 1.25 | +0.0072 | +0.0072 | −0.1731 | −0.1659 |
| 1.5 | +0.0050 | +0.0050 | −0.1010 | −0.0960 |

Predicted effective three-point order on $s=(1,1.25,1.5)$: **tc $q_{\rm eff}=2.000$; or $q_{\rm eff}=2.931$.** Predicted $h$-extrapolated $100(X_3^{\rm or}-X_3^{\rm tc})\approx B_{\rm or}(s)$.

## 9. Descriptive comparison rule (no verdict)

For each condition, the fitted $q$ from the §7 L-step on $X_3$ is compared with $q_{\rm eff}$ of §8. It is labelled "within 0.5" if $|q_{\rm fit}-q_{\rm eff}|\le0.5$, else "not within 0.5". If the L-step yields no $q$ (flat or non-monotone), that is reported. The $h$-extrapolated $100(X_3^{\rm or}-X_3^{\rm tc})$ at each $s$ is listed next to $B_{\rm or}(s)$. This comparison is non-binding, changes no verdict, and is not evidence for or against the hypothesis.

## 10. Outputs

`data/lab/b6d/stage2d/`: `gate.csv`, `pilot.csv`, `ck_rows.csv` (final-checkpoint rows of every stage-2d solve: gate, pilot, ladder), `ladder.csv`, `extrapolation.csv`, `control.csv`, `derivation.csv`, `timing.csv`, `summary.txt`, `SHA256SUMS.txt`. All are written with LF terminators. `analyze` run with `B6D2D_OUT` set to an empty scratch directory must reproduce `ladder.csv`, `extrapolation.csv`, `control.csv` and `summary.txt` byte for byte from the committed CSVs, and `derive` must reproduce `derivation.csv`.

## 11. Failure of this stage

A solve runs before the hash is written. This file changes after freezing without a dated deviation. Any §7 element changes. The solver source differs from its hash. Total solve wall time exceeds 1800 s, or a command exceeds 720 s.
