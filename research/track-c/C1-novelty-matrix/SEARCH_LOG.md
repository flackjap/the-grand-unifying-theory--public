# C1 novelty matrix: search and retrieval log, revision r3 (new session)

> Task `t1211-7405d0` (continues `t1211-124e8e`) · Author: Claude (Opus 5.5) · 2026-12-11 · r0–r2 retrievals `#1`–`#31` are in `RETRIEVAL_LOG.md` and are historical (`NOVELTY_MATRIX.md` §12.0, D10).
> **Method.** Every retrieval was a `curl` command writing only into `$LAB_SCRATCH/ret/` (`data/lab/scratch/ret/`, sanctioned scratch, never integrated). HTML was converted to text by `python3 -I $LAB_SCRATCH/tools/h2t.py` and read with `grep` and `sed` at the passages named below. **The web-fetch tool was not used**, so no tool-managed copy was written outside the workspace (D12). **No search-engine query was run in r3.** Every source was a planned item in PREREG §5, a source already cited in the matrix, or a host supplied by the review.
> **Access levels.** M = metadata (title, byline, journal reference); A = abstract; T = relevant text read, with the passage given. A failed retrieval is an operational gap and never evidence about the literature.

## Commands

```
cd "$LAB_SCRATCH/ret"
for id in 1010.0030 1805.11929 0804.4672 gr-qc/0606100 1903.11544 2301.02022 gr-qc/0703099 1001.2725 gr-qc/0605006 1207.3764 1808.09320 1703.04016 math/9810105 cond-mat/0602443; do curl -sS -m 40 -L -o "abs_$(echo $id|tr / _).html" "https://arxiv.org/abs/$id"; done          # S3-1..S3-14
for id in 1010.0030 1805.11929 0804.4672 gr-qc/0606100 1903.11544 2301.02022 gr-qc/0703099 1001.2725 gr-qc/0605006 1207.3764 1808.09320 math/9810105; do curl -sS -m 60 -L -o "html_$(echo $id|tr / _).html" "https://arxiv.org/html/$id"; done                                   # S3-15..S3-26
curl -sS -m 60 -L -o ar5iv_1808.09320.html https://ar5iv.labs.arxiv.org/html/1808.09320                                                         # S3-27
curl -sS -m 60 -L -o ww.pdf https://hep.physics.uoc.gr/Erasmus-IP-2013/files/lectures/chiral-symmetry/Weinberg-Witten.pdf               # S3-28
curl -sS -m 40 -o inspire_ww.json "https://inspirehep.net/api/literature?q=doi%3A10.1016%2F0370-2693%2880%2990212-9&fields=titles,authors.full_name,publication_info,dois,abstracts"   # S3-29
curl -sS -m 40 -L -o ww_sd.html "https://doi.org/10.1016/0370-2693(80)90212-9"                                                                  # S3-30
python3 -I "$LAB_SCRATCH/tools/h2t.py" html_*.html ar5iv_1808.09320.html
```

## Retrievals

