# B6d stage 1 — σ-SOR iteration-cap control for the M-FLS two-body force on G_ref (B6c OQ1)

**Date:** 2026-12-08 · **Role:** research author (claude) · **Task:** `.lab/TASK.json` (track B, B6d stage 1)
**Pre-registration:** [`PREREG.md`](PREREG.md). It was frozen at 2026-12-08T12:19:50Z with SHA-256 `b622b5ab60d6500b5a14eddd4586e8517af748c8f9c1319db0595b739c24bb2d` ([`PREREG.sha256.txt`](PREREG.sha256.txt)). That was before any run of the b6d binary at any cap. It was re-verified unchanged at the end of the run (§10, L10).
**Code:** [`sim/lab/b6d/`](../../../sim/lab/b6d/) ([diff note](../../../sim/lab/b6d/DIFF_NOTE.md)) · **Data:** [`data/lab/b6d/`](../../../data/lab/b6d/)

> **Scope of this whole report (N3).** Every statement below is about one solver setting, the σ-SOR iteration cap. It applies to the in-phase S1+S1 constrained adiabatic-superposition configuration of the M-FLS model, as implemented in `sim/e7_two_body.cpp` and its B6c copy. Only the B6c reference grid G_ref is used ($h=0.25$, $L_\rho=64$, $L_z=80$; axisymmetric finite differences; origin-centred Robin boundary for σ; analytic exterior tail). Only two separations are tested, $R_0=30$ and $R_0=36$. Nothing here concerns other grids, boxes, separations, configurations or model classes, gravity, or the foundational Dynamic-Space Hypothesis. No novelty is claimed.

Labels: **[EST]** ESTABLISHED · **[MA]** MODEL_ASSUMPTION · **[DER]** DERIVATION · **[CC]** CONDITIONAL_CONSTRUCTION · **[NUM]** NUMERICAL_OBSERVATION · **[HYP]** HYPOTHESIS · **[OQ]** OPEN_QUESTION. Command IDs (L*) refer to §10.

---

## 0. Short answer

| | Verdict (PREREG §3) | Largest $\lvert\Delta(5000)\rvert$ vs. reference | G_ref test flips | Reference | Control |
|---|---|---|---|---|---|
| $R_0=30$ | **CAP-NEGLIGIBLE** | 0.073 pp ($D_1/F_{\rm corr}$) | none | all 4 solves reached tol $10^{-11}$ | discriminating |
| $R_0=36$ | **CAP-SMALL** | 0.136 pp ($D_1/F_{\rm corr}$) | none | all 4 solves reached tol $10^{-11}$ | (evaluated at $R_0=30$) |
| **overall** | **CAP-SMALL** | 0.136 pp | none | converged | discriminating |

- **[NUM]** On G_ref, the 5000-iteration cap changes $F_{\rm corr}/F_N$ and $F_{\rm raw}/F_{\rm mono,trunc}$ by at most 0.011 pp.
- **[NUM]** It changes the tail-free energy-derivative ratio $D_1/F_{\rm corr}$ by 0.073 pp at $R_0=30$ and 0.136 pp at $R_0=36$.
- **[NUM]** Every σ solve reaches the B6c tolerance after 15,984–19,210 iterations, i.e. 3.2–3.8× the cap.
- **[NUM]** No B6c test outcome at G_ref changes.
- **[NUM]** The converged solver moves $D_1/F_{\rm corr}$ further from 1, at both $R_0$. Test (c) at $R_0=36$ goes from −1.70% to −1.84%, which leaves 0.16 pp of margin to the 2% threshold.

Commands: L2–L7; `data/lab/b6d/verdict.csv`.

## 1. Question, success and failure conditions

The question, the verdict categories, the ladder, the pilot gate, the re-guard rule, the control rule and the diagnostics were all fixed in `PREREG.md` before any run. They are not restated here.

**Timeline (UTC, 2026-12-08), from `timing.csv`:**

| Time | Event |
|---|---|
| 12:19:50 | PREREG frozen |
| 12:19:55 | build and re-guard (cap 5000) |
| 12:20:08 | pilot (cap 20000) |
| 12:20:21 | ladder |
| 12:23:05 | PREREG hash re-verified OK |

