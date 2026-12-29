#!/bin/sh
# End-to-end verification pipeline for persistence-xverify-t1229-1943fd.
# Exits nonzero on any failed check, unrejected negative control, hash mismatch, or nondeterminism.
# Use --update-logs only when generating committed logs; default mode is strictly read-only on committed files.
set -eu

UPDATE_LOGS=0
if [ "${1:-}" = "--update-logs" ]; then
    UPDATE_LOGS=1
fi

SCRATCH="${LAB_SCRATCH:-data/lab/scratch}/persistence_xverify_run"
mkdir -p "$SCRATCH"

DATA_DIR="data/lab/persistence_xverify-t1229-1943fd"
SIM_DIR="sim/lab/persistence_xverify-t1229-1943fd"

echo "=== 1. Independent C1A-08 scaling cross-check ==="
python3 -I -B "$SIM_DIR/verify_c1a08_scaling.py" > "$SCRATCH/c1a08_scaling.out"
cat "$SCRATCH/c1a08_scaling.out"

echo "=== 2. Verify verdicts.csv deterministic LF-only rebuild ==="
python3 -I -B "$SIM_DIR/build_verdicts.py" --out "$SCRATCH/verdicts_fresh.csv"
if [ "$UPDATE_LOGS" -eq 1 ]; then
    cp "$SCRATCH/verdicts_fresh.csv" "$DATA_DIR/verdicts.csv"
else
    diff -u "$DATA_DIR/verdicts.csv" "$SCRATCH/verdicts_fresh.csv"
fi
echo "VERDICTS REBUILD: BYTE-IDENTICAL (LF-only)"

echo "=== 3. Record/verify end input & primary-evidence hashes ==="
awk '{print $2}' "$DATA_DIR/inputs_sha256_start.txt" | xargs shasum -a 256 > "$SCRATCH/inputs_end_fresh.txt"
N_INPUTS="$(wc -l < "$DATA_DIR/inputs_sha256_start.txt" | tr -d ' ')"

if [ "$UPDATE_LOGS" -eq 1 ]; then
    cp "$SCRATCH/inputs_end_fresh.txt" "$DATA_DIR/inputs_sha256_end.txt"
fi
diff -u "$DATA_DIR/inputs_sha256_start.txt" "$DATA_DIR/inputs_sha256_end.txt"
diff -u "$DATA_DIR/inputs_sha256_start.txt" "$SCRATCH/inputs_end_fresh.txt"
echo "INPUT HASHES: UNCHANGED (${N_INPUTS}/${N_INPUTS} files match start == end == on-disk)"

echo "=== 4. Mechanical checker: two independent runs + byte comparison ==="
python3 -I -B "$SIM_DIR/check.py" > "$SCRATCH/run1.out"
python3 -I -B "$SIM_DIR/check.py" > "$SCRATCH/run2.out"
diff -u "$SCRATCH/run1.out" "$SCRATCH/run2.out"
{
    echo "RUN COMPARISON (two independent invocations of check.py)"
    echo "diff -u run1.out run2.out exit_code=0 (BYTE-IDENTICAL)"
    echo "--- output ---"
    cat "$SCRATCH/run1.out"
} > "$SCRATCH/run_compare_fresh.log"
if [ "$UPDATE_LOGS" -eq 1 ]; then
    cp "$SCRATCH/run_compare_fresh.log" "$DATA_DIR/run_compare.log"
else
    diff -u "$DATA_DIR/run_compare.log" "$SCRATCH/run_compare_fresh.log"
fi
cat "$SCRATCH/run_compare_fresh.log"

echo "=== 5. Negative controls (9/9 must fail as designed) ==="
python3 -I -B "$SIM_DIR/check.py" --run-controls > "$SCRATCH/controls_fresh.log"
if [ "$UPDATE_LOGS" -eq 1 ]; then
    cp "$SCRATCH/controls_fresh.log" "$DATA_DIR/controls.log"
else
    diff -u "$DATA_DIR/controls.log" "$SCRATCH/controls_fresh.log"
fi
cat "$SCRATCH/controls_fresh.log"

echo "=== 6. Verify SHA256SUMS.txt ==="
if [ "$UPDATE_LOGS" -eq 0 ]; then
    shasum -a 256 -c "$DATA_DIR/SHA256SUMS.txt"
fi

echo "ALL CHECKS PASSED"
