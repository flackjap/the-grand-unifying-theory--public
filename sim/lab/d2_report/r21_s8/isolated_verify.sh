#!/bin/sh
# D2 r21 isolated verification (fail-closed). Copies the workspace to $LAB_SCRATCH/r21_iso/{edited,pinned,mutated}
# (skipping .git, .lab, data/lab/scratch, submissions and stage1* paths), reconstructs the pinned pre-task report in
# `pinned` by reversing edits_r21.json, runs the D2 r21 checker, reproduction and controls in `edited` (exit 0
# REQUIRED), a wrapper-level failure control (a mutated copy MUST fail check_r21), the existing Section 8 checker and
# its negative controls on both pinned and edited copies (expected FAIL summaries allowed; execution errors not), and
# then the three mandatory make targets in `edited` only. Every exit status is captured directly (no pipelines).
# Usage (from the repository root): sh sim/lab/d2_report/r21_s8/isolated_verify.sh
set -u
die() { echo "ABORT: $*"; exit 3; }
FAILS=0
fail() { echo "FAIL: $*"; FAILS=$((FAILS + 1)); }
[ -n "${LAB_SCRATCH:-}" ] && [ -d "$LAB_SCRATCH" ] || die "LAB_SCRATCH not set"
ROOT=$(pwd -P)
[ -f "$ROOT/publication/2026-12/TECHNICAL_REPORT.md" ] || die "run from the repository root"
for d in "$ROOT"/benchmarks/*/submissions; do [ ! -e "$d" ] || die "protected submissions present"; done
[ -x /opt/homebrew/bin/python3 ] && PATH="/opt/homebrew/bin:$PATH" && export PATH
echo "python3: $(python3 -I -B -c 'import sys; print(sys.version.split()[0])')"
echo "c++: $(c++ --version 2>/dev/null | head -1)"
export PYTHONDONTWRITEBYTECODE=1
W="$(cd "$LAB_SCRATCH" && pwd -P)/r21_iso"
case "$W" in "$ROOT"/data/lab/scratch/*) ;; *) die "scratch copy not under data/lab/scratch";; esac
rm -rf "$W" || die "rm"
mkdir -p "$W/edited" "$W/pinned" "$W/mutated" || die "mkdir"
for c in edited pinned mutated; do
  rsync -a --exclude '/.git' --exclude '/.lab' --exclude '/data/lab/scratch' --exclude 'submissions' \
    --exclude 'stage1*' "$ROOT/" "$W/$c/" || die "copy $c"
done
T=sim/lab/d2_report/r21_s8
R=publication/2026-12/TECHNICAL_REPORT.md
( cd "$W/pinned" && python3 -I -B "$T/edits_r21.py" reverse "$R" "$R.pinned" && mv "$R.pinned" "$R" ) || die "reconstruction"
P1=$(shasum -a 256 "$W/pinned/$R" | cut -d' ' -f1)
[ "$P1" = 3b21f551260dfbef7025965e52bcc57191a27f88e1682e34942cd67a4be6bd79 ] || die "pinned report hash"
echo "pinned copy reconstructed: report 3b21f551260d..."

run_req() {
  _l=$1; _d=$2; _o=$3; shift 3
  ( cd "$_d" && "$@" ) > "$_o" 2>&1
  _rc=$?
  if [ "$_rc" -eq 0 ]; then echo "$_l: exit 0; $(tail -1 "$_o")"; else fail "$_l: exit $_rc; $(tail -1 "$_o")"; fi
  RC_LAST=$_rc
  return 0
}
run_req "reproduce_by_claim_id (edited)" "$W/edited" "$W/repro.log" python3 -I -B "$T/reproduce_by_claim_id.py" --outdir "$W/repro_out"
run_req "check_r21 (edited)" "$W/edited" "$W/check_r21.log" python3 -I -B "$T/check_r21.py"
run_req "run_controls (edited)" "$W/edited" "$W/controls.log" python3 -I -B "$T/run_controls.py"

# Wrapper-level failure control: the retired universal X sentence restored in a mutated copy MUST fail check_r21.
( cd "$W/mutated" && python3 -I -B -c "
p = '$R'; t = open(p, encoding='utf-8').read()
a = 'nine B6d items receive an exterior-condition figure (X)'
assert a in t; open(p, 'w', encoding='utf-8').write(t.replace(a, 'every B6d bound verdict audited falls within it; nine B6d items receive an exterior-condition figure (X)', 1))
" ) || die "mutation"
_F0=$FAILS
echo "-- wrapper control (the next line is an EXPECTED failure of a required step on the mutated copy):"
run_req "wrapper control: check_r21 (mutated copy, MUST fail)" "$W/mutated" "$W/check_mut.log" python3 -I -B "$T/check_r21.py"
if [ "$FAILS" -eq $((_F0 + 1)) ] && [ "$RC_LAST" -ne 0 ]; then
  FAILS=$_F0; echo "wrapper fail-closed control: mutated copy rejected (exit $RC_LAST) -> OK"
else
  FAILS=$((_F0 + 1)); echo "FAIL: wrapper fail-closed control: mutated copy was NOT rejected"
fi

# Existing Section 8 checker and its negative controls (not edited), pinned versus edited.
for c in pinned edited; do
  : > "$W/checkers_$c.txt"
  for s in check_section8.py run_negative_controls_section8.py; do
    ( cd "$W/$c" && python3 -I -B "sim/lab/d2_report/$s" ) > "$W/out_${c}_$s.log" 2>&1
    rc=$?
    if [ "$rc" -ne 0 ] && [ "$rc" -ne 1 ]; then fail "$c $s: execution error (exit $rc)"; fi
    if grep -q Traceback "$W/out_${c}_$s.log"; then fail "$c $s: Traceback"; fi
    echo "$s: exit $rc; $(tail -1 "$W/out_${c}_$s.log")" >> "$W/checkers_$c.txt"
  done
done
echo "== existing Section 8 checker and controls, pinned"; cat "$W/checkers_pinned.txt"
echo "== existing Section 8 checker and controls, edited"; cat "$W/checkers_edited.txt"
echo "== check_section8.py full-output diff (pinned vs edited)"
diff "$W/out_pinned_check_section8.py.log" "$W/out_edited_check_section8.py.log"
echo "== run_negative_controls_section8.py full-output diff (pinned vs edited)"
diff "$W/out_pinned_run_negative_controls_section8.py.log" "$W/out_edited_run_negative_controls_section8.py.log" && echo "(none)"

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
      echo "make $t: exit 0; $(grep -E 'passed|failed|PASS' "$W/make_$t.log" | tail -1)"
    fi
  else
    fail "make $t: exit $rc"
  fi
done
echo "FAILS=$FAILS"
[ "$FAILS" -eq 0 ]
