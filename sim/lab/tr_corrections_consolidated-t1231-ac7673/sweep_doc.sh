#!/bin/sh
# Task t1231-ac7673, PREREG_ADDENDUM_4 (D4 outdir per ADDENDUM_5): section D of the checker sweep (documented invocations, unchanged scripts).
#   sh sim/lab/tr_corrections_consolidated-t1231-ac7673/sweep_doc.sh DRYRUN_REPORT SCRATCH_DIR
# Run from the repository root. Writes only under SCRATCH_DIR; prints section D to stdout.
set -u
POST=$1; X=$2
TR=publication/2026-12/TECHNICAL_REPORT.md
K=sim/lab/known_defects_annex_r2-t1230-65a0a1
rm -rf "$X"; mkdir -p "$X"; X=$(cd "$X" && pwd)
rsync -a --exclude data/lab/scratch --exclude .lab ./ "$X/base_cur/"
cp -cR "$X/base_cur" "$X/base_dry"; cp "$POST" "$X/base_dry/$TR"
# run_case ID SIDE 'command...'  -> "ID SIDE exit=N | last line" plus up to 4 failure lines
run_case() {
  id=$1; side=$2; cmd=$3
  J="$X/$id-$side"; rm -rf "$J"; cp -cR "$X/base_$side" "$J"; mkdir -p "$J/data/lab/scratch/tmp"
  ( cd "$J" && LAB_SCRATCH="$J/data/lab/scratch" TMPDIR="$J/data/lab/scratch/tmp" ROOT="$J" \
      perl -e 'alarm 120; exec @ARGV' sh -c "$cmd" ) > "$X/$id-$side.out" 2>&1
  e=$?
  sed "s#$J#<clone>#g" "$X/$id-$side.out" > "$X/$id-$side.txt"
  echo "$id $side exit=$e | $(grep -v '^[[:space:]]*$' "$X/$id-$side.txt" | tail -1 | cut -c1-220)"
  grep -E 'FAIL|ERROR|Error|MISMATCH|mismatch|not found|not on draft|Traceback|line [0-9]+, in' "$X/$id-$side.txt" | head -4 | cut -c1-240 | sed 's/^/    reason: /'
  rm -rf "$J"
}
echo "## D. documented invocations (PREREG_ADDENDUM_4), unchanged scripts, fresh clones, 120 s alarm"
for side in cur dry; do
  run_case D1 $side "bash $K/run_all.sh"
  run_case D23 $side "python3 -I -B $K/build.py \"\$ROOT\" \"\$LAB_SCRATCH/kd\" && echo 'D2 build.py exit 0' && python3 -I -B $K/quote_check.py \"\$ROOT\" \"\$LAB_SCRATCH/kd\""
  run_case D4 $side "python3 -I sim/lab/tr_corrections_prep-t1231-5a12d9/dry_run.py --root . --spec data/lab/tr_corrections_prep-t1231-5a12d9/edit_spec.csv --outdir data/lab/tr_corrections_prep-t1231-5a12d9 --scratch \"\$LAB_SCRATCH/dr_scr\""
done
rm -rf "$X/base_cur" "$X/base_dry"
