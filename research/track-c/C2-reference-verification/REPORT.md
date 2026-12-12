# C2 r1 — Content-level verification of the register-carrying references, and candidate references for the article's "ref needed" statements

> **Track:** C · **Task:** C2 r1 · **Author:** Claude (Opus 5.5), research-author role · **Date:** 2026-12-12 · **Review status:** unreviewed.
> **Nature:** literature and derivation only. Nothing is simulated. No claim text, status or register entry is changed; implications are proposals in `PROPOSED_REFERENCE_CHANGES.md`. The only edit outside this directory is the Verified column of four existing keys in `publication/2026-12/REFERENCES.md`.
> **Pre-registration:** `PREREG.md`, SHA-256 `51198cd36c9dddc98df86604546396af15a2127970854dc1c173b9bd10113b6c`, hashed 2026-12-12T11:52:51Z before the first retrieval (`PREREG.sha256.txt`). It was not modified afterwards.
> **Retrievals:** `RETRIEVAL_LOG.md` (13 sources attempted, 9 retrieved, 4 refused by the network). **Re-run:** `bash research/track-c/C2-reference-verification/locate.sh` re-downloads the sources into the scratch area, prints their SHA-256 and prints every label and inferred number used below.

Labels: **[EST]** ESTABLISHED (exact citation) · **[MA]** MODEL_ASSUMPTION · **[DER]** DERIVATION (premises named) · **[CC]** CONDITIONAL_CONSTRUCTION · **[NUM]** NUMERICAL_OBSERVATION · **[HYP]** HYPOTHESIS · **[OQ]** OPEN_QUESTION.

**Standing N3 scope.** Every verdict below says only whether a retrieved text states what a project document uses it for, and whether the source's stated hypotheses are met by the project's setting as defined in the cited project documents. That setting is the classical M-FLS model (massless real $\sigma$ with $\sigma(\infty)=1$, complex $\psi$, $\mathcal L=-\tfrac12\partial\sigma\cdot\partial\sigma-\partial\psi^*\cdot\partial\psi-\sigma^2|\psi|^2$ on flat $\mathbb R^{1,3}$) for C1A/B1/B2, and finite real gyroscopic pencils or the $l=0$ M-FLS linearization for B4K. No verdict says anything about other model classes or about the foundational Dynamic-Space Hypothesis. A verdict of NOT-RETRIEVED is a statement about this session's retrieval, not about the source.

---

## 0. Question, success and failure conditions (fixed in `PREREG.md` before retrieval)

- **Q-A.** Do the six register-carrying works state what the drafts and the register use them for, under hypotheses that the project's setting meets?
- **Q-B.** Which exactly identified, retrieved sources support the 12 `[ESTABLISHED: ref needed]` statements of the article draft?
- **Q-C.** Re-derive the LPS2018 → B1/B2 map, or report a discrepancy.
- Verdicts: SUPPORTS / SUPPORTS-WITH-QUALIFICATION / DOES-NOT-SUPPORT / NOT-RETRIEVED (and NO-SUITABLE-SOURCE-FOUND for Q-B). Stopping rule: at most 16 sources, the six register works first.
- Success and failure conditions are those of the task file, as restated in `PREREG.md` §5.

## Headline

| Work | Register use | Verdict | Main qualification |
|---|---|---|---|
| Giulini 2018, Theorem 1 (§1.5) | C1A-02 | **SUPPORTS** | None for the cited use. The fall-off hypothesis $T\sim r^{-(3+\epsilon)}$ **is met** by the M-FLS tensor with a $C/r$ tail: $T^{ij}=O(r^{-4})$, i.e. $\epsilon=1$ (§1.4). The boundary-flux step of the C1A route is not part of Giulini's theorem and is an elementary separate step (§1.5). |
| Levin–Rubakov 2011, Eqs. (1)–(10) | B2-15, B2-43 | **SUPPORTS-WITH-QUALIFICATION** | The relation $C=\sqrt{Q/2}$ is a variational estimate with a trial confinement premise, called exact for $Q\gg Q_c$ only by a WKB argument. The paper prints no explicit formula for $Q$; its normalization is fixed by "$Q$ massless $\chi$-quanta" of energy $\pi/R$ each. B2's conversion is consistent with that reading (§2). |
| Loiko–Perapechka–Shnir 2018, Eqs. (1), (4), (6)–(8), (10) | B1-13, B2-15, B2-43 | **SUPPORTS** (B1-13 map), **SUPPORTS** (B2-43 discrepancy statement) | The map $X=\sigma$, $Y=\sqrt2 f$, $\mu=0$, $m=1$ is re-derived exactly (§3). LPS's printed $C=\sqrt{Q/2}$ is inconsistent with LPS's own normalization of the Levin–Rubakov estimate by a factor $\sqrt2$ (§3.4). That confirms B2-43's account. |
| Deser 1970, "Metric Field", Eqs. (1), (9)–(12) | B6-21 | **SUPPORTS-WITH-QUALIFICATION** | A derivation that assumes locality and coupling to the total stress tensor in first-order form, with $g^{\mu\nu}$ density variables. It is not a uniqueness theorem in full generality. The register word "fixes" should be read within these premises (§4). |
| Bronski–Johnson–Kapitula, arXiv:1207.3764v1, §3 `thm:index` | B4K-22 | **SUPPORTS-WITH-QUALIFICATION** | The theorem, hypotheses and conventions are as B4K reports. "Theorem 3.1" is inferred from the TeX (no journal version identified on the arXiv record). "$\mathbf D=S$, factor one" holds for the form value on the unnormalized $\Phi$. In an orthonormal basis of $\ker K$, $\mathbf D=S/\|\Phi\|^2$, which has the same sign and gives the same index (§5). |
| Lin–Zeng, arXiv:1703.04016v4, §2.1 (H1)–(H3), Remarks 2.2–2.3, Theorem 2.3, eq. (2.13) | B4K-22, B4K-24, B4K-25 | **SUPPORTS-WITH-QUALIFICATION** | (H1)–(H3), the two remarks and (2.13) are quoted correctly, and the numbers check by count. The qualification: that (H1)–(H3) **hold** for M-FLS in $\mathbf X$ is B4K's own derivation, partly a sketch. This task checked the quotations and the finite-dimensional identification, not the whole continuum derivation (§6). |

**Q-C.** The LPS → B1/B2 map is **confirmed** as a [DER] (§3). There is no discrepancy in the map. The only discrepancy is the already-registered one in LPS's printed large-charge coefficient.

**Q-B.** Of the 12 article statements, 5 receive **SUPPORTS**: particles as field excitations (Wilczek 1999), the Laue sentence (Giulini 2018 Theorem 1), and the phase-rotation, conserved-charge and slope-criterion sentences (Nugaev–Shkerin, secondary for the attributions). 6 receive **SUPPORTS-WITH-QUALIFICATION** (A2, A4, A5, A10, A11, A12). 1 (sound as a wave in a medium) is **NO-SUITABLE-SOURCE-FOUND**: the one attempted source was refused by the network. The primary sources Derrick 1964, Coleman 1985 and Vakhitov–Kolokolov 1973 are **NOT-RETRIEVED** (§7).

---

## 1. Giulini 2018 — Laue's theorem (C1A-02)

### 1.1 Locator and retrieval
D. Giulini, "Laue's Theorem Revisited: Energy-Momentum Tensors, Symmetries, and the Habitat of Globally Conserved Quantities", *Int. J. Geom. Methods Mod. Phys.* **15**, 1850182 (2018), doi:10.1142/S0219887818501827, arXiv:1808.09320v1. The TeX source (`LauesTheorem_arXiv.tex`) and the abstract page were retrieved.

