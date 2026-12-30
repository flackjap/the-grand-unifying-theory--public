# REPORT: known-defects annex (t1230-774401), revision r1

## Pre-registration
- **PREREG.md** (SHA-256 `eeca1d16…fac7`, sealed 2026-12-30 08:14 UTC) is unchanged and still matches its seal.
- **Post-seal rules** are in `PREREG_ADDENDUM_1.md` (`445261e8…ce15`, 08:30 UTC) and `PREREG_ADDENDUM_2.md` (hash in its `.sha256.txt`). Both are dated and disclosed as **not blind**: they were written after the r0 run and the r1 review.
- **The item set (33) is unchanged.** No threshold is changed.

**Command.** Run from the repository root:

```
sh sim/lab/known_defects_annex-t1230-774401/run_all.sh
```

It runs these steps twice, byte-compares the outputs and writes `ANNEX.md`:
1. build;
2. primary checks;
3. independent tally;
4. comparison;
5. 15 controls;
6. annex generation.

## Results [NUMERICAL_OBSERVATION, command above]

**Items.** 33/33 were built with 0 build errors. All 25 pinned input hashes match, at start and at end.
- Every source-record locator was verified.
- Every recorded correction's "old" text occurs on the recorded live line. The build reports an error otherwise.

**Persistence.** 31 PRESENT, 2 AMBIGUOUS, 0 ABSENT, 0 MOVED.
- **L2V-TR:92:** the short anchor also occurs at TR:743.
- **R24-L1424:** the string occurs at CR:1125, 1161 and 1424. Its source ledger also says AMBIGUOUS, while `blockers.csv` says PRESENT. This is reported, not resolved.

**Corrections.** 22 of the 33 items have a recorded correction (r0: 13).
- **OD016 items (6):** `edits.py` `TR_EDITS[line][1]` (review F1). OD016-L1117 also carries `TR_EDITS_EXTRA[1117]`. Each carries the verbatim restatement caveat from `docs/lab/D2_R32_REPORT.md:61`.
- **DIV-1, DIV-3, DIV-4:** the C2 r3 proposals PC-02c, PC-04a and PC-08, cross-referenced via `ledger.csv:21`, `:17` and `:19` (review F4). Each carries a verbatim scope caveat from `research/track-d/D1-r25-records-c2r3-t1227-9152cc/REPORT.md:135`, `:140` and `:144`. DIV-4 and PC-08 are the same string on the same line.
- **No recorded correction (11):** S9-OPEN8, the nine N5 units and R24-L1424. Their recorded reasons are quoted verbatim.

**Primary checks.** 8/8 are CORRECTION-CONFIRMED, now under the Addendum 1 §A3 rules.
- **B1 items:** the correction text is split into propositions, and each proposition is checked against `data/lab/b1/original.txt:35-43`, `timeseries.csv` and `summary.csv`.
- **S2 items:** these fail closed. Each substring is drawn only from the item's own record. Each item is checked against the live TR/CR lines, `data/lab/b6d/stage2d/ladder.csv` (9 grids × 2 BCs, all `conv`=1, h ∈ {0.16, 0.2, 0.25}, s ∈ {1, 1.25, 1.5}), `stage2d/ck_rows.csv` (`Lrho` 96; `Lz_req` 100, 120), `stage2c/ladder.csv` (S125_H20 with both BCs) and `data/lab/b6c/configs.csv` (G_r40, `Lrho`=40).

**Independent tally.** 0 mismatches. The tally now reads the class of the three added items from `items_n78.csv` (`tier`) and has no default class.

**Controls.** 15/15 detected (`controls.log`). The new ones are C10–C15: a mutated B1 correction becomes DISPUTED; a removed solver file becomes NOT-DETERMINED; G_r40 removed at CR:563 becomes DISPUTED; `stage2d/` appended at TR:369 becomes DISPUTED; a tally missing record becomes MISSING-RECORD plus a mismatch; a mutated edits.py correction is detected.

**Determinism.** Both runs are byte-identical, including ANNEX.md (`run_compare.log`).

**Repository checks** (summary lines only; Python 3.14.8; the `g++ --version` call failed in the sandbox with an xcrun cache-permission error):
- `make verify`: SUMMARY: 30 passed, 0 failed.
- `make replay-check`: REPLAY REGRESSION CHECKS: 82 passed, 0 failed. BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed. The `--self-test-fail` run exited with status 1 on the single-field corruption, as required.

## Response to review r0
- **F1 (critical), fixed.** The r0 statement that `edits.py` is absent was false: the file is present. r0's own `items.csv` said `True`, and the r0 result misquoted it as `False`. Corrected in Addendum 1 §A1. `build.py` now extracts the edits through a whitelisted `ast` evaluation, so the file is never imported or run. `edits.py` is pinned.
- **F2 (major), fixed.** Both checks were run; see above.
- **F3 (major), fixed.** All four flaws are addressed (Addendum 1 §A3, Addendum 2). Reviewer controls A–D are now pre-registered controls C10–C13, and all are detected.
- **F4 (major), fixed.** `ANNEX.md` is generated per item, with all objective fields, the PC cross-references and the classification labels.
- **F5 (minor), fixed.**
  - The tally reads `items_n78.csv` itself.
  - The post-seal changes are now in the dated addenda.
  - `correction_old` is a column and is shown in the annex as *Replaces*.
  - Source fields that end without terminal punctuation are marked "(source field ends here)". For example, the `blockers.csv` gating of L2V-TR:92 and L2V-TR:743 ends in "frozen by the r", verbatim.

## Disclosed deviations and limitations
1. **Post-seal, non-blind rules** (Addenda 1 and 2). The r0 note about two fixes to my own checker still applies: they are superseded by Addendum 1 §A3.3/§A3.4.
2. **Bugs found and fixed in r1, all in my own code** (not evidence):
   - The first r1 run gave all five B1 items CORRECTION-NOT-DETERMINED. The cause was a `%`-format bug in my values string, reported as an operational failure.
   - It gave N8-S2-L73 CORRECTION-DISPUTED. The cause was the provenance of my own absence substrings (Addendum 2).
   - Control C14 first reported NOT-DETECTED. My mutation matched the wrong `blockers.csv` row prefix: the first column is `severity_rank`. I fixed the mutation, not the tally.
3. **The OD016 corrections are recorded five-cell texts.** The quoted caveat says they must be restated to the seven-cell state before they are applied. The annex does not use any restatement: the task does not name it as a source.
4. **For N8-S2-L73 the record gives a revision instruction, not finished wording.** Only its factual premises were checked.
5. **The B1 bound is 0.003%,** relative to Q(t=0), as in the defective text. "Perturbed controls" means the summary.csv cases with amplitude > 0, excluding the baseline.
6. **Shared-code boundary.** `controls.py` reuses `build.edits_data` to re-read `edits.py` corrections; this is not part of the independent tally. `tally.py` shares no code with `build.py`, but it consumes the needle spec that `build.py` writes (PREREG §6).

## Model-assumptions register (neutrality §3)

| ID | Assumption | Kind | Used for | Status |
|---|---|---|---|---|
| MA-1 | The snapshot files are authentic. | MODEL_ASSUMPTION | all items | pinned by SHA-256, start and end equal |

No physical model is introduced or assessed.