| ID | Source (as read from the retrieved page) | URL | Outcome | Level | What was read (passage) | Row |
|---|---|---|---|---|---|---|
| S3-1 | A. Levin, V. Rubakov, "Q-balls with scalar charge", Mod. Phys. Lett. A 26, 409–413 (2011) | arxiv.org/abs/1010.0030 | ok (200) | M | metadata lists "Rubakov, V.; Levin, A." | R1 |
| S3-2 | V. Loiko, I. Perapechka, Ya. Shnir, "Q-balls without a potential", Phys. Rev. D 98, 045018 (2018) | arxiv.org/abs/1805.11929 | ok | M, A | journal ref; v2 | R1, R5 |
| S3-3 | M. Porrati, "Universal Limits on Massless High-Spin Particles", Phys. Rev. D 78, 065016 (2008) | arxiv.org/abs/0804.4672 | ok | M | journal ref; v3 | R2a |
| S3-4 | Z.-C. Gu, X.-G. Wen, "A lattice bosonic model as a quantum theory of gravity" (2006) | arxiv.org/abs/gr-qc/0606100 | ok | M, A | v1 | R2b |
| S3-5 | S. Surya, "The causal set approach to quantum gravity" (2019) | arxiv.org/abs/1903.11544 | ok | M | v2 | R3a–d |
| S3-6 | F. Bornemann, "Asymptotic expansions relating to the distribution of the length of longest increasing subsequences", Forum Math. Sigma 12:e36 (2024) | arxiv.org/abs/2301.02022 | ok | M | journal ref; v6 | R3b |
| S3-7 | R. D. Sorkin, "Does Locality Fail at Intermediate Length-Scales" (2007) | arxiv.org/abs/gr-qc/0703099 | ok | M | v1 | R3c |
| S3-8 | D. M. T. Benincasa, F. Dowker, "The Scalar Curvature of a Causal Set", Phys. Rev. Lett. 104:181301 (2010) | arxiv.org/abs/1001.2725 | ok | M | v4 | R3c |
| S3-9 | L. Bombelli, J. Henson, R. D. Sorkin, "Discreteness without symmetry breaking: a theorem", Mod. Phys. Lett. A 24:2579–2587 (2009) | arxiv.org/abs/gr-qc/0605006 | ok | M, A | v1 | R3d |
| S3-10 | J. Bronski, M. A. Johnson, T. Kapitula, "An Instability Index Theory for Quadratic Pencils and Applications" (2012) | arxiv.org/abs/1207.3764 | ok | M | v1; the abstract page shows no journal ref | R4 |
| S3-11 | D. Giulini, "Laue's Theorem Revisited: …", Int. J. Geom. Methods Mod. Phys. 15 (2018) 1850182 | arxiv.org/abs/1808.09320 | ok | M | journal ref; v1 | R1 |
| S3-12 | Z. Lin, C. Zeng, "Instability, index theorem, and exponential trichotomy for Linear Hamiltonian PDEs" (2017) | arxiv.org/abs/1703.04016 | ok | M | v4 | R4 |
| S3-13 | J. Baik, P. Deift, K. Johansson, "On the Distribution of the Length of the Longest Increasing Subsequence of Random Permutations", J. Amer. Math. Soc. 12 (1999), no. 4, 1119–1178 | arxiv.org/abs/math/9810105 | ok | M | v2 | R3b |
| S3-14 | C. Xu, "Novel Algebraic Boson Liquid phase with soft Graviton excitations" (2006) | arxiv.org/abs/cond-mat/0602443 | ok | M, A | v4 | R2b |
| S3-15 | Levin–Rubakov full text | arxiv.org/html/1010.0030 | ok | T | byline "A. Levin, V. Rubakov"; Eqs. (4)–(10); "(8), (9), (10) are exact in the large-$Q$ limit" | R1 |
| S3-16 | LPS full text | arxiv.org/html/1805.11929 | ok | T | Eq. (10); §II (body text discussing Fig. 3, "classically stable below this line", not the figure caption; corrected in r4, review r3 F3; "$C=\sqrt{Q/2}$ … holds only for large Q-balls"); §IV ("both the energy and the charge … decreases monotonically"). No virial identity or $C$–$E$ identity found by text search | R1, R5 |
| S3-17 | Porrati full text | arxiv.org/html/0804.4672 | ok | T | §2, Eqs. (10)–(14); Eq. (11) printed as $p_\mu p_\nu$ with norm $2p_0(2\pi)^3\delta^3$ | R2a |
| S3-18 | Gu–Wen full text | arxiv.org/html/gr-qc/0606100 | ok | T | equation tags (7), (8), (9); the passage "appears to contradict with the Weinberg-Witten theorem" | R2b |
| S3-19 | Surya full text | arxiv.org/html/1903.11544 | ok | T | equation tags (14), (18), (21); the Brightwell–Gregory passage at Eq. (21) | R3a, R3b |
| S3-20 | Bornemann full text | arxiv.org/html/2301.02022 | ok | T | Introduction, Eqs. (9), (10); Lemma 1.1 | R3b |
| S3-21 | Sorkin full text | arxiv.org/html/gr-qc/0703099 | ok | T | §"Damping the fluctuations"; references to Eqs. (3), (6), (7), (7a). Rendering partly garbled, so the exact equation text is medium confidence. *(r4, S4-24 TeX: Eq. (3) itself is in §"Retarded couplings along causal links".)* | R3c |
| S3-22 | Benincasa–Dowker full text | arxiv.org/html/1001.2725 | ok | T | Eqs. (10)–(12) and the slow-variation sentence after (12) | R3c |
| S3-23 | BHS full text | arxiv.org/html/gr-qc/0605006 | ok | T | Eq. (2); Theorem 1; Eq. (5); the finite-valency passage | R3d |
| S3-24 | BJK full text | arxiv.org/html/1207.3764 | ok | T | Theorem 3.1 statement and the preceding Eq. (3.11); Remark 3.1 (as numbered in the HTML; r4 found that the HTML gives every §3 remark that number, so the eigenvalue-symmetry remark is cited by position, the second after Theorem 3.1) | R4 |
| S3-25 | Giulini full text | arxiv.org/html/1808.09320 | **failed (404)** | — | — | R1 |
| S3-26 | BDJ full text | arxiv.org/html/math/9810105 | ok | T | Theorem 1.2; Eqs. (1.9), (1.10); the values 0.8132 and −1.7711 | R3b |
| S3-27 | Giulini full text (ar5iv) | ar5iv.labs.arxiv.org/html/1808.09320 | ok | T | heading and premises of "Theorem 1 (Laue's theorem, classical version)" | R1 |
| S3-28 | Weinberg–Witten PDF (review-supplied host) | hep.physics.uoc.gr/…/Weinberg-Witten.pdf | **failed (proxy 403)** | — | — | R2a |
| S3-29 | S. Weinberg, E. Witten, "Limits on Massless Particles", Phys. Lett. B 96, 59–62 (1980), doi:10.1016/0370-2693(80)90212-9 | INSPIRE API, record 154422 | ok | M, A | Elsevier abstract: Lorentz-covariant energy-momentum tensor ⇒ massless particles with $j>1$ forbidden; conserved current ⇒ $j>1/2$ charged forbidden | R2a |
| S3-30 | Weinberg–Witten via DOI resolver | doi.org/10.1016/0370-2693(80)90212-9 | **failed (proxy 403)** | — | — | R2a |

