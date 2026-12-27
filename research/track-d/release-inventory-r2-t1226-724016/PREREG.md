# PREREG — release inventory r2: draft-versus-register tag audit, cited-ID partition and per-ID delta against the 12-22 inventory (task t1226-724016)

Author: Claude (research-author role), 2026-12-26. Sealed by SHA-256 in `PREREG.sha256.txt` before the first run of the adapted `inventory.py` on the real inputs. Any later change is listed as a dated amendment or deviation in `REPORT.md`.

**Nature.** [MODEL_ASSUMPTION, procedural] Bookkeeping of text and provenance on a finite set of documents at this snapshot. Scope (N3): every result holds only for the input files whose SHA-256 values are recorded in `data/lab/release_inventory_r2-t1226-724016/inputs_sha256.txt`, under the grammars and rules below. It says nothing about physics, the correctness of any model or the foundational Dynamic-Space Hypothesis. It changes no register cell, re-adjudicates no review record, resolves no owner decision and is not release clearance.

**Base.** The tooling and rules are those of task t1222-61f333: `research/track-d/release-inventory-t1222-61f333/PREREG.md` (sealed SHA-256 `bb1414db5adf53565b4ce4009b5fa7379edce0316c5205f10fae8a1b8ff42086`) and `sim/lab/release_inventory-t1222-61f333/{inventory.py,tally_check.py,run_controls.py}`. They are copied into `sim/lab/release_inventory_r2-t1226-724016/` and adapted there. The originals are not edited, and they are hashed at start and end (§2).

**Disclosure of pre-seal inspection.** Before sealing, the author read the following: the t1222 PREREG, its code, its REPORT and its committed output files (including the 12-22 totals and the empty 12-22 mismatch list). From the current snapshot the author read: the list of owner-decision IDs with their `status` field; the `## ` and `### ` headings of `OWNER_DECISIONS.md`; the set of family prefixes in the register entry table (unchanged: `B1 B2 B4K B4S B6 B6C B6D C1A C1N E2S J1R`); the existence of the one entry-table header; the paths of the five documents; presence-only (boolean) matches of the control fixture patterns C01, C02, C04, C05, C10, C12, C13 and C14 (all present); `check_r31.py` lines 1–30; and the rows classified `TARGET` in the r33p `targets.csv`. No per-ID status, partition, mismatch, count or delta at the current snapshot was computed before sealing.

Pre-seal fact, recorded here because it shapes §6: `docs/research/owner-decisions.json` holds OD-001 … OD-015. OD-005 … OD-015 are `OPEN` (11), and `OWNER_DECISIONS.md` has a `## Open (11)` heading. **No OD-016 entry exists in either file.** The only machine-readable definition of the "OD-016 deferred line set" is `DEFERRED_TR` in `sim/lab/d2_r31_b6dalg-t1226-cf809a/check_r31.py`.

## 1. Question and conditions

Question (from `.lab/TASK.json`): (a) Do all Kind/Status-bearing inline tags in the technical report, the Section 1, 2 and 9 drafts and the popular article agree with the live claims register? (b) Which cited register IDs changed review partition, citation presence or owner-decision blocking status since the 12-22 inventory?

**Success:** every success criterion in TASK.json is met. That means: this PREREG is sealed before any run and re-verifies at the end; the inventory exits 0, or any structural error is reported verbatim; the mismatch table is written with document line, register row and OD-016 marking; the delta table is written and both reconciliations (§7.3) hold; the independent tally AGREEs; all controls C01–C19 are detected; run 1 and run 2 are byte-identical; the input hashes are unchanged; `make verify` passes; no input is modified.

**Failure:** any TASK.json failure criterion. That includes an undetected control, an unexplained tally difference, a reconciliation failure, non-identical reruns, a changed input hash, a dropped mismatch row, or a grammar change after output was seen without a dated amendment.

Whatever the findings, they are reported exactly as found. An empty mismatch list is not release clearance, and a partition change does not change any review status.

## 2. Inputs (fixed)

Documents (unchanged from t1222 §2): TR `publication/2026-12/TECHNICAL_REPORT.md`, ART `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md`, S1 `research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md`, S2 `research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md`, S9 `research/track-d/D2-section9-t1218-fb2b1d/SECTION9_DRAFT.md`. Authorities: REG `publication/2026-12/CLAIMS_REGISTER.md`, ODJ `docs/research/owner-decisions.json`, ODM `docs/research/OWNER_DECISIONS.md`.

