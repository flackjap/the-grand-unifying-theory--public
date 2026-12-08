# B4k step 3a — pre-registration (four $h=0.1$, $r_{\max}=40$ settings, N=399; conditional N=599 setting; floating-pair parity test)

> **Written:** 2026-12-08, starting 10:51 UTC (clock read at 10:51:36 UTC immediately before writing). At that time **no step-3 setting had been exported, assembled, factorized or passed to `dgeev`**. The regression and the gating controls had not been run, and no step-3 code (`certify_step3.py`, `run_step3.sh`) had been written. This file is not edited after its SHA256 is recorded. Deviations go to REPORT_STEP3.md §Deviations, not here. The SHA256 is recorded in REPORT_STEP3.md and is checked by `run_step3.sh` at the start of the official run.
> **Scope.** Finite real matrices only: the B4s discrete $l=0$ pencil $(K_0,G)$ as assembled by the unmodified `sim/lab/b4s/b4s_spectral.cpp` at the settings below. It covers no continuum, $l\ge1$, nonlinear, orbital, other-model or foundational-hypothesis content.

## S0. What was known when this was written (disclosure)

1. **Steps 1 and 2 (final).** I read `PREREG.md`, `REPORT.md`, `PREREG_STEP2.md` (SHA256 `2ba559f3…6560`), `REPORT_STEP2.md`, `data/lab/b4k/step2/{summary.txt,results.csv,bracket.csv,SHA256SUMS.txt}`, `certify_inertia.py`, `certify_step2.py`, `run_step1.sh`, `run_step2.sh`, and the headers of `export_k0.cpp` and `floating_split.cpp`. Step-1 and step-2 verdicts are final and are not re-adjudicated. The step-1 setting $(0.474,0.2,40)$ stays **UNCERTIFIED**.
2. **Stored B4s rows read.** I read all eight $l=0$, $h=0.1$ rows of `data/lab/b4s/spectrum_summary.csv` and the matching rows of `data/lab/b4s/r2_checks.txt` (column 7, $S_{\rm dir}$). I counted the matching `top_eigenvalues.csv` rows but did not read them individually.

| # | $\omega$ | $r_{\max}$ | N | max_re | im_at_max_re | zero1_abs | zero2_abs | third_abs | n_neg_K | n_neg_K<−1e−8 | minK | minK2 | minK3 | bg_Q | bg_C | $S_{\rm dir}$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.474 | 40 | 399 | 1.184659e−13 | 3.012579e−08 | 3.012579e−08 | 3.012579e−08 | 7.831455e−02 | **1** | 1 | −1.156455e−01 | +6.379709e−14 | 8.014363e−03 | 63.12364290 | 3.47448914 | −321.994329 |
| 2 | 0.300 | 40 | 399 | 4.886365e−14 | 6.459432e−01 | 1.513797e−07 | 1.513797e−07 | 7.797125e−02 | **1** | 1 | −4.686320e−02 | +1.816079e−14 | 9.574891e−03 | 165.76498162 | 6.46951806 | −1480.362372 |
| 3 | 0.900 | 40 | 399 | 3.805355e−14 | 9.217063e−02 | 5.614208e−08 | 5.614208e−08 | 4.301289e−02 | **1** | 1 | −1.010996e−01 | +1.607287e−14 | 7.765621e−03 | 11.10318155 | 0.85128655 | −78.873509 |
| 4 | 0.700 | 40 | 399 | 7.400208e−08 | 0 | 7.400202e−08 | 7.400208e−08 | 7.834335e−02 | **2** | 1 | −1.749312e−01 | −8.916275e−15 | 7.468775e−03 | 26.42122198 | 1.81962723 | −105.120968 |
| 5 | 0.474 | 60 | 599 | 6.019423e−14 | 1.223930e−07 | 1.223930e−07 | 1.223930e−07 | 5.232025e−02 | 2 | 1 | −1.156455e−01 | −2.581165e−13 | 3.260426e−03 | 63.12364290 | 3.47448914 | −307.253865 |

   The other three $h=0.1$, $r_{\max}=60$ rows were also read. They are not step-3a settings.

