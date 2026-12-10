# B6d stage 2b — two-centre exterior boundary condition for σ: do the B6C-12 bounds and the box drift survive?

**Author:** claude (research-author role), revision r0. **Task:** `.lab/TASK.json` (track B, B6d stage 2b).
**Pre-registration:** [`PREREG_STAGE2B.md`](PREREG_STAGE2B.md), SHA-256 `d93ead28a92adef65b212bc5b95b5eb5111463d43252ebc52bf36d45b97b5035`, frozen at 2026-12-10T12:49:53Z ([`PREREG_STAGE2B.sha256.txt`](PREREG_STAGE2B.sha256.txt)).
**Code:** `sim/lab/b6d/stage2b/` (solver copy, driver, post-hoc script, [DIFF note](../../../sim/lab/b6d/stage2b/DIFF_NOTE.md), [README](../../../sim/lab/b6d/stage2b/README.md)). **Data:** `data/lab/b6d/stage2b/`.
**Reference:** stage 2a, origin-centred condition (`data/lab/b6d/stage2/ladder.csv`, [`REPORT_STAGE2.md`](REPORT_STAGE2.md)). It was not modified and not re-run, except for the regression gate.

Labels: **[EST]** ESTABLISHED, **[MA]** MODEL_ASSUMPTION, **[DER]** DERIVATION, **[CC]** CONDITIONAL_CONSTRUCTION, **[NUM]** NUMERICAL_OBSERVATION, **[HYP]** HYPOTHESIS, **[OQ]** OPEN_QUESTION. Command IDs (S1–S12) refer to §11.

**Scope (N3), applies to every statement below.** These results hold only for the in-phase S1+S1 constrained adiabatic superposition of the M-FLS model with only σ relaxed. They use the six axisymmetric finite-difference grids listed, this red-black SOR solver run to the max-update $<10^{-11}$ stopping rule, and the B6c estimators. The two exterior conditions compared are COMPUTATIONAL choices. Neither is "the true" condition, and none is selected here. Nothing here bears on gravity, a continuum force law, other configurations or model classes, or the foundational Dynamic-Space Hypothesis.

---

## 0. Headline

| Item | Label | Result | Source |
|---|---|---|---|
| Regression gate (option off reproduces stage 2a; option on, single0 = option off) | [NUM] | **PASS**, 10/10 comparisons identical | `gate.csv` (S2) |
| Discriminating control | [NUM] | **PASS**. K1: two-centre residual order $p=2.006$. K2: origin/two-centre residual ratio 23.85 (threshold 10) | `control.csv` (S3) |
| All 60 two-centre solves | [NUM] | met the stopping rule after 10,892–36,423 iterations; none killed; compute 164.2 s | `ladder.csv`, `timing.csv` (S4–S7) |
| Q1: $\lvert F_{\rm corr}/F_N-1\rvert\le1\%$ | [NUM] | **BOUND-HOLDS** (12/12); max 0.4340% (G_r80, $R_0=24$) | `verdict.csv` (S8) |
| Q1: $\lvert F_{\rm raw}/F_{\rm mono,trunc}-1\rvert\le1.1\%$ | [NUM] | **BOUND-HOLDS** (12/12); max 0.4581% (G_r80, $R_0=24$) | S8 |
| Q1: $\lvert D_1/F_{\rm corr}-1\rvert\le1.9\%$ | [NUM] | **BOUND-FAILS**: 2 of 12 cells EXCEEDED, at $R_0=24$: G_h16 1.9263%, G_ref 1.9015% | S8 |
| Q3: boundary sensitivity, $X_1,X_2,X_3$ | [NUM] | **BOUNDARY-SENSITIVE** for all three: 36/36 cell × quantity changes exceed the stage-2a margins. $\Delta$ ranges 0.13–1.16 pp ($X_1$), 0.14–1.35 pp ($X_2$), 0.18–1.85 pp ($X_3$) | S8 |
| Q2: box drift of $X_2,X_3$ (hypothesis B3, OQ2) | [NUM] | **B3 SUPPORTED**: 12/12 classifications REDUCED. Span ratios two-centre/origin 0.018–0.081 | `drift.csv` (S8) |

**Consequence for the register (proposal only, §10).** On these grids, the B6C-12 numbers depend on the exterior condition. They must be qualified as "with the origin-centred Robin condition". Under the two-centre condition, the $D_1/F_{\rm corr}$ bound of 1.9% is exceeded at $R_0=24$. The other two bounds hold with wide margins.

---

## 1. Question, success and failure conditions (as fixed before any run)