Read: §1 "The traditional picture" (the Introduction is unnumbered, so this is §1), §1.5 "Laue's theorem: classical statement", Theorem 1 "Laue's theorem, classical version" (`thm:LauesTheoremClassic`; the theorem counter is global and this is the first theorem), Eqs. (1) symmetry, (3) $\partial_\beta T^{\alpha\beta}=0$, (14) stationarity, (17) $\int_\Sigma T^{\mu m}d^3x=0$, (18) the identity $\partial_n(T^{\mu n}\varphi)=(\partial_nT^{\mu n})\varphi+T^{\mu n}\partial_n\varphi$, (19)–(20) the Gauss step, (22) boost covariance. **Numbers are inferred** from the TeX (global arabic numbering per the class file, counted by `eqnum.py`). They agree with the C1 AUDIT locator "§1.5, Eqs. (17)–(20), Theorem 1".

### 1.2 Theorem as stated [EST: Giulini 2018, Theorem 1, §1.5]
Hypotheses, quoted or closely paraphrased from Theorem 1:
- (G1) $T$ is a **symmetric** second-rank contravariant tensor on Minkowski space $(M,\eta)$.
- (G2) There is a global affine chart with $\partial T^{\alpha\beta}/\partial x^0=0$ (**stationarity**, not staticity; the text after the theorem stresses that Laue and his followers assumed the stronger staticity $T^{0m}=0$).
- (G3) $\Sigma$ is the hyperplane $x^0=0$ or a bounded subdomain of it.
- Conclusion: $P^\alpha[\Sigma,\Lambda\cdot T]=\Lambda^\alpha{}_\beta P^\beta[\Sigma,T]$ for all pure boosts **iff** the nine integrals (17) vanish.
- "**A sufficient condition** for this to happen is that $T$ is conserved in the sense of (3) **and** either $T|_{\partial\Sigma}\equiv0$ (in case $\partial\Sigma\neq\emptyset$) or $T$ falls off like $1/r^{3+\epsilon}$ at each end of $\Sigma$, where $r$ is the geodesic distance with respect to any reference point inside $\Sigma$." The preceding text (after Eq. (20)) gives $\epsilon>0$ ("faster than $1/r^3$").

### 1.3 Cited use
C1A-02 and C1 AUDIT §2.6/§6 use the sufficient condition: for a stationary, symmetric, conserved $T$ with fall-off faster than $r^{-3}$ on the hyperplane $x^0=0$, $\int T^{ij}d^3x=0$. The AUDIT's paraphrase (AUDIT §6 table) matches the source.

### 1.4 Hypothesis check against the project setting [DER]
*Premises:* (P-a) a smooth, finite-energy, stationary solution $\psi=f(r)e^{-i\omega t}$, $0<\omega<1$, with $f$ and $f'$ decaying exponentially; (P-b) $\sigma=\sigma_\infty-C/r+O(r^{-2})$ with $\nabla\sigma=C\hat x/r^2+O(r^{-3})$. (P-b)'s form of $\sigma$ is LPS Eq. (10). Its derivative form is a project premise: outside the core, $\sigma$ is harmonic up to the exponentially small source $2\sigma f^2$. (P-c) The canonical tensor $T^{\mu\nu}=\partial^\mu\sigma\partial^\nu\sigma+\partial^\mu\psi^*\partial^\nu\psi+\partial^\nu\psi^*\partial^\mu\psi+\eta^{\mu\nu}\mathcal L$ (C1 AUDIT §2.6).

| Hypothesis | Status | Reason |
|---|---|---|
| (G1) symmetric $T$ on Minkowski space | **HOLDS** | $T^{\mu\nu}$ in (P-c) is manifestly symmetric. The background is flat $\mathbb R^{1,3}$ (`IMPOSED`, project premise). |
| (G2) $\partial_0T^{\alpha\beta}=0$ | **HOLDS** | Every term is built from $\sigma(r)$, $f(r)$, $\omega$. The phases cancel in $\partial\psi^*\partial\psi$. In fact $T^{0i}=\partial_t\sigma\,\partial_i\sigma+2\,\mathrm{Re}(\partial_t\psi^*\partial_i\psi)=0+2\,\mathrm{Re}(i\omega f\partial_if)=0$, so the configuration is even *static* in Laue's sense. |
| (G3) $\Sigma=\{x^0=0\}$ | **HOLDS** | The integrals of C1A are over $\mathbb R^3$ at fixed $t$ in the rest frame. |
| Conservation $\partial_\beta T^{\alpha\beta}=0$ | **HOLDS on shell** | Canonical Noether tensor of a translation-invariant Lagrangian, on solutions (P-a). |
| Fall-off $|T|\lesssim r^{-(3+\epsilon)}$, $\epsilon>0$ | **HOLDS, with $\epsilon=1$** | With (P-a), (P-b): $T^{ij}=\partial_i\sigma\partial_j\sigma-\tfrac12\delta_{ij}|\nabla\sigma|^2+O(e^{-\kappa r})=C^2(\hat x_i\hat x_j-\tfrac12\delta_{ij})/r^4+O(r^{-5})$; $T^{00}=\tfrac12|\nabla\sigma|^2+O(e^{-\kappa r})=O(r^{-4})$; $T^{0i}=0$. **The $C/r$ tail does not violate the fall-off condition, because $T$ is quadratic in $\nabla\sigma\sim r^{-2}$, and no term is linear in $\sigma-\sigma_\infty$**: the only potential term, $\sigma^2|\psi|^2$, carries the exponentially small $|\psi|^2$. |

Direct check of the boundary term the theorem controls: $\big|\oint_{|x|=R}T^{in}x^m\nu_n\,dS\big|\le c\,C^2R^{-4}\cdot R\cdot4\pi R^2=O(R^{-1})\to0$. **[DER]** premises (P-a)–(P-c).

**Verdict: SUPPORTS.** The task's flagged risk (fall-off under a $1/r$ tail) does not materialize: the hypothesis holds with margin $\epsilon=1$. This holds under (P-a)–(P-c). It would fail for a configuration with a term linear in $\sigma-\sigma_\infty$ in $T^{ij}$ (e.g. a potential $U$ with $\partial_\sigma U(\sigma_\infty)\neq0$ at infinity). That is not the M-FLS case.

### 1.5 What Giulini's theorem does not supply [DER]
The C1A identity $4\pi C\sigma_\infty=E$ needs, besides Laue, the integral of the on-shell trace: $\int T^\mu{}_\mu d^3x=-\int T^{00}+\int T^i{}_i=-E$ (Laue). Also $\int(-\tfrac12\nabla^2\sigma^2-\nabla^2|\psi|^2)d^3x=-\lim_R\tfrac12\oint\partial_r\sigma^2dS=-4\pi C\sigma_\infty$, which is Gauss's theorem with the tail (P-b). This second step is elementary and is not attributed to Giulini by C1A-02. The trace identity itself is the C1A derivation (AUDIT §2.6(a)). No source for the general "scale invariance makes the trace a total derivative" statement was retrieved here either (AUDIT §6 already records this).

---

## 2. Levin–Rubakov 2011 (B2-15, B2-43)

