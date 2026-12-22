# Release-readiness inventory and inline-tag audit, as of this snapshot (task t1222-61f333)

Author: Claude (research-author role), 2026-12-22. Status of this report: UNREVIEWED (fresh-session Claude review per the task). Rules: `PREREG.md`, sealed before the first real run (SHA-256 `bb1414db5adf53565b4ce4009b5fa7379edce0316c5205f10fae8a1b8ff42086`, `PREREG.sha256.txt`). Data: `data/lab/release_inventory-t1222-61f333/`. Code and commands: `sim/lab/release_inventory-t1222-61f333/README.md`.

**N3 scope sentence (applies to every statement below).** These results hold only for the five listed documents, the claims register and the two owner-decision files with the SHA-256 values in `inputs_sha256.txt`, under the grammars and rules fixed in `PREREG.md`. They are text and provenance bookkeeping. They say nothing about physics, the correctness of any model or the foundational Dynamic-Space Hypothesis. They change no register cell, re-adjudicate no review record and resolve no owner decision, including OD-008 (review ordering) and OD-009 (whether same-provider material may enter the 12-28 package).

## 1. Question and pre-stated conditions

[MODEL_ASSUMPTION, procedural] Question, success and failure conditions are those of `.lab/TASK.json`, restated in `PREREG.md` §1 before any run. The live `CLAIMS_REGISTER.md` Status column is the sole authority for status; daily reports, advisor notes, lab state summaries and PR titles were not read as evidence.

## 2. Results

All numbers below are [NUMERICAL_OBSERVATION]s from `python3 -I sim/lab/release_inventory-t1222-61f333/inventory.py` (files `partition_totals.csv`, `cited_ids.csv`, `tag_mismatches.csv`, `od_blocks.csv`). Scope: this snapshot only.

### 2.1 Partition of draft-cited register IDs

The register entry table has 297 rows. 278 distinct IDs are cited (tag or prose, ranges expanded) by at least one of the five documents; 0 cited IDs are absent from the register.

| Scope | CROSS-PROVIDER | SAME-PROVIDER-ONLY | UNREVIEWED | CONTESTED-OR-RETRACTED | NOT-IN-REGISTER | Total |
|---|---|---|---|---|---|---|
| All documents | 44 | 36 | 174 | 24 | 0 | 278 |
| Technical report (TR) | 42 | 36 | 172 | 24 | 0 | 274 |
| Popular article (ART) | 29 | 22 | 28 | 3 | 0 | 82 |
| Section 1 draft (S1) | 3 | 2 | 12 | 0 | 0 | 17 |
| Section 2 draft (S2) | 6 | 3 | 38 | 0 | 0 | 47 |
| Section 9 draft (S9) | 0 | 0 | 17 | 0 | 0 | 17 |
| Article headline zones | 6 | 0 | 0 | 0 | 0 | 6 |

- [NUMERICAL_OBSERVATION] Each cited ID is in exactly one partition; each row's partitions sum to its total (`partition_totals.csv`).
- [NUMERICAL_OBSERVATION] CONTESTED-OR-RETRACTED = 23 RETRACTED IDs (B2-32 … B2-41, B4S-32 … B4S-35, B6-17, B6-18, C1A-25 … C1A-31) plus C1A-14 (`UNREVIEWED · CONTESTED`). The 3 such IDs in the article are cited only through `[withdrawn: …]` tags, which the audit found consistent with RETRACTED status (§2.3).
- [NUMERICAL_OBSERVATION] The six article headline-zone IDs are B4K-01, B4K-03, B4K-17, B4S-01, B4S-13, C1A-02, all `REVIEWED-CROSS-PROVIDER`.
- [NUMERICAL_OBSERVATION] Section 9 cites register IDs only in prose: the ranges B6D-04 … B6D-12 and B6D-13 … B6D-20 in its OD-006/OD-007 bullets (17 IDs).
- [NUMERICAL_OBSERVATION] Total citation occurrences over all documents: 1721 (`cited_ids.csv`, column `total`; tag + prose mentions, range members counted once each).

### 2.2 Owner-decision blocks (open decisions OD-005 … OD-013)

[MODEL_ASSUMPTION, procedural] Mapping only from each open decision's `blocks` field, per `PREREG.md` §7. Verbatim items and locators: `od_blocks.csv`; per-ID strings: `cited_ids.csv` columns `od_blocked`, `od_ambiguous`.

