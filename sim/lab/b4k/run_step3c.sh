#!/bin/sh
# B4k step 3c: pre-registered exact brackets at (0.90,0.1,60) [#A] and (0.30,0.1,60) [#B], N=599 (PREREG_STEP3C.md).
# Foreground only, from the repository root, one command per step (each under 10 min):
#   sh sim/lab/b4k/run_step3c.sh prep     # PREREG hash check, build export_k0, pencil self-test, exports, matrix gate
#   sh sim/lab/b4k/run_step3c.sh A        # #A lo+hi peval in parallel (2 workers), hard kill at 570 s
#   sh sim/lab/b4k/run_step3c.sh B        # #B idem
#   sh sim/lab/b4k/run_step3c.sh finish   # decision table -> data/lab/b4k/step3c/{bracket,checks}.csv, summary.txt, SHA256SUMS.txt
# Requires a C++17 compiler, LAPACK (macOS: Accelerate) for the unchanged export_k0 build, python3 (stdlib only).
# Exports and evaluation JSON stay in scratch (${LAB_SCRATCH:-data/lab/scratch}/b4k_step3c); only their hashes are committed.
set -u
STEP=${1:?usage: run_step3c.sh prep|A|B|finish}
PREREG=research/track-b/B4k-krein-index/PREREG_STEP3C.md
PREREG_SHA_FROZEN=$(cut -d' ' -f1 research/track-b/B4k-krein-index/PREREG_STEP3C.sha256.txt)
OUT=${B4K3C_OUT:-data/lab/b4k/step3c}
SCR=${B4K3C_SCRATCH:-${LAB_SCRATCH:-data/lab/scratch}/b4k_step3c}
B="$SCR/build"
mkdir -p "$B" "$OUT"
export VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
psha=$(shasum -a 256 "$PREREG" | cut -d' ' -f1)
if [ "$psha" != "$PREREG_SHA_FROZEN" ]; then echo "PREREG_STEP3C SHA256 $psha != recorded $PREREG_SHA_FROZEN: CHANGED, refusing to run"; exit 2; fi
echo "PREREG_STEP3C SHA256 $psha = recorded value: UNCHANGED"
t0=$(date +%s)
case "$STEP" in
  prep)
    if [ "$(uname)" = "Darwin" ]; then LIBS="-framework Accelerate"; else LIBS="-llapack -lblas"; fi
    rm -f "$SCR"/*.json "$SCR"/*.log "$SCR"/k0_export_*.txt
    g++ -O2 -std=c++17 -Isim/lab/b4k sim/lab/b4k/export_k0.cpp -o "$B/export_k0" $LIBS || exit 1
    python3 -IB sim/lab/b4k/certify_step3c.py prep "$SCR" "$B"; rc=$? ;;
  A|B)
    python3 -IB sim/lab/b4k/certify_step3c.py bracket "$SCR" "$STEP"; rc=$? ;;
  finish)
    python3 -IB sim/lab/b4k/certify_step3c.py finish "$SCR" "$OUT"; rc=$?
    {
      ( cd "$OUT" && shasum -a 256 bracket.csv checks.csv summary.txt )
      echo "# uncommitted scratch files (\$LAB_SCRATCH/b4k_step3c/), regenerate with: sh sim/lab/b4k/run_step3c.sh prep|A|B"
      ( cd "$SCR" && shasum -a 256 k0_export_*.txt gate.json peval_*.json eval_*.json 2>/dev/null )
    } > "$OUT/SHA256SUMS.txt"
    rm -rf "$B" ;;
  *) echo "unknown step $STEP"; exit 2 ;;
esac
echo "RUNTIME step=$STEP $(( $(date +%s) - t0 ))s (exit $rc)"
exit $rc
