# Release inventory r2: tag audit, cited-ID partition and per-ID delta against the 12-22 inventory, as of this snapshot (task t1226-724016)

Author: Claude (research-author role), 2026-12-26; revision 2 dated 2026-12-27. Status of this report: UNREVIEWED, revision 2. Revision 1 addressed review findings F1–F6. Revision 2 addresses review R1 findings R1-F1 … R1-F4: it re-runs the whole sequence at the moved base and updates the text to match. Rules: `PREREG.md`, sealed before the first real run (SHA-256 `5b304cb29ad8ddf3ad6a11569b00ac162f24271f3dae13078d1d6a19f5d5ce4e`, re-verified `PREREG.md: OK` at the end of revision 2). Data: `data/lab/release_inventory_r2-t1226-724016/`. Code and commands: `sim/lab/release_inventory_r2-t1226-724016/README.md`.

**N3 scope sentence (applies to every statement below).** These results hold only for the five listed documents, the claims register, the two owner-decision files, the hashed review records and the 12-22 baseline files whose SHA-256 values are in `inputs_sha256.txt` (213 files at the revision-2 base), under the grammars and rules of `PREREG.md`. They are text and provenance bookkeeping. They say nothing about physics, the correctness of any model or the foundational Dynamic-Space Hypothesis. They change no register cell and re-adjudicate no review record. They resolve no owner decision. An empty disagreement list or an unchanged partition count is **not** release clearance and is not a change of review status.

## 0. Revision 2: the base moved after the seal (dated deviation, 2026-12-27)

- [NUMERICAL_OBSERVATION] Between revision 1 and revision 2, the workspace base changed. Comparing the revision-1 `inputs_sha256.txt` start block (202 files) with the revision-2 start block (213 files) gives: `docs/research/OWNER_DECISIONS.md` and `docs/research/owner-decisions.json` CHANGED, and 11 NEW review-record files under `docs/research/review-records/` (tasks t1226-0cb2e7, -4862d7, -994c1b, -c7633b, -cf809a, -dac83d). No other hashed file changed. In particular the drafts, the register, the article and all t1222-61f333 files have the same hashes. (Command: `python3 -I` on a scratch comparison script that diffs the two start blocks. The revision-1 file was copied to `$LAB_SCRATCH/r2prev/` before the re-run. That scratch copy is not evidence, but the committed revision-2 `inputs_sha256.txt` is.)
- [MODEL_ASSUMPTION, procedural] **The PREREG pre-seal fact "No OD-016 entry exists in either file" (PREREG §1, and its uses in §4 A1 and §5) is superseded at this base.** The PREREG itself is not edited and stays sealed. No grammar, rule or control changed. Adaptation A1 already reads the open set live from ODJ and checks it against ODM (O-SET), so the extended open set is picked up without a code change. The D16 line set is still taken from `DEFERRED_TR` in `check_r31.py`, as PREREG §5 says. §2.1 records that the new OD-016 record names the same lines.
- [NUMERICAL_OBSERVATION] The full preregistered sequence was re-run unchanged at this base: hash start, run 1, independent tally, controls, run 2 with `cmp`, hash end, PREREG check, `oog_od_count.py` and its control loop, and the repository checks on a scratch copy. All results in §§2–3 and in the amendment are from that re-run. Compared with the revision-1 committed outputs, `tag_mismatches.csv`, `od016_lines.csv`, `delta_reconcile.csv` and `controls.log` are byte-identical. `cited_ids.csv`, `partition_totals.csv`, `od_blocks.csv`, `delta_vs_1222.csv` and `out_of_grammar_tags.csv` changed, and only through the OD-016 additions described below.

## 1. Question and pre-stated conditions

[MODEL_ASSUMPTION, procedural] The question, success conditions and failure conditions are those of `.lab/TASK.json`, restated in `PREREG.md` §1 before any run. The live `CLAIMS_REGISTER.md` Status and Kind columns are the only authority. The 12-22 comparison baseline is the committed t1222-61f333 output (`cited_ids.csv`, `partition_totals.csv`). No 12-22 snapshot was reconstructed (there is no Git history in this workspace). The t1222 grammars are re-used, and adaptations A1–A9 are listed in PREREG §4.

## 2. Results

