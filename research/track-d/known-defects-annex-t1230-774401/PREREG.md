# PREREG — Known-defects and corrections annex (task t1230-774401)

**Sealed:** 2026-12-30, before any item's quoted text, record rationale or primary evidence was read. Its SHA-256 goes in `PREREG.sha256.txt`.
**What was read before the seal:** `.lab/TASK.json`, `AGENTS.md`, the neutrality standard, the column header of `blockers.csv` and its `item` and `verdict_or_severity` columns (for the item list only), the column headers of `items_n78.csv` and of the readiness-matrix `items.csv`, file listings of directories, and SHA-256 values of the input files.
**Scope (N3):** this concerns the text and provenance of the provisional drafts only. It makes no claim about physics, any model class or the foundational hypothesis. Classes and severities are carried as recorded and are not re-adjudicated.

## 1. Inputs and pins

Pinned by the task and checked before the seal (all matched):

| file | SHA-256 |
|---|---|
| `data/lab/readiness_matrix_successor-t1230-5670ee/blockers.csv` | `5cb85afc491d84d1b0fd01c43d937e63789aec546f1c5d344da8653a4aa868b2` |
| `data/lab/readiness_matrix_successor-t1230-5670ee/items_n78.csv` | `cc89d1e8eb9648c1300e130aea23f5f43b777ab7267d7d996d3bae6178fa57fb` |
| `publication/2026-12/CLAIMS_REGISTER.md` | `602c821b49537f62d34b6d32cff70240246e8f9a378ba46c081ae1b16a88ac68` |
| `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md` | `409aa61ac79daa5fe374360601d1918ba044e07171992c91e8d8930cb308250e` |
| `publication/2026-12/TECHNICAL_REPORT.md` | `2ae5bb61cb4373e117b9a3b21bbf1cb996e5230bd0e01bd553d12044edc1d6e1` |

Also pinned at the start (observed values, not task-given): the Section 1, 2 and 9 drafts, the readiness-matrix `items.csv` and `REPORT.md`, plus every other file the scripts read. The full list goes in `inputs_sha256_start.txt` and is recomputed at the end (`inputs_sha256_end.txt`). A mismatch is reported, not overridden.

**Disclosed before the seal:** the task names `sim/lab/d2_r31_b6dalg-t1226-cf809a/edits.py` as a source of correction wording. That file is **not in the snapshot**: the directory holds only `README.md` and `check_r31.py`. Any correction that would have come only from `edits.py` is reported as "no recorded correction (edits.py absent from snapshot)" unless the same wording appears verbatim in another permitted record field.

## 2. Item set (fixed)

These 33 items are fixed. None is added or dropped after the seal without a dated, disclosed addendum.

- **ERROR-FOUND (8):** L2V-CR:446, V3S-ART:57, L2V-ART:57, L2V-TR:92, L2V-TR:743, N8-S2-L70, N8-S2-L71, N8-S2-L73
- **S1 (2):** PC-08, S9-OPEN8
- **MISSING-PREMISE (10):** C1N-04-CELL, N5-U019, N5-U020, N5-U031, N5-U032, N5-U035, N5-U044, N5-U047, N5-U048, N5-U051
- **S2 (10):** DIV-3, DIV-4, R24-L1424, DIV-1, OD016-L440, OD016-L445, OD016-L477, OD016-L683, OD016-L793, OD016-L1117
- **NEEDS-REWORDING (3, named in the readiness-matrix successor report):** C1A08-REG, S1-L46, S2-L69

## 3. Persistence rule

- **Target file:** the file the committed record names for the item: the technical report, the article, the claims register, or the Section 1, 2 or 9 draft.
- **Needle** (the quoted defective text), in this order of preference:
  1. a verbatim string that a committed record field gives for the item (the readiness-matrix `items.csv` or `items_n78.csv`, or the source record named in `source_record_line`);
  2. if no record gives a verbatim string, the full text of the target-file line at the recorded line number. The item is then flagged `needle_source=line-only`, a weaker check that is disclosed per item.
