#!/usr/bin/env python3
"""D2 r21: the auxiliary figures quoted in the corrected Section 8 text (findings M2/M3/L2/L3, M4, M5, L4, L1).
Read-only arithmetic on committed files; no solver. Register rows are found by claim ID (one claim row each,
fail closed), never by line number.

Usage (from the repository root): python3 -I sim/lab/d2_report/r21_s8/aux_figures.py [--write]
--write writes data/lab/d2_report/r21_s8/aux_figures.csv; exit 1 on any missing or ambiguous input.
"""
import csv, io, re, sys

REG = "publication/2026-12/CLAIMS_REGISTER.md"
KINDS = "ESTABLISHED|MODEL_ASSUMPTION|DERIVATION|CONDITIONAL_CONSTRUCTION|NUMERICAL_OBSERVATION|HYPOTHESIS|OPEN_QUESTION"
LINES = open(REG, encoding="utf-8").read().replace("−", "-").splitlines()


def row(cid):
    k = [i for i, l in enumerate(LINES) if re.match(r"^\| %s \| .+? \| (?:%s) \| " % (re.escape(cid), KINDS), l)]
    if len(k) != 1:
        raise SystemExit("claim row %s: %d matches (fail closed)" % (cid, len(k)))
    return k[0] + 1, LINES[k[0]]


def cap(cid, pat):
    n, l = row(cid)
    m = re.search(pat, l)
    if not m:
        raise SystemExit("no match %s %r" % (cid, pat))
    return m.group(1), "%s:%d (%s)" % (REG, n, cid)


def csvrows(path, **kw):
    rs = [r for r in csv.DictReader(open(path, encoding="utf-8")) if all(r[k] == v for k, v in kw.items())]
    if len(rs) != 1:
        raise SystemExit("%s %s: %d rows (fail closed)" % (path, kw, len(rs)))
    return rs[0]


out = []
def put(fid, finding, quantity, value, source):
    out.append({"id": fid, "finding": finding, "quantity": quantity, "value": value, "source": source})

table = {r["id"]: r for r in csv.DictReader(open("data/lab/d2_report/section8/table.csv", encoding="utf-8"))}

# M2/M3/L2/L3: register tokens versus the 6-significant-figure display (%.6g) of table.csv.
for item, cid, pat in (("I05", "B2-02", r"largest computed value is \$E/Q=([0-9.]+)\$"),
                       ("I09", "B4S-03", r"largest computed Re λ is ([0-9.e-]+),"),
                       ("I10", "B4S-05", r"\$\\min K_1\$ ranges from ([0-9.e-]+) ")):
    tok, src = cap(cid, pat)
    put("A-%s-token" % item, "M2/M3/L2/L3", "%s register token" % item, tok, src)
    put("A-%s-display" % item, "M2/M3/L2/L3", "%s table.csv value (%%.6g of the token)" % item, table[item]["value"],
        "data/lab/d2_report/section8/table.csv row %s" % item)
    put("A-%s-same" % item, "M2/M3/L2/L3", "%s display equals %%.6g(token)" % item, str("%.6g" % float(tok) == table[item]["value"]), "arithmetic")
put("A-I05-m-display", "M2", "|display v - c| for I05 (%.6g)", "%.6g" % abs(float(table["I05"]["value"]) - 1.0), "arithmetic")
put("A-I05-m-token", "M2", "|token v - c| for I05 (%.6g) = table.csv margin", "%.6g" % abs(float(cap("B2-02", r"E/Q=([0-9.]+)\$")[0]) - 1.0), "arithmetic")

# M4: box-scale (L) versus h-rung (G) figures beyond the frozen pairing, X3 at R0=24, two-centre (pp).
f = "data/lab/b6d/stage2c/rescore.csv"
a = float(csvrows(f, bc="two", test="c", label="G_r52", R0="24")["value"]); b = float(csvrows(f, bc="two", test="c", label="G_ref", R0="24")["value"])
put("A-M4-Lrho", "M4", "stage 2c two-centre test (c) R0=24: |G_r52 - G_ref| (L_rho rung 52-64, pp)", "%.6g" % (abs(a - b) * 100), f + " rows two,c,G_r52,24 / two,c,G_ref,24")
f = "data/lab/b6d/stage2d/ladder.csv"
X = lambda g: float(csvrows(f, grid=g, bc="two")["X3"])
for name, g1, g2 in (("G s=1 h 0.25->0.20", "S100_H25", "S100_H20"), ("G s=1 h 0.20->0.16", "S100_H20", "S100_H16"),
                     ("L h=0.16 s 1->1.25", "S100_H16", "S125_H16"), ("L h=0.25 s 1->1.25", "S100_H25", "S125_H25")):
    put("A-M4-%s" % name.replace(" ", "_"), "M4", "stage 2d two-centre X3 rung %s (pp)" % name, "%.6g" % (abs(X(g1) - X(g2)) * 100), "%s rows %s/%s two col X3" % (f, g1, g2))

