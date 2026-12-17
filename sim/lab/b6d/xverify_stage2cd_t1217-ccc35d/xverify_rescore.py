#!/usr/bin/env python3
"""Independent W2 re-scoring of B6c tests (a1), (a2), (a3), (a), (b), (c), (c@2%) and F1 cell
under both origin-centred (stage 2a) and two-centre (stage 2b) conditions.

Written strictly from B6c/PLAN.md §2/§5/A1, PREREG_STAGE2.md §6, and PREREG_STAGE2C.md §8.
Does not import, execute, or copy any stage-2a/2b/2c/2d driver.
Runnable with: python3 -I sim/lab/b6d/xverify_stage2cd_t1217-ccc35d/xverify_rescore.py
"""

import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
STAGE2A_LADDER = ROOT / "data/lab/b6d/stage2/ladder.csv"
STAGE2B_LADDER = ROOT / "data/lab/b6d/stage2b/ladder.csv"
STAGE2C_RESCORE = ROOT / "data/lab/b6d/stage2c/rescore.csv"
OUT_DIR = ROOT / "data/lab/b6d/xverify_stage2cd_t1217-ccc35d"

PI = math.pi
GRIDS = ["G_h16", "G_h32", "G_r52", "G_r80", "G_ref", "G_z60"]
R0_LIST = [24, 30, 36]


def tail_exact(R: float, Lr: float, C: float) -> float:
    a = 0.25 * R * R
    w0 = Lr * Lr + a
    return 0.5 * PI * (2.0 * C * C * a / (w0 * w0) - 4.0 * C * C / w0)


def solve_order_bisect(t0: float, t1: float, t2: float, d1: float, d2: float,
                       p_lo: float = 1e-6, p_hi: float = 8.0, iters: int = 120):
    if d1 * d2 <= 0.0:
        return None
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


def load_final_rows(path: Path) -> dict:
    rows = {}
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            if int(r["cap"]) != 1000000:
                continue
            g = r["id"]
            kind = r["kind"]
            R = int(round(float(r["R"])))
            rows[(g, kind, R)] = r
    return rows


def compute_cells(raw_rows: dict) -> dict:
    cells = {}
    for g in GRIDS:
        s0 = raw_rows[(g, "single0", 0)]
        E1 = float(s0["E_tot"])
        Q1 = float(s0["Q_tot"])
        omega = float(s0["S1_omega"])
        C = float(s0["S1_C_1d"])
        for R0 in R0_LIST:
            tm = raw_rows[(g, "two", R0 - 1)]
            t0 = raw_rows[(g, "two", R0)]
            tp = raw_rows[(g, "two", R0 + 1)]
            conv = all(int(r["converged"]) == 1 for r in (s0, tm, t0, tp))

            def eq(r, R):
                return (float(r["E_tot"]) - 2.0 * E1) - (1.0 - C / R) * omega * (float(r["Q_tot"]) - 2.0 * Q1)

            D1 = -0.5 * (eq(tp, R0 + 1.0) - eq(tm, R0 - 1.0))
            Fcorr = float(t0["F_ext"])
            Fraw = float(t0["F_raw"])
            Lr = float(t0["Lr"])
            FN = -(E1 * E1) / (4.0 * PI * R0 * R0)
            Fmono = tail_exact(float(R0), 0.0, C) - tail_exact(float(R0), Lr, C)
            cells[(g, R0)] = {
                "conv": conv,
                "Fcorr": Fcorr,
                "Fraw": Fraw,
                "FN": FN,
                "D1": D1,
                "X1": Fcorr / FN,
                "X2": Fraw / Fmono,
                "X3": D1 / Fcorr,
            }
    return cells


