# C2 r2 retrieval log and placeholder dispositions (task t1227-f299fd, continuation of t1227-5fb826)

Session date 2026-12-27. All retrievals below were made in this session; downloaded material was kept in the scratch area (not evidence) and is identified here by SHA-256. Command form: `curl -fsSL https://arxiv.org/e-print/<id>` (TeX source), `curl -fsSL https://arxiv.org/abs/<id>`, `curl -fsSL https://api.crossref.org/works/<doi>`. All exited 0 at 2026-12-27 08:08 UTC.

**Revision 1 re-retrievals (same task, after review t1227-f299fd r0).** In the revision-1 invocation the four sources the revised text relies on were retrieved again with the same commands and their SHA-256 values compared with the entries below: R2-01 (`1207.3764v1`) and R2-02 (`1808.09320v1`) at 2026-12-27 08:30 UTC, R2-03 (`gr-qc/0411023v3`) and R2-04 (`1805.11929v2`) at 08:34 UTC. All four exited 0 and all four hashes are identical to the r0 values. Re-read in revision 1: R2-01 TeX lines 796–806 (standing assumptions, $\mathrm n(\cdot)$ counts multiplicity), 1125–1150 ((3.1), $\mathcal L=\mathrm{diag}(\mathcal A,\mathcal C^{-1})$, (3.2)), 1240–1365 ((3.7), the first-order Krein-index definition, the passage to (3.8) via $\mathcal P_2(\lambda)u=0$, (3.8), $k_r$, $k_c$ "counting multiplicity", total $k_i^-$, (3.9), (3.10)); R2-02 TeX lines 950–983; R2-03 line 64; R2-04 lines 145–152.

**Revision 2 re-retrieval (same task, after review t1227-f299fd r1, finding R1).** Command: `curl -fsSL https://arxiv.org/e-print/1207.3764v1 -o $LAB_SCRATCH/bjk_r2/bjk.e-print; shasum -a 256` at 2026-12-27 08:50 UTC (`date -u`). Exit 0. SHA-256 `d477feac20bd39df649f2df8a23d83a23bbc46d8630fc19867d1cbca4009709b`, identical to R2-01. Extracted with `tar xzf` into scratch; re-read `QuadraticPencil13.tex` lines 1120–1145 ((3.1) `e:h1`, $w=(u,\lambda\mathcal Cu)$, $\mathcal L$, $\mathcal J$, (3.2) `e:h2`), 1279–1288 ("nonzero eigenvalues for the linearization (3.2) are found by solving" the reduced problem (3.7) `e:h6`, posed on $[\ker\mathcal L\oplus\mathcal J^{-1}\ker\mathcal L]^\perp$), 1290–1336 (first-order Krein index, passage to (3.8), total $k_i^-$ summed over $\sigma(\mathcal P_2)\cap i\mathbb R$ at line 1336), 1350–1377 ((3.9) `e:h9` for the reduced problem, (3.10) `e:h7` $\mathrm n(\Pi\mathcal L\Pi)=\mathrm n(\mathcal L)-\mathrm n(\mathcal L^{-1}\vert_{\mathcal J^{-1}\ker\mathcal L})$, (3.11) `e:h8`) and 1379–1401 (Theorem 3.1). Used for: the zero-space restriction added to the `BJK2012` row (ledger) in revision 2. Discriminating exact control: `research/track-c/C2-reference-verification/r2/bjk_zero_space_control.py` (log `data/lab/c2_r2/bjk_zero_space_control.log`, 8/8 PASS).

## Retrieval entries

