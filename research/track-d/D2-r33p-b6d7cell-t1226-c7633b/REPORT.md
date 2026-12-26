# REPORT — D2 r33-prep (task t1226-c7633b): seven-cell restatement proposals for the held B6d algebraic-error report lines, the r31 header note and SECTION2_DRAFT.md:53 (proposals only)

Author: Claude (research-author role). UNREVIEWED until this task's review.

- Preregistration: `PREREG.md`, SHA-256 `4d1a9305abf50a93745395cac3c618e98d416640688f63ebe24783b622333712`, sealed 2026-12-26T11:06:34Z (`PREREG.sha256.txt`). It was sealed before the fresh search and before any proposal text was generated.
- Amendment A1 (`PREREG_A1.md`, SHA-256 `e2eb318d50572cfe919c8a5a8fd17fe2ffc3d2d05063ee344f3f4207b78d48fb`, sealed 2026-12-26T11:11:34Z) changes only the precision of the ratio comparison (§4 item 1).
- Code: `sim/lab/d2_r33p_b6d7cell-t1226-c7633b/`. Data: `data/lab/d2_r33p_b6d7cell-t1226-c7633b/`.
- No draft, register, article, earlier checker, earlier edits file or earlier data file was changed. No solver, certificate or bound computation was run.

Labels: **E** ESTABLISHED, **MA** MODEL_ASSUMPTION, **D** DERIVATION, **CC** CONDITIONAL_CONSTRUCTION, **NO** NUMERICAL_OBSERVATION, **H** HYPOTHESIS, **OQ** OPEN_QUESTION.

**Scope sentence (N3).** Every statement here is about one of three things:
- the wording of seven repository drafts;
- the outcome of committed repository checkers on scratch copies;
- the recorded algebraic plus floating-point evaluation-error certificates of committed finite-grid discrete σ systems of the B6d M-FLS constrained adiabatic two-body configuration, each under its own per-cell premises and for its own verdict row only.

Nothing here concerns discretisation, box, continuum or joint-limit error, other cells or models, physics, or the Dynamic-Space Hypothesis.

## 1. Question and conditions (from PREREG §0, fixed before any run)

The task asks three questions:
1. Which exact wording makes the twelve r31-deferred report lines, the held r31 header note and `SECTION2_DRAFT.md:53` consistent with the merged seven-cell B6d certificate state?
2. Does a fresh recorded search find further contradicting lines?
3. Which existing checkers would change outcome if the proposals were applied?

Success and failure conditions are in PREREG §0. In short, success needs all of the following:
- one disposition per target;
- hashed, exact replacement texts;
- a passing successor check on a scratch-applied copy;
- every negative control rejected by its intended rule, and every benign control passing;
- byte-identical repeat runs;
- recorded before/after checker outcomes;
- unchanged drafts;
- passing repository checks.

## 2. Results

**MA (procedural).** The certificate state is the one in the merged records t1224-4a0c60 (P1), t1225-03ddfb (S2, S4), t1225-91c627 (S3), t1225-a6a97b (S1), t1226-4862d7 (C1, C2), t1226-994c1b (C3) and synthesis t1225-35a8c1. Their committed `bounds.csv`/`recheck.csv`/`REPORT.md` SHA-256 values are in `sources_sha256.txt`, whose own digest is pinned in `PREREG.sha256.txt`. They are cited as recorded and are not re-derived.

