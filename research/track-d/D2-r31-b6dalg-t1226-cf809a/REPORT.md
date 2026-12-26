# D2 r31 + D1 r22 (task t1226-cf809a): correction-only application of the B6d algebraic-error wording inventory — revision 1

**Nature.** This is a text and provenance correction. There were no solver runs and no certificate computations, and no Status, Kind, Reviews or label cell changed. Author: Claude (research-author role). The task is UNREVIEWED until its cross-provider review.

**Preregistration.**
- `PREREG.md`: SHA-256 `89b0035e…988d`, sealed 2026-12-26T07:13:52Z; unchanged.
- `PREREG_R1_ADDENDUM.md`: SHA-256 `fe2cf6cd…a9e2`, sealed 2026-12-26T07:44:47Z, before the revision-1 change to the drafts. It narrows what is applied and relaxes no rule.

**Locations.** Data: `data/lab/d2_r31_b6dalg-t1226-cf809a/`. Code and exact commands: `sim/lab/d2_r31_b6dalg-t1226-cf809a/README.md`.

**Revision 1** addresses the cross-provider review (verdict *revise*, findings F1–F3); see §6.

## 1. Question, success and failure conditions (restated from PREREG §0 before any edit)

**Question.** Inventory t1225-35a8c1 proposes corrections to 24 lines. Can they be applied so that each line says exactly what the five merged certificates P1, S1, S2, S3 and S4 establish, under their per-cell premises, and nothing more? The 356 uncertified cells (including the three MODERATE ones) and the R0=24 joint limit (UNDECIDED) must stay as they are, and no status may change.

**Success.** PREREG §0 (a)–(h), plus the addendum's pass conditions.

**Failure.** The task failure criteria. One of them is "a previously passing checker that newly fails". The round-0 patch triggered it, and revision 1 removes it (§6).

## 2. Result (revision 1)

**Dispositions** (`dispositions.csv`):

| Disposition | Count | Lines |
|---|---|---|
| APPLIED-MODIFIED | 12 | report line 378; the 11 register targets 323, 669, 671, 699, 703, 711, 985, 986, 1088, 1123, 1125, each via one r22 row |
| DEFERRED-CHECKER-CONFLICT | 12 | report lines 440, 445, 477, 682, 683, 793, 814, 843, 1107, 1115, 1117, 1118 |
| CHALLENGED | 0 | — |

- **No proposal is CHALLENGED.** Every primary record agreed with the synthesis on cell, value, threshold, margin and certificate source row (L4).
- **The r31 report header note is DEFERRED-CHECKER-CONFLICT.** No header location exists that keeps the frozen r30 line-diff checker passing (§6).
- **The technical report is changed on line 378 only.** It keeps 1154 lines (`line_diff.txt`: changed lines `378`, `LINE_DIFF_R31: PASS`). The rebuilt pre-edit SHA-256 matches `a0c90edd…`. The twelve deferred lines and header line 20 are byte-identical; `check_r31.py` rule C1/C8' enforces this.
- **The twelve deferred report lines still carry the superseded or unqualified wording.** Examples: "no rigorous algebraic-error bound exists" (440); "can be distinguished from algebraic solver error" (683). This is a known, disclosed defect of the draft. It cannot be corrected under the frozen r30 checker without an owner decision (§7). The D1 r22 revision note in the register names all twelve lines and states that the r22 notes are the authoritative qualification.
- **Register.** The first 1484 lines are byte-identical (`REGISTER_PREFIX: PASS`). The appended section "Per-entry notes, r22: B6d algebraic-error certificates (qualifications of existing entries)" has 11 rows, followed by the D1 r22 revision note; only the revision note's last paragraph differs from round 0, to disclose the deferral. All 297 entry rows keep identical Kind, Status and Reviews/label cells (`status_cells_before_after.csv`).
- **Unchanged files.** The popular article, `README.md`, `REFERENCES.md` and the three standalone section drafts are byte-identical (`drafts_sha256_before_after.txt`). The 17 STILL-CORRECT lines are unchanged.

