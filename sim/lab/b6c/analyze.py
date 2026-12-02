#!/usr/bin/env python3
"""B6c analysis: force vs. monopole control vs. -dE_int/dR, grid/box variation.

Standard library only.  Run from the repository root:
    python3 -I sim/lab/b6c/analyze.py
Reads  data/lab/b6c/raw/G_*.txt  (stdout of e7_two_body_param sweep)
Writes data/lab/b6c/{configs,force_table,convergence_h,verdict,timing}.csv
and prints a human-readable summary.  All definitions and thresholds follow
research/track-b/B6c-two-body-force-convergence/PLAN.md (sections 2, 5, 9).
"""
import csv
import glob
import math
import os
import sys

RAW = "data/lab/b6c/raw"
OUT = "data/lab/b6c"
GRID_IDS = ["G_ref", "G_h32", "G_h16", "G_r40", "G_r52", "G_r80", "G_z60", "G_z100"]
SCORED = ["G_ref", "G_h32", "G_h16", "G_r52", "G_r80", "G_z60", "G_z100"]  # L_rho >= 52
R0S = [20.0, 24.0, 30.0, 36.0]
R0_SCORED = [24.0, 30.0, 36.0]
DRS = [1.0, 2.0]
TOL_B = 0.02
TOL_MIN_C = 0.02
TOL_A = 0.02
# Grids removed from the matrix by a dated PLAN amendment (PLAN.md sec. 9); never silently.
DROPPED = {"G_z100": "PLAN A2 (budget; first item in pre-registered drop order)"}


def parse(path):
    S1 = None
    rows = []
    header = None
    grid_line = None
    done = False
    for line in open(path):
        line = line.rstrip("\n")
        if line.startswith("S1,"):
            v = [float(x) for x in line.split(",")[1:]]
            S1 = dict(omega=v[0], E=v[1], Q=v[2], C=v[3], Rrms=v[4])
        elif line.startswith("GRID,"):
            grid_line = line
        elif line.startswith("HEADER,"):
            header = line.split(",")[1:]
        elif line.startswith("ROW,"):
            vals = line.split(",")[1:]
            d = {}
            for k, v in zip(header, vals):
                if k in ("kind", "id"):
                    d[k] = v
                elif k in ("Nr", "Nz", "solver_iters", "solver_conv"):
                    d[k] = int(v)
                else:
                    d[k] = float(v)
            rows.append(d)
        elif line.startswith("DONE,"):
            done = True
    return S1, grid_line, rows, done


def tail(R, Lr, C):
    a = 0.25 * R * R
    w0 = Lr * Lr + a
    return 0.5 * math.pi * ((2 * C * C) * a / (w0 * w0) - (2 * C) ** 2 / w0)


def order_p(x1, x2, x3, h1=0.32, h2=0.25, h3=0.16):
    """Observed order from three unequally spaced h (PLAN sec. 5). None if undefined."""
    if x2 == x3:
        return None
    r = (x1 - x2) / (x2 - x3)
    g = lambda p: (h1 ** p - h2 ** p) / (h2 ** p - h3 ** p)
    lo, hi = 1e-6, 8.0
    if not (g(lo) < r < g(hi)):
        return None
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if g(mid) < r:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def richardson(x2, x3, p, h2=0.25, h3=0.16):
    return x3 + (x3 - x2) / ((h2 / h3) ** p - 1.0)


def fmt(x, n=6):
    if x is None:
        return "NA"
    return ("%." + str(n) + "g") % x


