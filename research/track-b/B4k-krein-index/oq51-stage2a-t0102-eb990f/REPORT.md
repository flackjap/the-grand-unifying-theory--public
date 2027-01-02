# B4k OQ5-1 stage 2a (OD-014 C): eliminating the massless $w$ channel from the $l=0$ UW form, the comparison form $q_0$, and a single-$\omega$ conforming-Galerkin count at $\omega=0.474$

> **Track:** B · **Task:** t0102-eb990f (`repo-m3t`) · **Author:** Claude (Opus 5.5), research-author role · **Date:** 2027-01-02 · **Review status:** unreviewed (same-provider fresh-session review planned, per OD-014 C). **Excluded from the release.**
> **Preregistration:** `PREREG.md`, SHA-256 `060988d1e0420c4367d4200c64772dc2b9be4a1bd3c157135e6994fd6689c3b4`, recorded 2027-01-02T08:33:54Z in `PREREG.sha256.txt` before any background solve or Gram assembly. `run_all.sh` re-checks it (`PREREG.md: OK`). No addendum was needed; the disclosures in §6.4 do not touch any preregistered item.
> **Nature:** three derivations plus one preregistered numerical case. No physical axiom, field or coupling is introduced. No earlier B4k file, register, technical report or frozen file is edited.

Labels: **[EST]** ESTABLISHED · **[MA]** MODEL_ASSUMPTION · **[DER]** DERIVATION · **[CC]** CONDITIONAL_CONSTRUCTION · **[NUM]** NUMERICAL_OBSERVATION · **[HYP]** HYPOTHESIS · **[OQ]** OPEN_QUESTION.

**Standing N3 scope.** *Every statement here concerns only the $l=0$ (radial) UW block of the M-FLS linearization (massless real $\sigma$, $\sigma(\infty)=1$, complex $\psi$, flat $\mathbb R^{1,3}$) about the nodeless radial background, in $H^1_{\rm rad}\times\dot H^1_{\rm rad}$. The numerical part is at the single frequency $\omega=0.474$, on the numerical B4s background, for the named finite Galerkin matrices. These are linear spectral statements about a quadratic form. Nothing is asserted about (T), (A2) or (A4) being proven, about $l\ge1$, about linear, orbital or nonlinear stability, about other models, or about the foundational Dynamic-Space Hypothesis.*

## Headline
1. **(a) $w$-elimination [DER].** For fixed $u$, the minimum of $q^{UW}(u,\cdot)$ over $\dot H^1_{\rm rad}$ is attained at a unique $w=-Ju$. The minimum value is the Schur-complement form $S=L_\omega-8\,\sigma_0f(-\Delta+2f^2)^{-1}\sigma_0f$ on $H^1_{\rm rad}$, and
   $$n^-(q^{UW})=n^-(S),\qquad n^{\le0}(q^{UW})=n^{\le0}(S),\qquad \dim\ker q^{UW}=\dim\ker S .$$
   $S-L_\omega$ is compact and of bounded sign, $-8T_c$ with $0\le T_c$. So $\sigma_{\rm ess}(S)=[1-\omega^2,\infty)$, and the statement (T) $n^-(K_{UW})\le1$ is **exactly** the statement $n^-(S)\le1$ about a massive, gapped single-channel operator. The massless threshold at $0$ has disappeared. A would-be zero-energy $w$-resonance becomes an ordinary isolated eigenvalue $0$ of $S$.
2. **(b) Comparison form [DER, with cited standard theorems not retrieved this session].** $q_0\le q^{UW}$, so $n^{\le0}(q^{UW})\le n^{\le0}(q_0)=n^{\le0}(S_0)$, where $S_0=L_\omega-8\,\sigma_0f(-\Delta)^{-1}\sigma_0f$ and $(-\Delta)^{-1}$ has the radial Newton kernel $\min(1/r,1/s)$. $S_0-L_\omega$ is Hilbert–Schmidt, hence compact. So $\sigma_{\rm ess}(S_0)=[1-\omega^2,\infty)$ and $n^{\le0}(S_0)<\infty$. **Sufficient route:** $n^{\le0}(S_0)\le1$ would imply $n^-(K_{UW})=1$ and $\ker K_{UW}=0$.
3. **(c) Galerkin direction [DER].** The inertia of a conforming Gram matrix bounds $n^-$ and $n^{\le0}$ of the continuum form **from below only**.
4. **Numerics at $\omega=0.474$ [NUM, conditional on background accuracy]:**
   - **Verdict $q^{UW}$: GALERKIN-COUNT=1.** The exact count is $n_-=1$, $n_0=0$, on all four $(h,R)\in\{0.2,0.1\}\times\{20,40\}$, with all margin certificates passing.
   - **Verdict $q_0$: GALERKIN-COUNT=1.** Same counts and certificates.
   - So **no counterexample candidate to (T)** was found in these subspaces, and the $q_0$ route is **not refuted** at this $\omega$. Neither result is evidence for an upper bound.
   - All three controls pass. The coupling must be scaled by $\lambda_2\in(1.9727,1.9766]$ before a second Galerkin-negative direction appears at $(h,R)=(0.2,40)$. This is an **optimistic** margin indicator.

