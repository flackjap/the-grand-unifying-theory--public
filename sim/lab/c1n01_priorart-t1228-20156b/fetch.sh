#!/bin/sh
# One HTTP request under the C1N-01 PREREG caps (§3). Appends one row to the log
# immediately after the request returns.
# usage: fetch.sh <req_id> <api: inspire|arxiv|idlist|eprint|abs|html> <query-or-arxiv-id> [extra-params]
# env: LOG (default data/lab/c1n01_priorart-t1228-20156b/search_log.csv)
#      RAW (default $LAB_SCRATCH/c1n01/raw)
set -u
ROOT=$(cd "$(dirname "$0")/../../.." && pwd)
LOG=${LOG:-$ROOT/data/lab/c1n01_priorart-t1228-20156b/search_log.csv}
RAW=${RAW:-${LAB_SCRATCH:-$ROOT/data/lab/scratch}/c1n01/raw}
CAP=60
mkdir -p "$RAW" "$(dirname "$LOG")"
[ -f "$LOG" ] || echo "utc,req_id,endpoint,query,http_status,hit_count,response_sha256" > "$LOG"
n=$(($(wc -l < "$LOG") - 1))
if [ "$n" -ge "$CAP" ]; then echo "CAP REACHED ($n requests): refusing $1" >&2; exit 3; fi
id=$1; api=$2; q=$3; extra=${4:-}
enc=$(python3 -I -c 'import sys,urllib.parse;print(urllib.parse.quote(sys.argv[1],safe=""))' "$q")
case "$api" in
  inspire) ep="https://inspirehep.net/api/literature"
           url="$ep?q=$enc&sort=mostrecent&fields=titles,abstracts,arxiv_eprints,dois,authors.full_name,publication_info,control_number$extra";;
  arxiv)   ep="https://export.arxiv.org/api/query"
           url="$ep?search_query=$enc&start=0&max_results=50";;
  idlist)  ep="https://export.arxiv.org/api/query"   # r1 (review F3): metadata via the capped wrapper
           url="$ep?id_list=$q&max_results=50";;
  eprint)  ep="https://arxiv.org/e-print"; url="$ep/$q";;
  abs)     ep="https://arxiv.org/abs"; url="$ep/$q";;
  html)    ep="https://arxiv.org/html"; url="$ep/$q";;
  *) echo "bad api" >&2; exit 2;;
esac
out="$RAW/$id.resp"
code=$(curl -sS -L --max-time 30 -A "gut-lab-literature-check/1.0" -o "$out" -w '%{http_code}' "$url" 2>"$RAW/$id.err")
rc=$?
[ -n "$code" ] || code=000
[ $rc -eq 0 ] || code="${code}_curl$rc"
[ -f "$out" ] || : > "$out"
sha=$(shasum -a 256 "$out" | cut -d' ' -f1)
hits=$(python3 -I - "$api" "$out" <<'EOF'
import sys,json,re
api,f=sys.argv[1],sys.argv[2]
try:
    b=open(f,'rb').read()
    if api=='inspire': print(json.loads(b)['hits']['total'])
    elif api=='arxiv':
        m=re.search(rb'<opensearch:totalResults[^>]*>(\d+)<',b); print(m.group(1).decode() if m else 'NA')
    else: print('NA')
except Exception: print('NA')
EOF
)
qq=$(printf '%s' "$q$extra" | sed 's/"/""/g')
echo "$(date -u +%Y-%m-%dT%H:%M:%SZ),$id,$ep,\"$qq\",$code,$hits,$sha" >> "$LOG"
echo "$id $code hits=$hits sha=$sha"
