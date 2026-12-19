#!/bin/sh
# Post-run steps (PREREG.md P9), from the repository root, after the analyze phase:
#   collect -> compare -> controls -> manifest_after -> manifest_check -> SHA256SUMS
set -eu
T=sim/lab/b6d/reexec_stage2d_t1219-df340f
D=data/lab/b6d/reexec_stage2d-t1219-df340f
S="${LAB_SCRATCH:-$PWD/data/lab/scratch}/reexec2d_t1219"
python3 -I $T/reexec.py collect
rm -rf "$S/regen"; mkdir -p "$S/regen"
for f in ck_rows.csv gate.csv ladder.csv extrapolation.csv control.csv derivation.csv pilot.csv summary.txt timing.csv; do
  if [ -f "$S/wc/data/lab/b6d/stage2d/$f" ]; then cp "$S/wc/data/lab/b6d/stage2d/$f" "$S/regen/$f"; fi
done
python3 -I $T/compare.py data/lab/b6d/stage2d "$S/regen" $D $D/runs.json
python3 -I $T/controls.py "$S/controls" $D/controls.log || echo "CONTROLS: NOT AS PRE-REGISTERED"
sh $T/manifest.sh $D/manifest_after.txt
if cmp -s $D/manifest_before.txt $D/manifest_after.txt; then
  echo "manifest_before == manifest_after: IDENTICAL ($(wc -l < $D/manifest_before.txt | tr -d ' ') files)" > $D/manifest_check.txt
else
  { echo "manifest_before != manifest_after: DIFFERENT"; diff $D/manifest_before.txt $D/manifest_after.txt || true; } > $D/manifest_check.txt
fi
cat $D/manifest_check.txt
( cd $D && ls | grep -v '^SHA256SUMS.txt$' | LC_ALL=C sort | while read -r f; do shasum -a 256 "$f"; done > SHA256SUMS.txt )
echo "SHA256SUMS.txt written"
