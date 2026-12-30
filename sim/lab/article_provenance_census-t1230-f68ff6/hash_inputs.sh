#!/bin/sh
# Usage: sh hash_inputs.sh OUTFILE   (run from repository root)
set -eu
D=sim/lab/article_provenance_census-t1230-f68ff6
: > "$1"
while IFS= read -r f; do
  [ -n "$f" ] || continue
  shasum -a 256 "$f" >> "$1"
done < "$D/inputs.txt"
