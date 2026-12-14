# B4k steps 4–5 independent verification

**N3 scope.** V1 concerns finite real gyroscopic pencils. V2 concerns the radial \(L^2\) realization specified below. V3–V8 concern the radial linearization or its position form at a smooth nodeless M-FLS background on \(\mathbb R^3\), \(0<\omega<1\). V6 uses restrictions of a single continuum background. The draft wording applies to the linear spectrum in \(\mathbf X\) only. Its scope excludes nonlinear stability, sectors \(l\ge1\), other model classes, and the foundational hypothesis.

## Verdicts

| Item | Verdict | Classification and basis |
|---|---|---|
| V1 / B4K-22 | ERROR-FOUND | DERIVATION. Both routes give T. The factor-one equality fails for an unnormalized phase vector, and the zero-mode justification misapplies the reduced formula. |
| V2 / B4K-23 | CONFIRMED-WITH-CORRECTION | DERIVATION. Both premises fail in \(L^2\). Spell out the implication from weighted compactness and use operator residuals in the Weyl argument. |
| V3 / B4K-24 | CONFIRMED | DERIVATION. The bounded form, coercive split, and anti-self-dual realization give (H1)–(H3). |
| V4 / B4K-25 | CONFIRMED-WITH-CORRECTION | CONDITIONAL_CONSTRUCTION. The chain, sign, and count hold. Specify the form index, separate the phase zero, and justify the form pairing without exponential decay of every term. |
| V5 / B4K-26 | CONFIRMED | DERIVATION. The premise list suffices with the stated background and the derived energy realization. |
| V6 / B4K-36 | CONFIRMED | DERIVATION. Zero extension and approximation of a maximal negative plane give monotonicity and eventual equality. |
| V7 / B4K-37 | CONFIRMED | DERIVATION. The mixed form term yields a negative direction and the differentiated equations give the charge identity. |
| V8 / B4K-38 | CONFIRMED | DERIVATION. The positive ground-state transform determines the phase block kernel, leaving the \(UW\) kernel test. |

## Conventions and retrieved sources

**MODEL_ASSUMPTION.** Take B4s §2.2–2.6 as the input. The stationary equations are \(L_\omega f=0\), \((-\Delta+2f^2)\sigma_0=0\), with \(f>0,\ f\to 0,\ \sigma_0\to1\). Write \(P=H^1_{\rm rad}\times H^1_{\rm rad}\times\dot H^1_{\rm rad}\), \(H=(L^2_{\rm rad})^3\), \(\mathbf X=P\times H\). Use \(L_\omega=-\Delta+\sigma_0^2-\omega^2\), \(K=\operatorname{diag}(L_\omega,L_\omega,-\Delta+2f^2)\) with \(UW,WU\) entries \(2\sqrt2\,\sigma_0 f\), \(G_{UV}=2\omega=-G_{VU}\), and \(\Phi=(0,\sqrt2 f,0)\). Unspecified entries of \(G\) vanish. The norm on \(\dot H^1_{\rm rad}\) is the gradient norm on the completion of radial test functions. Denote \(\langle Kx,x\rangle\) by \(q(x)\).

