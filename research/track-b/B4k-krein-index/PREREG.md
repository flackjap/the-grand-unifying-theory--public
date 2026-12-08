# B4k step 1 — pre-registration

> **Written:** 2026-12-08, 08:37 UTC, before any K₀ inertia, S value or synthetic-control result was computed in this task. It is not edited after data are seen. Any later deviation is recorded in REPORT.md §8, not here.
> **What was known when this was written (disclosure).** The public B4s report and its stored data files. In particular, the stored row for $(\omega,l,h,r_{\max})=(0.474,0,0.2,40)$ in `data/lab/b4s/spectrum_summary.csv` was read: `max_re`=2.68e-14, `zero1_abs`=`zero2_abs`=3.21e-7, `third_abs`=7.83e-2, `n_neg_K`=2, `n_neg_K_below_m1e-8`=1, `minK2`=−2.2e-13. The same holds for the matching `top_eigenvalues.csv` rows and for $S_{\rm dir}=-321.994560$ in `r2_checks.txt`. These are floating-point B4s outputs, not certified quantities. The rejected attempt t1208-d48408 was not available and was not used.
> **Scope.** Finite real matrices only. One setting. No continuum, function-space, nonlinear or orbital content.

## P1. The theorem to be derived (statement fixed now; proof in REPORT.md §2)

Let $K\in\mathbb R^{n\times n}$ with $K=K^{\top}$, $G\in\mathbb R^{n\times n}$ with $G=-G^{\top}$, and let
$A=\begin{pmatrix}0&I\\-K&-G\end{pmatrix}$ be the companion matrix of $\ddot X+G\dot X+KX=0$. Define, with algebraic multiplicities:
- $k_r$ = number of eigenvalues of $A$ in $(0,\infty)$;
- $k_c$ = number of eigenvalues with $\mathrm{Re}\,\lambda>0$, $\mathrm{Im}\,\lambda>0$;
- $k_i^-=\sum_{\mu>0} n\big(\mathcal E|_{\mathcal G(i\mu)}\big)$, where $\mathcal G(\lambda)$ is the generalized eigenspace of $A$ at $\lambda$ and $\mathcal E(v,w)=w^*\,\mathrm{diag}(K,I)\,v$ is the energy form; for a simple eigenvalue $i\mu$ with eigenvector $(X,i\mu X)$ this is $1$ iff $\mu^2|X|^2+X^*KX<0$;
- $n(\cdot)$ = number of negative eigenvalues (negative index).

**Theorem T (to be derived).** Premises: (F) finite dimension; (S) $K$ exactly symmetric, $G$ exactly skew; (Ker) $\ker K=\mathrm{span}\,\Phi$, $\Phi\ne0$; (C) $S:=\langle\Phi,\Phi+GX_1\rangle\ne0$, where $KX_1=-G\Phi$. Conclusion:
$$k_r+2k_c+2k_i^-=n(K)-n(S),\qquad n(S)=\begin{cases}1,&S<0\\0,&S>0.\end{cases}$$
**Sign convention (fixed now):** the constraint term is the $1\times1$ matrix $(S)$ with $S$ exactly as defined, unscaled. B4s's $S_{\rm dir}=4\pi h\langle\Phi_{\rm B4s},\Phi_{\rm B4s}+GX_1\rangle$ with $\Phi_{\rm B4s}=\sqrt2\,\Phi$ differs by the positive factor $8\pi h$ when $\Phi=(0,a,0)$. The sign is invariant under $\Phi\mapsto c\Phi$, which scales $S$ by $c^2$. The proof must also cover the structure of the generalized kernel ($\dim\mathcal G(0)=2$ under (Ker)+(C)). It must also state the nonsingular corollary ($\ker K=0\Rightarrow k_r+2k_c+2k_i^-=n(K)$).

## P2. Synthetic discriminating control (sim/lab/b4k/synthetic_control.cpp)

