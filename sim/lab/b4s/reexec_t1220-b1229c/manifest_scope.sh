#!/bin/sh
# Task t1220-abd466 (revision 3 of the B4s G5 re-execution): sorted SHA-256 manifest of EVERY file under the three
# task scope directories, data/lab/b4s/, sim/lab/b4s/ and research/track-b/B4s-linear-spectral/. The only exclusions
# are this script's own outputs (manifest_r3_before.txt, manifest_r3_after.txt), so the before and after files can be
# compared line by line. Run from the repository root:
#   sh sim/lab/b4s/reexec_t1220-b1229c/manifest_scope.sh > <file>
set -e
find data/lab/b4s sim/lab/b4s research/track-b/B4s-linear-spectral -type f \
  ! -name 'manifest_r3_before.txt' ! -name 'manifest_r3_after.txt' -print \
  | LC_ALL=C sort | while IFS= read -r f; do shasum -a 256 "$f"; done
