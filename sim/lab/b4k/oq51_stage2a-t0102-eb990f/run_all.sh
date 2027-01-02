#!/bin/sh
# B4k OQ5-1 stage 2a (t0102-eb990f).  ONE foreground command from the repository root:
#   sh sim/lab/b4k/oq51_stage2a-t0102-eb990f/run_all.sh
# 1. checks the PREREG hash; 2. builds export_bg.cpp (includes the UNMODIFIED B4s source) in scratch and exports three
# backgrounds at omega=0.474; 3. runs galerkin.py (stdlib Python): background check, controls (i)-(iii), exact inertia
# of the P1 Gram matrices of q^UW and q_0 on (h,R) in {0.2,0.1}x{20,40}, verdicts; 4. writes SHA256SUMS.txt.
set -u
t0=$(date +%s)
D=sim/lab/b4k/oq51_stage2a-t0102-eb990f
OUT=data/lab/b4k/oq51_stage2a-t0102-eb990f
PR=research/track-b/B4k-krein-index/oq51-stage2a-t0102-eb990f
SCR=${LAB_SCRATCH:-data/lab/scratch}/s2a_run
mkdir -p "$SCR" "$OUT"
export VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
if [ "$(uname)" = "Darwin" ]; then LIBS="-framework Accelerate"; else LIBS="-llapack -lblas"; fi
( cd "$PR" && shasum -a 256 -c PREREG.sha256.txt 2>/dev/null | head -1 ) | tee "$OUT/run_log.txt"
g++ -O2 -std=c++17 "$D/export_bg.cpp" -o "$SCR/export_bg" $LIBS 2>/dev/null || { echo "build failed"; exit 1; }
for hr in "0.05 60" "0.1 60" "0.1 80"; do
  set -- $hr
  "$SCR/export_bg" 0.474 $1 $2 "$SCR/bg_h$1_r$2.txt" | tee -a "$OUT/run_log.txt" || exit 1
done
t1=$(date +%s)
python3 -I "$D/galerkin.py" "$OUT" "$SCR/bg_h0.05_r60.txt" "$SCR/bg_h0.1_r60.txt" "$SCR/bg_h0.1_r80.txt" >> "$OUT/run_log.txt"
rc=$?
t2=$(date +%s)
echo "RUNTIME background=$((t1 - t0))s galerkin=$((t2 - t1))s total=$((t2 - t0))s (cap 1200s)" | tee -a "$OUT/run_log.txt"
( cd "$SCR" && shasum -a 256 bg_h*.txt ) > "$SCR/bg_sums.txt"
{
  echo "# files written by task t0102-eb990f only"
  ( cd "$PR" && shasum -a 256 PREREG.md PREREG.sha256.txt $( [ -f REPORT.md ] && echo REPORT.md ) | sed "s|  |  $PR/|" )
  ( cd "$D" && shasum -a 256 export_bg.cpp galerkin.py run_all.sh | sed "s|  |  $D/|" )
  ( cd "$OUT" && shasum -a 256 background_check.txt inertia_table.csv controls_and_verdicts.txt run_log.txt | sed "s|  |  $OUT/|" )
  echo "# uncommitted scratch backgrounds (regenerate with run_all.sh):"
  sed 's|  |  scratch:|' "$SCR/bg_sums.txt"
} > "$OUT/SHA256SUMS.txt"
echo "done (exit $rc)"
exit $rc
