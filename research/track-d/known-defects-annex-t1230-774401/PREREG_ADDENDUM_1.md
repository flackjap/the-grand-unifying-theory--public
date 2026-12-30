# PREREG addendum 1 (revision r1): known-defects annex (task t1230-774401)

**Dated:** 2026-12-30 (revision r1, after the cross-provider review of r0). Its SHA-256 is in `PREREG_ADDENDUM_1.sha256.txt`.
**Status of the original seal:** `PREREG.md` is unchanged. Its SHA-256 (`PREREG.sha256.txt`) still matches.
**Blindness disclosure:** this addendum is **not blind**. It was written after the r0 run, which read every item's quoted text, the record rationales and the primary evidence, and after the reviewer's findings F1–F5 were read. Every rule below is a post-seal change and is disclosed as such. The item set (PREREG §2, 33 items) is **unchanged**. No acceptance criterion, threshold or bound is changed: the B1 bound stays at 0.003%, and the persistence and verdict vocabularies are unchanged.

## A1. Correction of a false pre-seal statement (review F1)

PREREG §1 says that `sim/lab/d2_r31_b6dalg-t1226-cf809a/edits.py` is not in the snapshot. **That statement is false for this snapshot.** The file is present, 19,586 bytes. The r0 builder's own `items.csv` note field recorded `edits.py present in snapshot: True`, and the r0 result misquoted that as `False`. Why the r0 directory listing showed otherwise was not determined. As a result, the six OD016 entries in r0 that said "no recorded correction" were wrong.

**Rule A1.**
- For OD016-L440, L445, L477, L683, L793 and L1117, the recorded correction is `TR_EDITS[line][1]` from `edits.py`. For L1117 the second same-line edit, `TR_EDITS_EXTRA[1117]`, is also recorded.
- The values are obtained by parsing `edits.py` with `ast` and evaluating only whitelisted top-level string assignments: constants, names, `+`, `%`, tuples, dicts, the file's own lambda `C`, and the `.lower()` method. The file is never imported or run.
- `TR_EDITS[line][0]`, the "old" substring, must equal the ledger `check_string` exactly and must occur on the recorded live line. Otherwise the build reports an error.
- `edits.py` is added to the pinned input list.
- **Caveat, carried verbatim:** the line of `docs/lab/D2_R32_REPORT.md` that states these held proposals "predate stage 5a/5b and must be restated to the seven-cell state before they are applied" is quoted with its locator in each OD016 entry. The annex does not use the seven-cell restatement: the task does not name it as a correction source.

## A2. C2 r3 PC proposals for DIV items (review F4)

**Rule A2.** If a ledger item has an empty `new_string` and its `string_origin` reads `recorded(PROPOSED_CORRECTIONS.md PC-xx old)`, the builder looks for the ledger row with `item_id == PC-xx`. That row must have the same `target_file`, the same `target_line_recorded` and the same `check_string_sha256`. If it does, its non-empty `new_string` is the recorded correction, with locator `ledger.csv:N#new_string`, and the source type is recorded as `pc-cross-reference`.
- This applies to DIV-1 (PC-02c), DIV-3 (PC-04a) and DIV-4 (PC-08).
- A scope caveat is quoted verbatim, with its locator, from `research/track-d/D1-r25-records-c2r3-t1227-9152cc/REPORT.md`. It is the line that names the divergence, which may involve more parts than the one PC proposal.

## A3. Primary checks (review F3)

