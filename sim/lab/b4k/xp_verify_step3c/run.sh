#!/bin/sh
# From repository root. All regenerated files remain in scratch.
set -eu
export TMPDIR="${LAB_SCRATCH:?}" CLANG_MODULE_CACHE_PATH="$LAB_SCRATCH/modules"
export VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
b="$LAB_SCRATCH/xp3c"
mkdir -p "$b"
s=sim/lab/b4k/xp_verify_step3c
t=research/track-b/B4k-krein-index/xp-verify-step3c
check() {
    shasum -a 256 -c "$t/PROTOCOL.sha256.txt"
    tail -7 "$t/PROTOCOL.md" | shasum -a 256 -c -
}
check
python3 -B "$s/control.py"
g++ -O2 -std=c++17 -Isim/lab/b4k sim/lab/b4k/export_k0.cpp -o "$b/export" -framework Accelerate
python3 -B "$s/run.py" "$b"
check
