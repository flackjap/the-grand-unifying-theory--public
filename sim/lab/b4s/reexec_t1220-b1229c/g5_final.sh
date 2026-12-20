#!/bin/sh
# Task t1220-663391 (amendment A1): the one documented regeneration command for the final G5 record.
#   sh sim/lab/b4s/reexec_t1220-b1229c/g5_final.sh [<out dir, default data/lab/b4s/reexec-t1220-b1229c>]
# 1. compare.py (unchanged) on run_C and run_D against the archive -> <out>/cmp_C.txt, <out>/cmp_D.txt
# 2. g5_outcome.py (unchanged, revision 3) on a scratch copy in which cmp_C plays the unpinned role (file name cmp_A.txt)
#    and cmp_D the pinned role (cmp_B.txt); the run names in its output are then renamed A->C, B->D (text only) and the
#    result is written to <out>/g5_final.txt.  The label mapping and validation are those of g5_outcome.py.
set -e
OUT=${1:-data/lab/b4s/reexec-t1220-b1229c}
D=sim/lab/b4s/reexec_t1220-b1229c
R=data/lab/b4s/reexec-t1220-b1229c
S=${LAB_SCRATCH:?LAB_SCRATCH not set}/g5_final_$$
mkdir -p "$OUT" "$S"
python3 -I "$D/compare.py" "$R/run_C" > "$OUT/cmp_C.txt"
python3 -I "$D/compare.py" "$R/run_D" > "$OUT/cmp_D.txt"
cp "$OUT/cmp_C.txt" "$S/cmp_A.txt"
cp "$OUT/cmp_D.txt" "$S/cmp_B.txt"
{ echo "# FINAL G5 record (task t1220-663391, amendment A1): runs C (unpinned) and D (pinned), produced in this task"
  python3 -I "$D/g5_outcome.py" "$S" | sed -e 's/run_A/run_C/g' -e 's/run_B/run_D/g'
} > "$OUT/g5_final.txt"
rm -rf "$S"
tail -n 1 "$OUT/g5_final.txt"
