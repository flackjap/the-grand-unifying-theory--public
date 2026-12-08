# B4k step 3a — certified $l=0$ Hamiltonian–Krein count and floating-pair parity test at the four $h=0.1$, $r_{\max}=40$ B4s settings (N=399), with a timed pilot gate for N=599

> **Track:** B · **Task:** B4k step 3a (size-bounded) · **Author:** Claude (Opus 5.5), research-author role · **Date:** 2026-12-08 · **Review status:** round 0, not yet reviewed.
> **Nature:** exact-rational certification on finite real matrices that the unmodified B4s code assembles at 5 settings, plus a test of a rigorous parity consequence of Corollary T0 on the same matrices. No physical axiom is introduced. No B4s, step-1 or step-2 file, verdict or register entry is changed. The step-1 binding verdict at $(0.474,0.2,40)$ stays **UNCERTIFIED**. Step-2 verdicts are final.

Labels: **[EST]** ESTABLISHED · **[MA]** MODEL_ASSUMPTION · **[DER]** DERIVATION · **[CC]** CONDITIONAL_CONSTRUCTION · **[NUM]** NUMERICAL_OBSERVATION · **[HYP]** HYPOTHESIS · **[OQ]** OPEN_QUESTION.

**Standing N3 scope (applies to every statement below unless it says otherwise).** *These results hold for the finite real matrices $(K_0^{\rm fl},G)$ of the B4s discrete $l=0$ linearization of the M-FLS radial soliton, as exported in this run by the unmodified B4s code at $h=0.1$ and $(\omega,r_{\max})\in\{(0.474,40),(0.30,40),(0.90,40),(0.70,40),(0.474,60)\}$ (export files identified by SHA256 in `data/lab/b4k/step3/SHA256SUMS.txt`). They also hold for the exact-kernel target pairs $(\tilde K_0,G)$ built from those matrices, and, for the floating-pair test, for LAPACK `dgeev` (Accelerate, one thread) on this machine. They say nothing about the continuum $l=0$ problem, $l\ge1$, nonlinear or orbital stability, other models, or the foundational Dynamic-Space Hypothesis.*

## Headline

1. **Floating-pair rule (a), binding: 4 FAIL, 1 PASS.** The exact inertia is $n(K_0^{\rm fl})=1$ (odd) and $K_0^{\rm fl}$ is certified nonsingular at **all five** settings. Corollary T0 therefore requires the exact companion matrix to have a positive real eigenvalue at all five.
   - `dgeev`$(A)$ on the same exported matrix returns **no** eigenvalue with `WI`$=0$, `WR`$>0$ at $(0.474,40)$, $(0.30,40)$, $(0.90,40)$ and $(0.474,60)$. It returns a conjugate imaginary pair instead. **These are rule (a) FAILs, and they count as FAILs.**
   - Rule (a) PASSes only at $(0.70,40)$. Rule (a′) gives 4 FAIL(a′) and 1 consistent.
2. **The preregistered outcome (PREREG_STEP3 §S0.4) at the three odd-`n_neg_K` settings is (ii), not (i).** The exact $n(K_0^{\rm fl})$ is odd, so the stored `dsyev` count `n_neg_K`$=1$ is *right* there. The imaginary zero cluster, both stored and in this run's `dgeev`, is what conflicts with the certified parity. My preregistered expectation (§S9: outcome (i) more likely) was **wrong**.
   - At $(0.70,40)$ the outcome is (i′): the exact $n$ is 1, and the stored `n_neg_K`$=2$ is wrong for this run's matrix.
   - At $(0.474,60)$ the stored `n_neg_K`$=2$ also differs from the exact $n=1$. This setting has no preregistered outcome row.
3. **Exact evidence on the tooling cause of the FAILs** (post-hoc, optional, non-binding, §S7). It does **not** change the FAIL count.
   - At the four N=399 settings, exact sign evaluations of $\det Q(\lambda)$ (Lemma B1) show ${\rm sign}\det Q=-1$ at $\lambda_{\rm lo}$ and $+1$ at $\lambda_{\rm hi}$. So a real root, i.e. a positive real eigenvalue $\lambda^*$ of the exact floating companion matrix, lies in a $\pm1.04\%$ interval around the first-order value. By Lemma B3 / T0 it is the unique one.
   - The intervals are $[5.627,5.741]$, $[5.518,5.630]$, $[3.664,3.738]$ and $[5.291,5.399]\times10^{-8}$.
   - At $(0.474,40)$, $(0.30,40)$ and $(0.90,40)$, `dgeev`'s "no positive real eigenvalue" output is therefore **certified wrong** for these exact matrices.
   - At $(0.474,60)$, N=599, no bracket was run (excluded by §S7), so that FAIL has no exact tooling evidence.
