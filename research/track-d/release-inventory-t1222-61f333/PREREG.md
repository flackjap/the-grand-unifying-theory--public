# PREREG — release-readiness inventory and inline-tag audit (task t1222-61f333)

Author: Claude (research-author role), 2026-12-22. Sealed by SHA-256 in `PREREG.sha256.txt` before the first run of `inventory.py` on the real inputs. Any later change is listed under "Deviations" in `REPORT.md`.

**Nature.** [MODEL_ASSUMPTION, procedural] Text and provenance bookkeeping on finite documents at this snapshot. Scope (N3): every result holds only for the listed input files with the SHA-256 values recorded in `data/lab/release_inventory-t1222-61f333/inputs_sha256.txt`, under the grammars and rules below. It says nothing about physics, any model's correctness or the foundational Dynamic-Space Hypothesis, changes no register cell, re-adjudicates no review record and resolves no owner decision.

**Disclosure of pre-seal inspection.** To fix the grammars, the author looked at: the register header, status rule and table header; `sim/lab/d3_article/README.md`; the open/resolved owner-decision texts; counts of tag *shapes* in the five documents (IDs replaced by a placeholder); the Section 9 draft's tag forms. No per-ID status, partition, mismatch or count result was computed before sealing.

## 1. Question

For every claims-register ID cited by the five documents below: its live Kind and Status, its status partition, which open owner decision names it as blocked, how much text cites it; and whether every inline tag that carries a Kind or Status agrees with the live register.

**Success** = all task success criteria (TASK.json) met. **Failure** = any task failure criterion, in particular an undetected control, an unexplained tally difference, non-identical reruns, or any changed input hash.

## 2. Document set (fixed)

| Key | Path |
|---|---|
| TR | `publication/2026-12/TECHNICAL_REPORT.md` |
| ART | `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md` |
| S1 | `research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md` |
| S2 | `research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md` |
| S9 | `research/track-d/D2-section9-t1218-fb2b1d/SECTION9_DRAFT.md` |

Authorities (read only): `publication/2026-12/CLAIMS_REGISTER.md` (REG), `docs/research/owner-decisions.json` (ODJ), `docs/research/OWNER_DECISIONS.md` (ODM).

Hashed inputs (start and end): the 5 documents, REG, ODJ, ODM, every other file in `publication/2026-12/`, `sim/lab/d3_article/README.md`, and every file under `docs/research/review-records/` (read never; hashed only to prove byte-immutability).

## 3. Register parsing

- The entry table is the block of lines starting at the line `| ID | Claim | Kind | Scope | Source | Status | Reviews / PRs |`, skipping the separator, and continuing while lines start with `|`. Cells are split on `|` outside `$…$` and `` `…` `` (same splitter as `sim/lab/d1_register/check_register.py`). A row needs 7 cells and an ID matching `^[A-Z0-9]+(-[A-Za-z0-9]+)+$` after stripping `*`.
- Kind = cell 3, Status = cell 6, whitespace-collapsed. Allowed statuses: `UNREVIEWED`, `UNREVIEWED · CONTESTED`, `REVIEWED-SAME-PROVIDER`, `REVIEWED-SAME-PROVIDER · CONTESTED`, `REVIEWED-CROSS-PROVIDER`, `REVIEWED-CROSS-PROVIDER · CONTESTED`, `RETRACTED`. Any other value → rule **R-STATUS** error (non-zero exit). A repeated ID → rule **R-DUP** error (non-zero exit). Exactly one table header is required (**R-TABLE**).

## 4. Citation extraction (all documents)

- Family prefixes (fixed): `B1 B2 B4K B4S B6 B6C B6D C1A C1N E2S J1R`. ID regex: `\b(B4K|B4S|B6C|B6D|B6|B1|B2|C1A|C1N|E2S|J1R)-(\d+)\b`.
- Ranges: `X-a R X-b` or `X-a R b`, with R one of `…`, `...`, `–` (en dash), optional spaces; expanded inclusively with the zero-padding width of `a`. A range counts one citation for each member; the endpoints are not counted twice.
- Every occurrence anywhere in a document's text counts (tags, prose, tables, code spans, comments). Per ID and document: `tag` = occurrences inside a `[reg: …]`, `[reg-unrev: …]` or `[withdrawn: …]` tag; `mention` = all other occurrences (including range members); `lines` = distinct lines.
- An ID is **cited** if `tag + mention > 0` in at least one document.
- Article headline zone (from `sim/lab/d3_article/README.md`): lines before the first `## ` heading; the `## Conclusions` section up to the next level-1/2 heading; and all lines between `<!-- HEADLINE-BEGIN -->` and `<!-- HEADLINE-END -->` inclusive. Flag `headline` = the ID occurs on a headline-zone line.

