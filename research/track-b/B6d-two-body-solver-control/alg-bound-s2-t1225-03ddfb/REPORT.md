# B6d algebraic-error closure, stage 2: certified residual/adjoint bounds for S4, S3 and S2

Task t1225-03ddfb. Author: Claude (research author), revision 1 (it answers review r1 findings F1–F4; see §7, D7–D10). The verdicts are unchanged from revision 0. The published numbers changed in their last digits, because every published endpoint and bound is now rounded outward.
Preregistration: [`PREREG.md`](PREREG.md), SHA-256 `7090c3f3…94e4f3`, sealed 2026-12-25T08:33:29Z. The first bound evaluation started at 08:33:46Z (`data/lab/b6d/alg_bound_s2-t1225-03ddfb/runs.json`). The hash was re-checked unchanged at the end (§9).
Tool and exact commands: [`sim/lab/b6d/alg_bound_s2_t1225-03ddfb/README.md`](../../../../sim/lab/b6d/alg_bound_s2_t1225-03ddfb/README.md). Data: `data/lab/b6d/alg_bound_s2-t1225-03ddfb/`.

## 0. Result

| cell | quantity (grid, R0=36, origin-centred rows) | committed | margin (pp, rounded down) | certified $B_k$ (pp, rounded up) | certified enclosure of the quantity (lower end rounded down, upper end rounded up) | preregistered verdict |
|---|---|---|---|---|---|---|
| S4 | $100(X_1-1)$, G_r52, needs > 2 % | 2.00649 % | 6.490025951e-3 | 4.494302e-4 | [2.0060619631, 2.0069394562] % | **BOUND-BELOW-MARGIN** |
| S3 | $100\lvert X_3-1\rvert$, G_h32, needs < 1.9 % | 1.8918307 % | 8.169331939e-3 | (3.203089e-4; not a verdict) | ([1.8915246672, 1.8921509770] %; not a verdict) | **NOT-CERTIFIED** (reproduction rule, D2) |
| S2 | $100(X_2-1)$, G_h32, needs < 1.1 % | 1.0891861 % | 1.081385678e-2 | 3.636080e-4 | [1.0888342660, 1.0895497512] % | **BOUND-BELOW-MARGIN** |

All certificate arithmetic is exact rational arithmetic (D7). The inputs are the serialized tool outputs, each widened by half a unit in its last printed digit, and π enters through the enclosure $[3.14159265358979323846,\ 3.14159265358979323847]$. Every table entry above is copied from `bounds.csv`, whose columns are rounded in the stated directions. The previous revision's rounded-to-nearest entries (for example 2.0060620 and 1.0888343) moved inward. They are superseded here.

[NUMERICAL_OBSERVATION from the DERIVATION of §3. Command: `python3 -I sim/lab/b6d/alg_bound_s2_t1225-03ddfb/run_algb2.py data/lab/b6d/alg_bound_s2-t1225-03ddfb/raw data/lab/b6d/alg_bound_s2-t1225-03ddfb` → `bounds.csv`.]

- **S4 and S2.** Every premise and every positive control passes, every negative control is rejected, and every committed string these cells use is reproduced bit for bit. The certified bound is 14× (S4) and 30× (S2) below the margin. The algebraic error of the stopped SOR iterates therefore does not change these two finite-grid verdicts. [N3: only for the named discrete σ systems; see §10.]
- **S3 is NOT-CERTIFIED under the sealed rule (PREREG §6).** One preregistered reproduction string failed to match: the σ-independent $Q_{tot}$ at G_h32, R=37, came out as `6.019726284162910e+01` against the committed `6.019726284162908e+01`. Every σ̂-dependent string (E_tot, F_ext, F_raw, n, max_update, res_max) matched at all three S3 solves. The diagnostic in D2 shows the cause: the tool's separately compiled copy of the $Q_{tot}$ line contracts to FMA differently, while the solver's own observable block prints the committed string. The effect on $X_3$ is 1.1e-11 pp. These facts are a disclosed post-hoc diagnosis. They do **not** change the preregistered verdict. S3 stays undecided by this route until a follow-up decides it under a rule fixed in advance. NOT-CERTIFIED is not evidence that the S3 verdict is wrong.
- S1 (G_h16) is out of scope here and remains open work (§11).

## 1. Question, success and failure conditions (fixed in PREREG before computing)

For each cell, bound $\lvert 100(X_k(\hat\sigma)_{\rm fl}-1)-100(X_k(\sigma^*)-1)\rvert\le B_k$. Here $\sigma^*$ solves the discrete system $A\sigma=b$ that the committed stage-2a solver iterates on, $\hat\sigma$ is the stopped iterate (max-update < 1e-11), and $X_k(\hat\sigma)_{\rm fl}$ is the committed floating-point estimator. The bound has two parts, $B_k=B^{\rm alg}_k+B^{\rm eval}_k$ (algebraic error plus floating-point evaluation of the functionals). The verdict rules are in PREREG §6: NOT-RUN (operational) / NOT-CERTIFIED / BOUND-BELOW-MARGIN / BOUND-EXCEEDS-MARGIN.

## 2. Which solver produced the stage-2a rows

