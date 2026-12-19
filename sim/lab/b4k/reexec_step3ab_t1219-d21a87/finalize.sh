#!/bin/sh
# After both re-runs (PREREG.md E4-E6): comparisons, verdicts, controls, after-manifest, SHA256SUMS.  From the repository root:
#   sh sim/lab/b4k/reexec_step3ab_t1219-d21a87/finalize.sh
set -u
D=sim/lab/b4k/reexec_step3ab_t1219-d21a87
O=data/lab/b4k/reexec_step3ab-t1219-d21a87
python3 -I $D/compare.py 3a data/lab/b4k/step3 $O/step3a $O/runs.json > $O/cmp_3a.txt
python3 -I $D/compare.py 3b data/lab/b4k/step3b $O/step3b $O/runs.json > $O/cmp_3b.txt
{
  echo "step,verdict,committed_dir,rerun_dir,cmp_log"
  echo "3a,$(tail -1 $O/cmp_3a.txt | cut -d' ' -f3-),data/lab/b4k/step3,$O/step3a,$O/cmp_3a.txt"
  echo "3b,$(tail -1 $O/cmp_3b.txt | cut -d' ' -f3-),data/lab/b4k/step3b,$O/step3b,$O/cmp_3b.txt"
} > $O/verdicts.csv
python3 -I $D/controls.py $O/controls.log > /dev/null; echo "controls exit $?"
sh $D/manifest.sh $O/manifest_after.txt > /dev/null
if cmp -s $O/manifest_before.txt $O/manifest_after.txt; then echo "MANIFEST before/after: IDENTICAL ($(wc -l < $O/manifest_after.txt | tr -d ' ') files)"
else echo "MANIFEST before/after: DIFFERENT"; fi | tee $O/manifest_check.txt
( cd $O && find . -type f ! -name SHA256SUMS.txt | LC_ALL=C sort | xargs shasum -a 256 ) > $O/SHA256SUMS.txt
cat $O/verdicts.csv
