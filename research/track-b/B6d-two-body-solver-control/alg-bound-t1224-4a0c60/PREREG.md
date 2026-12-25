# PREREG — B6d algebraic-error closure, stage 1 (task t1224-4a0c60)

Status: sealed before any bound evaluation. The SHA-256 of this file is recorded in `PREREG.sha256.txt`. Any later change is a disclosed deviation in `REPORT.md`.

## 1. Question

For the committed B6d σ solves, stopped at SOR max-update < 1e-11 (cap 1 000 000), does a rigorous a-posteriori bound $B_k \ge |X_k(\hat\sigma)-X_k(\sigma^*)|$ fall below the margin by which the draft-cited verdict is decided? Here $\sigma^*$ is the exact solution of the discrete linear σ system that the committed solver implements, with ψ frozen and the committed Robin/exterior rows, and $\hat\sigma$ is the stopped SOR iterate.

Scope (N3): the classical M-FLS two-body σ model in the committed constrained adiabatic in-phase S1+S1 configuration, on the committed grids, exterior rows and solver. Nothing here concerns discretisation, box, continuum or joint-limit error, the choice of exterior condition, other models or the Dynamic-Space Hypothesis.

## 2. Cells (identities taken from committed files before any bound)

| id | cell | quantity | committed value | threshold | margin | source |
|---|---|---|---|---|---|---|
| P1 (primary) | G_ref (Lrho 64, Lz 80, h 0.25), R0=24, bc=two (two-centre) | $100\lvert X_3-1\rvert$ | 1.9015 % ($X_3$=1.0190150645) | 1.9 % | 0.0015 pp | `data/lab/b6d/stage2b/verdict.csv` row `Q1-cell,X3,G_ref,24`; `data/lab/b6d/stage2c/tolerance.csv` |
| S1 | G_h16, R0=24, bc=two | $100\lvert X_3-1\rvert$ | 1.9263 % | 1.9 % | 0.0263 pp | stage2b `verdict.csv` |
| S2 | G_h32, R0=36, bc=origin (stage 2a) | $100(X_2-1)$ | 1.0891861 % | 1.1 % | 0.0108 pp | `data/lab/b6d/stage2/verdict.csv` line `cell,G_h32,36,X2-1_pct` |
| S3 | G_h32, R0=36, bc=origin | $100\lvert X_3-1\rvert$ | 1.8918307 % | 1.9 % | 0.0082 pp | idem, `X3-1_pct` |
| S4 | G_r52, R0=36, bc=origin | $100(X_1-1)$ | 2.00649 % | (B6D-05 threshold) | 0.0065 pp | idem, `X1-1_pct` |

Estimators (verbatim from `sim/lab/b6d/stage2b/run_stage2b.py` `X()`): $X_3=D_1/F_c$, $D_1=-(EQ(R_0{+}1)-EQ(R_0{-}1))/2$, $EQ(R)=(E_{tot}(R)-2E_1)-(1-C/R)\,\omega\,(Q_{tot}(R)-2Q_1)$, $F_c=F_{ext}(R_0)$. $Q_{tot}$ and $E_1$ do not depend on the σ of the two-body solves, and $E_1$ cancels in $D_1$. So $X_3$ depends on the three two-body solves at $R=R_0-1,R_0,R_0+1$.

## 3. Bound route (fixed now)

The route is (a)+(b) combined: a componentwise M-matrix barrier certificate, plus a dual-weighted-residual (adjoint) linear term with a certified remainder.

1. **Matrix.** $A$ is assembled on all $N_r N_z$ nodes. Interior rows ($0\le i\le N_r-2$, $1\le j\le N_z-2$) are $d_{ij}\sigma_{ij}-c_p\sigma_{i+1,j}-c_m\sigma_{i-1,j}-\sigma_{i,j+1}-\sigma_{i,j-1}=0$, where $c_m=0$ at $i=0$. Lateral rows ($i=N_r-1$, $1\le j\le N_z-2$) are $(1+\alpha)\sigma_b-\sigma_{N_r-2,j}=\alpha$. Axial rows ($j\in\{0,N_z-1\}$, all $i$, corners included, since the axial loop overwrites them last) are $(1+a)\sigma_b-\sigma_{\rm nbr}=a$. Coefficients are evaluated with the solver's own expressions and functions (`bc_alpha_lat`, `bc_alpha_ax`, `g_bc`), and the tool includes the unmodified solver source.
2. **Premise checks (computational):** (P-Z) every off-diagonal ≤ 0; (P-D) every diagonal > 0; row sums ≥ 0, reported with their minimum; (P-B) a barrier $v>0$ with $(Av)_i \ge \bar r_i$ for all $i$, certified with a rigorous rounding lower bound. Here $\bar r$ is the rigorous upper bound on $|A\hat\sigma-b|$. Irreducibility is not needed on this route.
3. **Lemma (derived in the report; Berman–Plemmons cited as context).** If $A$ is a Z-matrix and $v>0$ with $Av>0$, then $A^{-1}\ge0$. Hence $|e|\le A^{-1}|r|\le v$ componentwise whenever $Av\ge|r|$. The norm form $\|A^{-1}\|_\infty\le\max v/\min(Av)$ is also reported, from a second barrier $w$ with $Aw\ge\mathbf 1$-scaled.
4. **Functional propagation.** For each functional $J\in\{E_{tot}(R_0\pm1),\,F_{ext}(R_0)\}$ (plus $F_{raw}$, $E_1$ where secondary cells need them), with $e=\hat\sigma-\sigma^*$ and $r=A\hat\sigma-b=Ae$:
   $J(\hat\sigma)-J(\sigma^*)=\hat z^\top r+s^\top e-q(e)$, with $s=\nabla J(\hat\sigma)-A^\top\hat z$, where $\hat z$ is any approximate adjoint solution and $q$ is the exact quadratic part ($q\equiv0$ for $E_{tot}$, which is affine in σ in exact arithmetic). Then
   $|J(\hat\sigma)-J(\sigma^*)-\eta_J|\le\rho_J:=\sum_i|s_i|v_i+\bar q(v)+\epsilon_\eta$, where $\eta_J$ is the computed $\hat z^\top\tilde r$, $\epsilon_\eta$ bounds its rounding and the residual error, and $\bar q(v)$ is the componentwise quadratic bound.