---

## 1. Question, success and failure conditions (fixed before computation)
**Question.** Can (T) $n^-(q^{UW}|H^1_{\rm rad}\times\dot H^1_{\rm rad})\le1$ be reduced exactly to a statement about a massive single-channel operator by eliminating $w$? Does a conforming Galerkin subspace show two or more nonpositive directions for $q^{UW}$ or for $q_0$ at $\omega=0.474$?

**Success** means three things:
- (a)–(c) are written with every premise listed, and no step with a gap is labelled DER.
- Each form gets one of the preregistered verdicts, with the controls run.
- Every number can be reproduced by `run_all.sh`.

**Failure** would be any of the following:
- any claim that (T), (A2), (A4) or any stability property is proven;
- reading a count of 1 as an upper bound;
- generalizing beyond the N3 scope;
- altering the preregistration;
- a DER label on a gapped step.

The verdict categories, controls and stop rule are those of `PREREG.md` §§C, V, S, unchanged.

## 2. Setting [MA; `REPORT_STEP5.md` §2, read not re-derived]
The UW block of $K$ acts on $(u,w)$ with the form
$$q^{UW}(u,w)=\int_{\mathbb R^3}|\nabla u|^2+(\sigma_0^2-\omega^2)u^2+|\nabla w|^2+2f^2w^2+4\sqrt2\,\sigma_0fuw\,d^3x
=:\ell(u)+c(w)+2b(u,w),$$
where:
- $\ell(u)=\langle L_\omega u,u\rangle$ with $L_\omega=-\Delta+\sigma_0^2-\omega^2$;
- $c(w)=\int|\nabla w|^2+2f^2w^2$;
- $b(u,w)=2\sqrt2\int\sigma_0fuw$.

Premises used below:
- **(P1)** $f>0$ is radial, smooth, bounded and exponentially decaying (S3). So $f\in L^p$ for all $p\in[1,\infty]$.
- **(P2)** $\sigma_0$ is bounded with $0<\sigma_0$ (step 5 §3.3a) and $\sigma_0^2-1\to0$ as $r\to\infty$, from $\sigma_0=1-C/r+O(e^{-cr})$ (S3).
- **(P3)** $0<\omega<1$.
- **(P4)** $X=H^1_{\rm rad}\times\dot H^1_{\rm rad}$. Here $\dot H^1_{\rm rad}$ is the completion of radial $C_c^\infty$ in $\|\nabla\cdot\|_2$ (step 4 definition).
- **(E1) [EST]** Sobolev: $\|w\|_{L^6(\mathbb R^3)}\le C_S\|\nabla w\|_2$ on $\dot H^1$ (e.g. Lieb & Loss, *Analysis*, 2nd ed., Thm 8.3; not retrieved this session).
- $L_\omega f=0$ and $n^-(K_{UW})\ge1$ via $(f,0,-\varepsilon f)$ are taken as recorded (step 5 §3.3a, status unchanged).

**Boundedness [DER from (P1),(P2),(E1), Hölder $\tfrac13+\tfrac12+\tfrac16=1$].**
- $|b(u,w)|\le2\sqrt2\|\sigma_0\|_\infty\|f\|_3\|u\|_2\|w\|_6\le C_b\|u\|_{L^2}\|w\|_{\dot H^1}$.
- $\|w\|_{\dot H^1}^2\le c(w)\le(1+2\|f\|_3^2C_S^2)\|w\|^2_{\dot H^1}$.

So $c$ is an inner product on $\dot H^1_{\rm rad}$ whose norm is equivalent to the $\dot H^1$ norm: $c$ is **coercive**.

## 3. Derivations

### 3.1 (a) Eliminating $w$: the Schur complement $S$ [DER; premises (P1)–(P4), (E1)]
1. **Riesz map.** For fixed $u\in H^1_{\rm rad}$, $\phi\mapsto b(u,\phi)$ is a bounded linear functional on the Hilbert space $(\dot H^1_{\rm rad},c)$, by §2. By the Riesz representation theorem there is a unique $Ju\in\dot H^1_{\rm rad}$ with $c(Ju,\phi)=b(u,\phi)$ for all $\phi$. $J$ is linear with $\|Ju\|_{\dot H^1}\le C_b\|u\|_{L^2}$.
2. **Completing the square.** For all $(u,w)\in X$,
   $$q^{UW}(u,w)=\ell(u)-c(Ju,Ju)+c(w+Ju,w+Ju).$$
   To check this, expand the right side: $c(w,w)+2c(Ju,w)=c(w)+2b(u,w)$.