## 5. Partitions (exactly one per cited ID, from the live Status)

| Partition | Live status |
|---|---|
| CROSS-PROVIDER | `REVIEWED-CROSS-PROVIDER` |
| SAME-PROVIDER-ONLY | `REVIEWED-SAME-PROVIDER` |
| UNREVIEWED | `UNREVIEWED` |
| CONTESTED-OR-RETRACTED | any status containing `CONTESTED`, or `RETRACTED` |
| NOT-IN-REGISTER | ID has no register row |

Totals per partition: over all cited IDs, per document (IDs cited in that document), and for the article headline zone.

## 6. Tag-audit rules

Report-form tags (TR, S1, S2, S9): `\[reg: ([^;\]]+); ([^;\]]+); ([^\]]+)\]` (one ID, Kind, Status).
- **T1-NONEXISTENT**: ID has no register row.
- **T2-KIND**: Kind ≠ live Kind.
- **T3-STATUS**: Status ≠ live Status (exact string after whitespace collapse).
- **T4-MALFORMED**: an opener `[reg:` / `[reg-unrev:` / `[withdrawn:` on a TR/S1/S2/S9 line that does not parse as a report-form tag. Exception: the literal ID field `ID` (grammar documentation) is recorded as TEMPLATE, not a finding.
- **T5-UNREG-REGISTERED**: an `[unreg: X]` tag whose X matches the ID regex and has a register row.

Article tags (ART), per the d3 README:
- **A1-STATUS**: `[reg: ID, …]` with an ID that is missing or whose status is not exactly `REVIEWED-SAME-PROVIDER` or `REVIEWED-CROSS-PROVIDER`.
- **A1-HEADLINE**: `[reg: …]` inside a headline zone with an ID whose status is not exactly `REVIEWED-CROSS-PROVIDER`.
- **A2-STATUS**: `[reg-unrev: …]` with an ID whose status is not exactly `UNREVIEWED`.
- **A2-MARKER**: `[reg-unrev: …]` not immediately followed (optional whitespace) by `[UNREVIEWED – not eligible for release text]`.
- **A2-HEADLINE** / **A3-HEADLINE**: `reg-unrev` / `withdrawn` tag inside a headline zone.
- **A3-STATUS**: `[withdrawn: ID]` with status ≠ `RETRACTED`.
- **A4-MALFORMED**: an article opener `[reg`/`[withdrawn` not matching `\[(reg|reg-unrev|withdrawn): ID(, ID)*\]`.

Section 9 aggregate status tags (S9 only; they carry a Status):
- **S-FAM-ALL**: `[fam: F; all: S]` fails if some live row of family F has status ≠ S.
- **S-FAM-MAX**: `[fam: F; max: S]` fails if the highest status of family F on the ladder UNREVIEWED (incl. `UNREVIEWED · CONTESTED`) < REVIEWED-SAME-PROVIDER < REVIEWED-CROSS-PROVIDER (RETRACTED rows ignored; `· CONTESTED` suffix ignored for the level) differs from S.
- **S-TOTAL**: `[[R:status_total:S=N]]` fails if the live count of status S ≠ N; `[[R:meta:rows_parsed=N]]` and `[[R:check:status_totals_sum=N]]` fail if the live row count ≠ N.

Every failure is a **finding for a later correction task** (file:line, tag text, live value). Nothing is fixed here. Each finding is classified `STALE-AGAINST-LIVE-REGISTER` (tag value differs from live value), `NONEXISTENT-ID`, `ELIGIBILITY` (article A-rules) or `MALFORMED`. For S9, whose header declares a dated snapshot, aggregate findings are additionally labelled `SNAPSHOT-DATED-TEXT`. No finding is adjudicated as to which side is right; the register is the authority by assumption.

## 7. Owner-decision mapping