**D (wording source; premise: the merged `TECHNICAL_REPORT.md:378`, applied and checked by r32 from the same records).** Every proposal carries the same seven-cell block, copied verbatim from line 378, from "Finite-grid algebraic-error certificates exist for seven cells only" to "stays UNDECIDED (B6D-31)." Its SHA-256 is `b5926f46…f344` (`proposals.json` → `std7_block`). The block states:
- P1, S1–S4, C1 and C2 have certificates that bound the algebraic plus floating-point evaluation error below the verdict margin, with verdict BOUND-BELOW-MARGIN;
- the per-cell premises (S1: A3–A6, where A4 is the uncertified `1e-10` F allowance; C1 and C2: stage-1 Lemma 1, Corollary 2 and Proposition 3, re-checked per matrix; for C2 also the inherited uncertified `1e-10` F allowance, and the stage-3 tolerance-proxy check is not available for it);
- every other B6d solve is not bounded;
- C3 (the third MODERATE cell, `G_h16`, `R0=36`, origin, X2) is NOT-CERTIFIED, so its committed verdict is neither confirmed nor contradicted;
- the origin X2 aggregate stays not covered (`2/12`);
- the certificates give no bound on discretisation, box, continuum or joint-limit error, and the joint limit at `R0=24` stays UNDECIDED (B6D-31).

The report wording says "its committed verdict" and not "its committed HOLDS verdict". r32 found that the token HOLDS adds NT6 messages in the frozen `check_section4_force_r6.py` (r32 REPORT §3 item 1). The committed C3 verdict is HOLDS (`data/lab/b6d/stage2/verdict.csv:113`), and the cited row says so.

### 2.1 Targets and fresh search

**NO (targets).** All twelve r31 T-R31 lines and line 20 equal the r31 recorded pre-edit lines (`pretask_lines.json`). `proposals.py` asserts this. Line 378 has differed since r32, as expected, and is not a target.

**NO (fresh search).** Command: `python3 -I sim/lab/d2_r33p_b6d7cell-t1226-c7633b/search.py --root $LAB_SCRATCH/before --out data/lab/d2_r33p_b6d7cell-t1226-c7633b/search_hits.csv` (`search.log`). Hit lines per document:

| Document | Hit lines |
|---|---|
| Technical report | 39 |
| Claims register | 73 |
| Popular article | 2 |
| Section 1 draft | 0 |
| Section 2 draft | 1 |
| Section 9 draft | 0 |

The task text says "five documents" but lists six, so all six were searched (PREREG §2). Under the sealed rule each hit is classified in `targets.csv`:
- **Technical report:** the only CONTRADICTING lines are the twelve T-R31 lines. Line 378 already states the seven-cell state. Lines 1004 and 1030 are scope statements of re-execution records ("nothing is stated about", "not established by the re-execution"), not state claims. The other hits are about B4s/B4k/C1n/C3-control/U3K.
- **Section 2 draft:** line 53 (T-S2) is CONTRADICTING ("algebraic, discretisation and box errors are not controlled").
- **Popular article:** 0 contradicting lines. Line 65 is about the B6c iteration cap; line 79 is about B4k.
- **Claims register:** one further CONTRADICTING line that no note qualifies, **line 1424** (row r11/B6D-28, a cross-verification record saying that "a rigorous algebraic-error bound" "remain[s] open (VER:183)"). It is OUT-OF-SCOPE, since this task writes no register proposal, and is recorded for a follow-up. 25 CONTRADICTING register lines are already qualified by appended notes, so they are NO-CHANGE-NEEDED: the eleven r22 targets (323 … 1125), each with its r22 row and r23 row, and 14 lines of the r22 block itself (1486 … 1506), qualified by r23 and Q23.

**OQ (borderline classification).** Register line 710 (B6D-27) says that the tolerance proxy "is a proxy, not an algebraic-error bound: SOR stagnation or slow modes could hide a larger error". The sealed rule classes this as a proxy statement, so it is NOT-CONTRADICTING. For the P1 cell at `G_ref`, however, the "could hide" reading is superseded by the P1 certificate. A follow-up may want a per-entry note. This is a classification judgement and it is recorded as such.

### 2.2 Dispositions and proposals

**NO (`dispositions.csv`).** There are 40 dispositioned targets, each with exactly one disposition:

| Disposition | Count | Targets |
|---|---|---|
| RESTATED | 14 | the 12 T-R31 lines, T-S2 and T-HDR |
| NO-CHANGE-NEEDED | 25 | register lines qualified by appended notes |
| OUT-OF-SCOPE | 1 | register line 1424 |