3. **Attainment.** Since $c(w+Ju)\ge\|w+Ju\|^2_{\dot H^1}$, $\min_{w}q^{UW}(u,w)$ is **attained** at the unique minimizer $w=-Ju\in\dot H^1_{\rm rad}$. The minimum value is
   $$S(u):=\ell(u)-c(Ju,Ju)=\ell(u)-\sup_{\phi\ne0}\frac{b(u,\phi)^2}{c(\phi)} .$$
   Define $(-\Delta+2f^2)^{-1}:(\dot H^1_{\rm rad})^*\to\dot H^1_{\rm rad}$ as the inverse Riesz map of $c$. Then $c(Ju,Ju)=8\langle\sigma_0fu,(-\Delta+2f^2)^{-1}\sigma_0fu\rangle$, so $S=L_\omega-8\,\sigma_0f(-\Delta+2f^2)^{-1}\sigma_0f$ as a form.
   - $\sigma_0fu\in L^{6/5}\subset(\dot H^1)^*$ by Hölder and (E1).
   - The minimizer $-Ju$ can have a $1/r$ tail. That is why the minimum must be taken over $\dot H^1$: over $H^1$ the infimum need not be attained.
4. **Domain of $S$.** Set $T_c:=M(-\Delta+2f^2)^{-1}M$, with $M$ multiplication by $m:=\sigma_0f$.
   - $T_c$ is bounded on $L^2_{\rm rad}$: $L^2\xrightarrow{M}L^{6/5}\subset(\dot H^1)^*\to\dot H^1\subset L^6\xrightarrow{M}L^2$, with $m\in L^3\cap L^\infty$.
   - It is self-adjoint and $\ge0$, since $\langle T_cu,u\rangle=c(J'u,J'u)\ge0$ with $J'=J/(2\sqrt2)$.
   - Hence $S=L_\omega-8T_c$. Its form domain is $H^1_{\rm rad}$ and its operator domain is $D(L_\omega)=H^2_{\rm rad}$: a bounded symmetric perturbation of the self-adjoint $L_\omega$, whose potential is bounded by (P2).
