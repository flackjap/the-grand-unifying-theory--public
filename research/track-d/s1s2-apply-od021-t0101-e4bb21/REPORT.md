# REPORT — correction-only edits to the Section 1/2 drafts under OD-021 B and the OD-020 rule (task t0101-e4bb21)

- **Author:** Claude (research-author role). **Date:** 2027-01-01. **Track:** D.
- **Review label:** the applied text is to be labelled **same-provider reviewed** once the fresh-session Claude review of this task accepts it. Until then it is UNREVIEWED. This rests on a procedural MODEL_ASSUMPTION from the task file: OD-021 B is covered by OD-020 C; OD-020 rule (5) requires cross-provider review only for register cells and Sections 3, 4 and 7; and OD-009 C gives other sections same-provider labels.
- **Pre-registration:** `PREREG.md`, SHA-256 `0ceef2dff3cb8987fcfcffc288b4a64d999b3159bc76d53c687c5092d99ddba2` (`PREREG.sha256.txt`). It was sealed before any draft edit, and `apply_edits.py` refuses to run unless the seal holds and every adopted line is verbatim in it.
- **Reproduce everything:** `sh sim/lab/s1s2_apply_od021-t0101-e4bb21/run_all.sh` (exit 0, `RUN_ALL: OK`). A second run leaves `data/lab/s1s2_apply_od021-t0101-e4bb21/` byte-identical (`diff -r`). On an already edited tree it rebuilds the hash-verified pre-edit snapshot from `edited_lines.json` and re-verifies; it does not edit again.
- **N3 scope:** this task corrects the editing and provenance of two drafts. It says nothing about any model class, any result, or the foundational Dynamic-Space Hypothesis. No physics question is involved.

## 1. Question, success and failure conditions

These were fixed in `PREREG.md` §1 before the edit and are restated, not changed, here.

**Question.** Can the live Section 1/2 draft defects found by t1229-7a8fb1 be corrected with that record's proposed wording, checked against the live report and register, so that the unmodified `check_s1s2_current.py` passes with no other change and nothing widened?

**Success** requires all of these:
- the current-state checker goes from FAIL to PASS;
- the evidence verification passes;
- the successor check passes;
- all negative controls fail and the positive controls pass;
- the historical checkers stay byte-identical and their results are recorded on the pre-edit snapshot;
- the item-1 findings table is produced, and none of its units is edited.

**Failure** is any of these:
- a precondition fails;
- any byte changes outside the listed lines and notes;
- any label, tag, status, verdict, threshold or scope changes;
- any checker or committed record is modified;
- any of the success checks above does not hold.

## 2. Preconditions (re-verified before editing)

| # | Statement | Kind | Evidence |
|---|---|---|---|
| P1 | The drafts hash to `629303e2…` (S1) and `d799f099…` (S2), equal to the planning snapshot and to t1229-7a8fb1 | NUMERICAL_OBSERVATION | `shasum -a 256` on both drafts; also `PRE_SNAPSHOT` lines in `check_s1s2_current_before.txt` |
| P2 | Before the edit the unmodified checker fails exactly on `FAIL [Q1] S1:46` and `FAIL [Q2] S2:71`, with `RESULT: FAIL (2; rules Q1,Q2)` | NUMERICAL_OBSERVATION | `python3 -I sim/lab/d2_report/s1s2fix-t1224-14e4f8/check_s1s2_current.py`; `data/lab/s1s2_apply_od021-t0101-e4bb21/check_s1s2_current_before.txt` |
| P3 | The six target lines carry the full-line SHA-256 prefixes that t1229-7a8fb1 records (`0698ba52`, `e7fcd0f3`, `8bb7164f`, `b4595fa1`, `5d404fef`); S2:72 is `55cfb59f` | NUMERICAL_OBSERVATION | `apply_edits.py` aborts on mismatch; `line_sha_table.csv` |
| P4 | Report lines 79 and 375–377 are not among the 20 lines changed by t0101-a1f6e1 | NUMERICAL_OBSERVATION | `data/lab/tr_apply_item1-t0101-a1f6e1/pre_post_sha256.txt` (`changed_lines_pre_vs_disk`); `item1_cited_units.py` checks every live changed line against its `new_line_sha256` |

All four preconditions held, so the edit went ahead.

## 3. What was changed

