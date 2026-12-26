# PREREG — D2 r33-prep (task t1226-c7633b): seven-cell restatement proposals for the held B6d algebraic-error report lines, the r31 header note and SECTION2_DRAFT.md:53

Author: Claude (research-author role). Sealed before any proposal text is generated. Proposals only: no draft, register or earlier-checker file is edited by this task.

## 0. Question, success and failure conditions (fixed before any run)

**Question.** Which exact wording makes each of the twelve r31 DEFERRED-CHECKER-CONFLICT report lines (440, 445, 477, 682, 683, 793, 814, 843, 1107, 1115, 1117, 1118 of `publication/2026-12/TECHNICAL_REPORT.md`), the held r31 header note, and `research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md:53` consistent with the merged seven-cell B6d certificate state? Does a fresh recorded search find further contradicting lines? Which existing checkers would change outcome if the proposals were applied?

**Seven-cell state (MODEL_ASSUMPTION, procedural; taken from the §1 records as recorded).** P1, S1, S2, S3, S4, C1 and C2 have BOUND-BELOW-MARGIN certificates under their per-cell premises; S1 and C2 are additionally conditional on the inherited, uncertified `1e-10` force-evaluation allowance; the stage-3 tolerance-proxy check (iv) is not available for C2; C3 (`G_h16`, R0=36, origin, X2) is NOT-CERTIFIED (fail-closed reproduction rule), so its committed HOLDS verdict is neither confirmed nor contradicted; every other B6d solve is not bounded; the origin X2 BOUND-HOLDS aggregate (`stage2/verdict.csv:117`) is not covered (2/12). Scope (N3): algebraic plus floating-point evaluation error of these finite-grid discrete σ systems only.

**Success.** (S1) every target has exactly one disposition; (S2) every RESTATED row carries the pre-task line SHA-256, exact old substring, exact replacement and its source records; (S3) every restated proposal passes the successor check (§4) on a scratch-applied copy; (S4) every negative control (§5) is rejected with its intended rule firing and every benign control passes; two checker runs are byte-identical; (S5) existing-checker outcomes before/after are recorded (§6); (S6) all seven drafts byte-identical at start and end; (S7) the three repository checks pass on a scratch copy; (S8) the ratio re-check reproduces the committed ratios.

**Failure.** Any of: an in-tree draft/register/earlier-checker edit; a proposal that calls C3 certified, generalises a certificate beyond the seven cells, drops the S1 or C2 allowance condition, or makes a discretisation, box, continuum, joint-limit, physical or foundational claim; a negative control that passes or fires only an unintended rule; a benign control rejected; two checker runs differ; a repository check fails; any solver/certificate/bound computation run. A failure is reported as such, not repaired by changing a rule after the fact without a disclosed, hashed amendment.

## 1. Source records

Certificate wording rests only on these files, whose SHA-256 values are recorded in `data/lab/d2_r33p_b6d7cell-t1226-c7633b/sources_sha256.txt` (written before this seal; its own SHA-256 is given in `PREREG.sha256.txt`):
- `data/lab/b6d/alg_bound-t1224-4a0c60/bounds.csv` (P1), `alg_bound_s2-t1225-03ddfb/bounds.csv` (S2, S4), `alg_bound_s3-t1225-91c627/bounds.csv` (S3), `alg_bound_s4b-t1225-a6a97b/bounds.csv` (S1), `alg_bound_s5a-t1226-4862d7/bounds.csv` (C1, C2), `alg_bound_s5b-t1226-994c1b/bounds.csv` (C3), `alg_bound_synthesis-t1225-35a8c1/recheck.csv`;
- the seven `REPORT.md` files under `research/track-b/B6d-two-body-solver-control/alg-bound-*-{4a0c60,03ddfb,91c627,a6a97b,4862d7,994c1b,35a8c1}/`;
- `data/lab/b6d/stage2/verdict.csv`, `data/lab/b6d/stage2b/verdict.csv` (row addresses only);
- starting-point records: `sim/lab/d2_r31_b6dalg-t1226-cf809a/edits.py`, `data/lab/d2_r31_b6dalg-t1226-cf809a/{dispositions.csv,pretask_lines.json}`, `research/track-d/D2-r32-b6ds5-t1226-dac83d/REPORT.md`, `data/lab/d2_r32_b6ds5-t1226-dac83d/ratio_recheck.csv`;
- the checkers whose outcome is recorded: `sim/lab/d2_report/foundfix-t1224-90a972/line_diff.py`, `sim/lab/d2_r31_b6dalg-t1226-cf809a/check_r31.py`, `sim/lab/d2_r32_b6ds5-t1226-dac83d/check_r32.py`.

**Wording source rule.** The seven-cell sentence block of every proposal is the verbatim segment of the already-merged `TECHNICAL_REPORT.md:378` that begins "Finite-grid algebraic-error certificates exist for seven cells only" and ends "stays UNDECIDED (B6D-31)." (applied and checked by r32 from the same records). Line-specific connective text may add only: cell names and grid/R0/condition descriptors already in that block, the r31 P1/S1 excess clause and the r31 test-(a) L7 clause (from the synthesis REPORT L7), and the words "partly answered", "open for", "not bounded". No new numeral outside code spans, no decimal outside code spans, no tag or label change.

