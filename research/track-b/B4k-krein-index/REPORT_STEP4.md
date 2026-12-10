# B4k step 4 — Theorem T in the literature, and a premise audit of a continuum $l=0$ count for M-FLS with a massless $\sigma$

> **Track:** B · **Task:** B4k step 4 (`repo-m3t`) · **Author:** Claude (Opus 5.5), research-author role · **Date:** 2026-12-10 · **Review status:** unreviewed; cross-provider review pending before any promotion.
> **Nature:** a mathematical and literature artifact. Nothing is computed. No physical axiom, field, coupling or sector is introduced. No register, technical report, earlier B4k/B4s/B2 file or frozen file is edited.
> **Preregistration:** `PREREG_STEP4.md`, SHA-256 `6c78d230…8549e7` (full hash in `PREREG_STEP4.sha256.txt`), recorded at 2026-12-10T12:09:40Z, before the first literature retrieval of this session. It was re-hashed unchanged at the end (§9).

Labels: **[EST]** ESTABLISHED · **[MA]** MODEL_ASSUMPTION · **[DER]** DERIVATION · **[CC]** CONDITIONAL_CONSTRUCTION · **[NUM]** NUMERICAL_OBSERVATION · **[HYP]** HYPOTHESIS · **[OQ]** OPEN_QUESTION.

**Standing N3 scope (applies to every statement unless it says otherwise).** *Q1 statements concern finite real gyroscopic pencils and the two retrieved theorems. Q2 statements concern only the linearization of the M-FLS system (massless real $\sigma$, $\sigma(\infty)=1$; complex $\psi$; flat $\mathbb R^{1,3}$) about the nodeless radial background $\psi=f(r)e^{-i\omega t}$, $0<\omega<1$, restricted to $l=0$ (radial) perturbations in the function space named in §4.1. Nothing is asserted about $l\ge1$, nonlinear, orbital or asymptotic stability, unrestricted 3D dynamics, other models, or the foundational Dynamic-Space Hypothesis.*

## Headline

1. **Q1 verdict (preregistered rule P3, step 1): SPECIAL-CASE-OF-PUBLISHED.** Theorem T is the finite-dimensional, real-coefficient case of the instability index theorem of Bronski, Johnson & Kapitula (arXiv:1207.3764v1, §3, theorem labelled `thm:index`, Theorem 3.1 under the source's numbering), with $\mathcal A=K$, $\mathcal B=G$, $\mathcal C=I$. That theorem's constraint matrix $(\mathcal C-\mathcal B\mathcal A^{-1}\mathcal B)|_{\ker\mathcal A}$ equals $S$ **exactly** (factor 1) (§2.3). Its first-order form ($\mathcal J=\begin{pmatrix}0&I\\-I&-G\end{pmatrix}$, $\mathcal L=\mathrm{diag}(K,I)$) is exactly T's companion matrix and energy form. T also follows from Lin & Zeng, arXiv:1703.04016v4, Theorem 2.3, eq. (2.13), through a few-line identification (§2.4). **T is not new as a theorem.** What B4k added is its own proof, the synthetic control, and the certified evaluations at the B4s settings.
2. **Q2 verdict (preregistered rule P5, step 2): CONTINUUM-COUNT-CONDITIONAL.**
   - *BJK in $L^2$ fails.* Its compactness/no-essential-spectrum premise is **derived to fail** for the $l=0$ M-FLS pencil (§4.3). The $\sigma$ block $-\Delta+2f^2$ has essential spectrum $[0,\infty)$, so $K^{-1}$ is not even bounded on $(\ker K)^\perp\subset L^2$.
   - *Lin–Zeng in an energy space holds.* Every structural hypothesis of Lin–Zeng Theorem 2.3 (H1–H3) is **derived to hold** in the energy space $\mathbf X=H^1_{\rm rad}\times H^1_{\rm rad}\times\dot H^1_{\rm rad}$ (positions) $\times\,(L^2_{\rm rad})^3$ (velocities) (§4.4). The essential reason is that the massless channel is coercive in $\dot H^1$, $\langle(-\Delta+2f^2)w,w\rangle\ge\|w\|_{\dot H^1}^2$, although it has no $L^2$ spectral gap.
   - *Constraint.* The generalized kernel is computed directly (§4.5). The zero-mode index term is $[S^\infty<0]$ with $S^\infty=dQ/d\omega|_{\sigma(\infty)=1}$. It is a genuine bilinear-form value in $\mathbf X$, no longer only a formal projection.
   - *Resulting conditional statement [CC].* Assume (A1) the background family is $C^1$ in $\omega$ into $\mathbf X$, (A2) $\ker K=\mathrm{span}\,\Phi$ in $\mathbf X_{\rm pos}$, and (A3) $dQ/d\omega|_{\sigma(\infty)=1}\neq0$. Then
     $$k_r+2k_c+2k_i^{\le0}=n^-(K|_{\mathbf X_{\rm pos}})-[\,dQ/d\omega|_{\sigma(\infty)=1}<0\,].$$
     If also (A4) $n^-(K|_{\mathbf X_{\rm pos}})=1$ and $dQ/d\omega<0$, the $l=0$ linearization has no eigenvalue off $i\mathbb R$ and no purely imaginary eigenvalue with nonpositive Krein signature, in $\mathbf X$.
   - *Not derived.* (A2), (A3) and (A4) are **assumed**, not derived. The finite-box facts ($n(K_0)=1$, $S_{\rm dir}<0$) and B2's sampled $dQ/d\omega<0$ do not transfer to them by any argument given here.

---

## 1. Question, success and failure conditions (restated before work; fixed in `PREREG_STEP4.md`)

- **Q1.** Is T a special case or a reformulation of a published theorem? Verdicts: SPECIAL-CASE-OF-PUBLISHED / REFORMULATION / NOT-FOUND (rule P3).
- **Q2.** For the continuum $l=0$ linearization, which premises of the identified theorems hold, fail, or remain open? Verdicts: PREMISE-FAILURE-IDENTIFIED / CONTINUUM-COUNT-CONDITIONAL / OPEN (rule P5). Premise statuses: DERIVED-HOLDS / DERIVED-FAILS / ASSUMED / OPEN. ASSUMED is restricted to background-profile model assumptions and spectral-count data. Structural premises cannot be ASSUMED (P4).
- **Success:** each verdict follows mechanically from the rules; premise tables are complete; every reference is retrieved or marked unverified.
- **Failure:** a verdict not following from the rule; a novelty or stability claim beyond scope; a finite-box result used as continuum evidence; an unretrieved source used for a verdict.

## 2. Q1 — Theorem T and the literature

### 2.1 Retrieval record (this session)
| Source | What was retrieved | Readable? | In $\mathcal T$? |
|---|---|---|---|
| Bronski, Johnson, Kapitula, *An instability index theory for quadratic pencils and applications*, arXiv:1207.3764 | abstract page; **full LaTeX source** (`e-print`, v1, file `QuadraticPencil13.tex`, dated 2012-07-16) | yes. Hypotheses and conclusion read in §1 (pencil definition, eq. `e:i1`), §2 (Lemma `l:noessential`), §3 (eqs. `e:h3`–`e:h9`, `e:kindex`, theorem `thm:index`) | **yes** |
| Lin, Zeng, *Instability, index theorem, and exponential trichotomy for Linear Hamiltonian PDEs*, arXiv:1703.04016v4 | abstract page; arXiv HTML full text (characters 0–100000 read) | yes. §2.1 (H1)–(H3), Remarks 2.2, 2.3, §2.4 eqs. (2.10)–(2.13), Theorem 2.3 | **yes** |
| Kapitula–Kevrekidis–Sandstede, Physica D 195 (2004) | not retrieved | — | no (operational gap) |
| Pelinovsky, Proc. R. Soc. A 461 (2005) | not retrieved | — | no (operational gap) |
| Grillakis–Shatah–Strauss, J. Funct. Anal. 74 (1987), 94 (1990) | not retrieved | — | no (operational gap) |
| Kollár–Miller, SIAM Review 56 (2014) | not retrieved | — | no (operational gap) |
| Kapitula–Promislow (Springer 2013) | not retrieved | — | no (operational gap) |

The arXiv PDF of 1207.3764 could not be parsed (no PDF text tool in the sandbox). The TeX source was read instead. Theorem numbers are therefore inferred from the source's numbering scheme (`\newtheorem{theorem}{Theorem}[section]`, and `thm:index` is the first `theorem` environment in §3). The published version (Commun. Math. Phys., per the task's candidate list) was **not** retrieved; its numbering and bibliographic data are unverified. For Lin–Zeng the journal version (stated on arXiv as "To appear in Memoirs AMS") was not retrieved; numbers refer to arXiv v4.

