# Hypothesis map — sources S1, S2 (+ W1–W3) against target (T) for massless-$\sigma$ M-FLS, $l=0$

**Scope (N3).** Every classification below concerns only the $l=0$ quadratic form $q^{UW}$ of the M-FLS linearization (massless real $\sigma$, $\sigma(\infty)=1$, complex $\psi$, flat $\mathbb R^{1,3}$) about the nodeless radial background $\psi=f(r)e^{-i\omega t}$, $0<\omega<1$, on $H^1_{\rm rad}\times\dot H^1_{\rm rad}$, as in `REPORT_STEP5.md` §2. Target (T): $n^-(q^{UW})\le1$.

**Location convention.** A reviewer can check S2 against its arXiv v3 LaTeX source: `stability_gQb3.tex`, SHA-256 `b6b8573552faf25974348339d9e01ffa8a34fab6b9b0adec8deb411e6590f9cd`, inside the e-print R03 of the retrieval log. Locations give the section, the LaTeX equation `\label`, and the source line number ("l."). Printed PDF page and equation numbers were **not** determined: the sandbox had no working PDF text tool, and an automatic equation count was unreliable. W1 is `text-aug19final.tex` (R12) and W2 is `wickQballs_v3.tex` (R14).

Classification: **HOLDS** (with derivation or repository record) · **FAILS** (with reason) · **UNVERIFIED**.

## 0. Mapping M-FLS → S2's two-field class [DER]
Premises:
- $K$ as in `REPORT_STEP5.md` §2.
- The normalization record `research/track-b/B4s-linear-spectral/REPORT.md` l.100–106: $U=\sqrt2u$, $W=w$, kinetic metric from $|\partial_t\psi|^2$ versus $\tfrac12(\partial_t\sigma)^2$.

In S2 §2.2 (l.291–294) the action is $S=\int(\partial\phi^*\partial\phi+\tfrac12\partial\chi\partial\chi-V(\phi^*\phi,\chi))$. Take
$$\chi=\sigma-1,\qquad V(\phi^*\phi,\chi)=(1+\chi)^2\,\phi^*\phi .$$
Then S2's coefficient definitions (`U2field`, `W2field`, l.336–340) give:
- $U=\sigma_0^2$, $S=0$, $W=f^2$, $Y=2\sigma_0f$.
- `Lu`, `Lvarphi` (l.330–332) give $L_u=-\Delta+\sigma_0^2-\omega^2=L_\omega$ and $L_\varphi=-\tfrac12\Delta+f^2$.
- `eqforf`, `eqforg` become $L_\omega f=0$ and $-\Delta\sigma_0+2f^2\sigma_0=0$, the step-5 background equations.

With $U=\sqrt2u$ and $W=\varphi$:
$$\langle L_+(u,\varphi),(u,\varphi)\rangle=\langle L_\omega u,u\rangle+4\langle\sigma_0fu,\varphi\rangle+\tfrac12\langle(-\Delta+2f^2)\varphi,\varphi\rangle=\tfrac12\,q^{UW}(U,W).$$
The rescaling is positive and invertible, so the two forms have the same index on corresponding spaces. S2 writes the phase as $e^{i\omega t}$ and step 5 as $e^{-i\omega t}$. That is complex conjugation ($\omega\to-\omega$ in the equations, and $\omega$ enters $L_+$ only through $\omega^2$), so $L_+$ is unchanged.

**Space mapping [DER; premises (S1), (S2) of step 5, and the min–max principle (standard, not retrieved)].**
- S2 counts negative *eigenvalues* of $L_+$ as an operator on $L^2(\mathbb R^d)^2$, all angular sectors (l.184, l.389).
- Its $L^2$ essential spectrum is $[0,\infty)$ (step 4 C5). So the negative spectrum is discrete, and its multiplicity count equals $n^-$ of the form on $H^1\times H^1$.
- $H^1_{\rm rad}$ is dense in $\dot H^1_{\rm rad}$, and $q^{UW}$ is continuous there (S1). The perturbation argument of step 5 §3.2 then gives $n^-(q^{UW}|H^1_{\rm rad}\times H^1_{\rm rad})=n^-(q^{UW}|H^1_{\rm rad}\times\dot H^1_{\rm rad})$.
- Hence **S2's hypothesis "only one negative eigenvalue of $L_+$" (all sectors) implies (T).** The converse fails, because (T) says nothing about $l\ge1$.

## 1. S2 — Panin & Smolyakov, arXiv:1612.00737 v3, §2.2 (and the §2.1 steps it invokes "in full analogy", l.389)
The result in §2.2 is a criterion: "there are no unstable modes with $\gamma\neq0$ for $\frac{dQ}{d\omega}<0$" (l.394, after `F0deftwofield`). It is not an index bound.

