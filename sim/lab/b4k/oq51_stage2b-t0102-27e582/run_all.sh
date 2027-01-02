#!/bin/sh
# B4k OQ5-1 stage 2b (t0102-27e582).  ONE foreground command from the repository root:
#   sh sim/lab/b4k/oq51_stage2b-t0102-27e582/run_all.sh
# 1. checks the PREREG hash; 2. builds the UNMODIFIED stage-2a exporter (which includes the unmodified B4s source) in
# scratch and exports the two preregistered backgrounds at omega=0.474; 3. runs stage2b.py (stdlib Python): background
# check, controls (i)-(iii), Sturm node-count bisection, HS bound, nonbinding op-norm estimates, verdict;
# 4. writes SHA256SUMS.txt.  Stop rule: total wall clock <= 1200 s (else the verdict is UNCERTIFIED, PREREG S).
set -u
t0=$(date +%s)
D=sim/lab/b4k/oq51_stage2b-t0102-27e582
EXP=sim/lab/b4k/oq51_stage2a-t0102-eb990f/export_bg.cpp
OUT=data/lab/b4k/oq51_stage2b-t0102-27e582
PR=research/track-b/B4k-krein-index/oq51-stage2b-t0102-27e582
SCR=${LAB_SCRATCH:-data/lab/scratch}/s2b_run
mkdir -p "$SCR" "$OUT"
export VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
if [ "$(uname)" = "Darwin" ]; then LIBS="-framework Accelerate"; else LIBS="-llapack -lblas"; fi
( cd "$PR" && shasum -a 256 -c PREREG.sha256.txt 2>/dev/null | head -1 ) | tee "$OUT/run_log.txt"
echo "exporter source: $(shasum -a 256 $EXP) ; B4s source: $(shasum -a 256 sim/lab/b4s/b4s_spectral.cpp)" | tee -a "$OUT/run_log.txt"
g++ -O2 -std=c++17 "$EXP" -o "$SCR/export_bg" $LIBS 2>/dev/null || { echo "build failed" | tee -a "$OUT/run_log.txt"; exit 1; }
for hr in "0.05 60" "0.1 80"; do
  set -- $hr
  "$SCR/export_bg" 0.474 $1 $2 "$SCR/bg_h$1_r$2.txt" | tee -a "$OUT/run_log.txt" || exit 1
done
t1=$(date +%s)
python3 -I "$D/stage2b.py" "$OUT" "$SCR/bg_h0.05_r60.txt" "$SCR/bg_h0.1_r80.txt" >> "$OUT/run_log.txt"
rc=$?
echo "--- POST-HOC NONBINDING (PREREG_ADDENDUM_A1.md) ---" >> "$OUT/run_log.txt"
python3 -I "$D/posthoc_compressed_hs.py" "$OUT/posthoc_compressed_hs.txt" "$SCR/bg_h0.05_r60.txt" "$SCR/bg_h0.1_r80.txt" >> "$OUT/run_log.txt" || rc=1
t2=$(date +%s)
tot=$((t2 - t0))
echo "RUNTIME background=$((t1 - t0))s stage2b=$((t2 - t1))s total=${tot}s (cap 1200s)" | tee -a "$OUT/run_log.txt"
if [ "$tot" -gt 1200 ]; then echo "STOP RULE EXCEEDED: verdict is UNCERTIFIED (PREREG S)" | tee -a "$OUT/run_log.txt" "$OUT/controls_and_verdict.txt"; fi
( cd "$SCR" && shasum -a 256 bg_h*.txt ) > "$SCR/bg_sums.txt"
{
  echo "# files written or read by task t0102-27e582"
  ( cd "$PR" && shasum -a 256 PREREG.md PREREG.sha256.txt PREREG_ADDENDUM_A1.md $( [ -f REPORT.md ] && echo REPORT.md ) | sed "s|  |  $PR/|" )
  ( cd "$D" && shasum -a 256 stage2b.py posthoc_compressed_hs.py run_all.sh | sed "s|  |  $D/|" )
  shasum -a 256 "$EXP" sim/lab/b4s/b4s_spectral.cpp
  ( cd "$OUT" && shasum -a 256 background_check.txt node_count.csv hs_bound.csv controls_and_verdict.txt posthoc_compressed_hs.txt run_log.txt | sed "s|  |  $OUT/|" )
  echo "# uncommitted scratch backgrounds (regenerate with run_all.sh):"
  sed 's|  |  scratch:|' "$SCR/bg_sums.txt"
} > "$OUT/SHA256SUMS.txt"
echo "done (exit $rc)"
exit $rc
