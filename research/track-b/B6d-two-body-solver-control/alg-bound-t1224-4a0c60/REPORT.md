# B6d algebraic-error closure, stage 1: certified bound for the primary thin-margin cell

Task t1224-4a0c60. Author: Claude (research author). Revision 1 answers cross-provider review findings F1–F6 (verdict "revise"). Changes: repository checks run (§7a); LF-clean receipts and checksums (D5); undisclosed `-ffp-contract` deviation now disclosed (D4); direct DWR manufactured-solution control (§6); rounding clean-ups (§3.4); σ̂ range and geometric facets (§5, §9). The verdict and every bound value are unchanged.
Preregistration: [`PREREG.md`](PREREG.md), SHA-256 `c113cad3…91d7d3`, sealed 2026-12-24T10:29:32Z. The first bound evaluation started at 10:32:19Z. The hash was re-checked unchanged at the end (§8).
Tool and commands: [`sim/lab/b6d/alg_bound_t1224-4a0c60/README.md`](../../../../sim/lab/b6d/alg_bound_t1224-4a0c60/README.md). Data: `data/lab/b6d/alg_bound-t1224-4a0c60/`.

## 0. Result in one paragraph

For the primary cell (G_ref, R0=24, two-centre exterior rows, stopped SOR iterate at max-update < 1e-11), the rigorous a-posteriori bound on the algebraic error of the discrete linear σ solves, propagated to $X_3$, is
$$B_3 = 5.87\times10^{-4}\ \text{pp} < 0.0015\ \text{pp (margin)}.$$
The preregistered verdict is **BOUND-BELOW-MARGIN**. The finite-grid verdict "$100|X_3-1| = 1.9015\% > 1.9\%$ at G_ref, R0=24, two-centre" (B6D-16) is therefore not altered by the algebraic error of the discrete solve. The certified enclosure is $100(X_3(\sigma^*)-1)\in[1.90092,\,1.90209]\,\%$. [NUMERICAL_OBSERVATION from a DERIVATION, §3; command `python3 -I sim/lab/b6d/alg_bound_t1224-4a0c60/run_algb.py $LAB_SCRATCH/algb`.]
The four secondary cells were **NOT-RUN (operational)**: under the preregistered runtime gate (§7 of PREREG), fewer than 25 min remained after the primary cell. This is not a verdict.

Scope (N3): the result is about *algebraic* error only. It covers the committed discrete σ system of the classical M-FLS two-body model in the committed constrained adiabatic in-phase S1+S1 configuration (ψ frozen, only σ relaxed), on G_ref, with the committed two-centre Robin rows and the committed solver. It says nothing about discretisation error, box error, continuum or joint limits, the choice between exterior conditions, other cells, other models, or the Dynamic-Space Hypothesis.

## 1. Question, success and failure conditions (fixed in PREREG before computing)

Bound $|X_k(\hat\sigma)-X_k(\sigma^*)|\le B_k$, where $\sigma^*$ is the exact solution of $A\sigma=b$ (the discrete system the solver iterates on) and $\hat\sigma$ is the stopped iterate. The verdict is BOUND-BELOW-MARGIN if all premises are certified and $B_k<$ margin, BOUND-EXCEEDS-MARGIN if $B_k\ge$ margin, and NOT-CERTIFIED if a premise or the reproduction fails.

## 2. The discrete system (read from the code; MODEL_ASSUMPTION scope)

From `solve_sigma_elliptic` and `residual_sigma` in `sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp` (unmodified), with $m_\sigma=0$, unknowns on all $N_rN_z=256\times641=164\,096$ nodes:

- Interior, $0\le i\le N_r-2$, $1\le j\le N_z-2$: $d_{ij}\sigma_{ij}-c_p\sigma_{i+1,j}-c_m\sigma_{i-1,j}-\sigma_{i,j+1}-\sigma_{i,j-1}=0$, with $c_p=(i+1)h/\rho_i$, $c_m=ih/\rho_i$ (so $c_m=0$ at the axis row $i=0$), and $d_{ij}=c_p+c_m+2+2h^2|\psi|^2_{ij}$.
- Lateral, $i=N_r-1$, $1\le j\le N_z-2$: $(1+\alpha_j)\sigma_{N_r-1,j}-\sigma_{N_r-2,j}=\alpha_j$, with $\alpha_j=$ `bc_alpha_lat` (two-centre).
- Axial, $j\in\{0,N_z-1\}$, all $i$ including the two corners: $(1+a_i)\sigma_{i,j}-\sigma_{i,j\pm1}=a_i$, with `bc_alpha_ax`. The corners are written by the lateral loop and then overwritten by the axial loop, so at a fixed point they satisfy the axial row.

