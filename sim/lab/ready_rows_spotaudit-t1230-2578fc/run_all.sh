#!/usr/bin/env bash
# End-to-end deterministic reproduction & verification script for Task t1230-2578fc.
# Read-only on all drafts, register, matrix, and earlier records.
set -euo pipefail

SCRATCH="${LAB_SCRATCH:-data/lab/scratch}"
mkdir -p "$SCRATCH/t1230-2578fc-run"

DATA_DIR="data/lab/ready_rows_spotaudit-t1230-2578fc"
SIM_DIR="sim/lab/ready_rows_spotaudit-t1230-2578fc"
RES_DIR="research/track-d/ready-rows-spotaudit-t1230-2578fc"

echo "=== 1. Verify PREREG seal ==="
grep -v '^sealed_utc:' "$RES_DIR/PREREG.sha256.txt" | shasum -a 256 -c -

echo "=== 2. Two clean runs of select.py + byte comparison ==="
RUN1="$SCRATCH/t1230-2578fc-run/sample_run1.csv"
RUN2="$SCRATCH/t1230-2578fc-run/sample_run2.csv"
rm -f "$RUN1" "$RUN2"
python3 -I -B "$SIM_DIR/select.py" --out "$RUN1"
python3 -I -B "$SIM_DIR/select.py" --out "$RUN2"
cmp -s "$RUN1" "$RUN2"
echo "TWO CLEAN RUNS BYTE-IDENTICAL: OK"
cmp -s "$RUN1" "$DATA_DIR/sample.csv"
echo "MATCHES COMMITTED sample.csv BYTE-FOR-BYTE: OK"

echo "=== 3. Machine-verify all verbatim quotes, insertion-only wordings & report locators + negative controls ==="
python3 -I -B "$SIM_DIR/quote_check.py" --self-test \
  --report "$RES_DIR/REPORT.md" "$RES_DIR/PREREG_ADDENDUM_R1.md"

echo "=== 4. Recompute filter outcomes & hypergeometric 95% upper bound + self-test ==="
python3 -I -B "$SIM_DIR/bound.py" --self-test \
  --verdicts "$DATA_DIR/verdicts.csv" \
  --out-bound "$DATA_DIR/bound.txt" \
  --out-outcome "$DATA_DIR/outcome.txt"

echo "=== 5. Verify pinned input SHA-256 hashes at end ==="
shasum -a 256 \
  publication/2026-12/TECHNICAL_REPORT.md \
  publication/2026-12/POPULAR_SCIENCE_ARTICLE.md \
  publication/2026-12/CLAIMS_REGISTER.md \
  data/lab/readiness_matrix_successor-t1230-5670ee/matrix.csv \
  > "$DATA_DIR/inputs_sha256_end.txt"
cmp -s "$DATA_DIR/inputs_sha256_start.txt" "$DATA_DIR/inputs_sha256_end.txt"
echo "INPUT HASHES UNCHANGED (start == end): OK"
