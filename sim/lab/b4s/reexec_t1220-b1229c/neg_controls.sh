#!/bin/sh
# Task t1220-b1229c: discriminating negative controls for compare.py (PREREG.md §3).  Run from the repository root:
#   sh sim/lab/b4s/reexec_t1220-b1229c/neg_controls.sh > data/lab/b4s/reexec-t1220-b1229c/controls.log
# Works on scratch copies of the archive in $LAB_SCRATCH/negctl (the archive is only read).  Exits 1 if a control is missed.
set -e
S=${LAB_SCRATCH:?}/negctl
CMP=sim/lab/b4s/reexec_t1220-b1229c/compare.py
rm -rf "$S"; mkdir -p "$S"
mk() { mkdir -p "$S/$1"; for f in verdicts.csv spectrum_summary.csv spectrum_supplementary_h005.csv top_eigenvalues.csv background.csv; do cp data/lab/b4s/$f "$S/$1/"; done; }
edit() {  # $1 dir, $2 file, $3 row index (0-based data row), $4 column, $5 new value
  python3 -I -c '
import csv, sys
d, f, i, c, v = sys.argv[1:6]
p = d + "/" + f
r = list(csv.DictReader(open(p)))
fn = list(r[0].keys())
r[int(i)][c] = v
w = csv.DictWriter(open(p, "w", newline=""), fieldnames=fn, lineterminator="\n")
w.writeheader(); w.writerows(r)' "$@"
}
mk c1; edit "$S/c1" verdicts.csv 4 verdict_preregistered "NO RESOLVED GROWING MODE"
mk c2; edit "$S/c2" spectrum_summary.csv 17 "n_neg_K_below_m1e-8" 3
mk c2v; edit "$S/c2v" verdicts.csv 7 n_neg_K_sig_all_settings "0|1|0|0"
mk c3; edit "$S/c3" verdicts.csv 9 max_re_h01_R60 2e-3
mk c4
NF=0
run() {  # $1 label, $2 dir, $3 grep pattern that MUST appear in the machine-readable lines
  echo "### $1"
  python3 -I $CMP "$2" > "$S/out.txt"
  grep -E '^(CATEGORY_|GROWING_|B4S14_)' "$S/out.txt"
  if grep -Eq "$3" "$S/out.txt"; then echo "CONTROL CAUGHT: $1"; else echo "CONTROL MISSED: $1"; NF=$((NF + 1)); fi
}
run "(i) one binding verdict flipped (omega=0.474 l=1 verdict_preregistered -> NO RESOLVED GROWING MODE) => MOVED" "$S/c1" '^CATEGORY_BINDING=BINDING-VERDICTS-MOVED \(1/12'
run "(ii) n_neg_K_below_m1e-8 altered in one spectrum_summary row (row 17: omega=0.474 l=1 h=0.1 R=40, 0->3) => PHYSICS-MISMATCH" "$S/c2" '^CATEGORY_PHYSICS=PHYSICS-MISMATCH'
run "(ii') n_neg_K_sig_all_settings altered in one verdicts.csv row (omega=0.7 l=1) => PHYSICS-MISMATCH" "$S/c2v" '^CATEGORY_PHYSICS=PHYSICS-MISMATCH'
run "(iii) one max_re set to 2e-3 (verdicts.csv omega=0.9 l=0 max_re_h01_R60) => GROWING threshold crossed" "$S/c3" '^GROWING_THRESHOLD=CROSSED'
run "(iv) unmodified copy => IDENTICAL (12/12) and PHYSICS-REPRODUCED" "$S/c4" '^CATEGORY_PHYSICS=PHYSICS-REPRODUCED'
python3 -I $CMP "$S/c4" | grep -q '^CATEGORY_BINDING=BINDING-VERDICTS-REPRODUCED$' && echo "CONTROL CAUGHT: (iv) binding part REPRODUCED" || { echo "CONTROL MISSED: (iv) binding part"; NF=$((NF + 1)); }
echo "SUMMARY: $NF control(s) missed"
rm -rf "$S"
[ "$NF" -eq 0 ]
