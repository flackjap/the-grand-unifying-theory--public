#!/bin/sh
# B4k step 3b: certification at the three remaining h=0.1, r_max=60, l=0 B4s settings (omega 0.30, 0.70, 0.90; N=599), the
# floating-pair parity test, and a PRE-REGISTERED exact bracket of the zero cluster at (0.474, 0.1, 60) on a re-export that must be
# bit-identical (SHA256) to the step-3a export.  ONE foreground command, from the repository root:
#   sh sim/lab/b4k/run_step3b.sh
# Pre-registration: research/track-b/B4k-krein-index/PREREG_STEP3B.md (S6: cap 1200 s, <= 4 concurrent worker processes,
# no new start after 1080 s, terminate at 1170 s).  Its SHA256 is checked below against the value frozen before any step-3b
# computation.  Requires a C++17 compiler, LAPACK (macOS: Accelerate; elsewhere -llapack -lblas) and python3 (stdlib only).
# Unchanged step-1/2/3a sources are built and imported; nothing earlier is modified.  Export and dgeev files stay in scratch.
# Overrides: B4K3B_OUT (default data/lab/b4k/step3b), B4K3B_SCRATCH (default ${LAB_SCRATCH:-data/lab/scratch}/b4k_step3b/run).
set -u
t0=$(date +%s)
PREREG=research/track-b/B4k-krein-index/PREREG_STEP3B.md
PREREG_SHA_FROZEN=f735b136a5f85cfd5b8238ae500e3f6435f6fef9b43e382a53988f09839e3344
OUT=${B4K3B_OUT:-data/lab/b4k/step3b}
SCR=${B4K3B_SCRATCH:-${LAB_SCRATCH:-data/lab/scratch}/b4k_step3b/run}
B="$SCR/build"
mkdir -p "$B" "$OUT"
export VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
if [ "$(uname)" = "Darwin" ]; then LIBS="-framework Accelerate"; else LIBS="-llapack -lblas"; fi
rm -f "$SCR"/*.json "$SCR"/*.log "$SCR"/dgeev_*.txt "$SCR"/k0_export_*.txt "$SCR"/driver_log.txt
psha=$(shasum -a 256 "$PREREG" | cut -d' ' -f1)
if [ "$psha" = "$PREREG_SHA_FROZEN" ]; then pl="PREREG_STEP3B SHA256 $psha = frozen value: UNCHANGED"
else pl="PREREG_STEP3B SHA256 $psha != frozen $PREREG_SHA_FROZEN: CHANGED (must be disclosed)"; fi
echo "$pl"
g++ -O2 -std=c++17 sim/lab/b4k/synthetic_control.cpp -o "$B/synthetic_control" $LIBS || exit 1
g++ -O2 -std=c++17 -Isim/lab/b4k sim/lab/b4k/export_k0.cpp -o "$B/export_k0" $LIBS || exit 1
g++ -O2 -std=c++17 sim/lab/b4k/floating_split.cpp -o "$B/floating_split" $LIBS || exit 1
t1=$(date +%s)
"$B/synthetic_control" "$SCR/synthetic_control.csv" > "$SCR/synthetic_stdout.txt" || echo "synthetic control exited nonzero"
grep '^SYNTHETIC batch A' "$SCR/synthetic_stdout.txt"
t2=$(date +%s)
python3 -I sim/lab/b4k/certify_step3b.py drive "$SCR" "$B" data/lab/b4s "$SCR/synthetic_stdout.txt" "$OUT" "$t0" "$pl"
rc=$?
t3=$(date +%s)
echo "RUNTIME build=$((t1 - t0))s synthetic=$((t2 - t1))s gates+export+dgeev+certify+bracket=$((t3 - t2))s total=$((t3 - t0))s (cap 1200s)" | tee -a "$OUT/summary.txt"
{
  ( cd "$OUT" && shasum -a 256 results.csv checks.csv dual_tolerance.csv bracket.csv summary.txt )
  echo "# uncommitted scratch files (\$LAB_SCRATCH/b4k_step3b/run/), regenerate with: sh sim/lab/b4k/run_step3b.sh"
  ( cd "$SCR" && shasum -a 256 k0_export_*.txt dgeev_*.txt synthetic_control.csv 2>/dev/null )
} > "$OUT/SHA256SUMS.txt"
rm -rf "$B"
echo "done (driver exit code $rc)"
exit $rc
