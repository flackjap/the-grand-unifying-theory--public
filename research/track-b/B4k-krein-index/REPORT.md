# B4k step 1 — Hamiltonian–Krein count for the discrete $l=0$ M-FLS gyroscopic pencil: derivation, synthetic control, one certified setting

> **Track:** B · **Task:** B4k step 1 of 3 (r2, size-bounded) · **Author:** Claude (Opus 5.5), research-author role · **Date:** 2026-12-08 · **Review status:** unreviewed.
> **Nature:** finite-dimensional linear algebra about the discrete B4s $l=0$ matrices at **one** setting $(\omega,h,r_{\max})=(0.474,0.2,40)$, plus a synthetic-matrix control. No physical axiom is introduced. No B4s file, verdict or register entry is changed. No frozen file is edited.

Labels: **[EST]** ESTABLISHED · **[MA]** MODEL_ASSUMPTION · **[DER]** DERIVATION · **[CC]** CONDITIONAL_CONSTRUCTION · **[NUM]** NUMERICAL_OBSERVATION · **[HYP]** HYPOTHESIS · **[OQ]** OPEN_QUESTION.
**Standing N3 scope (applies to every statement below unless it says otherwise):** *finite real matrices only. The numerical statements concern the B4s discrete $l=0$ pencil of the M-FLS linearization at $(\omega,h,r_{\max})=(0.474,0.2,40)$ as assembled by the unmodified B4s code in this run, or the synthetic matrices of §3. Nothing is asserted about the continuum, other $\omega$ or $(h,r_{\max})$, $l\ge1$, nonlinear or orbital stability, or the foundational Dynamic-Space Hypothesis.*

## Headline

1. **[DER] Theorem T (§2).** Take a finite gyroscopic pencil $\ddot X+G\dot X+KX=0$ with $K=K^{\top}$, $G=-G^{\top}$, $\ker K=\mathrm{span}\,\Phi$ and $S=\langle\Phi,\Phi+GX_1\rangle\ne0$ ($KX_1=-G\Phi$). Then
   $$k_r+2k_c+2k_i^-=n(K)-n(S),\qquad n(S)=[S<0].$$
   The proof is complete and self-contained. Its central step is the generalized kernel: it has dimension 2, and the energy-form Gram matrix on it is $\begin{pmatrix}0&0\\0&S\end{pmatrix}$.
2. **[NUM] Synthetic control.** The preregistered batch A had **240/240 MATCH, 0 MISMATCH, 0 ambiguous**. The coverage condition holds (both signs of $S$; $P=0$; $P=1$ realized as a real pair; complex quartets), so the batch **PASS**es. It is **discriminating**: the wrong sign convention $n(K)-[S>0]$ fails in 240/240 cases. A post-hoc supplementary batch B, designed to make $S<0$ frequent, also gave 240/240 MATCH; it is labelled as post hoc.
3. **[NUM], exact rational arithmetic, at $(0.474,0.2,40)$:**
   - $n(K_{UW})=1$, with no eigenvalue in $[-\tau,\tau]$, $\tau=10^{-8}$.
   - $K_{VV}$ has exactly one eigenvalue in $(-\tau,\tau)$; all its other eigenvalues exceed $\tau$.
   - The exact-kernel projection costs $\eta=6.4\times10^{-13}\le\tau/2$.
   - $S$ is exactly computed and negative: $S=-64.05878\ldots$, so $8\pi hS=-321.994560$. This is the B4s $S_{\rm dir}$ to $3.7\times10^{-10}$ relative.
   - Hence, for the exact-kernel target pair $(\tilde K_0,G)$, Theorem T gives **$k_r+2k_c+2k_i^-=1-1=0$**.
   - The stored B4s spectrum is consistent with this outside the zero cluster: max Re $=2.7\times10^{-14}$, and a two-eigenvalue cluster of size $3.2\times10^{-7}$.
4. **Binding pre-registered verdict: UNCERTIFIED.** One binding re-assembly consistency check failed. This run's `dsyev` minimum eigenvalue of $K_0$ differs from the stored value by $1.01\times10^{-8}$, and the preregistered tolerance was $10^{-8}$. The stored field is printed as `%.6e` and so has a resolution of $5\times10^{-8}$. The preregistered tolerance was therefore finer than the stored data can resolve. That is an error in my preregistration (§8), and it is **not** corrected after the fact. A **non-binding** reading with print-resolution tolerance passes every check and would map to INDEX-ZERO-PROVEN. It is not the verdict.
5. **[DER]+[NUM] The unprojected floating-point matrix itself.** Its exact inertia is $n(K_0^{\rm fl})=2$ with $z=0$: the "kernel" eigenvalue is exactly negative. By Corollary T0 the stored floating pair therefore has $k_r+2k_c+2k_i^-=2$, not 0. A first-order estimate predicts an imaginary pair $|\lambda|\approx3.13\times10^{-7}$ with negative Krein signature. The stored `dgeev` zero cluster is $\pm3.21\times10^{-7}i$ (§4.6). So the B4s "flip" of the strict `n_neg_K` between 1 and 2 is a real property of the rounded matrix, not an eigensolver artefact.

---

## 1. Question, success and failure conditions, pre-registration

**Question (task).** Is the number of eigenvalues off the imaginary axis, plus imaginary ones with negative Krein signature, fixed exactly by the inertia of $K_0$ and the sign of $S_{\rm dir}$? At $(0.474,0.2,40)$, does a certified evaluation agree with the stored B4s spectrum?

