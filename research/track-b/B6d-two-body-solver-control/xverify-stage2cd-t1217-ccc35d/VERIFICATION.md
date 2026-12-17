# Independent Cross-Provider Verification Report — B6d Stages 2c and 2d (`t1217-ccc35d`)

- **Protocol:** [`PREREG_XVERIFY.md`](PREREG_XVERIFY.md), frozen over LF bytes at `2026-12-17T09:48:11Z` with SHA-256 `ad7ab0e5738376a077d603d2d667e5d3496193c674a8118e33e32305995c3e87` in [`PREREG_XVERIFY.sha256.txt`](PREREG_XVERIFY.sha256.txt). Freeze-before-compute timing is self-attested because this sanitized workspace has no Git history (`[MODEL_ASSUMPTION]`). `PREREG_XVERIFY.md` was not edited after freezing.
- **Independence:** All verification scripts under `sim/lab/b6d/xverify_stage2cd_t1217-ccc35d/` were written clean-room from `B6c/PLAN.md` §2/§5/A1, `PREREG_STAGE2.md` §6, `PREREG_STAGE2C.md` §7–§9, and `PREREG_STAGE2D.md` §2/§4/§6–§7. Neither `sim/lab/b6d/stage2c/run_stage2c.py` nor `sim/lab/b6d/stage2d/run_stage2d.py` was imported, executed, copied, or read. No artifact of record, draft, register entry, or frozen threshold was modified.
- **Toolchain:** `g++` Apple clang version 21.0.0 (`clang-2100.3.34.2`, `arm64-apple-darwin25.6.0`), `Python 3.14.8` (standard library only, all scripts runnable with `python3 -I`).
- **Epistemic labels:** Every substantive statement carries one of `[ESTABLISHED]`, `[MODEL_ASSUMPTION]`, `[DERIVATION]`, `[CONDITIONAL_CONSTRUCTION]`, `[NUMERICAL_OBSERVATION]`, `[HYPOTHESIS]`, or `[OPEN_QUESTION]`.
- **N3 scope (applies globally unless otherwise stated):** `[MODEL_ASSUMPTION]` Every numerical and analytical result in this report concerns exclusively the in-phase S1+S1 constrained adiabatic superposition of classical M-FLS with only $\sigma$ relaxed, on the specified finite axisymmetric finite-difference grids, under the red-black SOR max-update stopping rule (`tol=1e-11`, with stage-2c tolerance proxy `u_alg = 1.702e-08` treated strictly as a stopping-tolerance proxy, not an algebraic-error bound), the analytic two-monopole exterior tail in $F_{\rm corr}$, and the two computational Robin exterior conditions (`origin` and `two`, neither designated correct). Nothing here is generalized to stationary two-body dynamics, gravity, other configurations or model classes, or the foundational Dynamic-Space Hypothesis. This verifier certifies or refutes committed claims against frozen rules; it never relabels a verdict of record.

---

## Executive Summary

- `[NUMERICAL_OBSERVATION]` (`python3 -I sim/lab/b6d/xverify_stage2cd_t1217-ccc35d/xverify_extrapolate.py`) **W1 Extrapolation:** Independent recomputation of all 28 rows of `data/lab/b6d/stage2d/extrapolation.csv` (from `stage2d/ck_rows.csv` for the 3 new grids, `stage2c/ladder.csv` and `stage2c/ck_rows.csv` for the 6 reused grids, and `u_alg = 1.702e-08` from `stage2c/tolerance.csv`) yields **0/28 disagreements** to exact printed precision. Both `X3` limit sub-verdicts (`two`: $+1.9194 \pm 0.0303$ pp; `origin`: $+1.9234 \pm 0.0951$ pp), the joint `X3` limit verdict (`UNDECIDED`), the BC comparison (`BC-CONSISTENT-LIMIT`, $|\Delta|/(U_{\rm tc}+U_{\rm or}) = 0.032$), and the inadmissible descriptive `X1`/`X2` rows are confirmed.
- `[NUMERICAL_OBSERVATION]` (`python3 -I sim/lab/b6d/xverify_stage2cd_t1217-ccc35d/xverify_controls.py`) **W1 Controls:** All 4 pre-registered synthetic ladders (`C1`–`C4`, matching `stage2d/control.csv` identically) and all 5 verifier-specific negative/boundary controls (`V-N1a`, `V-N1b`, `V-N2`, `V-N3`, `V-N4`) **PASS** (9/9). In particular, shifting either a synthetic ladder (`V-N1a`) or the empirical stage-2d `X3` ladder (`V-N1b`, $+0.15$ pp) so $v_c - U_c > 1.9$ pp returns `BOUND-FAILS-IN-LIMIT`.
- `[NUMERICAL_OBSERVATION]` (`python3 -I sim/lab/b6d/xverify_stage2cd_t1217-ccc35d/xverify_rescore.py`) **W2 Re-scoring:** Independent re-scoring of B6c tests `(a1)`, `(a2)`, `(a3)` (with $h$-Richardson ratio), `(a)`, `(b)`, `(c)`, `(c@2%)`, and the F1 cell from `data/lab/b6d/stage2/ladder.csv` and `data/lab/b6d/stage2b/ladder.csv` reproduces all **206/206 rows** of `data/lab/b6d/stage2c/rescore.csv` with **0 exact-string mismatches** (origin F1 control $+2.0065\%$ FAIL; two-centre F1 $-0.2402\%$ PASS; all two-centre tests PASS).
- `[DERIVATION]` **W3 Derivation Audit (B6D-35):** Verdict **`CONFIRMED-WITH-CORRECTION`**. Every mathematical step of `REPORT_STAGE2D.md` §6.3 (continuum Robin form, energy identity D1, weighted flux identity $2\delta E = \oint(\varphi-e)G\,dS$, exterior cancellation $\oint\Phi G\,dS = 0$, $O(L^{-5})$ upper order for $\delta E$ and $\delta D_1$, vanishing $O(L^{-3})$ central response, $O(L^{-4})$ boundary-scale stress conditional on N4, and $O(L^{-2})$ tail term conditional on N2) is sound and verified (including independent 4-point Gauss-Legendre quadrature with $|W/U| \le 5.4\times 10^{-17}$ and a coercivity proof bounding the scattering remainder $w=e-E=O(L^{-5})$). **Required correction:** `CLAIMS_REGISTER.md:649` misstates *"the reference and error fields harmonic and decaying outside the box"*; the error field $e$ exists only inside $\Omega$, and the phrase must name the reference field $\Phi$ and infinite-domain exterior field $\varphi = 1 - \sigma_\infty$. Unstated/inherited premises (D1, P5, coercivity/scattering bound, fixed aspect ratio & $L_z > R/2$, inner-region stress matching) are catalogued in §3.
- `[NUMERICAL_OBSERVATION]` (`python3 -I sim/lab/b6d/xverify_stage2cd_t1217-ccc35d/xverify_manifests.py`) **W4 Manifests:** `data/lab/b6d/stage2c/SHA256SUMS.txt` verifies **12/12** raw and LF-normalised; `data/lab/b6d/stage2d/SHA256SUMS.txt` verifies **16/16** raw and LF-normalised; `PREREG_STAGE2C.md` and `PREREG_STAGE2D.md` match their `.sha256.txt` files raw and LF; `data/lab/b6d/stage2b/SHA256SUMS.txt` (9 data files, B6D-26) matches **2/9** raw (`summary.txt`, `posthoc.txt`) and **7/9** only after LF→CRLF conversion (the 7 CSVs). Direct code inspection confirms `posthoc.txt` is written with LF by `sim/lab/b6d/stage2b/posthoc.py:55`, not by `run_stage2b.py`, yielding **`CONFIRMED-WITH-CORRECTION`** for B6D-26.
- `[NUMERICAL_OBSERVATION]` (`python3 -I sim/lab/b6d/xverify_stage2cd_t1217-ccc35d/xverify_reexec.py`) **W5 Confirmatory Re-execution:** Rebuilding unmodified `sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp` (SHA-256 `6e55f910…72f5`) and running 4 foreground `S125_H25` gate solves (`single0` and `two R=24` under `bc=two` and `bc=origin`) reproduces **4/4 solves, 44/44 fields each (176/176 comparisons)** as **STRING-IDENTICAL** against both `stage2d/ck_rows.csv` and `stage2c/ck_rows.csv` (`max_rel = 0.000e+00`, aggregate wall time `32.11 s` $\ll 300$ s cap).
- `[DERIVATION]` **W6 Per-Claim Verdicts & Draft Audit:** Across **B6D-21 to B6D-37** (17 entries), **15 are `CONFIRMED`** and **2 are `CONFIRMED-WITH-CORRECTION`** (`B6D-26`, `B6D-35`); 0 `MISSING-PREMISE`, 0 `ERROR-FOUND`, 0 `NOT_CHECKED`. The draft audit finds **one direct contradiction (major)** in `TECHNICAL_REPORT.md` §7.3 (`L688`, propagating into §7.11 `U7-15` `L775` and §7.12 `U7-38`/`U7-39` `L803`–`L804`), which still claim that the B6c tests were *not re-scored* under the two-centre condition (contradicting B6D-22, B6D-23, B6D-24), plus **one minor scope slip** in `POPULAR_SCIENCE_ARTICLE.md` §5 (`L65`), where the shrinking-gap sentence does not restrict "this is a finite-box result" to $X_3$ at $R_0=24$.

