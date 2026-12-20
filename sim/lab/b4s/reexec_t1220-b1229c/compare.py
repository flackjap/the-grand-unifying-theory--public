"""Task t1220-b1229c: score one re-execution directory against the archived B4s r0 files, using the rules of PREREG.md §3
(R1 binding, R2 physics, R3 descriptive) and the structural hypotheses of PREREG.md §4 (H12, H0a, H0b).  stdlib only.
Usage (from the repository root):
  python3 -I sim/lab/b4s/reexec_t1220-b1229c/compare.py <run_dir> [<archive_dir, default data/lab/b4s>]
Prints a report.  The last lines are machine-readable:
  CATEGORY_BINDING=...  CATEGORY_PHYSICS=...  GROWING_THRESHOLD=...  B4S14_MOVEMENT=...
Exit code 0 means the comparison ran, not that anything reproduced.
"""
import csv
import os
import sys

RUN = sys.argv[1]
ARC = sys.argv[2] if len(sys.argv) > 2 else "data/lab/b4s"
THR = 1e-3
BIND = ("verdict_preregistered", "verdict_tolerance_reading_only", "finest_below_thr", "increase_tol1e6",
        "increase_strict", "growing_test")
MRE = ("max_re_h02_R40", "max_re_h01_R40", "max_re_h02_R60", "max_re_h01_R60")
SET = ((0.2, 40.0), (0.1, 40.0), (0.2, 60.0), (0.1, 60.0))


def load(d, f):
    p = os.path.join(d, f)
    if not os.path.isfile(p):
        return None
    with open(p) as fh:
        return list(csv.DictReader(fh))


def ckey(r):
    return (round(float(r["omega"]), 6), int(r["l"]))


def rkey(r):
    return (round(float(r["omega"]), 6), int(r["l"]), round(float(r["h"]), 6), round(float(r["r_max"]), 6))


def half_ulp(s):
    """half a unit in the last printed digit of the archived string s (e.g. '-4.686320e-02' -> 0.5e-8)."""
    s = s.strip().lower()
    mant, _, ex = s.partition("e")
    e = int(ex) if ex else 0
    dec = len(mant.split(".")[1]) if "." in mant else 0
    return 0.5 * 10.0 ** (e - dec)


def tol_ok(new, arc_s):
    a = float(arc_s)
    return abs(float(new) - a) <= half_ulp(arc_s) + 1e-8 * abs(a)


out = []
P = out.append
missing = [f for f in ("verdicts.csv", "spectrum_summary.csv", "spectrum_supplementary_h005.csv", "top_eigenvalues.csv")
           if load(RUN, f) is None]
if missing:
    print("run directory %s lacks %s -> INCOMPLETE (no reproduction category)" % (RUN, missing))
    print("CATEGORY_BINDING=INCOMPLETE")
    print("CATEGORY_PHYSICS=INCOMPLETE")
    sys.exit(0)

va = {ckey(r): r for r in load(ARC, "verdicts.csv")}
vn = {ckey(r): r for r in load(RUN, "verdicts.csv")}
sa = {rkey(r): r for r in load(ARC, "spectrum_summary.csv")}
sn = {rkey(r): r for r in load(RUN, "spectrum_summary.csv")}
pa = {rkey(r): r for r in load(ARC, "spectrum_supplementary_h005.csv")}
pn = {rkey(r): r for r in load(RUN, "spectrum_supplementary_h005.csv")}
ta = {rkey(r) + (r["rank"],): r for r in load(ARC, "top_eigenvalues.csv")}
tn = {rkey(r) + (r["rank"],): r for r in load(RUN, "top_eigenvalues.csv")}
if set(va) != set(vn) or set(sa) != set(sn) or set(pa) != set(pn) or set(ta) != set(tn):
    print("key sets differ from the archive -> INCOMPLETE (no reproduction category)")
    print("CATEGORY_BINDING=INCOMPLETE")
    print("CATEGORY_PHYSICS=INCOMPLETE")
    sys.exit(0)
