#!/bin/sh
# Task t1220-b1229c, revision 1 (review finding R1).  POST HOC SYNTHETIC CONTROL, NOT PRE-REGISTERED, NOT EVIDENCE OF MOVEMENT.
# Question: if the single-R reversal observed in runs A and B at (omega=0.70, l=1, h=0.2, R=40) also occurred at R=60,
# would the UNMODIFIED analyzer change the binding verdict while all physics-level fields still pass?  This tests whether
# premises P1 and P3 of PREREG §4 alone guarantee increase_strict=1 (they would have to, for the withdrawn "structurally
# robust" reading).  Run from the repository root:
#   sh sim/lab/b4s/reexec_t1220-b1229c/counterexample_r1.sh > data/lab/b4s/reexec-t1220-b1229c/counterexample_r1.log
# Works on a scratch copy of run_A; nothing outside $LAB_SCRATCH is written except stdout.
set -e
S=${LAB_SCRATCH:?}/cex_r1
SRC=data/lab/b4s/reexec-t1220-b1229c/run_A
rm -rf "$S"; mkdir -p "$S/run"
for f in background.csv spectrum_summary.csv spectrum_supplementary_h005.csv top_eigenvalues.csv; do cp "$SRC/$f" "$S/run/"; done
# Edit: max_re at (0.700, 1, 0.200, 60) -> 6.0e-14 (the run_A h=0.1,R=60 value is 5.105702e-14; i.e. a reversal with
# ratio_c = 0.21 < 1/4, the same size as the observed R=40 reversal in run A).  Also the rank-0/1 (conjugate pair) top eigenvalues, for consistency.
python3 -I -c '
import csv, sys
d = sys.argv[1]
def rw(f, pred, col, val, want=1):
    p = d + "/" + f
    r = list(csv.DictReader(open(p))); fn = list(r[0].keys()); n = 0
    for x in r:
        if pred(x):
            print(f"edit {f}: {col} {x[col]} -> {val}"); x[col] = val; n += 1
    assert n == want, n
    w = csv.DictWriter(open(p, "w", newline=""), fieldnames=fn, lineterminator="\n"); w.writeheader(); w.writerows(r)
k = lambda x: x["omega"] == "0.700" and x["l"] == "1" and float(x["h"]) == 0.2 and float(x["r_max"]) == 60.0
rw("spectrum_summary.csv", k, "max_re", "6.000000e-14")
rw("top_eigenvalues.csv", lambda x: k(x) and x["rank"] in ("0", "1"), "re", "6.0000000000e-14", 2)
' "$S/run"
RAW=$S/controls_raw_archived.txt
sed -n '/^== C3 \/ C4 raw output ==$/,/^== Pre-registered verdicts/p' data/lab/b4s/controls.txt | sed '1d;$d' | sed '/^$/d' > "$RAW"
python3 -I sim/lab/b4s/b4s_analyze.py --validate "$S/run" > "$S/validate.txt"; echo "validate_exit=$?"
python3 -I sim/lab/b4s/b4s_analyze.py "$S/run" "$RAW" > "$S/analyze.txt"; echo "analyzer_exit=$?"
python3 -I -c '
import csv, sys
for r in csv.DictReader(open(sys.argv[1] + "/verdicts.csv")):
    if r["omega"].startswith("0.7") and r["l"] == "1":
        print("CEX_CELL omega=%s l=%s verdict_preregistered=%s tolerance_reading=%s increase_strict=%s" % (
            r["omega"], r["l"], r["verdict_preregistered"], r["verdict_tolerance_reading_only"], r["increase_strict"]))
' "$S/run"
python3 -I sim/lab/b4s/reexec_t1220-b1229c/compare.py "$S/run" | grep -E '^(CATEGORY_|GROWING_|B4S14_)'
rm -rf "$S"
