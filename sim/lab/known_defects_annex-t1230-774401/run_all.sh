#!/bin/sh
# Full pipeline, run twice, byte-compared. Run from the repository root.
set -e
D=sim/lab/known_defects_annex-t1230-774401
O=data/lab/known_defects_annex-t1230-774401
S=${LAB_SCRATCH:-data/lab/scratch}/kda
F=$(python3 -I -B -c "import sys; sys.path.insert(0,'$D'); import controls; print(' '.join(controls.FILES))")
mkdir -p $O $S
shasum -a 256 $F > $O/inputs_sha256_start.txt
for n in 1 2; do
  rm -rf $S/run$n; mkdir -p $S/run$n
  python3 -I -B $D/build.py --root . --out $S/run$n
  python3 -I -B $D/primary_checks.py --root . --items $S/run$n/items.csv --out $S/run$n
  python3 -I -B $D/tally.py . $S/run$n/needle_spec.csv $S/run$n/independent_tally.csv
  python3 -I -B $D/controls.py compare $S/run$n/items.csv $S/run$n/independent_tally.csv > $S/run$n/compare.txt
  python3 -I -B $D/controls.py run . $S/ctl$n $S/run$n/controls.log
  python3 -I -B $D/annex.py $S/run$n/items.csv $S/run$n/primary_checks.csv $S/run$n/ANNEX.md
done
: > $O/run_compare.log
for f in items.csv primary_checks.csv independent_tally.csv compare.txt controls.log build_errors.txt ANNEX.md; do
  if cmp -s $S/run1/$f $S/run2/$f; then echo "IDENTICAL $f $(shasum -a 256 $S/run1/$f | cut -d' ' -f1)" >> $O/run_compare.log
  else echo "DIFFERENT $f" >> $O/run_compare.log; fi
done
cat $S/run1/compare.txt >> $O/run_compare.log
cp $S/run1/ANNEX.md research/track-d/known-defects-annex-t1230-774401/ANNEX.md
cp $S/run1/items.csv $S/run1/primary_checks.csv $S/run1/independent_tally.csv $S/run1/controls.log $O/
shasum -a 256 $F > $O/inputs_sha256_end.txt
if cmp -s $O/inputs_sha256_start.txt $O/inputs_sha256_end.txt; then echo "inputs: start==end" >> $O/run_compare.log; else echo "inputs: CHANGED" >> $O/run_compare.log; fi
(cd $O && shasum -a 256 items.csv primary_checks.csv independent_tally.csv controls.log inputs_sha256_start.txt inputs_sha256_end.txt run_compare.log > SHA256SUMS.txt)
shasum -a 256 research/track-d/known-defects-annex-t1230-774401/ANNEX.md >> $O/SHA256SUMS.txt
cat $O/run_compare.log
