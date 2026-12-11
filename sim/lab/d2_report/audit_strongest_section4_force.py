#!/usr/bin/env python3
"""Strongest-claims audit for the Section 4 two-body scalar-force block (D2 r3).

Recomputes, from committed files only, the numbers behind B6C-12, B6D-04,
B6D-05, B6D-06 and the B6d stage-2b Q1/Q2/Q3 verdicts, and runs a
counterexample/scope search for each (the stage-2b two-centre data against the
origin-centred claims). Reads only; writes only the --log file.
Usage: python3 -I sim/lab/d2_report/audit_strongest_section4_force.py --log data/lab/d2_report/section4_force/strongest_claims_audit.log
Exit 0 if every recomputation matches its committed source, 1 otherwise.
(A scope overstatement is a finding, not an exit failure.)
"""
import argparse
import csv
import hashlib
import re
import sys

B6C = "data/lab/b6c/verdict.csv"
CFG = "data/lab/b6c/configs.csv"
S2A = "data/lab/b6d/stage2/verdict.csv"
V2B = "data/lab/b6d/stage2b/verdict.csv"
D2B = "data/lab/b6d/stage2b/drift.csv"
SUM = "data/lab/b6d/stage2b/summary.txt"
PH = "data/lab/b6d/stage2b/posthoc.txt"
REG = "publication/2026-12/CLAIMS_REGISTER.md"
BIND = ["G_ref", "G_h32", "G_h16", "G_r80"]
R0S = ["24", "30", "36"]
OUT, BAD = [], []


def log(s=""):
    OUT.append(s)


def check(name, ok):
    log(("  MATCH " if ok else "  MISMATCH ") + name)
    if not ok:
        BAD.append(name)


def rows(p):
    return list(csv.DictReader(open(p, encoding="utf-8")))


def tc_signed():
    """Signed two-centre and origin values 100(X-1) per (grid, R0, k) from summary.txt."""
    tc, orr = {}, {}
    for line in open(SUM, encoding="utf-8"):
        m = re.match(r"\s+(G_\w+)\s+R0=(\d+) conv_tc=1 .*", line)
        if not m:
            continue
        for k, o, t in re.findall(r"X(\d)-1: (\S+) -> (\S+) \[", line):
            tc[(m.group(1), m.group(2), k)] = float(t)
            orr[(m.group(1), m.group(2), k)] = float(o)
    return tc, orr


def reg_rows():
    """Main-table register rows: ID -> dict(claim, kind, scope, status); first occurrence only."""
    out = {}
    for line in open(REG, encoding="utf-8"):
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(c) == 7 and re.match(r"^[A-Z0-9]+-\d{2}$", c[0]) and c[2] and c[0] not in out:
            out[c[0]] = {"claim": c[1], "kind": c[2], "scope": c[3], "status": c[5]}
    return out


def scope_finding(rid, reg, consequence):
    """Computed, not hard-coded: does the register row (claim text or scope column) name the origin-centred condition?"""
    r = reg[rid]
    pat = r"origin-centred|origin condition"
    in_claim, in_scope = bool(re.search(pat, r["claim"])), bool(re.search(pat, r["scope"]))
    log("  register %s (%s; %s): claim names origin-centred condition: %s; scope column names it: %s; scope column starts %r"
        % (rid, r["kind"], r["status"], in_claim, in_scope, r["scope"][:80]))
    if in_claim or in_scope:
        log("  FINDING: scoped correctly -- %s names the origin-centred condition in its %s; %s."
            % (rid, "claim text" if in_claim else "scope column", consequence))
    else:
        log("  FINDING: scope overstatement (omission) -- neither the claim text nor the scope column of %s names the "
            "origin-centred Robin exterior condition; %s." % (rid, consequence))


