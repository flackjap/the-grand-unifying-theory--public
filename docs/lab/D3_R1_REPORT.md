# D3 r1 report: first full draft of the popular-science article (2026-12-11, revision 3)

Author: Claude (research-author role). Status: UNREVIEWED until a cross-provider review record accepts it. Revisions 1–3 answer review findings F1–F6, R1–R6 and D3-R2-01…05 (last section).

## Question and conditions fixed before drafting

**Question.** Can claims register r4 and technical-report Sections 3–4 support a faithful 3,000–5,000-word non-specialist account without overstatement, and which arc items lack eligible support?
**Success.** The draft passes `check_article.py`, at least five corrupted copies fail, and the required caveats and an N3 sentence are present. **Failure.** Any task failure criterion, or a checker that does not discriminate.
**Preregistration.** `sim/lab/d3_article/forbidden_phrases.txt` was written before any article text. Its SHA-256 is `58fa02b13d46be2f0cc83f08176bb0aae3133d8f33c308f12cab4679412a90d0`, hard-coded in the checker. The hash cannot prove when the file was written. The checks added in revisions 1–3 are **not** preregistered.

## Outcome (NUMERICAL_OBSERVATION; commands in `sim/lab/d3_article/README.md`)

- `check_article.py`: exit 0, PASS, 4,566 body words. Register citations: 70 to REVIEWED-CROSS-PROVIDER entries, 39 to REVIEWED-SAME-PROVIDER entries, 44 marked UNREVIEWED and 3 `withdrawn` mentions. The cited IDs are 66 distinct IDs in `reg`/`reg-unrev` tags (withdrawn mentions excluded) plus 3 distinct withdrawn IDs. All 39 untagged sentences are on the audited allowlist, and all 12 section headings are on `approved_headings.txt`. Register digest `cceb867b…a565`, 248 entries (`data/lab/d3_article/check_pass.log`).
- `run_controls.py`: the baseline passes, and all 52 corrupted copies exit 1 with the expected diagnostic (`data/lab/d3_article/controls.txt`). C40–C52 are new. C40, C41 and C42 reproduce the reviewer's three bypasses with the reviewer's wording.

## Arc coverage (item → register IDs → eligibility)

| Arc item | § | Register IDs cited | Eligibility |
|---|---|---|---|
| 1 Original intuition | 1 | none (`PROVENANCE`, N6) | provenance, not evidence |
| 2 Waves in/of space | 2 | none; founding question `[OPEN_QUESTION]` | textbook physics: `ref needed` ×3 |
| 3 Localized excitation | 3 | C1A-01, -02, -04, -21, B2-43 (CROSS); B1-13, C1A-03, -05, C1N-01 (UNREV) | body; Derrick, Q-balls, Laue `ref needed` ×5 |
| 4 Solitons built | 4 | B2-15, -16, -17, -43, B4S-01, -02, -03, -10, -11, -13 (CROSS); B1-05, B1-14, B2-01, B2-18 (UNREV) | body + headline core; slope criterion `ref needed` |
| 5 Gravity, spin-2 | 5 | B6-02, -03, -05, -06, -09, B6C-02, -05, -12, -14, B6D-03 (SAME); B6-01, -13, -21, B6D-04, -15, -16, -17, -19, C1N-04 (UNREV) | **body only**; spin-2, spin-0, Deser `ref needed` ×3 |
| 6 Theorems | 6 | B4K-01, -02, -03, -10, -12, -16, -17, B4S-07 (CROSS); B4K-22, -23, -24, -25, -27 (SAME); B4K-15, -26, C1N-02 (UNREV) | non-novelty and the conditional count: body only |
| 7 Negative results | 7 | B4S-24 (CROSS); B6C-05, -12 (SAME); B2-12, -13, C1A-08, B6D-16, -17 (UNREV); withdrawn B4S-33, C1A-25, B6-18 | body |
| 8 How it was done | 8 | B4S-01, -06, B4K-02, J1R-03, J1R-14 (CROSS); process facts `PROVENANCE` | no protected material |
| 9 What is missing | 9 | B4K-17, C1A-19, -23, J1R-03, -14 (CROSS); B4K-25, -27 (SAME); B6-01, -13, C1N-04 (UNREV) | X5 formation and model families as a whole: **placeholders** |
| 10 Invitation | 10 | none | URL/licence/contact **placeholder** |
| (added) Conclusions | headline | B4S-01, B4S-13, B4K-01, B4K-17, B4K-03, C1A-02 (all CROSS) | headline-eligible |
| (added) Not yet supported | body | B6-02, B6-03, B4K-22 (SAME); B6-01, B6D-16, -17 (UNREV) | lists what cannot go in the headline |

