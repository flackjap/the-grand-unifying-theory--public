#!/usr/bin/env python3
"""B6d stage 2b POST-HOC descriptive diagnostics (not pre-registered; no verdict uses them).

Reads only committed CSVs: data/lab/b6d/stage2b/ladder.csv (two-centre) and data/lab/b6d/stage2/ladder.csv
(origin-centred). Writes data/lab/b6d/stage2b/posthoc.txt. Run from the repository root:
    python3 -I sim/lab/b6d/stage2b/posthoc.py
"""
import importlib.util
import os
import sys

sys.dont_write_bytecode = True  # no __pycache__ in the source tree

spec = importlib.util.spec_from_file_location("d", os.path.join("sim/lab/b6d/stage2b/run_stage2b.py"))
d = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d)


def order_p(x1, x2, x3, h1=0.32, h2=0.25, h3=0.16):  # verbatim logic of sim/lab/b6c/analyze.py order_p
    if x2 == x3:
        return None
    r = (x1 - x2) / (x2 - x3)
    g = lambda p: (h1 ** p - h2 ** p) / (h2 ** p - h3 ** p)
    lo, hi = 1e-6, 8.0
    if not (min(g(lo), g(hi)) <= r <= max(g(lo), g(hi))):
        return None
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if (g(lo) - r) * (g(mid) - r) <= 0:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)


L = ["POST-HOC, descriptive only (not pre-registered, no verdict use).",
     "h-dependence of 100(X-1) on (G_h32, G_ref, G_h16) at L_rho=64, L_z=80; p = observed order (None = inadmissible);",
     "Rich = x_h16 + (x_h16 - x_ref)/((0.25/0.16)^p - 1) if p admissible (0<p<8), else with p=2.", ""]
for bc, path in (("two-centre", "data/lab/b6d/stage2b/ladder.csv"), ("origin", "data/lab/b6d/stage2/ladder.csv")):
    idx, om, C = d.load(path)
    for R0 in d.R0S:
        for k in ("X1", "X2", "X3"):
            xs = [100 * (d.X(idx, om, C, g, R0)[k] - 1) for g in ("G_h32", "G_ref", "G_h16")]
            p = order_p(*xs)
            pp = p if (p is not None and 0 < p < 8) else 2.0
            rich = xs[2] + (xs[2] - xs[1]) / ((0.25 / 0.16) ** pp - 1)
            L.append("%-10s R0=%d %s: h32 %+.4f  ref %+.4f  h16 %+.4f | p=%s | Rich(p=%.3g) %+.4f" % (
                bc, R0, k, xs[0], xs[1], xs[2], "None" if p is None else "%.3f" % p, pp, rich))
    L.append("")
idx, om, C = d.load("data/lab/b6d/stage2b/ladder.csv")
L.append("Two-centre per-grid values of 100(X1-1) and 100(X3-1) (the pre-registered spans are in drift.csv):")
for g in d.GRIDS:
    L.append("  %-6s " % g + "  ".join("R0=%d X1-1 %+.4f X3-1 %+.4f" % (
        R0, 100 * (d.X(idx, om, C, g, R0)["X1"] - 1), 100 * (d.X(idx, om, C, g, R0)["X3"] - 1)) for R0 in d.R0S))
open("data/lab/b6d/stage2b/posthoc.txt", "w").write("\n".join(L) + "\n")
print("\n".join(L))
