#!/bin/sh
# B2: build the independent M-FLS radial solver and regenerate every data product in data/lab/.
# Usage (from the repository root):  sh sim/lab/b2_run_all.sh
# Optional: BUILD_DIR (default sim/lab/build), CXX (default clang++; g++ also works).
# Integration-failure diagnostics ([diag] lines on stderr) are archived in data/lab/b2_diag.txt.
set -e
CXX=${CXX:-clang++}
BUILD_DIR=${BUILD_DIR:-sim/lab/build}
mkdir -p "$BUILD_DIR" data/lab
"$CXX" -O2 -std=c++17 -Wall sim/lab/b2_mfls_branch.cpp -o "$BUILD_DIR/b2_mfls_branch"
B="$BUILD_DIR/b2_mfls_branch"
D=data/lab/b2_diag.txt
echo "== b2_selftest.txt (3 runs)" > "$D"
t() { s=$(date +%s); "$@"; e=$(date +%s); echo "  [$(( e - s )) s] $*" >&2; }
run() { name=$1; shift; echo "== $name" >> "$D"; t sh -c "\"$B\" $* > data/lab/$name 2>> $D"; }
{ for r in 1e-8 1e-10 1e-12; do "$B" selftest --rtol "$r"; done; } > data/lab/b2_selftest.txt 2>> "$D"
run b2_mfls_branch.csv      branch                 # 148-point branch, local + grid derivatives
run b2_branch_thr1e-7.csv   branch --thr 1e-7      # tighter outer-cut control on the same grid
run b2_refine.csv           refine 600             # 600 points, omega ~ [0.213, 0.955]
run b2_source_match.csv     match                  # omega tuned to the 6 source rows
run b2_convergence.csv      conv                   # rtol / thr / r0 / bisection tol / delta / fixed step
run b2_lowp.csv             lowp                   # sigma(0) = 1e-2 ... 1e-300, with local derivatives
run b2_subnormal.csv        subn                   # p = 1e-300 ... 1e-312 (subnormal) x rtol control
run b2_sn_limit.txt         sn                     # Schroedinger-Newton ground state (D5 control)
run b2_prec.csv             prec                   # r2: exact ends omega=0.22/0.95 + per-region precision control
echo "p,omega,omega_hat,A_sigma_hat_inf,wfac,n_scan,n_under_to_over,n_over_to_under,first_transition_omega_hat,n_unclassified" > data/lab/b2_scan.csv
echo "== b2_scan.csv" >> "$D"
t sh -c "for p in 1e-200 1e-40 1e-10 1e-4 1e-3 3.7e-3 1e-2 0.03 0.1 0.3 1 3 10 30 100 1000 1e4; do \"$B\" scan \$p 20000 5; done >> data/lab/b2_scan.csv 2>> $D"
python3 -I sim/lab/b2_analyze.py data/lab > data/lab/b2_summary.txt
echo "done: data/lab/b2_*.csv, b2_summary.txt, b2_diag.txt" >&2
