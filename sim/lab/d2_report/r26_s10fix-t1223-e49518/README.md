# D2 r26 / D1 r19 (task t1223-e49518): commands

Run from the repository root. Python 3 standard library only. No solver or re-execution.

```sh
# 0. seal check of the preregistration (sealed before the first publication edit)
(cd research/track-d/D2-r26-s10fix-t1223-e49518 && shasum -a 256 -c PREREG.sha256.txt)

# 1. edits (already applied; refuses to run unless both publication files are at their base hashes)
python3 -I -B sim/lab/d2_report/r26_s10fix-t1223-e49518/edits_r26.py

# 2. checker (rules E1 E2 E3 S1 P A R X of PREREG.md §5); writes the status diff
D=data/lab/d2_report/r26_s10fix-t1223-e49518
python3 -I -B sim/lab/d2_report/r26_s10fix-t1223-e49518/check_r26.py --status-diff $D/status_diff.txt > $D/check.log

# 3. seeded negative controls (15 mutants in $LAB_SCRATCH/r26_controls; all must be rejected)
python3 -I -B sim/lab/d2_report/r26_s10fix-t1223-e49518/run_controls_r26.py > $D/controls.log

# 4. determinism: run 2 and 3 again into scratch and cmp (result in $D/run_compare.log)

# 5. existing checkers, unmodified, on throw-away tree copies before and after the edit
#    (the "before" copy was taken after PREREG sealing and before edits_r26.py ran)
rsync -a --exclude data/lab/scratch --exclude .lab ./ "$LAB_SCRATCH/r26/tree_after/"
python3 -I -B sim/lab/d2_report/r25_s10-t1222-1f7457/run_existing_checkers.py "$LAB_SCRATCH/r26/tree_after" after

# 6. make verify, from a scratch copy so the build product does not land in the workspace
(cd "$LAB_SCRATCH/r26/tree_verify" && make verify)
```

`base_lines.json` (in `$D`) stores the base text of the seven editable lines. It was written before PREREG.md was sealed. The checker substitutes it back and compares against the base SHA-256 values. This proves that nothing outside the envelope changed, without committing a full copy of the base files.
