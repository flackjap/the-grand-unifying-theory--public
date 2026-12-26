#!/usr/bin/env bash
# Foreground batch runner, B6d stage 5b (task t1226-994c1b), PREREG s6. It is the stage-5a runner
# sim/lab/b6d/alg_bound_s5a_t1226-4862d7/run_s5a.sh with the stage-5b job list (C3 only), alarm 2400 s and
# gate 45 min. Same status-record format, which the inherited stage-3 combine.stamps() enforces.
# Usage:  T_END_UTC=2026-12-26T10:11:00Z bash run_s5b.sh BINDIR OUTDIR     (OUTDIR in the scratch area)
# BINDIR holds algb2 and qdiag, both built against sim/lab/b6d/e7_two_body_b6d.cpp (README.md).
# The three processes run in parallel, each under `perl alarm 2400`.
set -u
B=$(cd "${1:?BINDIR}" && pwd); O=${2:?OUTDIR}
mkdir -p "$O"; O=$(cd "$O" && pwd); cd "$O" || exit 2
ts() { date -u +%Y-%m-%dT%H:%M:%SZ; }
AL=2400
JOBS=("h16_two36|$B/algb2 64 80 0.16 two 36" "GC_h16_two36|GC|$B/algb2 64 80 0.16 two 36"
      "qdiag_h16_two36|$B/qdiag G_h16 64 80 0.16 36")
ST=stamps_s1.txt; : > "$ST"
: "${T_END_UTC:?set T_END_UTC for the runtime gate}"
now=$(ts); e=$(date -u -j -f %Y-%m-%dT%H:%M:%SZ "$T_END_UTC" +%s 2>/dev/null || date -u -d "$T_END_UTC" +%s)
n=$(date -u +%s); rem=$(awk -v a="$e" -v b="$n" 'BEGIN{printf "%.2f", (a-b)/60}')
if awk -v r="$rem" 'BEGIN{exit !(r>=45)}'; then d=START; else d=NOT-RUN; fi
echo "GATE t_now=$now T_end=$T_END_UTC remaining_min=$rem required=45 -> S1 $d" >> "$ST"
if [ $d != START ]; then cat "$ST"; exit 3; fi
echo "S1 start $(ts)" >> "$ST"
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
echo "S1 end $(ts)" >> "$ST"
cat "$ST"
exit $all
