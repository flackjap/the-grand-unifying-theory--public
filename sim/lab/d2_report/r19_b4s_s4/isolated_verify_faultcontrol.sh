#!/bin/sh
# D2 r19 revision 4: scratch-only fault-injection controls for isolated_verify.sh (review findings R19-R2-01, R19-R3-02,
# R19-R3-04). Each case puts stub commands first on PATH. The stubs record their working directory and exit with a
# chosen code; nothing is built. All cases except F2 run on restricted scratch copies of the workspace, never on the
# real workspace. F2 runs the wrapper on the real workspace, as revision 3 did, to show make never runs in the source
# root. Here the wrapper writes only inside $LAB_SCRATCH.
#  F0  positive control: copy R, make stub exit 0, no other stub. Required: exit 0, WRAPPER RESULT: PASS, 3 make calls,
#      all in R's scratch copy.
#  F1  mock root, rsync stub exit 1, make stub. Required: exit 3, 0 make calls.
#  F2  real root, make stub exit 2. Required: exit 1, 3 make calls, all in $LAB_SCRATCH/r19_iso/cur, none in the root,
#      exactly 3 FAIL lines (all make).
#  F4  copy R, make stub exit 0, diff stub exit 2. Required: exit 3, ABORT "manifest comparison failed", 0 FAIL lines.
#  F5a copy R, shasum stub omitting ./Makefile and exiting 1. Required: exit 3, manifest ABORT, 0 make calls.
#  F5b as F5a but the stub exits 0 (silently incomplete manifest). Required: exit 3, manifest ABORT, 0 make calls.
#  F6  copy R, make stub exit 0 that creates a stray file in R. Required: exit 1, 1 net difference, WRAPPER RESULT: FAIL (1).
#  F3  discrimination: the revision-3 wrapper fixture (SHA-256 e31013ed...85b0) under the F4 stubs on copy H (R without the
#      four record directories declared in existing_checkers_snapshot_r4.txt, so that its historical comparison holds).
#      Required: exit 0 and WRAPPER RESULT: PASS (it fails open on the comparison error that F4 shows the new wrapper rejects).
# The revision-2 wrapper (f9c4cc5d...c42f) of the old F3 is not available, so that case is retired. A missing or altered
# fixture gives FAULTCONTROL RESULT: INCOMPLETE (exit 4). There is no skip path to PASS.
# Usage (from the repository root): sh sim/lab/d2_report/r19_b4s_s4/isolated_verify_faultcontrol.sh
set -eu
die() { echo "ABORT: $*"; exit 3; }
incomplete() { echo "INCOMPLETE: $*"; echo "FAULTCONTROL RESULT: INCOMPLETE"; exit 4; }
[ -n "${LAB_SCRATCH:-}" ] && [ -d "$LAB_SCRATCH" ] || die "LAB_SCRATCH not set"
ROOT=$(pwd -P)
T=sim/lab/d2_report/r19_b4s_s4
WRAP="$ROOT/$T/isolated_verify.sh"
FIX="$T/fixtures/isolated_verify_rev3_FIXTURE_fails_open.sh"
FIXSHA=e31013edb72505fca9df96f8775f4469be63e3810f4691beb814339608f685b0
[ -f "$WRAP" ] || die "run from the repository root"
[ -f "$ROOT/$FIX" ] || incomplete "revision-3 wrapper fixture missing"
[ "$(shasum -a 256 "$ROOT/$FIX" | cut -c1-64)" = "$FIXSHA" ] || incomplete "revision-3 wrapper fixture altered"
REAL_SHASUM=$(command -v shasum) || die "shasum not found"
SCR=$(cd "$LAB_SCRATCH" && pwd -P)
F="$SCR/r19_faultcontrol"
rm -rf "$F"; mkdir -p "$F/bin1" "$F/binm" "$F/bind" "$F/bins"
printf '#!/bin/sh\necho "rsync stub: simulated copy failure" >&2\nexit 1\n' > "$F/bin1/rsync"
printf '%s\n' '#!/bin/sh' 'pwd -P >> "$FC_DIR/calls_$FC_CASE.txt"' \
  'if [ -n "${FC_STRAY:-}" ]; then : > "$FC_STRAY"; fi' 'exit "$FC_MAKE_RC"' > "$F/binm/make"