5. **Inertia transfer.** $\Phi(u,w):=(u,w+Ju)$ is a bounded bijection of $X$ with bounded inverse $(u,w')\mapsto(u,w'-Ju)$. In the new variables, $q^{UW}\circ\Phi^{-1}(u,w')=S(u)+c(w')$.
   - Let $N\subset X$ be a subspace with $q^{UW}\circ\Phi^{-1}\le0$ on $N$ (respectively $<0$ on $N\setminus0$).
   - The projection $P:(u,w')\mapsto u$ is injective on $N$: if $u=0$, then $c(w')\le0$ forces $w'=0$.
   - For $x\in N\setminus0$, $S(Px)=q(x)-c(w')\le q(x)$. So $S\le0$ (respectively $<0$) on $PN$, which gives $n^{\le0}(q^{UW})\le n^{\le0}(S)$ and $n^-(q^{UW})\le n^-(S)$.
   - Conversely, $\{(u,0)\}$ embeds any $S$-nonpositive (negative) subspace.
   - Radicals: $\mathrm{rad}(S\oplus c)=\mathrm{rad}(S)\oplus\mathrm{rad}(c)=\mathrm{rad}(S)\oplus0$. So $\dim\ker q^{UW}=\dim\ker S$, with $\ker q^{UW}=\{(u,-Ju):u\in\ker S\}$.
   - The radical of the closed form $S$ equals the kernel of the operator $S$ by the representation theorem for closed semibounded forms (Kato, *Perturbation Theory for Linear Operators*, 2nd ed., Thm VI.2.1; not retrieved this session). For bounded $T_c$ this is elementary.
6. **Essential spectrum.** $0\le T_c\le T_0$, with $T_0$ compact (§3.2 step 3). So $T_c$ is compact: for $u_n\rightharpoonup0$, $\|T_c^{1/2}u_n\|^2\le\langle T_0u_n,u_n\rangle\to0$. Hence $\sigma_{\rm ess}(S)=\sigma_{\rm ess}(L_\omega)=[1-\omega^2,\infty)$ (§3.2 step 4).
   - The massless channel's threshold at $0$ is therefore **not** in $\sigma_{\rm ess}(S)$.
   - $\ker S$ is a discrete-eigenvalue question. Step 5's "zero-energy $1/r$ resonance" maps to $0\in\sigma_{\rm disc}(S)$ with $w=-Ju\sim c/r$.

No Haynsworth-type inertia-additivity theorem is cited. The argument above is direct.

**Consequence [DER].** With step 5 §3.0 and §3.3a:
- (T) $\Leftrightarrow n^-(S)\le1$;
- (A2) $\Leftrightarrow\ker S=0$;
- both together $\Leftrightarrow n^{\le0}(S)=1$.

### 3.2 (b) The comparison form $q_0$ and $S_0$ [DER; premises (P1)–(P4), (E1)–(E4)]
Standard theorems used, none retrieved this session:
- **(E2) [EST]** Hardy–Littlewood–Sobolev: $\iint F(x)G(y)|x-y|^{-\lambda}\le C\|F\|_p\|G\|_r$ for $1/p+1/r+\lambda/n=2$ (Lieb & Loss, *Analysis*, Thm 4.3).
- **(E3) [EST]** Weyl: a compact self-adjoint perturbation leaves $\sigma_{\rm ess}$ unchanged. Multiplication by a bounded $V$ with $V\to0$ at infinity is $-\Delta$-compact (Reed & Simon, *Methods of Modern Mathematical Physics IV*, §XIII.4).
- **(E4) [EST]** Min–max: below $\inf\sigma_{\rm ess}$ the spectrum is discrete. The maximal dimension of a form-nonpositive subspace equals $\dim\mathrm{Ran}\,E_{(-\infty,0]}$ when $0<\inf\sigma_{\rm ess}$ (Reed & Simon IV, Thm XIII.2).

Steps:
1. **Order.** $q_0:=q^{UW}-\int2f^2w^2=\ell(u)+c_0(w)+2b(u,w)$ with $c_0(w)=\|\nabla w\|_2^2$. Pointwise $q_0\le q^{UW}$ on $X$. Any subspace on which $q^{UW}\le0$ (respectively $<0$) has $q_0\le0$ (respectively $<0$). Hence
   $$n^{\le0}(q^{UW})\le n^{\le0}(q_0),\qquad n^-(q^{UW})\le n^-(q_0).$$
2. **Schur complement.** §3.1 steps 1–5 apply verbatim with $c_0$ in place of $c$, since $c_0$ is exactly the $\dot H^1$ inner product. This gives $S_0=L_\omega-8T_0$ with $T_0=M(-\Delta)^{-1}M$ and $n^{\le0}(q_0)=n^{\le0}(S_0)$, $n^-(q_0)=n^-(S_0)$, $\dim\ker q_0=\dim\ker S_0$.
   - The radial Newton kernel follows from the shell theorem: the spherical average of $1/(4\pi|x-y|)$ over $|y|=s$ is $1/(4\pi\max(r,s))$. So
     $$((-\Delta)^{-1}g)(r)=\int_0^\infty\min\!\Big(\frac1r,\frac1s\Big)g(s)\,s^2ds,\qquad \langle g,(-\Delta)^{-1}g\rangle=4\pi\!\iint r^2s^2g(r)g(s)\min\!\Big(\frac1r,\frac1s\Big)dr\,ds .$$
   - Also $c\ge c_0$ implies $\sup b^2/c\le\sup b^2/c_0$, so $T_c\le T_0$ and $S\ge S_0$. This is consistent with step 1.
3. **Compactness.** $T_0$ has kernel $m(x)m(y)/(4\pi|x-y|)$, so $\|T_0\|_{HS}^2=(4\pi)^{-2}\iint m(x)^2m(y)^2|x-y|^{-2}\,dx\,dy\le C\|m^2\|_{3/2}^2<\infty$ by (E2) with $n=3$, $\lambda=2$, $p=r=3/2$. Here $m^2\in L^{3/2}$ by (P1),(P2). $T_0$ is therefore Hilbert–Schmidt on $L^2(\mathbb R^3)$, and so also on the reducing radial subspace. **So $S_0-L_\omega=-8T_0$ is compact.**
4. **Essential spectrum.**
   - $L_\omega=-\Delta+(1-\omega^2)+V$ with $V=\sigma_0^2-1$ bounded and $\to0$ (P2). By (E3), $\sigma_{\rm ess}(L_\omega)=\sigma_{\rm ess}(-\Delta+1-\omega^2)=[1-\omega^2,\infty)$.
   - On the radial subspace the same holds: $-\Delta|_{\rm rad}$ is unitarily equivalent, via $\rho=r\cdot$field, to the Dirichlet half-line Laplacian, with spectrum $[0,\infty)$.
   - By (E3) again, $\sigma_{\rm ess}(S_0)=[1-\omega^2,\infty)$.
5. **Finiteness.** $S_0$ is bounded below by $-\|V\|_\infty-8\|T_0\|$. By (E4) its spectrum in $(-\infty,0]$ consists of eigenvalues of finite multiplicity. These can only accumulate at $1-\omega^2>0$ (P3), so there are finitely many. Hence $n^{\le0}(S_0)=\dim\mathrm{Ran}E_{(-\infty,0]}(S_0)<\infty$ and $n^{\le0}(S_0)=n^-(S_0)+\dim\ker S_0$.
6. **Sufficient route [DER of the implication].** $n^{\le0}(S_0)\le1$ implies $n^{\le0}(q^{UW})\le1$. With $n^-(q^{UW})\ge1$ this gives $n^-(K_{UW})=1$ and $\ker K_{UW}=0$.

**Label.** This is DER relative to the cited standard theorems (E1)–(E4). Those theorems were not retrieved this session, so the references carry `verified: false`. Every step is otherwise complete. Confidence: medium-high.
- It is **not** claimed that $n^{\le0}(S_0)\le1$. That is **[OQ]**.
- Whether the $q_0$ route is lossy compared with $q^{UW}$ is also OQ. $S\ge S_0$ strictly in the form sense whenever $T_c\ne T_0$, so the route can only lose.

### 3.3 (c) Conforming Galerkin gives lower bounds only [DER]
Premises: $V_h\subset H^1_0(B_R)^2$, finite-dimensional, with basis $(\phi_i)$. Zero extension embeds it into $X$, by step 5 §3.1 (D2), which uses the fact that zero extension of $H^1_0(B_R)$ lies in $H^1(\mathbb R^3)\subset\dot H^1$. The Gram matrix is $A_{ij}=q(\phi_i,\phi_j)$.
- By Sylvester's law of inertia, $n_-(A)=n^-(q|V_h)$ and $n_-(A)+n_0(A)=n^{\le0}(q|V_h)$.
- Every subspace of $V_h$ is a subspace of $X$. So $n^-(q|V_h)\le n^-(q|X)$ and $n^{\le0}(q|V_h)\le n^{\le0}(q|X)$.
- **Nothing** bounds $n^-(q|X)$ from above. Negative or zero directions outside $V_h$, for example beyond $R$ or at threshold (step 5 §3.2, §3.6), are invisible.

So a count of 1 is never evidence for (T). A stable count of 2 would be a lower bound of 2, which is a counterexample candidate.

**Transfer from the computed matrix to the exact Galerkin matrix [CC].** The computed matrix $\hat A$ differs from the exact Gram matrix $A_h$ of the continuum-background form on $V_h$ in three ways: (i) 4-point Gauss quadrature of the coefficient terms, (ii) the numerical interpolated background, and (iii) quantization to $2^{-56}$. Let $M_h$ be the $L^2(r^2dr)$ mass matrix and $\mu_j$ the generalized eigenvalues of $(\hat A,M_h)$. Suppose $|x^\top(A_h-\hat A)x|\le\varepsilon\,x^\top M_hx$ with $\varepsilon<\min_j|\mu_j|$. Then the inertias coincide, by min–max for the pencil.

For a coefficient error alone, $\varepsilon\le\max(\|\delta V_u\|_\infty,\|\delta V_w\|_\infty)+\tfrac12\|\delta C_{uw}\|_\infty$, where $|\int\delta C\,uw\,r^2|\le\tfrac12\|\delta C\|_\infty\int(u^2+w^2)r^2$. The observed $\min|\mu_j|$ is $\approx7.7\times10^{-3}$ at $R=40$ and $\approx3.7\times10^{-2}$ at $R=20$ [NUM, float diagnostic]. The observed background differences are $\le5.2\times10^{-8}$ (§4.1). A rigorous bound on $\delta V$ relative to the continuum background is **not** available (step 5 G2). So the transfer is conditional. The exact margin certificate (§4.2) covers only perturbations of 2-norm $<2^{-30}$, which includes quantization.

## 4. Numerical case (preregistered) [NUM; command `sh sim/lab/b4k/oq51_stage2a-t0102-eb990f/run_all.sh`, 101 s wall-clock]
### 4.1 Background [MA + NUM]
- **Source.** The unmodified B4s `make_background`, included verbatim by `export_bg.cpp`, built and run in scratch.
- **Profiles.** Primary $(h_{\rm bg},r_{\max})=(0.05,60)$; checks $(0.1,60)$ and $(0.1,80)$.
- **Interpolation.** 4-point Lagrange in $rf$ and $r\sigma$ with odd extension.

| Profile | Newton residual | nodeless | $Q$ | $C$ |
|---|---|---|---|---|
| (0.05, 60) primary | 9.9e−12 | yes | 63.1236426404 | 3.4744893023 |
| (0.1, 60) | 2.2e−12 | yes | 63.1236429003 | 3.4744891423 |
| (0.1, 80) | 5.3e−12 | yes | 63.1236429005 | 3.4744891422 |

- **Agreement** on $[0,40]$: $\max|\Delta f|=5.17\times10^{-8}$ and $\max|\Delta\sigma_0|=2.30\times10^{-8}$ against both checks, within the tolerance $10^{-5}$. **BACKGROUND_CHECK PASS.**
- This is agreement between discrete solutions, not a rigorous bound to the continuum profile (step 5 G2 remains open).

### 4.2 Exact inertia
Method:
- P1 elements in $r$ for $u$ and $w$, node $0$ free, node $R$ Dirichlet, 4-point Gauss quadrature.
- Doubles are quantized to $2^{-56}$, giving an integer matrix. Its inertia comes from exact windowed fraction-free (Sylvester-identity) banded elimination. Every Bareiss division is asserted exact, and all were.
- Margin certificate: the same exact count for $\hat A\pm2^{-30}I$.
- Floating generalized eigenvalues of $(A,M)$ are nonbinding diagnostics.

| form | $h$ | $R$ | $\dim$ | $n_-$ | zero pivot | $n_-(\hat A\mp\delta)$ | margin | $\mu_1$ | $\mu_2$ | $\mu_3$ |
|---|---|---|---|---|---|---|---|---|---|---|
| $q^{UW}$ | 0.2 | 20 | 200 | **1** | no | 1, 1 | OK | −0.1156119 | 4.0816e−2 | 1.4203e−1 |
| $q^{UW}$ | 0.2 | 40 | 400 | **1** | no | 1, 1 | OK | −0.1156164 | 8.0155e−3 | 3.1458e−2 |
| $q^{UW}$ | 0.1 | 20 | 400 | **1** | no | 1, 1 | OK | −0.1156338 | 4.0804e−2 | 1.4195e−1 |
| $q^{UW}$ | 0.1 | 40 | 800 | **1** | no | 1, 1 | OK | −0.1156382 | 8.0147e−3 | 3.1453e−2 |
| $q_0$ | 0.2 | 20 | 200 | **1** | no | 1, 1 | OK | −0.1558222 | 3.7395e−2 | 1.3338e−1 |
| $q_0$ | 0.2 | 40 | 400 | **1** | no | 1, 1 | OK | −0.1558233 | 7.6747e−3 | 3.0199e−2 |
| $q_0$ | 0.1 | 20 | 400 | **1** | no | 1, 1 | OK | −0.1558463 | 3.7380e−2 | 1.3329e−1 |
| $q_0$ | 0.1 | 40 | 800 | **1** | no | 1, 1 | OK | −0.1558475 | 7.6735e−3 | 3.0192e−2 |

Full table: `data/lab/b4k/oq51_stage2a-t0102-eb990f/inertia_table.csv`.

**Cross-check against step 5 [NUM, arithmetic on the table].**
- The Galerkin $\mu_1(q^{UW})$ at $R=40$ moves by $-2.22\times10^{-5}$ from $h=0.2$ to $h=0.1$. P1 Richardson extrapolation ($O(h^2)$, factor $1/3$) gives $\approx-0.1156456$. This agrees with step 5's independent 4th-order finite-difference value $-0.11564551006$ to about $10^{-7}$.
- The Ritz values lie above it, as Rayleigh–Ritz requires.
- $\mu_2(q^{UW},R=40)=8.015\times10^{-3}$ agrees with step 5's $\lambda_3=8.014\times10^{-3}$, the first W-dominated box level.

These agreements support the assembly. They are not bounds.

### 4.3 Controls
- **(i) Synthetic, PASS.** Square well $-\Delta-\pi^2\mathbf 1_{r<2}$ ($\sqrt{V_0}a=2\pi$, analytic s-wave count 2), with $w$ decoupled and positive. Exact $n_-=2$ with margin OK on all four $(h,R)$. Float levels are $-8.047,-2.864$ at $h=0.1$. So the pipeline detects a count of 2.
- **(ii) Direction, PASS.** $n_-(A^{UW})\ge1$ on all cases. For the nodal interpolant of $(f,-\varepsilon f)$, $q(f,0)\approx1.5\times10^{-4}$ ($h=0.2$) and $3.8\times10^{-5}$ ($h=0.1$), which is the discretization residual of $L_\omega f=0$. $\varepsilon^*\approx1.5328$ and $q(f,-\tfrac{\varepsilon^*}2f)\approx-0.8056$. Its sign is negative both in floating point and exactly on the quantized matrix.
- **(iii) Coupling scale, PASS.** At $(h,R)=(0.2,40)$, $q^{UW}$ with the cross term $\times\lambda$, 10 exact evaluations:
  - $n_-=1$ at $\lambda=1,1.5,1.75,1.875,1.9375,1.96875,1.97266$;
  - $n_-=2$ at $\lambda=2,1.98438,1.97656$;
  - all margin certificates OK.
  - The Galerkin critical value is **$\lambda_2\in(1.97266,1.97656]$**. It is **optimistic**: Galerkin counts are lower bounds, so the continuum threshold (and the one at larger $R$) is $\le$ this value. It is not a certified margin.
- **Nesting (nonbinding).** $n_-(R=20)\le n_-(R=40)$ at each $h$ and for both forms. This holds exactly because $V_h(20)\subset V_h(40)$ with the same background.

### 4.4 Verdicts (preregistered categories)
| Form | Verdict | Meaning |
|---|---|---|
| $q^{UW}$ | **GALERKIN-COUNT=1** | Consistent with (T). **Nothing proven.** No counterexample candidate in these four subspaces. Conditional on background accuracy (§3.3 CC). |
| $q_0$ | **GALERKIN-COUNT=1** | The $q_0$ comparison route is **not refuted** at $\omega=0.474$ in these subspaces. It is also not established: $n^{\le0}(S_0)\le1$ stays OQ. Conditional on background accuracy. |

## 5. What this changes
- **[DER]** The target for a later rigorous stage is now $n^{\le0}(S)\le1$, or the sufficient $n^{\le0}(S_0)\le1$. Both operators are single-channel and gapped, with $\sigma_{\rm ess}=[1-\omega^2,\infty)$, a compact nonlocal perturbation, and finitely many nonpositive eigenvalues. This removes the Robin-bracketing construction built around the massless threshold (step 5 §3.5) as a *necessity*. It remains one valid route.
- **[CC]** For $S_0$ the nonlocal term has an explicit kernel, $8\sigma_0f(r)\min(1/r,1/s)\sigma_0f(s)$. Exterior truncation is controlled by the exponential decay of $m=\sigma_0f$. This makes a lower-bound eigenvalue method for $S_0$ on a large ball plausible, for example a Temple/Lehmann-type method using $\sigma_{\rm ess}$ as the a-priori spectral bound. Whether it works is **[OQ]**. No such method is evaluated or cited here.
- **[HYP]** The margin indicator $\lambda_2\approx1.97$ suggests that the second nonpositive direction is not close. This is optimistic and not evidence.

## 6. Limitations and disclosures
1. The background is numerical. Every count is conditional on it (step 5 G2, not closed).
2. Galerkin counts are lower bounds. A count of 1 is not an upper bound. $R\le40$, $h\ge0.1$.
3. The quadrature error of the coefficient terms is not bounded rigorously. Its observed effect, the $h$-dependence of $\mu_1$, is $\sim2\times10^{-5}$, far below the gap.
4. **Disclosures.**
   - Before the full run, one timing test of the **synthetic** control (not a form Gram matrix) was run. It revealed that the nonbinding floating-eigenvalue bisection window $[-2,2]$ was too narrow for the synthetic levels. It was widened to $[-64,4]$. This window is not a preregistered item and affects no exact count or verdict.
   - The committed outputs come from a second, identical run of `run_all.sh`, made after `REPORT.md` was written so that `SHA256SUMS.txt` covers it. The counts were identical in both runs.
5. References (E1)–(E4) and Kato were not retrieved in this session. They are cited as standard textbook results with `verified: false`. No statement about Friedberg–Lee–Sirlin is made (stage-1 caveat stands).

## 7. Model-assumptions register (neutrality standard §3)
| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Two continuous fields $(\sigma,\psi)$, massless real $\sigma$, $\sigma(\infty)=1$, complex $\psi$ with $U(1)$ | `IMPOSED` | step 5 §2; B4s §2.1 |
| Mathematical model | M-FLS; nodeless radial background; $l=0$ UW block of the linearization; forms $q^{UW}$, $q_0$, Schur complements $S$, $S_0$ on $H^1_{\rm rad}\times\dot H^1_{\rm rad}$ | `IMPOSED` (ansatz, space) + `DERIVED` (linearization, Schur reduction) | step 5 §2; §3 here |
| Comparison form | $q_0$ (drop $2f^2w^2$): analytic device, not a physical model | `COMPUTATIONAL` (analytic) | §3.2 |
| Discretization | P1-in-$r$ conforming Galerkin for $u,w$; $h\in\{0.2,0.1\}$; 4-pt Gauss; quantization $2^{-56}$; exact integer banded elimination | `COMPUTATIONAL` | `galerkin.py` |
| Regulator / cutoff | Dirichlet ball $R\in\{20,40\}$ (subspace choice, not a physical wall) | `COMPUTATIONAL` | PREREG D |
| Boundary conditions | Galerkin: $u(R)=w(R)=0$, $r=0$ free. Background: B4s box ($f(r_{\max})=0$, linear exterior ghost for $r\sigma$) at $r_{\max}\in\{60,80\}$ | `COMPUTATIONAL` | §4.1 |
| Other numerical choices | Background: B4s Newton, double precision, LAPACK `dgesv`; floating diagnostics by bisection on float LDL$^\top$; single-threaded | `COMPUTATIONAL` | `export_bg.cpp`, `run_all.sh` |
| Excitation ladder | **X0** radial ansatz + $l=0$ perturbations · **X1** assumed (B4s numerics, not re-established) · **X2** NOT ESTABLISHED · **X3** spectral criterion still conditional: (T) reduced to $n^-(S)\le1$ (DER), Galerkin count 1 at one $\omega$ (NUM, lower bound only) · **X4, X5** NOT ESTABLISHED | mixed | §§3–4 |
| Geometric facets | dimensionality 3+1, flat background, Lorentz structure `IMPOSED`; no effective-metric statement | `IMPOSED` | step 5 §6 |
| Result type | derivation (Schur reduction, comparison, lower-bound direction) + one numerical observation (Galerkin lower-bound counts) | | |
| Scope sentence (N3) | "This result holds for the $l=0$ UW quadratic form of the M-FLS linearization about the nodeless radial background, $0<\omega<1$ for §3, and for the named P1 Galerkin matrices at $\omega=0.474$ on the numerical B4s background for §4; it is a linear spectral statement only." | | |

## 8. Claims table
| # | Statement | Label | Premises / evidence / command | Confidence |
|---|---|---|---|---|
| C1 | $\min_wq^{UW}(u,w)$ is attained at $w=-Ju\in\dot H^1_{\rm rad}$ and equals $S(u)$, $S=L_\omega-8\sigma_0f(-\Delta+2f^2)^{-1}\sigma_0f$ with form domain $H^1_{\rm rad}$ and operator domain $H^2_{\rm rad}$ | DER | §3.1 steps 1–4; (P1)–(P4), (E1) | high |
| C2 | $n^-(q^{UW})=n^-(S)$, $n^{\le0}(q^{UW})=n^{\le0}(S)$, $\dim\ker q^{UW}=\dim\ker S$ | DER | §3.1 step 5 (direct; no Haynsworth citation) | high |
| C3 | $S-L_\omega=-8T_c$, $0\le T_c\le T_0$ compact; $\sigma_{\rm ess}(S)=[1-\omega^2,\infty)$; (T) $\Leftrightarrow n^-(S)\le1$, (A2) $\Leftrightarrow\ker S=0$ | DER | §3.1 step 6, §3.2; (E2)–(E3) unverified refs | medium-high |
| C4 | $q_0\le q^{UW}$, so $n^{\le0}(q^{UW})\le n^{\le0}(q_0)=n^{\le0}(S_0)$; $S_0$ uses the kernel $\min(1/r,1/s)$ | DER | §3.2 steps 1–2 | high |
| C5 | $S_0-L_\omega$ Hilbert–Schmidt; $\sigma_{\rm ess}(S_0)=[1-\omega^2,\infty)$; $n^{\le0}(S_0)<\infty$ | DER | §3.2 steps 3–5; (E2)–(E4), not retrieved | medium-high |
| C6 | $n^{\le0}(S_0)\le1\Rightarrow n^-(K_{UW})=1$ and $\ker K_{UW}=0$ | DER (implication) | §3.2 step 6 + step 5 §3.3a | high |
| C7 | $n^{\le0}(S_0)\le1$ holds | OQ | not evaluated | — |
| C8 | Conforming Galerkin inertia bounds $n^-,n^{\le0}$ from below only | DER | §3.3 | high |
| C9 | Computed-matrix counts equal exact continuum-background Galerkin counts if the relative form error $<\min|\mu_j|$ | CC | §3.3; $\delta V$ not rigorously bounded | medium |
| C10 | Background check PASS: residuals $\le10^{-11}$, nodeless, profile differences $\le5.2\times10^{-8}$ on $[0,40]$ | NUM | `run_all.sh` → `background_check.txt` | high |
| C11 | $q^{UW}$: exact $n_-=1$, no zero pivot, margin OK on all four $(h,R)$ → GALERKIN-COUNT=1 (not an upper bound) | NUM | `run_all.sh` → `inertia_table.csv`, `controls_and_verdicts.txt` | high (for the matrices) |
| C12 | $q_0$: exact $n_-=1$, same → GALERKIN-COUNT=1; route not refuted at $\omega=0.474$ | NUM | same | high (for the matrices) |
| C13 | Controls (i), (ii), (iii) PASS; Galerkin $\lambda_2\in(1.97266,1.97656]$ at (0.2, 40), optimistic | NUM | same | high |
| C14 | Galerkin $\mu_1$ Richardson value $\approx-0.1156456$ agrees with step-5 FD $-0.11564551$ | NUM | table + arithmetic | medium-high |
| C15 | The second nonpositive direction of $q^{UW}$ is not near at $\omega=0.474$ | HYP | C13 only (optimistic indicator) | low-medium |
| C16 | A lower-bound eigenvalue method for $S_0$ or $S$ on a large ball can certify $n^{\le0}\le1$ | OQ | §5 | — |

## 9. Repository checks
- `make verify`: **SUMMARY: 30 passed, 0 failed** (run in this workspace, 2027-01-02).
- Other mandatory checks are not affected by this change (new files only, in new directories). They are left to the runner at integration.
- Toolchain: Apple clang 21.0.0, Python 3.14.8.

## 10. Reproduction
`sh sim/lab/b4k/oq51_stage2a-t0102-eb990f/run_all.sh` (from the repository root; about 100 s). It writes `data/lab/b4k/oq51_stage2a-t0102-eb990f/{background_check.txt,inertia_table.csv,controls_and_verdicts.txt,run_log.txt,SHA256SUMS.txt}`. Backgrounds stay in scratch; their hashes are listed in `SHA256SUMS.txt`. The `t_exact_s` column and the RUNTIME lines vary between runs. Every count does not.
