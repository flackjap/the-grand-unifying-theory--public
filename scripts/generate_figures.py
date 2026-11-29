#!/usr/bin/env python3
"""
Generate all 5 publication-grade standalone SVG scientific figures for
'Hipoteza dinamickog prostora' (Phases A-H) using Python 3 standard library only.

All numerical data points are exact verified outputs from the 15 C++17 simulations
in ../sim/ (see Makefile).
"""

import math
import os
from html import escape

OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "figures")
os.makedirs(OUT_DIR, exist_ok=True)

FONT = "system-ui, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, 'SFMono-Regular', Menlo, Consolas, monospace"


def svg_header(w, h, title):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{escape(title)}">\n'
        f'<defs>\n'
        f'  <style>\n'
        f'    text {{ font-family: {FONT}; fill: #0f172a; }}\n'
        f'    .mono {{ font-family: {MONO}; }}\n'
        f'    .title {{ font-size: 16px; font-weight: 700; fill: #0f172a; }}\n'
        f'    .subtitle {{ font-size: 11.5px; fill: #475569; }}\n'
        f'    .panel-title {{ font-size: 13px; font-weight: 700; fill: #1e293b; }}\n'
        f'    .axis-label {{ font-size: 11.5px; font-weight: 600; fill: #334155; }}\n'
        f'    .tick {{ font-size: 10px; fill: #475569; }}\n'
        f'    .legend {{ font-size: 10.5px; fill: #1e293b; }}\n'
        f'    .note {{ font-size: 10px; fill: #475569; }}\n'
        f'  </style>\n'
        f'</defs>\n'
        f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="1"/>\n'
    )


