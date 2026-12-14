# D2 r12 — Technical-report Section 11 "Open problems" and a pre-registered open-question consistency audit

Task: D2 r12 (track D). Author: Claude (research-author role). Date: 2026-12-14. Status: **UNREVIEWED**. Section 11 is labelled UNREVIEWED in the report header. Once its review record exists, it is same-provider reviewed at most, and it needs a cross-provider read before release (`OD-008`/`OD-009` open).

## 1. Question, success and failure conditions (fixed before any search)

**Question.** Do the technical report and the popular article treat each register OPEN_QUESTION entry of the families B1, B2, B4S, B4K, B6, B6C, B6D, C1A and C1N consistently? A draft is **OVERSTATED** for an entry if a sentence asserts or implies an answer that the register does not support. It is **STALE-OPEN** if a later register entry answers the question fully or conditionally while a draft line still presents it as fully open. Which open problems belong in Section 11?

**Success and failure conditions.** These are the task's own conditions, restated in `data/lab/d2_report/section11/PREREG.md` P8. In brief, success means: every extracted entry has exactly one verdict, the audit count equals the extraction count, the checker passes, every negative control is caught, and every OVERSTATED or STALE-OPEN finding is queued below. Any edit outside Section 11, a tag that disagrees with the register, or any rule changed after the audit is a failure.

**Preregistration.** `data/lab/d2_report/section11/PREREG.md` has SHA-256 `2ca3d2489be88390733489e1d515677cf729cb49d2892f4ad8c9e987e6648430`. It was frozen at 2026-12-14T11:57:13Z (`PREREG.sha256.txt`), before the drafts were searched and before Section 11 was drafted. It was not edited afterwards.

## 2. Method (as pre-registered)

- **Extraction rule E (P2).** The parse takes the first 7-cell row per ID. It splits rows with `split_row` from `check_register.py`, which does not split on a `|` inside `$…$` or backticks. Only rows whose Kind is `OPEN_QUESTION` and whose family is in scope are kept. The result is **61 entries**: B1 4, B2 11, C1A 6, B6 8, B6C 5, B4S 13, B4K 8, B6D 6, C1N 0. A naive `|` split finds only 59 entries, because the LaTeX `|` in B4K-27 and B4K-44 breaks the row (see §7).
- **Answering-entry map (P3).** This map was meant to be fixed from the register alone. As frozen, it records 5 FULL answers (B4K-19, B4K-20, B6D-10, B6C-17, B6-12), 5 CONDITIONAL answers (B4K-17, B4S-23, B4S-24, B6C-15, B6C-16) and 6 PARTIAL answers. **Erratum E1 (§7):** three of these types contradict the register's own per-entry notes. B4K-19 is "Answered in part", and B6C-15 and B6C-16 are "Partly answered". Under the P3 definitions all three are PARTIAL. The corrected counts are **4 FULL** (B4K-20, B6D-10, B6C-17, B6-12), **3 CONDITIONAL** (B4K-17, B4S-23, B4S-24) and **9 PARTIAL**. A PARTIAL answer cannot make an entry STALE-OPEN. No verdict changes.
- **Search (P5).** S1 finds every citation of each ID, including ranges, mechanically (`audit_search.py` → `search_hits.csv`, 120 hits). S2 is the author's reading of each hit line. S3 is a settled-language scan of both drafts (`settled_scan.csv`, 94 lines). Each S3 line was read. No line was attached to an entry as an unsupported answer.

## 3. Verdict counts

| Verdict | Count |
|---|---|
| CONSISTENT | 52 |
| OVERSTATED | 0 |
| STALE-OPEN | 3 |
| NOT-CITED | 6 |
| **Total** | **61** (= extraction rule E) |

NOT-CITED entries: B6-10, B6-12, B6-14, B6-16, B6C-15, B6C-16. Neither draft cites them. B6-12 has a FULL answer (B6C-05), and B6C-15 and B6C-16 have PARTIAL answers (corrected by erratum E1; the frozen P3 typed them CONDITIONAL). No draft line presents any of the three as open. Section 11 now lists all six, each with the extent of its answer as the register states it.

**No OVERSTATED finding.** Neither draft has a sentence that asserts or implies an answer to an in-scope open entry that the register does not support. This result is scoped to the pre-registered S1/S3 search over the pre-task drafts. It does not show that no implicit overstatement exists in sentences the search procedure did not reach.

## 4. Queued correction items (reported, not applied; the drafts outside Section 11 are unchanged)

Line numbers refer to the pre-task files: report SHA-256 `2e429e89…` (929 lines) and article SHA-256 `bd57064c…`. In the current report, lines after line 9 are shifted by +1 because of the new header note.