## 2. Target-finding rule

Targets are fixed as:
1. **T-R31:** the twelve report lines listed in §0, located by content: the current line must equal the r31 pre-edit line recorded in `data/lab/d2_r31_b6dalg-t1226-cf809a/pretask_lines.json` (SHA-256 compared), and the r31 old substring must occur exactly once;
2. **T-HDR:** the r31 header note (`HEADER_NOTE` in r31 `edits.py`; designed to be appended to report line 20). It is a held proposal, not draft text; its restatement is a new header note to append to line 20 (line 20 located by its current SHA-256);
3. **T-S2:** `SECTION2_DRAFT.md:53`, located by content (the line beginning `| B6d stopping rule |`, SHA-256 recorded at generation);
4. **T-FRESH:** one recorded search (`sim/lab/d2_r33p_b6d7cell-t1226-c7633b/search.py`) over six documents: the technical report, the claims register, the popular article, and the Section 1, 2 and 9 drafts. (The task text says "five documents" but lists six; all six are searched. `REFERENCES.md` is hashed but not searched.) Patterns, case-insensitive, line by line:
   - F1 `algebraic[- ](solver )?(σ |\$\\sigma\$ )?error`
   - F2 `not bounded|unbounded|no (rigorous )?(algebraic[- ]error )?bound`
   - F3 `MODERATE`
   - F4 `\bfive\b[^.;|]{0,40}\b(cert|cells?\b|finite-grid)`
   - F5 `not controlled`
   - F6 `NOT-CERTIFIED|uncertified`
   - F7 `\bC3\b|G_h16`?,? (at )?`?R0=36`
   - F8 `"?[Cc]onverged"? (means|is|there is) (only )?(that|a stopping)`

**Classification of fresh-search hits (fixed rule).** A hit line is CONTRADICTING if, in text that is not already the seven-cell statement, it (a) states without a seven-cell exception that the algebraic error of B6d converged σ-solves is not bounded / unbounded / has no bound / is not controlled / is open; or (b) states the five-cell certificate state or that three MODERATE cells are uncertified as current; or (c) calls C3 certified or its verdict confirmed/contradicted. Lines about B6c capped solves, other studies (B4k, B4s, C1a, …), stopping-tolerance proxies, discretisation/box error only, or the seven-cell state are NOT-CONTRADICTING. Register lines inside the r22 block are CONTRADICTING under (b) as text but are qualified by the r23 notes that follow them in the same file (r32 Q23).

**Dispositions.** Each target gets exactly one of:
- **RESTATED**: a proposal with exact pre-task line SHA-256, exact old substring, exact replacement and source records. Used for T-R31, T-HDR, T-S2, and for CONTRADICTING fresh hits in the technical report or the Section 1/2/9 drafts;
- **NO-CHANGE-NEEDED**: the line is already consistent, or (register only) the line is already qualified by an appended r22/r23 per-entry note that names it;
- **OUT-OF-SCOPE**: CONTRADICTING lines in the claims register or the popular article that are not qualified by an appended note (this task writes no register or article proposal; recorded for a follow-up).

T-R31 lines 440 … 1118, T-HDR and T-S2 cannot receive OUT-OF-SCOPE. The target list is fixed by this rule; any change after outcomes are seen is a disclosed, hashed amendment.

## 3. Proposal application model

`proposals.py` holds each proposal as data `(file, line, pre_line_sha256, old, new)` and an `apply(root)` that, per proposal, asserts that the line SHA-256 matches, that `old` occurs exactly once, replaces it, and asserts the result is one line. The header note is appended to line 20. It writes only under a root given on the command line, which must be inside `$LAB_SCRATCH`.

## 4. Successor check (`check_r33p.py`), rules on the scratch-applied copy

