# B6c — Pre-registration (PLAN)

**Written:** 2026-11-30T12:56Z (UTC), before any build or run of the parameterized copy, and before any variation run.
**Author:** claude (research-author role), task `.lab/TASK.json` (track B, "B6c").
**Status of this file:** frozen at the timestamp above, except for dated amendments appended in §9. Any change to the thresholds, the run matrix or the $E_{\rm int}$ definition after results are seen must be recorded there, with the date and the reason.

---

## 1. Question (restated)

In the M-FLS axisymmetric two-soliton computation (`sim/e7_two_body.cpp`, SHA-256 `c4cf1997…b5e`), does the attractive midplane stress-tensor force $F_z(R)$ between two identical S1 solitons, with $F/F_N\approx1$, survive three tests in the weak-field range $R\in\{20,24,30,36\}$?

- **(a) Grid and box independence.** Vary $h$, $L_\rho$ and $L_z$ independently.
- **(b) Monopole control.** Compare the on-grid part $F_{\rm raw}$ with the matched truncated exact-monopole control $F_{\rm mono,trunc}$.
- **(c) Energy–force consistency.** Compare the force with $-dE_{\rm int}/dR$ at fixed charges. This quantity is computed **without** the analytic exterior-tail term.

If the force does not survive, how large is each disagreement, and where does it likely come from?

**Scope (N3).** Every result of this task is a model-internal statement about the M-FLS construction under the reductions listed in §2. It is not a statement about the foundational Dynamic-Space Hypothesis.

## 2. Definitions (fixed before results)

All quantities refer to the in-phase configuration ($\Delta\theta=0$, `signB=+1`, adiabatic local-background rescaling on) of two S1 solitons centred at $z_{A,B}=\mp R/2$. This is the configuration `m0` in `tb:733`.

| Symbol | Definition | Source in code |
|---|---|---|
| $F_{\rm raw}(R)$ | On-grid midplane integral $\sum_i (T^\sigma_{zz}+T^\psi_{zz})\,2\pi\rho_i h$ over $\rho\in[0,L_r]$, with $L_r=(N_r-1)h$ | `tb:383–401` |
| $F_{\rm tail}(R)$ | Analytic exterior term $\tfrac{\pi}{2}\big[(C_A^2+C_B^2)a/w_0^2-(C_A+C_B)^2/w_0\big]$, with $a=R^2/4$ and $w_0=L_r^2+a$ | `tb:404–408` |
| $F_{\rm corr}$ | $F_{\rm raw}+F_{\rm tail}$ (this is the printed "F_stress") | `tb:403–408` |
| $F_{\rm mono,trunc}$ | $\texttt{tail}(R,0)-\texttt{tail}(R,L_r)$, with $C=$ `S1.C_1d` (full precision); $\texttt{tail}(R,0)=-4\pi C^2/R^2$ | B6 `NUMERICAL_CHECKS.md` §3 |
| $F_N(R)$ | $-E_1^2/(4\pi R^2)$, with $E_1$ the single-soliton energy **on the same grid** | `tb:742`, `tb:784` |
| $E_{\rm int}^{Q}(R)$ (**primary**, "fixed-Q", TEST 3A form) | $[E_{\rm tot}-2E_1]-\omega_{\rm ad}(R)\,[Q_{\rm tot}-2Q_1]$, with $\omega_{\rm ad}=(1-C/R)\,\omega$. $E_1$ and $Q_1$ are from the single soliton at $z=0$ on the same grid | `tb:737–738` |
| $E_{\rm int}^{\rm raw}(R)$ (secondary, TEST 3B form) | $E_{\rm tot}-2E_1$ (no charge correction) | `tb:782` |
| $E_{\rm int}^{Q,\rm pm}(R)$ (diagnostic only) | As $E_{\rm int}^Q$, but $E_1$ and $Q_1$ come from a single soliton placed at $z=+R/2$ (position-matched). This removes the grid-pinning (sub-cell offset) energy of the displaced cores to first order. It does not enter any pass/fail decision | new diagnostic |
| $D_{\Delta R}(R)$ | Central difference $-[E_{\rm int}(R+\Delta R)-E_{\rm int}(R-\Delta R)]/(2\Delta R)$, for $\Delta R\in\{1,2\}$ | new |
| $D_{\rm Rich}(R)$ | $(4D_1-D_2)/3$. This is a Richardson extrapolation in $\Delta R$, labeled as such. It removes the $O(\Delta R^2)$ truncation term | new |

