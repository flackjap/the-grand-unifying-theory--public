# Pre-review known-defects ledger: scripts (task t1227-9a6c4f)

Read-only: no script writes outside `--out` / `--scratch`. All commands run from the repository root, with `S=$LAB_SCRATCH`.

| File | Role |
|---|---|
| `items.json` | Item spec curated from the sealed corpus (PREREG P3). Each item has a source locator, a verified anchor, the check-string spec, severity, applicability and OD. |
| `label_adjudication.json` | Disposition of every corpus label hit (PREREG_AMENDMENT_1 A2). |
| `collect.py` | Collector. Writes `ledger.csv`, `label_hits.csv` and `input_hashes_*.txt`. Exit 2 on a missing record or anchor. |
| `verify_independent.py` | Second implementation with no shared code (tokenize/delimiter parsing, `re.finditer` counting). Writes `ledger_independent.csv` and `agreement.txt`. |
| `run_controls.py` | Four negative controls (plus a baseline), each run on a fresh scratch copy. Writes `controls.csv`. Creates `--out` if needed. |
| `probe_checkers.py` | Revision 1 (PREREG_AMENDMENT_2 B1). On a **scratch copy** of the tree: probe-edits each string-checkable draft row, runs 10 frozen checks plus Q10 logic before and after, restores the file. Also runs the R30-PROPAGATION search. Writes `checker_probe.csv`, `checker_probe_baseline.txt` and `r30_propagation_search.csv`. Refuses a `--tree` path without a `scratch` component. |

Exact commands, as run:

```sh
O=data/lab/prereview_defects-t1227-9a6c4f; H=sim/lab/prereview_defects-t1227-9a6c4f
python3 -I $H/collect.py --root . --out $O                      # run 1 -> ledger.csv, label_hits.csv, input_hashes_start.txt
python3 -I $H/verify_independent.py --root . --out $O           # -> ledger_independent.csv, agreement.txt
python3 -I $H/run_controls.py --root . --scratch $S/controls --out $O   # -> controls.csv
rsync -a --delete --exclude data/lab/scratch --exclude .lab ./ $S/probe/tree/   # scratch copy of the tree
python3 -I $H/probe_checkers.py --tree $S/probe/tree --ledger $O/ledger.csv --out $O   # -> checker_probe*.csv/txt, r30_propagation_search.csv (~70 s)
python3 -I $H/collect.py --root . --out $S/run2                 # run 2 (scratch), then cmp each output -> run1_run2_cmp.txt
python3 -I $H/verify_independent.py --root . --out $S/run2
python3 -I $H/run_controls.py --root . --scratch $S/controls2 --out $S/run2
python3 -I $H/probe_checkers.py --tree $S/probe/tree --ledger $S/run2/ledger.csv --out $S/run2
python3 -I $H/collect.py --root . --out $S/end --hashes-name input_hashes_end.txt   # end hashes; copied to $O
```

Expected results: `RESULT: OK`, `RESULT: AGREE`, `CONTROLS: 5 of 5 as expected`, every line of `run1_run2_cmp.txt` (10 outputs) reads `IDENTICAL`, and `input_hashes_start.txt` and `input_hashes_end.txt` are identical.
