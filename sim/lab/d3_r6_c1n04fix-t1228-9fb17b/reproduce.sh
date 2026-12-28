#!/bin/sh
# D3 r6 (task t1228-9fb17b): reproduce every artifact of this task.
# Usage (from the repository root): sh sim/lab/d3_r6_c1n04fix-t1228-9fb17b/reproduce.sh
# Needs LAB_SCRATCH, python3 >= 3.10, g++. Writes only to $LAB_SCRATCH/d3r6 and data/lab/d3_r6_c1n04fix-t1228-9fb17b.
# Committed check logs are filtered: lines naming J1/J2/stage-0 benchmarks are dropped (count recorded).
set -eu
[ -n "${LAB_SCRATCH:-}" ] || { echo "LAB_SCRATCH not set"; exit 3; }
ROOT=$(pwd -P)
T=sim/lab/d3_r6_c1n04fix-t1228-9fb17b
D=data/lab/d3_r6_c1n04fix-t1228-9fb17b
S="$(cd "$LAB_SCRATCH" && pwd -P)/d3r6"
export PYTHONDONTWRITEBYTECODE=1
PRE_ART=fd8d95649bbe50566fe619b6dbe893200ff8743153161d358d964ef291a372e0
PRE_REG=e17a90bc9ed280d7f1bd67b9255d669be4c48abf39032df4d705fb79336a314e

# 1. independent exact derivations + controls
python3 -I -B $T/i1_i2_dynamics.py $D
python3 -I -B $T/i3_i4_spectrum.py $D
python3 -I -B $T/i2_scope_check.py $D   # revision 1 (R1): I2 is existential, not universal

# 2. executed C3 run (floating point), TEST C3-2 lines only
mkdir -p "$S"
g++ -O3 -std=c++17 sim/c3_emergent_spin2.cpp -o "$S/c3"
"$S/c3" > "$S/c3_out.txt"
grep "k0\*a" "$S/c3_out.txt" > $D/c3_test_c3_2_lines.txt

# 3. pre and post scratch copies
rm -rf "$S/pre" "$S/post"
for v in pre post; do
  rsync -a --exclude '/.git' --exclude '/.lab' --exclude '/data/lab/scratch' "$ROOT/" "$S/$v/"
done
h=$(shasum -a 256 publication/2026-12/POPULAR_SCIENCE_ARTICLE.md | cut -c1-64)
if [ "$h" = "$PRE_ART" ]; then
  python3 -I -B $T/apply_edits.py "$S/post" both; MODE=prepared
else
  python3 -I -B $T/apply_edits.py "$S/pre" revert; MODE=applied
fi
[ "$(shasum -a 256 "$S/pre/publication/2026-12/POPULAR_SCIENCE_ARTICLE.md" | cut -c1-64)" = "$PRE_ART" ] || { echo "pre article hash mismatch"; exit 4; }
[ "$(shasum -a 256 "$S/pre/publication/2026-12/CLAIMS_REGISTER.md" | cut -c1-64)" = "$PRE_REG" ] || { echo "pre register hash mismatch"; exit 4; }
echo "mode: $MODE (working tree is the $MODE state)"

