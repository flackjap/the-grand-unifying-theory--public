#!/bin/sh
# Integrity manifest of committed data/lab/b6c and sim/lab/b6c (PREREG P7), excluding this task's own dirs.
# Run from the repository root: sh sim/lab/b6c/reexec_g6gap_t1228-0df755/manifest.sh > out.txt
set -eu
for d in data/lab/b6c sim/lab/b6c; do
  find "$d" -type f ! -path 'data/lab/b6c/reexec_g6gap-t1228-0df755/*' \
    ! -path 'sim/lab/b6c/reexec_g6gap_t1228-0df755/*' | LC_ALL=C sort | while read -r f; do shasum -a 256 "$f"; done
done