- **[NUMERICAL_OBSERVATION]** Exactly six lines were edited, and one dated editorial correction-note line was appended to each draft, directly after the r29 note. The edited lines are `SECTION1_DRAFT.md:46` and `SECTION2_DRAFT.md:69`, `:70`, `:71`, `:72` and `:73`. The resulting hashes are:

  | Draft | Before | After | Lines before → after |
  |---|---|---|---|
  | S1 | `629303e2…` | `ae3f05848215627c31565a3356fe5e8e39588db68a3bbe3584e45474e2fc11d0` | 90 → 91 |
  | S2 | `d799f099…` | `0d364e83e8afa9bf6939ed3930a0f9c9342d983194c265693ab0937ce2c64cbe` | 97 → 98 |

  The old and new SHA-256 of every edited line are in `data/lab/s1s2_apply_od021-t0101-e4bb21/line_sha_table.csv`, and the old and new text in `edited_lines.json`. Command: `run_all.sh`.
- **[DERIVATION]** Each edit traces to t1229-7a8fb1 REPORT.md. Premises: that record's §§3.1–3.5 and §4 item 2, plus the live sources.

| Unit | t1229-7a8fb1 verdict | Source of the wording | What the new line does |
|---|---|---|---|
| S1-L46 | DEFECT-PERSISTS, NEEDS-REWORDING | §3.1, **variant A** (existing tags kept) | Re-quotes report line 79 verbatim: "Binding pre-registered B4s verdict INCONCLUSIVE … (unchanged)". It adds three verbatim quotations from the same line: the B4k finite-matrix count (15 INDEX-ZERO-PROVEN for exact-kernel target pairs only, 1 UNCERTIFIED), both minK readings with `OD-005` open, and "transfer to the continuum in no direction". |
| S2-L69 | DEFECT-ADDRESSED, STALE-OR-SUPERSEDED | §3.2 | Marks P103 as a historical pre-r30 conflict resolved by D2 r30. Quotes live report line 377 in full, including "B6d stages 2c and 2d run and compare both". Keeps the register 713 (B6D-30) quotation. |
| S2-L70 | DEFECT-ADDRESSED, ERROR-FOUND | §3.3 | P153 becomes historical. The false present-tense clause "$h=0.20$ is outside the §4.2 set" becomes "was outside the pre-r30 §4.2 set". Quotes the live line 375 addition. |
| S2-L71 | DEFECT-PERSISTS, ERROR-FOUND | §3.4 | P161 becomes historical. The stale quotation "Finite box …", which no longer exists in the report, is replaced by unquoted pre-r30 prose that is checked against the pre-r30 record. "Both outside the §4.2 sets" becomes "were outside the pre-r30 §4.2 sets". Quotes the live line 376 "stage-2c/2d ladder … up to $(96,120)$". |
| S2-L72 | not adjudicated by t1229 (named in its §4 item 2 as the lockstep dependant) | lockstep | The contradiction is recorded in PREREG §2. The consequence "the §4.2 register does not describe the stage-2d grids and conditions" is now stated as holding on the pre-r30 report only, and live lines 375 and 377 are quoted. The reading rule is kept: results are still read with their own register scope cells. The §4.5 and §7.2 pointer is kept verbatim. |
| S2-L73 | DEFECT-ADDRESSED, ERROR-FOUND | §3.5 | Only the §4.2 caption (line 369) still names `stage2b/`. This is now stated with a verbatim quotation of that caption. The rows at lines 375, 376 and 377 are quoted as covering `S125_H20` ($h=0.20$), B6c $L_\rho=40$ and both conditions in stages 2c and 2d. The four register citations (563, 705, 708, 710) are unchanged. |

- **[MODEL_ASSUMPTION] (procedural; editorial judgment, disclosed).** The S1-L46 variant choice.
  - Variant B (scope tag `B2, B4s, B4k and B1` plus a `[reg: B4K-12; …]` tag) would widen a scope tag and change the tag set. OD-020 rule (4) forbids the first. The success criteria of this task forbid the second, and the frozen `line_diff.py` D3 rule also protects the tag set.
  - So variant A was used. The B4k qualification is carried only as verbatim quotations of report line 79.
  - Consequence (a limitation): S1:46 now quotes B4k content that is registered as B4K-12 (NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER), but it does not carry that tag. Variant B remains available for a later pre-splice pass.
- **[MODEL_ASSUMPTION] (procedural; editorial judgment, disclosed).** The S2-L72 reading rule.
  - The old line said the stage-2d results "must be read with their own register scope cells, not with §4.2".
  - Live §4.2 now covers the stage-2c/2d grids and conditions, and §7.10 says §4.2 applies unchanged to the results it covers. So the "not with §4.2" clause is stated only for the pre-r30 report ("had to be read … not with §4.2").
  - The present-tense rule keeps the narrower requirement: "The stage-2d results are still read with their own register scope cells, and this unit widens none of them". No scope cell, verdict or status is changed.
  - A reviewer may judge that the present tense should also keep "not with §4.2 alone". That wording would also widen nothing.
