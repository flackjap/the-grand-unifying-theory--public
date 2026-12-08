# B4k step 2 — certified $l=0$ Hamiltonian–Krein count at the 7 remaining $h=0.2$ B4s settings, and a test of the floating-pair parity prediction (Corollary T0)

> **Track:** B · **Task:** B4k step 2 of 3 (size-bounded) · **Author:** Claude (Opus 5.5), research-author role · **Date:** 2026-12-08 · **Review status:** revision r1, after cross-provider review r1 (verdict *revise*; findings F1–F4 addressed, see §8 D8).
> **Nature:** exact-rational certification on finite real matrices assembled by the unmodified B4s code at 7 settings, plus a test of a rigorous parity consequence of Corollary T0 on the same matrices. No physical axiom is introduced. No B4s file, step-1 file, verdict or register entry is changed. The step-1 binding verdict at $(0.474,0.2,40)$ is **not** re-adjudicated and stays **UNCERTIFIED**.

Labels: **[EST]** ESTABLISHED · **[MA]** MODEL_ASSUMPTION · **[DER]** DERIVATION · **[CC]** CONDITIONAL_CONSTRUCTION · **[NUM]** NUMERICAL_OBSERVATION · **[HYP]** HYPOTHESIS · **[OQ]** OPEN_QUESTION.

**Standing N3 scope (applies to every statement below unless it says otherwise).** *These results hold for the finite real matrices $(K_0^{\rm fl},G)$ of the B4s discrete $l=0$ linearization of the M-FLS radial soliton, as exported in this run by the unmodified B4s code at $h=0.2$ and $(\omega,r_{\max})\in\{0.30,0.70,0.90\}\times\{40\}\cup\{0.30,0.474,0.70,0.90\}\times\{60\}$ (export files identified by SHA256 in `data/lab/b4k/step2/SHA256SUMS.txt`), and for the exact-kernel target pairs $(\tilde K_0,G)$ constructed from them. They say nothing about the continuum $l=0$ problem, $h=0.1$, $l\ge1$, nonlinear or orbital stability, other models, or the foundational Dynamic-Space Hypothesis. A failure or success here concerns these matrices only.*

## Headline

1. **Binding verdicts (pre-registered, PREREG_STEP2.md):** all 7 settings are **INDEX-ZERO-PROVEN**; there are 0 INDEX-MISMATCH, 0 UNCERTIFIED, 0 NOT RUN. At every setting:
   - $n(K_{UW})=1$, with no eigenvalue in $[-\tau,\tau]$, $\tau=10^{-8}$;
   - $K_{VV}$ has exactly one eigenvalue in $(-\tau,\tau)$;
   - $\eta\le7.5\times10^{-13}\le\tau/2$;
   - $S<0$ exactly, which gives the certified count $P=k_r+2k_c+2k_i^-=1-1=0$ for the exact-kernel target pair;
   - every re-assembly consistency check passes;
   - the stored B4s spectrum is consistent-with-0.

   **Caveat that must travel with this result.** At 5 of 7 settings the verdict depends on the prospectively corrected minK tolerance, half a printed unit plus $10^{-8}$, which the task prescribed and PREREG_STEP2 §S3 fixed before computing. Under the step-1 rule $|\Delta{\rm minK}|\le10^{-8}$, reported as a secondary line, those 5 settings would have been UNCERTIFIED, with $\Delta$ from $1.01\times10^{-8}$ to $4.27\times10^{-8}$. All of these $\Delta$ are below the stored field's half-unit of $5\times10^{-8}$.
2. **Floating-pair test (Corollary T0 on the unprojected exported matrices):**
   - The exact inertia is $n(K_0^{\rm fl})=1$ (odd) at $(0.70,40)$, $(0.90,40)$ and $(0.70,60)$, and $2$ (even) at the other four. $K_0^{\rm fl}$ is certified nonsingular everywhere.
   - **Rule (a), binding: 3 PASS, 0 FAIL, 4 N/A.** At all three odd settings `dgeev` on the same exported companion matrix returns exactly one eigenvalue with `WI`$=0$ and `WR`$>0$.
   - **Rule (a′), secondary parity check: 7/7 consistent.**
   - **Rule (c), stored split type vs exact expectation: 7/7 agree.** The stored real-pair splits (Re ≈ 3.8–5.7e−8) are exactly the odd-$n$ settings.
3. **Rule (b), non-binding first-order prediction:**
   - The predicted *type* agrees with `dgeev` at 7/7 settings.
   - The *magnitude* agrees within the preregistered factor 1.25 at only **2/7** settings: $(0.474,60)$ with ratio 1.004 and $(0.90,60)$ with ratio 0.997. **5/7 are MAG-DISAGREE**, with ratios 0.726, 3.716, 1.819, 1.667 and 1.319. This is reported as a disagreement, not explained away.
4. **Post-hoc exact bracket (not preregistered, non-binding; D2).** For the three odd settings, Corollary T0 with $n=1$ forces *exactly one* positive real eigenvalue $\lambda^*$ of the exact floating companion matrix. Exact sign evaluations of $\det Q(\lambda)$ certify $\lambda^*$ within $\pm1.04\%$ of the first-order prediction (factor 1.01, end points rounded outward to 12-bit dyadics; the realized brackets span $-1.03\%$ to $+1.04\%$). `dgeev`'s reported $|\lambda|$ is therefore certified **not** to be that eigenvalue: the ratio `dgeev`/$\lambda^*$ lies in 0.718–0.734, 3.678–3.755 and 1.650–1.685 (bounds rounded outward). At the four even settings, an imaginary eigenvalue $i\mu^*$ is certified within $\pm1.04\%$ of the prediction, each with net inertia change $-1$. So for these 7 matrices the first-order formula is accurate where it can be checked, and the MAG-DISAGREE outcomes at the odd settings are `dgeev` magnitude errors.
5. **What this explains (scoped).** At the three odd settings, the tiny positive real parts in the B4s tables are a genuine eigenvalue pair $\pm\lambda^*$ of the *rounded* assembled matrix. Here $\lambda^*\approx1.0$–$3.0\times10^{-8}$ in exact arithmetic, and B4s reports $3.8$–$5.7\times10^{-8}$. The pair exists because the near-kernel eigenvalue of $K_{VV}^{\rm fl}$ is exactly positive, which makes $n(K_0^{\rm fl})$ odd. The exact-kernel target pair, which differs from the rounded matrix by $\|\delta\|_2\le\eta\le8.3\times10^{-15}$ at those settings, has count 0 and a purely imaginary spectrum (Corollary T1). This is a statement about these finite matrices. It is not a statement about the continuum or about physical stability.

