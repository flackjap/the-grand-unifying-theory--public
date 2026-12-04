#!/bin/sh
# B4s: regenerate every data file in data/lab/b4s from scratch.  Run from the repository root:
#   sh sim/lab/b4s/run_all.sh
# Requires a C++17 compiler, LAPACK (macOS: Accelerate framework; elsewhere: -llapack -lblas) and python3 (stdlib only).
# The four omega values run as parallel jobs and outputs are concatenated in a fixed order.  The program uses fixed
# seeds, but the LAPACK library may thread internally: with unpinned Apple Accelerate threading (as in the archived r0
# run) rounding-level eigenvalue digits (1e-14..1e-7) are NOT bit-reproducible between this parallel script and serial
# runs (REPORT §5.2, §10).  Pinning the LAPACK threads (VECLIB_MAXIMUM_THREADS=1 sh sim/lab/b4s/run_all.sh) reduces this
# variation but does NOT guarantee bit-reproducibility (r3 wording, review finding B4S-R2-05): in r1, nine compared
# fields at two settings were identical serially and concurrently, but later pinned reruns differed from earlier ones in
# rounding-level digits (r2: 12 of 48 max_re strings, 2 n_neg_K counts; pinned reruns of run_r1_checks.sh differed in 4-6
# lines).  Verdict-relevant and physics-level quantities were unchanged in every rerun so far.  It is not expected to
# reproduce the archived r0 digits.  NOTE: with the default output directory this script overwrites the archived r0 data
# files in data/lab/b4s (not r1_checks.txt / r2_checks.txt).
#
# r2 (review finding B4S-R1-01): every background job's exit status is checked individually; no binary call is masked by
# a pipeline; and the analyzer validates the complete, unique set of pre-registered keys (hard-coded in b4s_analyze.py)
# right after assembly and again before writing verdicts.  Any failure makes this script exit non-zero.
# Optional overrides (for scratch reproduction and negative controls only; defaults reproduce the archived layout):
#   B4S_OUT    output directory            (default data/lab/b4s)
#   B4S_BUILD  build/scratch directory     (default sim/lab/b4s/build; deleted at the end of a successful run)
#   B4S_OMEGAS frequencies to compute      (default "0.30 0.474 0.70 0.90"; any other set is REJECTED by the analyzer's
#              completeness check, so this override can only be used to exercise the failure path)
set -e
OUT=${B4S_OUT:-data/lab/b4s}
B=${B4S_BUILD:-sim/lab/b4s/build}
BIN=$B/b4s_spectral
mkdir -p "$B" "$OUT"
if [ "$(uname)" = "Darwin" ]; then LIBS="-framework Accelerate"; else LIBS="-llapack -lblas"; fi
g++ -O2 -std=c++17 sim/lab/b4s/b4s_spectral.cpp -o "$BIN" $LIBS

OMEGAS=${B4S_OMEGAS:-"0.30 0.474 0.70 0.90"}
# pre-registered settings (h, r_max): N and ~2N at r_max = 40 and 1.5*r_max = 60
SETTINGS="0.2:40 0.1:40 0.2:60 0.1:60"

