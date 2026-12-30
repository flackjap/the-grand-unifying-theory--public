#!/usr/bin/env bash
# Regenerate every output of task t1230-65a0a1 twice from the pinned inputs, compare byte for byte,
# run the quote checker and its negative controls, and re-hash the inputs.
# Usage (from the repository root): bash sim/lab/known_defects_annex_r2-t1230-65a0a1/run_all.sh
set -euo pipefail
ROOT="$(pwd)"
S="sim/lab/known_defects_annex_r2-t1230-65a0a1"
D="data/lab/known_defects_annex_r2-t1230-65a0a1"
R="research/track-d/known-defects-annex-r2-t1230-65a0a1"
SCR="${LAB_SCRATCH:-$ROOT/data/lab/scratch}/kda_r2"
rm -rf "$SCR"; mkdir -p "$SCR"

# 1. inputs unchanged since the start pin
grep -v '^#' "$D/inputs_sha256_start.txt" > "$SCR/start.txt"
shasum -a 256 $(cat "$S/inputs.txt") > "$SCR/now.txt"
cmp -s "$SCR/start.txt" "$SCR/now.txt" || { echo "INPUT HASH MISMATCH before build"; diff "$SCR/start.txt" "$SCR/now.txt"; exit 1; }

# 2. build twice, compare
python3 -I -B "$S/build.py" "$ROOT" "$SCR/run1"
python3 -I -B "$S/build.py" "$ROOT" "$SCR/run2"
OUTS="items.csv verdicts.csv concordance.csv class_changes.csv nonblocking.csv summary.txt ANNEX_R2.md"
{
  echo "run_compare: two independent builds of $S/build.py from the pinned inputs"
  status=0
  for f in $OUTS; do
    if cmp -s "$SCR/run1/$f" "$SCR/run2/$f"; then
      echo "IDENTICAL $f $(shasum -a 256 "$SCR/run1/$f" | cut -d' ' -f1)"
    else
      echo "DIFFERENT $f"; status=1
    fi
  done
  [ $status -eq 0 ] && echo "run_compare: BYTE-IDENTICAL (7/7)" || echo "run_compare: MISMATCH"
  # installed copies before this run vs the fresh build (detects hand edits; DIFFERS is expected only
  # on the first run after build.py or adjudication.json changed; the installed copy is then replaced)
  for f in $OUTS; do
    if [ "$f" = "ANNEX_R2.md" ]; then inst="$R/$f"; else inst="$D/$f"; fi
    if cmp -s "$inst" "$SCR/run1/$f"; then echo "pre-install IDENTICAL $f"; else echo "pre-install DIFFERS $f"; fi
  done
} > "$SCR/run_compare.log"
cat "$SCR/run_compare.log"
grep -q "BYTE-IDENTICAL" "$SCR/run_compare.log"

# 3. quote check on the build, then install
python3 -I -B "$S/quote_check.py" "$ROOT" "$SCR/run1"
for f in items.csv verdicts.csv concordance.csv class_changes.csv nonblocking.csv summary.txt; do cp "$SCR/run1/$f" "$D/$f"; done
cp "$SCR/run1/ANNEX_R2.md" "$R/ANNEX_R2.md"
cp "$SCR/run_compare.log" "$D/run_compare.log"

# 4. negative controls
python3 -I -B "$S/controls.py" "$ROOT" "$SCR/run1" "$SCR/controls" > "$D/controls.log"
cat "$D/controls.log"

# 5. inputs unchanged at end
shasum -a 256 $(cat "$S/inputs.txt") > "$D/inputs_sha256_end.txt"
cmp -s "$SCR/start.txt" "$D/inputs_sha256_end.txt" && echo "inputs: start == end (unchanged)" || { echo "INPUT HASH MISMATCH at end"; exit 1; }
echo "run_all: OK"
