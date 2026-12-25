#!/usr/bin/env python3
"""Revision 3 (third review F4): worst-case effect of an absolute-sum understatement that abs_sum_checks cannot detect.

Usage (repository root):  python3 -I sim/lab/b6d/alg_bound_s3_t1225-91c627/abs_sens.py RAWDIR WORKDIR
WORKDIR must be in the scratch area. Standard library only; the committed evidence is only read.

1. Prints the exact ratios E_abs/|E_tot|-1 and F_abs/|F_raw|-1 of the committed S3 EVAL records, rounded UP to 4
   significant digits (outward upper bounds).
2. Builds a scratch copy of RAWDIR in which every S3 EVAL E_abs and F_abs is lowered to the smallest 18-significant-
   digit value that combine.abs_sum_checks still accepts. These are the most understated absolute sums the check lets
   through, given the printed E_tot and F_raw. The script runs combine.py on the copy and prints B_eval and B_tot of S3
   for the baseline and the lowered copy, together with their differences, all as exact decimal strings from
   bounds.csv.
The B_eval change in step 2 is the largest decrease of the evaluation allowance that an undetectable understatement
of the absolute sums can produce. It assumes the combiner's other inputs are as committed. bounds.csv prints B_eval
to 4 and B_tot to 7 significant digits, so a decrease below about 1e-9 pp (B_eval) or 1e-10 pp (B_tot) shows up as
"decrease=0" at the printed resolution only.
"""
import contextlib
import csv
import importlib.util
import io
import math
import os
import shutil
import sys
from decimal import Decimal, ROUND_CEILING, getcontext
from fractions import Fraction as Fr

sys.dont_write_bytecode = True
getcontext().prec = 60
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("combine_s3", os.path.join(HERE, "combine.py"))
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)
SOLVES = ("h32_two35", "h32_two36", "h32_two37")


def up4(x):
    d = Decimal(x.numerator) / Decimal(x.denominator)
    return format(d.quantize(Decimal(1).scaleb(d.adjusted() - 3), rounding=ROUND_CEILING), "e")


def ev_of(path):
    for l in open(path):
        if l.startswith("EVAL,"):
            return dict(p.split("=", 1) for p in l.strip().split(",")[1:])
    raise SystemExit("no EVAL in " + path)


def min_accepted(a_str, s_str):
    """smallest %.17e string a' with (a'+hu(a'))(1+ABS_SUM_REL) >= |s| - hu(s), i.e. accepted by abs_sum_checks"""
    lo = (abs(Fr(s_str)) - C._hu(s_str)) / (1 + C.ABS_SUM_REL)
    v = float(lo) * (1 - 4e-16)
    while True:
        cand = "%.17e" % v
        if not C.abs_sum_checks("x", {"E_abs": cand, "E_tot": s_str}):     # same rule as for F_abs / F_raw
            return cand
        v = math.nextafter(v, math.inf)


def s3_row(outdir):
    for r in csv.DictReader(open(os.path.join(outdir, "bounds.csv"), newline="")):
        if r["cell"] == "S3":
            return r
    raise SystemExit("no S3 row")


def run(d):
    with contextlib.redirect_stdout(io.StringIO()):
        return C.main(d, os.path.join(d, "out"))


def main(rawdir, work):
    print("solve,ratio,exact_value_rounded_up_4sig")
    for s in SOLVES:
        ev = ev_of(os.path.join(rawdir, s + ".txt"))
        for a, t in (("E_abs", "E_tot"), ("F_abs", "F_raw")):
            r = Fr(ev[a]) / abs(Fr(ev[t])) - 1
            print("%s,%s/|%s|-1,%s" % (s, a, t, up4(r) if r > 0 else "0 (exact)"))
    base, low = os.path.join(work, "base"), os.path.join(work, "lowered")
    for d in (base, low):
        shutil.rmtree(d, ignore_errors=True)
        shutil.copytree(rawdir, d)
    for s in SOLVES:
        p = os.path.join(low, s + ".txt")
        lines = open(p).readlines()
        out = []
        for l in lines:
            if l.startswith("EVAL,"):
                ev = ev_of(p)
                for a, t in (("E_abs", "E_tot"), ("F_abs", "F_raw")):
                    l = l.replace("%s=%s" % (a, ev[a]), "%s=%s" % (a, min_accepted(ev[a], ev[t])), 1)
                print("lowered %s EVAL: %s" % (s, l.strip()))
            out.append(l)
        open(p, "w", newline="").writelines(out)
    vb, vl = run(base), run(low)
    rb, rl = s3_row(os.path.join(base, "out")), s3_row(os.path.join(low, "out"))
    keys = [k for k in rb if k.startswith("B_")]
    print("verdict baseline=%s lowered=%s" % (vb.get("S3"), vl.get("S3")))
    for k in keys:
        db = Decimal(rb[k]) - Decimal(rl[k]) if rb[k] and rl[k] else None
        print("%s,baseline=%s,lowered=%s,decrease=%s" % (k, rb[k], rl[k], db))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
