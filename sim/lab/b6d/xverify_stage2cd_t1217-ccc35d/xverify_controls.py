#!/usr/bin/env python3
"""Independent W1 synthetic & negative controls (C1-C4 plus verifier controls V-N1a..V-N4)
and independent W3 continuum weighted-flux quadrature verification.

Written strictly from PREREG_STAGE2C.md §7 & §9, PREREG_XVERIFY.md §4 (W1/W3).
Does not import, execute, or copy any stage-2a/2b/2c/2d driver.
Runnable with: python3 -I sim/lab/b6d/xverify_stage2cd_t1217-ccc35d/xverify_controls.py
"""

import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
STAGE2C_DIR = ROOT / "data/lab/b6d/stage2c"
STAGE2D_DIR = ROOT / "data/lab/b6d/stage2d"
OUT_DIR = ROOT / "data/lab/b6d/xverify_stage2cd_t1217-ccc35d"

S_LIST = [1.0, 1.25, 1.5]
H_LIST = [0.25, 0.20, 0.16]


def solve_order_bisect(t0: float, t1: float, t2: float, d1: float, d2: float,
                       p_lo: float = 1e-6, p_hi: float = 8.0, iters: int = 120):
    ratio = d1 / d2

    def f(p: float) -> float:
        return (t0 ** p - t1 ** p) / (t1 ** p - t2 ** p) - ratio

    flo = f(p_lo)
    fhi = f(p_hi)
    if flo * fhi > 0.0:
        return None
    a, b = p_lo, p_hi
    for _ in range(iters):
        m = 0.5 * (a + b)
        fm = f(m)
        if fm == 0.0:
            return m
        if flo * fm <= 0.0:
            b, fhi = m, fm
        else:
            a, flo = m, fm
    return 0.5 * (a + b)


def extrap_step(t_vals, x_vals, p_min: float, p_max: float, flat_tol: float = 1e-5) -> dict:
    t0, t1, t2 = t_vals
    x0, x1, x2 = x_vals
    d1 = x0 - x1
    d2 = x1 - x2
    if abs(d1) < flat_tol and abs(d2) < flat_tol:
        return {"admissible": 1, "x_inf": x2, "u": max(abs(d1), abs(d2)), "order": None, "note": "flat"}
    if d1 * d2 <= 0.0:
        return {"admissible": 0, "x_inf": None, "u": None, "order": None, "note": "non-monotone"}
    p = solve_order_bisect(t0, t1, t2, d1, d2)
    if p is None or p < p_min or p > p_max:
        return {"admissible": 0, "x_inf": None, "u": None, "order": p, "note": f"order outside ({p_min}, {p_max})"}
    x_inf = x2 + (x2 - x1) / ((t1 / t2) ** p - 1.0)
    return {"admissible": 1, "x_inf": x_inf, "u": abs(x_inf - x2), "order": p, "note": "power-law"}


def extrapolate_grid(grid_vals: dict, u_alg: float = 0.0) -> dict:
    h_steps = {}
    for s in S_LIST:
        res = extrap_step(H_LIST, [grid_vals[(s, h)] for h in H_LIST], 0.5, 4.0)
        h_steps[s] = res
        if not res["admissible"]:
            return {"admissible": 0, "x_inf": None, "U": None, "h_steps": h_steps, "L_step": None}
    inv_s = [1.0 / s for s in S_LIST]
    l_step = extrap_step(inv_s, [h_steps[s]["x_inf"] for s in S_LIST], 0.5, 6.0)
    if not l_step["admissible"]:
        return {"admissible": 0, "x_inf": None, "U": None, "h_steps": h_steps, "L_step": l_step}
    U = max(h_steps[s]["u"] for s in S_LIST) + l_step["u"] + u_alg
    return {"admissible": 1, "x_inf": l_step["x_inf"], "U": U, "h_steps": h_steps, "L_step": l_step}


