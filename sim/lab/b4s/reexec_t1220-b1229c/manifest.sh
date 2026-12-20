#!/bin/sh
# Task t1220-b1229c: sorted SHA-256 manifest of every file under data/lab/b4s/ and sim/lab/b4s/, EXCLUDING this task's
# own new directories (data/lab/b4s/reexec-t1220-b1229c/, sim/lab/b4s/reexec_t1220-b1229c/), plus the B4s REPORT.md
# (protected by the task).  Run from the repository root:
#   sh sim/lab/b4s/reexec_t1220-b1229c/manifest.sh > <file>
set -e
find data/lab/b4s sim/lab/b4s -type f \
  ! -path 'data/lab/b4s/reexec-t1220-b1229c/*' ! -path 'sim/lab/b4s/reexec_t1220-b1229c/*' -print \
  | LC_ALL=C sort | while IFS= read -r f; do shasum -a 256 "$f"; done
shasum -a 256 research/track-b/B4s-linear-spectral/REPORT.md