- **[NUMERICAL_OBSERVATION]** No label, `[reg:]`, `[unreg:]` or `[scope:]` tag changed on any edited line. Evidence: `verify_evidence.py` rule E3 PASS, and the post-edit `line_diff.py` shows no D3 failure. Every `[reg:]` tag in both drafts still equals the live register Kind and Status (checker rule R, 45 tags; successor rule S6). Command: `run_all.sh`.

## 4. Verification results

All of these come from `sh sim/lab/s1s2_apply_od021-t0101-e4bb21/run_all.sh`; the outputs are in `data/lab/s1s2_apply_od021-t0101-e4bb21/`.

| # | Check | Result (summary line) | Kind |
|---|---|---|---|
| V1 | `check_s1s2_current.py`, unmodified, on the hash-verified pre-edit snapshot | `RESULT: FAIL (2; rules Q1,Q2)`, with `FAIL [Q1] S1:46` and `FAIL [Q2] S2:71` (`check_s1s2_current_before.txt`) | NUMERICAL_OBSERVATION |
| V2 | The same checker on the edited drafts | `RESULT: PASS`, exit 0; `COUNTS: Q1=48 Q2-loc=21 Q2-quote=21 Q2-id=6 B=2 R=45 RL=27 N2=4` (`check_s1s2_current_after.txt`) | NUMERICAL_OBSERVATION |
| V3 | `verify_evidence.py` (E1–E5) | `EVIDENCE: PASS (30 triples, 6 lines)` (`evidence.log`) | NUMERICAL_OBSERVATION |
| V4 | `successor_check.py` (S1–S7) | `SUCCESSOR_CHECK t0101-e4bb21 (2027-01-01): PASS (edited lines 6, notes 2)` (`successor_check.log`) | NUMERICAL_OBSERVATION |
| V5 | `run_controls.py` | `CONTROLS: OK (negative rejected 9/9; positive accepted 2/2)` (`controls.log`) | NUMERICAL_OBSERVATION |
| V6 | `item1_cited_units.py` | `ITEM1_CITED: PASS`; 20 changed lines, all live; 0 line-level hits; 7 section-level hits (`item1_cited_units.log`, `.csv`) | NUMERICAL_OBSERVATION |

What the checks cover:
- The E1/E2 evidence triples quote these sources:
  - live report lines 78, 79, 80, 369, 375, 376 and 377, and line 762 (the §7.10 premise that the old S2:72 already states);
  - live register lines 563, 705, 708, 710, 712 and 713;
  - the committed pre-r30 line record `data/lab/d2_report/foundfix-t1224-90a972/pretask_lines.json`, lines 375–377.
- Rule E4 found no all-caps token (status, verdict, ID) and no number in any new line that is absent from both the old line and its cited sources. In this mechanical sense, no changed clause states a status, count or verdict that its sources do not carry.

**Controls**, each run on scratch copies (`controls.log`):

| Control | Mutation | Result | Rules that fired |
|---|---|---|---|
| N1 | unlisted line S1:47 changed | rejected | S3, S7 |
| N2 | listed line S2:71 reverted to its old text | rejected | S4, S7 |
| N3 | extra appended line | rejected | S2, S5, S7 |
| N4a | status label of the B6D-29 tag changed in the draft | rejected | S4, S6, S7 |
| N4b | status of the B6D-30 row changed in a register copy | rejected | S6 |
| N5 | CRLF line endings | rejected | — |
| N6 | the reconstructed pre-edit snapshot | rejected | — |
| NE1 | altered quotation in a `spec.py` copy (evidence verifier) | rejected | — |
| NE2 | current-state checker on the N2 mutation | rejected | `FAIL (1; rules Q2)` |
| P0 | successor check on the edited drafts | accepted | — |
| PE | current-state checker on the edited drafts | accepted | — |

## 5. Historical checkers (OD-020 rule (2)): unchanged, run on the pre-edit snapshot

- **[NUMERICAL_OBSERVATION]** The three checkers were run unmodified. Command: `python3 -I sim/lab/s1s2_apply_od021-t0101-e4bb21/run_historical.py SCRATCH` (inside `run_all.sh`); output `historical_checkers.txt`. Their SHA-256 are in `SHA256SUMS.txt`, and none of the three files is in this patch.