**Success conditions (adopted from the task, restated before running).**
- A complete derivation with numbered premises and a fixed sign convention.
- At least 200 deterministic synthetic cases with 0 mismatches outside the preregistered ambiguity rule, covering both signs of $S$, $P\in\{0,1\}$ and a quartet.
- Exact or rigorously enclosed inertia of $K_0$ at the setting, with explicit near-zero handling ($K_0\pm\tau I$, certified gap) and a certified sign of $S$.
- Exactly one preregistered verdict, with one documented foreground command under 10 min.
- At most 12 files and no binaries.

**Failure conditions.** A gap in the proof or an unstated premise; any synthetic mismatch; floating-point results presented as certified; statements outside scope; post-hoc rule changes; out-of-scope writes; unretrieved references marked verified.

**Pre-registration.** `PREREG.md` was written at 08:37 UTC, before any synthetic or $K_0$ computation; its SHA256 at that time was `a6b83cfb…85c3ff`. It discloses that the public B4s rows for this setting were read beforehand. It was not edited afterwards. Every deviation is listed in §8.

---

## 2. Derivation

### 2.1 Premises
- **(F)** Finite dimension $n$; $X\in\mathbb C^n$.
- **(S)** $K\in\mathbb R^{n\times n}$ with $K=K^{\top}$ exactly; $G\in\mathbb R^{n\times n}$ with $G=-G^{\top}$ exactly.
- **(Ker)** $\ker K=\mathrm{span}\,\Phi$ with $\Phi\in\mathbb R^n\setminus\{0\}$, i.e. $\dim\ker K=1$.
- **(C)** $S:=\langle\Phi,\Phi+GX_1\rangle\ne0$, where $X_1$ is any real solution of $KX_1=-G\Phi$. Lemma 5 shows that one exists and that $S$ does not depend on the choice.

Notation:
- $A=\begin{pmatrix}0&I\\-K&-G\end{pmatrix}$ is the companion matrix of $\ddot X+G\dot X+KX=0$.
- $\mathcal G(\lambda)=\ker(A-\lambda)^{2n}$ is the generalized eigenspace.
- $\mathcal E(v,w):=w^*Ev$ with $E=\mathrm{diag}(K,I)$ is the energy form. It is a Hermitian form on $\mathbb C^{2n}$, and for $v=(X,Y)$, $\mathcal E(v,v)=X^*KX+|Y|^2$.
- For a Hermitian form $b$ on a subspace $V$, $n(b|_V)$ and $z(b|_V)$ denote the numbers of negative and zero eigenvalues of its Gram matrix in any basis. They are basis-independent by Sylvester's law of inertia [EST: Horn & Johnson, *Matrix Analysis*, 2nd ed., Cambridge UP 2013, Thm 4.5.8; not retrieved in this session, standard].
- $k_r$ is the number of eigenvalues of $A$ in $(0,\infty)$. $k_c$ is the number with $\mathrm{Re}>0$ and $\mathrm{Im}>0$. Both count algebraic multiplicity.
- $k_i^-:=\sum_{\mu>0}n(\mathcal E|_{\mathcal G(i\mu)})$. For a simple $i\mu$ with eigenvector $(X,i\mu X)$, its contribution is $1$ iff $\mu^2|X|^2+X^*KX<0$, i.e. iff the Krein signature is negative.

Two standard facts about real symmetric matrices are used [EST, standard]: $\mathrm{range}\,K=(\ker K)^{\perp}$, and the inertia of $K$ as a real quadratic form equals the inertia of $X\mapsto X^*KX$ on $\mathbb C^n$, since both are given by the eigenvalues.

### 2.2 Lemmas

**Lemma 1 ($A$ is $\mathcal E$-skew) [DER; premises (S)].**
$$EA=\begin{pmatrix}K&0\\0&I\end{pmatrix}\begin{pmatrix}0&I\\-K&-G\end{pmatrix}=\begin{pmatrix}0&K\\-K&-G\end{pmatrix},\qquad (EA)^{\top}=\begin{pmatrix}0&-K\\K&G\end{pmatrix}=-EA.$$
$EA$ is real, so $(EA)^*=-EA$. Hence $\mathcal E(Av,w)=w^*EAv=-(EAw)^*v=-w^*A^*Ev$. Since $E^*=E$, this equals $-\mathcal E(v,Aw)$.

**Lemma 2 (orthogonality) [DER; Lemma 1].** If $\lambda+\bar\mu\ne0$, then $\mathcal E(v,w)=0$ for all $v\in\mathcal G(\lambda)$ and $w\in\mathcal G(\mu)$.
*Proof.* From Lemma 1, and since $\mathcal E$ is linear in the first slot and antilinear in the second,
$$\mathcal E((A-\lambda)v,w)+\mathcal E(v,(A-\mu)w)=-(\lambda+\bar\mu)\,\mathcal E(v,w).$$
Induct on $k+j$, where $(A-\lambda)^kv=0$ and $(A-\mu)^jw=0$. If $k=0$ or $j=0$, then $v=0$ or $w=0$. Otherwise $(A-\lambda)v\in\ker(A-\lambda)^{k-1}$ and $(A-\mu)w\in\ker(A-\mu)^{j-1}$, so both terms on the left vanish by the induction hypothesis. Hence $\mathcal E(v,w)=0$. ∎

