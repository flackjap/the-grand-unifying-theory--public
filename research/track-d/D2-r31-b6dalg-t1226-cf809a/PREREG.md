# PREREG — D2 r31 + D1 r22 (task t1226-cf809a): correction-only application of the B6d algebraic-error wording inventory

Sealed before the first edit to any file under `publication/2026-12/`. SHA-256 and UTC stamp in `PREREG.sha256.txt`. Author: Claude (research-author role). Nothing here is a solver run or a certificate computation.

## 0. Question, success and failure conditions (written before any edit)

**Question.** Can the 24 non-STILL-CORRECT lines of `data/lab/b6d/alg_bound_synthesis-t1225-35a8c1/inventory.csv` (13 technical-report lines, 11 register lines) be corrected so that each says exactly what the five merged certificates P1, S1, S2, S3, S4 establish, under their per-cell premises, and nothing more?

**Success.** (a) every one of the 24 proposals gets one disposition from §3, after a per-line primary-record re-check (§4); (b) the independent exact-rational re-check `ratio_recheck.py` passes 5/5 and agrees with the synthesis `recheck.csv`; (c) the task checker `check_r31.py` passes on the after-text, reproduces 24/24 targets on the pre-edit text and rejects every control of §7; (d) the technical report changes only on the 13 declared lines plus the r31 note appended at the end of header line 20, line count 1154 unchanged; (e) the register's first 1484 lines are byte-identical and the only change is the appended r22 section and the D1 r22 revision note; all 297 status cells unchanged; (f) existing checkers: pass/fail state and problem-list hash unchanged, except as declared in §6; (g) release-inventory tag audit: 0 mismatches; (h) `make verify`, `make replay-check`, `make stage0-verify` exit 0 on a scratch copy.

**Failure.** Any item of the task's failure criteria, in particular: an edit outside the declared lines; any change of an existing register line or status/Kind/Reviews/label cell; any extension of certification beyond P1, S1–S4; any transfer of an enclosure to a different-threshold row; dropping UNDECIDED for the R0=24 joint limit; omitting per-cell premises; a failing control; a previously passing checker newly failing (but see §6); non-zero tag mismatches; a failing mandatory command.

## 1. Pre-edit SHA-256 of the publication files and the standalone section drafts

```
7ad4e89914b70d84af466982fc5b2f427cfb6f8ff2535502f1a5f6257e73dc6b  publication/2026-12/CLAIMS_REGISTER.md
13eb381e710cce1925d745a73c73c1cd02bbb6ae8a1d2257d68ca6303fe3f210  publication/2026-12/POPULAR_SCIENCE_ARTICLE.md
7ada9fc260f69723753e130e0a978236a30c1550fe11b03cae87f6ba92ee5d05  publication/2026-12/README.md
09ad8f24df67c175520e7e443f7b7fe676502b0a0e4e81e2d6ec3f93fd88deb8  publication/2026-12/REFERENCES.md
a0c90edd13f35ea2695fd23e0d729edaf850b6d89f8dafc4316518bb719268ad  publication/2026-12/TECHNICAL_REPORT.md
629303e28fd42aa820bc0539d5fab7afb4dd640de273f3b94dde419be3ec9bfa  research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md
d799f099813076e713e3f85285f748defd2e99e5709322df4cfd4e196ac7fd5b  research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md
90c61e5674d7b64f1d0cede0ee8d3edc0ba4a1b7901361c7bafa6f332709c6d3  research/track-d/D2-section9-t1218-fb2b1d/SECTION9_DRAFT.md
```

The technical report, register and article hashes equal the synthesis snapshot (a0c90edd…, 7ad4e899…, 13eb381e…), so the inventory locators resolve without drift. Line counts: report 1154, register 1484. The full pre-edit text of every target line and of report line 20 is in `data/lab/d2_r31_b6dalg-t1226-cf809a/pretask_lines.json`, written before sealing.

## 2. The 24 target lines (verbatim pre-edit excerpts, first 170 characters; line SHA-256 prefix)