| Log ID | Source | Retrieved object | SHA-256 | Read (locators) |
|---|---|---|---|---|
| R2-01 | Bronski, Johnson, Kapitula, arXiv:1207.3764v1 | e-print (gzip tar, `QuadraticPencil13.tex`); abstract page; Crossref 10.1007/s00220-014-1949-5 (Commun. Math. Phys. 327(2), 521–550, 2014) | `d477feac20bd39df649f2df8a23d83a23bbc46d8630fc19867d1cbca4009709b`; abs `0d71feeea1d88e3b84b7a1d06a8d1495511c2d39033827095d2189045ddc5bab`; Crossref JSON `4ff006bd729389ea094b5578af99351ac746c424687c157d6b450c649aae9891` | TeX lines 728–830 (§1: Eq. (1.4), operator class, dense domains, standing assumptions n(A), n(C) finite and C invertible), 911–1062 (§2 Notation; Lemma 2.1 `l:noessential`), 1064–1443 (§3, S-compactness setup, Eqs. (3.1)–(3.11), Theorem 3.1 `thm:index`, remarks). Equation and theorem numbers inferred from the TeX (see REFERENCES.md BJK2012 row). |
| R2-02 | Giulini, arXiv:1808.09320v1 | e-print (`LauesTheorem_arXiv.tex`) | `1556bceb5d9a1db30ab40931c3bee6ecd6f9890fbaae2927258a3063f9405da3` | TeX lines 953–983, theorem `thm:LauesTheoremClassic`: "Let $\EMT$ be a symmetric second-rank contravariant …", conserved, stationary. |
| R2-03 | Deser, arXiv:gr-qc/0411023v3 | e-print (`main.tex`) | `cc0c60c39e45e72245c8f847235ce3f3cc908a74c609974602d42d1b2e74ad02` | Introduction and "Metric Field" discussion (TeX lines near 64–119: non-linearities "required by locality and consistency"; coupling to the total stress tensor). |
| R2-04 | Loiko, Perapechka, Shnir, arXiv:1805.11929v2 | e-print (`paper1.tex`) | `905df2b6bac1a57e0a978fa546c015603a9b4a9da54175550dba882016e16f74` | Introduction, TeX lines 145–152: "the global phase invariance of the scalar field is associated with a conserved $U(1)$ Noether charge $Q$, the Q-balls correspond to stationary points of the total energy functional for a given value of the charge." |
| R2-05 | Levin, Rubakov, arXiv:1010.0030v1 | e-print (`text-aug19final.tex`) | `b724018c60b2156308e6eb1c51b035c09884de0aa52b8d23af54a727ae489952` | Searched only (R2-S1, R2-S2). |
| R2-06 | Lin, Zeng, arXiv:1703.04016v4 | e-print (`main.tex`) | `f7eae22f901309f2a1a87312a74cb4982f1f621d9cb921770d2d34889e5bdb96` | Retrieved; **not read** in this session beyond the theorem environment list. No ledger row is added for it in r2 (see report, open question). |

## Searches on retrieved sources (finding F4)

| Search ID | Command (run on the extracted TeX in scratch) | Result |
|---|---|---|
| R2-S1 | `grep -c -i 'derrick'` on `paper1.tex` (R2-04) and `text-aug19final.tex` (R2-05) | 0 and 0 matching lines |
| R2-S2 | `grep -c -E -i 'dQ\|d ?Q ?/ ?d ?\\?omega\|\\partial ?Q\|frac\{d ?Q\}\|d\\omega'` on the same two files | 0 and 0 matching lines |

Scope of R2-S1/R2-S2 (NUMERICAL_OBSERVATION, those two files only): absence of these literal patterns does **not** show that the sources lack an equivalent argument or criterion written in other notation; it shows only that this search did not locate a quotable statement. The t1227-5fb826 record's claim that a `dQ` search matched "charged quanta" was inaccurate and is withdrawn.

## Not attempted in this session (finding F3)

| Log ID | Item | Record |
|---|---|---|
| R2-N1 | Introductory acoustics / sound-wave text (P01) | NOT-ATTEMPTED. No source was searched for or retrieved. No claim about availability is made. |
| R2-N2 | GR text or review on gravitational waves as geometry, and on two polarizations (P02, P10) | NOT-ATTEMPTED. |
| R2-N3 | QFT text on particles as field excitations (P03) | NOT-ATTEMPTED. No claim about availability is made. |
| R2-N4 | Derrick (1964) (P04) | NOT-RETRIEVED: not attempted from the publisher; only R2-S1 was run on R2-04/R2-05. |
| R2-N5 | Review of soliton existence routes (P05) and of Q-ball ansatz (P06) | NOT-ATTEMPTED as separate sources; R2-04 was not checked for the P05/P06 wording. |
| R2-N6 | Vakhitov–Kolokolov (1973) / slope-criterion source (P09) | NOT-RETRIEVED; only R2-S2 was run. |
| R2-N7 | Spin-0 classification of a scalar field, QFT text (P11) | NOT-ATTEMPTED. |

## Per-placeholder dispositions

Numbering P01–P12 follows the order of `[ESTABLISHED: ref needed]` in the pre-edit article (SHA-256 `13eb381e…f210`); "Laue sentence" is the stale ledger-status sentence after P08.