**Lemma 3 (splitting of the inertia) [DER; Lemma 2].** Let $\mathcal G_c=\bigoplus_{\lambda\ne0}\mathcal G(\lambda)$, so $\mathbb C^{2n}=\mathcal G(0)\oplus\mathcal G_c$ (Jordan decomposition). Then:
- (i) $\mathcal G(0)\perp_{\mathcal E}\mathcal G_c$, because $0+\bar\mu\ne0$ for $\mu\ne0$.
- (ii) $n(K)=n(E)=n(\mathcal E|_{\mathcal G(0)})+n(\mathcal E|_{\mathcal G_c})$ and $z(K)=z(\mathcal E|_{\mathcal G(0)})+z(\mathcal E|_{\mathcal G_c})$. In a basis adapted to the orthogonal splitting, the Gram matrix of $\mathcal E$ is block diagonal, and the change of basis is a congruence of $E$. Also $n(E)=n(K)$ because $E=K\oplus I$.
- (iii) $\mathcal E|_{\mathcal G_c}$ is nondegenerate. Suppose $v\in\mathcal G_c$ satisfies $\mathcal E(v,w)=0$ for all $w\in\mathcal G_c$. By (i) this then holds for all $w\in\mathbb C^{2n}$, so $Ev=0$, i.e. $v=(X,0)$ with $KX=0$. Then $Av=(0,-KX)=0$, so $v\in\mathcal G(0)\cap\mathcal G_c=\{0\}$.

**Lemma 4 (isotropic pairs) [DER].** Let $b$ be a nondegenerate Hermitian form on $V=V_1\oplus V_2$ with $V_1,V_2$ both $b$-isotropic. Then $\dim V_1=\dim V_2=:m$ and $n(b)=m$.
*Proof.* In a nondegenerate space, an isotropic subspace has dimension $\le\tfrac12\dim V$. Since $\dim V_1+\dim V_2=\dim V$, both equal $\tfrac12\dim V$. A negative-definite subspace meets $V_1$ only in $0$, so $n(b)\le\dim V-m=m$. Likewise $p(b)\le m$, and $n+p=2m$. ∎

**Lemma 5 (generalized kernel) [DER; (F), (S), (Ker), (C)].** Under these premises, $\mathcal G(0)=\mathrm{span}\{v_0,v_1\}$, with $v_0=(\Phi,0)$ and $v_1=(X_1,\Phi)$. Its Jordan structure is a single block of length exactly 2, and
$$\big[\mathcal E(v_j,v_k)\big]_{j,k=0,1}=\begin{pmatrix}0&0\\0&S\end{pmatrix}.$$
*Proof.*
- $\ker A=\{(X,Y):Y=0,\ KX+GY=0\}=\{(X,0):KX=0\}=\mathrm{span}\,v_0$, so the geometric multiplicity is 1 and there is a single Jordan chain.
- $Av_1=v_0$ requires $v_1=(X_1,\Phi)$ with $-KX_1-G\Phi=0$. Now $\langle\Phi,G\Phi\rangle=0$ because $G$ is skew, so $-G\Phi\in(\ker K)^{\perp}=\mathrm{range}\,K$ and $X_1$ exists. It is unique modulo $\Phi$, and can be taken real.
- $Av_2=v_1$ requires $v_2=(X_2,X_1)$ with $KX_2=-\Phi-GX_1$. This is solvable iff $\langle\Phi,\Phi+GX_1\rangle=S=0$. Replacing $X_1$ by $X_1+c\Phi$ changes $S$ by $c\langle\Phi,G\Phi\rangle=0$.
- Under (C) the chain therefore stops at length 2, and $\dim\mathcal G(0)=2$.
- Gram entries:
  - $\mathcal E(v_0,v_0)=\Phi^{\top}K\Phi=0$.
  - $\mathcal E(v_0,v_1)=X_1^{\top}K\Phi+\Phi^{\top}0=0$.
  - $\mathcal E(v_1,v_1)=X_1^{\top}KX_1+|\Phi|^2=-X_1^{\top}G\Phi+|\Phi|^2$. Since $X_1^{\top}G\Phi=-\Phi^{\top}GX_1$, this equals $|\Phi|^2+\langle\Phi,GX_1\rangle=S$. ∎

(The chain statement re-derives B4s D5, register B4S-07. The Gram matrix is new here.)

### 2.3 Theorem T and its proof

**Theorem T [DER; premises (F), (S), (Ker), (C)].**
$$k_r+2k_c+2k_i^-=n(K)-n(S),\qquad n(S)=\begin{cases}1&S<0,\\0&S>0.\end{cases}$$
*Sign convention:* $S$ is exactly the scalar of (C), unscaled. Multiplying $\Phi$ by $c$ multiplies $S$ by $c^2>0$, so the sign is convention-free under rescaling. B4s's $S_{\rm dir}$ is $8\pi h\,S$ when $\Phi=(0,a,0)$, a positive factor.

*Proof.*
- By Lemma 5, $n(\mathcal E|_{\mathcal G(0)})=n\begin{pmatrix}0&0\\0&S\end{pmatrix}=[S<0]$. By Lemma 3(ii), $n(K)=[S<0]+n(\mathcal E|_{\mathcal G_c})$.
- It remains to show $n(\mathcal E|_{\mathcal G_c})=k_r+2k_c+2k_i^-$.
- Group the nonzero eigenvalues. For $\mathrm{Re}\,\lambda>0$, put $W_\lambda=\mathcal G(\lambda)\oplus\mathcal G(-\bar\lambda)$. For $\mu\ne0$, take $\mathcal G(i\mu)$ on its own. Lemma 2 makes all these blocks mutually $\mathcal E$-orthogonal. For $\alpha$ in one block and $\beta$ in a different block, $\alpha+\bar\beta=0$ would force $\beta=-\bar\alpha$. But $-\bar\alpha$ always lies in the same block as $\alpha$: for $W_\lambda$, $\{\lambda,-\bar\lambda\}$ is closed under $\alpha\mapsto-\bar\alpha$, and $-\overline{i\mu}=i\mu$. So $\alpha+\bar\beta\ne0$.
- By Lemma 3(iii), $\mathcal E$ is nondegenerate on $\mathcal G_c$, hence on each block.
  - *Off-axis blocks.* $\lambda+\bar\lambda=2\mathrm{Re}\,\lambda\ne0$, so $\mathcal G(\lambda)$ is isotropic. Likewise $\mathcal G(-\bar\lambda)$ is isotropic. By Lemma 4, $\dim\mathcal G(-\bar\lambda)=\dim\mathcal G(\lambda)$ and $n(\mathcal E|_{W_\lambda})=\dim\mathcal G(\lambda)$, the algebraic multiplicity of $\lambda$. Summing over $\mathrm{Re}\,\lambda>0$ gives the number of eigenvalues in the open right half-plane. Because $A$ is real, its non-real eigenvalues come in conjugate pairs with equal multiplicity. That number is therefore $k_r+2k_c$.
  - *Imaginary blocks.* $A$ is real, so complex conjugation maps $\mathcal G(i\mu)$ antilinearly onto $\mathcal G(-i\mu)$ and satisfies $\mathcal E(\bar v,\bar v)=\overline{\mathcal E(v,v)}=\mathcal E(v,v)$. It therefore maps maximal negative subspaces to maximal negative subspaces, and $n(\mathcal E|_{\mathcal G(-i\mu)})=n(\mathcal E|_{\mathcal G(i\mu)})$. The imaginary blocks contribute $2k_i^-$.
