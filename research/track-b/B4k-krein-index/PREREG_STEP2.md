# B4k step 2 — pre-registration (7 remaining $h=0.2$, $l=0$ settings; floating-pair parity test)

> **Written:** 2026-12-08, 09:07 UTC (clock read at 09:07:24 UTC immediately before writing). At that time **no step-2 setting had been exported, assembled, factorized, or passed to `dgeev`**, and no step-2 code had been written or run. This file is not edited after the first step-2 computation. Deviations go to REPORT_STEP2.md §Deviations, not here. Its SHA256 at the time of writing is recorded in REPORT_STEP2.md.
> **Scope.** Finite real matrices only: the B4s discrete $l=0$ pencil $(K_0,G)$ as assembled by the unmodified `sim/lab/b4s/b4s_spectral.cpp` at the 7 settings below. No continuum, $l\ge1$, nonlinear, orbital, other-model or foundational-hypothesis content.

## S0. What was known when this was written (disclosure)

1. **Step 1 (merged):** `research/track-b/B4k-krein-index/PREREG.md`, `REPORT.md`, `data/lab/b4k/summary.txt`. In particular: Theorem T, Corollaries T0/T1; at $(0.474,0.2,40)$ the binding verdict UNCERTIFIED (minK check $\Delta=1.01\times10^{-8}$ vs tol $10^{-8}$); $n(K_{UW})=1$, $n(K_{VV}^{\rm fl})=1$, $S<0$; first-order zero-cluster estimate $3.13\times10^{-7}$ (imaginary) vs stored $3.21\times10^{-7}i$.
2. **Stored B4s rows read** for the 7 settings (`data/lab/b4s/spectrum_summary.csv`; $S_{\rm dir}$ from `data/lab/b4s/r2_checks.txt`, column `S_dir`). `top_eigenvalues.csv` rows were only counted, not read individually.

| $\omega$ | $r_{\max}$ | N | max_re | im_at_max_re | zero1_abs | zero2_abs | third_abs | n_neg_K | n_neg_K<−1e−8 | minK | minK2 | minK3 | bg_Q | bg_C | $S_{\rm dir}$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.300 | 40 | 199 | 7.145542e−15 | 1.504649e−01 | 8.492187e−08 | 8.492187e−08 | 7.797123e−02 | 2 | 1 | −4.686320e−02 | −1.043394e−15 | 9.574889e−03 | 165.76500291 | 6.46951691 | −1480.362517 |
| 0.700 | 40 | 199 | 5.736531e−08 | 0 | 5.736528e−08 | 5.736531e−08 | 7.834333e−02 | 2 | 1 | −1.749314e−01 | −5.719012e−14 | 7.468768e−03 | 26.42119682 | 1.81962439 | −105.120929 |
| 0.900 | 40 | 199 | 3.773946e−08 | 0 | 3.773946e−08 | 3.773946e−08 | 4.301286e−02 | 1 | 1 | −1.010997e−01 | 1.427857e−14 | 7.765616e−03 | 11.10317617 | 0.85128609 | −78.873362 |
| 0.300 | 60 | 299 | 4.008029e−14 | 5.225772e−02 | 5.988883e−08 | 5.988883e−08 | 5.225772e−02 | 2 | 1 | −4.686324e−02 | −1.382826e−14 | 3.676391e−03 | 165.76500291 | 6.46951691 | −1360.186442 |
| 0.474 | 60 | 299 | 1.586404e−14 | 3.222478e−07 | 3.222478e−07 | 3.222478e−07 | 5.232024e−02 | 2 | 1 | −1.156455e−01 | −2.518548e−13 | 3.260425e−03 | 63.12364704 | 3.47448659 | −307.254079 |
| 0.700 | 60 | 299 | 4.940204e−08 | 0 | 4.940204e−08 | 4.940204e−08 | 5.233201e−02 | 1 | 1 | −1.749314e−01 | 2.523148e−14 | 3.112486e−03 | 26.42119682 | 1.81962439 | −101.648808 |
| 0.900 | 60 | 299 | 3.776800e−14 | 8.726256e+00 | 2.538056e−07 | 2.538056e−07 | 4.297823e−02 | 2 | 1 | −1.010997e−01 | −3.892104e−13 | 3.197628e−03 | 11.10317620 | 0.85128609 | −75.667577 |