**Primary energy-force estimator** for the pass/fail of test (c): $D_1$ computed from $E_{\rm int}^Q$. The values $D_2$, $D_{\rm Rich}$, the same three built from $E_{\rm int}^{\rm raw}$, and those built from $E_{\rm int}^{Q,\rm pm}$ are all reported, but none of them decides the verdict.

Sign convention: $F<0$ means attraction (the force on the upper body points toward $-z$). $-dE_{\rm int}/dR<0$ means $E_{\rm int}$ increases with $R$, i.e. attraction. The two quantities are therefore directly comparable.

## 3. Premises and expectation, stated before results

**MODEL_ASSUMPTION (constrained ansatz).** The two-body $\psi$ is a fixed adiabatic superposition, $f_{A,B}\to s\,f(s r)$ with $s=1-C/R$. Only $\sigma$ is relaxed (`solve_sigma_elliptic`). $E_{\rm int}(R)$ is therefore the energy of a **constrained** configuration. It is not the energy of a stationary two-body solution, and no static two-body solution exists, because the bodies attract.

**DERIVATION (sketch; premises: the energy functional and field equations of `tb:372–378`, `tb:538–541`; σ relaxed exactly; continuum; infinite domain).**
1. $\sigma$ minimises $E$ at fixed $\psi$ (the functional is convex in $\sigma$). By the envelope theorem, $dE_{\rm int}/dR$ does not depend on $d\sigma/dR$.
2. The code's $T_{zz}$ (`tb:397–399`) is the static stress tensor of $\Omega=E-\omega Q$, written with $|\psi_t|^2=\omega_{\rm ad}^2 f^2$. The translation Noether identity $\partial_iT_{iz}=\pm(\delta\Omega/\delta\phi)\,\partial_z\phi$ holds for **any** configuration, stationary or not. Integrated over $z>0$, it makes the full-plane midplane integral equal to the derivative of $\Omega$ under a **rigid translation** of the upper body's $\psi$. Exponentially small overlap terms of order $e^{-\kappa R/2}$, with $\kappa=\sqrt{1-\omega^2}\approx0.75$, are neglected.
3. Along the code's family, $-dE^Q_{\rm int}/dR$ equals that rigid-translation derivative **plus** $-\partial\Omega/\partial s\cdot ds/dR$, with $ds/dR=C/R^2$. The adiabatic profile is the fixed-$Q$ stationary soliton in a **uniform** background $s$. The actual background is non-uniform (gradient $\sim C/R^2$ across the core) and is relaxed nonlinearly. So $\partial\Omega/\partial s$ is non-zero only at the order of this mismatch. The extra term is therefore expected to be small, higher order in $C/R$ and $R_{\rm rms}/R$. Its size is **not** computed here in advance.
4. Hence the **expectation** (a HYPOTHESIS to be tested, not a result): $-dE^Q_{\rm int}/dR\approx F_{\rm corr}$ up to discretization, box effects, finite-difference error in $R$, and a small constrained-ansatz term. Exact equality is **not** expected, because the configuration is not stationary with respect to the unrelaxed $\psi$ degrees of freedom.
5. The central-difference truncation error for $E\propto-1/R$ is $D_{\Delta R}/E'-1\approx\Delta R^2/R^2$. At $R=24$ that is 0.17% for $\Delta R=1$ and 0.69% for $\Delta R=2$; at $R=20$ it is 0.25% and 1.0%.