Each RESTATED row carries the pre-task line SHA-256, the post-application line SHA-256, the exact replacement text and its source records. `proposals.json` holds the exact old substrings, the new substrings and the full new lines.

**CC (the proposals; premises: the seven-cell block above plus line-specific connective text allowed by PREREG §1).** Every RESTATED proposal adds the seven-cell block. Line-specific content:

| Target | Change (old → new, abbreviated; exact text in `proposals.json`) |
|---|---|
| 440 | "no rigorous algebraic-error bound exists" → the two finite-grid excesses are not artefacts of algebraic or evaluation error under their per-cell premises (P1 at `G_ref`, S1 at `G_h16`) + block |
| 445 | "Open: a rigorous bound …" → "Partly answered: …" (P1, S1) + block + "Open for every other converged σ-solve" |
| 477 | "no algebraic error bound exists to compare them with (B6D-11)" → certified bound below both excesses (B6D-11 partly answered) + block |
| 682 | "the algebraic error is not bounded." → "… not bounded outside seven cells." + block |
| 683 | "No rigorous bound … cannot be distinguished" → both excesses distinguished from algebraic solver error under per-cell premises + block |
| 793 | "solver error that is not bounded, so neither … can be distinguished" → algebraic solver error excluded as the cause of the two excesses under per-cell premises + block |
| 814 | "with algebraic error not bounded, B6D-11" → capped value has no bound; r31 test-(a) L7 clause; block (inside the parenthesis) |
| 843 | "a bound on the algebraic error is open." → "… open outside seven cells." + block |
| 1107 | "The algebraic σ error itself stays unbounded and open (B6D-11)" → capped solves carry no certificate; for converged solves B6D-11 partly answered: block |
| 1115 | adds "partly answered" + block + "Open for all other converged σ-solves." |
| 1117 | two-centre bound "partly answered: P1 at `G_ref`, S1 at `G_h16` and C2 at `G_r80`, all at `R0=24`; open for the other two-centre solves" + block |
| 1118 | "a rigorous residual-based algebraic-error bound" → "…, partly answered." + block |
| SECTION2:53 | "algebraic, discretisation and box errors are not controlled" → "(a stopping rule, not an error bound); discretisation and box errors are not controlled." + block |
| line 20 (T-HDR) | appends a header note that names the twelve lines, states the seven-cell state with both allowance conditions, C3 NOT-CERTIFIED, the aggregate not covered and the limit exclusions, and points to this record |

Tags, labels and the Kind/Status/Reviews cells of every line are unchanged (Q8).

**NO (r31 constraint, Q11).** All 14 proposals COMPLY with the frozen r31 rule, which forbids "certified" (r31 POSCERT, which also matches `NOT-CERTIFIED`) in any clause naming `G_r80`, or naming `G_h16`/`G_ref` with `R0=36` but without `MODERATE` (`checker.log`). For this reason the header note writes "The third MODERATE cell, C3 (`G_h16` at `R0=36`, …), is NOT-CERTIFIED".

**NO (r31 defect found).** The r31 held text for line 477 ended with "Earlier scope search:" while the following kept text begins " scope search:". Applied, it would have read "Earlier scope search: scope search: post hoc …". The restated proposal includes " scope search:" in the old substring, so the result reads "Earlier scope search: post hoc …". The r31 `edits.py` is not edited.

### 2.3 Successor check and controls

**NO (successor check).** Command: `python3 -I sim/lab/d2_r33p_b6d7cell-t1226-c7633b/check_r33p.py --pre $LAB_SCRATCH/before --root $LAB_SCRATCH/after --log …`, run twice. Result: `RESULT: PASS (0 problems)`. The two logs are byte-identical (SHA-256 `ebd064f4…9088`; `checker.log`).

