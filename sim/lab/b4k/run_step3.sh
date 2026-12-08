#!/bin/sh
# B4k step 3a: certification at the four h=0.1, r_max=40, l=0 B4s settings (N=399) with a timed pilot gating the N=599
# setting (0.474, 0.1, 60), plus the floating-pair parity test.  ONE foreground command, from the repository root:
#   sh sim/lab/b4k/run_step3.sh
# Pre-registration: research/track-b/B4k-krein-index/PREREG_STEP3.md (S6: cap 1200 s, <= 4 concurrent worker processes,
# no new start after 1080 s, terminate at 1170 s).  Its SHA256 is checked below against the value frozen before any
# step-3 computation.
# Requires a C++17 compiler, LAPACK (macOS: Accelerate; elsewhere -llapack -lblas) and python3 (stdlib only).
# Steps: (1) build (unchanged step-1/2 sources); (2) synthetic control (batch A must PASS; binding input);
# (3) gate G1 and (4) bit-for-bit regression G2 on step-2 setting (0.70,0.2,40); (5) export + dgeev of the 5 step-3 settings
# into the scratch area (SHA256 recorded); pilot certification of #1 (0.474,0.1,40), pilot gate for #5; certification of
# the remaining settings; optional non-binding exact bracket; (6) SHA256SUMS.txt.  All of (3)-(5) run inside
# certify_step3.py drive.  Export and dgeev files are NOT committed.
# Overrides: B4K3_OUT (default data/lab/b4k/step3), B4K3_SCRATCH (default ${LAB_SCRATCH:-data/lab/scratch}/b4k_step3/run).
set -u
t0=$(date +%s)
PREREG=research/track-b/B4k-krein-index/PREREG_STEP3.md
PREREG_SHA_FROZEN=741d20cdc08a0b423c1a5dcb71c714d3bc3794274266f8d14ce0a3b03a059b47
OUT=${B4K3_OUT:-data/lab/b4k/step3}
SCR=${B4K3_SCRATCH:-${LAB_SCRATCH:-data/lab/scratch}/b4k_step3/run}
B="$SCR/build"
mkdir -p "$B" "$OUT"
export VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
if [ "$(uname)" = "Darwin" ]; then LIBS="-framework Accelerate"; else LIBS="-llapack -lblas"; fi
rm -f "$SCR"/*.json "$SCR"/*.log "$SCR"/dgeev_*.txt "$SCR"/k0_export_*.txt "$SCR"/driver_log.txt "$OUT/bracket.csv"
psha=$(shasum -a 256 "$PREREG" | cut -d' ' -f1)
if [ "$psha" = "$PREREG_SHA_FROZEN" ]; then pl="PREREG_STEP3 SHA256 $psha = frozen value: UNCHANGED"
else pl="PREREG_STEP3 SHA256 $psha != frozen $PREREG_SHA_FROZEN: CHANGED (must be disclosed)"; fi
echo "$pl"
g++ -O2 -std=c++17 sim/lab/b4k/synthetic_control.cpp -o "$B/synthetic_control" $LIBS || exit 1
g++ -O2 -std=c++17 -Isim/lab/b4k sim/lab/b4k/export_k0.cpp -o "$B/export_k0" $LIBS || exit 1
g++ -O2 -std=c++17 sim/lab/b4k/floating_split.cpp -o "$B/floating_split" $LIBS || exit 1
t1=$(date +%s)
"$B/synthetic_control" "$SCR/synthetic_control.csv" > "$SCR/synthetic_stdout.txt" || echo "synthetic control exited nonzero"
grep '^SYNTHETIC batch A' "$SCR/synthetic_stdout.txt"
t2=$(date +%s)
python3 -I sim/lab/b4k/certify_step3.py drive "$SCR" "$B" data/lab/b4s "$SCR/synthetic_stdout.txt" "$OUT" "$t0" "$pl"
rc=$?
t3=$(date +%s)
echo "RUNTIME build=$((t1 - t0))s synthetic=$((t2 - t1))s gates+export+dgeev+certify(+bracket)=$((t3 - t2))s total=$((t3 - t0))s (cap 1200s)" | tee -a "$OUT/summary.txt"
{
  ( cd "$OUT" && shasum -a 256 results.csv checks.csv summary.txt; [ -f bracket.csv ] && shasum -a 256 bracket.csv )
  echo "# uncommitted scratch files (\$LAB_SCRATCH/b4k_step3/run/), regenerate with: sh sim/lab/b4k/run_step3.sh"
  ( cd "$SCR" && shasum -a 256 k0_export_*.txt dgeev_*.txt synthetic_control.csv 2>/dev/null )
} > "$OUT/SHA256SUMS.txt"
rm -rf "$B"
echo "done (driver exit code $rc)"
exit $rc