---

## 1. W1 — Independent Extrapolation Re-implementation and Controls

### 1.1 Extrapolation Re-computation (`xverify_extrapolate.py`)

- `[NUMERICAL_OBSERVATION]` Command:
  ```bash
  python3 -I sim/lab/b6d/xverify_stage2cd_t1217-ccc35d/xverify_extrapolate.py
  ```
  Output artifact: [`data/lab/b6d/xverify_stage2cd_t1217-ccc35d/extrapolation_recomputed.csv`](../../../../data/lab/b6d/xverify_stage2cd_t1217-ccc35d/extrapolation_recomputed.csv).
- `[NUMERICAL_OBSERVATION]` (`xverify_extrapolate.py`) Cross-checking all 18 `(grid, bc)` cells of `data/lab/b6d/stage2d/ladder.csv` against independent `Xcell` evaluation of `data/lab/b6d/stage2d/ck_rows.csv` (for `S125_H16`, `S150_H20`, `S150_H16`) and `data/lab/b6d/stage2c/ladder.csv` (plus `data/lab/b6d/stage2c/ck_rows.csv` where present: `S100_H20`, `S125_H25`, `S150_H25`) yields **0 mismatches** across `X1`, `X2`, `X3`, `Fcorr`, `D1`, and `FN`.
- `[NUMERICAL_OBSERVATION]` (`xverify_extrapolate.py`) Comparing all 28 recomputed rows against `data/lab/b6d/stage2d/extrapolation.csv` yields **0 disagreements** (exact string match on every admissibility flag, `x_inf` to `.10f`, `u` to `.3e`, `order` to `.4f`, `note`, and both `VERDICT` rows):

| Quantity / Step | Two-centre (`two`) | Origin-centred (`origin`) | Committed match |
|---|---|---|---|
| $X_3$ $h$-orders $p(s)$ at $s=1, 1.25, 1.5$ | `2.6171`, `2.2697`, `2.1424` | `2.5448`, `2.2558`, `2.1377` | Exact (6/6) |
| $X_3$ $x_h^\infty(s)$ at $s=1, 1.25, 1.5$ | `1.0193749328`, `1.0193110068`, `1.0192759171` | `1.0155554223`, `1.0177244599`, `1.0185048030` | Exact (6/6) |
| $X_3$ $u_h(s)$ (fraction) at $s=1, 1.25, 1.5$ | `1.119e-04`, `1.804e-04`, `2.203e-04` | `1.223e-04`, `1.840e-04`, `2.217e-04` | Exact (6/6) |
| $X_3$ $L$-order $q$ | `1.9492` | `3.9924` | Exact (2/2) |
| $X_3$ $x_c^\infty$ ($x_c^\infty - 1$ in pp) | `1.0191936851` (`+1.9194` pp) | `1.0192336007` (`+1.9234` pp) | Exact (2/2) |
| $X_3$ $u_L$ (fraction / pp) | `8.223e-05` (`0.0082` pp) | `7.288e-04` (`0.0729` pp) | Exact (2/2) |
| $X_3$ $U_c = \max_s u_h + u_L + u_{\rm alg}$ | `3.025e-04` (`0.0303` pp) | `9.505e-04` (`0.0951` pp) | Exact (2/2) |
| $X_3$ sub-verdict (interval in pp) | `UNDECIDED` (`[1.8891, 1.9496]`) | `UNDECIDED` (`[1.8283, 2.0184]`) | Exact (2/2) |
| Joint `X3` limit verdict | `UNDECIDED` | — | Exact |
| BC comparison verdict | `BC-CONSISTENT-LIMIT` (`|\Delta|/(U_{\rm tc}+U_{\rm or})=0.032`) | — | Exact |
| Descriptive $X_1$ | Inadmissible ($s=1.25$: $p=0.2960 \notin [0.5,4]$; $s=1.5$ flat) | Inadmissible ($s=1.25$: $p=0.2302 \notin [0.5,4]$; $s=1.5$ flat) | Exact (8/8) |
| Descriptive $X_2$ | Inadmissible ($s=1$ no root in $(10^{-6},8)$; $s=1.5$ $p=4.6359$; $s=1.25$ flat) | Inadmissible ($s=1$ no root in $(10^{-6},8)$; $s=1.5$ $p=4.4237$; $s=1.25$ flat) | Exact (8/8) |

- `[NUMERICAL_OBSERVATION]` (`xverify_extrapolate.py`) Every numeric line of `data/lab/b6d/stage2d/summary.txt` (including all per-grid $100(X_3^{\rm tc}-X_3^{\rm or})$ gaps: at $h=0.25$: `+0.3841, +0.1593, +0.0774` pp; at $h=0.20$: `+0.3835, +0.1591, +0.0773` pp; at $h=0.16$: `+0.3830, +0.1590, +0.0773` pp) matches identically. Minor cosmetic note (not a CSV disagreement): `REPORT_STAGE2D.md:30–31, 33` sums rounded 4-decimal numbers (`1.9194 + 0.0303 = 1.9497`, `1.9234 + 0.0951 = 2.0185`, `0.0303 + 0.0951 = 0.1254`), whereas unrounded sums round to `1.9496`, `2.0184`, and `0.1253` (`CLAIMS_REGISTER.md` B6D-30 and B6D-32 print `1.9194`, `0.0303`, `1.9234`, `0.0951`, and `0.125`, all exact).

### 1.2 Synthetic and Verifier-Specific Controls (`xverify_controls.py`)

- `[NUMERICAL_OBSERVATION]` Command:
  ```bash
  python3 -I sim/lab/b6d/xverify_stage2cd_t1217-ccc35d/xverify_controls.py
  ```
  Output artifact: [`data/lab/b6d/xverify_stage2cd_t1217-ccc35d/controls.csv`](../../../../data/lab/b6d/xverify_stage2cd_t1217-ccc35d/controls.csv).
- `[NUMERICAL_OBSERVATION]` (`xverify_controls.py`) All 9 controls **PASS**:

| Case | Type | Returned limit verdict | Returned BC verdict | Result |
|---|---|---|---|---|
| `C1` | Pre-registered (`tc=1.0200, or=1.0170`) | `UNDECIDED` | `BC-INCONSISTENT-LIMIT` | `PASS` (matches `stage2d/control.csv`) |
| `C2` | Pre-registered (`both=1.0230`) | `BOUND-FAILS-IN-LIMIT` | `BC-CONSISTENT-LIMIT` | `PASS` (matches `stage2d/control.csv`) |
| `C3` | Pre-registered (`both=1.0150`) | `BOUND-HOLDS-IN-LIMIT` | `BC-CONSISTENT-LIMIT` | `PASS` (matches `stage2d/control.csv`) |
| `C4` | Pre-registered (`S125 +5e-4` non-monotone) | `NOT-EXTRAPOLABLE` | `BC-NOT-DETERMINED` | `PASS` (matches `stage2d/control.csv`) |
| `V-N1a` | Verifier negative control (`both=1.0210`, $v-U=2.0428>1.9$) | `BOUND-FAILS-IN-LIMIT` | `BC-CONSISTENT-LIMIT` | `PASS` |
| `V-N1b` | Verifier negative control (stage-2d `X3` shifted `+0.15` pp; $v_{\rm tc}-U_{\rm tc}=2.0391$, $v_{\rm or}-U_{\rm or}=1.9783$) | `BOUND-FAILS-IN-LIMIT` | `BC-CONSISTENT-LIMIT` | `PASS` |
| `V-N2` | Verifier straddling borderline (`both=1.0192`, $U=0.0572$ pp) | `UNDECIDED` | `BC-CONSISTENT-LIMIT` | `PASS` |
| `V-N3` | Verifier flat-exception trigger ($a=b=10^{-5}$, all $|d|<10^{-5}$) | `BOUND-HOLDS-IN-LIMIT` | `BC-CONSISTENT-LIMIT` | `PASS` (`flat_triggered=1`) |
| `V-N4` | Verifier out-of-range order ($p=5.0 \notin [0.5,4]$) | `NOT-EXTRAPOLABLE` | `BC-NOT-DETERMINED` | `PASS` |