### 2.1 Locator and retrieval
A. Levin, V. Rubakov, "Q-balls with scalar charges", *Mod. Phys. Lett. A* **26**, 409–413 (2011), doi:10.1142/S0217732311034992, arXiv:1010.0030v1. The TeX title block reads "Q-balls with scalar charge." and the author line "A. Levin, V. Rubakov". The arXiv metadata list "Rubakov, V.; Levin, A.". The TeX source and the abstract page were retrieved. All equations were read. **Numbers inferred by count** (TeX labels in brackets): unnumbered Lagrangian; (1) `1*` $E(R)=\pi Q/R+\tfrac{4\pi}3R^3V_0$; (2) `2*`; (3) `2**` $m_\chi=\sqrt h\phi_1$; (4) `3` $\phi(r)=-C/r+\phi_1$, $r>R$; (5) `4X` $C=R\phi_1$; (6) `add1` $E_\phi=2\pi\phi_1^2R$; (7) unlabelled, $E(R)=\pi Q/R+2\pi\phi_1^2R$; (8) `4+` $R=\sqrt Q/(\sqrt2\phi_1)$; (9) `11` $E=2\sqrt2\pi\phi_1\sqrt Q$; (10) `12` $C=\phi_1R=\sqrt{Q/2}$; (11) `5*` $Q_c\sim8\pi^2/h$; (12) `aug19-1`. These agree with the numbers B2 r3 cites (Eqs. (4)–(10); $E(R)$ as Eq. (7)).

### 2.2 Statement and hypotheses as in the source [EST: Levin–Rubakov 2011, p. 1 Lagrangian, Eqs. (4)–(10), and the paragraph after Eq. (11)]
- Model: $L=\tfrac12(\partial_\mu\phi)^2-V(\phi)+(\partial_\mu\chi)^*(\partial_\mu\chi)-h\phi^2\chi^*\chi$, with $V\equiv0$ and $\phi_{\rm vac}=\phi_1>0$.
- (LR1) A **trial** configuration: $\phi=0$ inside radius $R$ and $\phi$ free outside (giving Eq. (4)). (LR2) "We assume that the potential well $h\phi^2(r)$ forces the wave function of $\chi$-quanta to vanish at $r>R$; this assumption will be justified for large $Q$ in the end of the calculation." (LR3) The energy of $Q$ massless $\chi$-quanta confined in the ball is $\pi Q/R$.
- Result: minimizing Eq. (7) gives Eqs. (8)–(10).
- Status in the source: "These expressions are estimates only" near $Q_c$. For $Q\gg Q_c$ the authors state that Eqs. (8), (9), (10) "are exact in the large-$Q$ limit". They support this by a WKB estimate of the penetration depth, $\Delta r\sim\sqrt{R/m_\chi}\ll R$.

### 2.3 Hypothesis and normalization check [DER]
*Premises:* B2's energy density $\omega^2f^2+|\nabla f|^2+\tfrac12|\nabla\sigma|^2+\sigma^2f^2$ (B2 §5.4); B2's $Q=2\omega\int f^2d^3x$ (B2 §2); the map $h=1$, $\phi_1=1$, $\phi=\sigma$, $\chi=\psi$.

| Item | Status | Reason |
|---|---|---|
| Kinetic normalizations | **HOLDS** | LR's $\tfrac12(\partial\phi)^2$ and $|\partial\chi|^2$ are B2's $\tfrac12|\nabla\sigma|^2$ and $|\nabla\psi|^2$ term by term. The interaction $h\phi^2|\chi|^2$ with $h=1$ is $\sigma^2|\psi|^2$. |
| Tail sign and definition | **HOLDS** | LR Eq. (4) $\phi=\phi_1-C/r$ equals B2's $\sigma\simeq1-C/r$ at $\phi_1=1$. |
| Charge normalization | **HOLDS-UNDER-PROJECT-PREMISE** | LR print **no** Noether-charge formula. $Q$ enters only as the number of $\chi$-quanta, each of energy $\pi/R$ (LR3). For a canonically normalized complex field with $\chi=fe^{-i\omega t}$, the classical quantity whose product with $\omega$ is the confined-mode energy is $2\omega\int f^2$. In a box, $\int(|\nabla f|^2+\omega^2f^2)=2\omega^2\int f^2=\omega\cdot2\omega\int f^2$. So $Q_{\rm LR}=Q_{\rm B2}$ under the premise that LR's "$Q$ quanta" means this canonical charge. The reading is natural and internally consistent, but it is not printed in the source. |
| (LR1)–(LR2) trial premises | **NOT A THEOREM** | They are approximations. B2-43 already scopes itself to "large-charge approximation only". |

Conversion, recomputed: $\omega=\pi/R$, $R=C=\sqrt{Q/2}$ give $C/\sqrt Q=1/\sqrt2$, $Q\omega^2=2\pi^2$, $E\omega=2\sqrt2\pi\sqrt Q\cdot\pi\sqrt2/\sqrt Q=4\pi^2$, $(E/Q)/\omega=2$, and $4\pi C=E$. These match B2-43 exactly. **[DER]** premises above.

**Verdict: SUPPORTS-WITH-QUALIFICATION.** The cited relation and its B2 conversion are in the source and are reproduced. The qualifications are: (i) the result is an estimate with trial premises (LR1)–(LR2), and its large-$Q$ exactness is argued by WKB, not proved; (ii) the charge normalization is implicit in the source. B2-15 compares data with this estimate as a finite-sample observation and does not claim a limit, so the qualification restricts nothing B2-15 asserts. B2-43 is a derivation "in the large-charge approximation only", which is consistent.

---

## 3. Loiko–Perapechka–Shnir 2018 (B1-13, B2-15, B2-43) and the LPS → B1/B2 map (Q-C)

### 3.1 Locator and retrieval
V. Loiko, I. Perapechka, Ya. Shnir, "Q-balls without a potential", *Phys. Rev. D* **98**, 045018 (2018), doi:10.1103/PhysRevD.98.045018, arXiv:1805.11929 (latest v2). The TeX source (`paper1.tex`) and the abstract page were retrieved. Read §II "Spherically symmetric solutions" in full and the sentence at source line 389. **Numbers inferred by count:** (1) `lag-fls`, (2) $U$, (3) `Nother-curr`, (4) `Nother-charge`, (5) `ansatz`, (6) `Q-eng`, (7) `Q-charge`, (8) `eqs`, (9) `eff-pot`, (10) `massless-asymp`. These agree with D1's and B2's locators.

### 3.2 Source statements [EST: LPS 2018 §II]
- Eq. (1): $L=(\partial_\mu\xi)^2+|\partial_\mu\phi|^2-m^2\xi^2|\phi|^2-U(\xi)$ (no factor $\tfrac12$); Eq. (2): $U=\mu^2(1-\xi^2)^2$.
- Eq. (4): $Q=i\int d^3x(\phi\partial_t\phi^*-\phi^*\partial_t\phi)$; ansatz (5): $\xi=X(r)$, $\phi=Y(r)e^{i\omega t}$.
- Eq. (6): $E=4\pi\int dr\,r^2[X'^2+Y'^2+\omega^2Y^2+\mu^2(1-X^2)^2+m^2Y^2X^2]$; Eq. (7): $Q=8\pi\omega\int dr\,r^2Y^2$.
- Eq. (8): $X''+\tfrac2rX'+2\mu^2X(1-X^2)-m^2XY^2=0$, $Y''+\tfrac2rY'+\omega^2Y-m^2X^2Y=0$. Boundary conditions $X\to1$, $Y\to0$; regularity at 0.
- Eq. (10), for $\mu=0$: $X(r)\sim1-C/r+O(r^{-2})$.
- Line 389–391: "the relation $C=\sqrt{Q/2}$, which follows from some qualitative arguments [Levin:2010gp], holds only for large Q-balls, i.e. for small values of the angular frequency $\omega$."
- Lines 137, 372, 644–645: the massless-limit Q-balls are called "classically stable for all range of values of the angular frequency" on the basis of the $E$–$Q$ diagram.

