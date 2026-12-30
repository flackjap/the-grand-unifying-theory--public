#!/bin/sh
# Successor readiness matrix (t1230-5670ee), revision 2. From the repository root:
#   sh sim/lab/readiness_matrix_successor-t1230-5670ee/run_all.sh
# Exits 1 if any step fails (every step, copy and checksum operation is checked). Steps:
#  input hashes (start); regression --no-n78 (must equal r3 on all 110 rows) + inherited tally on it;
#  run 1 and run 2 with N7/N8; independent tally (inherited + tally_n78.py) on both runs, zero disagreements;
#  Addendum-1 E1 rule comparison (--control-copy on the unmutated snapshot must give byte-identical outputs);
#  byte comparison run 1 vs run 2 (every output file); copy of the durable outputs, each verified by cmp;
#  Addendum-2 rule comparison (--a2-off vs production: classes/OD map identical, only appended columns and completed
#  N7/N8 record_evidence cells differ); negative controls NC1-NC24 (controls.log); input hashes (end); all three
#  seals; SHA256SUMS.txt + verification.
set -u
S=sim/lab/readiness_matrix_successor-t1230-5670ee
O=data/lab/readiness_matrix_successor-t1230-5670ee
P=research/track-d/readiness-matrix-successor-t1230-5670ee
SCR="${LAB_SCRATCH:-data/lab/scratch}/readiness_matrix_successor"
rm -rf "$SCR" || exit 1
mkdir -p "$O" "$SCR" || exit 1
PY="python3 -I -B"
FAIL=0
LOG="$SCR/run_compare.tmp"; : > "$LOG" || exit 1
note() { printf '%s\n' "$*" >> "$LOG"; }
bad() { note "$*"; FAIL=$((FAIL + 1)); }
step() { label=$1; shift; if "$@" >> "$SCR/step.out" 2>&1; then note "$label: ok"; else rc=$?; bad "$label: FAILED (exit $rc)"; fi; }
put() { # put <src> <dst>: copy and verify
  if cp "$1" "$2" && cmp -s "$1" "$2"; then :; else bad "copy $1 -> $2: FAILED"; fi; }
OUTS="matrix.csv blockers.csv class_changes.csv od_dependency.csv items.csv items_n78.csv class_vs_r3.csv totals.csv"

step "input hashes (start)" $PY $S/matrix.py --root . --hash "$SCR/inputs_start.txt"
put "$SCR/inputs_start.txt" $O/inputs_sha256_start.txt

$PY $S/matrix.py --root . --out "$SCR/reg" --no-n78 > "$SCR/reg.out" 2>&1; rc=$?
{ cat "$SCR/reg.out"; echo "exit $rc"; } > "$SCR/regression_r3.log" || bad "regression log write: FAILED"
put "$SCR/regression_r3.log" $O/regression_r3.log
[ $rc -eq 0 ] && grep -q '^regression (--no-n78): 110 of 110 rows identical to r3, 0 different$' "$SCR/reg.out" \
  && note "regression --no-n78: ok ($(grep '^regression' "$SCR/reg.out"))" || bad "regression --no-n78: FAILED (exit $rc)"
step "inherited tally (regression, --no-n78)" $PY $S/tally.py . "$SCR/reg" "$SCR/tally_reg.csv" --no-n78

step "run 1" $PY $S/matrix.py --root . --out "$SCR/run1"
step "run 2" $PY $S/matrix.py --root . --out "$SCR/run2"
step "independent tally (run 1)" $PY $S/tally.py . "$SCR/run1" "$SCR/tally1.csv"
step "independent tally (run 2)" $PY $S/tally.py . "$SCR/run2" "$SCR/tally2.csv"
note "tally run 1: $(tail -1 "$SCR/tally1.csv" 2>/dev/null)"
note "tally run 2: $(tail -1 "$SCR/tally2.csv" 2>/dev/null)"
cmp -s "$SCR/tally1.csv" "$SCR/tally2.csv" && note "independent_tally.csv IDENTICAL across runs" || bad "independent_tally.csv DIFFERENT across runs"
put "$SCR/tally1.csv" $O/independent_tally.csv

