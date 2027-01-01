#!/bin/sh
# Task t0101-a1f6e1, revision 2 (PREREG_ADDENDUM_2 and _3): reproduce every committed artifact of the item-1 application.
# Part A (20 units) is applied; Part B (composed 1107/1117 + r33 header note) is PREPARED, NOT APPLIED (fallback).
#   sh sim/lab/tr_apply_item1-t0101-a1f6e1/run_all.sh [--write-report]
# Run from the repository root. Requires python3 >= 3.10 (set PYTHON3=/path/to/python3 to choose one).
# Every check below runs on scratch copies first; any failure exits non-zero BEFORE the report is written.
# Idempotent: the report may be pre-edit, Part A, or the revision-0 Part B file (rebuilt to Part A via the
# committed composed record). Writes only to data/lab/tr_apply_item1-t0101-a1f6e1/, $LAB_SCRATCH and (with
# --write-report, after all checks pass) the report itself.
set -eu
S=sim/lab/tr_apply_item1-t0101-a1f6e1
D=data/lab/tr_apply_item1-t0101-a1f6e1
TR=publication/2026-12/TECHNICAL_REPORT.md
REG=publication/2026-12/CLAIMS_REGISTER.md
PRE_PIN=2ae5bb61cb4373e117b9a3b21bbf1cb996e5230bd0e01bd553d12044edc1d6e1
POSTA_PIN=4f8262c8e64d8fe1d587d94e35dd9cd3b569ec10230a8a9946d94588e801db2c
X=${LAB_SCRATCH:-data/lab/scratch}/tr_apply_item1
rm -rf "$X"; mkdir -p "$X/bin" "$D"; X=$(cd "$X" && pwd)
die() { echo "RUN_ALL FAIL: $*"; exit 1; }
sha() { shasum -a 256 "$1" | cut -c1-64; }

# 0. interpreter (F2): >= 3.10, placed first on PATH for this script and every checker clone
PY=$(command -v "${PYTHON3:-python3}") || die "no python3"
"$PY" -I -c 'import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)' || die "python3 >= 3.10 required, got $("$PY" --version 2>&1)"
ln -sf "$PY" "$X/bin/python3"; PATH="$X/bin:$PATH"; export PATH
echo "interpreter: $(python3 --version)"
PB=$(grep '^partB_post ' $D/partB_dryrun_sha256.txt | cut -d' ' -f2)

# 1. source: the report, or the Part A file rebuilt from the revision-0 Part B report
if [ "$(sha $TR)" = "$PB" ]; then
  python3 -I $S/unapply_b.py $TR $D/composed_units.csv "$X/src.md"
else
  cp $TR "$X/src.md"
fi
# 2. Part A dry run (twice, byte-identical); both pins
python3 -I $S/apply.py --report "$X/src.md" --pre-out "$X/pre.md" --post-out "$X/post.md" --approved-out "$X/approved.json"
python3 -I $S/apply.py --report "$X/src.md" --pre-out "$X/pre2.md" --post-out "$X/post2.md" --approved-out "$X/approved2.json"
cmp "$X/post.md" "$X/post2.md"; cmp "$X/pre.md" "$X/pre2.md"; cmp "$X/approved.json" "$X/approved2.json"
[ "$(sha "$X/pre.md")" = "$PRE_PIN" ] || die "reconstructed pre-edit hash != pin"
[ "$(sha "$X/post.md")" = "$POSTA_PIN" ] || die "Part A hash != pin"
cp "$X/approved.json" "$D/approved.json"
echo "Part A dry run: two runs byte-identical; pre and Part A pins match"

# 3. Part B: PREPARED ONLY. Reproduce the revision-0 composition in scratch (twice); never written to the report
python3 -I $S/compose_trace.py --post-a "$X/post.md" --out-post "$X/postB.md" --outdir "$D" || die "compose_trace"
mkdir -p "$X/cmp2"; python3 -I $S/compose_trace.py --post-a "$X/post.md" --out-post "$X/postB2.md" --outdir "$X/cmp2" > /dev/null
cmp "$X/postB.md" "$X/postB2.md"; cmp "$D/clause_trace.csv" "$X/cmp2/clause_trace.csv"; cmp "$D/composed_units.csv" "$X/cmp2/composed_units.csv"
[ "$(sha "$X/postB.md")" = "$PB" ] || die "prepared Part B hash != recorded revision-0 hash"
echo "Part B: prepared composition reproduced (NOT APPLIED; text-identity trace only, see PREREG_ADDENDUM_2 §1)"