A fixed point of the SOR map satisfies exactly these rows. [DERIVATION from the code: the interior update is $\sigma\mathrel{+}=\omega(\mathrm{rhs}/d-\sigma)$, which is stationary iff $\mathrm{rhs}=d\sigma$; the boundary updates are explicit solves of their rows.] $E_{tot}$ is affine in σ in exact arithmetic, because $\sigma^2|\psi|^2+(1-\sigma)|\psi|^2\sigma=\sigma|\psi|^2$. $F_{raw}$ and $F_{ext}=F_{raw}+\text{const}$ are quadratic in σ through the midplane row $j_{mid}$.

## 3. Derivation of the bound

**Premises.**
- (P1) $A$ is a Z-matrix with positive diagonal. This is checked computationally on every row (§4).
- (P2) A vector $v>0$ satisfies $Av\ge\bar r$ componentwise, where $\bar r_i\ge|(A\hat\sigma-b)_i|$. Certified in floating point with explicit rounding allowances (§3.4, §4).
- (P3) The functional identities: $J(\hat\sigma)-J(\sigma)=\nabla J(\hat\sigma)^\top e-q(e)$ for $e=\hat\sigma-\sigma$, with $q\equiv0$ for $E_{tot}$ and $q(e)=\sum_i dS_i[\tfrac12(D_ze)_i^2-\tfrac12(D_re)_i^2-|\psi|^2_i e_i^2]$ for $F$. This is exact algebra for quadratics, and it is also checked numerically (§5, GRADCHECK).
- (P4) The rounding model $\mathrm{fl}(a\circ b)=(a\circ b)(1+\delta)$, $|\delta|\le u=2^{-53}$, IEEE double, with or without fused multiply-add. ESTABLISHED: IEEE 754; Higham, *Accuracy and Stability of Numerical Algorithms*, 2nd ed., SIAM 2002, §2.2 and Lemma 3.1 / eq. (3.4) for $\gamma_n$. The citation is not retrieved in this session (`verified: false`).

**Lemma 1 (DERIVATION, self-contained).** Let $A$ be a Z-matrix and $v>0$ with $Av>0$. Then $A$ is nonsingular and $A^{-1}\ge0$ entrywise.
*Proof.* First, $a_{ii}v_i>-\sum_{j\ne i}a_{ij}v_j\ge0$, so $a_{ii}>0$. Let $V=\mathrm{diag}(v)$ and $B=AV=D-N$, with $D=\mathrm{diag}(a_{ii}v_i)>0$ and $N\ge0$ (the off-diagonal part, sign-flipped). Since $B\mathbf 1=Av>0$, we have $\|D^{-1}N\|_\infty<1$. The Neumann series $B^{-1}=\sum_{k\ge0}(D^{-1}N)^kD^{-1}$ converges and is $\ge0$. Hence $A^{-1}=VB^{-1}\ge0$. ∎
This is the semipositivity characterisation of nonsingular M-matrices (Berman & Plemmons, *Nonnegative Matrices in the Mathematical Sciences*, SIAM Classics 1994, Ch. 6, Thm. 2.3, the condition "A is semipositive"). The theorem/condition label is **not verified** in this session, and the proof above does not depend on it.

**Corollary 2.** If in addition $Av\ge\bar r\ge|r|$ with $r=A\hat\sigma-b=Ae$, then $|e|\le A^{-1}|r|\le A^{-1}Av=v$ componentwise. The norm form follows the same way: if $Aw\ge c\mathbf 1$ with $c>0$, then $\|A^{-1}\|_\infty\le\max w/c$ (the route (a) bound; reported, §4).