**No threshold, category or rule was changed after any result.** Deviations from the PREREG text are listed in §8.

## 2. Re-guard and checkpoint equivalence

- **[NUM] Re-guard — PASS** (PREREG §5; L2, L3; `data/lab/b6d/reguard.csv`). The configurations are single0 plus pairs $R\in\{28,\dots,32,34,\dots,38\}$ at `max_iter=5000` on G_ref, 11 in total. For each one:
  - all 30 fields of the B6c raw `ROW` payload (except `wall_s`) are string-identical to `data/lab/b6c/raw/G_ref.txt`;
  - for the 10 pairs, all 24 derived `configs.csv` columns are string-identical to `data/lab/b6c/configs.csv`. These include `solver_iters`=5000, `solver_res` (e.g. `9.511884e-09` at $R=30$) and `solver_conv`=0.

  *Scope:* this toolchain (Apple clang 21.0.0, `-O3 -std=c++17`, Darwin arm64), which is the same as B6c's.
- **[NUM] Checkpoint = separate run** (PREREG §4 (i), (ii); L7; `verdict.csv` rows `equiv_*`). Two checks were made, each over all 42 printed fields except wall time, with no mismatches:
  - the ladder's 7 cap-5000 checkpoint rows match the separate cap-5000 re-guard runs;
  - the ladder's $R=30$ rows at 500, 5000 and 20000 match the separate pilot run (`max_iter=20000`).

  The cap-5000, cap-20000 and cap-500 ladder values are therefore identical to those of separately capped runs.

## 3. Model-assumptions register (neutrality standard §3)

### Model assumptions register — M-FLS two-body static force, σ-solver cap control (`sim/lab/b6d/e7_two_body_b6d.cpp`, this report)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Two coupled continuous fields $(\sigma,\psi)$; complex ψ with $U(1)$; massless σ with $\sigma(\infty)=1$. **Unchanged from B6c** | `IMPOSED` | neutrality standard §4.1; B6c REPORT §3 |
| Mathematical model | B6c energy functional; σ part through the Green identity | `IMPOSED` + `COMPUTATIONAL` | `sim/lab/b6d/e7_two_body_b6d.cpp` (verbatim copy of the B6c observable block) |
| Two-body configuration | Fixed in-phase adiabatic ψ superposition $s f(s r)$, $s=1-C/R$; only σ relaxed. A constrained configuration, **not** a stationary two-body solution | `IMPOSED` (ansatz) | B6c PLAN §3 |
| Discretization | Axisymmetric cylindrical FD grid G_ref: $h=0.25$, $N_r=256$, $N_z=641$ | `COMPUTATIONAL` | `ladder.csv` |
| Regulator / cutoff | Finite box $L_\rho=64$ ($L_r=63.75$), $L_z=80$; analytic exterior monopole tail added to the midplane force | `COMPUTATIONAL` (the tail assumes a two-monopole exterior: `IMPOSED` in the estimator) | B6c PLAN §2 |
| Boundary conditions | Robin, $\partial_n\sigma=(1-\sigma)/r$, with $r$ measured from the origin | `COMPUTATIONAL` | B6c REPORT §3 |
| Other numerical choices | Red-black SOR, $\omega_{\rm SOR}=1.95$, tol $10^{-11}$ on the max update. **Varied here:** `max_iter` ∈ {500, 5000, 20000, $10^6$}. Every solve stops at tolerance before $2\times10^4$ iterations. Double precision; deterministic; $\Delta R=1$ central difference | `COMPUTATIONAL` (the only layer varied) | PREREG §4; `ladder.csv` |
| Excitation ladder X0–X5 | X0: radial ansatz for S1; axisymmetric reduction and adiabatic superposition for the pair · X1: S1 existence under the radial ansatz (standard §4.1) · X2: pair **not** a solution of the unrestricted equations · X3–X5: not tested | mixed | standard §4.1 |
| Geometric facets | dimensionality, flat background, coordinates: `IMPOSED`; axisymmetry: `IMPOSED` (computational reduction); effective $1/R^2$ interaction: `DERIVED` numerically within the construction | mixed | B6c REPORT §3 |
| Result type | **Numerical solver control** of a conditional construction: the size of one computational error source | | |
| Scope sentence (N3) | "These results hold for the in-phase S1+S1 adiabatic-superposition configuration of the M-FLS model on the axisymmetric FD grid G_ref ($h=0.25$, $L_\rho=64$, $L_z=80$) with origin-centred Robin BC, at $R_0\in\{30,36\}$, and quantify only the σ-SOR iteration-cap error." | | |

