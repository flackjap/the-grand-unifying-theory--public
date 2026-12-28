# C1N-01 prior-art verification: report (t1228-20156b)

**Row verdict (PREREG §7): `LARGE-Q-ONLY-CONFIRMED`.** No retrieved source states the exact, all-$Q$ identity $4\pi C\sigma_\infty=E$ for massless-hair FLS Q-balls. No retrieved general theorem yields it by substitution and premise checks alone. The one located statement of the relation is Levin–Rubakov's large-$Q$ estimate. The exact identity remains **unknown whether novel**. No novelty is claimed. This is a bounded null result, not evidence of novelty.

Labels: [EST] ESTABLISHED (exact citation, retrieved this session), [MA] MODEL_ASSUMPTION, [DER] DERIVATION, [NUM] NUMERICAL_OBSERVATION (here, counts produced by a listed command), [OQ] OPEN_QUESTION.

**Scope (N3) [MA].** Every statement here concerns the literature status of one classical identity of the M-FLS model on flat $\mathbb R^{1,3}$ under premises P1–P4, $\sigma_\infty$ normalisation and the fall-off premises of `C1-virial-identity/AUDIT.md` §§2.5–2.6. Nothing here bears on the foundational Dynamic-Space Hypothesis. The $M_g=M_i$ reading is not assessed.

## 1. Question and preregistration

The question, success and failure conditions, APIs, the 60-request cap, 30 s timeouts, the sealed query list (F1, F2, K1–K10), the screening rule, the 12-work shortlist cap, the direct-special-case test and the verdict categories are in `PREREG.md`. It was sealed at 2026-12-28T10:22:28Z (SHA-256 `78c6ca0a…7335`, `PREREG.sha256.txt`). The first logged request is at 10:22:44Z (`data/lab/c1n01_priorart-t1228-20156b/search_log.csv`).

## 2. Deviations and amendments (disclosed)

1. **A1, forward-citation syntax.** F1 and F2 as sealed (`refersto:arxiv:<id>`) returned `hits.total=25505` with unrelated titles. INSPIRE returned the unfiltered database, so both are logged as failed. Retry: seed lookups F1L and F2L (recids 871602 and 1675687), then `refersto:recid:<cn>` (F1r: 17 hits; F2r: 35 hits).
2. **A1 ordering slip.** The first attempt to append A1 failed because the sandbox refused a shell heredoc. The `amendment_A1` hash line therefore hashes the **unamended** file, and the two seed-metadata lookups F1L and F2L were sent before the A1 text was on disk. The A1 text was then written and re-hashed (`amendment_A1_corrected`, 10:23:31Z) **before** the retries F1r and F2r (10:23:32Z). The lookups only resolve the seeds' own records. This is a procedural deviation and is reported, not hidden.
3. **A2, metadata.** One arXiv API `id_list` request (M1), instead of up to 12 `abs` fallbacks, recorded versions, authors and journal refs. It was sealed (`amendment_A2`) before it was sent. M1 was issued by an inline `curl` with the same timeout and was appended to the log immediately, but not through `fetch.sh`.
4. The queries, screening rule, caps and verdict categories were not changed after sealing.

**Request count [NUM].** 29 HTTP requests in total, under the cap of 60: F1, F2 (failed); F1L, F2L; F1r, F2r; K1–K10; T1–T12 (TeX sources); M1. All returned HTTP 200. Command: `wc -l data/lab/c1n01_priorart-t1228-20156b/search_log.csv` (30 lines including the header).

## 3. Results of the search

**Forward citations [NUM]** (`citing_screen.csv`, from `sh sim/lab/c1n01_priorart-t1228-20156b/reproduce.sh`):

| seed | citing works returned | INCLUDE-M | INCLUDE-G | EXCLUDE |
|---|---|---|---|---|
| arXiv:1010.0030 (Levin–Rubakov) | 17 | 5 (one is the other seed, LPS) | 0 | 12 |
| arXiv:1805.11929 (LPS) | 35 | 5 | 0 | 30 |

**Keyword queries [NUM]** (`query_counts.csv`, `keyword_screen.csv`): K1 1, K2 0, K3 4, K4 3, K5 2, K6 1, K7 0, K8 1, K9 0, K10 0 hits (12 distinct records). Screened inclusions (non-seed, union with forward citations): exactly 10. The cap was not binding, and no work is `INCLUDED-NOT-CHECKED`.