3. **The parity conflict in the stored rows (recorded before computing).** Corollary T0 (REPORT.md §2.3): if $K_0$ is nonsingular, then $k_r+2k_c+2k_i^-=n(K_0)$, so $k_r\equiv n(K_0)\pmod 2$. An odd $n(K_0)$ therefore forces at least one positive real eigenvalue of the companion matrix. Using the stored rule-(c) classification of PREREG_STEP2 §S5(c):
   - **Rows 1, 2, 3** ($\omega=0.474,0.30,0.90$, $r_{\max}=40$): the stored `dsyev` count is `n_neg_K`$=1$ (odd), but the stored zero cluster is **imaginary** (`max_re` $\le10^{-3}$·`zero1_abs`). If both stored numbers described the same exact nonsingular matrix, T0 would be violated. The odd count comes from the stored near-kernel eigenvalue `minK2`, which is $+6.4\times10^{-14}$, $+1.8\times10^{-14}$ and $+1.6\times10^{-14}$. Each is far below the eigenvalue error $\sim\varepsilon\|K_0\|$ expected from `dsyev`.
   - **Row 4** ($\omega=0.70$, $r_{\max}=40$), noted by me and not in the task text: the conflict goes the **other way**. The stored `n_neg_K`$=2$ (even), but the stored cluster is a **real** pair (`im_at_max_re`$=0$, `max_re`≈`zero1_abs`), and $k_r=1$ is odd. The stored `minK2` is $-8.9\times10^{-15}$.
   - **Row 5** (N=599): `n_neg_K`$=2$ with an imaginary cluster. The stored rows show no conflict.
   - Precedent from step 2 (a result, not a rule): at $(0.70,0.2,40)$ the stored `n_neg_K` was 2, but the exact $n(K_0^{\rm fl})$ of the step-2 export was 1.
4. **Pre-stated outcomes for rows 1–3** (fixed now; each setting will be placed in exactly one of these):