**Proposition 3 (DWR with certified remainder; DERIVATION from P1–P4).** For any vector $\hat z$ (an approximate adjoint, $A^\top\hat z\approx\nabla J$), let $s=\nabla J(\hat\sigma)-A^\top\hat z$. Then
$$J(\hat\sigma)-J(\sigma^*)=\hat z^\top r+s^\top e-q(e),$$
which gives
$$\big|J(\hat\sigma)-J(\sigma^*)-\eta_J\big|\le\rho_J:=\epsilon_\eta+\textstyle\sum_i\bar s_iv_i+\bar q(v),$$
where $\eta_J=\mathrm{fl}(\hat z^\top\tilde r)$ and $\epsilon_\eta=\sum|\hat z_i|(\bar r_i-|\tilde r_i|)+\gamma_N\sum|\hat z_i\tilde r_i|$. Here $\bar s_i\ge|s_i|$ includes the rounding of the computed $s$ and of $\nabla J$, and $\bar q(v)=\sum dS_i[\tfrac12\bar\delta_{z,i}^2+\tfrac12\bar\delta_{r,i}^2+|\psi|^2_iv_i^2]\ge|q(e)|$, with $\bar\delta_z=(v_{j+1}+v_{j-1})/(2h)$ and $\bar\delta_r$ analogous ($(v_1+v_0)/h$ at $i=0$). *Proof:* $\nabla J^\top e=\hat z^\top Ae+s^\top e$, then Corollary 2 and the triangle inequality. ∎ The adjoint quality only affects the size of $\rho_J$, never its validity.

**Proposition 4 (ratio).** $X_3=D_1/F_c$ with $D_1=-(EQ(25)-EQ(23))/2$. The $Q_{tot}$, $E_1$ and $Q_1$ terms do not depend on the two-body σ, and $E_1$ cancels. So $D_1^*\in[\hat D_1-\eta_D-\rho_D,\hat D_1-\eta_D+\rho_D]$ with $\eta_D=-(\eta_{E,25}-\eta_{E,23})/2$ and $\rho_D=(\rho_{E,25}+\rho_{E,23})/2$ (the three solves are independent linear systems). Likewise $F^*\in[\hat F-\eta_F\mp\rho_F]$. The box excludes $F=0$, so $D/F$ is monotone in each variable on the box, and $B_3=100\max_{\text{corners}}|\hat D/\hat F-D/F|$. [DERIVATION]

**§3.4 Rounding treatment.** In `apply` (residual, $Av$, $A^\top z$), each row has at most 6 terms. The allowance is $\gamma_8\,\mathrm{fl}(m_i)(1+2u)$ with $m_i=\sum_j|a_{ij}x_j|+|c_i|$. Here $\gamma_6 m_i$ bounds the rounding of the row sum. The $\gamma_8$-versus-$\gamma_6$ slack covers the computed $\mathrm{fl}(m_i)$ being up to a factor $(1+\gamma_6)$ low, and the $(1+2u)$ covers the final multiplication (revision 1, F5: the code comment now says this). The matrix $A$ is assembled in the same translation unit as the included solver, from the same expressions and with the same compiler flags. So the stored $A$ is the matrix the solver iterates with, and the certificate is a statement about that stored floating-point $A$ (revision 1, F5). The extra $2u|d_{ii}\hat\sigma_i|$ added to $\bar r_i$ is therefore redundant. It only enlarges $\bar r$ and is kept from revision 0. In the DWR remainder, $\bar s_i=(|\tilde s_i|+\text{allowance}_i+\bar g_i)(1+4u)$; the $(1+4u)$ factor for the two additions was made explicit in revision 1 (F5). The barrier test uses $(Av)_i-\text{allowance}_i-\bar r_i>0$. Dot products of nonnegative terms are inflated by $(1+\gamma_{N+2})$. All of this is coded in `algb.cpp` (`apply`, `dotabs_bound`, `barrier_slack`).

## 4. Premise checks (`premise_checks.csv`; NUMERICAL_OBSERVATION, final run)

| check (each of R=23,24,25) | result |
|---|---|
| every one of 164 096 rows assigned | 0 unset |
| off-diagonal entries > 0 (Z-matrix) | 0 |
| diagonal ≤ 0 | 0 |
| barrier v: min$[(Av)-\text{round}-\bar r]$ | +1.18e-13, +1.19e-13, +1.21e-13 (> 0) |
| barrier v: min v / max v | 7.7e-07 / 1.80e-06 |
| norm barrier: min(Aw)−round | 1.017 |
| $\|A^{-1}\|_\infty$ ∈ [LB, UB] | [3.84e4, 5.11e4] (R=24) |
| route-(a) max-norm error bound $\|A^{-1}\|_\infty\|\bar r\|_\infty$ | 2.04e-06 |