The questions Q1–Q3, the verdict categories and all numerical thresholds are in `PREREG_STAGE2B.md` §1 and §7. The gate is in §4, the control in §5, and the pilot and time rules in §6. In short:
- **Success:** gate and control PASS, the full solve set converges, and pre-registered verdicts are reported.
- **UNCERTIFIED:** the gate or the control fails. Verdicts are then not interpreted.
- **Failure of the stage:** a two-centre solve precedes the hash; a command runs longer than 520 s; the compute total exceeds 1800 s; or the pre-registration changes.

None of these failure conditions occurred (§7).

## 2. DERIVATION: the two-centre Robin coefficient

**Premises.**
- (P1) **[MA]** M-FLS σ equation with $m_\sigma=0$: $\nabla^2\sigma=2\lvert\psi\rvert^2\sigma$ (B6c PLAN §2; `tb` `solve_sigma_elliptic`).
- (P2) **[MA]** At the exterior faces, $\lvert\psi\rvert^2$ is negligible, so σ is harmonic there. The S1 profile decays exponentially, and the faces are $\ge30$ length units from either centre (axial guard in `run_one`). This premise is not re-quantified here.
- (P3) **[MA]**, the modelling premise of the condition: near the faces, the exterior field is that of two equal point monopoles on the axis, $\sigma=1-C/r_A-C/r_B$. Here $r_X=\sqrt{\rho^2+(z-z_X)^2}$, $z_{A,B}=\mp R/2$, and $C_A=C_B=C$ by the A↔B reflection symmetry of the in-phase configuration.

**Exactness for every common $C$.** Let $\Phi=1/r_A+1/r_B>0$. Then $\sigma=1-C\Phi$, so $1-\sigma=C\Phi$ and $\partial_n\sigma=-C\,\partial_n\Phi$. Hence
$$\partial_n\sigma=\kappa\,(1-\sigma),\qquad \kappa\equiv-\frac{\partial_n\Phi}{\Phi},$$
holds identically, and $\kappa$ does not contain $C$. **[DER]** (premise P3 only). The condition therefore does not need the value of the charge. Using the exact total charge (printed `C_tot`) or $C$ = `C_1d` gives the same condition. It would *not* be exact for $C_A\ne C_B$: then the weights become $C_X/r_X$.

**Per face** (cylindrical $(\rho,z)$, outward normal $n$; $w_X\equiv(1/r_X)/\Phi$, with $w_A+w_B=1$):
- Lateral face $\rho=\rho_b$, $n=+\hat\rho$. Since $\partial_\rho(1/r_X)=-\rho/r_X^3$:
$$\kappa_{\rm lat}=\frac{\rho/r_A^3+\rho/r_B^3}{1/r_A+1/r_B}=\sum_X w_X\,\frac{\rho}{r_X^2}.$$
- Top face $z=z_t$, $n=+\hat z$. Since $\partial_z(1/r_X)=-(z-z_X)/r_X^3$:
$$\kappa_{\rm top}=\sum_X w_X\,\frac{z_t-z_X}{r_X^2}.$$
- Bottom face $z=z_0<z_X$, $n=-\hat z$:
$$\kappa_{\rm bot}=\sum_X w_X\,\frac{z_X-z_0}{r_X^2}.$$

**[DER]** Each $\kappa$ is a $w$-weighted average of the single-centre coefficients $\kappa_X=(n\cdot(x-x_X))/r_X^2$.

**Reduction.** If $z_A=z_B=0$ (a single soliton at the origin, the `single0` solve), then $r_A=r_B=r$ and $w_A=w_B=\tfrac12$. So $\kappa=\rho/r^2$ (lateral) and $|z|/r^2$ (axial). This is exactly the existing origin-centred coefficient `h*(1/R)*(r_b/R)` / `h*(1/R)*(|z|/R)` (`sim/lab/b6d/e7_two_body_b6d.cpp:296–304`). **[DER]** The implementation forms $\alpha=w_A\alpha_A+w_B\alpha_B$ from the original single-centre expression. For $z_A=z_B$ the weights are exactly 0.5 in IEEE arithmetic, so the reduction also holds bit for bit. Gate GB confirms this (§4).

**Size of the difference.** **[DER]** Premise: a multipole expansion for $r\gg d=R/2$. Then $\ln\Phi=\ln(2/r)+(d/r)^2P_2(\cos\theta)+O((d/r)^4)$, so where the face normal is radial, $\kappa_{\rm tc}/\kappa_{\rm or}-1=2(d/r)^2P_2(\cos\theta)+O((d/r)^4)$. Elsewhere the angular derivative of the $P_2$ term adds a term of the same order. On the lateral midplane of G_ref at $R=36$ ($\rho=63.875$, $P_2=-\tfrac12$), this is about $-7.9\%$ to leading order. The exact value there is $-7.4\%$. The difference shrinks as $(R/L)^2$. This is why the origin condition produces a box drift that grows with $R_0$ and shrinks with $L_\rho$.