### 3.3 Derivation of the map [DER]
*Premises:* (M1) the B1/B2 stationary equations of Phase A–B §3.3, $f''+\tfrac2rf'=(\sigma^2-\omega^2)f$ and $\sigma''+\tfrac2r\sigma'=2f^2\sigma$, with $\sigma(\infty)=1$ (read in `docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md` §3.3, read-only); (M2) B1/B2's $E=\int[\omega^2f^2+|\nabla f|^2+\tfrac12|\nabla\sigma|^2+\sigma^2f^2]d^3x$ and $Q=2\omega\int f^2d^3x$ (B2 §2, §5.4); (M3) LPS Eqs. (1)–(10) as in §3.2.

Set $\mu=0$, $m=1$, $X=\sigma$, $Y=\sqrt2f$.
1. **Field equations.** LPS (8a) becomes $\sigma''+\tfrac2r\sigma'-\sigma\cdot2f^2=0$, which is (M1b). LPS (8b) becomes $\sqrt2\,[f''+\tfrac2rf'+\omega^2f-\sigma^2f]=0$, which is (M1a). The boundary conditions $X\to1$ and $\sigma(\infty)=1$ coincide. ✔
2. **Energy.** The LPS (6) integrand becomes $\sigma'^2+2f'^2+2\omega^2f^2+2\sigma^2f^2=2[\tfrac12\sigma'^2+f'^2+\omega^2f^2+\sigma^2f^2]$, so $E_{\rm LPS}=2E_{\rm B1/B2}$. ✔
3. **Charge.** $Q_{\rm LPS}=8\pi\omega\int r^2\,2f^2dr=2\cdot(4\pi\cdot2\omega\int r^2f^2dr)=2Q_{\rm B2}$. Sign: LPS's ansatz $e^{+i\omega t}$ with Eq. (4) gives $+2\omega Y^2$ per unit volume, positive. B2's ansatz $e^{-i\omega t}$ with $Q=-2\int\mathrm{Im}(\psi^*\partial_t\psi)$ is also positive. The **magnitudes** agree up to the factor 2, which is how B1-13 words it. ✔
4. **Tail.** $X=\sigma$ identically, so LPS (10) and B1/B2's $\sigma\simeq1-C/r$ define the same $C$. ✔
5. **Frequency.** $\omega$ is the same in both, with the upper bound $\omega_+=m=1$ (LPS text after Eq. (9)), matching B1/B2's $0<\omega<1$. ✔

**Result (Q-C): the map is confirmed exactly.** B1-13's statement ("massless, $\mu=0$, $m=1$ case …; energy and charge are twice the B1 magnitudes; same scalar tail coefficient") is a correct [DER] under (M1)–(M3). **No discrepancy.**

### 3.4 The large-charge coefficient in LPS normalization [DER]
*Premises:* (M3) and Levin–Rubakov's (LR1)–(LR3) transcribed into LPS variables. In LPS units the confined $Y$ quanta carry $\int(Y'^2+\omega^2Y^2)=2\omega^2\int Y^2=\omega Q_{\rm LPS}=\pi Q_{\rm LPS}/R$. The exterior $X=1-C/r$ with $C=R$ carries $\int_R^\infty(C/r^2)^2\,4\pi r^2dr=4\pi R$, with no $\tfrac12$ by Eq. (1). So $E(R)=\pi Q_{\rm LPS}/R+4\pi R$, minimized at $R=C=\sqrt{Q_{\rm LPS}}/2=\sqrt{Q_{\rm B2}/2}$. LPS's printed $C=\sqrt{Q/2}$, read with $Q=Q_{\rm LPS}$, gives $C=\sqrt{Q_{\rm B2}}$, i.e. $C/\sqrt{Q_{\rm B2}}\to1$. **This confirms B2-43's account of the $\sqrt2$ discrepancy.** LPS attribute the relation to "qualitative arguments" of Levin–Rubakov and state no derivation, so the discrepancy is in LPS's transcription, on LPS's printed definitions. Whether LPS intended a different definition cannot be decided from the source: **[OQ]**, unchanged from B2.

**Verdicts.** B1-13: **SUPPORTS** (map re-derived). B2-15 and B2-43, LPS side: **SUPPORTS** (the printed formula and the definitions are as B2 states, and the conversion is reproduced). LPS's "classically stable" statement is an $E$–$Q$ heuristic in the source. B2 already classifies it as a criterion, so nothing more follows.

---

## 4. Deser 1970 (B6-21)

### 4.1 Locator and retrieval
S. Deser, "Self-Interaction and Gauge Invariance", *Gen. Relativ. Gravit.* **1**, 9–18 (1970), doi:10.1007/BF00759198; arXiv:gr-qc/0411023v3. The TeX source and the abstract page were retrieved. The posting states that it "is the original version, with a few subsequent references appended". The GRG typeset version was **not** retrieved, so page numbers are unverified. Read: abstract, Introduction, section "Metric Field" in full, and the spin-zero section's opening. **Equation numbers** are taken from the author's markers in the source (`%1` … `%12`); compiled numbering was not checked.

### 4.2 Source statements [EST: Deser 1970, abstract; "Metric Field", Eq. (1), Eqs. (9)–(12) and surrounding text]
- Abstract: "For the first two [Einstein and Yang–Mills], the non-linearities are required by locality and consistency; in all cases, they are determined by the conserved currents associated with the initial (linear) gauge invariance of the first kind."
- "Metric Field": the free massless spin-2 equations, Eq. (1), $G^L_{\mu\nu}(\phi)=0$. Coupling to a matter $T_{\mu\nu}$ is inconsistent unless the source is the **total** stress tensor including the field's own. The iteration "sums … to the full non-linear Einstein equations". In first-order form with variables $h^{\mu\nu}$ ($g^{\mu\nu}$ density), the action of Eq. (9), $I=I^L+\int h^{\mu\nu}(\Gamma^\alpha_{\mu\nu}\Gamma_\alpha-\Gamma^\alpha_{\beta\mu}\Gamma^\beta_{\alpha\nu})$, "is precisely the Einstein action (2) with the identification $g^{\mu\nu}=\eta^{\mu\nu}+h^{\mu\nu}$", leading to Eq. (12), $R^L_{\mu\nu}=-\tau_{\mu\nu}$.
- Footnote to the consistency argument: "Consistency and linearity may also be reconciled if locality is abandoned."
- Deser also states (text after Eq. (9)) that he has "not added the full $h^{\mu\nu}\tau_{\mu\nu}$, but rather used the simple part of $\tau_{\mu\nu}$".

### 4.3 Hypothesis check
B6-21 cites Deser as **inherited literature** and explicitly does not apply it to M-FLS, so no project-setting check is required. The check is on the wording "consistent self-coupling … **fixes** the nonlinear self-interactions of Einstein gravity".

| Source premise | Status for the cited use |
|---|---|
| Free massless spin-2 field on Minkowski space | stated by Deser |
| Locality (footnote: abandoning it reconciles linearity and consistency) | a premise of the conclusion; not in the register wording |
| Source = total stress tensor defined via rigid-Lorentz currents; first-order formalism; choice of $g^{\mu\nu}$-density variables; "simple part" of $\tau_{\mu\nu}$ | premises and choices of the derivation; not in the register wording |

**Verdict: SUPPORTS-WITH-QUALIFICATION.** The source states that, under locality and the self-coupling requirement, the free spin-2 theory must become the full Einstein theory, and derives this in closed form. The qualification: this is a derivation with stated premises and specific choices, not a general uniqueness theorem proved in the paper. "Fixes" in B6-21 is accurate within these premises. The ESTABLISHED label can now carry an equation locator (R1-F3 noted its absence). This task makes no statement about later literature on the uniqueness question (none was retrieved).