`sim/lab/b6d/stage2/run_stage2.py:72` sets `SRC = "sim/lab/b6d/e7_two_body_b6d.cpp"` and builds it in `cmd_build`. `REPORT_STAGE2.md:219` and `PREREG_STAGE2.md:5` record that the binary was built from this unchanged source, SHA-256 `2f876b86…b4a4`. I re-hashed it here and got the full hash `2f876b865049b993cee92ae9d850b0e8b1166885ff6dd5d979a71a28b558b4a4`, which matches. Its σ routine has only the origin-centred exterior rows, inline in `solve_sigma_elliptic` (lines 295–305). The stage-2b copy `stage2b/e7_two_body_b6d_bc2.cpp`, used in stage 1, differs from it only in the exterior coefficient functions and the `bc=` option (`diff`). In mode 0 that copy reproduces these expressions, but it is not the source that produced the stage-2a rows. So the tool includes `e7_two_body_b6d.cpp`, and its assembly copies the inline origin-centred expressions verbatim. [ESTABLISHED from the repository records cited.] The bit-for-bit reproduction in §5 confirms the choice. [NUMERICAL_OBSERVATION]

## 3. Derivation

**Discrete system** (read from the code; MODEL_ASSUMPTION scope). It is the same as in stage 1 (stage-1 REPORT §2), except for the exterior rows.
- Lateral rows, $i=N_r-1$, $1\le j\le N_z-2$: $(1+\alpha_j)\sigma_{N_r-1,j}-\sigma_{N_r-2,j}=\alpha_j$, with $\alpha_j=h\,(1/R_j)(\rho_b/R_j)$ and $R_j=\mathrm{hypot}(\rho_b,z_j)$.
- Axial rows, $j\in\{0,N_z-1\}$, all $i$: $(1+a_i)\sigma_{i,j}-\sigma_{i,j\pm1}=a_i$, with $a_i=h\,(1/R)(\lvert z_{\rm face}\rvert/R)$.
- Corners are overwritten by the axial loop.
- All $\alpha,a>0$. The off-diagonal entries are $-1$, $-c_p$, $-c_m\le0$.

**Premises.**
- (P1) $A$ is a Z-matrix with positive diagonal (checked on every row; §4).
- (P2) There is a certified barrier $v>0$ with $Av\ge\bar r\ge|A\hat\sigma-b|$ (rigorous γ_n allowances, as in stage 1 §3.4).
- (P3) The functional identities below (exact algebra; checked by GRADCHECK, §6).
- (P4) The IEEE double rounding model, with or without FMA (Higham 2002, §2.2 and Lemma 3.1; **not retrieved in this session**).

Lemma 1, Corollary 2 and Proposition 3 of stage 1 (`alg-bound-t1224-4a0c60/REPORT.md` §3) are re-used without re-proof. Their premises P1–P2 are re-checked on each of the five new matrices. [DERIVATION, inherited]

**New functionals: affine or quadratic, and the exact quadratic part $q$.** Write $e=\hat\sigma-\sigma$ and $J(\hat\sigma)-J(\sigma)=\nabla J(\hat\sigma)^\top e-q(e)$ (stage-1 P3).

| functional | system(s) | dependence on σ | exact $q(e)$ | bound on $\lvert q\rvert$ for $\lvert e\rvert\le v$ |
|---|---|---|---|---|
| $E_{tot}$ (two-body, R=35, 37) and $E_1=E_{tot}$ (single0) | own matrix each | **affine**, since $\sigma^2\lvert\psi\rvert^2+(1-\sigma)\lvert\psi\rvert^2\sigma=\sigma\lvert\psi\rvert^2$; $\nabla E=\lvert\psi\rvert^2dV$ on the interior nodes | $0$ | $0$ |
| $F_{raw}$ (R=36) | two-body R=36 | **quadratic** through the midplane row $j_{mid}$ | $\sum_i dS_i[\tfrac12(D_ze)_i^2-\tfrac12(D_re)_i^2-\lvert\psi\rvert^2_ie_i^2]$ | $\bar q(v)=\sum dS_i[\tfrac12\bar\delta_{z,i}^2+\tfrac12\bar\delta_{r,i}^2+\lvert\psi\rvert^2_iv_i^2](1+\gamma_{2N_r+20})$ |
| $F_{ext}=F_{c}=F_{raw}+c(R,L_r,C)$ | idem | quadratic; $c$ is σ-independent | same as $F_{raw}$ | same |
| $F_N=-E_1^2/(4\pi R_0^2)$ | single0 | **quadratic in σ₁** through the affine $E_1$ | with $\Delta=E_1^*-\hat E_1$: $F_N(E_1^*)-F_N(\hat E_1)=-(2\hat E_1\Delta+\Delta^2)/(4\pi R_0^2)$ | handled exactly: $E\mapsto F_N(E)$ is monotone on $E>0$, so $F_N^*\in[-E_+^2,-E_-^2]/(4\pi R_0^2)$ for $E_1^*\in[E_-,E_+]$ |
| $F_{mono}=\mathrm{tail}(R_0,0,C)-\mathrm{tail}(R_0,L_r,C)$ | none | σ-independent | — | — |
| $D_1=-(EQ(R_0{+}1)-EQ(R_0{-}1))/2$ | R=35, 37 | **affine** in $(E_{35},E_{37})$; $E_1$ cancels; $Q_{tot},Q_1,\omega,C$ are σ-independent | $0$ | $0$ |

