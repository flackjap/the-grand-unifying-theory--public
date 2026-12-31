#!/bin/sh
# Task t1231-5a12d9: regenerate every committed artifact of the prepared (NOT APPLIED) correction package.
#   sh sim/lab/tr_corrections_prep-t1231-5a12d9/run_all.sh [TASK_START_HASHES_FILE]
# Run from the repository root. Writes only to data/lab/tr_corrections_prep-t1231-5a12d9/ and to $LAB_SCRATCH
# (default data/lab/scratch). Never writes to publication/ and never edits an existing checker.
set -eu
S=sim/lab/tr_corrections_prep-t1231-5a12d9
D=data/lab/tr_corrections_prep-t1231-5a12d9
X=${LAB_SCRATCH:-data/lab/scratch}/tr_corrections_prep
mkdir -p "$X"; X=$(cd "$X" && pwd)   # absolute: X is used after cd into scratch roots (review F5)
TR=publication/2026-12/TECHNICAL_REPORT.md
mkdir -p "$D" "$X"
snap() { shasum -a 256 $TR publication/2026-12/CLAIMS_REGISTER.md publication/2026-12/POPULAR_SCIENCE_ARTICLE.md $(find publication/2026-12/article-release -type f | LC_ALL=C sort); }
snap > "$X/run_start.txt"

# (2) edit specification, twice, byte-identical
python3 -I $S/parse_sources.py --root . --out "$D/edit_spec.csv"
python3 -I $S/parse_sources.py --root . --out "$X/edit_spec_run2.csv"
cmp "$D/edit_spec.csv" "$X/edit_spec_run2.csv"
echo "parser reproducibility: byte-identical ($(shasum -a 256 "$D/edit_spec.csv" | cut -c1-64))"

# (6)+(3) consistency verdicts, then dry run of the applicable set on a scratch copy
python3 -I $S/dry_run.py --root . --spec "$D/edit_spec.csv" --outdir "$D" --scratch "$X/dryrun"
POST="$X/dryrun/TECHNICAL_REPORT.dryrun.md"

# (4) successor check and controls
python3 -I $S/successor_check.py $TR "$POST" > "$D/successor_check.log"
cat "$D/successor_check.log"
python3 -I $S/run_controls.py $TR "$POST" "$X/controls" > "$D/controls.log"
tail -1 "$D/controls.log"

# (5) existing pinning checkers, unchanged: current report (repo root, read-only modes) and a scratch root with the dry-run copy
R="$X/root_dry"
rm -rf "$R"; mkdir -p "$R"
rsync -a --exclude data/lab/scratch --exclude .lab ./ "$R/"
cp "$POST" "$R/$TR"
P="$D/pinning_checkers_before_dryrun.txt"
: > "$P"
for side in current dryrun; do
  if [ $side = current ]; then W=.; else W="$R"; fi
  echo "## $side report sha256 $(shasum -a 256 "$W/$TR" | cut -c1-64)" >> "$P"
  set +e
  ld=$(cd "$W" && python3 -I sim/lab/d2_report/foundfix-t1224-90a972/line_diff.py --log "$X/ld_$side.log"); e1=$?
  ca=$(cd "$W" && python3 -I sim/lab/d1_r25-t1227-9152cc/check_applied.py --root . 2>&1); e2=$?
  kb=$(cd "$W" && python3 -I sim/lab/known_defects_annex-t1230-774401/build.py --root . --out "$X/kda_$side" 2>&1); e3=$?
  set -e
  echo "foundfix line_diff.py: exit $e1; $(echo "$ld" | tail -1)" >> "$P"
  grep -E '^(ERROR|FAIL)' "$X/ld_$side.log" | sed 's/^/  reason: /' >> "$P" || true
  echo "D1 r25 check_applied.py: exit $e2; $(echo "$ca" | tail -1)" >> "$P"
  echo "$ca" | grep -E '^FAIL|^technical report sha256' | sed 's/^/  reason: /' >> "$P" || true
  echo "t1230-774401 build.py: exit $e3; $(echo "$kb" | head -1)" >> "$P"
  echo "$kb" | sed -n '2,$p' | sed 's/^ */  reason: /' >> "$P"
done
cat "$P"

# (5b) extended checker sweep, PREREG_ADDENDUM_2 rule P (revision 1, review F1); checkers unchanged, scratch copies only
python3 -I $S/pin_sweep.py --root . --post "$POST" --scratch "$X/sweep" --out "$D/checker_sweep.txt"

snap > "$X/run_end.txt"
{
  if [ "${1:-}" != "" ]; then echo "## task start (before any artifact)"; cat "$1"; fi
  echo "## end of run_all.sh"; date -u +%Y-%m-%dT%H:%M:%SZ; cat "$X/run_end.txt"
  if [ "${1:-}" != "" ] && [ "$(sed -n '2,$p' "$1")" = "$(cat "$X/run_end.txt")" ]; then echo "RESULT: start and end identical"
  elif [ "${1:-}" = "" ] && cmp -s "$X/run_start.txt" "$X/run_end.txt"; then echo "RESULT: run start and end identical"
  else echo "RESULT: DIFFERENT"; exit 1; fi
} > "$D/inputs_sha256_start_end.txt"
tail -1 "$D/inputs_sha256_start_end.txt"