---

## 5. Bronski–Johnson–Kapitula, arXiv:1207.3764 (B4K-22)

### 5.1 Locator and retrieval
J. C. Bronski, M. A. Johnson, T. Kapitula, "An Instability Index Theory for Quadratic Pencils and Applications", arXiv:1207.3764v1 (2012-07-16; the only arXiv version). The TeX source `QuadraticPencil13.tex` and the abstract page were retrieved. **The arXiv record carries no journal reference or DOI.** The journal identification "Commun. Math. Phys." used in B4K's notes therefore remains **unverified**. Read: §1 Eq. `e:i1`; §2 Lemma `l:noessential`; §3 in full through the theorem and its four remarks.

Numbering: `\numberwithin{equation}{section}` and `\newtheorem{theorem}{Theorem}[section]`. `thm:index` is the first theorem-class environment in §3, hence **Theorem 3.1 (inferred)**. No other theorem-like environment occurs in §3 before it, so the inference does not depend on whether lemmas share the counter.

### 5.2 Theorem as stated [EST: BJK arXiv:1207.3764v1, §3, Theorem 3.1 = `thm:index`, with Eqs. `e:i1`, `e:h1`, `e:h3`, `e:h4`, `e:h4a`, `e:kindex`, `e:h9`, `e:h7`, `e:h8`]
- Pencil: $\mathcal P_2(\lambda)=\mathcal A+\lambda\mathcal B+\lambda^2\mathcal C$ on a Hilbert space $X$, with $\mathcal A,\mathcal C$ self-adjoint and $\mathcal B$ skew-symmetric (`e:i1`).
- Hypotheses of `thm:index`: (h1) the assumption of Lemma `l:noessential`, i.e. $(P^\perp\mathcal AP^\perp)^{-1}P^\perp\mathcal BP^\perp$ and $(P^\perp\mathcal AP^\perp)^{-1}P^\perp\mathcal CP^\perp$ are compact on $\ker(\mathcal A)^\perp$; (h2) a positive self-adjoint $\mathcal S$ with $X_{\mathcal S}$ dense, $\mathcal B,\mathcal C$ $\mathcal S$-compact, $\mathcal A$ with $\mathcal S$-compact resolvent; (h3) $\mathcal C$ invertible; (i) $\mathcal B|_{\ker\mathcal A}=0$ (from the text before `e:h3`: solvability of $\mathcal Aa_1=-\mathcal Ba_0$ needs $\mathcal Ba_0\in\ker(\mathcal A)^\perp$); (ii) $(\mathcal C-\mathcal B\mathcal A^{-1}\mathcal B)|_{\ker\mathcal A}$ invertible.
- Conclusion: $k_r+k_c+k_i^-=n(\mathcal A)+n(\mathcal C)-n((\mathcal C-\mathcal B\mathcal A^{-1}\mathcal B)|_{\ker\mathcal A})$. Here $k_r$ counts positive real eigenvalues, $k_c$ counts complex eigenvalues with positive real part, and $k_i^-=\sum_{\lambda\in i\mathbb R}n(\mathcal L|_{E_\lambda})$. All are counted with multiplicity.
- First-order form, **printed explicitly** after `e:h1`: $\mathcal L=\mathrm{diag}(\mathcal A,\mathcal C^{-1})$, $\mathcal J=\begin{pmatrix}0&I\\-I&-\mathcal B\end{pmatrix}$, $w=(u,\lambda\mathcal Cu)$, $\mathcal J\mathcal Lw=\lambda w$. B4K inferred $\mathcal J$ from `e:h4a`. The inference is correct, and the source in fact prints it.
- Remark after the theorem: if all operators are real, $k_c$ and $k_i^-$ are even.

### 5.3 Check of B4K-22's identification [DER]
*Premises:* Theorem T's (F) $\dim=n<\infty$; (S) $K=K^\top$, $G=-G^\top$ real; (Ker) $\ker K=\mathrm{span}\,\Phi$; (C) $S=\langle\Phi,\Phi+GX_1\rangle\neq0$ with $KX_1=-G\Phi$ (register B4K-01).

| Item | Status | Reason |
|---|---|---|
| Pencil convention | **MATCHES** | $\mathcal A=K$, $\mathcal B=G$, $\mathcal C=I$ gives $K+\lambda G+\lambda^2I$, the characteristic pencil of $\ddot x+G\dot x+Kx=0$. $\mathcal J\mathcal L=\begin{pmatrix}0&I\\-K&-G\end{pmatrix}$ is T's companion matrix; $\mathcal L=\mathrm{diag}(K,I)$ is T's energy form. Checked: $(\mathcal L-\lambda\mathcal J^{-1})(u,\lambda u)=(\mathcal P_2(\lambda)u,0)$ with $\mathcal J^{-1}=\begin{pmatrix}-G&-I\\I&0\end{pmatrix}$. |
| (h1), (h2) | **HOLD** (finite dimension; take $\mathcal S=I$) | Every operator on $\mathbb C^n$ is compact, and $K$ is invertible on $\ker(K)^\perp$. |
| (h3) | **HOLDS** | $\mathcal C=I$. |
| (i) | **HOLDS** | $\langle G\Phi,\Phi\rangle=0$ for real skew $G$ and real $\Phi$, so $G\Phi\in\ker(K)^\perp$ ($\ker K$ is one-dimensional). |
| (ii) and "$\mathbf D=S$ exactly" | **HOLDS; wording qualified** | As a quadratic form on $\ker K$: $\langle(I-GK^{-1}G)\Phi,\Phi\rangle=\|\Phi\|^2+\langle GX_1,\Phi\rangle=S$, using $K^{-1}G\Phi=-X_1$ mod $\ker K$. As a $1\times1$ matrix in the orthonormal basis $\Phi/\|\Phi\|$, $\mathbf D=S/\|\Phi\|^2$. **The sign and hence $n(\mathbf D)=[S<0]$ are identical**, so the index is unaffected. "Factor one" is exact for the form value on the unnormalized $\Phi$, or if $\|\Phi\|=1$. |
| Counting conventions | **MATCH after doubling** | $k_c^{\rm BJK}=2k_c^{T}$ (T counts the first quadrant) and $k_i^{-,\rm BJK}=2k_i^{-,T}$ (T sums over $\mu>0$). BJK's own remark on evenness for real operators confirms this. |
| Conclusion | **MATCHES** | $k_r+2k_c+2k_i^-=n(K)+0-[S<0]$, which is Theorem T. |

**Verdict: SUPPORTS-WITH-QUALIFICATION.** The mathematical identification in B4K-22 is correct as read from the source. Qualifications: (a) "Theorem 3.1" is inferred from the TeX numbering, and the journal version, its numbering and its bibliographic data are unverified; (b) "factor one" should read "equal as a form value on $\Phi$ (equal up to the positive factor $\|\Phi\|^{-2}$ as a matrix in an orthonormal basis)". Neither qualification changes the verdict SPECIAL-CASE-OF-PUBLISHED or "T is not new as a theorem". B4K step 4 also records that BJK's compactness hypotheses **fail** for the continuum $l=0$ M-FLS pencil in $L^2$. That is consistent with (h1)–(h2) as read here; this task adds nothing to it.

---

## 6. Lin–Zeng, arXiv:1703.04016v4 (B4K-22, B4K-24, B4K-25)