## 3. Classification ledger

| # | Statement | Class | Evidence / premises | Scope |
|---|---|---|---|---|
| L1 | The certificate mathematics, the per-cell premises and the sealed verdicts are taken as recorded and are not re-derived. The premises are: synthesis REPORT §5a; stage-4b REPORT A3–A6; stage-1 REPORT §3 premises 1–4. The records are t1224-4a0c60, t1225-03ddfb, t1225-91c627, t1225-e152b2/t1225-a6a97b and t1225-35a8c1. | MODEL_ASSUMPTION (inherited, task assumption) | TASK.json | all statements below |
| L2 | The independent exact-rational re-check passes for all five cells. B_tot/margin (certificate margin) is 0.391575 (P1), 0.321822 (S1), 0.033624 (S2), 0.039209 (S3) and 0.069249 (S4). These equal the synthesis `recheck.csv` to 6 decimals. Each enclosure lies strictly on the verdict side of its threshold and contains the committed value. | NUMERICAL_OBSERVATION | `python3 -I sim/lab/d2_r31_b6dalg-t1226-cf809a/ratio_recheck.py --out data/lab/d2_r31_b6dalg-t1226-cf809a/ratio_recheck.csv` → `RATIO_RECHECK: PASS (5/5 cells)` (re-run in revision 1) | five finite-grid cells |
| L3 | The S1–S4 certificates take their margins from the unrounded $\hat X$. Agreement with the margin from the printed $\hat X$ is accepted within print precision (1e-11 pp). | NUMERICAL_OBSERVATION | `ratio_recheck.csv` column `checks_failed` = none | S1–S4 margin columns |
| L4 | Primary re-check for each line, in `dispositions.csv`. P1 is `stage2b/verdict.csv:28` (1.9015 vs 1.9, EXCEEDED). S1 is `:34` (1.9263 vs 1.9, EXCEEDED). S2/S3/S4 are `stage2/verdict.csv:110`, `:123`, `:195`. Test (a) is `stage2/verdict.csv:204` with `stage2/ladder.csv` lines 43, 58, 59. The MODERATE cells, uncertified, are `stage2/verdict.csv:107`, `:113` and `stage2b/verdict.csv:37`. | NUMERICAL_OBSERVATION | committed CSV rows; `evidence.py` | listed rows |
| L5 | On the two finite-grid R0=24 two-centre excess cells (`G_ref`, `G_h16`), the certified algebraic plus evaluation error bound is below the excess. So on those grids the exceedance is not an artefact of algebraic or evaluation error. | DERIVATION | premises: L1, L2; synthesis L4, L15 | two finite-grid cells; not the joint limit |
| L6 | The converged side of the G_r52/R0=36/origin test (a) row is covered only through synthesis derivation L7. The row stays UNCERTIFIED, and its capped PASS side is unbounded. | DERIVATION (inherited) | synthesis REPORT L7 premises (a)–(d) | converged side of `stage2/verdict.csv:204` |
| L7 | It is unknown whether the algebraic error of the three MODERATE uncertified cells is below their margins. The cells are `G_h16` and `G_ref` at R0=36 origin X2, and `G_r80` at R0=24 two-centre X3. | OPEN_QUESTION | synthesis L8, L9 | those cells |
| L8 | The algebraic error of the joint-limit inputs is not propagated. The R0=24 joint limit stays UNDECIDED (B6D-31). | OPEN_QUESTION | synthesis L11 | stage 2d |
| L9 | `check_r31.py` passes on the after-text and reproduces 24/24 targets on the rebuilt pre-edit text. It rejects 15/15 negative controls: K1–K12, with K1, K2, K3, K7 and K9 re-targeted to line 378 or the r22 rows, plus K13 (a deferred line edited), K14 (the header note appended) and K15 (the deferral disclosure removed). | NUMERICAL_OBSERVATION | `checker.log` (commands in README) | lexical/structural checks only (§7) |
| L10 | Per-edit isolation on the pre-edit copy: EDIT 378 NO-CONFLICT; EDIT register NO-CONFLICT; EDIT 440 … 1118 and EDIT header CONFLICT. In every CONFLICT case the cause is the exit-code change of `foundfix-t1224-90a972/line_diff.py`. No other checker gained a normalised problem. | NUMERICAL_OBSERVATION | `python3 -I sim/lab/d2_r31_b6dalg-t1226-cf809a/isolate_edits.py $S/before $S/trial --log data/lab/d2_r31_b6dalg-t1226-cf809a/isolate_edits.log` | committed checkers at this snapshot |
| L11 | Actual failure of a deferred edit. With only line 440 edited, the unmodified r30 `line_diff.py` prints `ERROR: rebuilt pre-task text does not match the recorded SHA-256` and `LINE_DIFF: FAIL` (exit 1). On the revision-1 after-text it prints `LINE_DIFF: PASS` (exit 0), with changed lines exactly its own 16 r30 lines. | NUMERICAL_OBSERVATION | `sh sim/lab/d2_r31_b6dalg-t1226-cf809a/historical_checks.sh $S/before $S/after $S/trial > data/lab/d2_r31_b6dalg-t1226-cf809a/historical_checks.txt` | r30 checker |
| L12 | 27 committed checkers were invoked unmodified on full before- and after-copies. 25 executed: all 25 keep their exit code and an identical normalised problem list, including both PASSing line-diff checkers. 22 of the 25 also have byte-identical raw problem lines. The 2 invocations of `check_r24.py` and `check_r25.py` are NOT-EXECUTED in both states (argparse exit 2, no validation performed); see L13. | NUMERICAL_OBSERVATION | `existing_checkers_before_after.log` (`SUMMARY: 25 of 25 executed checkers SAME (normalised); 22 of 25 with byte-identical raw problem lists; 2 invocations NOT-EXECUTED`) | committed checkers at this snapshot |
| L13 | Raw differences, listed verbatim in `existing_checkers_before_after.log`. (i) `check_section3_b4k.py`: the embedded reconstructed whole-text digest changes; the rule (S) and message are otherwise the same. (ii) `r19_b4s_s4/check_r19.py`: the register line total in the message changes from 1479 to 1501; same rule and pinned lines. (iii) `check_section4_force_r6.py` NT6, force line 40, token `10`: the parenthetical list of IDs named in the unit changes from `B6C-05,B6D-09,B6D-27` to `B6C-05,B6D-09,B6D-27,B6D-31`. This is because line 378 now cites B6D-31 for the UNDECIDED joint limit, which the task requires. The flagged token, location and rule are unchanged, and the failure is pre-existing. (i) and (iii) come from the line-378 edit, (ii) from the register block (L10 raw-only lines). | NUMERICAL_OBSERVATION | as L12 and L10 | three failing-before checkers |
| L14 | Historical bases for `check_r24.py` and `check_r25.py` cannot be rebuilt from the current drafts. In both states, `recon_base_register.py` prints `no match` and `recon_bases_r25.py` exits 1 ("edited register does not contain the U-RN/U-PE units"). The exact bases are not held by any file in this snapshot. | NUMERICAL_OBSERVATION | `historical_checks.txt` | r24/r25 checkers |
| L15 | Release-inventory tag audit (t1222-61f333 method, `inventory.py` unmodified): 0 Kind/Status tag mismatches before and after. | NUMERICAL_OBSERVATION | `tag_audit.log`; re-run in revision 1 on `$S/before` and `$S/after`, 0 data rows in both `tag_mismatches.csv` | report, article, section drafts |

