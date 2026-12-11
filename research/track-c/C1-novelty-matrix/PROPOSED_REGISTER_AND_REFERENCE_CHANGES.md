# Proposed register and reference changes (for a later D1/C2 task; not applied)

> These proposals come from C1 novelty matrix r3, revised in r4 (2026-12-11).
>
> This task does not edit `publication/2026-12/CLAIMS_REGISTER.md`, `REFERENCES.md` or the technical report. Every item below is a **proposal** [DER from `NOVELTY_MATRIX.md` §§12–13] and is UNREVIEWED.
>
> Source numbers `S3-n` refer to r3 retrievals and `S4-n` to r4 retrievals, both listed in `SEARCH_LOG.md`.

1. **Levin–Rubakov reference: byline and locators.**
   - The byline of arXiv:1010.0030v1 is "A. Levin, V. Rubakov" (S3-15, S4-15). The arXiv metadata lists Rubakov first (S3-1).
   - Journal: Mod. Phys. Lett. A 26, 409–413 (2011) (S4-2).
   - Locators: Eqs. (4)–(10). Eqs. (8)–(10) are stated to be exact in the large-$Q$ limit.
2. **C1A-02 context.**
   - Add as prior art: Levin–Rubakov Eqs. (9)–(10) ($E=4\pi\phi_1C$ at large $Q$), and Giulini, arXiv:1808.09320, Theorem 1.
   - The classification stays "reformulation; no novelty claimed".
   - Optional note: Nugaev–Smolyakov, EPJC 77, 118 (2017), arXiv:1605.02056, was checked in r4 and is **not** prior art for the identity (matrix §13.4). The exact all-$Q$ statement stays unknown whether novel.
3. **B4K-20 (open question on novelty).**
   - Proposed update: Theorem T is the finite-dimensional case of BJK arXiv:1207.3764v1 Theorem 3.1, with $\mathcal A=K$, $\mathcal B=G$, $\mathcal C=I$, as B4k step 4 already records.
   - The factors of two come from complex conjugation alone, for real coefficients:
     - $k_c^{\rm BJK}=2k_c$;
     - $k_i^{-,\rm BJK}=2k_i^-$, where $k_i^-$ counts only negative Krein indices of purely imaginary eigenvalues;
     - $k_r^{\rm BJK}=k_r$.
   - The reflection $\lambda\mapsto-\lambda$ contributes no factor (matrix §13.3, F1; `REPORT_STEP4.md` §2.3).
   - The classification would be "special case of published; no novelty claimed". The r3 caveat about checking the factor-of-two convention against `REPORT_STEP4.md` is withdrawn: that check was done in r4.
4. **New entries, if C3 and E2 enter the register.**
   - C3's packet run is unprojected and tests only the TT sector. Its $xz$/$yz$ divergence-penalty coefficient is twice the spectral matrix's (matrix K27, K35).
   - The C3 Weinberg–Witten sketch omits the translation-generator premise and the space-like restriction (K5).
   - The R3b mean correction is BDJ Theorem 1.2, Eq. (1.10) (K32).
   - For the hypothetical projected comparison construction only: on the cubic Brillouin zone, the transverse-trace stiffness $2\lambda_{\rm tr}-\tilde k^2$ is positive throughout only if $\lambda_{\rm tr}>6$ (K43).
5. **Weinberg–Witten.**
   - Keep the DOI and pages (INSPIRE record 154422; S3-29, S4-27).
   - Do not add in-paper locators until the text has been read in an author-side retrieval.
6. **PREREG amendment for bundled rows (review r3 F6; owner or D1 decision).**
   - A dated amendment to `research/track-c/C1-novelty-matrix/PREREG.md` §4 would let a row whose core statement bundles separable elements be classified element by element.
   - Under such an amendment, R2b's stencil algebra would likely be REFORMULATED. This is a guess and has not been decided.
   - The author did not make this amendment in a revision of the same task, because it would change a row's rule output after the evidence was seen.
7. **Bibliographic checks.**
   - Surya, Living Rev. Relativ.: cite by DOI 10.1007/s41114-019-0023-1 until the volume and article number are verified. No author retrieval showed them.
   - Sorkin, gr-qc/0703099: the arXiv comment names "Towards Quantum Gravity" (D. Oriti, ed., CUP 2007) as the forthcoming venue. The chapter record in "Approaches to Quantum Gravity" (CUP 2009), pp. 26–43, is reviewer-retrieved only.
   - Both items should be verified before entering `REFERENCES.md`.