These are statements of expectation. Agreement or disagreement is interpreted only against the thresholds in §5.

## 4. Run matrix

Every grid uses the reference-soliton construction S1 (`build_mfls(0.60)`) unchanged. The two-body configurations are evaluated at

$$R\in\mathcal R=\{18,19,20,21,22,23,24,25,26,28,29,30,31,32,34,35,36,37,38\},$$

which gives $R_0\in\{20,24,30,36\}$ with $\Delta R\in\{1,2\}$. Per grid there is also one single soliton at $z=0$ (for $E_1$, $Q_1$), and, as a diagnostic, one single soliton at $z=+R/2$ for every $R\in\mathcal R$.

| ID | $L_\rho$ | $L_z$ | $h$ | Purpose |
|---|---|---|---|---|
| G_ref | 64 | 80 | 0.25 | reference (original TEST 3A grid) |
| G_h32 | 64 | 80 | 0.32 | h-variation |
| G_h16 | 64 | 80 | 0.16 | h-variation |
| G_r40 | 40 | 80 | 0.25 | $L_\rho$-variation (reported; below the $L_\rho\ge52$ threshold domain) |
| G_r52 | 52 | 80 | 0.25 | $L_\rho$-variation |
| G_r80 | 80 | 80 | 0.25 | $L_\rho$-variation |
| G_z60 | 64 | 60 | 0.25 | $L_z$-variation |
| G_z100 | 64 | 100 | 0.25 | $L_z$-variation (extra) |

**Grid sanity guards (checked automatically in the code before any number is used):** the midplane row $z_{j_{\rm mid}}$ must equal 0 to $10^{-12}$; the box must contain both cores with margin, i.e. $L_z-R_{\max}/2\ge 30$. All grids above satisfy both checks by construction ($2L_z/h$ is an even integer). The h = 0.32 and h = 0.16 grids do **not** place the soliton centres on grid nodes for every $R$. That is the reason for the position-matched diagnostic.

**Budget (≤ 45 min total simulation wall time, including the reproduction guard).** If the budget runs short, items are dropped in this pre-registered order: G_z100 (extra) first, then G_r80, then the $R_0=20$ stencil ($R=18$–22), then G_z60. Every dropped item is recorded with its reason.

## 5. Pass/fail thresholds (pre-registered)

Domain: $R_0\in\{24,30,36\}$ for pass/fail. $R_0=20$ is reported for every quantity but does not enter any verdict.

**Test (b) — monopole control.** PASS if $|F_{\rm raw}/F_{\rm mono,trunc}-1|\le 2\%$ at every $R_0\in\{24,30,36\}$ on **every** grid with $L_\rho\ge52$ (G_ref, G_h32, G_h16, G_r52, G_r80, G_z60, G_z100). G_r40 is reported, not scored.

**Test (c) — energy–force consistency.**
- Combined discretization spread at each $R_0$: $s(R_0)=\sqrt{\delta_F^2+\delta_D^2}$. Here $\delta_X=\max_{h\in\{0.32,0.16\}}|X_h/X_{0.25}-1|$ at $(L_\rho,L_z)=(64,80)$, for $X=F_{\rm corr}$ and for $X=D_1$ (from $E^Q_{\rm int}$).
- Threshold: $T(R_0)=\max\big(2\%,\,2\,s(R_0)\big)$.
- PASS if $|D_1/F_{\rm corr}-1|\le T(R_0)$ at every $R_0\in\{24,30,36\}$ on every grid with $L_\rho\ge52$. The G_r40 result is reported separately, with its own pass/fail line against the same $T$, but it does not decide the verdict.
- The strict-2% outcome (i.e. using $T=2\%$) is also reported, so that a pass that relies on a large spread is visible.