## 4. Per-line dispositions (summary; full rows in `dispositions.csv`)

**APPLIED-MODIFIED (12).** Line 378 is the round-0 text, unchanged. The 11 register r22 rows are also the round-0 text. Common modifications of the synthesis proposals:
- (m1) The three MODERATE uncertified cells are named.
- (m2) Report wording adds no new numeral outside code spans and no new decimal. The frozen number-tracing rules otherwise gain problems: a scratch trial in round 0 raised check_section4_force_r6 from 66 to 195 failures.
- (m3) "Answered" becomes "partly answered". B6D-11, B6D-20 and B6D-28 stay OPEN_QUESTION.

**DEFERRED-CHECKER-CONFLICT (12 report lines).** Each line's proposed text is kept as data in `edits.py` `TR_EDITS` and in the `reason_for_modification` column, marked "NOT APPLIED". The conflict basis is recorded per line in the `conflict_check` column. Each line is outside the `ALLOWED` set {45, 60, 61, 79, 166, 167, 195, 200, 375–379, 461–463} of the passing r30 `line_diff.py`. That checker rebuilds the pre-r30 text by substituting only those lines, then requires its recorded SHA-256. Any other changed line makes the rebuild fail (L11).

The 11 register lines are not edited. Each is qualified by one r22 row that names the line.

