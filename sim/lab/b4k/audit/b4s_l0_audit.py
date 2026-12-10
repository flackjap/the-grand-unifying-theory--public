#!/usr/bin/env python3
"""B4k -> B4s l=0 consistency audit: recompute the numerical facts the audit cites.

Read-only on committed inputs; no B4k computation is rerun. Writes
<outdir>/dual_tolerance.csv and <outdir>/audit_facts.txt.

Usage:  python3 -I sim/lab/b4k/audit/b4s_l0_audit.py [--outdir data/lab/b4k/audit]
        python3 -I sim/lab/b4k/audit/b4s_l0_audit.py --self-test   (mutation control; exit 0 iff all caught)
"""
import csv, hashlib, os, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
P = lambda *a: os.path.join(ROOT, *a)
INPUTS = ["data/lab/b4k/step2/results.csv", "data/lab/b4k/step3/results.csv",
          "data/lab/b4k/step2/bracket.csv", "data/lab/b4k/step3/bracket.csv",
          "data/lab/b4k/summary.txt", "data/lab/b4k/inertia_w0474_h02_r40.txt",
          "data/lab/b4s/spectrum_summary.csv", "data/lab/b4s/spectrum_supplementary_h005.csv",
          "data/lab/b4s/verdicts.csv"]


def rows(rel):
    with open(P(rel), newline="") as f:
        return list(csv.DictReader(f))


def key(o, h, r):
    return (round(float(o), 3), round(float(h), 3), round(float(r), 1))


def check_row(r):
    """Assert internal consistency of one step-2/3 results.csv row; return (step-1 ok, prospective ok, minK3 ok)."""
    d, tol = float(r["minK_delta"]), float(r["minK_tol"])
    step1 = d <= 1e-8                      # step-1 rule |dminK| <= 1e-8
    prosp = d <= tol                       # half printed unit + 1e-8 (recorded tol)
    # independent check of the recorded prospective tolerance from the printed stored value
    s = r["minK_stored"]
    mant, exp = s.split("e")
    ndig = len(mant.split(".")[1]) if "." in mant else 0
    tol_re = 0.5 * 10 ** (int(exp) - ndig) + 1e-8
    assert abs(tol_re - tol) <= 1e-12 * max(1.0, tol) + 1e-20, (r["omega"], tol_re, tol)
    # cross-check the recorded delta against the recorded run/stored values (delta is printed to 4 digits)
    d_re = abs(float(r["minK_run"]) - float(r["minK_stored"]))
    assert abs(d_re - d) <= 5e-4 * d_re + 1e-18, ("minK_delta", r["omega"], r["h"], r["r_max"], d_re, d)
    assert (r["step1rule_minK_ok"] == "OK") == step1, r
    d3 = float(r["minK3_delta"])
    d3_re = abs(float(r["minK3_run"]) - float(r["minK3_stored"]))
    assert abs(d3_re - d3) <= 5e-4 * d3_re + 1e-18, ("minK3_delta", r["omega"], r["h"], r["r_max"], d3_re, d3)
    ok3 = r["step1rule_minK3_ok"] == "OK"
    assert ok3 == (d3 <= 1e-8), ("minK3 step-1 flag", r)
    # exact-inertia premises used by the audit text (target n=1; projected K_VV has no negative eigenvalue)
    assert r["n_UW"] == "1" and r["nUW_minus_tau"] == "1" and r["nUW_plus_tau"] == "1", ("n_UW", r)
    assert r["nVV_minus_tau"] == "1" and r["nVV_plus_tau"] == "0", ("nVV +-tau", r)
    assert int(r["nVV_unprojected"]) == int(r["n_K0fl"]) - 1, ("nVV_unprojected", r)
    assert r["K0fl_nonsingular"] == "True" and r["S_sign"] == "-1", ("nonsingular/S", r)
    return step1, prosp, ok3