The computed row sums have minimum −4.4e-16 (rows with $|\psi|^2\approx0$). This is rounding in forming the row sum. Weak diagonal dominance is **not** a premise of Lemma 1, which needs only P1 and the certified barrier, so it does not affect the certificate.

## 5. Primary cell: reproduction, functionals, bound

**Reproduction (`repro.csv`).** For R=23, 24, 25 the regenerated stopped iterates reproduce the committed cap-1 000 000 rows of `data/lab/b6d/stage2b/ladder.csv`: E_tot, F_ext, F_raw (all `%.15e`), n (17493, 17185, 16956), max_update and res_max (`%.6e`). They also reproduce the committed `X3_1e-11 = 1.0190150645` of `stage2c/tolerance.csv`. All 19 checks match exactly.

**DWR terms (raw files `raw_P1_R*.txt`).**

| functional | η (signed linear term) | ρ (certified remainder) | dominant part of ρ | crude $\lvert g\rvert^\top v$ (no adjoint) |
|---|---|---|---|---|
| E_tot, R=23 | 1.1439e-06 | 8.89e-09 | ε_η (residual rounding weighted by ẑ) | 5.36e-05 |
| E_tot, R=25 | 1.1450e-06 | 8.88e-09 | ε_η | 5.36e-05 |
| F_ext, R=24 | −3.38e-10 | 5.05e-07 | $\bar q(v)$ (quadratic term) | 2.91e-06 |

$\eta_D=-5.48\times10^{-10}$ and $\rho_D=8.88\times10^{-9}$. $\hat D_1=-9.0918\times10^{-2}$ and $\hat F_c=-8.9221\times10^{-2}$.

**Bound.** $B_3=5.874\times10^{-4}$ pp against the margin of 0.0015 pp: **BOUND-BELOW-MARGIN**. The bound is dominated by the conservative quadratic term of $F_c$ (its relative size $5.7\times10^{-6}$, times $X_3$, gives 5.8e-4 pp). For comparison, the no-adjoint route (a) alone gives 0.063 pp and would have **exceeded** the margin. The adjoint (route (b)) is what makes the bound decisive here. [NUMERICAL_OBSERVATION]

**Evaluation rounding (not algebraic error; reported separately).** The committed $X_3$ string is a floating-point evaluation of the functionals. For E_tot every summand is nonnegative because $0\le\hat\sigma\le1$. This was checked in revision 1 (`SIGMA_RANGE` lines; $\hat\sigma\in[0.36317,0.96021]$, $[0.36472,0.96021]$ and $[0.36611,0.96020]$ for R=23, 24, 25). Hence $|\mathrm{fl}(E)-E|\le\gamma_{N+8}E\approx8.8\times10^{-10}$. A similar bound holds for the $Q_{tot}$ terms. Together they change $X_3$ by at most ≈2e-6 pp. The F part (255 terms) is estimated at ≲1e-13 absolute but is not certified. GRADCHECK observed an amplitude-independent 4e-13 discrepancy in E (`raw_GRADCHECK_R24.txt`). Adding these to $B_3$ does not change the verdict. [DERIVATION for E; the F part is an estimate]

## 6. Controls (`controls.csv`; all PASS)

