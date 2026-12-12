# B4k step 5 — preregistration (frozen before any step-5 computation)

> Task `repo-m3t`, B4k step 5. Author: Claude (Opus 5.5). Date: 2026-12-12. The SHA-256 of this file is recorded in `PREREG_STEP5.sha256.txt` before the first step-5 command runs. The file is not edited after that.
> Inputs read before freezing, and disclosed here: `REPORT_STEP4.md` (setting, space $\mathbf X_{\rm pos,rad}$, (A1)–(A4)); `sim/lab/b4s/b4s_spectral.cpp` (`Grid`, `buildD`, `make_background`, `build_mfls`); the committed header of `data/lab/b4k/k0_export_w0474_h02_r40.txt` (`dsyev_minK=-1.156455101e-01`, `dsyev_minK2=-2.448347155e-13`, `dsyev_minK3=8.014359495e-03`, `bg_C=3.4744865860`). Because the $r_{\max}=40$ values are known, the predictions below for $r_{\max}=40$ are **not** tests. Only the $r_{\max}=60, 80$ predictions and the cross-$r_{\max}$ relations are tests.

## Q. Questions
- **Q1 (transfer).** Is $n^-(K|\mathbf X_{\rm pos,rad})=\lim_{R\to\infty}n^-(K_R)$, where $K_R$ is the continuum form on the Dirichlet ball $B_R$ (continuum background restricted to $B_R$, Dirichlet on all three fields)? Which inequality, if either, transfers from the certified finite-matrix count $n(K_0)=1$ (B4K-12) to $n^-(K|\mathbf X_{\rm pos,rad})$, and under which premises?
- **Q2 (A4).** What can be derived for (A4)'s $n^-(K|\mathbf X_{\rm pos,rad})=1$: a lower bound $n^-\ge1$ (test direction), an upper bound, or neither?
- **Q3 (A2).** The same for $\dim\ker K|_{\mathbf X_{\rm pos,rad}}=1$, including the threshold at 0 of the massless channel.
- **Q4 (numerics).** Do the box signatures predicted in §P appear in the single case below?

## V. Verdict categories (fixed now)
- **Q1:** TRANSFER-DERIVED (the box-limit identity and the direction of every inequality are derived with all premises stated, and the finite-matrix count is shown to transfer to $n^-(K|\mathbf X_{\rm pos,rad})$ in at least one direction under stated premises) / ONE-SIDED-DERIVED (the continuum Dirichlet-ball limit identity or a one-sided continuum inequality is derived, but the finite-matrix count transfers in no direction, or only under a premise that is stated but not derived) / NOT-DERIVED (no limit identity or inequality is derived).
- **Q2 (A4) and Q3 (A2):** REDUCED-TO-STATED-CONDITION (part of the premise is derived and the rest is shown to follow from an explicitly stated condition, finite or checkable in principle, that is weaker than or different from the premise itself) / UNCHANGED (nothing beyond step 4 is derived) / CONTRADICTED (a derivation shows the premise false).
- A step containing an unproved gap is labelled CONDITIONAL_CONSTRUCTION or OPEN_QUESTION, never DERIVATION.
- **Q4:** per-prediction PASS / FAIL, then overall CONFIRMED (all binding predictions pass) / PARTIAL (some fail) / NOT-PERFORMED (an operational failure; recorded as operational, not scientific).

