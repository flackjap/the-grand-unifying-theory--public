# Release inventory r2: tag audit, cited-ID partition and delta against 12-22 (task t1226-724016)

This is read-only bookkeeping. The rules are in `research/track-d/release-inventory-r2-t1226-724016/PREREG.md`, sealed with SHA-256 `5b304cb29ad8ddf3ad6a11569b00ac162f24271f3dae13078d1d6a19f5d5ce4e` (`PREREG.sha256.txt`). The scripts are adapted copies of `sim/lab/release_inventory-t1222-61f333/`, which is not edited. Adaptations A1–A9 are listed in PREREG §4. They use only the Python 3 standard library. Run them from the repository root.

```bash
D=data/lab/release_inventory_r2-t1226-724016
S=sim/lab/release_inventory_r2-t1226-724016
python3 -I $S/inventory.py --hash start                      # writes $D/inputs_sha256.txt (start block; 202 files at revision 0/1, 213 at the revision-2 base)
python3 -I $S/inventory.py                                   # run 1 -> $D/*.csv (incl. delta_vs_1222.csv, delta_reconcile.csv, od016_lines.csv)
python3 -I $S/tally_check.py --log $D/tally_check.log        # independent tally + delta presence/partition check; exit 0 = AGREE
python3 -I $S/run_controls.py                                # controls C01-C19 + C03b on scratch copies -> $D/controls.log
R2=data/lab/scratch/ri_r2/run2; rm -rf $R2; python3 -I $S/inventory.py --out $R2   # run 2
for f in cited_ids.csv tag_mismatches.csv partition_totals.csv od_blocks.csv od016_lines.csv delta_vs_1222.csv delta_reconcile.csv; do \
  if cmp -s $D/$f $R2/$f; then r=IDENTICAL; else r=DIFFERENT; fi; \
  echo "$f: $r $(shasum -a 256 $D/$f | cut -d' ' -f1) $(shasum -a 256 $R2/$f | cut -d' ' -f1)"; done > $D/run_compare.log
python3 -I $S/inventory.py --hash end                        # appends end block + comparison; exit 0 = unchanged
(cd research/track-d/release-inventory-r2-t1226-724016 && shasum -a 256 -c PREREG.sha256.txt)
```

| File | Role |
|---|---|
| `inventory.py` | Parses the register, extracts citations, assigns partitions, audits tags (plus the `register_row` and `od016_deferred` columns), maps owner decisions, checks OD-016 line identity, builds the delta against `data/lab/release_inventory-t1222-61f333/`, and hashes the inputs. Exit codes: 3 on a structural error (R-TABLE, R-DUP, R-STATUS, O-SET, O-RANGE, D-BASELINE, D-RECONCILE); 1 on a hash change. |
| `tally_check.py` | A second tally that shares no code with `inventory.py`. It also recomputes presence and partition changes against the 12-22 baseline on its own. |
| `run_controls.py` | Pre-registered negative controls. C01–C14 and C03b are as in t1222. C15–C19 are new: delta partition, D-RECONCILE, delta presence, OD-016 line marking and delta OD blocking. |

## Amendment A-R1 (revision 1, after review; outside the sealed PREREG)

`oog_od_count.py` lists the `[[R:<key>:…]]` tags in `SECTION9_DRAFT.md` whose key is outside the reused R_TAG grammar. It compares `owner_decision_count` values with the live `owner-decisions.json`, the cited t1218 `register_status_tally.csv` and the 12-22 open set from the t1222 REPORT heading. It does not modify `inventory.py` or any sealed rule. See REPORT §7.

```bash
python3 -I $S/oog_od_count.py                                 # -> $D/out_of_grammar_tags.csv
python3 -I $S/oog_od_count.py --out data/lab/scratch/oog2.csv && cmp data/lab/scratch/oog2.csv $D/out_of_grammar_tags.csv
# discriminating control on a scratch copy of the four inputs
R=data/lab/scratch/oogctl; rm -rf $R; for f in research/track-d/D2-section9-t1218-fb2b1d/SECTION9_DRAFT.md docs/research/owner-decisions.json \
  data/lab/d2_report/section9-t1218-fb2b1d/register_status_tally.csv research/track-d/release-inventory-t1222-61f333/REPORT.md; do \
  mkdir -p $R/$(dirname $f); cp $f $R/$f; done
for v in 11 12 99; do sed -i '' "s/owner_decision_count:open=[0-9]*/owner_decision_count:open=$v/" $R/research/track-d/D2-section9-t1218-fb2b1d/SECTION9_DRAFT.md; \
  python3 -I $S/oog_od_count.py --root $R --out $R/o$v.csv; done   # revision-2 base (live open=12): expect open=12 AGREES_LIVE, open=11 and open=99 DIFFERS_FROM_LIVE
```

## Revision 2 (2026-12-27): full re-run at the moved base

After review R1 found that the base had moved (OD-016 added to the owner-decision files, plus 11 new review-record files), the whole sequence above was re-run unchanged, from `--hash start` to `--hash end`, followed by the PREREG check, `oog_od_count.py` and the control loop. No script was edited. The README changes are only the comments on the file count and the expected control results.

Control copies go to `$LAB_SCRATCH/release_inventory_r2_controls/` and are not evidence. `make verify` was run on a scratch copy of the tree (`$LAB_SCRATCH/verify_tree`), not in-tree.
