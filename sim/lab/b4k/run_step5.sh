#!/bin/sh
# B4k step 5: the single preregistered numerical case (PREREG_STEP5.md section S).  ONE foreground command, repository root:
#   sh sim/lab/b4k/run_step5.sh
# Exports K_0 at omega=0.474, h=0.2, r_max in {40,60,80} with the UNMODIFIED sim/lab/b4k/export_k0.cpp (which includes the
# unmodified B4s source), then sim/lab/b4k/step5_eigs.py computes the lowest six floating eigenpairs (LAPACK dsyev via ctypes),
# residuals, channel weights, and evaluates the frozen predictions.  Exports stay in scratch.  Writes
# data/lab/b4k/step5/{results.csv,summary.txt,SHA256SUMS.txt}.  Requires a C++17 compiler, LAPACK, python3 (stdlib only).
set -u
t0=$(date +%s)
PREREG=research/track-b/B4k-krein-index/PREREG_STEP5.md
PREREG_SHA_FROZEN=2404ca47c6c7ae1b8c2190000e3ec4a0988d91892fce2b5550a7cd258926de88
OUT=${B4K5_OUT:-data/lab/b4k/step5}
SCR=${B4K5_SCRATCH:-${LAB_SCRATCH:-data/lab/scratch}/b4k_step5/run}
B="$SCR/build"
mkdir -p "$B" "$OUT"
export VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
if [ "$(uname)" = "Darwin" ]; then LIBS="-framework Accelerate"; else LIBS="-llapack -lblas"; fi
psha=$(shasum -a 256 "$PREREG" | cut -d' ' -f1)
if [ "$psha" = "$PREREG_SHA_FROZEN" ]; then pl="PREREG_STEP5 SHA256 $psha = frozen value: UNCHANGED"
else pl="PREREG_STEP5 SHA256 $psha != frozen $PREREG_SHA_FROZEN: CHANGED (must be disclosed)"; fi
echo "$pl"
g++ -O2 -std=c++17 -Isim/lab/b4k sim/lab/b4k/export_k0.cpp -o "$B/export_k0" $LIBS || exit 1
t1=$(date +%s)
for R in 40 60 80; do
  "$B/export_k0" 0.474 0.2 $R "$SCR/k0_export_w0474_h02_r$R.txt" || echo "EXPORT r_max=$R exited nonzero (operational)"
done
t2=$(date +%s)
python3 -I sim/lab/b4k/step5_eigs.py "$OUT" "$pl" "$SCR/k0_export_w0474_h02_r40.txt" "$SCR/k0_export_w0474_h02_r60.txt" \
  "$SCR/k0_export_w0474_h02_r80.txt"
rc=$?
t3=$(date +%s)
echo "RUNTIME build=$((t1 - t0))s export=$((t2 - t1))s eigs+checks=$((t3 - t2))s total=$((t3 - t0))s (cap 600s)" | tee -a "$OUT/summary.txt"
{
  ( cd "$OUT" && shasum -a 256 results.csv summary.txt )
  echo "# uncommitted scratch exports (\$LAB_SCRATCH/b4k_step5/run/), regenerate with: sh sim/lab/b4k/run_step5.sh"
  ( cd "$SCR" && shasum -a 256 k0_export_*.txt )
} > "$OUT/SHA256SUMS.txt"
rm -rf "$B"
echo "done (exit code $rc)"
exit $rc
