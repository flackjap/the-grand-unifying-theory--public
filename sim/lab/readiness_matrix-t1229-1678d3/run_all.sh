#!/bin/sh
# Reproduce every output of task t1229-1678d3 from the repository root:
#   sh sim/lab/readiness_matrix-t1229-1678d3/run_all.sh
# Revision 3 (Addendum 5) adds content_checks.csv, controls NC11-NC13 and the Addendum-5 seal. Revision 2 (Addendum 4) adds corrections.csv, verdict_sources.csv and the Addendum-4 seal. Revision 1 (Addendum 3 B5): every required step is checked. Diagnostics are kept in
# run_compare.log, and the script exits 1 if any tally, control, comparison, input-hash or
# seal check fails. A step that exits 3 (structural error) also counts as a failure.
set -u
S=sim/lab/readiness_matrix-t1229-1678d3
O=data/lab/readiness_matrix-t1229-1678d3
P=research/track-d/readiness-matrix-t1229-1678d3
SCR="${LAB_SCRATCH:-data/lab/scratch}/readiness_matrix_t1229"
rm -rf "$SCR"; mkdir -p "$O" "$SCR"
PY="python3 -I -B"
FAIL=0
LOG="$SCR/run_compare.tmp"
: > "$LOG"
note() { printf '%s\n' "$*" >> "$LOG"; }
step() { # step <label> <command...>
  label=$1; shift
  if "$@"; then note "$label: ok"; else rc=$?; note "$label: FAILED (exit $rc)"; FAIL=$((FAIL + 1)); fi
}
OUTS="matrix.csv blockers.csv items.csv rule_comparison.csv section_reads.csv od_blocks.csv source_records.csv totals.csv corrections.csv verdict_sources.csv content_checks.csv independent_tally.csv"

step "input hashes (start)" $PY $S/matrix.py --root . --hash $O/input_hashes_start.txt
step "run 1" $PY $S/matrix.py --root . --out $O
step "independent tally (run 1)" $PY $S/tally.py . $O $O/independent_tally.csv
( cd $O && shasum -a 256 $OUTS > SHA256SUMS.txt ) || { note "SHA256SUMS: FAILED"; FAIL=$((FAIL + 1)); }
step "controls" $PY $S/controls.py . "$SCR/controls" $O $O/controls.log
step "run 2" $PY $S/matrix.py --root . --out "$SCR/run2"
step "independent tally (run 2)" $PY $S/tally.py . "$SCR/run2" "$SCR/run2/independent_tally.csv"
for f in $OUTS; do
  if cmp -s "$O/$f" "$SCR/run2/$f"; then r=IDENTICAL; else r=DIFFERENT; FAIL=$((FAIL + 1)); fi
  note "$f $r $(shasum -a 256 "$O/$f" | cut -d' ' -f1)"
done
step "input hashes (end)" $PY $S/matrix.py --root . --hash $O/input_hashes_end.txt
if cmp -s $O/input_hashes_start.txt $O/input_hashes_end.txt; then
  note "input hashes: unchanged ($(wc -l < $O/input_hashes_start.txt | tr -d ' ') files)"
else
  note "input hashes: CHANGED"; FAIL=$((FAIL + 1))
fi
for seal in PREREG PREREG_ADDENDUM_1 PREREG_ADDENDUM_2 PREREG_ADDENDUM_3 PREREG_ADDENDUM_4 PREREG_ADDENDUM_5; do
  if out=$(cd $P && head -1 $seal.sha256.txt | shasum -a 256 -c - 2>&1); then note "$out"; else note "seal $seal: FAILED ($out)"; FAIL=$((FAIL + 1)); fi
done
note "run_all failures: $FAIL"
cp "$LOG" $O/run_compare.log
cat $O/run_compare.log
[ "$FAIL" -eq 0 ] || exit 1
exit 0