**Discretization and truncation order.** The code imposes $\sigma_b-\sigma_{b-1}=h\,\kappa(x_b)(1-\sigma_b)$, i.e. $\sigma_b=(\sigma_{b-1}+\alpha)/(1+\alpha)$ with $\alpha=h\kappa(x_b)$. Here $b-1$ is the neighbour at distance $h$ along the inward normal, and $\kappa$ is evaluated at the face node. This is the same one-sided form as the existing code. By Taylor expansion, an exact solution of the continuum condition leaves the residual
$$\varrho(b)=(\sigma_b-\sigma_{b-1})-\alpha_b(1-\sigma_b)=-\tfrac{h^2}{2}\,\partial_n^2\sigma(x_b)+O(h^3).$$
So the discrete normal-derivative condition is first-order accurate, and the residual in σ units is $O(h^2)$. **[DER]** Applying the origin operator to the two-centre field leaves, in addition, $h(\kappa_{\rm tc}-\kappa_{\rm or})(1-\sigma_b)=O(h)$. **[DER]**

**What the condition neglects.** **[DER]** It is exact only for the point-pair field, so it omits the following:
- (i) the induced multipoles of each soliton. Each soliton's source $2\lvert\psi\rvert^2\sigma$ sits in the other's σ gradient. By symmetry the induced dipoles are opposite, so they appear about the origin as an extra quadrupole and higher terms.
- (ii) the departure from point-monopole form caused by the overlap and the adiabatic rescaling. A spherically symmetric, non-overlapping source would have an exactly monopolar exterior.
- (iii) any $\psi$ tail at the faces (P2).
- (iv) $m_\sigma\neq0$. The code carries the $m_\sigma$ term per centre, but exactness is shown only for $m_\sigma=0$, which is the only case run.

The sizes of (i)–(iii) at the faces are **[OQ]** (§9).

## 3. Implementation

- **[NUM]** A copy, `sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp` (SHA-256 `6e55f910…f72f5`), adds the runtime option `bc=two` (an 11th argument of `one`) and a no-solve `bccheck` mode. Three diff hunks are listed in the DIFF note.
- **[NUM]** The original `sim/lab/b6d/e7_two_body_b6d.cpp` is unchanged: SHA-256 `2f876b86…b4a4`. This was checked before the copy (`PREREG_STAGE2B.sha256.txt`), at build time (S1), in the gate (`orig_src_sha_ok=1`) and at the end (`SHA256SUMS.txt`, S10).

## 4. Regression gate (PREREG §4) — PASS

- **[NUM]** GA (option off): `one G_ref 64 80 0.25 {single0 0 | two 29 | two 30 | two 31} 1000000 1e-11 5000,1000000`. All 42 CK fields other than `wall_s` and `cap` are string-identical to the stage-2a `ladder.csv` rows at both checkpoints: 8/8 comparisons. (`cap` is the key itself.)
- **[NUM]** GB (option on, reduction): `single0` with `bc=two` is string-identical to the GA single0 output at both checkpoints: 2/2.
- Summary row: `PASS, 10 comparisons`. (S2)

## 5. Discriminating control (PREREG §5) — PASS

$M_X=\max_b\lvert\varrho_X(b)\rvert$ over the three exterior faces, for the analytic field $1-C/r_A-C/r_B$, $C=2.0180292287576234$, $R=36$ (S3):

| grid | $h$ | origin: lateral / bottom / top | two-centre: lateral / bottom / top |
|---|---|---|---|
| G_ref | 0.25 | 1.674e-5 / 1.838e-5 / 1.838e-5 | 7.704e-7 / 6.657e-7 / 6.657e-7 |
| G_c125 (control only) | 0.125 | 8.532e-6 / 9.021e-6 / 9.021e-6 | 1.918e-7 / 1.661e-7 / 1.661e-7 |

- **[NUM]** K1: $p_{\rm tc}=\log_2(7.704\times10^{-7}/1.918\times10^{-7})=2.006\in[1.6,2.4]$, so PASS. The origin operator has $p_{\rm or}=1.026$, as predicted by §2: an $O(h)$ coefficient mismatch.
- **[NUM]** K2: $M_{\rm or}/M_{\rm tc}=23.85\ge10$ on G_ref, so PASS. At these box sizes the control separates the two conditions.
- Note: a smoke run of `bccheck` on G_ref (identical numbers) was made after the freeze and before the driver's control phase. The thresholds were already frozen. It is listed for completeness.