**Full-text checks.** All 12 shortlisted works were retrieved as arXiv TeX sources (hashes in `candidates.csv` and `search_log.csv`) and read at equation level (`candidates.csv`). Key findings:

* **[EST] Levin–Rubakov.** A. Levin, V. Rubakov, "Q-balls with scalar charge(s)", Mod. Phys. Lett. A 26, 409–413 (2011), arXiv:1010.0030v1 (TeX title "Q-balls with scalar charge."; the arXiv listing reads "charges"). Model: $L=\tfrac12(\partial\phi)^2-V+|\partial\chi|^2-h\phi^2|\chi|^2$ with $V\equiv0$. In a thin-wall ansatz ($\chi=0$ for $r>R$): Eq. (4) $\phi=\phi_1-C/r$, Eq. (5) $C=R\phi_1$, Eqs. (8)–(10) $R=\sqrt Q/(\sqrt2\phi_1)$, $E=2\sqrt2\pi\phi_1\sqrt Q$, $C=\sqrt{Q/2}$. The text after Eq. (11) says "(8), (9), (10) are exact in the large-$Q$ limit". Equation numbers come from counting numbered environments in the TeX and agree with the matrix.
  * **[DER]** (premise: Eqs. (9), (10)): eliminating $\sqrt Q$, i.e. dividing (9) by (10), gives $E/C=2\sqrt2\pi\phi_1\sqrt Q/\sqrt{Q/2}=4\pi\phi_1$, so $E=4\pi\phi_1C$. This is R1 with $\sigma_\infty\to\phi_1$, **in the large-$Q$ limit only**. Per-work verdict `LARGE-Q-ONLY`. (r1: the r0 text said "multiplying", which is wrong; multiplying gives $EC=2\pi\phi_1Q$. Review F2.)
* **[EST] Loiko–Perapechka–Shnir.** V. Loiko, I. Perapechka, Ya. Shnir, "Q-balls without a potential", Phys. Rev. D 98, 045018 (2018), arXiv:1805.11929v2. Eq. (10) gives the tail $X\sim1-C/r$. §II says $C$ decreases monotonically with $\omega$ and that "the relation $C=\sqrt{Q/2}$ … holds only for large Q-balls". No $E$–$C$ relation is stated. Verdict `RELATED-NOT-PRIOR-ART`.
* **[EST] Herdeiro–Oliveira–Pombo–Radu.** C. A. R. Herdeiro, J. M. S. Oliveira, A. M. Pombo, E. Radu, "Deconstructing scaling virial identities in General Relativity: spherical symmetry and beyond", Phys. Rev. D 106, 024054 (2022), doi:10.1103/PhysRevD.106.024054 (DOI as given in the arXiv record returned by K6), arXiv:2206.02813v1. Equation labels are TeX labels; line numbers are counted in the retrieved TeX file (sha256 `f75f22a1…90d3`).
  * Introduction: Deser's identity, Eq. `Deser`, $\int_{\mathbb R^3}T_i{}^i\,d^3x=0$ for localised, finite-energy, regular solutions in Minkowski space (crediting von Laue). It also defines the dilatation current $j^i=x^jT^i{}_j$, which is locally conserved iff $T^i{}_i=0$ (TeX lines 102–116).
  * Sec. 2.1, Eq. `virialea4`: a generic Derrick-type virial identity with a total-derivative boundary term.
  * Sec. 2.2, Eq. `Deser2` (line 411): the flat-space soliton reduction $\int_0^\infty r^2(T_t{}^t-T_\mu{}^\mu)\,dr=0$.
  * Sec. 3.3, Eq. `virial-flat` (line 872): $\int d^3x\sqrt{-g}\,(T_t{}^t-T_\mu{}^\mu)=0$. This is followed by the sentence "the total mass-energy of a soliton in 3+1 dimensions is determined by the trace of the energy-momentum tensor" (lines 898–899). The review cited lines 395, 743 and 772; those do not match the file retrieved here, so the labels are the locators of record. (r1 addition, review F5.)
  * **[DER]** (premises: `virial-flat` and $T_t{}^t=-\rho$ in mostly-plus signature): $\int T_\mu{}^\mu\,d^3x=\int T_t{}^t\,d^3x=-E$, i.e. $E=-\int T^\mu{}_\mu\,d^3x$. This is the closest statement to R1 in any retrieved work. It is the "integrated trace = energy" half of AUDIT §2.6(b).
  * **[DER]** Direct-special-case test (PREREG §6) still fails. The paper does not state that the M-FLS trace $T^\mu{}_\mu$ is a total divergence on shell, nor that its surface integral on the tail $\sigma=\sigma_\infty-C/r$ equals $4\pi C\sigma_\infty$ (AUDIT §2.6(a),(c)). Computing a trace that the source does not give is, under §6, a new derivation step. Verdict `RELATED-NOT-PRIOR-ART`. Including `Deser2`, `virial-flat` and the mass-from-trace sentence leaves the verdict unchanged.
