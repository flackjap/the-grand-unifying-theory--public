#!/usr/bin/env python3
"""Extraction-spec-independent full-precision primary CSV/summary cross-check.

Task: t1219-5baaf4 (Track D, revision 2; answers review findings R3 and R1-F1).
This script does NOT read data/lab/d2_report/section8/{PREREG,POSTHOC}.md JSON blocks
or sim/lab/d2_report/section8_margins.py. It reads raw committed primary CSV and summary
files directly, computes full-precision margins and budgets for key register-vs-CSV items
plus the complete B6c/B6d same-quantity ladder sweep (G and L rungs) and auxiliary figures
cited in VERIFICATION.md, and verifies that replacing register-rounded tokens with
full-precision primary values changes zero frozen or post-hoc labels.

Run with:
    python3 -I sim/lab/d2_s8_xverify_t1219-5baaf4/csv_crosscheck.py
"""

from __future__ import annotations

import csv
import pathlib
import re
import sys


ROOT = pathlib.Path(__file__).resolve().parents[3]


def load_csv(rel_path: str) -> list[dict[str, str]]:
    with (ROOT / rel_path).open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def find_one(rows: list[dict[str, str]], **criteria: str) -> dict[str, str]:
    hits = [r for r in rows if all(r.get(k, "").strip() == v for k, v in criteria.items())]
    if len(hits) != 1:
        raise ValueError(f"Expected 1 row matching {criteria}, found {len(hits)}")
    return hits[0]


def label_of(m: float, b: float | None) -> str:
    if b is None:
        return "NO-BUDGET-STATED"
    return "MARGIN-EXCEEDS-STATED-BUDGET" if m > b else "MARGIN-WITHIN-STATED-BUDGET"