**Totals:** 30 retrievals: 27 ok, 3 failed. 15 distinct sources. 0 search queries.

## Per-row findings and limits

| Row | Found | Not found / limits |
|---|---|---|
| R1 | Levin–Rubakov $E=4\pi\phi_1C$ in the large-$Q$ limit; LPS's Coulomb tail and large-$Q$ $C=\sqrt{Q/2}$; Giulini Thm 1 (von Laue) | No source with the exact all-$Q$ identity for massless-hair FLS. **No literature search was run in r3**, so absence is not evidence: **unknown whether novel** |
| R2a | WW abstract (statement level); Porrati §2 (argument) | WW primary text not retrieved (S3-28, S3-30). Loebbert's essay not attempted in r3 |
| R2b | Gu–Wen Eqs. (7)–(9); Xu abstract | No source with C3's stencil spectrum or its penalties. The rule gap is described in matrix §12.3 |
| R3a | Surya Eqs. (14), (18) | Primary Myrheim and Meyer texts not attempted |
| R3b | BDJ Thm 1.2, Eqs. (1.9)–(1.10); Bornemann Eq. (10); Surya Eq. (21) | Bornemann §§4–5 not read |
| R3c | Sorkin; Benincasa–Dowker Eqs. (10), (12) | Sorkin rendering partly garbled |
| R3d | BHS Eq. (2), Thm 1, Eq. (5) | — |
| R4 | BJK Thm 3.1 | Lin–Zeng full text not read in r3; the BJK journal version was not retrieved |
| R5 | LPS §II (text about Fig. 3), §IV | Vakhitov–Kolokolov and Friedberg–Lee–Sirlin not attempted in r3. No search for strict-slope statements was run: **unknown whether novel** |

## Not retrieved in r3 (cited only as `[EST-unverified]`, no locators)

F. Loebbert (Annalen Phys. 17, 803 (2008)); N. G. Vakhitov, A. A. Kolokolov (1973); Gibbons–Hawking–Perry (conformal-factor problem); the Cambridge chapter record of Sorkin; the publisher record of BJK; Brightwell–Gregory, Phys. Rev. Lett. 66, 260 (1991).

---

## §r4: retrieval and search log, revision r4 (task `t1211-7405d0`, revision 1; 2026-12-11, 08:54–09:06Z)

