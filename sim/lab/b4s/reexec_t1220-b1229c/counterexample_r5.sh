#!/bin/sh
# Task t1220-547d47 (continuation of t1220-b1229c), revision 2: review finding R5.
# POST HOC SYNTHETIC BOUNDARY CONTROL. NOT PRE-REGISTERED. NOT EVIDENCE OF MOVEMENT.
# Purpose: check the exact form of the strict-increase condition used by the UNMODIFIED analyzer
#   increase_strict = any_R [ max_re(0.1,R) > max_re(0.2,R) ]          (b4s_analyze.py, assemble)
# Written as rho_c(R) = c(0.1,R)/c(0.2,R) with max_re = c * eps_normA, this is: a strict increase at R iff
# rho_c(R) > 1/rho_eps(R), so increase_strict = 0 iff rho_c(R) <= 1/rho_eps(R) at BOTH radii (non-strict).
# Two edits of cell (omega=0.700, l=1) in a scratch copy of run_A:
#   EQ : max_re(0.2,R) := max_re(0.1,R) at R=40 and R=60 (rho_c = 1/rho_eps exactly; rho_c is about 0.2508 > 1/4)
#        -> the analyzer must give increase_strict=0 (verdict moves), although rho_c >= 1/4 at both radii.
#   GT : max_re(0.2,R) := 0.999999 * max_re(0.1,R) at both R (rho_c just above 1/rho_eps)
#        -> the analyzer must give increase_strict=1 (verdict IDENTICAL).
# Run from the repository root:
#   sh sim/lab/b4s/reexec_t1220-b1229c/counterexample_r5.sh > data/lab/b4s/reexec-t1220-b1229c/counterexample_r5.log
# Nothing outside $LAB_SCRATCH is written except stdout.
set -e
SRC=data/lab/b4s/reexec-t1220-b1229c/run_A
RAWDIR=${LAB_SCRATCH:?}/cex_r5
rm -rf "$RAWDIR"; mkdir -p "$RAWDIR"
RAW=$RAWDIR/controls_raw_archived.txt
sed -n '/^== C3 \/ C4 raw output ==$/,/^== Pre-registered verdicts/p' data/lab/b4s/controls.txt | sed '1d;$d' | sed '/^$/d' > "$RAW"
for MODE in EQ GT; do
  S=$RAWDIR/$MODE
  mkdir -p "$S"
  for f in background.csv spectrum_summary.csv spectrum_supplementary_h005.csv top_eigenvalues.csv; do cp "$SRC/$f" "$S/"; done
  echo "== control $MODE =="
  python3 -I -c '
import csv, sys
d, mode = sys.argv[1], sys.argv[2]
fac = 1.0 if mode == "EQ" else 0.999999
def rd(f):
    with open(d + "/" + f) as fh:
        r = list(csv.DictReader(fh))
    return r, list(r[0].keys())
def wr(f, r, fn):
    with open(d + "/" + f, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fn, lineterminator="\n"); w.writeheader(); w.writerows(r)
cell = lambda x: x["omega"] == "0.700" and x["l"] == "1"
S, fs = rd("spectrum_summary.csv"); T, ft = rd("top_eigenvalues.csv")
for R in (40.0, 60.0):
    fine = [x for x in S if cell(x) and float(x["h"]) == 0.1 and float(x["r_max"]) == R]
    coarse = [x for x in S if cell(x) and float(x["h"]) == 0.2 and float(x["r_max"]) == R]
    assert len(fine) == 1 and len(coarse) == 1
    f, c = fine[0], coarse[0]
    new = "%.6e" % (float(f["max_re"]) * fac)
    print("edit spectrum_summary.csv (0.700,1,0.2,%g): max_re %s -> %s" % (R, c["max_re"], new))
    c["max_re"] = new
    tops = [x for x in T if cell(x) and float(x["h"]) == 0.2 and float(x["r_max"]) == R and x["rank"] in ("0", "1")]
    assert len(tops) == 2, len(tops)
    for x in tops:
        x["re"] = "%.10e" % float(new)
    rho_eps = float(f["eps_normA"]) / float(c["eps_normA"])
    rho_c = (float(f["max_re"]) / float(new)) / rho_eps
    print("R=%g rho_eps=%.6f 1/rho_eps=%.16g rho_c=%.16g rho_c<=1/rho_eps:%s rho_c<1/4:%s strict_increase_at_R:%d" % (
        R, rho_eps, 1 / rho_eps, rho_c, rho_c <= 1 / rho_eps, rho_c < 0.25, int(float(f["max_re"]) > float(new))))
wr("spectrum_summary.csv", S, fs); wr("top_eigenvalues.csv", T, ft)
' "$S" "$MODE"
  python3 -I sim/lab/b4s/b4s_analyze.py --validate "$S" > "$S/validate.txt"; echo "validate_exit=$?"
  python3 -I sim/lab/b4s/b4s_analyze.py "$S" "$RAW" > "$S/analyze.txt"; echo "analyzer_exit=$?"
  python3 -I -c '
import csv, sys
for r in csv.DictReader(open(sys.argv[1] + "/verdicts.csv")):
    if r["omega"].startswith("0.7") and r["l"] == "1":
        print("CELL omega=%s l=%s verdict_preregistered=%s tolerance_reading=%s increase_strict=%s" % (
            r["omega"], r["l"], r["verdict_preregistered"], r["verdict_tolerance_reading_only"], r["increase_strict"]))
' "$S"
  python3 -I sim/lab/b4s/reexec_t1220-b1229c/compare.py "$S" | grep -E '^(CATEGORY_|GROWING_|B4S14_)'
done
rm -rf "$RAWDIR"
