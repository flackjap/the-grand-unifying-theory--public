#!/bin/sh
# Task t1220-547d47, revision 2: negative controls for g5_outcome.py on scratch copies of the committed cmp files.
# Each mutation (1)-(5) must change the label; mutation (6) touches only an R3 rounding-level line and must not.
# Run from the repository root (macOS sed):
#   sh sim/lab/b4s/reexec_t1220-b1229c/g5_controls.sh > data/lab/b4s/reexec-t1220-b1229c/g5_controls.log
set -e
D=data/lab/b4s/reexec-t1220-b1229c
S=${LAB_SCRATCH:?}/g5ctl
miss=0
check() {
  got=$(python3 -I sim/lab/b4s/reexec_t1220-b1229c/g5_outcome.py "$S" | sed -n 's/^G5_OUTCOME=//p')
  if [ "$got" = "$2" ]; then echo "$1: $got (expected $2) caught"; else echo "$1: $got (expected $2) MISSED"; miss=$((miss+1)); fi
}
reset() { rm -rf "$S"; mkdir -p "$S"; cp "$D/cmp_A.txt" "$D/cmp_B.txt" "$S/"; }
reset; check "(0) unmodified copies" G5-CLOSED-VERDICT-FIELDS
reset; sed -i '' -e 's/^omega=0.700 l=1  IDENTICAL/omega=0.700 l=1  MOVED/' \
  -e 's/^CATEGORY_BINDING=.*/CATEGORY_BINDING=BINDING-VERDICTS-MOVED (1\/12: omega=0.700 l=1)/' "$S/cmp_B.txt"
check "(1) run_B one cell MOVED" G5-PARTIAL
reset; sed -i '' 's/^CATEGORY_PHYSICS=.*/CATEGORY_PHYSICS=PHYSICS-MISMATCH/' "$S/cmp_A.txt"
check "(2) run_A physics mismatch" G5-PARTIAL
reset; sed -i '' 's/^GROWING_THRESHOLD=.*/GROWING_THRESHOLD=CROSSED/' "$S/cmp_B.txt"
check "(3) run_B threshold crossed" G5-PARTIAL
reset; rm "$S/cmp_B.txt"
check "(4) run_B comparison missing" G5-OPEN
reset; sed -i '' 's/^CATEGORY_BINDING=.*/CATEGORY_BINDING=INCOMPLETE/' "$S/cmp_A.txt"
check "(5) run_A INCOMPLETE" G5-OPEN
reset; sed -i '' 's/^max_re string-identical: .*/max_re string-identical: summary 0\/48, supplementary 0\/12/' "$S/cmp_B.txt"
check "(6) R3 rounding strings all differ (label must not change)" G5-CLOSED-VERDICT-FIELDS
# Revision 3 (task t1220-abd466, review finding R7): cell-coverage corruptions; each must give G5-OPEN (MALFORMED).
reset; sed -i '' '3s/l=1/l=0/' "$S/cmp_B.txt"
check "(7) run_B duplicate omega=0.300 l=0, l=1 missing (reviewer R7 corruption)" G5-OPEN
reset; sed -i '' '/^omega=0.900 l=2  IDENTICAL/d' "$S/cmp_A.txt"
check "(8) run_A one R1 cell line deleted (11 lines)" G5-OPEN
reset; sed -i '' 's/^omega=0.300 l=0  IDENTICAL/omega=0.350 l=0  IDENTICAL/' "$S/cmp_B.txt"
check "(9) run_B unexpected cell omega=0.350 replaces omega=0.300 l=0" G5-OPEN
reset; sed -i '' '2p' "$S/cmp_A.txt"
check "(10) run_A one R1 cell line duplicated (13 lines)" G5-OPEN
reset; printf 'CATEGORY_BINDING=BINDING-VERDICTS-REPRODUCED\n' >> "$S/cmp_B.txt"
check "(11) run_B CATEGORY_BINDING given twice" G5-OPEN
rm -rf "$S"
echo "SUMMARY: $miss control(s) missed"
