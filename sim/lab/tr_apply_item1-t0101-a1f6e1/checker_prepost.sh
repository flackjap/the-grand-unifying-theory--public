#!/bin/sh
# Task t0101-a1f6e1, PREREG §4: run the listed ORIGINAL checkers unchanged, with their documented invocations, on
# fresh APFS clones of the tree (minus data/lab/scratch and .lab) carrying (i) the reconstructed pre-edit report and
# (ii) the post-edit report.  180 s alarm per run.  Writes only under SCRATCH_DIR, plus the CSV given as OUT_CSV.
#   sh checker_prepost.sh PRE_REPORT POST_REPORT SCRATCH_DIR OUT_CSV
set -u
PRE=$1; POST=$2; X=$3; OUT=$4
TR=publication/2026-12/TECHNICAL_REPORT.md
rm -rf "$X"; mkdir -p "$X"; X=$(cd "$X" && pwd)
rsync -a --exclude data/lab/scratch --exclude .lab ./ "$X/base_pre/"
cp "$PRE" "$X/base_pre/$TR"
cp -cR "$X/base_pre" "$X/base_post"; cp "$POST" "$X/base_post/$TR"
K=sim/lab/known_defects_annex_r2-t1230-65a0a1
S11=data/lab/s11_premise_fixes-t1230-d7fa2e
cat > "$X/cases.txt" <<EOF
C01|python3 -I sim/lab/d2_report/foundfix-t1224-90a972/line_diff.py --log "\$LAB_SCRATCH/ld.log"
C02|python3 -I sim/lab/d1_r25-t1227-9152cc/check_applied.py --root .
C03|python3 -I sim/lab/known_defects_annex-t1230-774401/build.py --root . --out "\$LAB_SCRATCH/kda"
C04|python3 -I sim/lab/s1s2_persistence_xverify-t1229-7a8fb1/check.py
C05|sh sim/lab/s1s2_persistence_xverify-t1229-7a8fb1/run_all.sh
C06|python3 -I sim/lab/s11_premise_fixes-t1230-d7fa2e/check.py . $S11/verdicts.csv $S11/proposals.csv $S11/input_hashes_start_end.txt "\$LAB_SCRATCH/s11_checks.csv"
C07|python3 -I sim/lab/ready_rows_spotaudit-t1230-2578fc/quote_check.py
C08|bash sim/lab/ready_rows_spotaudit-t1230-2578fc/run_all.sh
C09|python3 -I sim/lab/d2_s11_xverify-t1224-9232a3/run_compare.py
C10|python3 -I sim/lab/release_inventory_r2-t1226-724016/tally_check.py
C11|sh sim/lab/tr_corrections_prep-t1231-5a12d9/run_all.sh
C12|python3 -I sim/lab/tr_corrections_prep-t1231-5a12d9/dry_run.py --root . --spec data/lab/tr_corrections_prep-t1231-5a12d9/edit_spec.csv --outdir data/lab/tr_corrections_prep-t1231-5a12d9 --scratch "\$LAB_SCRATCH/dr_scr"
C13|bash $K/run_all.sh
C14|python3 -I -B $K/build.py "\$ROOT" "\$LAB_SCRATCH/kd" && echo 'C14 build.py exit 0' && python3 -I -B $K/quote_check.py "\$ROOT" "\$LAB_SCRATCH/kd"
G1|python3 -I sim/lab/d2_r31_b6dalg-t1226-cf809a/check_r31.py
G2|python3 -I sim/lab/d2_r32_b6ds5-t1226-dac83d/check_r32.py
G3|python3 -I sim/lab/persistence_xverify-t1229-1943fd/check.py
G4|python3 -I sim/lab/d2_s10_xverify_t1223-96f0ef/coverage.py
R1|python3 -I sim/lab/d1_register/check_register.py
EOF
# child-log localization commands (tab-separated; run inside the clone after the checker, output to ID-SIDE.loc)
printf '%s\t%s\n' \
  C05 'echo "check1.log:"; grep -E "ERROR|RESULT" "$LAB_SCRATCH/s1s2_t1229_7a8fb1_run2/check1.log" | cut -c1-260 | head -6' \
  C08 'echo "select.py run 1 vs committed sample.csv:"; diff "$LAB_SCRATCH/t1230-2578fc-run/sample_run1.csv" data/lab/ready_rows_spotaudit-t1230-2578fc/sample.csv | cut -c1-160 | head -6' \
  C09 'echo "tally_run1.log:"; grep -E "mismatch|disagree|validation_errors|TALLY_RESULT" "$LAB_SCRATCH/run_compare/tally_run1.log" | cut -c1-200 | head -14' \
  C06 'echo "s11_checks.csv FAIL rows:"; grep -E ",FAIL," "$LAB_SCRATCH/s11_checks.csv" | cut -c1-240 | head -25' \
  C10 'echo "tally_check.py per-ID differences:"; grep -E "per-ID total DIFF|DIFF$" "$RAW" | head -20' \
  C14 'echo "build.py traceback frames:"; grep -E "File \".*build\.py\", line [0-9]+" "$RAW" | sed "s#.*/sim/lab/#sim/lab/#" | head -6; echo "TR unit persistence (loc_c14.py):"; python3 -I "$LOCPY" .' \
  > "$X/loc.txt"
LOCPY=$(cd "$(dirname "$0")" && pwd)/loc_c14.py
one() {  # one ID SIDE
  id=$1; side=$2; cmd=$(grep "^$id|" "$X/cases.txt" | cut -d'|' -f2-)
  J="$X/$id-$side"; rm -rf "$J"; cp -cR "$X/base_$side" "$J"; mkdir -p "$J/data/lab/scratch/tmp"
  ( cd "$J" && LAB_SCRATCH="$J/data/lab/scratch" TMPDIR="$J/data/lab/scratch/tmp" ROOT="$J" \
      perl -e 'alarm 180; exec @ARGV' sh -c "$cmd" ) < /dev/null > "$X/$id-$side.raw" 2>&1
  e=$?; [ $e -eq 142 ] && e=TIMEOUT
  sed "s#$J#<clone>#g" "$X/$id-$side.raw" > "$X/$id-$side.txt"; echo "$e" > "$X/$id-$side.exit"
  # revision 1 (PREREG_ADDENDUM_2 §3): capture child logs of wrapper checkers from the clone before deleting it
  loc=$(grep "^$id	" "$X/loc.txt" | cut -f2-)
  if [ -n "$loc" ]; then
    ( cd "$J" && LAB_SCRATCH="$J/data/lab/scratch" RAW="$X/$id-$side.raw" LOCPY="$LOCPY" sh -c "$loc" ) < /dev/null 2>&1 | sed "s#$J#<clone>#g" > "$X/$id-$side.loc"
  fi
  rm -rf "$J"
}
export X; export -f one 2>/dev/null || true
for id in $(cut -d'|' -f1 "$X/cases.txt"); do for side in pre post; do echo "$id $side"; done; done > "$X/jobs.txt"
# parallel, 8 at a time (each job in its own clone)
while read -r id side; do
  one "$id" "$side" &
  while [ "$(jobs -p | wc -l)" -ge 8 ]; do sleep 1; done
done < "$X/jobs.txt"
wait
python3 -I "$(dirname "$0")/summarize_checkers.py" "$X" "$OUT"; rc=$?
rm -rf "$X/base_pre" "$X/base_post"
exit $rc  # revision 1: non-zero if any PRE/POST outcome deviates from PREREG_ADDENDUM_2 §2 item 7
