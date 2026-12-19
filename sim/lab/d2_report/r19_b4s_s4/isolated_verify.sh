#!/bin/sh
# D2 r19 isolated verification wrapper. Revision 4 (review findings R19-R3-01 and R19-R3-02). Earlier versions:
# revision 2 (SHA-256 f9c4cc5d...c42f, failed open on copy errors) and revision 3 (SHA-256 e31013ed...85b0, kept as the
# fixture fixtures/isolated_verify_rev3_FIXTURE_fails_open.sh; failed open on manifest-comparison errors).
# Every verification of this task runs only inside copies under $LAB_SCRATCH. The script fails closed:
#  - set -eu. Any failure in scratch setup, copying, reconstruction, a pin check, a cd, manifest generation or
#    manifest comparison aborts with exit 3;
#  - before every make, the active directory (pwd -P) must be the intended scratch copy and not the source root;
#  - failed task checks, failed controls, failed mandatory checks, existing-checker mismatches and manifest differences
#    are counted, and any failure makes the final exit nonzero (exit 1).
# Existing checkers (R19-R3-01): summaries depend on the review records present in the snapshot. The wrapper requires
#  (a) pinned and current drafts give identical summaries in this snapshot (regression test of the draft edits);
#  (b) both give the nine recorded check_register FAIL lines;
#  (c) pinned-draft summaries equal the recorded snapshot block (existing_checkers_snapshot_r4.txt);
#  (d) pinned drafts without the four declared record directories give the historical 'before' block byte for byte
#      (existing_checkers_before_after.txt, unchanged);
#  (e) their FAIL lines equal the recorded nine minus the lines naming the declared directories.
# Restricted traversal: the copy and the census skip .git/, .lab/, data/lab/scratch/, every directory named
# "submissions" and every path component starting with "stage1". The script refuses to run if any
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
SNAP="$ROOT/$L/existing_checkers_snapshot_r4.txt"
HIST="$ROOT/$L/existing_checkers_before_after.txt"
RR=docs/research/review-records

