# PREREG — publication-readiness matrix and release-blocker list (task t1229-1678d3)

Author: Claude (research-author role), 2026-12-29. Sealed by SHA-256 in `PREREG.sha256.txt` before any file exists under `sim/lab/readiness_matrix-t1229-1678d3/` or `data/lab/readiness_matrix-t1229-1678d3/`. Seal time is written in `PREREG.sha256.txt`. Any later rule change goes into a separately sealed, dated `PREREG_ADDENDUM_<n>.md`, disclosed as post-collection.

**Nature and scope (N3).** [MODEL_ASSUMPTION, procedural] Bookkeeping of draft text, provenance and review records at this snapshot only. No statement about physics, any model or the foundational Dynamic-Space Hypothesis. The matrix clears nothing for release, changes no review status, resolves no owner decision, and edits no input. A readiness class named "READY-…" is a bookkeeping label under the rubric below, **not release clearance**.

**Authorities (from the task).** [MODEL_ASSUMPTION] The snapshot is authentic. The claims register, the committed review records and the owner-decision files are the sole authorities for review status and decision state. An unrecorded handoff approval counts as OPEN. An OD id that is not a key of `docs/research/owner-decisions.json` does not exist for this task (pre-seal fact: the file holds OD-001 … OD-017; OD-005 … OD-017 are `OPEN`; OD-018 … OD-020, mentioned in the task rationale, are **absent**).

**Pre-seal inspection (disclosed).** Before sealing, the author read: the task file; the neutrality standard; release-inventory r2 PREREG §§1–10 and the register-parsing part of its `inventory.py` (lines 40–180); the heading lists of the five documents; the column headers and verdict-value counts of every verdict file in §1 (including the non-HOLDS rows of the four verification files, ~20 rows); the column headers and the severity/persistence counts of the 12-27 ledger and the verdict/outcome/OD counts of the r2 `verdicts.csv` and `blockers.csv`; the OD ids, statuses and `blocks` items (truncated) of `owner-decisions.json` and the `##`/`###` headings of `OWNER_DECISIONS.md`; the `task_author_provider`, `reviewer_provider`, `independence`, `verdict`, `integrated_revision` fields of the section-read records in §3.3; and the scope lines of the corresponding PREREG files. No per-row partition, persistence status, worst verdict, blocker or class was computed before sealing.

## 1. Corpus (exact; nothing else is read)

Documents (rows are built from these):
- TR `publication/2026-12/TECHNICAL_REPORT.md`
- ART `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md`
- S1 `research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md`
- S2 `research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md`
- S9 `research/track-d/D2-section9-t1218-fb2b1d/SECTION9_DRAFT.md`

Authorities: REG `publication/2026-12/CLAIMS_REGISTER.md`; ODJ `docs/research/owner-decisions.json`; ODM `docs/research/OWNER_DECISIONS.md`.

Defect sources:
- L1 (12-27 ledger) `data/lab/prereview_defects-t1227-9a6c4f/ledger.csv`
- L2V (12-28 ledger r2 verdicts) `data/lab/prereview_defects_r2-t1228-1494b9/verdicts.csv`
- L2B (12-28 ledger r2 checker blockers) `data/lab/prereview_defects_r2-t1228-1494b9/blockers.csv`
- V1 `data/lab/c1n04_xverify-t1228-9656a5/verdicts.csv` (per-claim/per-sentence, t1228-9656a5)
- V2 `data/lab/c1n01_priorart-t1228-20156b/sentence_verdicts.csv` (t1228-20156b)
- V3 `data/lab/b2b1_xverify-t1228-a581a6/claim_verdicts.csv` and V3S `…/sentence_verdicts.csv` (t1228-a581a6; per its REPORT line 3 the sentence file refers to ART)
- V4 `data/lab/c1a_b1_xverify-t1229-41a940/claim_verdicts.csv` and V4S `…/sentence_verdicts.csv` (t1229-41a940, includes C1A-08 NEEDS-REWORDING)

