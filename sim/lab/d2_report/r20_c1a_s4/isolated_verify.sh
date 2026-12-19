#!/bin/sh
# D2 r20 isolated verification, rev2 (fail-closed; rev1 review R2, rev2 review R1: register-checker step). Copies the workspace to $LAB_SCRATCH/r20_iso/{edited,
# pinned} (skipping .git, .lab, data/lab/scratch, submissions and stage1* paths), reconstructs the pinned drafts in
# the second copy, runs the task checker and controls (exit status REQUIRED to be 0), the existing section checkers
# and check_register.py --brief on both copies (expected FAIL summaries allowed, execution errors not), a
# wrapper-level failure control (a mutated copy MUST make the required-step runner fail), then the three mandatory
# make targets in the edited copy only. No pipelines hide exit statuses: every command writes to a file first and
# its own exit status is captured. python3 >= 3.10 (stage0 fixtures), -I -B and PYTHONDONTWRITEBYTECODE=1.
# Usage (from the repository root): sh sim/lab/d2_report/r20_c1a_s4/isolated_verify.sh
set -u
die() { echo "ABORT: $*"; exit 3; }
FAILS=0
fail() { echo "FAIL: $*"; FAILS=$((FAILS + 1)); }
[ -n "${LAB_SCRATCH:-}" ] && [ -d "$LAB_SCRATCH" ] || die "LAB_SCRATCH not set"
ROOT=$(pwd -P)
[ -f "$ROOT/publication/2026-12/TECHNICAL_REPORT.md" ] || die "run from the repository root"
for d in "$ROOT"/benchmarks/*/submissions; do [ ! -e "$d" ] || die "protected submissions present"; done
[ -x /opt/homebrew/bin/python3 ] && PATH="/opt/homebrew/bin:$PATH" && export PATH
python3 -I -B -c 'import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)' || die "python3 >= 3.10 required"
echo "python3: $(python3 -I -B -c 'import sys; print(sys.version.split()[0])')"
export PYTHONDONTWRITEBYTECODE=1
W="$(cd "$LAB_SCRATCH" && pwd -P)/r20_iso"
case "$W" in "$ROOT"/data/lab/scratch/*) ;; *) die "scratch copy not under data/lab/scratch";; esac
rm -rf "$W" || die "rm"
mkdir -p "$W/edited" "$W/pinned" "$W/mutated" || die "mkdir"
for c in edited pinned mutated; do
  rsync -a --exclude '/.git' --exclude '/.lab' --exclude '/data/lab/scratch' --exclude 'submissions' \
    --exclude 'stage1*' "$ROOT/" "$W/$c/" || die "copy $c"
done
T=sim/lab/d2_report/r20_c1a_s4
( cd "$W/pinned" && python3 -I -B -c "
import sys; sys.path.insert(0, '$T'); sys.dont_write_bytecode = True
import edits_r20 as E
for p, rev in ((E.REPORT, E.reverse_report), (E.REGISTER, E.reverse_register)):
    t = open(p, 'rb').read().decode('utf-8'); open(p, 'wb').write(rev(t).encode('utf-8'))
" ) || die "reconstruction"
P1=$(shasum -a 256 "$W/pinned/publication/2026-12/TECHNICAL_REPORT.md" | cut -d' ' -f1)
P2=$(shasum -a 256 "$W/pinned/publication/2026-12/CLAIMS_REGISTER.md" | cut -d' ' -f1)
[ "$P1" = f04f799c49173c546cf177fb5514ee08262f5985616b4e444fc9c5b4d98ffea3 ] || die "pinned report hash"
[ "$P2" = 4ffb4b113e814215dc0c94251d7fe696863a30d13f68d1af7ad81109a68ef376 ] || die "pinned register hash"
echo "pinned copy reconstructed: report f04f799c..., register 4ffb4b11..."

# run_req LABEL DIR LOG CMD...: a REQUIRED step; nonzero exit => fail. Exit status captured directly (no pipe).
run_req() {
  _l=$1; _d=$2; _o=$3; shift 3
  ( cd "$_d" && "$@" ) > "$_o" 2>&1
  _rc=$?
  if [ "$_rc" -eq 0 ]; then echo "$_l: exit 0; $(tail -1 "$_o")"; else fail "$_l: exit $_rc; $(tail -1 "$_o")"; fi
  RC_LAST=$_rc
  return 0
}
run_req "check_r20 (edited)" "$W/edited" "$W/check_r20.log" python3 -I -B "$T/check_r20.py" .
run_req "run_r20_controls (edited)" "$W/edited" "$W/controls.log" python3 -I -B "$T/run_r20_controls.py" .

# Wrapper-level failure control: an undeclared edit (pinned line 491 gets a trailing space) in a third copy must make
# the required-step runner record a failure; the failure counter is then restored and the result asserted.
( cd "$W/mutated" && python3 -I -B -c "
p = 'publication/2026-12/TECHNICAL_REPORT.md'; t = open(p, 'rb').read().decode('utf-8').split('\n')
t[491] += ' '; open(p, 'wb').write('\n'.join(t).encode('utf-8'))
" ) || die "mutation"
_F0=$FAILS
echo "-- wrapper control (the next line is an EXPECTED failure of a required step on the mutated copy):"
run_req "wrapper control: check_r20 (mutated copy, MUST fail)" "$W/mutated" "$W/check_mut.log" \
  python3 -I -B "$T/check_r20.py" .
if [ "$FAILS" -eq $((_F0 + 1)) ] && [ "$RC_LAST" -ne 0 ]; then
  FAILS=$_F0; echo "wrapper fail-closed control: mutated copy rejected (exit $RC_LAST) and counted by the runner -> OK"
else
  FAILS=$((_F0 + 1)); echo "FAIL: wrapper fail-closed control: mutated copy was NOT counted as a failure"
fi

# Existing checkers: expected to report FAIL summaries on both drafts. rev2 (review R1): every checker, including
# check_register.py, must exit 0 or 1, print no Traceback and end with a recognizable completed summary line;
# anything else (missing script, exit 2, silent exit, crash) is a wrapper failure.
SEC_SUMMARY='^(RESULT:? (PASS|FAIL)|AUDIT: |check_section[0-9a-z_]*: .* -> (PASS|FAIL)$)'
REG_SUMMARY='^RESULT: (PASS|FAIL \([0-9]+ problems?\))$'
# check_ok LABEL LOG RC REGEX: 0 if the run completed (rc in {0,1}, no Traceback, last line matches REGEX)
check_ok() {
  if [ "$3" -ne 0 ] && [ "$3" -ne 1 ]; then fail "$1: execution error (exit $3)"; return 1; fi
  if grep -q Traceback "$2"; then fail "$1: execution error (Traceback, exit $3)"; return 1; fi
  if ! tail -1 "$2" | grep -Eq "$4"; then fail "$1: no completed summary line (exit $3)"; return 1; fi
  return 0
}
# run_reg COPYDIR TAG: run check_register.py --brief in COPYDIR, fail-closed
run_reg() {
  if [ ! -f "$1/sim/lab/d1_register/check_register.py" ]; then
    fail "$2 check_register: script missing"; REG_LINE="check_register.py --brief: MISSING"; return 0
  fi
  ( cd "$1" && python3 -I -B sim/lab/d1_register/check_register.py --brief ) > "$W/out_$2_reg.log" 2>&1
  _rc=$?
  check_ok "$2 check_register" "$W/out_$2_reg.log" "$_rc" "$REG_SUMMARY"
  REG_LINE="check_register.py --brief: exit $_rc; $(grep -c . "$W/out_$2_reg.log") lines; $(tail -1 "$W/out_$2_reg.log")"
  return 0
}
for c in pinned edited; do
  : > "$W/checkers_$c.txt"
  for s in "$W/$c"/sim/lab/d2_report/check_section*.py "$W/$c"/sim/lab/d2_report/audit_strongest_section4_c1a.py; do
    b=$(basename "$s"); ( cd "$W/$c" && python3 -I -B "sim/lab/d2_report/$b" ) > "$W/out_${c}_$b.log" 2>&1
    rc=$?
    check_ok "$c $b" "$W/out_${c}_$b.log" "$rc" "$SEC_SUMMARY"
    echo "$b: exit $rc; $(tail -1 "$W/out_${c}_$b.log")" >> "$W/checkers_$c.txt"
  done
  run_reg "$W/$c" "$c"
  echo "$REG_LINE" >> "$W/checkers_$c.txt"
done

# rev2 wrapper controls for the register step (review R1), on the mutated copy: (a) check_register.py absent,
# (b) check_register.py replaced by a script that exits 0 silently, (c) one that exits 2. Each MUST be counted as
# exactly one failure; the counter is then restored.
_REG="$W/mutated/sim/lab/d1_register/check_register.py"
mv "$_REG" "$_REG.aside" || die "move register checker aside"
for v in absent silent exit2; do
  rm -f "$_REG"
  case $v in
    silent) printf 'raise SystemExit(0)\n' > "$_REG" ;;
    exit2) printf 'import sys\nprint("RESULT: PASS")\nsys.exit(2)\n' > "$_REG" ;;
  esac
  _F0=$FAILS
  echo "-- wrapper control (the next line is an EXPECTED failure: register checker $v):"
  run_reg "$W/mutated" "mutated_$v"
  if [ "$FAILS" -eq $((_F0 + 1)) ]; then
    FAILS=$_F0; echo "wrapper fail-closed control (register checker $v): counted as a failure -> OK"
  else
    FAILS=$((_F0 + 1)); echo "FAIL: wrapper fail-closed control (register checker $v) was NOT counted as a failure"
  fi
done
rm -f "$_REG"; mv "$_REG.aside" "$_REG" || die "restore register checker"
echo "== existing checkers, pinned"; cat "$W/checkers_pinned.txt"
echo "== existing checkers, edited"; cat "$W/checkers_edited.txt"
if diff "$W/checkers_pinned.txt" "$W/checkers_edited.txt" > "$W/checkers.diff"; then
  echo "== diff: none"
else
  echo "== diff (to be explained):"; cat "$W/checkers.diff"
fi
echo "== check_register.py --brief full-output diff (pinned vs edited), changed lines only, truncated"
diff "$W/out_pinned_reg.log" "$W/out_edited_reg.log" | grep -E '^[<>]' | cut -c1-140
echo "== new FAIL lines (edited minus pinned)"
for b in check_section4_c1a.py check_section7.py check_section4_force_r6.py; do
  grep -E '^(FAIL|RESULT)' "$W/out_pinned_$b.log" | sort > "$W/fp_$b"; grep -E '^(FAIL|RESULT)' "$W/out_edited_$b.log" | sort > "$W/fe_$b"
  echo "-- $b"; comm -13 "$W/fp_$b" "$W/fe_$b"
done

cd "$W/edited" || die "cd edited"
[ "$(pwd -P)" = "$W/edited" ] || die "not in scratch copy"
for t in verify replay-check stage0-verify; do
  make "$t" > "$W/make_$t.log" 2>&1
  rc=$?
  if [ "$rc" -eq 0 ]; then
    if [ "$t" = stage0-verify ]; then
      n=$(grep -c 'VERIFIED OK' "$W/make_$t.log")
      if [ "$n" -ge 2 ]; then echo "make stage0-verify: exit 0; VERIFIED OK, both optimization levels"
      else fail "make stage0-verify: exit 0 but $n VERIFIED OK lines"; fi
    else
      echo "make $t: exit 0; $(grep -E 'passed|failed' "$W/make_$t.log" | tail -1)"
    fi
  else
    fail "make $t: exit $rc (see $W/make_$t.log)"; tail -5 "$W/make_$t.log"
  fi
done
echo "FAILS=$FAILS"
[ "$FAILS" -eq 0 ]
