# B4k step 5 — Dirichlet-box to continuum transfer of the $l=0$ negative index and kernel (OQ-1), and what the certified box counts supply for (A2) and (A4)

> **Track:** B · **Task:** B4k step 5 (`repo-m3t`) · **Author:** Claude (Opus 5.5), research-author role · **Date:** 2026-12-12 · **Review status:** unreviewed; same-provider review planned, cross-provider review needed before any headline use.
> **Preregistration:** `PREREG_STEP5.md`, SHA-256 `2404ca47c6c7ae1b8c2190000e3ec4a0988d91892fce2b5550a7cd258926de88` (`PREREG_STEP5.sha256.txt`, recorded 2026-12-12T11:19:16Z before any step-5 computation). The run script re-checked it: UNCHANGED.
> **Nature:** a derivation plus one preregistered small numerical case. No physical axiom, field or coupling is introduced. No earlier B4k file, register, technical report or frozen file is edited.

Labels: **[EST]** ESTABLISHED · **[MA]** MODEL_ASSUMPTION · **[DER]** DERIVATION · **[CC]** CONDITIONAL_CONSTRUCTION · **[NUM]** NUMERICAL_OBSERVATION · **[HYP]** HYPOTHESIS · **[OQ]** OPEN_QUESTION.

**Standing N3 scope.** *Every statement concerns only the $l=0$ (radial) linearization of the M-FLS model (massless real $\sigma$, $\sigma(\infty)=1$, complex $\psi$, flat $\mathbb R^{1,3}$) about the nodeless radial background $\psi=f(r)e^{-i\omega t}$, $0<\omega<1$, in the space $\mathbf X_{\rm pos,rad}=H^1_{\rm rad}\times H^1_{\rm rad}\times\dot H^1_{\rm rad}$ of step 4, or the named finite matrices. It is a statement about a quadratic form (linear spectral data). Nothing is asserted about $l\ge1$, nonlinear, orbital or asymptotic stability, other models, or the foundational Dynamic-Space Hypothesis.*

## Headline
1. **Q1: ONE-SIDED-DERIVED.** For the continuum Dirichlet-ball forms $K_R$, $R\mapsto n^-(K_R)$ is nondecreasing, bounded by $n^-(K|\mathbf X_{\rm pos,rad})<\infty$, and **equal to it for all $R\ge R_*$** (§3.1–3.2) [DER]. $R_*$ is not quantified. The finite-difference count transfers in **no** direction by a derived argument. Even a variational (conforming Galerkin) discretization would transfer only the lower bound $n^-\ge n(\text{matrix})$ (§3.4).
2. **Q2 (A4): REDUCED-TO-STATED-CONDITION.**
   - $n^-(K|\mathbf X_{\rm pos,rad})\ge1$ is **derived unconditionally** from the test direction $(f,0,-\varepsilon f)$ (§3.3a) [DER]. Under (A1) and $dQ/d\omega|_{\sigma(\infty)=1}<0$ it also follows from the $\omega$-derivative of the background (§3.3b).
   - So the certified box counts supply only the $\ge$ side, which is now redundant. **The upper bound $n^-\le1$ is the irreducible assumed content of (A4) relative to any Dirichlet-box evidence.**
   - A sufficient condition for the upper bound is a Dirichlet–Neumann/Robin bracketing: a count on a ball with a Robin term in $w$, plus an exterior positivity inequality (§3.5) [DER of the implication; CC for its use].
3. **Q3 (A2): REDUCED-TO-STATED-CONDITION.**
   - The $\psi_2$ channel is settled: $L_\omega\ge0$ with $\ker L_\omega=\mathrm{span} f$ [DER]. So (A2) is equivalent to $\ker K_{UW}=\{0\}$ in $H^1\times\dot H^1$, which includes the absence of a zero-energy $1/r$-tail solution at the massless threshold.
   - The Dirichlet boxes are **blind to the kernel**: $\dim\ker K_R^{V}=0$ for every $R$ while $\dim\ker K^V=1$ [DER].
   - The same Robin bracketing gives the sufficient condition $n^{\le0}(q^{UW}_{{\rm Rob},\theta,R})\le1$, which yields (A2) and $n^-=1$ together.
4. **Q4 numerics: CONFIRMED** (all binding predictions pass).
   - The negative eigenvalue is $-0.11564551006$, the same at $r_{\max}=40,60,80$ to $6\times10^{-12}$.
   - The lowest positive W-channel eigenvalues scale as $(\pi/(R-a_{\rm eff}))^2$ with $a_{\rm eff}\approx4.9$–$5.0$. The ratio $\lambda_{W1}(40)/\lambda_{W1}(80)=4.567$.
   - There is no threshold-resonance signature. Residuals are $\le4.4\times10^{-13}$.
   - These are observations about the finite-difference matrices only. They decide none of Q1–Q3.