1. **B1 items read the correction text.** The recorded correction is split into propositions using a fixed phrase table:

   | phrase in the correction | proposition | primary predicate |
   |---|---|---|
   | "at the endpoint" / "at the final time" | holds at the end | endpoint below the bound |
   | "but not at every sample" | not at every sample | some sample at or above the bound |
   | "largest sampled excursion exceeded" | max exceeds | max over samples above the bound |
   | "less than X%" / "below X%" | bound value | X equals the bound in the defective text |
   | "also" (L2V-TR:743) | also under perturbed controls | the same predicates hold in every perturbed control |
   | the words "only", "never" or "always", or "at every sample" not preceded by "not" | exclusivity / universality | the predicate must hold in the data; "only at the end" is contradicted when an interior sample is below the bound |
   | any other number followed by `%` | numeric claim | must equal the bound, or a primary value to the decimals written |

   - **CONFIRMED:** at least one proposition is recognized, every recognized proposition holds, and the defective text is contradicted (PREREG §5).
   - **DISPUTED:** any recognized proposition fails.
   - **NOT-DETERMINED:** no proposition is recognized.
2. **S2 checks fail closed.** If any required primary file is missing, or a required column or row is missing, the verdict is CORRECTION-NOT-DETERMINED. The required files are the live TR and register, `data/lab/b6d/stage2d/ladder.csv`, `data/lab/b6d/stage2d/ck_rows.csv`, `data/lab/b6d/stage2c/ladder.csv` and `data/lab/b6c/configs.csv`.
3. **S2 provenance comes from the item's own record.** Every substring checked must occur verbatim in that item's own correction, quoted text or rationale. The r0 pooling of other items' texts is removed.
4. **N8-S2-L73 gains these checks:**
   - CR:563 contains `G_r40` and `B6C-03`;
   - `data/lab/b6c/configs.csv` has grid `G_r40` with `Lrho` = 40;
   - TR:369 contains neither `stage2c` nor `stage2d`;
   - TR:377 contains `stages 2c and 2d`;
   - `stage2d/ladder.csv` has `S125_H20` with `s` = 1.25 and `h` = 0.2.
5. **The stage-2d grid set is read from `data/lab/b6d/stage2d/ladder.csv`,** which has all 9 grids × 2 boundary conditions, instead of the 4-grid `ck_rows.csv`. The required result is 9 grids × 2 BCs with `conv` = 1, h ∈ {0.16, 0.2, 0.25} and s ∈ {1, 1.25, 1.5}. `ck_rows.csv` is still used for the numeric `Lrho` = 96 and `Lz_req` ∈ {100, 120} values that the L71 correction asserts. Both files are pinned.

## A4. Independent tally (review F5)

`tally.py` now reads the class of the three added items from `items_n78.csv` itself: the row whose `item` ends with `-<item>`, column `tier`. Any item found in neither `blockers.csv` nor `items_n78.csv` gets class `MISSING-RECORD`, and the comparison fails. There is no default class.

## A5. Added negative controls (all must be detected)

10. **B1 correction mutated:** the L2V-CR:446 correction text in a copy of `items.csv` is changed to an exclusive claim with a false percentage → DISPUTED.
11. **S2 solver file removed:** `data/lab/b6d/stage2d/ladder.csv` is deleted in a scratch root → N8-S2-L70/L71/L73 are NOT-DETERMINED.
12. **CR:563 `G_r40` removed** in a scratch copy → N8-S2-L73 DISPUTED.
13. **`stage2d/` appended to TR:369** in a scratch copy → N8-S2-L73 DISPUTED.
14. **An item removed from the `blockers.csv` copy for the tally** → the tally reports `MISSING-RECORD` and the comparison reports a mismatch.
15. **`edits.py` correction mutated** in a scratch copy → the correction re-read check reports the OD016 item.

## A6. Annex generation (review F4)

`ANNEX.md` is generated by `annex.py` from `items.csv` and `primary_checks.csv`. For each of the 33 items it gives:
- the location;
- the quoted text (verbatim) and its SHA-256;
- the persistence;
- the class;
- the source record line;
- the recorded correction, or the verbatim recorded reason with "no recorded correction";
- the text the correction replaces, where it is recorded;
- the gating owner decision or checker as recorded, noting where the source field ends without terminal punctuation;
- for ERROR-FOUND items, the verdict.

Every section carries a classification label.