**Test (a) — grid and box independence of the reported force** (added here, because the task gives no default):
- (a1) Attraction on all grids: $F_{\rm corr}<0$ and $D_1<0$ at every $R_0$.
- (a2) Spread: $\max/\min$ of $F_{\rm corr}$ across grids with $L_\rho\ge52$ deviates from 1 by $\le2\%$ at each $R_0\in\{24,30,36\}$.
- (a3) Closeness to $F_N$: $|F_{\rm corr}/F_N-1|\le2\%$ on every grid with $L_\rho\ge52$ and for the $h$-Richardson estimate, at each $R_0\in\{24,30,36\}$.
- PASS if (a1), (a2) and (a3) all hold.

**Convergence order in $h$.** This uses three values at $(64,80)$, which are unequally spaced: $h=0.32,0.25,0.16$. The observed order $p$ solves $(X_{0.32}-X_{0.25})/(X_{0.25}-X_{0.16})=(0.32^p-0.25^p)/(0.25^p-0.16^p)$, by bisection on $p\in(0,8)$. If the differences change sign (non-monotone), $p$ is reported as undefined. Richardson estimate: $X_\infty=X_{0.16}+(X_{0.16}-X_{0.25})/((0.25/0.16)^p-1)$. It is reported for the observed $p$ (when defined) and for an assumed $p=2$, each labeled as such. This applies to $F_{\rm raw}$, $F_{\rm corr}$, $E^Q_{\rm int}$, $D_1$ and $E_1$.

## 6. Reproduction guard (before any variation run)

1. Build the unmodified `sim/e7_two_body.cpp` and the copy `sim/lab/b6c/e7_two_body_param.cpp`, both with `g++ -O3 -std=c++17`, into `sim/lab/b6c/build/` (binaries are not kept).
2. Run the original once, and the copy in mode `full` (which executes the original `main` unchanged). Record the command, exit code and wall time (`/usr/bin/time -p`).
3. PASS if `diff` of the two stdout files is empty. This covers TEST 3A and 3B, and in fact the whole output. A secondary comparison is made against B6's archived `raw_outputs/e7_two_body.out.txt`.
4. If the guard fails, it is recorded as a non-reproduction finding and **no variation run is started**.

## 7. Code-change policy

The copy only adds: (i) command-line run-matrix control (`full` / `sweep` modes); (ii) extra **printed** diagnostics ($F_{\rm raw}$, $F_{\rm tail}$, $E$ components, $Q_{\rm tot}$, $C_{\rm int}$, σ-solver final residual and iteration count, $z_{j_{\rm mid}}$, $L_r$, per-configuration wall time); (iii) the grid sanity guards in §4. No numerical kernel, tolerance, boundary condition or soliton construction is changed. Every change is listed in `DIFF_vs_original.md`.

## 8. Outputs

- `data/lab/b6c/raw/<ID>.txt`: verbatim stdout per grid, plus `<ID>.time.txt` (wall time, exit code).
- `data/lab/b6c/configs.csv` (all configurations), `data/lab/b6c/force_table.csv` (per grid × $R_0$), `data/lab/b6c/convergence_h.csv`, `data/lab/b6c/verdict.csv`, all generated by `python3 -I sim/lab/b6c/analyze.py`.
- `REPORT.md`, with labeled statements, a verdict per test, the model-assumptions register, limitations and open questions.

## 9. Amendments

*(none at the time of writing; any amendment must be dated and justified here)*

**A1 — 2026-11-30T13:03Z (clarification, written after the reproduction guard and before any variation result had been produced or read).**
*Why:* the (a3) wording in §5 left two points open, and the guard revealed an unexpected slowdown in runtime. Neither change alters any threshold, the run matrix or the $E_{\rm int}$ definition.
1. In (a3), "the $h$-Richardson estimate" means Richardson applied to the per-grid **ratio** $F_{\rm corr}/F_N$. It uses the observed order $p$ if that is defined and lies in $(0,8)$, and $p=2$ otherwise. The other variant is reported alongside.
2. The guard runs took 230 s each (the B6 record shows 46.9 s for the identical program; system load average ≈ 6.7 at the time). Both guard runs, 460 s in total, count against the 45-min budget. Variation runs may execute concurrently, up to 4 processes. The budget counts the **sum** of per-run wall times, which is conservative, and the elapsed time is reported as well. The pre-registered drop order in §4 is unchanged.