- Adding the two contributions gives $n(\mathcal E|_{\mathcal G_c})=k_r+2k_c+2k_i^-$. ∎

**Corollary T0 (nonsingular $K$) [DER; (F), (S), $\ker K=0$].** Then $\det A=\det K\ne0$, so $\mathcal G(0)=0$ and $k_r+2k_c+2k_i^-=n(K)$. Same proof, without Lemma 5.

**Corollary T1 (count zero) [DER; T].** Suppose $n(K)=n(S)$. Then every eigenvalue of $A$ is on $i\mathbb R$, and $0$ has a single Jordan block of length 2. Each nonzero eigenvalue $i\mu$ is **semisimple**, and $\mathcal E$ is positive definite on $\mathcal G(i\mu)$.
*Proof.*
- $k_r=k_c=0$, and $n(\mathcal E|_{\mathcal G(i\mu)})=0$ with $\mathcal E$ nondegenerate there, so $\mathcal E$ is positive definite on $\mathcal G(i\mu)$.
- Suppose a chain $(A-i\mu)v_1=v_0\ne0$ existed. The identity in Lemma 2 with $\lambda=\mu'=i\mu$ (so $\lambda+\bar\mu'=0$) gives $\mathcal E(v_0,v_0)=\mathcal E((A-i\mu)v_1,v_0)=-\mathcal E(v_1,(A-i\mu)v_0)=0$. This contradicts definiteness. ∎

**Remarks.**
- (a) [DER] $S=|\Phi|^2+\langle G\Phi,K^{+}G\Phi\rangle$, with $K^{+}$ the pseudo-inverse. So $K\ge0$ forces $S>0$ and a count of 0, consistent with B4s D6.
- (b) [DER] An orthogonal change of variables $X\mapsto PX$ maps $(K,G,\Phi)\mapsto(P^{\top}KP,P^{\top}GP,P^{\top}\Phi)$ and $A\mapsto\mathrm{diag}(P,P)^{\top}A\,\mathrm{diag}(P,P)$. Every quantity in T is invariant, so the synthetic control may build $\Phi=e_n$ and optionally rotate.
- (c) Premise roles: without (Ker), Lemma 5 fails. If $\dim\ker K\ge2$, $\mathcal G(0)$ has several chains and the constraint term becomes a matrix; this is not treated here. Without (C), the chain has length $\ge3$ and the Gram matrix on $\mathcal G(0)$ is not determined by $S$. Both cases are excluded, not covered.

**Literature and novelty.**
- Bronski, Johnson & Kapitula, "An instability index theory for quadratic pencils and applications", Commun. Math. Phys. 327 (2014) 521–550, arXiv:1207.3764. I retrieved the arXiv abstract page in this session, which verifies the bibliographic data and the subject: an index theory for quadratic pencils linking the number of eigenvalues with positive real part to the coefficient operators. The PDF did not parse to text, so **no theorem or equation number from it is cited or relied on**.
- Kapitula & Promislow (Springer 2013) was not retrieved.
- Theorem T is very likely a finite-dimensional special case of such Hamiltonian–Krein index theorems, but I have not verified the correspondence. **Novelty is unknown and is not claimed.** The proof above is self-contained.

---

## 3. Synthetic discriminating control — [NUM]

Design as preregistered (PREREG §P2), in `sim/lab/b4k/synthetic_control.cpp`.
- Batch A: 240 cases, $n=4..40$, seeds $20261208+i$.
- $K=K'\oplus0$, with $K'$ of prescribed inertia $n_-\in\{0,1,2,3\}$, and $G=\gamma(R-R^{\top})$ with the last column rescaled.
- $\Phi=e_n$; odd cases are rotated by a random orthogonal $P$.
- Direct count from `dgeev` on the companion matrix, with the preregistered cluster, band and Krein rules. Krein values come from the eigenvectors.

| batch | cases | MATCH | MISMATCH | ambiguous | premise rejections | $S>0$ / $S<0$ | $P=0$ (with $S<0$) | $P=1$ real pair | $k_c\ge1$ | $k_i^-\ge1$ | wrong rules W1 / W2 / W3 mismatches | result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **A (preregistered, binding)** | 240 | 240 | **0** | 0 | 0 | 230 / 10 | 61 (1) | 63 | 63 | 0 | 240 / 10 / 230 | **PASS** |
| B (post hoc, supplementary) | 240 | 240 | 0 | 0 | 1 | 24 / 216 | 64 (64) | 93 | 32 | 1 | 240 / 216 / 24 | PASS |