### 2.2 The BJK theorem as read [EST: arXiv:1207.3764v1, §3, `thm:index`]
- Setting: $\mathcal P_2(\lambda)=\mathcal A+\lambda\mathcal B+\lambda^2\mathcal C$ on a Hilbert space $X$, with $\mathcal A,\mathcal C$ self-adjoint and $\mathcal B$ skew-symmetric (eq. `e:i1`).
- Hypotheses:
  - (h1) the compactness assumption of Lemma `l:noessential`: $(P^\perp\mathcal AP^\perp)^{-1}P^\perp\mathcal BP^\perp$ and $(P^\perp\mathcal AP^\perp)^{-1}P^\perp\mathcal CP^\perp$ are compact on $\ker(\mathcal A)^\perp$;
  - (h2) there is a positive self-adjoint $\mathcal S$ with dense $X_{\mathcal S}$, such that $\mathcal B,\mathcal C$ are $\mathcal S$-compact and $\mathcal A$ has an $\mathcal S$-compact resolvent;
  - (h3) $\mathcal C$ is invertible;
  - (i) $\mathcal B|_{\ker\mathcal A}=0_{z(\mathcal A)}$, meaning $\mathcal B a_0\in\ker(\mathcal A)^\perp$ for $a_0\in\ker\mathcal A$ (source, text before `e:h3`);
  - (ii) $\mathbf D:=(\mathcal C-\mathcal B\mathcal A^{-1}\mathcal B)|_{\ker\mathcal A}$ is invertible.
- Conclusion: $k_r+k_c+k_i^-=n(\mathcal A)+n(\mathcal C)-n(\mathbf D)$.
  - $k_r$ counts positive real eigenvalues and $k_c$ counts complex eigenvalues with positive real part, both with multiplicity.
  - $k_i^-=\sum_{\lambda\in i\mathbb R}k_i^-(\lambda)$, where $k_i^-(\lambda)=n(\mathcal L|_{E_\lambda})$ for the first-order linearization, equivalently eq. `e:kindex`.
- First-order linearization used in the proof (source, eqs. `e:h4a` ff.): $\mathcal L=\mathrm{diag}(\mathcal A,\mathcal C^{-1})$, with $\ker\mathcal L=(\ker\mathcal A,0)$ and $\mathcal J^{-1}\ker\mathcal L=\{(-\mathcal Ba_0,a_0)\}$. This identifies $\mathcal J=\begin{pmatrix}0&I\\-I&-\mathcal B\end{pmatrix}$, since then $\mathcal J(-\mathcal Ba_0,a_0)=(a_0,0)$.

### 2.3 Premise map and constraint identity [DER; premises: T's (F), (S), (Ker), (C); §2.2 as read]
Set $\mathcal A=K$, $\mathcal B=G$, $\mathcal C=I$ on $X=\mathbb C^n$ with the standard inner product.