[DERIVATION from the code of `measure_mfls_ckpt` (`e7_two_body_b6d.cpp` lines 544–599) and `run_stage2.py:684–789`; premises P3 and the σ-independence of ψ (ψ frozen).]

For each solve and functional, Proposition 3 gives the enclosure $J(\sigma^*)\in[\hat J-\eta_J-\rho_J,\ \hat J-\eta_J+\rho_J]$. $F_{raw}$ and $F_{ext}$ share the gradient and $q$, so they share η and ρ.

**Proposition 5 (ratio and box-corner propagation; DERIVATION).**
- *Premise:* each enclosure is a valid interval for its own linear system. The systems at R=35, 36, 37 and single0 are separate matrices with separate barriers, so the Cartesian product of the intervals contains the true tuple. No correlation assumption is needed.
- *Argument:* on a box whose denominator interval excludes 0, $(a,b)\mapsto a/b$ is monotone in each argument, because $\partial_a=1/b$ and $\partial_b=-a/b^2$ each have constant sign when $a$ and $b$ do not change sign. $D_1$ is affine in $(E_{35},E_{37})$, and $F_N$ is monotone in $E_1>0$. So the extrema of $X_1=F_c/F_N$, $X_2=F_{raw}/F_{mono}$ and $X_3=D_1/F_c$ over the box are attained at the box corners.
- *Result:* $B^{\rm alg}_k=100\max_{\rm corners}\lvert X_k-\hat X_k\rvert$.
- *Check of the premise:* the code (`run_algb2.py`, `cell_x`) asserts the following on the **total** boxes. For S4, the $F_c$ box has a fixed sign and the $E_1$ box is positive, so $F_N<0$ throughout. For S2, the $F_{raw}$ box has a fixed sign and $F_{mono}\ne0$. For S3, the $F_c$ box has a fixed sign, and the enclosure of $100(X_3-1)$ is negative, so $\lvert X_3-1\rvert=1-X_3$ on the box. The relative box widths are small (for example the $F_c$ half-width is 1.73e-7 against $\lvert F_c\rvert=0.040$), but the code does not assert any width; revision 0 wrongly said that it did (review F4). The validity of Proposition 5 needs only the sign assertions. π enters $X_1$ (as $\propto\pi$) and $X_2$ (as $\propto1/\pi$) monotonically, so its enclosure is a further box dimension.

**Evaluation rounding and serialization (DERIVATION, conservative counting; revision 1 makes it exact rational, D7).** For each solve and functional, the total half-width about the centre $c_J=J_s-\eta_s$ is
$$r^{\rm tot}_J=\underbrace{(\rho_s+\tfrac12\mathrm{ulp}_{10}(\rho_s))}_{r^{\rm alg}_J}+\underbrace{\varepsilon_J}_{\text{evaluation}}+\tfrac12\mathrm{ulp}_{10}(J_s)+\tfrac12\mathrm{ulp}_{10}(\eta_s).$$
Here $x_s$ is the decimal string printed by the tool or committed in `ladder.csv`, and $\tfrac12\mathrm{ulp}_{10}(x_s)$ is half a unit in its last printed digit. Because C `printf` rounds to nearest, $\lvert x_s-x_{\rm double}\rvert\le\tfrac12\mathrm{ulp}_{10}(x_s)$, and this holds whatever the format (`%.6e` for ρ, `%.17e` for η, `%.15e` for Ĵ). The evaluation term is:
- $\varepsilon_E=\gamma_{N+24}\,(E_{{\rm abs},s}+\tfrac12\mathrm{ulp}_{10})/(1-\gamma_{N+2})$. Each summand has at most about 10 rounded operations, and there are 4 recursive accumulators of length below $N$. The factor $1/(1-\gamma_{N+2})$ covers the fact that the printed $E_{\rm abs}$ is itself a rounded sum of absolute values.
- $\varepsilon_F=\gamma_{N_r+48}\,(F_{{\rm abs},s}+\tfrac12\mathrm{ulp}_{10})/(1-\gamma_{N+2})$, plus $20u(\lvert F_{ext}-F_{raw}\rvert+\text{serialization})$ for the $F_{ext}$ offset.

The box corners, $X_k$ at each corner, the margins and $B_k=100\max_{\rm corners}\lvert X_k-\hat X_k\rvert+100\cdot64u\lvert\hat X_k\rvert$ are all evaluated in `fractions.Fraction`. Here $\hat X_k$ is the IEEE double that the estimator code produces from the committed strings, taken as an exact rational. The σ-independent constants ($\omega$, $C$, $L_r$, $Q$, $E_1$ of G_h32) are the doubles that `run_stage2.py` consumed, which define the estimator. The PREREG §5 term $64u\lvert\hat X\rvert$ is kept, although exact arithmetic makes it redundant. Revision 0's extra S3 cancellation allowance (D3) is no longer needed, because no floating-point operation remains in the propagation. Publication rounds lower endpoints and margins down, and upper endpoints and bounds up (`sci`/`fix` in `run_algb2.py`). The result is $B^{\rm eval}_k\le1.4\times10^{-6}$ pp in every cell.

