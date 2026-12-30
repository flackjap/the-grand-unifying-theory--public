# Readiness-matrix successor (t1230-5670ee, revision 2): adding N7 (t1229-1943fd) and N8 (t1229-7a8fb1) to the 12-29 matrix

**Status: completed (revision 2).** This is bookkeeping only. It is **not** release clearance. It changes no review status and resolves no owner decision.

Scope (N3): the statements below describe the bookkeeping state of five manuscripts and the claims register on this snapshot, under the sealed rules. They say nothing about physics, any model or the foundational hypothesis. A NOT-DETERMINED or blocked row is a statement about the records, not about whether any claim is correct.

## 1. Question, success and failure (restated before running)

**Question.** When N7 and N8 are added under the unchanged Addendum-4 class rules of t1229-1678d3 r3:
- which rows change class;
- which release-blocking items remain;
- which open OD each of them depends on?

The success and failure conditions are those of `.lab/TASK.json`. The sealed rules are `PREREG_SUCCESSOR.md` S0–S7.

Revision 2 addresses review findings R1–R3:
- **R1.** The direct-vs-indirect reading of the OD references in the N8 S2 rows, and the truncated source evidence.
- **R2.** The tally did not check the source column and did not reject duplicate keys.
- **R3.** The report overstated blocker assignment and item visibility.

No class rule, mapping, tie rule, attribution rule or sealed S5 extraction was changed.

## 2. Sealing order and addenda

1. **Re-run of the original runner.** The original `sim/lab/readiness_matrix-t1229-1678d3/run_all.sh` was re-run unchanged on a full scratch copy of the snapshot in revisions 0, 1 and 2, so that the committed originals were never overwritten. Each time the summary line was `run_all failures: 0`, the exit status was 0, and the regenerated `matrix.csv` was byte-identical to the committed r3 file (`original_rerun.txt`). NUMERICAL_OBSERVATION.
2. **Seal.** `PREREG_SUCCESSOR.md` was sealed at 2026-12-30T07:12:29Z (SHA-256 `9efe3f7b…5249`, `PREREG_SUCCESSOR.sha256.txt`) **before any row of either N7/N8 `verdicts.csv` was read**. That order is the author's record: the digest shows that the file is unchanged, not when it was read. The file has not changed since, and its seal is re-verified on every run.
3. **Addendum 1 (post-collection, disclosed).** `PREREG_SUCCESSOR_ADDENDUM_1.md` (revision 1, sealed `7600533e…f68e`) is procedural. It adds `--control-copy` for mutated control copies, specifies the tally and its independence limits, adds NC20 and hardens the runner. `rule_comparison_addendum1.csv` shows that all 16 output files of the unmutated snapshot are byte-identical with and without `--control-copy`.
4. **Addendum 2 (post-collection, disclosed).** `PREREG_SUCCESSOR_ADDENDUM_2.md` (revision 2, 2026-12-30T07:45:04Z, sealed `9d20bda3…4bb8`) was written after the N7/N8 rows and the second review had been read. It is reporting and verification only:
   - **F1** restores the S5 requirement to quote the complete N7/N8 source field.
   - **F2** exports a mechanical reading of each OD reference (`od_ids_sealed_s5`, `od_ids_grouped_shorthand`, `source_denies_direct_od_coverage`, `od_reference_reading`), plus `blocking_assignment` in `blockers.csv`.
   - **F3** fixes the tally.
   - **F4** adds NC21–NC24.

   **Rule comparison** (`rule_comparison_addendum2.csv`; `--a2-off` reproduces the revision-1 format and was checked byte-identical to the committed revision-1 outputs before they were replaced): `matrix.csv`, `class_changes.csv`, `od_dependency.csv`, `items.csv`, `class_vs_r3.csv`, `totals.csv` and the other 8 auxiliary outputs are IDENTICAL. `blockers.csv` and `items_n78.csv` are COLUMNS-APPENDED-ONLY. The only changed cells are the `record_evidence` cells of N8-S2-L70/L71/L73, which were 240-character prefixes of the complete field. Addendum 2 therefore changes no class and no counterfactual map.

## 3. Results

Command: `sh sim/lab/readiness_matrix_successor-t1230-5670ee/run_all.sh`. It exited 0 with `run_all failures: 0`. Every entry below is a NUMERICAL_OBSERVATION of that command unless stated otherwise.

**Regression (`--no-n78`).** All 110 rows are identical to the r3 classes (`regression_r3.log`). The inherited tally also AGREEs on the regression output.

