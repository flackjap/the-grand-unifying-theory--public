#!/usr/bin/env bash
# One foreground SEGMENT of segmented algb_ckpt runs (task t1225-e152b2; PREREG s2). Call it repeatedly; each call runs
# one segment of every unfinished process in parallel, each under `perl alarm $ALARM` (<= 540 s), and returns.
# Usage (repository root):  bash run_seg.sh MODE BINDIR OUTDIR
#   MODE s1   : S1 processes S1_R23/24/25 + GC_S1_R24 on G_h16 (stage 4b). Needs T_END_UTC. Gate: 50 min before
#               segment 1, 12 min before later segments. Soft deadline 480 s. Max 5 segments.
#   MODE p1eq : P1 control P1_R24 (G_ref, 64 80 0.25 two 24 two); soft deadline from DEADLINE_S (forced short). No gate.
#   MODE p1uni: P1 control, uninterrupted (no deadline; checkpoint machinery active).
# OUTDIR (scratch) receives <name>.seg<k>.out/.err, <name>.ckpt, the final <name>.txt (copy of the last segment's stdout,
# exit 0 only) and the status records segments_<MODE>.txt:
#   <name> seg=<k> exit=<rc> start=<UTC> end=<UTC>
#   GATE4 seg=<k> t_now=<UTC> T_end=<UTC> remaining_min=<x> required=<50|12> -> START|STOP     (MODE s1 only)
#   S1 start <UTC> / S1 end <UTC>                                                              (MODE s1 only)
# Exit codes of the tool: 0 finished, 75 checkpoint written (resume), 3 checkpoint refused, 142 alarm.
# Exit codes of this script: 0 every launched process exited 0 or 75; 1 some process failed; 2 usage; 3 gate STOP;
# 4 segment budget exhausted; 5 nothing to resume, no record written (revision 1, review F2).
set -u
mode=${1:?MODE}; B=$(cd "${2:?BINDIR}" && pwd); O=${3:?OUTDIR}
mkdir -p "$O"; O=$(cd "$O" && pwd); cd "$O" || exit 2
ts() { date -u +%Y-%m-%dT%H:%M:%SZ; }
ALARM=540; MAXSEG=5; DL=480
case $mode in
  s1)    JOBS=("S1_R23|0|64 80 0.16 two 23 two" "S1_R24|0|64 80 0.16 two 24 two" "S1_R25|0|64 80 0.16 two 25 two" "GC_S1_R24|1|64 80 0.16 two 24 two") ;;
  p1eq)  JOBS=("P1_R24|0|64 80 0.25 two 24 two"); DL=${DEADLINE_S:?set DEADLINE_S}; MAXSEG=50 ;;
  p1uni) JOBS=("P1_R24u|0|64 80 0.25 two 24 two"); DL=-1; MAXSEG=1 ;;
  *) echo "bad MODE" >&2; exit 2 ;;
esac
ST=segments_$mode.txt; touch "$ST"
# segment number = 1 + max seg already recorded for any job; jobs whose last record is not exit=75 are skipped
seg=$(awk '/ seg=[0-9]+ exit=/{split($2,a,"=");if(a[2]>m)m=a[2]} END{print m+1}' "$ST")
if [ "$seg" -gt "$MAXSEG" ]; then echo "segment budget ($MAXSEG) exhausted" >&2; exit 4; fi
# revision 1 (review F2): if nothing is resumable -- 'S1 end' already written (a gate STOP or all processes done), or
# processes have records but none's last record is exit=75 -- exit 5 BEFORE writing any gate, S1 or job record.
if grep -q '^S1 end ' "$ST" || { [ "$seg" -gt 1 ] && ! awk '/ seg=[0-9]+ exit=/{l[$1]=$3} END{for(k in l) if(l[k]=="exit=75") exit 0; exit 1}' "$ST"; }; then
  echo "nothing to resume (run already ended or no process exited 75); no record written" >&2; cat "$ST"; exit 5
fi
if [ $mode = s1 ]; then
  : "${T_END_UTC:?set T_END_UTC}"
  req=12; [ "$seg" = 1 ] && req=50
  now=$(ts); e=$(date -u -j -f %Y-%m-%dT%H:%M:%SZ "$T_END_UTC" +%s 2>/dev/null || date -u -d "$T_END_UTC" +%s)
  n=$(date -u +%s); rem=$(awk -v a="$e" -v b="$n" 'BEGIN{printf "%.2f", (a-b)/60}')
  if awk -v r="$rem" -v q="$req" 'BEGIN{exit !(r>=q)}'; then d=START; else d=STOP; fi
  echo "GATE4 seg=$seg t_now=$now T_end=$T_END_UTC remaining_min=$rem required=$req -> $d" >> "$ST"
  [ "$seg" = 1 ] && [ $d = START ] && echo "S1 start $(ts)" >> "$ST"
  if [ $d != START ]; then echo "S1 end $(ts)" >> "$ST"; cat "$ST"; exit 3; fi
fi
names=(); pids=(); starts=()
for j in "${JOBS[@]}"; do
  name=${j%%|*}; rest=${j#*|}; gc=${rest%%|*}; args=${rest#*|}
  last=$(awk -v n="$name" '$1==n{x=$3} END{print x}' "$ST")
  if [ -n "$last" ] && [ "$last" != "exit=75" ]; then continue; fi      # finished or failed: no further segment
  starts+=("$(ts)"); names+=("$name")
  ( export ALGB_CKPT="$O/$name.ckpt"; [ "$DL" != -1 ] && export ALGB_DEADLINE_S=$DL
    [ "$gc" = 1 ] && export ALGB_GRADCHECK=1
    exec perl -e "alarm $ALARM; exec @ARGV" "$B/algb_ckpt" $args > "$name.seg$seg.out" 2> "$name.seg$seg.err" ) &
  pids+=($!)
done
all=0
for i in "${!pids[@]}"; do
  wait "${pids[$i]}"; rc=$?
  [ $rc = 0 ] && cp "${names[$i]}.seg$seg.out" "${names[$i]}.txt"
  [ $rc = 0 ] || [ $rc = 75 ] || all=1
  echo "${names[$i]} seg=$seg exit=$rc start=${starts[$i]} end=$(ts)" >> "$ST"
done
if [ $mode = s1 ]; then   # S1 end once no process is resumable
  if ! awk '/ seg=[0-9]+ exit=/{l[$1]=$3} END{for(k in l) if(l[k]=="exit=75") exit 0; exit 1}' "$ST"; then echo "S1 end $(ts)" >> "$ST"; fi
fi
cat "$ST"
exit $all