## 6. Pilot and solve set

- **[NUM]** Pilot: G_h16 `two` $R=37$ with `bc=two`. $t_p=17.83$ s, converged after 32,807 iterations. $T_{\rm proj}=338.6$ s ≤ 1500 s, so the decision was **GO**. (`pilot.csv`, S4)
- **[NUM]** Ladder commands, one per grid, at most 4 concurrent solves (S5):

| grid | wall (s) |
|---|---|
| G_ref | 13.8 |
| G_h32 | 6.0 |
| G_r80 | 21.7 |
| G_r52 | 9.8 |
| G_z60 | 10.2 |
| G_h16 (9 solves) | 75.7 |

  Compute total, including the gate (9.1 s), the control and the pilot: **164.2 s**. No command came near 520 s.
- **[NUM]** All 60 two-centre solves met the stopping rule (`converged=1`) after 10,892–36,423 iterations. None was killed. All 18 cells (6 grids × 3 $R_0$) are converged. (`ladder.csv`, `timing.csv`)

## 7. Timeline (from timing records)

| UTC | event |
|---|---|
| 12:49:53 | `PREREG_STAGE2B.md` hashed (`PREREG_STAGE2B.sha256.txt`). No binary had been built yet. |
| ≈12:50–12:51 | Copy patched and built; smoke `bccheck` (no solve). |
| 12:52:43 | Gate GA (option off). |
| 12:52:48 | **First two-centre solve** (gate GB, single0). |
| 12:52:56 | Control and pilot. |
| 12:53:20–12:55:41 | Ladder commands. |

The hash precedes every two-centre solve. The pre-registration was re-hashed at the end and is unchanged (`SHA256SUMS.txt`).

## 8. Results

### 8.1 Per-cell values, converged ($100(X-1)$, %; origin → two-centre; $\Delta=100\lvert X^{\rm tc}-X^{\rm or}\rvert$ pp)

| grid | $R_0$ | $X_1$ or → tc [Δ] | $X_2$ or → tc [Δ] | $X_3$ or → tc [Δ] |
|---|---|---|---|---|
| G_ref | 24 | +0.7023 → +0.4194 [0.283] | +0.7550 → +0.4517 [0.303] | +1.5175 → **+1.9015** [0.384] |
| G_ref | 30 | +0.3009 → −0.3217 [0.623] | +0.3372 → −0.3562 [0.693] | −0.7887 → +0.1238 [0.913] |
| G_ref | 36 | +0.9302 → −0.2281 [1.158] | +1.0866 → −0.2638 [1.350] | −1.8365 → +0.0072 [1.844] |
| G_h32 | 24 | +0.6968 → +0.4132 [0.284] | +0.7536 → +0.4495 [0.304] | +1.4858 → +1.8707 [0.385] |
| G_h32 | 30 | +0.2976 → −0.3264 [0.624] | +0.3382 → −0.3570 [0.695] | −0.8384 → +0.0760 [0.914] |
| G_h32 | 36 | +0.9280 → −0.2328 [1.161] | +1.0892 → −0.2646 [1.354] | −1.8918 → −0.0441 [1.848] |
| G_h16 | 24 | +0.7101 → +0.4281 [0.282] | +0.7603 → +0.4580 [0.302] | +1.5433 → **+1.9263** [0.383] |
| G_h16 | 30 | +0.3066 → −0.3141 [0.621] | +0.3405 → −0.3507 [0.691] | −0.7458 → +0.1641 [0.910] |
| G_h16 | 36 | +0.9346 → −0.2205 [1.155] | +1.0882 → −0.2580 [1.346] | −1.7879 → +0.0504 [1.838] |
| G_r80 | 24 | +0.5660 → +0.4340 [0.132] | +0.5962 → +0.4581 [0.138] | +1.7058 → +1.8808 [0.175] |
| G_r80 | 30 | −0.0123 → −0.3094 [0.297] | −0.0088 → −0.3274 [0.319] | −0.3197 → +0.1041 [0.424] |
| G_r80 | 36 | +0.3513 → −0.2157 [0.567] | +0.3925 → −0.2337 [0.626] | −0.8928 → −0.0156 [0.877] |
| G_r52 | 24 | +0.9868 → +0.4007 [0.586] | +1.0944 → +0.4436 [0.651] | +1.0833 → +1.9312 [0.848] |
| G_r52 | 30 | +0.9139 → −0.3355 [1.250] | +1.0725 → −0.3957 [1.468] | −1.8318 → +0.1522 [1.984] |
| G_r52 | 36 | +2.0065 → −0.2402 [2.247] | +2.5198 → −0.3033 [2.823] | −3.8895 → +0.0395 [3.929] |
| G_z60 | 24 | +0.7293 → +0.4214 [0.308] | +0.7829 → +0.4528 [0.330] | +1.4397 → +1.8981 [0.458] |
| G_z60 | 30 | +0.3567 → −0.3174 [0.674] | +0.3982 → −0.3526 [0.751] | −1.0120 → +0.1145 [1.127] |
| G_z60 | 36 | +1.0277 → −0.2216 [1.249] | +1.1992 → −0.2574 [1.457] | −2.3903 → −0.0102 [2.380] |

