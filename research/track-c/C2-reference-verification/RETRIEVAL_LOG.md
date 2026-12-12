# C2 r1 — Retrieval log

All attempts of this session (2026-12-12, between 11:52Z and the end of the invocation), in order. Pre-registration `PREREG.md` (SHA-256 `51198cd36c9dddc98df86604546396af15a2127970854dc1c173b9bd10113b6c`, `PREREG.sha256.txt`) was hashed at 2026-12-12T11:52:51Z, **before** the first retrieval below.

Modes: **TeX** = arXiv `e-print` source archive fetched with `curl` from `https://arxiv.org/e-print/<id>`, extracted into its own directory under `data/lab/scratch/c2/src/` (never integrated), read as text; **ABS** = arXiv abstract page (`https://arxiv.org/abs/<id>`), used for title, authors, DOI, journal reference and version history. Downloads are hashed below so that a reviewer can confirm the same bytes. `locate.sh` repeats every successful retrieval and prints the locators.

Distinct sources attempted: **13** (stopping rule: at most 16). Reserve slots P15–P16 were not needed, because all six register-carrying works were retrieved on the first attempt.

| # | Priority | Source | Identifier / URL | Mode | Result | SHA-256 of download (TeX) |
|---|---|---|---|---|---|---|
| 1 | P1 | Giulini 2018 | arXiv:1808.09320 | TeX + ABS | **success**. File `LauesTheorem_arXiv.tex` (v1). ABS: title, sole author, DOI 10.1142/S0219887818501827, journal ref "International Journal of Geometric Methods in Modern Physics Vol. 15 (2018) 1850182" | below |
| 2 | P2 | Levin–Rubakov 2011 | arXiv:1010.0030 | TeX + ABS | **success**. File `text-aug19final.tex` (v1). ABS: title "Q-balls with scalar charges", journal ref "Mod.Phys.Lett.A26:409-413,2011", DOI 10.1142/S0217732311034992; the ABS author list reads "Rubakov, V.; Levin, A.", while the TeX title block reads "A. Levin, V. Rubakov" (as D1 recorded) | below |
| 3 | P3 | Deser 1970 | arXiv:gr-qc/0411023 | TeX + ABS | **success**. File `0411023v3.tex` (v3). It states that it is "the original version, with a few subsequent references appended" of *Gen. Rel. Grav.* 1 (1970) 9. ABS journal ref "Gen.Rel.Grav.1:9-18,1970", DOI 10.1007/BF00759198 | below |
| 4 | P4 | Bronski–Johnson–Kapitula | arXiv:1207.3764 | TeX + ABS | **success**. File `QuadraticPencil13.tex` (v1, the only version). ABS: authors Bronski, Jared; Johnson, Mathew A.; Kapitula, Todd; title "An Instability Index Theory for Quadratic Pencils and Applications"; **no journal reference or DOI on the arXiv record** | below |
| 5 | P5 | Lin–Zeng | arXiv:1703.04016 (latest = v4) and explicitly `1703.04016v4` | TeX (twice) + ABS | **success**. File `Lin-Zeng-Hamiltonian-2021-6-7.tex`. ABS: v1 2017-03-11, v2 2019-02-23, v3 2020-01-25, v4 2021-06-28; comment "To appear in Memoirs AMS"; no journal reference. The unversioned and the `v4` downloads are byte-identical (`cmp`) | below |
| 6 | P6 | Loiko–Perapechka–Shnir 2018 | arXiv:1805.11929 (latest = v2) | TeX + ABS | **success**. File `paper1.tex`. ABS journal ref "Phys. Rev. D 98, 045018 (2018)", DOI 10.1103/PhysRevD.98.045018 | below |
| 7 | P9 | Nugaev–Shkerin | arXiv:1905.05146 | TeX + ABS | **success**. File `Review.tex`. ABS: title "Review of non-topological solitons in theories with $U(1)$-symmetry", authors Nugaev, Emin; Shkerin, Andrey; DOI field 10.1134/S1063776120020077; journal-ref field shows only the report number INR-TH-2019-008 (journal title, volume and pages **not** confirmed in session) | below |
| 8 | P11 | Flanagan–Hughes 2005 | arXiv:gr-qc/0501041 | TeX + ABS | **success**. File `njp.tex`. ABS journal ref "New J.Phys. 7 (2005) 204", DOI 10.1088/1367-2630/7/1/204 | below |
| 9 | P12 | Wilczek 1999 | arXiv:hep-th/9803075 | TeX + ABS | **success**. File `98-20rev.tex`. ABS journal ref "Rev.Mod.Phys.71:S85-S95,1999", DOI 10.1103/RevModPhys.71.S85 | below |
| 10 | P7 | Derrick 1964 | `https://doi.org/10.1063/1.1704233` | publisher landing | **failure**: the DOI redirected to `pubs.aip.org/jmp/article/5/9/1252/…/Comments-on-Nonlinear-Wave-Equations-as-Models-for` and the connection then failed (HTTP 000, 0 bytes). Content **NOT-RETRIEVED**. The redirect URL is not used as bibliographic evidence | — |
| 11 | P8 | Coleman 1985 "Q-balls" | `https://doi.org/10.1016/0550-3213(85)90286-X` | publisher landing | **failure**: redirected to `linkinghub.elsevier.com/…/055032138590286X`, then HTTP 000, 0 bytes. **NOT-RETRIEVED** | — |
| 12 | P10 | Vakhitov–Kolokolov 1973 | `https://doi.org/10.1007/BF01031343` | publisher landing | **failure**: HTTP 405 from `link.springer.com`. **NOT-RETRIEVED** | — |
| 13 | P14 | Feynman Lectures Vol. I ch. 47 (sound) | `https://www.feynmanlectures.caltech.edu/I_47.html` | `curl`, then WebFetch | **failure**: `curl` HTTP 000; WebFetch "proxy refused the connection". **NOT-RETRIEVED** | — |

