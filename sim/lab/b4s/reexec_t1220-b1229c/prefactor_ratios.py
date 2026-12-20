"""Task t1220-b1229c, revision 1 (review finding R1).  POST HOC, DESCRIPTIVE ONLY, NOT PRE-REGISTERED.

Writes max_re = c(h,R) * eps_normA(h,R) for each archived spectrum_summary row and tabulates, per (omega, l, R),
  ratio_obs = max_re(h=0.1) / max_re(h=0.2)              (strict increase at that R  <=>  ratio_obs > 1)
  ratio_eps = eps_normA(h=0.1) / eps_normA(h=0.2)        (the "about 4x" floor-growth factor of premise P1)
  ratio_c   = c(h=0.1) / c(h=0.2) = ratio_obs / ratio_eps (strict increase  <=>  ratio_c > 1/ratio_eps)
for the archive (r0) and the re-executions run_A and run_B.  The sealed PREREG §4 derivation silently assumed
ratio_c > 1/ratio_eps (about 1/4); this script shows how close the observed prefactor ratios come to that bound.
stdlib only.  Usage (from the repository root):
  python3 -I sim/lab/b4s/reexec_t1220-b1229c/prefactor_ratios.py
"""
import csv
import os

ARC = "data/lab/b4s"
NEW = "data/lab/b4s/reexec-t1220-b1229c"
SRC = (("r0", ARC), ("A", os.path.join(NEW, "run_A")), ("B", os.path.join(NEW, "run_B")))


def load(d):
    with open(os.path.join(d, "spectrum_summary.csv")) as fh:
        out = {}
        for r in csv.DictReader(fh):
            out[(r["omega"], int(r["l"]), float(r["h"]), float(r["r_max"]))] = r
        return out


data = {name: load(d) for name, d in SRC}
cells = sorted({(k[0], k[1]) for k in data["r0"]}, key=lambda c: (float(c[0]), c[1]))

print("# POST HOC descriptive table (not pre-registered, no pass/fail). Columns per run: ratio_obs | ratio_eps | ratio_c")
print("# strict increase at R  <=>  ratio_obs > 1  <=>  ratio_c > 1/ratio_eps")
print("omega,l,R,run,max_re_h02,max_re_h01,ratio_obs,ratio_eps,ratio_c,inv_ratio_eps,strict_increase_at_R")
min_c = {}
for om, l in cells:
    for R in (40.0, 60.0):
        for name, _ in SRC:
            a, b = data[name][(om, l, 0.2, R)], data[name][(om, l, 0.1, R)]
            m2, m1 = float(a["max_re"]), float(b["max_re"])
            e2, e1 = float(a["eps_normA"]), float(b["eps_normA"])
            ro, re_ = m1 / m2, e1 / e2
            rc = ro / re_
            print(f"{om},{l},{R:.0f},{name},{a['max_re']},{b['max_re']},{ro:.4g},{re_:.4g},{rc:.4g},{1/re_:.4g},"
                  f"{int(m1 > m2)}")
            if l in (1, 2):
                key = name
                if key not in min_c or rc < min_c[key][0]:
                    min_c[key] = (rc, om, l, R, 1 / re_)

print("# l in {1,2}: smallest ratio_c per run (cell, R) and the bound 1/ratio_eps it must exceed for a strict increase")
for name, _ in SRC:
    rc, om, l, R, b = min_c[name]
    print(f"MIN_RATIO_C run={name} value={rc:.4g} at omega={om} l={l} R={R:.0f} bound={b:.4g} "
          f"{'BELOW_BOUND' if rc <= b else 'above_bound'}")