---

## 2. W2 — Independent Stage-2c B6c & F1 Re-scoring (`xverify_rescore.py`)

- `[NUMERICAL_OBSERVATION]` Command:
  ```bash
  python3 -I sim/lab/b6d/xverify_stage2cd_t1217-ccc35d/xverify_rescore.py
  ```
  Output artifact: [`data/lab/b6d/xverify_stage2cd_t1217-ccc35d/rescore_recomputed.csv`](../../../../data/lab/b6d/xverify_stage2cd_t1217-ccc35d/rescore_recomputed.csv).
- `[NUMERICAL_OBSERVATION]` (`xverify_rescore.py`) Reading the final-checkpoint (`cap=1000000`) converged rows of `data/lab/b6d/stage2/ladder.csv` (origin-centred) and `data/lab/b6d/stage2b/ladder.csv` (two-centre) on the six-grid retest set `{G_h16, G_h32, G_r52, G_r80, G_ref, G_z60}` at $R_0\in\{24,30,36\}$, all **206/206 rows** of `data/lab/b6d/stage2c/rescore.csv` are reproduced with **0 exact-string mismatches**:
  - Origin control (B6D-21): reproduces registered F1 cell `G_r52, R0=36` as $X_1-1 = +2.006490\%$ (`2.0065%`, FAIL against 2%), and all six-grid outcomes (`a1` PASS, `a2` PASS, `a3` FAIL, `a` FAIL, `b` FAIL, `c` FAIL, `c2` FAIL, `F1` FAIL).
  - Two-centre re-scoring (B6D-22, B6D-23): all tests `(a1)`, `(a2)`, `(a3)` (worst cell `G_r80, R0=24` `+0.4340%`; $h$-Richardson `+0.4508% / -0.2725% / -0.1710%` with observed orders $p = 0.727, 0.372, 0.319$), `(a)`, `(b)` (worst `G_r80, R0=24` `+0.4581%`), `(c)` and strict-2% `(c2)` (worst `G_r52, R0=24` `+1.9312%` against $T(R_0) = 2\%$, since $2s(R_0) \le 0.1042\%$), and the F1 cell (`G_r52, R0=36`: $X_1-1 = -0.2402\%$, PASS) **all PASS** under `two`, changing verdicts on `(a3)`, `(a)`, `(b)`, `(c)`, `(c2)`, and `F1`.
- `[DERIVATION]` (Premises: W2 results above, frozen B6c definitions, and B6D-19): B6D-24 follows without gap—the registered test-(a)/F1 failure (B6D-05) and six-grid (b)/(c) failures (B6D-06) depend on the computational exterior condition, cannot be stated as condition-independent, and neither condition is selected as correct.

---

## 3. W3 — Premise-by-Premise Audit of B6D-35 (`REPORT_STAGE2D.md` §6.3)

**Overall Verdict for B6D-35:** **`CONFIRMED-WITH-CORRECTION`**

### 3.1 Step-by-Step Mathematical Verification

1. `[DERIVATION]` **Continuum Robin form (Premise B) vs solver source (`sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp:266–287, 326–336`):**
   At $m_\sigma = 0$, `bc_alpha_lat` and `bc_alpha_ax` evaluate $\alpha = h \kappa$, where:
   - `mode == 0` (`origin`): $\kappa_{\rm or} = (\hat n \cdot \hat r)/r = -\partial_n(1/r)/(1/r)$, so $B_{\rm or}\Phi_{\rm or} \equiv (\partial_n + \kappa_{\rm or})(1/r) = 0$ identically on all three cylinder faces.
   - `mode == 1` (`two`): $\kappa_{\rm tc} = \frac{1/r_A}{1/r_A+1/r_B}\frac{\hat n\cdot\hat r_A}{r_A} + \frac{1/r_B}{1/r_A+1/r_B}\frac{\hat n\cdot\hat r_B}{r_B} = -\partial_n\Phi_{\rm tc}/\Phi_{\rm tc}$ for $\Phi_{\rm tc} = 1/r_A + 1/r_B$ (with $n_X > 0$ on axial faces since $L_z > R/2$), so $B_{\rm tc}\Phi_{\rm tc} = 0$ identically on all faces.
   - The discrete update $\sigma_b = (\sigma_{b-1}+\alpha)/(1+\alpha)$ rearranges to $(\sigma_b - \sigma_{b-1})/h = \kappa(1-\sigma_b)$, a **first-order one-sided** discretization of $B(1-\sigma) = 0$, with axial faces overwriting the two corner rings $(\rho=L_r, z=\pm L_z)$. Both §6.3 and B6D-35 explicitly disclaim analysis of the discrete stencil.
2. `[DERIVATION]` **Energy identity D1 (`e7_two_body_b6d_bc2.cpp:421–422, 590–591`):**
   `E_int_pot + E_sig_exact` $= \sum [\sigma^2 + (1-\sigma)\sigma]\psi^2\,dV = \sum \sigma\psi^2\,dV$. With $\psi$ frozen (P1) and source tails outside $\Omega$ neglected (T), $\delta E = E_{\rm tot}[\sigma_{\rm box}] - E_{\rm tot}[\sigma_\infty] = \int_\Omega \psi^2 e\,dV$ is **algebraically exact** for the solver's energy estimator (does not require first-order linearization P6).
3. `[DERIVATION]` **Weighted flux identity $2\delta E = \oint_{\partial\Omega} (\varphi - e) G \, dS$:**
   With $\varphi = 1 - \sigma_\infty$ solving $\Delta\varphi = -V\sigma_\infty$ ($V=2\psi^2$) and $e = \sigma_{\rm box} - \sigma_\infty$ solving $\Delta e = Ve$ in $\Omega$ with $Be = B\varphi =: G$ on $\partial\Omega$, Green's second identity on $\Omega$ yields:
   $$\int_\Omega (\varphi \Delta e - e \Delta\varphi)\,dV = \int_\Omega V e (\varphi + \sigma_\infty)\,dV = \int_\Omega 2\psi^2 e\,dV = 2\delta E,$$
   $$\oint_{\partial\Omega} (\varphi\partial_n e - e\partial_n\varphi)\,dS = \oint_{\partial\Omega} \big[\varphi(G-\kappa e) - e(G-\kappa\varphi)\big]\,dS = \oint_{\partial\Omega} (\varphi - e) G \, dS.$$
   Exact (verified; $\kappa\varphi e$ cancels identically).
