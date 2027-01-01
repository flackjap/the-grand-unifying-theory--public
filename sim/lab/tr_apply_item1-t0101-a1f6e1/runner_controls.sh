#!/bin/sh
# Task t0101-a1f6e1, revision 1 (review finding F2): discriminating controls for the runner's stop conditions.
#   sh sim/lab/tr_apply_item1-t0101-a1f6e1/runner_controls.sh   (called by run_all.sh BEFORE the report write; uses
#   its scratch checker outputs). Revision 2 (PREREG_ADDENDUM_3 §4): R7-R14 added; R5 runs in an isolated scratch.
# Each control doctors a COPY of the checker outputs in scratch and requires summarize_checkers.py to exit 1;
# the unmodified copy must exit 0. Control R5 runs run_all.sh --write-report with a python3 < 3.10 (if one exists)
# and requires a non-zero exit with the report hash unchanged. Writes only to $LAB_SCRATCH and the log named below.
set -u
S=sim/lab/tr_apply_item1-t0101-a1f6e1
D=data/lab/tr_apply_item1-t0101-a1f6e1
TR=publication/2026-12/TECHNICAL_REPORT.md
X=${LAB_SCRATCH:-data/lab/scratch}/tr_apply_item1
LOG=$D/runner_controls.log
[ -f "$X/chk/cases.txt" ] || { echo "run run_all.sh first"; exit 2; }
PATH="$X/bin:$PATH"
fails=0
ctl() {  # ctl NAME WANT_EXIT EDIT_COMMAND
  C="$X/rc_$1"; rm -rf "$C"; cp -R "$X/chk" "$C"; ( cd "$C" && sh -c "$3" )
  python3 -I $S/summarize_checkers.py "$C" "$C/out.csv" > "$C/sum.txt" 2>&1; e=$?
  r=$(tail -1 "$C/sum.txt")
  if [ "$e" = "$2" ]; then echo "$1 | want $2 got $e | OK | $r"; else echo "$1 | want $2 got $e | MISSED | $r"; fails=$((fails+1)); fi
}
{
  ctl R0_unmodified_copy 0 'true'
  ctl R1_C04_fails_on_PRE 1 'echo 1 > C04-pre.exit'
  ctl R2_C02_POST_timeout 1 'echo TIMEOUT > C02-post.exit'
  ctl R3_G4_PRE_signature_changed 1 'sed "s/hash mismatch: 2ae5/hash mismatch: 3ae5/" G4-pre.txt > t && mv t G4-pre.txt'
  ctl R4_C01_passes_POST 1 'echo 0 > C01-post.exit'
  ctl R6_R1_PRE_exit_0 1 'echo 0 > R1-pre.exit'
  # revision 2 (PREREG_ADDENDUM_3 §4)
  ctl R7_C05_POST_exit127_command_not_found 1 'echo 127 > C05-post.exit; echo "sh: sim/lab/x/run_all.sh: command not found" >> C05-post.txt'
  ctl R8_C05_POST_child_signature_removed 1 'grep -v "input hash mismatch" C05-post.loc > t; mv t C05-post.loc'
  ctl R9_C03_POST_unrelated_KeyError 1 'echo "KeyError: x" >> C03-post.txt'
  ctl R10_G1_POST_signature_changed 1 'sed "s/RESULT: FAIL (4)/RESULT: FAIL (5)/" G1-post.txt > t && mv t G1-post.txt'
  ctl R11_R1_one_id_replaced_both_sides 1 'for s in pre post; do sed "s/t1231-97a785/t1231-000000/" R1-$s.txt > t && mv t R1-$s.txt; done'
  ctl R12_C14_POST_ABSENT_localization_removed 1 'grep -v "ABSENT" C14-post.loc > t; mv t C14-post.loc'
  ctl R13_C10_POST_B6D31_diff_removed 1 'for f in C10-post.txt C10-post.loc; do grep -v "DIFF B6D-31" $f > t; mv t $f; done'
  ctl R14_C09_POST_ModuleNotFoundError 1 'echo "ModuleNotFoundError: No module named foo" >> C09-post.txt'
  OLD=/usr/bin/python3
  if [ -x "$OLD" ] && ! "$OLD" -I -c 'import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)' 2>/dev/null; then
    h0=$(shasum -a 256 $TR | cut -c1-64)
    rm -rf "$X.rc5"; mkdir -p "$X.rc5/tmp"   # isolated scratch: cannot wipe $X (PREREG_ADDENDUM_3 §4)
    LAB_SCRATCH="$X.rc5" TMPDIR="$X.rc5/tmp" RUN_ALL_NO_RUNNER_CONTROLS=1 PYTHON3=$OLD \
      sh $S/run_all.sh --write-report > "$X.rc_py.log" 2>&1; e=$?
    h1=$(shasum -a 256 $TR | cut -c1-64)
    if [ "$e" != 0 ] && [ "$h0" = "$h1" ]; then echo "R5_python_lt_3.10 | exit $e, report unchanged | OK | $(grep '^RUN_ALL FAIL' "$X.rc_py.log" | cut -c1-60)"
    else echo "R5_python_lt_3.10 | exit $e | MISSED"; fails=$((fails+1)); fi
  else
    echo "R5_python_lt_3.10 | SKIPPED (no python3 < 3.10 at $OLD)"
  fi
  echo "RUNNER_CONTROLS: $([ $fails = 0 ] && echo OK || echo "FAILED ($fails)")"
} > "$LOG"
cat "$LOG"
[ $fails = 0 ]
