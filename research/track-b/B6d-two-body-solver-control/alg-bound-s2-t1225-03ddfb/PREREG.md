# PREREG — B6d algebraic-error closure, stage 2 (task t1225-03ddfb)

Sealed before any bound evaluation. The SHA-256 of this file is written to `PREREG.sha256.txt` together with the UTC seal time. No certificate binary has been run when this file is sealed (the tool has only been compiled).

## 1. Question

For each cell below, let $\sigma^*$ be the exact solution of the discrete σ system $A\sigma=b$ that the committed stage-2a solver iterates on, and $\hat\sigma$ the stopped SOR iterate (max-update $<10^{-11}$, cap $10^6$). Is a rigorous bound $B_k\ge|100(X_k(\hat\sigma)_{\rm fl}-1)-100(X_k(\sigma^*)-1)|$ below the margin of the committed finite-grid verdict? $X_k(\hat\sigma)_{\rm fl}$ denotes the committed floating-point estimator value. Scope: algebraic error of the named discrete linear systems only (plus the floating-point evaluation of the functionals, §5).

## 2. Cells (re-read from committed files)

| cell | grid, R0, exterior rows | quantity | committed value | threshold | margin | source |
|---|---|---|---|---|---|---|
| S4 | G_r52 (Lrho=52, Lz=80, h=0.25, 208×641), R0=36, origin-centred | $100(X_1-1)$ | 2.00649 % | 2 % (verdict needs value > 2) | 0.00649 pp | `data/lab/b6d/stage2/verdict.csv:195` (`F1,G_r52,36,a3,1.9932041,2.00649,,,2,,CONFIRMED,`); `:72` |
| S3 | G_h32 (Lrho=64, Lz=80, h=0.32, 200×501), R0=36, origin-centred | $100\lvert X_3-1\rvert$ | 1.8918307 % | 1.9 % (verdict needs value < 1.9) | 0.0081693319 pp | `verdict.csv:123` (`bound,G_h32,36,X3,,1.8918307,,0,1.9,0.0081693319,HOLDS,`); `:29` |
| S2 | G_h32, R0=36, origin-centred | $100(X_2-1)$ | 1.0891861 % | 1.1 % (verdict needs value < 1.1) | 0.010813857 pp | `verdict.csv:110` (`bound,G_h32,36,X2,,1.0891861,,0,1.1,0.010813857,HOLDS,`); `:28` |

The margin used in the verdict rule is recomputed at full double precision from the reproduced estimator (§4); it must agree with the committed margin to the committed digits (a reproduction check).

## 3. Estimators (verbatim from `sim/lab/b6d/stage2/run_stage2.py`)

Lines 684–687:
```python
def tail(R, Lr, C):
    a = 0.25 * R * R
    w0 = Lr * Lr + a
    return 0.5 * math.pi * ((2 * C * C) * a / (w0 * w0) - (2 * C) ** 2 / w0)
```
Lines 776–789 (inside `cmd_analyze.Q`):
```python
        E1, Q1 = float(s0["E_tot"]), float(s0["Q_tot"])

        def EQ(R):
            r = rs[R]
            return (float(r["E_tot"]) - 2 * E1) - (1.0 - C / R) * om * (float(r["Q_tot"]) - 2 * Q1)
        c = rs[R0]
        Lr = float(c["Lr"])
        Fc, Fr = float(c["F_ext"]), float(c["F_raw"])
        FN = -(E1 * E1) / (4 * math.pi * R0 * R0)
        Fm = tail(R0, 0.0, C) - tail(R0, Lr, C)
        D1 = -(EQ(R0 + 1) - EQ(R0 - 1)) / 2.0
        sol = [s0] + [rs[R] for R in (R0 - 1, R0, R0 + 1)]
        return dict(X1=Fc / FN, X2=Fr / Fm, X3=D1 / Fc, EQ=EQ(R0), D1=D1, Fcorr=Fc, Fraw=Fr, FN=FN, Fmono=Fm,
```
`om, C` are the ladder columns `S1_omega`, `S1_C_1d` (lines 759–762).

## 4. Linear systems each estimator depends on

σ-dependent functionals: `E_tot` (each solve), `F_ext` and `F_raw` (two-body R0 solve). `Q_tot`, `Q1`, `om`, `C`, `Lr`, `Fm` and the constant `F_ext − F_raw` offset are σ-independent (ψ-only or soliton constants; read from the code) and are treated as fixed inputs.

| cell | estimator | σ-dependent inputs | solves (all origin-centred, cap 1e6, tol 1e-11) |
|---|---|---|---|
| S4 | $X_1=F_c/F_N$, $F_N=-E_1^2/(4\pi R_0^2)$ | F_ext(R=36), E_tot(single0) | G_r52 two R=36; G_r52 single0 |
| S3 | $X_3=D_1/F_c$ | E_tot(R=35), E_tot(R=37), F_ext(R=36); E1 cancels, Q1 enters only through σ-independent terms | G_h32 two R=35, 36, 37 |
| S2 | $X_2=F_{raw}/F_m$ | F_raw(R=36) | G_h32 two R=36 (shared with S3) |

No G_h32 single0 solve is needed: E1 cancels in $D_1$ and $Q_1$ is σ-independent (its committed string, `ladder.csv:23`, is used as-is).

## 5. Bound route and evaluation