Review records read: the files in §3.3 and every `*.json` in `docs/research/review-records/` directories `t1227-9a6c4f`, `t1228-1494b9`, `t1228-9656a5`, `t1228-20156b`, `t1228-a581a6`, `t1229-41a940` (existence and verdict only; a missing directory is recorded as `no committed review record`, not as a failure of the source).

Input hashes: SHA-256 of exactly the files above (and the scripts' own files are not inputs), at start and end, in `input_hashes_start.txt` / `input_hashes_end.txt`.

## 2. Rows

- **TR:** one row per heading line matching `^#{1,3} ` (the `#` title row is called `TR:preamble`). Span = heading line to the line before the next such heading (or EOF). Row id `TR:<line>:<heading number or text>`.
- **ART:** row `ART:preamble` = lines 1 to the line before the first `## ` heading (includes the `#` title), then one row per `## ` heading (span as above). This includes `Conclusions` and `What this draft does not yet support`.
- **S1, S2, S9:** one row per draft, span = whole file.

## 3. Columns of `matrix.csv`

1. `row_id, doc, path, heading, line_start, line_end`.
2. **Cited IDs.** Every ID occurrence in the span by the release-inventory r2 grammar (ID regex, ranges `…`, `...`, `–` expanded inclusively with first-number width; every occurrence counts). Distinct IDs, sorted, `;`-joined.
3. **Partition counts** over the distinct cited IDs, from the live REG entry table (single header `| ID | Claim | Kind | Scope | Source | Status | Reviews / PRs |`, 7 cells, `$`/backtick-aware split, whitespace-collapsed Status): `n_cross` (REVIEWED-CROSS-PROVIDER without CONTESTED), `n_same` (REVIEWED-SAME-PROVIDER without CONTESTED), `n_unrev` (UNREVIEWED without CONTESTED), `n_contested_retracted` (CONTESTED anywhere, or RETRACTED), `n_not_in_register`.
4. **Section-level cross-provider read** (§3.3): record id(s) or `none`.
5. **Worst live verdict** (§4) with its record line `<file>:<csv line>`; `none` if none.
6. **Live ledger defects** (§5): `<item>@<persistence>` list.
7. **Blocker** (§6) and **readiness class** (§7).

### 3.3 Section-read mapping (fixed)

A row has a section-level cross-provider read if a task below maps to it, and that task's highest-revision record file has `verdict = accept` and `independence = cross-provider` (recomputed by the script; if not, `none`). Mapping by the scope statements of the tasks' PREREGs (pre-seal read):

| Task (record dir) | Rows |
|---|---|
| t1224-7274e3 | TR §§3.1, 3.2, 3.3, 3.7, 3.8, 3.10, 3.11, 4.1, 4.2, 4.8, 7.7 |
| t1218-812684 | TR §§3.4, 3.5, 3.6, 3.9, 3.12, 7.8 |
| t1218-b9a6ae | TR §§3.13–3.23, 7.4 (the OD-012 "non-blind audit (F1)" question applies; recorded in the blocker column via §6) |
| t1218-51f576 | TR §§4.3–4.7, 7.2, 7.3 |
| t1219-0062fc | TR §§4.10–4.20, 7.5, 7.6, 7.7 |
| t1221-0513dd | TR §§7.1, 7.9, 7.10, 7.11, 7.12 |
| t1219-5baaf4 | TR `## 8.` and §§8.1–8.6 including 8.3a |
| t1222-755f26 | TR `## 6.` and §§6.1–6.7 (numerical re-verification of Section 6) |
| t1223-96f0ef | TR `## 10.` and §§10.1–10.5 |
| t1224-9232a3 | TR `## 11.` and §§11.1–11.9 |
| t1224-887bd5 | S1, S2 |
| t1217-d9fe6b, t1223-e46c1c | every ART row |

Every other row (TR preamble, Outline, the `## 3.`, `## 3 (continued)`, `## 4.`, `## 4 (continued)`, `## 7.` intro rows, §4.9, S9) has `none`. A read records existence of a record only; it is not a claim that the current text equals the revision read (limitation L-READ).

## 4. Verdicts (per-claim and per-sentence)

Verdict order (worst first): ERROR-FOUND > MISSING-PREMISE > NEEDS-REWORDING > CONFIRMED-WITH-CORRECTION > CONFIRMED-WITH-QUALIFICATION > all others (CONFIRMED, HOLDS-AS-WORDED, FAITHFUL, NOT-APPLICABLE). Only the first five are "non-trivial" and are attached to rows.

- **Line-located verdicts** (L2V; V1 rows whose `source_locator` is `<path>:<line>`; V2 `location`; V3S `line` → ART; V4S `line` → ART): attached to the row whose span contains the recorded line, provided the persistence check (§5) gives PRESENT; if MOVED, to the row containing the found line. ABSENT verdicts are not live and are not attached (they are listed in `verdict_persistence.csv`). AMBIGUOUS and NOT-STRING-CHECKABLE verdicts are attached at the recorded line, marked as such.
- **Check string per verdict:** L2V → `correction_old` if non-empty, else `anchor`; V2 → line hash `line_sha256_of_sed_output_incl_LF` (SHA-256 of the line plus `\n`); V4S → `sentence` substring (and `sha256` reported); V1, V3S → none (NOT-STRING-CHECKABLE).
- **Per-claim verdicts** (V3, V4; V1 rows whose target is a register cell): attached to every row citing that ID (V1 `C1N-04-CELL` → ID `C1N-04`), as live per record (a register cell is not string-checked; limitation L-CELL).
- The record line is `<file>:<n>` with `n` the 1-based physical CSV line (header = 1).

## 5. Ledger defects and persistence

Items: every L1 row; every L2V row with verdict ERROR-FOUND or NEEDS-REWORDING. For each, exact-substring search of the check string (L1 `check_string`; L2V as in §4) in the item's target file, per physical line:
- **PRESENT**: found on the recorded line (L1 `target_line_recorded`; L2V `line`).
- **MOVED**: not on the recorded line, found on exactly one other line.
- **AMBIGUOUS**: not on the recorded line, found on two or more lines.
- **ABSENT**: found nowhere.
- **NOT-STRING-CHECKABLE**: empty check string.
For line-hash checks (V2): PRESENT if the recorded line's hash matches; MOVED if exactly one other line matches; AMBIGUOUS if more; ABSENT if none.
An item is **live** if its persistence is PRESENT, MOVED, AMBIGUOUS or NOT-STRING-CHECKABLE (the last two conservatively). L1's own `live` field is reported beside it, not substituted. L1 severity is from its `severity` column; L2V items have no severity column and are carried by verdict.

## 6. Blockers

For each live item, the blocker is taken only from record fields:
- L1: `blocking_od` if it is an OD id (validated against ODJ; must be `OPEN` to block); else `none`; `blocker_evidence` is quoted as the checker evidence.
- L2V items: every L2B row with the same `path`,`line`,`verdict` and `outcome = LIVE-BLOCK` gives a checker (`check`) and `governing_od`. If `governing_od` is an OD id, the blocker is that OD; if it is `none (no governing open OD)`, the blocker is `checker:<check>` (frozen checker, no OD). `ADDS-FAILURE` rows are reported as context but are not blockers (the check already fails). `NOT-TRIGGERED` rows do not block.
- V-file verdicts: `none` (the files name no blocker).
- **Section-level OD blocks:** an OPEN decision's `blocks` item that contains `technical report`/`technical-report`/`report` and `§…` section numbers maps to the TR rows with those numbers (`§N` or `## N.` maps to the row `## N.` and all its `N.x` rows; ranges `a.b–a.c` expanded); an item containing `article` and `§N` maps to ART row `## N.`. **ID-level OD blocks:** an OPEN decision's `blocks` item that names cited IDs (grammar of §3.2) blocks rows citing those IDs whose partition is not CROSS-PROVIDER.
- Any OD id in any blocker field that is not a key of ODJ → structural error **UNKNOWN-OD** (exit 3). An OD id that exists but is not OPEN does not block (reported).

`blockers.csv` lists every live item with verdict ERROR-FOUND or MISSING-PREMISE, or ledger severity S1 or S2: `item, source_record_line, file:line (found), verdict_or_severity, persistence, blocking (OD id / checker / none), unblock (quoted record text: OD question title or L2B check name; else 'none recorded')`, sorted by severity (S1/ERROR-FOUND, then MISSING-PREMISE, then S2), then file, line.

## 7. Readiness rubric (exactly six classes; precedence top-down, first match wins)

1. **BLOCKED-BY-LIVE-ERROR** — the row has a live ERROR-FOUND verdict or a live S1 ledger item with persistence PRESENT or MOVED.
2. **BLOCKED-BY-OWNER-DECISION (OD ids)** — the row has a live item (any of ERROR-FOUND, MISSING-PREMISE, NEEDS-REWORDING, S1, S2) blocked by an OPEN OD, or a section-level or ID-level OD block (§6).
3. **BLOCKED-BY-FROZEN-CHECKER-NO-OD (checker)** — the row has a live item with an L2B `LIVE-BLOCK` checker and no governing OD.
4. **NOT-DETERMINED** — the row has a live ERROR-FOUND/S1 item that is AMBIGUOUS or NOT-STRING-CHECKABLE, or a live MISSING-PREMISE/NEEDS-REWORDING/S2 item with no recorded blocker, or a cited ID not in the register.
5. **READY-WITH-DISCLOSED-LIMITATION** — none of the above, but at least one of: a cited ID not CROSS-PROVIDER; no section-level cross-provider read; a live S3/S4 item; a CONFIRMED-WITH-CORRECTION or CONFIRMED-WITH-QUALIFICATION verdict. (Assumption: the inline tags disclose the status; the tag audit itself is the release inventory's job and is not re-run — limitation L-TAG.)
6. **READY-AS-LABELLED** — all cited IDs CROSS-PROVIDER (or none cited), a section-level cross-provider read exists, no live item of any kind.

## 8. Independent tally

`tally.py` shares no code with `matrix.py`: own register reader (split on ` | ` with `$`/backtick state tracked character by character in a different loop structure), own ID scanner (token walk, not the shared regexes), own heading reader and own substring/hash search. It recomputes, per row, the five partition counts and, per ledger/verdict item, the persistence status, and writes `independent_tally.csv`. A comparison writes AGREE/DISAGREE per row and per item. Any disagreement is reported in REPORT.md, not reconciled silently.

## 9. Negative controls (on scratch copies under `$LAB_SCRATCH/readiness_controls/`)

| # | Corruption | Detected iff |
|---|---|---|
| NC1 | REG copy: status of the first cited CROSS-PROVIDER ID (sorted) changed to `UNREVIEWED` | some row's `n_cross` decreases and `n_unrev` increases versus baseline |
| NC2 | V2 copy: the first `HOLDS-AS-WORDED` verdict changed to `ERROR-FOUND` | the row containing that line gets worst verdict ERROR-FOUND |
| NC3 | L1 copy: an extra row with check string `ZZQ-INJECTED-FAKE-DEFECT-0001`, severity S1, target TR line 1 | its persistence is ABSENT and no row becomes BLOCKED-BY-LIVE-ERROR because of it; plus NC3b: same string also injected into a TR copy at line 1 → PRESENT and `TR:preamble` becomes BLOCKED-BY-LIVE-ERROR |
| NC4 | TR copy: the heading line `### 3.9 Limitations` deleted | the row set differs from baseline (row for §3.9 missing) |
| NC5 | L1 copy: first row's `blocking_od` set to `OD-099` | exit 3 with UNKNOWN-OD |
| NC6 | copy of `matrix.csv` with one byte changed | `verify_hashes.py` against `SHA256SUMS.txt` rejects it (and accepts the uncorrupted copy) |

All six (seven checks with NC3b) must be detected; an undetected control is an unmet criterion.

## 10. Runs

`run_all.sh` from the repository root: hash start → run 1 to `data/lab/readiness_matrix-t1229-1678d3/` → tally + compare → controls → run 2 to scratch → `cmp` of all outputs → `run_compare.log` → hash end → `SHA256SUMS.txt` of the outputs. Outputs are deterministic (no timestamps, no absolute paths). Mandatory repo checks run only on a scratch copy of the tree; only summary lines are recorded.