3. **Correction to the task text, disclosed now.** The task says the stored real-pair splits are at $\omega=0.70$ "and imaginary splits elsewhere". The stored rows show a real-pair split (`im_at_max_re`=0, `max_re`≈`zero1_abs`) at **three** settings: $(0.70,40)$, $(0.70,60)$ **and $(0.90,40)$**. Imaginary splits are stored at $(0.30,40)$, $(0.30,60)$, $(0.474,60)$, $(0.90,60)$.
4. **Expectation stated in advance (HYPOTHESIS, not a rule).** From step-1 §4.6: with $S<0$, a real pair should go with a positive small eigenvalue of $K_{VV}^{\rm fl}$ (odd $n(K_0^{\rm fl})$), an imaginary pair with a negative one (even). The stored `dsyev` strict counts `n_neg_K` (1 at $(0.70,60)$, $(0.90,40)$; 2 at $(0.70,40)$ despite a stored real pair) are rounding-level floating outputs and are not certified; the stored matrices are not bit-identical to this run's (step-1 D4). I do not know the exact inertias of any step-2 matrix.

## S1. Settings and execution order

$l=0$, $h=0.2$. Execution order **O** (fixed):

| # | $\omega$ | $r_{\max}$ | N | dim $K_0$ | companion dim |
|---|---|---|---|---|---|
| 1 | 0.70 | 40 | 199 | 597 | 1194 |
| 2 | 0.90 | 40 | 199 | 597 | 1194 |
| 3 | 0.30 | 40 | 199 | 597 | 1194 |
| 4 | 0.70 | 60 | 299 | 897 | 1794 |
| 5 | 0.474 | 60 | 299 | 897 | 1794 |
| 6 | 0.90 | 60 | 299 | 897 | 1794 |
| 7 | 0.30 | 60 | 299 | 897 | 1794 |

The step-1 setting $(0.474,0.2,40)$ is **not** recomputed in step 2 for a verdict, and its binding step-1 verdict **stays UNCERTIFIED**. It is not re-labelled, re-adjudicated, or counted in any step-2 tally. $h=0.1$ settings are step 3 and out of scope.

## S2. Certification method — copied unchanged from step 1

Each setting is processed exactly as step-1 PREREG §P3 (`PREREG.md` lines 40–51), with these source pointers:

- **Export** (PREREG.md:40): `sim/lab/b4k/export_k0.cpp` (unchanged step-1 file; it `#include`s the unmodified B4s source). **Only change:** the export file is written to `$LAB_SCRATCH/b4k_step2/` and is not committed (task requirement); its SHA256 and the regenerating command are committed. The exporter's exact symmetry/skewness/band checks are binding, as in step 1.
- **Block structure, exact** (PREREG.md:45): unchanged.
- **Exact inertia** (PREREG.md:46–49): Python `fractions`, banded $LDL^{\top}$ without pivoting, ordering $(U_1,W_1,U_2,\dots)$ for $K_{UW}$; $\tau=10^{-8}$ exactly; (a) $K_{UW}-\tau I$, $K_{UW}$, $K_{UW}+\tau I$ nonsingular with equal $n_{UW}$; (b) $n(K_{VV}+\tau I)=0$, $n(K_{VV}-\tau I)=1$, both nonsingular; (c) exact inertia of the unprojected $K_{VV}$ reported. A zero pivot fails that certification. The functions `parse_export`, `ldl_band`, `ldl_solve` are imported from the unchanged `sim/lab/b4k/certify_inertia.py`.
- **Exact-kernel target** (PREREG.md:50): $\eta\le\tau/2$ checked exactly as $8|K_{VV}a|^2\le\tau^2|a|^2$; target $(\tilde K_0,G)$; exact $X_1$ with zero-residual check; exact $S=|a|^2+\sum_i a_iG_{VU,ii}x_{U,i}$, $S\ne0$.
- **Prediction** (PREREG.md:51): $P=n_{UW}-[S<0]$.
- **Synthetic control** (PREREG.md:20–34, 60): `sim/lab/b4k/synthetic_control.cpp` (unchanged) is re-run once; "batch A PASS" is a binding input to every verdict, as in step 1.

## S3. Re-assembly consistency checks (binding; failure → UNCERTIFIED)

Unchanged from PREREG.md:42 and :44:
- $|{\rm bg\_Q}-{\rm stored}|\le10^{-7}$, $|{\rm bg\_C}-{\rm stored}|\le10^{-7}$ (stored with `%.8f`, resolution $5\times10^{-9}$, so no correction is needed).
- $|8\pi hS-S_{\rm dir}^{\rm stored}|/|S_{\rm dir}^{\rm stored}|\le10^{-6}$ (stored $S_{\rm dir}$ printed with 6 decimals; resolution $\le5\times10^{-7}$ absolute, $\le7\times10^{-9}$ relative for $|S_{\rm dir}|\ge75$; no correction needed).