- **Cases:** 240 cases, $i=0..239$; size $n=4+(i\bmod 37)$, i.e. $4..40$; seed $=20261208+i$ (`mt19937_64`).
- **Construction:** $K=K'\oplus0$ with $K'=Q\,\mathrm{diag}(d)\,Q^{\top}$, explicitly symmetrized. $Q$ is random orthogonal (Householder QR of a Gaussian matrix). $n_-=i\bmod4\in\{0,1,2,3\}$ entries of $d$ are drawn uniform in $[-2,-0.2]$, the rest in $[0.2,3]$. $G=\gamma(R-R^{\top})$ with $R$ Gaussian and $\gamma\in\{0.3,1,2.5\}$ cycling. The last column/row of $G$ is then rescaled by $c$: $c$ log-uniform in $[0.1,10]$. Then $\Phi=e_n$ exactly. For $i$ odd, a random orthogonal change of basis $(K,G,\Phi)\mapsto(P^{\top}KP,P^{\top}GP,P^{\top}\Phi)$ is applied ("mixed" cases, re-symmetrized/skewed exactly). The kernel is then exact only to rounding.
- **Premise rejection (before any eigencomputation, counted and reported):** regenerate (next sub-seed) if $|S|<0.05$ or $\mathrm{cond}(K')>10^6$.
- **Predicted count:** $P=n_- - [S<0]$, with $S=1+g^{\top}K'^{-1}g$ computed in double precision in the unmixed basis ($g$ = last column of $G$ without its last entry). This is the same quantity as $\langle\Phi,\Phi+GX_1\rangle$.
- **Direct count:** LAPACK `dgeev` (right eigenvectors) on the $2n\times2n$ companion matrix.
  - *Zero cluster:* $|\lambda|\le10^{-5}$; it must contain exactly 2 eigenvalues.
  - *Ambiguity band:* any eigenvalue with $10^{-5}<|\lambda|<10^{-3}$ → AMBIGUOUS.
  - *Outside the cluster:* $|\mathrm{Re}\,\lambda|\le10^{-9}$ → imaginary type; $\mathrm{Re}\,\lambda\ge10^{-6}$ → off-axis right half-plane; $10^{-9}<|\mathrm{Re}\,\lambda|<10^{-6}$ → AMBIGUOUS.
    - Off-axis with $|\mathrm{Im}|\le10^{-9}$ → real ($k_r$). With $\mathrm{Im}\ge10^{-6}$ → $k_c$. In between → AMBIGUOUS.
    - Imaginary type with $\mathrm{Im}>0$: Krein value $\kappa=(\mu^2|X|^2+X^*KX)/(\mu^2|X|^2+\|K\|_F|X|^2)$ from the eigenvector $(X,\cdot)$. $\kappa<0$ counts 1 toward $k_i^-$. $|\kappa|<10^{-6}$ → AMBIGUOUS. Two imaginary eigenvalues closer than $10^{-6}$ → AMBIGUOUS.
- **Outcome per case:** MATCH if not ambiguous, the cluster has 2 eigenvalues, and $k_r+2k_c+2k_i^-=P$. Otherwise MISMATCH, which includes a zero cluster of size $\ne2$ with no eigenvalue in the band.
- **Pass rule:** 0 MISMATCH among non-ambiguous cases. Coverage must include both signs of $S$, $P=0$, $P=1$ with $k_r=1$, and at least one case with $k_c\ge1$; otherwise the control is reported INSUFFICIENT. Excluded/ambiguous cases are counted and reported.
- **Discrimination:** the same direct counts are also compared with three wrong rules: (W1) $n_- - [S>0]$, (W2) $n_-$, (W3) $n_- - 1$. The control is *discriminating* only if each wrong rule has $\ge1$ mismatch.

## P3. The single setting and the certification method

Setting $(\omega,h,r_{\max})=(0.474,0.2,40)$, $l=0$, $N=199$. Nothing else is computed.

1. **Export (sim/lab/b4k/export_k0.cpp).** This file `#include`s the unmodified `sim/lab/b4s/b4s_spectral.cpp` (its `main` renamed by macro) and calls its `make_background` and `build_mfls(B,0)`, with `VECLIB_MAXIMUM_THREADS=1`. It writes every nonzero entry of $K_0$ and $G$, and the background vector $a$, as exact hex floats to `data/lab/b4k/k0_export_w0474_h02_r40.txt`. Every exported entry is checked against the dense matrix. Every dense entry outside the exported band pattern must be exactly 0.
2. **Consistency with stored B4s (binding; failure → UNCERTIFIED).**
   - $Q$ and $C$ of the exported background agree with stored `bg_Q`, `bg_C` to $\le10^{-7}$ absolute.
   - `minK` and `minK3` (dsyev on the exported $K_0$, this run) agree with stored values to $\le10^{-8}$ absolute.
   - The exact $S$ of step 5 satisfies $|8\pi h\,S-S_{\rm dir}^{\rm stored}|/|S_{\rm dir}^{\rm stored}|\le10^{-6}$.
3. **Block structure (checked exactly).** $K_0=K_{UW}\oplus K_{VV}$ (all $U$–$V$, $V$–$W$ entries exactly 0). $G$ is nonzero only in $U$–$V$, with $G_{VU}=-G_{UV}$ exactly.
4. **Exact inertia (Python `fractions`, stdlib only).** All stored entries are converted exactly. Banded $LDL^{\top}$ without pivoting runs in exact rational arithmetic, with $K_{UW}$ ordered $(U_1,W_1,U_2,W_2,\dots)$. By Sylvester's law, inertia = signs of the pivots. A zero pivot → that certification fails (UNCERTIFIED). With $\tau=10^{-8}$ exactly:
   - (a) $K_{UW}-\tau I$, $K_{UW}$ and $K_{UW}+\tau I$: all three nonsingular with the same negative index $n_{UW}$. This certifies no eigenvalue of $K_{UW}$ in $[-\tau,\tau]$.
   - (b) $K_{VV}+\tau I$: $n=0$; $K_{VV}-\tau I$: $n=1$; both nonsingular. This certifies exactly one eigenvalue of $K_{VV}$ in $(-\tau,\tau)$, with all others $>\tau$.
   - (c) Exact inertia of the unprojected stored $K_{VV}$, reported. It is not used for the verdict.
5. **Exact-kernel target.** $r=K_{VV}a$ exactly; $\eta^2:=2|r|^2/|a|^2$. Require $\eta\le\tau/2$, checked exactly as $8|r|^2\le\tau^2|a|^2$. Define $\tilde K_{VV}=K_{VV}+\delta$, $\delta=-(\hat r\hat a^{\top}+\hat a\hat r^{\top})+(\hat a^{\top}\hat r)\hat a\hat a^{\top}$ with $\hat a=a/|a|$, $\hat r=r/|a|$, so that $\tilde K_{VV}a=0$ and $\|\delta\|_2\le\eta$. Target pair: $\tilde K_0=K_{UW}\oplus\tilde K_{VV}$ with the exported $G$. With 4a–b and Weyl's inequality this gives $n(\tilde K_0)=n_{UW}$ and $\ker\tilde K_0=\mathrm{span}(0,a,0)$ exactly. $S$ is computed exactly: $X_1$ solves $K_{UW}(x_U,x_W)=(-G_{UV}a,0)$ by the exact $LDL^{\top}$ factors; $S=|a|^2+\sum_i a_i\,G_{VU,ii}\,x_{U,i}$. The sign of this exact rational is certified.
6. **Prediction:** $P=n_{UW}-n(S)$ for $(\tilde K_0,G)$, by Theorem T.

## P4. Comparison with the stored B4s spectrum and verdict mapping

Stored data: the row of `spectrum_summary.csv` and the rows of `top_eigenvalues.csv` for $(0.474,0,0.2,40)$. Stored eigenvalues with $|\lambda|\le10^{-5}$ form the zero cluster; it is compared with the algebraic multiplicity 2 that the theorem gives at 0.
- **Consistent-with-0:** `zero1_abs`, `zero2_abs` $\le10^{-5}$, `third_abs` $>10^{-5}$, and the largest stored $\mathrm{Re}\,\lambda$ outside the cluster is $\le10^{-6}$. The overall `max_re` $\le10^{-6}$ suffices.
- **Verdicts (exactly one):**
  - **INDEX-ZERO-PROVEN:** every binding step in P3 succeeds, $P=0$, and the stored spectrum is consistent-with-0.
  - **INDEX-MISMATCH:** P3 succeeds and either $P=0$ while some stored eigenvalue outside the cluster has $\mathrm{Re}\,\lambda\ge10^{-3}$, or $P$ is odd while the stored spectrum is consistent-with-0, or the stored cluster structure contradicts multiplicity 2 (`zero2_abs` $>10^{-3}$ or `third_abs` $\le10^{-5}$).
  - **UNCERTIFIED:** anything else. This covers any failed P3 step, a failed consistency check, a stored $\mathrm{Re}$ in $(10^{-6},10^{-3})$, an even $P\ge2$ (the stored data carry no Krein signatures), or a failed synthetic control.
- The verdict concerns the target pair $(\tilde K_0,G)$ at this one setting and its agreement with the stored floating-point spectrum outside the zero cluster. It does not certify the stored `dgeev` output, the continuum, other settings, or anything beyond these finite matrices.

## P5. Tolerances (summary)
$\tau=10^{-8}$; $\eta\le\tau/2$; zero cluster $10^{-5}$; ambiguity band $(10^{-5},10^{-3})$; stored-spectrum tolerance $10^{-6}$; resolved $10^{-3}$; synthetic: $10^{-9}$/$10^{-6}$ real-part and imaginary-part bands, Krein $|\kappa|\ge10^{-6}$, $|S|\ge0.05$, $\mathrm{cond}(K')\le10^6$.
