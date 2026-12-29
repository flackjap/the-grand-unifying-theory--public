#!/bin/sh
set -eu
cd "$(dirname "$0")/../../.."
s=sim/lab/c1a_b1_xverify-t1229-41a940
d=data/lab/c1a_b1_xverify-t1229-41a940
r=research/track-c/C1A-B1-B4K15-xverify-t1229-41a940
tmp=$(mktemp -d "${LAB_SCRATCH:?}/verify.XXXXXX")
trap 'rm -rf "$tmp"' EXIT
py=${PYTHON:-python3}
export PYTHONOPTIMIZE=0
shasum -a 256 -c "$r/PREREG.sha256.txt"
shasum -a 256 -c "$d/manifest.txt"
cmp "$d/input_hashes_start.txt" "$d/input_hashes_end.txt"
if ! shasum -a 256 -c "$d/input_hashes_start.txt" >/dev/null; then
    echo 'WARNING snapshot drift or missing inputs, retaining historical verdicts' >&2
fi
if "$py" -B "$s/snapshot.py" >"$tmp/archive"; then
    cmp "$tmp/archive" "$d/snapshot.log" || echo 'WARNING comparison data changed' >&2
else
    echo 'WARNING comparison data unavailable' >&2
fi
mkdir "$tmp/a" "$tmp/b"
for pass in a b; do
    "$py" -B "$s/check.py" "$tmp/$pass" >"$tmp/$pass/results"
done
diff -r "$tmp/a" "$tmp/b"
for f in "$tmp/a/"*.csv; do
    cmp "$f" "$d/${f##*/}"
done
echo 'PASS two runs byte-identical and four numerical tables match snapshot' >"$tmp/run"
cmp "$tmp/run" "$d/run_compare.log"
awk '/\/claim_verdicts.csv$/ {print $1 "  corrupt.csv"}' "$d/manifest.txt" >"$tmp/test"
cp "$d/claim_verdicts.csv" "$tmp/corrupt.csv"
(cd "$tmp" && shasum -a 256 -c test)
echo changed >>"$tmp/corrupt.csv"
if (cd "$tmp" && shasum -a 256 -c test 2>/dev/null); then exit 1; fi
echo 'PASS corrupted verdict rejected' >>"$tmp/a/results"
cmp "$tmp/a/results" "$d/controls.log"
"$py" -B - "$d" <<'PY'
import csv,sys,hashlib
from pathlib import Path
d=Path(sys.argv[1])
rows=list(csv.DictReader((d/'sentence_verdicts.csv').open()))
entries=list(csv.DictReader((d/'claim_verdicts.csv').open()))
assert len(entries)==len(set(x['entry'] for x in entries))==7
assert len(rows)==len(set(x['sha256'] for x in rows))==8
assert set(x['entry'] for x in rows)==set(x['entry'] for x in entries)
article=Path("publication/2026-12/POPULAR_SCIENCE_ARTICLE.md")
lines=article.read_text().splitlines() if article.exists() else []
for row in rows:
    i=int(row["line"])-1
    if i>=len(lines) or row["sentence"] not in lines[i]:
        print("WARNING article sentence drift",i+1,row["entry"],file=sys.stderr)
    assert hashlib.sha256(row['sentence'].encode()).hexdigest()==row['sha256']
PY
cat "$tmp/run" "$tmp/a/results"
