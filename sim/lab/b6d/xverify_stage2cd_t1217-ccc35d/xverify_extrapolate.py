#!/usr/bin/env python3
"""Independent W1 re-implementation of the frozen B6d stage-2c/2d extrapolation rules.

Written strictly from PREREG_STAGE2.md §6, PREREG_STAGE2C.md §7, and PREREG_STAGE2D.md §2/§6.
Does not import, execute, or copy any stage-2a/2b/2c/2d driver.
Runnable with: python3 -I sim/lab/b6d/xverify_stage2cd_t1217-ccc35d/xverify_extrapolate.py
"""

import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
STAGE2C_DIR = ROOT / "data/lab/b6d/stage2c"
STAGE2D_DIR = ROOT / "data/lab/b6d/stage2d"
OUT_DIR = ROOT / "data/lab/b6d/xverify_stage2cd_t1217-ccc35d"

PI = math.pi
S_LIST = [1.0, 1.25, 1.5]
H_LIST = [0.25, 0.20, 0.16]
GRID_NAME = {
    (1.0, 0.25): "S100_H25",
    (1.0, 0.20): "S100_H20",
    (1.0, 0.16): "S100_H16",
    (1.25, 0.25): "S125_H25",
    (1.25, 0.20): "S125_H20",
    (1.25, 0.16): "S125_H16",
    (1.5, 0.25): "S150_H25",
    (1.5, 0.20): "S150_H20",
    (1.5, 0.16): "S150_H16",
}


def tail_exact(R: float, Lr: float, C: float) -> float:
    a = 0.25 * R * R
    w0 = Lr * Lr + a
    return 0.5 * PI * (2.0 * C * C * a / (w0 * w0) - 4.0 * C * C / w0)


def compute_cell_from_ck(rows_by_key: dict, grid: str, bc: str, R0: int = 24) -> dict:
    s0 = rows_by_key[(grid, bc, "single0", 0)]
    tw_m = rows_by_key[(grid, bc, "two", R0 - 1)]
    tw_0 = rows_by_key[(grid, bc, "two", R0)]
    tw_p = rows_by_key[(grid, bc, "two", R0 + 1)]
    conv = int(
        all(int(r["converged"]) == 1 for r in (s0, tw_m, tw_0, tw_p))
    )
    iters_max = max(int(r["solver_iters"]) for r in (s0, tw_m, tw_0, tw_p))
    E1 = float(s0["E_tot"])
    Q1 = float(s0["Q_tot"])
    omega = float(s0["S1_omega"])
    C = float(s0["S1_C_1d"])

    def eq_int(row: dict, R: float) -> float:
        Et = float(row["E_tot"])
        Qt = float(row["Q_tot"])
        return (Et - 2.0 * E1) - (1.0 - C / R) * omega * (Qt - 2.0 * Q1)

    D1 = -0.5 * (eq_int(tw_p, R0 + 1.0) - eq_int(tw_m, R0 - 1.0))
    Fcorr = float(tw_0["F_ext"])
    Fraw = float(tw_0["F_raw"])
    Lr = float(tw_0["Lr"])
    FN = -(E1 * E1) / (4.0 * PI * R0 * R0)
    Fmono_trunc = tail_exact(float(R0), 0.0, C) - tail_exact(float(R0), Lr, C)
    return {
        "conv": conv,
        "iters_max": iters_max,
        "X1": Fcorr / FN,
        "X2": Fraw / Fmono_trunc,
        "X3": D1 / Fcorr,
        "Fcorr": Fcorr,
        "D1": D1,
        "FN": FN,
    }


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
        return {
            "admissible": 1,
            "x_inf": x2,
            "u": max(abs(d1), abs(d2)),
            "order": None,
            "note": "flat",
        }
    if d1 * d2 <= 0.0:
        return {
            "admissible": 0,
            "x_inf": None,
            "u": None,
            "order": None,
            "note": "non-monotone",
        }
    p = solve_order_bisect(t0, t1, t2, d1, d2)
    if p is None:
        return {
            "admissible": 0,
            "x_inf": None,
            "u": None,
            "order": None,
            "note": f"order outside ({p_min}, {p_max})",
        }
    if p < p_min or p > p_max:
        return {
            "admissible": 0,
            "x_inf": None,
            "u": None,
            "order": p,
            "note": f"order outside ({p_min}, {p_max})",
        }
    x_inf = x2 + (x2 - x1) / ((t1 / t2) ** p - 1.0)
    return {
        "admissible": 1,
        "x_inf": x_inf,
        "u": abs(x_inf - x2),
        "order": p,
        "note": "power-law",
    }