## 4. Results

### 4.1 Cap ladder (per $R_0$; the four solves are single0, $R_0-1$, $R_0$, $R_0+1$)

Here $\Delta_k=100\,[X_k(\text{cap})-X_k(\text{ref})]$ pp. The columns "max upd." and "res_max" give the maximum over the four solves. Tests use 2% at G_ref, as in PREREG §2. P = pass.

| $R_0$ | cap | iters (max) | all conv. | max upd. | res_max | $F_{\rm corr}/F_N$ | $F_{\rm raw}/F_{\rm mono}$ | $D_1/F_{\rm corr}$ | $E^Q_{\rm int}$ | $\Delta_1$ | $\Delta_2$ | $\Delta_3$ | $\Delta E^Q$ (%) | a1 a3 b c |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 30 | 500 | 500 | no | 2.83e-7 | 1.81e-5 | 1.002498 | 1.002885 | 0.995364 | −1.7013840 | −0.0511 | −0.0487 | +0.3251 | −0.258 | P P P P |
| 30 | **5000** | 5000 | no | 9.86e-9 | 6.31e-7 | 1.002962 | 1.003330 | 0.992847 | −1.7049091 | **−0.0047** | **−0.0043** | **+0.0734** | −0.052 | P P P P |
| 30 | 20000 | 18770 | yes | 1.00e-11 | 6.40e-10 | 1.003009 | 1.003372 | 0.992113 | −1.7057916 | 0 | 0 | 0 | 0 | P P P P |
| 30 | ref ($10^6$) | 18770 | yes | 1.00e-11 | 6.40e-10 | 1.003009 | 1.003372 | 0.992113 | −1.7057916 | — | — | — | — | P P P P |
| 36 | 500 | 500 | no | 3.88e-7 | 2.48e-5 | 1.008370 | 1.009866 | 0.989638 | −1.4179359 | −0.0932 | −0.1000 | +0.8004 | −0.407 | P P P P |
| 36 | **5000** | 5000 | no | 1.23e-8 | 7.84e-7 | 1.009195 | 1.010751 | 0.982993 | −1.4225756 | **−0.0107** | **−0.0115** | **+0.1359** | −0.081 | P P P P |
| 36 | 20000 | 19210 | yes | 1.00e-11 | 6.40e-10 | 1.009302 | 1.010866 | 0.981635 | −1.4237342 | 0 | 0 | 0 | 0 | P P P P |
| 36 | ref ($10^6$) | 19210 | yes | 1.00e-11 | 6.40e-10 | 1.009302 | 1.010866 | 0.981635 | −1.4237342 | — | — | — | — | P P P P |

- **[NUM] R1.** This table is produced by L7 from `data/lab/b6d/ladder.csv`. All solves reach tolerance before iteration 20000, so the cap-20000 and reference rows are the **same converged state**.
- The cap-5000 rows reproduce the B6c G_ref values to every printed digit. Examples: $F_{\rm corr}/F_N=1.0030$ and $D_1/F_{\rm corr}=0.9928$ at $R_0=30$; 1.0092 and 0.9830 at $R_0=36$, as in B6c REPORT Table 2.
- *Scope:* G_ref, $R_0\in\{30,36\}$.

### 4.2 Residual and contraction diagnostics against the cap (PREREG §7)

