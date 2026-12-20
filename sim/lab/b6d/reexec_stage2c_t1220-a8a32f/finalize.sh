#!/bin/sh
# Post-run steps (PREREG.md P6, P7, P9), from the repository root, after the chain step:
#   collect -> compare -> controls -> manifest_after -> manifest_check -> SHA256SUMS
set -eu
RC=0  # fix F4 (review of r1; AMENDMENT-A2.md A2.3): failures keep their output and make the exit status non-zero.
# Fix F3b (review of r2; AMENDMENT-A3.md A3.4): the manifest diff is guarded with || true so set -e cannot abort
# before the mismatch report and trailing steps; RC=1 still makes the exit status non-zero.
T=sim/lab/b6d/reexec_stage2c_t1220-a8a32f
D=data/lab/b6d/reexec_stage2c-t1220-a8a32f
S="${LAB_SCRATCH:-$PWD/data/lab/scratch}/reexec2c_t1220"
python3 -I $T/reexec.py collect
python3 -I $T/compare.py data/lab/b6d/stage2c "$S/wc/data/lab/b6d/stage2c" data/lab/b6d/stage2d/summary.txt \
  "$S/chain_out/summary.txt" $D $D/runs.json
python3 -I $T/controls.py "$S/controls" $D/runs.json $D/controls.log || { echo "CONTROLS: NOT AS PRE-REGISTERED"; RC=1; }
sh $T/manifest.sh $D/manifest_after.txt
if cmp -s $D/manifest_before.txt $D/manifest_after.txt; then
  echo "manifest_before == manifest_after: IDENTICAL ($(wc -l < $D/manifest_before.txt | tr -d ' ') files)" > $D/manifest_check.txt
else
  { echo "manifest_before != manifest_after: DIFFERENT"; diff $D/manifest_before.txt $D/manifest_after.txt || true; RC=1; } > $D/manifest_check.txt
fi
cat $D/manifest_check.txt
( cd $D && ls | grep -v '^SHA256SUMS.txt$' | LC_ALL=C sort | while read -r f; do shasum -a 256 "$f"; done > SHA256SUMS.txt )
echo "SHA256SUMS.txt written"
exit $RC