- The wrong rules are W1 $=n_--[S>0]$ (sign convention reversed), W2 $=n_-$ (constraint term dropped) and W3 $=n_--1$ (constraint always subtracted). Each fails on some cases, so the control discriminates the sign convention and the presence of the constraint term.
- Batch A has few $S<0$ cases (10), and only one B4s-like case ($n_-=1$, $S<0$, $P=0$). After seeing this I added batch B (§8 D2). Its seeds are $30261208+i$ and its last column of $G$ is aligned with the negative directions. It is supplementary and not part of the pass rule. Its results:
  - 64 B4s-like cases ($n_-=1$, $S<0$), all with count 0;
  - 77 cases with $n_-=2$, $S<0$, all with $k_r=1$;
  - 29 cases with $P=2$ realized by a complex quartet;
  - one case with $P=2$ realized by a negative-Krein imaginary pair.
- Per-case data: `data/lab/b4k/synthetic_control.csv`. Command: §9.

*Scope:* the synthetic random matrices of the stated design, $n\le40$, in double precision with the stated thresholds. This is evidence that the identity and its sign convention are implemented and stated correctly. It is not a proof; the proof is §2.

---

## 4. The single setting $(\omega,h,r_{\max})=(0.474,0.2,40)$, $l=0$, $N=199$

### 4.1 Export and re-assembly check [NUM]
- `sim/lab/b4k/export_k0.cpp` `#include`s the **unmodified** `sim/lab/b4s/b4s_spectral.cpp`, with its `main` renamed by a macro, and calls its `make_background` and `build_mfls(B,0)`. So $K_0$ and $G$ are the B4s functions' output, not a re-implementation.
- All nonzeros are written as hex floats, which is exact: 3365 entries of $K$ (upper triangle) and 398 of $G$. The background vector $a$ is written the same way.
- The exporter checked, on the doubles themselves:
  - $K$ is exactly symmetric (0 asymmetric entries);
  - $G$ is exactly skew (0 violations);
  - there are 0 nonzeros outside the stencil pattern.
- Python checked exactly:
  - $K_0=K_{UW}\oplus K_{VV}$ (no $U$–$V$ or $V$–$W$ entry);
  - $G$ is nonzero only at $(U_i,V_i),(V_i,U_i)$, with $G_{VU}=-G_{UV}$;
  - $a>0$ at all nodes.
- The export file (SHA256 `202aab18…a38a9b`) was bit-identical in three runs, two with pinned and one with unpinned LAPACK threads.
- Consistency with the stored B4s data (PREREG §P3.2):

| quantity | this run | stored B4s | preregistered tol. | check |
|---|---|---|---|---|
| bg_Q | 63.1236470351 | 63.12364704 | $10^{-7}$ | OK |
| bg_C | 3.4744865860 | 3.47448659 | $10^{-7}$ | OK |
| minK (`dsyev`) | −1.156455101e−01 | −1.156455e−01 | $10^{-8}$ | **FAIL** ($\Delta=1.01\times10^{-8}$) |
| minK3 (`dsyev`) | 8.014359495e−03 | 8.014359e−03 | $10^{-8}$ | OK |
| $8\pi hS$ vs $S_{\rm dir}$ (`r2_checks.txt`) | −321.994560 | −321.994560 | $10^{-6}$ rel. | OK ($3.7\times10^{-10}$) |

The stored `minK` is printed as `%.6e`, so the stored value only fixes minK to within $\pm5\times10^{-8}$. This run's value lies inside that interval. The failure is caused by a tolerance below the stored print resolution (§8 D1). Under the preregistered rule it is nevertheless binding.

### 4.2 Exact inertia [NUM, certified in exact rational arithmetic]
Method:
- Each stored double is converted exactly with `Fraction(float.fromhex(·))`.
- Banded $LDL^{\top}$ is computed without pivoting, in exact rationals. $K_{UW}$ is ordered $(U_1,W_1,U_2,\dots)$, giving bandwidth 4; $K_{VV}$ has bandwidth 2.
- By Sylvester's law, inertia equals the pivot signs. No pivot was zero, so every factorization exists. Pivot denominators reach up to 36 168 bits, and nothing is rounded.

| matrix | $n_-$ | $n_+$ | $n_0$ | min |pivot| |
|---|---|---|---|---|
| $K_{UW}-\tau I$ | 1 | 397 | 0 | 5.40 |
| $K_{UW}$ | 1 | 397 | 0 | 5.40 |
| $K_{UW}+\tau I$ | 1 | 397 | 0 | 5.40 |
| $K_{VV}-\tau I$ | 1 | 198 | 0 | 2.74 |
| $K_{VV}$ (unprojected, stored) | **1** | 198 | 0 | 3.79 |
| $K_{VV}+\tau I$ | 0 | 199 | 0 | 25.5 |

$\tau=10^{-8}$ exactly. Hence:
- $K_{UW}$ has exactly one negative eigenvalue and none in $[-\tau,\tau]$. The count of eigenvalues below $x$ is monotone in $x$ and equals 1 at $x=-\tau,0,\tau$, with no zero pivots.
- $K_{VV}$ has exactly one eigenvalue in $(-\tau,\tau)$ and all others $>\tau$.
- The unprojected stored $K_{VV}$ has that eigenvalue **strictly negative**. So $n(K_0^{\rm fl})=2$ exactly, and $K_0^{\rm fl}$ is nonsingular.

