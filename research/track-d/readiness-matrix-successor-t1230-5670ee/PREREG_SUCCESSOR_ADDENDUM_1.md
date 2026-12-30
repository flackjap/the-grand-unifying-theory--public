# PREREG_SUCCESSOR Addendum 1 (t1230-5670ee, revision 1), 2026-12-30. POST-COLLECTION, procedural only

**Disclosure.** I wrote this addendum in revision 1, after the N7/N8 verdict rows had been read in revision 0 and after the cross-provider review (findings R1–R5). It is therefore post-collection. It changes **no** class rule, **no** N7/N8 vocabulary mapping (S2, S4), **no** tie rule (S3), **no** blocker rule (S5) and **no** attribution rule (S6). It changes only how controls and the independent tally are executed. Its effect on classes is shown in `data/lab/readiness_matrix_successor-t1230-5670ee/rule_comparison_addendum1.csv`, which has to show every production output byte-identical, and `run_all.sh` fails if it does not. `PREREG_SUCCESSOR.md` is unchanged, and its seal is re-verified on every run.

Scope (N3): procedural bookkeeping only. Nothing here clears anything for release, changes a review status, resolves an owner decision, or says anything about physics, any model or the foundational hypothesis.

## E1. Control copies are not compared against the unmutated r3 baseline (review R2)

**Observed failure (revision 0, reproduced by the reviewer).** NC7a, NC9 and NC10 are inherited. Each mutates a scratch copy so that, by design, some class or persistence differs from the unmutated snapshot. The successor's S6 check compares every run against the *committed* r3 `matrix.csv` and counts an unattributed class difference as a run failure (exit 1). The inherited assertions require exit 0, so the three controls were reported as missed even though their mutations had the intended effect.

**Amendment.** `matrix.py` gains a flag `--control-copy`, which `controls.py` passes for every scratch-copy run. With the flag, the two S6 comparisons against committed r3 (unattributed change, and "removing all N7/N8 effects does not restore r3") are still computed and printed, tagged `[control copy, not counted]`, but they do not add to the exit status. Everything else is unchanged, including the structural exit 3. Production runs (`run 1`, `run 2`, regression) never pass the flag, so the production attribution check keeps full force. The inherited control assertions are unchanged.

**Rule comparison.** `run_all.sh` also runs the unmutated snapshot with `--control-copy`. Every output file must be byte-identical to `run 1` (`rule_comparison_addendum1.csv`).

## E2. Implementation of the S7 independent tally (review R1)

- `tally.py` (the inherited copy) recomputes the r3-rule persistence of every prior N4/N6 item as before. It then calls `tally_n78.py`, which shares no code with `matrix.py`. `tally_n78.py` re-derives S2–S5 for every N7/N8 row from the raw verdict files, the current manuscripts, the claims register and `owner-decisions.json`, and applies the S4 override to those independently computed prior states. It then compares every new and overridden item's persistence with `items.csv`, and every column of `items_n78.csv`.
- Attribution checks, from `matrix.csv` spans and cited ids, the committed r3 `matrix.csv` and `class_changes.csv`: (a) the row set equals r3; (b) the rows of `class_changes.csv` equal the rows whose class differs from r3; (c) every row without an N7/N8 effect has its r3 class; (d) for every changed row, the set of attributing item ids equals the independently computed N7/N8 effect set, and the r3 and successor classes are recorded correctly. In addition, `od_dependency.csv` must have exactly OD-005 … OD-021, all labelled COUNTERFACTUAL. Every N7/N8 item of tier ERROR-FOUND or MISSING-PREMISE that is PRESENT or UNRESOLVED-PERSISTENCE must appear in `blockers.csv`, as the unchanged inclusion rule requires.
- **Disclosed limits of independence.** (i) The rows that an *overridden prior* item attaches to are taken from the primary `items.csv` `rows` column. They are not re-derived, because the inherited tally never re-derived prior-item attachment. (ii) The tally does not reimplement the governing class rule. Classes are checked only through (b)–(d), that is, through attribution and r3 invariance, not through recomputation.
- The tally must report zero disagreements on both full runs. It is also run with `--no-n78` on the regression output.

## E3. Additional control NC20 (tally sensitivity)

The independent tally is run on the control baseline copy and must AGREE. One `prior_override` cell of a copy of that baseline's `items_n78.csv` is then blanked, and the tally must exit 1. This tests that the tally can detect a disagreement and is not trivially passing.

## E4. Runner hardening (review R3, R5)

`run_all.sh` now runs the controls (NC1–NC13 inherited, NC14–NC19 sealed in S7, NC20 from E3) and saves `controls.log`. Every copy into the durable output directory is verified with `cmp`. The final `SHA256SUMS.txt` covers every durable output, including `original_rerun.txt`, and is verified with `verify_hashes.py`. The runner exits nonzero on any failure. These changes do not affect any class.