**Changed prospectively (the step-1 D1 correction), minK and minK3 only:**
- *Derivation from the stored field format.* `spectrum_summary.csv` fields `minK`, `minK2`, `minK3` are written by `printf("%.6e", …)` (`sim/lab/b4s/b4s_spectral.cpp:422`, fields 20–22). A printed value $d_0.d_1\dots d_6\,\mathrm{e}{\pm}XX$ has a unit in the last place $u=10^{XX-6}$, and correct rounding places the true double within $\pm u/2$ of the printed value.
- *Tolerance.* For each of minK, minK3:
  $$|{\rm dsyev}_{\rm this\ run}-{\rm stored}|\;\le\;\tfrac12\,u({\rm stored})+10^{-8},$$
  with $u$ read from the **exponent of the stored string** (not from $\log_{10}$ of the value). The $10^{-8}$ term is a fixed run-to-run allowance for re-assembly and `dsyev` rounding. For the disclosed stored values this gives: minK at $\omega=0.30$ (exponent −2) $5\times10^{-9}+10^{-8}=1.5\times10^{-8}$; minK at $\omega\in\{0.474,0.70,0.90\}$ (exponent −1) $5\times10^{-8}+10^{-8}=6\times10^{-8}$; minK3 (exponent −3, all settings) $5\times10^{-10}+10^{-8}=1.05\times10^{-8}$. The code computes it per setting from the string; these hand values are illustrations.
- *Secondary (non-binding) line:* the step-1 rule $|\Delta|\le10^{-8}$ is evaluated and reported for every setting.

## S4. Comparison with the stored spectrum and verdict mapping — copied unchanged

PREREG.md:53–61 and :64, verbatim in effect:
- Stored rows: `spectrum_summary.csv` and `top_eigenvalues.csv` at the setting. Zero cluster $|\lambda|\le10^{-5}$.
- **Consistent-with-0:** `zero1_abs`,`zero2_abs` $\le10^{-5}$, `third_abs` $>10^{-5}$, `max_re` $\le10^{-6}$.
- **INDEX-ZERO-PROVEN:** every binding step of S2–S3 succeeds, $P=0$, and stored spectrum consistent-with-0.
- **INDEX-MISMATCH:** S2–S3 succeed and ($P=0$ and some stored eigenvalue with $|\lambda|>10^{-5}$ has ${\rm Re}\ge10^{-3}$) or ($P$ odd and consistent-with-0) or (`zero2_abs` $>10^{-3}$ or `third_abs` $\le10^{-5}$).
- **UNCERTIFIED:** anything else, including any failed binding check, stored Re in $(10^{-6},10^{-3})$, even $P\ge2$, failed synthetic control, and any **operational** failure (export/`dgeev` error, timeout, NOT RUN). An operationally UNCERTIFIED setting is labelled "UNCERTIFIED (NOT RUN, operational)" and is not evidence for or against anything.
- Tolerances: $\tau=10^{-8}$; $\eta\le\tau/2$; zero cluster $10^{-5}$; ambiguity $(10^{-5},10^{-3})$; stored-spectrum $10^{-6}$; resolved $10^{-3}$.

Each of the 7 settings receives exactly one of INDEX-ZERO-PROVEN / INDEX-MISMATCH / UNCERTIFIED. The floating-pair test (S5) does **not** enter the verdict.

## S5. Floating-pair test (Corollary T0 on the unprojected exported pair)

**Object.** The exported floating pair $(K_0^{\rm fl},G)$: exactly the doubles in the export file. Companion $A=\begin{pmatrix}0&I\\-K_0^{\rm fl}&-G\end{pmatrix}$ assembled as in `sim/lab/b4s/b4s_spectral.cpp:266–274` by a new helper `sim/lab/b4k/floating_split.cpp`, which reads the export file. LAPACK `dgeev`, JOBVL=JOBVR='N' (as B4s), Accelerate, `VECLIB_MAXIMUM_THREADS=1`.

**Exact inputs.** $n(K_0^{\rm fl}):=n(K_{UW})+n(K_{VV})$ from the unshifted exact factorizations. $K_0^{\rm fl}$ is *certified nonsingular* iff both unshifted factorizations have no zero pivot ($\det=\prod$ pivots $\ne0$). $\mu_1:=a^{\top}K_{VV}a/|a|^2$ (exact rational). $S$ as in S2.

**Rigorous basis [DER, Corollary T0, REPORT.md §2.3].** If $K_0^{\rm fl}$ is nonsingular, $k_r+2k_c+2k_i^-=n(K_0^{\rm fl})$ for the exact companion matrix, hence $k_r\equiv n(K_0^{\rm fl})\pmod 2$.

