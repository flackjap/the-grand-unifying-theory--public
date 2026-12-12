# C2 r1 — Proposed reference-ledger and register changes (for a later D1 task)

> These are **proposals only**. Nothing here is applied to the claims register, the technical report or the article. The only edit applied by C2 r1 is the Verified column of four existing keys in `publication/2026-12/REFERENCES.md` (§3 below). Evidence: `REPORT.md` (section numbers cited) and `RETRIEVAL_LOG.md`. Owner and D1 decide.

## 1. Proposed new ledger keys (not added by C2; the ledger rule allows only Verified-column edits)

| Proposed key | Citation | Identifier | Cited for | Verification level reached in C2 r1 | Would be cited by |
|---|---|---|---|---|---|
| `BJK2012` | J. C. Bronski, M. A. Johnson, T. Kapitula, "An Instability Index Theory for Quadratic Pencils and Applications", arXiv preprint (2012) | arXiv:1207.3764v1 (no journal reference or DOI on the arXiv record; the journal version was not identified) | Instability index theorem for quadratic pencils, §3 Theorem 3.1 (`thm:index`; number inferred from TeX), hypotheses incl. Lemma `l:noessential`, constraint $(\mathcal C-\mathcal B\mathcal A^{-1}\mathcal B)|_{\ker\mathcal A}$ | **Content checked**, 2026-12-12 (C2 r1): TeX source retrieved; §1 `e:i1`, §2 `l:noessential`, §3 in full read (REPORT §5) | B4K-22 (and B4K-20 if D1 adopts the step-4 proposal) |
| `LinZeng2017` | Z. Lin, C. Zeng, "Instability, index theorem, and exponential trichotomy for Linear Hamiltonian PDEs", arXiv preprint, v4 (2021); arXiv comment "To appear in Memoirs AMS" (journal version not retrieved) | arXiv:1703.04016v4 | (H1)–(H3), Remarks 2.2–2.3, Theorem 2.3, eqs. (2.10)–(2.13) (numbers inferred from TeX) | **Content checked**, 2026-12-12 (C2 r1): v4 TeX source retrieved; §2.1 and §2.4 read (REPORT §6) | B4K-22, B4K-24, B4K-25 |
| `NugaevShkerin2020` | E. Nugaev, A. Shkerin, "Review of non-topological solitons in theories with $U(1)$-symmetry", arXiv:1905.05146; published version doi:10.1134/S1063776120020077 (journal title, volume and pages **not** confirmed in session; to be completed by D1 from the publisher record) | arXiv:1905.05146 | Article A4 (Derrick, secondary), A5 (one escape route), A6, A7, A9 (slope criterion; and its inapplicability with massless long-range fields) | **Content checked** (arXiv TeX), 2026-12-12 (C2 r1) (REPORT §7) | article only (no register entry proposed) |
| `FlanaganHughes2005` | É. É. Flanagan, S. A. Hughes, "The basics of gravitational wave theory", *New J. Phys.* **7**, 204 (2005) | doi:10.1088/1367-2630/7/1/204; arXiv:gr-qc/0501041 | Article A2 (GWs as radiative aspect of dynamical spacetime), A10 (two polarizations, §2.1) | **Content checked** (arXiv TeX), 2026-12-12 (C2 r1) | article only |
| `Wilczek1999` | F. Wilczek, "Quantum Field Theory", *Rev. Mod. Phys.* **71**, S85–S95 (1999) | doi:10.1103/RevModPhys.71.S85; arXiv:hep-th/9803075 | Article A3 (particles as excitations of fields; section "Survey") | **Content checked** (arXiv TeX), 2026-12-12 (C2 r1) | article only |

Not proposed (NOT-RETRIEVED in C2 r1): Derrick 1964 (doi:10.1063/1.1704233), Coleman 1985 (doi:10.1016/0550-3213(85)90286-X), Vakhitov–Kolokolov 1973 (doi:10.1007/BF01031343), Feynman Lectures Vol. I ch. 47. Their bibliographic data stay as recorded in the seeded artifacts; C2 adds no verification.

## 2. Proposed register qualifications (for D1; claim text unchanged by C2)

