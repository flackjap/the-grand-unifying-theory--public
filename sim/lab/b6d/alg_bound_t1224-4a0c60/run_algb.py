#!/usr/bin/env python3
"""B6d algebraic-error certificate, stage 1 (task t1224-4a0c60): combine algb outputs into bounds and receipts.

Usage (repository root):  python3 -I sim/lab/b6d/alg_bound_t1224-4a0c60/run_algb.py RAW_DIR
RAW_DIR holds P1_R23.txt, P1_R24.txt, P1_R25.txt (+ .time) written by the algb tool (see README.md).
Writes data/lab/b6d/alg_bound-t1224-4a0c60/{repro.csv,premise_checks.csv,controls.csv,bounds.csv}.
Standard library only. No solver is run here.
"""
import csv, math, os, sys

OUT = "data/lab/b6d/alg_bound-t1224-4a0c60"
LADDER = "data/lab/b6d/stage2b/ladder.csv"
TOL = "data/lab/b6d/stage2c/tolerance.csv"
U = 2.0 ** -53


def write_csv(name, rows):
    """LF line endings regardless of platform (revision 1, review finding F2)."""
    with open(os.path.join(OUT, name), "w", newline="") as fh:
        csv.writer(fh, lineterminator="\n").writerows(rows)


def parse(path):
    d = {}
    with open(path) as fh:
        lines = fh.read().splitlines()
    for line in lines:
        parts = line.strip().split(",")
        key = parts[0]
        if key in ("DWR", "ADJOINT"):
            key = key + ":" + parts[1]; parts = parts[1:]
        kv = {}
        for p in parts[1:]:
            if "=" in p:
                a, b = p.split("=", 1); kv[a] = b
            else:
                kv["value"] = p
        d[key] = kv
    return d