All numbers in this section are [NUMERICAL_OBSERVATION]s from `python3 -I sim/lab/release_inventory_r2-t1226-724016/inventory.py`, exit 0, `inventory: done, 0 tag findings`, at the revision-2 base. Scope: this snapshot only.

### 2.1 Structural checks and owner decisions

- [NUMERICAL_OBSERVATION] No structural error: no R-TABLE, R-DUP, R-STATUS, O-SET, O-RANGE, D-BASELINE or D-RECONCILE. The register entry table has 297 rows, the same as at 12-22.
- [NUMERICAL_OBSERVATION] The open owner decisions are OD-005 … OD-016 (**12**; `partition_totals.csv`, `ODJ,open_decisions,12`). ODJ and ODM agree (O-SET passed; ODM heading `## Open (12)`). The resolved set is OD-001 … OD-004 (4). The `od_blocks.csv` file has 22 `blocks` items, all with `json_md_consistent = yes`. Compared with the 12-22 `od_blocks.csv`, the 16 earlier items are verbatim-unchanged and no item was removed. The 6 new items belong to OD-014 (2), OD-015 (2) and OD-016 (2).
- [NUMERICAL_OBSERVATION] **OD-016 exists at this base.** In `owner-decisions.json` it has `"status": "OPEN"` and `"opened": "2026-12-26"`, and it is `OWNER_DECISIONS.md:127` (heading) with fields at `:132–135` ("Opened 2026-12-26"). Its heading names "Twelve report lines (440, 445, 477, 682, 683, 793, 814, 843, 1107, 1115, 1117, 1118) and the r31 header note". Its two `blocks` items, both classified FAMILY-AMBIGUOUS on token B6D (`ODJ#OD-016.blocks[0..1]; ODM:132`), are: "Correction-only application of the twelve deferred B6d algebraic-error report lines and the r31 header note", and "Consistent B6d solver-error wording in technical report §§4.5, 7.2, 7.3, 7.12, 8 and 11.6 for the 12-28 review package".
- [DERIVATION] Premises: (i) the OD-016 heading's line list (above); (ii) D16 = `DEFERRED_TR` in `check_r31.py` = {440, 445, 477, 682, 683, 793, 814, 843, 1107, 1115, 1117, 1118} (PREREG §5). Conclusion: the twelve lines that OD-016 names are exactly D16. The "r31 header note" that OD-016 also names corresponds to TR line 20, which PREREG §5 keeps outside D16 and handles as an ordinary line. That line has no finding. So the owner-decision record corroborates the D16 marking that the PREREG took from the r31 checker. The marking no longer rests only on the checker.
- [NUMERICAL_OBSERVATION] Decisions opened since the 12-22 inventory (open set OD-005 … OD-013, 9, per the t1222 REPORT §2.2 heading): **three**, namely OD-014, OD-015 and OD-016. The task text says "four". This snapshot shows three.

### 2.2 Tag-disagreement table (`tag_mismatches.csv`)

- [NUMERICAL_OBSERVATION] **Findings: 0.** `tag_mismatches.csv` contains only its header (`rule,class,doc,file,line,tag,live_value,register_row,od016_deferred`). This is reported exactly as found. No row was dropped, and there was no row to drop. The file is byte-identical to the revision-0 and revision-1 output.
- [NUMERICAL_OBSERVATION] Kind/Status-bearing tags checked: TR 840 report-form `[reg: ID; KIND; STATUS]` tags (823 at 12-22), S1 20, S2 25. In S9: 11 `[fam: …]` tags, and 8 `[[R:…]]` tags matched by the reused R_TAG grammar. Of those 8, 7 were compared against the register and 1 (`rows_unknown_status`) has no comparator. Two further S9 `[[R:owner_decision_count:…]]` tags are outside the grammar and were neither checked nor counted by the inventory (see Amendment A-R1). The `tags_checked:S9:R_tag = 8` cell in `partition_totals.csv` counts matches, not comparisons. In the article: 98 `reg`, 45 `reg-unrev` and 3 `withdrawn` tags. `[unreg: …]` tags: TR 169 (170 at 12-22), S1 47, S2 24. The TR line with the grammar template is recorded as TEMPLATE (`partition_totals.csv`, `tags_checked:*`).
- [NUMERICAL_OBSERVATION] OD-016 deferred lines D16: each line's current SHA-256 equals the `sha256_line` of its `TARGET:T-R31` row in the r33p `targets.csv` (12/12 `match = yes`). None of them carries a tag finding (`od016_lines.csv`).
- [DERIVATION] Premises: (i) the audit compares only the Kind/Status fields of tags against the register (PREREG §§3–6); (ii) the D16 lines are known to be stale with respect to the B6d certificates in their **prose** content (task assumption; r31/r33p; OD-016 heading). Conclusion: the zero result says nothing about whether that prose is stale. The staleness is a wording matter outside this audit's grammar, and it is the subject of OPEN decision OD-016. This audit neither confirms nor clears the deferral.
- [DERIVATION] Premises: all 20 controls are detected (§3). They include C18, which proves that a stale-status tag on a D16 line is reported with `od016_deferred = yes` and its `register_row`. Conclusion: the zero-finding result is not caused by inert rules for the corruption classes the controls exercise. It does not exclude disagreements in tags outside the grammars, and Amendment A-R1 records one such disagreement. The opener scans (T4/A4) found no malformed opener.

