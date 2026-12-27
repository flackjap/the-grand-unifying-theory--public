# D3 r5 / C2 r2 report: article ESTABLISHED placeholders, stale Laue sentence, BJK ledger entry

Task t1227-f299fd, revision 2. It continues rejected task t1227-5fb826. Revision 0 of this task redid that task's work from its review record (`applied: false`). Revision 1 started from revision 0's applied patch and addressed review t1227-f299fd r0 (findings R1–R3). Revision 2 starts from revision 1's applied patch and addresses review t1227-f299fd r1 (findings R1–R3 of that review, §2a). Revision 2 changes only the `BJK2012` ledger row, this report, the retrieval log and reproduction metadata. It adds one exact control. The article is byte-identical to revision 1. This report also serves as the C2 r2 report. Per-source details are in `research/track-c/C2-reference-verification/r2/RETRIEVAL_LOG.md`.

**Scope statement (N3).** DERIVATION (premise: the task produces no physics result). This is reference-integrity and bookkeeping work on a popular-science draft. It bears **neither for nor against** the foundational Dynamic-Space Hypothesis. It makes no statement about the M-FLS model's physics, any continuum operator, or nonlinear or orbital stability. No register entry, status or classification changes.

Labels used below: ESTABLISHED (source and locator given), DERIVATION (premises given), NUMERICAL_OBSERVATION (command given; scope = the files named), HISTORICAL (reported by an earlier record and not reproduced in this revision), OPEN_QUESTION (only for unresolved owner decisions).

## 1. Question and pre-stated conditions

Question: for each of the 12 `[ESTABLISHED: ref needed]` statements and the stale Laue-reference sentence, is there an exactly identified source, retrieved this session, that supports the sentence as worded? And does the BJK ledger entry state Theorem 3.1's hypotheses completely enough for the B4K-22 use?

Success (written before revision-1 edits): every finding of both reviews dispositioned. The BJK row identifies the first-order energy form as the operative count, describes (3.8) as the printed pencil definition with its Jordan-chain qualification, and says counts include multiplicity. P08 names symmetry, or its retention is recorded accurately. Checker PASS at ≤5000 words. Control verdicts equal the 51/52 baseline. Only dispositioned sentences change and all `[reg: …]` tags are kept. Mandatory checks pass. Failure: any unretrieved citation, any claimed equivalence that is not supported, any change to the checker or controls, any out-of-scope durable write.

## 2. Per-finding dispositions

### 2a. Review of t1227-f299fd revision 1 (this revision's findings)

Success condition for revision 2, written before editing: the `BJK2012` row distinguishes the printed summation range from the operative energy-form sum over **nonzero** imaginary roots, attributes the zero space to the constraint term with exact locators, cites the register's r7/r12 qualification and carries an exact discriminating check. The row has the header's column count. The incident disclosure is kept. The article, the checker outputs and the control verdicts do not change. Failure: any new unretrieved locator, any other ledger row changed, or a changed control or checker outcome.