4. **Binding verdicts: 5 × INDEX-ZERO-PROVEN** (0 INDEX-MISMATCH, 0 UNCERTIFIED, 0 NOT RUN). At every setting:
   - $n(K_{UW})=1$ with no eigenvalue in $[-\tau,\tau]$;
   - $K_{VV}$ has exactly one eigenvalue in $(-\tau,\tau)$, and it is positive ($n(K_{VV})=0$);
   - $\eta\le3.4\times10^{-14}$;
   - $S<0$ exactly, so $P=0$;
   - all consistency checks pass, and the stored spectrum is consistent-with-0.

   **Caveat:** at 4 of 5 settings the verdict depends on the corrected minK tolerance (half a printed unit plus $10^{-8}$; $\Delta=2.6$–$3.7\times10^{-8}$ against $6\times10^{-8}$). The step-1 rule ($10^{-8}$) is reported as a secondary line and fails there.
5. **N=599 pilot gate: GO, and the setting was certified.** Pilot $t_p=79.0$ s, decision at 129 s, projection $T_{599}=409$ s, $129+409=538\le1080$. The N=599 certification took 341 s.
   - **Total runtime 643 s** (cap 1200 s), with ≤4 workers. G1 PASS and G2 PASS (bit-for-bit) came before any $h=0.1$ result was used.
6. **Scoped reading.** For these five exported matrices the near-kernel eigenvalue of $K_{VV}^{\rm fl}$ is exactly positive. So the rounded matrices carry one real pair $\pm\lambda^*$, $\lambda^*\approx3.7$–$5.7\times10^{-8}$ (certified at N=399). The exact-kernel target pairs have count 0 and purely imaginary spectra.
   - `dgeev` does not resolve the split type at this scale ($\lambda^{*2}\approx1.3$–$3.3\times10^{-15}$ vs $\varepsilon\|A\|_1\approx1.2\times10^{-13}$). Its type flips between $A$ and $A^{\top}$ at 2 of 5 settings.
   - The stored B4s $h=0.1$ split *types* (IMAG at 4 settings) are therefore not reliable descriptions of the assembled matrices. This concerns finite matrices and a LAPACK routine. It is not evidence about the continuum, physical stability, or the hypothesis.

---

## 1. Question, success and failure conditions (restated before running)

**Q1.** At the four N=399 settings (and N=599 if the pilot permits), does exact certification give $k_r+2k_c+2k_i^-=0$ for the exact-kernel target pair, consistent with the stored spectrum?
**Q2.** Does the exact inertia parity of the unprojected $K_0^{\rm fl}$, through Corollary T0, correctly predict the real or imaginary split of the zero cluster? In particular, what happens where the stored `n_neg_K`$=1$ but the stored cluster is imaginary?

**Success conditions** (from the task): the prereg is hashed before any step-3 computation; exactly one verdict per setting; rule (a) is evaluated wherever $n$ is odd, and FAILs go into the headline; the regression and G1 pass first; one command of ≤1200 s with ≤4 workers; protected files are byte-identical; every statement is labelled and N3-scoped.
**Failure conditions:** rules changed after results; a hidden or softened (a)-FAIL; operational failures used as evidence; protected files modified; cap overrun; out-of-scope writes; unverified references marked verified; novelty claims.

**Pre-registration.** `PREREG_STEP3.md` was written from 10:51 UTC. Its SHA256 was frozen at 10:53:02 UTC as `741d20cdc08a0b423c1a5dcb71c714d3bc3794274266f8d14ce0a3b03a059b47`. The official run checked the file against this value and found it UNCHANGED (first line of `summary.txt` after the header). Before the freeze, the only computation was a timing micro-benchmark on random synthetic matrices (disclosed in PREREG §S0.5).

---

## 2. Method (as preregistered; pointers)

- **Matrices.** For each setting, `sim/lab/b4k/export_k0.cpp` (the unchanged step-1 file, which `#include`s the unmodified `sim/lab/b4s/b4s_spectral.cpp`) writes every nonzero of $K_0$ and $G$, and the background vector $a$, as exact hex floats into `$LAB_SCRATCH/b4k_step3/run/`. These files are **not committed**. Their SHA256 hashes are in `data/lab/b4k/step3/SHA256SUMS.txt`.
- **Exact certification** (`sim/lab/b4k/certify_step3.py`, mode `one`; PREREG_STEP3 §S2). The checks, verdict logic and floating-pair logic are those of step-2 `certify_one`, copied. The only change is the **Bareiss route**:
  - Five of the six inertias ($K_{UW}\pm\tau I$; $K_{VV}$, $K_{VV}\pm\tau I$) come from `bareiss_band_inertia`, imported unchanged from `certify_step2.py`. $n_{\rm neg}$ is the number of sign changes in $1,D_1,\dots,D_m$ (the leading principal minors).
  - The unshifted $K_{UW}$ and the scalar $S$ come from one new routine, `bareiss_bordered`. It eliminates $M=\begin{pmatrix}K_{UW}&r\\ r^{\top}&0\end{pmatrix}$ with the border last, where $r_{U_i}=-G_{U_iV_i}a_i$ and $r_{W_i}=0$. Then $D_1,\dots,D_m$ are the leading minors of $K_{UW}$, $D_{m+1}/D_m=-r^{\top}K_{UW}^{-1}r$, and $S=|a|^2-D_{m+1}/D_m$.
  - **[DER]** With $x=K_{UW}^{-1}r$ and $G_{V_iU_i}=-G_{U_iV_i}$ (a binding exact check), the step-2 definition gives $S=|a|^2+\sum_ia_iG_{V_iU_i}x_{U_i}=|a|^2+r^{\top}K_{UW}^{-1}r$. The bordered identity is the Schur determinant formula [EST; e.g. Horn & Johnson, *Matrix Analysis*, 2nd ed., §0.8.5; not retrieved, standard]. The sign-change rule is Jacobi's rule, equivalent to $LDL^{\top}$ pivots $d_k=D_k/D_{k-1}$ [EST, standard; as in step 2].
  - The step-2 binding check "exact solve: zero residual" is replaced by "exact S via bordered Bareiss: all leading minors of $K_{UW}$ nonzero, $D_{m+1}/D_m$ exact" (§S2). This is the only change to a binding check. The step-2 check *name* "all six exact LDL^T factorizations without zero pivot" is kept verbatim. Under this route it means "no zero leading minor", which is equivalent.