5. **Ratio propagation.** $D_1^*\in[\hat D_1-\eta_D-\rho_D,\ \hat D_1-\eta_D+\rho_D]$ with $\eta_D=-(\eta_{E,R_0+1}-\eta_{E,R_0-1})/2$ (signed) and $\rho_D=(\rho_{E,+}+\rho_{E,-})/2$. Likewise $F^*\in\hat F-\eta_F\pm\rho_F$. Then $B_3=100\max_{\rm box\ corners}|\hat D/\hat F-D/F|$ in pp. The box must not contain $F=0$; otherwise the result is NOT-CERTIFIED.
6. **Residual rounding.** The residual is computed in IEEE double, and my code is compiled with `-ffp-contract=off`. Per row, $|\mathrm{fl}(r_i)-r_i|\le\gamma_6\sum_j|a_{ij}\hat\sigma_j|+\gamma_6|b_i|$ with $\gamma_n=nu/(1-nu)$, $u=2^{-53}$ (Higham, *Accuracy and Stability of Numerical Algorithms*, 2nd ed., §3.1; unverified citation, standard model). Possible FMA contraction in the solver's own coefficient evaluation is covered by an added coefficient-perturbation term $2u\,|d_{ij}|\,|\hat\sigma_{ij}|$ per row. Rounding in $Av$ and $A^\top\hat z$ is bounded in the same way, and dot products use $\gamma_N$.

## 4. Verdict rules (per cell and quantity)

- BOUND-BELOW-MARGIN: all premises certified and $B_k<$ margin.
- BOUND-EXCEEDS-MARGIN: all premises certified and $B_k\ge$ margin. This means the verdict is not decided by this bound. It is not evidence that the verdict is wrong.
- NOT-CERTIFIED: a premise failed (record which), or the regenerated iterate does not reproduce the committed strings (reproduction mismatch).
- Descriptive only (no verdict use): the certified enclosure $X_k(\sigma^*)\in X_k(\hat\sigma)-\eta\pm\rho$.

## 5. Reproduction requirement

The regenerated $\hat\sigma$ comes from the unmodified `solve_sigma_elliptic` (max_iter 1 000 000, tol 1e-11, bc=two, centres ±R/2). It must reproduce, as `%.15e` strings, the committed `E_tot` and `F_ext` (and `F_raw`), the iteration count `n`, `max_update` (`%.6e`) and `res_max` (`%.6e`) of the cap-1000000 rows in `data/lab/b6d/stage2b/ladder.csv`. It must also reproduce the committed `X3_1e-11` string 1.0190150645 (`%.10f`) of `stage2c/tolerance.csv`. Otherwise the cell is NOT-CERTIFIED (reproduction mismatch).

## 6. Controls

- (i) Assembly: my residual max over interior rows, divided by $h^2$, must agree with the solver's `residual_sigma` `res_max` on the same σ̂ within the stated rounding bound (relative 1e-12 allowance + bound). Boundary-row residuals are reported.
- (ii) Manufactured solution, same grid and matrix: $\sigma_m$ = σ̂, $b_m:=A\sigma_m$ (computed); iterate $\tilde\sigma=\sigma_m+\delta$ for at least 3 perturbations (smooth, random seed 1, localized). The componentwise bound $v$ and the functional bound must be ≥ the exactly computable error $|\tilde\sigma-\sigma_m|$ and $|J(\tilde\sigma)-J(\sigma_m)|$ in every case. (The rounding of $b_m$ is accounted for in $\bar r$.)
- (iii) Negative controls: (a) a barrier with $\min(Av)\le0$, made by subtracting a constant from $v$, must be rejected; (b) an understated $\|A^{-1}\|_\infty$ claim $K=0.5\,\|x\|_\infty/\|Ax\|_\infty$ must be rejected by the lower-bound check $\|A^{-1}\|_\infty\ge\|x\|_\infty/\|Ax\|_\infty$; (c) $0.5\,v$ must fail the componentwise test somewhere.
- (iv) Proxy consistency: $B_3\ge|\Delta X_3|$ from `stage2c/tolerance.csv` (2.337e-07 pp at P1). The proxy is never used as the bound.

## 7. Runtime gate for secondary cells

Invocation budget: 60 min, measured from the start stamp written before this file. Secondary cells S1–S4 run only if P1 and all controls are complete and at least 25 min remain. S1 (G_h16, ~4× nodes) runs only if at least 30 min remain. Any cell not run is recorded NOT-RUN (operational). That is not a verdict.

## 8. Not used as a bound

The tolerance proxy, any further tolerance ladder and the geometric-tail `sigma_err_est` are not used as the bound.