---

## 1. Question, success and failure conditions (restated before running)

**Q1.** At the 7 settings, does exact-rational inertia certification of the exported $(K_0,G)$ give $k_r+2k_c+2k_i^-=0$ for the exact-kernel target pair, consistent with the stored spectrum?
**Q2.** Does the certified exact inertia of the unprojected $K_0^{\rm fl}$ correctly predict, via Corollary T0, whether the zero cluster of the same exported pair splits into a real or an imaginary pair?

**Success conditions:**
- PREREG_STEP2 is written before any step-2 computation, with the thresholds copied from step 1 and the print-resolution tolerance derived.
- Each setting receives exactly one preregistered verdict.
- All binding checks are recorded in one machine-readable file.
- Floating-pair rule (a) is evaluated, and any FAIL is reported.
- The run is one foreground command of at most 20 min.
- Step-1 files are byte-identical.
- The patch has at most 12 files and no binaries or exports.

**Failure conditions:**
- post-hoc changes to rules;
- step-1 or B4s file changes;
- an (a)-FAIL hidden or attributed to tooling without evidence;
- operational failures described as evidence;
- out-of-scope generalization;
- cap overrun or background polling;
- omitted settings;
- unverified references marked verified, or a novelty claim.

**Pre-registration.**
- `PREREG_STEP2.md` was written at 09:07 UTC. Its SHA256 was frozen at 09:08:35 UTC as `2ba559f3fd345dfb7f8f541ce6903ebd08bf40d38fed27989b07e7f2f06c6560`. The file is unchanged since then, and that hash matches the committed file.
- The first step-2 computation, the regression run in D4, started after 09:08:35. The first step-2 setting computation, the pilot, started at 09:12:25 UTC.
- The disclosure in PREREG_STEP2 §S0 lists what was read beforehand: the stored B4s rows of all 7 settings and the step-1 results.

---

## 2. Method (as preregistered; pointers)

- **Matrices.** For each setting, `sim/lab/b4k/export_k0.cpp` (the unchanged step-1 file, which `#include`s the unmodified `sim/lab/b4s/b4s_spectral.cpp`) writes every nonzero of $K_0$ and $G$ and the background $a$ as exact hex floats into `$LAB_SCRATCH/b4k_step2/`. These files are **not committed**. Their SHA256 hashes are in `data/lab/b4k/step2/SHA256SUMS.txt`.
- **Exact certification** (`sim/lab/b4k/certify_step2.py`, mode `one`, PREREG_STEP2 §S2). It imports `parse_export`, `ldl_band` and `ldl_solve` from the unchanged step-1 `certify_inertia.py`. Its steps are identical to step-1 PREREG §P3.3–P3.6:
  - six banded exact $LDL^{\top}$ factorizations ($K_{UW}$ and $K_{VV}$, each at shifts $-\tau,0,+\tau$);
  - the exact $\eta$ test;
  - the exact solve of $K_{UW}X_1=-G\Phi$, with a zero-residual check;
  - the exact $S$.
- **Consistency checks** (§S3):
  - bg_Q and bg_C to $10^{-7}$;
  - minK and minK3 to $\tfrac12u+10^{-8}$, where $u$ comes from the exponent of the stored `%.6e` string;
  - $8\pi hS$ against the stored $S_{\rm dir}$ to $10^{-6}$ relative;
  - the step-1 synthetic control batch A re-run, which must PASS.
- **Verdict mapping:** step-1 PREREG §P4, unchanged (§S4).
- **Floating-pair test** (§S5). `sim/lab/b4k/floating_split.cpp` reads the export file and assembles $A=\begin{pmatrix}0&I\\-K_0^{\rm fl}&-G\end{pmatrix}$ exactly as `b4s_spectral.cpp:266–274` does. It calls LAPACK `dgeev` with JOBVL=JOBVR='N' on $A$, and on $A^{\top}$ as a diagnostic.
- **Runtime** (§S6): 4 worker processes, FIFO in order O, cap 1200 s.

---

## 3. Results per setting [NUM; exact where stated]