No arc item was merged. (Status abbreviations: CROSS = REVIEWED-CROSS-PROVIDER, SAME = REVIEWED-SAME-PROVIDER, UNREV = UNREVIEWED.)

## Required caveats (checker-enforced: citation plus wording pattern)

Theorem T not new as a theorem (B4K-22); conditional radial count (B4K-25/26, audit row 5); B6C-12 with its boundary condition (audit row 4); C1A-01 premises (audit row 1); no novelty for the virial identity (C1A-02); no relativistic gravity or spin-2 (B6-01/02/03); both OD-005 readings; N3 in §9 and Conclusions.

## Placeholders (resolve before release text)

1. `[PLACEHOLDER]` spontaneous formation (X5), which has no register entry (§9).
2. `[PLACEHOLDER]` discrete and relational model families *as a whole* (§9). The register has entries only on single constructions.
3. `[PLACEHOLDER]` repository URL, licence and contact (§10).
4. `[ESTABLISHED: ref needed]` ×12. The topics are:
   - sound waves; gravitational waves; particles as field excitations (§2);
   - Derrick's argument; escape routes; phase rotation; Q-balls; **Laue's theorem** (§3);
   - the slope criterion (§4);
   - spin-2 GR; spin-0 scalar; **Deser's self-coupling argument** (§5).

   The bolded two replace the earlier `Giulini2018` and `Deser1970` keys (review R5). Both rows are below the *content checked* level that `REFERENCES.md` requires, so they need task C2. The Levin–Rubakov comparison is now supported only by B2-15/B2-43 (CROSS).

## UNREVIEWED citations (resolve or remove before release text)

The 44 marked tags cite 23 IDs: B1-05, B1-13, B1-14, B2-01, B2-12, B2-13, B2-18, B4K-15, B4K-26, B6-01, B6-13, B6-21, B6D-04, B6D-15, B6D-16, B6D-17, B6D-19, C1A-03, C1A-05, C1A-08, C1N-01, C1N-02 and C1N-04. The most consequential are B6-01, B6D-15/16/17/19 and B4K-26; review these rather than delete them.

## Strongest-statements audit

| # | Sentence (abridged) | Entry · status | Caveat carried |
|---|---|---|---|
| 1 | Under stated premises, $4\pi C\sigma_\infty=E$; spherical symmetry is not required (§3). | C1A-01 · CROSS | Premises: canonical undeformed massless M-FLS; stationary, regular, finite energy in flat 3D; ψ and its gradient exponentially decaying; $\sigma=\sigma_\infty-C/r+\rho$ with $\rho=O(r^{-2})$ and $\nabla\rho=O(r^{-3})$. A $1/r$ tail alone is not the premise. Sufficient only. No novelty claimed (C1A-02). Laue `ref needed`. Numerical floor (C1A-04). |
| 2 | Theorem T counts the eigenvalues from $n(K)$ and the sign of $S$ (§6). | B4K-01 · CROSS | Finite real matrices only. **Not new as a theorem** (B4K-22, SAME). |
| 3 | 15/15 prospective vs 4/15 step-1; OD-005 open (§6). | B4K-12 · CROSS | Discrete radial ($l=0$) linearization only; finite-matrix count for prepared pairs only. Not boundedness, not the continuum, not nonlinear stability. The floating-pair rule failed at 5 of 8 (B4K-10). |
| 4 | With the origin-centred Robin condition, the three bounds hold at every sampled point (§5). | B6C-12 · SAME | Constrained in-phase ansatz, four named grids, capped solver, $L_\rho\ge64$, $L_z=80$ (now stated in the article), **only** $R_0=24,30,36$ (no interval claim). Of the **two tested** exterior conditions, the combined result held with origin-centred Robin data and failed narrowly with two-centre data (energy-slope bound 1.9015% and 1.9263% vs 1.9%, B6D-16); the force-to-Newton bound holds under both (B6D-15); boundary-sensitive (B6D-17); neither condition selected (B6D-19). All UNREV. |
| 5 | Under (A1)–(A4), no radial eigenvalue off the imaginary axis and no *nonzero* purely imaginary eigenvalue of nonpositive Krein signature (§6). | B4K-25 · SAME | The phase-symmetry zero mode survives and enters as a separate term. (A1)–(A4) are given in plain words and are assumed (B4K-26, UNREV); (A2) is the operator kernel ($\ker K=\mathrm{span}\,\Phi$), and the charge slope is at fixed $\sigma(\infty)=1$. Box facts do not transfer. Radial, energy space, eigenvalues only: nothing about $l\ge1$, nonlinear or orbital stability. |

