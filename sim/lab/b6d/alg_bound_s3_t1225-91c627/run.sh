#!/usr/bin/env bash
# Foreground runner for the stage-3 certificate processes (task t1225-91c627; review finding F2).
# Usage:  bash sim/lab/b6d/alg_bound_s3_t1225-91c627/run.sh {s3|s1} BINDIR OUTDIR
# BINDIR holds algb2, qdiag (s3) or algb (s1) built as in README.md; OUTDIR must be in the scratch area.
# Every process runs under its preregistered alarm (PREREG s3/s4: 540 s for S3, 1200 s for S1). Each process's own
# exit status is captured by `wait PID` and written as one stamp line
#   <name> exit=<status> start=<UTC> end=<UTC>
# to OUTDIR/stamps_<cell>.txt, which combine.py reads and enforces (non-zero exit -> NOT-RUN (operational)).
# The runner itself exits 0 only if every process exited 0. Nothing runs in the background after it returns.
set -u
mode=${1:?s3|s1}; B=$(cd "${2:?BINDIR}" && pwd); O=${3:?OUTDIR}
mkdir -p "$O"; O=$(cd "$O" && pwd); cd "$O" || exit 2
ts() { date -u +%Y-%m-%dT%H:%M:%SZ; }
case $mode in
  s3) AL=540; CELL=S3
      JOBS=("h32_two35|$B/algb2 64 80 0.32 two 35" "h32_two36|$B/algb2 64 80 0.32 two 36" "h32_two37|$B/algb2 64 80 0.32 two 37"
            "GC_h32_two36|GC|$B/algb2 64 80 0.32 two 36"
            "qdiag_h32_two35|$B/qdiag G_h32 64 80 0.32 35" "qdiag_h32_two36|$B/qdiag G_h32 64 80 0.32 36" "qdiag_h32_two37|$B/qdiag G_h32 64 80 0.32 37") ;;
  s1) AL=1200; CELL=S1
      JOBS=("S1_R23|$B/algb 64 80 0.16 two 23 two" "S1_R24|$B/algb 64 80 0.16 two 24 two" "S1_R25|$B/algb 64 80 0.16 two 25 two"
            "GC_S1_R24|GC|$B/algb 64 80 0.16 two 24 two") ;;
  *) echo "mode must be s3 or s1" >&2; exit 2 ;;
esac
ST=stamps_${mode}.txt; : > "$ST"
if [ $mode = s1 ]; then   # PREREG s6 runtime gate; T_END_UTC = invocation end, e.g. 2026-12-25T10:29:30Z
  : "${T_END_UTC:?set T_END_UTC for the S1 runtime gate}"
  now=$(ts); e=$(date -u -j -f %Y-%m-%dT%H:%M:%SZ "$T_END_UTC" +%s 2>/dev/null || date -u -d "$T_END_UTC" +%s)
  n=$(date -u +%s); rem=$(awk -v a="$e" -v b="$n" 'BEGIN{printf "%.2f", (a-b)/60}')
  if awk -v r="$rem" 'BEGIN{exit !(r>=35)}'; then d=START; else d=NOT-RUN; fi
  echo "GATE t_now=$now T_end=$T_END_UTC remaining_min=$rem required=35 -> S1 $d" >> "$ST"
  if [ $d != START ]; then cat "$ST"; exit 3; fi
fi
echo "$CELL start $(ts)" >> "$ST"
names=(); pids=(); starts=()
for j in "${JOBS[@]}"; do
  name=${j%%|*}; rest=${j#*|}; gc=0
  if [ "${rest%%|*}" = GC ]; then gc=1; rest=${rest#GC|}; fi
  starts+=("$(ts)"); names+=("$name")
  if [ $gc = 1 ]; then
    ALGB_GRADCHECK=1 perl -e "alarm $AL; exec @ARGV" $rest > "$name.txt" &
  else
    perl -e "alarm $AL; exec @ARGV" $rest > "$name.txt" &
  fi
  pids+=($!)
done
all=0
for i in "${!pids[@]}"; do
  wait "${pids[$i]}"; rc=$?
  [ $rc = 0 ] || all=1
  echo "${names[$i]} exit=$rc start=${starts[$i]} end=$(ts)" >> "$ST"
done
echo "$CELL end $(ts)" >> "$ST"
cat "$ST"
exit $all