* **[EST] Gravitating and gauged FLS papers.** Loiko–Shnir, Phys. Rev. D 106, 045021 (2022), doi:10.1103/PhysRevD.106.045021 (DOI from the INSPIRE F1r/F2r record), arXiv:2207.02646v2 (Laue condition $\int r^2p\,dr=0$ only); Kunz–Shnir 2303.16562v1 and Kunz–Loiko–Shnir 2407.21463v2 (Komar/Tolman ADM-mass decomposition $M=M_H+M_V$; scalar charge $D$ "is not constant"; no $M$–$D$ relation); Brito de Sá et al. 2511.19206v1 (virial identity as a numerical check). None states R1. A flat-space reduction of the Tolman-type formula would also need the trace step, so the direct-special-case test fails. Verdicts `RELATED-NOT-PRIOR-ART`.
* **[EST] Loginov.** arXiv:2307.00282v1, Phys. Lett. B 848, 138336 (2024). Defines a scalar charge $Q_s$ from a $1/r$ tail and states that it "is simply a definition and is not related to any symmetry". No $E$–$Q_s$ relation. `RELATED-NOT-PRIOR-ART`.
* **[EST]/[DER]** 1906.08049, 1011.0530, hep-th/0207236 and hep-th/0505251 (bibliographic data and locators in `candidates.csv`) give virial relations for other models with no long-range scalar [EST, retrieved TeX]. By the PREREG §6 categories they are `NOT-RELEVANT` [DER, premise: none of them covers P1–P3].

## 4. Row verdict

**[DER] `LARGE-Q-ONLY-CONFIRMED`** (rule 4 of PREREG §7). Premises:

* the search completed as amended (all 12 preregistered requests, with F1 and F2 retried as F1r and F2r);
* all 10 inclusions plus 2 seeds were full-text checked;
* no verified work is `EXACT-ALL-Q` or `GENERAL-THEOREM-COVERS`;
* Levin–Rubakov is a verified `LARGE-Q-ONLY` work.

The verdict is generated by `screen_and_tabulate.py tabulate` (`row_verdict.txt`). It does not change the matrix category of R1 (REFORMULATED, Step 0), which concerns the derivation route, not the literature location of the exact statement. No register status is changed.

## 5. Sentence verdicts (`sentence_verdicts.csv`; no draft edited)