| outcome | exact $n(K_0^{\rm fl})$ (this run's export) | `dgeev` on this run's companion matrix | consequence |
|---|---|---|---|
| (i) | **even**, certified nonsingular | anything | The stored `dsyev` count `n_neg_K`$=1$ is unreliable at the $\sim10^{-14}$ level (it disagrees with the exact inertia of this run's matrix; the caveat on archived vs re-assembled doubles, S5(c), applies). Rule (a) N/A. Rule (a′) is evaluated: if `dgeev` returns an odd number of eigenvalues with `WI`$=0$, `WR`$>0$, it is **FAIL(a′)**. |
| (ii) | **odd**, certified nonsingular | no eigenvalue with `WI`$=0$, `WR`$>0$ (e.g. a conjugate pair) | **Rule (a) FAIL.** Reported as FAIL in the headline. It is not attributed to tooling unless there is exact evidence, and even then it stays counted as FAIL. |
| (iii) | **odd**, certified nonsingular | ≥1 eigenvalue with `WI`$=0$, `WR`$>0$ | Rule (a) PASS. The stored imaginary cluster then disagrees with the exact parity of this run's matrix (rule (c) DISAGREE). This concerns only the archived matrices and is not evidence about T0 (S5(c) caveat). |
| (iv) | not certified nonsingular (zero leading minor) | — | Rules (a)/(a′) NOT APPLICABLE. |

   For row 4 the analogous outcomes are: (i′) exact $n$ **odd**: the stored count 2 is unreliable, and rule (a) is evaluated (PASS iff ≥1 eigenvalue with `WI`$=0$, `WR`$>0$); (ii′) exact $n$ **even**, with `dgeev` returning one positive real eigenvalue: **FAIL(a′)**.
5. **Timing information used.** From step 2 I used the certification times (N=199: 36–38 s; N=299: 123–146 s under 4-way load; pilot N=299 alone: 131 s) and the Bareiss `peval` times (N=199, $m=597$: 21 s; N=299, $m=897$: 60–86 s). Before writing this file I also ran **one timing micro-benchmark on random synthetic banded matrices** (random doubles, no B4s data, scratch only: `data/lab/scratch/b4k_step3_prebench/bench.py`). Fraction $LDL^{\top}$ took 6.0 s and Bareiss 2.2 s at $m=398$; at $m=598$ they took 18.4 s and 6.1 s. The two routes gave the same inertia. This informed only the choice of route in S2.

## S1. Settings and execution order

$l=0$. **Regression setting (step 2, not a step-3 verdict):** R = $(0.70,\,h=0.2,\,40)$, N=199. Step-2 export SHA256 `6fd0584b9fe663557f76c9aa2102887aa81d8c41bf85b016f44e254aad64bfa0`.

Step-3a settings, $h=0.1$:

| # | $\omega$ | $r_{\max}$ | N | dim $K_0$ | role |
|---|---|---|---|---|---|
| 1 | 0.474 | 40 | 399 | 1197 | **timed pilot**; its certification is the official result for this setting |
| 2 | 0.30 | 40 | 399 | 1197 | |
| 3 | 0.90 | 40 | 399 | 1197 | |
| 4 | 0.70 | 40 | 399 | 1197 | |
| 5 | 0.474 | 60 | 599 | 1797 | **conditional** on the pilot gate (S6); otherwise "UNCERTIFIED (NOT RUN, operational)", left for step 3b |

The step-1 setting is not recomputed for a verdict, and its verdict stays UNCERTIFIED. Step-2 verdicts are not re-adjudicated. The $h=0.1$, $r_{\max}=60$ settings with $\omega\in\{0.30,0.70,0.90\}$ are not in step 3a.

## S2. Certification method

Everything is as in PREREG_STEP2 §S2 (= step-1 PREREG §P3), **except the exact factorization route**, which uses the fraction-free Bareiss route that the task permits. The choice is fixed here:

- **Export.** `sim/lab/b4k/export_k0.cpp` (unchanged) writes to `$LAB_SCRATCH/b4k_step3/`. The file is not committed; its SHA256 is committed. The exporter's exact symmetry, skewness and band checks are binding.
- **Structure checks** (binding, unchanged): K exactly symmetric, G exactly skew, K in band; $K_0=K_{UW}\oplus K_{VV}$ (no U–V or V–W entry, checked exactly for every export; this is the premise of Lemmas B1–B3); G nonzero only on $(U_i,V_i),(V_i,U_i)$ with $G_{VU}=-G_{UV}$; $a>0$ with N entries.
- **Exact inertias (Bareiss route).** The six inertias $n(K_{UW}+sI)$ and $n(K_{VV}+sI)$ for $s\in\{-\tau,0,+\tau\}$, $\tau=10^{-8}$ exactly, are computed by fraction-free (Bareiss) elimination without pivoting, on the same orderings as step 2 (interleaved $(U_1,W_1,U_2,\dots)$ for $K_{UW}$). All entries are scaled by one positive common denominator. $n_{\rm neg}$ is the number of sign changes in $1,D_1,\dots,D_m$ (the leading principal minors). [EST: Jacobi's rule for inertia from leading principal minors when all are nonzero. It is equivalent to $LDL^{\top}$ pivots $d_k=D_k/D_{k-1}$, so a zero leading minor is exactly a zero $LDL^{\top}$ pivot, and in that case that certification fails as in step 2.] The five factorizations other than unshifted $K_{UW}$ use `bareiss_band_inertia`, imported unchanged from `certify_step2.py`. Unshifted $K_{UW}$ uses the bordered routine below, which yields the same leading minors $D_1,\dots,D_m$ of $K_{UW}$.
- **Exact S (Bareiss route).** Let $r\in\mathbb Q^{2N}$ be the step-2 right-hand side ($r_{U_i}=-G_{U_iV_i}a_i$, $r_{W_i}=0$) and $x=K_{UW}^{-1}r$. Because $G_{V_iU_i}=-G_{U_iV_i}$ is checked exactly (binding), the step-2 definition $S=|a|^2+\sum_ia_iG_{V_iU_i}x_{U_i}$ equals $S=|a|^2+r^{\top}K_{UW}^{-1}r$ [DER]. It is computed from the bordered matrix $M=\begin{pmatrix}K_{UW}&r\\r^{\top}&0\end{pmatrix}$, with the border placed last, by the same fraction-free elimination: $\det M/\det K_{UW}=-r^{\top}K_{UW}^{-1}r$ [EST: Schur determinant formula], hence $S=|a|^2-D_{m+1}/D_m$ (after undoing the common-denominator scaling). This is an exact rational value.
  - **The only change to a binding check:** step 2's "exact solve: $K_{UW}X_1=-G\Phi$ holds with zero residual" is replaced by "bordered Bareiss elimination: all leading minors of $K_{UW}$ nonzero and $D_{m+1}/D_m$ computed exactly". Its role in the verdict is the same: it is one of the certification checks, and if it fails, $P$ is not certified.
- **Unchanged:** $\eta\le\tau/2$ checked exactly as $8|K_{VV}a|^2\le\tau^2|a|^2$; $S\ne0$ exact; $P=n(K_{UW})-[S<0]$; $\mu_1=a^{\top}K_{VV}a/|a|^2$ exact; $n(K_0^{\rm fl})=n(K_{UW})+n(K_{VV})$ from the unshifted eliminations; $K_0^{\rm fl}$ certified nonsingular iff the block check is OK and neither unshifted elimination meets a zero leading minor.
- **Synthetic control.** `sim/lab/b4k/synthetic_control.cpp` (unchanged) is re-run once. "Batch A PASS" is a binding input to every verdict.
- **Preregistered gating controls for the Bareiss route.** Both must PASS **before any $h=0.1$ result is used**. If either FAILs, every step-3 setting is UNCERTIFIED (a failed binding check, not an operational one).
  - **G1, random agreement with step-1 `ldl_band`.** Deterministic seed 20261209. 240 random symmetric banded rational matrices, $m\in[3,40]$, bandwidth $\in\{1,2,4,6\}$: 160 with small rational entries plus random diagonal shifts (mixed inertia), and 80 with entries that are exact Fractions of random doubles of magnitude $10^{-15}$–$10^{1}$ (mimicking exported doubles). Each comes with a random border vector $b$ and corner $c$. Requirements for every matrix:
    - `bareiss_band_inertia` and the bordered routine both report "zero minor" exactly when step-1 `ldl_band` meets a zero pivot;
    - otherwise both give the same $n_{\rm neg}$ as `ldl_band`;
    - the bordered Schur value equals $c-b^{\top}x$ **exactly**, with $x$ from step-1 `ldl_solve`.

    PASS iff there are 0 mismatches, ≥200 nonsingular cases are compared, ≥4 distinct $n_{\rm neg}$ values occur, and both signs of the Schur value occur.
  - **G2, bit-for-bit regression on step-2 setting R** $(0.70,0.2,40)$. Setting R is exported and passed through `dgeev` and the step-3 certification code into scratch. The **binding** requirements:
    - (1) the export SHA256 equals the step-2 value above;
    - (2) the following cells, as written by the step-3 code with the step-2 formats, are string-identical to the step-2 `results.csv` row $(0.7,40.0)$: `verdict, P_certified, n_UW, nUW_minus_tau, nUW_plus_tau, nVV_minus_tau, nVV_unprojected, nVV_plus_tau, n_K0fl, K0fl_nonsingular, eta, S_sign, S, eightpihS, S_dir_rel, bgQ_delta, bgC_delta, minK_delta, minK3_delta, mu1, pred_type, pred_mag, failed_binding_checks`. These are the exact inertias, the sign and the 13-significant-digit value of $S$, and the bracket-free certified quantities.

    **Secondary (reported, non-binding):** the `dgeev`-derived and rule cells `obs_type_A, n_posreal_A, obs_type_AT, rule_a, rule_a_prime, rule_b, stored_type, rule_c_stored_vs_expected`. PASS of G2 iff (1) and (2) hold.

## S3. Re-assembly consistency checks (binding; failure → UNCERTIFIED). Copied unchanged from PREREG_STEP2 §S3

- $|{\rm bg\_Q}-{\rm stored}|\le10^{-7}$ and $|{\rm bg\_C}-{\rm stored}|\le10^{-7}$.
- $|8\pi hS-S_{\rm dir}^{\rm stored}|/|S_{\rm dir}^{\rm stored}|\le10^{-6}$.
- For each of minK and minK3: $|{\rm dsyev}_{\rm this\ run}-{\rm stored}|\le\tfrac12\,u({\rm stored})+10^{-8}$, with $u=10^{XX-6}$ read from the **exponent of the stored `%.6e` string**. Illustration for the disclosed $h=0.1$ values, computed per setting by the code: minK at $\omega=0.30$ (exponent −2) gives $1.5\times10^{-8}$; minK at $\omega\in\{0.474,0.70,0.90\}$ (exponent −1) gives $6\times10^{-8}$; minK3 (exponent −3 at all five settings) gives $1.05\times10^{-8}$.
- Secondary (non-binding): the step-1 rule $|\Delta|\le10^{-8}$ is reported for minK and minK3.

## S4. Comparison with the stored spectrum and verdict mapping. Copied unchanged (step-1 PREREG §P4 via PREREG_STEP2 §S4)

- Stored rows: `spectrum_summary.csv` and `top_eigenvalues.csv` at the setting. Zero cluster $|\lambda|\le10^{-5}$.
- **Consistent-with-0:** `zero1_abs`, `zero2_abs` $\le10^{-5}$, `third_abs` $>10^{-5}$, `max_re` $\le10^{-6}$.
- **INDEX-ZERO-PROVEN:** every binding step of S2–S3 succeeds, $P=0$, and the stored spectrum is consistent-with-0.
- **INDEX-MISMATCH:** S2–S3 succeed and either ($P=0$ and some stored eigenvalue with $|\lambda|>10^{-5}$ has ${\rm Re}\ge10^{-3}$), or ($P$ odd and consistent-with-0), or (`zero2_abs` $>10^{-3}$ or `third_abs` $\le10^{-5}$).
- **UNCERTIFIED:** anything else. This includes any failed binding check (including G1/G2), stored Re in $(10^{-6},10^{-3})$, even $P\ge2$, a failed synthetic control, and any **operational** failure (export or `dgeev` error, timeout, cap stop, NOT RUN). An operationally UNCERTIFIED setting is labelled **"UNCERTIFIED (NOT RUN, operational)"** and is not evidence for or against anything.
- Tolerances: $\tau=10^{-8}$; $\eta\le\tau/2$; zero cluster $10^{-5}$; ambiguity $(10^{-5},10^{-3})$; stored-spectrum $10^{-6}$; resolved $10^{-3}$.

Each of the 5 settings receives exactly one of INDEX-ZERO-PROVEN / INDEX-MISMATCH / UNCERTIFIED. The floating-pair test (S5) does **not** enter the verdict.

## S5. Floating-pair test. Copied unchanged from PREREG_STEP2 §S5

**Object.** The exported floating pair $(K_0^{\rm fl},G)$, i.e. exactly the doubles in the export file. The companion $A=\begin{pmatrix}0&I\\-K_0^{\rm fl}&-G\end{pmatrix}$ is assembled by `sim/lab/b4k/floating_split.cpp` (unchanged), which calls LAPACK `dgeev` (JOBVL=JOBVR='N', Accelerate, `VECLIB_MAXIMUM_THREADS=1`).

**Rigorous basis [DER, Corollary T0].** If $K_0^{\rm fl}$ is nonsingular, then $k_r+2k_c+2k_i^-=n(K_0^{\rm fl})$ for the exact companion matrix, hence $k_r\equiv n(K_0^{\rm fl})\pmod2$.

- **(a) Binding.** If $n(K_0^{\rm fl})$ is odd and $K_0^{\rm fl}$ is certified nonsingular, then `dgeev`$(A)$ must return at least one eigenvalue with `WI`$=0$ exactly and `WR`$>0$; otherwise **FAIL**. If $n$ is even: N/A. If nonsingularity is not certified: NOT APPLICABLE. A FAIL is reported as a FAIL. It is not attributed to tooling unless there is exact evidence, and even then it stays counted as FAIL.
- **(a′) Secondary.** Whenever $K_0^{\rm fl}$ is certified nonsingular, the number of `dgeev`$(A)$ eigenvalues with `WI`$=0$, `WR`$>0$ must have the parity of $n(K_0^{\rm fl})$. Otherwise FAIL(a′). This does not change verdicts or the (a) tally.
- **(b) Non-binding, first order**, applies when $n$ is even (also printed as "info only" when $n$ is odd). Predicted type: REAL if $-\mu_1/S>0$, IMAG if $<0$. $m_{\rm pred}=\sqrt{|\mu_1||a|^2/|S|}$.
  - Observed cluster: the two `dgeev`$(A)$ eigenvalues of smallest modulus. It is valid iff both are $\le10^{-5}$ and the third is $>10^{-5}$.
  - Observed type: REAL if both have `WI`$=0$ and `WR` of opposite signs; IMAG if they are a conjugate pair with $|{\rm WR}|\le0.1|{\rm WI}|$; OTHER otherwise. $m_{\rm obs}=\sqrt{|\lambda_1||\lambda_2|}$.
  - Outcome: AGREE iff the types are equal and $1/1.25\le m_{\rm obs}/m_{\rm pred}\le1.25$; otherwise TYPE-DISAGREE, MAG-DISAGREE or INVALID-CLUSTER.
- **(c) Secondary: stored split type.** STORED-REAL iff `im_at_max_re`$=0$ and `max_re` $\ge0.5$·`zero1_abs`; STORED-IMAG iff `max_re` $\le10^{-3}$·`zero1_abs`; otherwise STORED-OTHER. It is compared with this run's `dgeev`$(A)$ type and with the exact-parity expectation (odd → REAL; even → the rule (b) predicted type).
  - **Caveat, stated in advance:** the archived B4s matrices may differ from this run's exported doubles; this happened at 2 of 7 step-2 settings. A (c) disagreement then concerns only the split type of the archived matrices. It is **not** evidence for or against T0. Only (a), (a′) and (b) concern the same exported matrix.
- **Non-binding diagnostic.** `dgeev`$(A^{\top})$ type, reported. An $A$/$A^{\top}$ type difference is recorded as "floating cluster type rounding-sensitive".

**Tallies reported:** (a) PASS/FAIL/N/A; (a′) consistent/FAIL; (b) by even/odd $n$; (c) vs expected and vs this `dgeev`; and, for rows 1–4, the pre-stated outcome (i)–(iv) or (i′)/(ii′) of S0.4.

## S6. Runtime cap, workers, pilot gate

- **Single foreground command:** `sh sim/lab/b4k/run_step3.sh` from the repository root. **Hard cap 1200 s** wall clock from its start. **At most 4 concurrent worker processes** in total, counting exports, `dgeev`, certifications and optional bracket evaluations. No background job is polled by the author.
- **Order:**
  1. Build. Check the SHA256 of this file against the value hard-coded in `run_step3.sh`.
  2. Synthetic control.
  3. G1.
  4. Regression G2: export, `dgeev` and certification of R, sequential.
  5. Export plus `dgeev` of the 5 step-3 settings on the worker pool, in the order #5, #1, #2, #3, #4, so that the longest `dgeev` (N=599) starts first.
  6. **Pilot:** the certification of #1 starts as soon as G1 and G2 are finished and #1's export and `dgeev` exist. It may overlap the remaining export and `dgeev` jobs. This can only lengthen the measured pilot time, so it biases the gate toward NOT RUN, never toward a cap overrun.
  7. **Pilot gate** (evaluated when the pilot finishes, at elapsed time $t_{\rm dec}$, with measured certification wall time $t_p$):
  $$T_{599}=1.25\;t_p\;\Big(\tfrac{599}{399}\Big)^{3.5}\approx5.19\,t_p,\qquad\textbf{GO}\iff t_{\rm dec}+T_{599}\le1080\ {\rm s}.$$
     - **Exponent 3.5, fixed here.** It is conservative relative to the measured step-2 growth: Fraction certification $199\to299$ gives $\approx3.3$; Bareiss `peval` $597\to897$ gives $\approx3.2$; the random micro-benchmark gives 2.5–2.8.
     - **Factor 1.25** allows for 4-way load.
     - **Bound 1080 s** is the no-new-start time, which leaves a 90 s margin to the 1170 s kill time.
     - If NO-GO, or if the pilot fails operationally (no measurement), #5 is "UNCERTIFIED (NOT RUN, operational)" and left for step 3b. Its `dgeev` type, if available, is printed **info only** and no floating-pair rule is evaluated for it.
  8. After the pilot, certifications #2, #3, #4 (and #5 if GO) start at once.
  9. **Stop rule (unchanged from step 2):** no job starts at elapsed $\ge1080$ s, and any job still running at elapsed $=1170$ s is terminated. Affected settings and failed exports or `dgeev` runs are "UNCERTIFIED (NOT RUN, operational)" and are listed, not omitted.
  10. Write the outputs and SHA256SUMS.txt.
- The official results are those of `run_step3.sh`. Total runtime and the pilot decision (with $t_p$, $t_{\rm dec}$, $T_{599}$) are recorded in `summary.txt`.

## S7. Optional post-hoc exact bracket (non-binding; as step-2 D2)

This stage runs only within the same command and cap, only after **all** preregistered certifications have started, and only if the step-2 pencil self-test (`certify_step2.pencil_selftest`, unchanged) PASSes. For each certified N=399 setting it runs the step-2 `peval` evaluations (unchanged code: factor 1.01, end points rounded outward to 12-bit dyadics, real $z$ if $n(K_0^{\rm fl})$ is odd and imaginary $z$ if even). It is never run for N=599. Settings rows 1–3 are queued first. It changes no verdict, rule or tally. Uniqueness of the crossing is not certified in the even case. If it runs, its output is `bracket.csv`.

## S8. Outputs

`data/lab/b4k/step3/results.csv` (one row per step-3 setting), `checks.csv` (every binding check of every setting, plus G1/G2 rows), `summary.txt` (lines `VERDICT TALLY`, `RULE (a)`, `RULE (a')`, `RULE (b)`, `RULE (c)`, `PILOT`, `GATE G1`, `GATE G2`, `RUNTIME` against the cap), `SHA256SUMS.txt` (including the uncommitted scratch export and `dgeev` files), and `bracket.csv` only if S7 runs. Step-1, step-2 and B4s files are not modified.

## S9. Expectations stated in advance (HYPOTHESIS; not rules)

- Rows 1–3: outcome (i), i.e. an even exact $n(K_0^{\rm fl})$, is more likely than (ii). The reasons are the step-2 precedent and the fact that the stored `minK2` values ($\le6.4\times10^{-14}$) lie below the expected `dsyev` eigenvalue error. I do not know any exact inertia of any $h=0.1$ matrix.
- Row 4: outcome (i′), an odd exact $n$, for the same reasons.
- Verdicts: INDEX-ZERO-PROVEN is plausible where the consistency checks pass. The minK tolerance may be tight, because the step-2 $\Delta$minK values reached $4.27\times10^{-8}$ against a tolerance of $6\times10^{-8}$.
- Timing: N=399 Bareiss certification is roughly 80–200 s. The N=599 gate may go either way.