**NO (controls).** Command: `python3 -I sim/lab/d2_r33p_b6d7cell-t1226-c7633b/run_controls.py --pre $LAB_SCRATCH/before --applied $LAB_SCRATCH/after --work $LAB_SCRATCH/ctl --log data/lab/d2_r33p_b6d7cell-t1226-c7633b/controls.log`. Result: `CONTROLS: 19/19 negative controls rejected; intended rule fired in 19/19; benign controls passed 3/3 -> PASS`.

| Rule | Negative controls |
|---|---|
| Q3: C3 called certified | N1a added sentence; N1b inside the C3 parenthesis; N1c "C2 is certified and so is C3"; N1d C3 verdict "confirmed" |
| Q4: generalisation | N2a "eight cells"; N2b "every other B6d solve is bounded"; N2c certificate ID C4 |
| Q5: limit claim | N3a "bound the discretisation error"; N3b "the continuum limit holds"; N3c joint-limit bound |
| Q6: condition dropped | N4a C2 allowance dropped; N4b S1 allowance dropped; N4c C2 allowance dropped from the header note |
| Q7: aggregate covered | N5a in line 814; N5b in SECTION2:53 |
| Q1: wrong or extra line | N6b line-440 text on line 441; N8 non-target line changed |
| Q9: apply refusal | N6a `apply()` with the line-440 proposal re-targeted to line 441 is refused (pre-line SHA-256 mismatch) |
| Q8: tags | N7 register tag removed |

Benign controls, which all pass:
- B1: the unmodified application;
- B2: "C3 stays NOT-CERTIFIED and uncovered.";
- B3: "C1 and C2 are certified, and C3 is NOT-CERTIFIED.".

Q3 to Q7 are lexical screens. Their tested reach is exactly these controls; they do not prove that no wording could make a forbidden claim.

### 2.4 Existing-checker impact

Evidence: `existing_checkers_before_after.log`. Before = an unmodified scratch copy; after = the same copy with all 14 proposals applied. Every checker was run unmodified, with cwd set to the copy.

**NO (results).**

| Checker | Before | After | Why it fails after application |
|---|---|---|---|
| r30 `sim/lab/d2_report/foundfix-t1224-90a972/line_diff.py` | exit 0, `LINE_DIFF: PASS` | exit 1, `LINE_DIFF: FAIL` | `ERROR: rebuilt pre-task text does not match the recorded SHA-256`. It rebuilds its pre-task text only from its recorded lines (its ALLOWED set, which includes 378 but not 20, 440 … 1118), so any change to those report lines breaks the rebuild. |
| r31 `check_r31.py --root .` | exit 0, `RESULT: PASS` | exit 1, `RESULT: FAIL (14)` | `C1: deferred line N changed` for each of the 12 lines; `C8': header line 20 changed`; `C4: …SECTION2_DRAFT.md changed`. Its FROZEN list pins the Section 2 SHA-256. |
| r31 `check_r31.py --root . --pretask` | exit 0, `PASS (24/24)` | exit 0, `PASS (24/24)` | Unchanged: it reproduces from the recorded pre-edit lines. |
| r32 `check_r32.py --root .` | exit 0, `RESULT: PASS` | exit 1, `RESULT: FAIL (2)` | `R4: report differs from the pre-edit text outside the declared segment of line 378`; `R8: …SECTION2_DRAFT.md changed`. |

**NO (informational: the r32 30-invocation suite, run unmodified on full copies and compared by r32 `compare_checkers.py`).** Summary: `25 of 28 executed checkers SAME (normalised); 24 of 28 with byte-identical raw problem lists; 2 invocations NOT-EXECUTED` (`check_r24.py` and `check_r25.py`, an argparse error both before and after, as in r31 and r32).
- The three CHANGED checkers are the r30 `line_diff.py` and the r31 `check_r31.py`, as above, and one checker the task did not name: **`sim/lab/d2_report/s1s2fix-t1224-14e4f8/line_diff.py`** goes from exit 0 to exit 1 (`FAIL [D1] S2:53 changed but is neither a finding line nor a lockstep dependant`; `FAIL [D4] S2:53 changed cells [1], expected []`). It would therefore fail if the T-S2 proposal were applied.
- The raw-only differences in `check_section3.py` and `check_section3_b4k.py` are embedded reconstructed-text digests that the normalisation masks.
- All frozen number-tracing and section checkers keep identical normalised problem lists. This includes `check_section4_force_r6.py` (no new NT6 message) and `check_section2.py` (437 problems before and after, raw identical).