### 6.1 Locator and retrieval
Z. Lin, C. Zeng, "Instability, index theorem, and exponential trichotomy for Linear Hamiltonian PDEs", arXiv:1703.04016v4 (2021-06-28; arXiv comment "To appear in Memoirs AMS"; no journal reference on the arXiv record). v4 is the latest version; its TeX source was retrieved (the unversioned and the `v4` e-prints are byte-identical). Read: §2.1 "Set-up" in full (Eq. (2.1), (H1)–(H3), Remarks 2.1–2.4); §2.4 "Index Theorems and spectral properties" through Theorem 2.3, Corollary 2.2 (`cor-instability-index`; corollaries have their own counter, and `C:decomposition` is Corollary 2.1) and the next remark. **Numbering inferred:** `\numberwithin{equation}{section}`. §2 starts at source line 777, and the 13th numbered equation of §2 is `counting-formula` = **(2.13)**. (2.10) `E:kr-kc`, (2.11) `E:ki` and (2.12) `defn-k-0` match B4K. Theorems in §2 share the theorem counter: `T:decomposition` = 2.1, `theorem-dichotomy` = 2.2, `theorem-counting` = **2.3**. Remarks have their own counter: `R:orthogonal-d-1` = 2.1, `R:assumptions` = **2.2**, `R:H3` = **2.3**.

### 6.2 Source statements [EST: Lin–Zeng v4, §2.1 (H1)–(H3), Remarks 2.2–2.3; §2.4 Eqs. (2.10)–(2.13), Theorem 2.3]
- Setting: $\partial_tu=JLu$ on a **real** Hilbert space $X$ (Eq. (2.1)).
- (H1) $J:X^*\supset D(J)\to X$ is anti-self-dual, $J^*=-J$.
- (H2) $L:X\to X^*$ is bounded and symmetric, with $\langle Lu,v\rangle$ a bounded symmetric form, and $X=X_-\oplus\ker L\oplus X_+$ (closed), $n^-(L)=\dim X_-<\infty$, with (H2.a) $\langle Lu,u\rangle<0$ on $X_-\setminus\{0\}$ and (H2.b) $\langle Lu,u\rangle\ge\delta\|u\|^2$ on $X_+$ for some $\delta>0$.
- (H3) $\ker i^*_{X_+\oplus X_-}\subset D(J)$.
- Remark 2.2: (H2) is equivalent to the existence of $\delta'>0$ with (i) $\sigma(\mathbb L)\cap[-\delta',\delta']\subset\{0\}$ and (ii) $\dim(\Pi_{-\delta'}X)<\infty$, where $\mathbb L$ is the Riesz representative.
- Remark 2.3: "(H3) is automatically satisfied if $\dim\ker L<\infty$".
- (2.10) $k_r=\sum_{\lambda>0}\dim E_\lambda$, $k_c=\sum_{\mathrm{Re}\,\lambda,\mathrm{Im}\,\lambda>0}\dim E_\lambda$; (2.11) $k_i^{\le0}=\sum_{\mu>0}n^{\le0}(L|_{E_{i\mu}})$; (2.12) $k_0^{\le0}=n^{\le0}(\langle L\cdot,\cdot\rangle|_{E_0/\ker L})$.
- Theorem 2.3: under (H1)–(H3), (i)–(ii) the spectrum and eigenvalues are symmetric under $\pm\lambda,\pm\bar\lambda$; (iii) $k_r+2k_c+2k_i^{\le0}+k_0^{\le0}=n^-(L)$ (2.13).
- The following remark: the formula with $k^-$ instead of $k^{\le0}$ is true only under non-degeneracy, and degeneracy is possible.