### 4.3 Exact-kernel target [DER + NUM]
- $r:=K_{VV}a$ is computed exactly: $|r|=2.342\times10^{-12}$ and $|a|=5.147211$, so $\eta=\sqrt2|r|/|a|=6.43\times10^{-13}$. The condition $8|r|^2\le\tau^2|a|^2$ holds exactly, i.e. $\eta\le\tau/2$.
- *Construction [DER].* With $\hat a=a/|a|$ and $\hat r=r/|a|$, set $\delta=-(\hat r\hat a^{\top}+\hat a\hat r^{\top})+(\hat a^{\top}\hat r)\hat a\hat a^{\top}$.
  - Then $(K_{VV}+\delta)a=r-r-(\hat r^{\top}\hat a)a+(\hat a^{\top}\hat r)a=0$.
  - Write $\hat r=\alpha\hat a+\beta\hat e$ with $\hat e\perp\hat a$. Then $\delta$ acts as $\begin{pmatrix}-\alpha&-\beta\\-\beta&0\end{pmatrix}$ on $\mathrm{span}\{\hat a,\hat e\}$ and as zero elsewhere, so $\|\delta\|_2\le\|\delta\|_F=\sqrt{\alpha^2+2\beta^2}\le\sqrt2|\hat r|=\eta$.