All values are **[NUM]** (`summary.txt`, S8). G_r52 and G_z60 are box-ladder grids and enter only Q2.

### 8.2 Q1 — B6C-12 bounds under the two-centre condition (PREREG §7)

| bound | verdict | max $v$ (location) | margin |
|---|---|---|---|
| $X_1$: 1% | **BOUND-HOLDS** (12 HOLDS) | 0.4340% (G_r80, 24) | +0.566 pp |
| $X_2$: 1.1% | **BOUND-HOLDS** (12 HOLDS) | 0.4581% (G_r80, 24) | +0.642 pp |
| $X_3$: 1.9% | **BOUND-FAILS** (10 HOLDS, 2 EXCEEDED) | 1.9263% (G_h16, 24); also G_ref 24 at 1.9015% | −0.026 pp |

- **[NUM]** The pre-registered verdicts are as tabulated. (S8)
- **[NUM]** The two excesses are small: 0.026 pp (G_h16) and 0.0015 pp (G_ref). The G_r80 value at $R_0=24$ (1.8808%) holds by 0.019 pp, and G_h32 (1.8707%) by 0.029 pp. The pre-registered rule is a strict cut on deterministic values. It carries no uncertainty for the algebraic error, which stays unbounded (B6D-11). Whether the G_ref excess of 0.0015 pp would survive a tighter algebraic tolerance is **[OQ]**.
- **[NUM]** Post hoc, not used for any verdict (`posthoc.txt`, S9). Under the two-centre condition, $X_3-1$ at $R_0=24$ rises monotonically as $h$ falls: 1.8707 → 1.9015 → 1.9263% for $h$ = 0.32, 0.25, 0.16. The fitted order is $p=2.44$, and the $p$-Richardson value is +1.939%. The same rise occurs with the origin condition (1.4858 → 1.5175 → 1.5433%, $p=2.39$). The excess therefore does not come from the coarse grid. It grows under $h$-refinement at this box. Across the box ladder, the $R_0=24$ value stays in 1.88–1.93%.
- **[DER]** Premises: the B6C-12 bounds are rounded-up maxima of origin-condition values (register line 298; stage-2a REPORT §5), and the table above. Result: the $X_3$ bound is not robust to the exterior-condition choice. The $X_1$ and $X_2$ bounds hold under both conditions in all 12 binding cells, but their values change sign at $R_0$ = 30 and 36.

### 8.3 Q3 — boundary sensitivity (PREREG §7)

| quantity | verdict | cells SENSITIVE | max Δ (location) | stage-2a margin $m_k$ |
|---|---|---|---|---|
| $X_1$ | **BOUNDARY-SENSITIVE** | 12/12 | 1.161 pp (G_h32, 36) | 0.0654 pp |
| $X_2$ | **BOUNDARY-SENSITIVE** | 12/12 | 1.354 pp (G_h32, 36) | 0.0108 pp |
| $X_3$ | **BOUNDARY-SENSITIVE** | 12/12 | 1.848 pp (G_h32, 36) | 0.0082 pp |

- **[NUM]** The smallest change of any binding cell (0.132 pp, $X_1$, G_r80 24) is twice the largest margin. The largest changes are 18–225 times the stage-2a margins. Each cell's $\Delta_k$ against its own stage-2a margin $B_k-v_k^{\rm or}$ is listed in `summary.txt`.
- **[NUM]** The change grows with $R_0$ at fixed box: at $L_\rho=64$, $\Delta X_3$ ≈ 0.38, 0.91 and 1.84 pp at $R_0$ = 24, 30 and 36. It shrinks with $L_\rho$: at $R_0=36$, $\Delta X_3$ = 3.93 (52), 1.84 (64) and 0.88 pp (80). This matches the $(R/L)^2$ size of the coefficient difference derived in §2. That match is **[HYP]**: it is consistent, but no fit was made.
- **[NUM]** The change is almost independent of $h$ (for example $\Delta X_3$ at $R_0=36$: 1.848, 1.844, 1.838 pp for $h$ = 0.32, 0.25, 0.16). The boundary effect is therefore a box/boundary effect, not a resolution effect.