**Ties (S3).** All 42 N7/N8 rows (19 from N7, 23 from N8) tie to the current text (`items_n78.csv`). Under S4, 35 earlier unresolved items are resolved:
- 33 become CORRECTION-APPLIED (historical);
- 2 become PRESENT (N6-S1-L46 and N6-S2-L71).

This includes the TR:378/379 items N4-U084 and N4-U085. Both are recorded as DEFECT-ADDRESSED / FAITHFUL and become CORRECTION-APPLIED.

**Class changes.** Six rows change class (`class_changes.csv`). Each change is attributed, with leave-one-out classes.

| row | r3 | successor | cause (N7/N8 items) |
|---|---|---|---|
| TR:191:3.11 | NOT-DETERMINED | READY-WITH-DISCLOSED-LIMITATION | override of N4-U055 by N7-N4-U055 |
| TR:456:4.8 | NOT-DETERMINED | READY-WITH-DISCLOSED-LIMITATION | overrides of N4-U090/091/092 by N7-N4-U090/091/092 |
| TR:516:4.14 | NOT-DETERMINED | BLOCKED-BY-OWNER-DECISION (OD-017) | N7-C1A08-REG (NEEDS-REWORDING, live; source names "OD-017 (OPEN)" directly) |
| TR:574:4.20 | NOT-DETERMINED | BLOCKED-BY-OWNER-DECISION (OD-017) | N7-C1A08-REG |
| TR:711:7.5 | NOT-DETERMINED | BLOCKED-BY-OWNER-DECISION (OD-017) | N7-C1A08-REG |
| S2 | BLOCKED-BY-OWNER-DECISION | BLOCKED-BY-LIVE-ERROR | N8-S2-L70, -L71, -L73 (ERROR-FOUND, live) |

- "READY-WITH-DISCLOSED-LIMITATION" is a bookkeeping class under the sealed rules. It is not a release decision.
- Removing all N7/N8 effects from a changed row restores its r3 class. Every row without an N7/N8 effect keeps its r3 class, and the independent tally checks this too.
- The S2 change is driven by the live ERROR-FOUND tier of the three items. It does not depend on any OD (see the next paragraph).

**OD reading of the three new Section 2 errors (corrects revisions 0–1, review R1).** DERIVATION. Premises: the complete N8 `gating_pin_or_od` field in `items_n78.csv` `source_blocker_field`, and the Addendum-2 F2 columns.
- The sealed S5 pattern `OD-\d+` matches only `OD-006` in the shorthand "OD-006/007/010/017". By S5, OD-006 is therefore recorded as the items' OPEN OD (`open_ods`, `blocking = OD:OD-006`), and it enters the class and counterfactual calculation as sealed.
- The source itself says something different. It states "no OPEN OD covers these S2 lines directly (OD-006/007/010/017 are ID-level ODs on S2 cited register entries)". F2 therefore records `od_reference_reading = INDIRECT-PER-SOURCE` for N8-S2-L69/L70/L71/L73.
- The OD-006 entry on these items is **a sealed-regex assignment that the source qualifies as indirect**. It is **not** direct item-level gating. Revisions 0 and 1 wrongly described these items as "gated by OD-006".
- The source also names non-OD pins and checkers: the check_r33p.py Q10 historical re-run check, the check_r31.py C4 FROZEN S2 pin, and the s1s2fix line_diff.py D2 check. They are now quoted in full in `blockers.csv` `record_evidence`. Under S5 they do not become class-3 checkers.
- At the section/ID level, the S2 row already depends on OD-006, OD-007, OD-010 and OD-017 through its cited register entries (`od_scopes` contains `OD-006:ID`, `OD-007:ID`, `OD-010:ID` and `OD-017:ID`). This agrees with the source's statement.
- Control NC23 removes the grouped reference. The only effect is that `OD-006:ITEM-DEPENDENCY` disappears from S2's `od_scopes` and the three items lose OD-006. No class and no counterfactual entry changes, as the reviewer also reproduced.
- **N7-C1A08-REG** is `DIRECT-PER-SOURCE` (OD-017). **N8-S1-L46** is `NO-OD-REFERENCE`, and its source states "no OPEN OD covers S1 edits".