- [NUMERICAL_OBSERVATION] 34 cited IDs are named as blocked (ID or explicit range):
  - OD-006, "Register promotion of B6D-13…B6D-20 (D1)" (`ODJ#OD-006.blocks[0]; ODM:22`): 8 IDs, all UNREVIEWED.
  - OD-007, "Register promotion of B6D-04…B6D-12 (D1)" (`ODJ#OD-007.blocks[0]; ODM:32`): 9 IDs, all UNREVIEWED.
  - OD-010, items 0–2 (`ODJ#OD-010.blocks[0..2]; ODM:62`): B6D-29 … B6D-37, B4K-22 … B4K-26, B4K-36 … B4K-38, and B4K-25 by name. Of these 17 distinct IDs, 7 are SAME-PROVIDER-ONLY (B4K-22 … B4K-25, B4K-36 … B4K-38) and 10 are UNREVIEWED (B4K-26, B6D-29 … B6D-37). B4K-25 is named under two items.
- [NUMERICAL_OBSERVATION] Family-level items, labelled AMBIGUOUS and not mapped to specific IDs: OD-005 ("Final wording of the B4k results …"), OD-012 ("Review-status labelling of the B4k part of Section 3 …"), each over all 44 cited B4K IDs; OD-008 ("Promotion of the same-provider B4k and B6d entries cited by the drafts") over all 81 cited B4K and B6D IDs. The rule does not interpret OD-008's qualifier "same-provider", so its AMBIGUOUS label is deliberately over-inclusive.
- [NUMERICAL_OBSERVATION] Eight items are SECTION-OR-WORDING-LEVEL (no ID, no family token): OD-006[1], OD-007[1], OD-008[0], OD-009[0], OD-011[0], OD-011[1], OD-012[1], OD-013[0]. They are recorded in `od_blocks.csv` and not mapped to IDs.
- [NUMERICAL_OBSERVATION] IDs named in an open decision's question/significance/options but not in its `blocks`: B4K-27 (OD-008), B6C-12 (OD-006, OD-007, OD-008), B6D-25 (OD-013). Listed in `od_named_outside_blocks`; informative only, not counted as blocks.
- [NUMERICAL_OBSERVATION] For every open decision, the JSON `blocks` items joined by "; " equal the ODM `- **Blocks:**` line (`json_md_consistent = yes`, 16/16 items).

### 2.3 Tag audit

- [NUMERICAL_OBSERVATION] Kind/Status-bearing tags checked against the live register: 823 report-form `[reg: ID; KIND; STATUS]` tags in TR, 20 in S1, 25 in S2; in S9, 11 `[fam: …]` tags and 8 `[[R:…]]` count tags (one further `[[R:meta:rows_unknown_status=0]]` tag has no live comparator under the PREREG rules and is recorded as unchecked). Article: 98 `reg`, 45 `reg-unrev` and 3 `withdrawn` tags against the status, marker and headline-zone rules. 241 `[unreg: …]` tags (TR 170, S1 47, S2 24) were checked for naming a registered ID. One TR line (1045) carries the grammar template `[reg: ID; KIND; STATUS]` and is recorded as TEMPLATE.
- [NUMERICAL_OBSERVATION] **Findings: 0.** No Kind or Status disagreement, nonexistent ID, malformed tag, registered ID inside `[unreg: …]`, article eligibility violation, missing UNREVIEWED marker, or headline-zone violation (`tag_mismatches.csv` has only its header). There is therefore nothing to hand to a later correction task from this audit.
- [NUMERICAL_OBSERVATION] Section 9's snapshot-dated aggregates (297 rows; 190 UNREVIEWED, 2 `UNREVIEWED · CONTESTED`, 37 SAME, 45 CROSS, 23 RETRACTED; family max/all tags) agree with the live register at this snapshot.
- [DERIVATION] Premises: the 14 pre-registered controls (§3) are detected, and the audit rules are applied to every tag occurrence matched by the PREREG grammars. Conclusion: a zero-finding result is not caused by inert rules for the corruption classes the controls exercise. It does not show that tags outside the grammars (e.g. a tag split across lines that also escapes the T4/A4 opener scan) are absent; the opener scan found none.

### 2.4 Citation weight (to inform, not decide, review ordering)

[NUMERICAL_OBSERVATION] Most-cited non-cross-provider IDs (total occurrences over all five documents; article occurrences in brackets), from `cited_ids.csv`:
- SAME-PROVIDER-ONLY: B6C-12 32 (6), B4K-25 28 (8), B6-02 21 (3), B4K-32 17 (1), B4K-29 16 (1), B6-03 16 (6), B4K-22 14 (3), B4K-33 14 (1).
- UNREVIEWED: B6D-17 30 (4), B6D-16 29 (4), B6D-31 29 (5), B6D-05 24 (0), B6-01 23 (4), B6D-19 23 (3), B6D-33 22 (2), B6D-04 21 (2), E2S-09 21 (0).

[MODEL_ASSUMPTION, procedural] These counts are offered as one input to the ordering of the next cross-provider reviews. They do not decide it; ordering is owner decision OD-008, which remains open.