| T premise / object | BJK premise / object | Status of the implication |
|---|---|---|
| (F) $\dim=n<\infty$ | (h1), (h2) | Every operator on $\mathbb C^n$ is compact; take $\mathcal S=I$. Holds. |
| (S) $K=K^\top$, $G=-G^\top$ real | $\mathcal A,\mathcal C$ self-adjoint, $\mathcal B$ skew | Holds. |
| — | (h3) $\mathcal C=I$ invertible | Holds. |
| (Ker) $\ker K=\mathrm{span}\,\Phi$, $\Phi$ real | (i) $\langle G\Phi,\Phi\rangle=0$ | Holds, because $G$ is real skew and $\Phi$ real. |
| (C) $S\ne0$ | (ii) $\mathbf D$ invertible | Equivalent, because $\mathbf D=S$ (below). |
| companion $A=\begin{pmatrix}0&I\\-K&-G\end{pmatrix}$, energy form $E=\mathrm{diag}(K,I)$ | $\mathcal J\mathcal L$ with $\mathcal L=\mathrm{diag}(K,I)$ | $\mathcal J\mathcal L=\begin{pmatrix}0&I\\-K&-G\end{pmatrix}=A$ and $\mathcal L=E$, **identically**. |
| $k_i^-=\sum_{\mu>0}n(\mathcal E|_{\mathcal G(i\mu)})$ | $k_i^-{}^{\rm BJK}=\sum_{\lambda\in i\mathbb R}n(\mathcal L|_{E_\lambda})$ | Same form. BJK sums over $\pm i\mu$ (and $\lambda=0$ contributes $0$ by eq. `e:kindex`). Conjugation gives $n$ equal at $\pm i\mu$ (T's proof, imaginary blocks), so $k_i^-{}^{\rm BJK}=2k_i^-$. |
| $k_c$ counts $\mathrm{Re},\mathrm{Im}>0$ | $k_c^{\rm BJK}$ counts $\mathrm{Re}>0$, non-real | Real coefficients pair $\lambda,\bar\lambda$ with equal multiplicity, so $k_c^{\rm BJK}=2k_c$. |
| $n(K)$ | $n(\mathcal A)+n(\mathcal C)=n(K)+0$ | Holds. |

*Constraint identity.*
- $\mathcal A^{-1}\mathcal Ba_0$ denotes the solution of eq. `e:h3`, $\mathcal Aa_1=-\mathcal Ba_0$, up to sign. In T's notation $KX_1=-G\Phi$, so $K^{-1}G\Phi=-X_1$ modulo $\ker K$.
- Hence $\mathbf D=\langle(I-GK^{-1}G)\Phi,\Phi\rangle=|\Phi|^2+\langle GX_1,\Phi\rangle=\langle\Phi,\Phi+GX_1\rangle=S$, using real entries.
- The $\ker K$ ambiguity drops out because $\langle G\Phi,\Phi\rangle=0$.
- Cross-check against BJK's own chain computation: their $\mathcal L$-value on the chain vector $(-\mathcal A^{-1}\mathcal Ba_0,\mathcal Ca_0)=(X_1,\Phi)$ is $\langle KX_1,X_1\rangle+|\Phi|^2=S$. This is T's Lemma 5 Gram entry.
- Hence, under T's premises, BJK's conclusion reads $k_r+2k_c+2k_i^-=n(K)-[S<0]$. This is exactly T.

**Q1 verdict, by rule P3 step 1.** Conditions (a) premises implied after trivial identification, (b) identical conclusion, and (c) constraint equal to $S$ with factor 1 all hold. **SPECIAL-CASE-OF-PUBLISHED** (BJK arXiv:1207.3764v1, §3 Theorem 3.1/`thm:index`). [DER] confidence: high for the mathematical correspondence. Medium for the printed theorem number in the journal version, which was not retrieved.

### 2.4 Second correspondence: Lin–Zeng Theorem 2.3 [DER; premises (F), (S), (Ker), (C); EST: arXiv:1703.04016v4 §2.1, Thm 2.3, eqs. (2.10)–(2.13)]
- Take $X=\mathbb R^{2n}$, $L=E=\mathrm{diag}(K,I)$ and $J=\begin{pmatrix}0&I\\-I&-G\end{pmatrix}$. Then $J^\top=-J$, so (H1) holds, and $JL=A$.
- (H2) holds with $X_\pm$ the spectral subspaces of $E$.
- (H3) holds by their Remark 2.3, since $\dim\ker L<\infty$.
- Their (2.13) is $k_r+2k_c+2k_i^{\le0}+k_0^{\le0}=n^-(L)=n(K)$.
- Two few-line identifications:
  - $k_i^{\le0}=k_i^-$, because $\mathcal E$ is nondegenerate on each $\mathcal G(i\mu)$ (T, Lemma 3(iii)).
  - $k_0^{\le0}=n^{\le0}(\langle L\cdot,\cdot\rangle|_{E_0/\ker L})=n^{\le0}(S)=[S<0]$ under (C), by T, Lemma 5.
- This also satisfies rule P3 step 1. The verdict is unchanged: one verdict, SPECIAL-CASE-OF-PUBLISHED.

### 2.5 What remains specific to B4k [DER]
T's proof, the 240+240 synthetic control, the exact-arithmetic certification at the B4s settings, and Corollary T0 (the nonsingular rounded $K_0^{\rm fl}$) are B4k's work. The **theorem** is not new. No novelty is claimed for any of it.

---

## 3. Q2 setting — the continuum $l=0$ problem [MA, unchanged from B4s §2.1–2.5]

The M-FLS equations, the background (M2), the linearization $\ddot X+G\dot X+KX=0$ with
$$K=\begin{pmatrix}L_\omega&0&2\sqrt2\sigma_0f\\0&L_\omega&0\\2\sqrt2\sigma_0f&0&-\Delta+2f^2\end{pmatrix},\qquad G=\begin{pmatrix}0&2\omega&0\\-2\omega&0&0\\0&0&0\end{pmatrix},\qquad L_\omega=-\Delta+\sigma_0^2-\omega^2,$$
and the phase mode $\Phi=(0,\sqrt2f,0)$, $K\Phi=0$, are taken verbatim from B4s §2.2–2.6. $l=0$ means radial functions on $\mathbb R^3$. Translations are $l=1$ and are excluded. $0<\omega<1$.

## 4. Q2 derivations

### 4.1 Function spaces [DER; premises M1, M2]
- **$L^2$ setting:** $X=(L^2_{\rm rad}(\mathbb R^3))^3$ for the pencil, as in BJK.
- **Energy setting:** $\mathbf X_{\rm pos}=H^1_{\rm rad}\times H^1_{\rm rad}\times\dot H^1_{\rm rad}$ and $\mathbf X=\mathbf X_{\rm pos}\times(L^2_{\rm rad})^3$ (position, velocity). $\dot H^1_{\rm rad}(\mathbb R^3)$ is the completion of radial $C_c^\infty$ under $\|\nabla w\|_2$. It is a real Hilbert space continuously embedded in $L^6$ by Sobolev's inequality [EST, standard: Lieb & Loss, *Analysis*, 2nd ed., AMS 2001, Thm 8.3; not retrieved].
- **Why $\mathbf X$ is a legitimate energy space.** The second variation of the M-FLS energy about the background, in the variables of B4s D2, is $\tfrac12\langle E y,y\rangle=\tfrac12(|\dot X|^2+\langle KX,X\rangle)$. It is finite on $\mathbf X$ (§4.4). Positions in $\dot H^1$ for $w=\delta\sigma$ preserve $\sigma(\infty)=1$, in the sense that $w\to0$ in $L^6$. They admit Coulomb-type tails $w\sim c/r$, i.e. a change of the $\sigma$ "charge" $C$, which have finite gradient energy. Requiring $w\in L^2$ would exclude those tails, even though they cost finite energy. **Status of the space choice: DERIVED-HOLDS** in the sense of P4: the space carries finite quadratic energy and is consistent with $\sigma(\infty)=1$. It is a *choice*. The count obtained below is a statement in $\mathbf X$, not in every conceivable space.

### 4.2 Profile tails [DER; premises M2 ($f>0$, $f\to0$, $\sigma_0\to1$, smooth) and $0<\omega<1$]
- For large $r$, $(rf)''=(\sigma_0^2-\omega^2)(rf)$ with $\sigma_0^2-\omega^2\to1-\omega^2>0$. Standard linear ODE asymptotics give decay of $f$ as $e^{-(\sqrt{1-\omega^2}-\epsilon)r}$ for every $\epsilon>0$ (the decaying solution is selected by $f\to0$).
- Then $\Delta\sigma_0=2f^2\sigma_0$ has an exponentially small source. Outside it, $\sigma_0=1-C/r+O(e^{-cr})$ with $C=\frac1{4\pi}\int2f^2\sigma_0\,d^3x$.
- Consequences used below:
  - $f\in L^\infty\cap L^p$ for all $p\ge1$, and $f\to0$;
  - $\sigma_0$ is bounded;
  - $\sigma_0^2-1=O(1/r)\to0$.
- **Status: DERIVED-HOLDS** (sketch; confidence high).

### 4.3 Essential spectrum and the BJK premises [DER; premises §3, §4.2]
- **$\psi$ channels.** $L_\omega=-\Delta+1-\omega^2+(\sigma_0^2-1)$. The potential $\sigma_0^2-1$ is bounded and tends to 0, so it is relatively compact with respect to $-\Delta$. By Weyl's theorem, $\sigma_{\rm ess}(L_\omega)=[1-\omega^2,\infty)$ [EST, standard: Reed & Simon, *Methods of Modern Mathematical Physics IV*, Academic Press 1978, §XIII.4; not retrieved].
- **$\sigma$ channel.** $-\Delta+2f^2$ on $L^2_{\rm rad}$ has $\sigma_{\rm ess}=[0,\infty)$ by the same argument. It is also $\ge0$ with no eigenvalue at $0$: if $(-\Delta+2f^2)w=0$ then $\int|\nabla w|^2+2f^2w^2=0$, so $w=0$.
- The off-diagonal coupling $2\sqrt2\sigma_0f$ is bounded and decays exponentially, hence it is relatively compact. So $\sigma_{\rm ess}(K)=[0,\infty)$ on $(L^2_{\rm rad})^3$: the threshold of the massless channel is $0$.
- **Consequences for BJK.**
  - (h2) asks for an $\mathcal S$-compact resolvent of $\mathcal A=K$. With nonempty $\sigma_{\rm ess}(K)$ in $L^2$, the resolvent is not compact.
  - (h1) asks for $(P^\perp KP^\perp)^{-1}$ compact on $(\ker K)^\perp$. Here $0\in\sigma_{\rm ess}(K)$, so $(P^\perp KP^\perp)^{-1}$ is **not even bounded**, by a Weyl sequence of $W$-channel functions supported far out with energy $\to0$.
  - Directly: under (h1), Lemma `l:noessential` gives a pencil spectrum with point spectrum only. But $\lambda=ik$, $k\in\mathbb R$, is in the essential spectrum of the pencil via $W$-channel Weyl sequences, since $-k^2+(-\Delta+2f^2)$ is not boundedly invertible.
- **Status of BJK (h1), (h2) in $L^2_{\rm rad}$: DERIVED-FAILS.** This holds already because of the $\psi$ channels' continuous spectrum. The massless channel adds the failure of boundedness of $K^{-1}$ at $0$.
- **BJK in $\mathbf X$.** BJK's setting needs $\mathcal C=I$ self-adjoint on the *same* Hilbert space as $\mathcal A$. A pencil with nonempty essential spectrum violates the conclusion of Lemma `l:noessential` in any space where the Weyl sequences above are admissible. I assessed BJK only in $L^2_{\rm rad}$ and mark its status there.

### 4.4 Lin–Zeng hypotheses in $\mathbf X$ [DER; premises §3, §4.1, §4.2; EST: arXiv:1703.04016v4 §2.1, Remarks 2.2, 2.3]
Write $y=(X,Y)\in\mathbf X$, $L=\mathrm{diag}(K,I):\mathbf X\to\mathbf X^*$ and $J=\begin{pmatrix}0&I\\-I&-G\end{pmatrix}:\mathbf X^*\supset D(J)\to\mathbf X$, so that $JL$ is the companion operator ($\dot y=JLy$). The spaces are real, and the radial subspace is invariant under all operators, so everything restricts to $l=0$.

**(H2), boundedness and symmetry.**
- $\langle KX,X\rangle$ is a sum of four kinds of term:
  - $\int|\nabla u|^2+(\sigma_0^2-\omega^2)u^2$, the same for $v$ (bounded on $H^1$, since $\sigma_0$ is bounded);
  - $\int|\nabla w|^2$;
  - $\int2f^2w^2\le2\|f\|_{3}^2\|w\|_6^2$;
  - $4\sqrt2\int\sigma_0fuw\le C\|f\|_3\|u\|_2\|w\|_6$ (Hölder with $\tfrac13+\tfrac12+\tfrac16=1$).
- So $L$ is bounded and symmetric. **DERIVED-HOLDS.**

**(H2), decomposition with a positive lower bound $\delta$.**
- Split $L=L_0+L_c$, where
  $$L_0=\mathrm{diag}(-\Delta+1-\omega^2,\ -\Delta+1-\omega^2,\ -\Delta,\ I,I,I).$$
  - $L_0$ is coercive on $\mathbf X$: $\langle L_0y,y\rangle\ge\min(1-\omega^2,1)\|y\|^2_{\mathbf X}$, using $0<\omega<1$ and $\|w\|_{\dot H^1}^2=\int|\nabla w|^2$.
  - **This is where the massless channel is harmless in $\mathbf X$, though not in $L^2$.**
- $L_c$ collects $(\sigma_0^2-1)$ on $u,v$, $2f^2$ on $w$, and the $u$–$w$ coupling. Each is a compact form on $\mathbf X$:
  - Split each coefficient as $V=V\chi_R+V(1-\chi_R)$.
  - The inner part is compact by Rellich on $B_R$. This uses $\dot H^1\hookrightarrow H^1(B_R)$, because $L^6(B_R)\subset L^2(B_R)$.
  - The outer part has form norm $\le\sup_{r>R}|\sigma_0^2-1|$ (for $u,v$), $\le2\|f\|_{L^3(r>R)}^2$ (for $w$), and $\le C\|f\|_{L^3(r>R)}$ (coupling). All of these tend to $0$ as $R\to\infty$ by §4.2.
  - A norm limit of compact operators is compact.
- Let $\mathbb L$ be the Riesz representative of $L$ on $\mathbf X$. Then $\mathbb L$ is coercive plus compact and self-adjoint, so $\sigma_{\rm ess}(\mathbb L)\subset[c,\infty)$ with $c=\min(1-\omega^2,1)>0$ [Weyl; EST standard, not retrieved].
- Hence $\sigma(\mathbb L)\cap(-\infty,c/2]$ consists of finitely many eigenvalues of finite multiplicity. So $n^-(L)<\infty$, $\dim\ker L<\infty$, and $\sigma(\mathbb L)\cap[-\delta',\delta']\subset\{0\}$ for some $\delta'>0$.
- By Lin–Zeng Remark 2.2 (as read: "(H2) is equivalent to … $\sigma(\mathbb L)\cap[-\delta',\delta']\subset\{0\}$ and $\dim(\Pi_{-\delta'}X)<\infty$"), **(H2) DERIVED-HOLDS.** Confidence: high for the argument. The compactness step is a sketch of a standard argument.

**(H3).** $\dim\ker L<\infty$ (above), so (H3) holds by Lin–Zeng Remark 2.3 ("(H3) is automatically satisfied if $\dim\ker L<\infty$"). **DERIVED-HOLDS.**

**(H1) $J^*=-J$.**
- Identify $(L^2)^*$ with $L^2$, so $\mathbf X^*=\mathbf X_{\rm pos}^*\times(L^2)^3$.
- Take $D(J)=\{(a,b):b\in\mathbf X_{\rm pos}\cap L^2,\ a\in\mathbf X_{\rm pos}^*\cap L^2\}$ and $J(a,b)=(b,-a-Gb)$.
- For $(a,b)\in D(J)$ and $(c,d)\in\mathbf X^*$:
  $$\langle(c,d),J(a,b)\rangle=\langle c,b\rangle-(d,a)+(Gd,b).$$
  This is a bounded functional of $(a,b)\in\mathbf X^*$ iff $d\in\mathbf X_{\rm pos}$ and $c+Gd\in L^2$, i.e. $c\in L^2$. In that case it equals $\langle(a,b),(-d,c+Gd)\rangle=\langle(a,b),-J(c,d)\rangle$.
- So $D(J^*)=D(J)$ and $J^*=-J$. The off-diagonal blocks are the closed, densely defined inclusion $L^2\supset\mathbf X_{\rm pos}\cap L^2\to\mathbf X_{\rm pos}$ and its adjoint. $C_c^\infty$ is dense in all the spaces involved.
- **DERIVED-HOLDS** (sketch; confidence medium-high: the domain bookkeeping is standard but written briefly).

### 4.5 Generalized kernel and the constraint scalar [DER; premises §4.4, (A1), (A2), (A3)]
- **Kernel.** $JL(X,Y)=(Y,-KX-GY)$. So $\ker JL=\{(X,0):KX=0\}=\ker L$. Under **(A2)** $\ker K|_{\mathbf X_{\rm pos}}=\mathrm{span}\,\Phi$, this is $\mathrm{span}\,v_0$ with $v_0=(\Phi,0)$. $\Phi\in\mathbf X_{\rm pos}$ by §4.2.
- **Range.** $K:\mathbf X_{\rm pos}\to\mathbf X_{\rm pos}^*$ is coercive plus compact and symmetric, hence Fredholm of index 0. Its range is the annihilator of $\ker K$. This is the closed-range property that B4s D5 could not use in $L^2$; it holds in $\mathbf X_{\rm pos}$.
- **First chain vector.** $JL(X,Y)=v_0$ requires $Y=\Phi$ and $KX=-G\Phi=(-2\sqrt2\omega f,0,0)$. The right side annihilates $\Phi$, so a solution $X_1\in\mathbf X_{\rm pos}$ exists, unique modulo $\Phi$. Then $v_1=(X_1,\Phi)\in\mathbf X$, because $\Phi\in L^2$.
  - Under **(A1)** ($\omega\mapsto(f,\sigma_0-1)$ is $C^1$ into $H^1_{\rm rad}\times\dot H^1_{\rm rad}$), $X_1^\infty=-(\sqrt2\partial_\omega f,0,\partial_\omega\sigma_0)$ is such a solution (B4s D5a). Its $W$ part $\partial_\omega\sigma_0\sim-C'(\omega)/r$ lies in $\dot H^1$, since $\int r^{-4}r^2dr<\infty$.
- **Second chain vector.** $JL(X,Y)=v_1+cv_0$ requires $Y=X_1+c\Phi$ and $KX=-\Phi-GX_1-cG\Phi$.
  - (a) The velocity $Y$ must lie in $L^2$. Its $W$ component is $(X_1)_W$, which is not in $L^2$ if its monopole tail is nonzero ($C'(\omega)\neq0$, B4s D5a).
  - (b) Solvability needs the right side to annihilate $\Phi$, i.e. $-\langle\Phi,\Phi+GX_1\rangle=-S=0$.
  - Under **(A3)** $S\neq0$, (b) already fails, **whatever the tail**. So no second chain vector exists, and $E_0=\mathrm{span}\{v_0,v_1\}$. More precisely, $\ker(JL)^3=\ker(JL)^2=\mathrm{span}\{v_0,v_1\}$.
  - This replaces the open "continuum Jordan structure" question of B4s OQ 5 / B4S-24 *in $\mathbf X$ and under (A2), (A3)*. If $C'(\omega)\neq0$, (a) alone also stops the chain. Then even $S=0$ would not lengthen it in $\mathbf X$, consistent with B4s D5a.
- **Constraint scalar.**
  $$\langle Lv_1,v_1\rangle=\langle KX_1,X_1\rangle+\|\Phi\|_2^2=-\langle G\Phi,X_1\rangle+\|\Phi\|_2^2=\langle\Phi,\Phi+GX_1\rangle=:S^\infty .$$
  - With $X_1=X_1^\infty$ (A1), $S^\infty=2\int f^2+4\omega\int f\partial_\omega f=\partial_\omega\big(2\omega\int f^2\big)=dQ/d\omega|_{\sigma(\infty)=1}$, with B2's convention $Q=2\omega\int f^2d^3x$.
  - All integrals are of exponentially decaying functions, and the duality pairing $\langle KX_1,X_1\rangle$ is the bounded form of §4.4. **No boundary term at infinity arises.** The formal projection of B4s D5a is therefore an exact form value in $\mathbf X$.
  - Changing $X_1\mapsto X_1+c\Phi$ leaves $S^\infty$ unchanged, because $\langle\Phi,G\Phi\rangle=0$.
- Hence $k_0^{\le0}=n^{\le0}(S^\infty)=[S^\infty<0]$ under (A3).

### 4.6 The conditional count [CC; Lin–Zeng Thm 2.3 (2.13) + §§4.1–4.5; premises: M1, M2, $0<\omega<1$, (A1), (A2), (A3)]
$$k_r+2k_c+2k_i^{\le0}=n^-\big(K|_{\mathbf X_{\rm pos}}\big)-\big[\,dQ/d\omega|_{\sigma(\infty)=1}<0\,\big]\quad\text{for the }l=0\text{ linearization in }\mathbf X .$$
- Here $k_i^{\le0}$ counts purely imaginary eigenvalues $i\mu$, $\mu>0$, with nonpositive $L$-signature. This includes eigenvalues embedded in the continuous spectrum, which is all of $i\mathbb R$ here; Lin–Zeng count those (their §2.4 and Remark 2.10, as read).
- **Corollary [CC; add (A4)]:** if $n^-(K|_{\mathbf X_{\rm pos}})=1$ and $dQ/d\omega|_{\sigma(\infty)=1}<0$, then $k_r=k_c=k_i^{\le0}=0$. No $l=0$ eigenvalue of $JL$ lies off $i\mathbb R$, and every nonzero purely imaginary eigenvalue has positive-definite energy on its generalized eigenspace.
- **What this does not imply.**
  - It says nothing about nonlinear, orbital or asymptotic stability. Lin–Zeng also give exponential trichotomy, but I did not assess it.
  - It says nothing about $l\ge1$, unrestricted 3D perturbations, other function spaces, or the foundational hypothesis.
  - It does not decide (A2)–(A4).
  - It does not involve the finite box. The box facts $n(K_0)=1$ and $S_{\rm dir}<0$ at 13 settings (B4k REPORT_STEP2/3/3b, cited not recomputed) and B2's $dQ/d\omega<0$ at sampled $\omega$ (B2 §7, B4s §6) are **NUMERICAL_OBSERVATIONs about other operators and other scalars**: Dirichlet-box matrices, and $S_{\rm dir}\ne dQ/d\omega$ by 4.9–26.5% (B4s D5b). No transfer argument from them to (A2)–(A4) is derived here. They are consistent with (A3), (A4) at the sampled $\omega$, nothing more.

### 4.7 Premise tables and the Q2 verdict

**BJK Theorem 3.1 (`thm:index`), assessed in $X=(L^2_{\rm rad})^3$, $\mathcal A=K$, $\mathcal B=G$, $\mathcal C=I$:**
| BJK premise | Status | Where |
|---|---|---|
| $\mathcal A,\mathcal C$ self-adjoint, $\mathcal B$ skew | DERIVED-HOLDS (formally; $K$ self-adjoint on $H^2$-type domain, standard) | §3 |
| (h1) $(P^\perp\mathcal AP^\perp)^{-1}P^\perp\mathcal CP^\perp$ compact | **DERIVED-FAILS** ($0\in\sigma_{\rm ess}(K)$ from the massless channel; $\psi$ channels give nonempty $\sigma_{\rm ess}$) | §4.3 |
| (h2) $\mathcal A$ has $\mathcal S$-compact resolvent | **DERIVED-FAILS** ($\sigma_{\rm ess}(K)=[0,\infty)\ne\emptyset$) | §4.3 |
| (h3) $\mathcal C$ invertible | DERIVED-HOLDS | — |
| (i) $\langle G\Phi,\Phi\rangle=0$ | DERIVED-HOLDS | §2.3 |
| (ii) $\mathbf D\ne0$ | ASSUMED (= A3; not reached, since (h1), (h2) fail) | — |

**Lin–Zeng Theorem 2.3, assessed in $\mathbf X=H^1_{\rm rad}\times H^1_{\rm rad}\times\dot H^1_{\rm rad}\times(L^2_{\rm rad})^3$, $L=\mathrm{diag}(K,I)$, $J=\begin{pmatrix}0&I\\-I&-G\end{pmatrix}$:**
| Premise (task-required items included) | Category (P4) | Status | Where |
|---|---|---|---|
| Energy/function space; $\sigma$ in $\dot H^1$; consistency with $\sigma(\infty)=1$ | structural | DERIVED-HOLDS | §4.1 |
| Profile tails: $f$ exponential; $\sigma_0-1=-C/r+O(e^{-cr})$ | structural | DERIVED-HOLDS | §4.2 |
| Essential spectrum: $\psi$ threshold $1-\omega^2>0$ (needs $\omega<1$); $\sigma$ threshold $0$ in $L^2$ | structural | DERIVED (in $L^2$: gap **fails** at $0$; in $\mathbf X$: replaced by coercivity, which holds) | §4.3, §4.4 |
| (H1) $J^*=-J$ | structural | DERIVED-HOLDS | §4.4 |
| (H2) $L$ bounded symmetric | structural | DERIVED-HOLDS | §4.4 |
| (H2) $X_-\oplus\ker L\oplus X_+$, $n^-<\infty$, $\delta>0$ | structural | DERIVED-HOLDS | §4.4 |
| (H3) / $\dim\ker L<\infty$ | structural | DERIVED-HOLDS | §4.4 |
| Closed range of $K$ in $\mathbf X_{\rm pos}$ (used for $E_0$) | structural | DERIVED-HOLDS | §4.5 |
| Translations excluded | — | DERIVED-HOLDS ($l=1$; radial subspace invariant) | §3 |
| (A1) background $C^1$ in $\omega$ into $H^1\times\dot H^1$ | background MA, category (i) | ASSUMED | §4.5 |
| (A2) $\ker K|_{\mathbf X_{\rm pos,rad}}=\mathrm{span}\,\Phi$ (phase mode only) | spectral data, category (ii) | ASSUMED | §4.5 |
| (A3) constraint $S^\infty=dQ/d\omega|_{\sigma(\infty)=1}\neq0$; identification with $S$ | spectral data (ii); identification DERIVED-HOLDS | ASSUMED (nonvanishing) | §4.5 |
| (A4, corollary only) $n^-(K|_{\mathbf X_{\rm pos,rad}})=1$ and $dQ/d\omega<0$ | spectral data (ii) | ASSUMED | §4.6 |

No structural premise is OPEN or ASSUMED.

**Q2 verdict, by rule P5.**
- Step 1 does not apply: Lin–Zeng has no DERIVED-FAILS premise in $\mathbf X$, so not every theorem in $\mathcal T$ fails.
- Step 2 applies: Lin–Zeng has every premise DERIVED-HOLDS or admissibly ASSUMED.
- **CONTINUUM-COUNT-CONDITIONAL.** It is conditional on (A1)–(A3), and for the zero count also on (A4).

**What the finite-box count does not imply** (recorded even though the verdict is not PREMISE-FAILURE-IDENTIFIED):
- It does not imply (A2)–(A4). Box spectra of $K_0$ with a Dirichlet wall for $W$ approximate an operator whose $L^2$ essential spectrum starts at $0$. The box's lowest $W$-channel eigenvalues ($\sim(\pi/r_{\max})^2$) are discretizations of continuous spectrum, not of eigenvalues. Whether $n^-$ and $\dim\ker$ of the box matrices converge to those of $K|_{\mathbf X_{\rm pos}}$ is **OPEN** (OQ-1).
- In particular, the GSS-type statements in B2-22/B2-23 are not supported by the box results.

---

## 5. Model-assumptions register (neutrality standard §3)
| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Two continuous fields $(\sigma,\psi)$, massless real $\sigma$, $\sigma(\infty)=1$, complex $\psi$ with $U(1)$ | `IMPOSED` | B4s §2.1 M1; `docs/Faza_A_B…` §3.2 |
| Mathematical model | M-FLS equations; nodeless radial stationary background; $l=0$ linearization $\ddot X+G\dot X+KX=0$ | `IMPOSED` (ansatz) + `DERIVED` (linearization) | B4s §2.2–2.5 |
| Function space | $\mathbf X=H^1\times H^1\times\dot H^1\times L^2$ (radial) | `IMPOSED` (choice, argued as energy space §4.1) | this report §4.1 |
| Discretization / regulator / boundary | none (continuum). Box results cited only as contrast | `NOT APPLICABLE` | — |
| Other numerical choices | none; no computation run | `NOT APPLICABLE` | — |
| Excitation ladder | X0 radial ansatz + $l=0$ perturbations · X1 existence assumed (A1; B2/A–B numerics, not re-established) · X2 NOT ESTABLISHED · X3 **conditional** spectral criterion in $\mathbf X$ (§4.6), premises (A1)–(A4) not established · X4, X5 NOT ESTABLISHED | mixed | §4.6 |
| Geometric facets | dimensionality 3+1, flat background, Lorentz structure: `IMPOSED`; no effective-metric statement | `IMPOSED` | B4s §2.1 |
| Result type | **conditional construction** (spectral index count conditional on (A1)–(A4)) + literature identification | | |
| Scope sentence (N3) | "This result holds for the $l=0$ linearization of M-FLS about the nodeless radial background with $0<\omega<1$, in the energy space $\mathbf X$, under (A1)–(A3) (and (A4) for the zero count); it is a linear spectral statement only." | | |

## 6. Claims table
| # | Statement | Label | Evidence / premises | N3 scope | Confidence |
|---|---|---|---|---|---|
| C1 | BJK `thm:index` (arXiv:1207.3764v1 §3) gives $k_r+k_c+k_i^-=n(\mathcal A)+n(\mathcal C)-n((\mathcal C-\mathcal B\mathcal A^{-1}\mathcal B)|_{\ker\mathcal A})$ under (h1)–(h3), (i), (ii) | EST | retrieved TeX source | quadratic pencils, hypotheses as stated | high (text); medium (journal numbering) |
| C2 | Under T's premises and $\mathcal A=K,\mathcal B=G,\mathcal C=I$, BJK's hypotheses hold, $\mathcal JL$ = T's companion matrix, $\mathcal L$ = T's energy form, and $\mathbf D=S$ exactly; BJK's conclusion is T | DER | §2.3; premises (F),(S),(Ker),(C) | finite real gyroscopic pencils | high |
| C3 | Lin–Zeng Thm 2.3 (2.13) also yields T after the identifications $k_i^{\le0}=k_i^-$, $k_0^{\le0}=[S<0]$ | DER | §2.4; T Lemmas 3(iii), 5 | finite real gyroscopic pencils | high |
| C4 | Q1 verdict: SPECIAL-CASE-OF-PUBLISHED; T not novel as a theorem | DER (rule P3) | C2 | Theorem T | high |
| C5 | On $(L^2_{\rm rad})^3$, $\sigma_{\rm ess}(K)=[0,\infty)$; the $\sigma$-channel threshold is 0 and the $\psi$ thresholds are $1-\omega^2$ | DER | §4.3; Weyl's theorem (standard, not retrieved) | M-FLS $l=0$, $0<\omega<1$ | high |
| C6 | BJK's compactness premises fail for the $l=0$ M-FLS pencil in $L^2_{\rm rad}$ | DER | C5 | same | high |
| C7 | In $\mathbf X$, Lin–Zeng (H1)–(H3) hold; the massless channel is coercive in $\dot H^1$ | DER | §4.4 (sketch) | same, in $\mathbf X$ | high ((H2),(H3)); medium-high ((H1) domains) |
| C8 | Under (A2), (A3): $E_0=\mathrm{span}\{(\Phi,0),(X_1,\Phi)\}$ in $\mathbf X$; $\langle Lv_1,v_1\rangle=S^\infty$; under (A1) $S^\infty=dQ/d\omega|_{\sigma(\infty)=1}$ exactly, no boundary terms | DER | §4.5 | same, in $\mathbf X$ | high |
| C9 | Conditional count $k_r+2k_c+2k_i^{\le0}=n^-(K|_{\mathbf X_{\rm pos}})-[dQ/d\omega<0]$; zero under (A4) | CC | C7, C8, Lin–Zeng Thm 2.3 | $l=0$, $\mathbf X$, linear spectral only | high (given premises) |
| C10 | Q2 verdict: CONTINUUM-COUNT-CONDITIONAL | DER (rule P5) | §4.7 tables | as C9 | high |
| C11 | (A2)–(A4) are not derived; transfer from the Dirichlet-box $n(K_0)=1$, $S_{\rm dir}<0$ and B2's sampled $dQ/d\omega<0$ is not established | OQ | §4.6, §4.7 | M-FLS $l=0$ | high |
| C12 | GSS/KKS/Pelinovsky/Kollár–Miller/Kapitula–Promislow were not retrieved; their exact premises were not assessed | — (operational gap) | §2.1 | — | — |

## 7. Open questions
- **OQ-1.** Do $n^-$ and $\dim\ker$ of the Dirichlet-box $K_0$ converge to those of $K|_{\mathbf X_{\rm pos,rad}}$? This needs a transfer argument, e.g. form-convergence or min–max on $\dot H^1$ with a wall.
- **OQ-2.** Is (A2) true, i.e. is the radial kernel of $K$ in $\mathbf X_{\rm pos}$ exactly $\mathrm{span}\,\Phi$? This is a nondegeneracy statement for a coupled system with a massless channel.
- **OQ-3.** Is $dQ/d\omega|_{\sigma(\infty)=1}<0$ on the whole branch? B2 gives sampled numerics only.
- **OQ-4.** What do GSS (1987/1990), KKS (2004) and Pelinovsky (2005) require exactly, once retrieved? Do they need an $L^2$ spectral gap that fails here?
  - A literature search this session found only **secondary** descriptions of GSS's spectral assumption ("one simple negative eigenvalue, kernel from the symmetry, rest of the spectrum positive and bounded away from zero"). Examples are Varholm–Wahlén–Walsh, arXiv:1811.08024, and other papers that apply GSS. The GSS text itself and the KKS Physica D text are behind publisher pages and were not retrieved.
  - These secondary descriptions are not used for any verdict. If that reading is right and the gap is meant in $L^2$, §4.3 shows it fails for the massless channel. Whether GSS's abstract framework allows a $\dot H^1$-type energy space, in which the coercivity of §4.4 would play the role of the gap, is open.
- **OQ-5.** Does Lin–Zeng's exponential trichotomy, or any nonlinear result, apply? Not assessed. No orbital or nonlinear claim is made.
- **OQ-6.** Is the count space-dependent? For example, is $n^-(K)$ in $\dot H^1$ for $W$ equal to $n^-$ of the $L^2$ quadratic form on its form domain? This is not studied.

## 8. Proposed register deltas (proposals only; register and technical report NOT edited)
- **B4K-20 (literature status of T).** Proposed: *"RESOLVED (pending cross-provider review): Theorem T is the finite-dimensional real case of Bronski–Johnson–Kapitula, arXiv:1207.3764v1 §3 Theorem 3.1 (`thm:index`), with $\mathcal A=K,\mathcal B=G,\mathcal C=I$ and constraint $(\mathcal C-\mathcal B\mathcal A^{-1}\mathcal B)|_{\ker\mathcal A}=S$ exactly; also implied by Lin–Zeng arXiv:1703.04016v4 Thm 2.3. T is not novel; B4k's contribution is the self-contained proof, the synthetic control and the certified evaluations."* Status → ESTABLISHED (literature) for the theorem, DER for the correspondence.
- **B4K-17 (continuum count).** Proposed: *"Answered conditionally (CC): in $\mathbf X=H^1\times H^1\times\dot H^1\times L^2$ (radial), Lin–Zeng (H1)–(H3) hold, and $k_r+2k_c+2k_i^{\le0}=n^-(K)-[dQ/d\omega|_{\sigma(\infty)=1}<0]$ under (A1) smooth background family, (A2) radial kernel = span Φ, and (A3) $dQ/d\omega\neq0$. (A2) and $n^-(K)=1$ are open; box-to-continuum transfer is open."*
- **B4S-23.** Proposed qualification: *"Continuum part answered conditionally (B4k step 4 §4.6). The constraint scalar in $\mathbf X$ is $dQ/d\omega|_{\sigma(\infty)=1}$, an exact form value, not the box $S_{\rm dir}$. The finite-matrix part stays as is."* (B4S-24, the continuum Jordan structure, could be qualified in the same way: in $\mathbf X$, under (A2) and (A3), $E_0$ has dimension 2, §4.5.)
- **B2-22 / B2-23 (GSS-type premises / orbital-type statements).** Proposed: *"Qualified: the $L^2$ spectral-gap/compactness premise is derived to fail for the massless σ channel ($\sigma_{\rm ess}=[0,\infty)$; BJK (h1),(h2) fail). A linear spectral index count is available in the $\dot H^1$ energy space via Lin–Zeng, conditionally (B4k step 4). GSS's own hypotheses were not retrieved, and no orbital or nonlinear stability statement follows. Status unchanged (OPEN) for orbital/nonlinear stability."*

## 9. Reproduction, checks and deviations
- **Preregistration hash.** `shasum -a 256 research/track-b/B4k-krein-index/PREREG_STEP4.md` gives `6c78d2306a9c20d855884c91b3d8bc2dacaf7fe55599c6dbb8015d63fd8549e7` before retrieval and again at the end, unchanged.
- **Literature retrieval commands.** arXiv abstract pages and HTML via the web-fetch tool. `curl -sSL https://arxiv.org/e-print/1207.3764` (gzip tar, extracted in the scratch area; LaTeX read with `sed`/`grep`). The source files are not committed.
- **Optional diagnostic.** Not used. No computation was run, and no file under `sim/lab/b4k/step4/` or `data/lab/b4k/step4/` was created.
- **Deviations.**
  1. The candidates KKS, Pelinovsky, GSS, Kollár–Miller and Kapitula–Promislow were not retrieved, because of the 60-minute budget. This is an operational gap. By rule P2 they are outside $\mathcal T$ and influenced no verdict.
  2. Lin–Zeng was not in the task's candidate list. It entered $\mathcal T$ under P2 ("any further published index theorem … that I find").
  3. BJK theorem numbering is inferred from the TeX source, not read from a typeset page.
- **Repository checks** (run on this workspace snapshot; Markdown-only change). `make verify`: SUMMARY 30 passed, 0 failed. `make replay-check`: 82 passed, 0 failed; the built-in corruption self-test failed as required; exit 0. `make stage0-verify`: VERIFIED OK at both optimization levels, negative control passed, exit 0.

## 10. References
| Citation | Identifier | Used for | Retrieved this session |
|---|---|---|---|
| J. C. Bronski, M. A. Johnson, T. Kapitula, *An instability index theory for quadratic pencils and applications* | arXiv:1207.3764 (v1, TeX source); journal version (Commun. Math. Phys., per task list) not retrieved | Q1 verdict: §3 Theorem 3.1 (`thm:index`), eqs. `e:i1`, `e:h3`, `e:h4`, `e:h4a`, `e:h9`, `e:kindex`, Lemma `l:noessential` | **yes** (arXiv text); journal data **no** |
| Z. Lin, C. Zeng, *Instability, index theorem, and exponential trichotomy for Linear Hamiltonian PDEs* | arXiv:1703.04016v4 ("To appear in Memoirs AMS") | Q1 second correspondence; Q2 hypotheses (H1)–(H3), Remarks 2.2, 2.3, Theorem 2.3, eqs. (2.10)–(2.13) | **yes** (arXiv HTML, first 100000 chars) |
| E. H. Lieb, M. Loss, *Analysis*, 2nd ed., AMS 2001, Thm 8.3 (Sobolev inequality) | — | $\dot H^1\hookrightarrow L^6$ | no (standard; not relied on for a verdict beyond a textbook fact) |
| M. Reed, B. Simon, *Methods of Modern Mathematical Physics IV*, Academic Press 1978, §XIII.4 (Weyl's theorem) | — | essential spectrum under relatively compact perturbation | no (standard) |
| Kapitula–Kevrekidis–Sandstede (Physica D 195, 2004); Pelinovsky (Proc. R. Soc. A 461, 2005); Grillakis–Shatah–Strauss (J. Funct. Anal. 74, 1987; 94, 1990); Kollár–Miller (SIAM Rev. 56, 2014); Kapitula–Promislow (Springer 2013) | — | not used | no |
| B4k REPORT.md (Theorem T), B4s REPORT.md (D1–D5), B2 report | repository | premises and cited box results | repository (read) |