**D (premises: the checker sources as recorded in `sources_sha256.txt`).** Each of the 13 report targets on its own would fail the r30 line diff (rebuild mismatch), r31 C1/C8′ and r32 R4. T-S2 on its own would fail r31 C4, r32 R8 and the s1s2fix `line_diff.py` D1/D4, but not the r30 line diff, which reads only the report. So no proposal can be applied without the owner decision. That decision (OD-016) now has to cover four checkers: r30 `line_diff.py`, r31 `check_r31.py` (default mode), r32 `check_r32.py`, and s1s2fix `line_diff.py`. This package does not modify, supersede or retire any of them.

### 2.5 Ratio re-check, draft integrity and repository checks

**NO (ratio re-check, PREREG §7 as amended by A1).** Command: `python3 -I sim/lab/d2_r33p_b6d7cell-t1226-c7633b/check_r33p.py --ratios data/lab/d2_r33p_b6d7cell-t1226-c7633b/ratio_recheck.csv` → `RATIO_RECHECK: PASS`.

| Cell | Exact B_tot/margin (from committed strings) | Committed reference |
|---|---|---|
| P1 | 0.391575 | 0.391575 |
| S1 | 0.321822 | 0.321822 |
| S2 | 0.0336243 | 0.033624 |
| S3 | 0.0392087 | 0.039209 |
| S4 | 0.0692494 | 0.069249 |
| C1 | 31669780/267800693 = 0.118259 | 0.118259 |
| C2 | 183523100/1918827833 = 0.0956433 | 0.0956433 |

The C3 row is NOT-CERTIFIED with empty numeric fields. The first run reported FAIL, a format error (§4 item 1).

**NO (drafts).** `drafts_sha256_before_after.txt` shows that the seven drafts (technical report, claims register, popular article, `REFERENCES.md`, and the Section 1, 2 and 9 drafts) are byte-identical at the start and end of the task.

**NO (repository checks; `repo_checks.txt`, summary lines only; run on a scratch copy of the tree, not in-tree).** All three exit 0:
- `make verify`: 30 passed, 0 failed;
- `make replay-check`: 82 passed, 0 failed, with its discriminating controls as required;
- stage0-verify: VERIFIED OK, both optimization levels, with the corruption control rejected.

The run is recorded in two blocks in `repo_checks.txt`. The first ran on a copy taken after all code was final but before the Markdown documents were written. The second ran on a copy of the final tree.

## 3. Answers

1. **CC.** The exact replacement texts are in `proposals.json` and `dispositions.csv` (14 RESTATED). They pass the successor check, and they comply with the r31 `G_r80` constraint.
2. **NO.** The fresh search finds no further contradicting line in the technical report, the popular article or the Section 1/2/9 drafts beyond the pre-listed targets. In the claims register it finds one unqualified contradicting line, 1424 (OUT-OF-SCOPE, for a follow-up), and one borderline line, 710 (OQ).
3. **NO.** If the proposals were applied, the r30 `line_diff.py`, the r31 `check_r31.py` (default mode), the r32 `check_r32.py` and the s1s2fix `line_diff.py` would fail. The r31 `--pretask` mode and the other 25 executed checkers would not change outcome after normalisation.

## 4. Deviations and disclosures

