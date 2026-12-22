# Release-readiness inventory and tag audit (task t1222-61f333)

Read-only bookkeeping. Rules: `research/track-d/release-inventory-t1222-61f333/PREREG.md` (sealed, SHA-256 in `PREREG.sha256.txt`). Python 3 standard library only. Run from the repository root.

```bash
D=data/lab/release_inventory-t1222-61f333
python3 -I sim/lab/release_inventory-t1222-61f333/inventory.py --hash start          # writes $D/inputs_sha256.txt (start block)
python3 -I sim/lab/release_inventory-t1222-61f333/inventory.py                       # run 1 -> $D/*.csv
python3 -I sim/lab/release_inventory-t1222-61f333/tally_check.py --log $D/tally_check.log   # independent tally; exit 0 = AGREE
python3 -I sim/lab/release_inventory-t1222-61f333/run_controls.py                    # 14 controls (+C03b) on scratch copies -> $D/controls.log
python3 -I sim/lab/release_inventory-t1222-61f333/inventory.py --out data/lab/scratch/ri/run2   # run 2; compare bytes -> $D/run_compare.log
python3 -I sim/lab/release_inventory-t1222-61f333/inventory.py --hash end            # appends end block + comparison; exit 0 = unchanged
```

`run_compare.log` was produced by `cmp` and `shasum -a 256` of the four CSVs of run 1 and run 2 (command in `REPORT.md` §2). Control copies go to `$LAB_SCRATCH/release_inventory_controls/` and are not evidence.

| File | Role |
|---|---|
| `inventory.py` | Register parse, citation extraction, partitions, tag audit, owner-decision mapping, input hashing. Exit 3 on structural errors (R-TABLE, R-DUP, R-STATUS, O-SET, O-RANGE), 1 on a hash change. |
| `tally_check.py` | Second tally sharing no code with `inventory.py`. |
| `run_controls.py` | Pre-registered negative controls C01–C14. |
