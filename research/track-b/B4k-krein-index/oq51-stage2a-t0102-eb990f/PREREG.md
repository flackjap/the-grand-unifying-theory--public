# PREREG — B4k OQ5-1 stage 2a (t0102-eb990f): w-elimination, comparison form $q_0$, single-$\omega$ conforming-Galerkin inertia

> Written 2027-01-02 (UTC 08:35) **before** any background solve or Gram assembly of this task. Its SHA-256 is recorded in `PREREG.sha256.txt`. Any later change requires a dated, disclosed addendum below the line "ADDENDA".
> Setting: exactly `REPORT_STEP5.md` §2 (read, not re-derived). Scope: the $l=0$ UW block of the M-FLS linearization at $\omega=0.474$ on the numerical background. Results are excluded from the release (OD-014 C).

## Q (questions)
- **Q-a** Does minimizing $q^{UW}(u,w)$ over $w\in\dot H^1_{\rm rad}$ give $S=L_\omega-8\sigma_0f(-\Delta+2f^2)^{-1}\sigma_0f$ on $H^1_{\rm rad}$ with $n^-(q^{UW})=n^-(S)$, $n^{\le0}(q^{UW})=n^{\le0}(S)$, $\dim\ker q^{UW}=\dim\ker S$? (derivation)
- **Q-b** For $q_0:=q^{UW}-\int2f^2w^2$: $q_0\le q^{UW}$, $n^{\le0}(q^{UW})\le n^{\le0}(q_0)$; is $S_0-L_\omega$ compact, so $\sigma_{\rm ess}(S_0)=[1-\omega^2,\infty)$ and $n^{\le0}(S_0)<\infty$? (derivation; DER only if every step complete, else CC/OQ)
- **Q-c** Conforming $V_h\subset H^1_0(B_R)^2$: Gram inertia bounds $n^-$ and $n^{\le0}$ from below only. (derivation)
- **Q-d** Galerkin counts $n_-(A_h^F)$ for $F\in\{q^{UW},q_0\}$ at $\omega=0.474$ (numerical).

## D (discretization, fixed)
- $\omega=0.474$. Radii $R\in\{20,40\}$. Meshes $h\in\{0.2,0.1\}$ (uniform nodes $r_i=ih$, $i=0,\dots,N$, $N=R/h$). Four cases per form.
- $V_h$: continuous piecewise-linear (P1) in $r$ for **both** $u$ and $w$ (the fields themselves, not $r\cdot$field), node $r_0=0$ free, node $r_N=R$ set to $0$ (Dirichlet). Radial functions on $\mathbb R^3$ that are Lipschitz with compact support, so $V_h\subset H^1_{\rm rad}\times \dot H^1_{\rm rad}$ after zero extension.
- Forms (the common factor $4\pi$ dropped; it does not change inertia):
  $q^{UW}(u,w)=\int_0^R[u'^2+(\sigma_0^2-\omega^2)u^2+w'^2+2f^2w^2+4\sqrt2\,\lambda\,\sigma_0fuw]\,r^2dr$, $\lambda=1$; $q_0$: same without $2f^2w^2$.
- Unknown ordering interleaved $(u_0,w_0,u_1,w_1,\dots,u_{N-1},w_{N-1})$; half-bandwidth 3.
- Quadrature: 4-point Gauss–Legendre per element, applied to every term (exact for the polynomial parts; coefficient terms approximate).

## B (background, fixed)
- Source: the **unmodified** B4s solver `sim/lab/b4s/b4s_spectral.cpp` (`make_background`), included verbatim by a driver in `sim/lab/b4k/oq51_stage2a-t0102-eb990f/`, built and run in `$LAB_SCRATCH` only.
- Primary profile: $(h_{\rm bg},r_{\max})=(0.05,60)$. Checks: (0.1,60) [resolution] and (0.1,80) [wall].
- Interpolation to quadrature points: 4-point Lagrange in $a=rf$, $s=r\sigma$ on the B4s grid, using the odd extension $a(-r)=-a(r)$, $s(-r)=-s(r)$ and $a(0)=s(0)=0$; then $f=a/r$, $\sigma_0=s/r$.
- **Accuracy check (agreement tolerance):** on $[0,40]$ (at all primary grid points with $r\le40$, comparing interpolated values), $\max|\Delta f|\le10^{-5}$ and $\max|\Delta\sigma_0|\le10^{-5}$ between primary and each check profile; Newton residual of each profile $\le10^{-9}$; profile nodeless. Failure of any item ⇒ every verdict UNCERTIFIED.