def extrapolate_grid(grid_vals: dict, u_alg: float) -> dict:
    h_steps = {}
    all_h_ok = True
    for s in S_LIST:
        xs = [grid_vals[(s, h)] for h in H_LIST]
        res = extrap_step(H_LIST, xs, 0.5, 4.0)
        h_steps[s] = res
        if not res["admissible"]:
            all_h_ok = False

    if not all_h_ok:
        vals = [grid_vals[(s, h)] for s in S_LIST for h in H_LIST]
        return {
            "h_steps": h_steps,
            "L_step": None,
            "admissible": 0,
            "x_inf": None,
            "U": None,
            "max_uh": None,
            "u_L": None,
            "fallback": grid_vals[(1.5, 0.16)],
            "span": max(vals) - min(vals),
        }

    inv_s = [1.0 / s for s in S_LIST]
    xh_vals = [h_steps[s]["x_inf"] for s in S_LIST]
    l_step = extrap_step(inv_s, xh_vals, 0.5, 6.0)
    if not l_step["admissible"]:
        vals = [grid_vals[(s, h)] for s in S_LIST for h in H_LIST]
        return {
            "h_steps": h_steps,
            "L_step": l_step,
            "admissible": 0,
            "x_inf": None,
            "U": None,
            "max_uh": max(h_steps[s]["u"] for s in S_LIST),
            "u_L": None,
            "fallback": grid_vals[(1.5, 0.16)],
            "span": max(vals) - min(vals),
        }

    max_uh = max(h_steps[s]["u"] for s in S_LIST)
    u_L = l_step["u"]
    U = max_uh + u_L + u_alg
    return {
        "h_steps": h_steps,
        "L_step": l_step,
        "admissible": 1,
        "x_inf": l_step["x_inf"],
        "U": U,
        "max_uh": max_uh,
        "u_L": u_L,
        "fallback": None,
        "span": None,
    }


def sub_verdict(res: dict, bound_pp: float = 1.9) -> str:
    if not res["admissible"]:
        return "NOT-EXTRAPOLABLE"
    v_pp = 100.0 * abs(res["x_inf"] - 1.0)
    U_pp = 100.0 * res["U"]
    if v_pp + U_pp <= bound_pp:
        return "BOUND-HOLDS-IN-LIMIT"
    if v_pp - U_pp > bound_pp:
        return "BOUND-FAILS-IN-LIMIT"
    return "UNDECIDED"


def joint_verdicts(res_tc: dict, res_or: dict, bound_pp: float = 1.9):
    sv_tc = sub_verdict(res_tc, bound_pp)
    sv_or = sub_verdict(res_or, bound_pp)
    if sv_tc == "NOT-EXTRAPOLABLE" or sv_or == "NOT-EXTRAPOLABLE":
        lim = "NOT-EXTRAPOLABLE"
        bc_v = "BC-NOT-DETERMINED"
        ratio = None
    else:
        if sv_tc == "BOUND-HOLDS-IN-LIMIT" and sv_or == "BOUND-HOLDS-IN-LIMIT":
            lim = "BOUND-HOLDS-IN-LIMIT"
        elif sv_tc == "BOUND-FAILS-IN-LIMIT" and sv_or == "BOUND-FAILS-IN-LIMIT":
            lim = "BOUND-FAILS-IN-LIMIT"
        else:
            lim = "UNDECIDED"
        diff = abs(res_tc["x_inf"] - res_or["x_inf"])
        u_sum = res_tc["U"] + res_or["U"]
        bc_v = "BC-CONSISTENT-LIMIT" if diff <= u_sum else "BC-INCONSISTENT-LIMIT"
        ratio = diff / u_sum if u_sum > 0 else float("inf")
    return sv_tc, sv_or, lim, bc_v, ratio


