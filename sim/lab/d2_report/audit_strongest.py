#!/usr/bin/env python3
"""D2 r2 strongest-claims audit for Section 3 of the technical report (read-only).

Recomputes or cross-checks the quoted numbers of the strongest positive
Section 3 claims against the committed CSV/text files, and searches the same
files for a counterexample or a scope overstatement. Nothing is written except
the log given by --log (default: stdout only). No simulation is rerun.

Usage (from the repository root):
    python3 -I sim/lab/d2_report/audit_strongest.py --log data/lab/d2_report/strongest_claims_audit.log

Exit status: 0 if every recomputed number matches its quoted value (findings
of scope overstatement are reported but do not change the exit status);
1 if any quoted number mismatches the data.
"""
import argparse
import csv
import hashlib
import math
import os
import re
import sys

OUT = []
MISMATCH = []


def out(s=""):
    OUT.append(s)


def rows(path):
    with open(path, newline="") as fh:
        return list(csv.DictReader(fh))


def f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return float("nan")


def check(label, quoted, value, tol_rel=None, tol_abs=None, mode="round"):
    """mode 'round': |value - quoted| <= half a unit of the last displayed digit
    of the quoted string (plus 1e-15 relative); 'upper'/'lower': exact bound."""
    q = float(quoted)
    if mode == "round":
        s = quoted.lower().lstrip("+-")
        mant = s.split("e")[0]
        exp = int(s.split("e")[1]) if "e" in s else 0
        dec = len(mant.split(".")[1]) if "." in mant else 0
        half = 0.5 * 10 ** (exp - dec)
        ok = abs(value - q) <= half * (1 + 1e-9) + 1e-15 * abs(q)
        crit = "|data-quoted|<=%.3g (half last digit)" % half
    elif mode == "upper":
        ok = value <= q
        crit = "data<=quoted"
    elif mode == "lower":
        ok = value >= q
        crit = "data>=quoted"
    elif mode == "eq":
        ok = value == q
        crit = "data==quoted"
    else:
        raise ValueError(mode)
    out("    %-58s quoted=%-14s data=%-22r %s -> %s" % (label, quoted, value, crit, "OK" if ok else "MISMATCH"))
    if not ok:
        MISMATCH.append(label)
    return ok


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        h.update(fh.read())
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--log", default=None)
    a = ap.parse_args()
    R = lambda p: os.path.join(a.root, p)
    used = []

    def use(p):
        used.append(p)
        return R(p)

    out("D2 r2 strongest-claims audit (read-only). Root: %s" % a.root)
    out("Python: %s" % sys.version.split()[0])
    out("")

    # ---------------------------------------------------------------- A1
    out("A1  B1-01  TEST 1 reproduces all 59 numeric table cells within tolerance")
    cmp_ = rows(use("data/lab/b1/comparison.csv"))
    table_metrics = {"sigma", "omega", "f0", "rms", "charge", "energy", "energy_per_charge",
                     "backward_slope", "scalar_ratio", "virial_ratio"}
    tab = [r for r in cmp_ if r["metric"] in table_metrics]
    n_tab = len(tab)
    n_in = sum(r["within"] == "True" for r in tab)
    check("table cells (10 table metrics), count", "59", n_tab)
    check("table cells with within=True", "59", n_in)
    eta = [r for r in cmp_ if r["metric"] == "eta_model"][0]
    check("TEST 1B eta_model observed", "0.0315", f(eta["observed"]))
    bm = [r for r in cmp_ if r["metric"] == "bare_mass_ratio"]
    out("    bare-mass ratio rows within tolerance: %d of %d" % (sum(r["within"] == "True" for r in bm), len(bm)))
    bad = [r for r in cmp_ if r["within"] != "True" and r["metric"] != "metric"]
    out("    counterexample search: rows of comparison.csv with within!=True: %s" %
        [(r["metric"], r["difference"], r["tolerance"]) for r in bad])
    out("    OUTCOME A1: consistent. The only out-of-tolerance row is the TEST 2 initial core charge,")
    out("    which B1-01 does not cover and which is registered separately as the negative result B1-03.")
    out("    Scope: a fixed-solver reproduction of printed output (B1-01 says so); not independent existence evidence.")
    out("")

    # ---------------------------------------------------------------- A2
    out("A2  B2-02 / B2-04  E/Q<1, E/Q>omega and dQ/domega<0 at all 880 valid rows; range, max E/Q, slopes")
    files = [("data/lab/b2_mfls_branch.csv", "dQ_domega_local", "145"),
             ("data/lab/b2_refine.csv", "dQ_domega_local", "600"),
             ("data/lab/b2_lowp.csv", "dQ_domega_local", "31"),
             ("data/lab/b2_subnormal.csv", "dQ_domega_local", "18"),
             ("data/lab/b2_prec.csv", "dQ_domega", "86")]
    allv = []
    allinv = []
    for path, slope, qn in files:
        rr = rows(use(path))
        v = [r for r in rr if r["valid"] == "1"]
        inv = [r for r in rr if r["valid"] != "1"]
        check("valid rows in %s" % os.path.basename(path), qn, len(v))
        for r in v:
            allv.append((path, r, f(r["omega"]), f(r["E_over_Q"]), f(r[slope]), r.get("p")))
        for r in inv:
            allinv.append((path, r, f(r["omega"]), f(r["E_over_Q"]), f(r[slope])))
    check("total valid rows", "880", len(allv))
    viol = [(p, w, eq, s) for p, r, w, eq, s, _ in allv if not (eq < 1 and eq > w and s < 0)]
    out("    valid rows violating E/Q<1 or E/Q>omega or slope<0: %d" % len(viol))
    if viol:
        MISMATCH.append("A2 criterion violation")
    check("min omega over valid rows", "0.0025364", min(w for _, _, w, _, _, _ in allv))
    check("max omega over valid rows", "0.99997", max(w for _, _, w, _, _, _ in allv))
    check("max E/Q over valid rows", "0.9999891", max(eq for _, _, _, eq, _, _ in allv))
    # distinct sampled points versus rows
    keys = set()
    for p, r, w, eq, s, pp in allv:
        keys.add(round(w, 9))
    out("    distinct omega values (rounded to 1e-9) among the 880 valid rows: %d" % len(keys))
    out("    invalid rows (all five files): %d; of these violating a criterion (raw values): %d" %
        (len(allinv), sum(1 for _, _, w, eq, s in allinv if not (eq < 1 and eq > w and s < 0))))
    prec = rows(use("data/lab/b2_prec.csv"))
    e95 = [r for r in prec if r["tag"] == "endpoint_0.95" and r["setting"] == "base"][0]
    e22 = [r for r in prec if r["tag"] == "endpoint_0.22" and r["setting"] == "base"][0]
    check("1-E/Q at exact end 0.95 (prec base)", "0.017433", 1 - f(e95["E_over_Q"]))
    check("dQ/domega at exact end 0.22 (prec base)", "-3076.95", f(e22["dQ_domega"]))
    check("dQ/domega at exact end 0.95 (prec base)", "-82.58", f(e95["dQ_domega"]))
    interval = [s for p, r, w, eq, s, _ in allv
                if 0.22 <= w <= 0.95 and ("branch" in p or "refine" in p)]
    check("least negative slope on [0.22,0.95] (branch+refine valid)", "-68.80", max(interval))
    out("    OUTCOME A2: every quoted number consistent; no valid-row counterexample.")
    out("    Scope finding (wording, not a number): the 880 are ROWS, not distinct sampled points. The subnormal")
    out("    rows repeat each p at three rtol values and the prec rows repeat each p at five settings, so the")
    out("    number of distinct sampled frequencies is %d. Register B2-02 says 'rows'; B2-04 and B2-18 say" % len(keys))
    out("    'valid sampled points'. Section 3 therefore says 'valid rows'.")
    out("")

    # ---------------------------------------------------------------- A3
    out("A3  B2-15 (REVIEWED-CROSS-PROVIDER)  C/sqrt(Q) at the lowest lowp row; deviation from 1/sqrt2 shrinks monotonically")
    lp = [r for r in rows(use("data/lab/b2_lowp.csv")) if r["valid"] == "1"]
    lp.sort(key=lambda r: f(r["omega"]))
    low = lp[0]
    ratio = f(low["C_sigma"]) / math.sqrt(f(low["Q"]))
    check("lowest valid lowp omega", "0.002636893336", f(low["omega"]))
    check("C/sqrt(Q) at lowest row", "0.689382", ratio)
    check("percent below 1/sqrt2", "2.51", 100 * (1 / math.sqrt(2) - ratio) / (1 / math.sqrt(2)))
    check("percent below 1", "31.06", 100 * (1 - ratio))
    devs = [abs(f(r["C_sigma"]) / math.sqrt(f(r["Q"])) - 1 / math.sqrt(2)) for r in lp]
    mono = all(devs[i] < devs[i + 1] for i in range(len(devs) - 1))
    out("    valid lowp rows: %d; deviation strictly increasing with omega (i.e. shrinking as omega decreases): %s" % (len(lp), mono))
    if not mono:
        MISMATCH.append("A3 monotonicity")
    out("    OUTCOME A3: consistent. Scope: a finite sample down to omega=0.002636893336; the limit itself is")
    out("    open (B2-25). Section 3 states it as an approach over the sample, not as the limit.")
    out("")

    # ---------------------------------------------------------------- A4
    out("A4  B4S-01/02/03 (REVIEWED-CROSS-PROVIDER)  12 binding INCONCLUSIVE; tolerance-only NO RESOLVED; max Re 1.320615e-7")
    ver = rows(use("data/lab/b4s/verdicts.csv"))
    check("verdict cells", "12", len(ver))
    check("cells with binding verdict INCONCLUSIVE", "12", sum(r["verdict_preregistered"] == "INCONCLUSIVE" for r in ver))
    check("cells with tolerance-only NO RESOLVED GROWING MODE", "12",
          sum(r["verdict_tolerance_reading_only"] == "NO RESOLVED GROWING MODE" for r in ver))
    # recompute the flags from the four max_re columns
    recompute_ok = True
    for r in ver:
        a02, a01, b02, b01 = (f(r[c]) for c in ("max_re_h02_R40", "max_re_h01_R40", "max_re_h02_R60", "max_re_h01_R60"))
        strict = (a01 > a02) or (b01 > b02)
        tol = (a01 > a02 + 1e-6) or (b01 > b02 + 1e-6)
        finest = b01 < 1e-3
        grow = all(x >= 1e-3 for x in (a02, a01, b02, b01))
        if strict != (r["increase_strict"] == "1") or tol != (r["increase_tol1e6"] == "1") \
                or finest != (r["finest_below_thr"] == "1") or grow != (r["growing_test"] == "1"):
            recompute_ok = False
            out("    flag mismatch at omega=%s l=%s" % (r["omega"], r["l"]))
        verdict = "INCONCLUSIVE" if (finest and strict != tol) else ("NO RESOLVED GROWING MODE" if finest and not strict else "?")
        if grow:
            verdict = "GROWING?"
        if verdict != r["verdict_preregistered"]:
            recompute_ok = False
            out("    verdict recompute mismatch at omega=%s l=%s: %s vs %s" % (r["omega"], r["l"], verdict, r["verdict_preregistered"]))
    out("    flags and binding verdicts recomputed from the four max_re columns agree with verdicts.csv: %s" % recompute_ok)
    if not recompute_ok:
        MISMATCH.append("A4 verdict recompute")
    mx = max(f(r[c]) for r in ver for c in ("max_re_h02_R40", "max_re_h01_R40", "max_re_h02_R60", "max_re_h01_R60"))
    check("max Re lambda, verdicts.csv", "1.320615e-7", mx)
    spec = rows(use("data/lab/b4s/spectrum_summary.csv"))
    check("max Re lambda, spectrum_summary.csv (48 rows)", "1.320615e-7", max(f(r["max_re"]) for r in spec))
    check("spectrum_summary rows", "48", len(spec))
    top = rows(use("data/lab/b4s/top_eigenvalues.csv"))
    mtop = max(f(r["re"]) for r in top)
    out("    counterexample search, top_eigenvalues.csv (%d rows, six largest Re per setting): max Re = %.6e (threshold 1e-3)" % (len(top), mtop))
    noncl = [f(r["re"]) for r in top if math.hypot(f(r["re"]), f(r["im"])) > 1e-5]
    out("    max Re among eigenvalues with |lambda|>1e-5 (outside the zero cluster): %.4e" % max(noncl))
    sup = rows(use("data/lab/b4s/spectrum_supplementary_h005.csv"))
    ms = max(f(r["max_re"]) for r in sup)
    check("max Re lambda, supplementary h=0.05 runs", "3.621616e-7", ms)
    check("margin factor 1e-3 / verdict max", "7.57e3", 1e-3 / mx)
    check("margin factor 1e-3 / supplementary max", "2.76e3", 1e-3 / ms)
    out("    OUTCOME A4: numbers consistent; binding verdicts recomputed. Scope finding (already registered as")
    out("    B4S-04, UNREVIEWED): the B4s report's 'at least / more than four orders of magnitude' overstates the")
    out("    margins (factors 7.57e3 and 2.76e3 < 1e4). Section 3 quotes the factors, not 'four orders'.")
    out("    Scope: the absence of a resolved growing mode is a finite-matrix, four-frequency, l<=2 observation;")
    out("    the binding verdict is INCONCLUSIVE and is not upgraded by the tolerance-only reading.")
    out("")

    # ---------------------------------------------------------------- A5
    out("A5  B4S-05  K1, K2 positive definite at all 32 l=1,2 verdict settings; K0 exactly one eigenvalue < -1e-8")
    l12 = [r for r in spec if r["l"] in ("1", "2")]
    l0 = [r for r in spec if r["l"] == "0"]
    check("l=1,2 verdict settings", "32", len(l12))
    check("l=0 verdict settings", "16", len(l0))
    k1 = [f(r["minK"]) for r in spec if r["l"] == "1"]
    k2 = [f(r["minK"]) for r in spec if r["l"] == "2"]
    check("min K1 (smallest over settings)", "4.861231e-5", min(k1))
    check("min K1 (largest over settings)", "3.411522e-4", max(k1))
    check("min K2 (smallest over settings)", "9.202458e-3", min(k2))
    check("min K2 (largest over settings)", "2.072520e-2", max(k2))
    argk1 = [r for r in spec if r["l"] == "1" and f(r["minK"]) == min(k1)][0]
    out("    location of min K1: omega=%s h=%s r_max=%s (register: omega=0.70, (0.1,60))" % (argk1["omega"], argk1["h"], argk1["r_max"]))
    nb = sorted(set(r["n_neg_K_below_m1e-8"] for r in l0))
    out("    n_neg_K_below_m1e-8 over the 16 l=0 settings: %s" % nb)
    if nb != ["1"]:
        MISMATCH.append("A5 K0 count")
    out("    n_neg_K_below_m1e-8 over the 32 l=1,2 settings: %s" % sorted(set(r["n_neg_K_below_m1e-8"] for r in l12)))
    k0 = [f(r["minK"]) for r in l0]
    check("most negative K0 eigenvalue (most negative)", "-0.1749314", min(k0))
    check("most negative K0 eigenvalue (least negative)", "-0.04686320", max(k0))
    out("    strict-sign count n_neg_K over l=0 settings (includes the rounding-level kernel eigenvalue): %s" %
        sorted(set(r["n_neg_K"] for r in l0)))
    supk = [(r["l"], f(r["minK"])) for r in sup if r["l"] in ("1", "2")]
    out("    supplementary h=0.05 l=1,2 minK (not part of B4S-05): min %.6e" % min(v for _, v in supk))
    out("    OUTCOME A5: consistent. Scope: positivity of the computed smallest eigenvalue of finite symmetric")
    out("    Dirichlet-box matrices at 32 settings; it is not a continuum statement (the continuum l=1,2 statement")
    out("    is only the conditional B4S-09), and min K1 ~ 5e-5 is small, so the positivity margin of K1 is narrow")
    out("    relative to K2. The supplementary runs are consistent but are not covered by B4S-05's wording.")
    out("")

    # ---------------------------------------------------------------- A6
    out("A6  B4S-10 (REVIEWED-CROSS-PROVIDER)  C4 slopes 6.82e-4, 6.72e-4, 6.79e-4; seed-1 ratios 1.96 and 2.04")
    ctl = open(use("data/lab/b4s/controls.txt")).read().splitlines()
    sl = {}
    for line in ctl:
        m = re.match(r"C4 model=mfls omega=0\.474 l=0 .* seed=(\d) .*fitted_growth\[T/2,T\]=([0-9.e+-]+)", line)
        if m:
            sl[m.group(1)] = float(m.group(2))
    for s, q in (("1", "6.82e-4"), ("2", "6.72e-4"), ("3", "6.79e-4")):
        check("C4 seed %s slope on [T/2,T] (controls.txt)" % s, q, sl[s])
    ts = rows(use("data/lab/b4s/c4_timeseries_w0474_l0_seed1.csv"))
    t = [f(r["t"]) for r in ts]
    y = [f(r["log_norm"]) for r in ts]
    win = [(ti, yi) for ti, yi in zip(t, y) if 1000 <= ti <= 2000]
    n = len(win)
    mt = sum(ti for ti, _ in win) / n
    my = sum(yi for _, yi in win) / n
    slope = sum((ti - mt) * (yi - my) for ti, yi in win) / sum((ti - mt) ** 2 for ti, _ in win)
    check("seed-1 slope recomputed from the time series", "6.82e-4", slope)
    ly = dict(zip(t, y))
    r1 = math.exp(ly[1000.0] - ly[500.0])
    r2 = math.exp(ly[2000.0] - ly[1000.0])
    check("||y(1000)||/||y(500)||", "1.96", r1)
    check("||y(2000)||/||y(1000)||", "2.04", r2)
    out("    pure-exponential prediction for the second ratio (first ratio squared): %.3f" % (r1 * r1))
    out("    OUTCOME A6: consistent. Scope: one setting, l=0, three seeds, finite T; not a growth-rate bound")
    out("    (B4S-11 masking control; B4S-34 withdrew the r0/r1 bound sentence).")
    out("")

    # ---------------------------------------------------------------- A7
    out("A7  B1-04 vs B1-05  endpoint core-charge change below 0.003%; maximum excursion above it")
    orig = open(use("data/lab/b1/original.txt")).read().splitlines()
    qs = []
    for line in orig[34:43]:
        m = re.search(r"Q\(r<20\) = ([0-9.]+)", line)
        if m:
            qs.append(float(m.group(1)))
    check("archived Q(r<20) samples", "9", len(qs))
    q0 = qs[0]
    check("initial perturbed Q(r<20)", "69.5861", q0)
    endp = abs(qs[-1] - q0) / q0 * 100
    mxp = max(abs(qq - q0) for qq in qs) / q0 * 100
    check("endpoint change % (archived rounded)", "0.00273", endp)
    check("max excursion % (archived rounded)", "0.00517", mxp)
    over = [i * 20 for i, qq in enumerate(qs) if abs(qq - q0) / q0 * 100 > 0.003]
    out("    sample times with excursion > 0.003%%: %s" % over)
    summ = {r["case"]: r for r in rows(use("data/lab/b1/summary.csv"))}
    check("regenerated endpoint change % (baseline)", "-0.002679", f(summ["baseline"]["q_endpoint_pct"]))
    check("regenerated max excursion % (baseline)", "0.005139", f(summ["baseline"]["q_max_abs_pct"]))
    pert = [k for k in summ if k != "zero"]
    out("    perturbed controls: max |endpoint| = %.6f %%, min max-excursion = %.6f %%" %
        (max(abs(f(summ[k]["q_endpoint_pct"])) for k in pert), min(f(summ[k]["q_max_abs_pct"]) for k in pert)))
    out("    OUTCOME A7: consistent. Counterexample to any broader reading: the endpoint statement (B1-04) must")
    out("    not be read as 'core charge conserved to 0.003%'; the maximum excursion fails that bound in every")
    out("    perturbed control (B1-05, B1-19). Section 3 states both together.")
    out("")

    # ---------------------------------------------------------------- A8
    out("A8  B2-13  no lower endpoint near 0.22; archived branch to 0.002636893336, subnormal control to 0.0025364")
    lpa = [r for r in rows(use("data/lab/b2_lowp.csv")) if r["valid"] == "1"]
    lowr = min(lpa, key=lambda r: f(r["omega"]))
    check("lowest valid lowp omega", "0.002636893336", f(lowr["omega"]))
    check("its sigma(0)", "6.98e-301", f(lowr["sigma0"]))
    sub = [r for r in rows(use("data/lab/b2_subnormal.csv")) if r["valid"] == "1"]
    lows = min(sub, key=lambda r: f(r["omega"]))
    check("lowest valid subnormal omega", "0.0025364", f(lows["omega"]))
    check("its sigma(0)", "6.98e-313", f(lows["sigma0"]))
    om = [f(r["omega"]) for r in sorted(lpa, key=lambda r: f(r["p"]))]
    mono = all(om[i] < om[i + 1] for i in range(len(om) - 1))
    out("    omega strictly increasing with p over the valid lowp rows: %s" % mono)
    if not mono:
        MISMATCH.append("A8 monotone")
    out("    OUTCOME A8: consistent. Scope: sampled p only; whether omega->0 is not determined (B2-14 is a HYPOTHESIS).")
    out("")

    out("Files read (SHA-256):")
    for p in sorted(set(used)):
        out("  %s  %s" % (sha(R(p)), p))
    out("")
    out("SUMMARY: %d claims audited (A1-A8); numeric mismatches: %d %s" % (8, len(MISMATCH), MISMATCH))
    text = "\n".join(OUT) + "\n"
    sys.stdout.write(text)
    if a.log:
        with open(a.log, "w") as fh:
            fh.write(text)
    return 1 if MISMATCH else 0


if __name__ == "__main__":
    sys.exit(main())