manifest() {  # $1 = output file. Returns nonzero on any tool error or if the hash list is incomplete.
  m=$1
  (cd "$ROOT" && find . \( -path ./.git -o -path ./.lab -o -path ./data/lab/scratch -o -name submissions \
      -o -name 'stage1*' \) -prune -o -type f -print) > "$m.list" || return 1
  LC_ALL=C sort "$m.list" > "$m.sorted" || return 1
  [ -s "$m.sorted" ] || return 1
  tr '\n' '\000' < "$m.sorted" > "$m.nul" || return 1
  (cd "$ROOT" && xargs -0 shasum -a 256 < "$m.nul") > "$m" || return 1
  n1=$(wc -l < "$m.sorted" | tr -d ' ') || return 1
  n2=$(wc -l < "$m" | tr -d ' ') || return 1
  [ "$n1" = "$n2" ] || return 1
  sed 's/^[0-9a-f]\{64\}  //' "$m" > "$m.paths" || return 1
  cmp -s "$m.paths" "$m.sorted" || return 1   # every listed file hashed, in order, and nothing else
}
block() {  # $1 = file, $2 = block marker; prints the lines between "== $2" and the next "== end"
  sed -n "/^== $2\$/,/^== end\$/p" "$1" | sed '1d;$d'
}
incopy() {  # $1 = the intended scratch copy; abort unless it is the active directory
  here=$(pwd -P) || die "cannot resolve the active directory"
  [ "$here" = "$1" ] || die "active directory is not the intended scratch copy"
  [ "$here" != "$ROOT" ] || die "active directory is the source root"
  case "$here" in "$W"/*) ;; *) die "active directory is outside the scratch area";; esac
}

manifest "$SCR/r19_iso_manifest_before.txt" || die "manifest (before) failed or is incomplete"
rm -rf "$W" || die "cannot clear $W"
mkdir -p "$W/cur" "$W/pinned" "$W/hist" || die "cannot create the scratch copies"
rsync -a --exclude=/.git/ --exclude=/.lab/ --exclude=/data/lab/scratch/ --exclude=submissions/ --exclude='stage1*' \
  "$ROOT/" "$W/cur/" || die "copy of the source tree failed"
rsync -a "$W/cur/" "$W/pinned/" || die "copy cur -> pinned failed"
for c in cur pinned; do
  [ -f "$W/$c/Makefile" ] && [ -f "$W/$c/$T/check_r19.py" ] || die "scratch copy $c is incomplete"
done
echo "== isolated copies: \$LAB_SCRATCH/r19_iso/cur (current drafts), \$LAB_SCRATCH/r19_iso/pinned (reconstructed pinned drafts), \$LAB_SCRATCH/r19_iso/hist (pinned drafts without the declared record directories)"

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
rsync -a "$W/pinned/" "$W/hist/" || die "copy pinned -> hist failed"
block "$SNAP" absent > "$W/absent.txt" || die "snapshot baseline unreadable"
[ "$(wc -l < "$W/absent.txt" | tr -d ' ')" = 4 ] || die "expected four declared record directories in the snapshot baseline"
while IFS= read -r id; do
  case "$id" in t[0-9][0-9][0-9][0-9]-[0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f]) ;; *) die "malformed record id";; esac
  [ -d "$W/hist/$RR/$id" ] || die "declared record directory $id not present in the snapshot"
  rm -rf "$W/hist/$RR/$id" || die "cannot remove $id from the hist copy"
done < "$W/absent.txt"
echo "hist copy: removed $(tr '\n' ' ' < "$W/absent.txt")"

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
regfails() { python3 -I -B sim/lab/d1_register/check_register.py --brief 2>&1 | grep '^FAIL:' || true; }
for cp_ in pinned cur hist; do  # not "c": run_all's loop variable is global in sh
  cd "$W/$cp_" || die "cd to the $cp_ copy failed"; incopy "$W/$cp_"
  run_all > "$W/sum_$cp_.txt"; regfails > "$W/fails_$cp_.txt"
done
block "$SNAP" summary > "$W/snap_summary.txt" || die "snapshot baseline unreadable"
block "$SNAP" register-fail > "$W/snap_fails.txt" || die "snapshot baseline unreadable"
[ -f "$HIST" ] || die "historical baseline missing"
sed -n '/^== before$/,/^== after$/p' "$HIST" | sed '1d;$d' > "$W/hist_before.txt"
for f in snap_summary snap_fails hist_before; do [ -s "$W/$f.txt" ] || die "recorded block $f is empty"; done
cp "$W/snap_fails.txt" "$W/expect_hist_fails.txt"
while IFS= read -r id; do
  grep -v -F "review records of task $id are" "$W/expect_hist_fails.txt" > "$W/x.tmp" || die "filter failed"
  mv "$W/x.tmp" "$W/expect_hist_fails.txt"
done < "$W/absent.txt"
echo "== existing checkers (python3 -I -B; summary lines; snapshot-dependent, see existing_checkers_snapshot_r4.txt)"
cmp -s "$W/sum_pinned.txt" "$W/sum_cur.txt" && echo "(a) current drafts: summaries identical to the pinned drafts in this snapshot" || fail "(a) current-draft summaries differ from pinned-draft summaries"
cmp -s "$W/fails_pinned.txt" "$W/snap_fails.txt" && cmp -s "$W/fails_cur.txt" "$W/snap_fails.txt" && echo "(b) check_register FAIL lines, pinned and current: identical to the recorded $(wc -l < "$W/snap_fails.txt" | tr -d ' ') lines" || fail "(b) check_register FAIL lines differ from the recorded snapshot lines"
cmp -s "$W/sum_pinned.txt" "$W/snap_summary.txt" && echo "(c) pinned drafts: identical to the recorded snapshot block" || fail "(c) pinned-draft summaries differ from the recorded snapshot block"
cmp -s "$W/sum_hist.txt" "$W/hist_before.txt" && echo "(d) pinned drafts without the declared records: identical to the historical 'before' block" || fail "(d) hist copy differs from the historical 'before' block"
cmp -s "$W/fails_hist.txt" "$W/expect_hist_fails.txt" && echo "(e) hist copy FAIL lines: the recorded lines minus the declared records ($(wc -l < "$W/fails_hist.txt" | tr -d ' ') lines)" || fail "(e) hist copy FAIL lines differ from the expected set"
grep 'check_register' "$W/sum_cur.txt" | sed 's/.*\(R32: [^;]*\);.*/\1/' || true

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
manifest "$SCR/r19_iso_manifest_after.txt" || die "manifest (after) failed or is incomplete"
A="$SCR/r19_iso_manifest_before.txt"; B="$SCR/r19_iso_manifest_after.txt"; D="$SCR/r19_iso_manifest_diff.txt"
if diff "$A" "$B" > "$D"; then drc=0; else drc=$?; fi
if cmp -s "$A" "$B"; then crc=0; else crc=$?; fi
case "$drc:$crc" in
  0:0) n=0;;
  1:1) n=$(grep -c '^[<>]' "$D" || true); [ "$n" -gt 0 ] || die "diff reported differences but listed none";;
  *) die "manifest comparison failed (diff exit $drc, cmp exit $crc)";;
esac
echo "net workspace file differences between the two snapshots (restricted traversal; $(wc -l < "$A" | tr -d ' ') files hashed): $n"
[ "$n" = 0 ] || { sed -n '1,20p' "$D"; fail "workspace manifest changed"; }
echo "WRAPPER RESULT: $([ "$FAILS" = 0 ] && echo PASS || echo "FAIL ($FAILS)")"
[ "$FAILS" = 0 ] || exit 1
exit 0