def verdicts(res_tc: dict, res_or: dict, bound_pp: float = 1.9):
    def one(r):
        if not r["admissible"]:
            return "NOT-EXTRAPOLABLE"
        v = 100.0 * abs(r["x_inf"] - 1.0)
        u = 100.0 * r["U"]
        if v + u <= bound_pp:
            return "BOUND-HOLDS-IN-LIMIT"
        if v - u > bound_pp:
            return "BOUND-FAILS-IN-LIMIT"
        return "UNDECIDED"

    s_tc, s_or = one(res_tc), one(res_or)
    if s_tc == "NOT-EXTRAPOLABLE" or s_or == "NOT-EXTRAPOLABLE":
        return "NOT-EXTRAPOLABLE", "BC-NOT-DETERMINED"
    if s_tc == "BOUND-HOLDS-IN-LIMIT" and s_or == "BOUND-HOLDS-IN-LIMIT":
        lim = "BOUND-HOLDS-IN-LIMIT"
    elif s_tc == "BOUND-FAILS-IN-LIMIT" and s_or == "BOUND-FAILS-IN-LIMIT":
        lim = "BOUND-FAILS-IN-LIMIT"
    else:
        lim = "UNDECIDED"
    bc = "BC-CONSISTENT-LIMIT" if abs(res_tc["x_inf"] - res_or["x_inf"]) <= res_tc["U"] + res_or["U"] else "BC-INCONSISTENT-LIMIT"
    return lim, bc


def synth_grid(xinf: float, a: float, b: float, p: float = 2.0, q: float = 2.0, s125_bump: float = 0.0) -> dict:
    out = {}
    for s in S_LIST:
        for h in H_LIST:
            val = xinf + a * (h ** p) + b * (s ** (-q))
            if abs(s - 1.25) < 1e-12:
                val += s125_bump
            out[(s, h)] = val
    return out


def load_stage2d_x3_shifted(shift: float):
    tc, ori = {}, {}
    with open(STAGE2D_DIR / "ladder.csv", newline="") as f:
        for row in csv.DictReader(f):
            key = (float(row["s"]), float(row["h"]))
            val = float(row["X3"]) + shift
            if row["bc"] == "two":
                tc[key] = val
            else:
                ori[key] = val
    return tc, ori


