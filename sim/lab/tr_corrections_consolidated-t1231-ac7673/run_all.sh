#!/bin/sh
# Task t1231-ac7673: regenerate every committed artifact of the consolidated correction set (prepared, NOT applied).
#   sh sim/lab/tr_corrections_consolidated-t1231-ac7673/run_all.sh [TASK_START_HASHES_FILE]
# Run from the repository root. Writes only to data/lab/tr_corrections_consolidated-t1231-ac7673/ and $LAB_SCRATCH.
# Never writes to publication/ or to any draft, and never edits an existing checker (they are run unchanged on copies).
set -eu
S=sim/lab/tr_corrections_consolidated-t1231-ac7673
D=data/lab/tr_corrections_consolidated-t1231-ac7673
PREV=sim/lab/tr_corrections_prep-t1231-5a12d9
X=${LAB_SCRATCH:-data/lab/scratch}/tr_corrections_consolidated
mkdir -p "$X" "$D"; X=$(cd "$X" && pwd)
TR=publication/2026-12/TECHNICAL_REPORT.md
PROT="$TR publication/2026-12/CLAIMS_REGISTER.md publication/2026-12/POPULAR_SCIENCE_ARTICLE.md research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md research/track-d/D2-section9-t1218-fb2b1d/SECTION9_DRAFT.md"
snap() { shasum -a 256 $PROT $(find publication/2026-12/article-release -type f | LC_ALL=C sort); }
snap > "$X/run_start.txt"

# 1. edit specification, verdicts, clause trace, ratio re-check, dry run (twice; outputs byte-identical)
python3 -I $S/build.py --root . --outdir "$D" --scratch "$X/run1"
rm -rf "$X/out2"; python3 -I $S/build.py --root . --outdir "$X/out2" --scratch "$X/run2"
for f in edit_spec.csv consistency.csv clause_trace.csv ratio_recheck.csv approved.json dryrun_sha256.txt; do cmp "$D/$f" "$X/out2/$f"; done
cmp "$X/run1/TECHNICAL_REPORT.dryrun.md" "$X/run2/TECHNICAL_REPORT.dryrun.md"
echo "build reproducibility: two runs byte-identical"
POST="$X/run1/TECHNICAL_REPORT.dryrun.md"

# 2. successor check (twice, byte-identical) and controls
python3 -I $S/successor_check.py $TR "$POST" > "$D/successor_check.log"
python3 -I $S/successor_check.py $TR "$POST" > "$X/successor_check_run2.log"
cmp "$D/successor_check.log" "$X/successor_check_run2.log"
cat "$D/successor_check.log"
python3 -I $S/run_controls.py $TR "$POST" "$X/controls" > "$D/controls.log"
tail -1 "$D/controls.log"

# 3. checker sweep: committed checkers run unchanged on scratch copies (t1231-5a12d9 pin_sweep.py + its three named checkers)
python3 -I $PREV/pin_sweep.py --root . --post "$POST" --scratch "$X/sweep" --out "$X/pin_sweep_raw.txt" > /dev/null
R="$X/root_dry"; rm -rf "$R"; mkdir -p "$R"
rsync -a --exclude data/lab/scratch --exclude .lab ./ "$R/"; cp "$POST" "$R/$TR"
{
  echo "# checker sweep, task t1231-ac7673 (checkers unchanged; scratch copies; dry-run post $(shasum -a 256 "$POST" | cut -c1-64))"
  echo "## A. t1231-5a12d9 pin_sweep.py (discovery rule of its PREREG_ADDENDUM_2), verbatim output"
  sed "s#$X#<scratch>#g" "$X/pin_sweep_raw.txt"
  echo "## B. named checkers of the t1231-5a12d9 run_all.sh"
  for side in current dryrun; do
    if [ $side = current ]; then W=.; else W="$R"; fi
    set +e
    ld=$(cd "$W" && python3 -I sim/lab/d2_report/foundfix-t1224-90a972/line_diff.py --log "$X/ld_$side.log"); e1=$?
    ca=$(cd "$W" && python3 -I sim/lab/d1_r25-t1227-9152cc/check_applied.py --root . 2>&1); e2=$?
    kb=$(cd "$W" && python3 -I sim/lab/known_defects_annex-t1230-774401/build.py --root . --out "$X/kda_$side" 2>&1); e3=$?
    set -e
    echo "### $side report sha256 $(shasum -a 256 "$W/$TR" | cut -c1-64)"
    echo "foundfix line_diff.py: exit $e1; $(echo "$ld" | tail -1)"
    grep -E '^(ERROR|FAIL)' "$X/ld_$side.log" | head -8 | cut -c1-240 | sed 's/^/  reason: /' || true
    echo "D1 r25 check_applied.py: exit $e2; $(echo "$ca" | tail -1 | cut -c1-240)"
    echo "$ca" | grep -E '^FAIL|^technical report sha256' | head -8 | cut -c1-240 | sed 's/^/  reason: /' || true
    echo "t1230-774401 build.py: exit $e3; $(echo "$kb" | head -1 | cut -c1-240)"
    echo "$kb" | sed -n '2,9p' | cut -c1-240 | sed 's/^ */  reason: /'
  done
} > "$D/checker_sweep.txt"
# C. supplementary sweep (PREREG_ADDENDUM_3 item 4): every sim/lab script naming the report, zero arguments, clones
python3 -I $S/sweep_supp.py --root . --post "$POST" --scratch "$X/supp" --out "$X/supp.txt" --timeout 60 --jobs 8
cat "$X/supp.txt" >> "$D/checker_sweep.txt"
# D. documented invocations of the reviewer-named scripts (PREREG_ADDENDUM_4)
sh $S/sweep_doc.sh "$POST" "$X/doc" >> "$D/checker_sweep.txt"
grep -c BREAKS-ON-APPLICATION "$D/checker_sweep.txt" || true

snap > "$X/run_end.txt"
{
  if [ "${1:-}" != "" ]; then echo "## task start (before any artifact)"; cat "$1"; fi
  echo "## end of run_all.sh"; cat "$X/run_end.txt"
  if [ "${1:-}" != "" ] && [ "$(sed -n '2,$p' "$1")" = "$(cat "$X/run_end.txt")" ]; then echo "RESULT: start and end identical"
  elif [ "${1:-}" = "" ] && cmp -s "$X/run_start.txt" "$X/run_end.txt"; then echo "RESULT: run start and end identical"
  else echo "RESULT: DIFFERENT"; exit 1; fi
} > "$D/inputs_sha256_start_end.txt"
tail -1 "$D/inputs_sha256_start_end.txt"