def main(raw):
    with open(LADDER, newline="") as fh:
        rows = list(csv.DictReader(fh))
    com = {float(r["R"]): r for r in rows if r["bc"] == "two" and r["id"] == "G_ref" and r["kind"] == "two"
           and int(r["cap"]) == 1000000}
    s0 = [r for r in rows if r["bc"] == "two" and r["id"] == "G_ref" and r["kind"] == "single0"
          and int(r["cap"]) == 1000000][0]
    om, C = float(s0["S1_omega"]), float(s0["S1_C_1d"])
    E1, Q1 = float(s0["E_tot"]), float(s0["Q_tot"])
    P = {R: parse(os.path.join(raw, "P1_R%d.txt" % R)) for R in (23, 24, 25)}
    os.makedirs(OUT, exist_ok=True)

    # ---------------- reproduction
    rep = [["R", "field", "committed", "regenerated", "match"]]
    allok = True
    for R in (23, 24, 25):
        c, g = com[float(R)], P[R]["REPRO"]
        for f, cf in (("E_tot", "E_tot"), ("F_ext", "F_ext"), ("F_raw", "F_raw"), ("n", "n"),
                      ("max_update", "max_update"), ("res_max", "res_max")):
            ok = c[cf] == g[f]; allok &= ok
            rep.append([R, f, c[cf], g[f], int(ok)])
    def X3(src):
        def EQ(R):
            return (src[R][0] - 2 * E1) - (1.0 - C / R) * om * (src[R][1] - 2 * Q1)
        D1 = -(EQ(25) - EQ(23)) / 2.0
        return D1 / src[24][2], D1, src[24][2]
    src_c = {R: (float(com[float(R)]["E_tot"]), float(com[float(R)]["Q_tot"]), float(com[float(R)]["F_ext"])) for R in (23, 24, 25)}
    src_g = {R: (float(P[R]["REPRO"]["E_tot"]), float(com[float(R)]["Q_tot"]), float(P[R]["REPRO"]["F_ext"])) for R in (23, 24, 25)}
    x3c, D, F = X3(src_c); x3g = X3(src_g)[0]
    with open(TOL, newline="") as fh:
        tolrows = list(csv.DictReader(fh))
    tol = [r for r in tolrows if r["grid"] == "G_ref" and r["bc"] == "two" and r["R0"] == "24"][0]
    ok = ("%.10f" % x3g) == tol["X3_1e-11"]; allok &= ok
    rep.append(["24(X3)", "X3_1e-11", tol["X3_1e-11"], "%.10f" % x3g, int(ok)])
    write_csv("repro.csv", rep)

    # ---------------- premises
    pre = [["R", "check", "value", "requirement", "pass"]]
    prem_ok = True
    for R in (23, 24, 25):
        p, bE, bN = P[R]["PREMISE"], P[R]["BARRIER_E"], P[R]["BARRIER_NORM"]
        checks = [("rows_assigned(unset)", p["unset_rows"], "==0", int(p["unset_rows"]) == 0),
                  ("Z-matrix: positive off-diagonals", p["offdiag_positive"], "==0", int(p["offdiag_positive"]) == 0),
                  ("diagonal <= 0 count", p["diag_nonpositive"], "==0", int(p["diag_nonpositive"]) == 0),
                  ("min computed row sum (informative; not a premise)", p["min_rowsum"], "none", True),
                  ("barrier v: min slack (Av - round - rbar)", bE["slack_min"], ">0", float(bE["slack_min"]) > 0),
                  ("barrier v: min v", bE["v_min"], ">0", float(bE["v_min"]) > 0),
                  ("norm barrier w: min(Aw)-round", bN["min_Aw"], ">0", float(bN["min_Aw"]) > 0),
                  ("||A^-1||_inf upper bound max(w)/min(Aw)", bN["normA_inv_UB"], "reported", True),
                  ("||A^-1||_inf lower bound", bN["normA_inv_LB"], "reported", True)]
        for name, val, req, ps in checks:
            prem_ok &= ps; pre.append([R, name, val, req, int(ps)])
    write_csv("premise_checks.csv", pre)

    # ---------------- controls (i)-(iii) per R
    con = [["R", "control", "detail", "pass"]]
    ctl_ok = True
    for R in (23, 24, 25):
        a = P[R]["ASSEMBLY"]
        ps = float(a["absdiff"]) <= float(a["allow"]); ctl_ok &= ps
        con.append([R, "(i) assembly", "solver res_max=%s tool=%s |diff|=%s allow=%s boundary_res_max=%s" %
                    (a["res_max_solver"], a["res_max_tool"], a["absdiff"], a["allow"], a["boundary_res_max"]), int(ps)])
        with open(os.path.join(raw, "P1_R%d.txt" % R)) as fh:
            rawlines = fh.read().splitlines()
        for line in rawlines:
            if line.startswith("MMS,"):
                kv = dict(x.split("=", 1) for x in line.strip().split(",")[1:])
                ps = kv["pass"] == "1"; ctl_ok &= ps
                con.append([R, "(ii) manufactured case %s" % kv["case"], line.strip()[4:], int(ps)])
            if line.startswith("MMS_DWR,"):   # revision 1 (F4): direct test of the DWR functional bound
                kv = dict(x.split("=", 1) for x in line.strip().split(",")[1:])
                ps = kv["pass"] == "1"; ctl_ok &= ps
                con.append([R, "(ii-DWR) manufactured case %s %s: |dJ-eta|<=rho+errJ" % (kv["case"], kv["J"]),
                            line.strip()[8:], int(ps)])
                if kv["NEG_sign_flip_discriminating"] == "1":   # only decidable when |eta| > rho + errJ
                    ps = kv["NEG_sign_flip_rejected"] == "1"; ctl_ok &= ps
                    con.append([R, "(iii-DWR) sign-flipped eta rejected, case %s %s" % (kv["case"], kv["J"]),
                                "discriminating=1 rejected=%s" % kv["NEG_sign_flip_rejected"], int(ps)])
        sr = P[R]["SIGMA_RANGE"]
        con.append([R, "sigma_hat range (informative; E_tot evaluation-rounding note)",
                    "min=%s max=%s in_0_1=%s" % (sr["min"], sr["max"], sr["in_0_1"]), int(sr["in_0_1"] == "1")])
        for nk in ("NEG_a_shifted_barrier", "NEG_b_understated_norm", "NEG_c_half_barrier"):
            kv = P[R][nk]; ps = kv["rejected"] == "1"; ctl_ok &= ps
            con.append([R, "(iii) " + nk, ";".join("%s=%s" % t for t in kv.items()), int(ps)])

    # ---------------- bound propagation (PREREG sec. 3.5)
    eE = {R: float(P[R]["DWR:E_tot"]["eta"]) for R in (23, 25)}
    rE = {R: float(P[R]["DWR:E_tot"]["rho"]) for R in (23, 25)}
    eF, rF = float(P[24]["DWR:F_ext"]["eta"]), float(P[24]["DWR:F_ext"]["rho"])
    etaD = -(eE[25] - eE[23]) / 2.0
    rhoD = (rE[25] + rE[23]) / 2.0 * (1 + 4 * U) + 4 * U * (abs(eE[25]) + abs(eE[23]))
    Dc, Fc = D - etaD, F - eF
    corners = [((Dc + a) / (Fc + b)) for a in (-rhoD, rhoD) for b in (-rF, rF)]
    certified_box = (Fc + rF) * (Fc - rF) > 0
    B3 = 100.0 * max(abs(x3c - c) for c in corners) * (1 + 1e-12)  # tiny relative safety for float evaluation of the ratio
    lo, hi = 100 * (min(corners) - 1), 100 * (max(corners) - 1)
    margin = 0.0015
    proxy = abs(float(tol["dX3_pp"]))
    ps = B3 >= proxy; ctl_ok &= ps
    con.append([24, "(iv) proxy consistency", "B3=%.6e pp >= |dX3| stage2c=%.3e pp" % (B3, proxy), int(ps)])
    write_csv("controls.csv", con)
    if not (allok and prem_ok and certified_box):
        verdict = "NOT-CERTIFIED"
    else:
        verdict = "BOUND-BELOW-MARGIN" if B3 < margin else "BOUND-EXCEEDS-MARGIN"
    # crude (no-adjoint) bound for comparison: |dD| <= (crude23+crude25)/2, |dF| <= crude24
    cD = (float(P[23]["DWR:E_tot"]["crude_bound"]) + float(P[25]["DWR:E_tot"]["crude_bound"])) / 2
    cF = float(P[24]["DWR:F_ext"]["crude_bound"])
    crude = 100 * (abs(D) * cF + abs(F) * cD) / (abs(F) * (abs(F) - cF))
    b = [["cell", "quantity", "committed_value_pct", "threshold_pct", "margin_pp", "margin_source", "B_pp", "verdict",
          "eta_D", "rho_D", "eta_F", "rho_F", "enclosure_X3m1_pct_lo", "enclosure_X3m1_pct_hi", "crude_maxnorm_B_pp",
          "controls_all_pass"]]
    b.append(["P1 G_ref R0=24 bc=two", "100|X3-1|", "%.4f" % (100 * abs(x3c - 1)), "1.9", "0.0015",
              "stage2b/verdict.csv Q1-cell,X3,G_ref,24; stage2c/tolerance.csv", "%.6e" % B3, verdict,
              "%.6e" % etaD, "%.6e" % rhoD, "%.6e" % eF, "%.6e" % rF, "%.7f" % lo, "%.7f" % hi, "%.4e" % crude, int(ctl_ok)])
    for cid, q, val, thr, m, srcf in (("S1 G_h16 R0=24 bc=two", "100|X3-1|", "1.9263", "1.9", "0.0263", "stage2b/verdict.csv"),
                                       ("S2 G_h32 R0=36 bc=origin", "100(X2-1)", "1.0891861", "1.1", "0.0108", "stage2/verdict.csv"),
                                       ("S3 G_h32 R0=36 bc=origin", "100|X3-1|", "1.8918307", "1.9", "0.0082", "stage2/verdict.csv"),
                                       ("S4 G_r52 R0=36 bc=origin", "100(X1-1)", "2.00649", "2", "0.0065", "stage2/verdict.csv")):
        b.append([cid, q, val, thr, m, srcf, "", "NOT-RUN (operational: runtime gate, PREREG sec. 7)"] + [""] * 7 + [""])
    write_csv("bounds.csv", b)
    print("repro_all_match=%d premises_ok=%d controls_ok=%d box_ok=%d" % (allok, prem_ok, ctl_ok, certified_box))
    print("X3(committed)=%.12f D=%.15e F=%.15e" % (x3c, D, F))
    print("etaD=%.6e rhoD=%.6e etaF=%.6e rhoF=%.6e" % (etaD, rhoD, eF, rF))
    print("B3=%.6e pp margin=%.4f pp verdict=%s ; enclosure X3-1 in [%.7f, %.7f] %% ; crude max-norm B3=%.4e pp"
          % (B3, margin, verdict, lo, hi, crude))


if __name__ == "__main__":
    main(sys.argv[1])
