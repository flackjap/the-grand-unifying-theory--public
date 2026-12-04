# B4s — Linearized spectral stability of the M-FLS nodeless radial soliton in the $l=0,1,2$ sectors

> **Track:** B · **Task:** B4s (B2 OQ1/OQ5/OQ9; ladder X3/X4, spectral criterion) · **Author:** Claude (Opus 5.5), research-author role · **Revision:** r3, 2026-12-04 (r2 earlier on 2026-12-04; r0 and r1 on 2026-12-03)
> **Review status:** r0, r1 and r2 each had one cross-provider review (all verdict *revise*). r1 answered the r0 review (§12), r2 the r1 review (§13), and r3 answers the r2 review's 2 major and 3 minor findings (§14). The main r3 changes:
> - The analyzer now also rejects inputs with a wrong column schema or incomplete C3/C4 control settings. It publishes `verdicts.csv` and `controls.txt` only after both have been assembled. `run_r2_checks.sh` asserts every expected outcome and exits 1 on any mismatch.
> - The Jordan-chain solvability equivalence and the zero-eigenvalue multiplicity statement are limited to the **finite matrices**. The continuum calculation (D5a) is presented only as a **formal projection**, and the continuum chain and multiplicity are listed as open.
> - The D7 spectral conclusion is limited to the sampled frequencies and to $l=1,2$.
> - C4 is described as "consistent with dominant linear-in-time growth", and the masking statement is limited to the 12 tested pairs.
> - Residual maxima are reported as run-specific measurements.
>
> The archived r0 data files, `r1_checks.txt`, the pre-registered rule and the binding verdicts are **unchanged**. r3 has not been re-reviewed.
> **Nature:** a linear-spectral computation and conditional analytic arguments for **one model** (M-FLS, flat 3+1 background), at **four sampled frequencies** and in **three angular sectors**. No physical axiom is introduced. No historical file is edited. Nothing here bears on the foundational Dynamic-Space Hypothesis beyond this model class (N3).

Statement labels: **[EST]** ESTABLISHED (with citation) · **[MA]** MODEL_ASSUMPTION · **[DER]** DERIVATION (premises given) · **[CC]** CONDITIONAL_CONSTRUCTION · **[NUM]** NUMERICAL_OBSERVATION (with command) · **[HYP]** HYPOTHESIS · **[OQ]** OPEN_QUESTION. §9 collects the substantive statements in one table, each with its scope.

**Headline (read with §5 and §9).**
1. **[NUM]** Across all 48 pre-registered settings (4 frequencies × $l=0,1,2$ × 4 grid/box settings) and the 12 supplementary $h=0.05$ runs, **no computed eigenvalue has $\mathrm{Re}\,\lambda$ anywhere near the $10^{-3}$ threshold.**
   - The largest value is $1.3\times10^{-7}$ in the verdict settings ($3.6\times10^{-7}$ in the supplementary runs).
   - It always sits in the $l=0$ phase-mode zero cluster, and has the size expected from rounding a 2-Jordan block, $\lesssim2\sqrt{\epsilon_{\rm mach}\|A\|_1}$.
   - In the 48 verdict settings, every eigenvalue outside that cluster ($|\lambda|>10^{-5}$) has $\mathrm{Re}\,\lambda\le1.3\times10^{-13}$. Source: `top_eigenvalues.csv`, the six largest $\mathrm{Re}\,\lambda$ per setting.
   - In the supplementary $l=1,2$ runs, $\max\mathrm{Re}\,\lambda\le9.2\times10^{-13}$.
2. **Binding verdicts:** under the pre-registered rule **as written (§1.1), all 12 cells are INCONCLUSIVE**. The cause is the pre-registered clause "strict and tolerance readings disagree → INCONCLUSIVE". It fires on rounding-level increases of the largest $\mathrm{Re}\,\lambda$ (e.g. $7\times10^{-15}\to5\times10^{-14}$) under refinement.
   - Under the pre-registered tolerance reading alone, every cell meets the NO RESOLVED GROWING MODE conditions. This is reported for transparency and is **not** the binding verdict.
   - No cell meets the GROWING conditions under either reading.
   - The rounding-level values that drive the strict reading are not bit-reproducible across execution contexts (§5.2), so individual binding verdicts may flip between INCONCLUSIVE and NO RESOLVED on a rerun. They cannot flip to GROWING.
   - r2: a complete rerun of the revised pipeline with pinned threads, into a scratch directory, reproduced all 12 binding verdicts, all tolerance-only readings and all strict-increase flags (§13). r3 repeated this with the revised analyzer and got the same result (§14). The archive was not replaced.
3. **[NUM], independent of the non-symmetric eigensolver:** the discrete Hessians $K_1$ and $K_2$ are positive definite at every setting.
   - By D6, the discretized $l=1,2$ systems therefore have no eigenvalue off the imaginary axis.
   - $K_0$ has exactly one eigenvalue below $-10^{-8}$ at every setting, so the $l=0$ result rests on the non-symmetric eigensolver. C4 adds only a finite-time consistency check for sampled initial data (r2).
4. **Controls:**
   - C1: spectral symmetry deviation $\le1.8\times10^{-12}$ absolute.
   - C2: the phase mode is an exact discrete kernel vector to $\le5\times10^{-13}$. The translation pair is purely imaginary, $h$-independent, and shrinks with the box (factor ≈1.85 from $r_{\max}=40$ to 60).
   - C3: KG positive control agrees to $6\times10^{-15}$ relative.
   - C4 [NUM]: for three random initial conditions at $\omega=0.474$, $l=0$ over $T=2000$, the total-norm time series is **consistent with dominant linear-in-time growth** (r3 wording). Two norm ratios distinguish it from a single pure exponential. This is a finite-time consistency check for the sampled initial data, **not** an upper bound on growth rates (r2, §5.3).

   C1–C3 pass; C4 is consistent with the spectral result.
5. **D5 (§2.6), corrected in r1 and made exact in r2.** On the discrete Dirichlet box, the $l=0$ phase-mode Jordan solvability scalar $S_{\rm dir}$ is not $dQ/d\omega|_{\sigma(\infty)=1}$, as r0 claimed. The two differ by 4.9–26.5% at the sampled settings.
   - **Exact (r2, D5c):** $S_{\rm dir}$ equals the $\omega$-derivative of the discrete charge along the discrete family with the wall value $r_{\max}\sigma(r_{\max})$ held fixed. A fixed-wall continuation reproduces $S_{\rm dir}$ to $\le2.4\times10^{-8}$ relative at all 20 settings (run maximum $2.343\times10^{-8}$; r3 rounds outward).
   - **Approximate:** the scaling formula $Q'/(1+\omega C'/r_{\max})$ is a large-box approximation to that quantity. It is not an identity.
   - In the continuum, $\langle\Phi,\Phi+GX_1^\infty\rangle=dQ/d\omega|_{\sigma(\infty)=1}$ is only a **formal projection** (r3, finding B4S-R2-02). It does not establish a continuum Jordan chain or a zero-eigenvalue multiplicity statement; both are open (§8 OQ 5).
   - $S_{\rm dir}<0$ at all 20 settings and $\ker K_0$ is numerically one-dimensional. Under these numerically supported premises, the phase Jordan block of the exactly converged **discrete** problem has length exactly 2. The verdicts are unaffected.
6. **Scope:** linear spectral level only; the nodeless branch at $\omega\in\{0.30,0.474,0.70,0.90\}$; $l\in\{0,1,2\}$; the stated discretizations. Nothing here establishes nonlinear, orbital or asymptotic stability.

---

## 1. Question, success/failure conditions, and pre-registration

**Question (from `.lab/TASK.json`).** Does the linearization of the M-FLS field equations about the stationary nodeless radial soliton $\psi=f(r)e^{-i\omega t}$, $\sigma=\sigma_0(r)$ have eigenvalues with $\mathrm{Re}\,\lambda>0$ in the $l=0,1,2$ sectors at $\omega\in\{0.30,0.474,0.70,0.90\}$, once discretization and box-size artifacts are controlled?

**Success conditions** (adopted unchanged from the task): explicit general-$l$ linearization with premises; filled register with X3/X4 marked as spectral-criterion evidence and an N3 scope sentence; C1–C4 run with numbers and commands (C3 within $10^{-3}$ relative, or the failure reported and the spectral conclusions downgraded); exactly one pre-registered verdict per $(\omega,l)$ cell with a committed CSV; an explicit $l=0$ comparison with B2; one label per statement; open questions listed.

**Failure conditions** (adopted unchanged): any claim beyond the sampled $\omega$, the computed $l$, or the linear spectral level; changing the rule after seeing data; claims without resolution/box controls or with a failed C3 unreported; generalization beyond M-FLS; invented or unretrieved references marked verified; copied code; writes outside scope; binaries or scratch files; edits of frozen files.

### 1.1 Pre-registration (written to this file before any spectrum was computed; reproduced verbatim)