### 8.4 Q2 — box drift (PREREG §7; `drift.csv`)

Spans in pp: $S_\rho$ is over $L_\rho\in\{52,64,80\}$ at $L_z=80$, $h=0.25$. $S_z$ is $\lvert X(L_z{=}80)-X(L_z{=}60)\rvert$ at $L_\rho=64$.

| $X$ | dir | $R_0=24$: or → tc (ratio) | $R_0=30$ | $R_0=36$ | class |
|---|---|---|---|---|---|
| $X_2$ | ρ | 0.498 → 0.015 (0.029) | 1.081 → 0.068 (0.063) | 2.127 → 0.070 (0.033) | REDUCED ×3 |
| $X_2$ | z | 0.028 → 0.001 (0.040) | 0.061 → 0.004 (0.060) | 0.113 → 0.006 (0.057) | REDUCED ×3 |
| $X_3$ | ρ | 0.622 → 0.050 (0.081) | 1.512 → 0.048 (0.032) | 2.997 → 0.055 (0.018) | REDUCED ×3 |
| $X_3$ | z | 0.078 → 0.004 (0.044) | 0.223 → 0.009 (0.042) | 0.554 → 0.017 (0.032) | REDUCED ×3 |
| $X_1$ (descriptive) | ρ / z | 0.421 → 0.033 / 0.027 → 0.002 | 0.926 → 0.026 / 0.056 → 0.004 | 1.655 → 0.025 / 0.098 → 0.007 | (REDUCED ×6, not in verdict) |

- **[NUM]** **Verdict: B3 SUPPORTED** (12 of 12 determined classifications REDUCED, none INCREASED). (S8)
- **[NUM]** The two-centre condition reduces, but does not remove, the box drift. Residual $L_\rho$ spans are 0.015–0.070 pp, and residual $L_z$ spans 0.001–0.017 pp. Their source (neglected content (i)–(iii) of §2, or the finite box itself) is **[OQ]**.
- **[DER]** Premises: §2 (the condition is exact for the point-pair field and the origin condition is not, with an $O((R/2L)^2)$ coefficient error), and the drift reduction above. Conclusion: on these grids the origin-centred condition is the dominant source of the stage-2a box drift of $X_2$ and $X_3$. This answers OQ2 / B6C-17 / B6D-10 within the N3 scope. It does not make either condition "correct".

### 8.5 Other observations (descriptive; no pre-registered verdict)

- **[NUM]** Under the two-centre condition, $X_1=F_{\rm corr}/F_N$ is 0.9966–0.9978 at $R_0$ = 30 and 36 on all six grids. The B6c post-hoc box-limit value (B6c B2 / OQ4: 0.997–0.998) lies in the same range. This is a coincidence of numbers on these grids, not an extrapolation. It is **not** used to prefer the two-centre condition (task assumption 2). B6C-19 remains open for a proper $(L,h)$ extrapolation.
- **[NUM]** The cells behind the stage-2a box-ladder failures (B6D-05, B6D-06) at G_r52, $R_0=36$ become −0.240% ($X_1$), −0.303% ($X_2$) and +0.040% ($X_3$). The B6c tests (a3), (b) and (c) were **not** re-scored here, because they are not in this pre-registration. Whether the F1/test-(a) failure is an artefact of the origin condition is suggested by these values, but it is not a pre-registered verdict. It is **[OQ]**.
- **[NUM]** On G_r52 at $R_0=24$ (box-ladder grid, not binding), $X_3-1=1.9312\%$, which also exceeds 1.9%.
- **[NUM]** The h-trend of $X_1$ and $X_2$ is weak (≤0.016 pp across $h$). The fitted order of $X_2$ is inadmissible at every $R_0$ under both conditions (`posthoc.txt`). This does not bear on B6C-07, whose criterion concerns $F_{\rm corr}$ and the energies, not the ratios.

## 9. Negative results, deviations and open points

- **Negative result [NUM]:** the B6C-12 bound $\lvert D_1/F_{\rm corr}-1\rvert\le1.9\%$ fails under the two-centre exterior condition at $R_0=24$ on G_h16 and G_ref. Scope: this configuration, these grids, this solver.
- **Negative result [NUM]:** the stage-2a margins (0.065 / 0.011 / 0.008 pp) are 1–2 orders of magnitude smaller than the change caused by the exterior-condition choice (0.13–1.85 pp). The B6C-12 numbers are conditional on the origin-centred condition.
- **Deviations:**
  - (1) The first build attempt used an unpatched copy (a shell heredoc failed). It was replaced before any solver run, and nothing was run with it.
  - (2) A smoke `bccheck` ran before the driver's control phase (§5).
  - (3) After the analysis, `run_stage2b.py sums` was extended to hash `posthoc.txt` and `posthoc.py`.
  - (4) A display-only fix was made after the first analysis. The S11 reproduction check showed that one `summary.txt` line printed the Q1 cell-count dictionary in hash-randomised order (`HOLDS`/`EXCEEDED` swapped between runs). The keys are now sorted. `verdict.csv` and `drift.csv` were byte-identical before and after the fix. `summary.txt` was regenerated from the committed CSVs, and three independent re-runs of `analyze` now reproduce all three files byte for byte (S11).

  No other code changed after the first solve. The solver copy was not changed after the gate.