- **Gating controls** (§S2; both are binding inputs to every step-3 verdict):
  - **G1:** 240 random banded rational matrices (seed 20261209). Both Bareiss routines are compared with step-1 `ldl_band`/`ldl_solve`: inertia, zero-pivot agreement, and the exact Schur value.
  - **G2:** bit-for-bit regression on step-2 setting $(0.70,0.2,40)$. The export SHA256 and 23 exact cells must equal step-2 `results.csv`.
- **Consistency checks** (§S3, copied unchanged): bg_Q and bg_C to $10^{-7}$; minK and minK3 to $\tfrac12u+10^{-8}$, with $u$ from the exponent of the stored `%.6e` string; $8\pi hS$ against the stored $S_{\rm dir}$ to $10^{-6}$ relative; synthetic batch A must PASS.
- **Verdict mapping:** step-1 PREREG §P4, unchanged (§S4).
- **Floating-pair test** (§S5, unchanged): `floating_split.cpp` runs LAPACK `dgeev` (JOBVL=JOBVR='N', Accelerate, one thread) on $A=\begin{pmatrix}0&I\\-K_0^{\rm fl}&-G\end{pmatrix}$, and on $A^{\top}$ as a diagnostic.
- **Runtime** (§S6): one command, cap 1200 s, at most 4 worker processes. No new start after 1080 s; anything still running is terminated at 1170 s. The pilot is #1 $(0.474,40)$. The N=599 gate is $t_{\rm dec}+1.25\,t_p(599/399)^{3.5}\le1080$ s.

---

## 3. Gating controls [NUM]

| control | result | source |
|---|---|---|
| Synthetic batch A (step-1 binary) | PASS: 240/240 match, coverage SUFFICIENT, DISCRIMINATING | `summary.txt`; scratch `synthetic_stdout.txt` |
| G1 | **PASS**: 221 nonsingular compared, 19 zero-pivot cases agree, **0 mismatches**, 33 distinct $n_{\rm neg}$ values, both Schur signs | `summary.txt` line `GATE G1`; `checks.csv` row G1 |
| G2 | **PASS**: export SHA256 `6fd0584b…` matches step 2; 23/23 binding cells and 8/8 secondary cells string-identical to step-2 `results.csv` | `summary.txt` lines `GATE G2`; `checks.csv` rows G2 |
| Pencil self-test (gates the bracket) | PASS: 4/4 premise violations rejected; 30/30 real and 30/30 imaginary agree | `summary.txt` |

Additional tooling evidence, from before the official run, in scratch only (D2):
- G1 discriminates: two deliberate corruptions of `bareiss_bordered` (the corner update sign; the lazy border initialisation) gave 221 and 209 mismatches → FAIL.
- A plumbing test of the full driver on 5 further step-2 ($h=0.2$) settings reproduced 140 exact and rule cells of step-2 `results.csv` with 0 differences.

---

## 4. Results per setting [NUM; exact where stated]

All inertias are exact. Bareiss leading minors are exact integers, and no leading minor was zero. Δ is |this run − stored|. Source: `data/lab/b4k/step3/results.csv`, `checks.csv`, `summary.txt`.