- **(a) Binding.** If $n(K_0^{\rm fl})$ is odd and $K_0^{\rm fl}$ is certified nonsingular, then `dgeev`$(A)$ must return at least one eigenvalue with `WI`$=0$ exactly (LAPACK's real-eigenvalue output) and `WR`$>0$. Otherwise **FAIL**. If $n$ is even: N/A. If nonsingularity is not certified: NOT APPLICABLE. A FAIL is reported as a FAIL; it is not attributed to tooling unless the diagnostics below give evidence, and even then it stays counted as FAIL.
- **(a′) Secondary, added here for rigour (not in the task; does not change verdicts or the (a) tally).** Whenever $K_0^{\rm fl}$ is certified nonsingular, the number of `dgeev`$(A)$ eigenvalues with `WI`$=0$, `WR`$>0$ must have the parity of $n(K_0^{\rm fl})$. A violation is recorded as FAIL(a′): the floating output then contradicts a certified property of the matrix it was computed from.
- **(b) Non-binding, first order, when $n(K_0^{\rm fl})$ is even** (also printed, flagged "info only", when odd). Predicted type: REAL if $-\mu_1/S>0$, IMAG if $-\mu_1/S<0$ (undefined if $\mu_1=0$). Predicted magnitude $m_{\rm pred}=\sqrt{|\mu_1|\,|a|^2/|S|}$. Observed cluster: the two `dgeev`$(A)$ eigenvalues of smallest modulus; *valid* iff both $\le10^{-5}$ and the third $>10^{-5}$. Observed type: **REAL** if both have `WI`$=0$ and `WR` of opposite signs; **IMAG** if they are a conjugate pair (`WI`$\ne0$) with $|{\rm WR}|\le0.1|{\rm WI}|$; **OTHER** otherwise. $m_{\rm obs}=\sqrt{|\lambda_1||\lambda_2|}$. Outcome: **AGREE** iff types equal and $1/1.25\le m_{\rm obs}/m_{\rm pred}\le1.25$; else TYPE-DISAGREE, MAG-DISAGREE, or INVALID-CLUSTER.
- **(c) Secondary: stored split type.** STORED-REAL iff `im_at_max_re`$=0$ and `max_re` $\ge0.5\,$`zero1_abs`; STORED-IMAG iff `max_re` $\le10^{-3}\,$`zero1_abs`; else STORED-OTHER. Compared with this run's `dgeev`$(A)$ type and with the exact-parity expectation (odd → REAL). **Caveat stated in advance:** the archived B4s run assembled matrices that are not bit-identical to this run's (step-1 D4: stored minK2 $-2.24\times10^{-13}$ vs re-run $-2.45\times10^{-13}$). The split scale $\lambda^2\sim10^{-15}$–$10^{-13}$ is the size of such rounding differences. A disagreement under (c) is therefore **not** evidence for or against T0; only (a), (a′) and (b) concern the same exported matrix.
- **Non-binding diagnostic.** `dgeev`$(A^{\top})$ (same exact spectrum, different rounding path) is also computed. Its cluster type is reported. A type disagreement between $A$ and $A^{\top}$ is recorded as "floating cluster type rounding-sensitive at this setting".

**Tally reported:** (a) PASS/FAIL/N/A counts; (a′) consistent/FAIL counts; (b) AGREE/other counts; (c) agree/disagree counts.

## S6. Runtime cap, concurrency, pilot

- **Single foreground command:** `sh sim/lab/b4k/run_step2.sh` from the repository root. **Hard cap 1200 s** wall clock from its start.
- Steps: build; synthetic control; then for each setting in order O: export (scratch) and `floating_split`; then exact certifications launched in order O on a pool of **at most 4 concurrent worker processes** (each setting is one sequential worker).
- **Stop rule:** a setting's certification is not started if elapsed $\ge1080$ s; any certification still running at elapsed $=1170$ s is terminated. Such settings, and any setting whose export or `dgeev` fails, get "UNCERTIFIED (NOT RUN, operational)" and are listed, not omitted.
- **Timing pilot (before the official run):** one foreground certification of setting #5 $(0.474,60)$ (N=299), outputs to scratch only. It may inform only whether the official run is attempted; it changes no threshold, rule, order or concurrency. If a single N=299 certification exceeds 500 s, the official run is still attempted as preregistered, and the stop rule applies.
- The official results are those of `run_step2.sh`. Total runtime is recorded.

## S7. Outputs

`data/lab/b4k/step2/results.csv` (one row per setting), `checks.csv` (every binding check with value, tolerance and result, one combined machine-readable file), `summary.txt`, `SHA256SUMS.txt` (including SHA256 of the uncommitted scratch export files). Step-1 files are not modified.
