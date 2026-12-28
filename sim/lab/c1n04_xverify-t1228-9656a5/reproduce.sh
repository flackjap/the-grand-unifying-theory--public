#!/usr/bin/env bash
# Reproduces all V1-V4 exact derivations, historical V3 run & comparison,
# BZ sign analysis, and discriminating controls C1-C3 for C1N-04 xverify.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
cd "$ROOT"

echo "=== 0. Verify PREREG.md SHA-256 seal ==="
shasum -a 256 -c research/track-c/C1N04-xverify-t1228-9656a5/PREREG.sha256.txt

echo "=== 1. V1 & V2: Exact-arithmetic 6x6 symbols, counterexample, and invariance ==="
python3 -B sim/lab/c1n04_xverify-t1228-9656a5/exact_v1_v2.py

echo "=== 2. V3: Historical unmodified compile/run in scratch and leakage comparison ==="
python3 -B sim/lab/c1n04_xverify-t1228-9656a5/v3_historical_compare.py

echo "=== 3. V4: Exact spectral non-TT eigenvalues and 3D BZ sign analysis ==="
python3 -B sim/lab/c1n04_xverify-t1228-9656a5/v4_spectral_bz.py

echo "=== 4. Discriminating controls C1, C2, C3 ==="
python3 -B sim/lab/c1n04_xverify-t1228-9656a5/run_controls.py

echo "=== ALL C1N-04 XVERIFY STEPS PASSED ==="