| Checker | PRE (hash-verified snapshot) | POST (edited drafts) | Reading |
|---|---|---|---|
| `sim/lab/d2_report/s1s2fix-t1224-14e4f8/line_diff.py` | `RESULT: PASS` (exit 0) | `RESULT: FAIL (3; rules D1,D2)`: D2 on S1 and on S2 (3 appended lines instead of 2), and D1 on S2:72 (not in its finding list) | The expected post-edit failures were pre-registered (PREREG §6) and are **superseded by the successor check**. D3 (labels and tags) does not fire. |
| `sim/lab/d2_r33p_b6d7cell-t1226-c7633b/check_r33p.py`, Q10 | 0 Q10 problems on the S1/S2 drafts | 2 Q10 problems, one per draft ("in-tree draft differs from its start SHA-256") | The expected hash-pin failures are **superseded by the successor check**. On both sides Q10 also reports 4 pre-existing problems on the report, register, article and references, which changed after that task. The other 24 problems come from running it with `--pre . --root .`, which is not that task's protocol, and are not interpreted. |
| `sim/lab/d2_r31_b6dalg-t1226-cf809a/check_r31.py`, C4 | 0 C4 failures on the S1/S2 drafts; the checker as a whole gives `RESULT: FAIL (4)`, all pre-existing (C1 report, C2 register, C4 article, C4 references) | `RESULT: FAIL (6)`: the same 4, plus C4 on each of the two drafts | The expected hash-pin failures are **superseded by the successor check**. The 4 pre-existing failures are not attributed to this task. |

- **[NUMERICAL_OBSERVATION]** OD-020 rule (2) says that the original checker "is also run on the hash-verified pre-edit snapshot and must pass there". How each one fares:
  - `line_diff.py` passes on the snapshot.
  - `check_r33p.py` Q10 passes there for both drafts.
  - `check_r31.py` C4 passes there for both drafts.
  - As whole programs, `check_r33p.py` and `check_r31.py` already fail on the snapshot, because of files this task does not touch. This is a pre-existing state, recorded and not hidden. It is not caused by this task. Whether it blocks the OD-020 requirement is an owner reading (see open questions).

## 6. Item-1 check: Section 1/2 units citing report lines changed by t0101-a1f6e1

- **[NUMERICAL_OBSERVATION]** No Section 1 or Section 2 unit cites, at line level, any of the 20 report lines changed by t0101-a1f6e1 (40, 92, 440, 445, 477, 682, 683, 743, 793, 814, 843, 1076, 1077, 1091, 1092, 1095, 1110, 1115, 1118, 1125).
  - Line-level hits: 0, out of 31 report-line references found across both drafts (counted as distinct line numbers per draft line).
  - Every changed line is live, equal to its `new_line_sha256` in `approved.json`.
  - All 20 changes were made in place, so no cited line shifted.
  - Command: `python3 -I sim/lab/s1s2_apply_od021-t0101-e4bb21/item1_cited_units.py`.
- **[NUMERICAL_OBSERVATION]** + author adjudication. A secondary, section-level scan lists every unit that names a report section containing a changed line. The verdicts and reasons are in `item1_cited_units.csv`:

| Unit | Cited section (changed lines) | Verdict | Reason (short) |
|---|---|---|---|
| S1:52 | §3 (40, 92), §4 (440, 445, 477), §7 (682, 683, 743, 793, 814), §8 (843), §11 (1076–1125) | FAITHFUL | A coverage statement over the drafted sections. The item-1 edits qualify B1, B6d, B4k and C1a statements and add no model from another admissible family. |
| S2:67 | "§4" (440, 445, 477) | FAITHFUL | A mechanical match only: it is "the neutrality standard §4". The report sections it names (3.2, 3.20, 4.2, 4.17, 6.1, 7.10) contain no changed line. |
| S2:72 | §7.2 (682, 683) | FAITHFUL | A pointer to where the stage-2d results are cited. §7.2 still cites them (B6D-30 … B6D-37 in lines 673–685). The added certificate qualifications do not touch S2:72's statement. |

- **[NUMERICAL_OBSERVATION]** None of these units was edited for the item-1 check.
  - S2:72 was edited, but only as the PREREG §2 lockstep correction of its §4.2 clause. Its §7.2 pointer text ("cited in §4.5 and §7.2 (B6D-29 … B6D-37)") is byte-identical in the old and new line.
  - Whether "B6D-29 … B6D-37" is an exact range for §7.2 (which names B6D-30 … B6D-37 in lines 673–685) was not re-adjudicated. It is unchanged by item 1.

## 7. Negative results, limitations and open points

