#!/bin/bash
set -euo pipefail
s=sim/lab/b6d/xreview_stage2a_t1231-97a785
d=data/lab/b6d/xreview_stage2a-t1231-97a785
r=research/track-b/B6d-two-body-solver-control/xreview-stage2a-t1231-97a785
mkdir -p "${LAB_SCRATCH:?}" "$d"
shasum -a 256 -c "$r/PREREG.sha256.txt"
saved="$LAB_SCRATCH/original.sha256"
if test -f "$d/SHA256SUMS.txt"; then
 cp "$d/SHA256SUMS.txt" "$saved"
else
 : > "$saved"
fi
bash "$s/resolve.sh"
python3 -B "$s/controls.py" > "$d/controls.log"
python3 -B "$s/recompute.py"
if test -s "$saved"; then cmp "$saved" "$d/SHA256SUMS.txt"; fi
shasum -a 256 -c "$d/SHA256SUMS.txt"