| ID | Article location (pre-edit) | Disposition | Log link | Reason |
|---|---|---|---|---|
| P01 | line 23, sound wave in a medium | KEPT-PLACEHOLDER | R2-N1 | no source retrieved |
| P02 | line 23, gravitational wave as ripple of geometry | KEPT-PLACEHOLDER | R2-N2 | no source retrieved |
| P03 | line 25, QFT particles as field excitations | KEPT-PLACEHOLDER | R2-N3 | no source retrieved |
| P04 | line 31, Derrick scaling argument | KEPT-PLACEHOLDER | R2-N4, R2-S1 | Derrick not retrieved; retrieved Q-ball papers do not name Derrick (R2-S1) |
| P05 | line 31, "several escape routes" | KEPT-PLACEHOLDER | R2-N5 | no source checked for this wording |
| P06 | line 31, internal phase rotation | KEPT-PLACEHOLDER | R2-N5 | no source checked for this wording |
| P07 | line 31, Q-balls "held together by" a conserved charge | REWORDED → `[ESTABLISHED: LPS2018]` | R2-04 | LPS Introduction supports a conserved $U(1)$ Noether charge and stationarity at fixed charge; "held together by" is a stronger, mechanistic reading not quoted there. Before: "they are held together by a conserved charge [ESTABLISHED: ref needed]". After: "they carry a conserved charge [ESTABLISHED: LPS2018]". |
| P08 | line 39, Laue's theorem in plain terms | REWORDED, placeholder kept (revision 1; r0 was KEPT-PLACEHOLDER with an inaccurate reason, review R2) | R2-02 | Giulini's classical theorem (TeX lines 953–983) assumes a **symmetric** second-rank tensor on Minkowski space, stationary ($\partial T^{\alpha\beta}/\partial x^0=0$); its sufficient condition for the nine space integrals to vanish is conservation plus vanishing on $\partial\Sigma$ or $1/r^{3+\epsilon}$ fall-off. Before: "…in flat spacetime whose energy-momentum is conserved and falls off fast enough far away…". After: "…in flat spacetime whose symmetric energy-momentum tensor is conserved and falls off fast enough far away…". With symmetry added the sentence states only what R2-02 states ("fast enough" paraphrases the printed fall-off). **Why the placeholder is still kept (corrected reason).** The wording edit does not touch C33's anchor: `run_controls.py:120–123` matches only the suffix "these conditions are sufficient for that conclusion [ESTABLISHED: ref needed]", which occurs exactly once after the edit, and the suite still gives the 51/52 baseline (D3 r5 report §4). What would remove the anchor is the **citation substitution** `ref needed` → `Giulini2018`: `sub_once` (`run_controls.py:23–28`) then raises "control set-up: anchor not found" and the suite stops. The checker and control inputs are read-only for this task and C33's status is under OD-011, so the citation is not attached; that is a procedural reason, not a source deficiency. The r0 statement that adding symmetry "would break control C33's anchor" was wrong and is withdrawn. |
| Laue sentence | line 39, ledger-status sentence | REWORDED (no tag change; revised again in revision 1) | R2-02 | Stale since C2 r1 (Giulini2018 row is Content checked, 2026-12-12). Original: "…lists a modern restatement of the theorem, but its content has not yet been checked at the level the ledger requires for article use, so the reference stays a placeholder here". r0: "…lists a content-checked modern restatement, but it also requires a symmetric energy-momentum tensor, which the summary above omits, so the reference stays a placeholder here". Revision 1 (P08 now names symmetry, so the r0 clause became false): "…lists a content-checked modern restatement with these hypotheses, but the citation is not yet attached in this draft, so the reference stays a placeholder here". Support: the Giulini2018 row records the hypotheses symmetric, stationary, conserved, fall-off. |
| P09 | line 51, charge-vs-frequency slope test | KEPT-PLACEHOLDER | R2-N6, R2-S2 | no source retrieved; search R2-S2 located no quotable statement |
| P10 | line 67, GR spin-2 metric with two polarizations | KEPT-PLACEHOLDER | R2-N2 | no source retrieved |
| P11 | line 67, scalar has spin 0 | KEPT-PLACEHOLDER | R2-N7 | no source retrieved |
| P12 | line 67, Deser self-coupling argument | RESOLVED → `[ESTABLISHED: Deser1970]` | R2-03 | Existing key at Content checked (C2 r1); sentence asserts "a classic argument … leads to" the Einstein nonlinearities, not uniqueness, consistent with R2-03 and the ledger's qualification. |