cells = sorted(va)

# ---------------- R1 binding
P("== R1 binding-verdict reproduction (6 fields per cell, string equality) ==")
moved, b414 = [], []
for c in cells:
    d = [f for f in BIND if va[c][f] != vn[c][f]]
    lab = "IDENTICAL" if not d else "MOVED"
    extra = ""
    if d:
        moved.append(c)
        extra = "  moved fields: %s ; strict-reading max_re run=[%s] archive=[%s]" % (
            ",".join("%s:%s->%s" % (f, va[c][f], vn[c][f]) for f in d),
            " ".join(vn[c][m] for m in MRE), " ".join(va[c][m] for m in MRE))
    if any(va[c][f] != vn[c][f] for f in ("verdict_preregistered", "verdict_tolerance_reading_only")):
        b414.append(c)
    P("omega=%.3f l=%d  %s  (verdict %s / tol-only %s; inc_strict %s, inc_tol %s)%s" % (
        c[0], c[1], lab, vn[c]["verdict_preregistered"], vn[c]["verdict_tolerance_reading_only"],
        vn[c]["increase_strict"], vn[c]["increase_tol1e6"], extra))
cat_b = ("BINDING-VERDICTS-REPRODUCED" if not moved else
         "BINDING-VERDICTS-MOVED (%d/12: %s)" % (len(moved), "; ".join("omega=%.3f l=%d" % m for m in moved)))

# ---------------- R2 physics
P("")
P("== R2 physics-level reproduction ==")
fails = []
grow = []
allrows = [("summary", k, sa[k], sn[k]) for k in sorted(sa)] + [("supp", k, pa[k], pn[k]) for k in sorted(pa)]
for nm, k, a, n in allrows:
    tag = "%s %s" % (nm, k)
    if a["n_neg_K_below_m1e-8"] != n["n_neg_K_below_m1e-8"]:
        fails.append("R2a %s n_neg_K_below_m1e-8 %s -> %s" % (tag, a["n_neg_K_below_m1e-8"], n["n_neg_K_below_m1e-8"]))
    if not tol_ok(n["minK"], a["minK"]):
        fails.append("R2b %s minK %s -> %s" % (tag, a["minK"], n["minK"]))
    cols = ["third_abs"] + (["zero1_abs", "zero2_abs"] if k[1] in (1, 2) else [])
    for col in cols:
        if not tol_ok(n[col], a[col]):
            fails.append("R2c %s %s %s -> %s" % (tag, col, a[col], n[col]))
    if float(n["max_re"]) >= THR:
        grow.append("%s max_re=%s" % (tag, n["max_re"]))
for c in cells:
    if va[c]["n_neg_K_sig_all_settings"] != vn[c]["n_neg_K_sig_all_settings"]:
        fails.append("R2a verdicts %s n_neg_K_sig_all_settings %s -> %s" % (
            c, va[c]["n_neg_K_sig_all_settings"], vn[c]["n_neg_K_sig_all_settings"]))
    fin = sa[(c[0], c[1], 0.1, 60.0)]["minK"]   # archived printed string of the finest-row minK (PREREG R2b)
    if not tol_ok(vn[c]["minK_finest"], fin):
        fails.append("R2b verdicts %s minK_finest %s (archived printed %s) -> %s" % (
            c, va[c]["minK_finest"], fin, vn[c]["minK_finest"]))
    for m in MRE:
        if float(vn[c][m]) >= THR:
            grow.append("verdicts %s %s=%s" % (c, m, vn[c][m]))
for k in sorted(tn):
    if float(tn[k]["re"]) >= THR:
        grow.append("top_eigenvalues %s re=%s" % (k, tn[k]["re"]))
for g in grow:
    fails.append("R2d GROWING-THRESHOLD CROSSED: " + g)
for f in fails:
    P("  MISMATCH " + f)