def posthoc_order(x32, x25, x16, h=(0.32, 0.25, 0.16)):
    """Observed order p from three values on h = 0.32, 0.25, 0.16 (bisection on the ratio equation)."""
    q = (x25 - x32) / (x16 - x25)
    f = lambda p: (h[0] ** p - h[1] ** p) / (h[1] ** p - h[2] ** p) - q
    lo, hi = 0.01, 8.0
    if f(lo) * f(hi) > 0:
        return None
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if f(lo) * f(mid) > 0 else (lo, mid)
    return 0.5 * (lo + hi)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--log", default=None)
    a = ap.parse_args()
    log("audit_strongest_section4_force.py (D2 r3)")
    for p in [B6C, CFG, S2A, V2B, D2B, SUM, PH, REG]:
        log("sha256 %s %s" % (hashlib.sha256(open(p, "rb").read()).hexdigest(), p))
    b6c, s2a, v2b, d2b = rows(B6C), rows(S2A), rows(V2B), rows(D2B)
    tc, orr = tc_signed()
    reg = reg_rows()

    log("\n[U4-21] B6C-12 (CONDITIONAL_CONSTRUCTION; REVIEWED-SAME-PROVIDER)")
    grids = {r["grid"] for r in rows(CFG) if float(r["Lrho"]) >= 64 and float(r["Lz"]) == 80}
    check("grid set L_rho>=64, L_z=80 == %s" % sorted(grids), grids == set(BIND))
    for t, bound in (("a3", 1.0), ("b", 1.1), ("c", 1.9)):
        v = [(abs(float(r["value"])) * 100, r["grid"], r["R0"]) for r in b6c if r["test"] == t and r["grid"] in BIND and r["R0"] in R0S]
        mx = max(v)
        log("  B6c %s: n=%d max %.5f%% at %s R0=%s, bound %.1f%%" % (t, len(v), mx[0], mx[1], mx[2], bound))
        check("B6c %s max <= %.1f%%" % (t, bound), len(v) == 12 and mx[0] <= bound)
    att = [r for r in b6c if r["test"] == "a1"]
    check("attraction (a1 row pass_=True)", len(att) == 1 and att[0]["pass_"] == "True")
    ex = [(r["grid"], r["R0"], r["value"]) for r in v2b if r["section"] == "Q1-cell" and r["status"] == "EXCEEDED"]
    log("  counterexample search, two-centre (stage 2b) Q1 cells EXCEEDED: %s" % ex)
    scope_finding("B6C-12", reg, "the B6c values behind it were computed with the origin-centred condition, and under "
                  "the two-centre condition the 1.9%% bound has %d counterexample cells" % len(ex))

    log("\n[U4-22] B6D-04 (stage 2a, origin-centred)")
    margins = {}
    for k, bound, exp_m in (("X1", 1.0, 0.065), ("X2", 1.1, 0.011), ("X3", 1.9, 0.008)):
        cell = [r for r in s2a if r["section"] == "bound" and r["grid"] != "ALL" and r["item"] == k]
        mx = max(cell, key=lambda r: float(r["converged"]))
        agg = [r for r in s2a if r["section"] == "bound" and r["grid"] == "ALL" and r["item"] == k][0]
        log("  %s: 12-cell max %.4f%% at %s R0=%s; margin %.4f pp; status %s" % (k, float(mx["converged"]), mx["grid"], mx["R0"], bound - float(mx["converged"]), agg["value"]))
        margins[k[1]] = float(agg["margin_pp"])
        check("%s recomputed max == committed aggregate" % k, abs(float(mx["converged"]) - float(agg["converged"])) < 1e-12 and len(cell) == 12)
        check("%s max at R0=36 and margin rounds to %.3f" % (k, exp_m), mx["R0"] == "36" and round(bound - float(mx["converged"]), 3) == exp_m)
        d = [abs(tc[(g, r, k[1])] - orr[(g, r, k[1])]) for g in BIND for r in R0S]
        log("  counterexample search: exterior-condition change of %s over binding cells %.4f..%.4f pp vs margin %.4f pp" % (k, min(d), max(d), bound - float(mx["converged"])))
    dall = [abs(tc[(g, r, k)] - orr[(g, r, k)]) for g in BIND for r in R0S for k in "123"]
    log("  exterior-condition change over all 36 binding cell x quantity pairs: %.4f..%.4f pp; largest stage-2a margin %.4f pp"
        % (min(dall), max(dall), max(margins.values())))
    check("every condition change exceeds every stage-2a margin", min(dall) > max(margins.values()))
    scope_finding("B6D-04", reg, "the exterior-condition change (%.4f..%.4f pp) exceeds every stage-2a margin, so the result "
                  "does not carry over to the two-centre condition" % (min(dall), max(dall)))

    log("\n[U4-23] B6D-05 (test (a) fails converged at G_r52, R0=36)")
    f1 = [r for r in s2a if r["section"] == "F1"][0]
    log("  F1: capped %s%%, converged %s%%, status %s" % (f1["capped"], f1["converged"], f1["value"]))
    check("F1 capped 1.9932 <= 2 < converged 2.0065", round(float(f1["capped"]), 4) == 1.9932 and round(float(f1["converged"]), 4) == 2.0065 and float(f1["converged"]) > 2 >= float(f1["capped"]))
    flips = [(r["grid"], r["R0"], r["item"]) for r in s2a if r["section"] == "secondary" and r["value"] == "FLIP"]
    check("exactly one per-cell FLIP, a3 at G_r52 R0=36: %s" % flips, flips == [("G_r52", "36", "a3")])
    log("  counterexample search: two-centre X1-1 at G_r52 R0=36 = %+.4f%% (test (a) not re-scored)" % tc[("G_r52", "36", "1")])
    log("  FINDING: scope -- the failure is conditional on the origin-centred condition.")

    log("\n[U4-24] B6D-06 (tests (b), (c) fail)")
    sec = {(r["grid"], r["item"]): r for r in s2a if r["section"] == "secondary" and r["R0"] == "36"}
    vals = (100 * float(sec[("G_r52", "b")]["converged"]), 100 * float(sec[("G_r52", "c")]["converged"]), 100 * float(sec[("G_z60", "c")]["converged"]))
    log("  converged: b G_r52 %+.4f%%, c G_r52 %+.4f%%, c G_z60 %+.4f%%" % vals)
    check("rounded +2.520 / -3.8895 / -2.390", (round(vals[0], 3), round(vals[1], 4), round(vals[2], 3)) == (2.52, -3.8895, -2.39))
    check("all three |value| > 2% (fail)", all(abs(x) > 2 for x in vals))
    log("  counterexample search: two-centre X2-1 G_r52 %+.4f%%, X3-1 G_r52 %+.4f%%, X3-1 G_z60 %+.4f%%" % (tc[("G_r52", "36", "2")], tc[("G_r52", "36", "3")], tc[("G_z60", "36", "3")]))
    log("  FINDING: scope -- the failures are conditional on the origin-centred condition (not re-scored under two-centre).")

    log("\n[U4-25] stage 2b Q1")
    for k, bound in (("1", 1.0), ("2", 1.1), ("3", 1.9)):
        cells = [r for r in v2b if r["section"] == "Q1-cell" and r["item"] == "X" + k]
        ok = all(abs(float(r["value"]) - abs(tc[(r["grid"], r["R0"], k)])) < 5e-5 for r in cells)
        st = ["HOLDS" if float(r["value"]) <= bound else "EXCEEDED" for r in cells]
        check("X%s cell values == |summary.txt signed|" % k, ok and len(cells) == 12)
        check("X%s statuses recomputed == committed" % k, st == [r["status"] for r in cells])
        agg = [r for r in v2b if r["section"] == "Q1" and r["item"] == "X" + k][0]
        verdict = "BOUND-FAILS" if "EXCEEDED" in st else "BOUND-HOLDS"
        check("X%s verdict %s, max %.4f" % (k, verdict, max(float(r["value"]) for r in cells)),
              verdict == agg["status"] and abs(max(float(r["value"]) for r in cells) - float(agg["value"])) < 1e-12)
        for r in cells:
            if r["status"] == "EXCEEDED":
                log("  EXCEEDED %s R0=%s %s%% (excess %.4f pp)" % (r["grid"], r["R0"], r["value"], float(r["value"]) - bound))

    log("  scope search (post hoc, not a verdict; U4-15): X3-1 at R0=24 under h-refinement, two-centre")
    x = [tc[(g, "24", "3")] for g in ("G_h32", "G_ref", "G_h16")]
    p = posthoc_order(*x)
    rich = x[2] + (x[2] - x[1]) / ((0.25 / 0.16) ** round(p, 2) - 1)
    log("  h=0.32,0.25,0.16: %+.4f -> %+.4f -> %+.4f %%; observed order p=%.3f; p-Richardson %+.4f %%" % (x[0], x[1], x[2], p, rich))
    check("monotone rise under h-refinement", x[0] < x[1] < x[2])
    ph = open(PH, encoding="utf-8").read()
    m = re.search(r"two-centre R0=24 X3: .*\| p=([0-9.]+) \| Rich\(p=[0-9.]+\) ([+\-][0-9.]+)", ph)
    check("p and Richardson match posthoc.txt within rounding of 4-d.p. inputs (p=%s, Rich %s)" % (m.group(1), m.group(2)),
          abs(p - float(m.group(1))) < 0.01 and abs(rich - float(m.group(2))) < 2e-4)  # inputs are 4-d.p. summary values
    log("  FINDING: the X3 excess at R0=24 grows under h-refinement (Richardson value above 1.9%), so it is not a "
        "coarse-grid artefact; the algebraic error stays unbounded (B6D-11).")

    log("\n[U4-26] stage 2b Q3")
    mk = margins  # read above from the stage-2a bound/ALL rows, col margin_pp (not hard-coded)
    thr = {r["item"][1]: float(r["threshold"]) for r in v2b if r["section"] == "Q3"}
    check("Q3 thresholds in verdict.csv == stage-2a margin_pp to 4 d.p. %s" % sorted(thr.items()),
          all(abs(thr[k] - mk[k]) <= 5e-5 for k in "123"))
    q3 = [r for r in v2b if r["section"] == "Q3-cell"]
    s2cell = {(r["grid"], r["R0"], r["item"][1]): float(r["converged"]) for r in s2a if r["section"] == "cell" and re.match(r"X\d-1_pct", r["item"])}
    ok = all(abs(abs(tc[(r["grid"], r["R0"], r["item"][1])] - s2cell[(r["grid"], r["R0"], r["item"][1])]) - float(r["value"])) < 1e-4 for r in q3)
    check("Delta recomputed from stage-2a converged and stage-2b signed values (tol 1e-4)", ok and len(q3) == 36)
    sens = sum(1 for r in q3 if float(r["value"]) > mk[r["item"][1]])
    check("SENSITIVE count %d of 36" % sens, sens == 36 == sum(1 for r in q3 if r["status"] == "SENSITIVE"))
    log("  min Delta %.4f pp, max Delta %.4f pp" % (min(float(r["value"]) for r in q3), max(float(r["value"]) for r in q3)))

    log("\n[U4-27] stage 2b Q2")
    def span(vals):
        return max(vals) - min(vals)
    n_red = 0
    for r in d2b:
        k = r["quantity"][1]
        R0 = r["R0"]
        if r["direction"] == "rho":
            so = span([s2cell[(g, R0, k)] for g in ("G_r52", "G_ref", "G_r80")])
            st = span([tc[(g, R0, k)] for g in ("G_r52", "G_ref", "G_r80")])
        else:
            so = abs(s2cell[("G_ref", R0, k)] - s2cell[("G_z60", R0, k)])
            st = abs(tc[("G_ref", R0, k)] - tc[("G_z60", R0, k)])
        ratio = st / so
        cls = "REDUCED" if ratio <= 0.5 and so - st >= 0.02 else ("INCREASED" if ratio >= 1.5 and st - so >= 0.02 else "UNCHANGED")
        good = abs(so - float(r["S_origin_pp"])) < 1e-4 and abs(st - float(r["S_twocentre_pp"])) < 2e-4 and cls == r["class"] and abs(ratio - float(r["ratio"])) < 6e-3
        check("%s %s R0=%s S_or %.4f S_tc %.4f ratio %.3f %s" % (r["quantity"], r["direction"], R0, so, st, ratio, cls), good)
        if r["in_verdict"] == "1" and cls == "REDUCED":
            n_red += 1
    q2 = [r for r in v2b if r["section"] == "Q2"][0]
    check("B3 verdict: %d of 12 REDUCED -> %s" % (n_red, q2["status"]), n_red == 12 and q2["status"] == "B3 SUPPORTED")
    rv = [float(r["ratio"]) for r in d2b if r["in_verdict"] == "1"]
    log("  in-verdict ratio range %.3f..%.3f; scope: reduced, not removed" % (min(rv), max(rv)))

    log("\nRESULT: %s (%d mismatches)" % ("ALL MATCH" if not BAD else "MISMATCH", len(BAD)))
    out = "\n".join(OUT) + "\n"
    sys.stdout.write(out)
    if a.log:
        open(a.log, "w", encoding="utf-8").write(out)
    return 1 if BAD else 0


if __name__ == "__main__":
    sys.exit(main())