4. `[DERIVATION]` **Exterior cancellation $\oint_{\partial\Omega}\Phi G\,dS = 0$ and monopole subtraction:**
   On $\Omega^{\rm ext} = \mathbb{R}^3\setminus\overline\Omega$, both $\Phi$ (singularities strictly inside $\Omega$ because $L_z > R/2$) and $\varphi$ (harmonic outside $\Omega$ under premise T) satisfy $\Delta \Phi = \Delta\varphi = 0$ and decay as $O(1/r)$, with their $1/r$ monopoles cancelling in $\Phi\partial_r\varphi - \varphi\partial_r\Phi = O(r^{-4})$ on large spheres $S_{R_\infty}$. Green's second identity on $\Omega^{\rm ext}$ with $B\Phi = 0$ gives $\oint_{\partial\Omega}\Phi G\,dS = \oint_{\partial\Omega}(\Phi\partial_n\varphi - \varphi\partial_n\Phi)\,dS = 0$.
   - `[NUMERICAL_OBSERVATION]` (`python3 -I sim/lab/b6d/xverify_stage2cd_t1217-ccc35d/xverify_controls.py`) Independent composite 4-point Gauss-Legendre quadrature (200 panels/face on cylinder $(64,80)$, $R=24$) confirms $|W/U| \le 5.4\times 10^{-17}$ across all four test cases (`origin`: $P_2/r^3$ gives $U = -2.446036\times 10^{-4}$, $|W/U| = 6.6\times 10^{-18}$; point pair gives $U = -6.904680\times 10^{-2}$, $|W/U| = 3.0\times 10^{-18}$; `two`: $1/r$ gives $U = +3.181022\times 10^{-2}$, $|W/U| = 5.4\times 10^{-17}$; $P_2/r^3$ gives $U = -2.254842\times 10^{-4}$, $|W/U| = 1.2\times 10^{-17}$), matching `data/lab/b6d/stage2d/flux_check.csv` to 6–7 digits in $U$ and machine precision in $W$.
5. `[DERIVATION]` **$O(L^{-5})$ upper order for $\delta E$ and $\delta D_1$ (closed via coercivity):**
   Choosing $A = 2C'$ (`origin`) or $A = C'$ (`two`) cancels the monopole in $\varphi - A\Phi = O(QL^{-3})$ on $\partial\Omega$ (dipole vanishes by P2), where $Q = Q_{\rm tot} = \frac{1}{2}C'R^2 + Q_{\rm ind}$ (`origin`) or $Q = Q_{\rm res}$ (`two`), and $G = B(\varphi - A\Phi) = O(QL^{-4})$. While §6.3 asserts $e = O(QL^{-3})$ on $\partial\Omega$ without proof, **coercivity** ($V = 2\psi^2 \ge 0$ in $\Omega$, $\kappa \ge c_{\min}L^{-1} > 0$ on $\partial\Omega$ at fixed aspect ratio) provides an elementary rigorous bound: testing $\Delta e - Ve = 0$ against $e$ yields
   $$\int_\Omega (|\nabla e|^2 + V e^2)\,dV + \oint_{\partial\Omega}\kappa e^2\,dS = \oint_{\partial\Omega} e G \, dS \le \left(\oint_{\partial\Omega}\kappa e^2\,dS\right)^{1/2}\!\left(\oint_{\partial\Omega}\frac{G^2}{\kappa}\,dS\right)^{1/2},$$
   hence $\left|\oint_{\partial\Omega} e G\,dS\right| \le \oint_{\partial\Omega}(G^2/\kappa)\,dS = O(Q^2 L^{-8} \cdot L \cdot L^2) = O(Q^2 L^{-5})$. Together with $\left|\oint_{\partial\Omega}(\varphi-A\Phi)G\,dS\right| = O(Q^2 L^{-5})$, this rigorously proves $|\delta E| = O(Q^2 L^{-5})$ and therefore $\delta D_1 = -\frac{1}{2}[\delta E(R_0+1)-\delta E(R_0-1)] = O(L^{-5})$ at fixed $\Delta R = 1$. As B6D-35 states, this is an **upper order** (no nonzero $O(L^{-5})$ coefficient is derived).
6. `[DERIVATION]` **Vanishing $O(L^{-3})$ central response and scattering-remainder bound ($w = e - E = O(L^{-5})$):**
   Let $E$ solve the pure harmonic Robin problem $\Delta E = 0$ in $\Omega$, $BE = G$ on $\partial\Omega$. Green's second identity with $-\Delta\Phi_{\rm or} = 4\pi\delta(x)$ gives $4\pi E(0) = \oint_{\partial\Omega}\Phi_{\rm or} G\,dS = 0$; with $-\Delta\Phi_{\rm tc} = 4\pi[\delta(x-x_A)+\delta(x-x_B)]$ and P2 it gives $E(z_A)=E(z_B)=0$. By axisymmetry and P2, $\nabla E(0) = 0$, so $E(x) = O(QR^2 L^{-5})$ across the source region (for `tc`, $\partial_z E(z_A) = O(QRL^{-5})$). Decomposing $e = E + w$, the scattering remainder solves $\Delta w - Vw = VE$ in $\Omega$, $Bw = 0$ on $\partial\Omega$; testing against $w$ gives $\int_\Omega (|\nabla w|^2 + Vw^2)\,dV + \oint_{\partial\Omega}\kappa w^2\,dS \le \int_\Omega V E^2\,dV = O(Q^2 R^4 L^{-10})$, confirming $w = O(QR^2 L^{-5})$ everywhere in $\Omega$ and justifying §6.3's replacement of $e$ by $E$ at leading order. Hence the uniform-mode force response $2a_0 F_{\rm raw}$ is $O(L^{-5})$, confirming that the $O(L^{-3})$ origin terms of r0 D3 and r1 §6.2 do not exist.