- **[OQ]** The sizes of the neglected exterior content (induced multipoles, overlap, ψ tail) at the faces, and the cause of the residual 0.015–0.070 pp $L_\rho$ drift.
- **[OQ]** A bound on the algebraic error of the converged solves (unchanged from B6D-11). It matters for the 0.0015 pp excess at G_ref.
- **[OQ]** Does the $X_3$ excess at $R_0=24$ persist under a joint $(L,h)$ extrapolation, and with a tighter tolerance? Post hoc, it grows with $h$-refinement (§8.2).
- **[OQ]** Re-scoring the B6c tests (a)–(c) and F1 under the two-centre condition needs its own pre-registration.
- **[OQ]** Other admissible exterior treatments (for example a far-field multipole matching condition, or a much larger box) were not tested. They might give values different from both conditions.

## 10. Proposed register text (text only; `publication/2026-12/CLAIMS_REGISTER.md` is not edited)

- **B6C-12** (CONDITIONAL_CONSTRUCTION). Proposal: **qualify.** Add "with the origin-centred Robin exterior condition for σ" to the conditioning clause. Add: "B6d stage 2b: the bounds are boundary-sensitive. With a two-centre Robin condition (exact for $1-C/r_A-C/r_B$), every binding cell shifts by 0.13–1.85 pp, far above the stage-2a margins. $\lvert F_{\rm corr}/F_N-1\rvert\le0.434\%$ and $\lvert F_{\rm raw}/F_{\rm mono,trunc}-1\rvert\le0.458\%$ hold, but $\lvert D_1/F_{\rm corr}-1\rvert$ reaches 1.926% (G_h16) and 1.902% (G_ref) at $R_0=24$, exceeding 1.9%." Basis: [NUM], `data/lab/b6d/stage2b/verdict.csv`.
- **B6C-07** (HYPOTHESIS): **not affected.** Stage 2b does not test it.
- **B6C-15, B6C-16, B6C-18:** **not affected** (solver error, cap effect, short-range offset decomposition).
- **B6C-17** (OPEN_QUESTION, two-centre condition and box drift). Proposal: **answered on these grids, as a NUMERICAL_OBSERVATION.** The two-centre condition reduces the $L_\rho$ and $L_z$ spans of $X_2$ and $X_3$ by factors of 12–56 (pre-registered B3 SUPPORTED, 12/12 REDUCED). It does not remove them: 0.015–0.070 pp remain across $L_\rho$.
- **B6C-19** (OPEN_QUESTION, box limit of $F_{\rm corr}/F_N$): **still open.** Add: "under the two-centre condition $F_{\rm corr}/F_N$ = 0.9966–0.9978 at $R_0$ = 30, 36 on all six grids; no $(L,h)$ extrapolation was made".
- **B6D-04** (stage 2a, bounds HOLD): add "with the origin-centred exterior condition; see B6D stage 2b for the two-centre condition".
- **B6D-05, B6D-06:** add a note that under the two-centre condition the G_r52, $R_0=36$ values are −0.240 / −0.303 / +0.040%. The B6c tests were not re-scored (open).
- **B6D-10** (OPEN_QUESTION): **answered.** The bounds are boundary-sensitive. $B_1$ and $B_2$ hold, and $B_3$ fails at $R_0=24$ under the two-centre condition.
- **New entries (proposed):**
  - B6D-13 [NUM]: the Q1 verdicts above.
  - B6D-14 [NUM]: Q3, boundary-sensitive for all three ratios.
  - B6D-15 [NUM]: Q2, B3 SUPPORTED.
  - B6D-16 [DER]: the exactness and reduction of the two-centre coefficient (§2).
  - B6D-17 [OQ]: the residual drift and the size of the neglected exterior content.

  Status: UNREVIEWED until reviewed. The D1 rule caps this at REVIEWED-SAME-PROVIDER without a cross-provider review.

## 11. Exact commands

Run from the repository root, with `LAB_SCRATCH=data/lab/scratch` (absolute) and `TMPDIR` inside it.