The headline zones cite only CROSS entries (B4S-01, B4S-13, B4K-01, B4K-17, B4K-03, C1A-02), deliberately weak. The founding question in the standfirst is labelled `[OPEN_QUESTION]`.

## Model-assumptions register (neutrality §3)

| Layer | Content | Role | Source |
|---|---|---|---|
| Physical ontology | Reading σ as "space" | `[HYPOTHESIS]`, not established | §3 |
| Mathematical model | M-FLS: massless σ with σ(∞)=1, complex ψ, coupling exactly σ²\|ψ\|², canonical kinetic terms, flat $\mathbb R^{1,3}$ | `IMPOSED` | C1A-01 |
| Discretization | Finite grids, boxes, finite matrices | `COMPUTATIONAL` | B4S-01, B4K-12 |
| Boundary conditions | Origin-centred vs two-centre Robin; neither selected | `COMPUTATIONAL` | B6D-19 (UNREV) |
| Excitation ladder | X0 spherical ansatz imposed; X3/X4 linear spectral test inconclusive; X5 untested | mixed | B1-14, B4S-01 |
| Geometric facets | Background imposed; spin-2 sector imposed; G calibrated | `IMPOSED` | B6-01, B6-06 |
| Result type | Conditional constructions and conditional derivations; no existence beyond the ansatz | — | B6C-12, B4K-25 |
| Scope (N3) | Classical M-FLS (plus the named lattice constructions) under the stated settings. Neither confirms nor excludes the foundational hypothesis. | — | §9 |

## Revision 2 (R1–R6, all accepted; summary)

One-line tags (C28, C38); unambiguous, negation-free withdrawal statements (C29, C39); case-blind sentence splitting, tags ending their sentence, and the untagged-sentence allowlist (C30–C32); the nonzero-imaginary and symmetry-zero-mode wording (C34, C35); content-checked references only (C33); and the full C1A-01 premises and B6C-12 sampled separations (C36, C37).

## Revision 3: response to review D3-R2 (all accepted except one point in R2-05)

- **D3-R2-01.** Headings are checked. Only the exact owner title (`APPROVED_TITLE`, once) and the 12 labels in `approved_headings.txt` are exempt. Any other heading needs a tag and passes the sentence and headline checks. The title's `fp-ok` comment was dropped. Controls: C40, C41 (reviewer's mutations), C44–C46, C52.
- **D3-R2-02.** `fp-ok` comments become U+E000, which the raw article may not contain; the literal `FPOKSENTINEL` is rejected. Controls: C42 (reviewer's mutation), C43.
- **D3-R2-03.** (A2) now reads "phase symmetry generates the only radial direction the energy operator maps to zero", and the charge slope is "taken with the far-field value of σ held fixed". "Zero-energy direction" is banned. Controls: C47, C48.
- **D3-R2-04.** §5 gives the box dimensions (≥ 64, 80) and scopes the comparison to "the two exterior conditions tested", with the failing values 1.9015% and 1.9263% and the marked B6D-16 tag. Controls: C49, C50.
- **D3-R2-05.** The verdict paragraph names the radial (l = 0) sector (C51). Partly disputed: `withdrawn` tags never entered the checker's 66, and B4S-33, C1A-25 and B6-18 appear in no support tag. The label now reads "distinct cited IDs (withdrawn mentions excluded)", with the 3 withdrawn IDs reported separately.

## Limitations

- The claim detector, caveat patterns and allowlist judgements are heuristics or author judgements. Faithfulness still needs a reader.
- The phrase list misses inflected forms; the `fp-ok` annotations are author judgements.
- No repository-wide checks were run; the runner does that.