> **Method.**
> - Every retrieval was a `curl -sL -m 60` command writing only into `$LAB_SCRATCH/r4/ret/` or `$LAB_SCRATCH/r4/src_*/`.
> - arXiv e-print tarballs were unpacked into their own directories under `$LAB_SCRATCH/r4/` and read with `grep` and `sed` only. Nothing was compiled or executed.
> - HTML text was checked with `python3 -I $LAB_SCRATCH/tools_r4/r4chk.py $LAB_SCRATCH/r4` and `python3 -I $LAB_SCRATCH/tools_r4/wc.py …`. These are scratch helpers and not evidence; the passages they confirmed are quoted below and in matrix §13.1.
> - The web-fetch tool was not used. Access levels are as above (M, A, T).
> - **All 30 retrievals returned HTTP 200.**

| # | Source | URL path (https://arxiv.org/ unless stated) | Level | Confirmed in r4 | Rows |
|---|---|---|---|---|---|
| S4-1 | BJK abstract page | abs/1207.3764 | M, A | title; v1; no journal ref shown | R4 |
| S4-2 | Levin–Rubakov abstract page | abs/1010.0030 | M | title; journal ref Mod. Phys. Lett. A 26:409–413 (2011) | R1 |
| S4-3 | LPS abstract page | abs/1805.11929 | M | journal ref Phys. Rev. D 98, 045018 (2018) | R1, R5 |
| S4-4 | Giulini abstract page | abs/1808.09320 | M | journal ref Int. J. Geom. Methods Mod. Phys. 15 (2018) 1850182 | R1 |
| S4-5 | Porrati abstract page | abs/0804.4672 | M | journal ref Phys. Rev. D 78:065016 (2008) | R2a |
| S4-6 | Gu–Wen abstract page | abs/gr-qc/0606100 | M | title | R2b |
| S4-7 | Xu abstract page | abs/cond-mat/0602443 | M, A | title | R2b |
| S4-8 | Surya abstract page | abs/1903.11544 | M | "Invited review article for Living Reviews in Relativity"; **no volume or article number shown** | R3a–R3d |
| S4-9 | BDJ abstract page | abs/math/9810105 | M | journal ref J. Amer. Math. Soc. 12 (1999), no. 4, 1119–1178 | R3b |
| S4-10 | Bornemann abstract page | abs/2301.02022 | M | journal ref Forum Math. Sigma 12:e36, 1–56 (2024) | R3b |
| S4-11 | Sorkin abstract page | abs/gr-qc/0703099 | M | comment: "To appear in Daniele Oriti (ed.), Towards Quantum Gravity (Cambridge University Press, 2007)" | R3c |
| S4-12 | Benincasa–Dowker abstract page | abs/1001.2725 | M | journal ref Phys. Rev. Lett. 104:181301 (2010) | R3c |
| S4-13 | BHS abstract page | abs/gr-qc/0605006 | M | journal ref Mod. Phys. Lett. A 24:2579–2587 (2009) | R3d |
| S4-14 | Lin–Zeng abstract page | abs/1703.04016 | M | title; v4; "To appear in Memoirs AMS" | R4 |
| S4-15 | Levin–Rubakov HTML | html/1010.0030 | T | "(8), (9), (10) are exact in the large-$Q$ limit"; Eqs. (9), (10) present | R1 |
| S4-16 | LPS HTML | html/1805.11929 | T | "the configuration is classically stable below this line" in §II body text about Fig. 3; "holds only for large"; "decreases monotonically" | R1, R5 |
| S4-17 | Porrati HTML | html/0804.4672 | T | Eq. (11) $\lim_{q\to0}\langle+s,p+q|T_{\mu\nu}|+s,p\rangle=p_\mu p_\nu$ with normalisation $2p_0(2\pi)^3\delta^3$ | R2a |
| S4-18 | Gu–Wen HTML | html/gr-qc/0606100 | T | tags (7), (8), (9); "Weinberg-Witten" passage | R2b |
| S4-19 | Surya HTML | html/1903.11544 | T | tags (14), (18); "Myrheim" | R3a |
| S4-20 | Bornemann HTML | html/2301.02022 | T | tag (10); "1.7711" | R3b |
| S4-21 | Benincasa–Dowker HTML | html/1001.2725 | T | tags (10), (12) | R3c |
| S4-22 | BHS HTML | html/gr-qc/0605006 | T | "Theorem 1"; tags (2), (5) | R3d |
| S4-23 | BJK TeX source | e-print/1207.3764 → `QuadraticPencil13.tex` | T | count definitions (`:1331–1336`), eq. `e:kindex` (`:1323`), Theorem 3.1 (`:1379–1400`), the two remarks after it (`:1402`, `:1416`); remark counter aliased to the theorem counter (`:117`) | R4 |
| S4-24 | Sorkin TeX source | e-print/gr-qc/0703099 → `main.tex` | T | `\eqno(3)` `:712` in `\subsection {Retarded couplings along causal links}` (`:556`); `\eqno(6)`, `(7)`, `(7a)` `:892`, `:917`, `:928` in `\subsection {Damping the fluctuations}` (`:780`) | R3c |
| S4-25 | BDJ TeX source | e-print/math/9810105 → `draft2.tex` | T | theorem `thm2` with `e-Jcor1` (variance) and `e-Jcor2` (mean); "0.8132 and -1.7711" (`:280`) | R3b |
| S4-26 | Giulini TeX source | e-print/1808.09320 → `LauesTheorem_arXiv.tex` | T | `\begin{theorem}[Laue's theorem, classical version]` (`:953`), the first theorem; global counter (`:25`) | R1 |
| S4-27 | Weinberg–Witten, INSPIRE API | inspirehep.net/api/literature/154422 | M, A | title, authors, Phys. Lett. B 96, 59–62 (1980), DOI 10.1016/0370-2693(80)90212-9, abstract | R2a |
| S4-28 | Nugaev–Smolyakov abstract page | abs/1605.02056 | M, A | E. Ya. Nugaev, M. N. Smolyakov, "Q-balls in the Wick-Cutkosky model"; Eur. Phys. J. C 77, 118 (2017) | R1 search |
| S4-29 | Nugaev–Smolyakov HTML | html/1605.02056 | T | action Eq. (1) $S=\int(\partial\chi^*\partial\chi+\tfrac12(\partial\phi)^2-h\phi\chi^*\chi)d^4x$; Eq. (31) $Q_{SC}=2m\int\chi^*\chi\,d^3x$; Eq. (33) $\langle\hat Q_{SC}\rangle\approx N_++N_-$; ref. [10] = Levin–Rubakov; the sentence "exact analytical formulas for the energy–charge dependence cannot be obtained in this case too" | R1 search |
| S4-30 | BJK HTML | html/1207.3764 | T | numbering check only: every §3 remark is rendered "Remark 3.1" | R4 |