| # | $\omega$ | $r_{\max}$ | N | $n(K_{UW}\!-\!\tau,K_{UW},K_{UW}\!+\!\tau)$ | $n(K_{VV}\!-\!\tau,K_{VV},K_{VV}\!+\!\tau)$ | $\eta$ | $S$ (exact; sign −) | $8\pi hS$ vs $S_{\rm dir}$ rel. | Δ minK / tol | Δ minK3 / tol | step-1 rule (minK ≤1e−8) | stored max_re | $P$ | **verdict** |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.474 | 40 | 399 | 1/1/1 | 1/0/0 | 3.00e−14 | −128.1174726 | 1.5e−9 | 2.77e−8 / 6.0e−8 | 4.5e−10 / 1.05e−8 | FAIL | 1.2e−13 | 0 | **INDEX-ZERO-PROVEN** |
| 2 | 0.30 | 40 | 399 | 1/1/1 | 1/0/0 | 2.47e−14 | −589.0174728 | 1.9e−10 | 9.6e−10 / 1.5e−8 | 3.4e−10 / 1.05e−8 | OK | 4.9e−14 | 0 | **INDEX-ZERO-PROVEN** |
| 3 | 0.90 | 40 | 399 | 1/1/1 | 1/0/0 | 3.35e−14 | −31.38277196 | 4.2e−9 | 3.74e−8 / 6.0e−8 | 7.2e−11 / 1.05e−8 | FAIL | 3.8e−14 | 0 | **INDEX-ZERO-PROVEN** |
| 4 | 0.70 | 40 | 399 | 1/1/1 | 1/0/0 | 2.86e−14 | −41.82630411 | 2.1e−9 | 2.60e−8 / 6.0e−8 | 1.4e−10 / 1.05e−8 | FAIL | 7.4e−8 | 0 | **INDEX-ZERO-PROVEN** |
| 5 | 0.474 | 60 | 599 | 1/1/1 | 1/0/0 | 3.13e−14 | −122.2524284 | 4.4e−10 | 2.77e−8 / 6.0e−8 | 4.5e−10 / 1.05e−8 | FAIL | 6.0e−14 | 0 | **INDEX-ZERO-PROVEN** |

The following binding checks are OK at all 5 settings (full list in `checks.csv`): exact symmetry, skewness and band of the export; $K_0=K_{UW}\oplus K_{VV}$; the $G$ pattern; $a>0$; no zero leading minor; exact bordered $S$; $S\ne0$; $|\Delta{\rm bg\_Q}|,|\Delta{\rm bg\_C}|\le5\times10^{-9}$; synthetic batch A; G1 and G2.

The stored spectrum is consistent-with-0 at every setting: a 2-eigenvalue cluster $\le1.6\times10^{-7}$, third $\ge4.3\times10^{-2}$, max_re $\le7.4\times10^{-8}$.

**Interpretation [DER from Theorem T and Corollary T1 + the certified NUM above].** For each target pair $(\tilde K_0,G)$, $k_r+2k_c+2k_i^-=n(\tilde K_0)-n(S)=1-1=0$. The companion spectrum is purely imaginary, and $0$ has a single Jordan block of length 2. The target pair differs from the rounded matrix by $\|\delta\|_2\le\eta\le3.4\times10^{-14}$.

---

## 5. Floating-pair test [DER (Corollary T0) + NUM]

$n(K_0^{\rm fl})=n(K_{UW})+n(K_{VV})$ comes from the unshifted exact eliminations. $\mu_1=a^{\top}K_{VV}a/|a|^2$ is exact. The first-order prediction is $\lambda^2\approx-\mu_1|a|^2/S$. "#posreal" counts `dgeev`$(A)$ eigenvalues with `WI`$=0$ and `WR`$>0$.

