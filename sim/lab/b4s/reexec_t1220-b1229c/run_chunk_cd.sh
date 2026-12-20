#!/bin/sh
# Task t1220-b1229c: chunked re-execution of the B4s spectral pipeline (PREREG.md §2).  Run from the repository root:
#   sh sim/lab/b4s/reexec_t1220-b1229c/run_chunk_cd.sh <ctx C|D> <chunk bg|l0|l1|l2|s0|s1|s2>
# Calls the UNMODIFIED binary built from sim/lab/b4s/b4s_spectral.cpp with the run_all.sh compile line.  Inside each chunk the
# omega jobs run concurrently (as in run_all.sh).  Context A: LAPACK threads unpinned; context B: pinned to 1 thread.
# Raw per-omega outputs go to the scratch area ($LAB_SCRATCH/b4s_reexec/<ctx>/); nothing is written to data/lab/b4s/ except
# the timing log line in data/lab/b4s/reexec-t1220-b1229c/runs_CD_log.tsv.  Exits non-zero if any binary call fails.
set -e
CTX=$1; CH=$2
S=${LAB_SCRATCH:?LAB_SCRATCH not set}
BIN=$S/b4s_build/b4s_spectral
B=$S/b4s_reexec/$CTX
LOG=data/lab/b4s/reexec-t1220-b1229c/runs_CD_log.tsv
mkdir -p "$B"
[ -x "$BIN" ] || { echo "binary missing: $BIN" >&2; exit 1; }
case "$CTX" in
  C) unset VECLIB_MAXIMUM_THREADS OMP_NUM_THREADS OPENBLAS_NUM_THREADS ;;
  D) export VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 ;;
  *) echo "bad ctx" >&2; exit 1 ;;
esac
OMEGAS="0.30 0.474 0.70 0.90"
SETTINGS="0.2:40 0.1:40 0.2:60 0.1:60"

bg_row() {  # identical to run_all.sh
  "$BIN" bg "$1" "$2" "$3" > "$B/bg_tmp_$1_$2_$3.txt" || exit 1
  tail -n 1 "$B/bg_tmp_$1_$2_$3.txt" >> "$4" || exit 1
  rm -f "$B/bg_tmp_$1_$2_$3.txt"
}
job() {  # $1 omega; one background job per omega for the requested chunk
  w=$1
  case "$CH" in
    bg) : > "$B/bg_$w.csv" || exit 1
        for s in $SETTINGS 0.05:40; do h=${s%%:*}; R=${s##*:}; bg_row "$w" "$h" "$R" "$B/bg_$w.csv"; done ;;
    l[012]) l=${CH#l}; : > "$B/spec_${w}_l$l.csv" || exit 1; : > "$B/top_${w}_l$l.csv" || exit 1
        for s in $SETTINGS; do h=${s%%:*}; R=${s##*:}
          "$BIN" spec "$w" "$l" "$h" "$R" 0 "$B/top_${w}_l$l.csv" >> "$B/spec_${w}_l$l.csv" || exit 1; done ;;
    s[012]) l=${CH#s}; : > "$B/supp_${w}_l$l.csv" || exit 1
        "$BIN" spec "$w" "$l" 0.05 40 0 >> "$B/supp_${w}_l$l.csv" || exit 1 ;;
  esac
  exit 0
}
T0=$(date +%s)
PIDS=""
for w in $OMEGAS; do ( job "$w" ) & PIDS="$PIDS $!"; done
if [ "$CH" = bg ]; then
  ( : > "$B/bg_0.47403.csv" || exit 1
    for s in 0.1:40 0.05:40; do h=${s%%:*}; R=${s##*:}; bg_row 0.47403 "$h" "$R" "$B/bg_0.47403.csv"; done ) & PIDS="$PIDS $!"
fi
NFAIL=0
for p in $PIDS; do if ! wait "$p"; then NFAIL=$((NFAIL + 1)); fi; done
T1=$(date +%s)
printf '%s\t%s\t%s\t%s\t%s\tVECLIB_MAXIMUM_THREADS=%s\n' "$CTX" "$CH" "$(date -r "$T0" '+%H:%M:%S')" "$((T1 - T0))" "$NFAIL" \
  "${VECLIB_MAXIMUM_THREADS:-unset}" >> "$LOG"
echo "ctx=$CTX chunk=$CH wall=$((T1 - T0))s failed_jobs=$NFAIL"
[ "$NFAIL" -eq 0 ] || exit 1