def check_flux_identity_quadrature():
    """Independent Gauss-Legendre quadrature check of W3 weighted flux identity on cylinder (64,80), R=24."""
    # Use composite 4-point Gauss-Legendre on M subintervals (exact up to deg 7 per panel)
    gl_x = [-0.8611363115940526, -0.3399810435848563, 0.3399810435848563, 0.8611363115940526]
    gl_w = [0.3478548451374538, 0.6521451548625461, 0.6521451548625461, 0.3478548451374538]
    Lr, Lz, R = 64.0, 80.0, 24.0
    zA, zB = -0.5 * R, 0.5 * R

    def phi_or(rho, z):
        return 1.0 / math.hypot(rho, z)

    def dphi_or_dr(rho, z):
        r = math.hypot(rho, z)
        return -rho / (r ** 3)

    def dphi_or_dz(rho, z):
        r = math.hypot(rho, z)
        return -z / (r ** 3)

    def phi_tc(rho, z):
        return 1.0 / math.hypot(rho, z - zA) + 1.0 / math.hypot(rho, z - zB)

    def dphi_tc_dr(rho, z):
        rA, rB = math.hypot(rho, z - zA), math.hypot(rho, z - zB)
        return -rho / (rA ** 3) - rho / (rB ** 3)

    def dphi_tc_dz(rho, z):
        rA, rB = math.hypot(rho, z - zA), math.hypot(rho, z - zB)
        return -(z - zA) / (rA ** 3) - (z - zB) / (rB ** 3)

    def field_P2(rho, z):
        r = math.hypot(rho, z)
        c = z / r
        P2 = 0.5 * (3.0 * c * c - 1.0)
        val = P2 / (r ** 3)
        # d/drho [ (3 z^2 - r^2) / (2 r^5) ] = -15 rho z^2 / (2 r^7) + 3 rho / (2 r^5)
        dr = 1.5 * rho / (r ** 5) - 7.5 * rho * z * z / (r ** 7)
        # d/dz [ (3 z^2 - r^2) / (2 r^5) ] = 2 z / r^5 - 5 z (3 z^2 - r^2) / (2 r^7) = 4.5 z / r^5 - 7.5 z^3 / r^7
        dz = 2.0 * z / (r ** 5) - 2.5 * z * (3.0 * z * z - r * r) / (r ** 7)
        return val, dr, dz

    def field_pair(rho, z):
        return phi_tc(rho, z), dphi_tc_dr(rho, z), dphi_tc_dz(rho, z)

    def field_mono(rho, z):
        return phi_or(rho, z), dphi_or_dr(rho, z), dphi_or_dz(rho, z)

    def integrate_case(bc, fld_fn, panels=200):
        U = 0.0
        W = 0.0
        # Lateral face: rho = Lr, z in [-Lz, Lz], dS = 2*pi*Lr dz, outward normal +e_rho
        dz_step = (2.0 * Lz) / panels
        for k in range(panels):
            za = -Lz + k * dz_step
            zm = za + 0.5 * dz_step
            zh = 0.5 * dz_step
            for xi, wi in zip(gl_x, gl_w):
                z = zm + zh * xi
                f, fr, fz = fld_fn(Lr, z)
                if bc == "origin":
                    Phi = phi_or(Lr, z)
                    kap = -dphi_or_dr(Lr, z) / Phi
                else:
                    Phi = phi_tc(Lr, z)
                    kap = -dphi_tc_dr(Lr, z) / Phi
                G = fr + kap * f
                dS = 2.0 * math.pi * Lr * zh * wi
                U += G * dS
                W += Phi * G * dS
        # Top and bottom faces: z = +-Lz, rho in [0, Lr], dS = 2*pi*rho drho, outward normal +-e_z
        dr_step = Lr / panels
        for sgn in (+1.0, -1.0):
            z = sgn * Lz
            for k in range(panels):
                ra = k * dr_step
                rm = ra + 0.5 * dr_step
                rh = 0.5 * dr_step
                for xi, wi in zip(gl_x, gl_w):
                    rho = rm + rh * xi
                    f, fr, fz = fld_fn(rho, z)
                    if bc == "origin":
                        Phi = phi_or(rho, z)
                        kap = -(sgn * dphi_or_dz(rho, z)) / Phi
                    else:
                        Phi = phi_tc(rho, z)
                        kap = -(sgn * dphi_tc_dz(rho, z)) / Phi
                    G = sgn * fz + kap * f
                    dS = 2.0 * math.pi * rho * rh * wi
                    U += G * dS
                    W += Phi * G * dS
        return U, W

    print("\n=== Independent W3 Gauss-Legendre Quadrature Check (200 panels x 4-pt GL per face) ===")
    for bc, name, fn in [
        ("origin", "P2/r^3", field_P2),
        ("origin", "point pair", field_pair),
        ("two", "1/r", field_mono),
        ("two", "P2/r^3", field_P2),
    ]:
        U, W = integrate_case(bc, fn, panels=200)
        print(f"  {bc:6s} | {name:10s} | U={U:+.10e} | W={W:+.3e} | |W/U|={abs(W/U):.3e}")


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    with open(STAGE2C_DIR / "tolerance.csv", newline="") as f:
        u_alg_real = next(float(r["dX3_pp"]) for r in csv.DictReader(f) if r["grid"] == "SUMMARY")

    cases = [
        # Pre-registered stage-2c/2d synthetic controls C1-C4
        ("C1", "prereg_stage2c", 1.0200, 1.0170, synth_grid(1.0200, 0.005, 0.001), synth_grid(1.0170, 0.005, 0.001), 0.0,
         "UNDECIDED", "BC-INCONSISTENT-LIMIT"),
        ("C2", "prereg_stage2c", 1.0230, 1.0230, synth_grid(1.0230, 0.005, 0.001), synth_grid(1.0230, 0.005, 0.001), 0.0,
         "BOUND-FAILS-IN-LIMIT", "BC-CONSISTENT-LIMIT"),
        ("C3", "prereg_stage2c", 1.0150, 1.0150, synth_grid(1.0150, 0.005, 0.001), synth_grid(1.0150, 0.005, 0.001), 0.0,
         "BOUND-HOLDS-IN-LIMIT", "BC-CONSISTENT-LIMIT"),
        ("C4", "prereg_stage2c", 1.0150, 1.0150, synth_grid(1.0150, 0.005, 0.001, s125_bump=5e-4), synth_grid(1.0150, 0.005, 0.001, s125_bump=5e-4), 0.0,
         "NOT-EXTRAPOLABLE", "BC-NOT-DETERMINED"),
        # Verifier-specific negative controls (PREREG_XVERIFY.md §4 W1)
        ("V-N1a", "verifier_neg_shifted_synth", 1.0210, 1.0210, synth_grid(1.0210, 0.005, 0.001), synth_grid(1.0210, 0.005, 0.001), 0.0,
         "BOUND-FAILS-IN-LIMIT", "BC-CONSISTENT-LIMIT"),
        ("V-N1b", "verifier_neg_shifted_stage2d", "", "", *load_stage2d_x3_shifted(0.0015), u_alg_real,
         "BOUND-FAILS-IN-LIMIT", "BC-CONSISTENT-LIMIT"),
        ("V-N2", "verifier_straddling", 1.0192, 1.0192, synth_grid(1.0192, 0.005, 0.001), synth_grid(1.0192, 0.005, 0.001), 0.0,
         "UNDECIDED", "BC-CONSISTENT-LIMIT"),
        ("V-N3", "verifier_flat_exception", 1.0150, 1.0150, synth_grid(1.0150, 1e-5, 1e-5), synth_grid(1.0150, 1e-5, 1e-5), 0.0,
         "BOUND-HOLDS-IN-LIMIT", "BC-CONSISTENT-LIMIT"),
        ("V-N4", "verifier_out_of_range_p5", 1.0150, 1.0150, synth_grid(1.0150, 0.5, 0.001, p=5.0), synth_grid(1.0150, 0.5, 0.001, p=5.0), 0.0,
         "NOT-EXTRAPOLABLE", "BC-NOT-DETERMINED"),
    ]

    # Compare C1-C4 with committed stage2d/control.csv
    comm_ctrl = {}
    with open(STAGE2D_DIR / "control.csv", newline="") as f:
        for r in csv.DictReader(f):
            comm_ctrl[r["case"]] = r

    rows = []
    all_pass = True
    print("=== W1 Controls (C1-C4 + Verifier Negative Controls V-N1a..V-N4) ===")
    for cid, kind, t_tc, t_or, g_tc, g_or, ua, exp_lim, exp_bc in cases:
        r_tc = extrapolate_grid(g_tc, ua)
        r_or = extrapolate_grid(g_or, ua)
        lim, bc = verdicts(r_tc, r_or)
        ok = (lim == exp_lim) and (exp_bc == "any" or bc == exp_bc)
        # For V-N3 also confirm flat exception actually triggered
        note = ""
        if cid == "V-N3":
            flat_ok = all(r_tc["h_steps"][s]["note"] == "flat" for s in S_LIST) and r_tc["L_step"]["note"] == "flat"
            ok = ok and flat_ok
            note = "flat_triggered=" + str(int(flat_ok))
        elif cid in comm_ctrl:
            c = comm_ctrl[cid]
            c_ok = (lim == c["limit_verdict"] and bc == c["bc_verdict"])
            if r_tc["admissible"]:
                c_ok = c_ok and (f"{r_tc['x_inf']:.6f}" == c["xinf_tc_est"]) and (f"{r_or['x_inf']:.6f}" == c["xinf_or_est"])
                c_ok = c_ok and (f"{100*r_tc['U']:.4f}" == c["U_tc_pp"]) and (f"{100*r_or['U']:.4f}" == c["U_or_pp"])
            ok = ok and c_ok
            note = "matches_stage2d_control=" + str(int(c_ok))
        if not ok:
            all_pass = False
        rows.append({
            "case": cid,
            "kind": kind,
            "xinf_tc_true": f"{t_tc:.4f}" if isinstance(t_tc, float) else "",
            "xinf_or_true": f"{t_or:.4f}" if isinstance(t_or, float) else "",
            "xinf_tc_est": f"{r_tc['x_inf']:.6f}" if r_tc["admissible"] else "",
            "xinf_or_est": f"{r_or['x_inf']:.6f}" if r_or["admissible"] else "",
            "U_tc_pp": f"{100*r_tc['U']:.4f}" if r_tc["admissible"] else "",
            "U_or_pp": f"{100*r_or['U']:.4f}" if r_or["admissible"] else "",
            "limit_verdict": lim,
            "expected_limit": exp_lim,
            "bc_verdict": bc,
            "expected_bc": exp_bc,
            "result": "PASS" if ok else "FAIL",
            "note": note,
        })
        print(f"  {cid:5s} ({kind:28s}): lim={lim:20s} bc={bc:21s} -> {'PASS' if ok else 'FAIL'} {note}")

    rows.append({
        "case": "SUMMARY", "kind": "", "xinf_tc_true": "", "xinf_or_true": "",
        "xinf_tc_est": "", "xinf_or_est": "", "U_tc_pp": "", "U_or_pp": "",
        "limit_verdict": "", "expected_limit": "", "bc_verdict": "", "expected_bc": "",
        "result": "PASS" if all_pass else "FAIL", "note": f"{len(cases)}/{len(cases)} controls",
    })

    out_csv = OUT_DIR / "controls.csv"
    with open(out_csv, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

    print(f"Controls SUMMARY: {'PASS' if all_pass else 'FAIL'}")
    check_flux_identity_quadrature()


if __name__ == "__main__":
    main()