The refreshed hash list (adaptation A2) is recomputed at start and end. It contains:
- the t1222 hashed set: the five documents, REG, ODJ, ODM, every file in `publication/2026-12/`, `sim/lab/d3_article/README.md`, and every file under `docs/research/review-records/`;
- added: every file under `data/lab/release_inventory-t1222-61f333/` (the delta baseline), every file under `sim/lab/release_inventory-t1222-61f333/` and under `research/track-d/release-inventory-t1222-61f333/` (to prove they are not edited), `sim/lab/d2_r31_b6dalg-t1226-cf809a/check_r31.py`, and `data/lab/d2_r33p_b6d7cell-t1226-c7633b/targets.csv` (the sources of the OD-016 line set).

## 3–7 of t1222, re-used unchanged

[MODEL_ASSUMPTION, procedural] The following are re-used byte-for-byte in logic from t1222 PREREG: register parsing and the statuses R-TABLE, R-DUP and R-STATUS (§3); citation extraction, ranges, tag versus mention counts and the article headline zone (§4); the five partitions (§5); tag-audit rules T1–T5, A1–A4, S-FAM-ALL, S-FAM-MAX and S-TOTAL with classes STALE-AGAINST-LIVE-REGISTER, NONEXISTENT-ID, ELIGIBILITY and MALFORMED (§6); and owner-decision mapping by ID-NAMED, FAMILY-AMBIGUOUS and SECTION-OR-WORDING-LEVEL, the O-SET check, `json_md_consistent`, `named_outside_blocks` and the O-RANGE self-test on OD-006 and `B4K-22…27` (§7). Restated briefly:

- Register: the one table under `| ID | Claim | Kind | Scope | Source | Status | Reviews / PRs |`. Kind is cell 3 and Status is cell 6, with whitespace collapsed. Seven allowed statuses.
- IDs: `\b(B4K|B4S|B6C|B6D|B6|B1|B2|C1A|C1N|E2S|J1R)-(\d+)\b`. Ranges with `…`, `...` or `–` are expanded inclusively with the width of the first number. Every occurrence in a document counts, per physical line.
- Report tag `[reg: ID; KIND; STATUS]`. Article tags `[reg: ID, …]`, `[reg-unrev: …]` with the marker `[UNREVIEWED – not eligible for release text]`, and `[withdrawn: …]`. S9 tags `[fam: F; all|max: S]` and `[[R:…=N]]`.
- Partition by live Status: CROSS-PROVIDER, SAME-PROVIDER-ONLY, UNREVIEWED, CONTESTED-OR-RETRACTED (`CONTESTED` anywhere, or `RETRACTED`), NOT-IN-REGISTER.
- Owner decisions: the open set is every ODJ entry with `status: OPEN`. ODM must list the same set under `## Open` (O-SET). Only `blocks` items map IDs.

## 4. Adaptations (complete list)

| # | Adaptation | Reason |
|---|---|---|
| A1 | **Owner-decision set.** No code change is needed: the open set is read live from ODJ and checked against ODM (O-SET), so it now covers OD-005 … OD-015. Added: every open decision with zero `blocks` items gets one `od_blocks.csv` row with classification `NO-BLOCKS-ITEMS`, so that no open decision is silently absent. The O-RANGE self-test still uses OD-006, which is still open. If OD-006 were not open, the run would stop with O-RANGE, which is reported, not suppressed. | The task requires the currently open decisions. OD-014 and OD-015 are new since 12-22. OD-016 is absent (pre-seal fact above). |
| A2 | **Input hash list refreshed and extended** as in §2. | Provenance of the baseline, of the untouched t1222 files and of the OD-016 line-set sources. |
| A3 | **`tag_mismatches.csv` schema extended** with two columns: `register_row` (`REG:<line>` of every register row the finding refers to, `;`-joined; `(no register row)` for a missing ID; for S-FAM rows, `family:<F>`; for S-TOTAL rows, `aggregate`) and `od016_deferred` (`yes` if `doc = TR` and `line` is in the set D16 of §5, else `no`). The first seven columns and their sort order are unchanged. | The task requires each row to cite its register row and to mark OD-016 deferred lines. |
| A4 | **New output `od016_lines.csv`**: for each line in D16, the line's SHA-256 (UTF-8 bytes of the line without its newline, as in r33p `search.py`), the r33p `targets.csv` `sha256_line` for that line, `match` yes/no, and the number of tag findings on that line. | Shows whether the line numbers still identify the text that r31 and r33p deferred. A mismatch is reported, not repaired. |
| A5 | **New delta table** `delta_vs_1222.csv` and reconciliation `delta_reconcile.csv` (§7). A reconciliation failure is a structural error **D-RECONCILE** (exit 3). An unreadable or ill-formed baseline is **D-BASELINE** (exit 3). | Task requirement. |
| A6 | **Default output path** `data/lab/release_inventory_r2-t1226-724016/`; control scratch `$LAB_SCRATCH/release_inventory_r2_controls/`; `controls.log` written to the r2 data path. | Never write into t1222 paths. |
| A7 | **Tally extension** (§8): `tally_check.py` also recomputes, with its own code, the set of IDs whose citation presence or partition changed against the baseline `cited_ids.csv`, and compares it with the rows of `delta_vs_1222.csv` flagged PRESENCE or PARTITION. | An independent check of the new delta. |
| A8 | **New controls C15–C19** (§9). C01–C14 and C03b are re-used unchanged except for the paths. | One or more new controls for the delta table and the OD-016 marking. |
| A9 | **`partition_totals.csv`**: added rows `ODJ,open_decisions,<n>` and `ODJ,open_decision:<OD-nnn>,1` for each open decision. | Records the open set used. |

