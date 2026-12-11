# C1 novelty matrix — preregistration

> **Track:** C · **Task:** C1 novelty matrix (`repo-7fe`) · **Author:** Claude (Opus 5.5), research-author role · **Date:** 2026-12-11
> **Nature:** literature and positioning only. Nothing is computed. No physical axiom, field, coupling or sector is introduced. No historical, frozen or register file is edited. Nothing under `benchmarks/` is consulted.
> **Fixed before the first literature retrieval of this session.** Its SHA-256 is in `PREREG.sha256.txt`. Any later change is recorded as a dated deviation in `NOVELTY_MATRIX.md` §0, never by editing this file.

## 1. Question

For each row below, what does retrieved prior literature already establish, and which of the six categories (§3) does the row fall into under the mechanical rule (§4)?

**Success:** every row gets exactly one category produced by the rule in §4, with the sources (retrieved or marked unverified) and a written mapping; the retrieval log is complete; the positioning sentences are no stronger than the category.
**Failure:** a category not produced by the rule; ESTABLISHED or POTENTIALLY-NOVEL without the evidence the rule demands; a section, equation or theorem number given for a source whose text was not read; an integrated classification changed without a retrieved counterexample; any statement generalised beyond the row's model or result to the foundational hypothesis (N3).

## 2. Row list (core statement of each row is fixed here)

| Row | Core statement assessed (project source) |
|---|---|
| **R1** | Virial identity $4\pi C_\sigma=E$ (dimensionless, $\sigma_\infty=1$), hence $M_g=M_i$, for stationary finite-energy solutions of the massless-$\sigma$ FLS ("M-FLS") model. `docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md:123–151`; audit `research/track-c/C1-virial-identity/AUDIT.md` §6. Integrated classification: reformulation of established results, no novelty claimed (C1A-02). |
| **R2a** | Weinberg–Witten theorem statement (3+1D, Lorentz-covariant conserved $T^{\mu\nu}$, Poincaré-covariant positive-norm states ⇒ no massless $|h|>1$ particle with nonzero $T^{\mu\nu}$ matrix elements) and the Breit-frame rotation proof sketch. `docs/Faza_C3_Weinberg_Witten_i_Emergentni_Spin2.md:23–29, 55–73`. |
| **R2b** | Cubic lattice with 6 symmetric tensor components per site, discrete linearized 3D Einstein operator $-\epsilon_{iab}\epsilon_{jcd}\tilde k_a\tilde k_c$, $\tilde k_a=\tfrac2a\sin(k_aa/2)$: spectrum $\{-\tilde k^2,0,0,0,\tilde k^2,\tilde k^2\}$; two TT modes with $\omega^2=c_g^2\tilde k^2$; IR isotropy and UV cubic anisotropy $\delta c/c=-(ka)^2/24,\,/48,\,/72$ along [100],[110],[111]; elastic penalty leaves 3 extra longitudinal modes, exact constraint $\Delta_iE_{ij}=0$ removes them. `Faza_C3…:76–113, 119–134, 136–145`. |
| **R3a** | Myrheim–Meyer dimension estimator $f(d)=\Gamma(d+1)\Gamma(d/2)/(4\Gamma(3d/2))$ recovers $d=2,3,4$ from Poisson sprinklings of Minkowski intervals. `docs/Faza_E2_Kauzalna_Mreza_i_Lorencova_Simetrija.md:45–48, 80–86`. |
| **R3b** | Longest chain length $L_{\max}\simeq\sqrt{2\rho}\,\tau\,(1-1.7711/(2N^{1/3}))$ in 1+1D estimates proper time. `Faza_E2…:49–52, 88–95`. |
| **R3c** | The 2D nonlocal causal-set d'Alembertian $\Box_{\rm CS}$ with kernel $f(n,\epsilon)$ (as written), tending to $\Box$ (and $\Box-\tfrac12R$ in curved spacetime), checked numerically on test fields at rest and under a $\beta=0.8$ boost. `Faza_E2…:53–63, 97–104`. |
| **R3d** | Poisson sprinkling into Minkowski space is statistically Lorentz invariant (no preferred frame), unlike a regular lattice; numerically a boost ratio 1.0022 versus 2.000. `Faza_E2…:25–27, 69–76`. |
| **R4** | Theorem T (finite gyroscopic pencil index count $k_r+2k_c+2k_i^-=n(K)-n(S)$). `research/track-b/B4k-krein-index/REPORT.md:95–98`; integrated classification SPECIAL-CASE-OF-PUBLISHED (`REPORT_STEP4.md:13`). |
| **R5** | M-FLS branch criteria: $\tilde E/\tilde Q<1$ (energetic) and $d\tilde Q/d\tilde\omega<0$ (Vakhitov–Kolokolov-type) on sampled $\tilde\omega\in[0.22,0.95]$. `Faza_A_B…:198–211`; `research/track-b/B2_MFLS_BRANCH_CRITERIA.md` §§6–8. |

A row whose source statement contains several sub-claims is classified on the core statement above. Sub-claims may be commented on in the matrix but do not change the rule's output.