---

## 1. Question, success and failure conditions (fixed in the preregistration before computation)
These are Q1–Q4 and the verdict categories exactly as in `PREREG_STEP5.md` §§Q, V. Success means each verdict follows from a premise-explicit derivation and no step with a gap is labelled DER. Failure would be any stability claim, any claim that (A2)/(A3)/(A4) is proven, a changed preregistration, or numerics beyond the single case.

## 2. Setting [MA; step 4 §3, unchanged]
- $K=\begin{pmatrix}L_\omega&0&2\sqrt2\sigma_0f\\0&L_\omega&0\\2\sqrt2\sigma_0f&0&-\Delta+2f^2\end{pmatrix}$ with $L_\omega=-\Delta+\sigma_0^2-\omega^2$, acting on $X=(u,v,w)$.
- The background satisfies $L_\omega f=0$ and $-\Delta\sigma_0+2f^2\sigma_0=0$, with $\sigma_0\to1$, $f>0$ (nodeless) and $0<\omega<1$. These are consistent with $K\Phi=0$, $\Phi=(0,\sqrt2f,0)$.
- The quadratic form is $q(X)=\langle KX,X\rangle=\int|\nabla u|^2+(\sigma_0^2-\omega^2)u^2+|\nabla v|^2+(\sigma_0^2-\omega^2)v^2+|\nabla w|^2+2f^2w^2+4\sqrt2\sigma_0fuw\,d^3x$.
- Step-4 facts used (DER there, sketch level):
  - (S1) $q$ is bounded on $\mathbf X_{\rm pos,rad}$ (Hölder–Sobolev, §4.4).
  - (S2) its Riesz representative is coercive plus compact, so $n^-:=n^-(K|\mathbf X_{\rm pos,rad})<\infty$ and $\dim\ker<\infty$, and $q\ge\delta\|\cdot\|^2$ on the complement of the finite-dimensional spectral subspace for $(-\infty,0]$ (§4.4).
  - (S3) $f$ decays exponentially, $\sigma_0=1-C/r+O(e^{-cr})$ (§4.2).
- **Index of a form.** $n^-(q|V):=\sup\{\dim M: M\subset V,\ q<0\text{ on }M\setminus0\}$ and $n^{\le0}(q|V)$ is the same with $q\le0$. By (S2), $n^{\le0}=n^-+\dim\ker$ on $\mathbf X_{\rm pos,rad}$ (any $q\le0$ subspace injects into the $(-\infty,0]$ spectral subspace).
- **Block split [DER, by inspection].** $K=K_{UW}\oplus K_V$ with $K_V=L_\omega$ acting on $v$, since no entry couples $v$ to $(u,w)$. Hence $n^-(K)=n^-(K_{UW})+n^-(K_V)$ and $\dim\ker K=\dim\ker K_{UW}+\dim\ker K_V$ (the gyroscopic $G$ does not enter $K$).

## 3. Derivation

### 3.0 The $v$ channel [DER; premises: $f>0$ smooth with exponential decay (S3), $L_\omega f=0$]
- Ground-state substitution: for radial $g\in C_c^\infty$, $\int|\nabla(fg)|^2+(\sigma_0^2-\omega^2)f^2g^2=\int f^2|\nabla g|^2$. This is the integration by parts of $\int g^2f\,(-\Delta f+(\sigma_0^2-\omega^2)f)=0$.
- Density of $\{fg\}$ in $H^1_{\rm rad}$, plus continuity, gives $q_V\ge0$ on $H^1_{\rm rad}$.
- If $q_V(v)=0$ with $v\in H^1$, $v$ minimizes, so $L_\omega v=0$ weakly. Equality in the substitution identity forces $\nabla(v/f)=0$, hence $v=cf$.
- **Gap.** The density step for $\{fg\}$ and the regularity used in "equality forces $\nabla(v/f)=0$" are standard but only sketched here. Confidence medium-high.
- **Conclusion:** $n^-(K_V)=0$ and $\ker K_V=\mathrm{span}f$.
- The same identity applies verbatim to the $u$ channel *without* the coupling: $\langle L_\omega u,u\rangle\ge0$.

### 3.1 Domain monotonicity [DER]
Premises:
- (D1) $K_R$ is the form $q$ with the **continuum** background restricted to $B_R$, on $\mathbf X_R:=H^1_{0,\rm rad}(B_R)^3$ (Dirichlet on all three fields).
- (D2) Zero extension $E_R:\mathbf X_R\to\mathbf X_{\rm pos,rad}$ is an isometric embedding for the gradient seminorms. For $w$, $H^1_0(B_R)\subset\dot H^1$, because zero extension of an $H^1_0$ function is in $H^1(\mathbb R^3)$.
- (D3) $q(E_RX)=K_R(X)$, because $q$ is the integral of local densities, which vanish outside $B_R$. The coupling terms are bounded on $H^1\times H^1\times\dot H^1$ by (S1) (Hölder $\tfrac13+\tfrac12+\tfrac16=1$, $f\in L^3$; Sobolev $\dot H^1\hookrightarrow L^6$, standard, unverified).