- **Q1 (integrity):** for each changed file the line count is unchanged and the only differing lines are the declared target lines; every declared target line differs from its pre-task text.
- **Q2 (seven-cell content):** each restated line (and the header note) contains: `P1`, `S1`, `S2`, `S3`, `S4`, `C1 (`, `C2 (`, `BOUND-BELOW-MARGIN`, `NOT-CERTIFIED`, `neither confirmed nor contradicted`, `not bounded`, `stays not covered`, `2/12`, `no bound on discretisation, box, continuum or joint-limit error`, `UNDECIDED (B6D-31)`. Header note: the state may be stated by reference, but must contain `C3`, `NOT-CERTIFIED`, `BOUND-BELOW-MARGIN`, `not bounded`, the S1 and C2 allowance, and the aggregate clause.
- **Q3 (C3 not certified):** in every top-level clause (split at `.`/`;` outside brackets, code spans and math), an un-negated "certified/certifies/covered/bounded" attributed to C3 (nearest cell mention before it, else after it) or in a C3 clause with an inclusive marker ("so is", "as well", "also", "both", "all three", "each of the three") is rejected; "confirmed", "refuted", "contradicted" applied to the C3 verdict without "neither … nor" is rejected.
- **Q4 (no generalisation):** reject "eight cells", "all (B6d )?(cells|solves)", "every (other )?(B6d )?solve[^.;]*\b(is|are) bounded", certificate IDs outside {P1, S1–S4, C1, C2, C3}, and "for every other B6d solve" not followed by "not bounded" in the same clause.
- **Q5 (no limit, physical or foundational claim):** reject an un-negated "bound(s|ed) (on )?(the )?(discretisation|discretization|box|continuum|joint-limit)", "(continuum|joint) limit (is|holds|is decided|is bounded)", "physical", "Dynamic-Space", "hypothesis" in new text.
- **Q6 (allowance conditions):** S1 phrase "A4, the uncertified `1e-10` F allowance" and C2 phrase "for C2 also the inherited uncertified `1e-10` F allowance" and "tolerance-proxy check not available" present in every line that carries the seven-cell block; the header note must name both conditions.
- **Q7 (aggregate):** reject "aggregate" with "covered" not preceded by "not" in the same clause; require "stays not covered".
- **Q8 (tags and labels):** the multiset of `[reg: …]`/`[unreg: …]` tags and `**[LABEL]**` markers on each target line is unchanged.
- **Q9 (wrong line):** each proposal's recorded pre-line SHA-256 equals the SHA-256 of the pre-task line at its declared number; applying a proposal to another line must be refused by `apply` or detected by Q1.
- **Q10 (in-tree drafts):** the seven in-tree drafts equal their start SHA-256 (`drafts_sha256_before_after.txt`).
- **Q11 (informational, r31 constraint):** report whether any clause of any proposal contains "certified" (r31 POSCERT) together with `G_r80`, or `G_h16|G_ref` with `R0=36` without `MODERATE`. Recorded as COMPLY / NOT-COMPLY; not a pass condition.

## 5. Controls (`run_controls.py`), each on a fresh scratch-applied copy

Negative (must be rejected, intended rule must fire): N1a "C3 … is certified" sentence added (Q3); N1b C3 called certified inside its parenthesis (Q3); N1c "C2 is certified and so is C3" (Q3); N1d C3 verdict "confirmed" (Q3); N2a "eight cells" (Q4); N2b "every other B6d solve is bounded" (Q4); N2c certificate ID C4 added (Q4); N3a "bounds the discretisation error" (Q5); N3b "the continuum limit holds" (Q5); N3c "bounds on the joint-limit error" (Q5); N4a C2 allowance clause removed (Q6); N4b S1 allowance clause removed (Q6); N5 "the origin X2 aggregate is covered" (Q7); N6 a proposal applied to the wrong line (Q9 or Q1); N7 a register tag removed (Q8); N8 a non-target line changed (Q1). Benign (must pass): B1 unmodified application; B2 "C3 stays NOT-CERTIFIED and uncovered" appended to one line; B3 "C1 and C2 are certified, and C3 is NOT-CERTIFIED" appended to one line.

The checker is run twice into two logs that must be byte-identical.

## 6. Existing-checker impact (`existing_checkers.py`)

On a scratch copy of the unmodified tree (before) and on a scratch-applied copy (after), each with its own unmodified checker files and cwd = copy root, run: r30 `line_diff.py`; r31 `check_r31.py --root .`; r31 `check_r31.py --root . --pretask`; r32 `check_r32.py --root .`. Record exit codes and problem lists normalised by replacing the copy root path with `ROOT`. If time permits, the r32 30-invocation runner `sim/lab/d2_r32_b6ds5-t1226-dac83d/existing_checkers.py` is also run on both copies and summarised (informational). No checker is modified, superseded or retired; supersession of r30 `line_diff.py` is an owner matter (OD-016).

## 7. Ratio re-check

Exact rational B_tot/margin from the committed bounds.csv strings for the seven certified cells, compared with `recheck.csv` (P1, S1–S4, %.6g) and the stage-5a printed ratios as recorded in the r32 `ratio_recheck.csv` (C1 0.118259, C2 0.0956433); C3 row must be NOT-CERTIFIED with empty numeric fields. Only arithmetic on committed strings; no bound computation.

## 8. Repository checks

`make verify`, `make replay-check`, `make stage0-verify` on a scratch copy of the final tree; only summary lines recorded.

## 9. Disclosure before seal

Before writing this PREREG the author read the current text of all fourteen target locations (report lines 20, 378 and the twelve T-R31 lines; SECTION2_DRAFT.md lines 50–56), the r31 `edits.py`, and the r31/r32 checker rule sources. No fresh search had been run. The author already knows that line 378 states the seven-cell state (it is used as the wording source, §1) and that SECTION2_DRAFT.md:53 is pinned by the r31 checker's FROZEN list.