| solve | cap | $n$ | max update | $\rho_1$ | $\rho_2$ | res_max | res_L2 | σ-tail est. | wall (s) |
|---|---|---|---|---|---|---|---|---|---|
| single0 | 500 / 5000 / conv. | 500 / 5000 / 15984 | 1.8e-8 / 1.9e-9 / 1.0e-11 | 0.99874 / 0.999523 / 0.999523 | 0.99796 / 0.999523 / 0.999523 | 1.2e-6 / 1.2e-7 / 6.4e-10 | 1.2e-3 / 1.4e-4 / 7.6e-7 | 2.8e-5 / 7.7e-6 / 4.1e-8 | 0.13 / 1.3 / 4.5 |
| two, $R=30$ | 500 / 5000 / conv. | 500 / 5000 / 18697 | 2.7e-7 / 9.5e-9 / 1.0e-11 | 0.99833 / 0.999499 / 0.999499 | 0.99780 / 0.999495 / 0.999499 | 1.7e-5 / 6.1e-7 / 6.4e-10 | 1.4e-2 / 7.4e-4 / 7.8e-7 | 3.1e-4 / 3.7e-5 / 3.9e-8 | 0.13 / 1.3 / 5.2 |
| two, $R=36$ | 500 / 5000 / conv. | 500 / 5000 / 19138 | 3.7e-7 / 1.2e-8 / 1.0e-11 | 0.99825 / 0.999499 / 0.999500 | 0.99765 / 0.999493 / 0.999500 | 2.4e-5 / 7.6e-7 / 6.4e-10 | 2.0e-2 / 9.3e-4 / 7.9e-7 | 4.1e-4 / 4.6e-5 / 3.9e-8 | 0.12 / 1.1 / 4.3 |

All 28 ladder rows (7 solves × 4 checkpoints) are in `ladder.csv` and in the L7 output. The remaining pairs ($R=29,31,35,37$) behave the same way: they converge in 18,628–19,210 iterations with $\rho_1=0.99950$.

- **[NUM] D1.** From cap 5000 to convergence, the true residual falls by about $10^3$ in both norms. `res_jac_max` (the residual scaled by the stencil diagonal) agrees with the SOR max update to within 0.2% at every checkpoint. The max update is therefore a faithful proxy for the scaled residual in this solver. Command L7.
- **[NUM] D2.** The asymptotic contraction factor is $\rho\approx0.99950$ for pairs and 0.99952 for the single. Between 5000 and convergence $\rho_1$ and $\rho_2$ agree to $\le6\times10^{-6}$, i.e. the solve is in the geometric regime. At cap 500 it is not ($\rho_1\ne\rho_2$ at the $5\times10^{-4}$ level). Command L7.
- **[DER] D3.** *Premise:* every quantity converges as $X(n)=X_\infty+A\rho^n$ from iteration 5000 on (supported by D2). Then the change still remaining beyond the converged reference is $\lvert\Delta(5000)\rvert\,\rho^{\,n_{\rm ref}-5000}/(1-\rho^{\,n_{\rm ref}-5000})$. This is $\le7.3\times10^{-4}$ pp for every ratio at both $R_0$, using $\rho=0.9995232$ (the largest over the reference solves) and $n_{\rm ref}=15984$ (the smallest). Command L9.
- **[NUM] D4.** Asymptotic-geometric consistency check. The predicted ratio $\Delta(500)/\Delta(5000)=\rho^{-4500}$ is 8.55.
  - Observed for $F_{\rm corr}/F_N$ and $F_{\rm raw}/F_{\rm mono}$: 8.7–11.4.
  - Observed for $D_1/F_{\rm corr}$: 4.4–5.9. Iteration 500 is pre-asymptotic, so the faster modes still contribute there.

  Command L9.
- **[NUM] D5.** The cap biases $E^Q_{\rm int}$ upward by $8.8\times10^{-4}$ ($R_0=30$) and $1.16\times10^{-3}$ ($R_0=36$), and $E_1$ by $1.06\times10^{-4}$. The bias varies only slowly with $R$, so it largely cancels in $D_1$: the relative changes in $D_1$ are +0.070% and +0.129%. $F_{\rm corr}$ changes by only −0.004% / −0.010%. Command L9.

### 4.3 Discriminating control (PREREG §6; $R_0=30$, cap 500)