**Totals (`totals.csv`).**
- TR-family: 20 BLOCKED-BY-LIVE-ERROR, 40 BLOCKED-BY-OWNER-DECISION, 1 NOT-DETERMINED, 32 READY-WITH-DISCLOSED-LIMITATION and 4 READY-AS-LABELLED.
- ART: 3 BLOCKED-BY-LIVE-ERROR, 3 BLOCKED-BY-OWNER-DECISION, 2 BLOCKED-BY-FROZEN-CHECKER-NO-OD and 5 READY-AS-LABELLED.

**Remaining release-blocking items (`blockers.csv`).** There are 30 items, all confirmed live: 8 ERROR-FOUND, 2 S1, 10 MISSING-PREMISE and 10 S2. Under the unchanged inclusion rule no unresolved item remains. Each item has a severity and a locator. Its `blocking` column gives only what the records contain, and `blocking_assignment` makes that explicit (review R3).
- **18 items have a recorded OD or checker (`ASSIGNED`):**
  - OD only:
    - L2V-TR:92 and L2V-TR:743 (OD-016; OD-017);
    - DIV-1, OD016-L440, -L445, -L477, -L683, -L793 and -L1117 (OD-016);
    - N8-S2-L70, -L71 and -L73 (OD-006, sealed-regex assignment, `INDIRECT-PER-SOURCE`; see above).
  - OD and checker: PC-08, DIV-3 and DIV-4 (OD-017 plus the check_register.py row snapshots).
  - Checker only: L2V-CR:446 and L2V-ART:57 (b2b1/d3r6 pin stages), and S9-OPEN8 (check_section9.py S3 and the check_r33p Q10 S9 pin).
- **12 items have no recorded OD or checker (`UNASSIGNED-NO-OD-OR-CHECKER-RECORDED`):** V3S-ART:57, C1N-04-CELL, N5-U019, -U020, -U031, -U032, -U035, -U044, -U047, -U048, -U051 and R24-L1424. No missing decision or checker is inferred for them.
- **Named items that are not in `blockers.csv`, and why.** DERIVATION. Premise: the unchanged r3 inclusion rule lists only tiers ERROR-FOUND/MISSING-PREMISE or severities S1/S2.
  - **N7-C1A08-REG**: NEEDS-REWORDING, OD-017 direct.
  - **N8-S1-L46**: NEEDS-REWORDING, no OD reference.
  - **N8-S2-L69**: raw STALE-OR-SUPERSEDED, normalized to NEEDS-REWORDING under S2. Its OD-006 is a sealed-regex assignment, `INDIRECT-PER-SOURCE`.

  All three are live. Individual evidence for every N7/N8 item, including these three, is in `items_n78.csv`.
- **The matrix columns are aggregates** (`worst_live_verdict`, `blocker`, `od_scopes`). They do not show every item. For example, the S1 row has `blocker = none`, and its `worst_live_verdict` cites an earlier source (d2_s1s2_xverify units.csv:30), not N8-S1-L46. S2's `worst_live_verdict` cites N8 verdicts.csv:20 (N8-S2-L70), not L69. The revision-1 claim that all three excluded items "appear in worst_live_verdict and blocker" was wrong (review R3).
- C1A08-REG drives the three OD-017 class changes above.
- The four S1/S2 units named in the task: S2-L70, S2-L71 and S2-L73 are listed. S1-L46 is not listed, for the reason above. S2-L69 is a fifth live unit and is not listed for the same reason. Adding NEEDS-REWORDING items to `blockers.csv` would change a sealed rule (OPEN_QUESTION for the owner).

**Per-OD map (`od_dependency.csv`, COUNTERFACTUAL).** CONDITIONAL_CONSTRUCTION: a row is listed if removing only that OD from every OD set makes it READY-*.
- OD-006: TR:preamble.
- OD-007: TR:399:4.4.
- OD-010: TR:340:4.
- OD-012: TR:235:3.14, TR:239:3.15, TR:250:3.16 and TR:697:7.4.
- OD-013: TR:955:10 and TR:960:10.1.
- OD-016: TR:827:8, TR:849:8.2, TR:896:8.3a, TR:937:8.5 and TR:941:8.6.
- OD-017: none. It blocks 11 rows, and none of them would become READY-* if OD-017 alone were removed.
- OD-005, -008, -009, -011, -014 and -015: none.
- **OD-018 … OD-021 are not in the snapshot's `owner-decisions.json`.** By S5 they have no class effect, and no N7/N8 item names them.

The S2 row appears in no column of `od_dependency.csv`. Its governing class is BLOCKED-BY-LIVE-ERROR, so the map attributes it to no OD, even though S2 carries OD-006/007/010/017 at the ID level. This map resolves no OD. It is unchanged by Addendum 2.