| # | $\omega,r_{\max}$ | $n(K_0^{\rm fl})$ | $\mu_1$ | pred. (first order) | `dgeev`$(A)$ cluster | `dgeev`$(A^{\top})$ | #posreal (A) | **(a)** | (a′) | (b) [info only, $n$ odd] | stored type / stored `n_neg_K` | (c) vs expected / vs this `dgeev` | prestated outcome |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.474, 40 | **1** | +7.81e−15 | REAL, 5.684e−8 | IMAG, $1.2\times10^{-13}\pm3.0126\times10^{-8}i$ | IMAG | 0 | **FAIL** | FAIL(a′) | TYPE-DISAGREE | IMAG / 1 | DISAGREE / AGREE | **(ii)** |
| 2 | 0.30, 40 | **1** | +8.32e−15 | REAL, 5.574e−8 | IMAG, $4.0\times10^{-14}\pm1.5138\times10^{-7}i$ | **REAL** (#posreal 1) | 0 | **FAIL** | FAIL(a′) | TYPE-DISAGREE | IMAG / 1 | DISAGREE / AGREE | **(ii)** |
| 3 | 0.90, 40 | **1** | +8.76e−15 | REAL, 3.701e−8 | IMAG, $-2.1\times10^{-14}\pm5.6142\times10^{-8}i$ | IMAG | 0 | **FAIL** | FAIL(a′) | TYPE-DISAGREE | IMAG / 1 | DISAGREE / AGREE | **(ii)** |
| 4 | 0.70, 40 | **1** | +7.96e−15 | REAL, 5.345e−8 | REAL, $\pm9.0741\times10^{-8}$ | **IMAG** | 1 | PASS | consistent | MAG-DISAGREE (1.698) | REAL / 2 | AGREE / AGREE | **(i′)** |
| 5 | 0.474, 60 | **1** | +8.83e−15 | REAL, 6.188e−8 | IMAG, $6.0\times10^{-14}\pm1.2239\times10^{-7}i$ | IMAG | 0 | **FAIL** | FAIL(a′) | TYPE-DISAGREE | IMAG / 2 | DISAGREE / AGREE | n/a (no row) |

**Tallies** (`summary.txt`): RULE (a) binding FAIL=4, PASS=1. RULE (a′) FAIL=4, CONSISTENT=1. RULE (b) (all info-only, since every $n$ is odd) TYPE-DISAGREE=4, MAG-DISAGREE=1. RULE (c) stored vs expected DISAGREE=4, AGREE=1; stored vs this `dgeev` AGREE=5. DIAG $A^{\top}$ vs $A$: DIFFERENT=2, SAME=3.

**Reading.**
- [NUM, exact] $K_0^{\rm fl}$ is nonsingular with $n=1$ at all five settings. The near-kernel eigenvalue of $K_{VV}^{\rm fl}$ is positive ($n(K_{VV})=0$, $n(K_{VV}-\tau I)=1$) and $\mu_1>0$ everywhere.
- [DER, T0] Hence, for each exact floating companion matrix, $k_r+2k_c+2k_i^-=1$: exactly one positive real eigenvalue, $k_c=k_i^-=0$.
- [NUM] `dgeev`$(A)$ contradicts this at 4 of 5 settings: **rule (a) FAIL**. It returns a conjugate pair with $|{\rm WR}|\le1.2\times10^{-13}$, which is the type and magnitude that B4s stored. At these 4 settings this run's `dgeev`$(A)$ $|\lambda|$ equals the stored `zero1_abs` to all 7 printed digits.
- [NUM] The $A$/$A^{\top}$ type differs at #2 and #4, so the floating cluster type is rounding-sensitive at these settings.
- **Rule (c) caveat.** At #1, #2, #3 and #5, this run's `dsyev` minK2 equals the stored value to all 7 printed digits. At #4 it does not: run $+1.99\times10^{-13}$, stored $-8.9\times10^{-15}$. So the archived matrix at #4 probably differs from this run's [HYP], and (c) there concerns the split type only.
- **Pre-stated hypothesis falsified.** PREREG §S9 expected outcome (i) at rows 1–3. Outcome (ii) occurred at all three. The stored `dsyev` count `n_neg_K`$=1$ agrees with the exact inertia there. The stored `n_neg_K` disagrees with the exact inertia at #4 (2 vs 1; the matrices may differ) and at #5 (2 vs 1, with minK2 agreeing to 7 digits, $-2.58\times10^{-13}$; the exact sign is $+$). At #5 the `dsyev` sign of the near-kernel eigenvalue is therefore wrong on what is very probably the same matrix [HYP: identity of the archived matrix not proven].

---

## 6. Pilot and N=599 [NUM]

- Pilot #1 $(0.474,40)$: certification wall time $t_p=79.0$ s. It ran while the export and `dgeev` of #4 and #5 were still running. The decision came at elapsed $t_{\rm dec}=129$ s.
- Projection $T_{599}=1.25\cdot79.0\cdot(599/399)^{3.5}=409$ s. $t_{\rm dec}+T_{599}=538\le1080$ → **GO**.
- Actual N=599 certification: 341 s wall, under 4-way load, finishing at elapsed 470 s. The measured growth from 79–88 s (N=399) to 341 s (N=599) corresponds to an exponent of about 3.4–3.6 under different loads. The fixed exponent 3.5 together with the 1.25 load factor was conservative in this run.

---

## 7. Post-hoc exact bracket of the zero cluster [DER + NUM, exact; optional, non-binding, §S7]

The bracket used the step-2 `peval` (unchanged): factor 1.01, end points rounded outward to 12-bit dyadics, real $z$ because $n$ is odd. It ran only for the four N=399 settings and was queued after all preregistered certifications had started. Lemmas B1–B3 and their premises (S), (D), (Gp) are as in REPORT_STEP2 §5; the premises are checked exactly for every export and enforced fail-closed by `check_pencil_premises`.

| # | certified interval for $\lambda^*$ | ${\rm sign}\det Q$ lo / hi | `dgeev`$(A)$ output | $\lvert\lambda\rvert_{\tt dgeev}/\lambda^*$ (outward-rounded) |
|---|---|---|---|---|
| 1 | $[5.627226,\,5.740731]\times10^{-8}$ | −1 / +1 | imaginary, $\lvert\lambda\rvert=3.012579\times10^{-8}$ | 0.524–0.536 |
| 2 | $[5.518086,\,5.630136]\times10^{-8}$ | −1 / +1 | imaginary, $1.513797\times10^{-7}$ | 2.688–2.744 |
| 3 | $[3.664172,\,3.738387]\times10^{-8}$ | −1 / +1 | imaginary, $5.614208\times10^{-8}$ | 1.501–1.533 |
| 4 | $[5.291076,\,5.398761]\times10^{-8}$ | −1 / +1 | real, $9.074087\times10^{-8}$ | 1.680–1.715 |

Source: `data/lab/b4k/step3/bracket.csv`.

- **Existence of the real eigenvalue [DER (B1) + NUM, exact].** $\det Q(\lambda)$ is a real polynomial in $\lambda$, and its sign changes from −1 to +1 across $[\lambda_{\rm lo},\lambda_{\rm hi}]$. So it has a root there, and $\lambda>0$ with $\det Q(\lambda)=0$ is an eigenvalue of $A$. This part does **not** use T0.
- **Uniqueness [DER (B3)].** Uniqueness on $(0,\infty)$ uses T0 with $n=1$.
- At #1–#3, `dgeev`'s output "no positive real eigenvalue" is therefore *certified* false for the exact exported matrices. This is exact evidence of a floating-point (LAPACK) cause for those three rule (a) FAILs. **Per PREREG §S5(a) they remain counted as FAIL.**
- At #5 (N=599) there is no exact evidence of the cause, because no bracket was run. The FAIL stands without attribution.
- [NUM] The first-order formula $\sqrt{\mu_1|a|^2/|S|}$ is accurate to within $\pm1.04\%$ at all four N=399 settings, as at $h=0.2$ in step 2.
- [HYP, medium] `dgeev` cannot resolve the split *type* when $\lambda^{*2}\approx1.3$–$3.3\times10^{-15}$, which is two orders below $\varepsilon\|A\|_1=1.19\times10^{-13}$. A backward perturbation of size $\varepsilon\|A\|$ moves $\lambda^2$ by $O(\varepsilon\|A\|)$, enough to change its sign. At $h=0.2$ (step 2) the type happened to come out right at 7/7. At $h=0.1$ it comes out wrong at 4/5. This is an explanation consistent with the data, not a proof.

---

## 8. Model assumptions register (neutrality standard §3)

### Model assumptions register — B4k step 3a, discrete $l=0$ gyroscopic pencil of the M-FLS linearization (`sim/lab/b4k/`, B4s code unmodified)
| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Two coupled continuous fields of M-FLS (real massless $\sigma$, complex $\psi$, $U(1)$), unchanged; B4k adds nothing | `IMPOSED` (by the source model) | B4s §2.1; register §4.1 |
| Mathematical model | Linearization about the nodeless radial background, $l=0$ sector, gyroscopic form $\ddot X+G\dot X+KX=0$; Theorem T, T0, T1 (step 1) and Lemmas B1–B3 (step 2) are finite-dimensional linear algebra | `IMPOSED` (model, ansatz) + `DERIVED` (T, T0, T1, B1–B3 given premises; $K=K_{UW}\oplus K_{VV}$ and $G$ pattern checked exactly for every export) | B4s §2; REPORT.md §2; REPORT_STEP2 §5 |
| Discretization | B4s 4th-order $\rho=r\cdot$field stencil, parity ghosts; $N=399$ ($r_{\max}=40$), $N=599$ ($r_{\max}=60$); assembled by the B4s functions | `COMPUTATIONAL` | B4s §3; §2 here |
| Regulator / cutoff | $h=0.1$; Dirichlet box $r_{\max}\in\{40,60\}$; 5 settings | `COMPUTATIONAL` | PREREG_STEP3 §S1 |
| Boundary conditions | Dirichlet wall for perturbations; background with harmonic exterior ($\sigma(\infty)=1$) | `COMPUTATIONAL` + `IMPOSED` | B4s §3 |
| Other numerical choices | Background by B4s Newton (double, threads pinned). Exact fraction-free (Bareiss) inertias and bordered Schur complement on the exported doubles; $\tau=10^{-8}$; $\eta\le\tau/2$; minK/minK3 tolerance $\tfrac12u+10^{-8}$; gates G1/G2. `dgeev` (Accelerate, JOBV='N', 1 thread) on $A$ and $A^{\top}$. Post-hoc bracket factor 1.01, 12-bit dyadic end points | `COMPUTATIONAL` | §2, §3, §7 |
| Excitation ladder X0–X5 | **X0:** spherically symmetric background ansatz; perturbations restricted to $l=0$ · **X1:** discrete background as computed by B4s (not re-certified) · **X2:** NOT ADDRESSED · **X3 (spectral criterion, symmetry-preserving, finite matrices only):** count 0 certified for the exact-kernel target pairs at 5 settings; the rounded matrices carry one real pair $\pm\lambda^*$, $\lambda^*\sim4$–$6\times10^{-8}$ (certified at 4 settings) — a property of rounded finite matrices, not evidence about the continuum · **X4, X5:** NOT ADDRESSED | mixed | §4–7 |
| Geometric facets | Dimensionality 3, flat background, spherical symmetry: `IMPOSED` (inherited from B4s). Nothing geometric is derived | `IMPOSED` | B4s §4 |
| Result type | Certified finite-matrix computation (stability index of finite matrices) + conditional construction of the exact-kernel target + a derivation-based parity test of a floating eigensolver | | |
| Scope sentence (N3) | "These results hold for the finite real B4s $l=0$ matrices exported in this run at $h=0.1$ and the 5 named $(\omega,r_{\max})$, for the exact-kernel target pairs built from them, and (floating-pair test) for Accelerate `dgeev` on this machine; they say nothing about the continuum, $l\ge1$, nonlinear or orbital stability, other models, or the foundational hypothesis." | | |

**N3 sentence for the negative result.** *The rule (a) FAILs show that Accelerate `dgeev` misreports the zero-cluster split type of these five specific rounded companion matrices. At three of them this is certified exactly. They exclude nothing about Corollary T0, the M-FLS model, the continuum problem, or the foundational hypothesis.*

---

## 9. Claim table

| # | Statement | Label | Evidence | Scope | Conf. |
|---|---|---|---|---|---|
| S3-1 | At all 5 settings: $n(K_{UW})=1$, with no eigenvalue in $[-\tau,\tau]$; $K_{VV}$ has exactly one eigenvalue in $(-\tau,\tau)$, and it is positive; $\eta\le3.4\times10^{-14}$; $S<0$ exactly | NUM (exact) | `results.csv`, `checks.csv` | exported matrices, 5 settings | high |
| S3-2 | For each target pair, $k_r+2k_c+2k_i^-=0$; spectrum on $i\mathbb R$ | DER (T, T1) + NUM (S3-1) | §4 | 5 target pairs | high |
| S3-3 | Preregistered verdicts: 5 × INDEX-ZERO-PROVEN; 4/5 rely on the corrected minK tolerance (step-1 rule fails, Δ = 2.6–3.7e−8) | NUM | `summary.txt`, `checks.csv` | 5 settings | high |
| S3-4 | Exact $n(K_0^{\rm fl})=1$ and $K_0^{\rm fl}$ nonsingular at all 5 settings | NUM (exact) | `results.csv` | exported matrices | high |
| S3-5 | **Rule (a): 4 FAIL, 1 PASS**; (a′) 4 FAIL, 1 consistent; (b) type disagree 4, mag disagree 1 (info only); (c) vs expected 4 DISAGREE, vs this `dgeev` 5 AGREE; $A^{\top}$ type differs at 2/5 | NUM | `summary.txt` | exported matrices, Accelerate `dgeev` | high |
| S3-6 | Prestated outcome (ii) at rows 1–3, (i′) at row 4; the preregistered expectation (i) was wrong | NUM | `summary.txt` PRESTATED lines | 4 settings | high |
| S3-7 | At #1–#4 the exact floating companion matrix has exactly one positive real eigenvalue, within ±1.04% of first order; at #1–#3 `dgeev`'s "no positive real eigenvalue" is certified false | DER (B1 existence; B3/T0 uniqueness) + NUM (exact; post hoc, non-binding) | `bracket.csv` | 4 exported N=399 matrices | high |
| S3-8 | The FAIL at #5 (N=599) has no exact evidence of its cause | NUM (absence) | no bracket by §S7 | #5 | high |
| S3-9 | `dgeev`'s split type is unreliable when $\lambda^{*2}\ll\varepsilon\|A\|_1$ (here $\sim10^{-15}$ vs $1.2\times10^{-13}$) | HYP | §5, §7 | these matrices, Accelerate `dgeev` | medium |
| S3-10 | The stored `n_neg_K` (dsyev) disagrees with the exact inertia at #4 and #5. At #5 the archived matrix is probably the same as this run's (minK2 and the `dgeev` cluster agree to 7 digits) | NUM (disagreement) + HYP (matrix identity) | §5 | #4, #5 | medium |
| S3-11 | The stored B4s $h=0.1$ split types (IMAG at 4 of these settings) are not reliable descriptions of the assembled matrices | DER + NUM (S3-4, S3-7) + HYP (archived = exported at #1–#3, #5) | §5, §7 | these 5 settings only | medium-high |
| S3-12 | G1 PASS (0/221 mismatches, discriminating), G2 PASS (bit-for-bit) before any $h=0.1$ result was used | NUM | `summary.txt`; §3 | tooling | high |
| S3-13 | Pilot gate GO (538 ≤ 1080 s); total runtime 643 s ≤ 1200 s, ≤4 workers | NUM | `summary.txt` RUNTIME, PILOT | this run | high |
| S3-14 | Step-1 verdict at (0.474,0.2,40) stays UNCERTIFIED; step-2 verdicts unchanged | (procedure) | PREREG_STEP3 §S1 | — | — |
| S3-15 | $h=0.1$, $r_{\max}=60$ for $\omega\in\{0.30,0.70,0.90\}$; uniqueness/Krein sign beyond T0; whether other LAPACK builds resolve the type; continuum count; novelty of Theorem T | OPEN_QUESTION | §11 | — | — |

---

## 10. Deviations, errors and honest notes

- **D1 (execution mode).** The command `sh sim/lab/b4k/run_step3.sh` was run **once**, from 11:06:49 to 11:17:32 UTC (643 s). The script runs in the foreground of its own shell and detaches nothing. But the agent tool's foreground limit is 600 s, below the preregistered 1200 s cap, so I launched it through the harness's non-blocking execution mode with stdout to scratch. I did not poll it. I read its outputs once.
  - **An honest note on that one read:** the harness required my structured result before the run had finished. I made **one** read of the scratch stdout at that point (the pilot was running), and submitted a structured result with status *partial*, saying no results existed. That structured result is therefore **stale**. This report, written after the run's exit notification, supersedes it.
- **D2 (computations after the prereg freeze and before the official run, all in scratch, no $h=0.1$ matrix touched):**
  - (a) a standalone G1 run (PASS);
  - (b) two corrupted copies of `bareiss_bordered` to show that G1 discriminates (FAIL, 221/209 mismatches);
  - (c) a plumbing test of the full driver on $h=0.2$ stand-in settings, with the regression setting plus 5 step-2 settings; 0 differences in 140 cells against step-2 `results.csv`;
  - (d) the three repository checks.

  None of these changed any rule, threshold or code path of the official run. The code was not edited after the plumbing test.
- **D3 (pre-prereg computation).** One timing micro-benchmark on random synthetic matrices (no B4s data), disclosed in PREREG §S0.5.
- **D4 (falsified expectation).** PREREG §S9 expected outcome (i) at rows 1–3. Outcome (ii) occurred, i.e. rule (a) FAIL. Reported as such, see the Headline.
- **D5 (check name).** The step-2 binding-check name "all six exact LDL^T factorizations without zero pivot" is kept verbatim although the route is Bareiss (§2). This was decided in the code before the run, for traceability.
- **D6 (repository checks run before, not after, the official run).** No file read by those checks was modified by the run or the patch, and the patch adds only new files.
- **D7 (limits of the floating test).** Rules (a) and (a′) compare a floating `dgeev` output with an exact property of the matrix. The FAILs say that `dgeev`'s output is incompatible with the certified parity. At #1–#3 the post-hoc bracket shows exactly that `dgeev` is the party in error. T0 is not contradicted: no exact computation here disagrees with it.

**Repository checks.** The workspace is not a git checkout, so `make` targets could not run on a clean head commit. To avoid out-of-scope writes I compiled the same sources with the Makefile flags (Apple clang, `-O3 -std=c++17 …`) into the scratch area and ran the target commands (Python 3.14.8):
- `verify`: **SUMMARY: 30 passed, 0 failed**;
- `replay-check`: **REPLAY REGRESSION CHECKS: 82 passed, 0 failed**; **BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed**; `--self-test-fail` exited 1 as required (81 passed, 1 failed);
- `stage0-verify`: **VERIFIED OK, both optimization levels; negative control PASS, both optimization levels**.

The reviewer should re-run `make verify replay-check stage0-verify` on the PR head.

**Protected files.** 35 files were hashed before any step-3 work and after the official run: PREREG.md, REPORT.md, PREREG_STEP2.md, REPORT_STEP2.md; all step-1 and step-2 code in `sim/lab/b4k/`; all files in `data/lab/b4k/` and `data/lab/b4k/step2/`; all files in `sim/lab/b4s/` and `data/lab/b4s/`. **35/35 are byte-identical.** No `__pycache__` was created in `sim/lab/b4k/`.

**Patch.** 4 source and document files (PREREG_STEP3.md, REPORT_STEP3.md, `certify_step3.py`, `run_step3.sh`) and 5 output files under `data/lab/b4k/step3/`, 9 files in total. It contains no binaries, exports or symlinks.

---

## 11. Open questions

- [OQ] The same test at $h=0.1$, $r_{\max}=60$ for $\omega\in\{0.30,0.70,0.90\}$ (step 3b).
- [OQ] Does a different LAPACK build, or `dhseqr` with balancing off, return the correct type at these matrices? Not tested.
- [OQ] Exact bracket at the N=599 setting, to resolve the cause of its FAIL.
- [OQ] Which B4s $l=0$ statements in the technical report Section 3 rely on the `dgeev` split *type* or `n_neg_K` at $h=0.1$? They need re-reading in light of S3-5 and S3-11 (not done here).
- [OQ] Continuum $l=0$ count; relation of Theorem T to the literature (no novelty claimed).

## 12. Reproduction

One command from the repository root: `sh sim/lab/b4k/run_step3.sh`
- Runtime: 643 s on 8 cores (4 performance), with 4 worker processes.
- Outputs: `data/lab/b4k/step3/{results.csv, checks.csv, summary.txt, bracket.csv, SHA256SUMS.txt}`.
- Export and `dgeev` files go to `$LAB_SCRATCH/b4k_step3/run/` and are hashed in `SHA256SUMS.txt`. The `dgeev_*.txt` files include wall times.
- Standalone G1: `python3 -I sim/lab/b4k/certify_step3.py gate1`.
- Toolchain: Apple clang (arm64-apple-darwin25.6.0), Accelerate LAPACK, Python 3.14.8 (stdlib only).

## References

- J. Bronski, M. A. Johnson, T. Kapitula, "An Instability Index Theory for Quadratic Pencils and Applications", arXiv:1207.3764 (2012). I retrieved the arXiv abstract page in this session; it is context only, and no theorem from it is used.
- E. H. Bareiss, "Sylvester's identity and multistep integer-preserving Gaussian elimination", *Math. Comp.* 22(103) (1968) 565–578, doi:10.1090/S0025-5718-1968-0226829-0. Bibliographic data comes from a search result only. **Not retrieved** (the publisher page was refused by the proxy) and not relied on; the routine is validated by G1.
- R. A. Horn, C. R. Johnson, *Matrix Analysis*, 2nd ed., Cambridge UP 2013: Sylvester's law of inertia and the Schur complement. **Not retrieved.**