- S1 `python3 -I sim/lab/b6d/stage2b/run_stage2b.py build`
- S2 `python3 -I sim/lab/b6d/stage2b/run_stage2b.py gate`
- S3 `python3 -I sim/lab/b6d/stage2b/run_stage2b.py control`
- S4 `python3 -I sim/lab/b6d/stage2b/run_stage2b.py pilot`
- S5 `B6D2B_INVOCATION_LEFT_MIN=<min left> python3 -I sim/lab/b6d/stage2b/run_stage2b.py ladder <G>` for G_ref, G_h32, G_r80, G_r52, G_z60, G_h16
- S6 `python3 -I sim/lab/b6d/stage2b/run_stage2b.py collect`
- S7 `ladder.csv` and `timing.csv`, written by S5/S6
- S8 `python3 -I sim/lab/b6d/stage2b/run_stage2b.py analyze`
- S9 `python3 -I sim/lab/b6d/stage2b/posthoc.py`
- S10 `python3 -I sim/lab/b6d/stage2b/run_stage2b.py sums`
- S11 Byte-reproduction of the verdicts from the committed CSVs: `B6D2B_OUT=<scratch copy of data/lab/b6d/stage2b> python3 -I sim/lab/b6d/stage2b/run_stage2b.py analyze`, then `cmp` against the committed `summary.txt`, `verdict.csv` and `drift.csv`
- S12 Repository checks, run in a scratch rsync copy: `make verify`, `make replay-check`, `make stage0-verify`. Summary lines are given in the structured result.

## 12. Model assumptions register — B6d stage 2b (this report, `sim/lab/b6d/stage2b/`)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Two coupled fields $(\sigma,\psi)$ of M-FLS; massless σ with $\sigma(\infty)=1$ | `IMPOSED` (inherited model premise) | B6c PLAN §2; `docs/Faza_A_B…` via neutrality §4.1 |
| Mathematical model | Static σ equation $\nabla^2\sigma=2\lvert\psi\rvert^2\sigma$ with ψ fixed to the in-phase constrained adiabatic S1+S1 superposition; only σ relaxed | `IMPOSED` (ansatz) | PREREG_STAGE2 §6; `e7_two_body_b6d.cpp` |
| Discretization | Axisymmetric cell-centred FD in ρ, nodal in z; $h\in\{0.32,0.25,0.16\}$ | `COMPUTATIONAL` | PREREG_STAGE2B §3 |
| Regulator / cutoff | Finite box $L_\rho\in\{52,64,80\}$, $L_z\in\{60,80\}$; analytic two-monopole tail beyond $L_r$ in $F_{\rm corr}$ | `COMPUTATIONAL` | as above |
| Boundary conditions | Exterior Robin condition for σ: origin-centred (stage 2a) **vs** two-centre (this stage). Neither is physical; the result measures the sensitivity | `COMPUTATIONAL` (choice under test) | §2 |
| Other numerical choices | Red-black SOR, stopping rule max-update $<10^{-11}$; algebraic error unbounded | `COMPUTATIONAL` | B6D-09, B6D-11 |
| Excitation ladder X0–X5 | X0: spherical S1 profiles superposed; axisymmetric reduction · X1: S1 existence ESTABLISHED under ansatz (neutrality §4.1) · X2: NOT ESTABLISHED (ψ not relaxed) · X3–X5: NOT APPLICABLE / NOT ESTABLISHED here | mixed | neutrality §4.1 |
| Geometric facets | dimensionality 3 (axisymmetric) `IMPOSED` · background flat `IMPOSED` · topology trivial `IMPOSED` · effective metric: not addressed | `IMPOSED` | — |
| Result type | Numerical sensitivity control of a conditional construction (B6C-12) | | |
| Scope sentence (N3) | "This result holds for the in-phase S1+S1 constrained adiabatic superposition of M-FLS with only σ relaxed, under the two compared exterior conditions, on these six grids and this SOR solver at the $10^{-11}$ stopping rule." | | |

## References

- No external literature is used. The boundary-condition derivation is elementary potential theory: the harmonicity of $1/r$ away from its pole and the chain rule. It is given in full in §2 and is checked numerically by the control (§5). No novelty is claimed.
- Internal references: `research/track-b/B6c-two-body-force-convergence/REPORT.md` (B3 at line 180, OQ2 at line 265, OQ4 at line 267); `research/track-b/B6d-two-body-solver-control/REPORT_STAGE2.md`; `publication/2026-12/CLAIMS_REGISTER.md` (B6C-12 line 298, B6C-17 line 303, B6D-04 line 389, B6D-10 line 395).