# M5: stage-2d limit gap between the exterior conditions versus the I27/I28 margins (pp); X-figure coverage of B6d items.
f = "data/lab/b6d/stage2d/extrapolation.csv"
xt = float(csvrows(f, quantity="X3", bc="two", step="RESULT")["x_inf"]); xo = float(csvrows(f, quantity="X3", bc="origin", step="RESULT")["x_inf"])
put("A-M5-gap", "M5", "|x_inf(two) - x_inf(origin)|, X3, R0=24 (pp)", "%.6g" % (abs(xt - xo) * 100), f + " rows X3,two,RESULT / X3,origin,RESULT")
put("A-M5-m", "M5", "I27 / I28 margins (pp)", "%s / %s" % (table["I27"]["margin"], table["I28"]["margin"]), "data/lab/d2_report/section8/table.csv")
bd = ["I%02d" % i for i in range(16, 29)]
withx = [i for i in bd if re.search(r"(?:^|; )X=", table[i]["budget_figures"])]
put("A-M5-withX", "M5", "B6d items (I16-I28) with an X figure", " ".join(withx), "data/lab/d2_report/section8/table.csv col budget_figures")
put("A-M5-withX-labels", "M5", "their supplementary labels", " ".join(sorted({table[i]["supplementary_label"] for i in withx})), "table.csv")
put("A-M5-noX", "M5", "B6d items (I16-I28) without an X figure", " ".join(i for i in bd if i not in withx), "table.csv")

# L4: committed L_rho rung of the capped B6c test (a3) at R0=36 (not assigned by the frozen rule).
f = "data/lab/b6c/verdict.csv"
a = float(csvrows(f, test="a3", grid="G_r52", R0="36")["value"]); b = float(csvrows(f, test="a3", grid="G_ref", R0="36")["value"])
put("A-L4-Lrho", "L4", "B6c capped test (a3) R0=36: |G_r52 - G_ref| (pp)", "%.6g" % (abs(a - b) * 100), f + " rows a3,G_r52,36 / a3,G_ref,36")

# L1: B4k l=0 setting inventory (16 = 1 step-1 + 7 step-2 + 5 step-3a + 3 step-3b) and N = r_max/h - 1.
inv = list(csv.DictReader(open("data/lab/b4k/audit/dual_tolerance.csv", encoding="utf-8"))) + \
      list(csv.DictReader(open("data/lab/b4k/step3b/dual_tolerance.csv", encoding="utf-8")))
from collections import Counter
c = Counter(r["step"] for r in inv)
put("A-L1-steps", "L1", "settings per step in the two dual_tolerance.csv files", " ".join("%s:%d" % kv for kv in sorted(c.items())), "data/lab/b4k/audit/dual_tolerance.csv; data/lab/b4k/step3b/dual_tolerance.csv")
put("A-L1-step1", "L1", "step-1 setting in those files", str(any(r["omega"] == "0.474" and r["h"] == "0.2" and r["r_max"] == "40.0" for r in inv)), "same")
put("A-L1-N", "L1", "N == r_max/h - 1 on every row", str(all(int(r["N"]) == round(float(r["r_max"]) / float(r["h"])) - 1 for r in inv)), "same")
put("A-L1-B4K12", "L1", "B4K-12 coverage phrase", cap("B4K-12", r"(15 INDEX-ZERO-PROVEN, 1 UNCERTIFIED \(0\.474,0\.2,40\))")[0], cap("B4K-12", r"(Coverage)")[1])

buf = io.StringIO()
w = csv.DictWriter(buf, fieldnames=["id", "finding", "quantity", "value", "source"], lineterminator="\n")
w.writeheader(); w.writerows(out)
sys.stdout.write(buf.getvalue())
if "--write" in sys.argv:
    open("data/lab/d2_report/r21_s8/aux_figures.csv", "w", encoding="utf-8").write(buf.getvalue())