def self_test():
    """Discriminating control: each corrupted copy of a real row must be rejected by check_row."""
    base = rows("data/lab/b4k/step3/results.csv")[0]
    check_row(dict(base))
    mutations = [("minK_delta", "1.000e-09"), ("minK_tol", "1.000e-07"), ("step1rule_minK_ok", "OK"),
                 ("minK3_delta", "2.000e-08"), ("step1rule_minK3_ok", "FAIL"), ("n_UW", "2"),
                 ("nVV_plus_tau", "1"), ("nVV_unprojected", "1"), ("K0fl_nonsingular", "False"), ("S_sign", "1")]
    caught = 0
    for k, v in mutations:
        r = dict(base); r[k] = v
        try:
            check_row(r)
        except AssertionError:
            caught += 1
        else:
            print("SELF-TEST: mutation %s=%s NOT caught" % (k, v))
    print("SELF-TEST: %d/%d corrupted rows rejected" % (caught, len(mutations)))
    return 0 if caught == len(mutations) else 1


def main(argv):
    if "--self-test" in argv:
        return self_test()
    outdir = P("data/lab/b4k/audit")
    if "--outdir" in argv:
        outdir = os.path.abspath(argv[argv.index("--outdir") + 1])
    os.makedirs(outdir, exist_ok=True)
    out = []
    for rel in INPUTS:
        out.append("INPUT sha256 %s  %s" % (hashlib.sha256(open(P(rel), "rb").read()).hexdigest(), rel))

    # ---- (4) dual-tolerance table over the 12 INDEX-ZERO-PROVEN settings ----
    tab = []
    for step, rel in (("2", "data/lab/b4k/step2/results.csv"), ("3a", "data/lab/b4k/step3/results.csv")):
        for r in rows(rel):
            step1, prosp, ok3 = check_row(r)
            tab.append(dict(step=step, omega=r["omega"], h=r["h"], r_max=r["r_max"], N=r["N"],
                            verdict=r["verdict"], minK_delta=r["minK_delta"], minK_tol_prosp=r["minK_tol"],
                            holds_step1_rule=("yes" if step1 else "no"),
                            holds_prospective_rule=("yes" if prosp else "no"),
                            reading=("both" if step1 and prosp else "prospective only" if prosp else "step-1 only" if step1 else "neither"),
                            minK3_step1_rule=("OK" if ok3 else "FAIL"),
                            n_K0fl=r["n_K0fl"], rule_a=r["rule_a"], obs_type_A=r["obs_type_A"],
                            stored_type=r["stored_type"], stored_n_neg_K=r.get("stored_n_neg_K", ""),
                            minK2_run=r["minK2_run"], minK2_stored=r["minK2_stored"]))
    assert len(tab) == 12 and all(t["verdict"] == "INDEX-ZERO-PROVEN" for t in tab)
    with open(os.path.join(outdir, "dual_tolerance.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(tab[0].keys()), lineterminator="\n")
        w.writeheader(); w.writerows(tab)
    from collections import Counter
    c = Counter(t["reading"] for t in tab)
    out.append("DUAL-TOLERANCE 12 INDEX-ZERO-PROVEN settings: both=%d prospective-only=%d step1-only=%d neither=%d"
               % (c["both"], c["prospective only"], c["step-1 only"], c["neither"]))
    out.append("DUAL-TOLERANCE both: " + "; ".join("(%s,%s,%s)" % (t["omega"], t["h"], t["r_max"]) for t in tab if t["reading"] == "both"))
    out.append("DUAL-TOLERANCE minK3 step-1 rule FAIL count: %d" % sum(t["minK3_step1_rule"] == "FAIL" for t in tab))
    certified = {key(t["omega"], t["h"], t["r_max"]) for t in tab}
    step1_setting = key(0.474, 0.2, 40)  # UNCERTIFIED (summary.txt VERDICT line)
    assert "VERDICT (pre-registered, binding, this setting only): UNCERTIFIED" in open(P("data/lab/b4k/summary.txt")).read()

    # ---- l=0 verdict settings of B4s and their B4k coverage ----
    ss = [r for r in rows("data/lab/b4s/spectrum_summary.csv") if r["l"] == "0"]
    assert len(ss) == 16
    untested = [key(r["omega"], r["h"], r["r_max"]) for r in ss
                if key(r["omega"], r["h"], r["r_max"]) not in certified and key(r["omega"], r["h"], r["r_max"]) != step1_setting]
    out.append("COVERAGE l=0 verdict settings=16 INDEX-ZERO-PROVEN=%d UNCERTIFIED=1 %s untested=%d %s"
               % (len(certified), step1_setting, len(untested), untested))
    out.append("ARCHIVED n_neg_K_below_m1e-8 values over 16 l=0 settings: %s ; strict n_neg_K values: %s"
               % (sorted(Counter(r["n_neg_K_below_m1e-8"] for r in ss).items()), sorted(Counter(r["n_neg_K"] for r in ss).items())))
    mins = [float(r["minK"]) for r in ss]
    out.append("ARCHIVED l=0 minK range [%s, %s]" % (min(mins), max(mins)))
    m2 = [(float(r["minK2"]), r["omega"], r["h"], r["r_max"]) for r in ss if r["n_neg_K"] == "2"]
    out.append("ARCHIVED l=0 minK2 over the %d settings with strict n_neg_K=2: range [%.4g, %.4g] (min at %s, max at %s)"
               % (len(m2), min(m2)[0], max(m2)[0], min(m2)[1:], max(m2)[1:]))

    # ---- (5) rule (a) failures vs exact real brackets ----
    b3 = rows("data/lab/b4k/step3/bracket.csv"); b2 = rows("data/lab/b4k/step2/bracket.csv")
    real_br = {key(b["omega"], 0.1, b["r_max"]) for b in b3 if b["kind"] == "real" and b["certified"] == "True"}
    real_br |= {key(b["omega"], 0.2, b["r_max"]) for b in b2 if b["kind"] == "real" and b["certified"] == "True"}
    br_rows = [(0.2, b) for b in b2 if b["kind"] == "real" and b["certified"] == "True"] + \
              [(0.1, b) for b in b3 if b["kind"] == "real" and b["certified"] == "True"]
    for hh, b in br_rows:
        out.append("REAL BRACKET (%s,%s,%s): lambda* in [%s, %s]" % (b["omega"], hh, b["r_max"], b["lam_lo"], b["lam_hi"]))
    out.append("REAL BRACKETS count=%d overall [min lam_lo, max lam_hi] = [%s, %s] (step2/bracket.csv, step3/bracket.csv)"
               % (len(br_rows), min((b for _, b in br_rows), key=lambda b: float(b["lam_lo"]))["lam_lo"],
                  max((b for _, b in br_rows), key=lambda b: float(b["lam_hi"]))["lam_hi"]))
    fails = [key(t["omega"], t["h"], t["r_max"]) for t in tab if t["rule_a"] == "FAIL"]
    out.append("RULE(a) FAIL settings: %s" % fails)
    out.append("RULE(a) FAIL with exact real bracket (dgeev split type error established): %s"
               % [f for f in fails if f in real_br])
    out.append("RULE(a) FAIL without exact bracket (cause not attributed): %s" % [f for f in fails if f not in real_br])
    odd = [key(t["omega"], t["h"], t["r_max"]) for t in tab if t["n_K0fl"] == "1"]
    out.append("ODD n(K0fl) exports (>=1 positive real eigenvalue by parity; exactly one by T0 count=1): %d" % len(odd))
    # dsyev sign on the export itself (same matrix, no identity premise): run minK2 sign vs exact n(K_VV)
    ndis = 0
    for t in tab:
        nvv = int(t["n_K0fl"]) - 1  # n(K_UW)=1 at all 12 (asserted above from results.csv n_UW)
        run_neg = float(t["minK2_run"]) < 0
        if run_neg != (nvv == 1):
            ndis += 1
            out.append("DSYEV near-kernel sign on the EXPORT disagrees with exact inertia at (%s,%s,%s): run minK2=%s, exact n(K_VV)=%d"
                       % (t["omega"], t["h"], t["r_max"], t["minK2_run"], nvv))
    # 13th export: the step-1 setting (0.474,0.2,40), from data/lab/b4k/inertia_w0474_h02_r40.txt
    s1 = open(P("data/lab/b4k/inertia_w0474_h02_r40.txt")).read().splitlines()
    vv = [l for l in s1 if l.startswith("INERTIA K_VV        (exact LDL^T)")]
    uw = [l for l in s1 if l.startswith("INERTIA K_UW        (exact LDL^T)")]
    run = [l for l in s1 if l.startswith("INFO this run:")]
    assert len(vv) == 1 and len(uw) == 1 and len(run) == 1
    nvv1 = int(vv[0].split("n_neg=")[1].split()[0]); nuw1 = int(uw[0].split("n_neg=")[1].split()[0])
    mk2 = float(run[0].split("minK2=")[1].split()[0])
    # eigenvalues below -tau = n(K_UW + tau I) + n(K_VV + tau I) must be 1 (as at the other 12 exports)
    up = [l for l in s1 if l.startswith("INERTIA K_UW +tau I") or l.startswith("INERTIA K_VV +tau I")]
    assert len(up) == 2 and sum(int(l.split("n_neg=")[1].split()[0]) for l in up) == 1, up
    agree1 = (mk2 < 0) == (nvv1 == 1)
    if not agree1:
        ndis += 1
    out.append("DSYEV near-kernel sign on the step-1 EXPORT (0.474,0.2,40): run minK2=%.10g, exact n(K_UW)=%d n(K_VV)=%d -> %s"
               % (mk2, nuw1, nvv1, "agrees" if agree1 else "DISAGREES"))
    out.append("DSYEV near-kernel sign disagreements over all 13 exports: %d" % ndis)
    for t in tab:
        a, b = float(t["minK2_run"]), float(t["minK2_stored"])
        same7 = ("%.6e" % a) == ("%.6e" % b)
        out.append("ARCHIVE-vs-EXPORT minK2 (%s,%s,%s): run %.6e stored %.6e -> %s"
                   % (t["omega"], t["h"], t["r_max"], a, b, "equal to 7 printed digits" if same7 else "DIFFERENT"))

    # ---- B4S-03/04 maxima and B4S-14 refinement differences (R3, R4) ----
    allr = rows("data/lab/b4s/spectrum_summary.csv")
    m = max(allr, key=lambda r: float(r["max_re"]))
    out.append("B4S-03 max_re over 48 = %s at omega=%s l=%s h=%s r_max=%s im_at_max_re=%s zero1_abs=%s zero2_abs=%s B4k-covered=%s"
               % (m["max_re"], m["omega"], m["l"], m["h"], m["r_max"], m["im_at_max_re"], m["zero1_abs"], m["zero2_abs"],
                  key(m["omega"], m["h"], m["r_max"]) in certified))
    sup = rows("data/lab/b4s/spectrum_supplementary_h005.csv")
    ms = max(sup, key=lambda r: float(r["max_re"]))
    z1, z2, mr = float(ms["zero1_abs"]), float(ms["zero2_abs"]), float(ms["max_re"])
    out.append("B4S-04 supp max_re=%s im_at_max_re=%s zero1_abs=%s zero2_abs=%s n=%d ; rel|max-z1|=%.3e rel|max-z2|=%.3e (audit tolerance 1e-6 relative)"
               % (ms["max_re"], ms["im_at_max_re"], ms["zero1_abs"], ms["zero2_abs"], len(sup), abs(mr - z1) / mr, abs(mr - z2) / mr))
    out.append("B4S-04 margins 1e-3/max: verdict %.4g supplementary %.4g" % (1e-3 / float(m["max_re"]), 1e-3 / mr))
    v = rows("data/lab/b4s/verdicts.csv")
    incs = []
    for r in v:
        for R in ("R40", "R60"):
            incs.append((float(r["max_re_h01_" + R]) - float(r["max_re_h02_" + R]), r["omega"], r["l"], R))
    big = max(incs)
    out.append("B4S-14 largest strict increase h0.2->h0.1 = %.13e at omega=%s l=%s %s ; vs tolerance 1e-6: %s ; vs GROWING 1e-3: %s"
               % (big[0], big[1], big[2], big[3], big[0] < 1e-6, float(m["max_re"]) < 1e-3))
    out.append("B4S-14 positive strict increases: %d of %d (omega,l,R) pairs" % (sum(i[0] > 0 for i in incs), len(incs)))
    with open(os.path.join(outdir, "audit_facts.txt"), "w") as f:
        f.write("\n".join(out) + "\n")
    print("\n".join(out))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
