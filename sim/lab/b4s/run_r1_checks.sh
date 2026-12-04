#!/bin/sh
# B4s revision-1 checks (review findings B4S-01, B4S-02, B4S-05).  Run from the repository root:
#   sh sim/lab/b4s/run_r1_checks.sh
# Writes data/lab/b4s/r1_checks.txt only.  It does NOT regenerate or overwrite the archived r0 data files
# (spectrum_summary.csv, verdicts.csv, controls.txt, ...), which remain those of the archived run_all.sh execution.
# LAPACK threading is pinned (VECLIB_MAXIMUM_THREADS=1, OMP/OPENBLAS likewise).  r3 wording (finding B4S-R2-05): pinning
# reduces run-to-run variation of rounding-level digits but does not make them bit-reproducible (see the NOTE below).
# The B4S-02 section compares only the first nine CSV fields of `spec` (omega..spurious_floor) at two settings.
# r2: binary calls are no longer masked by pipelines and concurrent jobs' exit statuses are checked; the output format is
# unchanged.  NOTE: re-running this script (r2, pinned threads, machine under load) overwrites the archived
# r1_checks.txt and did NOT reproduce it byte-for-byte: 6 lines of the B4S-01 section differed in rounding-level columns
# only (solve_rel_resid, K0_absev_1, one last digit of rel_S_dir_vs_S_pred); the B4S-05 and B4S-02 sections were
# identical (REPORT §13).  The archived r1 file was restored after that comparison.
set -e
export VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
OUT=data/lab/b4s/r1_checks.txt
B=sim/lab/b4s/build_r1
BIN=$B/b4s_spectral
mkdir -p $B
if [ "$(uname)" = "Darwin" ]; then LIBS="-framework Accelerate"; else LIBS="-llapack -lblas"; fi
g++ -O2 -std=c++17 sim/lab/b4s/b4s_spectral.cpp -o "$BIN" $LIBS
{
  echo "### B4S-01 / D5: discrete l=0 Jordan-chain solvability scalar S_dir vs dQ/domega (fixed sigma(inf)=1) and vs S_R = Q'/(1+omega C'/r_max)"
  h1=1
  for w in 0.30 0.474 0.70 0.90; do for s in 0.2:40 0.1:40 0.2:60 0.1:60 0.2:80; do h=${s%%:*}; R=${s##*:}
    $BIN d5 $w $h $R $h1; h1=0; done; done
  echo "### B4S-05: omega=0.90 l=0 mode nearest i*0.0430 (eigenvalue, field weights, localization, energy sign) at three boxes"
  $BIN mode 0.90 0 0.2 40 0.0430 1
  $BIN mode 0.90 0 0.1 40 0.0430
  $BIN mode 0.90 0 0.2 60 0.0430
  $BIN mode 0.90 0 0.2 80 0.0430
  echo "### B4S-02: rounding-level reproducibility with pinned LAPACK threads: two serial runs and two concurrent runs of the same settings"
  echo "# serial"
  $BIN spec 0.70 0 0.2 40 1 > $B/s1.txt; cut -d, -f1-9 $B/s1.txt
  $BIN spec 0.474 2 0.2 40 0 > $B/s2.txt; cut -d, -f1-9 $B/s2.txt
  echo "# concurrent (both settings started in parallel, twice)"
  # r2 (finding B4S-R1-01): each concurrent job's exit status is checked (previously a bare wait)
  $BIN spec 0.70 0 0.2 40 0 > $B/p1.txt & P1=$!
  $BIN spec 0.474 2 0.2 40 0 > $B/p2.txt & P2=$!
  $BIN spec 0.70 0 0.2 40 0 > $B/p3.txt & P3=$!
  $BIN spec 0.474 2 0.2 40 0 > $B/p4.txt & P4=$!
  for p in $P1 $P2 $P3 $P4; do wait $p || { echo "ERROR: concurrent job failed" >&2; exit 1; }; done
  for f in p1 p2 p3 p4; do cut -d, -f1-9 $B/$f.txt; done
} > $OUT
rm -rf $B
echo "done: $OUT"