| Finding | Disposition | Pointer / evidence |
|---|---|---|
| R1 (major): the energy-form count is combined with an unrestricted sum over $\sigma(\mathcal P_2)\cap i\mathbb R$, which includes zero | **FIXED** | `publication/2026-12/REFERENCES.md`, row `BJK2012`, "Counts" clause, the passage starting "This is the **printed summation convention**". ESTABLISHED (arXiv:1207.3764v1, re-retrieved in revision 2 with an identical hash, log R2-01 revision-2 note): (3.7) is posed on $[\ker\mathcal L\oplus\mathcal J^{-1}\ker\mathcal L]^\perp$ and yields the *nonzero* eigenvalues of (3.2) (TeX lines 1279–1288). (3.9) counts that reduced problem (lines 1350–1356). The zero space enters through $\mathrm n(\mathcal L^{-1}\vert_{\mathcal J^{-1}\ker\mathcal L})$ in (3.10)–(3.11) (lines 1359–1377). The printed sum (line 1336) is harmless with the pencil form because $-\lambda\mathcal P_2'(\lambda)=0$ at $\lambda=0$. DERIVATION (premises: those passages and the B4K-22 premises): the row now states that T's operative count is the energy form summed over nonzero imaginary roots, with $[S<0]$ accounting for the generalized zero space, citing the register's r7 note ("Second V1 finding") and the r12/B4K-22 locator correction. Those register cells are unchanged. NUMERICAL_OBSERVATION (`python3 -I -B research/track-c/C2-reference-verification/r2/bjk_zero_space_control.py`, log `data/lab/c2_r2/bjk_zero_space_control.log`, 8/8 PASS; scope: the reviewer's single example, exact integer arithmetic): $S=-3$, $\det\mathcal P_2=\lambda^2(\lambda^2+3)$, positive energy at $\pm i\sqrt3$, and the generalized zero space $\mathrm{span}\{(\Phi,0),(X_1,\Phi)\}$ has energy Gram $\mathrm{diag}(0,-3)$. The nonzero-root sum is $0=\mathrm n(K)+\mathrm n(I)-[S<0]$, while including $\lambda=0$ gives $1$. This confirms the reviewer's counterexample. |
| R2 (minor): unescaped `\|` in restriction notation splits the BJK table row | **FIXED** | Every restriction bar in the `BJK2012` row is now written `\vert` (e.g. $\mathcal B\vert_{\ker\mathcal A}$, $\mathcal L\vert_{E_\lambda}$, "$\vert_E$"). NUMERICAL_OBSERVATION (`awk -F'\|' '{print NF}' publication/2026-12/REFERENCES.md`; scope: that file): the header and every table row, including `BJK2012`, now have NF=8. The checker's reference parser (`load_reference_keys`, which splits on `' \| '`) gives the same result as before; the checker output is byte-identical (§4). |
| R3 (minor): transient out-of-scope bytecode write in revision 1 | **ACKNOWLEDGED; disclosure retained; disposition left to the owner** | §6 keeps the revision-1 incident record unchanged and separates the clean final patch (revision 1's 14 paths, all in scope) from execution-time compliance (one transient write to `sim/lab/d3_article/__pycache__/`, removed). In revision 2 every Python call that imports repository modules uses `python3 -I -B` (`reproduce.sh` was updated) or runs in a scratch copy. NUMERICAL_OBSERVATION (`find sim data/lab -name __pycache__ -not -path 'data/lab/scratch/*'` after all revision-2 runs; scope: those directories): empty output. Revision 2 makes no claim that the historical write did not happen. |

### 2a-prev. Review of t1227-f299fd revision 0 (revision 1's findings, unchanged except R1, which revision 2 refines)

| Finding | Disposition | Pointer / evidence |
|---|---|---|
| R1 (major): BJK row presents the energy-form and pencil-form Krein indices as interchangeable | **FIXED** | `publication/2026-12/REFERENCES.md`, row `BJK2012`, "Counts" clause. Three changes. (a) The first-order energy form $k_i^-(\lambda)=\mathrm n(\mathcal L\vert_{E_\lambda})$, $\mathcal L=\mathrm{diag}(\mathcal A,\mathcal C^{-1})$ (TeX lines 1129–1132, 1294–1300) is named the operative count for Theorem T. (b) (3.8) is described as the printed pencil definition (lines 1321–1328), reached on eigenvectors only via $\mathcal P_2(\lambda)u=0$ (lines 1301–1320). It is explicitly not asserted equivalent on imaginary Jordan chains; this cites the register's r7 Jordan-chain qualification and `bjk38_jordan_control.py`. (c) All counts are stated with multiplicity (lines 803–805 and 1330–1333). The affirmative phrase "rewritten in pencil form as (3.8)" and the closing "not restated here" pointer were removed. ESTABLISHED: arXiv:1207.3764v1, re-retrieved in revision 1 with an identical hash (log R2-01). |
| R2 (minor): the recorded reason that adding symmetry to P08 breaks C33 is wrong | **FIXED** | P08 now reads "whose symmetric energy-momentum tensor is conserved". The adjacent Laue sentence is adjusted. The recorded reason is corrected in RETRIEVAL_LOG, P08 row: the wording edit keeps the C33 anchor, and only the citation substitution would remove it. The r0 statement is withdrawn. The evidence is regenerated (§4). The placeholder stays for the procedural reason given in §3. |
| R3 (minor): inconsistent classification labels in §§2, 4 and 6 | **FIXED** | This report has been rewritten. Every substantive statement in §§3–6 carries a label, and NUMERICAL_OBSERVATIONs give their command and scope. The earlier records' statements are marked HISTORICAL. OPEN_QUESTION is used only for owner decisions (§6). The C33 limitation is restated as a NUMERICAL_OBSERVATION. |

### 2b. Review of t1227-5fb826 (dispositions from revision 0, kept; R1 refines F1)

| Finding | Disposition | Pointer / evidence |
|---|---|---|
| F1 (major): BJK row omits invertible $\mathcal C$, compactness and density hypotheses | **FIXED** (revision 0), refined by R1 | `BJK2012` row: (H1)–(H6) with TeX-line, Lemma 2.1, Theorem 3.1 and Eq. (1.4), (3.1), (3.7)–(3.11) locators, plus a hypothesis-by-hypothesis check for Theorem T's finite real setting. The t1227-5fb826 counterexample ($\mathcal A=\mathrm{diag}(-1,1)$, $\mathcal B=0$, $\mathcal C=\mathrm{diag}(0,1)$) violates (H5). The r0 reviewer judged the hypothesis check "supported". |
| F2 (critical): an earlier run of `run_controls.py` overwrote `data/lab/d3_article/controls.txt` out of scope | **FIXED for this task's executions; the historical violation is left to the owner** | NUMERICAL_OBSERVATION (`find . -path ./data/lab/scratch -prune -o -newer .lab/TASK.json -type f -print`, run in revision 1): the only workspace files written are the in-scope files listed in §7. Every writing checker ran in full scratch copies. One transient out-of-scope write happened in revision 1 and was reverted (§6). |
| F3 (minor): P01/P03 lacked retrieval links | **FIXED** (revision 0, unchanged) | RETRIEVAL_LOG "Not attempted" table. |
| F4 (minor): inaccurate `dQ` grep observation | **FIXED** (revision 0, unchanged) | RETRIEVAL_LOG R2-S1, R2-S2. |

## 3. Placeholder dispositions (summary)

DERIVATION (premises: the retrieved texts R2-02 … R2-04, re-retrieved in revision 1 with identical hashes, and the sentence wording):

- 1 RESOLVED: P12, `Deser1970`.
- 2 REWORDED: P07 (`LPS2018`) and P08 (symmetry added, placeholder kept).
- 9 KEPT-PLACEHOLDER: P01–P06 and P09–P11.
- The Laue sentence is REWORDED.

The full table is in RETRIEVAL_LOG.md, "Per-placeholder dispositions".

- P07, P12 and P01–P06, P09–P11 are unchanged from revision 0, which the r0 reviewer accepted.
- P08 changes from KEPT-PLACEHOLDER to REWORDED with the placeholder kept. This was forced by R2.
- The Laue sentence was revised again because the r0 clause "which the summary above omits" became false once P08 named symmetry.

ESTABLISHED (Giulini, arXiv:1808.09320v1, theorem `thm:LauesTheoremClassic`, TeX lines 953–983): the classical theorem assumes a symmetric, stationary second-rank tensor on Minkowski space. Its sufficient condition for the nine space integrals to vanish is conservation plus vanishing on the boundary or $1/r^{3+\epsilon}$ fall-off. The reworded P08 asserts only this. "Fast enough" is a plain-terms paraphrase of the printed rate.

DERIVATION (premises: `run_controls.py:23–28` and `:120–123`, both read-only): attaching `Giulini2018` to P08 would remove the C33 anchor, and `sub_once` would stop the control suite. That is why the citation is not attached. This is a procedural reason, not a source deficiency.

## 4. Sentence diff, word count, checker and controls

All runs used full scratch copies of the tree. Every observation in this section is reproduced by `zsh data/lab/d3_article/r5/reproduce.sh` (summary output in `data/lab/d3_article/r5/reproduce_summary.txt`). That script rebuilds the copies under `$LAB_SCRATCH/r5repro/{pre,r0,post}` with `reconstruct_versions.py`, which hash-checks each version:

- **pre** is the original snapshot. The article and REFERENCES.md were reconstructed by reversing the edits, and their SHA-256 values match the recorded `13eb381e…f210` and `09ad8f24…deb8`.
- **r0** is the revision-0 patch. Its SHA-256 values match the recorded `589cd26f…`/`5102ca6e…`.
- **post** is this revision (revision 2). Its article is byte-identical to revision 1 (`75f13d76…`). Its REFERENCES.md is `cee14ffc…`.
- **r1** REFERENCES.md (`37e21fba…`, the revision-1 patch) is also rebuilt and hash-checked. Revision 2 changed only the `BJK2012` row.

Hashes are in `data/lab/d3_article/r5/input_sha256.txt`.

**Revision-2 rerun.** NUMERICAL_OBSERVATION (`zsh data/lab/d3_article/r5/reproduce.sh`, 27 s, exit 0; output `reproduce_summary.txt`). Scope: the four rebuilt versions and the existing checker and controls. All 7 version hashes are OK. The checker gives PASS at 4999 (pre), 4990 (r0) and 4992 (post) words. Each version gives 51/52 rejected, with only C33 not discriminating. The per-control verdict lines are equal across pre, r0 and post. The 13-control word-count pattern and the C52 1/0/1 pattern are unchanged. `sentence_diff.txt` was reproduced. With the revision-2 ledger, the post checker output and `controls.txt` are byte-identical (`cmp`) to the revision-1 records `check_article_post.txt` and `controls_post.txt`. Those files were therefore not rewritten. NUMERICAL_OBSERVATION (`diff` of the rebuilt r1 REFERENCES.md against the current one): exactly one line differs, the `BJK2012` row. NUMERICAL_OBSERVATION (`python3 -I -B sim/lab/d1_register/check_register.py` in scratch copies carrying the r1 and post ledgers): both exit 1 with 29 FAIL-containing lines and `reference_keys=10`. Their outputs differ in one line only, the recorded REFERENCES.md hash. The bullets below are revision 1's observations, re-confirmed by this rerun where it covers them.

- NUMERICAL_OBSERVATION (`python3 -I data/lab/d3_article/r5/sentence_diff.py PRE POST`, which uses `check_article.split_sentences`; output `data/lab/d3_article/r5/sentence_diff.txt`). Scope: the article, original against post. There are 244 sentences in each. Exactly 4 changed, all dispositioned: zero-based 45 (P07), 65 (P08), 66 (Laue sentence) and 131 (P12). The `[reg]`/`[reg-unrev]`/`[withdrawn]` tags are equal in each. Against r0, 2 sentences changed (65, 66) (`sentence_diff_r0_to_r1.txt`).
- NUMERICAL_OBSERVATION (`python3 -I sim/lab/d3_article/check_article.py` in each copy). Scope: this draft and the existing checker. pre: PASS, 4999 body words. r0: PASS, 4990. post: PASS, 4992 (`data/lab/d3_article/r5/check_article_post.txt`).
- NUMERICAL_OBSERVATION (`python3 -I sim/lab/d3_article/run_controls.py` in the pre, r0 and post copies; outputs `data/lab/d3_article/r5/controls_{pre,post}.txt`). Scope: the existing 52-control suite. Every run exits 1, with 51/52 REJECTED (ok) and only C33 NOT DISCRIMINATING, which is the baseline. After the FAIL-line counts are stripped, the per-control verdict lines are byte-identical across pre, r0 and post. Diagnostic differences between pre and post:
  - C14's FAIL line moves from line 33 to 31. This is anchor-only: the new `LPS2018` tag is now the first ESTABLISHED key.
  - C13's out-of-range word count is 8562 instead of 8576.
  - 13 controls (C11, C15, C25, C26, C30, C31, C32, C38, C41, C42, C44, C46, C47) each report one FAIL line fewer.
- NUMERICAL_OBSERVATION (`reproduce.sh`, line "C52 word-count FAIL (pre r0 post): 1 0 1"; the mutation was also applied by hand and checked with `check_article.py --article`). Scope: the word-count margin. The C52 mutation adds 9 words, giving 5008 (pre), 4999 (r0) and 5001 (post). The pre and post copies therefore carry an extra word-count FAIL (3 FAIL lines), and r0 does not (2). No verdict changes.
- NUMERICAL_OBSERVATION (`reproduce.sh`: it regenerates every control mutation from the pre and post copies in separate scratch directories and counts the `FAIL: word count` lines of `check_article.py --article` on each). Scope: the 52 mutated copies. Exactly the 13 controls listed above carry a word-count FAIL in pre and none in post. All other controls have the same count in both. So the 13 one-line drops come entirely from the word-count margin: their insertions push pre (4999) over 5000 but not post (4992).
- NUMERICAL_OBSERVATION (`shasum -a 256` on `sim/lab/d3_article/*` in each copy, `input_sha256.txt`). Scope: the checker inputs. The hashes are identical in pre, r0 and post.
- NUMERICAL_OBSERVATION (`python3 -I sim/lab/d1_register/check_register.py`, run by hand in each of the pre, r0 and post copies, built as `reproduce.sh` builds them). Scope: the register checker. All runs exit 1 with 29 lines containing "FAIL". The FAIL lines of r0 and post are byte-identical (`cmp`). `reference_keys` is 9 in pre and 10 in r0 and post. There is no R9 failure for `BJK2012`.
- NUMERICAL_OBSERVATION (`make verify`, `make replay-check` and `make stage0-verify` on a fresh scratch copy of the tree, `$LAB_SCRATCH/mand`, rerun in revision 2; Python 3.14.8). Scope: the repository's three mandatory checks. The copy was taken before a final revision-2 fix in `REFERENCES.md`, which removed two stray backslashes before quotation marks in the `BJK2012` row. The Makefile does not reference `publication/` (`grep`), so that file does not enter these checks. All three exited 0 with the same summary lines as in revision 1:
  - make verify: SUMMARY: 30 passed, 0 failed.
  - make replay-check: REPLAY REGRESSION CHECKS: 82 passed, 0 failed; BOUNDARY SELF-TEST SUMMARY: 11/11; the designed corruption control fails as required.
  - make stage0-verify: VERIFIED OK, both optimization levels.

## 5. Model-assumptions register (neutrality §3)

No physical model is introduced. The only setting assessed is the finite-dimensional one of Theorem T, as it is already registered.

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | None assessed | NOT APPLICABLE | — |
| Mathematical model | Real $n\times n$ $K=K^\top$, $G=-G^\top$, $\mathcal C=I$, $\ker K=\mathrm{span}\,\Phi$, $KX_1=-G\Phi$, $S\ne0$ (MODEL_ASSUMPTION, B4K-22 premises, unchanged) | IMPOSED | register B4K-22 and its r7/r12 notes |
| Discretization / regulator / boundary | None (finite matrices taken as given) | NOT APPLICABLE | — |
| Other numerical choices | Exact Gaussian-integer control `bjk38_jordan_control.py` (no floats); exact integer control `bjk_zero_space_control.py` (revision 2, no floats, $\sqrt3$ never evaluated) | COMPUTATIONAL | `sim/lab/d1_register/bjk38_jordan_control.py` |
| Excitation ladder X0–X5 | Not assessed | NOT APPLICABLE | — |
| Geometric facets | Not assessed | NOT APPLICABLE | — |
| Result type | Literature-hypothesis check (conditional construction: BJK (H1)–(H6) are met under the stated premises) | DERIVATION | `BJK2012` row |
| Scope sentence (N3) | "The BJK hypothesis check holds for finite real gyroscopic pencils under Theorem T's premises. It says nothing about continuum operators, nonlinear or orbital stability, M-FLS dynamics, or the foundational hypothesis." | | |

- DERIVATION (premises: the rows above and R2-01): these meet BJK (H1)–(H6). With $\mathcal C=I$, BJK's $\mathcal L$ is $\mathrm{diag}(K,I)$, which is T's energy form.
- NUMERICAL_OBSERVATION (`python3 -I -B research/track-c/C2-reference-verification/r2/bjk_zero_space_control.py`, revision 2, 8/8 PASS, log `data/lab/c2_r2/bjk_zero_space_control.log`). Scope: the single exact example $K=\mathrm{diag}(0,-1)$, $G=\begin{pmatrix}0&-2\\2&0\end{pmatrix}$, $\Phi=(1,0)$, $X_1=(0,2)$. It meets T's premises with $S=-3$. The energy-form sum over nonzero imaginary roots is 0, which equals $\mathrm n(K)+\mathrm n(I)-[S<0]$. Adding the generalized zero space would give 1. DERIVATION (premises: BJK lines 1279–1288 and 1350–1377): in general the zero space's inertia is carried by the constraint term, so it must not also be counted in the energy-form sum. The control illustrates this and does not prove it.
- NUMERICAL_OBSERVATION (`python3 -I sim/lab/d1_register/bjk38_jordan_control.py`, run in revision 1, 7/7 PASS). Scope: the single exact example in that script. Energy-form index one at $\lambda=i$, total energy-form count 2, which agrees with T. The pencil-form (3.8) count is 0.

## 6. Limitations, negative results and open items

- NUMERICAL_OBSERVATION (`run_controls.py`, all three copies). Scope: control C33 only. C33 is non-discriminating in the original, r0 and post copies: its mutation `ref needed` → `Giulini2018` passes the checker because `Giulini2018` is content-checked. This is testable and was tested. It is not an open question.
- OPEN_QUESTION (owner decision, OD-011): whether C33's anchor and definition may be changed so that P08 can carry `[ESTABLISHED: Giulini2018]`.
- OPEN_QUESTION (owner decision): disposition of t1227-5fb826's historical out-of-scope write (F2).
- Negative result (DERIVATION from the retrieval log): Derrick (1964), Vakhitov–Kolokolov (1973) and textbook sources were not retrieved, so nine placeholders remain. NUMERICAL_OBSERVATION (R2-S1, R2-S2 `grep` on two TeX files): no literal Derrick or slope-criterion statement was found there. This does not show that the sources lack an equivalent argument.
- Not done: no `LinZeng2017` ledger row. arXiv:1703.04016v4 was retrieved in revision 0 (R2-06) but not read.
- Process incident (NUMERICAL_OBSERVATION, `ls -la sim/lab/d3_article/__pycache__`). In revision 1, the first run of `data/lab/d3_article/r5/sentence_diff.py` imported the checker and created `sim/lab/d3_article/__pycache__/check_article.cpython-314.pyc`, timestamped at that run. I removed it immediately. The script now sets `sys.dont_write_bytecode`. A rerun reproduced `sentence_diff.txt` byte-for-byte and created no cache. (Record kept unchanged in revision 2, per review t1227-f299fd r1 finding R3.)
- Write-scope status, two separate facts. (a) Final patch: revision 1's applied patch had 14 paths, all inside `scope_paths`. The reviewer of revision 1 confirmed this. (b) Execution-time compliance: the transient `__pycache__` write above was an out-of-scope write during revision 1's execution, even though it was removed and never entered a patch. Its disposition is an owner decision (OPEN_QUESTION below). In revision 2, every Python call that imports repository code uses `-I -B` or runs in a scratch copy. NUMERICAL_OBSERVATION (`find sim data/lab -name __pycache__ -not -path 'data/lab/scratch/*'` after all revision-2 runs): empty output.
- OPEN_QUESTION (owner decision): disposition of revision 1's transient out-of-scope bytecode write.
- HISTORICAL (review of t1227-5fb826, not reproduced here): Python 3.9.6 could not run `make stage0-verify`. Revisions 1 and 2 used only Python 3.14.8.

## 7. Files changed by this task (all revisions)

Revision 2 adds `research/track-c/C2-reference-verification/r2/bjk_zero_space_control.py` and `data/lab/c2_r2/bjk_zero_space_control.log`. It modifies `publication/2026-12/REFERENCES.md` (`BJK2012` row only), `research/track-c/C2-reference-verification/r2/RETRIEVAL_LOG.md` (revision-2 note only), this report, and `data/lab/d3_article/r5/{reconstruct_versions.py,reproduce.sh,reproduce_summary.txt,input_sha256.txt}`. The full list across revisions:

`publication/2026-12/POPULAR_SCIENCE_ARTICLE.md`, `publication/2026-12/REFERENCES.md`, `research/track-c/C2-reference-verification/r2/RETRIEVAL_LOG.md`, `docs/lab/D3_R5_REPORT.md`, and the following under `data/lab/d3_article/r5/`: `reconstruct_versions.py`, `reproduce.sh`, `reproduce_summary.txt`, `sentence_diff.py`, `sentence_diff.txt`, `sentence_diff_r0_to_r1.txt`, `controls_pre.txt`, `controls_post.txt`, `check_article_post.txt`, `input_sha256.txt`; plus `research/track-c/C2-reference-verification/r2/bjk_zero_space_control.py` and `data/lab/c2_r2/bjk_zero_space_control.log` (16 files).