def main():
    os.makedirs(OUT, exist_ok=True)
    grids = {}
    S1ref = None
    incomplete = []
    for gid in GRID_IDS:
        p = os.path.join(RAW, gid + ".txt")
        if not os.path.exists(p):
            continue
        S1, gl, rows, done = parse(p)
        if S1 is None or not rows or not done:  # not started / still running / crashed: never scored
            incomplete.append(gid)
            continue
        if S1ref is None:
            S1ref = S1
        assert S1 == S1ref, "soliton differs between runs"
        grids[gid] = dict(S1=S1, grid_line=gl, rows=rows, done=done)
    if not grids:
        print("no data"); return 1
    C = S1ref["C"]; om = S1ref["omega"]

    # ---------- per-configuration table ----------
    cfg_rows = []
    G = {}
    for gid, gd in grids.items():
        rows = gd["rows"]
        s0 = [r for r in rows if r["kind"] == "single0"]
        if not s0:
            continue
        s0 = s0[0]
        two = {r["R"]: r for r in rows if r["kind"] == "two"}
        pm = {r["R"]: r for r in rows if r["kind"] == "singlepm"}
        E1, Q1 = s0["E_tot"], s0["Q_tot"]
        Lr = s0["Lr"]
        per = {}
        for R, r in sorted(two.items()):
            w_ad = (1.0 - C / R) * om
            dE = r["E_tot"] - 2 * E1
            dQ = r["Q_tot"] - 2 * Q1
            eQ = dE - w_ad * dQ
            eQpm = None
            if R in pm:
                eQpm = (r["E_tot"] - 2 * pm[R]["E_tot"]) - w_ad * (r["Q_tot"] - 2 * pm[R]["Q_tot"])
            assert abs(r["Lr"] - Lr) < 1e-12
            fmono = tail(R, 0.0, C) - tail(R, Lr, C)
            fN = -(E1 * E1) / (4 * math.pi * R * R)
            per[R] = dict(eQ=eQ, eraw=dE, eQpm=eQpm, dQ=dQ, w_ad=w_ad, Fraw=r["F_raw"], Ftail=r["F_tail"],
                          Fcorr=r["F_ext"], Fmono=fmono, FN=fN, iters=r["solver_iters"],
                          res=r["solver_res"], conv=r["solver_conv"], wall=r["wall_s"])
            cfg_rows.append(dict(grid=gid, Lrho=r["Lrho"], Lz=r["Lz_req"], h=r["h"], Nr=r["Nr"], Nz=r["Nz"],
                                 Lr=Lr, R=R, E_tot=r["E_tot"], Q_tot=r["Q_tot"], E1=E1, Q1=Q1,
                                 E_psi_kin=r["E_psi_kin"], E_psi_grad=r["E_psi_grad"],
                                 E_int_pot=r["E_int_pot"], E_sig_exact=r["E_sig_exact"], C_tot=r["C_tot"],
                                 dQ=dQ, w_ad=w_ad, E_int_Q=eQ, E_int_raw=dE, E_int_Q_pm=eQpm,
                                 E1_pm=(pm[R]["E_tot"] if R in pm else None),
                                 Q1_pm=(pm[R]["Q_tot"] if R in pm else None),
                                 F_raw=r["F_raw"], F_tail=r["F_tail"], F_corr=r["F_ext"], F_mono_trunc=fmono,
                                 F_N=fN, solver_iters=r["solver_iters"], solver_res=r["solver_res"],
                                 solver_conv=r["solver_conv"], wall_s=r["wall_s"]))
        G[gid] = dict(E1=E1, Q1=Q1, Lr=Lr, per=per, single=s0, done=gd["done"])

    with open(os.path.join(OUT, "configs.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(cfg_rows[0].keys()), lineterminator="\n")
        w.writeheader()
        for r in cfg_rows:
            w.writerow({k: (fmt(v, 12) if isinstance(v, float) else ("NA" if v is None else v)) for k, v in r.items()})

    # ---------- per grid x R0 force table ----------
    def D(per, key, R0, dR):
        a, b = per.get(R0 + dR), per.get(R0 - dR)
        if a is None or b is None or a[key] is None or b[key] is None:
            return None
        return -(a[key] - b[key]) / (2 * dR)

    FT = {}
    ft_rows = []
    for gid in GRID_IDS:
        if gid not in G:
            continue
        per = G[gid]["per"]
        for R0 in R0S:
            if R0 not in per:
                continue
            c = per[R0]
            d = {}
            for key, lab in (("eQ", "Q"), ("eraw", "raw"), ("eQpm", "Qpm")):
                d1 = D(per, key, R0, 1.0); d2 = D(per, key, R0, 2.0)
                d["D1_" + lab] = d1; d["D2_" + lab] = d2
                d["DR_" + lab] = (4 * d1 - d2) / 3 if (d1 is not None and d2 is not None) else None
            row = dict(grid=gid, R0=R0, F_raw=c["Fraw"], F_tail=c["Ftail"], F_corr=c["Fcorr"],
                       F_mono_trunc=c["Fmono"], F_N=c["FN"], E_int_Q=c["eQ"], E_int_raw=c["eraw"],
                       E_int_Q_pm=c["eQpm"])
            row.update(d)
            row["Fraw_over_Fmono"] = c["Fraw"] / c["Fmono"]
            row["Fcorr_over_FN"] = c["Fcorr"] / c["FN"]
            row["Fraw_over_FN"] = c["Fraw"] / c["FN"]
            row["Ftail_over_Fcorr"] = c["Ftail"] / c["Fcorr"]
            for k in list(d.keys()):
                row[k + "_over_FN"] = d[k] / c["FN"] if d[k] is not None else None
                row[k + "_over_Fcorr"] = d[k] / c["Fcorr"] if d[k] is not None else None
            row["D1_Q_over_Fraw"] = d["D1_Q"] / c["Fraw"] if d["D1_Q"] is not None else None
            row["EQ_over_EN"] = c["eQ"] / (-(G[gid]["E1"] ** 2) / (4 * math.pi * R0))
            FT[(gid, R0)] = row
            ft_rows.append(row)
    keys = list(ft_rows[0].keys())
    with open(os.path.join(OUT, "force_table.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys, lineterminator="\n")
        w.writeheader()
        for r in ft_rows:
            w.writerow({k: (fmt(v, 10) if isinstance(v, float) else ("NA" if v is None else v)) for k, v in r.items()})

    # ---------- h convergence ----------
    conv_rows = []
    hset = ["G_h32", "G_ref", "G_h16"]
    have_h = all(g in G for g in hset)
    if have_h:
        qty = [("F_raw", "F_raw"), ("F_corr", "F_corr"), ("E_int_Q", "E_int_Q"), ("D1_Q", "D1_Q"),
               ("Fcorr_over_FN", "Fcorr_over_FN"), ("D1_Q_over_Fcorr", "D1_Q_over_Fcorr"),
               ("Fraw_over_Fmono", "Fraw_over_Fmono"), ("D1_Q_over_FN", "D1_Q_over_FN")]
        for R0 in R0S:
            for name, k in qty:
                xs = [FT.get((g, R0), {}).get(k) for g in hset]
                if any(x is None for x in xs):
                    continue
                p = order_p(*xs)
                rp = richardson(xs[1], xs[2], p) if p is not None else None
                r2 = richardson(xs[1], xs[2], 2.0)
                conv_rows.append(dict(quantity=name, R0=R0, h032=xs[0], h025=xs[1], h016=xs[2],
                                      p_observed=p, richardson_p_obs=rp, richardson_p2=r2))
        xs = [G[g]["E1"] for g in hset]
        p = order_p(*xs)
        conv_rows.append(dict(quantity="E1_single", R0="", h032=xs[0], h025=xs[1], h016=xs[2], p_observed=p,
                              richardson_p_obs=(richardson(xs[1], xs[2], p) if p else None),
                              richardson_p2=richardson(xs[1], xs[2], 2.0)))
        with open(os.path.join(OUT, "convergence_h.csv"), "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(conv_rows[0].keys()), lineterminator="\n")
            w.writeheader()
            for r in conv_rows:
                w.writerow({k: (fmt(v, 10) if isinstance(v, float) else ("NA" if v is None else v)) for k, v in r.items()})

    # ---------- verdicts ----------
    V = []
    scored = [g for g in SCORED if g in G]
    missing = [g for g in GRID_IDS if g not in G]

    # (b)
    b_ok = True
    for g in scored:
        for R0 in R0_SCORED:
            x = FT[(g, R0)]["Fraw_over_Fmono"] - 1
            ok = abs(x) <= TOL_B
            b_ok &= ok
            V.append(dict(test="b", grid=g, R0=R0, metric="Fraw/Fmono-1", value=x, threshold=TOL_B, pass_=ok))
    if "G_r40" in G:
        for R0 in R0_SCORED:
            x = FT[("G_r40", R0)]["Fraw_over_Fmono"] - 1
            V.append(dict(test="b(G_r40,unscored)", grid="G_r40", R0=R0, metric="Fraw/Fmono-1", value=x,
                          threshold=TOL_B, pass_=abs(x) <= TOL_B))

    # (c)
    T = {}
    if have_h:
        for R0 in R0S:
            def dl(k):
                ref = FT[("G_ref", R0)][k]
                return max(abs(FT[(g, R0)][k] / ref - 1) for g in ("G_h32", "G_h16"))
            dF, dD = dl("F_corr"), dl("D1_Q")
            s = math.hypot(dF, dD)
            T[R0] = dict(dF=dF, dD=dD, s=s, T=max(TOL_MIN_C, 2 * s))
    c_ok = True; c_ok_strict = True
    for g in scored:
        for R0 in R0_SCORED:
            x = FT[(g, R0)]["D1_Q_over_Fcorr"] - 1
            thr = T[R0]["T"] if R0 in T else TOL_MIN_C
            ok = abs(x) <= thr
            c_ok &= ok; c_ok_strict &= abs(x) <= TOL_MIN_C
            V.append(dict(test="c", grid=g, R0=R0, metric="D1/Fcorr-1", value=x, threshold=thr, pass_=ok))
    if "G_r40" in G:
        for R0 in R0_SCORED:
            x = FT[("G_r40", R0)]["D1_Q_over_Fcorr"] - 1
            thr = T[R0]["T"] if R0 in T else TOL_MIN_C
            V.append(dict(test="c(G_r40,separate)", grid="G_r40", R0=R0, metric="D1/Fcorr-1", value=x,
                          threshold=thr, pass_=abs(x) <= thr))

    # (a)
    a1 = all(FT[(g, R0)]["F_corr"] < 0 and FT[(g, R0)]["D1_Q"] < 0 for g in G for R0 in R0S if (g, R0) in FT)
    V.append(dict(test="a1", grid="all", R0="all", metric="Fcorr<0 and D1<0", value=None, threshold=None, pass_=a1))
    a2 = True
    for R0 in R0_SCORED:
        fs = [FT[(g, R0)]["F_corr"] for g in scored]
        x = abs(min(fs)) / abs(max(fs)) - 1  # F<0: largest |F| over smallest |F|, minus 1
        ok = abs(x) <= TOL_A
        a2 &= ok
        V.append(dict(test="a2", grid="scored", R0=R0, metric="max|F|/min|F|-1", value=x, threshold=TOL_A, pass_=ok))
    a3 = True
    for g in scored:
        for R0 in R0_SCORED:
            x = FT[(g, R0)]["Fcorr_over_FN"] - 1
            ok = abs(x) <= TOL_A
            a3 &= ok
            V.append(dict(test="a3", grid=g, R0=R0, metric="Fcorr/FN-1", value=x, threshold=TOL_A, pass_=ok))
    if have_h:
        for R0 in R0_SCORED:
            xs = [FT[(g, R0)]["Fcorr_over_FN"] for g in hset]
            p = order_p(*xs)
            use_p = p if (p is not None and 0 < p < 8) else 2.0
            x = richardson(xs[1], xs[2], use_p) - 1
            ok = abs(x) <= TOL_A
            a3 &= ok
            V.append(dict(test="a3", grid="h-Richardson(p=%s)" % fmt(use_p, 4), R0=R0, metric="Fcorr/FN-1",
                          value=x, threshold=TOL_A, pass_=ok))
    with open(os.path.join(OUT, "verdict.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["test", "grid", "R0", "metric", "value", "threshold", "pass_"],
                           lineterminator="\n")
        w.writeheader()
        for r in V:
            w.writerow({k: (fmt(v, 6) if isinstance(v, float) else ("NA" if v is None else v)) for k, v in r.items()})

    # ---------- POST-HOC diagnostic (not pre-registered; never used in any verdict) ----------
    # Fit X(L) = a + b * L^-p through the three L_rho >= 52 grids at fixed (L_z, h) = (80, 0.25),
    # using the effective L_r = (N_r - 1) h.  Reports the implied L -> infinity limit a.
    box_rows = []
    lset = ["G_r52", "G_ref", "G_r80"]
    if all(g in G for g in lset):
        Ls = [G[g]["Lr"] for g in lset]
        for R0 in R0S:
            for k in ("D1_Q_over_Fcorr", "Fraw_over_Fmono", "Fcorr_over_FN", "D1_Q_over_FN", "DR_Q_over_Fcorr"):
                xs = [FT[(g, R0)][k] for g in lset]
                p = None
                if xs[1] != xs[2] and (xs[0] - xs[1]) / (xs[1] - xs[2]) > 0:
                    r = (xs[0] - xs[1]) / (xs[1] - xs[2])
                    gfun = lambda q: (Ls[0] ** -q - Ls[1] ** -q) / (Ls[1] ** -q - Ls[2] ** -q)
                    lo, hi = 1e-4, 12.0
                    if gfun(lo) < r < gfun(hi):
                        for _ in range(200):
                            mid = 0.5 * (lo + hi)
                            if gfun(mid) < r:
                                lo = mid
                            else:
                                hi = mid
                        p = 0.5 * (lo + hi)
                a = None
                if p is not None:
                    b = (xs[1] - xs[2]) / (Ls[1] ** -p - Ls[2] ** -p)
                    a = xs[2] - b * Ls[2] ** -p
                box_rows.append(dict(quantity=k, R0=R0, L52=xs[0], L64=xs[1], L80=xs[2], p_L=p, limit_L_inf=a))
        with open(os.path.join(OUT, "posthoc_box_extrapolation.csv"), "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(box_rows[0].keys()), lineterminator="\n")
            w.writeheader()
            for r in box_rows:
                w.writerow({k: (fmt(v, 8) if isinstance(v, float) else ("NA" if v is None else v)) for k, v in r.items()})

    # ---------- timing ----------
    trows = []
    tot = 0.0
    for p in sorted(glob.glob(os.path.join(RAW, "*.time.txt"))):
        name = os.path.basename(p)[:-9]
        real = None; ex = None
        for line in open(p):
            if line.startswith("real"):
                real = float(line.split()[1])
            if line.startswith("exit"):
                ex = int(line.split()[1])
        st = os.path.join(RAW, name + ".start.txt")
        start = open(st).read().strip() if os.path.exists(st) else "NA"
        trows.append(dict(run=name, start_utc=start, wall_s=real, exit=ex))
        tot += real or 0.0
    with open(os.path.join(OUT, "timing.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["run", "start_utc", "wall_s", "exit"], lineterminator="\n")
        w.writeheader()
        for r in trows:
            w.writerow(r)

    # ---------- summary print ----------
    print("S1: omega=%.10f E_1d=%.6f Q_1d=%.6f C_1d=%.8f R_rms=%.4f" %
          (om, S1ref["E"], S1ref["Q"], C, S1ref["Rrms"]))
    print("(4 pi C/E_1d)^2 = %.6f" % ((4 * math.pi * C / S1ref["E"]) ** 2))
    print("grids scored/present:", list(G.keys()), " missing-or-incomplete:", missing,
          " dropped by PLAN amendment:", DROPPED)
    if [g for g in missing if g not in DROPPED]:
        print("!!! VERDICTS BELOW ARE INCOMPLETE: grids without data that were not dropped by amendment:",
              [g for g in missing if g not in DROPPED])
    print("\nSolver: SOR converged flags / max final max-update per grid")
    for g in G:
        per = G[g]["per"]
        nconv = sum(per[R]["conv"] for R in per)
        print("  %-6s single0 conv=%d res=%.2e | two-body conv %d/%d, max res %.2e, iters max %d" %
              (g, G[g]["single"]["solver_conv"], G[g]["single"]["solver_res"], nconv, len(per),
               max(per[R]["res"] for R in per), max(per[R]["iters"] for R in per)))
    print("\nForce table (ratios); F in code units")
    print(" grid    R0   F_raw      F_tail     F_corr     F_mono_tr  Fraw/Fmono Fcorr/FN  D1/FN    D2/FN    DR/FN"
          "   D1/Fcorr  D1raw/Fcorr D1pm/Fcorr  E_Q/E_N")
    for (g, R0), r in FT.items():
        print(" %-6s %4.0f %+.6f %+.6f %+.6f %+.6f  %.4f    %.4f   %s  %s  %s  %s  %s  %s  %.4f" % (
            g, R0, r["F_raw"], r["F_tail"], r["F_corr"], r["F_mono_trunc"], r["Fraw_over_Fmono"],
            r["Fcorr_over_FN"], fmt(r["D1_Q_over_FN"], 5), fmt(r["D2_Q_over_FN"], 5), fmt(r["DR_Q_over_FN"], 5),
            fmt(r["D1_Q_over_Fcorr"], 5), fmt(r["D1_raw_over_Fcorr"], 5), fmt(r["D1_Qpm_over_Fcorr"], 5),
            r["EQ_over_EN"]))
    if T:
        print("\nTest (c) threshold: R0, delta_F, delta_D, s, T")
        for R0 in R0S:
            t = T[R0]
            print("  %4.0f  %.5f  %.5f  %.5f  %.5f" % (R0, t["dF"], t["dD"], t["s"], t["T"]))
    if conv_rows:
        print("\nh-convergence (0.32, 0.25, 0.16) | p_obs | Richardson(p_obs) | Richardson(p=2)")
        for r in conv_rows:
            print("  %-16s %4s  %+.7f %+.7f %+.7f | %s | %s | %s" % (
                r["quantity"], r["R0"] if r["R0"] == "" else "%.0f" % r["R0"], r["h032"], r["h025"], r["h016"],
                fmt(r["p_observed"], 4), fmt(r["richardson_p_obs"], 7), fmt(r["richardson_p2"], 7)))
    print("\nVERDICTS (pre-registered):")
    print("  (a) a1=%s a2=%s a3=%s -> %s" % (a1, a2, a3, "PASS" if (a1 and a2 and a3) else "FAIL"))
    print("  (b) %s" % ("PASS" if b_ok else "FAIL"))
    print("  (c) %s (strict-2%%: %s)" % ("PASS" if c_ok else "FAIL", "PASS" if c_ok_strict else "FAIL"))
    for r in V:
        if not r["pass_"]:
            print("    failing item:", r["test"], r["grid"], r["R0"], r["metric"], fmt(r["value"], 5),
                  "thr", fmt(r["threshold"], 4))
    if box_rows:
        print("\nPOST-HOC (not pre-registered, not used in verdicts): X(L)=a+b*L^-p over L_rho=52,64,80 (Lz=80,h=0.25)")
        for r in box_rows:
            print("  %-16s R0=%2.0f  %.5f %.5f %.5f | p_L=%s | L->inf: %s" % (
                r["quantity"], r["R0"], r["L52"], r["L64"], r["L80"], fmt(r["p_L"], 4), fmt(r["limit_L_inf"], 6)))
    print("\nTiming: total summed wall time of recorded runs = %.1f s (%.2f min)" % (tot, tot / 60))
    for r in trows:
        print("  %-22s start=%s wall=%s exit=%s" % (r["run"], r["start_utc"], r["wall_s"], r["exit"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