7. `[DERIVATION]` **Boundary-scale midplane stress $\delta F_{\rm raw} = -4\pi C' Q L^{-4} k + O(L^{-5})$ and tail term:**
   On $z=0$, $\partial_z\sigma = 0$ (P2) and $\psi$ stress terms are negligible (P8; moreover $\delta(\sigma^2\psi^2)$ is doubly suppressed by $\psi^2(R/2)$ and $e=O(L^{-5})$). The quadratic error $-\pi\int_0^{L_r}(\partial_\rho e)^2\rho\,d\rho = O(Q^2 L^{-6})$ is sub-leading. For the first-order term $-2\pi\int_0^{L_r}\partial_\rho\sigma_\infty\,\partial_\rho e\,\rho\,d\rho$, substituting $\partial_\rho\sigma_\infty = 2C'\rho(\rho^2+R^2/4)^{-3/2} + \dots$, $\rho = Lu$, $\varepsilon = R/(2L)$, and $\partial_u\hat e(u,0) = c_2 u + O(u^3)$ (smooth and even near $u=0$, and smooth up to $u=L_r/L$ because $(\rho=L_r, z=0)$ lies in the smooth interior of the lateral face away from the corners) gives
   $$\delta F_{\rm raw} = -4\pi C' Q L^{-4}\int_0^{L_r/L} \frac{\partial_u\hat e(u,0)}{u}\,du + O(RL^{-5}),$$
   where the inner-region discrepancy satisfies $\int_0^\infty [t^3(t^2+1)^{-3/2}-1]\,dt = -2$ (finite, no logarithm), contributing $-2c_2 \varepsilon \cdot (-4\pi C' Q L^{-4}) = O(RL^{-5})$. Because $F_{\rm tail}$ uses fixed $C_{\rm 1d}$, $\delta X_3^{\rm BC} = -X_3\delta F_{\rm raw}/F_{\rm corr} + O(L^{-5}) = O(L^{-4})$ **if N4 ($k \neq 0$, open) holds**. The tail-charge mismatch adds $+2\pi(C'^2 - C_{\rm 1d}^2)/(L_r^2|F_\infty|) X_3^\infty = O(L^{-2})$ **if N2 ($C'_\infty \neq C_{\rm 1d}$, open) holds**.

### 3.2 Exact Correction and Unstated/Inherited Premises in B6D-35

- **Correction required in `CLAIMS_REGISTER.md:649` (B6D-35):** The register entry reads *"the reference and error fields harmonic and decaying outside the box, with the source tails neglected (T)"*. That is inaccurate: the error field $e = \sigma_{\rm box} - \sigma_\infty$ is defined **only inside the box $\Omega$**. The exterior Green's identity (`REPORT_STAGE2D.md:173`) uses the **reference field $\Phi$** and the **infinite-domain exterior field $\varphi = 1 - \sigma_\infty$**, both of which are harmonic and decaying on $\mathbb{R}^3\setminus\overline\Omega$ under (T).
- **Unstated or inherited premises explicitly identified:**
  1. **D1 (solver energy estimator):** $\delta E = \int_\Omega \psi^2 e\,dV$ holds because the solver evaluates `E_sig_exact` as an all-space source integral (`e7_two_body_b6d_bc2.cpp:421–422`), rather than $\frac{1}{2}\int_\Omega|\nabla\sigma|^2\,dV$ (which would carry a boundary term). Cited in `REPORT_STAGE2D.md:171`, omitted from the premise list of `CLAIMS_REGISTER.md:649`.
  2. **P5 ($h$-step taken first, from `PREREG_STAGE2D.md` §8):** Relating the continuum $O(L^{-4})$ derivation to the discrete ladder's $L$-step order $q$ requires assuming the $h$-extrapolation removes mixed $h^a L^{-b}$ terms from the solver's first-order one-sided Robin stencil and $L_r = L_\rho - h$. Dropped from §6.3's premise list and from B6D-35 (though both disclaim analysis of the discrete boundary stencil).
  3. **Coercivity & geometry ($V \ge 0$, $\kappa \ge c_{\min}L^{-1} > 0$, fixed aspect ratio, $L_z > R/2$, axisymmetry):** Holds automatically for M-FLS and the tested boxes, and is needed to rigorously justify $e|_{\partial\Omega} = O(QL^{-3})$ in weighted $L^2$ and the scattering-remainder bound $w = e - E = O(QR^2 L^{-5})$.
  4. **Inner-region midplane-stress matching:** Needed to replace $\partial_\rho\sigma_\infty$ by $2C'/\rho^2$ with an $O(RL^{-5})$ (no-log) remainder; verified above.

---

## 4. W4 — Read-Only Manifest Verification (`xverify_manifests.py`)

- `[NUMERICAL_OBSERVATION]` Command:
  ```bash
  python3 -I sim/lab/b6d/xverify_stage2cd_t1217-ccc35d/xverify_manifests.py
  ```
  Output artifact: [`data/lab/b6d/xverify_stage2cd_t1217-ccc35d/manifest_check.csv`](../../../../data/lab/b6d/xverify_stage2cd_t1217-ccc35d/manifest_check.csv).
- `[NUMERICAL_OBSERVATION]` (`xverify_manifests.py`) Every file in both target manifests verifies cleanly over delivered bytes, and all original manifests remain unmodified:
  - `data/lab/b6d/stage2c/SHA256SUMS.txt`: **12/12** `raw_match`, **12/12** `lf_match`, **0/12** `crlf_match` (all files have 0 CRLF bytes).
  - `data/lab/b6d/stage2d/SHA256SUMS.txt`: **16/16** `raw_match`, **16/16** `lf_match`, **0/16** `crlf_match` (all files have 0 CRLF bytes). Moreover, `stage2d/control.csv` and `stage2c/control.csv` share the exact SHA-256 `4a8fe893ce443c3f276165c974cb9facc05245ba864ca75eb295fdb97cd6292c` (byte-identical).
  - `PREREG_STAGE2C.sha256.txt` (`bcbb283f…d770`) and `PREREG_STAGE2D.sha256.txt` (`436de593…0643`): both **1/1** `raw_match` and `lf_match`.
  - `data/lab/b6d/stage2b/SHA256SUMS.txt` (first 9 data files, for **B6D-26**): **2/9** `raw_match` and `lf_match` (`summary.txt`, `posthoc.txt`); **7/9** `crlf_match` (`gate.csv`, `control.csv`, `pilot.csv`, `ladder.csv`, `verdict.csv`, `drift.csv`, `timing.csv`), all 9 having 0 CRLF bytes in the snapshot.
- `[DERIVATION]` (Premises: W4 digest table above; `sim/lab/b6d/stage2b/run_stage2b.py:62, 182, 208, 252, 480, 482, 483`; `sim/lab/b6d/stage2b/posthoc.py:55`): The B6D-26 conclusion that the stage-2b manifest mismatch is purely a line-ending effect is **confirmed**, with one premise correction: `run_stage2b.py` writes the 7 CSVs with default `csv.writer` CRLF and writes `summary.txt` with LF (`line 483`), while `posthoc.txt` is written with LF by `sim/lab/b6d/stage2b/posthoc.py:55`, not by `run_stage2b.py`.

---

## 5. W5 — Bounded Confirmatory Re-execution (`xverify_reexec.py`)

- `[NUMERICAL_OBSERVATION]` Command:
  ```bash
  python3 -I sim/lab/b6d/xverify_stage2cd_t1217-ccc35d/xverify_reexec.py
  ```
  Output artifact: [`data/lab/b6d/xverify_stage2cd_t1217-ccc35d/reexec.csv`](../../../../data/lab/b6d/xverify_stage2cd_t1217-ccc35d/reexec.csv).
- `[NUMERICAL_OBSERVATION]` (`xverify_reexec.py`) Unmodified solver `sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp` verified at SHA-256 `6e55f910612c57df760b8f38812a2cd655e3d535ba852d752f883a68392f72f5` and compiled with `g++ -O3 -std=c++17 -Wall` into `$LAB_SCRATCH/xverify_stage2cd/bin/e7_two_body_b6d_bc2` (build exit 0, `0.98 s`). All 4 pre-registered `S125_H25` gate solves ran sequentially in the foreground (per-solve cap 120 s, aggregate cap 300 s):

| Job (`S125_H25`, $L_\rho=80, L_z=100, h=0.25$, `tol=1e-11`) | Wall (s) | Fields compared | Match vs `stage2d/ck_rows.csv` | Match vs `stage2c/ck_rows.csv` | Max rel diff |
|---|---|---|---|---|---|
| `S125_H25__single0_0__two__tol1e-11` | 7.66 | 44 | `IDENTICAL` (44/44) | `IDENTICAL` (44/44) | `0.000e+00` |
| `S125_H25__two_24__two__tol1e-11` | 8.26 | 44 | `IDENTICAL` (44/44) | `IDENTICAL` (44/44) | `0.000e+00` |
| `S125_H25__single0_0__origin__tol1e-11` | 7.51 | 44 | `IDENTICAL` (44/44) | `IDENTICAL` (44/44) | `0.000e+00` |
| `S125_H25__two_24__origin__tol1e-11` | 8.69 | 44 | `IDENTICAL` (44/44) | `IDENTICAL` (44/44) | `0.000e+00` |

- `[NUMERICAL_OBSERVATION]` (`xverify_reexec.py`) Aggregate wall time: `32.11 s` (cap 300 s). *Execution disclosure (not a protocol deviation):* an initial invocation of `xverify_reexec.py` (`32.40 s`) matched all 42/42 `CK` fields identically but left `S1_omega` and `S1_C_1d` blank because the wrapper expected `omega=`/`C_1d=` prefixes instead of the solver's positional `S1,omega,E_1d,Q_1d,C_1d,R_rms` format (`e7_two_body_b6d_bc2.cpp:1150`); after fixing the parser, the clean run above (`32.11 s`; combined solve time `64.51 s` $\ll 300$ s) matched 44/44 fields across all 4 solves bit-for-bit.

---

## 6. W6 — Per-Claim Verdict Table (B6D-21 to B6D-37), Draft Mismatches & Post Hoc Analysis

### 6.1 Per-Claim Verdict Table (`verdicts.csv`)

Machine-readable copy: [`data/lab/b6d/xverify_stage2cd_t1217-ccc35d/verdicts.csv`](../../../../data/lab/b6d/xverify_stage2cd_t1217-ccc35d/verdicts.csv).

| Claim | Stage | Verdict | Register Line | Independent Evidence & Findings |
|---|---|---|---|---|
| **B6D-21** | 2c | `CONFIRMED` | `CLAIMS_REGISTER.md:635` | `[NUMERICAL_OBSERVATION]` W2 `rescore_recomputed.csv`: 99/99 origin rows match `stage2c/rescore.csv` identically; origin F1 $\|X_1-1\|=2.0065\%$ FAIL reproduces registered stage-2a six-grid outcomes. |
| **B6D-22** | 2c | `CONFIRMED` | `CLAIMS_REGISTER.md:636` | `[NUMERICAL_OBSERVATION]` W2 `rescore_recomputed.csv`: 99/99 two-centre rows and 8/8 `VERDICT` rows match identically. `(a1),(a2),(a3),(a),(b),(c),(c2)` all PASS under `two`; `(a3),(a),(b),(c)` (plus `c2`, `F1`) flip from FAIL; smallest margin is `(c)` at `G_r52, R0=24` ($X_3-1=+1.9312\%$ vs $2\%$). |
| **B6D-23** | 2c | `CONFIRMED` | `CLAIMS_REGISTER.md:637` | `[NUMERICAL_OBSERVATION]` W2 `rescore_recomputed.csv`: F1 cell (`G_r52, R0=36`) gives $+2.0065\%$ FAIL (`origin`) and $-0.2402\%$ PASS (`two`); stage-2c/2d ladders cover $R_0=24$ only, so no joint-limit result exists at $R_0=36$. |
| **B6D-24** | 2c | `CONFIRMED` | `CLAIMS_REGISTER.md:638` | `[DERIVATION]` Follows cleanly from verified B6D-21..23, frozen B6c definitions, and B6D-19: B6D-05 and B6D-06 failures depend on the computational exterior condition; neither condition is selected. |
| **B6D-25** | 2c | `CONFIRMED` | `CLAIMS_REGISTER.md:639` | `[NUMERICAL_OBSERVATION]` `stage2c/ladder.csv` (3/9 grids blank), `stage2c/pilot.csv` (`PARTIAL-GO`, $T_{\rm proj}=2529.7$ s), `stage2c/extrapolation.csv` (`NOT-EXTRAPOLABLE`, `BC-NOT-DETERMINED` operational), superseded by complete 9/9 stage-2d ladder (W1). |
| **B6D-26** | 2c | `CONFIRMED-WITH-CORRECTION` | `CLAIMS_REGISTER.md:640` | `[DERIVATION]` W4 `manifest_check.csv`: 2/9 stage-2b files match raw (`summary.txt`, `posthoc.txt`), 7/9 CSVs match only after LF→CRLF; mismatch is purely line-ending. **Correction:** `CLAIMS_REGISTER.md:640` says the stage-2b driver writes both text files with LF, whereas `posthoc.txt` is written with LF by `sim/lab/b6d/stage2b/posthoc.py:55`, not `run_stage2b.py`. |
| **B6D-27** | 2c | `CONFIRMED` | `CLAIMS_REGISTER.md:641` | `[NUMERICAL_OBSERVATION]` W1 `controls.csv` (`C1`–`C4` PASS); W4 `manifest_check.csv` (12/12 stage-2c OK); W5 `reexec.csv` (4 `S125_H25` solves string-identical to `stage2c/ck_rows.csv`); committed `stage2c/{repro,tolerance,rerun_check,timing}.csv` consistent (`48/48` repro IDENTICAL, `0` killed/failed solves, `G_ref` `tol=1e-13` $\Delta X_3$ independently verified from `stage2c/ck_rows.csv`: $-2.337\times 10^{-7}$ pp `two`, $-5.642\times 10^{-7}$ pp `origin`; D5/r1 NOT-RUN caveats accurately stated). |
| **B6D-28** | 2c | `CONFIRMED` | `CLAIMS_REGISTER.md:642` | `[OPEN_QUESTION]` Accurately transcribes `REPORT_STAGE2C.md:129–132` (F1 box-scaling, CRLF→LF conversion site & OD-006, rigorous residual-based algebraic-error bound); all three remain open (W4 confirms stage-2b manifest unedited). |
| **B6D-29** | 2d | `CONFIRMED` | `CLAIMS_REGISTER.md:643` | `[NUMERICAL_OBSERVATION]` W5 `reexec.csv` confirms 4/8 `S125_H25` gate solves bit-for-bit (`176/176` fields); `stage2d/gate.csv` records 8/8 IDENTICAL; W4 confirms `stage2d/control.csv` byte-identical to `stage2c/control.csv` and W1 confirms `C1`–`C4` + 5 verifier controls PASS; W1 confirms 9/9 cells converged per condition; `stage2d/timing.csv` sums to `964.0 s <= 1800 s` (max command `475.8 s < 720 s`, 0 killed). |
| **B6D-30** | 2d | `CONFIRMED` | `CLAIMS_REGISTER.md:644` | `[NUMERICAL_OBSERVATION]` W1 `extrapolation_recomputed.csv`: `two` $x^\infty-1=+1.9194$ pp, $U=0.0303$ pp (`[1.8891, 1.9496]` pp, `UNDECIDED`); `origin` $x^\infty-1=+1.9234$ pp, $U=0.0951$ pp (`[1.8283, 2.0184]` pp, `UNDECIDED`); both extrapolable, 0/28 disagreements. |
| **B6D-31** | 2d | `CONFIRMED` | `CLAIMS_REGISTER.md:645` | `[NUMERICAL_OBSERVATION]` W1 `extrapolation_recomputed.csv` (`VERDICT,limit`): joint verdict `UNDECIDED` (scientific, both extrapolable, both intervals straddle 1.9%). W1 controls `V-N1a`/`V-N1b` confirm rule returns `BOUND-FAILS-IN-LIMIT` when $v-U>1.9$. |
| **B6D-32** | 2d | `CONFIRMED` | `CLAIMS_REGISTER.md:646` | `[NUMERICAL_OBSERVATION]` W1 `extrapolation_recomputed.csv` (`VERDICT,bc`): `BC-CONSISTENT-LIMIT` with $|\Delta|=0.003992$ pp (`0.0040` pp), $U_{\rm tc}+U_{\rm or}=0.125302$ pp (`0.125` pp), ratio `0.031856` (`0.032`). All scope caveats accurately stated. |
| **B6D-33** | 2d | `CONFIRMED` | `CLAIMS_REGISTER.md:647` | `[NUMERICAL_OBSERVATION]` W1 `xverify_extrapolate.py`: per-grid $100(X_3^{\rm tc}-X_3^{\rm or})$ at $h=0.16$ is `+0.3830, +0.1590, +0.0773` pp and at $h=0.25$ is `+0.3841, +0.1593, +0.0774` pp ($s=1, 1.25, 1.5$); exact match. |
| **B6D-34** | 2d | `CONFIRMED` | `CLAIMS_REGISTER.md:648` | `[NUMERICAL_OBSERVATION]` W1 `extrapolation_recomputed.csv`: fitted $q_{\rm tc}=1.9492$ vs pre-registered `2.0000` (within 0.5); fitted $q_{\rm or}=3.9924$ vs pre-registered `2.9314` (not within 0.5; r1 corrected `2.9296` still fails; observed $h$-extrap gap order `3.9206`). Derivation order arithmetic independently confirmed. |
| **B6D-35** | 2d | `CONFIRMED-WITH-CORRECTION` | `CLAIMS_REGISTER.md:649` | `[DERIVATION]` W3 audit + Gauss-Legendre quadrature ($|W/U|\le 5.4\times 10^{-17}$): continuum §6.3 derivation is sound. **Correction:** `CLAIMS_REGISTER.md:649` misstates *"the reference and error fields harmonic and decaying outside the box"* (should be *reference field $\Phi$ and infinite-domain exterior field $\varphi=1-\sigma_\infty$*, since $e$ exists only inside $\Omega$). Unstated/inherited premises D1, P5, coercivity/scattering bound, fixed aspect ratio & $L_z>R/2$, and inner-region stress matching are named in §3.2. |
| **B6D-36** | 2d | `CONFIRMED` | `CLAIMS_REGISTER.md:650` | `[NUMERICAL_OBSERVATION]` W1 `extrapolation_recomputed.csv` confirms `X1` inadmissible ($s=1.25$: $p=0.2960$ tc / $0.2302$ or) and `X2` inadmissible ($s=1$ no root; $s=1.5$: $p=4.6359$ tc / $4.4237$ or); W3 confirms r0/r1 derivation errors and conditional N2/N3q orders; `stage2d/fresh_controls.csv` records 11/11 PASS; r1 out-of-scope transient writes recorded in `REPORT_STAGE2D.md` §7 DV4/DV7/DV8. |
| **B6D-37** | 2d | `CONFIRMED` | `CLAIMS_REGISTER.md:651` | `[OPEN_QUESTION]` All seven stage-2d open questions accurately match `REPORT_STAGE2D.md:194, 237–242` and remain genuinely open. |

### 6.2 Draft Mismatch Audit (`TECHNICAL_REPORT.md` and `POPULAR_SCIENCE_ARTICLE.md`)

`[DERIVATION]` (Read-only audit of draft passages against verified entries B6D-21..37; neither drafts nor register are edited):

| # | Draft & Location | Severity | Finding / Mismatch against B6D-21..37 |
|---|---|---|---|
| **M1** | `TECHNICAL_REPORT.md` §7.3 (`L688`) | **Major (direct contradiction)** | States: *"Under the two-centre exterior condition the G_r52, $R_0=36$ cell becomes −0.240% ($X_1$), −0.303% ($X_2$) and +0.040% ($X_3$); **the B6c tests were not re-scored under that condition, so whether the stage-2a failures at that cell are artefacts of the origin-centred condition is open.** `[unreg: U7-15] [reg: B6D-20]`."* This directly contradicts **B6D-22, B6D-23, and B6D-24** (where the B6c tests *were* re-scored in stage 2c, all passed under `two`, and `B6D-24` is `REVIEWED-CROSS-PROVIDER`), as well as `TECHNICAL_REPORT.md` §4.5 (`L416–L419`) and §11.6 (`L1088`). Also double-rounds $X_3-1 = +0.03948\%$ (`3.947668e-04`) to `+0.040%` (cf. `+0.0395%` at `L413`). |
| **M2** | `TECHNICAL_REPORT.md` §7.11 (`L775`, `U7-15`) & §7.12 (`L803–L804`, `U7-38`, `U7-39`) | **Major (propagated contradiction from §7.3)** | `U7-15` repeats *"B6c tests not re-scored there"*; `U7-38` (auditing B6D-05) says *"(the two-centre values of U7-15 were not re-scored)"*; `U7-39` (auditing B6D-06) says *"which were not re-scored under the two-centre condition"*. All three are stale pre-stage-2c wording missed by D2 r6 (`L5`) and contradict **B6D-22, B6D-23, B6D-24**. |
| **M3** | `POPULAR_SCIENCE_ARTICLE.md` §5 (`L65`) | **Minor (scope slip / ambiguous pronoun)** | Writes: *"On those grids **all three tested quantities** change by more than the comparison margin when the boundary condition is swapped; at separation 24 **the energy-slope gap** between the conditions shrinks from 0.3830 to 0.0773 percentage points as the box grows 1.5-fold, **so this is a finite-box result** `[reg-unrev: B6D-17, B6D-33]`."* Unlike `TECHNICAL_REPORT.md` §4.5 (`L411`) and §7.2 (`L669–L670`), the phrasing does not clarify that the shrinking-gap evidence (`B6D-33`) covers $X_3$ at $R_0=24$ only (not $X_1$, $X_2$, or $R_0\in\{30,36\}$), and the end of `L65` mentions only that $X_1$ (not $X_2$) has no admissible extrapolation (`B6D-36`), without noting extrapolation was tested at $R_0=24$ only. |
| — | `TECHNICAL_REPORT.md` §4.5 (`L403–L428`) | **Consistent** | All cited values, verdicts, status tags (`B6D-23`/`B6D-24` `REVIEWED-CROSS-PROVIDER`, others `UNREVIEWED`), and scope riders match B6D-21..36. (Minor omissions, not contradictions: B6D-26 and B6D-35 are not summarized in §4.5; B6D-27 is cited in §4.7 `L438`.) |
| — | `TECHNICAL_REPORT.md` §7.2 (`L666–L678`) | **Consistent** | Matches B6D-16, B6D-17, B6D-30..33, B6D-36, B6D-28, B6D-37 accurately. (Minor completeness note: `L676` omits mentioning the stage-2c tolerance proxy B6D-27 next to the `G_ref` 0.0015 pp excess, though it accurately states no rigorous algebraic-error bound exists.) |
| — | `TECHNICAL_REPORT.md` §8 (`L870–L873`, `L904–L905`, `L916–L917`) | **Consistent** | Rows `I25` (B6D-22: `1.9312`, `2`, `0.0688`), `I26` (B6D-23: `0.2402`, `2`, `1.7598`, `2.2467 (X)`), `I27`–`I28` (B6D-30: `1.9194 / 0.0303`, `1.9234 / 0.0951`), `PH-D/I25` (`0.029722`), `PH-D/I26` (`0.0120733`), and §8.4 (`L916–L917`) all match B6D-22, B6D-23, B6D-30, B6D-33 exactly. (Minor omission: §8.1 `L830–L832` lists stage-2a/2b controls without stage-2c/2d controls B6D-27/B6D-29.) |
| — | `TECHNICAL_REPORT.md` §11 (`L1081`, `L1085–L1091`, `L1105`) | **Consistent** | Accurately reflects B6D-22..24, B6D-28, B6D-31, B6D-36, B6D-37. (Minor context note: `L1081` cites B6D-36 for $F_{\rm corr}/F_N$ without noting stage 2d tested $R_0=24$ only; `L1088` omits mentioning the stage-2c tolerance proxy B6D-27.) |
| — | `POPULAR_SCIENCE_ARTICLE.md` §5 (`L63`, rest of `L65`, `L91`, `L121`) | **Consistent** | Apart from M3 above, every citation of B6D-24, B6D-30, B6D-31, B6D-32, B6D-33, B6D-36 carries accurate caveats and `[UNREVIEWED – not eligible for release text]` tags where unreviewed. |

---

## 7. Post Hoc, Non-Binding Descriptive Margin and Order Self-Consistency Analysis

> **Notice:** `[MODEL_ASSUMPTION]` Everything in this section is **post hoc, descriptive, and non-binding**. It changes no verdict of record (`UNDECIDED`, `BC-CONSISTENT-LIMIT`), no frozen threshold, and no register entry.

### 7.1 Margin Required to Flip Verdict Categories

`[NUMERICAL_OBSERVATION]` (`python3 -I sim/lab/b6d/xverify_stage2cd_t1217-ccc35d/xverify_extrapolate.py`):

| Condition | $v_c = 100(x_c^\infty - 1)$ (pp) | $U_c$ (pp) | Interval $[v_c-U_c, v_c+U_c]$ (pp) | Min $\Delta U_c$ to flip $\to$ `BOUND-FAILS` (at fixed $v_c$) | Min $\Delta x_c^\infty$ to flip $\to$ `BOUND-FAILS` (at fixed $U_c$) | Min $\Delta x_c^\infty$ to flip $\to$ `BOUND-HOLDS` (at fixed $U_c$) |
|---|---|---|---|---|---|---|
| `two` (`tc`) | `1.919369` | `0.030251` | `[1.889117, 1.949620]` | Shrink $U_{\rm tc}$ by $>0.010883$ pp ($-36.0\%$, to $<0.019369$ pp) | Raise by $>0.010883$ pp | Lower by $\ge 0.049620$ pp (impossible via $U$ alone) |
| `origin` (`or`) | `1.923360` | `0.095050` | `[1.828310, 2.018410]` | Shrink $U_{\rm or}$ by $>0.071690$ pp ($-75.4\%$, to $<0.023360$ pp) | Raise by $>0.071690$ pp | Lower by $\ge 0.118410$ pp (impossible via $U$ alone) |

- `[DERIVATION]` (Premises: table above and frozen §7 verdict rules):
  1. For `tc`, $\max_s u_h = 0.022026$ pp **already exceeds** $v_{\rm tc} - 1.9 = 0.019369$ pp; hence even eliminating $u_L$ completely cannot flip `tc` without finer $h$.
  2. For `or`, $u_L = 0.072880$ pp accounts for $76.7\%$ of $U_{\rm or}$, and $\max_s u_h = 0.022169$ pp nearly exhausts the $0.023360$ pp excess; hence flipping the joint verdict (which requires both conditions to agree) requires both substantially larger $s$ and finer $h$.
  3. Flipping `BC-CONSISTENT-LIMIT` $\to$ `BC-INCONSISTENT-LIMIT` requires $|\Delta|$ to grow from `0.003992` pp to $> 0.125302$ pp (a **$31.4\times$** increase), or $U_{\rm tc}+U_{\rm or}$ to shrink by $96.8\%$ at fixed $|\Delta|$.

### 7.2 Self-Consistency of Fitted Orders $p(s)$ and $q$ with an Asymptotic Regime

- `[NUMERICAL_OBSERVATION]` (`xverify_extrapolate.py`) The fitted $h$-orders drift monotonically downward with box size $s$ in both conditions (`tc`: $2.6171 \to 2.2697 \to 2.1424$; `or`: $2.5448 \to 2.2558 \to 2.1377$), approaching canonical second order ($p=2$) from above. Consequently $u_h(s)$ *grows* with $s$ (`tc`: $0.0112 \to 0.0180 \to 0.0220$ pp; `or`: $0.0122 \to 0.0184 \to 0.0222$ pp) because a smaller $p$ increases $((0.20/0.16)^p - 1)^{-1}$.
- `[NUMERICAL_OBSERVATION]` (`xverify_extrapolate.py`) Descriptive fixed-order sensitivity diagnostic:
  - Fixing $p = 2$ for the $h$-step yields $x_h^\infty(s)-1$ = `(1.9421, 1.9342, 1.9296)` pp (`tc`, implied **$q = 1.5992$**, down by $-0.35$ from the frozen `1.9492`) and `(1.5599, 1.7754, 1.8524)` pp (`or`, implied **$q = 4.0285$**, virtually unchanged from `3.9924`).
  - Point estimates $100(x^\infty-1)$ under fixed $(p=2, q)$:
    - `tc`: $q=2 \Rightarrow 1.9190$ pp, $q=3 \Rightarrow 1.9232$ pp, $q=4 \Rightarrow 1.9252$ pp (clustered within $\pm 0.006$ pp of frozen `1.9194` pp).
    - `or`: $q=4 \Rightarrow 1.9241$ pp (matching frozen `1.9234` pp), $q=3 \Rightarrow 1.9581$ pp, **$q=2 \Rightarrow 2.0273$ pp** ($+0.104$ pp shift).
- `[DERIVATION]` (Premises: W1 order diagnostics and W3/B6D-35): Neither condition is strictly in a single-power asymptotic regime on the tested 3×3 ladder. The $s$-drift of $p(s)$ indicates mixed $h$–$L$ coupling (consistent with the solver's first-order one-sided Robin stencil and $L_r = L_\rho - h$), and `tc`'s apparent $q = 1.949 \approx 2$ shifts to $1.60$ when $p$ is fixed at $2$. Meanwhile, the factor-of-2 difference between $q_{\rm tc} \approx 1.95$ and $q_{\rm or} \approx 3.99$ is qualitatively consistent with B6D-35's two-scale structure (an $O(L^{-4})$ origin-BC stress error dominating `or` in the tested pre-asymptotic box range vs an $O(L^{-2})$ tail term under N2). This reinforces—without relabelling—that the frozen `UNDECIDED` verdict reflects genuine pre-asymptotic uncertainty on the tested ladder.

---

## 8. Model-Assumptions Register (Neutrality Standard §3)

### Model assumptions register — B6d stages 2c/2d independent cross-provider verification (`research/track-b/B6d-two-body-solver-control/xverify-stage2cd-t1217-ccc35d/VERIFICATION.md`, `sim/lab/b6d/xverify_stage2cd_t1217-ccc35d/`)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Classical two-field M-FLS model $(\sigma, \psi)$ with massless $\sigma$, $\sigma(\infty)=1$ | `IMPOSED` (inherited from verified reports) | `B6c/PLAN.md` §2; neutrality §4.1 |
| Mathematical model | Static elliptic $\sigma$ equation $\Delta\sigma = 2\psi^2\sigma$ with $\psi$ fixed to the constrained adiabatic in-phase S1+S1 superposition; only $\sigma$ relaxed (not a stationary two-body solution); B6D-35 continuum Robin analysis | `IMPOSED` (ansatz) + `DERIVED` (W3 audit of B6D-35) | `PREREG_STAGE2.md` §6; `REPORT_STAGE2D.md` §6.3 |
| Discretization | Axisymmetric FD: $h\in\{0.25,0.20,0.16\}$ (stage-2c/2d ladder) and $\{0.32,0.25,0.16\}$ (stage-2c B6c re-scoring); first-order one-sided discrete Robin boundary update | `COMPUTATIONAL` | `PREREG_STAGE2C.md` §3; `e7_two_body_b6d_bc2.cpp:326–336` |
| Regulator / cutoff | Finite cylindrical box $(L_\rho, L_z) = s(64, 80)$ ($s\in\{1,1.25,1.5\}$) or six-grid B6c retest set; analytic two-monopole exterior tail with fixed $C_{\rm 1d}$ in $F_{\rm corr}$ | `COMPUTATIONAL` | `PREREG_STAGE2C.md` §3, §8 |
| Boundary conditions | Origin-centred (`origin`) and two-centre (`two`) Robin conditions for $\sigma$; neither designated correct | `COMPUTATIONAL` | `B6D-19`; `e7_two_body_b6d_bc2.cpp:266–287` |
| Other numerical choices | Red-black SOR (`tol=1e-11`, `max_iter=1e6`; stopping rule, not an algebraic-error bound); reused stage-2c tolerance proxy `u_alg = 1.702e-08`; frozen 3-point bisection Richardson extrapolation and linear uncertainty sum $U$; independent 4-pt Gauss-Legendre quadrature (W3) | `COMPUTATIONAL` | `PREREG_XVERIFY.md` §3–§4; `xverify_*.py` |
| Excitation ladder X0–X5 | X0: superposed spherical S1 profiles, axisymmetric · X1: S1 existence ESTABLISHED under ansatz (neutrality §4.1) · X2: NOT ESTABLISHED ($\psi$ unrelaxed) · X3–X5: NOT ESTABLISHED here | mixed | neutrality §4.1 |
| Geometric facets | dimensionality 3 (axisymmetric) · topology trivial · adjacency FD grid · background flat $\mathbb{R}^3$ · effective metric not addressed | `IMPOSED` | — |
| Result type | Independent cross-provider verification (computational + analytical audit) of a conditional construction's convergence and boundary-sensitivity controls | — | `PREREG_XVERIFY.md` §1 |
| Scope sentence (N3) | "This verification holds exclusively for the in-phase S1+S1 constrained adiabatic M-FLS superposition with only $\sigma$ relaxed, on the tested finite axisymmetric grids, with the unmodified red-black SOR solver, the frozen B6c and stage-2c/2d scoring rules, and the two computational Robin exterior conditions; it makes no claim about stationary two-body dynamics, gravity, other model classes, or the foundational Dynamic-Space Hypothesis." | — | `PREREG_XVERIFY.md` §1 |

---

## 9. Repository Checks and Data Manifest Integrity

- `[NUMERICAL_OBSERVATION]` **Repository check (`make verify`):** Executed on a clean scratch copy of the final workspace (`$LAB_SCRATCH/repo_copy`, excluding `data/lab/scratch` and `.lab`) so no build products touched the repository outside `scope_paths`:
  - Command: `rsync -a --delete --exclude='data/lab/scratch' --exclude='.lab' ./ data/lab/scratch/repo_copy/ && (cd data/lab/scratch/repo_copy && make verify)`
  - Exit code: `0`
  - Summary line: `SUMMARY: 30 passed, 0 failed`
- `[NUMERICAL_OBSERVATION]` **Task data manifest:** `data/lab/b6d/xverify_stage2cd_t1217-ccc35d/SHA256SUMS.txt` (LF bytes, repository-root paths) verified via `shasum -a 256 -c data/lab/b6d/xverify_stage2cd_t1217-ccc35d/SHA256SUMS.txt` (6/6 `OK`: `extrapolation_recomputed.csv`, `controls.csv`, `rescore_recomputed.csv`, `manifest_check.csv`, `verdicts.csv`, `reexec.csv`).
- `[NUMERICAL_OBSERVATION]` **Protocol hash:** `(cd research/track-b/B6d-two-body-solver-control/xverify-stage2cd-t1217-ccc35d && shasum -a 256 -c PREREG_XVERIFY.sha256.txt)` $\Rightarrow$ `PREREG_XVERIFY.md: OK`.

---

## References

No external literature is cited. All checks reference committed repository artifacts of record:
- `research/track-b/B6c-two-body-force-convergence/PLAN.md` (§2, §5, A1)
- `research/track-b/B6d-two-body-solver-control/{PREREG_STAGE2.md,PREREG_STAGE2C.md,PREREG_STAGE2D.md,REPORT_STAGE2C.md,REPORT_STAGE2D.md}`
- `sim/lab/b6d/stage2b/{e7_two_body_b6d_bc2.cpp,run_stage2b.py,posthoc.py}`
- `data/lab/b6d/{stage2,stage2b,stage2c,stage2d}/*`
- `publication/2026-12/{CLAIMS_REGISTER.md,TECHNICAL_REPORT.md,POPULAR_SCIENCE_ARTICLE.md}`
- `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md`