cat_p = "PHYSICS-REPRODUCED" if not fails else "PHYSICS-MISMATCH (%d field(s))" % len(fails)
P("R2 result: %s" % cat_p)

# ---------------- R3 descriptive
P("")
P("== R3 descriptive (no pass/fail) ==")
def same(col, A, N, keys):
    return sum(A[k][col] == N[k][col] for k in keys), len(keys)
for col in ("max_re", "spurious_floor"):
    s1 = same(col, sa, sn, sorted(sa)); s2 = same(col, pa, pn, sorted(pa))
    P("%s string-identical: summary %d/%d, supplementary %d/%d" % (col, s1[0], s1[1], s2[0], s2[1]))
l0 = [k for k in sorted(sa) if k[1] == 0]
s = same("zero1_abs", sa, sn, l0)
P("l=0 zero1_abs string-identical: %d/%d" % s)
rows_same = sum(ta[k] == tn[k] for k in ta)
P("top_eigenvalues rows identical: %d/%d" % (rows_same, len(ta)))
ba, bn = load(ARC, "background.csv"), load(RUN, "background.csv")
if ba is not None and bn is not None:
    P("background.csv rows identical: %d/%d" % (sum(x == y for x, y in zip(ba, bn)), len(ba)))
for f in ("background.csv", "spectrum_summary.csv", "spectrum_supplementary_h005.csv", "top_eigenvalues.csv",
          "verdicts.csv"):
    pa_, pn_ = os.path.join(ARC, f), os.path.join(RUN, f)
    if os.path.isfile(pa_) and os.path.isfile(pn_):
        P("file %s byte-identical: %s" % (f, open(pa_, "rb").read() == open(pn_, "rb").read()))

# ---------------- structural hypotheses (PREREG §4)
P("")
P("== Structural prediction scoring (PREREG.md section 4) ==")
for c in cells:
    rs = [sn[(c[0], c[1]) + s] for s in SET]
    ra = [sa[(c[0], c[1]) + s] for s in SET]
    m = [float(r["max_re"]) for r in rs]
    if c[1] in (1, 2):
        ok = all(x < 1e-12 for x in m) and vn[c]["increase_strict"] == "1" and m[1] > m[0] and m[3] > m[2]
        P("omega=%.3f l=%d H12 %s  max_re=[%s] ratios h0.1/h0.2: R40 %.2f R60 %.2f" % (
            c[0], c[1], "CONFIRMED" if ok else "CONTRADICTED", " ".join("%.3e" % x for x in m), m[1] / m[0], m[3] / m[2]))
    else:
        cls = lambda r: ("F" if float(r["max_re"]) < 1e-12 else
                         ("S" if abs(float(r["max_re"]) / float(r["zero1_abs"]) - 1) < 1e-3 else "X"))
        cn, ca = "".join(cls(r) for r in rs), "".join(cls(r) for r in ra)
        P("omega=%.3f l=0 H0a %s  class pattern (F=floor,S=split; settings (0.2,40)(0.1,40)(0.2,60)(0.1,60)) run=%s "
          "archive=%s ; H0b: %s ; inc_strict run=%s archive=%s" % (
              c[0], "CONTRADICTED" if "X" in cn else "CONFIRMED", cn, ca,
              "class pattern differs from archive (fragility observed)" if cn != ca else
              "class pattern identical (fragility not observed in this rerun)",
              vn[c]["increase_strict"], va[c]["increase_strict"]))

print("\n".join(out))
print("")
print("CATEGORY_BINDING=%s" % cat_b)
print("CATEGORY_PHYSICS=%s" % cat_p)
print("GROWING_THRESHOLD=%s" % ("CROSSED" if grow else "NOT CROSSED"))
print("B4S14_MOVEMENT=%s" % ("OBSERVED (%s)" % "; ".join("omega=%.3f l=%d" % x for x in b414) if b414 else "NOT OBSERVED"))