| Item | Entry | Verdict | Draft line(s) | Answering register entry | Proposed correction (wording only) |
|---|---|---|---|---|---|
| Q1 | B4K-17 | STALE-OPEN | TECHNICAL_REPORT.md:620 (§7.4, "Open: the continuum $l=0$ count, which the finite-matrix counts do not answer."); POPULAR_SCIENCE_ARTICLE.md:116 ("Its continuum counterpart remains an open question") | B4K-25 (CONDITIONAL_CONSTRUCTION; REVIEWED-SAME-PROVIDER), premises B4K-26 | Add "answered only conditionally (B4K-25, under (A1)–(A3)/(A4), which are assumed)", as §3.19 (line 278) and the article's own line 81 already do |
| Q2 | B4S-23 | STALE-OPEN | TECHNICAL_REPORT.md:155 (§3.8, open $l=0$ Krein-count question) | B4K-25 (conditional continuum count), B4K-22 (index theorem identified) | Add a pointer: "conditionally answered in B4K-25; the premises (A2)–(A4) are open (B4K-27, B4K-44)" |
| Q3 | B4S-24 | STALE-OPEN | TECHNICAL_REPORT.md:156 (§3.8); POPULAR_SCIENCE_ARTICLE.md:89 ("The continuum structure of that mode is now an open question instead") | B4K-25 (generalized kernel span$\{(\Phi,0),(X_1,\Phi)\}$ under (A1)–(A3)) | Add "conditionally described by B4K-25 under assumed premises" |

**Post-hoc side observations.** These are disclosed and not pre-registered. They sit outside the verdict set and change no verdict.
- **SF-1.** Report lines 607 (§7.3), 720 (U7-38) and 721 (U7-39) say that the B6c tests "were not re-scored" under the two-centre condition, or that whether the stage-2a failures depend on the exterior condition is open. The register's stage-2c entries B6D-22, B6D-23 and B6D-24 did re-score them: the failures depend on the computational exterior condition, and neither condition is selected. These lines cite B6D-20, whose P3 type is PARTIAL, so the frozen P4 rule gives CONSISTENT. The wording is nonetheless out of date. Queued as item **Q4**, a wording update to cite B6D-22 … B6D-24.
- **SF-2.** Report line 462 (U4-25) keeps the phrase "so the excess is not a coarse-grid artefact" next to its D2 r6 update, which says that the joint limit is UNDECIDED (B6D-31) and that the stage-2b $X_3$ verdict is a finite-box result (B6D-33). The phrase is not in the S3 term list and does not cite an in-scope entry, so it gets no verdict. Queued as item **Q5**, a wording check, low priority.
- **SF-3 (corrected in revision r1).** Report line 250 (B4K-19) says "answered in part". That is the register's own wording (per-entry note: "Answered in part by step `3c` (same-provider review only)"). The original r0 text called it "conservative" because the frozen P3 typed B4K-32 as FULL. That typing was wrong (erratum E1). The line is exact, not conservative. No item is queued.

## 5. Section 11 (what was drafted)

`publication/2026-12/TECHNICAL_REPORT.md`, between `<!-- D2-SECTION-11-BEGIN -->` and `<!-- D2-SECTION-11-END -->`, after the Section-10 block, plus one header note line. It has the following parts:
- §11.1–§11.7 group the 61 entries by family. Each entry carries its register tag. Where a later entry answers an entry fully, conditionally or in part, that entry is named with its own tag, and the extent of the answer follows the register's per-entry note. For the three STALE-OPEN entries, Section 11 gives the conditional answer. Revision r1 corrected three lines that overstated the extent (B4K-19, B6C-15/B6C-16; see §7).
- §11.8 covers the parked items. The B4k continuum transfer and (A2)–(A4) point to B4K-39, B4K-26, B4K-27 and B4K-44. The B6d $X_3$ joint limit points to B6D-31 and B6D-37. The B6b redo conditional on the postulated tensor sector is unregistered U11-1, with pointers to B6-01, B6-02 and B6-13. Spontaneous formation X5 is unregistered U11-2. $l\ge1$ and nonlinear stability point to B4S-19, B4S-22, B4S-20, B4K-28 and B4S-13. The Track A scope pointer is U11-3. Since revision r1 it is labelled MODEL_ASSUMPTION, both in its §11.8 bullet and in its U11 row. No item is described as being worked on.
- §11.9 holds the N3 scope sentence (U11-4) and the U11 table.
- Owner decisions are cited, not resolved: `OD-005` (B4K-18), `OD-006` (B6D-28), `OD-010` (B4K-22), and `OD-008`/`OD-009` (review).

### Model-assumptions register (neutrality standard §3)