- (i) Assembly: the tool's interior residual divided by $h^2$ agrees with the solver's `residual_sigma` res_max to within 3.6e-15 absolute, against an allowance of 1.2e-13. Boundary-row residuals are ≤ 1.6e-16 (rounding only, as expected).
- (ii) Manufactured solution, same grid and matrix: $\sigma_m=\hat\sigma$, $b_m=\mathrm{fl}(A\sigma_m)$ (its rounding is included in $\bar r$). Three perturbations were tested: smooth $10^{-7}$, random $10^{-9}$ (seed 1) and localised $10^{-6}$. In all 9 (case, R) combinations the certified $v$ bounds the exact error componentwise ($\max|e|/v\le0.038$), and the crude (no-adjoint) functional bounds exceed the observed $|\Delta E|$ and $|\Delta F|$. Revision 0 added an ad hoc slack of $10^{-12}|E|$ or $10^{-12}(|F_{raw}|+1)$ to these crude bounds. That slack is not certified, but it does not affect the verdict, which uses the DWR bound below.
- (ii-DWR) Direct test of the decisive DWR bound (revision 1, F4). On the same manufactured problems and with the same adjoints $\hat z_E,\hat z_F$, the tool checks $|J(\sigma_m+\delta)-J(\sigma_m)-\eta_J|\le\rho_J+\mathrm{err}_J$ directly. Here $\eta_J=\mathrm{fl}(\hat z^\top\tilde r)$ and $\rho_J=\epsilon_\eta+\sum\bar s_i v^{m}_i+\bar q(v^m)$, as in Proposition 3. The exact change $J(\sigma_m+\delta)-J(\sigma_m)$ is evaluated without cancellation from $e=\mathrm{fl}(\sigma_m+\delta)-\sigma_m$, which is exact by Sterbenz' lemma (P. H. Sterbenz, Floating-Point Computation, Prentice-Hall 1974; not retrieved) because $\hat\sigma\in[0.36,0.97]$ and $|\delta|\le10^{-6}$. It uses the exact affine (E) and quadratic (F) expansions at $\sigma_m$, with an explicit rounding allowance $\mathrm{err}_J$ ($\le1.5\times10^{-17}$). Linearising at the exact solution rather than at the iterate only flips the sign of $q$, which $|q|\le\bar q$ covers. All 18 (case, R, functional) combinations PASS. Observed $|dJ-\eta|$: E ≤ 2.2e-12 against ρ ≈ 1.6e-8 to 2.3e-8; F ≤ 3.3e-11 against ρ ≥ 1.26e-6. In the localised case 2, $dF-\eta_F$ equals the computed $q(\delta)=-3.299\times10^{-11}$ to all printed digits, so the linear DWR term and its sign are right, and the remainder is the quadratic term. [NUMERICAL_OBSERVATION]
- (iii-DWR) Sign-flip negative control (revision 1). Replacing $\eta$ by $-\eta$ is decidable only when $|\eta|>\rho+\mathrm{err}_J$. That holds for E_tot in case 0 at R=23, 24, 25, and the flipped sign is **rejected** in all three. For F_ext and for the other E cases, $\bar q(v^m)$ or $\epsilon_\eta$ dominates $\rho$, so the sign-flip and dropped-$\bar q$ controls are **not discriminating** (both flags reported as 0 in `controls.csv`). This is a stated limitation of the control, not a failure. The F linear term is supported separately by GRADCHECK and by the case-2 identity above.
- (iii) Negative controls are all rejected: (a) a barrier shifted by $-\tfrac12\max v$ (min slack −9.7e-09, $v_{\min}<0$); (b) an understated claim $\|A^{-1}\|_\infty\le\tfrac12\,\mathrm{LB}$, below the certified lower bound 3.84e4; (c) $\tfrac12v$ against $\bar r$ (min slack −1.5e-11).
- (iv) Proxy consistency: $B_3=5.87\times10^{-4}$ pp ≥ the stage-2c $|\Delta X_3|=2.34\times10^{-7}$ pp. The proxy was not used as the bound.
- Extra (not preregistered): GRADCHECK. With random δ of amplitude 1e-4 and 1e-6, $F(\hat\sigma+\delta)-F(\hat\sigma)$ equals $\nabla F^\top\delta+q(\delta)$ to a relative 3e-13 and 4e-10. $|q(\delta)|\le\bar q$. This supports P3 for the coded gradient.

## 7. Deviations and disclosures