| # | Hypothesis (short quote) | Location | Role in S2 | Status for massless-$\sigma$ M-FLS | Evidence |
|---|---|---|---|---|---|
| H1 | action "$\partial_\mu\phi^*\partial^\mu\phi+\frac12\partial_\mu\chi\partial^\mu\chi-V(\phi^*\phi,\chi)$" | §2.2, l.291–294 | model class | **HOLDS** | §0 mapping: $V=(1+\chi)^2\phi^*\phi$. **(c) $\sigma$ potential:** S2 allows a general $V$ and imposes no $\chi$ self-potential or $\chi$ mass, so "no $\sigma$ potential" is inside the class. |
| H2 | "$f(r)>0$ for any $r$", "$\partial_rf|_{r=0}=0$", "$\lim_{r\to\infty}f=0$", "$\partial_rg|_{r=0}=0$", "$\lim_{r\to\infty}g(r)=0$" | §2.2, l.300–302 | background | **HOLDS** | $f>0$ nodeless, $f\to0$: step-5 MA §2 and (S3). $g=\sigma_0-1\to0$: (S3). Regularity at $0$: smooth radial background (S3, MA). **(b) exponential decay:** S2 asks only $g\to0$, not exponential decay, so the $1/r$ tail is admitted here. |
| H3 | equations `eqforf`, `eqforg` | §2.2, l.306–310 | background | **HOLDS** | §0 mapping |
| H4 | "unstable modes can have only the form" (`pertdef2fields`, `pertchidef2fields`), derived using "$\langle-\Delta+U-\omega^2\rangle_{\xi_2}\ge0$ for any $\xi_2$" | §2.2 l.341; App. B l.792–864 (l.860) | reduction to real $\gamma$ | **HOLDS** (premise of App. B) | $L_\omega\ge0$: step 5 §3.0 [DER, sketch, medium-high]. Not needed for (T). |
| **H5** | "**we assume that there is only one negative eigenvalue of the operator $L_{+}$**" | §2.2, l.389 | **explicit assumption, not proven** | **UNVERIFIED**. By §0 it implies (T) and is strictly stronger (all sectors). It is exactly the open content of OQ5-1. | S2 gives no proof. See H11 and H12. |
| H6 | "orthonormal system of eigenfunctions of the operator $\hat L$, which is supposed to be full" | §2.1 l.184, invoked in §2.2 l.389 | criterion proof | **FAILS** as literally stated; S2 replaces it (H7, H8) | $\sigma$-channel essential spectrum $[0,\infty)$ (step 4 C5), so there is no complete eigenbasis. Bears on the criterion, not on (T). |
| H7 | continuous spectrum "does not change the proof if $\lambda_{c}>\lambda_{1}>0$" | §2.1 footnote, l.190 (after `Phidec`) | criterion proof | **FAILS** | **(d) spectral gap at continuum edge:** for massless $\sigma$, $\lambda_c=0$ (step 4 C5). **(a) $\sigma$ mass gap:** absent. |
| H8 | "spectrum of the operator $L_{+}$ is purely continuous and starts from $\lambda_{c}=0$. In this case **we expect** $d(\tilde\lambda)\to0$ for $\tilde\lambda\to0$ because of (`LPhieq2fields`)" | §2.2, l.396 | criterion, massless case (cites W1, W2) | **UNVERIFIED** (S2 states an expectation, not a proof) | For M-FLS the $\chi$-component of $L_+^{-1}\Phi_+$ is $\partial_\omega\sigma_0\sim-C'(\omega)/r\notin L^2$ (step 4 l.172). So S2's $L^2$ expansion needs justification. Step 4 instead treats this in $\mathbf X$ via Lin–Zeng. Bears on the criterion, not on (T). |
| H9 | differentiability in $\omega$: "By differentiating equations (`eqforf`) and (`eqforg`) with respect to $\omega$" | §2.2, l.380–387 (`LPhieq2fields`) | criterion | **UNVERIFIED** | This is (A1) of step 4, which is ASSUMED there. |
| H10 | "the whole operator $L_{+}$ is bounded from below" | §2.2, l.398 | spectral setting | **HOLDS** (the semiboundedness part only) | Step 4 (S1)–(S2): bounded form, coercive plus compact [DER, sketch]. |
| H11 | "**one can hope** that at least in the most cases the whole operator $L_{+}$ … has only one negative eigenvalue" | §2.2, l.398 | authors' own status of H5 | n/a (shows H5 is not proven in S2) | direct quote |
| H12 | "For the one-dimensional case $d=1$ this restriction fulfills automatically … However, this is not so for the case $d>1$ … seems to be fulfilled at least for the simple scalar field potentials" | §2.1, l.170 | authors' own status in $d=3$ | n/a (shows H5 is not proven for $d=3$ in S2) | direct quote |
| H13 | "(the same restriction on the number of negative eigenvalues of an analogous operator was obtained for the two-field model proposed and examined in [Friedberg:1976me])"; and "The proof of [LeePang, Friedberg:1976me] was based on examining the properties of the energy functional of the system, while keeping the charge fixed." | §2.2 l.389; §2 intro l.60 | attribution to S1 and W3 | **UNVERIFIED** | S1 and W3 are unreachable. "Obtained" is ambiguous between "derived" and "also required". Recorded as S2's statement about S1, not as a fact about S1. |