### 2.3 Partition of draft-cited register IDs

| Scope | CROSS-PROVIDER | SAME-PROVIDER-ONLY | UNREVIEWED | CONTESTED-OR-RETRACTED | NOT-IN-REGISTER | Total |
|---|---|---|---|---|---|---|
| All documents | 44 | 36 | 174 | 24 | 0 | 278 |
| TR | 42 | 36 | **173** (172) | 24 | 0 | **275** (274) |
| ART | 29 | 22 | 28 | 3 | 0 | 82 |
| S1 | 3 | 2 | 12 | 0 | 0 | 17 |
| S2 | 6 | 3 | 38 | 0 | 0 | 47 |
| S9 | 0 | 0 | 17 | 0 | 0 | 17 |
| Article headline zones | 6 | 0 | 0 | 0 | 0 | 6 |

The 12-22 value is given in brackets where it differs.

- [NUMERICAL_OBSERVATION] The only per-document change: TR now cites B4S-42 (UNREVIEWED; TR 0 → 8 occurrences). That ID was already cited in another document at 12-22, so the ALL-scope partition and the delta table are unaffected. The headline-zone IDs are unchanged (B4K-01, B4K-03, B4K-17, B4S-01, B4S-13, C1A-02).
- [NUMERICAL_OBSERVATION] Total citation occurrences went from 1721 to 1755. Of the IDs cited both times, 23 changed their count (`delta_reconcile.csv`, `ids_cited_both_with_total_changed`). Every change is in TR. Per PREREG §7.2, count-only changes do not create delta rows.

### 2.4 Per-ID delta against the 12-22 inventory (`delta_vs_1222.csv`, `delta_reconcile.csv`)

- [NUMERICAL_OBSERVATION] **Partition: 0 IDs changed. Citation presence: 0 IDs changed. Status string: 0. Kind: 0.** The transition matrix is diagonal (44/36/174/24/0).
- [NUMERICAL_OBSERVATION] **ID-named owner-decision blocking (OD_BLOCKED): 0 IDs changed.** The same 34 cited IDs are named in the `blocks` items of OD-006, OD-007 and OD-010 as at 12-22. OD-016's `blocks` items name no register ID.
- [NUMERICAL_OBSERVATION] **Family-level AMBIGUOUS mapping (OD_AMBIGUOUS): 81 IDs changed.** These are all 81 rows of `delta_vs_1222.csv`:
  - all 44 cited B4K IDs: `OD-005 OD-008 OD-012` → `OD-005 OD-008 OD-012 OD-014`, from OD-014 item 0, "Planning of B4k OQ5-1 to OQ5-4 before 12-31" (`ODJ#OD-014.blocks[0]; ODM:112`);
  - all 37 cited B6D IDs: `OD-008` → `OD-008 OD-014 OD-015 OD-016`. These come from OD-014 item 1, "Planning of a new B6d X3 joint-limit stage and the B6b redo before 12-31" (`ODJ#OD-014.blocks[1]`); from OD-015 items 0–1, "Final wording of technical-report §10.4 row B6d-S1/2a …" and "Treating the B6d stage-1/2a reproduction gap as closed without qualification …" (`ODJ#OD-015.blocks[0..1]; ODM:122`); and from OD-016 items 0–1 (§2.1; `ODJ#OD-016.blocks[0..1]; ODM:132`).