Section 11 introduces no model. It lists open questions of models that the register already describes. For each model's register, see §3.2 (M-FLS radial), §3.20 (B4k), §4.2 (two-body), §4.17 (C1a) and §7.10.

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Not asserted; each open problem inherits its entry's model | NOT APPLICABLE | register entries cited |
| Mathematical model | Classical M-FLS on flat 3+1 spacetime, unless the entry says otherwise | INHERITED (from the cited entries) | §3.2, §4.2 |
| Discretization / regulator / BCs / numerics | None used; no computation was run | NOT APPLICABLE | — |
| Excitation ladder X0–X5 | Open levels listed: X2 (B4S-27), X3/X4 (B2-26, B1-17), X5 (U11-2) | UNKNOWN / NOT ESTABLISHED | §11.8 |
| Result type | None: a list of open questions plus a wording audit | — | — |
| Scope sentence (N3) | "Every open problem is scoped to the model class, premises and regime of its register entry. Neither an open problem nor an audit finding about draft wording says anything for or against the foundational hypothesis or other admissible model families." | — | §11.9 |

## 6. Checks

- `python3 -I sim/lab/d2_report/check_section11.py` → see `data/lab/d2_report/section11/check_pass.log`. Summary: `check_section11: 70 units, 61 in-scope open entries, 61 audit rows (CONSISTENT 52, NOT-CITED 6, STALE-OPEN 3), 0 failures -> PASS`.
- `python3 -I sim/lab/d2_report/run_negative_controls_section11.py` → see `negative_controls.log`. Summary: `negative controls section11: 15 mutations, PASS (all caught, both positive controls pass)`. The controls are NC1–NC12 of PREREG P7, plus NC13–NC15 and the positive control PC2 added by deviation D1 (§7). NC13–NC15 were checked by hand to fail on rule O1 specifically.
- Mandatory repository checks, re-run in revision r1 on the working tree of this task (built binaries were removed afterwards). The snapshot is not a git repository, so `git rev-parse HEAD` fails and no head SHA is available. The runner re-runs these checks at integration on the exact head.
  - make verify: `SUMMARY: 30 passed, 0 failed` (exit 0)
  - make replay-check: `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`; `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`; `--self-test-fail` exited 1 as required (exit 0)
  - make stage0-verify: VERIFIED OK at both optimization levels (exit 0)
  - Toolchain: `g++ --version` → Apple clang version 21.0.0 (clang-2100.3.34.2), arm64-apple-darwin25.6.0; `python3 --version` → Python 3.14.8.

## 7. Deviations and negative results

- **Revision r0: no deviation from PREREG.** The verdict set, the P3 map and the checker rules were not changed after the audit. `PREREG.md` remains frozen in revision r1: its SHA-256 is unchanged, and rule P0 and control NC10 check this.
- **Erratum E1 (2026-12-14, revision r1, review finding F2).** P3 says it was fixed from the register alone. It nonetheless types three answers against the register's own per-entry notes:
  - B4K-19 is typed FULL (via B4K-32). The note says "**Answered in part** by step `3c` (same-provider review only)", and the FAIL stays counted.
  - B6C-15 is typed CONDITIONAL. The note says "Partly answered … The algebraic σ error itself stays unbounded and open (B6D-11)".
  - B6C-16 is typed CONDITIONAL. The note says "Partly answered … Open: the remaining $F_{\rm corr}$ order (B6D-12) and the algebraic error (B6D-11)".

  Under P3's own definitions all three are PARTIAL. **No verdict changes.** B4K-19 stays CONSISTENT, because its citing line TR:250 says "answered in part", the register's own wording. B6C-15 and B6C-16 stay NOT-CITED, because no draft line cites them. A PARTIAL answer cannot give STALE-OPEN in any case. In `audit.csv` only the descriptive `answer_type` column of these three rows was corrected, via the dated `ERRATUM_TYPE` override in `make_audit_csv.py`, and each reason carries an erratum note. `search_hits.csv` and `settled_scan.csv` were regenerated byte-identically. §2 counts and SF-3 are corrected above.

  The other P3 types were re-checked against every register per-entry note that uses "answer" for an in-scope entry. They agree: FULL for B4K-20, B6D-10 and B6C-17; CONDITIONAL for B4K-17 and B4S-23; PARTIAL for B6D-20 and B4K-27. B4S-24 (note line 862) gives the conditional kernel, and B6-12 has no note.