Then, for $R<R'$, $E_R\mathbf X_R\subset E_{R'}\mathbf X_{R'}\subset\mathbf X_{\rm pos,rad}$. Any $q$-negative subspace of the smaller space is one of the larger. Hence
$$n^-(K_R)\le n^-(K_{R'})\le n^-,\qquad n^{\le0}(K_R)\le n^{\le0}(K_{R'})\le n^-+\dim\ker K .$$

### 3.2 Limit identity [DER; premises (S1), (S2), density of radial $C_c^\infty$ in $H^1_{\rm rad}$ (standard; radial mollifier and cutoff) and in $\dot H^1_{\rm rad}$ (true by the step-4 definition as a completion)]
- Let $M\subset\mathbf X_{\rm pos,rad}$ with $\dim M=m$ and $q<0$ on $M\setminus0$.
- Compactness of the unit sphere of $M$ gives $q\le-c\|x\|^2$ on $M$ for some $c>0$.
- Take a basis $e_i$ and compactly supported radial $e_i^\epsilon$ with $\|e_i-e_i^\epsilon\|<\epsilon$. Let $T:\sum\alpha_ie_i\mapsto\sum\alpha_ie_i^\epsilon$. Then $\|Tx-x\|\le C_M\epsilon\|x\|$.
- By (S1), $|q(Tx)-q(x)|\le\|q\|(2+C_M\epsilon)C_M\epsilon\|x\|^2$. So for small $\epsilon$, $T$ is injective and $q<0$ on $TM\setminus0$, and $TM$ is supported in some $B_R$.
- Hence $\sup_Rn^-(K_R)\ge m$. With §3.1 and $n^-<\infty$, the integer sequence is eventually constant:
$$\exists R_*:\quad n^-(K_R)=n^-(K|\mathbf X_{\rm pos,rad})\quad\forall R\ge R_* .$$
- **Not derived:** a value or bound for $R_*$. The argument is non-quantitative.
- So no finite $R$ is known at which the Dirichlet count equals the continuum count. A Dirichlet count at fixed $R$ is a **lower bound** only.

### 3.3 Lower bound $n^-\ge1$ [DER]
**(a) Unconditional.**
- Premises: $f>0$; $\sigma_0>0$; $f\in H^1$ with $f^3\in L^1$ (S3); $L_\omega f=0$.
- $\sigma_0>0$ is derived: at an interior minimum with $\sigma_0<0$, $-\Delta\sigma_0\le0$ but $-\Delta\sigma_0=-2f^2\sigma_0>0$, a contradiction. The strong maximum principle for $-\Delta+2f^2$ excludes an interior zero, given $\sigma_0\to1$.
- For $X_\varepsilon=(f,0,-\varepsilon f)\in\mathbf X_{\rm pos,rad}$:
  $$q(X_\varepsilon)=\underbrace{\langle L_\omega f,f\rangle}_{0}-4\sqrt2\,\varepsilon\!\int\!\sigma_0f^3\,d^3x+\varepsilon^2\!\int\!(|\nabla f|^2+2f^4)\,d^3x<0$$
  for $0<\varepsilon<4\sqrt2\int\sigma_0f^3/\int(|\nabla f|^2+2f^4)$.
- Hence $n^-(K_{UW})\ge1$, so $n^-\ge1$.
- The same direction with a cutoff, $(\chi_Rf,0,-\varepsilon\chi_Rf)$, gives $n^-(K_R)\ge1$ once $\int|\nabla\chi_R|^2f^2$ is small enough (IMS identity $\langle L_\omega\chi f,\chi f\rangle=\int|\nabla\chi|^2f^2$). Its threshold $R$ is not computed.

**(b) The $\omega$-derivative direction** (requested; premise (A1)).
- Differentiating the background equations gives, for $X_\omega=(\sqrt2\partial_\omega f,0,\partial_\omega\sigma_0)$, $KX_\omega=(2\sqrt2\omega f,0,0)$. This agrees with step 4, $X_1^\infty=-X_\omega$.
- So $q(X_\omega)=4\omega\int f\partial_\omega f=2\omega\,\mathcal N'(\omega)$, with $\mathcal N=\int f^2d^3x$.
- With $Q=2\omega\mathcal N$: $q(X_\omega)=dQ/d\omega|_{\sigma(\infty)=1}-2\mathcal N$.
- Hence $dQ/d\omega<0\Rightarrow q(X_\omega)<0\Rightarrow n^-\ge1$. ($X_\omega\in\mathbf X_{\rm pos}$ needs (A1). The $1/r$ tail of $\partial_\omega\sigma_0$ is in $\dot H^1$.)
- Route (a) needs neither (A1) nor a sign of $dQ/d\omega$, so it supersedes (b) for the bound.

**Consequence.** $n^-\ge1$ and $\dim\ker K\ge1$ (from $\Phi$) are both derived. Given §3.0, **(A4)'s $n^-=1$ is equivalent to $n^-(K_{UW})\le1$, and (A2) is equivalent to $\ker K_{UW}=\{0\}$.** Both are upper-type statements.

### 3.4 What the certified finite matrices can supply (A4 side, discretization and background gaps) [DER for each gap statement]
- **Which matrices.** The certified counts (B4K-12; step 1 exact inertia $n(K_{UW})=1$ at $(0.474,0.2,40)$) concern the exported finite-difference matrices and their exact-kernel targets. They do not concern $K_R$.
- **(G1) Non-variational discretization.**
  - The matrix is a 4th-order nodal finite-difference operator for $\rho=r\cdot(\text{field})$, with node-sampled potentials and an odd-reflection ghost at $r_{\max}$ (`sim/lab/b4s/b4s_spectral.cpp`, `buildD`, `build_mfls`).
  - It is not the Gram matrix $[q(\phi_i,\phi_j)]$ of $K_R$ on any identified subspace of $\mathbf X_R$. So neither the Ritz inequality nor Sylvester's law links its inertia to $n^-(K_R)$. Its eigenvalues are consistent $O(h^4)$ approximations, not one-sided bounds.
  - Conditional statement [CC]: *if* a conforming Galerkin Gram matrix $A_h$ on $V_h\subset\mathbf X_R$ were certified, Sylvester gives $n(A_h)=n^-(q|V_h)\le n^-(K_R)\le n^-$. This is the lower side only, and the mass matrix is irrelevant to it.
- **(G2) Box-solved versus continuum background.**
  - The matrix uses the background solved on the box: $f(r_{\max})=0$, and an exterior ghost for $r\sigma$ that is linear (slope 1, consistent with $\sigma=1-C/r$).
  - $K_R$ in (D1) uses the continuum background on $B_R$. The coefficient difference is $O(h^4)$ plus wall effects of order $e^{-\sqrt{1-\omega^2}\,r_{\max}}$ in $f$. It is not bounded rigorously here.
  - Inertia is stable only under a form perturbation smaller than the distance of the spectrum from $0$. In the $v$ channel that distance is $O(e^{-2\sqrt{1-\omega^2}R})$ on the continuum ball ($\lambda_1(K_R^V)>0$, exponentially small). So the floating sign of the phase-mode eigenvalue is meaningless: the numerics show it at $-4\times10^{-13}$, $-1.8\times10^{-13}$ and $-5\times10^{-14}$. This is why the certified pipeline used exact-kernel targets.
  - In the $UW$ block the distance is $\min(0.1156,\lambda_{W1})\sim(\pi/(R-a))^2$. That is finite at fixed $R$ but closes as $R\to\infty$.
- **(G3) Non-nested boxes.** The $r_{\max}=40$ matrix is not a principal submatrix of the $r_{\max}=80$ one: the last diagonal entry carries the reflection ghost, and the background is re-solved. Cauchy interlacing does not apply, so the matrix analogue of §3.1 is not derived. In this case it holds only numerically (P2-mono).
- **Conclusion.**
  - Under (G1)–(G3) as they stand, the certified count transfers to $n^-(K_R)$ and to $n^-$ in **no** direction by a derived argument.
  - Even with (G1) closed variationally and (G2) bounded, it would transfer only $n^-\ge1$. That is exactly the side §3.3a already derives analytically.
  - **The upper bound $n^-\le1$ is the irreducible assumed content of (A4) with respect to Dirichlet-box evidence of any resolution or size:** by §3.1–3.2 no finite Dirichlet ball bounds $n^-$ from above.

### 3.5 An upper bound by exterior positivity (bracketing) [DER of the implication; premises listed]
- **(E) Exterior positivity condition at $R$, parameter $\theta\in(0,1]$:** for all $r\ge R$, $\sigma_0(r)^2>\omega^2$ and
$$V_-(r):=\frac{f^2(6\sigma_0^2+2\omega^2)}{\sigma_0^2-\omega^2}\ \le\ \frac{\theta}{4r^2}.$$
- *Existence of such $R$* [DER from (S3)]: $V_-$ decays exponentially and $\sigma_0\to1>\omega$. $R_{\rm ext}(\theta)$ is not computed.
- **Exterior lower bound.** Pointwise AM–GM gives $4\sqrt2\sigma_0f|uw|\le(\sigma_0^2-\omega^2)u^2+\frac{8\sigma_0^2f^2}{\sigma_0^2-\omega^2}w^2$. So on $\{r>R\}$ the $UW$ density is at least $|\nabla w|^2-V_-w^2$.
- **Two 1-D inequalities** for radial $w$ decaying at infinity, proved by Cauchy–Schwarz from $w(r)=-\int_r^\infty w'$:
  $$\int_R^\infty r^2w'^2dr\ge\tfrac14\int_R^\infty w^2dr,\qquad \int_R^\infty r^2w'^2dr\ge R\,w(R)^2 .$$
  No boundary condition at $R$ is needed.
- Splitting $\int_{r>R}|\nabla w|^2=(1-\theta)\int+\theta\int$ gives $q_{\rm ext}\ge4\pi(1-\theta)R\,w(R)^2$ under (E), with $q_{\rm ext}-4\pi(1-\theta)Rw(R)^2>0$ for nonzero exterior data if the inequality in (E) is strict.
- **Bracketing.**
  - Restriction $X\mapsto(X|_{B_R},X|_{\rm ext})$ is injective, and $q$ is additive (local densities, no boundary terms).
  - Hence $q(X)\ge q^{UW}_{{\rm Rob},\theta,R}(X|_{B_R})+[\text{positive exterior remainder}]$, where $q^{UW}_{{\rm Rob},\theta,R}:=q^{UW}$ on $H^1(B_R)^2$ (no boundary condition) $+\,4\pi(1-\theta)R\,w(R)^2$.
  - Projecting a $q\le0$ subspace onto the interior component is injective. The exterior part is positive, so the interior part is $\le0$ there. This gives
$$n^{-}(K_{UW})+\dim\ker K_{UW}\ \le\ n^{\le0}\big(q^{UW}_{{\rm Rob},\theta,R}\big)\qquad(R\ge R_{\rm ext}(\theta)).$$
- **Corollary [CC].** If for some $\theta$ and some $R\ge R_{\rm ext}(\theta)$ the bounded-domain condition
  $$\textbf{(C}_{\rm Rob}\textbf{)}\quad n^{\le0}\big(q^{UW}_{{\rm Rob},\theta,R}\big)\le1$$
  holds, then by §3.3a $n^-(K_{UW})=1$ and $\ker K_{UW}=\{0\}$. With §3.0 this gives **$n^-(K|\mathbf X_{\rm pos,rad})=1$ and (A2) $\ker K=\mathrm{span}\,\Phi$.**
- **Status of (C$_{\rm Rob}$): not evaluated.**
  - Rigorous evaluation needs (i) rigorous enclosures of the continuum profile to fix $R_{\rm ext}$, and (ii) a *lower-bound* eigenvalue method (e.g. Lehmann–Goerisch/Temple type; literature not retrieved) on the Robin ball.
  - The present finite-difference matrices are Dirichlet and non-variational, so they do not evaluate it.
- **Why Robin and not Neumann [HYP].**
  - With $\theta=1$ (plain Neumann in $w$), the near-constant $w$ mode costs only $\approx\int2f^2$ spread over the ball. Through the $u$ coupling it can add a nonpositive direction that the continuum does not have (the "$\sigma(\infty)$-charge" direction). Neumann bracketing may therefore be lossy by one.
  - The Robin term $(1-\theta)R\,w(R)^2$ is the exterior energy of the matched $c/r$ tail and removes that loss for small $\theta$. Whether $(C_{\rm Rob})$ actually holds is **OPEN**.

### 3.6 The kernel and (A2), including the threshold [DER unless marked]
- **Dirichlet boxes are blind to $\ker$.** By §3.0 and the strict Dirichlet comparison, $\lambda_1(K^V_R)>0$ for every $R$: equality would make $v=cf\in H^1_0(B_R)$, impossible since $f>0$ on $\partial B_R$. So $\dim\ker K_R^V=0$ for all $R$, while $\dim\ker K^V=1$.
  - Hence $\lim_R\dim\ker K_R\ne\dim\ker K$ in general. Box kernel counts transfer in **no** direction. §3.1 gives only $n^{\le0}(K_R)\le n^-+\dim\ker$.
- **Threshold at 0 of the massless channel.**
  - In $\mathbf X_{\rm pos}$, an element of $\ker K_{UW}$ may have $w\sim c/r$. Since $c/r\in\dot H^1$ near infinity in 3D, a zero-energy solution of the coupled $w$ channel that would be a *resonance* in $L^2$ is a genuine kernel element here.
  - (A2) therefore includes the statement "no zero-energy resonance of the coupled $W$ channel". It is not a statement about $L^2$ eigenvalues alone.
  - The bound of §3.5 covers it, because $n^{\le0}$ counts such elements.
- **Box signature [DER, standard s-wave argument, sketch].** For a short-range channel with finite scattering length $a$, Dirichlet eigenvalues satisfy $k(R-a)\approx n\pi$, so $\lambda R^2/\pi^2\to1$. A zero-energy resonance ($a=\infty$) gives $k R\approx(n-\tfrac12)\pi$, so $\lambda R^2/\pi^2\to\tfrac14$. Preregistered prediction P4 tests this at the level of the matrices.
- **(A2) status: REDUCED-TO-STATED-CONDITION.** $\ker K_V=\mathrm{span}f$ is derived. (A2) $\Leftrightarrow\ker K_{UW}=\{0\}$ follows from $(C_{\rm Rob})$, which is not evaluated.

## 4. Verdicts (preregistered categories)
| Question | Verdict | Reason |
|---|---|---|
| Q1 transfer | **ONE-SIDED-DERIVED** | The Dirichlet-ball limit identity $n^-(K_R)=n^-$ for $R\ge R_*$ is derived (§3.2), with lower-bound monotonicity (§3.1). The finite-difference count transfers in no direction (§3.4 G1–G3). A variational version would transfer only the lower side. |
| Q2 (A4) | **REDUCED-TO-STATED-CONDITION** | $n^-\ge1$ is derived unconditionally (§3.3a). $n^-\le1$ follows from $(C_{\rm Rob})$ at some $R\ge R_{\rm ext}$ (§3.5), which is not evaluated. The sign $dQ/d\omega<0$ (second half of A4) is unchanged. |
| Q3 (A2) | **REDUCED-TO-STATED-CONDITION** | The $v$-channel kernel $=\mathrm{span}f$ is derived (§3.0). The $UW$ kernel $=\{0\}$ follows from $(C_{\rm Rob})$. Dirichlet boxes are derived to be kernel-blind (§3.6). |
| Q4 numerics | **CONFIRMED** | All binding predictions P1–P6 pass (§5). |

No premise is CONTRADICTED. Nothing here proves (A2), (A3) or (A4).

## 5. Numerical case [NUM; command `sh sim/lab/b4k/run_step5.sh`, 5 s wall-clock; output `data/lab/b4k/step5/`]
- $\omega=0.474$, $h=0.2$, $r_{\max}\in\{40,60,80\}$ ($n=597,897,1197$). Exports came from the unmodified `export_k0.cpp`. The full $K_0$ was diagonalized with LAPACK `dsyev` (Accelerate, via `ctypes`).
- **Lowest six eigenvalues**, all residuals $\le4.4\times10^{-13}$. Channel class is in `results.csv`. The cross-check LDL$^\top$ count at $(\lambda_6+\lambda_7)/2$ gives 6 at each $R$. Agreement with the exporter's own `dsyev` header is $\le4.1\times10^{-11}$.

| $R$ | $\lambda_1$ (U 0.714, W 0.286) | $\lambda_2$ (V 1.000) | $\lambda_3$ | $\lambda_4$ | $\lambda_5$ | $\lambda_6$ (all W-dominated) |
|---|---|---|---|---|---|---|
| 40 | −0.115645510059 | −4.0e−13 | 8.01436e−3 | 3.14511e−2 | 6.89252e−2 | 1.18907e−1 |
| 60 | −0.115645510065 | −1.8e−13 | 3.26042e−3 | 1.29717e−2 | 2.89467e−2 | 5.09315e−2 |
| 80 | −0.115645510065 | −5.2e−14 | 1.75482e−3 | 7.00397e−3 | 1.57043e−2 | 2.77918e−2 |

- **Prediction outcomes:**
  - P1 sign pattern: PASS at all $R$.
  - P2: $|\Delta\lambda_1|\le5.7\times10^{-12}$, PASS. Nonbinding monotonicity also held.
  - P3: ratio $4.567\in[3.4,4.8]$, PASS.
  - P3′: $\lambda_{W1}(60)=3.2604\times10^{-3}$ and $\lambda_{W1}(80)=1.7548\times10^{-3}$, with $a_{\rm eff}=4.907,4.981,5.005$. PASS.
  - P4: $\lambda_{W1}R^2/\pi^2=1.299,1.189,1.138$, decreasing toward 1, not $\tfrac14$. PASS.
  - P5: $\lambda_{W2}/\lambda_{W1}=3.979,3.991$, PASS.
  - P6: residuals PASS.
  - No $\psi$-channel bound state lies among the lowest six.
- **Reading (N3).** These numbers show the box signatures predicted for these finite-difference matrices: a box-independent negative mode, a floating phase-mode zero with meaningless sign, and a W-channel Dirichlet ladder with finite effective scattering length. By §3.4 they are not evidence for $n^-\le1$ or for (A2) in the continuum. The P4 observation is *consistent with* the absence of a threshold resonance at this $\omega$ and $h$ for these matrices, nothing more.

## 6. Model-assumptions register (neutrality standard §3)
| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Two continuous fields $(\sigma,\psi)$, massless real $\sigma$, $\sigma(\infty)=1$, complex $\psi$ with $U(1)$ | `IMPOSED` | B4s §2.1; step 4 §5 |
| Mathematical model | M-FLS; nodeless radial background; $l=0$ linearization; form $q$ on $\mathbf X_{\rm pos,rad}$ | `IMPOSED` (ansatz, space choice) + `DERIVED` (linearization) | step 4 §§3–4 |
| Comparison forms | Continuum Dirichlet-ball forms $K_R$; Robin-ball forms $q^{UW}_{{\rm Rob},\theta,R}$ | `COMPUTATIONAL`/analytic devices (not physical boundaries) | §3.1, §3.5 |
| Discretization | 4th-order nodal FD in $\rho=r\cdot$field, $h=0.2$, node-sampled potentials (B4s code, unmodified) | `COMPUTATIONAL` | `sim/lab/b4s/b4s_spectral.cpp` |
| Regulator / cutoff | Finite box $r_{\max}\in\{40,60,80\}$ | `COMPUTATIONAL` | §5 |
| Boundary conditions | Matrices: odd reflection (Dirichlet) for $U,V,W$; box background $f(r_{\max})=0$, linear exterior ghost for $r\sigma$. Continuum $K_R$: Dirichlet, continuum background | `COMPUTATIONAL` | §3.4 (G2) |
| Other numerical choices | Double precision; LAPACK `dsyev`; single-threaded | `COMPUTATIONAL` | `run_step5.sh` |
| Excitation ladder | X0 radial ansatz + $l=0$ perturbations · X1 assumed (B2/A–B numerics, not re-established) · X2 NOT ESTABLISHED · X3 spectral criterion still **conditional**; this step derives $n^-\ge1$, the $v$-channel kernel, and the Dirichlet limit identity, not (A2)/(A4) · X4, X5 NOT ESTABLISHED | mixed | §§3–4 |
| Geometric facets | dimensionality 3+1, flat background, Lorentz structure `IMPOSED`; no effective-metric statement | `IMPOSED` | B4s §2.1 |
| Result type | derivation (index inequalities, limit identity) + conditional construction (bracketing sufficient condition) + one numerical observation | | |
| Scope sentence (N3) | "This result holds for the $l=0$ quadratic form of the M-FLS linearization about the nodeless radial background, $0<\omega<1$, in $\mathbf X_{\rm pos,rad}$ (and for the named finite-difference matrices at $\omega=0.474,h=0.2$); it is a linear spectral statement only." | | |

## 7. Claims table
| # | Statement | Label | Premises / evidence | Confidence |
|---|---|---|---|---|
| C1 | $n^-(K_R)$ nondecreasing in $R$, $\le n^-$; $n^{\le0}(K_R)\le n^-+\dim\ker$ | DER | §3.1 (D1)–(D3), (S1) | high |
| C2 | $n^-(K_R)=n^-$ for all $R\ge R_*$; $R_*$ unquantified | DER | §3.2; (S1), (S2), density | high |
| C3 | $n^-\ge1$ unconditionally via $(f,0,-\varepsilon f)$; also via $X_\omega$ under (A1) and $dQ/d\omega<0$, with $q(X_\omega)=dQ/d\omega-2\mathcal N$ | DER | §3.3 | high |
| C4 | $\ker K_V=\mathrm{span}f$, $K_V\ge0$; so (A2) $\Leftrightarrow\ker K_{UW}=0$ and (A4)'s count $\Leftrightarrow n^-(K_{UW})\le1$ | DER (sketch) | §3.0, §2 split | medium-high |
| C5 | Certified FD counts transfer to $n^-(K_R)$ / $n^-$ in no direction by a derived argument (G1 non-variational, G2 box background, G3 non-nested); a conforming Galerkin count would give only the lower side | DER | §3.4 | high |
| C6 | $n^-\le1$ is the irreducible assumed content of (A4) relative to Dirichlet-box evidence | DER | C1, C2, C5 | high |
| C7 | Dirichlet boxes are kernel-blind: $\dim\ker K^V_R=0$ for all $R$ | DER | §3.6 | high |
| C8 | Under (E) at $R\ge R_{\rm ext}(\theta)$: $n^-(K_{UW})+\dim\ker K_{UW}\le n^{\le0}(q^{UW}_{{\rm Rob},\theta,R})$; hence $(C_{\rm Rob})\Rightarrow$ $n^-=1$ and (A2) | DER (implication) / CC (use) | §3.5 | medium-high |
| C9 | $(C_{\rm Rob})$ holds for some $R,\theta$ | OQ | not evaluated | — |
| C10 | Plain Neumann bracketing may be lossy by one ($\sigma(\infty)$ direction) | HYP | §3.5 heuristic | low-medium |
| C11 | Single case: one box-independent negative eigenvalue $-0.1156455101$ ($\Delta\le6\times10^{-12}$), a floating phase zero, W ladder $\lambda_{W1}(40)/\lambda_{W1}(80)=4.567$, $a_{\rm eff}\approx4.9$–$5.0$, $\lambda_{W1}R^2/\pi^2\to\approx1$; all preregistered binding predictions pass | NUM | `sh sim/lab/b4k/run_step5.sh` | high (for these matrices) |

## 8. Open questions
- **OQ5-1.** Evaluate $(C_{\rm Rob})$ rigorously: profile enclosures for $R_{\rm ext}(\theta)$, and a lower-bound eigenvalue method on the Robin ball.
- **OQ5-2.** A quantitative $R_*$ for the Dirichlet identity of §3.2.
- **OQ5-3.** Is the Neumann bracket really lossy (C10)?
- **OQ5-4.** (A3)/sign of $dQ/d\omega|_{\sigma(\infty)=1}$ on the whole branch is untouched (step-4 OQ-3).
- **OQ5-5.** The functional-analytic facts used (Sobolev $\dot H^1\hookrightarrow L^6$, density, Rellich, min–max) are standard but were not retrieved in this session.

## 9. Proposed claims-register wording (proposals only; register not edited)
- **B4K-27 (OQ-1 part).** Proposed: *"Partly answered (B4k step 5, same-provider): for continuum Dirichlet-ball forms $K_R$, $n^-(K_R)$ is nondecreasing and equals $n^-(K|\mathbf X_{\rm pos,rad})$ for all $R\ge R_*$ (unquantified), so Dirichlet counts are lower bounds only. The certified finite-difference counts transfer in no direction by a derived argument (non-variational discretization, box-solved background). Dirichlet boxes are kernel-blind ($\dim\ker K_R^V=0$). Whether $n^-\le1$ and (A2) hold stays open, reduced to a stated Robin-ball condition $(C_{\rm Rob})$."*
- **B4K-26/B4K-25 rider.** Proposed: *"$n^-(K|\mathbf X_{\rm pos,rad})\ge1$ and $\ker K_V=\mathrm{span}f$ are derived (step 5 §§3.0, 3.3). (A4) reduces to $n^-(K_{UW})\le1$, and (A2) to $\ker K_{UW}=\{0\}$, which includes no zero-energy $1/r$-tail solution. Both still assumed. The upper bound is the irreducible assumed content relative to any Dirichlet-box evidence."*
- **B4K-12 rider.** Proposed: *"Not continuum evidence in either direction (step 5 §3.4)."*
- New NUMERICAL_OBSERVATION (proposed id assigned by the register maintainer): the C11 text, scoped to the exported matrices at $(0.474,0.2,\{40,60,80\})$.

## 10. Reproduction, checks, limitations
- `sh sim/lab/b4k/run_step5.sh` from the repository root writes `data/lab/b4k/step5/{results.csv,summary.txt,SHA256SUMS.txt}`. Exports remain in `$LAB_SCRATCH/b4k_step5/run/` and their hashes are listed in `SHA256SUMS.txt`.
- Preregistration re-hash at run time: UNCHANGED.
- **Repository checks** (this workspace; summary lines only): `make verify`: SUMMARY 30 passed, 0 failed. `make stage0-verify`: exit 0, two VERIFIED OK lines. `make replay-check`: REPLAY REGRESSION CHECKS 82 passed, 0 failed; boundary self-test 11/11 discriminating controls passed; the built-in corruption self-test failed as required (81/1); exit 0.
- **Limitations.**
  - Several standard functional-analysis facts are cited as standard and unverified.
  - The §3.0 density/regularity step is a sketch.
  - $R_*$, $R_{\rm ext}$ and $(C_{\rm Rob})$ are not quantified.
  - Only the single preregistered numerical case was run.

## 11. References
| Citation | Used for | Retrieved this session |
|---|---|---|
| B4k `REPORT_STEP4.md` (§§3–4.6), B4s report, `sim/lab/b4s/b4s_spectral.cpp` | setting, (S1)–(S3), discretization facts | repository (read) |
| Z. Lin, C. Zeng, arXiv:1703.04016v4 | context only (conditional count of step 4) | no (cited via step 4) |
| E. H. Lieb, M. Loss, *Analysis*, 2nd ed., AMS 2001, Thm 8.3 (Sobolev) | $\dot H^1\hookrightarrow L^6$ | no (standard) |
| M. Reed, B. Simon, *Methods of Modern Mathematical Physics IV*, Academic Press 1978 (min–max; Dirichlet–Neumann bracketing, §XIII.15) | standard background for §§3.1, 3.5; the bracketing here is proved directly | no (standard; section number unverified) |
