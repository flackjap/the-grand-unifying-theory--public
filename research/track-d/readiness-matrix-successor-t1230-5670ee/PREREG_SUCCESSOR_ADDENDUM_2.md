# PREREG_SUCCESSOR Addendum 2 (t1230-5670ee, revision 2), 2026-12-30. POST-COLLECTION, reporting and verification only

**Disclosure.** I wrote this addendum in revision 2, after the N7/N8 verdict rows had been read (revision 0) and after the second cross-provider review (findings R1–R3). It is post-collection. It changes **no** class rule, **no** N7/N8 vocabulary mapping (S2, S4), **no** tie rule (S3), **no** attribution rule (S6) and **not** the sealed S5 extraction: the `OD-\d+` pattern still decides which OPEN ODs an N7/N8 item carries, and that set still enters the class calculation and the counterfactual map exactly as before. What it changes is what is *exported* about that extraction, plus the tally checks and controls. `PREREG_SUCCESSOR.md` and Addendum 1 are unchanged and their seals are re-verified on every run.

Its effect is shown in `data/lab/readiness_matrix_successor-t1230-5670ee/rule_comparison_addendum2.csv`. That file compares a run with `--a2-off`, which reproduces the revision-1 output format, against the production run. `run_all.sh` fails unless (a) `matrix.csv`, `class_changes.csv`, `od_dependency.csv`, `items.csv`, `class_vs_r3.csv` and `totals.csv` are byte-identical, and (b) in `blockers.csv` and `items_n78.csv` the only differences are the appended columns and the `record_evidence` cells of N7/N8 items, each of which was a 240-character prefix of the new full value.

Scope (N3): procedural bookkeeping only. Nothing here clears anything for release, changes a review status, resolves an owner decision, or says anything about physics, any model or the foundational hypothesis.

## F1. Complete source field (review R1)

S5 requires non-OD text to be quoted verbatim. Revision 1 cut the `record_evidence` cell of N7/N8 items to 240 characters, so S5 was not met. From now on the cell holds `N7/N8 blocker field: ` followed by the **complete** N7 `blocker` / N8 `gating_pin_or_od` field. `items_n78.csv` gains a column `source_blocker_field` that holds the complete field for all 42 rows.

## F2. Exported reading of the OD reference (review R1). No class effect

The following columns are appended to `items_n78.csv` and `blockers.csv`. For items that are not N7/N8 items, `blockers.csv` holds `n/a`.

- `od_ids_sealed_s5`: the ids matched by the sealed `OD-\d+` pattern. These are the ones used for classes.
- `od_ids_grouped_shorthand`: ids written in grouped shorthand. Each match of `OD-(\d+)((?:/\d+)+)` is expanded to `OD-<n>` for each number. This is reporting only and has no class effect.
- `source_denies_direct_od_coverage`: `yes` if and only if the lower-cased field contains the literal `no open od covers`, otherwise `no`.
- `od_reference_reading`:
  - `NO-OD-REFERENCE` if neither id list is non-empty.
  - `INDIRECT-PER-SOURCE` if an id is present and the source denies direct coverage.
  - `DIRECT-PER-SOURCE` if an id is present and there is no denial.

  An `INDIRECT-PER-SOURCE` item still carries its sealed S5 OPEN ODs in `open_ods` and in `blocking`. The reports must describe those ODs as a **sealed-regex assignment that the source itself qualifies as indirect**, not as direct item-level gating.

`blockers.csv` also gains `blocking_assignment`. Its value is `ASSIGNED` if `blocking` is not `none`, and `UNASSIGNED-NO-OD-OR-CHECKER-RECORDED` otherwise. The column records only what the records contain. It does not infer a missing decision or checker.

## F3. Tally (review R2)

`tally_n78.py` now:
- compares `source` against the source it derives from the verdict file;
- rejects duplicate item keys, both in its own recomputation and in `items_n78.csv`, before it builds any dictionary;
- recomputes the F1/F2 columns independently;
- checks that every N7/N8 row of `blockers.csv` has the complete field in `record_evidence` and has the F2 columns;
- checks `blocking_assignment` against `blocking` on every blocker row.

## F4. Controls

- **NC21**: change the `source` cell of the first `items_n78.csv` row of a baseline copy to the other source. The tally must exit 1.
- **NC22**: duplicate the first `items_n78.csv` data row in a baseline copy. The tally must exit 1.
- **NC23**: in a scratch copy of the N8 verdict file, delete the parenthetical `(OD-006/007/010/017 are ID-level ODs on S2 cited register entries)` from every row. The affected items must change `open_ods` and `od_reference_reading`, and `blockers.csv` must change.
- **NC24**: in a scratch copy, delete only the phrase `no OPEN OD covers these S2 lines directly ` from every row. The affected items must change `od_reference_reading` from `INDIRECT-PER-SOURCE` to `DIRECT-PER-SOURCE` while `open_ods` stays the same. This shows that the reading does not come from the id extraction itself.

Detection is the stated exit code or the stated change.