printf '#!/bin/sh\necho "diff stub: simulated comparison error" >&2\nexit 2\n' > "$F/bind/diff"
printf '%s\n' '#!/bin/sh' 'hit=0' \
  'for a do shift; if [ "$a" = ./Makefile ]; then hit=1; else set -- "$@" "$a"; fi; done' \
  "\"$REAL_SHASUM\" \"\$@\"; rc=\$?" 'if [ $hit = 1 ]; then exit "$FC_SHASUM_RC"; fi' 'exit $rc' > "$F/bins/shasum"
chmod +x "$F/bin1/rsync" "$F/binm/make" "$F/bind/diff" "$F/bins/shasum"
export FC_DIR="$F"
calls() { if [ -f "$F/calls_$1.txt" ]; then wc -l < "$F/calls_$1.txt" | tr -d ' '; else echo 0; fi; }
copyof() {  # $1 = target; restricted copy of the workspace with an empty scratch area
  mkdir -p "$1"
  rsync -a --exclude=/.git/ --exclude=/.lab/ --exclude=/data/lab/scratch/ --exclude=submissions/ --exclude='stage1*' \
    "$ROOT/" "$1/" || die "copy to $1 failed"
  mkdir -p "$1/data/lab/scratch"
}
runw() {  # $1 case, $2 root, $3 extra PATH prefix, $4 wrapper, $5 make-stub exit, $6 shasum-stub exit, $7 stray file; sets rc
  (cd "$2" && LAB_SCRATCH="$2/data/lab/scratch" FC_CASE="$1" FC_MAKE_RC="$5" FC_SHASUM_RC="$6" FC_STRAY="$7" \
    PATH="$3:$PATH" sh "$4") > "$F/$1.out" 2>&1 && rc=0 || rc=$?
}
ok=0
verdict() { if [ "$2" = 1 ]; then echo "$1 PASS"; else echo "$1 FAIL"; ok=1; fi; }
nfail() { grep -c '^FAIL:' "$F/$1.out" || true; }

R="$F/R"; copyof "$R"; R=$(cd "$R" && pwd -P)
H="$F/H"; copyof "$H"; H=$(cd "$H" && pwd -P)
sed -n '/^== absent$/,/^== end$/p' "$ROOT/data/lab/d2_report/r19_b4s_s4/existing_checkers_snapshot_r4.txt" | sed '1d;$d' > "$F/absent.txt"
[ "$(wc -l < "$F/absent.txt" | tr -d ' ')" = 4 ] || incomplete "declared record list unreadable"
while IFS= read -r id; do
  [ -d "$H/docs/research/review-records/$id" ] || incomplete "record directory $id absent"
  rm -rf "$H/docs/research/review-records/$id"
done < "$F/absent.txt"

runw F0 "$R" "$F/binm" "$R/$T/isolated_verify.sh" 0 0 ""
g=$(grep -c -x "$R/data/lab/scratch/r19_iso/cur" "$F/calls_F0.txt" 2>/dev/null || true)
echo "F0 positive control (make stub exit 0): exit $rc; make calls $(calls F0), in R's scratch copy $g; FAIL lines $(nfail F0); last line: $(tail -1 "$F/F0.out")"
verdict F0 "$([ "$rc" = 0 ] && [ "$(calls F0)" = 3 ] && [ "$g" = 3 ] && [ "$(tail -1 "$F/F0.out")" = 'WRAPPER RESULT: PASS' ] && echo 1 || echo 0)"