## S. Numerical settings (single case; nothing else is run)
- $\omega=0.474$, $h=0.2$, $r_{\max}\in\{40,60,80\}$. $K_0$ exported by the unmodified `sim/lab/b4k/export_k0.cpp` (built from the unmodified B4s source), called from `sim/lab/b4k/run_step5.sh`. Exports stay in `$LAB_SCRATCH`.
- Floating-point symmetric eigen-decomposition of the full exported $K_0$ ($n=3N$) with LAPACK `dsyev` (JOBZ=V) via Python `ctypes` (macOS Accelerate; elsewhere system LAPACK); lowest six eigenpairs; residual $\|K_0x-\lambda x\|_2$ for unit $x$; channel weights $(\|x_U\|^2,\|x_V\|^2,\|x_W\|^2)$. "W-dominated" means W weight $\ge0.5$.
- Nonbinding cross-checks: floating $LDL^\top$ inertia count of $K_0-sI$ at $s$ midway between $\lambda_6$ and $\lambda_7$ (expected 6), and agreement of $\lambda_{1},\lambda_2,\lambda_3$ with the exporter's own `dsyev_minK*` header values.
- Wall-clock cap: 600 s for the whole command. One foreground run. If $r_{\max}=80$ fails operationally, that is recorded and the scaling test is reported NOT-PERFORMED.

## P. Predictions (binding unless marked nonbinding)
Let $\lambda_1\le\dots\le\lambda_6$ be the lowest six eigenvalues at a given $r_{\max}$; $\lambda_{W1}<\lambda_{W2}$ the two lowest positive W-dominated ones; $a_{\rm eff}(R):=R-\pi/\sqrt{\lambda_{W1}(R)}$ (s-wave Dirichlet ladder $k(R-a)=n\pi$ for a short-range channel with finite scattering length $a$).
- **P1 sign pattern** (each $r_{\max}$): exactly one $\lambda<-10^{-6}$; exactly one $|\lambda|\le10^{-9}$, and its eigenvector has V weight $\ge0.99$ (phase mode; its floating sign is not predicted); the other four $>10^{-6}$.
- **P2 negative eigenvalue converges:** $|\lambda_1(60)-\lambda_1(40)|\le10^{-8}$ and $|\lambda_1(80)-\lambda_1(40)|\le10^{-8}$. (Reason: the eigenvector's slowest decay is the W tail $\sim e^{-\sqrt{|\lambda_1|}\,r}/r$ with $\sqrt{0.1156}\approx0.34$, so wall effects are $O(e^{-2\cdot0.34\cdot40})\approx10^{-12}$.) Nonbinding: $\lambda_1(80)\le\lambda_1(60)\le\lambda_1(40)$ up to $10^{-12}$ (continuum domain monotonicity; not guaranteed for non-nested finite-difference matrices).
- **P3 W-ladder scaling (task-required, primary):** $\lambda_{W1}(40)/\lambda_{W1}(80)\in[3.4,4.8]$ (a band around 4 that corresponds to $a_{\rm eff}\in[-7.4,6.4]$).
- **P3' refined (uses the known $r_{\max}=40$ value, $a_{\rm eff}(40)=4.91$):** $\lambda_{W1}(60)\in0.003251\times[0.97,1.03]$, $\lambda_{W1}(80)\in0.001750\times[0.97,1.03]$, ratio $\lambda_{W1}(40)/\lambda_{W1}(80)\in[4.43,4.73]$, and $a_{\rm eff}(60),a_{\rm eff}(80)\in[3.9,5.9]$.
- **P4 no threshold resonance signature:** $\lambda_{W1}(R)R^2/\pi^2\in[1.0,1.6]$ at all three $R$ (a zero-energy resonance of the coupled W channel would drive it toward $1/4$).
- **P5 second W mode:** $\lambda_{W2}(R)/\lambda_{W1}(R)\in[3.0,4.6]$ at $R=60,80$ (ladder $n^2$ with finite-$a$ and effective-range corrections).
- **P6 residuals:** $\|K_0x-\lambda x\|_2\le10^{-9}$ for each of the six unit eigenvectors at each $R$.
- Nonbinding expectation: any of the six that is U- or V-dominated and positive is a $\psi$-channel bound state below $1-\omega^2=0.775$ and is $r_{\max}$-stable (relative change $\le10^{-2}$ between 60 and 80).

## D. What the numerics cannot decide (fixed now)
No outcome of §P changes the Q1–Q3 verdicts, which are decided by the derivation alone. The box spectra are finite-difference matrices on finite boxes with box-solved backgrounds; they are evidence about those matrices only.