**Independent tally (`independent_tally.csv`).** AGREE, with 0 disagreements on both full runs. It covers:
- 110 rows;
- 834 items (792 inherited plus 42 N7/N8 items, with the 35 S4 overrides applied independently);
- 958 N7/N8 checks.

The N7/N8 checks cover:
- every column of `items_n78.csv`, including `source` and the F1/F2 columns, which are recomputed by `tally_n78.py`'s own grouped-shorthand parser;
- uniqueness of item keys, both recomputed and in `items_n78.csv`;
- the complete `record_evidence` and F2 columns of N7/N8 blocker rows;
- `blocking_assignment` on all 30 blocker rows;
- every attribution;
- the class-change row set;
- r3 invariance of the no-effect rows;
- the od_dependency ids and labels;
- blocker inclusion.

**Controls (`controls.log`).** 26 of 26 detected:
- 15 inherited: NC1–NC13 with NC3b, NC7a/b and NC6.
- NC14–NC19, sealed in the successor PREREG.
- NC20 (Addendum 1).
- NC21–NC24 (Addendum 2):
  - NC21: one `source` cell switched; the tally exits 1.
  - NC22: one duplicated `items_n78.csv` row; the tally exits 1.
  - NC23: the grouped qualified OD reference is removed. In N8-S2-L69/70/71/73, `open_ods` goes from OD-006 to none and the reading becomes NO-OD-REFERENCE. `blockers.csv` and `matrix.csv` `od_scopes` change. No class changes.
  - NC24: only the denial phrase is removed. The reading goes from INDIRECT-PER-SOURCE to DIRECT-PER-SOURCE, and `open_ods` is unchanged.

**Determinism and inputs.**
- Within one run, run 1 and run 2 are byte-identical for all 16 output files.
- Two complete invocations of `run_all.sh` gave identical `SHA256SUMS.txt` (17 durable files).
- Input hashes are identical at start and end (113 files, the files this task reads).
- Reviewer note, carried over: a Python launcher that prints cache warnings can alter the captured `regression_r3.log`. Use the toolchain `python3` directly.

**Repository checks.** These ran in a scratch copy, so that no build product lands in the workspace.
- `make verify`: SUMMARY: 30 passed, 0 failed (exit 0).
- `make replay-check`: REPLAY REGRESSION CHECKS: 82 passed, 0 failed; boundary self-test 11/11. The required single-field corruption gave 81 passed, 1 failed, with the expected exit 1 (exit 0 overall).

## 4. Limits and unresolved points

- An accepting review record shows only that a record exists. It does not certify that the current text equals the revision that was read (inherited from r3). The N7/N8 verdicts are taken as recorded and are not re-adjudicated.
- Independence limits of the tally (Addendum 1 E2):
  - the rows that overridden *prior* items attach to are read from the primary `items.csv`;
  - the governing class is not recomputed, only checked through attribution and r3 invariance.
- F2's `od_reference_reading` is a mechanical string rule: it looks for the literal phrase "no open od covers" and for grouped shorthand. It reports what the source says. It is not an adjudication of OD coverage. A differently worded denial would not be detected.
- The sealing order rests on the author's record.
- OPEN_QUESTION: do OD-018 … OD-021 exist in a register outside this snapshot?
- OPEN_QUESTION: should live NEEDS-REWORDING items be listed in `blockers.csv`? That would need an owner-approved, dated rule addendum. Should the sealed S5 extraction expand grouped shorthand or honour a source's denial of direct coverage? That too would be a rule change for the owner. On this snapshot neither would change any class or counterfactual entry (NC23).
- The revision-0 runner failure (77 tally disagreements), the three revision-0 control misses and the revision-1 tally blind spot (source column) were verification-workflow failures. They are not evidence about any manuscript defect.

## 5. Model-assumptions register (neutrality standard §3)

| layer | content |
|---|---|
| physical model | NOT APPLICABLE: no physical model is introduced or assessed |
| bookkeeping premises (MODEL_ASSUMPTION) | S0–S7 of `PREREG_SUCCESSOR.md` and the inherited r3 rules (PREREG + Addenda 1–5 of t1229-1678d3); procedural Addendum 1 E1–E4; reporting-only Addendum 2 F1–F4 |
| inherited limitation | a review record attests existence, not text identity |
| scope (N3) | five manuscripts and the claims register on this snapshot; no statement about physics, any model or the foundational hypothesis |