**A2 — 2026-11-30T13:05Z (budget; written after seeing only the first four G_ref rows, i.e. timings and solver diagnostics for single0 and R=18, 19; no force or energy-derivative value had been computed or inspected).**
*Why:* the measured cost is about 7 s per configuration at G_ref under the current load. That projects the full matrix, with position-matched singles on all 8 grids, to ≈ 40 min, plus 7.7 min already spent on the guard, which is over the 45-min budget.
1. **G_z100 is dropped.** It is the first item in the pre-registered drop order of §4 ("extra"). The $L_z$ variation therefore uses G_z60 and G_ref (two values, which meets the task minimum).
2. **Position-matched singles** (a diagnostic only, never used for pass/fail) are kept on G_ref, G_h32 and G_h16. Those are the grids where sub-cell offsets of the cores occur, plus the reference grid as a control. They are dropped on G_r40, G_r52, G_r80 and G_z60. On those $h=0.25$ grids all centres are grid-aligned, so the diagnostic would only probe axial boundary position.
3. **Observation recorded, not acted on:** in the first rows the σ-SOR stops at the 5000-iteration cap without reaching `tol=1e-11` (final max-update 2e-9 to 2e-8). This holds identically in the original program, since the numerics are unchanged. It is reported as a finding. A solver-cap control (raising `max_iter` on one stencil) may be added later as a **diagnostic only**, if the budget allows. It would need a re-run of the reproduction guard for the modified binary, and it cannot change any verdict.
Thresholds, the remaining matrix, the $R$ set and the $E_{\rm int}$ definitions are unchanged.

**A3 — 2026-11-30T13:10Z (execution order for G_r80 only; written after preliminary analysis of G_ref, G_h32 and G_r52, which had been read).**
*Why:* projected summed wall time once G_h16, G_r40 and G_z60 finish is ≈ 2360 s, which leaves ≈ 340 s of the 2700 s budget. G_r80 (pre-registered matrix item, ≈ 200–250 s expected) is run with
(i) the $R$ list reordered so that the scored stencils come first: 22–26, 28–32, 34–38, then 18–21. A budget kill therefore loses the $R_0=20$ stencil first, consistent with the pre-registered drop order;
(ii) a hard watchdog of 330 s. If the watchdog fires, G_r80 counts as dropped/incomplete and is recorded as such.
Nothing about thresholds, the matrix contents, the $E_{\rm int}$ definitions or the scoring domain changes. The G_r80 result will be scored exactly like every other $L_\rho\ge52$ grid, whatever its outcome.

**A4 — 2026-11-30T13:20Z (after all results; declares post-hoc material, changes nothing pre-registered).**
1. The verdicts in `REPORT.md` are computed exactly per §5 with A1, by `analyze.py`. No threshold, matrix item (other than the A2 drop of G_z100), $E_{\rm int}$ definition or scoring domain was changed after the results were seen.
2. Two analyses were added **after** seeing results, and are labeled post-hoc everywhere. They do not enter any verdict:
(i) a three-point fit $X(L)=a+bL^{-p}$ over $L_\rho\in\{52,64,80\}$ (`posthoc_box_extrapolation.csv`);
(ii) a quadratic fit of the displaced-single energy $E_1(z_0)-E_1(0)=k z_0^2$ (`sim/lab/b6c/pinning_check.py`).
3. The solver-cap control mentioned in A2 item 3 was **not run**. After the matrix the summed wall time was 2497.7 s, leaving ≈ 200 s. The control needs a code change plus a re-run of the reproduction guard (≈ 460 s). It is recorded as an open question.