## 5. Model-assumptions register (neutrality standard §3) — assessed model: B6d M-FLS two-body σ solves (inherited, not modified)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Two-field M-FLS (σ, ψ) model | `IMPOSED` (inherited) | neutrality standard §4.1 |
| Mathematical model | Constrained adiabatic in-phase S1+S1 superposition, only σ relaxed; scored ratios X1, X2, X3 | `IMPOSED` | synthesis REPORT §5 |
| Discretization | Finite grids G_ref, G_h32, G_h16, G_r80, G_r52 | `COMPUTATIONAL`; no certificate bounds discretisation error | stage 2/2b records |
| Regulator / cutoff | Finite box (L_ρ, L_z) | `COMPUTATIONAL`; box error not bounded | synthesis L2 |
| Boundary conditions | Origin-centred Robin or two-centre exterior rows; neither selected (B6D-19) | `COMPUTATIONAL` | stage 2b/2c/2d |
| Other numerical choices | SOR stopping rule 1e-11 ("converged" is a stopping rule). Certificates are per cell: S1 rests on A3–A6, where A4 is the uncertified 1e-10 F allowance and A5 is the inferred G_h16 tool equivalence. P1, S2, S3 and S4 rest on the stage-1 §3 premises 1–4 | `COMPUTATIONAL` + CONDITIONAL_CONSTRUCTION | stage-4b REPORT:76–79; stage-1 REPORT §3 |
| Excitation ladder X0–X5 | Not assessed (bookkeeping task) | NOT APPLICABLE | — |
| Geometric facets | Not assessed | NOT APPLICABLE | — |
| Result type | Text correction against conditional constructions (certificate coverage); no existence, stability or formation result | | |
| Scope sentence (N3) | "Every corrected statement concerns only the five committed finite-grid discrete σ systems P1, S1–S4 of the B6d M-FLS constrained adiabatic in-phase S1+S1 configuration, under their per-cell premises, and only algebraic plus floating-point evaluation error. Nothing bears on discretisation, box, continuum or joint-limit error, on uncertified cells, on other models, or on the foundational Dynamic-Space Hypothesis." | | |

## 6. Review findings (revision 1) and deviations

**F1 (major): accepted and fixed.**
- What happened: round 0 applied all 13 report edits and the header note. That made the passing `foundfix-t1224-90a972/line_diff.py` fail. This is a task failure criterion, and the task rule requires deferral.
- Fix: revision 1 restores the twelve conflicting lines and header line 20 byte-exactly from `pretask_lines.json` and records them as DEFERRED-CHECKER-CONFLICT.
- Result: `line_diff.py` now passes before and after (L11, L12).
- The round-0 "chain verification" argument is withdrawn as a substitute for after-text passing.