- **[NUMERICAL_OBSERVATION]** After the edit, three historical checkers fail on the two drafts, as pre-registered: `line_diff.py` (D1 and D2), `check_r33p.py` Q10 and `check_r31.py` C4. They are superseded by the dated successor check, not hidden (§5).
- **[OPEN_QUESTION]** The report's §4.2 caption (`TECHNICAL_REPORT.md:369`) still names only `sim/lab/b6d/stage2b/` for B6d. The corrected S2:73 now states this accurately. The report itself is out of scope and was not edited.
- **[OPEN_QUESTION]** S1:46 quotes B4k content without a `[reg: B4K-12; …]` tag, because of variant A. Whether a pre-splice pass should add the tag and widen the scope tag (variant B) is left open.
- **[MODEL_ASSUMPTION] (editorial)** Each correction note is appended directly after the r29 note with no blank line, so that each draft grows by exactly one line. In rendered Markdown the two italic notes therefore fall in one paragraph. A blank separator would be a second appended line, which the pre-registered successor check forbids.
- **[MODEL_ASSUMPTION] (inherited)** The classification of S2-L69 as STALE-OR-SUPERSEDED rather than ERROR-FOUND is t1229-7a8fb1's judgment. This task applies its proposed wording and does not re-adjudicate that tier.
- **[NUMERICAL_OBSERVATION]** The E4 token rule is mechanical. It shows that every status word, ID and number in a new line appears in its old line or its sources. It does not prove, by itself, that the new prose is not wider than its sources. That part rests on the author's reading in §3 and on the review.

## 8. Repository checks (summary lines only)

- `make verify`: `SUMMARY: 30 passed, 0 failed` (exit 0).
- `make replay-check`: `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`; `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`. The discriminating self-test fails 1/82, as required. Exit 0.
- `make stage0-verify`: VERIFIED OK, both optimization levels (exit 0).
- Toolchain: Python 3.14.8. `g++ --version` could not be queried in the sandbox (an xcrun cache permission error); the make targets built and ran.
- These were run on the working tree of this invocation, not on a clean checkout of a head commit. The runner re-runs them at integration.

## 9. Model-assumptions register (neutrality standard §3)

### Model assumptions register — procedural draft-correction task (`research/track-d/s1s2-apply-od021-t0101-e4bb21`)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | None. No physical model is introduced or assessed. | `NOT APPLICABLE` | task file, assumptions item 5 |
| Mathematical model | None. The task only compares text against the primary sources. | `NOT APPLICABLE` | — |
| Discretization | None | `NOT APPLICABLE` | — |
| Regulator / cutoff | None | `NOT APPLICABLE` | — |
| Boundary conditions | None | `NOT APPLICABLE` | — |
| Other numerical choices | The verification is byte and substring based (SHA-256, verbatim substrings, the E4 token rule). The authority premises are procedural: OD-020 rules (1)–(5), OD-021 B and OD-009 C, as recorded in `docs/lab/owner-decisions-2026-12-31.sh`. | `IMPOSED` (procedure) | `PREREG.md` §§4–6 |
| Excitation ladder X0–X5 | Not applicable. The task edits the wording of the S1 X3 unit, and that unit keeps its level claim unchanged. | `NOT APPLICABLE` | — |
| Geometric facets | Not applicable | `NOT APPLICABLE` | — |
| Result type | Editorial and provenance correction, with verification | — | — |
| Scope sentence (N3) | "This result holds for the two named draft files at the recorded SHA-256, against the live report (`4f8262c8…`) and register (`602c821b…`) of 2027-01-01. It bears on no model class and neither for nor against the foundational Dynamic-Space Hypothesis." | — | `check_s1s2_current_after.txt` INPUT lines; `SHA256SUMS.txt` |

## 10. Files

- `research/track-d/s1s2-apply-od021-t0101-e4bb21/`: `PREREG.md`, `PREREG.sha256.txt`, `REPORT.md`.
- `sim/lab/s1s2_apply_od021-t0101-e4bb21/`:
  - `spec.py` (the adopted wording and evidence);
  - `common.py`;
  - `apply_edits.py`;
  - `reconstruct_pre.py`;
  - `verify_evidence.py`;
  - `successor_check.py`;
  - `run_controls.py`;
  - `run_historical.py`;
  - `item1_cited_units.py`;
  - `run_all.sh`.
- `data/lab/s1s2_apply_od021-t0101-e4bb21/`:
  - `pre_lines_manifest.json`;
  - `edited_lines.json`;
  - `line_sha_table.csv`;
  - `check_s1s2_current_before.txt` and `check_s1s2_current_after.txt`;
  - `evidence.log`;
  - `successor_check.log`;
  - `controls.log`;
  - `historical_checkers.txt`;
  - `item1_cited_units.csv` and `item1_cited_units.log`;
  - `SHA256SUMS.txt`, covering only files this task reads or writes.
- The two edited drafts.