- **Count:** exact byte-substring occurrences of the needle across the whole target file, on a line-by-line basis. For multi-line needles, occurrences in the full text.
  - 0 occurrences → **ABSENT**
  - ≥2 occurrences on different lines → **AMBIGUOUS**
  - exactly 1, on the recorded line → **PRESENT**
  - exactly 1, on another line → **MOVED** (the new line is reported)
- The **quoted-text hash** is the SHA-256 of the needle's UTF-8 bytes.
- **Class** is carried as recorded (`verdict_or_severity` in `blockers.csv`; NEEDS-REWORDING for the 3 added items).

## 4. Correction sourcing

Corrected wording is taken only from committed record fields: `replacement`, `proposed_wording`, the prepared edits in `edits.py` (absent, see §1), and the C2 r3 PC proposals as quoted in the ledgers. It is copied byte for byte, and its SHA-256 and locator (file:line) are recorded. Where no wording was recorded, the record's rationale is quoted verbatim with its locator, followed by "no recorded correction". The author writes no replacement wording.

The **gating OD or checker** is copied as recorded (`od_ids_sealed_s5` and related fields). The OD-006 entries for S2-L70, S2-L71 and S2-L73 are qualified as *indirect*, as the 12-30 matrix records.

## 5. Primary-evidence check (8 ERROR-FOUND items only)

- **Primary evidence** means archived data, the cited source text, or committed solver output. It does not include the scripts of the record under check, which are neither imported nor copied.
- **Value comparison:** for each item, the value or text that the correction asserts is extracted from the recorded correction. The corresponding value is then read directly from the primary file, at a stated locator (file plus line, or column/row).
  - **CORRECTION-CONFIRMED:** the primary value equals the corrected value. Strings and integers must match exactly. Decimals must agree to the number of decimal places written in the correction (rounding half away from zero), *and* the primary value must contradict the defective text, or the defect is a provenance or wording defect whose fix the primary source directly supports.
  - **CORRECTION-DISPUTED:** the primary value contradicts the corrected value under the same rule.
  - **CORRECTION-NOT-DETERMINED:** the primary evidence is not in the snapshot, no recorded correction exists, or the correction asserts nothing that can be checked against primary data. It is never CONFIRMED by default.
- Every verdict records the locator and the command that produced it.

## 6. Independent tally

`tally.py` is written separately and imports nothing from `build.py`. It uses a different algorithm (it reads raw bytes and locates line boundaries itself, with no `str.splitlines`). From the same item→needle/target/line inputs that `build.py` writes to scratch, it recomputes persistence, the needle SHA-256 and the class. The class is re-read independently from `blockers.csv` with its own parser. Agreement is required on every item. Any disagreement is reported and explained.

## 7. Negative controls (on mutated scratch copies; all must be detected)

1. **Corrupted needle:** one character of a PRESENT target line is changed → ABSENT.
2. **Moved line:** the line is moved elsewhere in the file → MOVED.
3. **Duplicated string:** the needle line is appended a second time → AMBIGUOUS.
4. **Swapped correction text:** two items' corrections are swapped → detected by the correction-hash or locator check against the record.
5. **Fabricated source-record locator:** a locator is changed to a line that does not contain the item ID or the correction → detected.
6. **Dropped item:** one item is removed from the item list → item-set check fails (≠33 or set mismatch).
7. **Flipped primary-evidence value:** a primary value in a scratch copy is changed for a CONFIRMED item → the verdict must become DISPUTED. If no item is CONFIRMED, the control is run on the check function with a synthetic CONFIRMED case and reported as such.
8. **Mutated input:** one byte of a scratch copy of a pinned input is changed → hash-pin check fails.
9. **Tally disagreement injection:** one persistence value in a copy of `items.csv` is altered → the comparison reports a mismatch.

## 8. Determinism

`run_all.sh` runs the full pipeline twice into separate scratch directories and compares every output byte for byte (`run_compare.log`). Input hashes are taken at the start and at the end.

## 9. Failure handling

A timeout or tool failure that leaves any item without a verdict is reported as an operational failure, never as evidence about the defect or its correction.