No other grammar, rule, partition or audit logic is changed.

## 5. OD-016 deferred line set D16

[MODEL_ASSUMPTION, procedural] D16 = TR lines {440, 445, 477, 682, 683, 793, 814, 843, 1107, 1115, 1117, 1118}. This is `DEFERRED_TR` in `sim/lab/d2_r31_b6dalg-t1226-cf809a/check_r31.py`, equal to the 12 TR rows labelled `T-R31` in `data/lab/d2_r33p_b6d7cell-t1226-c7633b/targets.csv`. TR line 20 (the r31 header note, `TARGET` in r33p, governed by r31 rule C8′) is **not** in D16, because the task speaks of twelve lines. A finding on line 20 is reported as an ordinary finding, with the remark that line 20 is in the r33p target list. Because OD-016 does not exist in the owner-decision files, the label used is `od016_deferred` ("deferred under OD-016 per the task and r33p"). It does not claim that an OD-016 entry exists. A finding on a D16 line is labelled *already known, blocked by OD-016*. It is still reported in full and never dropped.

## 6. Owner-decision blocking for the delta

Per cited ID, the **blocked set** is the set of OD numbers in its `od_blocked` field (ID-NAMED mappings) and the **ambiguous set** is the set of OD numbers in its `od_ambiguous` field (FAMILY-AMBIGUOUS mappings). Both come from `cited_ids.csv`, by regex `(?:^|\| )(?:AMBIGUOUS:)?(OD-\d+)\{"` on the respective field, for both the baseline and the current run.

## 7. Delta table definition

### 7.1 Baseline

The baseline is the committed `data/lab/release_inventory-t1222-61f333/cited_ids.csv` and `partition_totals.csv`, read as CSV. There is no reconstructed 12-22 snapshot. The baseline must have the t1222 header, and each ID must occur once (otherwise D-BASELINE).

### 7.2 Rows

The universe is U = (IDs in the baseline `cited_ids.csv`) ∪ (IDs in the current `cited_ids.csv`). For each id in U the following flags are computed:
- `PRESENCE`: cited at 12-22 ≠ cited now.
- `PARTITION`: the id is cited in both and partition_1222 ≠ partition_now.
- `STATUS`: cited in both and the status string differs (informative; it can differ without a partition change, e.g. gaining `· CONTESTED` moves the partition but not every change does).
- `KIND`: cited in both and Kind differs.
- `OD_BLOCKED`: blocked set (§6) differs (an id absent on one side has the empty set there).
- `OD_AMBIGUOUS`: ambiguous set differs.

A row is written for every id with at least one flag. Columns: `id, flags, cited_1222, cited_now, partition_1222, partition_now, status_1222, status_now, kind_1222, kind_now, total_1222, total_now, od_blocked_1222, od_blocked_now, od_ambiguous_1222, od_ambiguous_now`. Absent sides are written as `ABSENT` (partition) or empty (other fields), and OD sets as space-joined sorted lists. Rows are sorted by the t1222 `sort_key`. Changes in citation count alone (`total`) do not create a row. The count of IDs whose total changed is reported in `delta_reconcile.csv`.

### 7.3 Reconciliation (`delta_reconcile.csv`, both ways)