> **Pre-registered decision rule (copied from .lab/TASK.json, unchanged).** GROWING: Re(lambda) >= 1e-3 at all four settings (N, 2N) x (r_max, 1.5 r_max), relative change of Re(lambda) <= 10% across the four, and >= 90% of eigenvector norm in r < r_max/2. NO RESOLVED GROWING MODE: every eigenvalue at the finest setting has Re(lambda) < 1e-3 and the largest Re(lambda) does not increase under refinement. INCONCLUSIVE: otherwise.
>
> **Pre-registered settings and interpretations (fixed now, before data).**
> - Discretization: rho = r * field, uniform grid r_i = i h, i = 1..N, r_max = (N+1) h, Dirichlet at r_max, parity ghost points at r = 0 (rho has parity (-1)^{l+1}), symmetric 4th-order centred second-difference stencil.
> - Settings: (h, r_max) in {(0.2, 40), (0.1, 40), (0.2, 60), (0.1, 60)}, i.e. N = 199, 399 (r_max = 40) and N = 299, 599 (r_max = 60). Finest setting = (h = 0.1, r_max = 60).
> - Supplementary (reported, NOT used in the verdict): (h = 0.05, r_max = 40).
> - Background: own solver (shooting initial guess + Newton on the same discrete grid and stencil, at exactly the target omega).
> - "Largest Re(lambda) does not increase under refinement": for each r_max, maxRe(h=0.1) <= maxRe(h=0.2) + 1e-6 (absolute tolerance 1e-6, three orders below the 1e-3 threshold, to absorb rounding-level noise). The strict (zero-tolerance) reading is reported alongside; if the two readings disagree the cell is reported as INCONCLUSIVE.
> - GROWING candidate identification: the eigenvalue with the largest Re(lambda) at each setting; the 10% criterion is applied to these four values; localization is measured on that eigenvector (configuration part, L2 in rho) at every setting, and all four must satisfy >= 90% in r < r_max/2.
> - Spurious floor F(setting) := max{ |Re lambda| : |Re lambda| < 1e-3 } over the computed spectrum (in exact arithmetic, a spectrally stable Hamiltonian spectrum has Re lambda = 0, so this band is the numerical noise band). Also reported: eps_mach * ||A||_1.
> - C4 pre-registered pair: omega = 0.474, l = 0 (the source's single dynamical-test frequency). Additional C4 runs may be added and will be labelled supplementary.

The 10 % "relative change" is evaluated as $(\max-\min)/\max$ over the four settings. Nothing in §1.1 was changed after data were seen. §5.2 shows that the last clause of the refinement interpretation ("if the two readings disagree → INCONCLUSIVE") was a poor pre-registration choice: it is triggered by rounding-level differences ($10^{-14}$ versus $10^{-13}$). It is nevertheless applied as written.
- *r1 note (finding B4S-02; the pre-registration above is not edited).* The reviewer's diagnosis, which I accept: the clause is structurally biased toward INCONCLUSIVE under $h$-refinement. The rounding floor $\epsilon_{\rm mach}\|A\|_1$ grows like $h^{-2}$, so a spectrally stable operator will typically show a strict "increase" when $h$ is halved.
- The reviewer also confirmed that keeping the rule unchanged after seeing the data was required. The binding verdicts below are the archived r0 verdicts and are not re-read.

---

## 2. Model and linearization

### 2.1 Model (premises)
- **[MA] M1 (field equations).** The dimensionless M-FLS equations are those of `docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md` §3.2 (Lagrangian at lines 69–76, Euler–Lagrange equations at lines 95–101) in the units of §3.3 ($K_\sigma=k_0=c_s=1$), as restated in B2 §1:
  $$\sigma_{tt}-\Delta\sigma+2|\psi|^2\sigma=0,\qquad \psi_{tt}-\Delta\psi+\sigma^2\psi=0 .$$
  Real massless $\sigma$ with $\sigma(\infty)=1$; complex $\psi$ with global $U(1)$; flat 3+1 background. No term is added or changed.
- **[MA] M2 (background).** The nodeless ground-state stationary radial solution $\psi=f(r)e^{-i\omega t}$, $\sigma=\sigma_0(r)$, solving $f''+\tfrac2rf'=(\sigma_0^2-\omega^2)f$, $\sigma_0''+\tfrac2r\sigma_0'=2f^2\sigma_0$ (source lines 127–130), with $f>0$, $f\to0$, $\sigma_0\to1$. Charge convention: B2's positive $Q=2\omega\int f^2\,d^3x$ (B2 §2 register).

### 2.2 Linearization in the co-rotating frame — **[DER] D1**
*Premises:* M1, M2, and a $C^2$ perturbation. Write
$$\psi=e^{-i\omega t}\big(f+u+iv\big),\qquad \sigma=\sigma_0+w,$$
with real $u,v,w$, and keep terms linear in $(u,v,w)$.
- $|\psi|^2=(f+u)^2+v^2=f^2+2fu+O(2)$, so $2|\psi|^2\sigma=2f^2\sigma_0+2f^2w+4f\sigma_0u+O(2)$.
- $\sigma^2\psi=e^{-i\omega t}\big[\sigma_0^2f+\sigma_0^2(u+iv)+2\sigma_0fw\big]+O(2)$.
- $\psi_{tt}=e^{-i\omega t}(\partial_t-i\omega)^2(f+u+iv)=e^{-i\omega t}\big[-\omega^2f+(u+iv)_{tt}-2i\omega(u+iv)_t-\omega^2(u+iv)\big]$.

Subtracting the background equations and separating real and imaginary parts, with $L_\omega:=-\Delta+\sigma_0^2-\omega^2$:
$$
\begin{aligned}
u_{tt}+2\omega v_t+L_\omega u+2\sigma_0f\,w&=0,\\
v_{tt}-2\omega u_t+L_\omega v&=0,\\
w_{tt}+(-\Delta+2f^2)\,w+4\sigma_0f\,u&=0.
\end{aligned}
$$

### 2.3 Symmetric gyroscopic and Hamiltonian form — **[DER] D2**
Rescale $U=\sqrt2\,u$, $V=\sqrt2\,v$, $W=w$, and set $X=(U,V,W)$. Multiplying the first two equations by $\sqrt2$ gives
$$
\ddot X+G\dot X+KX=0,\qquad
K=\begin{pmatrix}L_\omega&0&2\sqrt2\,\sigma_0f\\0&L_\omega&0\\2\sqrt2\,\sigma_0f&0&-\Delta+2f^2\end{pmatrix},\qquad
G=\begin{pmatrix}0&2\omega&0\\-2\omega&0&0\\0&0&0\end{pmatrix}.
$$
$K$ is formally symmetric and $G$ is real skew-symmetric. $K$ equals B2's D6 Hessian $\mathcal H_\omega$ after the coordinate change $U=\sqrt2u$: B2's off-diagonal $4\sigma f$ in $(u,w)$ becomes $4\sigma f/\sqrt2=2\sqrt2\sigma f$, and the $2L_\omega$ blocks become $L_\omega$. The kinetic metric $\mathrm{diag}(2,2,1)$ comes from $|\partial_t\psi|^2$ versus $\tfrac12(\partial_t\sigma)^2$ in the Lagrangian.

- *Lagrangian and Hamiltonian.* $\mathcal L_2=\tfrac12|\dot X|^2-\tfrac12X^{\!\top}G\dot X-\tfrac12X^{\!\top}KX$ has the equation above as its Euler–Lagrange equation. Proof: $\tfrac{d}{dt}(\dot X-\tfrac12G^{\!\top}X)+\tfrac12G\dot X+KX=\ddot X+G\dot X+KX$, using $G^{\!\top}=-G$. With the canonical momentum $p=\dot X+\tfrac12GX$, the Hamiltonian is $H_2=\tfrac12|p-\tfrac12GX|^2+\tfrac12X^{\!\top}KX$, and $\dot y=JH_my$ with $y=(X,p)$, $J=\begin{pmatrix}0&I\\-I&0\end{pmatrix}$ and
$$H_m=\begin{pmatrix}K-\tfrac14G^2&\tfrac12G\\-\tfrac12G&I\end{pmatrix}\quad(\text{symmetric}),\qquad -\tfrac14G^2=\omega^2\ \text{on }(U,V).$$
- *Companion form used numerically.* With $y=(X,\dot X)$: $\dot y=Ay$, $A=\begin{pmatrix}0&I\\-K&-G\end{pmatrix}$. This is similar to $JH_m$ through the invertible change $(X,\dot X)\mapsto(X,\dot X+\tfrac12GX)$, so the spectra coincide. Eigenvalues $\lambda$ satisfy $\det(\lambda^2+\lambda G+K)=0$.

### 2.4 Spectral symmetry — **[DER] D3** (scope narrowed in r2, finding B4S-R1-04)
*Premises:* **finite** real matrices $K=K^{\!\top}$ and $G=-G^{\!\top}$. The discretization of §3 satisfies these exactly.
- $\det(\lambda^2+\lambda G+K)=\det\big((\lambda^2+\lambda G+K)^{\!\top}\big)=\det(\lambda^2-\lambda G+K)$, so $\lambda$ is an eigenvalue iff $-\lambda$ is.
- Real coefficients give $\lambda\mapsto\bar\lambda$.
- Hence the spectrum of the **discrete** pencil is invariant under $\lambda\mapsto-\lambda,\bar\lambda,-\bar\lambda$. In particular, any eigenvalue with $\mathrm{Re}\,\lambda<0$ implies one with $\mathrm{Re}\,\lambda>0$, so spectral stability of the discrete system means the whole spectrum lies on $i\mathbb R$. Control C1 measures how far the computed spectrum deviates from this symmetry.
- *Continuum operator.* The determinant argument does not apply to unbounded operators on $L^2$. The continuum operator is formally symmetric/skew, and the analogous symmetry of point spectrum is expected by transposition/adjoint arguments. It is **not proved here**, and nothing below relies on it: every statement that uses D3 concerns the finite matrices.

### 2.5 Angular decomposition — **[DER] D4**
*Premises:* D2. The real spherical harmonics $Y_{lm}$ are an orthonormal basis of $L^2(S^2)$ and satisfy $\Delta_{S^2}Y_{lm}=-l(l+1)Y_{lm}$. This is their defining property: standard, e.g. NIST DLMF §14.30, **not retrieved in this session**, and not otherwise relied on.
- *Rotation invariance.* Every coefficient of $K$ and $G$ is either a radial function ($\sigma_0(r)$, $f(r)$) or a constant ($\omega$), and $\Delta=\partial_r^2+\tfrac2r\partial_r+r^{-2}\Delta_{S^2}$. Insert
  $$U=\sum_{lm}\frac{\rho_U^{lm}(r,t)}{r}Y_{lm},\quad V=\sum_{lm}\frac{\rho_V^{lm}}{r}Y_{lm},\quad W=\sum_{lm}\frac{\rho_W^{lm}}{r}Y_{lm}.$$
  Using $\big(\partial_r^2+\tfrac2r\partial_r\big)(\rho/r)=\rho''/r$, each equation becomes $\sum_{lm}(\cdots)\,Y_{lm}/r=0$. Projecting on $Y_{lm}$ gives decoupled systems for each $(l,m)$.
- *m-independence.* The radial operator does not contain $m$. So each $l$ gives one radial system, $(2l+1)$-fold degenerate.
- *Radial system.* With $D_l:=-\partial_r^2+l(l+1)/r^2$ acting on $\rho$:
  $$\ddot\rho+G\dot\rho+K_l\rho=0,\qquad K_l=\begin{pmatrix}D_l+\sigma_0^2-\omega^2&0&2\sqrt2\sigma_0f\\0&D_l+\sigma_0^2-\omega^2&0\\2\sqrt2\sigma_0f&0&D_l+2f^2\end{pmatrix},$$
  where $G$ is the same constant matrix. The $u$–$w$ coupling ($2\sqrt2\sigma_0f$) and the gyroscopic $U$–$V$ coupling ($\pm2\omega$) are $l$-independent. Only the centrifugal term $l(l+1)/r^2$ depends on $l$.
- *Boundary behaviour.* Regularity gives $\rho\sim r^{l+1}$ at the origin, so $\rho$ extends to $r<0$ with parity $(-1)^{l+1}$. $\int|U|^2d^3x=\sum\int_0^\infty|\rho_U|^2dr$, so $D_l$ is symmetric in the flat $L^2(0,\infty)$ inner product with $\rho(0)=0$.

### 2.6 Symmetry zero modes and the $dQ/d\omega$ link — **[DER] D5** (revised in r1, finding B4S-01)
*Premises:* M2 and D4. r0 merged two statements: a formal continuum calculation, and a finite-dimensional claim about the discrete Dirichlet-box matrix. On that matrix the r0 identity is **false** (reviewer's finding, reproduced below). r1 separates them: D5a is the continuum statement, D5b the discrete one. r2 (finding B4S-R1-02) adds D5c, an exact identity for the discrete fixed-wall family, and relabels the r1 scaling formula as a large-box approximation.
- **Phase ($l=0$).** $\Phi=(0,\sqrt2f,0)$ satisfies $K_0\Phi=(0,\sqrt2L_\omega f,0)=0$, by the $f$-equation. In the discrete setting this holds to Newton precision, because the background solves the *same* discrete operator (§3).
- **Translation ($l=1$).** $T=(\sqrt2f',0,\sigma_0')$, i.e. $\rho$-components $(\sqrt2rf',0,r\sigma_0')$, satisfies $K_1T=0$. This follows by differentiating both background equations in $x_j$: $\partial_jf=f'(r)x_j/r$ is an $l=1$ function with radial part $f'$.
  - In the discretization, $T$ is built from 4th-order discrete derivatives, so its pointwise interior truncation error is $O(h^4)$.
  - The *measured* interior residual $\|K_1T\|_{r<r_{\max}/2}/\|T\|$ (unweighted node sums) falls by a factor of $5.66\approx2^{5/2}$ per halving of $h$ (e.g. $6.90\times10^{-6}\to1.21\times10^{-6}\to2.14\times10^{-7}$ at $\omega=0.30$, $r_{\max}=40$, $h=0.2,0.1,0.05$; `controls.txt` and `spectrum_supplementary_h005.csv`). That is $O(h^{5/2})$, not $O(h^4)$.
  - **[HYP]** The reviewer's explanation: $D_1\sim h^{-2}$ acting on the $O(h^4)$ derivative error near the origin gives $O(h^2)$ at $O(1)$ nodes, and dividing by $\|T\|\sim h^{-1/2}$ gives $h^{5/2}$. It is consistent with the measured rate. I did not test it separately.
  - The Dirichlet wall also cuts the massless tail $r\sigma_0'\simeq C/r$. The translation zero mode is therefore lifted, which C2 quantifies.
- **Jordan chain of the phase mode — finite symmetric matrices (scope narrowed in r3, finding B4S-R2-02).** *Premise:* $K$ is a real symmetric **matrix** (the discrete $K_0$) and $G$ a real skew matrix. The companion matrix acts on $(X,Y)$ as $(X,Y)\mapsto(Y,-KX-GY)$. Then $\lambda=0$ has eigenvector $(\Phi,0)$.
  - A generalized eigenvector $(X_1,\Phi)$ (position $X_1$, velocity $\Phi$) needs $KX_1=-G\Phi=(-2\sqrt2\omega f,0,0)$. For a symmetric matrix, $\mathrm{range}\,K=(\ker K)^\perp$. The right-hand side is orthogonal to $\Phi$, so $X_1$ exists, unique modulo $\Phi$. Because $\langle\Phi,G\Phi\rangle=0$, the scalar below does not depend on that choice.
  - The next link is a vector $(X_2,X_1)$ (position $X_2$, **velocity $X_1$**) with $KX_2=-\Phi-GX_1$. If $\ker K$ is spanned by $\Phi$, then, again because $\mathrm{range}\,K=(\ker K)^\perp$, this is solvable iff
  $$S:=\langle\Phi,\Phi+GX_1\rangle=0 .$$
  - Hence, **for the finite matrices, with a one-dimensional kernel, the phase Jordan block has length exactly 2 iff $S\neq0$**, and length $\ge3$ if $S=0$.
  - The *value* of $S$ depends on the boundary condition imposed on the $W$ component of $X_1$, i.e. on which matrix (or function space) is meant.
  - $S$ depends only on the $U$ component of $X_1$, through $(GX_1)_V=-2\omega(X_1)_U$, but that component is coupled to $(X_1)_W$ via $K_{UW}$.
  - *Not transferred to the continuum (r3).* Both steps above use $\mathrm{range}\,K=(\ker K)^\perp$ and that every vector is an admissible velocity. For the continuum operator, orthogonality to the kernel is necessary for solvability, but no range (closedness or Fredholm) result is established here at the massless $W$ threshold, where the essential spectrum of the $W$ block reaches 0. The velocity space must also contain $X_1$. D5a below shows that this second requirement fails in the natural phase space whenever $C'(\omega)\neq0$.

**D5a — formal continuum projection [DER, formal] (r3 wording, finding B4S-R2-02).** *Additional premise:* $X_1$ may be taken with $W$ component in the homogeneous space $\dot H^1(\mathbb R^3)$, and the boundary terms at infinity vanish.
- Differentiating M2 in $\omega$ along the physical family with $\sigma_0(\infty)=1$ fixed gives $X_1^{\infty}=-(\sqrt2\,\partial_\omega f,0,\partial_\omega\sigma_0)$. Formally it solves $KX_1=-G\Phi$.
- Since $(GX_1^\infty)_V=2\sqrt2\omega\,\partial_\omega f$, the projection is
  $$S^\infty:=\langle\Phi,\Phi+GX_1^\infty\rangle=2\!\int\!f^2+4\omega\!\int\!f\,\partial_\omega f=2\,\partial_\omega\Big(\omega\!\int\!f^2\Big)=\partial_\omega Q\big|_{\sigma(\infty)=1}.$$
  This identity is a **formal projection**: an exact computation of the scalar, given the premise. It is not a solvability or multiplicity statement.
- *Nonzero-tail premise and its consequence.* $\partial_\omega\sigma_0\simeq-C'(\omega)/r$ at large $r$. If $C'(\omega)\neq0$, then $\int|\partial_\omega\sigma_0|^2d^3x$ diverges linearly, so $(X_1^\infty)_W\in\dot H^1\setminus L^2(\mathbb R^3)$.
  - [NUM] $dC/d\omega|_{\sigma(\infty)=1}\in[-27.94,-5.01]$, i.e. nonzero, at the 20 sampled settings (`r2_checks.txt`, column `dC_dw_sigma_inf_dw1e-5`). This supports the premise only at the sampled $\omega$.
  - In the natural phase space for $W$, with position in $\dot H^1$ and velocity in $L^2$, the next chain vector $(X_2,X_1)$ needs **velocity** $X_1$. Its $W$ component must therefore lie in $L^2$. When $C'(\omega)\neq0$ it does not. This holds whatever the value of $S^\infty$, and adding a multiple of $\Phi$, which has no $W$ component, does not change it. (Reviewer's argument, B4S-R2-02; I checked it against the companion form above.)
  - Hence, in that phase space, the finite-matrix criterion "length 2 iff $S\neq0$" **does not transfer**. The continuum statement "the $l=0$ zero-eigenvalue multiplicity changes where $dQ/d\omega|_{\sigma(\infty)=1}=0$", made in r0–r2, is **withdrawn as unsupported**. Which phase space, chain structure and multiplicity are appropriate for the continuum is open (§8 OQ 5). It needs a domain and range argument at the massless threshold (OQ 3).

**D5b — the discrete Dirichlet-box operator actually used [DER + NUM]** (r1; made exact in r2 by D5c).
*Premises:*
- B1: the background is this solver's Newton solution: $f=0$ at $r_{\max}$, and a linear exterior $r\sigma_0=r-C$ beyond the last node (σ harmonic, $\sigma(\infty)=1$, §3).
- B2: perturbations obey $\rho_W(r_{\max})=0$ (Dirichlet).
- B3: $\ker K_0$ is one-dimensional.

*Results:*
- **The r0 identity fails on the box [NUM].**
  - $X_1^\infty$, obtained by central differences of this solver's background family in $\omega$, satisfies the interior rows of $K_0X=-G\Phi$: absolute $\ell^2$ residual over $r<r_{\max}/2$ of $\le1.1\times10^{-5}$, the finite-difference level.
  - It violates B2: $\partial_\omega(r\sigma_0)$ at the last node equals $-C'(\omega)\neq0$, so the last $W$ row has residual $1.5\times10^2$–$3.3\times10^3$.
  - So $X_1^\infty$ is not a vector of the discrete Dirichlet space, and $S^\infty=dQ/d\omega|_{\sigma(\infty)=1}$ is **not** the discrete solvability scalar.
- **D5c — exact identity for the discrete fixed-wall family [DER] (new in r2, finding B4S-R1-02).**
  *Additional premise B4:* the background is an **exactly converged** solution of the discrete stationary equations of §3: unknowns $a_i=r_if_i$ and $s_i=r_i\sigma_{0,i}$, with linear-exterior ghosts $s_{N+1}=s_N+h$ and $s_{N+2}=s_N+2h$. The computed background satisfies this to its Newton residual.
  - *Ghost identity.* The linear-exterior ghosts coincide with an odd reflection about the wall value $c_w:=s_N+h=r_{\max}\sigma_0(r_{\max})$: $s_{N+1}=c_w$ and $s_{N+2}=2c_w-s_N$.
  - *Fixed-wall family.* Replace the ghost rule by "$s_{N+1}=c_w$, $s_{N+2}=2c_w-s_N$ with $c_w$ **held fixed**", and solve for $(a,s)$ at nearby $\omega$.
    - In the variables $(\sqrt2a,s)$, the Jacobian of these equations is exactly the $(U,W)$ block of the discrete $K_0$ with its Dirichlet ghosts. The constant $c_w$ drops out of all derivatives.
    - $K_0$ is block-diagonal in $(U,W)\oplus V$, and by B3 its kernel is $\Phi$, which lies in $V$. So the $(U,W)$ block is invertible.
    - By the implicit function theorem there is a smooth discrete family $(a(\omega),s(\omega))$ through the background.
  - *Derivative.* Differentiating the discrete equations in $\omega$ gives $K_0^{(UW)}(\sqrt2\,\partial_\omega a,\partial_\omega s)=(2\sqrt2\,\omega a,0)$. Since $-G\Phi=(-2\sqrt2\,\omega a,0,0)$,
    $$X_1^{\rm dir}=-(\sqrt2\,\partial_\omega a,\,0,\,\partial_\omega s)$$
    solves $K_0X_1=-G\Phi$ exactly in the discrete Dirichlet space, modulo $\Phi$. Its $V$ component vanishes because the $V$ block, restricted to $\Phi^\perp$, is invertible.
  - *Identity.* With $Q_{\rm disc}:=2\omega\cdot4\pi h\sum_ia_i^2$ (the solver's charge),
    $$S_{\rm dir}=4\pi h\sum_i\big(2a_i^2+4\omega a_i\,\partial_\omega a_i\big)=\frac{d Q_{\rm disc}}{d\omega}\Big|_{\text{fixed wall }c_w}.$$
    This is exact for the exactly converged discrete problem. It uses no scaling argument and no continuum idealization.
- **Numerical check of D5c [NUM]** (`sh sim/lab/b4s/run_r2_checks.sh` → `data/lab/b4s/r2_checks.txt`, §B4S-R1-02; mode `b4s_spectral fw ω h r_max`; the same 20 settings as r1). *r3 wording (finding B4S-R2-05):* the residual and agreement figures below are **measurements from specific runs**. Their rounding-level digits differ between runs, even with pinned threads. The r3 rerun differed from the r2 archive in rounding-level columns of 3 of the 20 rows. Upper bounds are rounded **outward** from the largest value seen in the runs listed.
  - The base background satisfies the fixed-wall equations to $\le2.5\times10^{-12}$, and fixed-wall Newton converges to $\le3.5\times10^{-12}$ at $\omega\pm\delta$ (run maxima $2.49\times10^{-12}$ and $3.49\times10^{-12}$ in the r2 and r3 runs).
  - Central differences of $Q_{\rm disc}$ along the fixed-wall family agree with the directly solved $S_{\rm dir}$ to $\le2.4\times10^{-8}$ relative for $\delta=10^{-5}$ (run maximum $2.343\times10^{-8}$ in the r2 and r3 runs; the r2 reviewer reports $\approx2.34\times10^{-8}$). For $\delta=10^{-4}$ the agreement is $\le4\times10^{-7}$ (run maxima $3.924\times10^{-7}$ in r2, $3.926\times10^{-7}$ in r3). This is consistent with $O(\delta^2)$ truncation plus rounding. (r2 printed these bounds as $\le2.3\times10^{-8}$ and $\le3.9\times10^{-7}$, which truncated the maxima rather than bounding them.) The reviewer's single-setting continuation ($-321.9945598$ at $(0.474,0.2,40)$, per the r1 review record) is consistent with our $-321.994561$ ($\delta=10^{-5}$).
  - The finite-difference vector $X_1^{\rm fw}$ satisfies the discrete Dirichlet system, including the last $W$ row.
    - Relative residual: $\le1.8\times10^{-7}$ (run maximum $1.712\times10^{-7}$ in r2 and r3).
    - Last-$W$-row residual: run maxima $4.737\times10^{-8}$ in the r2 and r3 runs, at $(\omega,h,r_{\max})=(0.90,0.1,40)$. The r2 reviewer's run gave $8.882\times10^{-8}$ at $(0.474,0.1,40)$ (review record). All three are $<10^{-7}$; this is not a bound for other runs.
    - For comparison, $X_1^\infty$ has last-row residual $1.5\times10^2$–$3.3\times10^3$.
    - The scalar computed from $X_1^{\rm fw}$ equals $S_{\rm dir}$ to $\le3\times10^{-8}$ (run maximum $2.64\times10^{-8}$ in r2 and r3).
- **Large-box approximation [DER, approximate] (relabelled in r2; r1 presented it as the box result).**
  - *Scaling.* If $(f,\sigma_0,\omega)$ solves M2's radial equations on $[0,R]$ with $f(R)=0$ and a harmonic exterior, then $(\lambda f(\lambda r),\lambda\sigma_0(\lambda r),\lambda\omega)$ solves them on $[0,R/\lambda]$. Each term scales as $\lambda^3$.
    - $Q=2\omega\int f^2d^3x$ and $C$ (from $\sigma_0\simeq\sigma_\infty-C/r$) are invariant. $\sigma_\infty\to\lambda\sigma_\infty$ and $R\to R/\lambda$.
    - So for the continuum box, $Q=\hat Q(x,L)$ and $C=\hat C(x,L)$, with $x=\omega/\sigma_\infty$ and $L=\sigma_\infty R$.
  - *Fixed-wall slope (continuum box).* Hold $\sigma_0(R)=\sigma_\infty-\hat C(x,L)/R$ fixed at physical $R$ and differentiate at $\sigma_\infty=1$:
    $$\partial_\omega Q\big|_{\sigma(R)}=\frac{Q_x(1-C_L)+Q_L\,C_x}{1-C_L+\omega C_x/R}.$$
    Here $Q_x,C_x$ are the $\omega$-derivatives at fixed $\sigma_\infty=1$ and fixed $R$, and $Q_L,C_L$ the $R$-derivatives at fixed $\omega$ and $\sigma_\infty=1$. (r1 dropped the box-radius derivatives $Q_L,C_L$; the reviewer pointed this out.)
  - *Approximation.* Dropping $Q_L,C_L$ gives r1's **large-box approximation**
    $$S_R:=\frac{Q'(\omega)}{1+\omega C'(\omega)/R}.$$
    It is not an identity. Even the full expression is not exact for the finite-difference family, because the grid spacing $h$ does not scale and so breaks scale invariance.
  - *Numerics [NUM]* (`r2_checks.txt`):
    - $|dQ/dR|\le2.0\times10^{-8}$ and $|dC/dR|\le1.8\times10^{-9}$ (central differences $R\pm h$). This is at or below the noise level of the background solves, as expected for exponentially decaying $f$. Including these terms changes the expression by $\le1.6\times10^{-9}$ relative.
    - $S_{\rm dir}$ agrees with $S_R$ to $\le2.7\times10^{-7}$ relative with $Q',C'$ from step $10^{-4}$ (r1), and to $\le1.8\times10^{-7}$ with step $10^{-5}$.
    - The residual discrepancy is **not attributed**. Candidates are finite-difference truncation and rounding in $Q',C'$, and grid scale-breaking terms; they were not separated.
  - The r1 comparisons stay valid as numbers. $S_{\rm dir}$ differs from $dQ/d\omega|_{\sigma(\infty)=1}$ by $+26.5\%$, $+16.2\%$, $+11.7\%$ at $\omega=0.30$ ($r_{\max}=40,60,80$), by $+14.4/9.2/6.7\%$ ($\omega=0.474$), $+10.2/6.6/4.9\%$ ($0.70$) and $+12.7/8.1/6.0\%$ ($0.90$). Example: $-1480.36$ vs $-1170.19$ at $(\omega,r_{\max})=(0.30,40)$. $Q'/S_{\rm dir}\in[0.790,0.954]$. Source: `r1_checks.txt`, direct solve with relative residual $\le7\times10^{-12}$.
  - $S^\infty$, computed with the non-admissible $X_1^\infty$, equals $dQ/d\omega$ to $\le3.4\times10^{-7}$, as D5a predicts formally. $4\pi C'/(\omega Q')=1$ to $\le1.7\times10^{-6}$ at all 20 settings, i.e. $dE/d\omega=\omega\,dQ/d\omega$ holds numerically there.
  - B3 holds numerically: the smallest $|\mu(K_0)|\le3.9\times10^{-13}$, the next $\ge1.7\times10^{-3}$, and $K_0$ has exactly one eigenvalue below $-10^{-8}$.
- **Jordan length (r2 wording) [DER + NUM].**
  - *[DER]* For the exactly converged discrete problem (B4), if $\ker K_0=\mathrm{span}\,\Phi$ (B3) and $S_{\rm dir}\neq0$, the discrete phase Jordan block has **length exactly 2**.
  - *[NUM] Evidence for the premises at all 20 settings:*
    - $S_{\rm dir}\in[-1480.4,-74.2]$ from the direct solve, confirmed by the fixed-wall continuation to $\le2.4\times10^{-8}$;
    - $|\mu_1(K_0)|\le3.9\times10^{-13}$ against $|\mu_2(K_0)|\ge1.7\times10^{-3}$;
    - background Newton residuals $\le1.1\times10^{-11}$.
  - These residuals are numerical evidence that the exactly converged problem has the premised properties, with margins of many orders of magnitude. They are not a proof. The large-box formula $S_R$ is not used in this conclusion.
  - This is the property used in §5.3 (rounding split of a 2-block). The r0 sentence "the discrete solvability scalar equals $dQ/d\omega$" remains withdrawn.
- *Consequence for a continuous family of finite matrices (revised in r2):* at fixed $(h,r_{\max})$, eigenvalues depend continuously on $\omega$.
  - A real pair $\pm a$ can appear by passing through $\lambda=0$ only where the algebraic multiplicity at 0 increases. By D5c, that is where $dQ_{\rm disc}/d\omega|_{\text{fixed wall}}=0$, or where another kernel vector appears.
  - **Where** such a zero would lie relative to the zero of $dQ/d\omega|_{\sigma(\infty)=1}$ is **not determined** here. The large-box approximation suggests an $O(1/r_{\max})$ relation, but it is an approximation and is not used to locate any zero. No zero of $S_{\rm dir}$ was sought or found: $S_{\rm dir}<0$ at all 20 settings.
  - Real pairs can also arise by other routes, for example a complex quartet reaching the real axis.
  - For finite matrices, this is the mechanism behind the Vakhitov–Kolokolov slope criterion as B2 describes it. It is **not** a proof of that criterion for M-FLS, either in the box or in the continuum. Whether an analogous crossing mechanism holds in the continuum, with a massless partner field, is open (r3; D5a, §8 OQ 5).
- **Rounding of a 2-Jordan block.** $\begin{pmatrix}0&1\\\varepsilon&0\end{pmatrix}$ has eigenvalues $\pm\sqrt\varepsilon$, so a perturbation of size $\varepsilon$ moves a 2-Jordan zero eigenvalue by $O(\sqrt\varepsilon)$. Depending on the sign of $\varepsilon$, it becomes a real or an imaginary pair. With rounding $\varepsilon\sim\epsilon_{\rm mach}\|A\|$, a **spurious real pair of size $\sim10^{-7}$ is expected** in the $l=0$ zero cluster (§5.3).

### 2.7 Energy argument — **[DER] D6**
*Premises:* $\ddot X+G\dot X+KX=0$ with $K$ symmetric positive semi-definite and $G$ real skew. Finite-dimensional, or in infinite dimensions for eigenvectors with finite quadratic forms.
- $\mathcal E=\tfrac12\|\dot X\|^2+\tfrac12\langle X,KX\rangle$ (Hermitian products) satisfies $\dot{\mathcal E}=\mathrm{Re}\,\langle\dot X,\ddot X+KX\rangle=-\mathrm{Re}\,\langle\dot X,G\dot X\rangle=0$, since $\langle z,Gz\rangle\in i\mathbb R$ for real skew $G$.
- For an eigen-solution $X=e^{\lambda t}X_0$ with $\mathrm{Re}\,\lambda\neq0$, $\mathcal E(t)=e^{2\mathrm{Re}\lambda\,t}\mathcal E(0)$ is constant only if $\mathcal E(0)=\tfrac12(|\lambda|^2\|X_0\|^2+\langle X_0,KX_0\rangle)=0$. That forces $X_0=0$.
- **Hence, if $K_l\ge0$, sector $l$ has no eigenvalue off the imaginary axis.** For the discrete matrices this is checked independently of `dgeev` by a symmetric eigensolve of $K_l$ (column `n_neg_K_below_m1e-8`). For $l=0$, $K_0$ has a negative direction (§5), so D6 does not apply there.

### 2.8 Positivity of $K_l$ for $l\ge1$ (continuum) — **[DER] D7, used only as a conditional statement**
*Premises:*
- P1: M2 with $f>0$ and $\sigma_0(0)>0$, a smooth finite-energy solution with $f,f'$ exponentially decaying and $\sigma_0=1-C/r+o(1/r)$.
- P2: the quadratic forms of $K_l$ are evaluated on perturbations for which the boundary terms in the integrations by parts below vanish. This is a function-space premise, not verified here.

**D7a (monotonicity).**
- $(r^2\sigma_0')'=2r^2f^2\sigma_0$ and $\sigma_0'(0)=0$. As long as $\sigma_0>0$, $r^2\sigma_0'$ increases from 0, so $\sigma_0'>0$ and $\sigma_0\ge\sigma_0(0)>0$ for all $r>0$. Hence $\sigma_0<1$ is strictly increasing.
- $(r^2f')'=r^2(\sigma_0^2-\omega^2)f$. If $\sigma_0(0)\ge\omega$, then $r^2f'>0$ everywhere, which contradicts decay. So $\sigma_0(0)<\omega$, and $\sigma_0=\omega$ at exactly one radius $r_*$.
- For $r\le r_*$: $r^2f'=\int_0^r s^2(\sigma_0^2-\omega^2)f\,ds<0$.
- For $r>r_*$: $r^2f'=-\int_r^\infty s^2(\sigma_0^2-\omega^2)f\,ds<0$, using $r^2f'\to0$.
- So $f'<0$ and $\sigma_0'>0$ on $(0,\infty)$. *Numerical check:* column `max_fprime_grid` $<0$, `min_sigmaprime_grid` $>0$ and `sigma0_lt_omega` $=1$ on every grid (`background.csv`).

**D7b (Picone identity on the translation mode).**
- Write the $l=1$ $(U,W)$ components as $\rho_U=T_U\alpha$, $\rho_W=T_W\beta$, with $T_U=\sqrt2rf'<0$ and $T_W=r\sigma_0'>0$ on $(0,\infty)$. Let $c=2\sqrt2\sigma_0f>0$.
- In one dimension, $\int Ta\,(-(Ta)'')=\int T^2a'^2+\int a^2T(-T'')$. With $K_1T=0$, i.e. $A_1T_U=-cT_W$ and $B_1T_W=-cT_U$:
  $$\langle\rho,K_1\rho\rangle_{UW}=\int\!\big(T_U^2\alpha'^2+T_W^2\beta'^2\big)\,dr+\int\!\big(-c\,T_UT_W\big)(\alpha-\beta)^2\,dr\ \ge0,$$
  because $-cT_UT_W>0$. Equality holds iff $\alpha=\beta=$ const, i.e. $\rho\propto T$.
- $V$-block: $A_1=A_0+2/r^2$ and $A_0(rf)=0$ with $rf>0$, so $\langle\rho_V,A_1\rho_V\rangle=\int(rf)^2[(\rho_V/rf)']^2+2\int\rho_V^2/r^2>0$.
- Hence $K_1\ge0$ with kernel spanned by the translation mode, and $K_l=K_1+(l(l+1)-2)r^{-2}>0$ for $l\ge2$.

**D7c [CC] (scope narrowed in r3, finding B4S-R2-03).** *Reported conclusion, within the B4s scope:* at the four sampled frequencies $\omega\in\{0.30,0.474,0.70,0.90\}$ and in the sectors $l=1,2$, if P1–P2 hold, then D6 + D7b imply that the continuum linearization has no eigenvalue with $\mathrm{Re}\,\lambda\neq0$ whose eigenvector has finite quadratic forms.
- The quadratic-form calculation D7b is written for a general branch member and general $l\ge1$. It is retained as a conditional derivation under P1–P2. r2 drew a spectral conclusion from it for every branch member and every $l\ge1$. r3 **does not** assert that conclusion beyond the sampled $\omega$ and $l=1,2$. Whether the premises hold, and whether the conclusion applies, at unsampled frequencies or for $l\ge3$ is an open question (§8 OQ 1).
- At the sampled $\omega$, the P1 properties used by D7a–b ($f>0$, $f'<0$, $\sigma_0'>0$, $\sigma_0(0)<\omega$) were checked numerically on every grid (`background.csv`). P2 is not verified.
- This is a **conditional analytic construction**, not a numerical result. The review records state that the reviewers re-derived parts of D6–D7 and found the signs correct. Those records are lab-pipeline files outside the repository (§11), so this is an attribution, not evidence. It does not remove the conditionality on P2, which remains unverified.
- It says nothing about resonances or eigenvalues embedded at the threshold of the massless $W$ continuum (which reaches $\lambda=0$), nor about nonlinear stability.
- It is reported because it explains the numerics. The numerical verdicts in §5 do **not** rely on it.
- Whether this argument appears in the literature for FLS-type models is **unknown to the author**; no novelty is claimed. Ground-state arguments of this type are a common tool, but I retrieved no source that states this one.

---

## 3. Numerical method (N2 layers)

- **Background (own solver).** It does not re-run `sim/lab/b2_mfls_branch.cpp`.
  1. RK4 shooting on the "hat" problem ($\hat f(0)=1$, $\hat\sigma(0)=p$, bisection in $\hat\omega$), with an outer bisection in $\ln p$ so that $\hat\omega/\hat\sigma(\infty)=\omega$. This only provides an **initial guess**.
  2. Newton iteration on the **same discrete grid and 4th-order stencil** as the eigenproblem, at exactly the target $\omega$. Unknowns $a=rf$ (Dirichlet at $r_{\max}$) and $s=r\sigma_0$. The exterior is imposed exactly harmonic ($s'=1$ ghost points, i.e. $\sigma_0=1-C/r$ beyond $r_{\max}$, which fixes $\sigma(\infty)=1$).
  3. Newton converges to the rounding floor of the residual, max-residual $\le1.1\times10^{-11}$. At $h\le0.1$ the step-size stop did not trigger, and the iteration ran to its 50-iteration cap at that floor (column `newton_it`); this is harmless. Because the background solves the discrete operator, the discrete phase mode is an exact kernel vector up to that residual (C2).
- **Discretization of the eigenproblem.** As pre-registered:
  - $\rho=r\cdot$field on $r_i=ih$, $i=1..N$, $r_{\max}=(N+1)h$;
  - symmetric 4th-order stencil $(1,-16,30,-16,1)/(12h^2)$;
  - parity ghost $\rho_{-1}=(-1)^{l+1}\rho_1$ at the origin, $\rho_{N+1}=0$ and $\rho_{N+2}=-\rho_N$ at the wall.
  
  These ghosts modify only diagonal entries, so the discrete $K_l$ is **exactly symmetric** and $G$ exactly skew. D3 therefore holds for the matrices themselves.
- **Eigensolvers.**
  - Full spectrum: LAPACK `dgeev` (eigenvalues only) on the $6N\times6N$ companion matrix.
  - Independent symmetric check: LAPACK `dsyev` on $K_l$.
  - Eigenvector of the max-$\mathrm{Re}$ eigenvalue: inverse iteration on $\lambda^2+\lambda G+K$ (`zgesv`, 3 steps, tiny complex shift).
  - Both LAPACK routines come from the macOS Accelerate framework.
- **Regulator / box.** Dirichlet at $r_{\max}$ discretizes both continua. The massless $W$ continuum becomes a ladder starting near $\pi/r_{\max}$, and the $\psi$ continuum starts near $|\mathrm{Im}\,\lambda|\approx1-\omega$ (in the co-rotating frame $\pm(1\mp\omega)$). Box dependence is measured, not assumed away.
- **Independence.** No code was taken from `sim/e7_radial.cpp` (not opened in this session) or from `sim/lab/b2_mfls_branch.cpp` (not opened). The only B2 material used is its report text and the read-only CSV `data/lab/b2_refine.csv`, for the $l=0$ comparison.

---

## 4. Model assumptions register (neutrality standard §3)

### Model assumptions register — M-FLS linearization about the nodeless radial soliton (`sim/lab/b4s/b4s_spectral.cpp`)
| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Two coupled continuous fields: real massless $\sigma$ ($\sigma(\infty)=1$) and complex $\psi$ with $U(1)$, taken over unchanged. B4s adds nothing | `IMPOSED` (by the source model) | `Faza_A_B…:52–55`, `:69–76`; register §4.1 |
| Mathematical model | Field equations M1. Background M2, a stationary spherically symmetric nodeless solution. Linearization D1–D4 in the co-rotating frame, decomposed into $Y_{lm}$ | `IMPOSED` (model, background ansatz) + `DERIVED` (linear radial systems, given M1–M2) | `Faza_A_B…:95–101`, `:127–130`; §2 here |
| Discretization | Uniform radial grid in $\rho=r\cdot$field. Symmetric 4th-order stencil with parity ghosts. Dense companion matrix $6N\times6N$. Background solved by Newton on the same grid | `COMPUTATIONAL` | §3 |
| Regulator / cutoff | Finite box $r_{\max}\in\{40,60\}$ (+ supplementary 40 at $h=0.05$). Grid spacing $h\in\{0.2,0.1\}$ (+0.05) as UV cutoff. The massless $W$ continuum and the $\psi$ continuum become discrete ladders | `COMPUTATIONAL` | §3, §5.3 |
| Boundary conditions | Perturbations: regular at $r=0$ ($\rho\sim r^{l+1}$), Dirichlet at $r_{\max}$. Background: $f=0$ at $r_{\max}$, exactly harmonic exterior $\sigma=1-C/r$ beyond $r_{\max}$ | `COMPUTATIONAL` (Dirichlet wall) + `IMPOSED` ($\sigma(\infty)=1$, from the model) | §3 |
| Other numerical choices | IEEE double. LAPACK `dgeev`/`dsyev`/`zgesv`/`dgesv` from Apple Accelerate. Newton residual $\lesssim10^{-11}$. RK4 with $dt=0.01$ for C4, seeds 1–3 (`mt19937_64`, Gaussian). Decision threshold $10^{-3}$ and refinement tolerance $10^{-6}$ pre-registered. LAPACK threading: unpinned in the archived r0 run (`run_all.sh`), pinned to one thread (`VECLIB_MAXIMUM_THREADS=1`) in the r1 and r2 checks and in the r2 scratch rerun. Pinning made the compared verdict-relevant fields reproducible, but not every rounding-level column (§5.2). Fixed-wall continuation steps $\delta\in\{10^{-5},10^{-4}\}$ (r2) | `COMPUTATIONAL` | `run_all.sh`, `run_r1_checks.sh` |
| Excitation ladder X0–X5 | **X0:** stationary spherically symmetric background ansatz (nodeless branch). Perturbations are *not* restricted to spherical symmetry, but only $l=0,1,2$ were computed · **X1:** background existence re-confirmed by an independent solver at the 4 sampled $\omega$ (and at $\omega=0.47403$, matching B2) · **X2:** NOT ADDRESSED (no unrestricted 3D nonlinear validation) · **X3 (spectral criterion only, $l=0$, symmetry-preserving):** at the 4 sampled $\omega$ the binding pre-registered verdict is INCONCLUSIVE, solely because of the rounding-level refinement clause; no eigenvalue with $\mathrm{Re}\,\lambda\ge10^{-3}$ was found at any setting; C4 is a finite-time ($T=2000$) linear consistency check for sampled initial data. It is not a growth-rate bound (r2) and not a nonlinear test · **X4 (spectral criterion only, $l=1,2$, symmetry-breaking):** same binding verdict and the same caveat; discrete $K_{1,2}$ positive definite at every setting (D6). $l\ge3$ not computed · **X5:** NOT ADDRESSED | mixed | §5 |
| Geometric facets | Dimensionality 3 and the flat background: `IMPOSED`. Spherical symmetry of the background: `IMPOSED` (ansatz). Angular structure of perturbations: `DERIVED` decomposition (D4). Effective metric: not examined | `IMPOSED` / `DERIVED` | |
| Result type | **Linear spectral-criterion evidence** at sampled points (not a dynamical or nonlinear stability result), plus conditional analytic constructions (D7c, reported only at the four sampled $\omega$ and for $l=1,2$; r3) | | |
| Scope sentence (N3) | "These results hold for the linearization of the dimensionless M-FLS equations about the stationary nodeless spherically symmetric soliton with $\sigma(\infty)=1$, at $\omega\in\{0.30,0.474,0.70,0.90\}$ only, in the angular sectors $l\in\{0,1,2\}$ only, as discretized by the 4th-order $\rho=r\cdot$field scheme on $(h,r_{\max})\in\{(0.2,40),(0.1,40),(0.2,60),(0.1,60)\}$ (supplementary $(0.05,40)$) with a Dirichlet wall, in IEEE double precision; they concern the linear spectrum only." | | |

---

## 5. Results

All numbers come from `sh sim/lab/b4s/run_all.sh` (§10). Per-setting data are in `data/lab/b4s/spectrum_summary.csv` (48 rows, one per $(\omega,l,h,r_{\max})$). Verdicts are in `verdicts.csv`. Controls are in `controls.txt`.

### 5.1 Background validation — [NUM]
| $\omega$ | $f(0)$ | $\sigma_0(0)$ | $Q$ | $E=4\pi C$ | $dQ/d\omega$ (same grid, $h=0.1$, $r_{\max}=60$) | Newton residual (max over settings) |
|---:|---:|---:|---:|---:|---:|---:|
| 0.30 | 0.566943 | 0.018089 | 165.76498 | 81.29836 | −1170.19 | $\le5.6\times10^{-12}$ |
| 0.474 | 0.469444 | 0.142180 | 63.12364 | 43.66172 | −281.48 | $\le9.0\times10^{-12}$ |
| 0.70 | 0.289934 | 0.456236 | 26.42122 | 22.86611 | −95.350 | $\le1.1\times10^{-11}$ |
| 0.90 | 0.100683 | 0.809453 | 11.10318 | 10.69758 | −69.979 | $\le8.7\times10^{-12}$ |

(Values at $h=0.1$, $r_{\max}=60$.)
- At $\omega=0.47403$ (B2 table 5.1 row; $h=0.1$, $r_{\max}=40$), B4s gives $f(0)=0.469424$, $\sigma_0(0)=0.142212$, $Q=63.115199$, $E=4\pi C=43.65772$. B2 gives 0.469424, 0.142212, 63.11520, 43.65772.
- Across $h\in\{0.2,0.1,0.05\}$, $Q$ changes by $\le1.1\times10^{-6}$ relative and $E$ by $\le1.7\times10^{-6}$. Between $r_{\max}=40$ and 60 they are unchanged to $\le3\times10^{-9}$.
- On every grid, the D7a properties hold at every node: $f>0$ (nodeless), $\max f'<0$, $\min\sigma_0'>0$ and $\sigma_0(0)<\omega$ (`background.csv`). The largest $f'$ is $-4\times10^{-19}$, in the far tail where $f$ itself is at rounding level, so the sign there is not informative.

### 5.2 Verdict table (pre-registered rule) — [NUM]
$\max\mathrm{Re}\,\lambda$ at settings $(h,r_{\max})$ = (0.2, 40) · (0.1, 40) · (0.2, 60) · (0.1, 60):

| $\omega$ | $l$ | max Re λ (4 settings) | GROWING test | finest $<10^{-3}$ | increase, tol $10^{-6}$ | increase, strict | **binding verdict** | tolerance reading only (non-binding) |
|---:|:-:|---|:-:|:-:|:-:|:-:|:-:|:-:|
| 0.30 | 0 | 7.1e-15 · 4.9e-14 · 4.0e-14 · 1.3e-7 | fail | yes | no | yes | **INCONCLUSIVE** | NO RESOLVED |
| 0.30 | 1 | 1.1e-14 · 1.3e-13 · 1.2e-14 · 4.4e-14 | fail | yes | no | yes | **INCONCLUSIVE** | NO RESOLVED |
| 0.30 | 2 | 7.4e-15 · 3.7e-14 · 9.3e-15 · 9.1e-14 | fail | yes | no | yes | **INCONCLUSIVE** | NO RESOLVED |
| 0.474 | 0 | 2.7e-14 · 1.2e-13 · 1.6e-14 · 6.0e-14 | fail | yes | no | yes | **INCONCLUSIVE** | NO RESOLVED |
| 0.474 | 1 | 9.9e-15 · 4.4e-14 · 1.4e-14 · 4.9e-14 | fail | yes | no | yes | **INCONCLUSIVE** | NO RESOLVED |
| 0.474 | 2 | 2.2e-14 · 5.7e-14 · 1.2e-14 · 1.0e-13 | fail | yes | no | yes | **INCONCLUSIVE** | NO RESOLVED |
| 0.70 | 0 | 5.7e-8 · 7.4e-8 · 4.9e-8 · 7.8e-8 | fail | yes | no | yes | **INCONCLUSIVE** | NO RESOLVED |
| 0.70 | 1 | 2.5e-14 · 3.8e-14 · 1.2e-14 · 5.1e-14 | fail | yes | no | yes | **INCONCLUSIVE** | NO RESOLVED |
| 0.70 | 2 | 9.5e-15 · 3.4e-14 · 1.1e-14 · 6.2e-14 | fail | yes | no | yes | **INCONCLUSIVE** | NO RESOLVED |
| 0.90 | 0 | 3.8e-8 · 3.8e-14 · 3.8e-14 · 1.1e-13 | fail | yes | no | yes | **INCONCLUSIVE** | NO RESOLVED |
| 0.90 | 1 | 1.3e-14 · 3.7e-14 · 2.5e-14 · 1.2e-13 | fail | yes | no | yes | **INCONCLUSIVE** | NO RESOLVED |
| 0.90 | 2 | 1.4e-14 · 6.9e-14 · 1.4e-14 · 4.1e-14 | fail | yes | no | yes | **INCONCLUSIVE** | NO RESOLVED |

- **[NUM]** No cell meets the GROWING conditions. Every computed $\max\mathrm{Re}\,\lambda$ is at least four orders of magnitude below $10^{-3}$.
- **Why every cell is INCONCLUSIVE.** In every cell, $\max\mathrm{Re}\,\lambda$ at $h=0.1$ exceeds the $h=0.2$ value at one or both box sizes, by amounts between $10^{-14}$ and $10^{-7}$. Under the strict reading that is an "increase". Under the pre-registered $10^{-6}$ tolerance it is not. My pre-registration (§1.1) sends any disagreement to INCONCLUSIVE.
- The increases have identifiable rounding origins:
  - in $l=1,2$ and in some $l=0$ settings, the rounding floor $\epsilon_{\rm mach}\|A\|_1$ grows from $3.0\times10^{-14}$ ($h=0.2$) to $1.19\times10^{-13}$ ($h=0.1$), because $\|A\|\propto h^{-2}$;
  - in $l=0$, the 2-Jordan phase block splits by $O(\sqrt{\epsilon_{\rm mach}\|A\|_1})$ into a real or an imaginary pair, depending on the rounding sign (D5, §5.3).
- This explanation is a **[DER]+[NUM]** account of the numbers, **not** a re-reading of the rule. The binding verdicts stay INCONCLUSIVE. A future pre-registration should compare refinement against the measured floor (OQ 7).
- **Run-to-run variability of the rounding-level values (found after the archived run) [NUM].** I rebuilt from the committed source and re-ran single settings serially, outside the 4-job parallel script:
  - two serial runs of `spec 0.474 2 0.2 40` gave identical printed output ($\max\mathrm{Re}\,\lambda=1.199\times10^{-14}$);
  - the archived parallel run has $2.160\times10^{-14}$ for the same setting;
  - `spec 0.70 0 0.2 40` gave a zero-cluster real pair of $1.69\times10^{-8}$ serially versus $5.74\times10^{-8}$ archived.
  
  All physics-level columns ($\min K$, $n(K)$, $|\lambda_3|$, $|\lambda|$ of non-cluster modes, localization of a given mode) were unchanged.
  - **Cause (r1, finding B4S-02; scope stated precisely in r2, finding B4S-R1-04) [NUM].** With LAPACK threading pinned (`VECLIB_MAXIMUM_THREADS=1`), I ran `spec 0.70 0 0.2 40` and `spec 0.474 2 0.2 40` twice serially and twice concurrently. I compared **only the first nine printed CSV fields** (`omega` … `spurious_floor`, which include `max_re` and `im_at_max_re`) at those **two settings**. They were identical across all runs, and equal to the earlier unpinned serial values $1.694683\times10^{-8}$ and $1.199298\times10^{-14}$ (`run_r1_checks.sh` → `r1_checks.txt`, §B4S-02). Other columns and settings were not compared in r1.
    - Per the r1 review record, the reviewer's independent pinned full run matched these fields and reproduced the verdicts, with some roundoff-level differences elsewhere.
    - The r0 hypothesis, that Accelerate's multithreading under the load of the 4-job parallel script caused the variation, is supported for these fields only.
    - **r2 [NUM]: pinning does not make every column bit-reproducible.** I re-ran `run_r1_checks.sh` in r2, pinned, while other jobs were running. Six lines of its B4S-01 (`d5`) section differed from the archived r1 file, in rounding-level columns only: `solve_rel_resid` (e.g. $4.01$ vs $4.05\times10^{-13}$), `K0_absev_1` (e.g. $2.3\times10^{-14}$ vs $8.6\times10^{-15}$), and one last printed digit of `rel_S_dir_vs_S_pred`. The B4S-05 and B4S-02 sections were identical. The archived `r1_checks.txt` was restored afterwards.
    - In the r2 pinned full scratch rerun of `run_all.sh` (§13), `max_re` was string-identical in 36 of 48 verdict rows, and the strict-sign count `n_neg_K` (eigenvalues of $K_0$ $<0$, including the rounding-level kernel eigenvalue) differed in 2 rows. All other compared physics-level columns, the thresholded count `n_neg_K_below_m1e-8` and all verdict flags were identical.
    - The archived r0 data were produced **unpinned**. They are **not** regenerated in r1: doing so would replace the archived rounding-level digits, and possibly the archived binding verdicts, after the data had been seen.
    - `VECLIB_MAXIMUM_THREADS=1 sh sim/lab/b4s/run_all.sh` gives a reproducible run. It is not expected to reproduce the archived rounding-level digits.
  - **Consequence:** the strict-reading comparisons, and hence individual binding verdicts, are **not reproducible bit-for-bit**. On a rerun, any cell could move between INCONCLUSIVE and NO RESOLVED GROWING MODE. No cell can move to GROWING, because every value is more than four orders of magnitude below the threshold.
  - The archived verdicts in `verdicts.csv` are those of the archived run. This fragility is a further reason the binding verdicts carry no information beyond "no resolved growth was found, at rounding-level precision".
- **Spurious floor per setting** (column `spurious_floor`):
  - $l=1,2$: $1.2\times10^{-14}$ to $1.7\times10^{-13}$ (r0 wrongly said $9\times10^{-15}$, which is the smallest `max_re` rather than the smallest floor; finding B4S-03a), comparable to $\epsilon_{\rm mach}\|A\|_1$ = $3.0\times10^{-14}$ ($h=0.2$), $1.19\times10^{-13}$ ($h=0.1$), $4.7\times10^{-13}$ ($h=0.05$);
  - $l=0$: up to $1.3\times10^{-7}$, set by the phase-mode cluster.
- **Localization fractions** (column `loc_frac_rlt_half`) are recorded for the max-$\mathrm{Re}$ eigenvector at every setting. They are irrelevant to the verdicts, because no candidate reaches the threshold. The max-$\mathrm{Re}$ eigenvalue is either a zero-cluster member (localized, fraction ≈1) or a continuum-ladder member at rounding level (fraction ≈0.3–0.9).

### 5.3 Controls

**C1 — Hamiltonian spectral symmetry [NUM].** For each eigenvalue, I measured the distance to the nearest computed $-\lambda$ and to the nearest $\bar\lambda$, and took the maximum over the spectrum.
- 48 verdict runs: $\max|\cdot|\le3.4\times10^{-13}$ absolute, $\le1.2\times10^{-14}$ relative to the spectral radius.
- Including the supplementary runs: $\le1.8\times10^{-12}$ absolute, $\le3.7\times10^{-14}$ relative.
- Conjugation symmetry: deviation exactly 0, as expected for real `dgeev`.
- Per-run values: `controls.txt` §C1 and CSV columns `c1_*`. **Pass.**

**C2 — symmetry zero modes [NUM].**
- *$l=0$ phase mode.* The analytic vector $\Phi=(0,\sqrt2rf,0)$ has $\|K_0\Phi\|/\|\Phi\|\le5.3\times10^{-13}$ at every setting. The background solves the same discrete operator, so this is exact up to the Newton residual.
- The two smallest $|\lambda|$ of the companion spectrum form a pair:

  | | $h=0.2$ | $h=0.1$ | $h=0.05$ (suppl., $r_{\max}=40$) |
  |---|---|---|---|
  | $\vert\lambda\vert$, $r_{\max}=40$ | $3.8\times10^{-8}$–$3.2\times10^{-7}$ | $3.0\times10^{-8}$–$1.5\times10^{-7}$ | $1.0$–$3.6\times10^{-7}$ |
  | $\vert\lambda\vert$, $r_{\max}=60$ | $4.9\times10^{-8}$–$3.2\times10^{-7}$ | $4.6\times10^{-8}$–$1.3\times10^{-7}$ | — |
  | $\sqrt{\epsilon_{\rm mach}\Vert A\Vert_1}$ | $1.7\times10^{-7}$ | $3.4\times10^{-7}$ | $6.9\times10^{-7}$ |

  - The pair is real in 9 of the 20 $l=0$ runs and imaginary in the other 11.
  - $|\lambda|$ shows **no trend with $r_{\max}$**. It stays below $1.9\sqrt{\epsilon_{\rm mach}\|A\|_1}$ in every run.
  - This matches D5: a 2-Jordan block split by rounding.
- The third-smallest $|\lambda|$ is separated from the zero cluster by more than five orders of magnitude.
  - At $\omega=0.30,0.474,0.70$ it is the lowest box mode, $|\lambda_3|=0.0780$–$0.0783$ ($r_{\max}=40$) and $0.0523$ ($r_{\max}=60$), close to $\pi/r_{\max}=0.0785$, $0.0524$. That is the discretized massless $W$ continuum.
  - At $\omega=0.90$ it is $0.04301$ ($r_{\max}=40$) and $0.04298$ ($r_{\max}=60$). It is box-insensitive and lies below the $\psi$-continuum edge $1-\omega=0.1$.
  - **r1 follow-up (finding B4S-05) [NUM]** (`mode 0.90 0 h r_max 0.0430`, `r1_checks.txt` §B4S-05). The mode is still the eigenvalue nearest $0.0430i$ at every box:

    | $(h,r_{\max})$ | $\lambda$ | weights $U/V/W$ | fraction in $r<r_{\max}/2$ | energy $\mu^2\|X\|^2+\langle X,KX\rangle$ ($\|X\|=1$) |
    |---|---|---|---|---|
    | (0.2, 40) | $0.04301286i$ | 0.306 / 0.560 / 0.134 | 0.979 | $+3.73\times10^{-2}$ |
    | (0.1, 40) | $0.04301289i$ | 0.306 / 0.560 / 0.134 | 0.980 | $+3.73\times10^{-2}$ |
    | (0.2, 60) | $0.04297823i$ | 0.307 / 0.526 / 0.167 | 0.980 | $+3.75\times10^{-2}$ |
    | (0.2, 80) | $0.04309247i$ | 0.233 / 0.493 / 0.274 | 0.910 | $+2.91\times10^{-2}$ |

    - At $r_{\max}=80$, one positive-imaginary eigenvalue, besides the zero cluster, lies below it: rank 2 among $\mathrm{Im}\,\lambda>0$. That is the lowest massless-$W$ box mode, near $\pi/80=0.0393$; the reviewer reports $0.03921$.
    - As this box mode approaches, the $W$ weight of the mode grows ($13\%\to27\%$) and its localization drops ($0.98\to0.91$), i.e. it hybridizes with the $W$ ladder.
    - The energy form of D6 is positive on the mode at all four settings (positive Krein-type signature in this convention).
  - **[HYP]** The mode lies above the threshold $\lambda=0$ of the massless $W$ continuum and has a nonzero $W$ component. In infinite volume it is therefore expected to be a **quasinormal resonance embedded in the $W$ continuum** (radiation-damped through $W$), not an isolated bound state on $i\mathbb R$.
    - The r0 wording "internal oscillation mode on the imaginary axis" is withdrawn in favour of this hypothesis.
    - Nothing here computes a resonance width. A Dirichlet box cannot do so (OQ 3, OQ 6).
    - The positive energy sign is a box observation only. It is not a statement about stability under model deformations.
- *$l=1$ translation mode.* The analytic $T=(\sqrt2rf',0,r\sigma_0')$ has interior residual (rows with $r<r_{\max}/2$) $1.2\times10^{-6}$–$1.4\times10^{-4}$, decreasing with $h$. The full-vector residual is $O(1)$, because the Dirichlet wall cuts the massless tail $r\sigma_0'\simeq C/r$. In the companion spectrum the translation pair is **purely imaginary** at every setting:

  | $\omega$ | $\vert\lambda_T\vert$, $r_{\max}=40$ ($h=0.2/0.1/0.05$) | $\vert\lambda_T\vert$, $r_{\max}=60$ ($h=0.2/0.1$) | $\min\mathrm{spec}K_1$, $r_{\max}=40\to60$ |
  |---:|---|---|---|
  | 0.30 | 1.05652e-2 / 1.05651e-2 / 1.05651e-2 | 5.6559e-3 / 5.6558e-3 | $3.41\times10^{-4}\to9.19\times10^{-5}$ |
  | 0.474 | 7.5656e-3 / 7.5648e-3 / 7.5648e-3 | 4.0831e-3 / 4.0817e-3 | $2.05\times10^{-4}\to5.73\times10^{-5}$ |
  | 0.70 | 5.4074e-3 / 5.4057e-3 / 5.4056e-3 | 2.9324e-3 / 2.9293e-3 | $1.73\times10^{-4}\to4.86\times10^{-5}$ |
  | 0.90 | 3.6704e-3 / 3.6703e-3 / 3.6702e-3 | 1.9940e-3 / 1.9937e-3 | $2.48\times10^{-4}\to6.84\times10^{-5}$ |

  - $|\lambda_T|$ is essentially $h$-independent and falls by a factor of about 1.85 from $r_{\max}=40$ to 60. That is an effective exponent $\approx-1.5$ to $-1.6$; $\min K_1$ scales with an exponent $\approx-3.2$.
  - **[HYP]** The lift is a box effect that vanishes as $r_{\max}\to\infty$, consistent with the continuum zero mode of D5. Only two box sizes were run, so the exponent is not established.
- **Pass:** both symmetry modes appear as near-zero eigenvalues. Their $|\lambda|$ against $N$ and $r_{\max}$ is tabulated above and in the CSV.

**C3 — pipeline positive control [NUM].**
- Model: static cubic Klein–Gordon $\phi_{tt}-\Delta\phi+\phi-\phi^3=0$ with its radial ground state ($\phi(0)=4.33738768$ from shooting, then Newton on the grid). Here $\omega=0$ and $G=0$.
- Hessian $-\Delta+1-3\phi^2$; `dsyev` gives $\mu_{\min}$, and the `dgeev` companion pipeline gives the growth rate.

| setting | $\mu_{\min}$ (dsyev) | $\sqrt{-\mu_{\min}}$ | pipeline $\max\mathrm{Re}\,\lambda$ | rel. diff. |
|---|---:|---:|---:|---:|
| $h=0.2$, $r_{\max}=40$ | −15.992089204 | 3.999011028290 | 3.999011028290 | $6.3\times10^{-15}$ |
| $h=0.1$, $r_{\max}=40$ | −15.338366780 | 3.916422701950 | 3.916422701950 | $5.3\times10^{-15}$ |
| $h=0.1$, $r_{\max}=60$ | −15.338366780 | 3.916422701950 | 3.916422701950 | $2.9\times10^{-15}$ |

- **Pass** (required: $10^{-3}$).
- The $h$-dependence of $\mu_{\min}$ itself ($-15.99$ vs $-15.34$) is discretization error of the KG ground state on a coarse grid. It is irrelevant to C3, which compares two solvers on the same matrix.
- In $l=1$ the pipeline gives $\max\mathrm{Re}\,\lambda\le3.5\times10^{-14}$ with $\mu_{\min}>0$ (the lifted translation mode), also as expected.

**C4 — time-domain cross-check [NUM].**
- Linearized radial system integrated by RK4 (matrix-free, same discrete $K,G$), $\omega=0.474$, $l=0$, $h=0.2$, $r_{\max}=40$, $dt=0.01$, $T=2000$, Gaussian random initial $(X,\dot X)$.
- Least-squares slope of $\log\|(X,\dot X)\|$ on $[T/2,T]$:
  - seeds 1, 2, 3: $6.82\times10^{-4}$, $6.72\times10^{-4}$, $6.79\times10^{-4}$;
  - for comparison, the same-setting spectral $\max\mathrm{Re}\,\lambda=1.4\times10^{-14}$. This comes from the serial C4 invocation; the archived parallel spectrum run lists $2.7\times10^{-14}$ for the same setting (§5.2 table). The difference is the rounding-level, thread-dependent variation of §5.2.
- **Consistent with dominant linear-in-time growth (r3 wording, finding B4S-R2-04).**
  - *[NUM]* Seed 1: $\|y(1000)\|/\|y(500)\|=1.96$ and $\|y(2000)\|/\|y(1000)\|=2.04$.
  - *[DER]* A single pure exponential $e^{\gamma t}$ would make the second ratio the square of the first, so these two ratios distinguish the series from a pure exponential fit. Dominant linear growth ($\|y\|\propto t$), as expected from the discrete phase-mode Jordan block (D5, finite matrices), predicts 2 and 2, and a fitted slope $\approx\ln2/1000=6.9\times10^{-4}$. The observed slopes are close to that.
  - The series is therefore **consistent with** dominant linear-in-time growth. Two ratios and a total-norm fit do not exclude a weaker exponential component; see the masking control below.
- **What C4 does and does not show (r2 wording, finding B4S-R1-03).** C4 is a **finite-time consistency check for the sampled initial data**: three random initial conditions at one setting, observed up to $T=2000$. It is **not an upper bound** on exponential growth rates. The r0/r1 sentence "C4 bounds exponential rates above $\approx1/T$" is withdrawn.
  - A fit to the total norm detects a growing component only if that component is excited strongly enough to dominate or visibly bend $\log\|y\|$ inside the fit window. Without a lower bound on the projection of the initial data onto a hypothetical growing eigenvector, no rate is excluded.
  - $1/T=5\times10^{-4}$ is therefore only a **nominal sensitivity scale**, and it applies only conditionally on sufficient excitation of the mode.
  - *Masking control [NUM]* (`run_r2_checks.sh` → `r2_checks.txt` §B4S-R1-03; stylized, reproducing the reviewer's construction). A hypothetical component $\varepsilon e^{\gamma t}$, orthogonal to the trajectory, is added in quadrature to the archived seed-1 norm, and the slope on $[T/2,T]$ is refitted.
    - *[NUM]* The grid has **12 tested pairs**: $\gamma\in\{1,2,5\}\times10^{-3}$, $\varepsilon\in\{10^{-1},1,10,10^2\}$. For $\gamma=10^{-3}=2/T$ and $\varepsilon=0.1$, $\log\|y\|$ changes by at most $4.237\times10^{-8}$ in the window, and the fitted slope by $1.9\times10^{-11}$. The reviewer reported $4.24\times10^{-8}$, and the r2 reviewer reproduced $4.237\times10^{-8}$.
    - *[NUM]* At the same $\gamma$, $\varepsilon=10$ changes the slope by $1.9\times10^{-7}$.
    - *[NUM] (r3 wording; applies to the 12 tested pairs only)* Among those pairs, the slope changes by $\ge10^{-4}$ only for $(\gamma,\varepsilon)=(2\times10^{-3},10^2)$ and for all four $\gamma=5\times10^{-3}$ pairs. This is a statement about the tested grid, not a threshold rule. Outside the grid, the r2 reviewer's case $(\gamma,\varepsilon)=(10^{-3},10^3)$ ($\gamma T=2$) changes the slope by $2.726\times10^{-4}$. r3 reproduces it: the extra line in `r2_checks.txt` §B4S-R1-03.
    - *[DER]* Inference: whether a total-norm fit registers a growing component depends jointly on $\gamma$ and on its amplitude relative to the dominant (here linear-in-time) part. A fit on random data therefore cannot exclude small or weakly excited growing components at any rate.
    - Whether random Gaussian data excite any particular eigenvector of this non-normal companion matrix with a given amplitude was not quantified.
  - The **spectral** result (no eigenvalue with $\mathrm{Re}\,\lambda\ge10^{-3}$; §5.2) does not depend on C4.
- *Supplementary, not pre-registered:*
  - $l=1$: slope $6.7\times10^{-7}$; $l=2$: $-4.7\times10^{-7}$, i.e. bounded oscillation.
  - Time-domain KG positive control ($h=0.1$, $T=6$, $dt=0.002$): fitted 3.91640 vs spectral 3.916423 (rel. $6\times10^{-6}$).
- **Outcome:** for the sampled initial data, the time-domain behaviour, which is consistent with dominant linear-in-time growth (r3 wording), is consistent with the spectral result. C4 is reported as consistent, not as "pass" in the sense of a bound (r2).

**Preliminary-run observation [NUM, low weight].** A first run differed only in the shooting tolerances of the *initial guess* (inner $10^{-15}$, outer $10^{-9}$ instead of $10^{-12}$, $10^{-6}$). Its data are not archived; they are reproducible by changing those two constants. At $\omega=0.3$, $l=0$, $(0.1,60)$ it gave $\max\mathrm{Re}\,\lambda=1.6\times10^{-8}$ (real pair) instead of $1.3\times10^{-7}$. This confirms that the zero-cluster values depend on rounding-level details of the background, not on resolved physics.

---

## 6. $l=0$ comparison with B2's VK-sign observations

| $\omega$ | B4s $dQ/d\omega$ (own solver, same grid) | B2 local $dQ/d\omega$ at the nearest valid `refine` points | B2 sign | B4s $l=0$ binding verdict | B4s $l=0$ max Re λ (4 settings) |
|---:|---:|---|:-:|:-:|---|
| 0.30 | −1170.19 | −1168.68 ($\omega=0.30012$), −1177.87 (0.29937) | $<0$ | INCONCLUSIVE | $\le1.3\times10^{-7}$ |
| 0.474 | −281.48 | −281.30 (0.47410), −284.29 (0.47246) | $<0$ | INCONCLUSIVE | $\le1.2\times10^{-13}$ |
| 0.70 | −95.350 | −95.378 (0.69991), −94.693 (0.70212) | $<0$ | INCONCLUSIVE | $\le7.8\times10^{-8}$ |
| 0.90 | −69.979 | −69.979 (0.899999764), −70.089 (0.90120) | $<0$ | INCONCLUSIVE | $\le3.8\times10^{-8}$ |

- **[NUM]** The $dQ/d\omega$ values of the two independent solvers agree in sign at all four frequencies. In magnitude they agree to the accuracy expected from the small $\omega$-offsets of B2's sample points; at $\omega=0.9$ the offset is $2\times10^{-7}$ and the values agree to $3\times10^{-7}$ relative.
- **Agreement statement (attribution tightened in r2, finding B4S-R1-05).** The comparison is with **B2's measured slope signs**: B2 computed $dQ/d\omega<0$ at these frequencies and classifies the slope sign as a heuristic VK-type indicator (B2 §7). B4s finds no eigenvalue with $\mathrm{Re}\,\lambda\ge10^{-3}$ at any $l=0$ setting. The binding pre-registered verdict is nevertheless INCONCLUSIVE, for the rounding-clause reason of §5.2.
  - The two observations are **consistent**, in the sense in which B2 uses the slope criterion: a negative slope is the sign B2 associates with the absence of a real unstable $l=0$ pair, and none was found.
  - The original Vakhitov–Kolokolov paper was **not retrieved** in r0, r1 or r2 (§11), so its slope equation and hypotheses are not checked here. The criterion is used only as B2 states it.
- **Neither result is upgraded by the other.**
  - B2's sign stays a heuristic criterion (B2 §7). The present computation does not prove VK for M-FLS.
  - The present computation is a finite-dimensional spectral observation at four points. It is not a theorem, and its binding verdict is INCONCLUSIVE.
  - D5 shows why the two are linked, with the r1 and r2 qualifications.
    - (r3, finding B4S-R2-02) In the continuum, D5a gives only a formal projection, $S^\infty=dQ/d\omega|_{\sigma(\infty)=1}$. It does **not** establish that the $l=0$ zero-eigenvalue multiplicity changes where $dQ/d\omega|_{\sigma(\infty)=1}=0$; r0–r2 said so, and that statement is withdrawn. The continuum chain and multiplicity are open (§8 OQ 5).
    - For the finite matrices of the discrete Dirichlet box actually computed, the multiplicity changes where $S_{\rm dir}=0$ (D5, finite-matrix algebra). By D5c, $S_{\rm dir}$ is exactly the derivative of the discrete charge along the fixed-wall family. The scaling formula $Q'/(1+\omega C'/r_{\max})$ only approximates it.
    - $S_{\rm dir}$ differs from B2's $dQ/d\omega$ by 4.9–26.5% at the sampled settings, but has the same negative sign at all of them.
    - So the B2 comparison is a sign comparison of two closely related but distinct quantities. Neither D5a nor D5b excludes complex quartets; the eigensolver found none above the rounding floor.

---

## 7. What the spectral criterion does and does not establish

- **[DER] Necessity only (r2 wording, finding B4S-R1-04).** A computed eigenvalue with resolved $\mathrm{Re}\,\lambda>0$ would show an exponentially growing mode of the **discretized linearization**. Inferring instability of the continuum linearization, or nonlinear instability of the M-FLS soliton, would need further hypotheses on the nonlinear flow and on function spaces. Those are not examined here, and no such inference is made. Absence of such eigenvalues is a *necessary* condition for stability and establishes none of the following:
  - **nonlinear stability** (Lyapunov stability of the full PDE);
  - **orbital stability** (stability modulo the symmetry group, the GSS sense);
  - **asymptotic stability** (decay of perturbations by dispersion; in a conservative box no decay can occur, and the C4 norm is not expected to decay).
- **Discretization limits.** A Dirichlet box cannot represent the continuous spectrum. In particular:
  - the massless $W$ continuum reaching $\lambda=0$ (threshold resonances, eigenvalues embedded in or emerging from the continuum);
  - radiation damping of internal modes.
- **Polynomial growth.** Jordan-block growth is a symmetry effect: linear in $t$, from the phase mode in $l=0$ for the discrete matrices (D5), and formally from the translation/boost mode in $l=1$. It is not excluded by spectral stability and does not contradict it. (r3) The continuum Jordan structure of these modes is not established here; for $l=0$ it is open, §8 OQ 5.
- **D7c** is conditional on function-space premises (P2) that are not verified. It addresses only eigenvalues with finite-energy eigenvectors, and (r3) its conclusion is reported only at the four sampled $\omega$ and for $l=1,2$.

---

## 8. Open questions
1. **[OQ]** Other $\omega$, especially the branch ends ($\omega\to0$, where the soliton grows as $R\sim\pi/\omega$ and boxes must scale; $\omega\to1$, where the $\psi$ gap $1-\omega$ closes), and $l\ge3$. These were not computed. (r3, finding B4S-R2-03) Whether the conditional D7 argument (premises P1–P2) applies at unsampled $\omega$ and for $l\ge3$ is also open. The D7b quadratic-form calculation is written for general $l\ge1$, but its spectral conclusion is reported only within the B4s scope (D7c).
2. **[OQ]** Nonlinear, orbital (GSS-type) and asymptotic stability of the M-FLS soliton. These are not addressed. The GSS framework for a massless partner field is B2 OQ1–2.
3. **[OQ]** The continuum near $\lambda=0$: threshold resonances of the massless $W$ field, and embedded or edge eigenvalues. This needs a method with outgoing or complex-scaled boundary conditions, or an Evans-function approach, not a Dirichlet box.
4. **[OQ]** A rigorous version of D7: verify P2 (domains, vanishing boundary terms for the $C/r$ tails), and extend to the phase-space (fields + momenta) energy space of B2 OQ1.
5. **[OQ]** A rigorous $l=0$ count. Is the number of real/complex unstable eigenvalues in $l=0$ given by $n(K_0)-n(\partial_\omega Q\text{-type constraint})=1-1=0$, as in Hamiltonian–Krein index theory? Such a theorem was **not retrieved** in this session (§11), and its hypotheses for a massless partner field are unverified.
   - r1 adds a specific obstruction: the generalized kernel vector $X_1^\infty$ is not in $L^2(\mathbb R^3)$ (D5a).
   - (r3, finding B4S-R2-02) The continuum Jordan-chain structure and the zero-eigenvalue multiplicity of the $l=0$ phase mode are open. D5a gives only a formal projection $S^\infty=dQ/d\omega|_{\sigma(\infty)=1}$.
     - In the phase space with $W$ position in $\dot H^1$ and velocity in $L^2$, the next chain vector needs velocity $X_1$. Its $W$ part has a $1/r$ tail when $C'(\omega)\neq0$, so it fails that requirement regardless of $S^\infty$.
     - A different phase space, or a domain and range argument at the massless threshold, would be needed before any continuum multiplicity statement or VK-type crossing statement can be made.
   - The relevant constraint scalar is $dQ/d\omega|_{\sigma(\infty)=1}$ in the formal $\dot H^1$ setting, but on the discrete Dirichlet box it is exactly the fixed-wall slope $dQ_{\rm disc}/d\omega|_{\text{wall}}$ (D5c, r2), which $\partial_\omega Q|_{\sigma(R)}$ and the large-box formula only approximate.
   - Which function space, and which scalar, an infinite-volume index theorem should use for a massless partner field is open.
6. **[OQ]** Resonance character, width and Krein signature in infinite volume of the $\omega=0.90$, $l=0$ mode near $0.043i$. In the box it has positive energy and hybridizes with the $W$ ladder (§5.3, r1). Other $l=0$ internal modes were not catalogued. Whether collisions under model deformations could create oscillatory instabilities is not computed.
7. **[OQ] (methodological)** Future pre-registrations of "does not increase under refinement" should compare against the measured rounding floor (e.g. require an increase larger than $\max(F_{\rm coarse},F_{\rm fine})$), and should not route strict/tolerance disagreements to INCONCLUSIVE. This is a recommendation for future tasks only. The present verdicts are not re-read.
8. **[OQ]** Excited (noded) radial states (B2 OQ6), and an independent 3D time-domain check (B3/B4), not done here.
9. **[OQ] (r2)** A time-domain check that does bound growth rates would need a lower bound on the excitation of any growing eigenvector. Examples: projected initial data, power iteration on the propagator, or adjoint-weighted initial data. The C4 masking control shows that a total-norm fit on random data supplies no such bound.
10. **[OQ] (r2)** Where, as a function of $\omega$ and $r_{\max}$, the fixed-wall discrete slope $dQ_{\rm disc}/d\omega|_{\text{wall}}$ (D5c) would vanish, and how that point relates to a zero of $dQ/d\omega|_{\sigma(\infty)=1}$. The large-box approximation suggests an $O(1/r_{\max})$ relation, but it is not used to locate zeros, and none was sought (all sampled values are negative).
11. **[OQ] (r2, methodological)** Bit-level reproducibility of rounding-level columns under Apple Accelerate is not ensured by thread pinning alone (§5.2). The cause (e.g. alignment-dependent kernels or system load) was not investigated.

---

## 9. Statement table

| # | Statement | Label | Evidence | Scope | Conf. |
|---|---|---|---|---|---|
| S1 | M-FLS equations, units and background exactly as source §3.2–3.3 / B2 §1 | MA | `Faza_A_B…:69–76`, `:95–101`, `:127–130` | this report | high |
| S2 | Linearized $(u,v,w)$ equations D1 | DER | §2.2 | M-FLS, nodeless background | high |
| S3 | Symmetric gyroscopic form $\ddot X+G\dot X+KX=0$ and Hamiltonian form, D2 | DER | §2.3 | same | high |
| S4 | Spectrum invariant under $\lambda\mapsto-\lambda,\bar\lambda$ (D3) | DER | §2.4 (determinant proof) | **finite matrices only** (the discrete pencils used here); the continuum analogue is not proved here (r2) | high |
| S5 | Each $l$ decouples into an $m$-independent radial system with $l(l+1)/r^2$ (D4) | DER | §2.4–2.5; $Y_{lm}$ property per DLMF §14.30 (not retrieved) | same | high |
| S6 | (r3 scope) Phase mode in $l=0$ and translation mode in $l=1$ are kernel vectors (to Newton precision for the discrete phase mode; formally in the continuum). **For the finite symmetric matrices**, with a 1-dim kernel, the phase Jordan chain has length exactly 2 iff $S=\langle\Phi,\Phi+GX_1\rangle\ne0$ (D5; uses $\mathrm{range}\,K=(\ker K)^\perp$) | DER | §2.6 | finite matrices only (r3, finding B4S-R2-02) | high |
| S6a | (r3 wording) Formal continuum projection: $\langle\Phi,\Phi+GX_1^\infty\rangle=dQ/d\omega|_{\sigma(\infty)=1}$, computed with $X_1^\infty$ whose $W$ part is in $\dot H^1$ but, if $C'(\omega)\ne0$, not in $L^2(\mathbb R^3)$ (D5a). It establishes **no** continuum solvability equivalence, Jordan-chain length or multiplicity statement. In the phase space $\dot H^1\times L^2$ for $W$, the next chain vector would need velocity $X_1$, whose $W$ part is not in $L^2$ when $C'(\omega)\ne0$. The r0–r2 continuum statement \"multiplicity changes where $dQ/d\omega|_{\sigma(\infty)=1}=0$\" is withdrawn | DER (formal) | §2.6 D5a | continuum, formal; premise $C'(\omega)\ne0$ (measured nonzero at the 20 sampled settings only) | high |
| S6g | (r3) Continuum Jordan-chain structure and zero-eigenvalue multiplicity of the $l=0$ phase mode for a massless partner field (choice of phase space; domain/range at the threshold) | OQ | §2.6 D5a, §8 OQ 5 | — | — |
| S6b | (r2 wording) Continuum box via scale invariance: $\partial_\omega Q|_{\sigma(R)}=[Q_x(1-C_L)+Q_LC_x]/[1-C_L+\omega C_x/R]$; dropping the box-radius derivatives gives the **large-box approximation** $S_R=Q'/(1+\omega C'/R)$. Not an identity for the finite-difference matrices (the grid breaks scale invariance). Replaces r1's presentation of $S_R$ as the box result | DER (approximate) | §2.6 | continuum box with harmonic exterior, $f\equiv0$ beyond $R$ | high |
| S6c | (r2 wording) On the discrete matrices: $S_{\rm dir}$ agrees with the large-box approximation $S_R$ to $\le2.7\times10^{-7}$ ($Q',C'$ step $10^{-4}$) and $\le1.8\times10^{-7}$ (step $10^{-5}$), with the residual not attributed; $S_{\rm dir}$ differs from $dQ/d\omega|_{\sigma(\infty)=1}$ by +4.9% to +26.5%; $S_{\rm dir}\in[-1480.4,-74.2]$, $|\mu_1(K_0)|\le3.9\times10^{-13}$, $|\mu_2(K_0)|\ge1.7\times10^{-3}$ at all 20 settings; $4\pi C'/(\omega Q')=1$ to $\le1.7\times10^{-6}$ | NUM | `sh sim/lab/b4s/run_r1_checks.sh` → `r1_checks.txt`; `sh sim/lab/b4s/run_r2_checks.sh` → `r2_checks.txt` | 4 $\omega$ × 5 $(h,r_{\max})$ settings | high |
| S6d | (r2) For the exactly converged discrete problem, $S_{\rm dir}=dQ_{\rm disc}/d\omega$ along the fixed-wall family ($r_{\max}\sigma(r_{\max})$ fixed) exactly (D5c) | DER | §2.6 D5c; premises B3, B4 | the discrete Dirichlet-box $K_0$ of §3 | high |
| S6e | (r2; r3 wording, bounds rounded outward) Fixed-wall continuation reproduces $S_{\rm dir}$ to $\le2.4\times10^{-8}$ ($\delta=10^{-5}$) and $\le4\times10^{-7}$ ($\delta=10^{-4}$). $X_1^{\rm fw}$ satisfies the Dirichlet system incl. the last $W$ row: relative residual $\le1.8\times10^{-7}$; last-$W$-row run maxima $4.737\times10^{-8}$ in the r2 and r3 runs and $8.882\times10^{-8}$ in the r2 reviewer's run, i.e. run-specific. Box-radius derivatives $|dQ/dR|\le2.0\times10^{-8}$, $|dC/dR|\le1.8\times10^{-9}$ | NUM | `sh sim/lab/b4s/run_r2_checks.sh` → `r2_checks.txt` §B4S-R1-02 | 20 settings; the runs named | high |
| S6f | (r2) If $\ker K_0=\mathrm{span}\,\Phi$ and $S_{\rm dir}\ne0$ for the exactly converged discrete problem, its phase Jordan block has length exactly 2; S6c/S6e residuals are numerical evidence for these premises at the 20 settings, not a proof | DER + NUM | §2.6 | 20 settings | high |
| S7 | $K\ge0$ ⇒ no eigenvalue off $i\mathbb R$ (D6) | DER | §2.7 | gyroscopic systems with symmetric $K$, skew $G$ | high |
| S8 | $f'<0$, $\sigma_0'>0$, $\sigma_0(0)<\omega$ for every nodeless decaying solution (D7a) | DER | §2.8 | premises P1 | medium |
| S9 | $K_1\ge0$ with kernel = translation, $K_l>0$ for $l\ge2$ (D7b) | DER | §2.8 | premises P1–P2 (P2 unverified) | medium |
| S10 | (r3 scope, finding B4S-R2-03) Under P1–P2, at the four sampled $\omega$ and for $l=1,2$, D6 + D7b imply no off-axis eigenvalues with finite-quadratic-form eigenvectors (D7c). Application to unsampled $\omega$ or to $l\ge3$ is not asserted (OQ 1) | CC | §2.8 | $\omega\in\{0.30,0.474,0.70,0.90\}$, $l\in\{1,2\}$; conditional on P2 (unverified); not a numerical result | medium |
| S11 | Background reproduces B2 at $\omega=0.47403$ to ≤ 1e-6 relative | NUM | `background.csv`; `run_all.sh` | 1 frequency | high |
| S12 | No eigenvalue with $\mathrm{Re}\,\lambda\ge10^{-3}$ at any of 48 verdict settings or 12 supplementary runs; max $1.3\times10^{-7}$ (verdict settings), $3.6\times10^{-7}$ (suppl.) | NUM | `spectrum_summary.csv`, `spectrum_supplementary_h005.csv` | 4 $\omega$, $l=0,1,2$, stated grids | high |
| S13 | Binding pre-registered verdict: INCONCLUSIVE in all 12 cells (rounding-level strict increase); individual cells may flip to NO RESOLVED on rerun because rounding-level values are not bit-reproducible across execution contexts | NUM | `verdicts.csv`; §5.2 serial re-runs | archived run | high |
| S14 | Under the tolerance reading alone, all 12 cells meet NO RESOLVED GROWING MODE (non-binding) | NUM | `verdicts.csv` col. `verdict_tolerance_reading_only` | same | high |
| S15 | Discrete $K_1,K_2$ positive definite at all settings; $K_0$ has exactly one eigenvalue $<-10^{-8}$ | NUM | CSV cols `n_neg_K_below_m1e-8`, `minK` | same | high |
| S16 | C1 deviation ≤ 1.8e-12 abs, ≤ 3.7e-14 rel | NUM | `controls.txt` | 60 runs | high |
| S17 | C2: $l=0$ zero pair at $\lesssim2\sqrt{\epsilon\|A\|}$, no $r_{\max}$ trend; $l=1$ translation pair imaginary, $h$-independent, shrinking with $r_{\max}$ | NUM | `controls.txt`, CSV | same | high |
| S18 | The $l=1$ lift vanishes as $r_{\max}\to\infty$ | HYP | 2 box sizes only | — | low |
| S19 | C3 agreement ≤ 6.3e-15 relative | NUM | `controls.txt` | KG control | high |
| S20 | (r3 wording, finding B4S-R2-04) [NUM] C4: fitted slopes of $\log\|y\|$ on [1000, 2000] are $6.82$, $6.72$ and $6.79\times10^{-4}$ (seeds 1–3). Seed-1 norm ratios: $\|y(1000)\|/\|y(500)\|=1.96$, $\|y(2000)\|/\|y(1000)\|=2.04$. [DER] These ratios distinguish the series from a single pure exponential, which would give second = first², and are consistent with dominant linear-in-time growth. This is a finite-time consistency check, **not** an upper bound on growth rates | NUM + DER | `controls.txt`, `c4_timeseries_w0474_l0_seed1.csv` | $\omega=0.474$, $l=0$, one setting, $T=2000$, three seeds | high |
| S20b | (r3 wording) [NUM] Masking control on the 12 tested $(\gamma,\varepsilon)$ pairs: an orthogonal component $\varepsilon e^{\gamma t}$ added in quadrature changes the fitted slope by $\ge10^{-4}$ only for $(2\times10^{-3},10^2)$ and for all four $\gamma=5\times10^{-3}$ pairs ($\varepsilon\in\{10^{-1},1,10,10^2\}$). For example, $(10^{-3},0.1)$ changes the window log norm by $4.237\times10^{-8}$. Outside the grid, $(10^{-3},10^3)$ changes the slope by $2.726\times10^{-4}$ (reviewer's case, reproduced). [DER] So the total-norm fit is insensitive to small or weakly excited growing components. No threshold in $(\gamma,\varepsilon)$ is asserted beyond the tested pairs | NUM + DER | `run_r2_checks.sh` → `r2_checks.txt` §B4S-R1-03 | stylized model of the total-norm fit; 12 tested pairs + 1 extra case | high |
| S21 | B2 and B4s $dQ/d\omega$ agree in sign (negative) at the 4 frequencies; consistent with the $l=0$ spectral observation; neither upgraded | NUM | §6 | 4 frequencies | high |
| S22 | Linear spectral stability is necessary only; nonlinear/orbital/asymptotic stability not established | DER | §7 | general | high |
| S23 | LPS 2018's classical-stability statement for this model rests on the $E$ vs $mQ$ comparison and branch structure; no perturbation spectrum or time evolution is computed there | EST | Loiko–Perapechka–Shnir 2018, §II, Figs. 2–3 (retrieved) | that paper | medium |
| S24 | Whether D7 or this spectral computation is novel | OQ | no literature search sufficient to decide | — | — |
| S26 | (r2 wording) With `VECLIB_MAXIMUM_THREADS=1`, serial and concurrent runs of `spec 0.70 0 0.2 40` and `spec 0.474 2 0.2 40` were identical in the **first nine printed CSV fields** and equal to the earlier unpinned serial values; other columns were not compared in r1. In r2, a pinned rerun of `run_r1_checks.sh` differed from the archive in rounding-level columns of 6 `d5` lines. So pinning alone does not guarantee bit-reproducibility of rounding-level columns. The r0 archive is not regenerated | NUM | `r1_checks.txt` §B4S-02; r2 rerun (§13) | this machine / Accelerate | high |
| S30 | (r2; extended in r3, finding B4S-R2-01) The analyzer rejects (exit 2, no output published) any input that lacks, duplicates or adds a pre-registered key; has a column schema different from the hard-coded header; has a C3/C4 line whose complete setting (incl. $h$, $r_{\max}$, $N$, $T$, $dt$) differs from the pre-registered one; or fails during assembly. On the archived inputs it exits 0 and reproduces `verdicts.csv` and `controls.txt` byte-for-byte. `run_r2_checks.sh` asserts 24 expected outcomes and exits 1 on any mismatch: 17 corruption cases, 2 positive cases with 2 byte-identity checks, the job-failure injection, and the fixed-wall and masking regressions. A meta-test with one flipped expectation exited 1 | NUM | `sh sim/lab/b4s/run_r2_checks.sh` → `r2_checks.txt` (SUMMARY: 24 checks, 0 failed) | the B4s scripts | high |
| S31 | (r2) A complete pinned rerun of the revised `run_all.sh` (scratch output) exits 0 and reproduces all 12 binding verdicts, the tolerance-only readings, the strict-increase flags, the C4 seed-1 trajectory (byte-identical) and the C3/C1 summaries; max $\mathrm{Re}\,\lambda$ $1.321\times10^{-7}$ (verdict settings), $3.611\times10^{-7}$ (supplementary; archive $3.622\times10^{-7}$) | NUM | §10 scratch-reproduction command; comparison in §13 | this machine | high |
| S27 | $\omega=0.90$, $l=0$ mode near $0.043i$: box-stable eigenvalue (0.04298–0.04309), positive energy form; hybridizes with the $W$ ladder at $r_{\max}=80$ ($W$ weight 13%→27%) | NUM | `r1_checks.txt` §B4S-05 | one mode, 4 settings | high |
| S28 | In infinite volume that mode is a quasinormal resonance embedded in the massless $W$ continuum, not a bound state on $i\mathbb R$ (replaces r0's "internal mode on the imaginary axis") | HYP | S27; threshold of $W$ continuum at $\lambda=0$ | $\omega=0.90$, $l=0$ | medium |
| S29 | Interior residual of the discrete translation mode scales as $O(h^{5/2})$ in the unweighted $\ell^2$ norm (pointwise truncation $O(h^4)$) | NUM | `controls.txt` C2 l=1 rows; `spectrum_supplementary_h005.csv` col. `symmode_resid_rlt_half` | $l=1$, 3 grid spacings | high |
| S25 | Open questions §8 | OQ | — | — | — |

---

## 10. Reproduction

- **Full pipeline** (repository root):
  ```sh
  sh sim/lab/b4s/run_all.sh                         # archived r0 run: unpinned threads, default paths
  VECLIB_MAXIMUM_THREADS=1 sh sim/lab/b4s/run_all.sh  # pinned
  ```
  - It builds `sim/lab/b4s/build/b4s_spectral` with `g++ -O2 -std=c++17 sim/lab/b4s/b4s_spectral.cpp -framework Accelerate` (or `-llapack -lblas` off macOS).
  - It runs every background, spectrum and control, writes the r0 data files in `data/lab/b4s/`, runs `python3 -I sim/lab/b4s/b4s_analyze.py data/lab/b4s <raw>`, and deletes the build directory.
  - Wall time: 11 min (archived r0 run, unpinned); 13 min (r2 pinned scratch run, machine shared with another run).
  - **With the default paths it overwrites the archived r0 data**; see Determinism below.
  - *r2 changes (finding B4S-R1-01):*
    - each background job's exit status is checked individually;
    - no binary call is masked by a pipeline;
    - `b4s_analyze.py --validate` checks the complete, unique, **hard-coded** pre-registered key set right after assembly, before the slow controls;
    - the full analyzer re-checks the key set, plus the expected C3/C4 lines, before writing anything.
  - *r3 changes (finding B4S-R2-01), in `b4s_analyze.py` only:*
    - every data file must have exactly the hard-coded column header;
    - every C3/C4 line must carry its complete pre-registered setting (C3: $h$, $r_{\max}$, $N$, $l$; C4: model, $\omega$, $l$, $h$, $r_{\max}$, $N$, seed, $T$, $dt$), with finite numbers;
    - the B2 reference file must have the columns used;
    - both outputs are assembled in memory and published only afterwards (temporary files renamed into place). Any validation or assembly failure exits 2 without creating `verdicts.csv`, `controls.txt` or a temporary file.

    Pre-existing files in the output directory are not deleted. With the default output directory, a failed rerun therefore leaves the archived files in place. Any failure exits non-zero. The optional overrides `B4S_OUT`, `B4S_BUILD` and `B4S_OMEGAS` exist for scratch reproduction and negative controls. Any frequency set other than the pre-registered one is rejected by the analyzer. The analyzer now writes `verdicts.csv` with LF line endings; the csv default is CRLF, and the archived file has LF.
- **Scratch reproduction without touching the archive (as run in r2):**
  ```sh
  VECLIB_MAXIMUM_THREADS=1 B4S_OUT=sim/lab/b4s/scratch_full_out B4S_BUILD=sim/lab/b4s/scratch_full_build sh sim/lab/b4s/run_all.sh
  ```
- **r1 checks** (review findings B4S-01, -02, -05):
  ```sh
  sh sim/lab/b4s/run_r1_checks.sh
  ```
  - It writes only `data/lab/b4s/r1_checks.txt`, with LAPACK threads pinned to 1. Wall time: about 40 s. It does not touch the r0 files.
  - It **overwrites** the archived `r1_checks.txt`, and the rounding-level columns of its `d5` section are not bit-reproducible (§5.2, r2).
- **r2/r3 revision checks** (review findings B4S-R1-01, -02, -03; extended in r3 for B4S-R2-01, -04, -05):
  ```sh
  sh sim/lab/b4s/run_r2_checks.sh
  ```
  - It writes only `data/lab/b4s/r2_checks.txt`, with threads pinned. Wall time: 53 s in r3 on an unloaded machine; about 4.5 min in r2 under load. Contents:
    - the fixed-wall continuation at the 20 D5 settings, with r3 regression bounds (sanity bounds set in r3, not part of the pre-registered rule): 20 rows, $S_{\rm dir}<0$, slope agreement $\le10^{-6}$, $X_1^{\rm fw}$ residuals $\le10^{-5}$, fixed-wall Newton residual $\le10^{-10}$. The run maxima are printed;
    - the analyzer gate: archived inputs (positive, with byte identity of both outputs), `--validate`, and **17 corruption cases**. Seven are from r2. Ten are new in r3, including the r2 reviewer's two cases (M-FLS C4 $T,dt$ altered; `zero2_abs` removed), a renamed column, a truncated row, altered KG C4 $dt$, a wrong C3 $N$, a non-finite C3 value and an assembly failure induced through a corrupted copy of the B2 file (`B4S_B2REF`, a test-only override);
    - the `run_all.sh` job-failure injection;
    - the C4 masking control (12-pair grid, plus the r2 reviewer's out-of-grid case).
  - *r3:* every check has a stated expected outcome (exit status and whether outputs were published, with no temporary file left). Each prints `CHECK OK` or `CHECK FAIL`. The file ends with `SUMMARY: N checks, F failed`, and the script exits 1 if $F>0$.
    - r3 run: `SUMMARY: 24 checks, 0 failed`, exit 0.
    - Meta-test: a scratch copy with one deliberately wrong expectation and a shortened fixed-wall loop exited 1, with `SUMMARY: 24 checks, 2 failed`. The copy was deleted afterwards.
  - Archived files are read but never modified. Corrupted copies live in `sim/lab/b4s/build_r2`, which is deleted at the end.
  - The r3 rerun regenerated `r2_checks.txt`. Its fixed-wall section differs from the r2 version in rounding-level columns of 3 of 20 rows; its masking table is identical (§14).
- **Pipeline-level negative control (r2; run once, not part of a script):**
  ```sh
  VECLIB_MAXIMUM_THREADS=1 B4S_OMEGAS="0.90" B4S_OUT=sim/lab/b4s/scratch_neg_out B4S_BUILD=sim/lab/b4s/scratch_neg_build sh sim/lab/b4s/run_all.sh
  ```
  Result: exit 2 after 767 s, at the post-assembly validation, with nothing written by the analyzer.
- **Individual modes:**
  - `b4s_spectral bg ω h r_max`
  - `b4s_spectral spec ω l h r_max [header] [topfile]`
  - `b4s_spectral c3 h r_max`
  - `b4s_spectral c4 {mfls|kg} ω l h r_max T dt seed [tsfile]`
  - `b4s_spectral d5 ω h r_max [header]` (r1: discrete solvability scalar vs $dQ/d\omega$ and vs the large-box approximation)
  - `b4s_spectral mode ω l h r_max μ_target [header]` (r1: eigenvalue nearest $i\mu_{\rm target}$, field weights, localization, energy sign)
  - `b4s_spectral fw ω h r_max [header]` (r2: fixed-wall discrete continuation, D5c)
  - r1 changed `b4s_spectral.cpp` only by adding the `d5` and `mode` code paths, extending the usage string, and deleting a stale comment in C4. (The comment described a 3-point smoothing that was never applied; the data are unsmoothed Gaussian.)
  - r2 changed it only by adding the `fw` code path (new functions `bg_residual_wall`, `newton_wall`, `Qdisc`, `run_fw`) and extending the usage string. Existing code paths are untouched.
  - Check: the r2 pinned scratch rerun of `run_all.sh` reproduced every verdict-relevant and physics-level quantity compared (§13). The pinned `spec` fields of `r1_checks.txt` §B4S-02 also reproduced.
- **Toolchain:**
  - Apple clang 21.0.0 (clang-2100.3.34.2), target arm64-apple-darwin25.6.0;
  - LAPACK from the macOS Accelerate framework (system);
  - Python 3.14.8 (stdlib only; numpy not used);
  - macOS Darwin 25.6.0.
- **Determinism.** The program uses fixed seeds and no randomness in its solvers. It is **not bit-reproducible** in rounding-level quantities across execution contexts.
  - Rounding-level eigenvalue real parts ($10^{-14}$–$10^{-7}$) changed between the archived 4-job parallel run (unpinned) and serial re-runs on the same machine (§5.2). Physics-level quantities were unchanged.
  - With `VECLIB_MAXIMUM_THREADS=1`, the nine compared `spec` fields at two settings were identical serially and concurrently (r1). Pinning does **not** make every rounding-level column reproducible (r2, §5.2).
  - The archived r0 data were produced unpinned and are kept as archived. A rerun can differ from the archive in rounding-level digits, and could therefore differ in individual strict-reading verdicts (INCONCLUSIVE ↔ NO RESOLVED), but not in threshold-level conclusions. The r2 pinned scratch rerun did not differ in any verdict (§13).
  - The archive was **not** regenerated in r1 or r2, because that would replace archived binding verdicts after the data had been seen.
- **Repository checks (r3).** Run in the r3 session on the workspace snapshot with the r3 changes applied; results are in §14 (r2 results in §13). The snapshot is not a git checkout, so there is no head SHA. The checks must be re-run on the PR head commit before merge. The binaries built by `make` were deleted afterwards.
- **Files (15):**
  - `research/track-b/B4s-linear-spectral/REPORT.md`
  - `sim/lab/b4s/{b4s_spectral.cpp, b4s_analyze.py, run_all.sh, run_r1_checks.sh, run_r2_checks.sh}`
  - `data/lab/b4s/{spectrum_summary.csv, spectrum_supplementary_h005.csv, top_eigenvalues.csv, background.csv, verdicts.csv, controls.txt, c4_timeseries_w0474_l0_seed1.csv, r1_checks.txt, r2_checks.txt}`

---

## 11. References

"Retrieved" refers to the author's own retrievals.
- **r0 (2026-12-03):** arXiv:1805.11929 and the arXiv:2503.04657 abstract page were retrieved.
- **r1 (2026-12-03):** arXiv:1805.11929 was retrieved again (abstract page and ar5iv full text), and the S23 reading was reconfirmed from §II and Figs. 2–3: the stability statement rests on $E$ vs $mQ$ and on the branch structure, with no linear spectrum or time evolution.
- **r2 (2026-12-04, this session):**
  - Retrieved: the arXiv abstract pages of 1805.11929 (title, authors, PRD 98, 045018 (2018); the abstract states classical stability "for all range of values of angular frequency" without giving the method) and of 2503.04657v2 (title, authors; v1 submitted 6 March 2025, v2 19 March 2025; the abstract concerns superradiance and scattering of FLS solitons). The §II/Figs. 2–3 reading of S23 rests on the r1 full-text retrieval; the full text was not re-read in r2.
  - Attempted without success: the Springer record of Vakhitov–Kolokolov (login redirect), the radiophysics.unn.ru abstract and NIST DLMF §14.30 (proxy refused), and ScienceDirect for GSS and for Kapitula et al. (HTTP 403).

- **r3 (2026-12-04, this session):**
  - Retrieved: the arXiv abstract page of 1805.11929. It confirms the title, authors, *Phys. Rev. D* **98**, 045018 (2018), and the abstract's statement that the hairy Q-balls are classically stable "for all range of values of angular frequency". The full text was not re-read in r3.
  - Attempted without success (proxy refused): radiophysics.unn.ru, for the Vakhitov–Kolokolov abstract, and NIST DLMF §14.30.
  - The r2 review record states that the reviewer retrieved the VK journal abstract, the GSS paper (Theorem 2), DLMF 14.30.8/14.30.11 and the full LPS text. Those retrievals are the reviewer's, not mine, and do not change the "Retrieved?" column below.

No new references were added in r1, r2 or r3. The scale-invariance and fixed-wall arguments of D5 are derived here from the field equations and the discrete equations, and do not rely on a citation.

**Review records (provenance, r2, finding B4S-R1-05).** Statements attributed to "the reviewer" or to the review records come from the lab pipeline's review files, not from the repository.
- The r0 review is not available in the r2 workspace.
- The r1 review is `.lab/REVIEW.json` of the r2 workspace. It is not part of the repository or of this patch.
- These attributions are given for traceability only and carry no evidential weight: every numerical claim in this report rests on the commands listed here. Where a reviewer's number is quoted (e.g. $-321.9945598$, $4.24\times10^{-8}$, $0.03921$), it is labelled as theirs.

| Reference | Identifier | Used for | Retrieved? |
|---|---|---|---|
| Source report: `docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md` §3.1–3.3 | repository | model (M1–M2) | yes (read in workspace, r0) |
| B2 report: `research/track-b/B2_MFLS_BRANCH_CRITERIA.md` §1–2, §4 (D6), §5, §7, §10; `data/lab/b2_refine.csv` | repository | restated model, charge convention, measured slope signs, B2's statement of the VK criterion, open questions | yes (read in workspace; B2's VK passages re-read in r2) |
| V. Loiko, I. Perapechka, Ya. Shnir, "Q-balls without a potential", *Phys. Rev. D* **98**, 045018 (2018) | arXiv:1805.11929 | S23: their stability statement is energetic (E vs mQ, Figs. 2–3); no perturbation spectrum or time evolution | **yes** (abstract page r0, r1, r2, r3; ar5iv full text r1) |
| G.-D. Zhang, C.-H. Li, Q.-X. Xie, S.-Y. Zhou, "Superradiance of Friedberg-Lee-Sirlin Solitons" (2025) | arXiv:2503.04657 (v2) | context only: per the abstract, perturbations of FLS solitons studied for scattering/superradiance; not relied on | **yes, abstract page only** (r0, r2) |
| T. Kapitula, P. G. Kevrekidis, B. Sandstede, "Counting eigenvalues via the Krein signature in infinite-dimensional Hamiltonian systems", *Physica D* **195**, 263–282 (2004) | doi:10.1016/j.physd.2004.03.018 | context for OQ 5 only; not relied on | **no** (HTTP 403, r0 and r2) |
| N. G. Vakhitov, A. A. Kolokolov, *Radiophys. Quantum Electron.* **16**, 783–789 (1973) | doi:10.1007/BF01031343 | attribution of the slope criterion **as stated by B2**; its slope equation is not checked here | **no** (login redirect / proxy refused, r2) |
| M. Grillakis, J. Shatah, W. Strauss, *J. Funct. Anal.* **74**, 160–197 (1987) | doi:10.1016/0022-1236(87)90044-9 | orbital-stability framework mentioned in §7/OQ 2 (via B2) | **no** (HTTP 403, r2) |
| NIST Digital Library of Mathematical Functions, §14.30 (spherical harmonics) | dlmf.nist.gov/14.30 | defining eigen-property of $Y_{lm}$ (D4) | **no** (proxy refused, r1 and r2) |
| LAPACK routines `dgeev`, `dsyev`, `zgesv`, `dgesv` (Apple Accelerate implementation) | software | eigen/linear solves | n/a (software used, not cited for content) |

---

## 12. Revision r1 — response to the r0 cross-provider review

| Finding | Severity | Disposition | Where |
|---|---|---|---|
| **B4S-01** D5 conflated the formal continuum calculation with the discrete Dirichlet-box operator; on the box, the solvability scalar is not $dQ/d\omega$ | major | **Accepted and fixed.** I reproduced the reviewer's numbers independently. Example: $S_{\rm dir}=-1480.36$ vs $dQ/d\omega=-1170.19$ at $(\omega,r_{\max})=(0.30,40)$; the full set is in `r1_checks.txt`. D5 is split into D5a (formal; premise: $W$ part of $X_1$ in $\dot H^1$, since $\partial_\omega\sigma_0\notin L^2(\mathbb R^3)$) and D5b (box: $S_{\rm dir}=\partial_\omega Q|_{\sigma(r_{\max})}=Q'/(1+\omega C'/r_{\max})$, derived from scale invariance and confirmed to $\le2.7\times10^{-7}$ at 20 settings). The discrete Jordan block still has length exactly 2 at every sampled setting ($S_{\rm dir}<0$, 1-dim kernel). The "consequence" paragraph and §6 are re-worded. The r0 claim is withdrawn | §2.6, §6, §8 OQ 5, §9 S6–S6c |
| **B4S-02** Stale determinism comment in `run_all.sh`; thread pinning restores reproducibility; strict-reading clause structurally biased | minor | **Accepted.** The comment is corrected. I confirmed independently that `VECLIB_MAXIMUM_THREADS=1` makes serial and concurrent runs bit-identical, and `run_r1_checks.sh` pins threads. The archived r0 data and binding verdicts are **not** regenerated or re-read, as the reviewer requested. A note on the bias is added after §1.1, which itself is unchanged | `run_all.sh` header, §1.1 note, §5.2, §10, S26 |
| **B4S-03** (a) floor range; (b) C4 1.4e-14 vs table 2.7e-14; (c) source line numbers; (d) $O(h^{5/2})$ interior residual; (e) analyzer usage docstring and stale C++ comment | minor | **All fixed.** (a) $1.2\times10^{-14}$–$1.7\times10^{-13}$, checked against the CSV. (b) Cross-reference added. (c) Euler–Lagrange equations at lines 95–101, radial equations at 127–130, Lagrangian at 69–76. (d) The measured rate is now stated as $h^{5/2}$, with pointwise $O(h^4)$ truncation kept separate. (e) Docstring now gives `<out_dir> <raw_controls>`; the smoothing comment is removed (the data were never smoothed) | §2.1, §2.6, §4, §5.2, §5.3, §9 S1, `b4s_analyze.py`, `b4s_spectral.cpp` |
| **B4S-04** Mandatory repository checks not run | minor | **Run in r1.** All three exit 0 on the workspace snapshot (summaries in §10). They must still be re-run on the PR head commit, which does not exist in this snapshot | §10 |
| **B4S-05** C3 tests only $G=0$; the $\omega=0.90$ mode near $0.043i$ is embedded in the massless $W$ continuum | suggestion | **Accepted.** The box-level facts were reproduced independently with a new `mode` diagnostic: $W$ weight $13\%\to27\%$ and hybridization at $r_{\max}=80$, with positive energy form. The r0 label "internal mode on the imaginary axis" is replaced by HYP S28 (quasinormal resonance in infinite volume). The C3 scope limitation ($G=0$, one field, as specified by the task) is stated below. The reviewer's own $G\neq0$ positive control (1-node excited state) is the reviewer's evidence and is not claimed here | §5.3, §8 OQ 6, §9 S27–S28 |

**What r1 does not change.** It leaves untouched the pre-registered rule, the 48 + 12 archived spectra, the binding verdicts (all 12 INCONCLUSIVE), the tolerance-only reading (all 12 NO RESOLVED GROWING MODE, non-binding), the C1–C4 results and the N3 scope sentence. No cell meets GROWING.

**C3 scope (r1 sentence, finding B4S-05).** C3, as specified by the task, exercises the pipeline only with $G=0$ and a single field. On its own it does not test the sign or size of the gyroscopic term or of the $U$–$W$ coupling, and it does not show that a $G\neq0$ instability would be detected. In this report those aspects rest on D1–D4 (re-derived by the reviewer), C1 and C2. The reviewer's independent nonlinear and $G\neq0$ checks are reported in the review, not here.

---

## 13. Revision r2 — response to the r1 cross-provider review

The r1 review (verdict *revise*) reproduced all 12 binding verdicts and all three repository checks. It raised three major and two minor findings. Every finding is accepted. The archived r0 data files, `r1_checks.txt`, the pre-registered rule, the thresholds and the binding verdicts are **unchanged**.

| Finding | Severity | Disposition | Where |
|---|---|---|---|
| **B4S-R1-01** The pipeline can exit 0 with incomplete coverage: bare `wait`; analyzer cells derived from rows present | major | **Accepted and fixed.** See (a)–(e) below the table | `run_all.sh`, `b4s_analyze.py`, `run_r1_checks.sh`, `r2_checks.txt` §B4S-R1-01, §10 |
| **B4S-R1-02** The exact fixed-wall slope and the large-box scaling approximation were conflated; the discrete turning-point inference rested on the approximation | major | **Accepted and fixed.** See (f)–(i) below the table | §2.6 D5c, §6, §8 OQ 5/10, §9 S6b–S6f, `r2_checks.txt` §B4S-R1-02 |
| **B4S-R1-03** A total-norm fit supplies no upper bound on growth rates without an excitation lower bound | major | **Accepted.** See (j)–(k) below the table | §5.3 C4, headline, §4 X3, §8 OQ 9, §9 S20/S20b |
| **B4S-R1-04** Several statements exceeded their proofs or tests: D3 for operators; §7 nonlinear inference; threading comparison | minor | **Accepted.** See (l)–(n) below the table | §2.4, §7, §5.2, §9 S4/S26, §10 |
| **B4S-R1-05** VK attribution; Zhang retrieval session; review-record provenance | minor | **Accepted.** See (o)–(r) below the table | §6, §11 |

**B4S-R1-01 (pipeline completeness).**
- (a) `run_all.sh` waits on each background job's PID and exits 1 if any fails. No binary call is masked by a pipeline.
- (b) `b4s_analyze.py` checks a **hard-coded** pre-registered key set, not one derived from the rows present:
  - 48 spectrum keys, 12 supplementary keys, 22 background keys and 480 top-eigenvalue keys, each exactly once, with no extras;
  - finite values in the verdict columns;
  - the 6 expected C3 lines and 6 expected C4 lines.

  It exits 2 before writing anything if a check fails. A `--validate` mode is called right after assembly, before the slow controls.
- (c) Negative controls (`r2_checks.txt`):
  - the reviewer's control (all $\omega=0.300$ rows removed) → exit 2;
  - one duplicated row → exit 2;
  - one supplementary, background or top-eigenvalue row removed → exit 2 each;
  - a missing C4 line → exit 2;
  - `--validate` on the reviewer's input → exit 2;
  - `run_all.sh` with an injected job failure → exit 1, with "1 background job(s) failed" and nothing assembled;
  - `run_all.sh` with only $\omega=0.90$ → exit 2 at the post-assembly validation (§10 command).
- (d) Positive controls:
  - on the archived inputs (raw C3/C4 block re-extracted from the archived `controls.txt`), the revised analyzer exits 0 and reproduces `verdicts.csv` and `controls.txt` byte-for-byte. This needed one formatting fix: LF line endings in `verdicts.csv`.
  - A complete pinned run of the revised `run_all.sh` into a scratch directory exited 0 in 789 s. It reproduced:
    - all 12 binding verdicts, all tolerance-only readings and all strict-increase flags;
    - $\max\mathrm{Re}\,\lambda=1.321\times10^{-7}$ in the verdict settings (archive identical); the supplementary maximum $3.611\times10^{-7}$ (archive $3.622\times10^{-7}$; the r1 review record reports $3.610958\times10^{-7}$);
    - C1 maximum $1.834\times10^{-12}$, the C3 relative errors (identical) and the C4 seed-1 trajectory (byte-identical);
    - identical `minK`, `third_abs`, `bg_Q`, `bg_C` and `n_neg_K_below_m1e-8` in all 60 rows.

    Rounding-level differences: `max_re` string-identical in 36 of 48 rows; the strict-sign count `n_neg_K` differed in 2 rows (the $K_0$ kernel eigenvalue's rounding sign); the spectral $\max\mathrm{Re}$ quoted inside one C4 line differed. The scratch output was deleted, and the archive was not replaced.
- (e) `run_r1_checks.sh` had the same bare-`wait` pattern; it now checks PIDs as well. A pinned rerun did **not** reproduce `r1_checks.txt` byte-for-byte: 6 `d5` lines differed in rounding-level columns (§5.2). The archived file was restored, and the script's comment now says this.

**B4S-R1-02 (D5).**
- (f) New D5c: the exact identity $S_{\rm dir}=dQ_{\rm disc}/d\omega$ along the discrete fixed-wall family. It holds because the linear-exterior ghosts coincide with an odd reflection about the wall value, so the fixed-wall family's Jacobian is exactly the $(U,W)$ block of the Dirichlet $K_0$.
- (g) Checked by an independent fixed-wall Newton continuation at all 20 settings: $\le2.3\times10^{-8}$ ($\delta=10^{-5}$), with Dirichlet residual of $X_1^{\rm fw}$ $\le1.7\times10^{-7}$. This agrees with the reviewer's single-setting $-321.9945598$.
- (h) The scaling formula is now the continuum-box expression with the box-radius derivatives $Q_L,C_L$, as the reviewer derived it. $Q'/(1+\omega C'/R)$ is labelled a large-box approximation. Measured $|dQ/dR|\le2\times10^{-8}$ and $|dC/dR|\le1.8\times10^{-9}$ change it by $\le1.6\times10^{-9}$.
- (i) The turning-point paragraph now locates multiplicity changes only via D5c; the approximation is not used to locate zeros. The length-2 Jordan result is stated as a DERIVATION for the exactly converged discrete problem, with residuals as numerical evidence (S6f).

**B4S-R1-03 (C4).**
- (j) C4 is now a finite-time consistency check for the sampled initial data, and $1/T$ is a nominal sensitivity scale conditional on excitation. The "bounds rates above $1/T$" claim is withdrawn.
- (k) The reviewer's masking control is reproduced and extended over $(\gamma,\varepsilon)$ in `r2_checks.txt`. The trajectory, fits and spectral verdicts are kept.

**B4S-R1-04 (scope of statements).**
- (l) D3's determinant proof is limited to finite matrices.
- (m) §7 no longer infers nonlinear instability.
- (n) The pinned-thread comparison is described by the settings and fields actually compared (two settings, first nine CSV fields), and the r2 non-reproducibility of rounding-level columns is reported.

**B4S-R1-05 (references and provenance).**
- (o) §6 attributes the comparison to B2's measured slope signs and to the criterion as B2 states it, and records that VK was not retrieved.
- (p) Zhang et al. (arXiv:2503.04657v2) abstract page re-retrieved in r2; retrieval sessions are listed per reference.
- (q) Review-record provenance is stated (§11): the records are outside the repository; reviewer attributions are for traceability only.
- (r) VK, GSS, Kapitula et al. and DLMF retrieval was attempted again and failed (login redirect, proxy refusal, HTTP 403). They remain unverified.

**What r2 does not change.** It leaves untouched:
- the pre-registered rule and thresholds;
- the 48 + 12 archived spectra and every archived r0 data file;
- `r1_checks.txt` (restored after the r2 comparison);
- the binding verdicts (all 12 INCONCLUSIVE) and the tolerance-only reading (all 12 NO RESOLVED GROWING MODE, non-binding);
- C1–C3;
- the N3 scope sentence.

No cell meets GROWING.

**Repository checks (r2)** — on the workspace snapshot with r2 applied; no head SHA; must be re-run on the PR head:
- `make verify`: exit 0, `SUMMARY: 30 passed, 0 failed`.
- `make replay-check`: exit 0, `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`, `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`, and `--self-test-fail` exited 1 as required.
- `PATH=/opt/homebrew/bin:$PATH make stage0-verify`: exit 0, with `VERIFIED OK (optimize=0)` and `(optimize=1)`, 203 manifest entries and 18 committed CSVs, manifest sha256 `41af16aa…0a29991`. Both `NEGATIVE CONTROL PASS` lines appeared. The PATH prefix selects Python 3.14.8; the r1 review record notes that the default Python 3.9.6 cannot run the frozen verifier.
- Toolchain: Apple clang 21.0.0 (clang-2100.3.34.2), Python 3.14.8. The binaries built by `make` (`sim/verify_regressions`, `sim/replay_f1_h1_i1_fixed_tqli`) were deleted afterwards.

---

## 14. Revision r3 — response to the r2 cross-provider review

The r2 review (verdict *revise*) reproduced all 12 binding verdicts, the C1/C3/C4 results and all three repository checks. It raised two major and three minor findings. Every finding is accepted. The archived r0 data files, `r1_checks.txt`, the pre-registered rule, the thresholds and the binding verdicts are **unchanged**. `r2_checks.txt` was regenerated by the extended check script (see (e)).

| Finding | Severity | Disposition | Where |
|---|---|---|---|
| **B4S-R2-01** The analyzer accepted wrong control settings (C4 $T,dt$) and published `verdicts.csv` before failing on a missing column; the check script did not assert outcomes | major | **Accepted and fixed.** See (a)–(e) | `b4s_analyze.py`, `run_r2_checks.sh`, `r2_checks.txt`, §9 S30, §10 |
| **B4S-R2-02** The finite-matrix Jordan criterion was transferred to the continuum; the continuum multiplicity statement is not established | major | **Accepted.** See (f)–(h) | §2.6 (common algebra, D5a, consequence), headline 5, §6, §8 OQ 5, §9 S6/S6a/S6g |
| **B4S-R2-03** D7c and S10 extended the spectral conclusion to every branch member and every $l\ge1$ | minor | **Accepted.** See (i) | §2.8 D7c, §4 register, §7, §8 OQ 1, §9 S10 |
| **B4S-R2-04** C4 wording stronger than the total-norm fit supports; masking threshold read as a rule | minor | **Accepted.** See (j)–(k) | headline 4, §5.3 C4, §9 S20/S20b, `r2_checks.txt` §B4S-R1-03 |
| **B4S-R2-05** Residual maxima are run-specific; script header promised bit reproducibility from thread pinning | minor | **Accepted.** See (l)–(m) | §2.6 D5c numerics, headline 5, §9 S6e, `run_all.sh` and `run_r1_checks.sh` headers, `run_r2_checks.sh` header |

**B4S-R2-01 (analyzer and check script).**
- (a) *Schema.* Every data file must have exactly the hard-coded column header. A missing, extra, renamed or reordered column, or a row with the wrong field count, is rejected before any output is assembled. Every numeric column printed or used is checked for parseability. Columns legitimately `nan` for $l=2$ (the symmetry-mode residuals) must parse but may be `nan`.
- (b) *Complete control settings.* C3 lines are matched on $(h,r_{\max},N,l)$ with $N=r_{\max}/h-1$. C4 lines are matched on (model, $\omega$, $l$, $h$, $r_{\max}$, $N$, seed, $T$, $dt$) against the hard-coded pre-registered set, so the reviewer's $T=20$, $dt=0.1$ substitution is rejected. All values used must be finite. The B2 reference file must have the columns used.
- (c) *Atomic publication.* Both outputs are assembled completely in memory. Any exception during assembly exits 2. Both texts are then written to temporary files in the output directory and renamed into place. Failed runs create no `verdicts.csv`, `controls.txt` or temporary file; the assertions in (e) check this in every negative case. Pre-existing files are not deleted. *Residual limitation:* the two renames are sequential, so an operating-system failure between them could still leave one new file. This was not tested.
- (d) *Unchanged scientific content.* On the archived inputs the r3 analyzer reproduces `verdicts.csv` and `controls.txt` **byte-for-byte**. THR, TOL, SETTINGS and the strict/tolerance clause are unchanged.
  - A complete pinned run of `run_all.sh` with the r3 analyzer, into a scratch directory, exited 0 in 9 min 43 s (command below). It reproduced:
    - all 12 binding verdicts (INCONCLUSIVE) and all tolerance-only readings (NO RESOLVED GROWING MODE), with 0 mismatches in the six verdict-flag columns;
    - verdict-setting $\max\mathrm{Re}\,\lambda=1.320615\times10^{-7}$, identical to the archive;
    - `background.csv` and the C4 seed-1 trajectory, byte-identical;
    - identical `minK`, `third_abs`, `bg_Q`, `bg_C` and `n_neg_K_below_m1e-8` in all 60 rows;
    - the C3 lines and all six C4 fits.
  - Rounding-level differences: `max_re` was string-identical in 37 of 48 verdict rows and 11 of 12 supplementary rows (supplementary maximum $3.610958\times10^{-7}$ vs archived $3.621616\times10^{-7}$). `n_neg_K` (strict sign count) differed in 2 rows. The `spectral_maxRe_same_setting` value quoted inside 2 C4 lines differed.
  - The scratch output was deleted, and the archive was not replaced.
  ```sh
  VECLIB_MAXIMUM_THREADS=1 B4S_OUT=sim/lab/b4s/scr3/full_out B4S_BUILD=sim/lab/b4s/scr3/full_build sh sim/lab/b4s/run_all.sh
  ```
- (e) *Asserted checks.* `run_r2_checks.sh` now states an expected outcome for each check and prints `CHECK OK` or `CHECK FAIL`. It ends with `SUMMARY: N checks, F failed` and exits 1 if $F>0$.
  - It covers 17 corruption cases: 7 from r2 and 10 new, including both of the reviewer's cases. It also covers the positive cases with byte identity, the job-failure injection, and the fixed-wall and masking regressions. The fixed-wall regression bounds are sanity bounds introduced in r3, not pre-registered criteria.
  - r3 run: `SUMMARY: 24 checks, 0 failed`, exit 0, 53 s.
  - Meta-test (scratch copy, deleted): one deliberately wrong expectation plus a one-row fixed-wall loop gave `SUMMARY: 24 checks, 2 failed` and exit 1.

**B4S-R2-02 (continuum Jordan chain).**
- (f) The solvability equivalence and the "length 2 iff $S\neq0$" criterion are now stated for **finite symmetric matrices** only, where $\mathrm{range}\,K=(\ker K)^\perp$.
- (g) D5a is now a **formal projection**, $S^\infty=dQ/d\omega|_{\sigma(\infty)=1}$. It states the nonzero-tail premise $C'(\omega)\neq0$, measured as $dC/d\omega\in[-27.94,-5.01]$ at the 20 sampled settings. It records the reviewer's obstruction, which I checked against the companion form: in $\dot H^1\times L^2$ for $W$, the next chain vector needs velocity $X_1$, whose $W$ part is not in $L^2$ when $C'\neq0$, whatever $S^\infty$ is.
- (h) The r0–r2 continuum statement "the multiplicity changes where $dQ/d\omega|_{\sigma(\infty)=1}=0$" is withdrawn (§2.6, §6, S6a). The continuum chain and multiplicity are an open question (S6g, §8 OQ 5). The finite-matrix statements D5b/D5c and the discrete Jordan-length result are unchanged.

**B4S-R2-03 (D7 scope).**
- (i) The D7b quadratic-form calculation is retained as a conditional derivation. Its spectral conclusion (D7c, S10) is reported only at the four sampled $\omega$ and for $l=1,2$. Application to unsampled $\omega$ and to $l\ge3$ is listed as open (OQ 1).

**B4S-R2-04 (C4 wording).**
- (j) "Linear in $t$, not exponential" is replaced throughout by "consistent with dominant linear-in-time growth".
  - [NUM] The two norm ratios and the fitted slopes are numerical observations.
  - [DER] That the ratios distinguish the series from a single pure exponential, and that a total-norm fit cannot exclude weak growing components, are derivations.
- (k) The masking statement is limited to the 12 tested pairs. The reviewer's out-of-grid case $(\gamma,\varepsilon)=(10^{-3},10^3)$ is reproduced as an extra line: slope change $2.726\times10^{-4}$, equal to the review's value. The 12-pair table is identical to the r2 archive.

**B4S-R2-05 (run-specific maxima; reproducibility wording).**
- (l) The fixed-wall residual and agreement figures are now given as run maxima, with the run named, and bounds are rounded outward.
  - r2 printed "$\le2.3\times10^{-8}$", "$\le3.9\times10^{-7}$" and "$\le1.7\times10^{-7}$". These **truncated** the measured maxima ($2.343\times10^{-8}$, $3.924\times10^{-7}$, $1.712\times10^{-7}$), so they were not bounds. r3 states $\le2.4\times10^{-8}$, $\le4\times10^{-7}$ and $\le1.8\times10^{-7}$.
  - The last-$W$-row maximum is $4.737\times10^{-8}$ in the r2 and r3 runs, and $8.882\times10^{-8}$ in the reviewer's run.
  - The r3 rerun differs from the r2 `r2_checks.txt` in rounding-level columns of 3 of the 20 fixed-wall rows. The §13 figures are left as the r2 record; this section supersedes them.
- (m) The `run_all.sh` header no longer promises a bit-reproducible pinned run. It states that pinning reduces but does not remove rounding-level variation, and that verdict-relevant and physics-level quantities have been unchanged in every rerun so far. The `run_r1_checks.sh` and `run_r2_checks.sh` header comments are corrected likewise. These comment-only changes do not alter the scripts' behaviour.

**What r3 does not change.** It leaves untouched:
- the pre-registered rule and thresholds;
- `b4s_spectral.cpp`;
- the 48 + 12 archived spectra and every archived r0 data file;
- `r1_checks.txt`;
- the binding verdicts (all 12 INCONCLUSIVE) and the tolerance-only reading (all 12 NO RESOLVED GROWING MODE, non-binding);
- C1–C4 numbers;
- the N3 scope sentence.

No cell meets GROWING.

**Repository checks (r3)** — on the workspace snapshot with r3 applied. The snapshot is not a git checkout, so there is no head SHA; the checks must be re-run on the PR head:
- `make verify`: exit 0, `SUMMARY: 30 passed, 0 failed`.
- `make replay-check`: exit 0, `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`, `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`, and `--self-test-fail` exited 1 as required.
- `PATH=/opt/homebrew/bin:$PATH make stage0-verify`: exit 0, with `VERIFIED OK (optimize=0)` and `(optimize=1)`, 203 manifest entries and 18 committed CSVs, manifest sha256 `41af16aa…0a29991`. Both `NEGATIVE CONTROL PASS` lines appeared.
- Toolchain: Apple clang 21.0.0 (clang-2100.3.34.2), Python 3.14.8 (`/opt/homebrew/bin/python3`). The binaries built by `make` were deleted afterwards. The sandbox printed `xcrun` cache-file warnings during compilation; they did not affect exit codes.