- [MODEL_ASSUMPTION, procedural] The FAMILY-AMBIGUOUS rule (t1222 §7, unchanged) maps a family token to every cited ID of that family. It is deliberately over-inclusive. The OD-014/OD-015/OD-016 items concern planning, report wording and a reproduction gap, not specific register entries. These 81 rows therefore record a change in *family-level mention*. They do not show that any entry is newly blocked. Which entries, if any, those decisions block is for the owner to decide.
- [NUMERICAL_OBSERVATION] Reconciliation holds (`delta_reconcile.csv`, all results `OK`, byte-identical to revision 1):
  - forward and backward per partition (for example UNREVIEWED 174 − 0 + 0 = 174). The backward check is algebraically the same equation as the forward one ($c_p + \mathrm{out}_p - \mathrm{in}_p = b_p \iff b_p - \mathrm{out}_p + \mathrm{in}_p = c_p$), so it adds no independent evidence. The "both ways" content rests on the row/column-sum checks, the per-file count checks against `partition_totals.csv` on both sides, and the tally's independent presence/partition sets (§3);
  - row and column sums of the matrix equal the 12-22 and current ALL totals;
  - `cited_ids.csv` counts equal `partition_totals.csv` on both sides;
  - TOTAL 278 − 0 + 0 = 278;
  - off-diagonal entries equal PRESENCE|PARTITION rows (0 = 0);
  - non-empty OD_BLOCKED sets 34 − 0 + 0 = 34, and non-empty AMBIGUOUS sets 81 − 0 + 0 = 81.
- [NUMERICAL_OBSERVATION] IDs named only outside `blocks` (`od_named_outside_blocks`) are unchanged from 12-22.

## 3. Controls, tally, reproducibility and immutability (revision-2 re-run)

- [NUMERICAL_OBSERVATION] Negative controls: `CONTROLS: 20/20 detected`, with 0 findings on the uncorrupted baseline copy (`controls.log`, byte-identical to revision 1; `python3 -I sim/lab/release_inventory_r2-t1226-724016/run_controls.py`). C01–C14 and C03b are as at 12-22. The new controls:
  - C15: a flipped baseline partition (B1-01) gives a PARTITION row;
  - C16: an inconsistent baseline total gives D-RECONCILE, exit 3;
  - C17: a removed baseline row (B1-01) gives PRESENCE with `cited_1222 = no`;
  - C18: a stale tag on TR:440 gives T3-STATUS with `od016_deferred = yes` and its `REG:` row;
  - C19: removing `OD-007.blocks[0]` gives an OD_BLOCKED change.
- [NUMERICAL_OBSERVATION] Independent tally: 42 partition cells and 278 per-ID totals compared, 0 differing. The delta presence and partition sets match (0 and 0, 0 differing). Result: `TALLY CHECK: AGREE` (`tally_check.log`).
- [NUMERICAL_OBSERVATION] Run 1 and run 2 (scratch) are byte-identical for all seven CSVs (`run_compare.log`, `cmp` and `shasum -a 256`).
- [NUMERICAL_OBSERVATION] Input hashes: 213 files at start and at end of the revision-2 re-run, 0 changed (`inputs_sha256.txt`, line `## comparison: 213 start, 213 end, 0 changed`). The set includes the drafts, the register, the article, all of `publication/2026-12/`, both owner-decision files, the review records, every t1222-61f333 file (data, sim and research) and the r31/r33p sources of D16. So no draft, register, article, owner-decision file or t1222 artifact was modified during the re-run. The change of base *between* revisions (§0) was external to this task: none of the 13 changed or new files is inside this task's `scope_paths`.
- [NUMERICAL_OBSERVATION] Repository checks on a fresh scratch copy of the tree (`$LAB_SCRATCH/verify_tree_r2`), summary lines only (`repo_checks.txt`): `make verify` gives `SUMMARY: 30 passed, 0 failed`; `make replay-check` gives `REPLAY REGRESSION CHECKS: 82 passed, 0 failed` and `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`; stage0-verify gives VERIFIED OK at both optimization levels, with the negative control passing. All exit 0. These ran on a scratch copy, not on a Git head commit (the workspace has none). Per `AGENTS.md`, the integrating runner must still run all three on the head commit (review R1-F3).

## 4. Deviations and disclosures