**DERIVATION.** For large \(r\), \(h=rf>0\) satisfies \(h''\ge a^2 h\) for any fixed \(0<a<\sqrt{1-\omega^2}\) after increasing the starting radius. If \(h'+ah>0\) at any such radius, \((e^{-ar}(h'+ah))'\ge0\) forces exponential growth, contradicting \(f\to0\). Thus \(h'+ah\le0\) and \(h\) decays exponentially. Integrating \(h''=(\sigma_0^2-\omega^2)h\) gives the corresponding derivative bound. The equation \((r^2\sigma_0')'=2r^2f^2\sigma_0\) gives \(\sigma_0=1-C/r+O(e^{-br})\) for some \(b>0\). In particular \(\sigma_0\) is bounded and \(f\in H^1\cap L^\infty\cap L^3\).

| Source | Exact locator and use | Retrieved |
|---|---|---|
| Jared Bronski, Mathew A. Johnson, Todd Kapitula, *An instability index theory for quadratic pencils and applications*, arXiv:1207.3764v1 (2012) | PDF Lemma 2.1, §3, (3.1)–(3.4), (3.7)–(3.11), Theorem 3.1 and Remark 3.3. TeX file QuadraticPencil13.tex confirms the internal label thm:index. [PDF](https://arxiv.org/pdf/1207.3764v1) [TeX archive](https://arxiv.org/e-print/1207.3764v1) | true |
| Zhiwu Lin, Chongchun Zeng, *Instability, index theorem, and exponential trichotomy for Linear Hamiltonian PDEs*, arXiv:1703.04016v4 (2021) | PDF §2.1, Remarks 2.1–2.4, §2.4, (2.10)–(2.13), Theorem 2.3, Remark 2.10. [PDF](https://arxiv.org/pdf/1703.04016v4) | true |
| Lawrence C. Evans, *Partial Differential Equations*, AMS GSM 19 (1998) | §5.6.1 Theorem 1, (10), Sobolev with \(p=2,n=3\). §5.7 Theorem 1, Rellich on balls. [Retrieved scan text](https://djvu.online/file/Z0zd7xehEqiWp) | true |
| Gerald Teschl, *Mathematical Methods in Quantum Mechanics*, 2nd ed., AMS GSM 157 (2014) | §6.4 Lemma 6.17 and Theorem 6.19, singular sequences and compact resolvent differences. [Author PDF](https://www.mat.univie.ac.at/~gerald/ftp/book-schroe/schroe2.pdf) | true |

In revision 1 the literature tool retrieved the two versioned arXiv PDFs, the text of the Evans scan and Teschl's author PDF. The original Evans PDF link was inaccessible to the tool.

## V1 — finite-dimensional correspondence

**ESTABLISHED.** BJK v1 prints Theorem 3.1, in agreement with Step 4 §2.2. The labels (h1)–(h3) are Step 4's grouping. The source requires Lemma 2.1 (both reduced products), a positive self-adjoint weight with dense weighted domain and the compactness conditions in clauses (a), (b), invertible \(\mathcal C\), the vanishing compression of \(\mathcal B\) to \(\ker\mathcal A\) in (i), and the invertible constraint compression in (ii). In §3 the working weight has compact inverse. Theorem 3.1 gives \(k_r+k_c+k_i^-=n^-(\mathcal A)+n^-(\mathcal C)-n^-(\mathbf D)\) in BJK's counting convention. Here the operative count uses the reduced problem (3.7) with the generalized zero space removed, as in (3.9)–(3.11). Lin–Zeng v4 prints Theorem 2.3 and (2.13), also in agreement with Step 4. Its \(k_r,k_c\) sum algebraic multiplicities in the positive real axis and first quadrant, respectively. The zero index is on \(E_0/\ker L\) and the nonzero imaginary index sums the maximal nonpositive dimensions on \(E_{i\mu}\), \(\mu>0\). See the retrieved PDFs at the locators above.

**DERIVATION.** For T's finite real \(K,G\), take \((\mathcal A,\mathcal B,\mathcal C)=(K,G,I)\) and the weight \(I\). All compactness tests hold in finite dimension. Skewness gives \((\Phi,G\Phi)=0\) for real \(\Phi\), and \(KX_1=-G\Phi\) gives \(K^{-1}G\Phi=-X_1\bmod\ker K\) using the reduced inverse. The matrix of the constraint *form* in the basis \(\{\Phi\}\) is \([(\Phi,(I-GK^{-1}G)\Phi)]=[S]\), with coefficient exactly one. The ambiguity in \(X_1\) vanishes by skewness. The corresponding compression *operator* has eigenvalue \(S/\|\Phi\|^2\). For example \(G=0\) and \(\Phi=2e_1\) give the form value \(4\) and operator eigenvalue \(1\). Thus (ii) is equivalent to \(S\ne0\) and the constraint contributes \([S<0]\) in either representation. The first-order BJK realization for \(\mathcal C=I\) is precisely \(JL=(\begin{smallmatrix}0&I\\-K&-G\end{smallmatrix})\), \(L=\operatorname{diag}(K,I)\). Complex conjugation doubles the first-quadrant count and the positive imaginary negative index to give BJK's counts.

**DERIVATION.** In the same finite phase space, \(D(J)\) is the whole dual, so (H1)–(H3) follow by skewness and spectral splitting of the symmetric \(L\). The finite zero chain stops at length two by the same solvability test as V4 with no velocity restriction. For \(i\mu\ne0\), the Hermitian \(L\)-form on the generalized eigenspace is nondegenerate. Indeed \(A^*L+LA=0\), where \(A=JL\). If \(z\in E_\lambda\) with \((A-\lambda)^p z=0\), the identity \(\langle L(A-\lambda)^p z,y\rangle=(-1)^p\langle Lz,(A+\bar\lambda)^p y\rangle\) gives orthogonality to each root space on which \(A+\bar\lambda\) is invertible. For \(\lambda=i\mu\), these are all other root spaces. A radical vector in \(E_{i\mu}\) therefore lies in \(\ker L\subset E_0\) and vanishes. Thus \(k_i^{\le0}=k_i^-\) here, and V4's quotient calculation gives \(k_0^{\le0}=[S<0]\). Equation (2.13) then gives T, \(k_r+2k_c+2k_i^-=n^-(K)-[S<0]\).

**DERIVATION — V1 verdict correction in revision 1.** BJK §2 (Notation) defines the constraint as an orthogonal compression represented in an orthonormal basis. For the unit vector \(e=\Phi/\|\Phi\|\), the scalar is \(\mathbf D=\langle e,(I-GK^{-1}G)e\rangle=S/\|\Phi\|^2\). The initial verdict misapplied the frozen rule. Rule 2 takes priority over Rule 4 because the exact equality is false under T's premises. BJK (3.8) evaluates the reduced problem (3.7), whose projection removes the generalized zero space. The full zero space can carry a negative direction when \(S<0\), as the chain form shows. The corrected normalization preserves \(n^-(\mathbf D)=[S<0]\), and Q1 remains SPECIAL-CASE-OF-PUBLISHED by PREREG_STEP4.md P3(c), which allows a positive factor. [BJK v1, §§2–3](https://arxiv.org/pdf/1207.3764v1)

## V2 — radial \(L^2\) obstruction

**DERIVATION.** On radial \(H^2\) triples the real matrix potential is bounded symmetric. Under the radial unitary \(w\mapsto\sqrt{4\pi}\,rw\), the free Laplacian is the Dirichlet half-line Laplacian. Its sine transform is multiplication by \(k^2\), giving essential bands \([m^2,\infty)\) on the massive diagonal channels with \(m^2=1-\omega^2\), and \([0,\infty)\) on the massless channel. A bounded multiplier vanishing at infinity times a free resolvent is compact by local \(H^2\) control, Rellich on balls, and uniform smallness outside balls. Apply this entrywise to the potential perturbation and use Teschl §6.4 Theorem 6.19. This gives the two diagonal thresholds and \(\sigma_{\rm ess}(K)=[0,\infty)\). The massless diagonal block has trivial zero kernel by testing its form with the putative eigenfunction.

**DERIVATION.** In the half-line \(W\) channel take normalized \(h_R(r)=R^{-1/2}\chi((r-2R)/R)e^{ikr}\), \(\chi\in C_c^\infty(0,1)\) of unit norm. The \((-\partial_r^2-k^2)\) residual is \(O(k/R+R^{-2})\), and every potential error goes to zero on the shell. At \(k=0\) this is a singular sequence for \(K\). Its projection onto \(\ker_{L^2}K\) tends to zero in norm since that kernel embeds into the finite form kernel proved in V3. Projecting off the kernel gives unit approximate null vectors, up to normalization. With \(\mathcal C=I\) the second product in Lemma 2.1 is exactly the reduced inverse, so (h1) fails even at boundedness. For parameter \(\lambda=ik\) the same pure \(W\) sequence gives a singular sequence for the pencil since \(G\) vanishes on \(W\). This obstructs Fredholmness, a stronger test than failure of invertibility.

**DERIVATION — correction for B4K-23.** REPORT_STEP4.md lines 126–129 and 202 should give the weight argument. In BJK's range-inverse convention the (h2) requirements together would give a bounded reduced inverse in the original \(L^2\) space. In detail put \(B=\mathcal S^{-1}\), \(T=BKB\). The weight has bounded inverse, and \(B^*B\) is compact here by \(\mathcal C=I\). For \(g\perp\ker K\), \(Bg\perp\ker T\) since \(B\ker T\subset\ker K\). If \(T^\dagger\) is the compact inverse extended by zero on \(\ker T\), the congruence equation \(Tz=Bg\) gives \(K(Bz)=g\) by injectivity of \(B\). Thus the reduced inverse would be \(P_{\ker K^\perp}BT^\dagger B|_{\ker K^\perp}\), compact and bounded, contradicting the projected sequence. This uses the transformed operator and range inverse of BJK §3 with the domain of the product, rather than inferring weighted compactness properties directly from the unweighted essential spectrum. Likewise line 127 needs a small **operator residual** as above. The massless channel contributes the failure of boundedness, while a massive free channel on its own would already obstruct compactness.

## V3 — energy form and anti-self-duality

**DERIVATION.** Put \(L=\operatorname{diag}(K,I):\mathbf X\to\mathbf X^*\). Hölder and Evans §5.6.1 give \(|\int f^2ww'|\le\|f\|_3^2\|w\|_6\|w'\|_6\) and \(|\int\sigma_0fuw'|\le\|\sigma_0\|_\infty\|f\|_3\|u\|_2\|w'\|_6\). The diagonal massive potential is bounded. Subtract the form with diagonal \((-\Delta+m^2,-\Delta+m^2,-\Delta,I,I,I)\). The subtracted form has lower bound \(\min(m^2,1)\|\cdot\|_{\mathbf X}^2\). The difference is compact. A ball restriction maps bounded position sequences into locally bounded \(H^1\) sequences, including \(w\) by \(\|w\|_{L^2(B_R)}\le |B_R|^{1/3}\|w\|_6\). Rellich and boundedness of the truncated coefficients give compact bilinear forms on each ball. On the complement the form norms are bounded by constants times \(\sup_{r>R}|\sigma_0^2-1|\), \(\|f\|_{L^3(r>R)}^2\), and \(\|f\|_{L^3(r>R)}\), respectively. The norm limit is compact. Weyl's theorem on the Riesz representative then gives a finite negative subspace, a finite kernel, and a strictly positive gap on the positive subspace. This verifies (H2), with finite kernel for \(K\) as well. Its range in \(P^*\) is the annihilator of \(\ker K\) by the same spectral splitting on \(P\).

**DERIVATION.** Let \(T:H\supset P\cap H\to P\) be the closed identity inclusion, with closedness following from both norms inducing distributional convergence. Test functions are dense in \(H\) and \(P\). Its dual adjoint \(T^*:P^*\supset P^*\cap H\to H\) is the identity on the intersection via distributions. Indeed, testing against radial smooth compactly supported triples identifies the representing \(H\) vector. Such test functions are dense in the graph space \(P\cap H=(H^1_{\rm rad})^3\), by cutoffs and radial mollification. Also \(P^*\cap H\) is dense in \(P^*\) because the common kernel of all test-function pairings on \(P\) is zero. With \(D(J)=D(T^*)\times D(T)\), \(J(a,b)=(Tb,-T^*a-Gb)\). The adjoint test against independent \(a,b\) gives \(d\in D((T^*)^*)=D(T)\) and \(c\in D(T^*)\) for an adjoint argument \((c,d)\). The bounded skew \(G\) leaves the domain unchanged and \(J^*(c,d)=(-Td,T^*c+Gd)\). This proves (H1) in the dual pairing. Finite kernel and the density of \(D(J)\) give (H3) by Lin–Zeng Remark 2.3, which permits adjusting the complement to \(\ker L\) so its annihilator lies in \(D(J)\).

## V4 — phase chain and slope sign

**DERIVATION.** The composition domain is
\[
D(JL)=\{(x,y)\in P\times H:Kx\in P^*\cap H,\ y\in P\cap H\},
\]
where \(Kx\in H\) denotes representability in \(H\). Its action is \(A(x,y)=(y,-Kx-Gy)\). Thus under (A2), \(\ker A=\ker L=\operatorname{span}\{v_0\}\), \(v_0=(\Phi,0)\). Under (A1), differentiate the stationary weak equations along the fixed-asymptote branch. The derivative of \(\sigma_0^2 f\) contributes \(2\sigma_0 f\partial_\omega\sigma_0\), and the derivative of \(2f^2\sigma_0\) contributes \(4f\sigma_0\partial_\omega f\) in addition to the terms linear in the differentiated field of each equation. The form products are continuous by the same Sobolev and Hölder estimates as in V3 and local weak testing. Explicit differentiation of \(-\omega^2 f\) supplies \(-2\omega f\). Hence
\[
X_\omega=(\sqrt2\,\partial_\omega f,0,\partial_\omega\sigma_0)\in P,\qquad KX_\omega=(2\sqrt2\,\omega f,0,0)=G\Phi.
\]
Take \(v_1=(-X_\omega,\Phi)\), which is in \(D(A)\) because \(K(-X_\omega)=-G\Phi\in H\) and \(\Phi\in P\cap H\). It maps to \(v_0\in D(A)\).

**DERIVATION.** Writing \(X_1=-X_\omega\), the form on \(v_1\) is
\[
\langle Lv_1,v_1\rangle=\|\Phi\|_2^2-\langle G\Phi,X_1\rangle
=2\int f^2+4\omega\int f\,\partial_\omega f=Q'(\omega),\qquad Q=2\omega\int f^2.
\]
All differentiations here use the fixed \(\sigma(\infty)=1\) family. The two scalar integrals converge by \(L^2\) bounds. The weak form makes the equality valid even with a Coulombic position derivative. To extend \(v_1+cv_0\) the first component of the equation forces \(y=X_1+c\Phi\) to lie in \(P\cap H\). If it does, the second equation pairs with \(\Phi\) to require \(0=-\|\Phi\|^2-\langle\Phi,GX_1\rangle=-Q'(\omega)\). Under (A3) no such vector exists for any \(c\), and hence \(\ker A^3=\ker A^2\) and all subsequent kernels coincide. Therefore \(E_0=\operatorname{span}\{v_0,v_1\}\). The quotient by \(\ker L\) has form matrix \([Q']\) in basis \([v_1]\). It contributes \(k_0^{\le0}=[Q'<0]\) by (2.12). The velocity block is positive, so \(n^-(L)=n^-(q)\), and (2.13) yields the draft count below.

**DERIVATION — correction for B4K-25.** At REPORT_STEP4.md line 181, use convergence in the weak pairing. A Coulomb tail can have an algebraically decaying gradient density. At lines 20 and 187, specify *nonzero* imaginary eigenvalues and the sum of nonpositive dimensions on generalized eigenspaces. The phase zero remains and enters via the quotient. The source locators for the embedded-eigenvalue and degeneracy statements are given in the findings table.

## V5 — premise audit

**DERIVATION.** REPORT_STEP4.md lines 213–222 give sufficient premises with the standing smooth background, radial space, and \(0<\omega<1\). The \(D(JL)\) condition comes from \(L^{-1}(D(J))\), meaning the preimage under \(L\), and the chain vectors satisfy it by V4. Equation (2.13) assumes (H1)–(H3) and uses kernels of powers on their natural domains even for embedded eigenvalues. It adds neither spectral isolation at zero nor absence of resonances or embedded eigenvalues. A homogeneous-position threshold solution in \(P\) solving \(Kx=0\), including an admissible \(1/r\) tail, is already covered by (A2). Threshold states outside \(P\) need no exclusion for this index formula. (A1) identifies the chain by branch differentiation, (A2) reduces the kernel to phase, (A3) stops the chain and excludes a degenerate quotient, and (A4) imposes the count and negative slope for the corollary. The fixed-profile theorem can be applied before imposing (A1)–(A4). Evaluating its zero term as above requires the stated chain premises.

## V6–V8 — step-5 reductions

**DERIVATION (V6, REPORT_STEP5.md lines 53–70).** Zero extension sends the three-component radial Dirichlet form domain on \(B_R\) into \(P\), preserves the local form, and gives nested subspaces as \(R\) increases. Thus a negative plane in one ball remains negative in every larger ball and in \(P\). Let \(e_1,\dots,e_m\) be an orthonormal basis of a maximal negative plane in \(P\) of dimension \(m=n^-(q)<\infty\). Approximate each basis vector in \(P\) by radial smooth functions of compact support using radial cutoff and smoothing in \(H^1\) and completion in \(\dot H^1\). The matrix of the form on the approximations converges entrywise to a negative-definite matrix. Its largest eigenvalue stays negative for sufficiently accurate approximation, proving independence of the approximations and providing an \(m\)-plane in one common ball. For \(m=0\) the upper inequality already gives equality. Hence \(n^-(K_R)\) is nondecreasing, bounded above by \(n^-(q)\), and equals it for all sufficiently large radii. The proof supplies no numerical \(R_*\).

**DERIVATION (V7, REPORT_STEP5.md lines 72–87).** The negative part of \(\sigma_0\) has compact support by the asymptote. Using it as a test of \((-\Delta+2f^2)\sigma_0=0\) gives zero gradient norm and hence \(\sigma_0\ge0\). At an interior radial zero, both value and radial derivative vanish. At positive radius uniqueness for the linear radial ODE forces the zero solution, contradicting the limit. At the origin with value zero, integrating the radial equation twice bounds \(\sup_{0\le r\le R}|\sigma_0(r)|\le(\sup_{[0,R]}2f^2) R^2\sup_{[0,R]}|\sigma_0|/6\), so the solution vanishes on a small interval and then everywhere. Thus the mixed integral \(\int\sigma_0f^3>0\). For \(x=(f,0,-\varepsilon f)\) the \(u\) diagonal form vanishes by \(L_\omega f=0\), leaving
\[
q(x)=-4\sqrt2\,\varepsilon\int\sigma_0 f^3+\varepsilon^2\int (|\nabla f|^2+2f^4).
\]
Every sufficiently small positive \(\varepsilon\) gives a negative direction. Independently, under (A1), pairing \(KX_\omega=G\Phi\) with \(X_\omega\) gives \(q(X_\omega)=4\omega\int f\partial_\omega f=Q'-2\int f^2\). Thus \(n^-(q)\ge1\) even without the slope test.

**DERIVATION (V8, REPORT_STEP5.md lines 41–51 and 89).** For radial smooth compactly supported \(v\), \(g=v/f\) is smooth with compact support. Expanding \(\nabla(fg)\) and testing \(L_\omega f=0\) against \(fg^2\) gives \(q_V(v)=\int f^2|\nabla g|^2\). Density and continuity give nonnegativity on \(H^1_{\rm rad}\). If \(q_V(v)=0\), use such approximations \(v_j\to v\). On each fixed ball, \(v_j/f\to v/f\) in \(H^1\) because \(f\) is smooth and bounded below there. The limiting weighted gradient integral on the ball is at most \(\lim_j q_V(v_j)=0\). Hence \(v/f\) is constant and \(\ker K_V=\operatorname{span}f\). The direct sum \(K=K_{UW}\oplus K_V\) then gives (A2) exactly when \(\ker_{H^1_{\rm rad}\times\dot H^1_{\rm rad}}K_{UW}=\{0\}\), with kernel understood for the operator into the dual. Also \(n^-(q)=n^-(K_{UW})\), which by V7 makes the index-one requirement equivalent to \(n^-(K_{UW})\le1\).

## Findings and minimal repairs

All line numbers refer to the pinned REPORT_STEP4.md.

| Item and affected entries | Lines | Classification and minimal repair |
|---|---|---|
| V1 / B4K-22, B4K-20 | 13, 69, 75–82, 277 | DERIVATION. Use BJK's orthonormal compression \(\mathbf D=S/\|\Phi\|^2\). Keep the phase-vector form value \(S\) and the inertia \([S<0]\). Apply P3(c) with the positive factor. |
| V1 / B4K-22, B4K-20 | 55–57, 71 | DERIVATION. Sum the nonzero imaginary root spaces of (3.7). Projection removes the full zero space and the constraint inertia accounts for it. |
| V2 / B4K-23 | 126–129, 202 | DERIVATION. Supply the operator residual and the weighted reduced-inverse contradiction in V2. |
| V4 / B4K-25, B4K-17, B4S-24 | 18 (compare 172) | MODEL_ASSUMPTION. State (A1) for \(\omega\mapsto(f,\sigma_0-1)\) into \(H^1_{\rm rad}\times\dot H^1_{\rm rad}\), with fixed asymptote. |
| V4 / B4K-25, B4S-23 | 181 | DERIVATION. Use the bounded weak pairing, which admits a Coulombic derivative tail. |
| V4 / B4K-25, B4K-17 | 20, 187 | DERIVATION. Sum maximal nonpositive form dimensions on nonzero imaginary generalized eigenspaces. For embedded eigenvalues cite Lin–Zeng §2.4 after Remark 2.10, Proposition 2.1 and Remark 2.15. Remark 2.10 addresses degeneracy and the use of \(k^{\le0}\). The count needs no characterization of the full continuous spectrum. [Lin–Zeng v4, §2.4](https://arxiv.org/pdf/1703.04016v4) |

## Draft wording — B4K-25

**CONDITIONAL_CONSTRUCTION.** For the smooth nodeless stationary radial M-FLS family at \(0<\omega<1\), fix \(\sigma(\infty)=1\) and use the radial energy realization \(\mathbf X=P\times H\) with the domain in V4. If the profile branch is \(C^1\) into \(H^1_{\rm rad}\times\dot H^1_{\rm rad}\) for \((f,\sigma_0-1)\) (A1), \(\ker K=\operatorname{span}\Phi\) in \(P\) (A2), and \(Q'\ne0\) (A3), then the phase generalized eigenspace is a length-two chain. Its quotient energy on the chain vector specified in V4 is \(S^\infty=Q'\). The Lin–Zeng count reads
\[
k_r+2k_c+2 k_i^{\le0}=n^-(q)-[Q'<0].
\]
Here \(k_i^{\le0}\) sums the maximal nonpositive dimensions of the energy form on the generalized eigenspaces of \(i\mu\), \(\mu>0\), including embedded eigenvalues. If additionally \(n^-(q)=1\) and \(Q'<0\) (A4), there are no eigenvalues off the imaginary axis, and the energy form is positive definite on every nonzero imaginary generalized eigenspace. This is a statement about linear spectral properties of the \(l=0\) sector in \(\mathbf X\).

**OPEN_QUESTION.** The branch-level validity of (A1)–(A4) is outside this verification. V7 supplies the lower index bound and V8 reduces (A2) to the \(UW\) kernel test. V6 gives eventual equality for continuum Dirichlet forms and supplies no certified fixed radius or discretized upper bound.

## Model assumptions register

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | MODEL_ASSUMPTION. Continuous real massless \(\sigma\) and complex \(\psi\), global \(U(1)\) | IMPOSED | B4s §2 |
| Mathematical model | MODEL_ASSUMPTION. Stationary nodeless radial branch, radial \(K,G,\Phi\) and energy space. DERIVATION. Dual-domain realization in V3–V4. | IMPOSED, DERIVED | B4s §2, V3–V4 |
| Discretization | None | NOT APPLICABLE | Analytic verification |
| Regulator / cutoff | Continuum balls in V6 are an auxiliary form restriction | COMPUTATIONAL (comparison only) | V6 |
| Boundary conditions | MODEL_ASSUMPTION. Fixed asymptote \(\sigma_0\to1\), localized \(f\), smooth at origin. Dirichlet on the comparison balls. | IMPOSED, COMPUTATIONAL | B4s M2, V6 |
| Other numerical choices | None | NOT APPLICABLE | Analytic verification |
| Excitation ladder | X0 radial ansatz and radial perturbations imposed. X1 smooth localized background assumed. X2 unrestricted validation unknown here. X3 conditional radial linear spectral criterion. X4 and X5 unknown here. | IMPOSED, DERIVED conditionally, UNKNOWN | V4–V5 |
| Geometric facets | \(3+1\) dimensionality, standard \(\mathbb R^{1,3}\) topology and local differential structure, flat metric and Lorentz structure imposed. Background coordinates inherited, radial coordinate used for reduction. Effective metric, operational distances, effective curvature and clock behavior unknown in this verification. | IMPOSED, INHERITED, UNKNOWN | B4s §2 and V6 |
| Result type | CONDITIONAL_CONSTRUCTION and DERIVATION | DERIVED under premises | V1–V8 |
| Scope sentence (N3) | The count holds for the radial energy-space linearization of the specified M-FLS model under (A1)–(A3), with (A4) for the vanishing count. | CONDITIONAL CONSTRUCTION | Draft wording |

The protocol was hashed before reading the pinned claims or retrieving theorem sources. The two protected review records stayed unread. Revision 1 corrects the application of the original verdict rule and preserves the protocol and its receipt.

## Repository verification

The review-requested checks use a clean directory under `$LAB_SCRATCH` containing copies of the snapshot's Makefile, the two check sources and the required frozen verification inputs. The snapshot lacks Git metadata. The head SHA and clean Git checkout verification are therefore integration evidence.

- **NUMERICAL_OBSERVATION.** `make verify` exited 0. SUMMARY: 30 passed, 0 failed.
- **NUMERICAL_OBSERVATION.** `make replay-check` exited 0. BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed. The corruption control exited 1 as required (1/82 failed).
- **NUMERICAL_OBSERVATION.** `PATH=/opt/homebrew/bin:$PATH make stage0-verify` exited 0. VERIFIED OK and NEGATIVE CONTROL PASS at optimize=0 and optimize=1.
- `make clean` exited 0 and removed the two compiled check binaries.

`g++ --version` reported Apple clang 21.0.0. `PATH=/opt/homebrew/bin:$PATH python3 --version` reported Python 3.14.8. With the default Python 3.9.6, `make stage0-verify` exited 2 at the verifier's union type annotation. The successful retry selected the installed compatible interpreter via PATH.

