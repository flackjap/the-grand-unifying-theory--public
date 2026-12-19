#!/bin/sh
# D2 r19 isolated verification wrapper. Revision 3 rewrite (review findings R19-R2-01 and R19-R2-04); the revision-2
# version (SHA-256 f9c4cc5d...c42f) failed open.
# Every verification of this task runs only inside a copy under $LAB_SCRATCH. The script fails closed:
#  - set -eu. Any failure in scratch setup, copying, reconstruction or a pin check, or a cd, aborts with exit 3
#    before any build command;
#  - before every make, the active directory (pwd -P) must be the intended scratch copy and not the source root;
#  - failed task checks, failed controls, failed mandatory checks and manifest differences are counted, and any
#    failure makes the final exit nonzero (exit 1).
# Restricted traversal (R19-R2-04): the copy and the census skip .git/, .lab/, data/lab/scratch/, every directory
# named "submissions" and every path component starting with "stage1". The script refuses to run if any
# benchmarks/*/submissions exists in the source.
# The census compares two snapshots, so it shows only NET file changes. It cannot rule out a transient write.
# Usage (from the repository root): sh sim/lab/d2_report/r19_b4s_s4/isolated_verify.sh > "$LAB_SCRATCH/iso.log"
set -eu
die() { echo "ABORT: $*"; exit 3; }
FAILS=0
fail() { echo "FAIL: $*"; FAILS=$((FAILS + 1)); }

[ -n "${LAB_SCRATCH:-}" ] && [ -d "$LAB_SCRATCH" ] || die "LAB_SCRATCH not set or not a directory"
ROOT=$(pwd -P) || die "cannot resolve the working directory"
[ -f "$ROOT/publication/2026-12/TECHNICAL_REPORT.md" ] || die "run from the repository root"
for d in "$ROOT"/benchmarks/*/submissions; do
  [ ! -e "$d" ] || die "protected submissions present in the source tree; refusing to copy or traverse"
done
SCR=$(cd "$LAB_SCRATCH" && pwd -P) || die "cannot resolve LAB_SCRATCH"
W="$SCR/r19_iso"
[ "$W" != "$ROOT" ] || die "scratch copy would equal the source root"
export PYTHONDONTWRITEBYTECODE=1
L=data/lab/d2_report/r19_b4s_s4
T=sim/lab/d2_report/r19_b4s_s4

manifest() {
  (cd "$ROOT" && find . \( -path ./.git -o -path ./.lab -o -path ./data/lab/scratch -o -name submissions \
      -o -name 'stage1*' \) -prune -o -type f -print | LC_ALL=C sort | while IFS= read -r f; do shasum -a 256 "$f"; done)
}
incopy() {  # $1 = the intended scratch copy; abort unless it is the active directory
  here=$(pwd -P) || die "cannot resolve the active directory"
  [ "$here" = "$1" ] || die "active directory is not the intended scratch copy"
  [ "$here" != "$ROOT" ] || die "active directory is the source root"
  case "$here" in "$W"/*) ;; *) die "active directory is outside the scratch area";; esac
}

manifest > "$SCR/r19_iso_manifest_before.txt" || die "manifest (before) failed"
[ -s "$SCR/r19_iso_manifest_before.txt" ] || die "manifest (before) is empty"
rm -rf "$W" || die "cannot clear $W"
mkdir -p "$W/cur" "$W/pinned" || die "cannot create the scratch copies"
rsync -a --exclude=/.git/ --exclude=/.lab/ --exclude=/data/lab/scratch/ --exclude=submissions/ --exclude='stage1*' \
  "$ROOT/" "$W/cur/" || die "copy of the source tree failed"
rsync -a "$W/cur/" "$W/pinned/" || die "copy cur -> pinned failed"
for c in cur pinned; do
  [ -f "$W/$c/Makefile" ] && [ -f "$W/$c/$T/check_r19.py" ] || die "scratch copy $c is incomplete"
done
echo "== isolated copies: \$LAB_SCRATCH/r19_iso/cur (current drafts), \$LAB_SCRATCH/r19_iso/pinned (reconstructed pinned drafts)"

cd "$W/pinned" || die "cd to the pinned copy failed"
incopy "$W/pinned"
python3 -I -B -c "
import sys, hashlib; sys.dont_write_bytecode = True; sys.path.insert(0, '$T')
import edits_r19 as E
ok = True
for p, f, pin in ((E.REPORT, E.reverse_report, E.PIN_REPORT), (E.REGISTER, E.reverse_register, E.PIN_REGISTER)):
    r = f(open(p, 'rb').read().decode('utf-8')).encode('utf-8'); open(p, 'wb').write(r)
    eq = hashlib.sha256(r).hexdigest() == pin; ok &= eq
    print('reconstructed', p, 'sha256 equals pin:', eq)
sys.exit(0 if ok else 1)
" || die "reconstruction of the pinned drafts failed or a pin does not match"

cd "$W/cur" || die "cd to the current copy failed"
incopy "$W/cur"
# The outputs of this run, the fault-control log and the task report are written after the run, so they are
# excluded here; every other SHA256SUMS entry must verify.
grep -v -E '(isolated_verify\.log|faultcontrol\.log|D2_R19_REPORT\.md)$' "$L/SHA256SUMS.txt" > "$W/sums.in" || die "SHA256SUMS.txt unreadable"
if shasum -a 256 -c "$W/sums.in" > "$W/sums.out" 2>&1; then :; else fail "SHA256SUMS.txt"; fi
echo "== SHA256SUMS (excluding run outputs and the report): $(grep -c ': OK$' "$W/sums.out" || true) OK, $(grep -vc ': OK$' "$W/sums.out" || true) not OK"
echo "== check_r19 (current drafts)"
if python3 -I -B "$T/check_r19.py" . > "$W/check.out"; then echo "exit 0"; else fail "check_r19.py"; fi
cmp -s "$W/check.out" "$L/check_pass.log" && echo "identical to check_pass.log" || fail "check output differs from check_pass.log"
tail -2 "$W/check.out"
echo "== controls"
if python3 -I -B "$T/run_r19_controls.py" . > "$W/controls.out"; then echo "exit 0"; else fail "run_r19_controls.py"; fi
cmp -s "$W/controls.out" "$L/controls.log" && echo "identical to controls.log" || fail "controls output differs from controls.log"
tail -2 "$W/controls.out"

run_all() {
  for c in check_section10 check_section11 check_section3 check_section3_b4k check_section4_c1a check_section4_force \
      check_section4_force_r6 check_section7 check_section8; do
    printf '%s.py: ' $c; python3 -I -B sim/lab/d2_report/$c.py 2>&1 | grep -E 'RESULT|-> (FAIL|PASS)' | tail -1
  done
  printf 'check_register.py --brief: '
  python3 -I -B sim/lab/d1_register/check_register.py --brief 2>&1 | grep -E '^(R23:|R32:|R32-R34:|RESULT)' | tr '\n' ' '
  echo
}
cd "$W/pinned" || die "cd to the pinned copy failed"; incopy "$W/pinned"; run_all > "$W/before.txt"
cd "$W/cur" || die "cd to the current copy failed"; incopy "$W/cur"; run_all > "$W/after.txt"
sed -n '/^== before$/,/^== after$/p' "$L/existing_checkers_before_after.txt" | sed '1d;$d' > "$W/log_before.txt"
[ -s "$W/log_before.txt" ] || die "recorded 'before' block not found"
echo "== existing checkers (python3 -I -B; summary lines)"
cmp -s "$W/before.txt" "$W/log_before.txt" && echo "pinned drafts: identical to recorded 'before' block" || fail "pinned drafts differ from the recorded 'before' block"
cmp -s "$W/after.txt" "$W/log_before.txt" && echo "current drafts: identical to recorded 'before' block" || fail "current drafts differ from the recorded 'before' block"
grep 'check_register' "$W/after.txt" | sed 's/.*\(R32: [^;]*\);.*/\1/' || true