def score_condition(bc: str, cells: dict):
    out = []
    verdict_flags = {}

    # (a1) Fcorr < 0 and D1 < 0
    a1_all = True
    for g in GRIDS:
        for R0 in R0_LIST:
            c = cells[(g, R0)]
            p = int(c["conv"] and c["Fcorr"] < 0.0 and c["D1"] < 0.0)
            a1_all = a1_all and bool(p)
            out.append((bc, "a1", g, str(R0), str(p), f"{c['Fcorr']:.6e}", "0"))
    verdict_flags["a1"] = "PASS" if a1_all else "FAIL"

    # (a2) magnitude spread across the 6 grids at each R0
    a2_all = True
    for R0 in R0_LIST:
        mags = [abs(cells[(g, R0)]["Fcorr"]) for g in GRIDS]
        spread = max(mags) / min(mags) - 1.0
        p = int(all(cells[(g, R0)]["conv"] for g in GRIDS) and spread <= 0.02)
        a2_all = a2_all and bool(p)
        out.append((bc, "a2r", "set", str(R0), str(p), f"{spread:.6e}", "0.02"))
    verdict_flags["a2"] = "PASS" if a2_all else "FAIL"

    # (a3) |X1-1| <= 0.02 per cell + h-Richardson ratio on (G_h32, G_ref, G_h16)
    a3_all = True
    for g in GRIDS:
        for R0 in R0_LIST:
            c = cells[(g, R0)]
            dev = c["X1"] - 1.0
            p = int(c["conv"] and abs(dev) <= 0.02)
            a3_all = a3_all and bool(p)
            out.append((bc, "a3", g, str(R0), str(p), f"{dev:.6e}", "0.02"))
    h_rich_orders = {}
    for R0 in R0_LIST:
        x32 = cells[("G_h32", R0)]["X1"]
        x25 = cells[("G_ref", R0)]["X1"]
        x16 = cells[("G_h16", R0)]["X1"]
        p_obs = solve_order_bisect(0.32, 0.25, 0.16, x32 - x25, x25 - x16)
        p_use = p_obs if (p_obs is not None and 0.0 < p_obs < 8.0) else 2.0
        h_rich_orders[R0] = p_use
        x_rich = x16 + (x16 - x25) / ((0.25 / 0.16) ** p_use - 1.0)
        dev = x_rich - 1.0
        p = int(all(cells[(g, R0)]["conv"] for g in ("G_h32", "G_ref", "G_h16")) and abs(dev) <= 0.02)
        a3_all = a3_all and bool(p)
        out.append((bc, "a3R", "h-Rich", str(R0), str(p), f"{dev:.6e}", "0.02"))
    verdict_flags["a3"] = "PASS" if a3_all else "FAIL"
    verdict_flags["a"] = "PASS" if (a1_all and a2_all and a3_all) else "FAIL"

    # (b) |X2-1| <= 0.02
    b_all = True
    for g in GRIDS:
        for R0 in R0_LIST:
            c = cells[(g, R0)]
            dev = c["X2"] - 1.0
            p = int(c["conv"] and abs(dev) <= 0.02)
            b_all = b_all and bool(p)
            out.append((bc, "b", g, str(R0), str(p), f"{dev:.6e}", "0.02"))
    verdict_flags["b"] = "PASS" if b_all else "FAIL"

    # (c) and (c2) strict 2%
    T_map = {}
    s_map = {}
    for R0 in R0_LIST:
        Fref = cells[("G_ref", R0)]["Fcorr"]
        Dref = cells[("G_ref", R0)]["D1"]
        dF = max(abs(cells[(g, R0)]["Fcorr"] / Fref - 1.0) for g in ("G_h32", "G_h16"))
        dD = max(abs(cells[(g, R0)]["D1"] / Dref - 1.0) for g in ("G_h32", "G_h16"))
        s_val = math.hypot(dF, dD)
        s_map[R0] = s_val
        T_map[R0] = max(0.02, 2.0 * s_val)

    c_all = True
    for g in GRIDS:
        for R0 in R0_LIST:
            c = cells[(g, R0)]
            dev = c["X3"] - 1.0
            T = T_map[R0]
            p = int(c["conv"] and abs(dev) <= T)
            c_all = c_all and bool(p)
            out.append((bc, "c", g, str(R0), str(p), f"{dev:.6e}", f"{T:g}"))
    verdict_flags["c"] = "PASS" if c_all else "FAIL"

    c2_all = True
    for g in GRIDS:
        for R0 in R0_LIST:
            c = cells[(g, R0)]
            dev = c["X3"] - 1.0
            p = int(c["conv"] and abs(dev) <= 0.02)
            c2_all = c2_all and bool(p)
            out.append((bc, "c2", g, str(R0), str(p), f"{dev:.6e}", "0.02"))
    verdict_flags["c2"] = "PASS" if c2_all else "FAIL"

    for R0 in R0_LIST:
        out.append((bc, "T(R0)", f"s={s_map[R0]:.6e}", str(R0), "", f"{T_map[R0]:.6e}", ""))

    # F1 cell: (a3) at G_r52, R0=36
    f1_dev = cells[("G_r52", 36)]["X1"] - 1.0
    verdict_flags["F1"] = "PASS" if (cells[("G_r52", 36)]["conv"] and abs(f1_dev) <= 0.02) else "FAIL"
    return out, verdict_flags, h_rich_orders, f1_dev


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    raw_or = load_final_rows(STAGE2A_LADDER)
    raw_tc = load_final_rows(STAGE2B_LADDER)
    cells_or = compute_cells(raw_or)
    cells_tc = compute_cells(raw_tc)

    rows_tc, v_tc, p_tc, f1_tc = score_condition("two", cells_tc)
    rows_or, v_or, p_or, f1_or = score_condition("origin", cells_or)

    all_recomp = list(rows_tc) + list(rows_or)
    for t in ("a1", "a2", "a3", "a", "b", "c", "c2", "F1"):
        ch = int(v_or[t] != v_tc[t])
        all_recomp.append(("VERDICT", t, f"origin={v_or[t]}", "", f"two={v_tc[t]}", f"changed={ch}", ""))

    with open(STAGE2C_RESCORE, newline="") as f:
        comm_rows = list(csv.reader(f))
    header, comm_data = comm_rows[0], comm_rows[1:]

    assert len(all_recomp) == len(comm_data), f"Row count mismatch: {len(all_recomp)} vs {len(comm_data)}"

    mismatches = 0
    out_rows = []
    for rec, com in zip(all_recomp, comm_data):
        exact = int(list(rec) == com)
        if not exact:
            mismatches += 1
        out_rows.append({
            "bc": rec[0], "test": rec[1], "label": rec[2], "R0": rec[3],
            "pass": rec[4], "value": rec[5], "threshold": rec[6],
            "comm_pass": com[4], "comm_value": com[5], "comm_threshold": com[6],
            "match": exact,
        })

    out_csv = OUT_DIR / "rescore_recomputed.csv"
    with open(out_csv, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out_rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(out_rows)

    print("=== W2 Independent B6c/F1 Re-scoring ===")
    print(f"Rows compared against data/lab/b6d/stage2c/rescore.csv: {len(out_rows)}")
    print(f"Exact-string mismatches: {mismatches}")
    if mismatches:
        for r in out_rows:
            if not r["match"]:
                print("  MISMATCH:", r)
    print(f"Origin F1 control: X1-1 = {100*f1_or:+.4f}% (|X1-1| = {100*abs(f1_or):.4f}%, registered 2.0065%) -> {'PASS' if f'{100*abs(f1_or):.4f}' == '2.0065' else 'FAIL'}")
    print(f"Two-centre F1 cell: X1-1 = {100*f1_tc:+.4f}% -> {v_tc['F1']}")
    print("Two-centre (a3) h-Richardson observed orders p:", {k: round(v, 3) for k, v in p_tc.items()})
    for t in ("a1", "a2", "a3", "a", "b", "c", "c2", "F1"):
        print(f"  {t:3s}: origin={v_or[t]:4s} -> two={v_tc[t]:4s} (changed={int(v_or[t] != v_tc[t])})")


if __name__ == "__main__":
    main()