def save_svg(filename, content):
    path = os.path.join(OUT_DIR, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Wrote {path}")


# =============================================================================
# FIGURE 1: 8-Pillar Empirical Falsification Filter (Phase D)
# =============================================================================
def gen_fig1():
    w, h = 980, 410
    s = [svg_header(w, h, "Eight-Pillar Empirical Falsification Filter (Phases A-D)")]
    s.append('<text x="28" y="34" class="title">Figure 1 — Automated 8-Pillar Empirical Filter Across All Candidate Models (Phases A–D)</text>')
    s.append('<text x="28" y="53" class="subtitle">Verified by sim/d2_phase_d_e_benchmark.cpp against MICROSCOPE, Cassini, MESSENGER, GP-B/LARES, Double Pulsar, and GW170817</text>')

    cols = [
        ("3D Matter", "Stable"),
        ("1/r² Law", "Eöt-Wash"),
        ("WEP |η|", "<2.7e-15"),
        ("Light γ", "Cassini"),
        ("Mercury β", "MESSENGER"),
        ("Frame Drag", "GP-B/LARES"),
        ("GW / α₂", "Pulsars"),
        ("c_g = c_γ", "GW170817"),
        ("VERDICT", "8-Pillar"),
    ]
    rows = [
        ("(1) Single Real Scalar (§12.2)",       ["NO", "FAIL", "FAIL", "FAIL", "FAIL", "FAIL", "FAIL", "FAIL", "FALSIFIED"],
         ["Disperses", "No bound", "—", "γ = -1", "β = 0", "0", "Spin-0", "Spin-0", "0 / 8"]),
        ("(2) Minimal Scalar M-FLS (A–B)",       ["PASS", "PASS", "PASS", "FAIL", "FAIL", "FAIL", "FAIL", "FAIL", "FALSIFIED"],
         ["Soliton", "1.000", "0 (exact)", "γ = -1", "β = 0.5", "0 (odd=0)", "Spin-0", "Spin-0", "3 / 8"]),
        ("(3) Optical / Refractive Scalar (C1)", ["PASS", "PASS", "FAIL", "PASS", "FAIL", "FAIL", "FAIL", "FAIL", "FALSIFIED"],
         ["Soliton", "1.000", "η = 0.26", "γ = +1", "β = 0.5", "0", "α₂ ~ 1", "Spin-0", "3 / 8"]),
        ("(4) Linearized Spin-2 (no self-cpl)",  ["PASS", "PASS", "PASS", "PASS", "FAIL", "PASS", "PASS", "PASS", "FALSIFIED"],
         ["Soliton", "1.000", "Laue=0", "γ = +1", "4/3 GR!", "0.985×", "Spin-2", "c_g=c", "7 / 8"]),
        ("(5) 3D Spin-2 Lattice (C3, Exit 1)",   ["PASS", "PASS", "PASS", "PASS", "FAIL", "PASS", "FAIL", "FAIL", "FALSIFIED"],
         ["Soliton", "1.000", "0", "γ = +1", "β = 0", "Spin-2", "α₂~1e-3", "Δc~1e-3", "5 / 8"]),
        ("(6) Entanglement + Causal Set (2+3)",  ["PASS", "PASS", "PASS", "PASS", "PASS", "PASS", "PASS", "PASS", "PASSES ALL"],
         ["QFT", "1/r²", "Exact", "γ = +1", "β = +1", "GR exact", "Lorentz", "Exact", "8 / 8"]),
    ]

    x0, y0 = 26, 80
    name_w = 248
    cell_w = 74
    verdict_w = 88
    row_h = 46

    # Header bar
    s.append(f'<rect x="{x0}" y="{y0}" width="{name_w + 8*cell_w + verdict_w}" height="38" rx="6" fill="#f1f5f9" stroke="#cbd5e1"/>')
    s.append(f'<text x="{x0+12}" y="{y0+23}" class="axis-label">Candidate Model</text>')
    for j, (c1, c2) in enumerate(cols):
        cx = x0 + name_w + j * cell_w + (verdict_w/2 if j == 8 else cell_w/2)
        s.append(f'<text x="{cx}" y="{y0+16}" text-anchor="middle" style="font-size:10.5px;font-weight:700;fill:#1e293b">{escape(c1)}</text>')
        s.append(f'<text x="{cx}" y="{y0+30}" text-anchor="middle" style="font-size:9px;fill:#64748b">{escape(c2)}</text>')

    for i, (mname, statuses, subs) in enumerate(rows):
        ry = y0 + 42 + i * row_h
        is_winner = (i == 5)
        bg = "#ecfdf5" if is_winner else ("#ffffff" if i % 2 == 0 else "#f8fafc")
        stroke = "#10b981" if is_winner else "#e2e8f0"
        s.append(f'<rect x="{x0}" y="{ry}" width="{name_w + 8*cell_w + verdict_w}" height="{row_h-4}" rx="6" fill="{bg}" stroke="{stroke}" stroke-width="{"1.5" if is_winner else "1"}"/>')
        fw = "700" if is_winner else "600"
        col_txt = "#065f46" if is_winner else "#1e293b"
        s.append(f'<text x="{x0+12}" y="{ry+25}" style="font-size:11.5px;font-weight:{fw};fill:{col_txt}">{escape(mname)}</text>')
        for j, (st, sub) in enumerate(zip(statuses, subs)):
            cw = verdict_w if j == 8 else cell_w
            cx = x0 + name_w + j * cell_w
            if st in ("PASS", "PASSES ALL"):
                pill_bg, pill_fg = ("#059669", "#ffffff") if j == 8 else ("#dcfce7", "#166534")
            else:
                pill_bg, pill_fg = ("#dc2626", "#ffffff") if j == 8 else ("#fee2e2", "#991b1b")
            s.append(f'<rect x="{cx+4}" y="{ry+5}" width="{cw-8}" height="{row_h-14}" rx="5" fill="{pill_bg}"/>')
            s.append(f'<text x="{cx+cw/2}" y="{ry+18}" text-anchor="middle" style="font-size:10px;font-weight:700;fill:{pill_fg}">{escape(st)}</text>')
            sub_fg = "#e2e8f0" if (j == 8 and st == "FALSIFIED") else ("#d1fae5" if j == 8 else "#475569")
            s.append(f'<text x="{cx+cw/2}" y="{ry+31}" text-anchor="middle" class="mono" style="font-size:8.8px;fill:{sub_fg}">{escape(sub)}</text>')

    s.append('</svg>')
    save_svg("fig1_eight_pillar_filter.svg", "\n".join(s))


# =============================================================================
# FIGURE 2: Everpresent Lambda Ceiling & Cosmic Scaling (Phases F2 & G1)
# =============================================================================
def gen_fig2():
    w, h = 980, 420
    s = [svg_header(w, h, "Everpresent Lambda Planck Ceiling and Cosmic Scaling (Phase G1)")]
    s.append('<text x="28" y="34" class="title">Figure 2 — Cosmological Exclusion of Everpresent Λ &amp; Planck Ceiling on Causal-Set Noise (Phase G1)</text>')
    s.append('<text x="28" y="53" class="subtitle">Verified by sim/g1_everpresent_rev.cpp (32,000 pure 1/√V₄ realizations: 0.00% pass; 14,000 noise-ceiling realizations)</text>')

    # --- Panel A: log-log alpha_noise vs RMS |d theta_* / theta_*| (%) ---
    px, py, pw, ph = 78, 92, 390, 265
    s.append(f'<text x="{px}" y="{py-12}" class="panel-title">(a) Planck θ* Ceiling vs DESI Dynamical DE Requirement</text>')
    s.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="#f8fafc" stroke="#cbd5e1"/>')

    # Data from G1-C1 (unsuppressed) and G1-C2 (f_m^2 suppressed)
    alphas = [0.0005, 0.001, 0.002, 0.005, 0.010, 0.020, 0.050]
    th_c1  = [0.0529, 0.1034, 0.2117, 0.5429, 1.1040, 2.1290, 5.1290]
    th_c2  = [0.0342, 0.0689, 0.1364, 0.3392, 0.6390, 1.2972, 3.4770]

    lx_min, lx_max = math.log10(0.0004), math.log10(0.08)
    ly_min, ly_max = math.log10(0.02), math.log10(10.0)
    def sxA(v): return px + (math.log10(v) - lx_min) / (lx_max - lx_min) * pw
    def syA(v): return py + ph - (math.log10(v) - ly_min) / (ly_max - ly_min) * ph

    # Shaded Planck allowed region (y < 0.1%)
    y_plk = syA(0.1)
    s.append(f'<rect x="{px}" y="{y_plk:.1f}" width="{pw}" height="{py+ph-y_plk:.1f}" fill="#dcfce7" opacity="0.55"/>')
    s.append(f'<line x1="{px}" y1="{y_plk:.1f}" x2="{px+pw}" y2="{y_plk:.1f}" stroke="#059669" stroke-width="1.8" stroke-dasharray="6,4"/>')
    s.append(f'<text x="{px+pw-8}" y="{y_plk+14:.1f}" text-anchor="end" style="font-size:10px;font-weight:700;fill:#065f46">Planck 3σ Limit: |δθ*/θ*| &lt; 0.10%</text>')

    # Shaded DESI band (alpha ~ 0.035..0.065)
    x_d1, x_d2 = sxA(0.035), sxA(0.065)
    s.append(f'<rect x="{x_d1:.1f}" y="{py}" width="{x_d2-x_d1:.1f}" height="{ph}" fill="#fee2e2" opacity="0.55"/>')
    s.append(f'<text x="{(x_d1+x_d2)/2:.1f}" y="{py+16}" text-anchor="middle" style="font-size:9.5px;font-weight:700;fill:#991b1b">DESI |w₀+1|≈0.17</text>')
    s.append(f'<text x="{(x_d1+x_d2)/2:.1f}" y="{py+28}" text-anchor="middle" style="font-size:9px;fill:#991b1b">(35× over Planck!)</text>')

    # Grid & ticks
    for xv, lbl in [(0.0005, "5e-4"), (0.001, "1e-3"), (0.005, "5e-3"), (0.01, "1e-2"), (0.05, "5e-2")]:
        xx = sxA(xv)
        s.append(f'<line x1="{xx:.1f}" y1="{py}" x2="{xx:.1f}" y2="{py+ph}" stroke="#e2e8f0"/>')
        s.append(f'<text x="{xx:.1f}" y="{py+ph+15}" text-anchor="middle" class="tick">{lbl}</text>')
    for yv, lbl in [(0.03, "0.03%"), (0.1, "0.1%"), (0.3, "0.3%"), (1.0, "1%"), (3.0, "3%"), (10.0, "10%")]:
        yy = syA(yv)
        s.append(f'<line x1="{px}" y1="{yy:.1f}" x2="{px+pw}" y2="{yy:.1f}" stroke="#e2e8f0"/>')
        s.append(f'<text x="{px-7}" y="{yy+3.5:.1f}" text-anchor="end" class="tick">{lbl}</text>')

    # Plot curves
    pts1 = " ".join(f"{sxA(a):.1f},{syA(t):.1f}" for a, t in zip(alphas, th_c1))
    pts2 = " ".join(f"{sxA(a):.1f},{syA(t):.1f}" for a, t in zip(alphas, th_c2))
    s.append(f'<polyline points="{pts1}" fill="none" stroke="#dc2626" stroke-width="2.5"/>')
    s.append(f'<polyline points="{pts2}" fill="none" stroke="#2563eb" stroke-width="2.5"/>')
    for a, t1, t2 in zip(alphas, th_c1, th_c2):
        s.append(f'<circle cx="{sxA(a):.1f}" cy="{syA(t1):.1f}" r="3.8" fill="#dc2626"/>')
        s.append(f'<circle cx="{sxA(a):.1f}" cy="{syA(t2):.1f}" r="3.8" fill="#2563eb"/>')

    # Legend Panel A
    s.append(f'<rect x="{px+10}" y="{py+10}" width="192" height="44" rx="5" fill="#ffffff" stroke="#cbd5e1"/>')
    s.append(f'<line x1="{px+18}" y1="{py+24}" x2="{px+38}" y2="{py+24}" stroke="#dc2626" stroke-width="2.5"/>')
    s.append(f'<text x="{px+44}" y="{py+28}" class="legend">G1-C1 Unsuppressed (α≤0.0010)</text>')
    s.append(f'<line x1="{px+18}" y1="{py+42}" x2="{px+38}" y2="{py+42}" stroke="#2563eb" stroke-width="2.5"/>')
    s.append(f'<text x="{px+44}" y="{py+46}" class="legend">G1-C2 f_m²-Suppressed (α≤0.0015)</text>')

    s.append(f'<text x="{px+pw/2}" y="{py+ph+36}" text-anchor="middle" class="axis-label">Stochastic Causal-Set Coupling α_noise (Λ = Λ_bare + δΛ_CS)</text>')
    s.append(f'<text x="20" y="{py+ph/2}" text-anchor="middle" transform="rotate(-90 20 {py+ph/2})" class="axis-label">RMS Acoustic Scale Shift |δθ*/θ*|</text>')

    # --- Panel B: Cosmic history of f_m(a), f_m(a)^2, and 3*H^2*sqrt(V_4) ---
    qx, qy, qw, qh = 545, 92, 395, 265
    s.append(f'<text x="{qx}" y="{qy-12}" class="panel-title">(b) Why Radiation Suppression Fails at CMB (z* = 1090)</text>')
    s.append(f'<rect x="{qx}" y="{qy}" width="{qw}" height="{qh}" fill="#f8fafc" stroke="#cbd5e1"/>')

    a_vals  = [1e-4, 2.95e-4, 9.21e-4, 1.01e-2, 9.35e-2, 0.502, 1.0]
    fm_vals = [0.2562, 0.5035, 0.7602, 0.9722, 0.9969, 0.9994, 0.9997]
    fm2_val = [0.0656, 0.2535, 0.5780, 0.9451, 0.9938, 0.9988, 0.9994]
    hv4_val = [0.3959, 0.4313, 0.4809, 0.5414, 0.5513, 0.6388, 1.0521]

    def sxB(a): return qx + (math.log10(a) - (-4.0)) / 4.0 * qw
    def syB(y): return qy + qh - (y / 1.15) * qh

    for av, lbl in [(1e-4, "z=10⁴"), (1e-3, "z=10³"), (1e-2, "z=100"), (1e-1, "z=10"), (1.0, "z=0")]:
        xx = sxB(av)
        s.append(f'<line x1="{xx:.1f}" y1="{qy}" x2="{xx:.1f}" y2="{qy+qh}" stroke="#e2e8f0"/>')
        s.append(f'<text x="{xx:.1f}" y="{qy+qh+15}" text-anchor="middle" class="tick">{lbl}</text>')
    for yv in [0.0, 0.25, 0.50, 0.75, 1.00]:
        yy = syB(yv)
        s.append(f'<line x1="{qx}" y1="{yy:.1f}" x2="{qx+qw}" y2="{yy:.1f}" stroke="#e2e8f0"/>')
        s.append(f'<text x="{qx-7}" y="{yy+3.5:.1f}" text-anchor="end" class="tick">{yv:.2f}</text>')

    # Vertical CMB marker
    x_cmb = sxB(1.0 / 1090.9)
    s.append(f'<line x1="{x_cmb:.1f}" y1="{qy}" x2="{x_cmb:.1f}" y2="{qy+qh}" stroke="#d97706" stroke-width="1.8" stroke-dasharray="5,4"/>')
    s.append(f'<text x="{x_cmb+5:.1f}" y="{qy+16}" style="font-size:9.8px;font-weight:700;fill:#b45309">CMB z*=1090</text>')
    s.append(f'<text x="{x_cmb+5:.1f}" y="{qy+29}" style="font-size:9.2px;fill:#b45309">f_m=76%, f_m²=58%</text>')

    for arr, col, dash in [(fm_vals, "#0284c7", ""), (fm2_val, "#7c3aed", "5,3"), (hv4_val, "#0f766e", "")]:
        pts = " ".join(f"{sxB(a):.1f},{syB(y):.1f}" for a, y in zip(a_vals, arr))
        da = f' stroke-dasharray="{dash}"' if dash else ""
        s.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.4"{da}/>')
        for a, y in zip(a_vals, arr):
            s.append(f'<circle cx="{sxB(a):.1f}" cy="{syB(y):.1f}" r="3.4" fill="{col}"/>')

    # Legend Panel B
    s.append(f'<rect x="{qx+qw-185}" y="{qy+qh-68}" width="177" height="60" rx="5" fill="#ffffff" stroke="#cbd5e1"/>')
    s.append(f'<line x1="{qx+qw-177}" y1="{qy+qh-53}" x2="{qx+qw-157}" y2="{qy+qh-53}" stroke="#0284c7" stroke-width="2.4"/>')
    s.append(f'<text x="{qx+qw-151}" y="{qy+qh-49}" class="legend">Matter fraction f_m(a)</text>')
    s.append(f'<line x1="{qx+qw-177}" y1="{qy+qh-36}" x2="{qx+qw-157}" y2="{qy+qh-36}" stroke="#7c3aed" stroke-width="2.4" stroke-dasharray="5,3"/>')
    s.append(f'<text x="{qx+qw-151}" y="{qy+qh-32}" class="legend">Quadratic supp. f_m(a)²</text>')
    s.append(f'<line x1="{qx+qw-177}" y1="{qy+qh-19}" x2="{qx+qw-157}" y2="{qy+qh-19}" stroke="#0f766e" stroke-width="2.4"/>')
    s.append(f'<text x="{qx+qw-151}" y="{qy+qh-15}" class="legend">3 H² √V₄ (O(1) all eras!)</text>')

    s.append(f'<text x="{qx+qw/2}" y="{qy+qh+36}" text-anchor="middle" class="axis-label">Cosmic Scale Factor a = 1/(1+z)</text>')
    s.append(f'<text x="502" y="{qy+qh/2}" text-anchor="middle" transform="rotate(-90 502 {qy+qh/2})" class="axis-label">Dimensionless Factor</text>')

    s.append('</svg>')
    save_svg("fig2_everpresent_lambda_bounds.svg", "\n".join(s))


# =============================================================================
# FIGURE 3: BMV Gravity-Entanglement Experimental Feasibility Map (Phase G2)
# =============================================================================
def gen_fig3():
    w, h = 980, 420
    s = [svg_header(w, h, "BMV Gravity-Induced Entanglement Experimental Feasibility Map (Phase G2)")]
    s.append('<text x="28" y="34" class="title">Figure 3 — Realistic SI Experimental Feasibility Map for BMV Gravity Entanglement (Phase G2)</text>')
    s.append('<text x="28" y="53" class="subtitle">Exact 4×4 Lindblad Negativity N(τ_opt) ≥ 0.05 with 2πR² quantum He gas, Kirchhoff-Planck BB photons &amp; Casimir-Polder bounds (sim/g2_bmv_feasibility.cpp)</text>')

    # Data from G2-2 (mass in kg)
    m_un = [1e-14, 3e-14, 1e-13]
    p_un = [7.89e-16, 5.39e-15, 2.44e-14]
    t_un = [2.01, 2.80, 3.43]
    k_un = [9.5, 41.1, 204.4]

    m_sh = [5e-15, 1e-14, 3e-14, 1e-13]
    p_sh = [2.45e-15, 8.54e-15, 2.64e-14, 1.32e-13]
    t_sh = [3.56, 4.29, 4.90, 6.05]
    k_sh = [20.3, 51.1, 220.9, 1100.0]

    # --- Panel A: Max Tolerable He Gas Pressure P_max(m) at 1 K ---
    px, py, pw, ph = 78, 92, 390, 265
    s.append(f'<text x="{px}" y="{py-12}" class="panel-title">(a) Max Tolerable Vacuum Pressure P_max(m) @ 1 K</text>')
    s.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="#f8fafc" stroke="#cbd5e1"/>')

    lx1, lx2 = math.log10(3e-15), math.log10(1.5e-13)
    ly1, ly2 = math.log10(3e-16), math.log10(3e-13)
    def sxA(v): return px + (math.log10(v) - lx1) / (lx2 - lx1) * pw
    def syA(v): return py + ph - (math.log10(v) - ly1) / (ly2 - ly1) * ph

    # Shaded cryo-UHV target band (<= 1e-14 Pa)
    y_uhv = syA(1e-14)
    s.append(f'<rect x="{px}" y="{y_uhv:.1f}" width="{pw}" height="{py+ph-y_uhv:.1f}" fill="#dcfce7" opacity="0.45"/>')
    s.append(f'<line x1="{px}" y1="{y_uhv:.1f}" x2="{px+pw}" y2="{y_uhv:.1f}" stroke="#059669" stroke-width="1.4" stroke-dasharray="5,4"/>')
    s.append(f'<text x="{px+8}" y="{y_uhv+13:.1f}" style="font-size:9.5px;font-weight:600;fill:#065f46">Cryo-UHV Benchmark (~10⁻¹⁴ Pa)</text>')

    for mv, lbl in [(5e-15, "5e-15"), (1e-14, "1e-14"), (3e-14, "3e-14"), (1e-13, "1e-13")]:
        xx = sxA(mv)
        s.append(f'<line x1="{xx:.1f}" y1="{py}" x2="{xx:.1f}" y2="{py+ph}" stroke="#e2e8f0"/>')
        s.append(f'<text x="{xx:.1f}" y="{py+ph+15}" text-anchor="middle" class="tick">{lbl}</text>')
    for pv, lbl in [(1e-15, "10⁻¹⁵"), (1e-14, "10⁻¹⁴"), (1e-13, "10⁻¹³")]:
        yy = syA(pv)
        s.append(f'<line x1="{px}" y1="{yy:.1f}" x2="{px+pw}" y2="{yy:.1f}" stroke="#e2e8f0"/>')
        s.append(f'<text x="{px-7}" y="{yy+3.5:.1f}" text-anchor="end" class="tick">{lbl} Pa</text>')

    p_un_pts = " ".join(f"{sxA(m):.1f},{syA(p):.1f}" for m, p in zip(m_un, p_un))
    p_sh_pts = " ".join(f"{sxA(m):.1f},{syA(p):.1f}" for m, p in zip(m_sh, p_sh))
    s.append(f'<polyline points="{p_un_pts}" fill="none" stroke="#ea580c" stroke-width="2.6"/>')
    s.append(f'<polyline points="{p_sh_pts}" fill="none" stroke="#0284c7" stroke-width="2.6"/>')
    for m, p in zip(m_un, p_un):
        s.append(f'<circle cx="{sxA(m):.1f}" cy="{syA(p):.1f}" r="4.5" fill="#ea580c"/>')
    for m, p, km in zip(m_sh, p_sh, k_sh):
        s.append(f'<circle cx="{sxA(m):.1f}" cy="{syA(p):.1f}" r="4.5" fill="#0284c7"/>')
        s.append(f'<text x="{sxA(m):.1f}" y="{syA(p)-9:.1f}" text-anchor="middle" class="mono" style="font-size:9px;font-weight:700;fill:#0369a1">{km:.0f}×KTM</text>')

    s.append(f'<rect x="{px+10}" y="{py+10}" width="215" height="44" rx="5" fill="#ffffff" stroke="#cbd5e1"/>')
    s.append(f'<line x1="{px+18}" y1="{py+24}" x2="{px+38}" y2="{py+24}" stroke="#0284c7" stroke-width="2.6"/>')
    s.append(f'<text x="{px+44}" y="{py+28}" class="legend">Supercond. Shield (50 μm, 10.8× easier)</text>')
    s.append(f'<line x1="{px+18}" y1="{py+42}" x2="{px+38}" y2="{py+42}" stroke="#ea580c" stroke-width="2.6"/>')
    s.append(f'<text x="{px+44}" y="{py+46}" class="legend">Unshielded (200 μm, d_CP = 107 μm)</text>')

    s.append(f'<text x="{px+pw/2}" y="{py+ph+36}" text-anchor="middle" class="axis-label">Diamond Sphere Mass m [kg]</text>')
    s.append(f'<text x="18" y="{py+ph/2}" text-anchor="middle" transform="rotate(-90 18 {py+ph/2})" class="axis-label">Max Pressure P_max [Pa]</text>')

    # --- Panel B: Max Internal Temperature T_int_max(m) at 1e-16 Pa ---
    qx, qy, qw, qh = 545, 92, 395, 265
    s.append(f'<text x="{qx}" y="{qy-12}" class="panel-title">(b) Max Diamond Temperature T_int,max(m) &amp; Optimal τ_opt</text>')
    s.append(f'<rect x="{qx}" y="{qy}" width="{qw}" height="{qh}" fill="#f8fafc" stroke="#cbd5e1"/>')

    def sxB(v): return qx + (math.log10(v) - lx1) / (lx2 - lx1) * qw
    def syB(t): return qy + qh - (t / 7.0) * qh

    # Liquid He 4.2 K reference line
    y_he = syB(4.2)
    s.append(f'<line x1="{qx}" y1="{y_he:.1f}" x2="{qx+qw}" y2="{y_he:.1f}" stroke="#6366f1" stroke-width="1.4" stroke-dasharray="5,4"/>')
    s.append(f'<text x="{qx+8}" y="{y_he-5:.1f}" style="font-size:9.5px;font-weight:600;fill:#4338ca">Liquid He-4 Boiling Point (4.2 K)</text>')

    for mv, lbl in [(5e-15, "5e-15"), (1e-14, "1e-14"), (3e-14, "3e-14"), (1e-13, "1e-13")]:
        xx = sxB(mv)
        s.append(f'<line x1="{xx:.1f}" y1="{qy}" x2="{xx:.1f}" y2="{qy+qh}" stroke="#e2e8f0"/>')
        s.append(f'<text x="{xx:.1f}" y="{qy+qh+15}" text-anchor="middle" class="tick">{lbl}</text>')
    for tv in [1, 2, 3, 4, 5, 6]:
        yy = syB(tv)
        s.append(f'<line x1="{qx}" y1="{yy:.1f}" x2="{qx+qw}" y2="{yy:.1f}" stroke="#e2e8f0"/>')
        s.append(f'<text x="{qx-7}" y="{yy+3.5:.1f}" text-anchor="end" class="tick">{tv} K</text>')

    t_un_pts = " ".join(f"{sxB(m):.1f},{syB(t):.1f}" for m, t in zip(m_un, t_un))
    t_sh_pts = " ".join(f"{sxB(m):.1f},{syB(t):.1f}" for m, t in zip(m_sh, t_sh))
    s.append(f'<polyline points="{t_un_pts}" fill="none" stroke="#ea580c" stroke-width="2.6"/>')
    s.append(f'<polyline points="{t_sh_pts}" fill="none" stroke="#0284c7" stroke-width="2.6"/>')
    tau_labels_sh = ["2.5s", "2.5s", "0.52s", "47ms"]
    for m, t in zip(m_un, t_un):
        s.append(f'<circle cx="{sxB(m):.1f}" cy="{syB(t):.1f}" r="4.5" fill="#ea580c"/>')
        s.append(f'<text x="{sxB(m):.1f}" y="{syB(t)+15:.1f}" text-anchor="middle" class="mono" style="font-size:9px;fill:#c2410c">{t:.2f} K</text>')
    for m, t, tl in zip(m_sh, t_sh, tau_labels_sh):
        s.append(f'<circle cx="{sxB(m):.1f}" cy="{syB(t):.1f}" r="4.5" fill="#0284c7"/>')
        s.append(f'<text x="{sxB(m):.1f}" y="{syB(t)-9:.1f}" text-anchor="middle" class="mono" style="font-size:9px;font-weight:700;fill:#0369a1">{t:.2f}K (τ={tl})</text>')

    s.append(f'<text x="{qx+qw/2}" y="{qy+qh+36}" text-anchor="middle" class="axis-label">Diamond Sphere Mass m [kg]</text>')
    s.append(f'<text x="502" y="{qy+qh/2}" text-anchor="middle" transform="rotate(-90 502 {qy+qh/2})" class="axis-label">Max Internal Temp T_int,max [K]</text>')

    s.append('</svg>')
    save_svg("fig3_bmv_feasibility_map.svg", "\n".join(s))


# =============================================================================
# FIGURE 4: Curved-Spacetime Causal Set — R_BD & UV-IR SJ Entropy Split (H1)
# =============================================================================
def gen_fig4():
    w, h = 980, 420
    s = [svg_header(w, h, "Curved-Spacetime Sorkin-Johnston Entropy vs Benincasa-Dowker Curvature (Phase H1)")]
    s.append('<text x="28" y="34" class="title">Figure 4 — Curved Poisson Causal Set (AdS₂ → M₂ → dS₂): Discrete Curvature &amp; UV–IR Entanglement Split (Phase H1)</text>')
    s.append('<text x="28" y="53" class="subtitle">Exact fixed-volume variation δV = 0 (N_sub ≡ 162, M = 48 sprinklings) computed purely from causal matrix C_xy (sim/h1_curved_sj_bd.cpp)</text>')

    R_ex  = [-4.50, -2.88, -1.28, 0.00, 1.28, 2.88, 4.50]
    R_bd  = [-2.640, -1.030, 0.420, 0.359, 1.016, 0.949, 1.189]
    R_se  = [0.567, 0.606, 0.556, 0.464, 0.533, 0.535, 0.522]
    dS_sy = [-0.0505, -0.0119, -0.0200, 0.0000, 0.0072, -0.0077, 0.0349]
    se_sy = [0.0212, 0.0242, 0.0222, 0.0150, 0.0220, 0.0218, 0.0223]
    dS_rw = [0.0245, -0.0546, -0.3741, 0.0000, -0.5641, -0.0638, -0.5538]

    # --- Panel A: Benincasa-Dowker R_BD^(eps) vs Exact R ---
    px, py, pw, ph = 78, 92, 390, 265
    s.append(f'<text x="{px}" y="{py-12}" class="panel-title">(a) Coordinate-Free Benincasa–Dowker R_BD (r = +0.893)</text>')
    s.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="#f8fafc" stroke="#cbd5e1"/>')

    def sxA(r): return px + (r + 5.2) / 10.4 * pw
    def syA(y): return py + ph - (y + 4.0) / 8.0 * ph

    # Axes zero lines
    s.append(f'<line x1="{px}" y1="{syA(0):.1f}" x2="{px+pw}" y2="{syA(0):.1f}" stroke="#94a3b8" stroke-dasharray="4,3"/>')
    s.append(f'<line x1="{sxA(0):.1f}" y1="{py}" x2="{sxA(0):.1f}" y2="{py+ph}" stroke="#94a3b8" stroke-dasharray="4,3"/>')
    for rv in [-4, -2, 0, 2, 4]:
        xx = sxA(rv)
        s.append(f'<line x1="{xx:.1f}" y1="{py}" x2="{xx:.1f}" y2="{py+ph}" stroke="#e2e8f0"/>')
        s.append(f'<text x="{xx:.1f}" y="{py+ph+15}" text-anchor="middle" class="tick">{rv:+d}</text>')
    for yv in [-3, -2, -1, 0, 1, 2, 3]:
        yy = syA(yv)
        s.append(f'<line x1="{px}" y1="{yy:.1f}" x2="{px+pw}" y2="{yy:.1f}" stroke="#e2e8f0"/>')
        s.append(f'<text x="{px-7}" y="{yy+3.5:.1f}" text-anchor="end" class="tick">{yv:+d}</text>')

    # Reference continuum slope (clipped nicely)
    s.append(f'<line x1="{sxA(-3.8):.1f}" y1="{syA(-3.8):.1f}" x2="{sxA(3.8):.1f}" y2="{syA(3.8):.1f}" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="6,4"/>')
    ptsA = " ".join(f"{sxA(r):.1f},{syA(rb):.1f}" for r, rb in zip(R_ex, R_bd))
    s.append(f'<polyline points="{ptsA}" fill="none" stroke="#0f766e" stroke-width="2.5"/>')
    for r, rb, se in zip(R_ex, R_bd, R_se):
        xx, yy = sxA(r), syA(rb)
        y1, y2 = syA(rb - se), syA(rb + se)
        s.append(f'<line x1="{xx:.1f}" y1="{y1:.1f}" x2="{xx:.1f}" y2="{y2:.1f}" stroke="#0f766e" stroke-width="1.6"/>')
        s.append(f'<line x1="{xx-4:.1f}" y1="{y1:.1f}" x2="{xx+4:.1f}" y2="{y1:.1f}" stroke="#0f766e" stroke-width="1.6"/>')
        s.append(f'<line x1="{xx-4:.1f}" y1="{y2:.1f}" x2="{xx+4:.1f}" y2="{y2:.1f}" stroke="#0f766e" stroke-width="1.6"/>')
        s.append(f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="4.2" fill="#0f766e"/>')

    s.append(f'<text x="{px+12}" y="{py+20}" style="font-size:10.5px;font-weight:700;fill:#0f766e">AdS₂ (R&lt;0)  ←  Flat  →  dS₂ (R&gt;0)</text>')
    s.append(f'<text x="{px+12}" y="{py+35}" class="note">Longest-chain T/T_flat: 0.9582 vs 0.9578 (0.04%)</text>')
    s.append(f'<text x="{px+pw/2}" y="{py+ph+36}" text-anchor="middle" class="axis-label">Exact Continuum Ricci Scalar R = ±2H²</text>')
    s.append(f'<text x="20" y="{py+ph/2}" text-anchor="middle" transform="rotate(-90 20 {py+ph/2})" class="axis-label">Discrete Smeared R_BD^(ε=0.03)</text>')

    # --- Panel B: UV vs IR SJ Entanglement Entropy Sign Split ---
    qx, qy, qw, qh = 545, 92, 395, 265
    s.append(f'<text x="{qx}" y="{qy-12}" class="panel-title">(b) Fixed-Volume (δV=0) SJ Entropy: IR (+3.9σ) vs UV (−)</text>')
    s.append(f'<rect x="{qx}" y="{qy}" width="{qw}" height="{qh}" fill="#f8fafc" stroke="#cbd5e1"/>')

    RV = [r * 0.45 for r in R_ex]
    def sxB(rv): return qx + (rv + 2.35) / 4.70 * qw
    def syB_ir(v): return qy + qh - (v + 0.085) / 0.165 * qh
    def syB_uv(v): return qy + qh - (v / 8.0 + 0.085) / 0.165 * qh  # scaled by 1/8 for overlay

    s.append(f'<line x1="{qx}" y1="{syB_ir(0):.1f}" x2="{qx+qw}" y2="{syB_ir(0):.1f}" stroke="#94a3b8" stroke-dasharray="4,3"/>')
    s.append(f'<line x1="{sxB(0):.1f}" y1="{qy}" x2="{sxB(0):.1f}" y2="{qy+qh}" stroke="#94a3b8" stroke-dasharray="4,3"/>')
    for xtick in [-2, -1, 0, 1, 2]:
        xx = sxB(xtick)
        s.append(f'<line x1="{xx:.1f}" y1="{qy}" x2="{xx:.1f}" y2="{qy+qh}" stroke="#e2e8f0"/>')
        s.append(f'<text x="{xx:.1f}" y="{qy+qh+15}" text-anchor="middle" class="tick">{xtick:+d}</text>')
    for ytick in [-0.06, -0.03, 0.0, 0.03, 0.06]:
        yy = syB_ir(ytick)
        s.append(f'<line x1="{qx}" y1="{yy:.1f}" x2="{qx+qw}" y2="{yy:.1f}" stroke="#e2e8f0"/>')
        s.append(f'<text x="{qx-7}" y="{yy+3.5:.1f}" text-anchor="end" class="tick">{ytick:+.2f}</text>')

    # Linear fit lines
    s.append(f'<line x1="{sxB(-2.1):.1f}" y1="{syB_ir(-0.0085 + 0.0159*(-2.1)):.1f}" x2="{sxB(2.1):.1f}" y2="{syB_ir(-0.0085 + 0.0159*(2.1)):.1f}" stroke="#2563eb" stroke-width="2" stroke-dasharray="6,4"/>')
    s.append(f'<line x1="{sxB(-2.1):.1f}" y1="{syB_uv(-0.22 - 0.1057*(-2.1)):.1f}" x2="{sxB(2.1):.1f}" y2="{syB_uv(-0.22 - 0.1057*(2.1)):.1f}" stroke="#dc2626" stroke-width="2" stroke-dasharray="6,4"/>')

    # Points + error bars for IR S_SY
    for rv, ds, se in zip(RV, dS_sy, se_sy):
        xx, yy = sxB(rv), syB_ir(ds)
        y1, y2 = syB_ir(ds - se), syB_ir(ds + se)
        s.append(f'<line x1="{xx:.1f}" y1="{y1:.1f}" x2="{xx:.1f}" y2="{y2:.1f}" stroke="#2563eb" stroke-width="1.5"/>')
        s.append(f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="4.3" fill="#2563eb"/>')
    # Points for scaled UV S_raw
    for rv, dr in zip(RV, dS_rw):
        s.append(f'<rect x="{sxB(rv)-3.5:.1f}" y="{syB_uv(dr)-3.5:.1f}" width="7" height="7" fill="#dc2626" opacity="0.85"/>')

    # Legend Panel B
    s.append(f'<rect x="{qx+10}" y="{qy+10}" width="225" height="44" rx="5" fill="#ffffff" stroke="#cbd5e1"/>')
    s.append(f'<circle cx="{qx+22}" cy="{qy+24}" r="4" fill="#2563eb"/>')
    s.append(f'<text x="{qx+32}" y="{qy+28}" class="legend">IR S_SY (cut): +0.0159 (r=+0.867, 3.9σ)</text>')
    s.append(f'<rect x="{qx+18.5}" y="{qy+38.5}" width="7" height="7" fill="#dc2626"/>')
    s.append(f'<text x="{qx+32}" y="{qy+46}" class="legend">UV S_raw / 8: −0.1057 (r=−0.575)</text>')

    s.append(f'<text x="{qx+qw/2}" y="{qy+qh+36}" text-anchor="middle" class="axis-label">Integrated Curvature R · V_sub</text>')
    s.append(f'<text x="498" y="{qy+qh/2}" text-anchor="middle" transform="rotate(-90 498 {qy+qh/2})" class="axis-label">ΔS_SY vs Flat M₂ (and ΔS_raw / 8)</text>')

    s.append('</svg>')
    save_svg("fig4_curved_sj_vs_bd.svg", "\n".join(s))


# =============================================================================
# FIGURE 5: GQuEST MHz Interferometer Noise Budget & Reach (Phase H2)
# =============================================================================
def gen_fig5():
    w, h = 980, 420
    s = [svg_header(w, h, "GQuEST MHz Interferometer SI Noise Budget and Model Reach (Phase H2)")]
    s.append('<text x="28" y="34" class="title">Figure 5 — GQuEST MHz Quantum-Geometry Interferometry: SI Noise Budget &amp; Discovery Reach (Phase H2)</text>')
    s.append('<text x="28" y="53" class="subtitle">Verified by sim/h2_gquest_interferometer.cpp comparing LIGO O4, Holometer, GQuEST Homodyne, and GQuEST Single-Photon Counting (SPC)</text>')

    # --- Panel A: GQuEST Frequency Sweep (1 to 28 MHz) ---
    px, py, pw, ph = 78, 92, 390, 265
    s.append(f'<text x="{px}" y="{py-12}" class="panel-title">(a) GQuEST (L = 5 m) ASD Signal vs Coating Thermal Floor</text>')
    s.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="#f8fafc" stroke="#cbd5e1"/>')

    freqs = [1.0, 3.0, 5.0, 10.0, 15.0, 20.0, 25.0, 28.0]
    s_qg  = [2.318e-21, 2.284e-21, 2.217e-21, 1.920e-21, 1.477e-21, 9.586e-22, 4.418e-22, 1.630e-22]
    s_thC = [1.002e-21, 5.783e-22, 4.479e-22, 3.167e-22, 2.586e-22, 2.240e-22, 2.003e-22, 1.893e-22]
    s_thS = [x * math.sqrt(10.0) for x in s_thC]  # Silica phi=5e-7 vs Crystalline 5e-8

    ly1, ly2 = math.log10(1e-22), math.log10(6e-21)
    def sxA(f): return px + (f / 30.0) * pw
    def syA(v): return py + ph - (math.log10(v) - ly1) / (ly2 - ly1) * ph

    # Sweet-spot band 3-8 MHz
    s.append(f'<rect x="{sxA(3):.1f}" y="{py}" width="{sxA(8)-sxA(3):.1f}" height="{ph}" fill="#dcfce7" opacity="0.55"/>')
    s.append(f'<text x="{sxA(5.5):.1f}" y="{py+16}" text-anchor="middle" style="font-size:9.5px;font-weight:700;fill:#065f46">Sweet Spot</text>')
    s.append(f'<text x="{sxA(5.5):.1f}" y="{py+28}" text-anchor="middle" style="font-size:8.8px;fill:#065f46">T₅σ ≈ 10–15 m</text>')

    for fv in [0, 5, 10, 15, 20, 25, 30]:
        xx = sxA(fv)
        s.append(f'<line x1="{xx:.1f}" y1="{py}" x2="{xx:.1f}" y2="{py+ph}" stroke="#e2e8f0"/>')
        s.append(f'<text x="{xx:.1f}" y="{py+ph+15}" text-anchor="middle" class="tick">{fv}</text>')
    for yv, lbl in [(1e-22, "10⁻²²"), (3e-22, "3e-22"), (1e-21, "10⁻²¹"), (3e-21, "3e-21")]:
        yy = syA(yv)
        s.append(f'<line x1="{px}" y1="{yy:.1f}" x2="{px+pw}" y2="{yy:.1f}" stroke="#e2e8f0"/>')
        s.append(f'<text x="{px-7}" y="{yy+3.5:.1f}" text-anchor="end" class="tick">{lbl}</text>')

    for arr, col, dash in [(s_qg, "#2563eb", ""), (s_thC, "#059669", ""), (s_thS, "#d97706", "5,3")]:
        pts = " ".join(f"{sxA(f):.1f},{syA(v):.1f}" for f, v in zip(freqs, arr))
        da = f' stroke-dasharray="{dash}"' if dash else ""
        s.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.5"{da}/>')
        for f, v in zip(freqs, arr):
            s.append(f'<circle cx="{sxA(f):.1f}" cy="{syA(v):.1f}" r="3.4" fill="{col}"/>')

    s.append(f'<rect x="{px+pw-195}" y="{py+10}" width="187" height="60" rx="5" fill="#ffffff" stroke="#cbd5e1"/>')
    s.append(f'<line x1="{px+pw-187}" y1="{py+24}" x2="{px+pw-167}" y2="{py+24}" stroke="#2563eb" stroke-width="2.5"/>')
    s.append(f'<text x="{px+pw-161}" y="{py+28}" class="legend">VZ Signal S_QG¹/² (α=1)</text>')
    s.append(f'<line x1="{px+pw-187}" y1="{py+41}" x2="{px+pw-167}" y2="{py+41}" stroke="#d97706" stroke-width="2.5" stroke-dasharray="5,3"/>')
    s.append(f'<text x="{px+pw-161}" y="{py+45}" class="legend">Thermal Floor (Silica)</text>')
    s.append(f'<line x1="{px+pw-187}" y1="{py+58}" x2="{px+pw-167}" y2="{py+58}" stroke="#059669" stroke-width="2.5"/>')
    s.append(f'<text x="{px+pw-161}" y="{py+62}" class="legend">Thermal Floor (Crystalline)</text>')

    s.append(f'<text x="{px+pw/2}" y="{py+ph+36}" text-anchor="middle" class="axis-label">Operating Sideband Frequency f [MHz] (f₀ = c/2L = 30 MHz)</text>')
    s.append(f'<text x="18" y="{py+ph/2}" text-anchor="middle" transform="rotate(-90 18 {py+ph/2})" class="axis-label">Length Noise ASD [m / √Hz]</text>')

    # --- Panel B: 100-hour 5-sigma alpha_min bar chart across Models I-IV ---
    qx, qy, qw, qh = 545, 92, 395, 265
    s.append(f'<text x="{qx}" y="{qy-12}" class="panel-title">(b) 100-Hour 5σ Reach α_min (Lower = More Sensitive)</text>')
    s.append(f'<rect x="{qx}" y="{qy}" width="{qw}" height="{qh}" fill="#f8fafc" stroke="#cbd5e1"/>')

    # Grouped horizontal/vertical log bars for Models I, II, III, IV
    models_b = [
        ("Model I\nFlat VZ",    4.63e-8, 1.15e-1, 2.56e-1, 2.51e-2),
        ("Model II\nFP / F",    1.33e-5, 1.15e-1, 2.56e-1, 2.51e-2),
        ("Model III\nIR (f/f₀)²", 1.62e-3, 1.24e-1, 9.00e-1, 8.81e-2),
        ("Model IV\nFP + IR",   4.65e-1, 1.24e-1, 9.00e-1, 8.81e-2),
    ]
    lyB1, lyB2 = -8.5, 0.5  # log10(alpha) from 3e-9 to 3.0
    def syB(v): return qy + ph - (math.log10(v) - lyB1) / (lyB2 - lyB1) * ph

    # alpha = 1 line
    y_a1 = syB(1.0)
    s.append(f'<line x1="{qx}" y1="{y_a1:.1f}" x2="{qx+qw}" y2="{y_a1:.1f}" stroke="#dc2626" stroke-width="1.5" stroke-dasharray="5,4"/>')
    s.append(f'<text x="{qx+qw-6}" y="{y_a1-5:.1f}" text-anchor="end" style="font-size:9.5px;font-weight:700;fill:#991b1b">Natural Benchmark α_VZ = 1</text>')

    for exp in [-8, -6, -4, -2, 0]:
        yy = syB(10.0**exp)
        s.append(f'<line x1="{qx}" y1="{yy:.1f}" x2="{qx+qw}" y2="{yy:.1f}" stroke="#e2e8f0"/>')
        lbl = "1" if exp == 0 else f"10^{exp}"
        s.append(f'<text x="{qx-7}" y="{yy+3.5:.1f}" text-anchor="end" class="tick">{lbl}</text>')

    bar_cols = ["#475569", "#f59e0b", "#94a3b8", "#0284c7"]
    grp_w = qw / 4.0
    for gi, (mlbl, v1, v2, v3, v4) in enumerate(models_b):
        gx = qx + gi * grp_w + 14
        bw = 16
        for bi, val in enumerate([v1, v2, v3, v4]):
            bx = gx + bi * (bw + 2)
            by = syB(val)
            # Bars extend DOWN from alpha=1? No, standard bars from top (y=syB(3)) down to reach, OR from bottom up?
            # Standard: draw marker + bar from top (alpha=3) down to alpha_min showing EXCLUSION depth!
            top_y = qy + 2
            s.append(f'<rect x="{bx:.1f}" y="{top_y:.1f}" width="{bw}" height="{max(2, by-top_y):.1f}" rx="2" fill="{bar_cols[bi]}" opacity="0.88"/>')
        l1, l2 = mlbl.split("\n")
        cx = qx + (gi + 0.5) * grp_w
        s.append(f'<text x="{cx:.1f}" y="{qy+qh+13}" text-anchor="middle" style="font-size:9.5px;font-weight:700;fill:#1e293b">{escape(l1)}</text>')
        s.append(f'<text x="{cx:.1f}" y="{qy+qh+25}" text-anchor="middle" style="font-size:8.8px;fill:#64748b">{escape(l2)}</text>')

    # Legend Panel B
    s.append(f'<rect x="{qx+qw-188}" y="{qy+qh-74}" width="180" height="66" rx="5" fill="#ffffff" stroke="#cbd5e1"/>')
    for idx, (col, txt) in enumerate([
        ("#475569", "LIGO O4 (4 km FP)"),
        ("#f59e0b", "Holometer (40 m)"),
        ("#94a3b8", "GQuEST Homodyne (5 m)"),
        ("#0284c7", "GQuEST SPC (26.4× faster!)"),
    ]):
        ly = qy + qh - 62 + idx * 15
        s.append(f'<rect x="{qx+qw-180}" y="{ly-7}" width="11" height="10" rx="2" fill="{col}"/>')
        s.append(f'<text x="{qx+qw-164}" y="{ly+1}" style="font-size:9.8px;fill:#1e293b">{escape(txt)}</text>')

    s.append(f'<text x="498" y="{qy+qh/2}" text-anchor="middle" transform="rotate(-90 498 {qy+qh/2})" class="axis-label">5σ Exclusion Depth α_min (100 h)</text>')

    s.append('</svg>')
    save_svg("fig5_gquest_noise_budget.svg", "\n".join(s))


# =============================================================================
# FIGURE 6: Phase I0 — Direct Challenge to 'Space as a Medium'
# =============================================================================
def gen_fig6():
    w, h = 980, 470
    s = [svg_header(w, h, "Phase I0 Direct Challenge to Space as a Medium: Lorentz-Covariant PDE Consistency vs Collins Estimate & Toy RG Flows")]
    s.append('<text x="28" y="34" class="title">Figure 6 — Challenging "Space as a Medium": Covariant PDE Consistency vs Collins Estimate &amp; Toy RG Flows (Phase I0)</text>')
    s.append('<text x="28" y="53" class="subtitle">sim/i0_medium_challenge.cpp (A1/A2/A8/A9): 1D PDE consistency 0.999982 · Collins integral -2/3 (model-dependent) · toy RG threshold γ_LV ≈ 0.71–0.89</text>')

    # --- Panel A: Emergent Lorentz Contraction & Time Dilation in Single-Field Medium PDE ---
    px, py, pw, ph = 78, 92, 390, 265
    s.append(f'<text x="{px}" y="{py-12}" class="panel-title">(a) Covariant 1D Sine–Gordon PDE: SR Consistency (0.99998)</text>')
    s.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="#f8fafc" stroke="#cbd5e1"/>')

    def sxA(v): return px + (v / 0.90) * pw
    def syA(y): return py + ph - ((y - 0.4) / 1.55) * ph

    for vv in [0.0, 0.2, 0.4, 0.6, 0.8]:
        xx = sxA(vv)
        s.append(f'<line x1="{xx:.1f}" y1="{py}" x2="{xx:.1f}" y2="{py+ph}" stroke="#e2e8f0"/>')
        s.append(f'<text x="{xx:.1f}" y="{py+ph+15}" text-anchor="middle" class="tick">{vv:.1f} c_s</text>')
    for yv in [0.6, 0.8, 1.0, 1.2, 1.4, 1.6, 1.8]:
        yy = syA(yv)
        s.append(f'<line x1="{px}" y1="{yy:.1f}" x2="{px+pw}" y2="{yy:.1f}" stroke="#e2e8f0"/>')
        s.append(f'<text x="{px-7}" y="{yy+3.5:.1f}" text-anchor="end" class="tick">{yv:.1f}</text>')

    # Smooth exact SR reference curves (gamma and 1/gamma)
    pts_g = " ".join(f"{sxA(v):.1f},{syA(1.0/math.sqrt(1-v*v)):.1f}" for v in [i*0.02 for i in range(43)])
    pts_ig = " ".join(f"{sxA(v):.1f},{syA(math.sqrt(1-v*v)):.1f}" for v in [i*0.02 for i in range(43)])
    s.append(f'<polyline points="{pts_g}" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="5,4"/>')
    s.append(f'<polyline points="{pts_ig}" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="5,4"/>')

    # Exact PDE measured points
    vs = [0.0, 0.40, 0.60, 0.80]
    W_pde = [1.0000, 0.9166, 0.8000, 0.6001]
    T_pde = [1.0000, 1.0912, 1.2502, 1.6673]
    for v, wv, tv in zip(vs, W_pde, T_pde):
        s.append(f'<circle cx="{sxA(v):.1f}" cy="{syA(tv):.1f}" r="5" fill="#2563eb"/>')
        s.append(f'<rect x="{sxA(v)-4.5:.1f}" y="{syA(wv)-4.5:.1f}" width="9" height="9" fill="#059669"/>')
    # Broken Lorentz point with substrate cutoff a/W_0 = 0.25 at v = 0.80
    s.append(f'<polygon points="{sxA(0.80):.1f},{syA(0.8282)-6:.1f} {sxA(0.80)-5.5:.1f},{syA(0.8282)+5:.1f} {sxA(0.80)+5.5:.1f},{syA(0.8282)+5:.1f}" fill="#dc2626"/>')
    s.append(f'<text x="{sxA(0.80)-8:.1f}" y="{syA(0.8282)-8:.1f}" text-anchor="end" style="font-size:9.3px;font-weight:700;fill:#dc2626">a/W₀=0.25 (+38% err!)</text>')

    s.append(f'<rect x="{px+10}" y="{py+10}" width="218" height="60" rx="5" fill="#ffffff" stroke="#cbd5e1"/>')
    s.append(f'<circle cx="{px+22}" cy="{py+24}" r="4.2" fill="#2563eb"/>')
    s.append(f'<text x="{px+32}" y="{py+28}" class="legend">Breather Clock T(v)/T₀ (exact γ)</text>')
    s.append(f'<rect x="{px+18}" y="{py+37}" width="8" height="8" fill="#059669"/>')
    s.append(f'<text x="{px+32}" y="{py+45}" class="legend">Kink Width W(v)/W₀ (exact 1/γ)</text>')
    s.append(f'<line x1="{px+16}" y1="{py+58}" x2="{px+29}" y2="{py+58}" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4,3"/>')
    s.append(f'<text x="{px+32}" y="{py+62}" class="legend">Exact Special Relativity (drag=0)</text>')

    s.append(f'<text x="{px+pw/2}" y="{py+ph+36}" text-anchor="middle" class="axis-label">Defect Velocity Through Absolute Medium v / c_s</text>')
    s.append(f'<text x="20" y="{py+ph/2}" text-anchor="middle" transform="rotate(-90 20 {py+ph/2})" class="axis-label">Measured Ratio vs Rest Value</text>')

    # --- Panel B: Toy 1-loop RG flows & naturalness estimate (model-dependent) vs GW170817 ---
    qx, qy, qw, qh = 545, 92, 395, 265
    s.append(f'<text x="{qx}" y="{qy-12}" class="panel-title">(b) Toy RG Flows &amp; Collins Estimate vs GW170817</text>')
    s.append(f'<rect x="{qx}" y="{qy}" width="{qw}" height="{qh}" fill="#f8fafc" stroke="#cbd5e1"/>')

    # Horizontal log bar chart comparing final dc(IR) across mechanisms from dc(M_Pl) = 0.10
    mechs = [
        ("Perturb. Gravity (frozen!)", 8.53e-2, "#dc2626"),
        ("SM QED (running α_EM)",      7.54e-2, "#ea580c"),
        ("Collins 1-Loop est. (a→0) [NAT/ASSUMED]", 2.11e-3, "#b91c1c"),
        ("SM QCD (running α_s)",       6.13e-4, "#d97706"),
        ("Toy Strong CFT (γ_LV = 0.50)",   9.05e-10, "#ca8a04"),
        ("Toy Strong CFT (γ_LV = 0.90)",   3.33e-16, "#059669"),
        ("Toy Strong CFT (γ_LV = 1.00)",   8.20e-18, "#0284c7"),
    ]
    lx1, lx2 = -18.5, 0.0
    def sxB(v): return qx + (math.log10(v) - lx1) / (lx2 - lx1) * qw

    # GW170817 canonical asymmetric bound: -3e-15 <= (c_g - c)/c <= +7e-16 (ledger §1).
    # Bars are unsigned magnitudes, so the bound is shown as three magnitude regions:
    #   |dc/c| <= 7e-16           : inside the interval for either sign (green)
    #   7e-16 < |dc/c| <= 3e-15   : sign-dependent compatibility (amber)
    #   |dc/c| > 3e-15            : outside the interval for either sign (unshaded)
    x_up = sxB(7.0e-16)
    x_lo = sxB(3.0e-15)
    s.append(f'<rect x="{qx}" y="{qy}" width="{x_up-qx:.1f}" height="{qh}" fill="#dcfce7" opacity="0.6"/>')
    s.append(f'<rect x="{x_up:.1f}" y="{qy}" width="{x_lo-x_up:.1f}" height="{qh}" fill="#fef3c7" opacity="0.8"/>')
    s.append(f'<line x1="{x_up:.1f}" y1="{qy}" x2="{x_up:.1f}" y2="{qy+qh}" stroke="#059669" stroke-width="2" stroke-dasharray="5,4"/>')
    s.append(f'<line x1="{x_lo:.1f}" y1="{qy}" x2="{x_lo:.1f}" y2="{qy+qh}" stroke="#d97706" stroke-width="2" stroke-dasharray="5,4"/>')
    s.append(f'<text x="{x_lo+5:.1f}" y="{qy+15}" style="font-size:9.3px;font-weight:700;fill:#065f46">GW170817: −3×10⁻¹⁵ ≤ (c_g − c)/c ≤ +7×10⁻¹⁶</text>')

    for exp in [-18, -15, -12, -9, -6, -3, 0]:
        xx = sxB(10.0**exp)
        s.append(f'<line x1="{xx:.1f}" y1="{qy}" x2="{xx:.1f}" y2="{qy+qh}" stroke="#e2e8f0"/>')
        lbl = "1" if exp == 0 else f"10^{exp}"
        s.append(f'<text x="{xx:.1f}" y="{qy+qh+15}" text-anchor="middle" class="tick">{lbl}</text>')

    row_step = (qh - 28) / len(mechs)
    for idx, (lbl, val, col) in enumerate(mechs):
        ry = qy + 24 + idx * row_step
        xval = sxB(val)
        s.append(f'<rect x="{qx+1}" y="{ry:.1f}" width="{max(3, xval-qx-1):.1f}" height="{row_step-10:.1f}" rx="3" fill="{col}" opacity="0.82"/>')
        s.append(f'<text x="{qx+6}" y="{ry+row_step-14:.1f}" style="font-size:9.5px;font-weight:700;fill:#0f172a">{escape(lbl)}</text>')
        tx = min(qx + qw - 4, xval + 4)
        anchor = "start" if xval < qx + qw - 62 else "end"
        if anchor == "end": tx = xval - 5
        tcol = "#ffffff" if anchor == "end" else "#334155"
        s.append(f'<text x="{tx:.1f}" y="{ry+row_step-14:.1f}" text-anchor="{anchor}" class="mono" style="font-size:8.8px;font-weight:700;fill:{tcol}">{val:.1e}</text>')

    s.append(f'<text x="{qx+qw/2}" y="{qy+qh+36}" text-anchor="middle" class="axis-label">IR Speed Splitting |c₁ − c₂| / c (toy flows from 10% UV Splitting)</text>')
    s.append(f'<text x="28" y="{h-40}" class="subtitle">Shading (unsigned |Δc/c|): green ≤ 7×10⁻¹⁶ inside the GW170817 interval for either sign · amber 7×10⁻¹⁶–3×10⁻¹⁵ sign-dependent · unshaded &gt; 3×10⁻¹⁵ outside for either sign.</text>')
    s.append(f'<text x="28" y="{h-25}" class="subtitle">GW170817 bounds (c_g − c)/c; applying it to generic species-speed splitting assumes a model-dependent identification with the gravity–photon speed difference.</text>')
    s.append(f'<text x="28" y="{h-10}" class="subtitle">Toy RG flows and the Collins estimate are illustrative, not model-independent predictions. Earlier versions quoted γ_LV ≥ 0.894 from the superseded 4.1×10⁻¹⁶ estimate.</text>')
    s.append('</svg>')
    save_svg("fig6_medium_challenge.svg", "\n".join(s))


# =============================================================================
# FIGURE 7: Phase I2 — End-to-End BMV Engineering (Diamagnetism, HD & Rescue)
# =============================================================================
def gen_fig7():
    w, h = 980, 420
    s = [svg_header(w, h, "Phase I2 End-to-End BMV Engineering: Diamagnetic Wall, Humpty-Dumpty and Rescued Envelope")]
    s.append('<text x="28" y="34" class="title">Figure 7 — End-to-End BMV Engineering: Diamagnetic Wall, Humpty–Dumpty &amp; Rescued Protocols (Phase I2)</text>')
    s.append('<text x="28" y="53" class="subtitle">Verified by sim/i2_bmv_stern_gerlach.cpp (m = 10⁻¹⁴ kg diamond, Δx = 100 μm, 50 μm shield, combined with G2 gas &amp; blackbody Lindblad)</text>')

    # --- Panel A: Humpty-Dumpty Visibility C_HD vs Magnetic-Gradient Noise eps_B ---
    px, py, pw, ph = 78, 92, 390, 265
    s.append(f'<text x="{px}" y="{py-12}" class="panel-title">(a) Humpty–Dumpty Visibility C_HD vs B-Gradient Noise ε_B</text>')
    s.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="#f8fafc" stroke="#cbd5e1"/>')

    lx1, lx2 = -11.0, -7.5
    def sxA(e): return px + (math.log10(e) - lx1) / (lx2 - lx1) * pw
    def syA(c): return py + ph - (c / 1.08) * ph

    # 90% threshold
    y90 = syA(0.90)
    s.append(f'<line x1="{px}" y1="{y90:.1f}" x2="{px+pw}" y2="{y90:.1f}" stroke="#059669" stroke-width="1.5" stroke-dasharray="5,4"/>')
    s.append(f'<text x="{px+pw-8}" y="{y90-5:.1f}" text-anchor="end" style="font-size:9.3px;font-weight:700;fill:#065f46">Target C_HD ≥ 0.90</text>')

    for exp in [-11, -10, -9, -8]:
        xx = sxA(10.0**exp)
        s.append(f'<line x1="{xx:.1f}" y1="{py}" x2="{xx:.1f}" y2="{py+ph}" stroke="#e2e8f0"/>')
        s.append(f'<text x="{xx:.1f}" y="{py+ph+15}" text-anchor="middle" class="tick">10^{exp}</text>')
    for cv in [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]:
        yy = syA(cv)
        s.append(f'<line x1="{px}" y1="{yy:.1f}" x2="{px+pw}" y2="{yy:.1f}" stroke="#e2e8f0"/>')
        s.append(f'<text x="{px-7}" y="{yy+3.5:.1f}" text-anchor="end" class="tick">{cv:.1f}</text>')

    # Exact formula for curves: m0=1e-14, w0=2*pi*1e4, dx=1e-4, tsp=0.28
    HBAR = 1.054571817e-34; m0 = 1e-14; w0 = 2*math.pi*1e4; dx = 1e-4; tsp = 0.28
    def chd(eps, nb):
        dz = eps*dx; dp = m0*eps*(dx/tsp)
        ex = 0.25*(2*nb+1)*((m0*w0/HBAR)*dz*dz + (dp*dp)/(HBAR*m0*w0))
        return math.exp(-min(500.0, ex))

    for nb, col, lbl in [(0.0, "#0284c7", "n̄ = 0 (Ground state: ε≤2.7e-9)"),
                         (10.0, "#d97706", "n̄ = 10 (5 μK: ε≤5.8e-10)"),
                         (100.0, "#dc2626", "n̄ = 100 (48 μK: ε≤1.9e-10)")]:
        pts = " ".join(f"{sxA(10**(lx1 + (lx2-lx1)*i/60)):.1f},{syA(chd(10**(lx1 + (lx2-lx1)*i/60), nb)):.1f}" for i in range(61))
        s.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.5"/>')

    s.append(f'<rect x="{px+10}" y="{py+ph-68}" width="210" height="60" rx="5" fill="#ffffff" stroke="#cbd5e1"/>')
    for idx, (col, txt) in enumerate([
        ("#0284c7", "n̄ = 0 (Ground state, ≤2.7 ppb)"),
        ("#d97706", "n̄ = 10 (5 μK, ≤0.58 ppb)"),
        ("#dc2626", "n̄ = 100 (48 μK, ≤0.19 ppb)"),
    ]):
        ly = py + ph - 53 + idx * 17
        s.append(f'<line x1="{px+18}" y1="{ly}" x2="{px+36}" y2="{ly}" stroke="{col}" stroke-width="2.5"/>')
        s.append(f'<text x="{px+42}" y="{ly+4}" class="legend">{escape(txt)}</text>')

    s.append(f'<text x="{px+pw/2}" y="{py+ph+36}" text-anchor="middle" class="axis-label">Fractional Magnetic-Gradient Error ε_B = δ(η_B)/η_B</text>')
    s.append(f'<text x="20" y="{py+ph/2}" text-anchor="middle" transform="rotate(-90 20 {py+ph/2})" class="axis-label">Recombination Contrast C_HD</text>')

    # --- Panel B: End-to-End Shielded BMV Negativity Across Protocols ---
    qx, qy, qw, qh = 545, 92, 395, 265
    s.append(f'<text x="{qx}" y="{qy-12}" class="panel-title">(b) Full End-to-End BMV Negativity N_total (G2 + I2)</text>')
    s.append(f'<rect x="{qx}" y="{qy}" width="{qw}" height="{qh}" fill="#f8fafc" stroke="#cbd5e1"/>')

    protos = [
        ("RESCUED B: ¹⁴N Nuc (10s) + 2e-14kg", 0.4155, "#059669"),
        ("Ideal G2 Baseline (no SG/HD loss)",  0.3203, "#64748b"),
        ("RESCUED A: 1500T/m + ¹²C + Cryo",    0.1778, "#0284c7"),
        ("GS CM + ¹²C(1s) + 0.28s (marginal)", 0.0168, "#d97706"),
        ("Fast saddle + NV(0.5s) (ERASED)",    0.0037, "#dc2626"),
        ("Poor B-stab (1e-8) / n̄=10 (ZERO)",   0.0002, "#991b1b"),
    ]
    def sxB(n): return qx + (n / 0.48) * qw
    x05 = sxB(0.05)
    s.append(f'<rect x="{x05:.1f}" y="{qy}" width="{qx+qw-x05:.1f}" height="{qh}" fill="#dcfce7" opacity="0.45"/>')
    s.append(f'<line x1="{x05:.1f}" y1="{qy}" x2="{x05:.1f}" y2="{qy+qh}" stroke="#059669" stroke-width="1.8" stroke-dasharray="5,4"/>')
    s.append(f'<text x="{x05+5:.1f}" y="{qy+15}" style="font-size:9.3px;font-weight:700;fill:#065f46">Detectable N ≥ 0.05</text>')

    for nv in [0.0, 0.1, 0.2, 0.3, 0.4]:
        xx = sxB(nv)
        s.append(f'<line x1="{xx:.1f}" y1="{qy}" x2="{xx:.1f}" y2="{qy+qh}" stroke="#e2e8f0"/>')
        s.append(f'<text x="{xx:.1f}" y="{qy+qh+15}" text-anchor="middle" class="tick">{nv:.1f}</text>')

    rstep = (qh - 26) / len(protos)
    for idx, (lbl, val, col) in enumerate(protos):
        ry = qy + 22 + idx * rstep
        xv = sxB(val)
        s.append(f'<rect x="{qx+1}" y="{ry:.1f}" width="{max(4, xv-qx-1):.1f}" height="{rstep-12:.1f}" rx="3" fill="{col}" opacity="0.88"/>')
        s.append(f'<text x="{qx+6}" y="{ry-2:.1f}" style="font-size:9.3px;font-weight:700;fill:#1e293b">{escape(lbl)}</text>')
        tx = xv + 5 if val < 0.35 else xv - 5
        anc = "start" if val < 0.35 else "end"
        tcol = "#1e293b" if val < 0.35 else "#ffffff"
        s.append(f'<text x="{tx:.1f}" y="{ry+rstep-16:.1f}" text-anchor="{anc}" class="mono" style="font-size:9px;font-weight:700;fill:{tcol}">{val:.4f}</text>')

    s.append(f'<text x="{qx+qw/2}" y="{qy+qh+36}" text-anchor="middle" class="axis-label">End-to-End 4×4 Entanglement Negativity N_total</text>')
    s.append('</svg>')
    save_svg("fig7_bmv_end_to_end.svg", "\n".join(s))


# =============================================================================
# FIGURE 8: Phase I1 — Cutoff-Free Mutual Info, Massive dS_2 & Combinatorial Defects
# =============================================================================
def gen_fig8():
    w, h = 980, 420
    s = [svg_header(w, h, "Phase I1 Cutoff-Free Mutual Information, Massive SJ Vacuum and Combinatorial Shapiro Delay")]
    s.append('<text x="28" y="34" class="title">Figure 8 — Cutoff-Free Causal-Set Mutual Information &amp; Combinatorial Defects (Phase I1)</text>')
    s.append('<text x="28" y="53" class="subtitle">Verified by sim/i1_curved_mutual_info_and_defects.cpp: 128/128 exact subadditivity without any UV cutoff + Axiom 4 Shapiro delay</text>')

    # --- Panel A: Cutoff-Free I_raw(A:B) vs Gap & Massive dS_2 Sign Reversal ---
    px, py, pw, ph = 78, 92, 390, 265
    s.append(f'<text x="{px}" y="{py-12}" class="panel-title">(a) Cutoff-Free I_raw(A:B) vs Gap (128/128 Subadditive!)</text>')
    s.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="#f8fafc" stroke="#cbd5e1"/>')

    gaps  = [0.01, 0.05, 0.12, 0.24]
    i_raw = [0.2688, 0.1936, 0.1278, 0.0951]
    i_sy  = [0.1795, -0.0055, 0.0514, 0.0841]

    def sxA(g): return px + (g / 0.27) * pw
    def syA(v): return py + ph - ((v + 0.04) / 0.34) * ph

    s.append(f'<line x1="{px}" y1="{syA(0):.1f}" x2="{px+pw}" y2="{syA(0):.1f}" stroke="#94a3b8" stroke-dasharray="4,3"/>')
    for gv in [0.0, 0.05, 0.10, 0.15, 0.20, 0.25]:
        xx = sxA(gv)
        s.append(f'<line x1="{xx:.1f}" y1="{py}" x2="{xx:.1f}" y2="{py+ph}" stroke="#e2e8f0"/>')
        s.append(f'<text x="{xx:.1f}" y="{py+ph+15}" text-anchor="middle" class="tick">{gv:.2f}</text>')
    for yv in [0.0, 0.05, 0.10, 0.15, 0.20, 0.25]:
        yy = syA(yv)
        s.append(f'<line x1="{px}" y1="{yy:.1f}" x2="{px+pw}" y2="{yy:.1f}" stroke="#e2e8f0"/>')
        s.append(f'<text x="{px-7}" y="{yy+3.5:.1f}" text-anchor="end" class="tick">{yv:.2f}</text>')

    pts_r = " ".join(f"{sxA(g):.1f},{syA(v):.1f}" for g, v in zip(gaps, i_raw))
    pts_s = " ".join(f"{sxA(g):.1f},{syA(v):.1f}" for g, v in zip(gaps, i_sy))
    s.append(f'<polyline points="{pts_r}" fill="none" stroke="#059669" stroke-width="2.8"/>')
    s.append(f'<polyline points="{pts_s}" fill="none" stroke="#dc2626" stroke-width="2.0" stroke-dasharray="5,4"/>')
    for g, vr, vs in zip(gaps, i_raw, i_sy):
        s.append(f'<circle cx="{sxA(g):.1f}" cy="{syA(vr):.1f}" r="4.8" fill="#059669"/>')
        s.append(f'<rect x="{sxA(g)-3.5:.1f}" y="{syA(vs)-3.5:.1f}" width="7" height="7" fill="#dc2626"/>')

    # Inset callout for massive dS_2 sign reversal
    s.append(f'<rect x="{px+pw-215}" y="{py+10}" width="207" height="78" rx="6" fill="#ffffff" stroke="#cbd5e1"/>')
    s.append(f'<circle cx="{px+pw-203}" cy="{py+24}" r="4.2" fill="#059669"/>')
    s.append(f'<text x="{px+pw-193}" y="{py+28}" class="legend">I_raw (NO cutoff, 128/128 ≥0)</text>')
    s.append(f'<rect x="{px+pw-206.5}" y="{py+37}" width="7" height="7" fill="#dc2626"/>')
    s.append(f'<text x="{px+pw-193}" y="{py+44}" class="legend">I_SY (cut: breaks subadditivity!)</text>')
    s.append(f'<line x1="{px+pw-207}" y1="{py+53}" x2="{px+pw-16}" y2="{py+53}" stroke="#e2e8f0"/>')
    s.append(f'<text x="{px+pw-205}" y="{py+67}" style="font-size:9.3px;font-weight:700;fill:#0369a1">Massive SJ (I1-1): dS₂−M₂</text>')
    s.append(f'<text x="{px+pw-205}" y="{py+80}" class="mono" style="font-size:9px;fill:#334155">m=0: +0.038 → m=5: −0.005</text>')

    s.append(f'<text x="{px+pw/2}" y="{py+ph+36}" text-anchor="middle" class="axis-label">Spacelike Gap Δx Between Sub-Diamonds A &amp; B</text>')
    s.append(f'<text x="20" y="{py+ph/2}" text-anchor="middle" transform="rotate(-90 20 {py+ph/2})" class="axis-label">Spacetime Mutual Information I(A:B)</text>')

    # --- Panel B: Combinatorial Shapiro Delay Around Causal-Set Density Defect (Axiom 4) ---
    qx, qy, qw, qh = 545, 92, 395, 265
    s.append(f'<text x="{qx}" y="{qy-12}" class="panel-title">(b) Axiom 4: Combinatorial Shapiro Delay ΔL_max/L(b)</text>')
    s.append(f'<rect x="{qx}" y="{qy}" width="{qw}" height="{qh}" fill="#f8fafc" stroke="#cbd5e1"/>')

    bs   = [0.00, 0.15, 0.30, 0.55]
    dl_m = [38.91, 23.47, 7.70, -1.21]
    def sxB(b): return qx + (b / 0.62) * qw
    def syB(y): return qy + qh - ((y + 6.0) / 50.0) * qh

    s.append(f'<line x1="{qx}" y1="{syB(0):.1f}" x2="{qx+qw}" y2="{syB(0):.1f}" stroke="#94a3b8" stroke-dasharray="4,3"/>')
    for bv in [0.0, 0.1, 0.2, 0.3, 0.4, 0.5]:
        xx = sxB(bv)
        s.append(f'<line x1="{xx:.1f}" y1="{qy}" x2="{xx:.1f}" y2="{qy+qh}" stroke="#e2e8f0"/>')
        s.append(f'<text x="{xx:.1f}" y="{qy+qh+15}" text-anchor="middle" class="tick">{bv:.1f}</text>')
    for yv in [0, 10, 20, 30, 40]:
        yy = syB(yv)
        s.append(f'<line x1="{qx}" y1="{yy:.1f}" x2="{qx+qw}" y2="{yy:.1f}" stroke="#e2e8f0"/>')
        s.append(f'<text x="{qx-7}" y="{yy+3.5:.1f}" text-anchor="end" class="tick">+{yv}%</text>')

    # Smooth analytical prediction curve
    pts_an = " ".join(f"{sxB(b):.1f},{syB(100.0*(math.sqrt(1.0 + 0.80*math.exp(-0.5*b*b/(0.15*0.15))) - 1.0)):.1f}"
                      for b in [0.60*i/50 for i in range(51)])
    s.append(f'<polyline points="{pts_an}" fill="none" stroke="#6366f1" stroke-width="2.2" stroke-dasharray="5,4"/>')
    pts_dm = " ".join(f"{sxB(b):.1f},{syB(y):.1f}" for b, y in zip(bs, dl_m))
    s.append(f'<polyline points="{pts_dm}" fill="none" stroke="#0284c7" stroke-width="2.6"/>')
    for b, y in zip(bs, dl_m):
        s.append(f'<circle cx="{sxB(b):.1f}" cy="{syB(y):.1f}" r="5" fill="#0284c7"/>')

    s.append(f'<rect x="{qx+qw-220}" y="{qy+10}" width="212" height="66" rx="6" fill="#ffffff" stroke="#cbd5e1"/>')
    s.append(f'<circle cx="{qx+qw-208}" cy="{qy+24}" r="4.2" fill="#0284c7"/>')
    s.append(f'<text x="{qx+qw-198}" y="{qy+28}" class="legend">Longest-Chain Delay ΔL_max/L</text>')
    s.append(f'<line x1="{qx+qw-213}" y1="{qy+42}" x2="{qx+qw-201}" y2="{qy+42}" stroke="#6366f1" stroke-width="2.2" stroke-dasharray="4,3"/>')
    s.append(f'<text x="{qx+qw-198}" y="{qy+46}" class="legend">Analytical √(1 + A·e^(-b²/2w²)) − 1</text>')
    s.append(f'<text x="{qx+qw-210}" y="{qy+65}" style="font-size:9.1px;font-weight:700;fill:#0f766e">Axiom 2-3 Walk: E=√(p²+θ₀²) (0.59%)</text>')

    s.append(f'<text x="{qx+qw/2}" y="{qy+qh+36}" text-anchor="middle" class="axis-label">Impact Parameter b From Causal-Set Density Lump</text>')
    s.append(f'<text x="498" y="{qy+qh/2}" text-anchor="middle" transform="rotate(-90 498 {qy+qh/2})" class="axis-label">Proper-Time Chain Delay [%]</text>')

    s.append('</svg>')
    save_svg("fig8_curved_mi_and_defects.svg", "\n".join(s))


if __name__ == "__main__":
    gen_fig1()
    gen_fig2()
    gen_fig3()
    gen_fig4()
    gen_fig5()
    gen_fig6()
    gen_fig7()
    gen_fig8()
    print("All 8 SVG figures generated successfully.")
