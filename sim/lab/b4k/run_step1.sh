#!/bin/sh
# B4k step 1: regenerate every file in data/lab/b4k from scratch, in the foreground.  Run from the repository root:
#   sh sim/lab/b4k/run_step1.sh
# Requires a C++17 compiler, LAPACK (macOS: Accelerate; elsewhere -llapack -lblas) and python3 (stdlib only).
# Steps: (1) synthetic control (both batches; batch A is the pre-registered binding one), (2) export of the B4s-assembled
# K_0 and G at (omega,h,r_max) = (0.474,0.2,40) through the UNMODIFIED sim/lab/b4s/b4s_spectral.cpp, (3) exact-rational
# certification and the pre-registered verdict, (4) SHA256SUMS.txt.  LAPACK threads are pinned (VECLIB_MAXIMUM_THREADS=1).
# Overrides: B4K_OUT (default data/lab/b4k), B4K_BUILD (default $TMPDIR/b4k_build or /tmp/b4k_build; deleted at the end).
set -e
OUT=${B4K_OUT:-data/lab/b4k}
B=${B4K_BUILD:-${TMPDIR:-/tmp}/b4k_build}
mkdir -p "$B" "$OUT"
export VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
if [ "$(uname)" = "Darwin" ]; then LIBS="-framework Accelerate"; else LIBS="-llapack -lblas"; fi
t0=$(date +%s)
g++ -O2 -std=c++17 sim/lab/b4k/synthetic_control.cpp -o "$B/synthetic_control" $LIBS
g++ -O2 -std=c++17 -Isim/lab/b4k sim/lab/b4k/export_k0.cpp -o "$B/export_k0" $LIBS
t1=$(date +%s)
"$B/synthetic_control" "$OUT/synthetic_control.csv" > "$B/synthetic_stdout.txt"
cat "$B/synthetic_stdout.txt"
t2=$(date +%s)
"$B/export_k0" 0.474 0.2 40 "$OUT/k0_export_w0474_h02_r40.txt"
t3=$(date +%s)
python3 -I sim/lab/b4k/certify_inertia.py "$OUT/k0_export_w0474_h02_r40.txt" data/lab/b4s "$B/synthetic_stdout.txt" \
  "$OUT/inertia_w0474_h02_r40.txt" "$OUT/summary.txt"
t4=$(date +%s)
echo "RUNTIME build=$((t1 - t0))s synthetic=$((t2 - t1))s export=$((t3 - t2))s certify=$((t4 - t3))s total=$((t4 - t0))s" | tee -a "$OUT/summary.txt"
( cd "$OUT" && shasum -a 256 synthetic_control.csv k0_export_w0474_h02_r40.txt inertia_w0474_h02_r40.txt summary.txt > SHA256SUMS.txt )
rm -rf "$B"
echo "done"