# 4. named checks, pre and post (exit codes recorded, never hidden)
filt() { grep -v -i -e 'J1' -e 'J2' -e 'stage0' -e 'stage 0' || true; }
for v in pre post; do
  ( cd "$S/$v" && { python3 -I -B sim/lab/d3_article/check_article.py > "$S/ca_$v.txt" 2>&1; echo "exit $?" >> "$S/ca_$v.txt"; } ) || true
  ( cd "$S/$v" && { python3 -I -B sim/lab/d3_article/run_controls.py > "$S/rc_$v.txt" 2>&1; echo "exit $?" >> "$S/rc_$v.txt"; } ) || true
  ( cd "$S/$v" && { python3 -I -B sim/lab/d1_register/check_register.py > "$S/cr_$v.txt" 2>&1; echo "exit $?" >> "$S/cr_$v.txt"; } ) || true
  sed "s#$S/$v#COPY#g" "$S/ca_$v.txt" | filt > $D/check_article_$v.txt
  sed "s#$S/$v#COPY#g" "$S/rc_$v.txt" | filt > $D/controls_$v.txt
  sed "s#$S/$v#COPY#g" "$S/cr_$v.txt" | grep -e FAIL -e '^exit' | filt > $D/check_register_$v.txt
  for f in ca rc cr; do
    echo "$f $v: total lines $(wc -l < "$S/${f}_$v.txt"), filtered-out lines $(sed "s#$S/$v#COPY#g" "$S/${f}_$v.txt" | grep -c -i -e 'J1' -e 'J2' -e 'stage0' -e 'stage 0' || true)"
  done
done > $D/check_logs_meta.txt
# revision 1 (R3): capture each Python status before displaying output; never hide it behind a pipe
FAILED=""
run_rec() { _out=$1; shift; _rc=0; "$@" > "$_out" 2>&1 || _rc=$?; cat "$_out"; [ "$_rc" -eq 0 ] || FAILED="$FAILED ${4:-?}:$_rc"; }
run_rec $D/compare_checks.txt python3 -I -B $T/compare_checks.py $D

# 5. sentence diff and blocker probe (all checkers under sim/lab that read the article or register)
python3 -I -B $T/sentence_diff.py "$S/pre" "$S/post" $D/sentence_diff.txt
RP="$S/pre/publication/2026-12/CLAIMS_REGISTER.md"; RQ="$S/post/publication/2026-12/CLAIMS_REGISTER.md"
{ echo "pre register bytes $(wc -c < "$RP"), lines $(wc -l < "$RP"); post bytes $(wc -c < "$RQ"), lines $(wc -l < "$RQ")"
  if head -c "$(wc -c < "$RP")" "$RQ" | cmp -s - "$RP"; then echo "post register starts with the full pre register byte-for-byte: yes"; else echo "post register prefix: DIFFERS"; fi
  echo "headings ('#' lines) added to the register: $(tail -c +"$(( $(wc -c < "$RP") + 1 ))" "$RQ" | grep -c '^#' || true)"
  echo "appended non-empty lines: $(tail -c +"$(( $(wc -c < "$RP") + 1 ))" "$RQ" | grep -c . || true)"
} > $D/register_append_check.txt
cat $D/register_append_check.txt
cat $D/controls_i1_i2.csv > $D/controls.csv; tail -n +2 $D/controls_i3_i4.csv >> $D/controls.csv
rm -rf "$S/probe_runs" "$S/probe_out"
run_rec $D/blocker_probe_summary.txt python3 -I -B $T/blocker_probe.py "$S/pre" "$S/post" $D/blocker_probe.csv 120 10
run_rec $D/blocker_fail_line_delta.txt python3 -I -B $T/fail_line_delta.py "$S/pre" "$S/post" $D/blocker_probe.csv
# revision 1 (R2): the 20 argument-requiring checkers with their documented arguments
rm -rf "$S/probe_args_runs"
run_rec "$S/bpa_summary.txt" python3 -I -B $T/blocker_probe_args.py "$S/pre" "$S/post" "$S/bpa.csv" "$S/bpa_tails.txt" 300 10
grep -v -i -e J1 -e J2 -e stage0 "$S/bpa.csv" > $D/blocker_probe_args.csv || true
sed "s#$S#SCRATCH#g" "$S/bpa_tails.txt" | grep -v -i -e J1 -e J2 -e stage0 > $D/blocker_probe_args_tails.txt || true
if [ -n "$FAILED" ]; then echo "reproduce.sh: FAILED or BLOCKED:$FAILED"; exit 1; fi
echo "reproduce.sh: done (all comparisons passed, no blocker)"
