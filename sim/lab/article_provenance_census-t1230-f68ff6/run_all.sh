#!/bin/sh
# Full reproduction of the article PROVENANCE census (task t1230-f68ff6).
# Run from the repository root:  sh sim/lab/article_provenance_census-t1230-f68ff6/run_all.sh
set -eu
S=sim/lab/article_provenance_census-t1230-f68ff6
D=data/lab/article_provenance_census-t1230-f68ff6
python3 -I "$S/extract.py" --article publication/2026-12/POPULAR_SCIENCE_ARTICLE.md --out "$D/units.csv"
python3 -I "$S/build_verdicts.py" --units "$D/units.csv" --out "$D/verdicts.csv"
python3 -I "$S/quote_check.py" --units "$D/units.csv" --verdicts "$D/verdicts.csv" --outcome "$D/outcome.txt" --self-test
sh "$S/hash_inputs.sh" "${TMPDIR:-/tmp}/apc_inputs_now.txt"
if cmp -s "${TMPDIR:-/tmp}/apc_inputs_now.txt" "$D/inputs_sha256_start.txt"; then
  echo "inputs: byte-identical to start hashes"
else
  echo "inputs: CHANGED since start" >&2; exit 1
fi
