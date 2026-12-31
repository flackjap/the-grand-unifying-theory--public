# PREREG addendum 5 (task t1231-ac7673, revision 1): D4 output directory, sealed before the rerun

Disclosure. The first run of section D (after addendum 4, 2026-12-31T10:53Z) produced these results:
- D1 and D2/D3 passed on the current tree and failed on the dry-run tree.
- D4 failed on **both** trees.
  - Current tree: `FileNotFoundError ... dr_out/consistency.csv` at `dry_run.py:183`.
  - Dry-run tree: `AssertionError: pre-file is not the recorded head` at `dry_run.py:171`.

The current-tree failure is an invocation fault in addendum 4. `dry_run.py` reads `consistency.csv` from its `--outdir`. Its documented invocation (`tr_corrections_prep-t1231-5a12d9/run_all.sh:23`) passes `--outdir data/lab/tr_corrections_prep-t1231-5a12d9`, where that file is committed. Addendum 4 replaced this with a directory in the clone's scratch, which is wrong.

Correction: D4 uses the documented `--outdir data/lab/tr_corrections_prep-t1231-5a12d9`. This is safe because the run takes place in a disposable clone, so the committed copy is never written. `--scratch` stays in the clone's scratch. Nothing else changes. The first-run D4 result is reported as an invocation fault, not as a checker verdict.