1. **Amendment A1 (ratio precision).** PREREG §7 said "%.6g", but `recheck.csv` prints six decimal places. The first run therefore reported `RATIO_RECHECK: FAIL` for S2, S3 and S4, although the values were the same. That output is kept as `ratio_recheck_first_run_FAIL.csv`. A1 was sealed before any control or existing-checker run. It changes only the comparison format; it changes no value, threshold or target.
2. **Deviation D1 (post-seal successor-check implementation fix).** In the first control run, N5b ("The origin X2 aggregate is covered." added to SECTION2:53) was ACCEPTED, so the controls failed 18/19 (`controls_first_run_FAIL.log`). The cause was that `new_text()` trims the common character prefix and suffix, so the shared suffix "ed." of "controlled." and "covered." cut the inserted word. The fix widens the inserted span to whole words. The rule text of Q1–Q11, the controls and the proposals are unchanged. After the fix: 19/19 rejected with the intended rule firing, benign 3/3. The successor check on the applied copy passed both before and after the fix.
3. **Pre-seal reading.** As disclosed in PREREG §9, the author had read all target lines, SECTION2 lines 50–56 and the r31/r32 checker sources before the seal. The fresh search had not been run.
4. **Scope of the existing-checker list.** The PREREG named four invocations. The r32 30-invocation suite was added as informational (PREREG §6, "if time permits"). It found the s1s2fix line-diff conflict.
5. The `--apply` guard in `proposals.py` refuses any target outside `$LAB_SCRATCH`. A later application task must change that target deliberately, with review, after OD-016.

## 5. Negative results and open points

- **NO (negative).** None of the 14 proposals can be applied without breaking at least one passing committed checker (§2.4). That is a governance constraint, not a wording defect.
- **OQ.** Register line 1424 needs a register-side qualification, which is out of scope here. Line 710 may need one too.
- **OQ.** C3 (`G_h16`, R0=36, origin, X2) remains uncertified. The 10 uncertified constituents of the origin X2 aggregate remain open, and the joint limit stays UNDECIDED (B6D-31). This package does not change any of them.
- **NO.** The classification of fresh-search hits is a judgement made under the fixed rule, and the author made it after seeing the hits. Every hit and its reason is in `targets.csv` for audit.
- No review record for this task exists yet.

## 6. Model-assumptions register (neutrality standard §3)

### Model assumptions register — B6d σ-system algebraic-error certificate state, as restated in draft-wording proposals (this report)
| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Not assessed. The A–B M-FLS two-field solitons are taken as given | NOT APPLICABLE (editorial proposals about numerical certificates) | neutrality standard §4.1 |
| Mathematical model | Discrete linear σ systems $A\sigma=b$ with ψ frozen, from the committed B6d solvers | `IMPOSED` (inherited) | stage-1 record via stage-5a REPORT |
| Discretization | Committed finite grids `G_ref`, `G_h16`, `G_h32`, `G_r52`, `G_r80` | `COMPUTATIONAL` | B6d stage 2/2b records |
| Regulator / cutoff | Finite box; no certificate bounds its error | `COMPUTATIONAL` | stage-5a/5b scope sentences |
| Boundary conditions | Committed origin-centred and two-centre exterior conditions; neither designated correct | `COMPUTATIONAL` | B6D-19 |
| Other numerical choices | SOR stopping rule 1e-11 (not a bound); M-matrix barrier + DWR certificates; `F_EVAL_UNCERT=1e-10` (S1, C2; uncertified, inherited) | `COMPUTATIONAL` + `IMPOSED` (allowance) | stage-4b, stage-5a REPORTs |
| Excitation ladder X0–X5 | Not assessed; no excitation claim is made or changed | NOT APPLICABLE | — |
| Geometric facets | Not assessed | NOT APPLICABLE | — |
| Result type | Conditional construction: wording proposals derived from recorded certificate verdicts, plus checker-impact observations | | |
| Scope sentence (N3) | "These proposals restate, for the committed finite-grid discrete σ systems of the seven certified B6d cells under their per-cell premises, bounds on algebraic plus floating-point evaluation error only, each for its own verdict row; they assert nothing about discretisation, box, continuum or joint-limit error, other cells or models, or the foundational hypothesis." | | |