**Search-engine queries (r4).**
- **Q4-1:** `Friedberg-Lee-Sirlin massless scalar Q-ball exact relation energy scalar charge virial "scalar charge" E = 4 pi`.
- **Q4-2:** `Q-balls massless scalar field long-range Coulomb tail exact identity energy equals scalar charge arXiv`.
- Both were run through the agent's general web-search tool.
- **Returned (titles and URLs only, not read unless listed above):**
  - Levin–Rubakov; LPS; Nugaev–Smolyakov (arXiv:1605.02056);
  - "Q-balls in the U(1) gauged Friedberg-Lee-Sirlin model" (ResearchGate);
  - "Revisiting the Friedberg–Lee–Sirlin soliton model" (Eur. Phys. J. C, DOI 10.1140/epjc/s10052-023-11710-9);
  - "Quasi Q-Balls in massless scalar fields" (arXiv:2503.07758);
  - "Quantum-Corrected Q-balls in the Friedberg-Lee-Sirlin Model" (arXiv:2605.25243).
- **Not read in r4:** the last four results. Their bibliographic details are as shown by the search tool only, and are not verified.

**Per-row findings, r4.**

| Row | r4 outcome |
|---|---|
| R1 | No retrieved source states the exact all-$Q$ identity $4\pi C\sigma_\infty=E$ for massless-hair FLS. Nugaev–Smolyakov is a different model and a different relation (matrix §13.4). **Limits:** 2 queries, 1 general engine, no forward-citation search. **Unknown whether novel.** |
| R4 | The BJK count definitions and Theorem 3.1 were re-read in the TeX. The factor-of-two map is by conjugation only (matrix §13.3, F1) |
| R3a, R3c, R5 | Citation corrections only (review r3 F3) |
| others | Re-retrieved; no change |
