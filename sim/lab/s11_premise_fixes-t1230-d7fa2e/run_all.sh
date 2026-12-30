#!/bin/sh
# Task t1230-d7fa2e (r2): build, check (twice), tally (twice), compare, controls, end hashes, SHA256SUMS.
# Run from the repository root. Fail-closed: any failure, disagreement or nondeterminism exits nonzero.
set -eu
S=sim/lab/s11_premise_fixes-t1230-d7fa2e
D=data/lab/s11_premise_fixes-t1230-d7fa2e
T=${LAB_SCRATCH:-data/lab/scratch}/s11pf
mkdir -p "$T"
python3 -I $S/build.py . $D
python3 -I $S/gen_proposals_md.py $D/proposals.csv research/errata-proposals/s11-premise-fixes-t1230-d7fa2e/PROPOSALS.md
# END hashes: keep the committed START section, recompute END for the same paths
grep '^START ' $D/input_hashes_start_end.txt > "$T/h.txt"
grep '^START ' "$T/h.txt" | while read -r _ _ p; do echo "END $(shasum -a 256 "$p" | cut -d' ' -f1) $p"; done >> "$T/h.txt"
cp "$T/h.txt" $D/input_hashes_start_end.txt
python3 -I $S/check.py . $D/verdicts.csv $D/proposals.csv $D/input_hashes_start_end.txt $D/checks.csv
python3 -I $S/check.py . $D/verdicts.csv $D/proposals.csv $D/input_hashes_start_end.txt "$T/checks_run2.csv"
python3 -I $S/tally.py . $D/verdicts.csv $D/proposals.csv $D/input_hashes_start_end.txt $D/tally.csv
python3 -I $S/tally.py . $D/verdicts.csv $D/proposals.csv $D/input_hashes_start_end.txt "$T/tally_run2.csv"
{ echo "checker run 1 sha256: $(shasum -a 256 $D/checks.csv | cut -d' ' -f1)"
  echo "checker run 2 sha256: $(shasum -a 256 "$T/checks_run2.csv" | cut -d' ' -f1)"
  if cmp -s $D/checks.csv "$T/checks_run2.csv"; then echo "determinism: IDENTICAL"; else echo "determinism: DIFFERENT"; fi
  if cmp -s $D/tally.csv "$T/tally_run2.csv"; then echo "tally determinism: IDENTICAL"; else echo "tally determinism: DIFFERENT"; fi
} > $D/run_compare.log
python3 -I $S/compare.py $D/checks.csv $D/tally.csv $D/verdicts.csv >> $D/run_compare.log || { cat $D/run_compare.log; exit 1; }
if grep -q DIFFERENT $D/run_compare.log; then cat $D/run_compare.log; echo "FAIL: nondeterminism"; exit 1; fi
python3 -I $S/controls.py . $D "$T/controls" $D/controls.log
cat $D/run_compare.log
( cd $D && shasum -a 256 verdicts.csv proposals.csv checks.csv tally.csv controls.log input_hashes_start_end.txt run_compare.log > SHA256SUMS.txt )
echo "run_all: OK"