# 4. successor check on the scratch Part A file (twice, byte-identical) and controls
python3 -I $S/successor_check.py "$X/post.md" --approved "$D/approved.json" --pre "$X/pre.md" > "$X/succ1.log" || { cat "$X/succ1.log"; die "successor check"; }
python3 -I $S/successor_check.py "$X/post.md" --approved "$D/approved.json" --pre "$X/pre.md" > "$X/succ2.log" || die "successor check run 2"
cmp "$X/succ1.log" "$X/succ2.log"
python3 -I $S/run_controls.py "$X/post.md" "$D/approved.json" "$X/controls" "$X/postB.md" > "$D/controls.log" || { cat "$D/controls.log"; die "controls"; }
tail -1 "$D/controls.log"

# 5. original checkers unchanged on PRE and POST (Part A) clones; expectations enforced by summarize_checkers.py
sh $S/checker_prepost.sh "$X/pre.md" "$X/post.md" "$X/chk" "$D/checker_prepost.csv" > "$X/checker_summary.txt" || { cat "$X/checker_summary.txt"; die "checker expectations"; }
cat "$X/checker_summary.txt"

# 6. register checker baseline and tag check
grep -E '^FAIL' "$X/chk/R1-pre.txt" > "$X/r1pre.fail" || true
grep -E '^FAIL' "$X/chk/R1-post.txt" > "$X/r1post.fail" || true
# revision 2 (PREREG_ADDENDUM_3 §2): the five expected FAIL lines pinned verbatim by task identifier
for t in t1231-5a12d9 t1231-8241d4 t1231-97a785 t1231-ac7673 t1231-d878d3; do
  echo "FAIL: review records of task $t are not accounted for in the mapping file"
done > "$X/r1baseline.fail"
cmp "$X/r1pre.fail" "$X/r1baseline.fail" || die "check_register.py PRE FAIL lines != pinned five-identifier baseline"
cmp "$X/r1post.fail" "$X/r1baseline.fail" || die "check_register.py POST FAIL lines != pinned five-identifier baseline"
python3 -I $S/regtags.py "$X/pre.md" "$D/approved.json" $REG > "$X/regtags_pre.txt" || { cat "$X/regtags_pre.txt"; die "regtags PRE"; }
python3 -I $S/regtags.py "$X/post.md" "$D/approved.json" $REG > "$X/regtags_post.txt" || { cat "$X/regtags_post.txt"; die "regtags POST"; }
{
  echo "# sim/lab/d1_register/check_register.py, unchanged, on the PRE and POST (Part A) clones (checker_prepost.sh row R1)"
  for side in pre post; do
    echo "## $side: exit $(cat "$X/chk/R1-$side.exit"); $(grep -E '^RESULT' "$X/chk/R1-$side.txt")"
    sed 's/^/  /' "$X/r1$side.fail"
  done
  echo "## FAIL lines: PRE and POST each byte-equal the pinned five-identifier baseline (t1231-5a12d9, -8241d4, -97a785, -ac7673, -d878d3)"
  echo "## regtags.py on the reconstructed pre-edit report (tags of the old lines)"
  cat "$X/regtags_pre.txt"
  echo "## regtags.py on the post-edit (Part A) report"
  cat "$X/regtags_post.txt"
} > "$D/register_check_prepost.txt"
tail -1 "$D/register_check_prepost.txt"

# 7. runner stop-condition controls, run BEFORE the report write (revision 2, PREREG_ADDENDUM_3 §4);
#    the python<3.10 control re-invokes this script in an isolated scratch, so $X is not wiped
if [ "${RUN_ALL_NO_RUNNER_CONTROLS:-}" != 1 ]; then
  sh $S/runner_controls.sh > /dev/null || { cat "$D/runner_controls.log"; die "runner controls"; }
  tail -1 "$D/runner_controls.log"
fi
# 8. write (only now, after every check and every runner control) and re-verify on disk
if [ "${1:-}" = "--write-report" ]; then
  cp "$X/post.md" $TR
  [ "$(sha $TR)" = "$POSTA_PIN" ] || die "on-disk report hash != Part A pin after write"
  echo "report written; sha256 $(sha $TR)"
fi
python3 -I $S/successor_check.py $TR --approved "$D/approved.json" --pre "$X/pre.md" > "$D/successor_check.log" || { cat "$D/successor_check.log"; die "successor check on the on-disk report"; }
cat "$D/successor_check.log"
{
  echo "pre_reconstructed $(sha "$X/pre.md")"
  echo "partA_post $(sha "$X/post.md")"
  echo "partB_prepared_not_applied $(sha "$X/postB.md")"
  echo "report_on_disk $(sha $TR)"
  echo "changed_lines_pre_vs_disk $(diff "$X/pre.md" $TR | grep -E '^[0-9]' | tr '\n' ' ')"
} > "$D/pre_post_sha256.txt"
cat "$D/pre_post_sha256.txt"
echo "RUN_ALL: OK"