- D1 (disclosed). The first certificate run (10:32Z) used a fixed 6000-sweep adjoint SOR. That gave $s_{\max}=3.4\times10^{-4}$ and $\rho_E=1.15\times10^{-5}$, which would have produced BOUND-EXCEEDS-MARGIN. I then made the adjoint iteration adaptive: stop when the certified $s$-remainder is $<10^{-11}$, capped at 80 000 sweeps. This changes only how well $\hat z$ approximates the adjoint, which PREREG §3.4 explicitly leaves free ("any approximate adjoint"). It does not change the bound formula, the premises or the verdict rule. Reproduction, premise and control outputs of the first run were identical. The preregistration was not edited. A reviewer may judge whether seeing the first, loose value before improving the solver effort matters. The bound is valid for any $\hat z$.
- D2. GRADCHECK (§6) was added after the bound was seen. It is a supplementary check and has no verdict role. The final binary differs from the one that produced `raw_P1_R*.txt` only by this environment-gated early-return block.
- D3 (updated in revision 1). The secondary-cell identities in PREREG §2 (S2–S4: G_h32 and G_r52 at R0=36, origin exterior condition) were read from `data/lab/b6d/stage2/verdict.csv` as the cells whose converged values define the stated margins. In revision 0 the S4 threshold was labelled "B6D-05" because the value had not been re-read. Revision 1 re-read it: `data/lab/b6d/stage2/verdict.csv` line 195 (`F1,G_r52,36,a3,1.9932041,2.00649,,,2,,CONFIRMED,`) gives the threshold as 2 (%), so the margin is 2.00649 − 2 = 0.0065 pp as preregistered. `bounds.csv` now shows `2`. The cells were not run, so this has no verdict consequence.
- D4 (revision 1, review F3; disclosed). PREREG §3.6 says "my code is compiled with `-ffp-contract=off`". This was **not** done. All certificate builds, in revision 0 and revision 1, used `g++ -O3 -std=c++17 -Wall` with the default contraction setting, the same flags as the committed stage-2b build. The reason is that the solver is textually included in the tool, and the reviewer observed that compiling it with `-ffp-contract=off` changes the stopped iterate (n = 17184 instead of 17185, and E_tot differs in the 12th digit). That breaks the PREREG §5 bit-for-bit reproduction requirement, which takes precedence. The rounding allowances stay valid with fused multiply-add. A fused $a\cdot b+c$ incurs one rounding instead of two, so each $\gamma_n$ count is an upper bound either way (FMA is discussed in Higham 2002, Ch. 2; section number not verified in this session). The reviewer confirmed this independently with a 106-bit double-double residual check, finding 0 violations of $\bar r$. Isolating the bound arithmetic in a separate translation unit compiled with `-ffp-contract=off` is possible but was not done.
- D5 (revision 1; disclosed). In response to review findings F4, F5 and F6, `algb.cpp` gained the (ii-DWR)/(iii-DWR) block, the `SIGMA_RANGE` line, the $(1+4u)$ factor on $\bar s$ and comment changes. All certificate runs were then repeated (2026-12-25, wall times 248/241/230 s). Every pre-existing output line except WALL is **identical** at printed precision to revision 0: reproduction, premises, barriers, η, ρ and the negative controls. $B_3=5.873619\times10^{-4}$ pp and the enclosure are unchanged. GRADCHECK output is byte-identical. `run_algb.py` now writes LF line endings (F2), so `SHA256SUMS.txt` verifies with `shasum -a 256 -c`. It also records the new controls, and the S4 threshold is `2`. The preregistration was not edited.

## 7a. Repository checks (revision 1, review F1)

Run on 2026-12-25 in this workspace. `verify_regressions` and `replay_f1_h1_i1_fixed_tqli` were compiled into `$LAB_SCRATCH/repo_checks` with the Makefile's `CXXFLAGS`, so no in-tree binaries were produced. `make stage0-verify` was run with `PYTHONDONTWRITEBYTECODE=1`. Summary lines only:
- verify: `SUMMARY: 30 passed, 0 failed` (exit 0)
- replay-check: `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`; `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`; `--self-test-fail` exited 1, as required
- stage0-verify: VERIFIED OK, both optimization levels; negative corruption control passed at both optimization levels (exit 0)

The workspace is not a git checkout, so these were run on the working tree, not on a clean head commit. The runner re-runs them at integration.

## 8. Re-hash of the preregistration

`shasum -a 256 PREREG.md` at the end gives `c113cad348bca87443cfdaba8a4da8b813aa68b70bf3d5d639a57ad10491d7d3`, which is unchanged (see `PREREG.sha256.txt`).