- **[NUM] C1.** (R) At cap 500, `res_max` exceeds its cap-5000 value for **all four** solves, by 9.6×–29×.
- (Q) For $F_{\rm corr}/F_N$: $\lvert\Delta_1(500)\rvert=0.0511$ pp $\ge5\times0.0047$ pp. For $D_1/F_{\rm corr}$: $\lvert\Delta_3(500)\rvert=0.325$ pp $\ge0.1$ pp. The 5× clause is not met for $D_3$ (ratio 4.4×), but the 0.1 pp clause is.
- The control is therefore **discriminating**: the ladder detects a deliberately under-converged solve. Commands L7, L9; `verdict.csv` row `control_discriminating`.

## 5. Verdicts (PREREG §3, computed mechanically by L7 into `data/lab/b6d/verdict.csv`)

- **[NUM] $R_0=30$ — CAP-NEGLIGIBLE.** Every $\lvert\Delta(5000)\rvert\le0.1$ pp (max 0.0734 pp). No flips; reference converged; control discriminating.
- **[NUM] $R_0=36$ — CAP-SMALL.** $\lvert\Delta_3(5000)\rvert=0.1359$ pp, which lies between 0.1 and 0.5 pp. $\Delta_1$ and $\Delta_2$ are ≤ 0.012 pp. No flips; reference converged.
- **[NUM] Overall — CAP-SMALL.**

REFERENCE-UNCONVERGED does not apply: every reference solve reached max-update $<10^{-11}$. UNCERTIFIED does not apply: the re-guard passed. NOT-DETERMINED does not apply: no timeout or kill. *Scope:* §0.

**B6c test outcomes at G_ref, before and after.** These are the $X-1$ values in %; the threshold is 2%. (a2) and the $h$-Richardson part of (a3) are multi-grid and **not evaluated** (PREREG §2).

| $R_0$ | test | cap 5000 (= B6c) | converged | margin to 2% (converged) | outcome |
|---|---|---|---|---|---|
| 30 | (a1) | attractive, $D_1<0$ | same | — | PASS → PASS |
| 30 | (a3) $F_{\rm corr}/F_N-1$ | +0.296 | +0.301 | 1.70 pp | PASS → PASS |
| 30 | (b) $F_{\rm raw}/F_{\rm mono}-1$ | +0.333 | +0.337 | 1.66 pp | PASS → PASS |
| 30 | (c) $D_1/F_{\rm corr}-1$ | −0.715 | −0.789 | 1.21 pp | PASS → PASS |
| 36 | (a1) | attractive, $D_1<0$ | same | — | PASS → PASS |
| 36 | (a3) | +0.920 | +0.930 | 1.07 pp | PASS → PASS |
| 36 | (b) | +1.075 | +1.087 | 0.91 pp | PASS → PASS |
| 36 | (c) | −1.701 | −1.837 | **0.16 pp** | PASS → PASS |

Command L9.

## 6. Implications for B6c claims (no register edit)

The register entries are quoted from `publication/2026-12/CLAIMS_REGISTER.md` (read only). Any change goes through the D1 review rules and their cross-provider requirement.

- **B6C-05** ("In all 140 σ solves, SOR stops at the iteration cap of 5000 without reaching its tolerance …"). **Keep, add a qualifier.**
  - The observation stands: the cap-5000 solves are reproduced exactly, all unconverged.
  - On G_ref it is now quantified. The cap error is ≤ 0.011 pp in the force ratios and 0.07–0.14 pp in $D_1/F_{\rm corr}$. Every solve converges in ≤ 19,210 iterations.
  - The cap error on G_ref is about 6× smaller than the box effect B6c reported for the same metric at $R_0=36$: $D_1/F_{\rm corr}-1$ changes by 0.85 pp from $L_\rho=64$ to 80 (B6c REPORT §6.1).
  - This is consistent with the same-provider review note recorded in the register for B6C-05 ("E_int bias about −1e-3, force bias < 0.013%"; CLAIMS_REGISTER line 499). That note was not re-derived here beyond these measurements.