## 3. Controls, reproducibility and immutability

- [NUMERICAL_OBSERVATION] Negative controls: 15/15 checks detected (C01–C14 plus the C03 partition side-check), each by its named rule at the injected location, with 0 findings on the uncorrupted baseline copy (`controls.log`; `python3 -I sim/lab/release_inventory-t1222-61f333/run_controls.py`).
- [NUMERICAL_OBSERVATION] Independent tally: 42 partition cells and 278 per-ID totals compared, 0 differ, "TALLY CHECK: AGREE" (`tally_check.log`).
- [NUMERICAL_OBSERVATION] Run 1 and run 2 give byte-identical `cited_ids.csv`, `tag_mismatches.csv`, `partition_totals.csv`, `od_blocks.csv` (`run_compare.log`; run 2 written to scratch, compared with `cmp` and `shasum -a 256`).
- [NUMERICAL_OBSERVATION] 145 input files hashed at start and end (the five documents, all of `publication/2026-12/`, both owner-decision files, `sim/lab/d3_article/README.md`, all files under `docs/research/review-records/`); 0 changed (`inputs_sha256.txt`, comparison line).

## 4. Deviations and disclosures

1. [MODEL_ASSUMPTION, procedural] `tally_check.py` was corrected once after its first run: it read the Status from the second-to-last `split('|')` field, which is the Reviews / PRs cell because each row ends with `|`. Its first run therefore reported spurious "UNKNOWN" statuses. The fix (field `[-3]`, commented in the code) is a bug fix in the second tally's own parser. No rule, partition, control or output of `inventory.py` changed, and the corrected tally agrees exactly. Disclosed as a deviation from "write once".
2. [MODEL_ASSUMPTION, procedural] Pre-seal inspection (tag-shape counts, register header, owner-decision texts) is disclosed in `PREREG.md`. No per-ID result was seen before sealing.
3. [MODEL_ASSUMPTION, procedural] `run_compare.log` is produced by a shell loop (`cmp`, `shasum`), not by a committed script; the exact command is in the task's `commands_run`.
4. [MODEL_ASSUMPTION, procedural] Per-line extraction: ranges and tags are matched within one physical line. A range split across a line break would not be expanded. The independent tally uses the same per-line convention, so it cannot detect this case. None was observed in the tag/opener scans.

## 5. Limitations and open questions

- [OPEN_QUESTION] Reconstructing the exact 12-21-cutoff state of these documents and the register is not possible from this workspace (no Git history) and was not attempted. The inventory is labelled "as of this snapshot", which already contains today's merged correction and drafting tasks and not the deferred D2 r25 patch (t1222-1f7457).
- [OPEN_QUESTION] The task rationale mentions OD-014. Neither `owner-decisions.json` nor `OWNER_DECISIONS.md` in this snapshot contains an OD-014, so it was not mapped. Whether it exists elsewhere is unknown here.
- [OPEN_QUESTION] Whether OD-008's family-level block ("same-provider B4k and B6d entries cited by the drafts") should be read as covering exactly the SAME-PROVIDER-ONLY B4K/B6D IDs is an interpretation left to the owner; this report labels it AMBIGUOUS.
- [MODEL_ASSUMPTION, procedural] IDs of families outside the fixed prefix list would be missed; the prefix list equals the families present in the register at seal time.
- [MODEL_ASSUMPTION, procedural] "Cited" includes prose mentions (e.g. Section 9's OD bullets, TR editorial notes), not only support tags. A per-ID split into tag and mention counts is in `cited_ids.csv` for readers who want the narrower notion.

## 6. Model-assumptions register (neutrality standard §3)

This task introduces and assesses no physical model. The register is filled to make that explicit.

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | none; bookkeeping on text | NOT APPLICABLE | this report |
| Mathematical model | finite string matching, set partition by register Status | NOT APPLICABLE (procedural) | `PREREG.md` §§3–7 |
| Discretization | none | NOT APPLICABLE | — |
| Regulator / cutoff | none | NOT APPLICABLE | — |
| Boundary conditions | document set fixed in `PREREG.md` §2 | COMPUTATIONAL (scope choice) | `PREREG.md` §2 |
| Other numerical choices | Python 3 stdlib; deterministic sort; SHA-256 | COMPUTATIONAL | `inventory.py` |
| Excitation ladder X0–X5 | not applicable | NOT APPLICABLE | — |
| Geometric facets | not applicable | NOT APPLICABLE | — |
| Result type | provenance inventory; not an existence, stability, formation or construction result | — | — |
| Scope sentence (N3) | "This inventory holds for the hashed snapshot of the five documents, the register and the owner-decision files, under the PREREG grammars; it bears on no physical claim or model and on no open owner decision." | | |
