#!/bin/sh
# Task t1220-b1229c: assemble one re-execution context in the fixed run_all.sh order and run the UNMODIFIED analyzer.
#   sh sim/lab/b4s/reexec_t1220-b1229c/assemble_cd.sh <ctx C|D>        (from the repository root)
# Output: data/lab/b4s/reexec-t1220-b1229c/run_<ctx>/{background,spectrum_summary,spectrum_supplementary_h005,
#         top_eigenvalues}.csv, verdicts.csv, controls.txt.  The raw C3/C4 control lines are NOT recomputed: they are copied
# verbatim from the archived data/lab/b4s/controls.txt (PREREG.md §1) and labelled as such; verdicts do not depend on them.
set -e
CTX=$1
S=${LAB_SCRATCH:?LAB_SCRATCH not set}
BIN=$S/b4s_build/b4s_spectral
B=$S/b4s_reexec/$CTX
OUT=data/lab/b4s/reexec-t1220-b1229c/run_$CTX
case "$CTX" in
  C) unset VECLIB_MAXIMUM_THREADS OMP_NUM_THREADS OPENBLAS_NUM_THREADS ;;
  D) export VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 ;;
  *) echo "bad ctx" >&2; exit 1 ;;
esac
mkdir -p "$OUT"
OMEGAS="0.30 0.474 0.70 0.90"
"$BIN" bg 0.474 0.2 40 > "$B/hdr_bg.txt"
"$BIN" spec 0.474 2 0.2 40 1 > "$B/hdr_spec.txt"
head -n 1 "$B/hdr_bg.txt" > "$OUT/background.csv"
HDR=$(head -n 1 "$B/hdr_spec.txt")
echo "$HDR" > "$OUT/spectrum_summary.csv"
echo "$HDR" > "$OUT/spectrum_supplementary_h005.csv"
echo "omega,l,h,r_max,rank,re,im" > "$OUT/top_eigenvalues.csv"
for w in $OMEGAS; do
  cat "$B/bg_$w.csv" >> "$OUT/background.csv"
  for l in 0 1 2; do cat "$B/spec_${w}_l$l.csv" >> "$OUT/spectrum_summary.csv"; done
  for l in 0 1 2; do cat "$B/supp_${w}_l$l.csv" >> "$OUT/spectrum_supplementary_h005.csv"; done
  for l in 0 1 2; do cat "$B/top_${w}_l$l.csv" >> "$OUT/top_eigenvalues.csv"; done
done
cat "$B/bg_0.47403.csv" >> "$OUT/background.csv"
python3 -I sim/lab/b4s/b4s_analyze.py --validate "$OUT"
echo "validate_exit=0"
RAW=$B/controls_raw_archived.txt
{ echo "### NOTE (task t1220-b1229c): the C3/C4 lines below are COPIED VERBATIM from the archived r0 data/lab/b4s/controls.txt; they were NOT recomputed in this re-execution and are not evidence about it (PREREG.md section 1)."
  sed -n '/^== C3 \/ C4 raw output ==$/,/^== Pre-registered verdicts/p' data/lab/b4s/controls.txt | sed '1d;$d' | sed '/^$/d'
} > "$RAW"
python3 -I sim/lab/b4s/b4s_analyze.py "$OUT" "$RAW"
echo "analyzer_exit=0"