- **B6C-07** (HYPOTHESIS: the non-asymptotic $h$-behaviour of $E_{\rm int}$ and its derivative is "likely dominated by the capped σ-SOR"). **Not addressed** (it needs G_h16/G_h32 converged solves; stage 2).
  - G_ref supplies one input. The G_ref cap shift of $D_1$ (+0.13% at $R_0=36$) is about 30% of the B6c $h$-spread $\delta_D=0.44\%$ at $R_0=36$.
  - That spread is set by G_h16, whose cap error is unmeasured. See the post-hoc observation P1 in §7.
- **B6C-12** (CONDITIONAL_CONSTRUCTION: for $L_\rho\ge64$, $L_z=80$, "the capped solver", $R_0$ 24–36, the force is within 1% of $F_N$, the on-grid part within 1.1% of the monopole control, and the energy derivative within 1.9% of the force). **Qualify; do not withdraw.**
  - On G_ref at $R_0=30,36$, the converged-solver values stay inside all three quoted bounds: 0.93% (≤ 1%), 1.087% (≤ 1.1%) and 1.84% (≤ 1.9%).
  - The margins are thin, however: 0.07, 0.013 and 0.06 pp.
  - Converging the solver moves the test-(c) metric **away** from agreement, by 0.07–0.14 pp.
  - The claim's "capped solver" condition can be dropped for G_ref at these two separations. It cannot be dropped for G_h32, G_h16 or G_r80, or at $R_0=24$, none of which were re-solved. Their capped values, e.g. G_h32 test (c) −1.86% at $R_0=36$, could cross the 1.9% bound if they shift by a comparable amount (§7, P2).

## 7. Post-hoc observations (not pre-registered; no verdict use)

- **[NUM] P1 (post-hoc).** At $R_0=36$, the B6c capped values (`data/lab/b6c/convergence_h.csv`) are:

  | | $h=0.32$ | $h=0.25$ | $h=0.16$ |
  |---|---|---|---|
  | $E^Q_{\rm int}$ | −1.42309 | −1.42258 | −1.41941 |
  | $D_1/F_{\rm corr}$ | 0.98138 | 0.98299 | 0.98761 |

  The converged G_ref values are −1.42373 and 0.98164.
  - Convergence moves G_ref **away** from the capped $h=0.16$ value and close to the capped $h=0.32$ value.
  - The cap bias of $E^Q_{\rm int}$ at G_ref (+1.16e-3) is larger than the capped $\lvert E(0.25)-E(0.32)\rvert=5.2\times10^{-4}$.
  - Same pattern at $R_0=30$: −1.70506 / −1.70491 / −1.70272 against converged G_ref −1.70579.

  Command L9 and the B6c CSV.
- **[HYP] P2.** The less-converged finest grid ($h=0.16$: more unknowns, larger capped max-updates in B6c §6.4) carries a cap bias of the **same sign** and larger size than G_ref's. If so, part of the B6c $h$-non-monotonicity (B6C-06/07) is a solver artifact, which is the direction of B6C-07. Untested; this is a G_ref-only inference. *Scope:* this solver and these grids.
- **[NUM] P3.** Machine timing is 0.244 ms per SOR iteration on G_ref with one process, and 0.288 ms with 4 concurrent processes ($\kappa_{\rm obs}=1.18$). A converged G_ref solve takes 4.5–5.4 s. Command L9; `timing.csv`. *Scope:* this machine and load (load average ≈ 3).

## 8. Deviations, limitations, negative results

**Deviations from the PREREG text** (none changes a threshold, category or rule):
1. PREREG §4 defines $\tau=t_p/20000$, but the pilot converged at iteration 18,697. The formula τ ($2.28\times10^{-4}$ s) therefore understates the true per-iteration cost ($2.44\times10^{-4}$ s) by 7%. With the true τ the formula gives $N_{\rm ref}=1.64\times10^6$, which is still capped at $10^6$. So the GO decision and $N_{\rm ref}$ are unchanged.
2. PREREG §4 required the checkpoint-equivalence checks (i)/(ii). They were **implemented in `run_b6d.py` after the ladder had run**, because the frozen driver did not yet contain them. They passed (§2).
   - The `derived` subcommand (L9, post-hoc numbers) was also added after the runs.
   - The C++ source is unchanged since the freeze (SHA-256 `2f876b86…b4a4`, equal to the freeze record). The driver's hash at freeze was `7db43b69…bed4`; its final hash is in `SHA256SUMS.txt`.
   - The re-guard, pilot and ladder commands ran with the frozen driver.
