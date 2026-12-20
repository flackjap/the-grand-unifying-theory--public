#!/bin/sh
# Revision r2 re-comparison (AMENDMENT-A2.md), extended in r3 (AMENDMENT-A3.md: A3 seal, A3.5 pin), from the
# repository root. No solves.
#   seals -> candidate hash pin -> compare (governing + sealed-P4) -> A2.5 acceptance -> controls K0-K20
#   -> per-cell / pilot-gate audit -> integrity manifest -> SHA256SUMS
# Fix F4 (review of r1): every check keeps its diagnostic output, and the script exits non-zero if any check failed.
set -u
T=sim/lab/b6d/reexec_stage2c_t1220-a8a32f
D=data/lab/b6d/reexec_stage2c-t1220-a8a32f
R=research/track-b/B6d-two-body-solver-control/reexec-stage2c-t1220-a8a32f
S="${LAB_SCRATCH:-$PWD/data/lab/scratch}/reexec2c_t1220_r2"
FAIL=""
fail() { FAIL="$FAIL $1"; echo "FAILED: $1"; }
( cd $R && shasum -a 256 -c PREREG.sha256.txt && shasum -a 256 -c AMENDMENT-A1.sha256.txt \
  && shasum -a 256 -c AMENDMENT-A2.sha256.txt ) || fail seals
# revision r3 (AMENDMENT-A3.md): A3 seal, recorded inline because the file-count limit allows no extra seal file
echo "76d1f5538915eee2d98a3cb80cc0b9092a63ae88aa377fe5c95d016f9fbba054  AMENDMENT-A3.md" \
  | ( cd $R && shasum -a 256 -c - ) || fail seal-A3
( cd $D && shasum -a 256 -c r0_regenerated_sha256.txt ) || fail candidate-pin
# the r1 verdict table (A2.5 reference) must still be the pinned one
echo "5c8b5bc6ef4dfe06c57dedab2d1c0fee592a69c45822170c250aa20668a1b138  verdicts_a1.csv" \
  | ( cd $D && shasum -a 256 -c - ) || fail verdicts_a1-pin
rm -rf "$S" && mkdir -p "$S/cand" || fail scratch
for f in $(awk '{print $2}' $D/r0_regenerated_sha256.txt); do cp $D/$f "$S/cand/$f" || fail "copy-$f"; done
python3 -I $T/compare.py data/lab/b6d/stage2c "$S/cand" data/lab/b6d/stage2d/summary.txt \
  "$S/cand/chain_stage2d_summary.txt" $D $D/runs.json || fail compare
# A2.5 acceptance: verdicts.csv equals the r1 table except timing.csv n_info_diff (A2.2 per-position listing)
python3 -I -c '
import csv, sys
a = list(csv.reader(open(sys.argv[1]))); b = list(csv.reader(open(sys.argv[2])))
d = []
for ra, rb in zip(a, b):
    for j, (x, y) in enumerate(zip(ra, rb)):
        if x != y and not (ra[0] == "timing.csv" and a[0][j] == "n_info_diff"):
            d.append((ra[0], a[0][j], x, y))
if len(a) != len(b) or any(len(x) != len(y) for x, y in zip(a, b)):
    d.append("shape")
t = [(ra[4], rb[4]) for ra, rb in zip(a, b) if ra[0] == "timing.csv"]
print("A2.5 verdicts.csv equal to r1 table except timing.csv n_info_diff:", "YES" if not d else "NO %s" % d,
      "| timing.csv n_info_diff r1 -> r2: %s -> %s" % t[0])
gov = [r[6] for r in b if r[0] == "OVERALL"][0]; p4 = [r[8] for r in b if r[0] == "OVERALL"][0]
print("GOVERNING OVERALL VERDICT (verdicts.csv, row OVERALL, column verdict):", gov)
print("sealed-P4 overall verdict (column verdict_sealed_P4, reported alongside):", p4)
sys.exit(1 if d else 0)' "$D/verdicts_a1.csv" "$D/verdicts.csv" || fail A2.5-acceptance
# A3.5 acceptance: verdicts.csv byte-identical to the r2 table
echo "9371c53055283af1cd11cf45c4b9df4de797322bd7d11ba21d5a857615b9ae25  verdicts.csv" \
  | ( cd $D && shasum -a 256 -c - ) || fail A3.5-verdicts-unchanged-since-r2
python3 -I $T/controls.py "$S/controls" $D/runs.json $D/controls.log || fail controls
python3 -I $T/audit_r2.py $D > /dev/null || fail audit_r2
tail -1 $D/pilot_gate.txt
sh $T/manifest.sh $D/manifest_after_r2.txt || fail manifest
if cmp -s $D/manifest_before.txt $D/manifest_after_r2.txt; then
  echo "manifest_before == manifest_after_r2: IDENTICAL ($(wc -l < $D/manifest_before.txt | tr -d ' ') files)"
else
  echo "manifest_before != manifest_after_r2: DIFFERENT"; diff $D/manifest_before.txt $D/manifest_after_r2.txt
  fail integrity
fi
( cd $D && ls | grep -v '^SHA256SUMS.txt$' | LC_ALL=C sort | while read -r f; do shasum -a 256 "$f"; done \
  > SHA256SUMS.txt ) || fail sha256sums
if [ -n "$FAIL" ]; then echo "RECOMPARE A2: FAILED:$FAIL"; exit 1; fi
echo "RECOMPARE A2: ALL CHECKS PASSED (SHA256SUMS.txt written)"