All inertia entries are exact (Sylvester's law on exact-rational pivots; no zero pivot occurred). Δ denotes |this run − stored|. Source: `data/lab/b4k/step2/results.csv`, `checks.csv`, `summary.txt`.

| $\omega$ | $r_{\max}$ | N | $n(K_{UW}\!-\!\tau,\,K_{UW},\,K_{UW}\!+\!\tau)$ | $n(K_{VV}\!-\!\tau,\,K_{VV},\,K_{VV}\!+\!\tau)$ | $\eta$ | $S$ (exact, sign −) | $8\pi hS$ vs $S_{\rm dir}$ rel. | Δ minK / tol | Δ minK3 / tol | step-1 rule (minK ≤1e-8) | stored max_re | $P$ | **verdict** |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.70 | 40 | 199 | 1/1/1 | 1/0/0 | 8.27e−15 | −20.91314440 | 3.0e−9 | 4.27e−8 / 6.0e−8 | 1.1e−11 / 1.05e−8 | FAIL | 5.74e−8 | 0 | **INDEX-ZERO-PROVEN** |
| 0.90 | 40 | 199 | 1/1/1 | 1/0/0 | 7.30e−15 | −15.69135677 | 2.1e−9 | 3.36e−8 / 6.0e−8 | 4.6e−10 / 1.05e−8 | FAIL | 3.77e−8 | 0 | **INDEX-ZERO-PROVEN** |
| 0.30 | 40 | 199 | 1/1/1 | 1/1/0 | 3.64e−14 | −294.5087653 | 2.3e−10 | 3.9e−9 / 1.5e−8 | 5.3e−11 / 1.05e−8 | OK | 7.1e−15 | 0 | **INDEX-ZERO-PROVEN** |
| 0.70 | 60 | 299 | 1/1/1 | 1/0/0 | 7.63e−15 | −20.22238773 | 4.0e−9 | 4.27e−8 / 6.0e−8 | 1.5e−11 / 1.05e−8 | FAIL | 4.94e−8 | 0 | **INDEX-ZERO-PROVEN** |
| 0.474 | 60 | 299 | 1/1/1 | 1/1/0 | 6.43e−13 | −61.12625675 | 1.2e−9 | 1.01e−8 / 6.0e−8 | 2.2e−10 / 1.05e−8 | FAIL | 1.6e−14 | 0 | **INDEX-ZERO-PROVEN** |
| 0.90 | 60 | 299 | 1/1/1 | 1/1/0 | 7.46e−13 | −15.05358617 | 1.7e−9 | 3.34e−8 / 6.0e−8 | 4.9e−10 / 1.05e−8 | FAIL | 3.8e−14 | 0 | **INDEX-ZERO-PROVEN** |
| 0.30 | 60 | 299 | 1/1/1 | 1/1/0 | 3.66e−14 | −270.6004947 | 1.9e−10 | 8.6e−10 / 1.5e−8 | 9.5e−11 / 1.05e−8 | OK | 4.0e−14 | 0 | **INDEX-ZERO-PROVEN** |

Other binding checks, all OK at all 7 settings (the full list is in `checks.csv`):
- exact symmetry, skewness and band pattern of the export;
- $K_0=K_{UW}\oplus K_{VV}$;
- $G$ pattern;
- $a>0$;
- no zero pivot;
- zero-residual exact solve;
- $S\ne0$;
- $|\Delta{\rm bg\_Q}|\le5\times10^{-9}$, $|\Delta{\rm bg\_C}|\le5\times10^{-9}$;
- synthetic batch A PASS: 240/240 MATCH, coverage SUFFICIENT, DISCRIMINATING, identical to step 1.

The stored spectrum is consistent-with-0 at every setting: a 2-eigenvalue cluster $\le10^{-5}$, third $\ge4.3\times10^{-2}$, max_re $\le5.8\times10^{-8}\le10^{-6}$.

**Interpretation [DER from Theorem T and Corollary T1 + the certified NUM above].** For each target pair $(\tilde K_0,G)$, $k_r+2k_c+2k_i^-=n(\tilde K_0)-n(S)=1-1=0$. Every eigenvalue of its companion matrix is purely imaginary; $0$ has a single Jordan block of length 2; every nonzero eigenvalue is semisimple with $\mathcal E$-positive-definite eigenspace. The target pair is a specific rational matrix pair determined by the export file. It differs from the rounded matrix by $\|\delta\|_2\le\eta$.

---

## 4. Floating-pair test [DER (Corollary T0) + NUM]

$n(K_0^{\rm fl})=n(K_{UW})+n(K_{VV})$ is taken from the unshifted exact factorizations. $\mu_1=a^{\top}K_{VV}a/|a|^2$ is the exact Rayleigh quotient. The prediction is $\lambda^2\approx-\mu_1|a|^2/S$, so with $S<0$ the predicted type is REAL iff $\mu_1>0$. Columns "obs" are `dgeev`$(A)$ on the exported companion matrix. "#posreal" counts eigenvalues with `WI`$=0$ and `WR`$>0$.

| $\omega$ | $r_{\max}$ | $n(K_0^{\rm fl})$ | $\mu_1$ | pred. type | pred. $\lvert\lambda\rvert$ | obs. type (A / Aᵀ) | obs. $\lvert\lambda\rvert$ | ratio | #posreal | (a) | (a′) | (b) | stored type | (c) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.70 | 40 | **1** | +1.518e−15 | REAL | 2.335e−8 | REAL / REAL | 1.695e−8 | 0.726 | 1 | **PASS** | ok | MAG-DISAGREE (info) | REAL | AGREE |
| 0.90 | 40 | **1** | +6.593e−16 | REAL | 1.016e−8 | REAL / REAL | 3.774e−8 | 3.716 | 1 | **PASS** | ok | MAG-DISAGREE (info) | REAL | AGREE |
| 0.30 | 40 | 2 | −5.054e−15 | IMAG | 4.343e−8 | IMAG / IMAG | 7.900e−8 | 1.819 | 0 | N/A | ok | **MAG-DISAGREE** | IMAG | AGREE |
| 0.70 | 60 | **1** | +2.364e−15 | REAL | 2.963e−8 | REAL / REAL | 4.940e−8 | 1.667 | 1 | **PASS** | ok | MAG-DISAGREE (info) | REAL | AGREE |
| 0.474 | 60 | 2 | −2.375e−13 | IMAG | 3.208e−7 | IMAG / IMAG | 3.222e−7 | 1.004 | 0 | N/A | ok | **AGREE** | IMAG | AGREE |
| 0.90 | 60 | 2 | −3.974e−13 | IMAG | 2.545e−7 | IMAG / IMAG | 2.538e−7 | 0.997 | 0 | N/A | ok | **AGREE** | IMAG | AGREE |
| 0.30 | 60 | 2 | −5.073e−15 | IMAG | 4.540e−8 | IMAG / IMAG | 5.989e−8 | 1.319 | 0 | N/A | ok | **MAG-DISAGREE** | IMAG | AGREE |

"(info)" means rule (b) is only binding-in-form for even $n$ and is printed for odd $n$ as information (PREREG_STEP2 §S5(b)).

**Outcomes:**
- **Rule (a), binding: 3 PASS / 0 FAIL / 4 N/A.**
- **Rule (a′): 7/7 consistent.**
- **Rule (b):**
  - type agrees at 7/7;
  - among the four even settings, where (b) applies, magnitude AGREE 2 and MAG-DISAGREE 2: $(0.30,40)$ with ratio 1.82 and $(0.30,60)$ with ratio 1.32;
  - all three odd settings are MAG-DISAGREE (information only).
- **Rule (c): 7/7 agree** with the expectation (odd → REAL, even → first-order type) and 7/7 with this run's `dgeev`.
- The $A$ and $A^{\top}$ cluster types are the same at 7/7. The magnitudes from $A$ and $A^{\top}$ differ: for example $(0.70,40)$ gives $1.69\times10^{-8}$ vs $2.48\times10^{-8}$, and the corresponding $\lambda^2$ differ by up to $1.6\times10^{-15}$.

**Answer to Q2 [NUM].** At all 7 settings the parity of the exact inertia of the unprojected $K_0^{\rm fl}$ predicts the split type that `dgeev` finds on the same exported matrix. It also predicts the split type stored by B4s. The odd parity, at $(0.70,40)$, $(0.70,60)$ and $(0.90,40)$, coincides exactly with the stored "real-pair, Re ≈ 3.8–5.7e−8" rows. Exact $n(K_0^{\rm fl})$ is odd there because the near-kernel eigenvalue of $K_{VV}^{\rm fl}$ is positive; the exact $K_{VV}^{\rm fl}$ inertia is 0. At the other four settings it is negative. No (a)-FAIL occurred, so the test did not falsify the applicability of T0 to the assembled matrices. The test *could* have failed: a `dgeev` output with a conjugate pair in place of a real pair at an odd setting would have been a FAIL.

**Scope of (c).** The archived B4s matrices are not available. This run's `dgeev` cluster equals the stored `zero1_abs`/`zero2_abs` to all 7 printed digits at 5 settings, and this run's `dsyev` minK2 equals the stored value to all printed digits at those 5. At $(0.70,40)$ and $(0.30,40)$ they differ:
- cluster $1.69\times10^{-8}$ vs stored $5.74\times10^{-8}$, and $7.90\times10^{-8}$ vs $8.49\times10^{-8}$;
- minK2 $+1.81\times10^{-14}$ vs stored $-5.72\times10^{-14}$, and $-4.73\times10^{-14}$ vs $-1.04\times10^{-15}$.

[HYP] The archived matrices at these two settings were not bit-identical to this run's (cf. step-1 D4). So the stored row at $(0.70,40)$, which has `n_neg_K`=2 and a real pair, cannot be certified here. Rule (c) agreement there concerns only the type.

---

## 5. Post-hoc exact bracket of the zero cluster [DER + NUM, exact; NOT preregistered, non-binding — D2]

**Why.** The rule (b) MAG-DISAGREE outcomes admit two explanations: (i) `dgeev`'s own rounding, or (ii) an inaccurate first-order formula. The $A$/$A^{\top}$ diagnostic shows rounding sensitivity at the $10^{-15}$ level in $\lambda^2$, but it cannot discriminate between the two. An exact test can.

**Premises of Lemmas B1 and B2** (all three are checked exactly for every exported matrix: binding checks in `checks.csv`, and, since revision r1, a fail-closed `check_pencil_premises` inside `pencil_matrix` that raises an error when any of them is violated):
- **(S)** $K$ is exactly symmetric.
- **(D) Block decoupling:** $K=K_{UW}\oplus K_{VV}$, i.e. $K_{UV}=0$ and $K_{VW}=0$.
- **(Gp)** $G$ is nonzero only at $(U_i,V_i),(V_i,U_i)$, with $G_{VU}=-G_{UV}$.

Premise (D) was missing from the round-0 statement of both lemmas (review r1, finding F1). Without it both lemmas are false: with $K_{UV}\ne0$, $(JQ)_{UV}=K_{UV}+\lambda G_{UV}$ but $(JQ)_{VU}=-K_{UV}+\lambda G_{UV}$, and $(D^*Q(i\mu)D)_{UV}=iK_{UV}-\mu G_{UV}$ is not real. The reviewer gave explicit $N=1$ counterexamples; I reproduced them in scratch (the unguarded code returned sign $+1$ where the true ${\rm sign}\det Q(1)=-1$, and $n=0$ where the true $n(Q(i))=1$). All 7 exported matrices satisfy (D) exactly, so none of the numbers below are affected.

**Lemma B1 (real $z$) [DER; premises (S), (D), (Gp)].**
- Let $Q(z)=z^2I+zG+K$ and $J={\rm diag}(I_U,-I_V,I_W)$.
- For real $\lambda$, $JQ(\lambda)$ is symmetric. Its $UV$ entry is $K_{UV}+\lambda G_{UV}=\lambda G_{UV}$ by (D), and its $VU$ entry is $-(K_{VU}+\lambda G_{VU})=\lambda G_{UV}$ by (D) and (Gp). Its $VW$ and $WV$ entries are $-K_{VW}=0$ and $K_{WV}=0$ by (D). The $UU$, $UW$, $WW$ and $VV$ blocks are symmetric by (S).
- $\det Q(\lambda)=(-1)^N\det(JQ(\lambda))$, so ${\rm sign}\det Q(\lambda)=(-1)^{N+n(JQ(\lambda))}$ whenever $JQ(\lambda)$ is nonsingular.
- $\lambda$ is an eigenvalue of $A$ iff $\det Q(\lambda)=0$, since $A(X,\lambda X)=\lambda(X,\lambda X)\iff Q(\lambda)X=0$.

**Lemma B2 (imaginary $z$) [DER; premises (S), (D), (Gp)].**
- $Q(i\mu)=K-\mu^2I+i\mu G$ is Hermitian (by (S) and skewness of $G$).
- With the unitary $D={\rm diag}(I_U,iI_V,I_W)$, $D^*Q(i\mu)D=K-\mu^2I+M$, where $M_{U_iV_i}=M_{V_iU_i}=-\mu G_{U_iV_i}$. By (D) the $UV$, $VU$, $VW$, $WV$ blocks of $K$ vanish, so no factor $\pm i$ multiplies a $K$ entry and the matrix is real symmetric. It is congruent to $Q(i\mu)$ and has the same inertia.
- If $n(\cdot)$ differs at $\mu_1<\mu_2$, with both matrices nonsingular, then by continuity of the eigenvalues of the Hermitian family some eigenvalue vanishes at some $\mu\in(\mu_1,\mu_2)$. Then $i\mu$ is an eigenvalue of $A$.
- For a simple eigenvalue branch $\nu(\mu)$ of $Q(i\mu)$ vanishing at $\mu^*\ne0$ with eigenvector $X$, $\nu'(\mu^*)=-(\mu^{*2}|X|^2+X^*KX)/(\mu^*|X|^2)$. This uses first-order perturbation of a simple Hermitian eigenvalue together with $Q(i\mu^*)X=0$. **For $\mu^*>0$**, a negative-Krein crossing ($\mu^{*2}|X|^2+X^*KX<0$) has $\nu'(\mu^*)>0$ and so lowers $n(\cdot)$ by one as $\mu$ increases; for $\mu^*<0$ the direction reverses (review r1, finding F3). All four brackets below lie in $\mu>0$. A net change of $-1$ across a bracket is *consistent with* a single negative-Krein crossing, but it does not by itself prove one.

**Lemma B3 (uniqueness, odd case) [DER; Corollary T0].** If $K_0^{\rm fl}$ is nonsingular with $n(K_0^{\rm fl})=1$, then $k_r+2k_c+2k_i^-=1$, so $k_r=1$ and $k_c=k_i^-=0$. Hence $A$ has exactly one eigenvalue $\lambda^*$ in $(0,\infty)$, and it is algebraically simple. On $(0,\lambda^*)$, $\det Q$ has the sign of $\det K_0^{\rm fl}<0$; on $(\lambda^*,\infty)$ it is positive. One sign evaluation therefore locates $\lambda$ relative to $\lambda^*$.

**Computation.**
- The bracket end points are $m_{\rm pred}/1.01$ and $1.01\,m_{\rm pred}$, rounded *outward* to 12-bit dyadics. The factor 1.01 was fixed before the first evaluation, and no other factor was tried.
- The exact inertia is computed by fraction-free (Bareiss) banded elimination on the interleaved $(U_i,V_i,W_i)$ ordering, with bandwidth 6. The pivots are exact leading principal minors $D_k$, and $n$ is the number of sign changes in $1,D_1,\dots$ [EST: Jacobi–Sylvester rule for inertia from leading minors when all $D_k\ne0$, equivalent to $LDL^{\top}$ pivots $D_{k+1}/D_k$; integer-preserving elimination: Bareiss 1968, not retrieved].
- Controls:
  1. Against the step-1 `ldl_band` (Fraction $LDL^{\top}$) on 400 random banded rational matrices: 0 mismatches.
  2. The Bareiss inertia of $K_{VV}$ and $K_{VV}\pm\tau I$ equals the certified values.
  3. A $\lambda=0$ control at both odd N=199 settings: $n(JQ(0))=n(K_{UW})+N-n(K_{VV})=200$ and ${\rm sign}\det Q(0)=-1$. Both OK.
  4. An independent first evaluation at $(0.70,40)$ with the step-1 Fraction $LDL^{\top}$ and unrounded end points gave the bracket $[2.31174,2.35821]\times10^{-8}$, consistent.
  5. *(Revision r1.)* A pencil self-test runs at the start of every `drive` and gates the bracket stage (`certify_step2.py selftest`; lines `PENCIL SELF-TEST` in `summary.txt`). (i) Four premise violations must be rejected: the reviewer's two $N=1$ counterexamples ($K_{UV}\ne0$), one with $K_{VW}\ne0$, and one with $G_{VU}\ne-G_{UV}$. Result: 4/4 rejected. (ii) On 60 random valid pencils ($N=2,3$, fixed seed), `pencil_matrix` + Bareiss is compared with independent exact routes. Real $z$: the sign of $\det Q(\lambda)$ by dense elimination of $Q$ itself, 30/30 agree, both signs seen. Imaginary $z$: $n(Q(i\mu))$ from the realification $\begin{pmatrix}A&-B\\B&A\end{pmatrix}$ of $Q(i\mu)=A+iB$, which doubles every eigenvalue, factored by the step-1 Fraction $LDL^{\top}$; 30/30 agree, $n$ values 1–7 seen. Scratch negative controls showed the test discriminates. With the premise check bypassed, the counterexamples give wrong answers. With the inertia routine corrupted, agreement drops to 15/30 and 1/30, and the self-test FAILs.

| $\omega$ | $r_{\max}$ | kind | certified interval | evidence | `dgeev` $\lvert\lambda\rvert$ | `dgeev`/exact |
|---|---|---|---|---|---|---|
| 0.70 | 40 | real, unique (B3) | $\lambda^*\in[2.311572,\,2.358865]\times10^{-8}$ | sign det Q: −1 / +1 | 1.694682e−8 | **0.718–0.734** (outside) |
| 0.90 | 40 | real, unique | $\lambda^*\in[1.005174,\,1.025910]\times10^{-8}$ | −1 / +1 | 3.773946e−8 | **3.678–3.755** (outside) |
| 0.70 | 60 | real, unique | $\lambda^*\in[2.932939,\,2.993329]\times10^{-8}$ | −1 / +1 | 4.940204e−8 | **1.650–1.685** (outside) |
| 0.30 | 40 | imaginary | some $i\mu^*$, $\mu^*\in[4.300091,\,4.387402]\times10^{-8}$ | $n$: 2 → 1 | 7.899939e−8 | outside; uniqueness not certified |
| 0.474 | 60 | imaginary | some $i\mu^*$, $\mu^*\in[3.175810,\,3.241003]\times10^{-7}$ | 2 → 1 | 3.222478e−7 | inside |
| 0.90 | 60 | imaginary | some $i\mu^*$, $\mu^*\in[2.519228,\,2.571614]\times10^{-7}$ | 2 → 1 | 2.538056e−7 | inside |
| 0.30 | 60 | imaginary | some $i\mu^*$, $\mu^*\in[4.493631,\,4.585308]\times10^{-8}$ | 2 → 1 | 5.988883e−8 | outside; uniqueness not certified |

Source: `data/lab/b4k/step2/bracket.csv`. The ratio column is $[\,|\lambda|_{\tt dgeev}/\lambda_{\rm hi},\ |\lambda|_{\tt dgeev}/\lambda_{\rm lo}\,]$, with the lower bound rounded down and the upper bound rounded up in the last printed digit. (Round 0 printed 0.718–0.733, 3.68–3.75 and 1.65–1.68 here or in the prose; those were partly rounded inward. Corrected in r1, finding F2.) The interval end points relative to the first-order value are $\lambda_{\rm lo}/m_{\rm pred}\in[0.98975,0.99006]$ and $\lambda_{\rm hi}/m_{\rm pred}\in[1.01007,1.01035]$ across the 7 settings.

**Reading.**
- [NUM, exact] At the three odd settings, the unique positive real eigenvalue of the exact floating companion matrix lies within $\pm1.04\%$ of the first-order value $\sqrt{\mu_1|a|^2/|S|}$. That is the factor 1.01 widened by the outward 12-bit dyadic rounding of the end points. The `dgeev` value is certified not to be it.
- [NUM, exact] At the four even settings, an imaginary eigenvalue $i\mu^*$ with $\mu^*>0$ lies within $\pm1.04\%$ of the first-order value, with the inertia-change sign of a negative-Krein crossing (Lemma B2, $\mu^*>0$).
- [HYP, medium] `dgeev`'s zero-cluster magnitude is unreliable on these matrices when the exact $|\lambda^{*2}|\lesssim2.1\times10^{-15}$. Observed $|\lambda^2_{\rm dgeev}-\lambda^2_{\rm pred}|\le4.4\times10^{-15}$ at all 7 settings, compared with $\varepsilon\|A\|_1\approx3\times10^{-14}$. This is consistent with the $\sqrt{\text{perturbation}}$ sensitivity of a near-defective eigenvalue pair. The *type* nevertheless came out right at 7/7. In the odd case this is forced only if `dgeev`'s backward perturbation preserves the sign of $\det$ near the cluster. That is an observation here, not a guarantee.
- This finding is **independent of the verdicts**. It sharpens step-1 K14 at these settings, and it is *not* a re-adjudication of step 1: the split *type* is a property of the assembled matrix, while the split *magnitude* reported by `dgeev` is rounding-dominated when $|\lambda^*|\lesssim5\times10^{-8}$.

---

## 6. Model assumptions register (neutrality standard §3)

### Model assumptions register — B4k step 2, discrete $l=0$ gyroscopic pencil of the M-FLS linearization (`sim/lab/b4k/`, B4s code unmodified)
| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Two coupled continuous fields (real massless $\sigma$, complex $\psi$, $U(1)$) of M-FLS, unchanged; B4k adds nothing | `IMPOSED` (by the source model) | B4s §2.1; register §4.1 |
| Mathematical model | Linearization about the nodeless radial background, $l=0$ sector, gyroscopic form $\ddot X+G\dot X+KX=0$ (B4s D1–D4). Theorem T, T0, T1 (step 1) and Lemmas B1–B3 (here) are finite-dimensional linear algebra | `IMPOSED` (model, ansatz) + `DERIVED` (T, T0, T1, B1–B3 given their premises; B1/B2 require $K=K_{UW}\oplus K_{VV}$ and the $G$ pattern, both checked exactly for every exported matrix) | B4s §2; REPORT.md §2; §5 here |
| Discretization | B4s 4th-order $\rho=r\cdot$field stencil, parity ghosts; $N=199$ ($r_{\max}=40$) and $N=299$ ($r_{\max}=60$); assembled by the B4s functions | `COMPUTATIONAL` | B4s §3; §2 |
| Regulator / cutoff | $h=0.2$; Dirichlet box $r_{\max}\in\{40,60\}$; 7 settings | `COMPUTATIONAL` | PREREG_STEP2 §S1 |
| Boundary conditions | Dirichlet wall for perturbations; background with harmonic exterior ($\sigma(\infty)=1$) | `COMPUTATIONAL` + `IMPOSED` | B4s §3 |
| Other numerical choices | Background by B4s Newton (double, threads pinned). Exact rational $LDL^{\top}$ on the exported doubles; $\tau=10^{-8}$; $\eta\le\tau/2$; minK/minK3 tolerance $\tfrac12u+10^{-8}$. `dgeev` (Accelerate, JOBV='N', 1 thread) on $A$ and $A^{\top}$. Post-hoc: Bareiss exact inertia, bracket factor 1.01, 12-bit dyadic end points | `COMPUTATIONAL` | §2, §5 |
| Excitation ladder X0–X5 | **X0:** spherically symmetric background ansatz; perturbations restricted to $l=0$ · **X1:** discrete background as computed by B4s (not re-certified) · **X2:** NOT ADDRESSED · **X3 (spectral criterion, symmetry-preserving, finite matrices only):** count 0 certified for the exact-kernel target pairs at 7 settings (INDEX-ZERO-PROVEN); the rounded matrices at 3 settings carry one certified real pair $\pm\lambda^*$, $\lambda^*\sim10^{-8}$ (a property of the rounded matrices, not evidence about the continuum) · **X4, X5:** NOT ADDRESSED | mixed | §3–5 |
| Geometric facets | Dimensionality 3, flat background, spherical symmetry: `IMPOSED` (inherited from B4s). Nothing geometric is derived | `IMPOSED` | B4s §4 |
| Result type | Certified finite-matrix computation (stability *index* of finite matrices) + conditional construction of the exact-kernel target + derivation-based parity test | | |
| Scope sentence (N3) | "These results hold for the finite real B4s $l=0$ matrices exported in this run at $h=0.2$ and the 7 named $(\omega,r_{\max})$, and for the exact-kernel target pairs built from them; they say nothing about the continuum, $h=0.1$, $l\ge1$, nonlinear or orbital stability, other models, or the foundational hypothesis." | | |

---

## 7. Claim table

| # | Statement | Label | Evidence | Scope | Conf. |
|---|---|---|---|---|---|
| S2-1 | At all 7 settings: $n(K_{UW})=1$ with no eigenvalue in $[-\tau,\tau]$; $K_{VV}$ has exactly one eigenvalue in $(-\tau,\tau)$; $\eta\le7.5\times10^{-13}$; $S<0$ exactly | NUM (exact) | `results.csv`, `checks.csv` | exported matrices, 7 settings | high |
| S2-2 | For each target pair: $k_r+2k_c+2k_i^-=0$; spectrum on $i\mathbb R$; nonzero part semisimple and $\mathcal E$-definite | DER (T, T1) + NUM (S2-1) | §3 | 7 target pairs | high |
| S2-3 | Pre-registered verdicts: 7 × INDEX-ZERO-PROVEN | NUM | `summary.txt` | 7 settings | high |
| S2-4 | Under the step-1 tolerance ($10^{-8}$), 5/7 settings would fail the minK check ($\Delta=1.01$–$4.27\times10^{-8}$, all < print half-unit $5\times10^{-8}$) | NUM | `checks.csv` (secondary rows) | 7 settings | high |
| S2-5 | Exact $n(K_0^{\rm fl})=1$ at $(0.70,40),(0.90,40),(0.70,60)$; $=2$ at the other 4; nonsingular at all 7 | NUM (exact) | `results.csv` | exported matrices | high |
| S2-6 | Rule (a): 3 PASS, 0 FAIL, 4 N/A; (a′) 7/7 consistent; (c) 7/7 agree | NUM | `summary.txt` | exported matrices; (c) also archived rows (caveat §4) | high |
| S2-7 | Rule (b): type 7/7; magnitude AGREE 2/7, MAG-DISAGREE 5/7 (2 of them in the even cases where (b) applies) | NUM | `results.csv` | exported matrices, this `dgeev` | high |
| S2-8 | Odd settings: exactly one positive real eigenvalue $\lambda^*$ of the exact floating companion matrix, certified within $\pm1.04\%$ of first order (factor 1.01, end points rounded outward to 12-bit dyadics); `dgeev`/$\lambda^*$ in 0.718–0.734, 3.678–3.755, 1.650–1.685 (outward-rounded) | DER (B1, B3) + NUM (exact; post hoc) | `bracket.csv` | 3 exported matrices | high |
| S2-9 | Even settings: an imaginary eigenvalue $i\mu^*$, $\mu^*>0$, within $\pm1.04\%$ of first order, net inertia change −1 | DER (B2) + NUM (exact; post hoc) | `bracket.csv` | 4 exported matrices | high |
| S2-10 | The B4s tiny positive real parts at the 3 odd settings are a genuine real pair of the rounded assembled matrices (sign of the near-kernel eigenvalue of $K_{VV}^{\rm fl}$), not present in the exact-kernel target pairs | DER + NUM | S2-2, S2-5, S2-8 | these finite matrices only; archived matrices at (0.70,40) not certified (§4) | high (this run's matrices) |
| S2-11 | `dgeev`'s zero-cluster *magnitude* is rounding-dominated when $\lvert\lambda^{*2}\rvert\lesssim2.1\times10^{-15}$ on these matrices | HYP | §5 reading; $A/A^{\top}$ diagnostic | these matrices, Accelerate `dgeev` | medium |
| S2-12 | Archived B4s matrices at (0.70,40) and (0.30,40) were not bit-identical to this run's | HYP | §4 (cluster and minK2 differ; 5 other settings agree to 7 digits) | those 2 settings | medium |
| S2-13 | Lemmas B1, B2 (congruence/sign identities; crossing direction for $\mu^*>0$), B3 (uniqueness from T0) | DER | §5 | finite pencils with $K$ exactly symmetric, **$K=K_{UW}\oplus K_{VV}$ ($K_{UV}=K_{VW}=0$)**, and $G$ nonzero only at $(U_i,V_i),(V_i,U_i)$ with $G_{VU}=-G_{UV}$; false without the block-decoupling premise (review r1 F1) | high |
| S2-14 | Exports bit-identical in 5 executions (pilot + 3 full runs in round 0 + 1 full run in revision r1); pre-registered outputs identical apart from timing (`checks.csv` byte-identical in r1) | NUM | §8, `SHA256SUMS.txt` | this machine/toolchain | high |
| S2-17 | Pencil self-test: 4/4 premise violations rejected; 30/30 real and 30/30 imaginary random valid pencils agree with independent exact routes | NUM (tooling control) | `summary.txt` PENCIL SELF-TEST lines; `certify_step2.py selftest` | the code path `pencil_matrix` + `bareiss_band_inertia` | high |
| S2-15 | Step-1 verdict at (0.474,0.2,40) stays UNCERTIFIED; not re-adjudicated | (statement of procedure) | PREREG_STEP2 §S1 | — | — |
| S2-16 | Continuum $l=0$ count, $h=0.1$ (step 3), uniqueness of the even-case crossing, Krein sign of $i\mu^*$, novelty of Theorem T | OPEN_QUESTION | §10 | — | — |

---

## 8. Deviations, errors and honest notes

- **D1 (pre-freeze edit of PREREG_STEP2).** About one minute after writing it, and before freezing its hash or computing anything, I corrected an arithmetic slip in the illustrative tolerance values of §S3. It had said "6e−8 for all settings"; at $\omega=0.30$ (exponent −2) the value is $1.5\times10^{-8}$. The rule itself, which computes the tolerance from the stored string, was not changed. The frozen hash is that of the corrected file.
- **D2 (post-hoc exact bracket; not preregistered).**
  - What was added after the preregistered results were seen: the §5 analysis, the `peval` mode and `bareiss_band_inertia` in `certify_step2.py`, `bracket.csv`, and the bracket lines in `summary.txt`.
  - Nature: non-binding. It changes no verdict, threshold or rule.
  - Scheduling: bracket jobs are queued only after all 7 preregistered certifications have started.
  - Parameter choices: the factor 1.01 was fixed before the first evaluation. The 12-bit outward rounding and the switch from Fraction $LDL^{\top}$ to Bareiss were made for speed after one Fraction evaluation, $(0.70,40)$ at 492 s for 4 evaluations, showed the cap would otherwise be exceeded. That first evaluation's bracket agrees with the final one.
  - Code status: Bareiss is new code. Its controls are listed in §5.
- **D3 (three full runs).**
  - Run 1 at 09:14 UTC: preregistered stages only, total 197 s.
  - Run 2 at 09:33 UTC: added the post-hoc stage, total 382 s.
  - Run 3 at 09:46 UTC, the final run whose outputs are committed: total **387 s**. Two changes went in before it: `sys.dont_write_bytecode` (run 2 had left a `__pycache__` in `sim/lab/b4k/`, which I deleted because it was out of scope), and floating-pair rule rows added to `checks.csv`.
  - `results.csv` from runs 1 and 3 agree in every cell except the timing column, and the export hashes are identical.
- **D4 (computations before the official run, all in scratch).**
  1. *Regression:* the new code run on the step-1 setting $(0.474,40)$. It reproduced every step-1 exact quantity: inertias, pivot bit sizes, $S$, $\eta$, and export SHA256 `202aab18…`. Applying the step-2 rules there would map to INDEX-ZERO-PROVEN, as step-1 K16 already noted. **This is not a verdict.** The step-1 verdict stays UNCERTIFIED.
  2. *Timing pilot* (preregistered), $(0.474,60)$: 131 s. Its export is bit-identical to the official one.
- **D5 (task text vs stored data).** The task says real-pair splits occur at $\omega=0.70$ only. The stored data also show one at $(0.90,40)$. I disclosed this in PREREG_STEP2 §S0.3 before computing.
- **D6 (output file not listed in PREREG §S7).** `bracket.csv` belongs to the post-hoc stage (D2).
- **D7 (limits of the floating test).** Rules (a) and (a′) compare a *floating* `dgeev` output with an exact property of the matrix. A PASS says that `dgeev`'s output was compatible with the certified parity. It does not certify `dgeev`'s eigenvalues. The §5 bracket shows that their magnitudes are, in fact, inaccurate at 3 settings.
- **D8 (revision r1: response to cross-provider review r1).** No preregistered rule, threshold, verdict category or binding check was changed. PREREG_STEP2.md is byte-identical (SHA256 `2ba559f3…6560`).
  - **F1 (major; accepted).** Lemmas B1 and B2 lacked the block-decoupling premise $K=K_{UW}\oplus K_{VV}$, and `pencil_matrix` silently overwrote any $K_{U_iV_i}$ entry. Fixes:
    - the premise is added to §5 and to claim S2-13;
    - new `check_pencil_premises` makes `pencil_matrix`, and therefore `peval`, fail closed on violations of (S), (D), (Gp) and the bandwidth;
    - `bareiss_band_inertia` now rejects entries outside its band;
    - a gating self-test was added (§5 control 5).

    The 7 exported matrices satisfy (D) exactly (binding check "K_0 = K_UW (+) K_VV", OK at 7/7), so no reported number changes. The reviewer's two counterexamples were reproduced in scratch and are now rejected.
  - **F2 (minor; accepted).** "Within ±1%" is now "within ±1.04% (factor 1.01, end points rounded outward to 12-bit dyadics)". The `dgeev`/exact ratio bounds are printed with outward rounding: 0.718–0.734, 3.678–3.755 and 1.650–1.685. The round-0 prose had 0.72–0.73, 3.68–3.75 and 1.65–1.68, and the 0.733 in the round-0 table is likewise inward by one unit. This holds in the headline, §5, S2-8 and S2-9.
  - **F3 (minor; accepted).** The crossing-direction remark in Lemma B2 now states $\mu^*>0$ and the reversal for $\mu^*<0$. All brackets are at $\mu>0$.
  - **F4 (suggestion; accepted).**
    - In `certify_one`, the unshifted inertias $n(K_{UW})$ and $n(K_{VV})$ no longer depend on the shifted $\pm\tau$ factorizations. The floating-pair nonsingularity flag is now `block check OK and both unshifted factorizations pivot-free`, which is exactly what PREREG_STEP2 §S5(a) requires. The preregistered verdict still requires all six factorizations, because the `all six exact` entry of the certification checks is unchanged.
    - `summary.txt` adds two disaggregated rule (b) lines: even $n$ (the rule applies), AGREE=2 and MAG-DISAGREE=2; odd $n$ (information only), MAG-DISAGREE=3. The pooled line is kept.

    Neither change alters any output value at these 7 settings.
  - **Re-run.** Run 4 (r1), at 10:12:47–10:19:06 UTC, was a single foreground `sh sim/lab/b4k/run_step2.sh` with total **379 s** (cap 1200 s). Compared with round-0 run 3:
    - all 7 export hashes and the synthetic-control hash are identical;
    - `checks.csv` is byte-identical;
    - `results.csv` and `bracket.csv` differ only in timing columns;
    - `summary.txt` differs only by the 2 rule (b) lines, the 2 PENCIL SELF-TEST lines and the timing lines.

    The `dgeev_*.txt` hashes differ because those files contain wall-time lines; the eigenvalue-derived cells of `results.csv` are identical. The committed outputs are those of run 4.
- **Repository checks.** The workspace is not a git checkout, so I did not run `make` targets on a clean head commit. To avoid out-of-scope writes, I compiled the same sources with the Makefile flags into the scratch area and ran the commands the targets run. I re-ran them in revision r1 (Apple clang 21.0.0, Python 3.14.8), with identical summary lines:
  - `verify`: **SUMMARY: 30 passed, 0 failed**;
  - `replay-check`: **REPLAY REGRESSION CHECKS: 82 passed, 0 failed**; **BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed**; `--self-test-fail` exited 1 as required (81 passed, 1 failed);
  - `stage0-verify`: **VERIFIED OK, both optimization levels; negative control PASS, both optimization levels**.

  The reviewer should re-run `make verify replay-check stage0-verify` on the PR head.
- **Step-1 artifacts.** I checked SHA256 before and after for PREREG.md, REPORT.md, run_step1.sh, certify_inertia.py, export_k0.cpp, synthetic_control.cpp and all 5 files at the top level of `data/lab/b4k/`. All 11 are unchanged. Revision r1 repeated this check for the same 11 files plus PREREG_STEP2.md, and also for all 14 files under `sim/lab/b4s/` and `data/lab/b4s/`. Everything is unchanged.

## 9. Reproduction

One foreground command from the repository root:
```
sh sim/lab/b4k/run_step2.sh
```
- Final run (run 4, revision r1): **379 s total** (build 3 s, synthetic 0 s, export + `dgeev` 16 s, self-test + certification + post-hoc bracket 360 s), against a cap of 1200 s. The round-0 final run took 387 s. The preregistered certifications alone finish at about 200 s.
- Self-test alone: `python3 -I sim/lab/b4k/certify_step2.py selftest` (< 1 s, exit 0 on PASS).
- Machine: 8 cores (4 performance), 4 worker processes.
- Outputs: `data/lab/b4k/step2/{results.csv, checks.csv, bracket.csv, summary.txt, SHA256SUMS.txt}`.
- Uncommitted export and `dgeev` files go to `$LAB_SCRATCH/b4k_step2/`, and their SHA256 hashes are in `SHA256SUMS.txt`. The `dgeev_*.txt` files contain wall-time lines, so only their eigenvalue lines are reproducible bit for bit.
- Toolchain: Apple clang 21.0.0 (arm64-apple-darwin25.6.0), Accelerate LAPACK, Python 3.14.8 (stdlib only).

Key summary lines (`data/lab/b4k/step2/summary.txt`):
```
VERDICT TALLY: INDEX-ZERO-PROVEN=7, INDEX-MISMATCH=0, UNCERTIFIED=0 ; NOT RUN (operational)=0
RULE (a) binding: N/A=4, PASS=3
RULE (a') secondary: CONSISTENT=7
RULE (b) non-binding: AGREE=2, MAG-DISAGREE=5
  RULE (b) even n(K0fl), rule applies: AGREE=2, MAG-DISAGREE=2
  RULE (b) odd n(K0fl), info only: MAG-DISAGREE=3
RULE (c) stored vs expected: AGREE=7
DIAG dgeev(A^T) vs dgeev(A) type: SAME=7
PENCIL SELF-TEST (tooling control, review r1 F1): premise violations rejected 4/4
PENCIL SELF-TEST random valid pencils (seed 20261208): real sign det Q agree 30/30 (signs seen [-1, 1]); imaginary n(Q(i mu)) agree 30/30 (n values seen [1, 2, 3, 4, 5, 6, 7]) -> PASS
RUNTIME build=3s synthetic=0s export+dgeev=16s certify=360s total=379s (cap 1200s)
```

## 10. Open questions

- **[OQ]** The continuum $l=0$ count and phase-mode multiplicity (B4S-23, B4S-24): untouched.
- **[OQ]** $h=0.1$ settings ($N=399/599$): step 3.
- **[OQ]** In the even cases: is the certified imaginary crossing the only eigenvalue near 0 other than its conjugate, and is it simple with negative Krein signature ($k_i^-=1$)? Only the net inertia change is certified.
- **[OQ]** Whether a structure-preserving (Hamiltonian) eigensolver would reproduce the certified cluster magnitudes. S2-11 is untested beyond the $A/A^{\top}$ diagnostic.
- **[OQ]** Novelty of Theorem T: unknown, and not claimed. It is likely a finite-dimensional special case of known Hamiltonian–Krein index theory (step-1 §2.3); this was not verified in this session.

## References

- E. H. Bareiss, "Sylvester's identity and multistep integer-preserving Gaussian elimination", *Math. Comp.* 22(103) (1968) 565–578, doi:10.1090/S0025-5718-1968-0226829-0. Bibliographic data seen only in a web-search result in this session. The source was **not retrieved** (the proxy refused), so the paper is not relied on: the integer identity used is stated in the code docstring and tested numerically.
- R. A. Horn, C. R. Johnson, *Matrix Analysis*, 2nd ed., Cambridge UP 2013: Sylvester's law of inertia and Weyl's inequality, as cited in step 1. **Not retrieved** in this session.
- LAPACK `dgeev` documentation (real eigenvalues returned with `WI(j)=0`). The netlib page was **not retrievable** in this session. The convention is the one B4s and the step-1 synthetic control already rely on.
