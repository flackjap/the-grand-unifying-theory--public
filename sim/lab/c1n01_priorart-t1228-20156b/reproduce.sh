#!/bin/sh
# C1N-01 prior-art check: reproduce tables from stored responses (default), or re-issue the
# logged queries first (--reissue; uses fetch.sh with the same 60-request cap and 30 s timeouts,
# writing to a fresh scratch log, so the committed search_log.csv is never touched).
set -eu
HERE=$(cd "$(dirname "$0")" && pwd)
ROOT=$(cd "$HERE/../../.." && pwd)
S=${LAB_SCRATCH:-$ROOT/data/lab/scratch}/c1n01
OUT=$ROOT/data/lab/c1n01_priorart-t1228-20156b
RAW=${C1N01_RAW:-$S/raw}   # r1: stored-response dir can be overridden (review F4)
if [ "${1:-}" = "--reissue" ]; then
  # r1: the re-issue log path can be set (REISSUE_LOG); it is written row by row by fetch.sh.
  RAW=$S/raw_reissue; export RAW; LOG=${REISSUE_LOG:-$S/reissue_log.csv}; export LOG
  [ -f "$LOG" ] && { echo "refusing to overwrite existing re-issue log $LOG" >&2; exit 4; }
  F=$HERE/fetch.sh
  $F F1r inspire 'refersto:recid:871602' '&size=250'
  $F F2r inspire 'refersto:recid:1675687' '&size=250'
  $F K1 arxiv 'abs:"Q-ball" AND abs:"scalar charge"'; sleep 3
  $F K2 arxiv 'abs:"Q-balls" AND abs:"without a potential"'; sleep 3
  $F K3 arxiv 'abs:"Friedberg" AND abs:"Lee" AND abs:"Sirlin" AND abs:"massless"'; sleep 3
  $F K4 arxiv 'abs:"Q-ball" AND abs:"virial"'; sleep 3
  $F K5 arxiv 'abs:"Laue" AND abs:"energy-momentum" AND abs:"trace"'; sleep 3
  $F K6 arxiv 'abs:"soliton" AND abs:"dilatation" AND abs:"virial"'
  $F K7 inspire 't "scalar charge" and t soliton' '&size=100'
  $F K8 inspire 't "non-topological soliton" and t massless' '&size=100'
  sleep 3; $F K9 arxiv 'abs:"scale invariant" AND abs:"soliton" AND abs:"surface term"'
  $F K10 inspire 't "virial theorem" and t "field theory" and t soliton' '&size=100'
  i=0; for id in 1010.0030 1805.11929 2207.02646 2303.16562 2307.00282 2407.21463 2511.19206 \
                 1906.08049 1011.0530 2206.02813 hep-th/0207236 hep-th/0505251; do
    i=$((i+1)); $F T$i eprint "$id"; sleep 2; done
  echo "re-issued into $RAW (log $LOG). Hashes of live responses may differ from the logged ones"
  echo "(citation counts grow); the tables below are then regenerated from the re-issued responses,"
  echo "and readings.json hash checks will reject any T<n> whose source changed."
fi
[ -f "$RAW/T1.resp" ] || { echo "no stored responses in $RAW: run with --reissue, or set C1N01_RAW" >&2; exit 5; }
P="python3 -I $HERE/screen_and_tabulate.py"
mkdir -p "$S/run1" "$S/run2"
$P tabulate "$RAW" "$HERE/readings.json" "$S/run1" > "$S/run1/verdict.out"
$P tabulate "$RAW" "$HERE/readings.json" "$S/run2" > "$S/run2/verdict.out"
st=0
for f in citing_screen.csv keyword_screen.csv shortlist.csv query_counts.csv candidates.csv row_verdict.txt; do
  if cmp "$S/run1/$f" "$S/run2/$f"; then echo "cmp $f: identical"; else echo "cmp $f: DIFFER"; st=1; fi
done
if [ "${1:-}" = "--reissue" ]; then   # r1: controls also run in reissue mode (review F4)
  $P controls "$RAW" "$HERE/readings.json" > "$S/run1/controls.log" || st=1
  for f in citing_screen.csv keyword_screen.csv shortlist.csv query_counts.csv candidates.csv row_verdict.txt; do
    if cmp -s "$S/run1/$f" "$OUT/$f"; then echo "vs committed $f: identical"; else echo "vs committed $f: DIFFER"; fi; done
  cat "$S/run1/row_verdict.txt" "$S/run1/controls.log"
  echo "reissue mode: tables left in $S/run1"; exit $st
fi
for f in citing_screen.csv keyword_screen.csv shortlist.csv query_counts.csv candidates.csv row_verdict.txt; do
  cp "$S/run1/$f" "$OUT/$f"; done
$P controls "$RAW" "$HERE/readings.json" > "$OUT/controls.log" || st=1
cat "$OUT/row_verdict.txt" "$OUT/controls.log"
exit $st