3. The formula-projected makespan (684 s) exceeded about 540 s, so the ladder was launched, as PREREG §4 prescribes, as **one** background command, and its completion notification was awaited without polling. It actually took 10.0 s, because every solve reached tolerance early.

**Limitations:**
- One grid, two separations and one configuration.
- $R_0=24$, $D_2$, $D_{\rm Rich}$ and the position-matched diagnostic were not re-run at new caps.
- The reference is "converged" only to max-update $<10^{-11}$. Its σ-tail estimate is $\sim4\times10^{-8}$ (max-norm), and the bound on the quantities is D3.
- Discretization and box errors are untouched. B6c attributes the (b)/(c) failures to the box, and this work says nothing about that.
- Single machine and toolchain.

**Negative results:**
- The capped solver is **not** a material error source for the B6c G_ref force ratios at $R_0=30,36$. The B6c box failures (B6C-03/04, other grids) are not explained by the cap on G_ref.
- At $R_0=36$ the cap effect is **not** negligible by the pre-registered 0.1 pp standard.

**Repository checks:** `make verify`, `make replay-check` and `make stage0-verify` were **not run**. They build binaries into `sim/`, which is outside this task's write scope. This change only adds new files under `scope_paths`. The checks should be run on the PR head before merge, per `AGENTS.md`.

## 9. Stage-2 proposal (proposal only; nothing here was run)

**Basis for the projections.** The measured costs are:
- single-process G_ref: $\tau=2.44\times10^{-4}$ s/iteration;
- contention factor $\kappa_{\rm obs}=1.18$;
- G_ref iterations to tolerance: 16k–19.2k, with $1-\rho\approx5.0\times10^{-4}$ (L9).

Cost is assumed linear in cells. The iterations to tolerance on other grids are **unknown**, so each projection is bracketed by $1-\rho\propto h$ to $\propto h^2$ (for $h$ changes) or $\propto 1/L$ to $\propto1/L^2$ (for box changes). Each stage-2 item should start with its own re-guard and timed pilot, as here.

| Item | Content | Solves | Projected per-solve time | Projected wall (4 workers, $\kappa=1.5$) |
|---|---|---|---|---|
| **S2-A: G_h16 cap control** (B6C-07) | Same protocol on G_h16 (400×1001 cells, 2.44× G_ref) and G_h32 (0.61×), $R_0\in\{24,30,36\}$ with $R_0\pm1$, $\pm2$. Then recompute the B6c $h$-order and Richardson estimates with converged solves | re-guard ≈ 2×16 at cap 5000; ladder ≈ 2×16 | G_h16: 30k–47k iterations × 5.95e-4 s ≈ 18–28 s; G_h32 ≈ 2–3 s | re-guard < 1 min; ladder ≈ 3–4 min (worst case with cap $2\times10^5$: ≈ 15 min) |
| **S2-B: two-centre exterior BC** (B6c OQ2) | Replace the origin-centred Robin BC with one built from $1-C/r_A-C/r_B$. This needs a written derivation of the boundary condition and a reduction check: one centre at the origin must reproduce the B6c BC bit-for-bit for single0. Boxes $L_\rho\in\{52,64,80\}$ × $L_z\in\{60,80\}$ at $h=0.25$, $R_0\in\{30,36\}$ | 6 boxes × 7 = 42 | 0.75–1.25× G_ref cells; 5–15 s | ≈ 2–5 min |
| **S2-C: box extrapolation** (B6c OQ4) | Converged solves on $L_\rho\in\{52,64,80,96,128\}$ × $L_z\in\{60,80,100,120\}$ (a subset of 8–12 boxes), $h=0.25$, $R_0\in\{30,36\}$, under both BCs if S2-B succeeds. Proper fit with residual degrees of freedom | 56–84 per BC | up to 3.0× cells and 2–4× iterations at $L_\rho=128$, $L_z=120$: ≤ 60 s | ≈ 8–15 min per BC; split into ≤ 25-min commands |