## 3. Categories

1. **ESTABLISHED** — a retrieved source states the core statement itself, with premises the same up to notation.
2. **REFORMULATED** — a retrieved source states a result from which the core statement follows by an explicitly written mapping (substitution, specialisation, change of variables, or a short standard computation shown in the matrix), with the project's premises implying the source's.
3. **COMPUTATIONAL-DEMONSTRATION** — the core statement is a numerical check or reproduction of a result that a retrieved source states (analytically or numerically) for the same construction.
4. **POTENTIAL-EXTENSION** — retrieved sources establish the framework or a close result, but the core statement differs in a named premise, model or quantity not covered by any retrieved source, and the row is not REFORMULATED.
5. **POTENTIALLY-NOVEL** — reported as **"unknown whether novel"** unless rule §4 N is met.
6. **UNRESOLVED** — the sources needed to apply rules 1–5 could not be retrieved, or what was retrieved is ambiguous.

## 4. Mechanical decision rule (apply in order; first match wins)

- **Step 0 (integrated rows).** For R1 and R4, the integrated classification stands unless a *retrieved* source gives a counterexample to it. Vocabulary mapping: C1A-02 "reformulation of established results" ↦ REFORMULATED; B4k "SPECIAL-CASE-OF-PUBLISHED" ↦ REFORMULATED (specialisation). New sources are only added.
- **Step 1.** If a source retrieved this session (or retrieved in an earlier integrated lab session and recorded there, flagged as such) states the core statement with the same premises → ESTABLISHED.
- **Step 2.** Else if such a source states a result and the matrix writes an explicit mapping to the core statement → REFORMULATED.
- **Step 3.** Else if the core statement is numerical and such a source states the result being checked for the same construction → COMPUTATIONAL-DEMONSTRATION. (If a row has both an analytic statement covered by Step 1/2 and a numerical check of it, Step 1/2 wins for the row; the numerical part is noted as a computational demonstration in the commentary.)
- **Step 4.** Else if retrieved sources establish the framework but a named element is not found in any of them → POTENTIAL-EXTENSION, with the element named.
- **Step N (novelty).** POTENTIALLY-NOVEL may be stated only if all of: (a) every search in the row's plan was executed and logged; (b) at least two closest-prior-art sources were read in full or in the relevant sections and shown not to contain the statement; (c) no mapping of Step 2 is found. Otherwise the row is reported as POTENTIAL-EXTENSION or UNRESOLVED with the wording "unknown whether novel".
- **Step 5.** If the sources needed for Steps 1–4 were not retrieved → UNRESOLVED.
- **Verification rule.** Only sources retrieved this session carry `verified: true`. Sources retrieved only in earlier integrated lab sessions are cited as "verified in <artifact>", not as verified here; they may support Step 0 but a fresh Step 1/2 classification needs a source retrieved this session. A failed retrieval is an operational gap, never evidence of novelty. No section, equation or theorem number is given for a source whose text was not read.

## 5. Per-row search plan (cap: about 20 source retrievals; search-engine queries logged separately, cap 8)

| Row | Planned retrievals (closest prior art first) |
|---|---|
| R1 | one arXiv/web query for an explicit scalar-charge–energy (virial) relation for Q-balls with massless scalar hair; re-read Loiko–Perapechka–Shnir (arXiv:1805.11929) only if the query yields nothing new |
| R2a | Weinberg & Witten, Phys. Lett. B 96 (1980) 59 (publisher page); a retrievable secondary exposition of the theorem (located by one query, e.g. Loebbert's essay) |
| R2b | Xu, "Novel algebraic boson liquid phase with soft graviton excitations" (arXiv:cond-mat/0602443); Gu & Wen, "A lattice bosonic model as a quantum theory of gravity" (arXiv:gr-qc/0606100) |
| R3a | Surya, "The causal set approach to quantum gravity" (arXiv:1903.11544) for the estimator; a primary or near-primary source for the Myrheim–Meyer formula (Meyer thesis / Myrheim preprint if accessible; otherwise Reid arXiv:gr-qc/0207103) |
| R3b | Brightwell & Gregory, PRL 66 (1991) 260 (publisher page); Baik–Deift–Johansson (arXiv:math/9810105) for the 1.7711 constant; Surya review |
| R3c | Sorkin, "Does locality fail at intermediate length-scales" (arXiv:gr-qc/0703099); Benincasa & Dowker, "The scalar curvature of a causal set" (arXiv:1001.2725) |
| R3d | Bombelli, Henson & Sorkin, "Discreteness without symmetry breaking: a theorem" (arXiv:gr-qc/0605006); Surya review |
| R4 | arXiv abstract page of 1207.3764 (journal reference only) |
| R5 | Loiko–Perapechka–Shnir (arXiv:1805.11929) for the branch, $E$–$Q$ and stability discussion in the same model; Vakhitov–Kolokolov 1973 (publisher page); Friedberg–Lee–Sirlin 1976 (APS abstract) |

If a planned retrieval fails, at most one substitute retrieval per row is allowed, logged as such.