- Open decisions = entries with `status: OPEN` in ODJ; ODM must list the same set under `## Open` (else **O-SET** error).
- Each open decision's `blocks` field is split into items (JSON list; or a string holding a list literal; else one item). The matching `- **Blocks:**` line of ODM is located (locator `ODM:line`); equality of its `; `-joined text with the items is recorded per decision (`json_md_consistent`).
- Item classification: **ID-NAMED** if it contains an ID or range (§4 regexes); every named ID maps to that decision with the verbatim item and locator `ODJ#OD-nnn.blocks[i]; ODM:line`. **FAMILY-AMBIGUOUS** if it names no ID but names an artifact family token `\b(B1|B2|B4k|B4s|B6|B6c|B6d|C1a|C1n|E2s)\b` (case-sensitive; mapped to the upper-case prefix); every *cited* ID of that family gets `AMBIGUOUS:OD-nnn` with the verbatim item. Otherwise **SECTION-OR-WORDING-LEVEL**, recorded per decision and not mapped to any ID.
- Text outside `blocks` (question, significance, options) is never used for mapping; IDs named there are listed separately as `named_outside_blocks` (informative only).
- Range self-test (built into `inventory.py`, runs every time): the verbatim ODJ range in OD-006 must expand to exactly B6D-13 … B6D-20 (8 IDs, both endpoints), and `B4K-22…27` to B4K-22 … B4K-27 (6 IDs). Failure → **O-RANGE** error.

## 8. Independent tally (`tally_check.py`)

Written separately, sharing no code with `inventory.py`: naive `split('|')` register reading with Status = second-to-last cell; ID finding by a hand-written scanner (no shared regex constants); range expansion by string splitting. It recomputes the per-document and headline-zone distinct-ID totals per partition and the per-ID total citation counts, and compares them with `partition_totals.csv` and `cited_ids.csv`. Any difference is reported and must be explained, or the criterion is unmet.

## 9. Negative controls (`run_controls.py`; scratch copies under `$LAB_SCRATCH`)

Each control copies the inputs to a scratch root, applies one corruption, runs `inventory.py --root <copy>`, and passes only if the named rule fires on the injected location (or the named structural error makes the run exit non-zero) and the same rule does not fire there on the uncorrupted baseline copy.

| # | Corruption | Must be detected by |
|---|---|---|
| C01 | stale Status in one TR report tag | T3-STATUS |
| C02 | stale Kind in one TR report tag | T2-KIND |
| C03 | nonexistent ID `B6D-999` in a TR report tag | T1-NONEXISTENT (and partition NOT-IN-REGISTER) |
| C04 | ART `reg-unrev` on a REVIEWED entry | A2-STATUS |
| C05 | ART `reg` on an UNREVIEWED entry inserted in a headline zone | A1-HEADLINE |
| C06 | ART `reg` on a REVIEWED-SAME-PROVIDER entry in a headline zone | A1-HEADLINE |
| C07 | off-by-one (exclusive upper bound) in range expansion, in a scratch copy of `inventory.py` | O-RANGE (exit ≠ 0) |
| C08 | duplicated register row | R-DUP (exit ≠ 0) |
| C09 | changed byte in one hashed input after the start hashes | H-CHANGED (`--verify-hashes` exit ≠ 0) |
| C10 | `[unreg: ID]` naming a registered ID in S1 | T5-UNREG-REGISTERED |
| C11 | ART `withdrawn` on a non-RETRACTED entry | A3-STATUS |
| C12 | ART `reg-unrev` with its UNREVIEWED marker removed | A2-MARKER |
| C13 | S9 `[fam: B1; all: …]` set to a wrong status | S-FAM-ALL |
| C14 | stale Status in an S2 report tag | T3-STATUS |

All 14 must be detected. An undetected control is an unmet criterion and is not repaired after the fact.

## 10. Output schema (`data/lab/release_inventory-t1222-61f333/`)

- `inputs_sha256.txt`: `## start` and `## end` blocks of `sha256  path`, then a comparison line.
- `cited_ids.csv`: `id,kind,status,partition,TR_tag,TR_mention,TR_lines,ART_…,S1_…,S2_…,S9_…,total,headline,od_blocked,od_ambiguous,od_named_outside_blocks` (od fields: `OD-nnn{verbatim item @ locator}` joined by ` | `).
- `tag_mismatches.csv`: `rule,class,doc,file,line,tag,live_value`.
- `partition_totals.csv`: `scope,partition,distinct_ids` for scope ∈ {ALL, TR, ART, S1, S2, S9, ART_HEADLINE}, plus `tags_checked` and `findings` rows per rule.
- `od_blocks.csv`: per open decision and item: classification, IDs, locator, json_md_consistent.
- `tally_check.log`, `controls.log`, `run_compare.log`.

Sorting: IDs by family then number; all outputs deterministic (no timestamps, no absolute paths).
