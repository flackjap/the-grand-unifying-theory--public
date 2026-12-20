#!/bin/sh
# Integrity manifest of the committed B1/B6c trees (read-only). Usage: sh manifest.sh > out.txt
# Run from the repository root.
set -eu
for d in data/lab/b1 data/lab/b6c sim/lab/b1 sim/lab/b6c; do
  find "$d" -type f | LC_ALL=C sort | while read -r f; do shasum -a 256 "$f"; done
done