1. [MODEL_ASSUMPTION, procedural] **Pre-run seal re-hash.** A first `PREREG.sha256.txt` (`a786647…`) was written when a shell edit had failed silently. Two wording fixes followed: reconciliation item 4, and the CSV count in §10. The C19 definition was also made precise, so that it excludes OD-006, whose item feeds the O-RANGE self-test. The file was then re-hashed to `5b304cb…`. All of this happened **before any run** of the adapted tools. The first hash file was overwritten and is not retained; only its prefix `a786647…` was recorded. The workspace has no Git history, so nothing in the file metadata can show independently that the seal (or the re-seal) came before the first run. That ordering rests on this disclosure. Future tasks should keep superseded seal hashes in full in the REPORT.
2. [MODEL_ASSUMPTION, procedural] Pre-seal inspection is disclosed in PREREG: OD IDs and statuses, ODM headings, register family prefixes, presence-only control fixture checks, and `check_r31.py` lines 1–30 with the r33p TARGET rows. No per-ID current result was seen before the seal.
3. [MODEL_ASSUMPTION, procedural] No code, rule or control of the sealed toolchain (`inventory.py`, `tally_check.py`, `run_controls.py`) was changed after the first run, in any revision. The only post-review script is `oog_od_count.py` (Amendment A-R1), which is outside the sealed toolchain.
4. [MODEL_ASSUMPTION, procedural] `tally_check.py` does not independently recompute owner-decision blocking. The OD_BLOCKED/OD_AMBIGUOUS columns are checked only by the inventory's own reconciliation (§7.3 item 5) and by control C19.
5. [MODEL_ASSUMPTION, procedural] The delta is defined at the ALL scope (PREREG §7). Per-document changes, such as TR newly citing B4S-42, are reported in §2.3 and not as delta rows.
6. [MODEL_ASSUMPTION, procedural] PREREG §7.2's parenthetical on STATUS is loosely worded. It has no effect, because the STATUS flag is computed on the exact status string and its count is 0.
7. [MODEL_ASSUMPTION, procedural] The t1222 per-line conventions carry over: ranges and tags split across a line break are not matched, and the tally shares this convention.
8. [MODEL_ASSUMPTION, procedural] **Revision 2, base change after the seal (2026-12-27).** See §0. The PREREG pre-seal fact about OD-016's absence is superseded. Results are reported at the revision-2 base. Revision-0/1 values that no longer hold (open = 11, B6D AMBIGUOUS set `OD-008 OD-014 OD-015`, 202 hashed files, "OD-016 does not exist", "two decisions opened since 12-22") are withdrawn from this report and replaced by the values above.

## 5. Open questions

- [OPEN_QUESTION] Whether the OD-014/OD-015/OD-016 family-level items should be read as blocking any specific register entries is for the owner. This audit labels them AMBIGUOUS only.
- [OPEN_QUESTION] The rationale expected "at least seven merged register and report corrections". This audit observes no change in any cited ID's register Kind or Status since 12-22, and the same 297 register rows. Whether those corrections changed Scope/Source/Reviews cells or note sections, which this audit does not compare, was not checked.
- [OPEN_QUESTION] Should the S9:92 open count be refreshed to the live value, or explicitly reframed as a dated tally value? That is for the correction-only task and the owner (Amendment A-R1).
- *Closed in revision 2:* the revision-1 question "does OD-016 exist?" is answered at this base (§2.1). The remaining "four versus three" discrepancy with the task text is recorded in §2.1 as an observation.

## 6. Model-assumptions register (neutrality standard §3)

This task introduces and assesses no physical model. The register is filled in to make that explicit.

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | none; bookkeeping on text | NOT APPLICABLE | this report |
| Mathematical model | finite string matching; set partition by register Status; set differences against a committed baseline | NOT APPLICABLE (procedural) | `PREREG.md` §§3–7 |
| Discretization | none | NOT APPLICABLE | — |
| Regulator / cutoff | none | NOT APPLICABLE | — |
| Boundary conditions | document set and baseline fixed in `PREREG.md` §2, §7.1 | COMPUTATIONAL (scope choice) | `PREREG.md` |
| Other numerical choices | Python 3 stdlib; deterministic sort; SHA-256 | COMPUTATIONAL | `inventory.py` |
| Excitation ladder X0–X5 | not applicable | NOT APPLICABLE | — |
| Geometric facets | not applicable | NOT APPLICABLE | — |
| Result type | provenance inventory and delta; not an existence, stability, formation or construction result | — | — |
| Scope sentence (N3) | "This inventory holds for the hashed snapshot (213 files) of the five documents, the register, the owner-decision files, the review records and the t1222 baseline outputs, under the PREREG grammars. It bears on no physical claim or model, and on no open owner decision." | | |