## 9. Model assumptions register (neutrality standard §3)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Classical M-FLS two-field (σ, ψ) model; not assessed here | `IMPOSED` (inherited from B6d) | `docs/Faza_A_B_…`; B6d reports |
| Mathematical model | Constrained adiabatic in-phase S1+S1; ψ frozen; only σ relaxed through a linear elliptic equation | `IMPOSED` | `e7_two_body_b6d_bc2.cpp` `measure_mfls_ckpt` |
| Discretization | Axisymmetric cell-centred grid G_ref (h=0.25, 256×641) | `COMPUTATIONAL` | stage2b driver `GRIDS` |
| Regulator / cutoff | Finite box Lrho=64, Lz=80 | `COMPUTATIONAL` | idem |
| Boundary conditions | Two-centre Robin rows (`bc_alpha_*`, mode 1) | `COMPUTATIONAL` | stage2b DIFF_NOTE |
| Other numerical choices | Red-black SOR (ω=1.95), stop at max-update < 1e-11; IEEE double; this certificate's barrier and adjoint SOR | `COMPUTATIONAL` | solver; `algb.cpp` |
| Excitation ladder X0–X5 | X0: axisymmetric two-soliton ansatz with frozen ψ · X1–X5: not assessed here | — | — |
| Geometric facets | dimensionality: 3D space reduced to an axisymmetric (ρ, z) half-plane, `IMPOSED` + `COMPUTATIONAL` · topology: simply connected finite box, `COMPUTATIONAL` · adjacency: 5-point cell-centred stencil with axis row ($c_m=0$), `COMPUTATIONAL` · coordinates: cylindrical (ρ, z), `IMPOSED` · background metric: flat Euclidean, `IMPOSED` · causal / Lorentz structure: `NOT APPLICABLE` (static elliptic σ problem) · effective metric: `NOT APPLICABLE` here · operational distances: separation R (coordinate distance), `IMPOSED` · curvature: `NOT APPLICABLE` · clock / proper time: `NOT APPLICABLE` (frozen in-phase ψ, no dynamics). Nothing geometric is `DERIVED` in this work | see entries | `e7_two_body_b6d_bc2.cpp`; neutrality standard §2.3 |
| Result type | Certified numerical-analysis bound (algebraic error of a discrete linear solve) | — | this report |
| Scope sentence (N3) | "The algebraic error of the stopped SOR iterate changes $100\lvert X_3-1\rvert$ by at most 5.9e-4 pp for the committed discrete σ systems of the M-FLS constrained adiabatic S1+S1 configuration at G_ref, R0=24 (R=23, 24, 25), two-centre Robin rows." | | |

## 10. Claims ledger

| # | statement | kind |
|---|---|---|
| 1 | The committed discrete σ matrix at G_ref, R=23/24/25, two-centre, is a Z-matrix with positive diagonal, and a certified barrier exists | NUMERICAL_OBSERVATION (`algb`) |
| 2 | Lemma 1, Corollary 2, Propositions 3–4 | DERIVATION (premises P1–P4) |
| 3 | $B_3=5.87\times10^{-4}$ pp < 0.0015 pp: BOUND-BELOW-MARGIN at P1 | NUMERICAL_OBSERVATION from DERIVATION |
| 3a | The DWR bound holds in all 18 manufactured (case, R, functional) tests. The sign-flip control is rejected wherever it is discriminating (E, case 0) | NUMERICAL_OBSERVATION (`algb`, revision 1) |
| 4 | $100(X_3(\sigma^*)-1)\in[1.90092,1.90209]$ % | NUMERICAL_OBSERVATION (descriptive) |
| 5 | The secondary cells S1–S4 are undecided with respect to algebraic error by this work (NOT-RUN, operational) | OPEN_QUESTION |
| 6 | Nothing about discretisation, box or continuum error, exterior-condition choice, or the hypothesis | scope (N3) |

## 11. Open questions / remaining work (stage 2)

- Run S1–S4 with the same tool. The tool takes the grid and bc as arguments. For S2–S4 (origin bc, X1/X2) the adjoints are for $F_{raw}$, $F_{ext}$ and the single-body $E_1$ (X1 uses $F_N\propto E_1^2$). These need a small extension of `run_algb.py`. G_h16 (4× nodes) needs about 4× the sweeps.
- The $F$ bound is limited by the crude componentwise quadratic term $\bar q(v)$. An error-correction step ($\hat e\approx A^{-1}r$, then a barrier on the remainder) would tighten it by orders of magnitude if a thinner margin ever needs it.
- The theorem label in Berman & Plemmons and the γ_n reference in Higham were not retrieved by the author in either session, so `verified: false` stands. The reviewer reports confirming both by web search. Lemma 1 is proved here independently of them.
- The F_ext part of the DWR manufactured-solution control is not discriminating for a sign error, because $\bar q$ dominates $\rho_F$ (§6). A test with a sharper quadratic bound (for example the error-correction step below) would make it discriminating.