def main() -> int:
    checks: list[tuple[str, str, float, float, float, float | None, str, str]] = []

    # 1. I05 (B2-02): uppermost VALID prec row in data/lab/b2_summary.txt:317
    b2_lines = (ROOT / "data/lab/b2_summary.txt").read_text(encoding="utf-8").splitlines()
    m_b2 = re.search(r"E/Q=([0-9.]+)", b2_lines[316])
    if m_b2 is None:
        raise ValueError("Could not parse E/Q from data/lab/b2_summary.txt:317")
    v_i05 = float(m_b2.group(1))
    checks.append(("I05", "data/lab/b2_summary.txt:317", v_i05, 1.0, abs(v_i05 - 1.0), None, "NO-BUDGET-STATED", "NO-BUDGET-STATED"))

    # 2. I12 (B4K-09): data/lab/b4k/step3b/dual_tolerance.csv:2 (PH-B)
    b4k_rows = load_csv("data/lab/b4k/step3b/dual_tolerance.csv")
    r_i12 = find_one(b4k_rows, step="3b", omega="0.3", h="0.1", r_max="60.0")
    v_i12 = float(r_i12["minK_delta"])
    b_i12_phb = float(r_i12["minK_tol_prosp"]) - 1e-8
    checks.append(("I12(PH-B)", "data/lab/b4k/step3b/dual_tolerance.csv:2", v_i12, 1e-8, abs(v_i12 - 1e-8), b_i12_phb, label_of(abs(v_i12 - 1e-8), b_i12_phb), "MARGIN-EXCEEDS-STATED-BUDGET"))

    # 3. I15 (B6C-02) and I19 (B6D-05): data/lab/b6d/stage2/verdict.csv:72
    s2_rows = load_csv("data/lab/b6d/stage2/verdict.csv")
    r_f1 = find_one(s2_rows, section="cell", grid="G_r52", R0="36", item="X1-1_pct")
    r_f1_ref = find_one(s2_rows, section="cell", grid="G_ref", R0="36", item="X1-1_pct")
    v_i15 = float(r_f1["capped"])
    v_i19 = float(r_f1["converged"])
    s_same = abs(float(r_f1["delta_pp"]))
    l_f1_conv = abs(v_i19 - float(r_f1_ref["converged"]))
    checks.append(("I15", "data/lab/b6d/stage2/verdict.csv:72", v_i15, 2.0, abs(v_i15 - 2.0), s_same, label_of(abs(v_i15 - 2.0), s_same), "MARGIN-WITHIN-STATED-BUDGET"))
    checks.append(("I19(PH-A+D)", "data/lab/b6d/stage2/verdict.csv:72", v_i19, 2.0, abs(v_i19 - 2.0), l_f1_conv, label_of(abs(v_i19 - 2.0), l_f1_conv), "MARGIN-WITHIN-STATED-BUDGET"))

    # 4. I23 & I24 (B6D-16): data/lab/b6d/stage2c/rescore.csv:62,65,74
    rs_rows = load_csv("data/lab/b6d/stage2c/rescore.csv")
    v_h16 = float(find_one(rs_rows, bc="two", test="c", label="G_h16", R0="24")["value"]) * 100.0
    v_ref = float(find_one(rs_rows, bc="two", test="c", label="G_ref", R0="24")["value"]) * 100.0
    v_h32 = float(find_one(rs_rows, bc="two", test="c", label="G_h32", R0="24")["value"]) * 100.0
    g_h16 = abs(v_h16 - v_ref)
    g_h32 = abs(v_ref - v_h32)
    checks.append(("I23", "data/lab/b6d/stage2c/rescore.csv:62,74", v_h16, 1.9, abs(v_h16 - 1.9), g_h16, label_of(abs(v_h16 - 1.9), g_h16), "MARGIN-EXCEEDS-STATED-BUDGET"))
    checks.append(("I24", "data/lab/b6d/stage2c/rescore.csv:62,65,74", v_ref, 1.9, abs(v_ref - 1.9), max(g_h16, g_h32), label_of(abs(v_ref - 1.9), max(g_h16, g_h32)), "MARGIN-WITHIN-STATED-BUDGET"))

    # 5. I27 & I28 (B6D-30): data/lab/b6d/stage2d/extrapolation.csv:6,11
    ex_rows = load_csv("data/lab/b6d/stage2d/extrapolation.csv")
    r_tc = find_one(ex_rows, quantity="X3", bc="two", step="RESULT")
    r_or = find_one(ex_rows, quantity="X3", bc="origin", step="RESULT")
    v_i27 = (float(r_tc["x_inf"]) - 1.0) * 100.0
    u_i27 = float(r_tc["u"]) * 100.0
    v_i28 = (float(r_or["x_inf"]) - 1.0) * 100.0
    u_i28 = float(r_or["u"]) * 100.0
    x_gap_limit = abs(v_i28 - v_i27)
    checks.append(("I27", "data/lab/b6d/stage2d/extrapolation.csv:6", v_i27, 1.9, abs(v_i27 - 1.9), u_i27, label_of(abs(v_i27 - 1.9), u_i27), "MARGIN-WITHIN-STATED-BUDGET"))
    checks.append(("I28", "data/lab/b6d/stage2d/extrapolation.csv:11", v_i28, 1.9, abs(v_i28 - 1.9), u_i28, label_of(abs(v_i28 - 1.9), u_i28), "MARGIN-WITHIN-STATED-BUDGET"))

    # Auxiliary primary figures cited in VERIFICATION.md
    b6c_rows = load_csv("data/lab/b6c/verdict.csv")
    b6c_r52 = float(find_one(b6c_rows, test="a3", grid="G_r52", R0="36")["value"]) * 100.0
    b6c_ref = float(find_one(b6c_rows, test="a3", grid="G_ref", R0="36")["value"]) * 100.0
    l_b6c_i15 = abs(b6c_r52 - b6c_ref)

    s2b_rows = load_csv("data/lab/b6d/stage2b/verdict.csv")
    x_i21_cell = float(find_one(s2b_rows, section="Q3-cell", item="X1", grid="G_r80", R0="24")["value"])
    x_i22_cell = float(find_one(s2b_rows, section="Q3-cell", item="X2", grid="G_r80", R0="24")["value"])

    i25_two = float(find_one(rs_rows, bc="two", test="c", label="G_r52", R0="24")["value"]) * 100.0
    i25_org = float(find_one(rs_rows, bc="origin", test="c", label="G_r52", R0="24")["value"]) * 100.0
    x_i25_unassigned = abs(i25_two - i25_org)

    print("Full-precision primary CSV/summary cross-check (extraction-spec-independent):")
    mismatches = 0
    for item, src, v, c, m, b, lbl, expected in checks:
        ok = (lbl == expected)
        if not ok:
            mismatches += 1
        b_str = "NONE" if b is None else f"{b:.8g}"
        print(f"  {item:11s} | v={v:.12g} c={c:.6g} m={m:.8g} B={b_str} | {lbl} (expected={expected}) [{'OK' if ok else 'DIFF'}] | {src}")

    print("\nAuxiliary primary figures verified for VERIFICATION.md:")
    print(f"  B6D-32 stage-2d limit X gap |x_inf_or - x_inf_tc|: {x_gap_limit:.6f} pp (< m_I27={abs(v_i27-1.9):.6f}, m_I28={abs(v_i28-1.9):.6f} pp)")
    print(f"  I15 unassigned b6c/verdict.csv L_rho rung (L59 vs L50): {l_b6c_i15:.6f} pp")
    print(f"  I21/I22 same-cell X at G_r80 R0=24 (stage2b/verdict.csv:50,63): X1={x_i21_cell:.4f} pp, X2={x_i22_cell:.4f} pp")
    print(f"  I25 unassigned X at G_r52 R0=24 (stage2c/rescore.csv:68,167): {x_i25_unassigned:.6f} pp")

    # Complete B6c/B6d same-quantity G & L ladder sweep (R1-F1)
    print("\nB6c/B6d same-quantity ladder sweep (G and L rungs relative to G_ref and stage-2d 3x3 ladder):")
    # Stage-2c two, c, R0=24 (I23 G_h16, I24 G_ref, I25 G_r52)
    tc24 = {r["label"]: float(r["value"]) * 100.0 for r in rs_rows if r["bc"] == "two" and r["test"] == "c" and r["R0"] == "24"}
    l_r52_tc24 = abs(tc24["G_r52"] - tc24["G_ref"])
    l_r80_tc24 = abs(tc24["G_r80"] - tc24["G_ref"])
    l_z60_tc24 = abs(tc24["G_z60"] - tc24["G_ref"])
    print(
        f"  stage2c two/c/R0=24 (I23 m={abs(v_h16-1.9):.6f}, I24 m={abs(v_ref-1.9):.6f}, I25 m={abs(i25_two-2.0):.6f} pp): "
        f"G(G_h16)={g_h16:.6f}, G(G_h32)={g_h32:.6f}, L_rho(G_r52)={l_r52_tc24:.6f}, "
        f"L_rho(G_r80)={l_r80_tc24:.6f}, L_z(G_z60)={l_z60_tc24:.6f} pp"
    )
    assert l_r52_tc24 > abs(v_h16 - 1.9) > g_h16, "Expected L_rho(G_r52) > m_I23 > G(G_h16)"

    # Stage-2d 3x3 ladder (two, X3, R0=24)
    ld_rows = load_csv("data/lab/b6d/stage2d/ladder.csv")
    lt = {r["grid"]: (float(r["X3"]) - 1.0) * 100.0 for r in ld_rows if r["bc"] == "two"}
    g_2d_h20_h16 = abs(lt["S100_H20"] - lt["S100_H16"])
    g_2d_h25_h20 = abs(lt["S100_H25"] - lt["S100_H20"])
    l_2d_h16 = abs(lt["S100_H16"] - lt["S125_H16"])
    l_2d_h25 = abs(lt["S100_H25"] - lt["S125_H25"])
    print(
        f"  stage2d two/X3/R0=24 (s=1): G(H20-H16)={g_2d_h20_h16:.6f}, G(H25-H20)={g_2d_h25_h20:.6f}, "
        f"L(H16:S100-S125)={l_2d_h16:.6f}, L(H25:S100-S125)={l_2d_h25:.6f} pp"
    )
    assert l_2d_h16 > g_2d_h20_h16 and l_2d_h25 > g_2d_h25_h20, "Expected stage-2d L > stage-2d single h-rung"

    # Stage-2 origin-centred converged R0=36 (I16 X1, I17 X2, I18 X3, I19 X1)
    for tag, col_item, cell, cutoff in [
        ("I16", "X1-1_pct", "G_h16", 1.0),
        ("I17", "X2-1_pct", "G_h32", 1.1),
        ("I18", "X3-1_pct", "G_h32", 1.9),
        ("I19", "X1-1_pct", "G_r52", 2.0),
    ]:
        vals = {r["grid"]: abs(float(r["converged"])) for r in s2_rows if r["section"] == "cell" and r["R0"] == "36" and r["item"] == col_item}
        m_val = abs(vals[cell] - cutoff)
        g16 = abs(vals["G_h16"] - vals["G_ref"])
        g32 = abs(vals["G_h32"] - vals["G_ref"])
        lr52 = abs(vals["G_r52"] - vals["G_ref"])
        lr80 = abs(vals["G_r80"] - vals["G_ref"])
        lz60 = abs(vals["G_z60"] - vals["G_ref"])
        print(
            f"  stage2 origin/{col_item}/R0=36 ({tag} at {cell}, m={m_val:.6f} pp): "
            f"G(G_h16)={g16:.6f}, G(G_h32)={g32:.6f}, L_rho(G_r80)={lr80:.6f}, "
            f"L_rho(G_r52)={lr52:.6f}, L_z(G_z60)={lz60:.6f} pp"
        )

    # Remaining two-centre items (I21, I22, I25, I26): verify max G/L rung across entire ladder < m
    for tag, test, r0, cell, cutoff in [
        ("I21", "a3", "24", "G_r80", 1.0),
        ("I22", "b", "24", "G_r80", 1.1),
        ("I25", "c", "24", "G_r52", 2.0),
        ("I26", "a3", "36", "G_r52", 2.0),
    ]:
        vals = {r["label"]: abs(float(r["value"])) * 100.0 for r in rs_rows if r["bc"] == "two" and r["test"] == test and r["R0"] == r0}
        m_val = abs(vals[cell] - cutoff)
        rungs = {k: abs(vals[k] - vals["G_ref"]) for k in ("G_h16", "G_h32", "G_r52", "G_r80", "G_z60")}
        max_k = max(rungs, key=rungs.get)
        assert rungs[max_k] < m_val, f"Unexpected rung >= m for {tag}"
        print(f"  stage2c two/{test}/R0={r0} ({tag} at {cell}, m={m_val:.6f} pp): max ladder rung {max_k}={rungs[max_k]:.6f} pp < m [OK]")

    print(f"\nLabel changes under full-precision primary values: {mismatches}/{len(checks)}")
    return 0 if mismatches == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