**[OQ] OQ-B6d-1.** Does the G_h16 cap bias have the sign and size that would make the B6c $h$-order defined and monotone (S2-A)?
**[OQ] OQ-B6d-2.** Do the B6C-12 bounds hold on G_h32, G_h16 and G_r80, and at $R_0=24$, with converged solves (S2-A plus G_r80)?

## 10. Commands (from the repository root; `TMPDIR` inside the scratch area)

| ID | Command | Exit | Wall time / summary |
|---|---|---|---|
| L0 | `shasum -a 256 research/track-b/B6d-two-body-solver-control/PREREG.md sim/lab/b6d/e7_two_body_b6d.cpp sim/lab/b6d/run_b6d.py > …/PREREG.sha256.txt` (with UTC timestamp line) | 0 | freeze 12:19:50Z |
| L1 | `python3 -I sim/lab/b6d/run_b6d.py build` (`g++ -O3 -std=c++17 -Wall`, binary in scratch) | 0 | 1.35 s; no warnings |
| L2 | `python3 -I sim/lab/b6d/run_b6d.py reguard` | 0 | 4.9 s, 11 solves, 4 workers |
| L3 | `python3 -I sim/lab/b6d/run_b6d.py collect` | 0 | "REGUARD PASS (11 configurations)"; writes `ladder.csv`, `reguard.csv`, `timing.csv` |
| L4 | `python3 -I sim/lab/b6d/run_b6d.py pilot` | 0 | 4.56 s; GO, $N_{\rm ref}=10^6$, R0 = 30, 36 |
| L5 | `/usr/bin/time -p python3 -I sim/lab/b6d/run_b6d.py ladder --nref 1000000 --r0 30,36` | 0 | real 10.02 s; 7 solves, 4 workers, none killed (hard cap 1440 s) |
| L6 | `python3 -I sim/lab/b6d/run_b6d.py collect` | 0 | REGUARD PASS; final CSVs |
| L7 | `python3 -I sim/lab/b6d/run_b6d.py analyze` | 0 | writes `verdict.csv`; prints the §4 tables and verdicts. Run three times: before and after the equivalence-check addition and after adding `derived`. Verdict rows are identical in all runs; the later runs add the two `equiv_*` rows |
| L8 | `diff -u sim/lab/b6c/e7_two_body_param.cpp sim/lab/b6d/e7_two_body_b6d.cpp` | 1 (differences, expected) | 6 hunks, 2 lines replaced, 250 added |
| L9 | `python3 -I sim/lab/b6d/run_b6d.py derived` | 0 | post-hoc numbers in §4.2, §5, §7, §9 |
| L10 | `shasum -a 256 -c` on the PREREG line of `PREREG.sha256.txt` | 0 | "PREREG.md: OK" (12:23:05Z and again at the end) |
| L11 | `shasum -a 256 <committed files> > data/lab/b6d/SHA256SUMS.txt` | 0 | |

Toolchain: Apple clang 21.0.0 (clang-2100.3.34.2), Python 3.14.8 (standard library only), Darwin arm64, 8 cores. Raw per-solve stdout logs are in `$LAB_SCRATCH/b6d/raw/` (not committed). All numbers above are reproducible from the committed CSVs with L7 and L9.

## 11. References

No external literature is cited, and no novelty is claimed. Repository documents read in this session:
- `research/track-b/B6c-two-body-force-convergence/{PLAN.md, REPORT.md, DIFF_vs_original.md}`
- `sim/lab/b6c/{e7_two_body_param.cpp, analyze.py}`
- `data/lab/b6c/{configs.csv, verdict.csv, force_table.csv, convergence_h.csv, raw/G_ref.txt, raw/hashes.txt}`
- `publication/2026-12/CLAIMS_REGISTER.md` (B6C-05, B6C-07, B6C-12 entries and review-map lines 499–504)
- `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md`