## Amendment A-R1 (2026-12-26, revision 1; values updated at the revision-2 base, 2026-12-27): out-of-grammar owner-decision count tags in S9

*This amendment was added after the inventory output and the first review had been seen. It changes no grammar, rule, control or inventory output. `inventory.py`, `tally_check.py`, `run_controls.py` and the sealed `PREREG.md` are unchanged, and the in-grammar result of §2.2 (0 findings) stands. It is a disclosed observation outside the sealed grammar, prompted by review finding F1. In revision 2 it was moved after §6 and left unnumbered (review R1-F4).*

- [NUMERICAL_OBSERVATION] `SECTION9_DRAFT.md:92` reads, in full: "- **[NUMERICAL_OBSERVATION]** By the tally's mechanical reading, the owner-decision register has [[R:owner_decision_count:open=8]] open and [[R:owner_decision_count:resolved=4]] resolved decisions. [src: tally: register_status_tally.csv#owner_decision_count]". The key of its two machine-readable tags, `owner_decision_count`, is outside the reused t1222 R_TAG grammar (`status_total|meta|check`, `inventory.py:62`). So the inventory neither checked nor counted them, not even as unchecked. Command: `python3 -I sim/lab/release_inventory_r2-t1226-724016/oog_od_count.py` (exit 0, `oog: 2 out-of-grammar R tags, 1 not agreeing with live ODJ (live open=12, resolved=4; 12-22 open=9)`). Output: `out_of_grammar_tags.csv`. A second run into scratch was byte-identical.

| Tag (S9:92) | Tag value | Live `owner-decisions.json` | Cited source `register_status_tally.csv` (t1218) | 12-22 (t1222 REPORT §2.2 heading, OD-005 … OD-013) | Verdict |
|---|---|---|---|---|---|
| `owner_decision_count:open` | 8 | 12 (OD-005 … OD-016) | 8 | 9 | **DIFFERS from live** |
| `owner_decision_count:resolved` | 4 | 4 (OD-001 … OD-004) | 4 | — (not recorded) | agrees |

- [NUMERICAL_OBSERVATION] The tag agrees with the CSV it cites (rows 123–124: open 8, resolved 4). It disagrees with the live owner-decision files. The open count was already stale at 12-22, when 9 decisions were open.
- [NUMERICAL_OBSERVATION] Discriminating control for `oog_od_count.py`, run on a scratch copy of its four inputs at the revision-2 base: `open=12` gives `AGREES_LIVE`; `open=11` and `open=99` give `DIFFERS_FROM_LIVE`. (Commands: sim README, "Amendment A-R1".) The revision-1 result "open=11 → AGREES_LIVE" was specific to the revision-1 base, where 11 decisions were open. The reviewer independently reports that the sealed inventory does not detect an `open=99` corruption, which confirms that the tag class is outside the grammar.
- [DERIVATION] Premises: (i) S9:92 already attributes the values to the tally ("By the tally's mechanical reading, …") and cites the t1218 tally CSV, but phrases them as the register's present state ("the owner-decision register has … open"), with no date; (ii) the live register has 12 open; (iii) the cited CSV says 8. Conclusion: S9:92's `open=8` is a **stale tally-derived count presented as the register's current state**. It is a candidate correction target for the later correction-only task. Two candidate corrections: refresh the count from the live files, or keep the tally value and state its date or snapshot (the tally attribution itself is already there). Choosing between them is for that task and the owner. This audit does not edit the draft. The `resolved=4` tag needs no change on this evidence.
- [MODEL_ASSUMPTION, procedural] Scope (N3): this is a provenance and count observation about one draft line. It is not a Kind/Status disagreement with the claims register, so it is not added to `tag_mismatches.csv`, whose sealed definition covers register Kind/Status only. It resolves no owner decision, and it says nothing about physics, any model or the foundational hypothesis.
- [OPEN_QUESTION] Other S9 or report tag families outside the t1222 grammars were not systematically enumerated beyond `[[R:…]]`. A future PREREG could add a generic "unknown tag key" scan as a control class.