def load_u_alg() -> float:
    with open(STAGE2C_DIR / "tolerance.csv", newline="") as f:
        for row in csv.DictReader(f):
            if row["grid"] == "SUMMARY":
                return float(row["dX3_pp"])
    raise RuntimeError("SUMMARY u_alg not found in stage2c/tolerance.csv")


def load_ck_rows(path: Path) -> dict:
    out = {}
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            if int(row["cap"]) != 1000000:
                continue
            grid = row["id"]
            bc = row["bc"]
            kind = row["kind"]
            R = int(round(float(row["R"])))
            out[(grid, bc, kind, R)] = row
    return out


def load_stage2c_ladder() -> dict:
    out = {}
    with open(STAGE2C_DIR / "ladder.csv", newline="") as f:
        for row in csv.DictReader(f):
            if row["conv"] == "1":
                out[(row["grid"], row["bc"])] = {
                    "conv": int(row["conv"]),
                    "iters_max": int(row["iters_max"]),
                    "X1": float(row["X1"]),
                    "X2": float(row["X2"]),
                    "X3": float(row["X3"]),
                    "Fcorr": float(row["Fcorr"]),
                    "D1": float(row["D1"]),
                    "FN": float(row["FN"]),
                }
    return out


def load_committed_extrap() -> list:
    with open(STAGE2D_DIR / "extrapolation.csv", newline="") as f:
        return list(csv.DictReader(f))


def load_committed_ladder() -> dict:
    out = {}
    with open(STAGE2D_DIR / "ladder.csv", newline="") as f:
        for row in csv.DictReader(f):
            out[(row["grid"], row["bc"])] = row
    return out


def fmt_opt(val, fmt: str) -> str:
    return "" if val is None else format(val, fmt)