| location | verdict |
|---|---|
| TR 532 | HOLDS-AS-WORDED. The Nugaev–Smolyakov part was not re-read at full text here. Optional wording supplied. |
| TR 719 | HOLDS-AS-WORDED. It speaks of the exact M-FLS identity and says only that its status is unknown. Optional clarifying wording supplied in r1 (review F6), for consistency with TR 532 and TR 1125. |
| TR 1125 | NEEDS-REWORDING. "the explicit relation" should say *exact (all-$Q$)*, because the large-$Q$ form follows directly from Levin–Rubakov (9)–(10). Minimal wording supplied. |
| Article 39 (the C1N-01 sentence) | HOLDS-AS-WORDED. The neighbouring C1A-21 sentence has the same ambiguity as TR 1125 (outside this task's C1N-01 scope; optional wording supplied). |

## 6. Controls [NUM]

`controls.log` (from `reproduce.sh`):

* NC1: a fabricated candidate with `verified: true` and an empty hash, and NC1b with a hash that matches no stored text. Both REJECTED.
* NC2: a large-$Q$ statement labelled `EXACT-ALL-Q`. REJECTED.
* Added in r1 (review F4): NC3, statement type `none` labelled `EXACT-ALL-Q`; NC4, a large-$Q$ statement labelled `GENERAL-THEOREM-COVERS`; NC5, `verified: true` with a valid hash but an empty `retrieved_file`. Before r1, NC5 raised `IsADirectoryError`. NC6: `readings.json` with keys reversed against the regenerated shortlist. All REJECTED. The committed readings match the shortlist.
* None of the six can produce a PRIOR-ART verdict.
* A genuine seed row is ACCEPTED (positive control).
* r1 validator rules: `EXACT-ALL-Q` requires statement type `exact`, `GENERAL-THEOREM-COVERS` requires `general`, and `LARGE-Q-ONLY` requires `large-Q`. Hash checks use `os.path.isfile`. `tabulate` rejects readings whose slots or keys differ from the regenerated shortlist.
* Determinism: two tabulations in one run, and a second full `reproduce.sh` run, give byte-identical tables and `controls.log` (`cmp` identical for all files).

## 7. Search limits (explicit)

* Only two APIs (INSPIRE, arXiv). Keyword queries hit titles/abstracts only; there was no full-text database search, no Google Scholar, Web of Science or Scopus, and no backward-reference chasing.
* Forward citations are INSPIRE's citation graph only. Works citing the seeds that INSPIRE does not index, or works that never cite either seed, are missed.
* The screening rule is a fixed keyword rule, so a paper stating R1 under different wording ("Coulomb hair", "dilaton charge", "mass–charge relation") could be EXCLUDED. For example, the Einstein–FLS boson-star papers 1904.13379, 2112.06626 and 2406.02695 and the review 2204.06374 were excluded by rule and not read.
* The non-relativistic and dilaton-gravity literature on "scalar charge vs mass" relations (e.g. Einstein–scalar/dilaton black holes) and textbook treatments of scale-invariant theories (the general statement that classically scale-invariant theories have a total-derivative trace) were not queried. Such sources might contain a general theorem; whether one would pass the direct-special-case test is **[OQ]**.
* Leads seen but not followed: Loginov 2307.00282 cites further long-range-scalar soliton works (its bib key `lgn_pan_2010`), and Herdeiro et al. cite Forger–Römer on the dilatation current (bib key `Forger:2003ut`). Neither was retrieved. r1: the .bbl of 2206.02813 lists `Forger:2003ut` as M. Forger and H. Römer, "Currents and the energy momentum tensor in classical field theory: A fresh look at an old problem", Annals Phys. 309, 306–389 (2004). This is a bibliography entry only; the work was not retrieved, and it is not cited here as a source of any statement. `lgn_pan_2010` was not resolved.
* The equation numbers of the seeds come from TeX-environment counts, not compiled PDFs.

## 8. Open questions [OQ]

1. Does a general published theorem (scale-invariant field theory: $-\int T^\mu{}_\mu d^3x=E$ for stationary solitons plus the trace as a boundary flux) exist in a form that passes the direct-special-case test? The first half, $E=-\int T^\mu{}_\mu d^3x$, is in the retrieved 2206.02813 (`virial-flat` plus its mass-from-trace sentence). The trace-as-boundary-flux half for the M-FLS class was not found. The leads in §7 are the next step.
2. Is the exact all-$Q$ identity stated in any work outside the INSPIRE citation graph of the two seeds?

## 9. Model-assumptions register (neutrality §3; assessed, not introduced)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Not assessed: literature check only | NOT APPLICABLE | — |
| Mathematical model | $\mathcal L=-\tfrac12(\partial\sigma)^2-|\partial\psi|^2-\sigma^2|\psi|^2$, flat $\mathbb R^{1,3}$, $m_\sigma=\alpha_b=0$ | `IMPOSED` | AUDIT §1; matrix R1 |
| Discretization / regulator | None (no numerics on the model) | NOT APPLICABLE | — |
| Boundary conditions | $\sigma\to\sigma_\infty$, $\sigma=\sigma_\infty-C/r+O(r^{-2})$, fall-off dropping surface terms | `IMPOSED` | AUDIT §§2.5–2.6 |
| Other numerical choices | None | NOT APPLICABLE | — |
| Excitation ladder | X0 stationary ansatz $\psi=e^{-i\omega t}\hat\psi$ (spherical symmetry not needed for the identity); X1–X5 not assessed here | `IMPOSED` (X0) | AUDIT §2.5 |
| Geometric facets | dimensionality 3+1, flat background: `IMPOSED` | `IMPOSED` | AUDIT §1 |
| Result type | Literature-status (bounded search) result about one identity | — | this report |
| Scope sentence (N3) | "This result holds for the literature status of $4\pi C\sigma_\infty=E$ in classical M-FLS on flat spacetime under P1–P4 and the fall-off premises, within the search limits of §7." | | |

## 10. Reproduction

* `sh sim/lab/c1n01_priorart-t1228-20156b/reproduce.sh` regenerates every table from the stored responses in `$LAB_SCRATCH/c1n01/raw/`, compares two runs with `cmp`, and writes `controls.log`.
* `--reissue` re-sends the 24 logged search and TeX requests (F1r, F2r, K1–K10, T1–T12) through `fetch.sh` (60-request cap, 30 s timeouts) into `$LAB_SCRATCH/c1n01/raw_reissue`. It then regenerates the tables twice, runs the controls, and compares the tables with the committed ones. Live responses may differ (citation counts grow), and the `readings.json` hash checks reject any changed source. r0 did not run it. For the r1 run see §11.
* `C1N01_RAW=<dir> sh …/reproduce.sh` regenerates the committed tables from stored responses in `<dir>`. If no stored responses exist, as on a fresh checkout, it exits with a message instead of failing obscurely (r1, review F4).
* Raw responses are not committed. Their SHA-256 values are in `search_log.csv` (r0) and `reissue_log_r1.csv` (r1).

## 11. Revision r1 (response to the cross-provider review)

**Re-issue [NUM].** The r1 workspace started with an empty scratch area. To regenerate `candidates.csv` after the reading fixes, the logged requests were re-issued once:

* Command: `REISSUE_LOG=$PWD/data/lab/c1n01_priorart-t1228-20156b/reissue_log_r1.csv sh sim/lab/c1n01_priorart-t1228-20156b/reproduce.sh --reissue`, 2026-12-28 10:40:35–10:41:24Z.
* The 24 requests were logged row by row by `fetch.sh` into the committed `reissue_log_r1.csv`. All returned HTTP 200. The hit counts are identical to r0.
* All 12 TeX hashes (T1–T12) and the arXiv K-responses are byte-identical to r0. Only the INSPIRE JSON responses F1r, F2r and K8 have different hashes, which is consistent with changing metadata. All six tables regenerated byte-identical to the r0 committed tables.
* Requests across r0 and r1: 29 + 24 = 53, under the cap of 60, even counted cumulatively. No new query was added, and the sealed list, screening rule, caps and verdict categories are unchanged. No PREREG amendment was needed.
* The committed tables were then regenerated with `C1N01_RAW=$LAB_SCRATCH/c1n01/raw_reissue sh sim/lab/c1n01_priorart-t1228-20156b/reproduce.sh`, run twice. Exit 0 both times. `cmp` is identical for all tables and for `controls.log`.

**Findings addressed.**

* **F1 (mandatory checks).** Run on the final tree. Afterwards `make clean` removed the build outputs. Summary lines only:
  * `make verify`: SUMMARY: 30 passed, 0 failed.
  * `make replay-check`: REPLAY REGRESSION CHECKS: 82 passed, 0 failed. BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed. The `--self-test-fail` control exited with status 1 on a single-field boundary corruption (1/82 failed), as required.
  * `make stage0-verify`: VERIFIED OK at both optimization levels. Both corruption negative controls passed.
  * All three exited 0. Toolchain: `g++` = Apple clang version 21.0.0 (clang-2100.3.34.2); Python 3.14.8.
* **F2.** "multiplying" is corrected to "eliminating $\sqrt Q$ (dividing (9) by (10))" in §3, `readings.json`/`candidates.csv` slot 1 and `sentence_verdicts.csv` (TR 1125). Checked again against the retrieved TeX (labels `4+`, `11`, `12`; "exact in the large-$Q$ limit" at TeX line 218).
* **F3.** Kept as disclosed in §2. Timestamps and hashes are not rewritten. `fetch.sh` gains an `idlist` mode, so a future metadata request goes through the cap-enforcing wrapper. It was not used in r1: no M1 re-issue was needed.
* **F4.** Fixed, with new controls; see §6. `--reissue` now runs the controls too.
* **F5.** The T10 locators `Deser2`, `virial-flat` and the mass-from-trace sentence are added in §3 and `candidates.csv`, with the reason the direct-special-case test still fails. The PRD DOIs for 2207.02646v2 and 2206.02813v1 are added, each taken from a stored API record. The reviewer's line numbers do not match the retrieved file; labels are used.
* **F6.** An optional TR 719 wording is added to `sentence_verdicts.csv`. The verdict stays HOLDS-AS-WORDED, for the reason in §5. The last §3 bullet now carries labels.

The row verdict (`LARGE-Q-ONLY-CONFIRMED`) and all sentence verdicts are unchanged by r1.