Sanity check against review F1: the reviewer widened every serialized radius by half a decimal unit and obtained S4 4.494302e-4 pp and S2 3.636079e-4 pp. The present exact computation gives 4.494302e-4 and 3.636080e-4 (rounded up). [NUMERICAL_OBSERVATION]

**GRADCHECK allowance (DERIVATION; revision 1, D8).** The tool now applies $d=\mathrm{fl}(\hat\sigma+d_0)-\hat\sigma$, which is exact by Sterbenz's lemma because $\hat\sigma\ge0.37\gg\lvert d_0\rvert$. It tests $\lvert(J(\hat\sigma+d)-J(\hat\sigma))_{\rm fl}-(g^\top d+q(d))_{\rm fl}\rvert\le a_J$, where
$$a_J=\big[\gamma_{\rm eval}(J_{\rm abs}(\hat\sigma)+J_{\rm abs}(\hat\sigma+d))/(1-\gamma_{N+2})+u\lvert\Delta J\rvert+\textstyle\sum g^{\rm b}_k\lvert d_k\rvert(1+\gamma_{N+2})+\gamma_{N+2}\sum\lvert g_kd_k\rvert(1+\gamma_{N+2})+\gamma_{2N_r+40}q_{\rm abs}+2u(\lvert g^\top d\rvert+\lvert q\rvert)\big](1+8u)$$
and $q=0$ for $E$. This allowance is derived from the same rounding model as the certificate. It is not a tuned tolerance and was not fitted to the outcomes. The identity is exact in real arithmetic, so a failure would mean the gradient or $q$ is wrong. The control "linear only" (with $q$ dropped) must fail the same allowance for $F$.

## 4. Premise checks (`premise_checks.csv`; NUMERICAL_OBSERVATION)

| solve | rows | unset / off-diag > 0 / diag ≤ 0 | barrier slack_min (> 0) | $v_{\min}$ / $v_{\max}$ | $\lVert A^{-1}\rVert_\infty\in$ | σ̂ range |
|---|---|---|---|---|---|---|
| G_r52 single0 | 133 328 | 0 / 0 / 0 | 9.70e-15 | 6.13e-7 / 1.46e-6 | [3.18e4, 4.08e4] | [0.398, 0.979] |
| G_r52 two 36 | 133 328 | 0 / 0 / 0 | 2.28e-13 | 5.83e-7 / 1.37e-6 | [2.95e4, 3.85e4] | [0.376, 0.955] |
| G_h32 two 35 | 100 200 | 0 / 0 / 0 | 1.73e-13 | 4.90e-7 / 1.11e-6 | [2.33e4, 3.12e4] | [0.375, 0.959] |
| G_h32 two 36 | 100 200 | 0 / 0 / 0 | 1.72e-13 | 4.92e-7 / 1.11e-6 | [2.33e4, 3.12e4] | [0.376, 0.959] |
| G_h32 two 37 | 100 200 | 0 / 0 / 0 | 1.71e-13 | 4.93e-7 / 1.11e-6 | [2.32e4, 3.12e4] | [0.377, 0.959] |

The origin-condition exterior rows are Z-matrix rows with positive diagonal (as expected from $\alpha,a>0$), and a barrier is certified for every matrix. The single0 barrier slack (9.7e-15) is small but positive, and it is computed with explicit rounding allowances. The minimum computed row sum is −4.4e-16, which is rounding. Diagonal dominance is not a premise of Lemma 1.

## 5. Reproduction (`repro.csv`)

- 50 field comparisons in total (10 fields × 5 solves; committed strings from `data/lab/b6d/stage2/ladder.csv` lines 43, 59, 37, 39, 41). 49 match bit for bit.
- The fields are E_tot, F_ext, F_raw, Q_tot, n, max_update, res_max, Lr, S1_omega and S1_C_1d.
- The single mismatch is Q_tot at G_h32 R=37 (D2).
- The derived estimator strings match at their printed precision. Since revision 1 (review F3) the combiner checks each cell against both rows, and the margin separately (rows `S4`/`S3`/`S2` in `repro.csv`):
  - **signed** $100(X-1)$ against the cell row: 2.00649 (`verdict.csv:72`), **−1.8918307** (`:29`), 1.0891861 (`:28`);
  - the quantity against the bound/F1 row: 2.00649 (`:195`), 1.8918307 $=100\lvert X_3-1\rvert$ (`:123`), 1.0891861 (`:110`);
  - the **margin** against the committed margin at its stated precision: S3 0.0081693319 (`:123`, column `margin_pp`) and S2 0.010813857 (`:110`). For S4 there is no committed margin column, so the recomputed margin is checked to lie within half a unit of the last digit of $2.00649-2$.

  All nine comparisons match. Any mismatch would make the cell NOT-CERTIFIED.

## 6. Controls (`controls.csv`)