def check_printed_match(recomp_val, committed_str: str, fmt: str) -> tuple:
    if committed_str == "" and recomp_val is None:
        return True, 0.0, ""
    if committed_str == "" or recomp_val is None:
        return False, float("nan"), fmt_opt(recomp_val, fmt)
    r_str = format(recomp_val, fmt)
    diff = abs(recomp_val - float(committed_str))
    return (r_str == committed_str), diff, r_str


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    u_alg = load_u_alg()

    # 1. Cross-check stage2d/ladder.csv against independent Xcell recomputation from stage2d/ck_rows.csv
    #    (for the 3 new grids) and stage2c/ladder.csv (for the 6 reused grids), plus stage2c/ck_rows.csv where available.
    ck2d = load_ck_rows(STAGE2D_DIR / "ck_rows.csv")
    ck2c = load_ck_rows(STAGE2C_DIR / "ck_rows.csv")
    lad2c = load_stage2c_ladder()
    lad2d_comm = load_committed_ladder()

    cells = {}
    ladder_mismatches = 0
    print("=== Ladder cell cross-check (ck_rows / stage2c -> stage2d/ladder.csv) ===")
    for s in S_LIST:
        for h in H_LIST:
            g = GRID_NAME[(s, h)]
            for bc in ("two", "origin"):
                if g in ("S125_H16", "S150_H20", "S150_H16"):
                    c = compute_cell_from_ck(ck2d, g, bc, 24)
                    src = "stage2d_ck"
                else:
                    c = lad2c[(g, bc)]
                    src = "stage2c_ladder"
                    # Also cross-check against stage2c/ck_rows.csv if all 4 solves exist there
                    if all((g, bc, k, r) in ck2c for k, r in (("single0", 0), ("two", 23), ("two", 24), ("two", 25))):
                        c_ck = compute_cell_from_ck(ck2c, g, bc, 24)
                        for fld in ("X1", "X2", "X3"):
                            if f"{c_ck[fld]:.10f}" != f"{c[fld]:.10f}":
                                print(f"  [CK2C DIFF] {g} {bc} {fld}: ck={c_ck[fld]:.10f} vs lad2c={c[fld]:.10f}")
                                ladder_mismatches += 1
                cells[(g, bc)] = c
                comm = lad2d_comm[(g, bc)]
                for fld, fmt in [("X1", ".10f"), ("X2", ".10f"), ("X3", ".10f"), ("Fcorr", ".10e"), ("D1", ".10e"), ("FN", ".10e")]:
                    ok, _, rstr = check_printed_match(c[fld], comm[fld], fmt)
                    if not ok:
                        print(f"  [LAD2D DIFF] {g} {bc} ({src}) {fld}: recomp={rstr} comm={comm[fld]}")
                        ladder_mismatches += 1
    print(f"Ladder cross-check mismatches: {ladder_mismatches}")

    # 2. Recompute all extrapolation rows for X3, X1(descriptive), X2(descriptive)
    committed_rows = load_committed_extrap()
    committed_map = {(r["quantity"], r["bc"], r["step"]): r for r in committed_rows}

    out_rows = []
    disagreements = 0
    results_x3 = {}

    for qty_label, qty_key, ua in [
        ("X3", "X3", u_alg),
        ("X1(descriptive)", "X1", 0.0),
        ("X2(descriptive)", "X2", 0.0),
    ]:
        for bc in ("two", "origin"):
            gvals = {(s, h): cells[(GRID_NAME[(s, h)], bc)][qty_key] for s in S_LIST for h in H_LIST}
            res = extrapolate_grid(gvals, ua)
            if qty_key == "X3":
                results_x3[bc] = res

            # h-steps
            for s in S_LIST:
                s_tag = f"h@s={s:g}"
                hs = res["h_steps"][s]
                comm = committed_map[(qty_label, bc, s_tag)]
                ok_adm = (str(hs["admissible"]) == comm["admissible"])
                ok_x, dx, rx = check_printed_match(hs["x_inf"], comm["x_inf"], ".10f")
                ok_u, du, ru = check_printed_match(hs["u"], comm["u"], ".3e")
                ok_p, dp, rp = check_printed_match(hs["order"], comm["order"], ".4f")
                ok_n = (hs["note"] == comm["note"])
                match = int(ok_adm and ok_x and ok_u and ok_p and ok_n)
                if not match:
                    disagreements += 1
                out_rows.append({
                    "quantity": qty_label, "bc": bc, "step": s_tag,
                    "admissible": hs["admissible"], "x_inf": rx, "u": ru, "order": rp, "note": hs["note"],
                    "comm_admissible": comm["admissible"], "comm_x_inf": comm["x_inf"],
                    "comm_u": comm["u"], "comm_order": comm["order"], "comm_note": comm["note"],
                    "match": match,
                })

            # L-step (only if all h-steps admissible)
            if res["L_step"] is not None:
                ls = res["L_step"]
                comm = committed_map[(qty_label, bc, "L")]
                ok_adm = (str(ls["admissible"]) == comm["admissible"])
                ok_x, dx, rx = check_printed_match(ls["x_inf"], comm["x_inf"], ".10f")
                ok_u, du, ru = check_printed_match(ls["u"], comm["u"], ".3e")
                ok_q, dq, rq = check_printed_match(ls["order"], comm["order"], ".4f")
                ok_n = (ls["note"] == comm["note"])
                match = int(ok_adm and ok_x and ok_u and ok_q and ok_n)
                if not match:
                    disagreements += 1
                out_rows.append({
                    "quantity": qty_label, "bc": bc, "step": "L",
                    "admissible": ls["admissible"], "x_inf": rx, "u": ru, "order": rq, "note": ls["note"],
                    "comm_admissible": comm["admissible"], "comm_x_inf": comm["x_inf"],
                    "comm_u": comm["u"], "comm_order": comm["order"], "comm_note": comm["note"],
                    "match": match,
                })

            # RESULT row
            comm = committed_map[(qty_label, bc, "RESULT")]
            if res["admissible"]:
                note = ""
                ok_x, dx, rx = check_printed_match(res["x_inf"], comm["x_inf"], ".10f")
                ok_u, du, ru = check_printed_match(res["U"], comm["u"], ".3e")
            else:
                note = f"fallback S150_H16={res['fallback']:.10f} span={res['span']:.3e}"
                ok_x, rx = (comm["x_inf"] == ""), ""
                ok_u, ru = (comm["u"] == ""), ""
            ok_adm = (str(res["admissible"]) == comm["admissible"])
            ok_n = (note == comm["note"])
            match = int(ok_adm and ok_x and ok_u and ok_n)
            if not match:
                disagreements += 1
            out_rows.append({
                "quantity": qty_label, "bc": bc, "step": "RESULT",
                "admissible": res["admissible"], "x_inf": rx, "u": ru, "order": "", "note": note,
                "comm_admissible": comm["admissible"], "comm_x_inf": comm["x_inf"],
                "comm_u": comm["u"], "comm_order": comm["order"], "comm_note": comm["note"],
                "match": match,
            })

    # VERDICT rows
    sv_tc, sv_or, lim_v, bc_v, ratio = joint_verdicts(results_x3["two"], results_x3["origin"])
    v_lim_note = f"tc:{sv_tc} or:{sv_or}"
    comm_lim = [r for r in committed_rows if r["quantity"] == "VERDICT" and r["bc"] == "limit"][0]
    m_lim = int(lim_v == comm_lim["step"] and v_lim_note == comm_lim["note"])
    if not m_lim:
        disagreements += 1
    out_rows.append({
        "quantity": "VERDICT", "bc": "limit", "step": lim_v,
        "admissible": "", "x_inf": "", "u": "", "order": "", "note": v_lim_note,
        "comm_admissible": comm_lim["admissible"], "comm_x_inf": comm_lim["x_inf"],
        "comm_u": comm_lim["u"], "comm_order": comm_lim["order"], "comm_note": comm_lim["note"],
        "match": m_lim,
    })

    v_bc_note = f"|d|/(U_tc+U_or)={ratio:.3f}" if ratio is not None else ""
    comm_bc = [r for r in committed_rows if r["quantity"] == "VERDICT" and r["bc"] == "bc"][0]
    m_bc = int(bc_v == comm_bc["step"] and v_bc_note == comm_bc["note"])
    if not m_bc:
        disagreements += 1
    out_rows.append({
        "quantity": "VERDICT", "bc": "bc", "step": bc_v,
        "admissible": "", "x_inf": "", "u": "", "order": "", "note": v_bc_note,
        "comm_admissible": comm_bc["admissible"], "comm_x_inf": comm_bc["x_inf"],
        "comm_u": comm_bc["u"], "comm_order": comm_bc["order"], "comm_note": comm_bc["note"],
        "match": m_bc,
    })

    out_csv = OUT_DIR / "extrapolation_recomputed.csv"
    fieldnames = [
        "quantity", "bc", "step", "admissible", "x_inf", "u", "order", "note",
        "comm_admissible", "comm_x_inf", "comm_u", "comm_order", "comm_note", "match",
    ]
    with open(out_csv, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, lineterminator="\n")
        w.writeheader()
        w.writerows(out_rows)

    print(f"\n=== W1 Extrapolation Comparison ===")
    print(f"Rows compared: {len(out_rows)} (committed has {len(committed_rows)})")
    print(f"Disagreements: {disagreements}")
    for r in out_rows:
        if not r["match"]:
            print("  MISMATCH:", r)

    # 3. Print key summary metrics + post-hoc non-binding margin & order diagnostics
    r_tc = results_x3["two"]
    r_or = results_x3["origin"]
    v_tc = 100.0 * (r_tc["x_inf"] - 1.0)
    U_tc = 100.0 * r_tc["U"]
    v_or = 100.0 * (r_or["x_inf"] - 1.0)
    U_or = 100.0 * r_or["U"]
    delta_pp = 100.0 * abs(r_tc["x_inf"] - r_or["x_inf"])

    print(f"\n=== Key X3 Summary (recomputed) ===")
    print(f"tc: x_inf={r_tc['x_inf']:.10f} ({v_tc:+.6f} pp), U={U_tc:.6f} pp (max_uh={100*r_tc['max_uh']:.6f}, u_L={100*r_tc['u_L']:.6f}, u_alg={100*u_alg:.6e}) -> {sv_tc}")
    print(f"or: x_inf={r_or['x_inf']:.10f} ({v_or:+.6f} pp), U={U_or:.6f} pp (max_uh={100*r_or['max_uh']:.6f}, u_L={100*r_or['u_L']:.6f}, u_alg={100*u_alg:.6e}) -> {sv_or}")
    print(f"VERDICT X3 limit: {lim_v}")
    print(f"VERDICT BC comparison: {bc_v} (|Delta|={delta_pp:.6f} pp, U_sum={U_tc+U_or:.6f} pp, ratio={ratio:.6f})")

    # Per-grid X3^tc - X3^or check (B6D-33)
    print("\n=== Per-grid 100*(X3^tc - X3^or) pp (B6D-33) ===")
    for h in H_LIST:
        parts = []
        for s in S_LIST:
            g = GRID_NAME[(s, h)]
            d = 100.0 * (cells[(g, "two")]["X3"] - cells[(g, "origin")]["X3"])
            parts.append(f"s={s:g}:{d:+.4f}")
        print(f"  h={h:.2f}: " + "  ".join(parts))

    # Post-hoc, non-binding margin analysis
    print("\n=== POST HOC, NON-BINDING Margin Analysis (no verdict of record changed) ===")
    for name, v, U in [("tc", v_tc, U_tc), ("or", v_or, U_or)]:
        lo, hi = v - U, v + U
        # To flip UNDECIDED -> BOUND-FAILS-IN-LIMIT: need v - U > 1.9
        dU_to_fail = U - (v - 1.9)  # shrink U by > dU_to_fail (i.e. U < v - 1.9)
        dx_to_fail = (1.9 + U) - v  # raise x_inf by > dx_to_fail
        # To flip UNDECIDED -> BOUND-HOLDS-IN-LIMIT: need v + U <= 1.9 (impossible by shrinking U alone since v > 1.9)
        dx_to_hold = (v + U) - 1.9  # lower x_inf by >= dx_to_hold
        print(
            f"  {name}: interval=[{lo:.6f}, {hi:.6f}] pp; excess v-1.9={v-1.9:+.6f} pp; "
            f"to FAIL: shrink U by >{dU_to_fail:.6f} pp (to <{v-1.9:.6f} pp, i.e. -{100*dU_to_fail/U:.1f}%) "
            f"OR raise x_inf by >{dx_to_fail:.6f} pp; "
            f"to HOLD: impossible via U alone (v>1.9), requires lowering x_inf by >={dx_to_hold:.6f} pp."
        )
    print(f"  BC flip to INCONSISTENT: requires |Delta| > {U_tc+U_or:.6f} pp (factor {(U_tc+U_or)/delta_pp:.1f}x current |Delta|={delta_pp:.6f} pp).")

    # Post-hoc, non-binding fixed-order sensitivity diagnostic
    print("\n=== POST HOC, NON-BINDING Fixed-Order Sensitivity Diagnostic ===")
    for bc in ("two", "origin"):
        print(f"  bc={bc}:")
        # Fixed p=2 for h-step (Richardson from h=0.20, 0.16)
        xh_p2 = {}
        for s in S_LIST:
            x20 = cells[(GRID_NAME[(s, 0.20)], bc)]["X3"]
            x16 = cells[(GRID_NAME[(s, 0.16)], bc)]["X3"]
            xh_p2[s] = x16 + (x16 - x20) / ((0.20 / 0.16) ** 2 - 1.0)
        q_at_p2 = solve_order_bisect(1.0, 0.8, 2.0 / 3.0, xh_p2[1.0] - xh_p2[1.25], xh_p2[1.25] - xh_p2[1.5])
        print(f"    If fixed p=2: xh(1,1.25,1.5)-1 = ({100*(xh_p2[1.0]-1):.4f}, {100*(xh_p2[1.25]-1):.4f}, {100*(xh_p2[1.5]-1):.4f}) pp; implied q={q_at_p2:.4f}")
        for q_fix in (2.0, 3.0, 4.0):
            xinf_q = xh_p2[1.5] + (xh_p2[1.5] - xh_p2[1.25]) / ((0.8 / (2.0 / 3.0)) ** q_fix - 1.0)
            print(f"      fixed (p=2, q={q_fix:.0f}): x_inf-1 = {100*(xinf_q-1):.4f} pp")
        # Also fixed q using frozen-rule x_h^inf
        xh_fr = {s: results_x3[bc]["h_steps"][s]["x_inf"] for s in S_LIST}
        for q_fix in (2.0, 3.0, 4.0):
            xinf_q = xh_fr[1.5] + (xh_fr[1.5] - xh_fr[1.25]) / ((0.8 / (2.0 / 3.0)) ** q_fix - 1.0)
            print(f"      frozen h-step + fixed q={q_fix:.0f}: x_inf-1 = {100*(xinf_q-1):.4f} pp")


if __name__ == "__main__":
    main()