Stage-1 route (t1224-4a0c60 REPORT §3): Lemma 1, Corollary 2, Proposition 3 re-used; premises re-checked on every new matrix. For each solve and functional $J$: enclosure $J(\sigma^*)\in[\hat J-\eta_J-\rho_J,\ \hat J-\eta_J+\rho_J]$. `F_raw` and `F_ext` differ by a σ-independent constant, so they share gradient, quadratic part, η and ρ. $E_1$ enters $F_N$ through the monotone map $E\mapsto -E^2/(4\pi R_0^2)$ on $E>0$ (interval image). Ratios: box-corner propagation (each box excludes 0 in the denominator; the separate solves are independent linear systems, so the box is the product of the separate enclosures). $B^{\rm alg}_k=100\max_{\rm corners}|X_k(\text{corner})-\hat X_k|$, with $\hat X_k$ evaluated at the centre $\hat J$.

Evaluation rounding allowance $B^{\rm eval}_k$ (added, not optional): $|\mathrm{fl}(E)-E(\hat\sigma)|\le\gamma_{N+24}E_{\rm abs}$, $|\mathrm{fl}(F)-F(\hat\sigma)|\le\gamma_{N_r+48}F_{\rm abs}$ (sums of absolute summands printed by the tool), propagated through the same corners, plus $64u\,|X_k|$ for the scalar Python arithmetic. **Verdict quantity:** $B_k=B^{\rm alg}_k+B^{\rm eval}_k$.

## 6. Verdict rules (per cell and quantity)

- **NOT-RUN (operational)**: a required solve was not run, timed out (per-job hard limit 540 s), or the tool crashed. Not a scientific verdict.
- **NOT-CERTIFIED**: any of — a committed reproduction string (§7) not matched bit-for-bit; any row unassigned, positive off-diagonal or non-positive diagonal; barrier not certified (slack ≤ 0 or $v_{\min}\le0$); control (i) or (ii)/(ii-DWR) fails; any negative control (iii) not rejected.
- **BOUND-BELOW-MARGIN**: none of the above, and $B_k<$ margin.
- **BOUND-EXCEEDS-MARGIN**: none of the above, and $B_k\ge$ margin. This means only that this route does not decide the verdict.

Control (iv) (proxy consistency) is reported, never used as the bound: $B_k$ is compared with the committed cap-5000-versus-converged difference `delta_pp` (`verdict.csv:72`, `:28`, `:29`), and the certified $\max v$ with the solver's `sigma_err_est`. A (iv) inconsistency is reported as a finding but does not alter the preregistered verdict.

## 7. Reproduction strings (`data/lab/b6d/stage2/ladder.csv`, cap 1000000 rows)

Fields compared as strings: E_tot, F_ext, F_raw, Q_tot (`%.15e`), n, max_update, res_max (`%.6e`), Lr (`%.10f`), S1_omega, S1_C_1d (`%.17g`).

| solve | line | E_tot | F_ext | F_raw | n | max_update | res_max |
|---|---|---|---|---|---|---|---|
| G_r52 single0 | 43 | 2.535915208560349e+01 | 4.198640272938692e-03 | 4.198640272938692e-03 | 13202 | 9.999668e-12 | 6.394529e-10 |
| G_r52 two 36 | 59 | 4.928806428808004e+01 | -4.027934457027100e-02 | -3.221585161175233e-02 | 16502 | 9.996781e-12 | 6.393606e-10 |
| G_h32 two 35 | 37 | 4.925355923702718e+01 | -4.211549995638641e-02 | -3.645457007453370e-02 | 12550 | 9.992895e-12 | 3.900463e-10 |
| G_h32 two 36 | 39 | 4.929380616909746e+01 | -3.985631591802492e-02 | -3.422934198407739e-02 | 12591 | 9.999335e-12 | 3.903083e-10 |
| G_h32 two 37 | 41 | 4.933187073809297e+01 | -3.777840580464311e-02 | -3.218596621384425e-02 | 12633 | 9.995005e-12 | 3.901234e-10 |

Plus the derived committed estimator strings (`verdict.csv:72,28,29`: 2.00649, 1.0891861, −1.8918307), compared at their printed precision.

## 8. Solver and tool

Solver: the unmodified stage-2a source `sim/lab/b6d/e7_two_body_b6d.cpp` (SHA-256 `2f876b865049b993cee92ae9d850b0e8b1166885ff6dd5d979a71a28b558b4a4`), textually included by `sim/lab/b6d/alg_bound_s2_t1225-03ddfb/algb2.cpp`, built with `g++ -O3 -std=c++17 -Wall` (default contraction, as the committed stage-2a build; stage-1 deviation D4 explains why).

## 9. Controls

(i) assembly vs `residual_sigma`; (ii) manufactured-solution componentwise and DWR tests for E_tot, F_ext and F_raw on every solve; GRADCHECK identities for E_tot, F_ext, F_raw, and (Python) for $F_N(E)$ and the ratios; (iii) shifted barrier, understated norm, half barrier, and sign flip where discriminating (non-discriminating cases are a stated limitation, not a pass); (iv) as in §6.

## 10. Runtime gate and order

Invocation ends at about 09:28Z (60 min from 08:28Z). Order: S4 first (G_r52 single0 and R=36 in parallel, one foreground command). The S3/S2 batch (G_h32 R=35, 36, 37 in parallel) starts only if at least 20 minutes of the invocation remain at its start; otherwise S3 and S2 are NOT-RUN (operational). S1 (G_h16) is out of scope.