- **Section 11 wording errors in revision r0 (review finding F1), corrected in r1.** The r0 Section 11 itself overstated the extent of three answers, which matches a failure criterion of the task:
  - B4K-19 was given as "The register answers it in B4K-32". It now reads "Answered in part in the register by step `3c` (same-provider review only)", with B4K-29, B4K-31, B4K-32 and B4K-10 tagged and "the FAIL stays counted".
  - B6C-15/B6C-16 were given as "Conditional answer in the register". They now read "Partly answered in the register", with B6D-02, B6D-08 and B6D-07 for the measured part, and with B6D-11 and B6D-12 tagged as staying open.

  The error came from the P3 typing (E1). The checker could not catch it: its rule O1 looks for settled-result words, not for the extent of an answer. An author sweep of every "answer" phrase in Section 11 found no other line that goes beyond its register note. The lines for B4K-20, B6D-10, B6C-17, B6D-20, B4K-17, B4S-23 and B4S-24 match notes 854, 852, 850, 966, 855, 861 and 862.

  The sweep did find one line that went the other way. The B4K-27 line said step 5 "does not answer them", but the note (line 984) says "**Partly answered** by step `5` (same-provider review only)". The line now gives the partial answer from that note: B4K-36, plus B4K-39 and B4K-40 (newly tagged), and B4K-37 and B4K-38 as reductions. B4K-44 is newly tagged, and the line ends "B4K-27 stays open". In the pre-task drafts, B4K-27's verdict stays CONSISTENT. Under P3 its answer is PARTIAL, so it cannot be STALE-OPEN.
- **Other r1 wording fixes (review findings F4–F6).**
  - The B2-22 line now carries the B4K-24 caveat "with the compactness step only sketched".
  - The Track A bullet (U11-3) is relabelled MODEL_ASSUMPTION ("Scope pointer"), matching its U11 row.
  - The B1-17 remark now tags the entries it relies on: B4S-05 and B4S-09.
  - The B6D-20 line now also tags B6D-23.

  The text outside Section 11 is unchanged, and rule S0 passes.
- **Deviation D1 (2026-12-14, revision r1, review finding F3): narrower O1 negation exemption.** The frozen PREREG P7 text exempts a settled-result word when "`not`, `no`, `nor`, `neither`, `un-`" occurs within the three preceding words. The r0 checker read `un-` as any word beginning with "un", so the reviewer's mutations "unconditionally proven", "no longer open, proven" and "under premises shown to hold" all passed. The checker now accepts only the explicit negators `not`, `no` (not when followed by "longer"), `nor`, `neither`, `never`, and the hyphenated prefix `un-` (as in "un-proven"). The closed forms "unproven", "unresolved", "unestablished" and "unsettled" never match the settled-word pattern, so they need no exemption.

  This change makes the checker **stricter**, not weaker. The pass on the current Section 11 was obtained after the change, with no Section 11 text altered to get it. New controls NC13–NC15 (the reviewer's three mutations) are caught, and a positive control PC2 ("not proven") still passes. Residual limitation: phrases such as "not only proven" still pass, so O1 remains a lexical screen and not a semantic one.

  PREREG.md itself is not edited. This note is the dated deviation record.
- **F7 (freeze timing, exact head).** The claim that PREREG and P3 were frozen before the draft search and before drafting rests on the timestamp line in `PREREG.sha256.txt` and on this report. The snapshot has no git history, so the ordering cannot be verified from inside the workspace. The integrator should confirm the commit ordering. The three mandatory checks were run on a working tree, not on an exact head SHA. The runner must re-run them on the exact head at integration.
- **Pre-existing checker failures. Not caused by this task, not fixed, not edited.** On the pre-task snapshot, `check_section10.py` (D2 r8) fails S0. The report, register and article have all changed since its value map was written. `check_section8.py` also fails, on its T1 rule among others. As a result, `check_section11.py` does not chain an earlier section checker. It pins the pre-task report, register and article by SHA-256 instead. A later task, or the owner, should decide how earlier section checkers should be re-pinned.
- **Parser caveat.** The `register()` helper in `check_section10.py` and in earlier section checkers splits rows on every `|`. It therefore misreads rows with `|` inside LaTeX, such as B4K-22, B4K-24 … B4K-27, B4K-36, B4K-37 and B4K-44. `check_section11.py` uses the math-aware `split_row` of the register's own checker instead. Earlier checkers are not changed.
- The search is line-based. A sentence split across two lines would be read only through the hit line. Both drafts keep one statement unit or one paragraph per line, so the risk is low, but this has not been verified for every paragraph.

## 8. Files

`data/lab/d2_report/section11/`: `PREREG.md`, `PREREG.sha256.txt`, `audit_search.py`, `search_hits.csv`, `settled_scan.csv`, `make_audit_csv.py`, `audit.csv`, `check_pass.log`, `negative_controls.log`. `sim/lab/d2_report/`: `check_section11.py`, `run_negative_controls_section11.py`, `README_SECTION11.md`, `value_map_section11.json`.