bg_row() {  # $1 = omega, $2 = h, $3 = r_max, $4 = file to append the data row to
  "$BIN" bg "$1" "$2" "$3" > "$B/bg_tmp_$1_$2_$3.txt" || exit 1
  tail -n 1 "$B/bg_tmp_$1_$2_$3.txt" >> "$4" || exit 1
  rm -f "$B/bg_tmp_$1_$2_$3.txt"
}
job() {  # $1 = omega; runs in a background subshell, exits non-zero on the first failing command
  w=$1
  : > "$B/bg_$w.csv" || exit 1; : > "$B/spec_$w.csv" || exit 1; : > "$B/top_$w.csv" || exit 1; : > "$B/supp_$w.csv" || exit 1
  for s in $SETTINGS 0.05:40; do h=${s%%:*}; R=${s##*:}; bg_row "$w" "$h" "$R" "$B/bg_$w.csv"; done
  for l in 0 1 2; do for s in $SETTINGS; do h=${s%%:*}; R=${s##*:}
    "$BIN" spec "$w" "$l" "$h" "$R" 0 "$B/top_$w.csv" >> "$B/spec_$w.csv" || exit 1; done; done
  for l in 0 1 2; do "$BIN" spec "$w" "$l" 0.05 40 0 >> "$B/supp_$w.csv" || exit 1; done
  exit 0
}
PIDS=""
for w in $OMEGAS; do ( job "$w" ) & PIDS="$PIDS $!"; done
( : > "$B/bg_0.47403.csv" || exit 1
  for s in 0.1:40 0.05:40; do h=${s%%:*}; R=${s##*:}; bg_row 0.47403 "$h" "$R" "$B/bg_0.47403.csv"; done ) & PIDS="$PIDS $!"
NFAIL=0
for p in $PIDS; do if ! wait "$p"; then NFAIL=$((NFAIL + 1)); fi; done
if [ "$NFAIL" -ne 0 ]; then
  echo "ERROR: $NFAIL background job(s) failed; no output assembled (build dir kept: $B)" >&2
  exit 1
fi

"$BIN" bg 0.474 0.2 40 > "$B/hdr_bg.txt"
"$BIN" spec 0.474 2 0.2 40 1 > "$B/hdr_spec.txt"
head -n 1 "$B/hdr_bg.txt" > "$OUT/background.csv"
HDR=$(head -n 1 "$B/hdr_spec.txt")
echo "$HDR" > "$OUT/spectrum_summary.csv"
echo "$HDR" > "$OUT/spectrum_supplementary_h005.csv"
echo "omega,l,h,r_max,rank,re,im" > "$OUT/top_eigenvalues.csv"
for w in $OMEGAS; do
  cat "$B/bg_$w.csv" >> "$OUT/background.csv"
  cat "$B/spec_$w.csv" >> "$OUT/spectrum_summary.csv"
  cat "$B/supp_$w.csv" >> "$OUT/spectrum_supplementary_h005.csv"
  cat "$B/top_$w.csv" >> "$OUT/top_eigenvalues.csv"
done
cat "$B/bg_0.47403.csv" >> "$OUT/background.csv"

# r2: fail fast if the assembled data do not cover the complete pre-registered key set (before the slow controls)
python3 -I sim/lab/b4s/b4s_analyze.py --validate "$OUT"

# controls C3, C4 (C1, C2 are columns of spectrum_summary.csv; summarized by the analyzer)
{
  echo "### C3 positive control: static cubic Klein-Gordon -Lap phi + phi - phi^3 = 0 (omega = 0, G = 0)"
  "$BIN" c3 0.2 40
  "$BIN" c3 0.1 40
  "$BIN" c3 0.1 60
  echo "### C4 time-domain cross-check (pre-registered pair omega=0.474, l=0), RK4, random Gaussian initial data"
  "$BIN" c4 mfls 0.474 0 0.2 40 2000 0.01 1 "$OUT/c4_timeseries_w0474_l0_seed1.csv"
  "$BIN" c4 mfls 0.474 0 0.2 40 2000 0.01 2
  "$BIN" c4 mfls 0.474 0 0.2 40 2000 0.01 3
  echo "### C4 supplementary: other sectors at omega=0.474, and the KG positive control in the time domain"
  "$BIN" c4 mfls 0.474 1 0.2 40 2000 0.01 1
  "$BIN" c4 mfls 0.474 2 0.2 40 2000 0.01 1
  "$BIN" c4 kg 0 0 0.1 40 6 0.002 1
} > "$B/controls_raw.txt"

python3 -I sim/lab/b4s/b4s_analyze.py "$OUT" "$B/controls_raw.txt"
rm -rf "$B"
echo "done"