# Addendum 1 E1: --control-copy on the unmutated snapshot changes no output byte
step "control-copy run on unmutated snapshot" $PY $S/matrix.py --root . --out "$SCR/ctlmode" --control-copy
{ echo "file,production_sha256,control_copy_sha256,comparison"
  for f in $(cd "$SCR/run1" && ls); do
    a=$(shasum -a 256 "$SCR/run1/$f" | cut -d' ' -f1); b=$(shasum -a 256 "$SCR/ctlmode/$f" 2>/dev/null | cut -d' ' -f1)
    [ "$a" = "$b" ] && r=IDENTICAL || r=DIFFERENT
    echo "$f,$a,$b,$r"
  done; } > "$SCR/rule_comparison.csv"
if grep -q ',DIFFERENT$' "$SCR/rule_comparison.csv"; then bad "Addendum-1 E1 rule comparison: DIFFERENT"; else note "Addendum-1 E1 rule comparison: all outputs IDENTICAL"; fi
put "$SCR/rule_comparison.csv" $O/rule_comparison_addendum1.csv

# Addendum 2: reporting-only change; --a2-off reproduces the revision-1 output format
step "a2-off run (revision-1 format)" $PY $S/matrix.py --root . --out "$SCR/a2off" --a2-off
step "Addendum-2 rule comparison" $PY $S/compare_a2.py "$SCR/a2off" "$SCR/run1" "$SCR/rule_comparison_a2.csv"
put "$SCR/rule_comparison_a2.csv" $O/rule_comparison_addendum2.csv

n=0
for f in $(cd "$SCR/run1" && ls); do
  n=$((n + 1))
  if cmp -s "$SCR/run1/$f" "$SCR/run2/$f"; then r=IDENTICAL; else r=DIFFERENT; FAIL=$((FAIL + 1)); fi
  note "$f $r $(shasum -a 256 "$SCR/run1/$f" | cut -d' ' -f1)"
done
[ "$n" -ge 8 ] || bad "run 1 produced only $n files"
for f in $OUTS; do put "$SCR/run1/$f" "$O/$f"; done

# preliminary manifest (NC6 verifies the real outputs against it), then the controls
( cd $O && shasum -a 256 $OUTS regression_r3.log > SHA256SUMS.txt ) || bad "preliminary SHA256SUMS.txt: FAILED"
step "negative controls NC1-NC24" $PY $S/controls.py . "$SCR/ctrl" $O "$SCR/controls.log"
note "$(tail -1 "$SCR/controls.log" 2>/dev/null)"
put "$SCR/controls.log" $O/controls.log

step "input hashes (end)" $PY $S/matrix.py --root . --hash "$SCR/inputs_end.txt"
put "$SCR/inputs_end.txt" $O/inputs_sha256_end.txt
if cmp -s $O/inputs_sha256_start.txt $O/inputs_sha256_end.txt; then note "input hashes: unchanged ($(wc -l < $O/inputs_sha256_start.txt | tr -d ' ') files)"; else bad "input hashes: CHANGED"; fi
for s in PREREG_SUCCESSOR PREREG_SUCCESSOR_ADDENDUM_1 PREREG_SUCCESSOR_ADDENDUM_2; do
  if out=$(cd $P && head -1 $s.sha256.txt | shasum -a 256 -c - 2>&1); then note "seal $out"; else bad "seal $s: FAILED ($out)"; fi
done
note "run_all failures: $FAIL"
put "$LOG" $O/run_compare.log
DUR="$OUTS regression_r3.log independent_tally.csv rule_comparison_addendum1.csv rule_comparison_addendum2.csv controls.log inputs_sha256_start.txt inputs_sha256_end.txt run_compare.log original_rerun.txt"
( cd $O && shasum -a 256 $DUR > SHA256SUMS.txt ) || { echo "SHA256SUMS.txt generation FAILED"; exit 1; }
$PY $S/verify_hashes.py $O/SHA256SUMS.txt $O > "$SCR/verify.out" 2>&1 || { cat "$SCR/verify.out"; echo "SHA256SUMS.txt verification FAILED"; exit 1; }
cat $O/run_compare.log
[ "$FAIL" -eq 0 ] || exit 1
exit 0