| Locator | Synthesis class | Register IDs (inventory) | line SHA-256 | Verbatim excerpt |
|---|---|---|---|---|
| TECHNICAL_REPORT.md:378 | NEEDS-QUALIFICATION | B6D-09 B6D-11 B6D-27 | `ed0095f49ab56eda` | \| Other numerical choices \| **[MODEL_ASSUMPTION]** Red-black SOR in double precision with the stopping rule max-update $<10^{-11}$. In B6c the cap `max_iter=5000` is hit … |
| TECHNICAL_REPORT.md:440 | SUPERSEDED-FOR-CERTIFIED-CELLS | B6D-30 B6D-31 B6D-33 B6D-11 | `3ba6091d1a86d2d7` | - **[NUMERICAL_OBSERVATION]** The excesses are 0.0263 pp and 0.0015 pp; post hoc they grow under $h$-refinement at one box size (Richardson value +1.939%), but an $h$-tre… |
| TECHNICAL_REPORT.md:445 | SUPERSEDED-FOR-CERTIFIED-CELLS | B6D-11 B6D-20 B6D-27 | `58f6d6164e6fea98` | - **[OPEN_QUESTION]** Open: a rigorous bound on the algebraic error of the converged $\sigma$-solves, which matters for the 0.0015 pp excess at `G_ref`; the stopping-tole… |
| TECHNICAL_REPORT.md:477 | SUPERSEDED-FOR-CERTIFIED-CELLS | B6D-15 B6D-16 B6D-11 | `057d5394368ff4e8` | \| U4-25 \| **[NUMERICAL_OBSERVATION]** Stage-2b Q1 verdicts (finite-box results at the tested grids). [reg: B6D-15; NUMERICAL_OBSERVATION; UNREVIEWED] [reg: B6D-16; NUMERI… |
| TECHNICAL_REPORT.md:682 | NEEDS-QUALIFICATION | B6D-09 | `24114342eb9767ad` | - **[MODEL_ASSUMPTION]** "Converged" is a stopping rule (SOR max-update below tolerance), not an error bound; the algebraic error is not bounded. [reg: B6D-09; MODEL_ASSU… |
| TECHNICAL_REPORT.md:683 | SUPERSEDED-FOR-CERTIFIED-CELLS | B6D-11 B6D-16 B6D-20 | `27426050d274babd` | - **[OPEN_QUESTION]** No rigorous bound on the algebraic solver error exists, so neither finite-grid excess above 1.9% (the 0.0015 pp excess at `G_ref` and the larger exc… |
| TECHNICAL_REPORT.md:793 | SUPERSEDED-FOR-CERTIFIED-CELLS | B6D-04 B6D-16 B6D-17 B6D-20 B6D-31 B6D-33 B6D-37 | `a18c717e2cc8899e` | \| U7-20 \| **[NUMERICAL_OBSERVATION]** $X_3$ bound fails under the two-centre condition on the tested finite grids (a finite-box result) [reg: B6D-16; NUMERICAL_OBSERVATIO… |
| TECHNICAL_REPORT.md:814 | NEEDS-QUALIFICATION | B6D-05 B6D-11 | `0baa59835862c1ac` | \| U7-38 \| **[NUMERICAL_OBSERVATION]** Stage-2a test (a) FAIL with converged $\sigma$-solves at G_r52, $R_0=36$ [reg: B6D-05; NUMERICAL_OBSERVATION; UNREVIEWED] \| `publica… |
| TECHNICAL_REPORT.md:843 | NEEDS-QUALIFICATION | B6D-09 | `b268da254e65db70` | - **[MODEL_ASSUMPTION]** B6d: "converged" means that SOR stopped at a max-update below 1e-11. This is a stopping rule, not an error bound, and a bound on the algebraic er… |
| TECHNICAL_REPORT.md:1107 | NEEDS-QUALIFICATION | B6C-15 B6C-16 B6D-11 B6D-12 | `55cc1d065653857f` | - **[OPEN_QUESTION]** The true $\sigma$ error behind the capped solver, and how much of the $h$-non-monotonicity and the large-separation residual it explains. Partly ans… |
| TECHNICAL_REPORT.md:1115 | NEEDS-QUALIFICATION | B6D-11 | `6e04918f1c86de3a` | - **[OPEN_QUESTION]** A bound on the algebraic error of the converged $\sigma$-solves. [reg: B6D-11; OPEN_QUESTION; UNREVIEWED]… |
| TECHNICAL_REPORT.md:1117 | SUPERSEDED-FOR-CERTIFIED-CELLS | B6D-20 | `e8680302a13c7752` | - **[OPEN_QUESTION]** The stage-2b list: the algebraic-error bound for the two-centre solves (it matters for the 0.0015 pp excess at `G_ref`), whether the $X_3$ excess at… |
| TECHNICAL_REPORT.md:1118 | NEEDS-QUALIFICATION | B6D-28 | `7ad565e1279896c9` | - **[OPEN_QUESTION]** Stage `2c`: whether the two-centre/origin gap shrinks with the box at the F1 cell; where the CRLF→LF conversion of the stage-`2b` CSVs happened and … |
| CLAIMS_REGISTER.md:323 | NEEDS-QUALIFICATION | B6D-09 B6D-11 B6D-05 | `b12d7a8cfc254ef7` | **Converged solver.** In B6D entries, "converged" means only that SOR max-update fell below 1e-11 (a stopping rule). The algebraic error is not bounded (B6D-09, B6D-11). … |
| CLAIMS_REGISTER.md:669 | NEEDS-QUALIFICATION | B6D-09 | `cdd648289d6faddd` | \| B6D-09 \| "Converged" in B6D-01 … B6D-08 means only that SOR max-update fell below the tolerance (a stopping rule). The algebraic error is not bounded, and discretizatio… |
| CLAIMS_REGISTER.md:671 | NEEDS-QUALIFICATION | B6D-11 | `daaf8decbea8474b` | \| B6D-11 \| Open: a bound on the algebraic error of the converged σ-solves. \| OPEN_QUESTION \| This SOR solver. \| `research/track-b/B6d-two-body-solver-control/REPORT_STAGE… |
| CLAIMS_REGISTER.md:699 | SUPERSEDED-FOR-CERTIFIED-CELLS | B6D-16 B6D-11 B6D-04 B6D-13 | `4c4799c166946d39` | \| B6D-16 \| Two-centre run, Q1: the bound $\lvert D_1/F_{\rm corr}-1\rvert\le1.9\%$ **FAILS** (BOUND-FAILS). It is EXCEEDED in 2 of 12 binding cells, both at $R_0=24$: G_h… |
| CLAIMS_REGISTER.md:703 | SUPERSEDED-FOR-CERTIFIED-CELLS | B6D-20 | `27f45f7abf520ece` | \| B6D-20 \| Open: a bound on the algebraic error of the converged two-centre solves (it matters for the 0.0015 pp excess at G_ref); whether the $X_3$ excess at $R_0=24$ pe… |
| CLAIMS_REGISTER.md:711 | NEEDS-QUALIFICATION | B6D-28 | `72414cc4fbb952b3` | \| B6D-28 \| Open (stage `2c`): whether the two-centre/origin gap also shrinks with the box at the F1 cell ($R_0=36$, $L_\rho=52$ family), which was not measured; where the… |
| CLAIMS_REGISTER.md:985 | NEEDS-QUALIFICATION | B6C-15 B6D-11 | `6e5f91d6bd4a6ebb` | \| B6C-15 \| Partly answered: the cap's effect on the scored quantities is measured (B6D-02, B6D-08). The algebraic σ error itself stays unbounded and open (B6D-11). \| `res… |
| CLAIMS_REGISTER.md:986 | NEEDS-QUALIFICATION | B6C-16 B6D-11 B6D-12 | `96e1723b7fa0684d` | \| B6C-16 \| Partly answered: cap size and its effect on the fitted $h$-order (B6D-07, B6D-08). Open: the remaining $F_{\rm corr}$ order (B6D-12) and the algebraic error (B… |
| CLAIMS_REGISTER.md:1088 | NEEDS-QUALIFICATION | B6D-28 | `0acb50f903612c21` | \| `REPORT_STAGE2C.md:132` \| open \| Rigorous algebraic-error bound \| B6D-28 \|… |
| CLAIMS_REGISTER.md:1123 | SUPERSEDED-FOR-CERTIFIED-CELLS | B6D-16 B6D-27 B6D-28 B6D-31 B6D-32 | `15b9223941ad0262` | \| B6D-16 \| The FAIL verdict is a **finite-box result at the tested grids** (G_h16, G_ref at $R_0=24$). In the joint $(L,h)$ limit at $R_0=24$ the bound is **UNDECIDED** u… |
| CLAIMS_REGISTER.md:1125 | SUPERSEDED-FOR-CERTIFIED-CELLS | B6D-20 B6D-27 B6D-28 B6D-31 B6D-32 | `ad2c6f919846c4b2` | \| B6D-20 \| Partly answered. The G_ref excess is insensitive to the tested tightening of the stopping tolerance (proxy, B6D-27). Whether SOR stagnation or slow modes hide … |

The 17 STILL-CORRECT lines of the inventory, the popular article, `README.md`, `REFERENCES.md` and the standalone section drafts stay byte-identical.

## 3. Disposition vocabulary (exactly one per target)

- `APPLIED` — the synthesis proposal text is applied as written (technical report) or recorded as written (register note).
- `APPLIED-MODIFIED` — the proposal is applied with changes; each change and its reason is recorded in `dispositions.csv`.
- `CHALLENGED` — not applied, with the primary-record reason.
- `DEFERRED-CHECKER-CONFLICT` — not applied because the correction would break a frozen existing requirement; the requirement is named.

## 4. Per-line primary-record re-check (recorded in `dispositions.csv`)

For each target: the cell(s) the line concerns; value, threshold and margin from the primary verdict row (`data/lab/b6d/stage2b/verdict.csv:28, 34, 37, 40`; `data/lab/b6d/stage2/verdict.csv:107, 110, 113, 123, 195, 204`); the certificate source row (`bounds.csv` of t1224-4a0c60, t1225-03ddfb, t1225-91c627, t1225-a6a97b); the premises (synthesis REPORT §5a; stage-4b REPORT A3–A6; stage-1 REPORT §3 premises 1–4); and whether the line's register IDs and claim match. Certificate review state is reported only as the committed review records state it (verdict and reviewer provider) and never upgraded; model review is never called peer review. The five ratios B_tot/margin are recomputed by `sim/lab/d2_r31_b6dalg-t1226-cf809a/ratio_recheck.py` (csv + fractions only; it does not import `synth.py` or `check.py`).

## 5. Required content and forbidden phrases for edited text

Applies to every edited technical-report line (prose outside the `[reg: …]` / `[unreg: …]` tags) and to every row of the new r22 section.

Required tokens (all must occur):
- `finite-grid`;
- the five certificate IDs `P1`, `S1`, `S2`, `S3`, `S4`, each with its cell: `G_ref`, `G_h16`, `G_h32`, `G_r52`;
- the per-cell premises: `A3–A6` with `stage-4b` (for S1) and `premises 1–4` with `stage-1` (for P1, S2, S3, S4);
- `not bounded` (kept for every other solve);
- the three MODERATE uncertified cells: `MODERATE`, `G_r80`, and `R0=36` with `X2`;
- `UNDECIDED` and `B6D-31`;
- `no bound on discretisation, box, continuum or joint-limit error`.

Line-specific: report line 814 and the register note on B6D-05 (if any) must contain `UNCERTIFIED`, `capped`, `L7`. Register notes on B6D-11, B6D-20 and B6D-28 must contain `partly answered`.

Forbidden (case-insensitive; any hit fails):
- `does not affect any of the cited B6d verdicts`; `peer review`, `peer-review`, `peer reviewed`, `peer-reviewed`;
- `answered` not immediately preceded by `partly ` (exception: the pre-existing clause `is answered on the tested grids by B6D-22` of report line 1117, kept verbatim);
- a clause (text between `.`/`;` delimiters) containing `G_r80` or `G_h32` with `certified` not as part of `uncertified`; a clause containing `test (a)` or `rescore` with `is certified`/`are certified`/`certifies`;
- certificate-like IDs other than the five: regex `\b(P[2-9]|S[5-9])\b` in new prose;
- a claim that certificates bound discretisation, box, continuum or joint-limit error: regex `(?<!no )\bbound(s|ed)? (on )?(the )?(discreti[sz]ation|box|continuum|joint-limit)`;
- any owner-decision ID (`OD-0nn`) not already present in the pre-edit line.

Structure: on every edited report line, the bold label(s), every `[reg: …]` and `[unreg: …]` tag, and (for table rows) the number of cells are unchanged. Register Kind/Status/Reviews/label cells: none changed (status_cells_before_after.csv over all 297 rows).

## 6. Existing checkers: pre-edit state, and a declared conflict

Run unmodified by `sim/lab/d2_r31_b6dalg-t1226-cf809a/existing_checkers.py` on a full pre-edit copy of the workspace in `$LAB_SCRATCH` (no file of the working tree is written by it). Columns: exit code, problem-line count and SHA-256 prefix of the sorted problem list.

| Checker | Exit | Problems (count, SHA-256 prefix of sorted list) |
|---|---|---|
| `sim/lab/d1_register/check_register.py` | exit 1 | problems 20 sha 237cc8e41c215f1f |
| `sim/lab/d2_report/check_section10.py` | exit 1 | problems 3 sha 21848ca439e24fe6 |
| `sim/lab/d2_report/check_section11.py` | exit 1 | problems 4 sha 12a7dc8de5e55892 |
| `sim/lab/d2_report/check_section3.py` | exit 1 | problems 16 sha 9d42da9d68c001f5 |
| `sim/lab/d2_report/check_section3_b4k.py` | exit 1 | problems 17 sha 731d850da025ec31 |
| `sim/lab/d2_report/check_section4_c1a.py` | exit 1 | problems 4 sha 5adc6f72fc1e95dc |
| `sim/lab/d2_report/check_section4_force.py` | exit 1 | problems 66 sha 7d8eaef4ae10236d |
| `sim/lab/d2_report/check_section4_force_r6.py` | exit 1 | problems 55 sha 3056212ce3ea8a55 |
| `sim/lab/d2_report/check_section7.py` | exit 1 | problems 22 sha b96e10a1b0b589b3 |
| `sim/lab/d2_report/check_section8.py` | exit 1 | problems 4 sha 2a89b8a0f186e287 |
| `sim/lab/d2_report/r18_s3b4k/check_r18.py` | exit 1 | problems 3 sha 64354f01db76b5ad |
| `sim/lab/d2_report/r19_b4s_s4/check_r19.py` | exit 1 | problems 6 sha 7f3a8191617960d9 |
| `sim/lab/d2_report/r20_c1a_s4/check_r20.py` | exit 1 | problems 82 sha 6c438d10712e31d0 |
| `sim/lab/d2_report/r21_s8/check_r21.py` | exit 1 | problems 18 sha f60b5879d7a9b812 |
| `sim/lab/d2_report/r22_s10/check_r22.py` | exit 1 | problems 7 sha cf3ca6fc4e397e5f |
| `sim/lab/d2_report/r23_s7/check_r23.py` | exit 1 | problems 38 sha 884a213b672628b0 |
| `sim/lab/d2_report/r24_s6_s10-t1222-d23a88/check_r24.py` | exit 2 | problems 0 sha e3b0c44298fc1c14 |
| `sim/lab/d2_report/r25_s10-t1222-1f7457/check_r25.py` | exit 2 | problems 0 sha e3b0c44298fc1c14 |
| `sim/lab/d2_report/r26_s10fix-t1223-e49518/check_r26.py` | exit 1 | problems 31 sha 2bfcdfacaebc7c19 |
| `sim/lab/d2_report/section1-t1222-d40302/check_section1.py` | exit 1 | problems 7 sha 61190b6d8b64af8f |
| `sim/lab/d2_report/section2-t1222-d60bf4/check_section2.py` | exit 1 | problems 438 sha 6f0a22f4c3734b13 |
| `sim/lab/d2_report/section9-t1218-fb2b1d/check_section9.py` | exit 0 | problems 0 sha e3b0c44298fc1c14 |
| `sim/lab/d3_article/check_article.py` | exit 0 | problems 0 sha e3b0c44298fc1c14 |
| `sim/lab/d2_report/s1s2fix-t1224-14e4f8/check_s1s2_current.py` | exit 1 | problems 3 sha ecb529ae0369eb4c |
| `sim/lab/d2_report/s1s2fix-t1224-14e4f8/line_diff.py` | exit 0 | problems 0 sha e3b0c44298fc1c14 |
| `sim/lab/d2_report/foundfix-t1224-90a972/check_foundation_current.py` | exit 0 | problems 0 sha e3b0c44298fc1c14 |
| `sim/lab/d2_report/foundfix-t1224-90a972/line_diff.py` | exit 0 | problems 0 sha e3b0c44298fc1c14 |

Pre-edit PASS: `check_section9.py`, `check_article.py`, `s1s2fix-t1224-14e4f8/line_diff.py`, `foundfix-t1224-90a972/check_foundation_current.py`, `foundfix-t1224-90a972/line_diff.py`. All others FAIL pre-edit (including `check_register.py`, 18 problems on unmapped review-record tasks); for them the after-run must give an identical problem-list hash. `check_r24.py` and `check_r25.py` exit 2 (they need base-file arguments) and are recorded as not runnable without arguments.

**Declared conflict (written before any edit).** `foundfix-t1224-90a972/line_diff.py` rebuilds the r30 pre-task text and requires that only its 16 r30 lines differ (its README: "A later edit to the report makes them fail closed. This is intended."). Any edit to report lines 440, 445, 477, 682, 683, 793, 814, 843, 1107, 1115, 1117, 1118 or to header line 20 makes it fail; line 378 is one of its 16 lines. The task requires both in-place report corrections and an r31 header note, so the two requirements cannot both hold. Pre-declared handling: the corrections are applied; the after-run of that script is recorded as a **newly failing checker** (reported as such, not hidden); its r30 provenance is chain-verified by running the same unmodified script with its documented `--report` option on the pre-r31 text rebuilt from the after-text and `pretask_lines.json` (must give `LINE_DIFF: PASS`); and the owner/reviewer may instead require the report lines to be recorded as `DEFERRED-CHECKER-CONFLICT` (reversible: `pretask_lines.json` restores the pre-edit report byte-exactly). `check_foundation_current.py` R10 requires 1154 lines with the r30 editorial as last line; so the r31 note goes at the end of header line 20 and nothing is appended at the end of the report.

## 7. Task checker `check_r31.py` and negative controls

Rules on the after-text: C1 report line diff (only the 13 lines and line 20 differ; line 20 keeps its pre-edit bytes as prefix; 1154 lines; pre-edit text rebuilt from `pretask_lines.json` has SHA-256 a0c90edd…); C2 register prefix (first 1484 lines byte-identical; appended block starts with the heading `### Per-entry notes, r22: B6d algebraic-error certificates (qualifications of existing entries)` and contains a `## D1 r22 revision note`); C3 status cells of all 297 entry rows unchanged; C4 article, README, REFERENCES and the section drafts byte-identical; C5 required tokens and structure (§5) on every edited report line and every r22 row; C6 forbidden phrases (§5); C7 r22 rows: one per register target, each naming its `CLAIMS_REGISTER.md:N` locator and its entry ID; C8 the r31 header note names this task and states "no status, Kind, Reviews or label change".

Pre-text reproduction: on the rebuilt pre-edit text every one of the 24 targets must be flagged (report lines fail C5; register targets have no r22 row) → 24/24.

Negative controls (each on a scratch copy; each must be REJECTED): K1 the sentence "The G_r80 R0=24 two-centre cell is also certified." appended to report line 440; K2 `UNDECIDED` removed from report line 683; K3 "This does not affect any of the cited B6d verdicts." appended to report line 1115; K4 a register status cell changed (B6D-11 `UNREVIEWED`→`REVIEWED-SAME-PROVIDER`); K5 an existing register row edited (B6D-16 claim text); K6 a report edit outside the declared lines (line 441); K7 report line 814 says "the test (a) row is certified by S4"; K8 the r22 B6D-20 row says "answered" instead of "partly answered"; K9 the `A3–A6` premise removed from report line 445; K10 "peer-reviewed" inserted into the r22 section; K11 "the certificates bound the discretisation error" appended to report line 378; K12 a line inserted into the report (line count changed).

## 8. Other evidence

`line_diff.txt` (before/after of every changed line), `register_prefix_check.txt`, `status_cells_before_after.csv`, `drafts_sha256_before_after.txt`, `checker.log`, `existing_checkers_before_after.log`, `tag_audit.log` (release-inventory `inventory.py --root <after-copy>`; count of `tag_mismatches.csv` data rows must be 0; pre-edit count 0), `repo_checks.txt` (summary lines only).