## E (exact inertia, fixed)
- Assembled doubles are quantized to the absolute dyadic grid $2^{-56}$ (entry change $\le2^{-57}$), giving an integer matrix $\hat A$ (times $2^{-56}$).
- Inertia of $\hat A$ by exact integer windowed fraction-free (Bareiss/Sylvester-identity) banded elimination; pivot $d_k=\Delta_{k}/\Delta_{k-1}$ of consecutive leading principal minors; $n_-=\#\{d_k<0\}$. Any $\Delta_k=0$ ⇒ zero pivot ⇒ UNCERTIFIED for that case.
- **Margin certificate:** the same exact inertia for $\hat A\pm\delta I$, $\delta=2^{-30}$. If both equal that of $\hat A$, no eigenvalue of $\hat A$ lies in $[-\delta,\delta]$, so by Weyl every symmetric perturbation of 2-norm $<\delta$ (this covers quantization, $\le7\cdot2^{-57}$) keeps the inertia. Reported; failure ⇒ the case is UNCERTIFIED.
- Floating diagnostics (nonbinding): lowest generalized eigenvalues of $(A,M)$ by bisection on float LDL$^\top$ inertia of $A-\mu M$.

## C (controls, fixed)
- **(i) Synthetic:** same assembler and exact inertia with $u$-potential $-V_0\mathbf 1_{r<a}$, $a=2$, $V_0=\pi^2$ ($\sqrt{V_0}a=2\pi$), no coupling, $w$-form $\int(w'^2+w^2)r^2$. Analytic continuum count of $-\Delta-V_0\mathbf 1_{r<a}$ s-wave bound states $=\#\{n\ge1:(n-\tfrac12)\pi<2\pi\}=2$. PASS iff $n_-=2$ on all four $(h,R)$. (Galerkin can only under-count; $n_->2$ would indicate a code error.)
- **(ii) Direction control:** $n_-(A_h^{UW})\ge1$ on all cases, and $x^\top A_hx<0$ for the nodal interpolant of $(f,-\varepsilon f)$ (last node zeroed), $\varepsilon=\varepsilon^*/2$ with $\varepsilon^*$ the analytic threshold computed from the same quadrature.
- **(iii) Coupling scale:** on $(h,R)=(0.2,40)$, $q^{UW}$ with coupling $\times\lambda$. Evaluate $\lambda=1,2,4,8,16$ until $n_-\ge2$ (stop at first); then bisect on $\lambda$ for the Galerkin critical $\lambda_2=\inf\{\lambda:n_-\ge2\}$; total evaluations $\le10$. PASS iff the count rises to $\ge2$ at some $\lambda\le16$. $\lambda_2$ is reported as an **optimistic** margin indicator (Galerkin lower bounds can only under-count, so the true continuum threshold is $\le$ the Galerkin one). Also report monotonicity $n_-(R=20)\le n_-(R=40)$ at equal $h$ (exact nesting, nonbinding).

## V (verdict categories per form $F\in\{q^{UW},q_0\}$)
- **GALERKIN-COUNT>=2:** $n_-(A_h^F)\ge2$ stable on all four $(h,R)$, all margin certificates pass, background check passes. For $q^{UW}$: counterexample candidate to (T), conditional on background accuracy. For $q_0$: refutes the $q_0$ comparison route at $\omega=0.474$, conditional on background accuracy.
- **GALERKIN-COUNT=1:** $n_-(A_h^F)=1$ and $n_0=0$ on all four cases with certificates passing. Consistent; proves nothing (lower bound only).
- **UNCERTIFIED:** zero pivot, failed margin certificate, disagreement between meshes or radii, failed background check, failed control (i), or the stop rule.
- A count of 1 is never read as an upper bound.

## S (stop rule)
- Wall-clock cap for `run_all.sh`: 20 min. Any case not finished ⇒ UNCERTIFIED for its form; report partial.
- No change of meshes, radii, quadrature, tolerances, controls or categories after the first computation except by dated addendum.

ADDENDA