echo "== mandatory checks (in \$LAB_SCRATCH/r19_iso/cur)"
for t in verify replay-check stage0-verify; do
  cd "$W/cur" || die "cd to the current copy failed"
  incopy "$W/cur"
  if make "$t" > "$W/$t.out" 2>&1; then rc=0; else rc=$?; fail "make $t exit $rc"; fi
  case $t in
    verify) echo "make verify exit $rc: $(grep -E '^SUMMARY' "$W/$t.out" | tail -1 || true)";;
    replay-check) echo "make replay-check exit $rc: $(grep -E 'REPLAY REGRESSION CHECKS' "$W/$t.out" | head -1 || true); $(grep -E 'BOUNDARY SELF-TEST SUMMARY' "$W/$t.out" || true)"
                  grep -E '^\[PASS\] --self-test-fail' "$W/$t.out" | cut -c1-60 || true;;
    stage0-verify) echo "make stage0-verify exit $rc: VERIFIED OK lines $(grep -c '^VERIFIED OK' "$W/$t.out" || true), negative-control PASS lines $(grep -c '^NEGATIVE CONTROL PASS' "$W/$t.out" || true)";;
  esac
done

echo "== write-scope census (restricted traversal; net changes between two snapshots only)"
cd "$SCR" || die "cd to the scratch area failed"
n=$(find "$W" \( -name __pycache__ -o -name '*.pyc' \) | wc -l | tr -d ' ')
echo "bytecode files in isolated copies: $n"; [ "$n" = 0 ] || fail "bytecode in isolated copies"
n=$(cd "$ROOT" && find . \( -path ./.git -o -path ./.lab -o -path ./data/lab/scratch -o -name submissions -o -name 'stage1*' \) \
    -prune -o \( -name __pycache__ -o -name '*.pyc' \) -print | wc -l | tr -d ' ')
echo "bytecode files in workspace outside scratch: $n"; [ "$n" = 0 ] || fail "bytecode in workspace"
n=$(ls "$ROOT/sim" | grep -c -E '^(verify_regressions|replay_f1_h1_i1_fixed_tqli|n3_mutual_info_sweep)$' || true)
echo "build products in workspace sim/: $n"; [ "$n" = 0 ] || fail "build products in workspace sim/"
manifest > "$SCR/r19_iso_manifest_after.txt" || die "manifest (after) failed"
n=$(diff "$SCR/r19_iso_manifest_before.txt" "$SCR/r19_iso_manifest_after.txt" | grep -c '^[<>]' || true)
echo "net workspace file differences between the two snapshots (restricted traversal): $n"; [ "$n" = 0 ] || fail "workspace manifest changed"
echo "WRAPPER RESULT: $([ "$FAILS" = 0 ] && echo PASS || echo "FAIL ($FAILS)")"
[ "$FAILS" = 0 ] || exit 1
exit 0