M1="$F/mock1"; mkdir -p "$M1/publication/2026-12" "$M1/data/lab/scratch"; echo mock > "$M1/publication/2026-12/TECHNICAL_REPORT.md"
M1=$(cd "$M1" && pwd -P)
runw F1 "$M1" "$F/bin1:$F/binm" "$WRAP" 2 0 ""
echo "F1 failed copy (rsync stub exit 1): exit $rc; make calls $(calls F1); last line: $(tail -1 "$F/F1.out")"
verdict F1 "$([ "$rc" = 3 ] && [ "$(calls F1)" = 0 ] && echo 1 || echo 0)"

(cd "$ROOT" && FC_CASE=F2 FC_MAKE_RC=2 FC_SHASUM_RC=0 FC_STRAY= PATH="$F/binm:$PATH" sh "$WRAP") > "$F/F2.out" 2>&1 && rc=0 || rc=$?
g=$(grep -c -x "$SCR/r19_iso/cur" "$F/calls_F2.txt" 2>/dev/null || true)
inroot=$(grep -c -x "$ROOT" "$F/calls_F2.txt" 2>/dev/null || true)
echo "F2 make stub exit 2 on the real root: exit $rc; make calls $(calls F2), in the scratch copy $g, in the source root $inroot; FAIL lines $(nfail F2) (make $(grep -c '^FAIL: make' "$F/F2.out" || true)); last line: $(tail -1 "$F/F2.out")"
verdict F2 "$([ "$rc" = 1 ] && [ "$(calls F2)" = 3 ] && [ "$g" = 3 ] && [ "$inroot" = 0 ] && [ "$(nfail F2)" = 3 ] && [ "$(grep -c '^FAIL: make' "$F/F2.out" || true)" = 3 ] && echo 1 || echo 0)"

runw F4 "$R" "$F/bind:$F/binm" "$R/$T/isolated_verify.sh" 0 0 ""
echo "F4 diff stub exit 2: exit $rc; FAIL lines $(nfail F4); last line: $(tail -1 "$F/F4.out")"
verdict F4 "$([ "$rc" = 3 ] && [ "$(nfail F4)" = 0 ] && tail -1 "$F/F4.out" | grep -q '^ABORT: manifest comparison failed (diff exit 2' && echo 1 || echo 0)"

for v in a b; do
  src=1; [ $v = b ] && src=0
  runw F5$v "$R" "$F/bins:$F/binm" "$R/$T/isolated_verify.sh" 0 "$src" ""
  echo "F5$v shasum stub omits ./Makefile, exit $src: exit $rc; make calls $(calls F5$v); last line: $(tail -1 "$F/F5$v.out")"
  verdict F5$v "$([ "$rc" = 3 ] && [ "$(calls F5$v)" = 0 ] && [ "$(tail -1 "$F/F5$v.out")" = 'ABORT: manifest (before) failed or is incomplete' ] && echo 1 || echo 0)"
done

runw F6 "$R" "$F/binm" "$R/$T/isolated_verify.sh" 0 0 "$R/F6_stray.txt"
echo "F6 stray file written into the root under test: exit $rc; $(grep '^net workspace file differences' "$F/F6.out" || true); last line: $(tail -1 "$F/F6.out")"
verdict F6 "$([ "$rc" = 1 ] && grep -q '^net workspace file differences.*: 1$' "$F/F6.out" && [ "$(tail -1 "$F/F6.out")" = 'WRAPPER RESULT: FAIL (1)' ] && echo 1 || echo 0)"
rm -f "$R/F6_stray.txt"

runw F3 "$H" "$F/bind:$F/binm" "$H/$FIX" 0 0 ""
echo "F3 revision-3 fixture under the F4 stubs (copy H): exit $rc; $(grep '^net workspace file differences' "$F/F3.out" || true); last line: $(tail -1 "$F/F3.out")"
verdict F3 "$([ "$rc" = 0 ] && [ "$(tail -1 "$F/F3.out")" = 'WRAPPER RESULT: PASS' ] && echo 1 || echo 0)"

echo "FAULTCONTROL RESULT: $([ $ok = 0 ] && echo PASS || echo FAIL)"
exit $ok