P13 (a separate source for "a scalar field has spin 0") was not attempted as a separate retrieval, because a retrieved source (Deser 1970, item 3) already contains the statement (REPORT §4).

## Full SHA-256 of the successful downloads

```
1556bceb5d9a1db30ab40931c3bee6ecd6f9890fbaae2927258a3063f9405da3  1808.09320.src
b724018c60b2156308e6eb1c51b035c09884de0aa52b8d23af54a727ae489952  1010.0030.src
cc0c60c39e45e72245c8f847235ce3f3cc908a74c609974602d42d1b2e74ad02  gr-qc_0411023.src
d477feac20bd39df649f2df8a23d83a23bbc46d8630fc19867d1cbca4009709b  1207.3764.src
f7eae22f901309f2a1a87312a74cb4982f1f621d9cb921770d2d34889e5bdb96  1703.04016.src (= 1703.04016v4.src)
905df2b6bac1a57e0a978fa546c015603a9b4a9da54175550dba882016e16f74  1805.11929.src
90ab1ae6c3ce5a5231b428124386902aaf6214e7286b3ebaf59b076aaed2830e  1905.05146.src
af4edd1f85d989fdd4f04eedefc4c1bddffcc88fa14cf02c40c8ec0e65c65775  gr-qc_0501041.src
553c98bbe379daaef066b7c74546c822b86c78729528cf0f0d4c90695e066897  hep-th_9803075.src
```

A second, independent download by `locate.sh` in the same session reproduced all nine hashes.

## Notes on equation and theorem numbers

No PDF was compiled or read; there is no TeX installation in the sandbox. Printed numbers were therefore **inferred** from the TeX sources: from the numbering commands (`\numberwithin`, `\newtheorem{…}[section]`), from the order of the numbered environments (`eqnum.py`, a heuristic counter), and, for Deser, from the author's own equation markers (`%1`…`%12`) in the source. Every inferred number in REPORT.md is flagged as such. The labels (`\label{…}`) are exact. The published journal versions were **not** retrieved for any work, so journal-version numbering is unverified.