- **(i) Assembly.** The tool's interior residual divided by $h^2$ agrees with the solver's `residual_sigma` to within 1.4e-16–2.5e-15, against allowances of 7.5e-14–1.25e-13. The boundary residuals are ≤ 1.2e-16. PASS on all 5 solves.
- **(ii) Manufactured solutions.** Three perturbations were tested: smooth 1e-7, random 1e-9 and localised 1e-6. In all 15 (case, solve) combinations the certified $v$ bounds the exact error componentwise ($\max|e|/v\le0.044$). PASS.
- **(ii-DWR).** The decisive bound $|J(\sigma_m+\delta)-J(\sigma_m)-\eta_J|\le\rho_J+\mathrm{err}_J$ holds for E_tot, F_ext and F_raw in all 45 (case, solve, functional) combinations. PASS. In the localised case, $dF-\eta_F$ equals the computed $q(\delta)=-3.299\times10^{-11}$ (or $-3.409\times10^{-11}$ for single0) to all printed digits. This supports the sign of the linear term and the form of the quadratic term.
- **(iii) Negative controls.**
  - Rejected on every solve: (a) the barrier shifted by $-\tfrac12\max v$ (min slack −7.9e-9 to −1.04e-8); (b) the understated $\lVert A^{-1}\rVert_\infty\le\tfrac12$LB; (c) the half barrier (min slack ≈ −1.5e-11).
  - (d) Sign flip: it is discriminating only for E_tot in case 0 (and for single0 E_tot in case 2), and it is rejected in all 6 of those combinations.
  - In the other 39 combinations, $\bar q$ or $\epsilon_\eta$ dominates ρ, so the sign flip is **not discriminating**. This is a stated limitation, not a pass, as in stage 1. The dropped-$\bar q$ control flag is 0 (not discriminating) in every combination, so it is not counted.
- **Evidence completeness (revision 1, F2; gating).** Before any certificate, the combiner requires the following, and anything else fails closed:
  - every mandatory record exactly once in each solve file: REPRO, EVAL, SIGMA_RANGE, PREMISE, ASSEMBLY, both barriers, the three negative controls, both ADJOINT and DWR lines, the 3 MMS cases, the 9 (case × E_tot/F_ext/F_raw) MMS_DWR records, and WALL;
  - in each GRADCHECK file: REPRO and EVAL once, and the two amplitudes once each;
  - no unexpected record;
  - the GRADCHECK REPRO line identical to the main run's.

  A missing WALL line (crash or timeout) or a missing file gives NOT-RUN (operational). Any other incompleteness gives NOT-CERTIFIED. All five solve files and all three GRADCHECK files are complete (PASS).
- **GRADCHECK (revision 1: gating, with the derived allowance of §3/D8).** Each record is PASS or FAIL. GRADCHECK files were regenerated with tool revision 2 at 09:02–09:03Z (`raw/stamps.txt`). Their REPRO/EVAL lines are byte-identical to revision 0.
  - E_tot: dev ≤ 4.14e-13 against allowances ≥ 7.5e-10, at amplitudes 1e-4 and 1e-6, for all 3 solves. PASS.
  - F_ext and F_raw (two-body R=36 on both grids): dev ≤ 4.1e-17 against allowances ≥ 1.84e-15. $\lvert q\rvert\le\bar q$ holds. PASS. The negative control, linear-only with $q$ dropped, is rejected by the same allowance in all 4 two-body records. (For single0, F is not used by any estimator, so its F records are labelled INFO; they also satisfy their allowance.)
  - $F_N$: the identity $-(E+d)^2+E^2=-(2Ed+d^2)$ holds in exact rational arithmetic. PASS.
  - Ratios: 300 random points in each total box lie inside the corner hull. PASS. (The count was 2000 in revision 0. The corners are now exact rationals, which makes each point more expensive. The test is a check, not a premise: monotonicity is the derivation of Proposition 5.)