| Entry | Proposed change | Basis | Effect on status |
|---|---|---|---|
| C1A-02 | Add to the Source cell: "Giulini2018 content checked (C2 r1): §1.5 Theorem 1, Eqs. (17)–(20); hypotheses (symmetric, stationary, conserved, fall-off $r^{-(3+\epsilon)}$) verified for the M-FLS tensor with $\epsilon=1$ (C2 REPORT §1.4)." Optionally add to the Scope: "the boundary-flux step is elementary Gauss, not part of Laue's theorem." | REPORT §1 | none (strengthens provenance) |
| B2-43 | Replace the rider "D1 … could not retrieve the Levin–Rubakov equations" with "Levin–Rubakov Eqs. (4)–(10) content-checked in C2 r1; the LR charge normalization is implicit (number of quanta), and B2's reading is consistent with it." | REPORT §2.3, §3.4 | none |
| B2-15 | Note that the comparison target $1/\sqrt2$ is a variational large-$Q$ estimate in LR, argued exact for $Q\gg Q_c$ by WKB, not proved. B2-15 already does not claim a limit. | REPORT §2.2 | none |
| B1-13 | Remove the D1 note "the equation mapping was not re-checked"; record "map re-derived in C2 r1 (REPORT §3.3)". | REPORT §3.3 | none (B1-13 remains UNREVIEWED until reviewed under the register rules) |
| B6-21 | Add a locator: "Deser 1970 (arXiv:gr-qc/0411023v3, original version), abstract; 'Metric Field', Eqs. (1), (9)–(12)". Qualify "fixes" as "derives, under locality and coupling to the total stress tensor (first-order formalism)". This answers record finding R1-F3 (no equation number). | REPORT §4 | none; the ESTABLISHED label is supported within these premises |
| B4K-22 | (a) Replace "equals $S$ exactly (factor one)" with "equals $S$ as a form value on $\Phi$ (as a matrix in an orthonormal basis of $\ker K$ it is $S/\|\Phi\|^2$, same sign)". (b) Record "Theorem 3.1" as inferred from the TeX numbering, and record that the arXiv record names no journal version. (c) Cite the proposed key `BJK2012` and `LinZeng2017` in the Source cell once they are added. | REPORT §5.3, §6.3 | none; verdict SPECIAL-CASE-OF-PUBLISHED unaffected |
| B4K-24 | Record that the Lin–Zeng quotations are content-checked (C2 r1). The **holding** of (H1)–(H3) in $\mathbf X$ remains B4K's derivation, with the compactness and $D(J)$ steps as sketches, not re-derived by C2. | REPORT §6.3 | none |
| B4K-25 | No change. C2 confirms that the use of $k_i^{\le0}$ (not $k_i^-$) and the eigenvalues-only scope match Lin–Zeng Theorem 2.3 and the following remark. | REPORT §6.2–6.3 | none |
| B2-17 (context only) | Optional literature context: Nugaev–Shkerin (arXiv:1905.05146, §II.C.1) state that $\partial Q/\partial\omega<0$ is inapplicable to Q-balls with additional massless long-range (gauge) fields. This is a literature caution for a different field content, not evidence about M-FLS. | REPORT §7 A9 | none |

## 3. Ledger edits applied by C2 r1 (Verified column only)

| Key | Old level | New level | Content actually read in session |
|---|---|---|---|
| `Giulini2018` | Record + abstract only | **Content checked** | Theorem 1 and Eqs. (1), (3), (14), (17)–(22) from the TeX source |
| `LevinRubakov2011` | Record + abstract only | **Content checked** | Lagrangian and Eqs. (1)–(12) and the WKB paragraph from the TeX source |
| `LPS2018` | Content checked (partial) | **Content checked** (map re-derived) | Eqs. (1)–(10) and the sentence on $C=\sqrt{Q/2}$ from the TeX source; the D1 caveat on the garbled square root is resolved (it reads `C=\sqrt{Q/2}` in the source) |
| `Deser1970` | Abstract level | **Content checked** | Abstract, Introduction, "Metric Field" section with Eqs. (1), (9)–(12), from the TeX source of the arXiv original-version posting |

The Citation, Identifier, Cited-for and Cited-by columns are untouched.

## 4. Proposed article replacements (for the article's editor, after D1; not applied)

| Article placeholder | Proposed citation |
|---|---|
| l. 23, GW as ripple of geometry | Flanagan–Hughes 2005 (abstract, §2). Consider removing or rephrasing "with no separate medium underneath", which is not stated in the source. |
| l. 23, sound in a medium | keep the placeholder (NO-SUITABLE-SOURCE-FOUND) |
| l. 25, particles as excitations of fields | Wilczek 1999, section "Survey" |
| l. 31, Derrick | Nugaev–Shkerin §II.A (secondary), and align the class wording to "scalar field theories with a non-trivial potential in more than one spatial dimension". Primary Derrick 1964 pending retrieval. |
| l. 31, several escape routes | keep the placeholder, or narrow to "one escape route is time dependence" (Nugaev–Shkerin §II.A) |
| l. 31, internal phase rotation; Q-balls and conserved charge | Nugaev–Shkerin §I and §II.A Eq. (6) |
| l. 39, Laue | Giulini 2018 §1.5 Theorem 1. Consider adding "symmetric" to the plain-language hypotheses. |
| l. 51, slope criterion | Nugaev–Shkerin §II.C.1 Eq. (24) (single-field Q-balls) |
| l. 67, spin-2, two polarizations | Flanagan–Hughes §2.1 together with Deser 1970 "Metric Field" Eq. (1) |
| l. 67, scalar spin 0 | Deser 1970 (spin-zero section footnote) as a stop-gap; a textbook source is preferable |
| l. 67, Deser | Deser 1970 abstract and "Metric Field" Eqs. (1), (9)–(12) (B6-21 remains UNREVIEWED and not release-eligible per the article's own marker) |