### 6.3 Checks
- **Quotations in B4K step 4 (§2.4, §4.4): CORRECT.** B4K's (H1), (H2) (boundedness, symmetry, decomposition, $\delta>0$), (H3) and both remark quotations match the source. B4K correctly uses $k_i^{\le0}$ (not $k_i^-$) in the continuum statement B4K-25, as the source's remark requires.
- **Finite-dimensional route to T (B4K-22, second correspondence) [DER]:** with $X=\mathbb R^{2n}$, $L=\mathrm{diag}(K,I)$, $J=\begin{pmatrix}0&I\\-I&-G\end{pmatrix}$, we get $J^\top=\begin{pmatrix}0&-I\\I&G\end{pmatrix}=-J$ (using $G^\top=-G$), so (H1) holds. (H2) holds with spectral subspaces, and (H3) holds by Remark 2.3. Under (C), $E_0=\mathrm{span}\{(\Phi,0),(X_1,\Phi)\}$ and $\langle L(X_1,\Phi),(X_1,\Phi)\rangle=S$, so $k_0^{\le0}=[S<0]$. In finite dimension, Krein non-degeneracy on each $E_{i\mu}$ is automatic (T's own lemmas, as B4K states), so $k_i^{\le0}=k_i^-$. (2.13) then gives T. **Correct** under T's premises.
- **Continuum use (B4K-24/B4K-25).** That (H1)–(H3) hold for the $l=0$ M-FLS linearization in $\mathbf X=H^1_{\rm rad}\times H^1_{\rm rad}\times\dot H^1_{\rm rad}\times(L^2_{\rm rad})^3$ is **B4K's derivation**, not a statement of the source. This task checked that the derivation targets the hypotheses as the source states them. It spot-checked the coercivity bound $\langle L_0y,y\rangle\ge\min(1-\omega^2,1)\|y\|^2_{\mathbf X}$ for $0<\omega<1$, and found it correct. The compactness ("coercive plus compact") step and the $D(J)$ bookkeeping for (H1) are written as sketches in B4K and were **not re-derived** here. Theorem 2.3 counts **eigenvalues**. It is not a statement about essential spectrum, which B4K-25 already says ("a linear spectral statement about eigenvalues only").

**Verdict: SUPPORTS-WITH-QUALIFICATION.** The locators and quotations are correct, the finite-dimensional route is verified, and the continuum hypotheses are quoted correctly. The qualification is that the continuum verification of (H1)–(H3) rests on B4K's partly sketched derivation, which this literature task did not re-audit in full. The Memoirs AMS version and its numbering were not retrieved.

---

## 7. Candidate references for the article's 12 "ref needed" statements (Q-B)

Article: `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md` (read-only). Statements are numbered A1–A12 in order of appearance. "Retrieved" means the TeX source of the arXiv version was read in this session (RETRIEVAL_LOG items 1–9). The bibliographic data come from the arXiv record; journal pages were not retrieved.

| # | Article statement (line) | Candidate reference and locator | Verdict | Qualification |
|---|---|---|---|---|
| A1 | A sound wave is a wave *in* something; molecules push on neighbours; the pattern travels while the air stays put (l. 23) | Attempted: Feynman Lectures Vol. I ch. 47 (refused by the proxy) | **NO-SUITABLE-SOURCE-FOUND** (attempt **NOT-RETRIEVED**) | Flanagan–Hughes (A2) mention sound only as an analogy for polarization, not as a medium wave. A textbook source is still needed. |
| A2 | A gravitational wave in GR is a ripple *of* spacetime geometry, with no separate medium (l. 23) | É. É. Flanagan, S. A. Hughes, "The basics of gravitational wave theory", *New J. Phys.* **7**, 204 (2005), doi:10.1088/1367-2630/7/1/204, arXiv:gr-qc/0501041; abstract ("spacetime is not just a stage … but is a participant"; gravitational radiation as the "radiative character" of "dynamical spacetime"), §1, §2 (GWs as the perturbation $h_{ab}$ of the metric) | **SUPPORTS-WITH-QUALIFICATION** | The source supports "GW = radiative perturbation of the dynamical spacetime metric". The phrase "with no separate medium underneath" is an interpretive gloss that is not stated in the source. |
| A3 | QFT describes particles as excitations of fields (l. 25) | F. Wilczek, "Quantum Field Theory", *Rev. Mod. Phys.* **71**, S85–S95 (1999), doi:10.1103/RevModPhys.71.S85, arXiv:hep-th/9803075; section "Survey": "both are excitations of the same underlying ur-stuff, the electron field. The electron field is thus the primary reality. The same logic … applies to photons or quarks …" | **SUPPORTS** | — |
| A4 | Derrick's scaling argument: a static lump in a broad class of 3D field theories can lower its energy by shrinking or spreading (l. 31) | **Secondary:** E. Nugaev, A. Shkerin, "Review of non-topological solitons in theories with $U(1)$-symmetry", arXiv:1905.05146 (published version doi:10.1134/S1063776120020077; journal title, volume and pages not confirmed in session), §II.A, text after Eq. (7): "the scaling argument by Derrick [Derrick:1964ww], which forbids the existence of static solitons in scalar field theories with a non-trivial potential in $d>1$". **Primary** Derrick 1964 (doi:10.1063/1.1704233): **NOT-RETRIEVED** | **SUPPORTS-WITH-QUALIFICATION** | Secondary source only. The source's class is "scalar field theories with a non-trivial potential, $d>1$"; the article's "broad class of simple static field theories" should match it. The mechanism ("shrinking or spreading") is not spelled out in the retrieved text. |
| A5 | Physicists have found several escape routes (l. 31) | Nugaev–Shkerin §II.A (time-dependent configuration evades Derrick); §I names topological solitons (sine-Gordon, skyrmions) and non-topological ones | **SUPPORTS-WITH-QUALIFICATION** | The retrieved text documents **one** escape route explicitly (time dependence/charge). It does not present the others as Derrick evasions. "Several" needs a further source, or the article could narrow the wording. |
| A6 | One escape: let the lump rotate internally in a "phase" direction while its shape stays fixed (l. 31) | Nugaev–Shkerin §II.A, Eq. (6) $\phi(r,t)=f(r)e^{i\omega t}$ (number inferred), and "Note that the configuration (6) is not static, hence the scaling argument by Derrick … is evaded" | **SUPPORTS** | — |
| A7 | Such objects are Q-balls, held together by a conserved charge (l. 31) | Nugaev–Shkerin §I: Q-balls are the "best-known representatives" of non-topological solitons; "Existence and stability of non-topological solitons is due to symmetries of a theory, or, equivalently, due to a presence of conserved charges"; Q-balls are "localized stationary solutions of finite charge and energy" [Coleman:1985ki]. **Primary** Coleman 1985: **NOT-RETRIEVED** | **SUPPORTS** | Secondary source; it attributes the name and concept to Coleman 1985, which was not retrieved. |
| A8 | Laue's theorem: stationary system in flat spacetime, conserved energy-momentum falling off fast enough, so the spatial stresses integrate to zero; sufficient conditions (l. 39) | Giulini 2018 (ledger key `Giulini2018`), §1.5, Theorem 1, Eqs. (17)–(20) | **SUPPORTS** | The theorem also assumes a **symmetric** tensor, and "fast enough" means faster than $1/r^3$. The article's "sufficient" matches the source's "a sufficient condition". |
| A9 | The classical test asks whether the charge decreases as the internal frequency increases (l. 51) | Nugaev–Shkerin §II.C.1, Eq. (24) $\partial Q/\partial\omega<0$ (number inferred) as "sufficient stability condition for Q-balls" [Friedberg–Lee–Sirlin; Lee–Pang; Panin–Smolyakov], with the footnote that the analogous condition was obtained earlier for NLS [Vakhitov; Kolokolov]. **Primary** VK 1973: **NOT-RETRIEVED** | **SUPPORTS** (for single-field Q-balls, Lagrangian Eq. (3) of the source, number inferred) | The same source states that the condition is **inapplicable** to Q-balls with additional massless fields producing long-range forces (gauged Q-balls) [Panin–Smolyakov]. That is consistent with, and relevant to, the article's next sentence (B2-17). It is not evidence about M-FLS (scalar massless $\sigma$), only a literature caution. |
| A10 | GR describes gravity by a spin-2 field, the metric, whose waves have two polarizations (l. 67) | (a) Flanagan–Hughes §2.1 "Globally vacuum spacetimes: Transverse traceless (TT) gauge": "gravitational waves have two polarization components"; (b) Deser 1970 "Metric Field", Eq. (1): linearized Einstein theory as "the free massless spin 2 field" | **SUPPORTS-WITH-QUALIFICATION** | Two sources combined: polarizations from (a), the spin-2 characterization from (b). Neither alone states the whole sentence. |
| A11 | A scalar field like σ has spin 0 (l. 67) | Deser 1970, footnote in the spin-zero section: "The simplest spin zero example, that of 'scalar gravitation', where a single scalar field is coupled to the trace of its stress tensor"; Introduction: "(spin 0) chiral Lagrangians" | **SUPPORTS-WITH-QUALIFICATION** | The classification is incidental in the source. A textbook statement would be a better citation, but none was retrieved. |
| A12 | Deser's argument: consistent self-coupling of a free massless spin-2 field leads to Einstein's nonlinear structure (l. 67) | Deser 1970 (ledger key `Deser1970`), abstract; "Metric Field", Eqs. (1), (9)–(12) | **SUPPORTS-WITH-QUALIFICATION** | As §4: under locality and the total-stress-tensor coupling; a derivation, not a general uniqueness theorem. |

Tally: SUPPORTS 5 (A3, A6, A7, A8, A9); SUPPORTS-WITH-QUALIFICATION 6 (A2, A4, A5, A10, A11, A12); NO-SUITABLE-SOURCE-FOUND 1 (A1). Primaries NOT-RETRIEVED: Derrick 1964, Coleman 1985, Vakhitov–Kolokolov 1973 (and the Feynman chapter for A1).

---

## 8. Model-assumptions register (neutrality standard §3) — settings against which hypotheses were checked

This task introduces no model. The register below records the project settings that the source hypotheses were checked against. It restates the cited project documents.

### Model assumptions register — M-FLS stationary radial branch, as used in §§1–3 (C1A, B1, B2)
| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Two continuous fields, real $\sigma$ (massless, $\sigma(\infty)=1$), complex $\psi$ with global $U(1)$ | `IMPOSED` | `docs/Faza_A_B…` §3; B2 §2 |
| Mathematical model | $\mathcal L=-\tfrac12\partial\sigma\cdot\partial\sigma-\partial\psi^*\cdot\partial\psi-\sigma^2|\psi|^2$ on flat $\mathbb R^{1,3}$; stationary $\psi=fe^{-i\omega t}$, $0<\omega<1$ | `IMPOSED` (model and ansatz X0) | C1 AUDIT §2.6; B2 §2 |
| Discretization | none (literature/derivation task) | `NOT APPLICABLE` | — |
| Regulator / cutoff | none | `NOT APPLICABLE` | — |
| Boundary conditions | regularity at 0; $f\to0$ exponentially; $\sigma=1-C/r+O(r^{-2})$ with $\nabla\sigma=O(r^{-2})$ | `IMPOSED` (premises P-a, P-b) | §1.4; LPS Eq. (10) |
| Other numerical choices | none | `NOT APPLICABLE` | — |
| Excitation ladder X0–X5 | X0: stationary spherical ansatz · X1: existence assumed (premise P-a), not re-examined here · X2–X5: not addressed | | |
| Geometric facets | dimensionality 3+1 and flat background `IMPOSED`; no effective metric examined | | |
| Result type | literature verification and conditional derivations (§1.4, §3.3, §3.4) | | |
| Scope sentence (N3) | "These checks hold for the classical M-FLS model under premises (P-a)–(P-c) and (M1)–(M3); they say nothing about other models or the foundational hypothesis." | | |

### Model assumptions register — finite real gyroscopic pencils / $l=0$ M-FLS linearization, as used in §§5–6 (B4K)
| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Mathematical model | $\ddot x+G\dot x+Kx=0$, $K=K^\top$, $G=-G^\top$ real, $\ker K=\mathrm{span}\,\Phi$, $S\neq0$ (Theorem T); continuum: B4K's $l=0$ linearization in $\mathbf X$ | `IMPOSED` (premises of T and of B4K step 4) | register B4K-01; `REPORT_STEP4.md` §4 |
| Discretization / regulator / numerics | none in this task | `NOT APPLICABLE` | — |
| Excitation ladder | linear spectral statements only; X3 criterion level at most; no X4/X5 | | |
| Result type | literature identification (finite) and quotation check (continuum) | | |
| Scope sentence (N3) | "The identification holds for finite real gyroscopic pencils under T's premises; the continuum statements remain those of B4K-24/25, conditional and linear." | | |

---

## 9. Classified statements

| ID | Statement | Class | Evidence | Scope | Confidence |
|---|---|---|---|---|---|
| C2-1 | Giulini 2018 Theorem 1: for symmetric, stationary $T$ on Minkowski space, $\int_\Sigma T^{\mu m}=0$ for all $\mu$, $m$ holds under the sufficient condition of conservation plus $T|_{\partial\Sigma}=0$ or fall-off $r^{-(3+\epsilon)}$ | EST | arXiv:1808.09320v1 §1.5, Thm 1, Eqs. (17)–(20) (numbers inferred) | as stated in the source | high (text); medium (printed numbering) |
| C2-2 | The M-FLS canonical tensor on a stationary solution with a $C/r$ tail satisfies Giulini's hypotheses with $\epsilon=1$ | DER | §1.4; premises P-a–P-c | classical M-FLS, stationary, $0<\omega<1$ | high |
| C2-3 | The boundary-flux step of C1A ($-4\pi C\sigma_\infty$) is not part of Giulini's theorem | DER | §1.5 | C1A route | high |
| C2-4 | Levin–Rubakov Eqs. (7)–(10) give $C=R=\sqrt{Q/2}$ in their normalization, as a large-$Q$ estimate with trial premises | EST | arXiv:1010.0030v1 Eqs. (4)–(10), text after Eq. (11) | $V=0$ FLS, large $Q$ | high |
| C2-5 | B2's conversion ($C/\sqrt Q\to1/\sqrt2$, $Q\omega^2\to2\pi^2$, $E\omega\to4\pi^2$, $(E/Q)/\omega\to2$) is reproduced, with the charge normalization implicit in LR | DER | §2.3 | large-charge approximation only | high |
| C2-6 | The LPS → B1/B2 map ($\mu=0$, $m=1$, $X=\sigma$, $Y=\sqrt2f$) reproduces the B1/B2 equations exactly, with $E_{\rm LPS}=2E$, $Q_{\rm LPS}=2Q$ and the same $C$ | DER | §3.3; premises M1–M3 | stationary radial equations and normalizations | high |
| C2-7 | LPS's printed $C=\sqrt{Q/2}$ differs by $\sqrt2$ from the LR estimate in LPS's own normalization ($C=\sqrt{Q_{\rm LPS}}/2$) | DER | §3.4 | the two printed formulas | high |
| C2-8 | Deser 1970 derives Einstein's nonlinearities from consistent self-coupling of the free massless spin-2 field, under locality and with first-order variables | EST | gr-qc/0411023v3 abstract; "Metric Field" Eqs. (1), (9)–(12) (author markers) | as stated in the source | high (text) |
| C2-9 | BJK Theorem 3.1 (`thm:index`) under $\mathcal A=K$, $\mathcal B=G$, $\mathcal C=I$ yields Theorem T; $\mathbf D=S$ as a form value, $S/\|\Phi\|^2$ as an orthonormal-basis matrix | DER | §5.3 | finite real gyroscopic pencils | high (mathematics); medium (numbering) |
| C2-10 | Lin–Zeng (H1)–(H3), Remarks 2.2–2.3 and Theorem 2.3/(2.13) are quoted correctly in B4K step 4 | EST | arXiv:1703.04016v4 §2.1, §2.4 | quotation check | high |
| C2-11 | Whether (H1)–(H3) hold for the continuum $l=0$ M-FLS linearization in $\mathbf X$ beyond B4K's sketch | OQ | not re-derived here | B4K-24 | — |
| C2-12 | The arXiv record of BJK carries no journal reference; the "Commun. Math. Phys." identification is unverified | EST (negative bibliographic finding about the arXiv record only) | ABS page, item 4 | bibliographic | high |
| C2-13 | Article candidates A2–A12 as in §7; A1 has no retrieved source | EST / NO-SUITABLE-SOURCE-FOUND per row | §7 | per row | per row |
| C2-14 | Nugaev–Shkerin state that $\partial Q/\partial\omega<0$ is inapplicable to Q-balls with additional massless long-range fields (gauged case) | EST | arXiv:1905.05146 §II.C.1 text after Eq. (25) | as stated in the source (gauged Q-balls, Q-tubes); not a statement about M-FLS | high |
| C2-15 | Whether LPS intended a charge definition other than their printed Eq. (4)/(7) | OQ | §3.4 | — | — |

## 10. Negative results and unresolved points

- **No DOES-NOT-SUPPORT verdict** among the six register works. No hypothesis was found to be violated by the project's setting. The flagged risks (fall-off under a $1/r$ tail; BJK pencil conventions; Lin–Zeng quotation; LR normalization) were checked and did not materialize as mismatches. They produced qualifications only: the implicit LR charge normalization, the BJK normalization wording and numbering inference, the Lin–Zeng continuum sketch, and Deser's premises.
- **Four retrievals failed** (Derrick 1964, Coleman 1985, Vakhitov–Kolokolov 1973, Feynman Lectures ch. 47): proxy or publisher refusals. These are retrieval failures, not findings about the sources.
- **A1 (sound as a wave in a medium)** has no retrieved source.
- **A5 ("several escape routes")** is only partly supported: one route is documented in the retrieved text.
- **No printed equation or theorem number was read from a compiled PDF.** All numbers are inferred from TeX sources (labels exact), and journal-version numbering is unverified for every work.
- The C1A trace identity's general mechanism ("scale invariance makes the trace a total derivative") still has no retrieved citation (unchanged from C1 AUDIT §6).

## 11. Open questions

1. [OQ] Does the published (journal) version of BJK exist, where, and with what theorem number? The arXiv record names none.
2. [OQ] A retrievable textbook or primary source for A1 (sound) and for "several escape routes" (A5), and the primary texts of Derrick 1964, Coleman 1985 and Vakhitov–Kolokolov 1973.
3. [OQ] Full re-derivation of B4K's continuum (H1)–(H3) argument (compactness step, $D(J)$ bookkeeping): a task for a B4K review, not for C2.
4. [OQ] (Unchanged from B2.) Whether LPS intended a different charge definition for $C=\sqrt{Q/2}$.

## 12. Repository check
`make verify`: "SUMMARY: 30 passed, 0 failed" (exit 0), run after all edits. The register checker `sim/lab/d1_register/check_register.py` was also run, because this task edits `publication/2026-12/REFERENCES.md`: exit 0, "reference_keys=4" parsed, R9 passing. `make replay-check` and `make stage0-verify` were not run, because this change cannot affect them (no code or fixture touched).