- **Combiner regression control (revision 1, F2).** `regress_combiner.py` applies 15 corruptions to copies of the raw evidence in scratch and checks that every affected cell is not certified. The corruptions include: deleting all MMS_DWR F_raw records (the reviewer's case), deleting single MMS/MMS_DWR/NEG records, a duplicated DWR line with a smaller ρ, an unexpected record, explicit `pass=0`/`q_le_qbar=0`/`passFraw=0`/`passE=0`, a deleted GRADCHECK record or file, a deleted WALL line, a Z-matrix failure and a negative barrier slack. All 15 were rejected, and the baseline reproduces the verdicts: `raw/combiner_regression.txt`, `SUMMARY,15 mutations + baseline,0 failures`. [NUMERICAL_OBSERVATION]
- **(iv) Proxy consistency (never used as the bound).** $B_k$ is below the committed cap-5000-to-converged change $|\Delta|$: S4 4.5e-4 < 1.33e-2, S3 3.2e-4 < 3.03e-2, S2 3.6e-4 < 2.66e-3 (`verdict.csv:72,29,28`). The certified componentwise error bound $\max v\approx1.1$–$1.46\times10^{-6}$ is about 45× the solver's geometric-tail `sigma_err_est` (2.4–3.2e-8). The bound is conservative relative to that estimate, as expected. CONSISTENT.

**DWR terms** (raw files `raw/*.txt`):

| solve | $\eta_E$ | $\rho_E$ | $\eta_F$ | $\rho_F$ (≈ $\bar q(v)$) | crude $\lvert g_F\rvert^\top v+\bar q$ |
|---|---|---|---|---|---|
| r52 single0 | 4.205e-7 | 3.45e-9 | — | — | — |
| r52 two 36 | — | — | 2.88e-9 | 1.73e-7 | 1.37e-6 |
| h32 two 35 | 7.169e-7 | 5.42e-9 | — | — | — |
| h32 two 36 | — | — | 1.99e-9 | 1.21e-7 | 1.16e-6 |
| h32 two 37 | 7.187e-7 | 5.42e-9 | — | — | — |

In all three cells the bound is dominated by the conservative quadratic term $\bar q(v)$ of $F_c$ or $F_{raw}$, at a relative 3–4e-6. With the no-adjoint (crude) $F$ bound, $B$ would be about 8× larger. That would still be below the S4 and S2 margins, but only by factors of about 1.8 (S4) and 3 (S2).

## 7. Deviations and disclosures

- **D1 (operational, no computation).** The first launch at 08:33:39Z (after the seal) passed the job string unsplit under zsh. Both processes exited with status 2 at the argument check, before any computation. I relaunched under bash at 08:33:46Z. See `runs.json`.
- **D2 (S3 reproduction mismatch; decisive for S3).** PREREG §7 lists Q_tot among the compared strings, and §6 makes any mismatch NOT-CERTIFIED. At G_h32 R=37 the tool's Q_tot is `…162910e+01` and the committed one is `…162908e+01`. The non-preregistered diagnostic `qdiag.cpp` (output `raw/qdiag.txt`) gives three facts. First, the **unmodified solver's own** observable block (`run_one`, cap 1) prints the committed `…162908e+01`. Second, a separately compiled copy of the Q_tot line prints `…162910e+01`. Third, the same copy with the products forced through `volatile` (no FMA contraction) prints `…162908e+01`. [NUMERICAL_OBSERVATION] So the mismatch comes from FMA contraction in the certificate tool's copy of a σ-independent, ψ-only sum, not from the stopped iterate. That is a HYPOTHESIS well supported by the diagnostic, not a proof about the compiler. All σ̂-dependent strings matched. As a sensitivity figure, $X_3$ computed from the tool's Q strings differs by 1.1e-11 pp, and the bound with either string is 3.20e-4 pp. Under the sealed rule the verdict is nonetheless **NOT-CERTIFIED**. I did not change the rule after seeing the data.
- **D3 (combiner allowance enlarged after the first combiner run; no verdict change).** The first combiner run (08:40:24Z) used $64u|X|$ as the Python-arithmetic allowance for all cells, as PREREG §5 states. Inspection showed that this does not cover the cancellation in $EQ$ for S3, where $E\approx49$ but $D_1\approx-0.039$. I added the larger S3 term of §3. S3's $B_{tot}$ went from 3.203088e-4 to 3.203135e-4 pp. S4 and S2 are unchanged. This strengthens the bound. It is a change to the evaluation formula relative to the PREREG text and is disclosed here.
- **D4 (superseded in revision 1 by D8).** Revision 0 reported every C++ GRADCHECK record (E and F) as INFO, with no pass/fail flag. It also said wrongly that the F records had explicit outcomes (review F4). Only the scalar $F_N$ and ratio checks had them.
- **D5.** The derived committed estimator strings were compared with `%.8g` formatting of the reproduced value. That is the formatting that reproduces the committed `verdict.csv` digits. The PREREG said "at their printed precision".
- **D6.** For S3, the G_h32 single0 strings ($E_1$, $Q_1$, `ladder.csv:23`) were used as committed, without regeneration, as PREREG §4 fixed. $E_1$ cancels exactly in $D_1$, and since revision 1 the propagation is exact rational, so it has no floating-point role.

Revision 1 (answers to review r1; every change is disclosed, and none touches the sealed PREREG, any threshold or any frozen file):
- **D7 (F1: outward rounding preserved).** The combiner now does all certificate arithmetic in exact rational arithmetic. Each serialized input is widened by half a unit in its last printed digit; this encloses the `%.6e` rounding of ρ and the rounding of every other string. π is replaced by a rational enclosure. Publication is directed: lower endpoints and margins round down, upper endpoints and bounds round up. I did not regenerate the main solves for this. The serialization error is enclosed explicitly instead, which the review allows as an alternative to round-trip printing. So the committed raw main-solve outputs remain the evidence. The numerical changes from revision 0: S4 $B$ 4.494301e-4 → 4.494302e-4 pp, enclosure [2.0060619633, 2.0069394560] → [2.0060619631, 2.0069394562] %; S2 $B$ 3.636078e-4 → 3.636080e-4 pp, enclosure [1.0888342662, 1.0895497510] → [1.0888342660, 1.0895497512] %. Revision 0's §10 wording "at most 3.6e-4 pp" was an inward rounding. It now reads 3.636080e-4 pp (rounded up). No verdict changes.
- **D8 (F2: GRADCHECK made gating, with a derived allowance; tool change).** `algb2.cpp` changed **only inside the `ALGB_GRADCHECK` branch**, plus one comment. That branch now applies the exactly representable perturbation $d=\mathrm{fl}(\hat\sigma+d_0)-\hat\sigma$, prints the derived allowance of §3, and prints `passE`/`passF`/`passFraw` and the linear-only negative control. The three GRADCHECK runs were regenerated. As a check that the main path is untouched, the h32_two36 main solve was re-run with the revised tool. Its output is byte-identical to the committed `raw/h32_two36.txt` apart from the WALL timing line (scratch run, `cmp`). The other four main solves were not re-run; their code path is textually unchanged. GRADCHECK, completeness and the derived-string checks are now gating (fail closed). This is stricter than PREREG §6, which did not list GRADCHECK among the NOT-CERTIFIED conditions. It can only remove certificates, never add them.
- **D9 (F3: signed-estimator and margin checks).** See §5. The S3 NOT-CERTIFIED outcome is preserved. Its reason is still the Q_tot string of D2.
- **D10 (F4: reporting corrections).** §3 no longer claims a width assertion. D4 is corrected. §7a records the exact interpreter. The ratio-hull sample is now 300 points (§6).
- **D3 status.** Revision 0's enlarged S3 Python allowance is withdrawn, because exact arithmetic removes its reason. S3's diagnostic $B$ is now 3.203089e-4 pp, compared with 3.203135e-4 in revision 0 and 3.203088e-4 in the first combiner run. S3 is NOT-CERTIFIED in every version.

## 7a. Repository checks

These were re-run for revision 1 on 2026-12-25 (about 09:12Z) in this workspace, which is not a git checkout. Toolchain: Apple clang 21.0.0 (clang-2100.3.34.2), and `python3` = `/opt/homebrew/bin/python3`, **Python 3.14.8**. `verify_regressions` and `replay_f1_h1_i1_fixed_tqli` were built into `$LAB_SCRATCH/r2/rc` with the Makefile's `CXXFLAGS` and run with the Makefile's arguments. `make stage0-verify` was run as `PYTHONDONTWRITEBYTECODE=1 make stage0-verify` with Python 3.14.8 first on `PATH`. The reviewer reports that the macOS default Python 3.9.6 fails before verification, because of existing Python 3.10+ annotation syntax in the frozen generator. I did not change the verification code. No build products and no `__pycache__` were left in the tree. Summary lines only:
- verify: `SUMMARY: 30 passed, 0 failed` (exit 0)
- replay-check: `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`; `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`; `--self-test-fail` exited 1, as required
- stage0-verify: VERIFIED OK, both optimization levels; negative corruption control passed at both optimization levels (exit 0)

## 8. What this does and does not show (N3)

- **It shows**, for S4 and S2, that the algebraic error of the stopped SOR iterates, together with the floating-point evaluation of the functionals, cannot move the committed values across their thresholds. The discrete-system values satisfy $100(X_1(\sigma^*)-1)\ge2.0060619631\,\%>2\,\%$ (G_r52) and $100(X_2(\sigma^*)-1)\le1.0895497512\,\%<1.1\,\%$ (G_h32). This partly closes B6D-28 for these two cells. [NUMERICAL_OBSERVATION from a DERIVATION]
- **It does not show** anything about S3, which is NOT-CERTIFIED by this run (D2) and so undecided by this route. It also says nothing about S1, discretisation error, box error, continuum or joint limits, the choice of exterior condition, other models, or the Dynamic-Space Hypothesis. A NOT-CERTIFIED or BOUND-EXCEEDS outcome would not mean that a finite-grid verdict is wrong.

## 9. Re-hash of the preregistration

`shasum -a 256 PREREG.md` at the end: `7090c3f397d6e4e2fe978e8c671daa823a49a30c4a4fbd3f58b7d7890c94e4f3`. This is unchanged (see `PREREG.sha256.txt`).

## 10. Model assumptions register (neutrality standard §3)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Classical M-FLS two-field (σ, ψ) model; not assessed here | `IMPOSED` (inherited from B6d) | `docs/Faza_A_B_…`; B6d reports |
| Mathematical model | Constrained adiabatic in-phase S1+S1; ψ frozen; only σ relaxed through a linear elliptic equation; single-body S1 for $E_1$ | `IMPOSED` | `e7_two_body_b6d.cpp` `measure_mfls_ckpt` |
| Discretization | Axisymmetric cell-centred grids G_r52 (h=0.25, 208×641) and G_h32 (h=0.32, 200×501) | `COMPUTATIONAL` | `run_stage2.py` `GRIDS` |
| Regulator / cutoff | Finite boxes Lrho=52 or 64, Lz=80 | `COMPUTATIONAL` | idem |
| Boundary conditions | Origin-centred Robin exterior rows (inline in `solve_sigma_elliptic`) | `COMPUTATIONAL` | `e7_two_body_b6d.cpp:295–305` |
| Other numerical choices | Red-black SOR (ω=1.95), stop at max-update < 1e-11; IEEE double with default FMA contraction; this certificate's barrier, adjoint SOR and γ_n allowances | `COMPUTATIONAL` | solver; `algb2.cpp` |
| Excitation ladder X0–X5 | X0: axisymmetric two-soliton (and single-soliton) ansatz with frozen ψ · X1–X5: not assessed here | — | — |
| Geometric facets | dimensionality: 3D space reduced to an axisymmetric (ρ, z) half-plane, `IMPOSED` + `COMPUTATIONAL` · topology: simply connected finite box, `COMPUTATIONAL` · adjacency: 5-point cell-centred stencil with axis row, `COMPUTATIONAL` · coordinates: cylindrical (ρ, z), `IMPOSED` · background metric: flat Euclidean, `IMPOSED` · causal / Lorentz structure: `NOT APPLICABLE` (static elliptic σ problem) · effective metric: `NOT APPLICABLE` here · operational distances: separation R (coordinate distance), `IMPOSED` · curvature: `NOT APPLICABLE` · clock / proper time: `NOT APPLICABLE`. Nothing geometric is `DERIVED` in this work | see entries | `e7_two_body_b6d.cpp`; neutrality standard §2.3 |
| Result type | Certified numerical-analysis bound (algebraic and evaluation error of discrete linear solves) | — | this report |
| Scope sentence (N3) | "For the committed discrete σ systems of the M-FLS constrained adiabatic S1+S1 configuration with origin-centred exterior rows, the algebraic error of the stopped SOR iterates changes $100(X_1-1)$ at G_r52, R0=36 by at most 4.494302e-4 pp, and $100(X_2-1)$ at G_h32, R0=36 by at most 3.636080e-4 pp (both rounded up, including evaluation and serialization error). $X_3$ at G_h32 is not certified by this run." | | |

## 11. Claims ledger

| # | statement | kind | scope |
|---|---|---|---|
| C1 | The stage-2a rows were produced by the unmodified `sim/lab/b6d/e7_two_body_b6d.cpp` (SHA-256 `2f876b86…b4a4`) | ESTABLISHED (repository records `run_stage2.py:72`, `REPORT_STAGE2.md:219`; re-hash) | stage-2a records |
| C2 | The five origin-condition σ matrices are Z-matrices with positive diagonal, and each has a certified barrier | NUMERICAL_OBSERVATION (`algb2`, `premise_checks.csv`) | the five named discrete systems |
| C3 | $E_{tot}$ and $D_1$ are affine in σ; $F_{raw}$ and $F_{ext}$ are quadratic with the stated $q$; $F_N$ is quadratic in $E_1$ and enclosed exactly by monotonicity; $F_{mono}$ is σ-independent; corner propagation is valid | DERIVATION (premises P1–P4, §3; Proposition 5) | these discrete estimators |
| C4 | S4: $B_1\le4.494302\times10^{-4}$ pp < 6.490025951e-3 pp, BOUND-BELOW-MARGIN; enclosure [2.0060619631, 2.0069394562] % | NUMERICAL_OBSERVATION from DERIVATION (`run_algb2.py`, exact rational, outward rounding) | algebraic, evaluation and serialization error, G_r52 R0=36 origin |
| C5 | S2: $B_2\le3.636080\times10^{-4}$ pp < 1.081385678e-2 pp, BOUND-BELOW-MARGIN; enclosure [1.0888342660, 1.0895497512] % | NUMERICAL_OBSERVATION from DERIVATION | algebraic, evaluation and serialization error, G_h32 R0=36 origin |
| C6 | S3 is NOT-CERTIFIED by the preregistered reproduction rule (Q_tot string at R=37) | NUMERICAL_OBSERVATION (`repro.csv`) | this route, this run |
| C7 | The Q_tot mismatch comes from FMA contraction in the tool's copy of a σ-independent sum, not from σ̂ | HYPOTHESIS supported by `raw/qdiag.txt` | tool compilation only |
| C8 | Had the rule been restricted to σ̂-dependent strings, S3's bound (3.20e-4 pp) would be below its margin (0.00817 pp) | NUMERICAL_OBSERVATION, post hoc, **not a verdict** | sensitivity only |
| C9 | All positive controls pass. All discriminating negative controls are rejected. 39 sign-flip combinations are non-discriminating (a limitation) | NUMERICAL_OBSERVATION (`controls.csv`) | these runs |
| C10 | Whether S3 is certified under a rule fixed in advance | OPEN_QUESTION | — |
| C12 | The combiner fails closed. All 15 evidence corruptions (missing, duplicated or unexpected records; explicit failed flags; missing files or WALL) are rejected, and the baseline reproduces the verdicts | NUMERICAL_OBSERVATION (`regress_combiner.py` → `raw/combiner_regression.txt`) | this combiner and these mutations only; not a proof that every possible corruption is caught |
| C13 | The C++ GRADCHECK identities for E_tot, F_ext and F_raw hold within the derived rounding allowance, and the linear-only control is rejected | NUMERICAL_OBSERVATION (`raw/GC_*.txt`, `controls.csv`) from the DERIVATION of §3/D8 | three solves, two amplitudes |
| C11 | Nothing here concerns discretisation, box or continuum error, exterior-condition choice, other models, or the hypothesis | scope (N3) | — |

## 12. Remaining work

- **S3**: a short follow-up with a new preregistration. Possible routes: (a) take $Q_{tot}$ from the solver's own observable (for example a cap-1 `run_one` call, as in `qdiag.cpp`); (b) compile the tool's ψ-only sums without contraction; or (c) restrict the reproduction rule to σ̂-dependent strings and justify that. Each route needs about 2 minutes of compute.
- **S1 (G_h16)**: out of scope here. It has 4× the nodes of G_ref and needs a correspondingly longer run.
- The citations for Higham (2002, γ_n) and Berman & Plemmons (1994) were not retrieved in this session (`verified: false`). Lemma 1 does not depend on them.
- The F sign-flip control is not discriminating because $\bar q$ dominates. An error-correction step (solve $A\hat e\approx r$, then barrier the remainder) would sharpen $\bar q$ by orders of magnitude and make it discriminating.