States are the five partitions plus `ABSENT` (not cited). The transition matrix M[p_1222][p_now] is computed over U.
1. **Forward:** for every partition P, (baseline `partition_totals.csv` ALL/P) − (number of baseline-P ids that left P) + (number of ids that entered P) = current ALL/P from the current `partition_totals.csv`. The same holds for TOTAL with ABSENT in and out.
2. **Backward:** the row sums of M over non-ABSENT P equal the baseline ALL/P totals, and the column sums equal the current ALL/P totals.
3. The baseline `cited_ids.csv` per-partition counts equal the baseline `partition_totals.csv` ALL rows. The same holds for the current files.
4. Off-diagonal cells of M: the sum of off-diagonal entries of M equals the number of rows flagged PRESENCE or PARTITION. Per-flag row counts and the total row count are written (each id counted once per flag).
5. OD blocking: (number of ids with a non-empty blocked set at 12-22) − (lost all) + (gained some from none) = current number. The same holds for the ambiguous sets.

Any failure in 1–3 or 5 is D-RECONCILE (exit 3), reported with the exact message. Item 4 is written as counts.

## 8. Independent tally

`tally_check.py`, adapted only in its default paths plus A7. It shares no code with `inventory.py`. It reads the register naively, finds IDs with a hand-written scanner, recomputes the distinct-ID totals per document and partition and the per-ID totals, and compares them with the current outputs. A7 adds the following: it reads the baseline `cited_ids.csv` with naive line splitting (the `id` and `partition` columns are the 1st and 4th fields and contain no commas), and computes its own sets {ids with presence changed} and {ids cited in both with partition changed}. These must equal the ids flagged PRESENCE and PARTITION in `delta_vs_1222.csv`. Any difference means DISAGREE, and it must be explained, or the criterion is unmet. The tally does not independently recompute OD blocking. That limitation is disclosed in the report.

## 9. Negative controls

C01–C14 and C03b as in t1222 PREREG §9, on scratch copies under `$LAB_SCRATCH/release_inventory_r2_controls/`, with the same pass rule: the named rule fires at the injected location, and not there on the uncorrupted baseline copy. The copies include the delta baseline files, so that the delta step runs. New controls:

| # | Corruption (on the scratch copy only) | Must be detected by |
|---|---|---|
| C15 | In the copied baseline `cited_ids.csv`, the partition of the first id (by sort_key) that has no delta row in the uncorrupted control baseline run is changed to a different partition. The copied baseline `partition_totals.csv` ALL rows are adjusted consistently (−1 for the old partition, +1 for the new). | That id appears in `delta_vs_1222.csv` with flag PARTITION, and the run exits 0 |
| C16 | The copied baseline `partition_totals.csv` row `ALL,UNREVIEWED` is incremented by 1, with nothing else changed | D-RECONCILE (exit 3) |
| C17 | The first id (by sort_key) with no delta row in the control baseline run is removed from the copied baseline `cited_ids.csv`, with ALL/its partition and ALL/TOTAL decremented by 1 | That id appears with flag PRESENCE (`cited_1222 = no`), exit 0 |
| C18 | A report tag `[reg: <id>; <live Kind>; RETRACTED]` is appended to TR line 440 (in D16), for the first REVIEWED-SAME-PROVIDER id. If that id's live status were RETRACTED, `UNREVIEWED` would be used | T3-STATUS at TR:440 with `od016_deferred = yes` and `register_row` = that id's `REG:<line>` |
| C19 | Take the first open decision other than OD-006 (whose item 0 feeds the O-RANGE self-test) that has an ID-NAMED item. Remove its first ID-NAMED `blocks` item from the ODJ copy, and remove the same text from the matching ODM `Blocks` line | For at least one id named in the removed item, the delta row (presence, flags or `od_blocked_now`) differs from the uncorrupted control run, and `od_blocked_now` no longer contains that decision unless another item of it also names the id. Exit 0. |

All 20 checks (C01–C19 plus C03b) must be detected. An undetected control is an unmet criterion and is not repaired after the fact without a dated, disclosed amendment.

## 10. Runs and outputs

Run order: `--hash start`; run 1 (real output path); tally; controls; run 2 to scratch, then `cmp` and `shasum -a 256` on all seven CSVs (`cited_ids`, `tag_mismatches`, `partition_totals`, `od_blocks`, `od016_lines`, `delta_vs_1222`, `delta_reconcile`) → `run_compare.log`; `--hash end`; re-verify this PREREG's hash; `make verify` with its summary line in `repo_checks.txt`.

Outputs in `data/lab/release_inventory_r2-t1226-724016/`: `inputs_sha256.txt`, `cited_ids.csv`, `partition_totals.csv`, `tag_mismatches.csv`, `od_blocks.csv`, `od016_lines.csv`, `delta_vs_1222.csv`, `delta_reconcile.csv`, `tally_check.log`, `controls.log`, `run_compare.log`, `repo_checks.txt`. All are deterministic: no timestamps and no absolute paths.