**S2 verdict: RELATED-RESULT-ONLY.** S2 §2.2 is a Vakhitov–Kolokolov-type criterion that **presupposes** H5 ⇒ (T). It does not prove H5 or (T). Its authors call H5 an assumption (l.389) and a hope (l.398), and say it is not automatic for $d>1$ (l.170). For the massless case, its gap hypothesis H7 fails and its replacement H8 is only an expectation. Those two affect the criterion, not (T).

## 2. S1 — Friedberg, Lee, Sirlin, Phys. Rev. D 13, 2739 (1976)
| # | Hypothesis | Location | Status |
|---|---|---|---|
| — | none quoted: no full text retrieved | — | — |

**S1 verdict: FULL-TEXT-UNREACHABLE.**
- APS is subscription-only: R07, and the PDF returned HTTP 401 (R08).
- OSTI 7364114 could not be reached from this sandbox (R05, R06, R09). Whether OSTI hosts a full text is **unknown**.
- INSPIRE lists no document (R04).
- S2's two statements about S1 (H13) are secondary and stay UNVERIFIED. They do not supply a verdict.

## 3. Further works under the stop rule (S2 cites each for the stability step)
| Work | What it contains on the index question (located quotes) | Bearing on (T) |
|---|---|---|
| W1 Levin–Rubakov, arXiv:1010.0030 | Same structure as massless-$\sigma$ FLS: "$V(\phi)=0$", "$\phi_{vac}=\phi_1>0$" (l.124, l.129). "The $Q$-ball is stabilized by the gradient energy" (abstract l.74; l.141) is an energy-balance estimate under "we assume that the potential well … forces the wave function … to vanish at $r>R$; this assumption will be justified for large $Q$" (l.145–147). "these expressions are estimates only" (l.212). No linearization, perturbation or eigenvalue statement: a case-insensitive search for perturb/lineari/eigenval/negative/fluctuat/spectrum gives 0 matches. | **RELATED-RESULT-ONLY** for (T): large-$Q$ energy estimate, not a linear index bound. |
| W2 Nugaev–Smolyakov, arXiv:1605.02056 | Different model: cubic coupling $V=h\phi\chi^*\chi$ (Wick–Cutkosky; l.71), massless $\phi$. §3 l.189: "the stability criterion proposed in [Friedberg:1976me, LeePang] implies that solutions on the lower branches … are classically stable … $\frac{dQ}{d\omega}<0$, which is one of the conditions necessary for the classical stability of such a two-field model [Friedberg:1976me]". l.208: "all Q-balls in the model of [Levin:2010gp] can be absolutely stable (because $\frac{dQ}{d\omega}<0$ and $E<M|Q|$)". No eigenvalue-count statement: a search for eigenval/negative eigen/lineari/spectrum gives no matches. | **RELATED-RESULT-ONLY**: applies the FLS criterion and does not prove an index bound. "One of the conditions" indicates, secondarily, that S1's criterion has further conditions. Not verified against S1. |
| W3 Lee–Pang, Phys. Rept. 221, 251 (1992) | not retrieved (R16, R17) | **FULL-TEXT-UNREACHABLE** |

## 4. Explicit massless-$\sigma$ checks (task requirement)
| Dependence | Where it enters S2 | Status |
|---|---|---|
| (a) mass gap of $\sigma$ | Not a hypothesis of the §2.2 statement. Used implicitly through the gap footnote (H7) | H7 **FAILS**; no gap |
| (b) exponential decay of $\sigma-\sigma(\infty)$ | Not required (H2 asks only $g\to0$). Enters implicitly through $L^2$ membership of $\partial_\omega g$ in the expansion (H8) | H2 **HOLDS**; H8 **UNVERIFIED** ($\partial_\omega\sigma_0\sim1/r\notin L^2$) |
| (c) $\sigma$ potential | General $V$; no $\chi$ potential required | **HOLDS** |
| (d) spectral gap at continuum edge | H7 (gap), H8 ($\lambda_c=0$ case) | H7 **FAILS**; H8 **UNVERIFIED** |
| index hypothesis itself | H5 | **UNVERIFIED** (assumed in S2) |

None of (a)–(d) is a hypothesis *for the index statement*, because S2 makes no index statement: it assumes one (H5). They are hypotheses of the criterion that follows from H5.
