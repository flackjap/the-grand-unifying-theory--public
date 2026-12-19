#!/bin/sh
# Integrity manifest (PREREG.md P8). Run from the repository root: sh <this> <outfile>
# Covers data/lab/b6d/stage2c, data/lab/b6d/stage2d, sim/lab/b6d/** (this task's own tool directory excluded)
# and the B6d PREREG files. Sorted, LF, repository-root-relative paths.
set -eu
OUT="$1"
{ find data/lab/b6d/stage2c data/lab/b6d/stage2d sim/lab/b6d -type f \
    ! -path 'sim/lab/b6d/reexec_stage2d_t1219-df340f/*' ! -name '.DS_Store'
  find research/track-b/B6d-two-body-solver-control -maxdepth 1 -type f -name 'PREREG*'
} | LC_ALL=C sort | while read -r f; do shasum -a 256 "$f"; done > "$OUT"
echo "manifest: $(wc -l < "$OUT" | tr -d ' ') files -> $OUT"
