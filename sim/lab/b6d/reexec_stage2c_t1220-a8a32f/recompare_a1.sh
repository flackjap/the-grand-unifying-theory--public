#!/bin/sh
# Revision r1 re-comparison (AMENDMENT-A1.md A1.4), from the repository root. No solves.
#   seals -> candidate hash pin -> compare (governing + sealed-P4) -> controls K0-K16 -> manifest -> SHA256SUMS
set -eu
RC=0  # fix F4 (review of r1; AMENDMENT-A2.md A2.3): failures keep their output and make the exit status non-zero.
# Fix F3b (review of r2; AMENDMENT-A3.md A3.4): the manifest diff is guarded with || true so set -e cannot abort
# before the mismatch report and trailing steps; RC=1 still makes the exit status non-zero.
T=sim/lab/b6d/reexec_stage2c_t1220-a8a32f
D=data/lab/b6d/reexec_stage2c-t1220-a8a32f
R=research/track-b/B6d-two-body-solver-control/reexec-stage2c-t1220-a8a32f
S="${LAB_SCRATCH:-$PWD/data/lab/scratch}/reexec2c_t1220_r1"
( cd $R && shasum -a 256 -c PREREG.sha256.txt && shasum -a 256 -c AMENDMENT-A1.sha256.txt )
# candidate = committed regenerated copies; must equal the hashes the r0 comparison recorded
( cd $D && shasum -a 256 -c r0_regenerated_sha256.txt )
mkdir -p "$S/cand"
for f in $(awk '{print $2}' $D/r0_regenerated_sha256.txt); do cp $D/$f "$S/cand/$f"; done
python3 -I $T/compare.py data/lab/b6d/stage2c "$S/cand" data/lab/b6d/stage2d/summary.txt \
  "$S/cand/chain_stage2d_summary.txt" $D $D/runs.json
# A1.4 acceptance: sealed-P4 column equals r0 verdicts
python3 -I -c '
import csv, sys
a = {r[0]: r[6] for r in csv.reader(open(sys.argv[1]))}
b = {r[0]: r[8] for r in csv.reader(open(sys.argv[2])) if r[0] != "item"}
d = [k for k in b if a.get(k) != b[k]]
print("A1.4 sealed-P4 verdicts equal r0 verdicts.csv:", "YES" if not d else "NO %s" % d)
sys.exit(1 if d else 0)' "$D/verdicts_r0.csv" "$D/verdicts.csv"
python3 -I $T/controls.py "$S/controls" $D/runs.json $D/controls.log || { echo "CONTROLS: NOT AS PRE-REGISTERED"; RC=1; }
sh $T/manifest.sh $D/manifest_after_r1.txt
if cmp -s $D/manifest_before.txt $D/manifest_after_r1.txt; then
  echo "manifest_before == manifest_after_r1: IDENTICAL ($(wc -l < $D/manifest_before.txt | tr -d ' ') files)"
else
  echo "manifest_before != manifest_after_r1: DIFFERENT"; diff $D/manifest_before.txt $D/manifest_after_r1.txt || true; RC=1
fi
( cd $D && ls | grep -v '^SHA256SUMS.txt$' | LC_ALL=C sort | while read -r f; do shasum -a 256 "$f"; done > SHA256SUMS.txt )
echo "SHA256SUMS.txt written"
exit $RC
