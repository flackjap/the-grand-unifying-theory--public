#!/bin/sh
# B4k step 2: certification at the 7 remaining h=0.2, l=0 B4s settings + floating-pair parity test, in the foreground.
# Run from the repository root:
#   sh sim/lab/b4k/run_step2.sh
# Pre-registration: research/track-b/B4k-krein-index/PREREG_STEP2.md (S1 order O, S6 cap 1200 s, <=4 concurrent workers).
# Requires a C++17 compiler, LAPACK (macOS: Accelerate; elsewhere -llapack -lblas) and python3 (stdlib only).
# Steps: (1) build; (2) synthetic control (unchanged step-1 binary; batch A PASS is a binding input);
# (3) per setting, in order O: export of K_0, G through the UNCHANGED sim/lab/b4k/export_k0.cpp (which includes the
#     unmodified B4s source) into the scratch area, and dgeev on the exported companion matrix (floating_split.cpp);
# (4) exact certification + verdicts (certify_step2.py drive), under the runtime cap; the driver then appends the POST-HOC,
#     non-binding exact bracket evaluations of the floating zero cluster (REPORT_STEP2 D2) to the same worker queue, after
#     all pre-registered certifications have been started; (5) SHA256SUMS.txt.
# Revision r1 (review findings F1, F4): the driver first runs the pencil self-test (premise violations of Lemmas B1/B2 must
# be rejected; random valid pencils cross-checked against independent exact routes) and skips the post-hoc bracket if it
# fails; summary.txt splits the rule (b) tally into even-n (rule applies) and odd-n (info only). No pre-registered rule changed.
# The export files are NOT committed; they are written to the scratch area and their SHA256 is recorded.
# Overrides: B4K2_OUT (default data/lab/b4k/step2), B4K2_SCRATCH (default ${LAB_SCRATCH:-data/lab/scratch}/b4k_step2).
set -u
t0=$(date +%s)
OUT=${B4K2_OUT:-data/lab/b4k/step2}
SCR=${B4K2_SCRATCH:-${LAB_SCRATCH:-data/lab/scratch}/b4k_step2}
B="$SCR/build"
mkdir -p "$B" "$OUT"
export VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
if [ "$(uname)" = "Darwin" ]; then LIBS="-framework Accelerate"; else LIBS="-llapack -lblas"; fi
rm -f "$SCR"/*.opfail "$SCR"/bracket_*.json "$SCR"/bracket_*.log "$SCR"/cert_*.json "$SCR"/dgeev_*.txt "$SCR"/k0_export_*.txt "$SCR"/certify_*.log
g++ -O2 -std=c++17 sim/lab/b4k/synthetic_control.cpp -o "$B/synthetic_control" $LIBS || exit 1
g++ -O2 -std=c++17 -Isim/lab/b4k sim/lab/b4k/export_k0.cpp -o "$B/export_k0" $LIBS || exit 1
g++ -O2 -std=c++17 sim/lab/b4k/floating_split.cpp -o "$B/floating_split" $LIBS || exit 1
t1=$(date +%s)
"$B/synthetic_control" "$SCR/synthetic_control.csv" > "$SCR/synthetic_stdout.txt" || echo "synthetic control exited nonzero"
grep '^SYNTHETIC batch A' "$SCR/synthetic_stdout.txt"
t2=$(date +%s)
# order O (PREREG_STEP2 S1)
for s in "0.7 40 w700_r40" "0.9 40 w900_r40" "0.3 40 w300_r40" "0.7 60 w700_r60" "0.474 60 w474_r60" "0.9 60 w900_r60" "0.3 60 w300_r60"; do
  set -- $s
  if ! "$B/export_k0" "$1" 0.2 "$2" "$SCR/k0_export_$3.txt" > "$SCR/export_$3.log" 2>&1; then
    echo "OPERATIONAL FAILURE: export $3" | tee "$SCR/$3.opfail"; continue; fi
  if ! "$B/floating_split" "$SCR/k0_export_$3.txt" "$SCR/dgeev_$3.txt"; then
    echo "OPERATIONAL FAILURE: dgeev $3" | tee "$SCR/$3.opfail"; fi
done
t3=$(date +%s)
python3 -I sim/lab/b4k/certify_step2.py drive "$SCR" data/lab/b4s "$SCR/synthetic_stdout.txt" "$OUT" "$t0"
rc=$?
t4=$(date +%s)
echo "RUNTIME build=$((t1 - t0))s synthetic=$((t2 - t1))s export+dgeev=$((t3 - t2))s certify=$((t4 - t3))s total=$((t4 - t0))s (cap 1200s)" | tee -a "$OUT/summary.txt"
grep -h '^EXPORT' "$SCR"/export_*.log > "$SCR/export_lines.txt" 2>/dev/null
{
  ( cd "$OUT" && shasum -a 256 results.csv checks.csv bracket.csv summary.txt )
  echo "# uncommitted scratch files (\$LAB_SCRATCH/b4k_step2/), regenerate with: sh sim/lab/b4k/run_step2.sh"
  ( cd "$SCR" && shasum -a 256 k0_export_*.txt dgeev_*.txt synthetic_control.csv 2>/dev/null )
} > "$OUT/SHA256SUMS.txt"
rm -rf "$B"
echo "done (driver exit code $rc)"
exit $rc