**F2 (major): accepted.**
- Round 0 claimed that every report edit conflicts. That claim was wrong: line 378 is in the r30 `ALLOWED` set and gives NO-CONFLICT, and so does the register block (L10).
- The per-edit isolation results are now durable (`isolate_edits.log`). The actual digest failure is recorded (L11).
- `isolate_edits.py` was adjusted so that its verdict uses normalised lists only. In the first revision-1 run, the newly written raw dump files were mis-read as normalised lists and gave a spurious CONFLICT for 378 and the register; that run was discarded and re-run.

**F3 (minor): accepted.**
- `compare_checkers.py` now reports the r24/r25 invocations as NOT-EXECUTED and counts them outside the executed validations.
- It keeps raw problem lines next to the normalised ones (`*.raw.txt` dumps) and prints every raw difference.
- Their historical base inputs were sought with their own committed reconstruction scripts and cannot be rebuilt (L14), so no validation by them is claimed in either state.
- The one raw difference that comes from report wording, the NT6 ID list, is disclosed in L13(iii). I judge it the same problem (same rule, location and token). It is listed as a raw difference, not hidden by normalisation.

**Deviations.**
- **D1.** Normalised comparison: embedded digests, line totals and NT6 named-ID lists are masked; the raw lists are reported alongside (L13).
- **D2.** `isolate_edits.py` and the numeral-free wording were not pre-registered in `PREREG.md`. Their round-0 trial use is disclosed.
- **D3.** Required tokens are matched case-insensitively. Additional clause checks are stricter than the sealed ones.
- **D4.** `check_r31.py` C8 (header note present) is replaced by C8' (line 20 unchanged), and C9 (deferral disclosed) is added. Both are declared in `PREREG_R1_ADDENDUM.md` before the revision edit.
- **D5.** The D1 r22 revision note's final paragraph was reworded to disclose the deferral. It is the only change to the register block relative to round 0.

## 7. Limitations and open questions

- **OPEN_QUESTION, owner decision.** Should the frozen r30 `line_diff.py` be superseded, for example by a successor check that chains through `pretask_lines.json`, so that the twelve deferred report corrections and the r31 header note can be applied? Until then the technical report contradicts the merged certificates at lines 440, 445, 477, 683, 793 and 1117 (the excess sentences). It also lacks the five-cell qualification at lines 682, 814, 843, 1107, 1115 and 1118. The proposed texts are ready in `edits.py`.
- The wording checks are lexical and structural; the cross-provider review is the semantic check.
- OPEN_QUESTION: the MODERATE cells (L7) and the joint-limit inputs (L8).
- **Follow-ups, not edited here.**
  - `research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md:53` needs the same five-cell qualification.
  - The popular article has no line needing change (synthesis: POPU 65 STILL-CORRECT).
- The certificate records are not register entries. Their review state is reported only as the committed records state it: each has an accepting model review.

## 8. Integrity

- **PREREG seals.** Both were re-checked at the end and are unchanged: `PREREG.md` → `89b0035ed745681442f9f04b1a7a4fb65a5fed28331c471d28e413b4b842988d`; `PREREG_R1_ADDENDUM.md` → `fe2cf6cdef2ff9a5c8f9a85bcf13e52134f811c43ed05809d8dc3956ac07a9e2`.
- **Checkers and verification code.** No committed checker, baseline JSON or verification script was edited; the script SHA-256 prefixes are identical before and after. Checkers that write logs were run only inside scratch copies.
- **Repository checks.** Run on a scratch copy of the revision-1 tree; summary lines only:
  - make verify: 30 passed, 0 failed.
  - make replay-check: exit 0, 82 passed, with its negative control rejected.
  - stage0-verify: VERIFIED OK, both optimization levels.

  Source: `repo_checks.txt`.