- *Inertia of the target [DER; Weyl's inequality, $|\lambda_k(M+\delta)-\lambda_k(M)|\le\|\delta\|_2$ — EST: Horn & Johnson 2013, Thm 4.3.1, not retrieved in this session].*
  - $\tilde K_{VV}=K_{VV}+\delta$ has $\lambda_k\ge\tau-\eta>0$ for $k\ge2$.
  - It has the eigenvalue 0 (eigenvector $a$), which must therefore be $\lambda_1$.
  - So $\tilde K_{VV}\ge0$ with $\ker\tilde K_{VV}=\mathrm{span}\,a$, exactly.
- With $\tilde K_0:=K_{UW}\oplus\tilde K_{VV}$, we get $n(\tilde K_0)=n(K_{UW})=1$ and $\ker\tilde K_0=\mathrm{span}\,\Phi$ with $\Phi=(0,a,0)$. Premises (F), (S) and (Ker) hold exactly for $(\tilde K_0,G)$.

### 4.4 Exact sign of $S$ [NUM, certified]
- $(G\Phi)_U=G_{UV}a$ and $(G\Phi)_{V,W}=0$.
- $X_1=(x_U,0,x_W)$ solves $K_{UW}(x_U,x_W)=(-G_{UV}a,0)$ exactly, using the exact $LDL^{\top}$ factors. The residual is checked to be exactly zero.
- $\tilde K_0$ differs from $K_0$ only in the $V$ block, and $X_1$ has no $V$ component, so this $X_1$ is valid for the target.
- $S=|a|^2+\sum_ia_iG_{VU,ii}x_{U,i}$ is an exact rational. It is **negative**, $\approx-64.05878236$, so premise (C) holds exactly.
- $8\pi hS=-321.994560$, matching B4s $S_{\rm dir}$ (B4S-12) to $3.7\times10^{-10}$ relative.

### 4.5 Prediction and comparison with the stored spectrum
- **[DER from T + certified NUM]** For the target pair $(\tilde K_0,G)$, a specific rational matrix pair determined by the export file with SHA256 `202aab18…`:
  $$k_r+2k_c+2k_i^-=n(\tilde K_0)-n(S)=1-1=0 .$$
  By Corollary T1, every eigenvalue of its companion matrix is purely imaginary. Zero has a single 2-Jordan block, and every nonzero eigenvalue is semisimple with $\mathcal E$-positive-definite eigenspace.
- **[NUM] Stored B4s spectrum** (`spectrum_summary.csv`, `top_eigenvalues.csv`, archived r0 run):
  - `zero1_abs`=`zero2_abs`$=3.211\times10^{-7}$ and `third_abs`$=7.83\times10^{-2}$, i.e. a 2-eigenvalue cluster, consistent with multiplicity 2;
  - `max_re`$=2.68\times10^{-14}$ overall, and the largest Re among stored eigenvalues with $|\lambda|>10^{-5}$ is $1.9\times10^{-14}$.
  - By the PREREG §P4 rule this is "consistent-with-0".

### 4.6 The unprojected floating-point pair [DER + NUM; non-binding]
- $K_0^{\rm fl}$ is certified nonsingular with $n=2$ (§4.2). By Corollary T0, the exported floating pair $(K_0^{\rm fl},G)$ has **$k_r+2k_c+2k_i^-=2$**. This is a certified statement about that matrix. Which eigenvalues carry the count is not certified.
- [DER, first-order, not rigorous] Perturb the exact-kernel pencil by $K_{VV}\to K_{VV}-\delta$ and project onto $\Phi$. To leading order this gives $\lambda^2S+\mu_1|a|^2=0$, where $\mu_1\approx a^{\top}K_{VV}a/|a|^2$. The exact Rayleigh quotient is $-2.37\times10^{-13}$. This predicts an **imaginary** pair with $|\lambda|\approx3.13\times10^{-7}$. Its energy is $\approx2\mu_1|a|^2<0$, i.e. negative Krein signature, which accounts for the count 2.
- [NUM] The stored `dgeev` cluster is $\pm3.21\times10^{-7}i$: imaginary, agreeing to 2.5 %.
- [HYP] The B4s zero-cluster split at this setting is dominated by the rounding of the assembled matrix (the background's Newton residual), not by `dgeev`'s backward error. This was not tested further. It does not touch the B4s verdicts.

---

## 5. Verdict (pre-registered; this setting only)

**UNCERTIFIED** (binding). The cause: the P3.2 consistency check "|`dsyev` minK − stored| ≤ $10^{-8}$" failed, with $\Delta=1.01\times10^{-8}$. Every certification step of P3.3–P3.5 succeeded (§4.2–4.4), the certified prediction for the target is $P=0$, and the stored spectrum is consistent-with-0. The non-binding reading, which uses the print resolution of the stored fields ($5\times10^{-8}$, $5\times10^{-10}$), passes every check and would map to INDEX-ZERO-PROVEN. **It is not the verdict.**

What would change the outcome: a step-2 pre-registration whose re-assembly check is set at the stored print resolution, or which compares against bit-exact stored matrices. That is the owner's decision; this task does not run it.

Scope (N3): the verdict concerns only the discrete B4s $l=0$ pair at $(0.474,0.2,40)$ and its stored floating-point spectrum. The continuum $l=0$ count remains open (B4S-23, B4S-24). No B4s verdict changes.

---

## 6. Model assumptions register (neutrality standard §3)

### Model assumptions register — B4k step 1, discrete $l=0$ gyroscopic pencil of the M-FLS linearization (`sim/lab/b4k/`, B4s code unmodified)
| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Two coupled continuous fields (real massless $\sigma$, complex $\psi$, $U(1)$) of M-FLS, unchanged. B4k adds nothing | `IMPOSED` (by the source model) | B4s §2.1; register §4.1 |
| Mathematical model | Linearization about the nodeless radial background, $l=0$ sector, gyroscopic form $\ddot X+G\dot X+KX=0$ (B4s D1–D4). Theorem T is pure linear algebra about finite $(K,G)$ | `IMPOSED` (model, ansatz) + `DERIVED` (T, given (F),(S),(Ker),(C)) | B4s §2; §2 here |
| Discretization | B4s 4th-order $\rho=r\cdot$field stencil, parity ghosts, $N=199$, assembled by the B4s functions themselves | `COMPUTATIONAL` | B4s §3; §4.1 |
| Regulator / cutoff | $h=0.2$, Dirichlet box $r_{\max}=40$ (one setting only) | `COMPUTATIONAL` | PREREG §P3 |
| Boundary conditions | Dirichlet wall for perturbations; background with harmonic exterior ($\sigma(\infty)=1$) | `COMPUTATIONAL` + `IMPOSED` | B4s §3 |
| Other numerical choices | Background by B4s Newton (double precision, threads pinned). Exact rational $LDL^{\top}$ on the stored doubles. $\tau=10^{-8}$, $\eta\le\tau/2$. Exact-kernel projection $\delta$ of norm $\le6.4\times10^{-13}$. Synthetic control: `dgeev`, thresholds of PREREG §P2, seeds $20261208+i$ (A) and $30261208+i$ (B) | `COMPUTATIONAL` | §3, §4 |
| Excitation ladder X0–X5 | **X0:** spherically symmetric background ansatz (B4s); perturbations restricted to $l=0$ · **X1:** existence of the discrete background as computed by B4s (not re-certified) · **X2:** NOT ADDRESSED · **X3 (spectral criterion, symmetry-preserving, finite matrix only):** count 0 certified for the exact-kernel target pair at one setting; binding verdict UNCERTIFIED · **X4, X5:** NOT ADDRESSED | mixed | §4–5 |
| Geometric facets | Dimensionality 3, flat background, spherical symmetry: `IMPOSED` (inherited from B4s). Nothing geometric is derived here | `IMPOSED` | B4s §4 |
| Result type | Derivation (finite-dimensional index identity) + certified finite-matrix computation at one setting (conditional construction of the exact-kernel target) | | |
| Scope sentence (N3) | "These results hold for finite real gyroscopic pencils satisfying (F),(S),(Ker),(C) (Theorem T), and numerically for the B4s discrete $l=0$ M-FLS matrices at $(\omega,h,r_{\max})=(0.474,0.2,40)$ as exported in this run, and for the synthetic matrices of §3; they say nothing about the continuum, other settings, $l\ge1$, nonlinear or orbital stability, or the foundational hypothesis." | | |

---

## 7. Claim table

| # | Statement | Label | Evidence | Scope | Conf. |
|---|---|---|---|---|---|
| K1 | Theorem T: $k_r+2k_c+2k_i^-=n(K)-[S<0]$ under (F),(S),(Ker),(C) | DER | §2.3, Lemmas 1–5 | finite real gyroscopic pencils with those premises | high |
| K2 | Generalized kernel: one 2-block; $\mathcal E$-Gram $\mathrm{diag}(0,S)$ | DER | Lemma 5 | same | high |
| K3 | T0: nonsingular $K$ ⇒ count $=n(K)$; T1: count 0 ⇒ spectrum on $i\mathbb R$, nonzero part semisimple and $\mathcal E$-definite | DER | §2.3 | finite pencils | high |
| K4 | Batch A: 240/240 MATCH, 0 ambiguous, coverage sufficient, each wrong rule fails | NUM | `run_step1.sh` → `synthetic_control.csv`, `summary.txt` | synthetic design of PREREG §P2 | high |
| K5 | Batch B (post hoc): 240/240 MATCH incl. 64 B4s-like cases | NUM | same | synthetic, post hoc | high |
| K6 | Exported $K_0$, $G$ are exactly symmetric and skew, in block form $K_{UW}\oplus K_{VV}$, bit-reproducible in 3 runs | NUM | §4.1 | this setting, this machine | high |
| K7 | $n(K_{UW})=1$ with no eigenvalue in $[-10^{-8},10^{-8}]$; $K_{VV}$ has exactly one eigenvalue in $(-10^{-8},10^{-8})$ | NUM (exact) | §4.2 | the exported matrix | high |
| K8 | The unprojected stored $K_0^{\rm fl}$ has exact inertia $n=2$, $z=0$ | NUM (exact) | §4.2 | the exported matrix | high |
| K9 | $\eta=6.4\times10^{-13}\le\tau/2$; the target $\tilde K_0$ has $n=1$ and kernel exactly $\mathrm{span}(0,a,0)$ | DER + NUM (exact) | §4.3 | the exported matrix | high |
| K10 | $S<0$ exactly; $8\pi hS=-321.994560$ (B4s $S_{\rm dir}$ to $3.7\times10^{-10}$) | NUM (exact) | §4.4 | the exported matrix | high |
| K11 | Count for $(\tilde K_0,G)$ is 0; all its eigenvalues are imaginary; nonzero ones are semisimple and $\mathcal E$-definite | DER (K1, K3) + NUM (K7, K9, K10) | §4.5 | the target pair at this setting only | high |
| K12 | Count for the floating pair $(K_0^{\rm fl},G)$ is 2 | DER (T0) + NUM (K8) | §4.6 | the exported matrix | high |
| K13 | First-order estimate: zero cluster of $K_0^{\rm fl}$ is an imaginary negative-Krein pair, $|\lambda|\approx3.13\times10^{-7}$; stored `dgeev` gives $3.21\times10^{-7}i$ | DER (formal first order) + NUM | §4.6 | this setting | medium |
| K14 | The B4s zero-cluster split here is dominated by the rounding of the assembled matrix, not by `dgeev` | HYP | §4.6 | this setting | low |
| K15 | Binding verdict: UNCERTIFIED (failed preregistered minK tolerance $10^{-8}$; $\Delta=1.01\times10^{-8}$) | NUM | `inertia_w0474_h02_r40.txt` | this setting only | high |
| K16 | Non-binding reading at stored print resolution: all checks pass → would be INDEX-ZERO-PROVEN | NUM (non-binding) | same | this setting only | high |
| K17 | Novelty of T: unknown; likely a special case of known index theory (not verified) | OPEN_QUESTION | §2.3 | — | — |

---

## 8. Deviations, errors and honest notes

- **D1 (preregistration error).** The tolerance $10^{-8}$ for `minK`/`minK3` was below the print resolution of the stored `%.6e` field ($5\times10^{-8}$ for minK). This was not noticed when writing PREREG. The binding verdict is UNCERTIFIED because of it. Nothing was changed to obtain a pass.
- **D2 (post-hoc batch B).** It was added after batch A had run, because batch A had only 10 $S<0$ cases. It is labelled supplementary and is not in the pass rule. Batch A's code path and seeds are unchanged; both batches are produced by the same binary.
- **D3 (reporting changes after the first full run).** After the first run, which gave the same UNCERTIFIED verdict and the same failed check, `certify_inertia.py` was changed to:
  - print the certified prediction $P$ separately from the verdict; it had printed "not certified" whenever any check failed, which hid the fact that the certification steps themselves succeeded;
  - add the NONBINDING lines (print-resolution reading, Rayleigh-quotient estimate).
  The verdict logic and thresholds are unchanged.
- **D4.** The "stored double-precision entries" are the entries assembled by the stored B4s code in this run. The B4s archive does not store matrices. Stored `minK2` ($-2.24\times10^{-13}$) and this run's ($-2.45\times10^{-13}$) differ, which is consistent with B4s §5.2 on rounding-level non-reproducibility between runs. The certified statements K7–K12 concern the exported matrix, which is identified by its SHA256.
- No repository-wide checks (`make verify` etc.) were run inside this invocation; per the task, the pipeline runs them.

## 9. Reproduction

Command (foreground, repository root): `sh sim/lab/b4k/run_step1.sh`. Last run: total **38 s** (build 2 s, synthetic 0–1 s, export 1 s, exact certification 35 s). Summary output, as recorded in `data/lab/b4k/summary.txt`:
```
SYNTHETIC batch A(preregistered,binding) cases=240 match=240 mismatch=0 ambiguous=0 premise_rejections=0
SYNTHETIC batch A(preregistered,binding) result: PASS
SYNTHETIC batch B(post-hoc,supplementary) cases=240 match=240 mismatch=0 ambiguous=0 premise_rejections=1
INERTIA K_UW (exact LDL^T): n_neg=1 n_pos=397 n_zero=0 ; K_UW -/+tau I: same
INERTIA K_VV -tau I: n_neg=1 ; K_VV: n_neg=1 ; K_VV +tau I: n_neg=0   (all n_zero=0)
EXACT S = <Phi,Phi+G X1> (Phi=(0,a,0)): sign -1, value -6.405878236e+01 ; 8*pi*h*S = -321.994560
PREDICTION (certified steps P3.3-P3.5 only) P = ... = 1 - 1 = 0
FAILED CHECKS: |dsyev minK - stored| <= 1e-8
VERDICT (pre-registered, binding, this setting only): UNCERTIFIED
NONBINDING reading with print-resolution tolerance for minK/minK3 only: all checks pass; mapping would give INDEX-ZERO-PROVEN (NOT the verdict)
```
(The INERTIA lines are abbreviated here; the full lines are in `inertia_w0474_h02_r40.txt`.) Data hashes are in `data/lab/b4k/SHA256SUMS.txt`.
Toolchain: Apple clang 21.0.0 (arm64-apple-darwin25.6.0), Accelerate LAPACK, Python 3.14.8 (stdlib only).

## 10. Open questions
- **[OQ]** Continuum $l=0$ count and phase-mode multiplicity (B4S-23, B4S-24): untouched.
- **[OQ]** Steps 2–3 (other $(h,r_{\max})$ and $\omega$): not run. A re-assembly tolerance at stored print resolution is advisable (D1).
- **[OQ]** Does Theorem T coincide with a stated theorem of Bronski–Johnson–Kapitula 2014 or Kapitula–Promislow 2013? Not verified.
- **[OQ]** A rigorous (non-first-order) enclosure of the zero-cluster eigenvalues of $K_0^{\rm fl}$, which would test K13/K14.
