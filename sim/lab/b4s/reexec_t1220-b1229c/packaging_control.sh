#!/bin/sh
# Task t1220-ecdb9d (packaging only): discriminating control for packaging_check.sh.
#   sh sim/lab/b4s/reexec_t1220-b1229c/packaging_control.sh      (from the repository root)
# In a scratch copy, flips one binding verdict of run C (omega=0.7, l=1: verdict_preregistered INCONCLUSIVE ->
# NO RESOLVED GROWING MODE) inside runs_verdicts.csv, runs packaging_check.sh there, and requires it to FAIL.
# Writes only under $LAB_SCRATCH.
export PYTHONDONTWRITEBYTECODE=1
C=${LAB_SCRATCH:?LAB_SCRATCH not set}/pkgcontrol_$$
R=data/lab/b4s/reexec-t1220-b1229c
mkdir -p "$C/sim/lab/b4s" "$C/data/lab/b4s"
cp -R sim/lab/b4s/reexec_t1220-b1229c "$C/sim/lab/b4s/"
cp data/lab/b4s/*.* "$C/data/lab/b4s/"
cp -R "$R" "$C/data/lab/b4s/"
sed -i.bak '/^C,0\.7,1,/s/,INCONCLUSIVE,NO RESOLVED/,NO RESOLVED GROWING MODE,NO RESOLVED/' "$C/$R/runs_verdicts.csv"
rm -f "$C/$R/runs_verdicts.csv.bak"
echo "control: flipped run C (0.7, 1) verdict_preregistered; changed lines: $(grep -c '^C,0\.7,1,.*,NO RESOLVED GROWING MODE,NO RESOLVED' "$C/$R/runs_verdicts.csv")"
out=$(cd "$C" && sh sim/lab/b4s/reexec_t1220-b1229c/packaging_check.sh "$C/vt.csv" 2>&1)
echo "$out" | grep -E '^(RECONSTRUCT|earlier SHA|DIFFERS|g5_final|VERDICT-TABLE|PACKAGING-CHECK)'
rm -rf "$C"
if echo "$out" | grep -q '^PACKAGING-CHECK: FAIL$'; then echo "CONTROL: caught (check failed as required)"; else
  echo "CONTROL: MISSED"; exit 1; fi
