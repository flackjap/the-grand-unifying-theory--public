#!/usr/bin/env python3
"""B2 analysis of the dense M-FLS branch (pure standard library; no numpy needed).

Usage:  python3 -I sim/lab/b2_analyze.py data/lab > data/lab/b2_summary.txt

Reads   b2_mfls_branch.csv, b2_branch_thr1e-7.csv, b2_refine.csv, b2_source_match.csv, b2_lowp.csv,
        b2_subnormal.csv, b2_convergence.csv, b2_scan.csv, b2_prec.csv (r2), b2_diag.txt
Prints  summary checks used in research/track-b/B2_MFLS_BRANCH_CRITERIA.md

Convention: a row is "valid" if the central solve AND both derivative-stencil solves reached the outer cut
and no shooting integration ended in RMAX/FAIL (column `valid`).  All precision statistics below use valid
rows only; invalid rows are counted and listed, never silently included.
Sign statements are made AT SAMPLED POINTS ONLY, about COMPUTED values (finite-difference slopes are
estimates of the exact derivatives, with empirical, uncertified error).  Section 4 gives a conditional
(Lipschitz) statement about the gaps between samples; r2: the analysed gaps include the two exact
interval-end solves and the gaps containing omega=0.22 and 0.95, and the regular-branch, error (eta) and
Lipschitz premises are explicit.  It is not a proof.  Section 11 (r2) is the per-region precision control.
r3: Section 4 adds explicit position-error margins (P-pos) and an outer pool point on each side (review
B2-R2-02); Section 12 compares the low-omega data with the consistently normalized Levin-Rubakov large-charge
estimate (B2-R2-01); Section 13 lists the extent of the VALID samples (B2-R2-03).
"""
import csv
import math
import os
import sys

d = sys.argv[1] if len(sys.argv) > 1 else "data/lab"


def load(name):
    with open(os.path.join(d, name)) as fh:
        rows = list(csv.DictReader(fh))
    out = []
    for r in rows:
        rr = {}
        for k, v in r.items():
            try:
                rr[k] = float(v)
            except ValueError:
                rr[k] = v
        out.append(rr)
    return out


br = load("b2_mfls_branch.csv")
b7 = load("b2_branch_thr1e-7.csv")
rf = load("b2_refine.csv")
mt = load("b2_source_match.csv")
lp = load("b2_lowp.csv")
sb = load("b2_subnormal.csv")
cv = load("b2_convergence.csv")
sc = load("b2_scan.csv")
IN = lambda r: 0.22 <= r["omega"] <= 0.95  # noqa: E731


def valid(rows):
    return [r for r in rows if r["valid"] == 1]


print("=== 0. Validity (central cut + both stencil cuts + no unclassified shooting integrations) ===")
for name, rows in [("branch", br), ("branch thr1e-7", b7), ("refine", rf), ("lowp", lp), ("subnormal", sb)]:
    bad = [r for r in rows if r["valid"] != 1]
    inbad = [r for r in bad if IN(r)]
    print(f"{name:15s}: rows={len(rows)}, valid={len(rows) - len(bad)}, invalid={len(bad)} "
          f"(inside [0.22,0.95]: {len(inbad)}); unclassified shooting integrations total="
          f"{int(sum(r['n_unclassified'] for r in rows))}")
    if bad:
        cut_c = sum(1 for r in bad if r["cut_ok"] != 1)
        cut_s = sum(1 for r in bad if r["cut_ok_plus"] != 1 or r["cut_ok_minus"] != 1)
        print(f"   failed central cuts={cut_c}, rows with a failed stencil cut={cut_s}; "
              f"omega of invalid rows in [{min(r['omega'] for r in bad):.6f}, {max(r['omega'] for r in bad):.6f}]")
mv = valid(mt)
print(f"source match: rows={len(mt)}, valid={len(mv)}")
with open(os.path.join(d, "b2_diag.txt")) as fh:
    diag = [ln.strip() for ln in fh if ln.strip()]
print("integration-failure diagnostics per run (b2_diag.txt):")
for ln in diag:
    print("   " + ln)

print("\n=== 1. Sampling ===")
for name, rows in [("branch", br), ("refine", rf)]:
    w = [r["omega"] for r in rows]
    inr = [r for r in rows if IN(r)]
    gaps = [w[i + 1] - w[i] for i in range(len(w) - 1) if 0.22 <= w[i] and w[i + 1] <= 0.95]
    print(f"{name}: points={len(rows)}, omega in [{min(w):.12f}, {max(w):.8f}], in [0.22,0.95]: {len(inr)}, "
          f"max omega gap inside = {max(gaps):.5f}")
print(f"branch: omega<0.22: {sum(1 for r in br if r['omega'] < 0.22)}, omega>0.95: "
      f"{sum(1 for r in br if r['omega'] > 0.95)}, sigma(0)<0.01: {sum(1 for r in br if r['sigma0'] < 0.01)}")
print(f"min sigma(0): branch {min(r['sigma0'] for r in br):.6e}; lowp {min(r['sigma0'] for r in lp):.10e} "
      f"(omega = {min(r['omega'] for r in lp):.12f}); subnormal control {min(r['sigma0'] for r in sb):.6e} "
      f"(omega = {min(r['omega'] for r in sb):.10f})")

print("\n=== 2. Criteria AT SAMPLED POINTS (valid rows) ===")
for name, rows in [("branch", br), ("refine", rf), ("lowp", lp), ("subnormal", sb), ("branch thr1e-7", b7)]:
    v = valid(rows)
    vin = [r for r in v if IN(r)]
    s = f"{name:15s}: valid={len(v)}; all E/Q<1: {all(r['E_over_Q'] < 1 for r in v)}; " \
        f"all local dQ/dw<0: {all(r['dQ_domega_local'] < 0 for r in v)}"
    if vin:
        mx = max(vin, key=lambda r: r["dQ_domega_local"])
        s += f"; in [0.22,0.95]: n={len(vin)}, min 1-E/Q={1 - max(r['E_over_Q'] for r in vin):.6f}, " \
             f"least negative dQ/dw={mx['dQ_domega_local']:.4f} at omega={mx['omega']:.5f}"
    print(s)
for name, rows in [("branch", br), ("refine", rf)]:
    w = [r["omega"] for r in rows]
    Q = [r["Q"] for r in rows]
    g = [r for r in rows if not math.isnan(r["dQ_domega_grid"])]
    print(f"{name}: omega strictly increasing in sample order: {all(w[i+1] > w[i] for i in range(len(w)-1))}; "
          f"Q strictly decreasing: {all(Q[i+1] < Q[i] for i in range(len(Q)-1))}; "
          f"min local domega/dlnp = {min(r['domega_dlnp'] for r in rows):.4e}; "
          f"all grid dQ/dw<0: {all(r['dQ_domega_grid'] < 0 for r in g)}")
relin = [abs(r["dQ_domega_grid"] / r["dQ_domega_local"] - 1) for r in br
         if not math.isnan(r["dQ_domega_grid"]) and IN(r)]
relrf = [abs(r["dQ_domega_grid"] / r["dQ_domega_local"] - 1) for r in rf if not math.isnan(r["dQ_domega_grid"])]
print(f"max |grid/local - 1|: branch inside [0.22,0.95] = {max(relin):.3e}; refine = {max(relrf):.3e}")
print(f"E/Q > omega at every branch/refine/lowp point (D1): "
      f"{all(r['E_over_Q'] > r['omega'] for r in br + rf + lp)}")
print(f"max E/Q on branch = {max(r['E_over_Q'] for r in br):.10f} at omega = "
      f"{max(br, key=lambda r: r['E_over_Q'])['omega']:.8f}")

print("\n=== 3. Lowp: centered slopes and identity residuals (archived; B2-03) ===")
lv = valid(lp)
print(f"rows={len(lp)}, valid={len(lv)}, all dQ/dw<0: {all(r['dQ_domega_local'] < 0 for r in lv)}, "
      f"max |rel identity residual| = {max(abs(r['dE_minus_w_dQ_rel']) for r in lv):.3e}")
print("consistency of the slope with the observed scaling Q*w^2 ~ K: (dQ/dw) / (-2 Q / w) "
      "[=1 iff dlnQ/dlnw = -2]")
for r in lp[:3] + lp[len(lp)//2:len(lp)//2+1] + lp[-3:]:
    print(f"   omega={r['omega']:.6f}  dQ/dw={r['dQ_domega_local']:.6e}  ratio={r['dQ_domega_local']/(-2*r['Q']/r['omega']):.5f}")
print("subnormal control (p=1e-300..1e-312 x rtol 1e-10,1e-11,1e-12):")
for r in sb:
    print(f"   rtol={r['rtol']:.0e} sigma0={r['sigma0']:.3e} omega={r['omega']:.12f} Q={r['Q']:.6f} "
          f"E/Q={r['E_over_Q']:.10f} dQ/dw={r['dQ_domega_local']:.6e} resid={r['dE_minus_w_dQ_rel']:+.2e} "
          f"valid={int(r['valid'])}")
for p in sorted(set(r["p"] for r in sb)):
    g = [r for r in sb if r["p"] == p]
    print(f"   p={p:.0e}: rtol spread rel. omega={(max(r['omega'] for r in g)-min(r['omega'] for r in g))/g[0]['omega']:.2e}"
          f", rel. Q={(max(r['Q'] for r in g)-min(r['Q'] for r in g))/g[0]['Q']:.2e}")

print("\n=== 4. Between samples: CONDITIONAL statement (not a proof; r2 rewrite, review B2-R1-01) ===")
print("Pool = valid sampled rows PLUS the two exact interval-end solves omega=0.22, 0.95 (b2_prec.csv, base).")
print("Every gap [w_i, w_{i+1}] of the pool that intersects [0.22,0.95] is analysed (including the gaps that")
print("contain the interval ends), so the analysed gaps cover the whole closed interval.")
print("Premises: P-reg (a C^1 branch p -> (omega,Q,E) exists for every p in the analysed range and is the")
print("continuation of the sampled solutions); P-err(eta) (the TRUE slope and domega/dlnp at each sample lie")
print("within relative eta of the computed value, the TRUE 1-E/Q within absolute eta_m, and computed omega and")
print("ln p positions are exact to within the same margins); P-Lip(K) (inside every analysed gap the true")
print("quantity is Lipschitz with constant <= K * L_obs, L_obs = largest finite-difference variation observed")
print("over the analysed gaps).  Under all three, no sign change / turning point / E/Q=1 crossing occurs on")
print("[0.22,0.95] if K < K_max = min over gaps of L_req(eta)/L_obs.  The premises are NOT established; the")
print("eta values below are assumed, and the empirical changes of Sec. 11 are not certified bounds.")
pr_all = load("b2_prec.csv")
endp = [dict(r) for r in pr_all if str(r["tag"]).startswith("endpoint") and r["setting"] == "base"]
for r in endp:
    r["dQ_domega_local"] = r["dQ_domega"]
print("exact-end solves (base): " + "; ".join(
    f"omega={r['omega']:.15f} valid={int(r['valid'])} dQ/dw={r['dQ_domega']:.6f} E/Q={r['E_over_Q']:.9f} "
    f"domega/dlnp={r['domega_dlnp']:.6e}" for r in endp))


def gap_analysis_r2(name, rows, etas=(0.0, 1e-6, 1e-4, 1e-2), etams=(0.0, 1e-6, 1e-4)):
    """r2 construction, kept unchanged for comparison (exact-abscissa premise; gaps that intersect [0.22,0.95])."""
    pool = sorted(valid(rows) + [r for r in endp if r["valid"] == 1], key=lambda r: r["p"])
    assert all(pool[i + 1]["omega"] > pool[i]["omega"] for i in range(len(pool) - 1)), "omega not increasing"
    G = [i for i in range(len(pool) - 1) if pool[i + 1]["omega"] > 0.22 and pool[i]["omega"] < 0.95]
    lo, hi = pool[G[0]]["omega"], pool[G[-1] + 1]["omega"]
    print(f"  {name}: {len(G)} analysed gaps over {len(G) + 1} pool points, covering [{lo:.15f}, {hi:.15f}] "
          f"(contains [0.22,0.95]: {lo <= 0.22 and hi >= 0.95}); max gap {max(pool[i+1]['omega'] - pool[i]['omega'] for i in G):.5f}")
    h = {i: pool[i + 1]["omega"] - pool[i]["omega"] for i in G}
    hl = {i: math.log(pool[i + 1]["p"]) - math.log(pool[i]["p"]) for i in G}
    s = [r["dQ_domega_local"] for r in pool]
    g = [r["domega_dlnp"] for r in pool]
    m = [1 - r["E_over_Q"] for r in pool]
    Lobs = {i: abs(s[i + 1] - s[i]) / h[i] for i in G}
    Lobs2 = {i: abs(g[i + 1] - g[i]) / hl[i] for i in G}
    Lobs3 = {i: abs(m[i + 1] - m[i]) / h[i] for i in G}
    print(f"     at all analysed gap ends: slopes < 0: {all(s[i] < 0 and s[i+1] < 0 for i in G)}; domega/dlnp > 0: "
          f"{all(g[i] > 0 and g[i+1] > 0 for i in G)}; 1-E/Q > 0: {all(m[i] > 0 and m[i+1] > 0 for i in G)}; "
          f"min 1-E/Q = {min(min(m[i], m[i+1]) for i in G):.6f}; least negative slope = "
          f"{max(max(s[i], s[i+1]) for i in G):.4f}")
    for eta in etas:
        Kg = min((1 - eta) * (abs(s[i]) + abs(s[i + 1])) / h[i] for i in G) / max(Lobs.values())
        Kl = min((1 - eta) * (abs(s[i]) + abs(s[i + 1])) / h[i] / max(Lobs[j] for j in G if abs(j - i) <= 1)
                 for i in G)
        Kt = min((1 - eta) * (g[i] + g[i + 1]) / hl[i] for i in G) / max(Lobs2.values())
        print(f"     eta={eta:.0e}: dQ/dw sign change: K_max global={Kg:.3f}, local(own+neighbour gaps)={Kl:.1f};"
              f" omega(p) turning: K_max global={Kt:.2f}")
    for em in etams:
        Ke = min(((m[i] - em) + (m[i + 1] - em)) / h[i] for i in G) / max(Lobs3.values())
        print(f"     eta_m={em:.0e}: E/Q=1 crossing: K_max global={Ke:.2f}")


# r3 (review B2-R2-02): explicit position-error margins.
# P-pos(eps_w, eps_lnp): the TRUE omega at each pool point lies within eps_w of the archived (printed) omega, and the
# TRUE ln p within eps_lnp of ln(printed p).  The solver's p is an exact double input, so eps_lnp only has to cover
# the printing of p: %.6e in branch/refine (|ln(p_printed/p)| <= 0.5e-6/(1-0.5e-6) < 5.1e-7) and %.12e in prec.
# The archived omega is printed with %.12f (branch/refine) or %.15f (prec), so eps_w >= 5e-13 is needed for
# printing alone; eps_w = 0 is the r2 exact-abscissa premise and is shown only for comparison.
# Upper bound on a TRUE gap width = archived width + 2 eps (lemma needs an upper bound on the true width).
# Coverage: the outermost pool points must lie outside [0.22,0.95] by more than eps_w; here they are chosen as the
# nearest pool points with margin >= MARGIN_REQ, so coverage holds for every tested eps_w <= MARGIN_REQ.
EPS_LNP_PRINT = 5.1e-7
MARGIN_REQ = 1e-5


def gap_analysis_r3(name, rows, etas=(0.0, 1e-2), etams=(0.0, 1e-4), epsws=(0.0, 1e-12, 1e-9, 1e-6)):
    pool = sorted(valid(rows) + [r for r in endp if r["valid"] == 1], key=lambda r: r["p"])
    assert all(pool[i + 1]["omega"] > pool[i]["omega"] for i in range(len(pool) - 1)), "omega not increasing"
    ilo = max(i for i in range(len(pool)) if pool[i]["omega"] <= 0.22 - MARGIN_REQ)
    ihi = min(i for i in range(len(pool)) if pool[i]["omega"] >= 0.95 + MARGIN_REQ)
    G = list(range(ilo, ihi))
    lo, hi = pool[ilo]["omega"], pool[ihi]["omega"]
    print(f"  {name}: {len(G)} analysed gaps over {len(G) + 1} pool points (exact-end solves are interior pool points);"
          f" outer points omega_lo={lo:.12f} (margin below 0.22: {0.22 - lo:.3e}), omega_hi={hi:.12f} (margin above"
          f" 0.95: {hi - 0.95:.3e}); max archived gap {max(pool[i+1]['omega'] - pool[i]['omega'] for i in G):.5f}")
    print(f"     coverage of [0.22,0.95] by the true gap chain holds under P-pos(eps_w) for eps_w < "
          f"{min(0.22 - lo, hi - 0.95):.3e} (all tested eps_w qualify)")
    h = {i: pool[i + 1]["omega"] - pool[i]["omega"] for i in G}
    hl = {i: math.log(pool[i + 1]["p"]) - math.log(pool[i]["p"]) for i in G}
    s = [r["dQ_domega_local"] for r in pool]
    g = [r["domega_dlnp"] for r in pool]
    m = [1 - r["E_over_Q"] for r in pool]
    Lobs = {i: abs(s[i + 1] - s[i]) / h[i] for i in G}      # reference scales: archived values (a definition)
    Lobs2 = {i: abs(g[i + 1] - g[i]) / hl[i] for i in G}
    Lobs3 = {i: abs(m[i + 1] - m[i]) / h[i] for i in G}
    print(f"     at all analysed gap ends: slopes < 0: {all(s[i] < 0 and s[i+1] < 0 for i in G)}; domega/dlnp > 0: "
          f"{all(g[i] > 0 and g[i+1] > 0 for i in G)}; 1-E/Q > 0: {all(m[i] > 0 and m[i+1] > 0 for i in G)}; "
          f"min 1-E/Q = {min(min(m[i], m[i+1]) for i in G):.6f}; least negative slope = "
          f"{max(max(s[i], s[i+1]) for i in G):.4f}")
    for ew in epsws:
        el = 0.0 if ew == 0.0 else EPS_LNP_PRINT
        for eta in etas:
            Kg = min((1 - eta) * (abs(s[i]) + abs(s[i + 1])) / (h[i] + 2 * ew) for i in G) / max(Lobs.values())
            Kl = min((1 - eta) * (abs(s[i]) + abs(s[i + 1])) / (h[i] + 2 * ew) / max(Lobs[j] for j in G if abs(j - i) <= 1)
                     for i in G)
            Kt = min((1 - eta) * (g[i] + g[i + 1]) / (hl[i] + 2 * el) for i in G) / max(Lobs2.values())
            print(f"     eps_w={ew:.0e} eps_lnp={el:.1e} eta={eta:.0e}: dQ/dw sign change K_max global={Kg:.3f}, "
                  f"local={Kl:.1f}; omega(p) turning K_max global={Kt:.2f}")
        for em in etams:
            Ke = min(((m[i] - em) + (m[i + 1] - em)) / (h[i] + 2 * ew) for i in G) / max(Lobs3.values())
            print(f"     eps_w={ew:.0e} eta_m={em:.0e}: E/Q=1 crossing K_max global={Ke:.2f}")


print("r2 construction (exact-abscissa premise; lower bracketing margin only ~1e-15; superseded by r3 below):")
gap_analysis_r2("branch", br)
gap_analysis_r2("refine", rf)
print("r3 construction (review B2-R2-02): outer pool point on each side with margin >= "
      f"{MARGIN_REQ:.0e}; true widths bounded by archived width + 2 eps (P-pos):")
gap_analysis_r3("branch", br)
gap_analysis_r3("refine", rf)

print("\n=== 5. Virial identities and dE/dw = w dQ/dw (valid rows) ===")
for name, rows in [("branch", br), ("branch thr1e-7", b7), ("refine", rf), ("lowp", lp), ("subnormal", sb)]:
    v = valid(rows)
    v1 = max(abs(r["vir_4piC_over_E"] - 1) for r in v)
    v2 = max(abs(r["vir_Ids_over_2Idf"] - 1) for r in v)
    v3 = max(abs(r["vir_IQ_over_Idf_plus_Iint"] - 1) for r in v)
    res = sorted(abs(r["dE_minus_w_dQ_rel"]) for r in v)
    resin = [abs(r["dE_minus_w_dQ_rel"]) for r in v if IN(r)]
    s = (f"{name:15s}: max|4piC/E-1|={v1:.2e} max|I_ds/2I_df-1|={v2:.2e} max|I_Q/(I_df+I_int)-1|={v3:.2e}; "
         f"identity rel. residual max={res[-1]:.3e} median={res[len(res)//2]:.3e}")
    if resin:
        s += f", max inside [0.22,0.95]={max(resin):.3e}"
    print(s)
# tighter cut vs base on common valid points
pairs = [(a, b) for a, b in zip(br, b7) if a["valid"] == 1 and b["valid"] == 1]
pin = [(a, b) for a, b in pairs if IN(a)]
print(f"thr 1e-7 vs base thr 1e-6 on {len(pairs)} common valid points ({len(pin)} inside [0.22,0.95]):")
for lab, pp in [("all", pairs), ("inside", pin)]:
    print(f"   {lab}: max rel change Q={max(abs(b['Q']/a['Q']-1) for a,b in pp):.2e}, "
          f"E={max(abs(b['E']/a['E']-1) for a,b in pp):.2e}, "
          f"dQ/dw={max(abs(b['dQ_domega_local']/a['dQ_domega_local']-1) for a,b in pp):.2e}")

print("\n=== 6. Source table comparison (docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md Sec. 4.1) ===")
src = [  # sigma0, omega, f0, Rrms, Q, E, E/Q, dQdw
    (0.0022, 0.21853, 0.6007, 8.211, 324.38, 121.37, 0.3742, None),
    (0.0564, 0.37612, 0.5292, 5.335, 102.78, 60.29, 0.5866, -882.6),
    (0.1422, 0.47403, 0.4694, 4.676, 63.12, 43.66, 0.6917, -405.2),
    (0.3984, 0.66397, 0.3216, 4.380, 30.08, 25.36, 0.8431, -133.7),
    (0.6805, 0.82982, 0.1693, 5.181, 15.97, 14.90, 0.9334, -75.6),
    (0.9011, 0.94858, 0.0522, 8.557, 7.49, 7.36, 0.9821, -74.4),
]
half = {"Q": 0.005, "E": 0.005, "E_over_Q": 0.00005}
print("omega   | rel.dev: sigma0      f0         R_rms      Q          E          E/Q   | dQdw ours  src")
maxdev = 0.0
exceed = []
for s, m in zip(src, mt):
    dv = [m["sigma0"] / s[0] - 1, m["f0"] / s[2] - 1, m["R_rms"] / s[3] - 1, m["Q"] / s[4] - 1, m["E"] / s[5] - 1,
          m["E_over_Q"] / s[6] - 1]
    maxdev = max(maxdev, max(abs(x) for x in dv[3:]))
    for key, sv in (("Q", s[4]), ("E", s[5]), ("E_over_Q", s[6])):
        if abs(m[key] - sv) > half[key] + 1e-12:
            exceed.append(f"{key}@{s[1]}: |diff|={abs(m[key]-sv):.5f} > half-unit {half[key]}")
    print(f"{s[1]:.5f} | " + " ".join(f"{x:+.2e}" for x in dv) + f" | {m['dQ_domega_local']:9.2f} {s[7]}")
print(f"max |rel dev| over Q, E, E/Q = {maxdev:.3e}  (target <= 5e-3)")
print(f"differences exceeding the half-unit rounding of the printed source digit ({len(exceed)}):")
for e in exceed:
    print("   " + e)

print("\n=== 7. Source dQ/dw column: mean-value-theorem bracket test ===")
print("Source dQ/dw = backward secant between consecutive members of a 10-member family (sim/e7_radial.cpp:474-477);")
print("the previous member lies in [omega_prev_tabulated, omega_i). MVT => secant in [min,max] of dQ/dw there")
print("(using sampled local slopes, branch + refine + match: a sampled range, not a rigorous enclosure).")
pts = [(r["omega"], r["dQ_domega_local"]) for r in valid(br) + valid(rf)] + \
      [(m["omega"], m["dQ_domega_local"]) for m in mt]
for k in range(1, 6):
    a, b = src[k - 1][1], src[k][1]
    vals = [y for (x, y) in pts if a - 1e-9 <= x <= b + 1e-9]
    lo, hi = min(vals), max(vals)
    ok = lo <= src[k][7] <= hi
    sec = (mt[k]["Q"] - mt[k - 1]["Q"]) / (mt[k]["omega"] - mt[k - 1]["omega"])
    print(f"omega {a:.5f}->{b:.5f}: local dQ/dw range [{lo:.1f}, {hi:.1f}] ; source {src[k][7]} inside: {ok} ;"
          f" our secant over tabulated pair = {sec:.1f}; local at {b:.5f} = {mt[k]['dQ_domega_local']:.2f}")

print("\n=== 8. Asymptotics ===")
print("low-omega end (sigma0 -> 0):  omega*ln(1/sigma0), Q*omega^2, E*omega, (E/Q)/omega, R_rms*omega, f0;")
print("C/sqrt(Q/2) in B2 normalization and C/sqrt(Q_B2) (= LPS-normalized C/sqrt(Q_LPS/2), since Q_LPS = 2 Q_B2)")
for r in lp[::3] + ([lp[-1]] if (len(lp) - 1) % 3 else []):
    L = math.log(1 / r["sigma0"])
    print(f"  sigma0={r['sigma0']:.2e} omega={r['omega']:.6f}  w*ln={r['omega']*L:.4f}  Qw2={r['Q']*r['omega']**2:.4f}"
          f"  Ew={r['E']*r['omega']:.4f}  (E/Q)/w={r['E_over_Q']/r['omega']:.4f}  Rw={r['R_rms']*r['omega']:.4f}"
          f"  f0={r['f0']:.5f}  C/sqrt(Q/2)={r['C_sigma']/math.sqrt(r['Q']/2):.4f}"
          f"  C/sqrt(Q)={r['C_sigma']/math.sqrt(r['Q']):.4f}")
print("high-omega end (eps = sqrt(1-w^2) -> 0): compare Q/eps -> 2N_SN, (1-E/Q)/eps^2 -> 1/6, dQdw*eps/w -> -2N_SN")
for r in br[-12:]:
    e = math.sqrt(1 - r["omega"] ** 2)
    print(f"  omega={r['omega']:.8f} eps={e:.5f}  Q/eps={r['Q']/e:.5f}  (1-E/Q)/eps^2={(1-r['E_over_Q'])/e**2:.6f}"
          f"  dQdw*eps/w={r['dQ_domega_local']*e/r['omega']:.4f}  valid={int(r['valid'])}")

sc2 = []
for r in valid(br):
    if r["omega"] < 0.99:
        continue
    e = math.sqrt(1 - r["omega"] ** 2)
    sc2.append(((r["Q"] / e - 22.02463608) / e ** 2, e))
print(f"epsilon^2 scaling of the deviation, valid rows with omega>=0.99 (n={len(sc2)}, eps in "
      f"[{min(x[1] for x in sc2):.4f},{max(x[1] for x in sc2):.4f}]): (Q/eps - 2N)/eps^2 in "
      f"[{min(x[0] for x in sc2):.3f}, {max(x[0] for x in sc2):.3f}]  (2N from the sn run)")

print("\n=== 9. Convergence summary (max relative change vs 'base'; VALID rows only, invalid rows excluded) ===")
base = {r["p"]: r for r in cv if r["setting"] == "base"}
print(f"base rows valid: {sum(1 for r in base.values() if r['valid'] == 1)}/{len(base)}")
order, fams = [], {}
for r in cv:
    if r["setting"] == "base":
        continue
    st = r["setting"]
    if st not in fams:
        order.append(st)
        fams[st] = {"ok": [], "bad": []}
    b = base[r["p"]]
    if r["valid"] == 1 and b["valid"] == 1:
        fams[st]["ok"].append((r["p"], abs(r["Q"] / b["Q"] - 1), abs(r["E"] / b["E"] - 1),
                               abs(r["dQ_domega"] / b["dQ_domega"] - 1), r["dQ_domega"] < 0,
                               abs(r["dE_minus_w_dQ_rel"])))
    else:
        fams[st]["bad"].append((r["p"], int(r["cut_ok"]), int(r["cut_ok_plus"]), int(r["cut_ok_minus"]),
                                r["dQ_domega"]))
for st in order:
    ok, bad = fams[st]["ok"], fams[st]["bad"]
    if ok:
        print(f"  {st:12s}: valid {len(ok)}/8  max|dQ/Q|={max(x[1] for x in ok):.2e}  max|dE/E|={max(x[2] for x in ok):.2e}"
              f"  max|d(dQdw)/dQdw|={max(x[3] for x in ok):.2e}  max|resid|={max(x[5] for x in ok):.2e}"
              f"  sign(dQdw)<0 at all valid p: {all(x[4] for x in ok)}")
    else:
        print(f"  {st:12s}: valid 0/8")
    for x in bad:
        print(f"      excluded p={x[0]:.1e}: cut_ok={x[1]} stencil(+,-)=({x[2]},{x[3]}) dQ/dw={x[4]:.4e}")

print("\n=== 10. Multiple-solution scan (numerical observation at the stated resolution) ===")
for r in sc:
    print(f"  p={r['p']:.1e} omega={r['omega']:.5f}: window w_hat in (0,{max(r['wfac']*r['omega_hat'], 2*r['A_sigma_hat_inf']):.4g}],"
          f" N={int(r['n_scan'])}, UNDER->OVER={int(r['n_under_to_over'])}, OVER->UNDER={int(r['n_over_to_under'])},"
          f" unclassified={int(r['n_unclassified'])}, omega_hat spacing = window/N = {1/r['n_scan']:.0e} of the window")

print("\n=== 11. r2 precision control (b2_prec.csv; review B2-R1-02/-05) ===")
print("Max change vs base over VALID (base, variant) pairs at EQUAL p: relative for omega, Q, E, dQ/dw,")
print("domega/dlnp; absolute for E/Q.  Empirical sensitivity to the listed settings only; not certified bounds.")
basep = {(r["tag"], r["p"]): r for r in pr_all if r["setting"] == "base"}


def region(w):
    return "low (omega<0.2)" if w < 0.2 else ("interval (0.2<=omega<=0.96)" if w <= 0.96 else "high (omega>0.96)")


for reg in ("low (omega<0.2)", "interval (0.2<=omega<=0.96)", "high (omega>0.96)"):
    keys = [k for k, b in basep.items() if region(b["omega"]) == reg]
    ws = [basep[k]["omega"] for k in keys]
    print(f"  {reg}: {len(keys)} p values, omega in [{min(ws):.9f}, {max(ws):.9f}]")
    for st in ("rtol1e-12", "thr3e-7", "delta3e-4", "tight"):
        rows = [(basep[(r["tag"], r["p"])], r) for r in pr_all if r["setting"] == st and (r["tag"], r["p"]) in keys]
        ok = [(b, r) for b, r in rows if b["valid"] == 1 and r["valid"] == 1]
        bad = [r for b, r in rows if b["valid"] == 1 and r["valid"] != 1]  # base-invalid p reported below
        if ok:
            print(f"     {st:9s}: valid pairs {len(ok)}/{len(rows)}; omega {max(abs(r['omega']/b['omega']-1) for b, r in ok):.1e}"
                  f"  Q {max(abs(r['Q']/b['Q']-1) for b, r in ok):.1e}  E {max(abs(r['E']/b['E']-1) for b, r in ok):.1e}"
                  f"  E/Q(abs) {max(abs(r['E_over_Q']-b['E_over_Q']) for b, r in ok):.1e}"
                  f"  dQ/dw {max(abs(r['dQ_domega']/b['dQ_domega']-1) for b, r in ok):.1e}"
                  f"  domega/dlnp {max(abs(r['domega_dlnp']/b['domega_dlnp']-1) for b, r in ok):.1e}"
                  f"  all slopes<0: {all(r['dQ_domega'] < 0 for b, r in ok)}")
        for r in bad:
            print(f"        excluded p={r['p']:.3e} ({st}): cut_ok={int(r['cut_ok'])} stencil=({int(r['cut_ok_plus'])},"
                  f"{int(r['cut_ok_minus'])}) f_cut_rel={r['f_cut_rel']:.3e} dQ/dw={r['dQ_domega']:.6e}")
    for k in keys:
        if basep[k]["valid"] != 1:
            b = basep[k]
            vs = ", ".join(f"{r['setting']}: valid={int(r['valid'])} cut_ok={int(r['cut_ok'])} stencil=("
                           f"{int(r['cut_ok_plus'])},{int(r['cut_ok_minus'])}) dQ/dw={r['dQ_domega']:.6e}"
                           for r in pr_all if (r["tag"], r["p"]) == k and r["setting"] != "base")
            print(f"        p={b['p']:.3e} excluded from all pairs (base row invalid: cut_ok={int(b['cut_ok'])}, "
                  f"f_cut_rel={b['f_cut_rel']:.3e}); variants: {vs}")
vtop = [r for r in pr_all if r["valid"] == 1]
rtop = max(vtop, key=lambda r: r["omega"])
print(f"  uppermost VALID prec row: p={rtop['p']:.3e} setting={rtop['setting']} omega={rtop['omega']:.15f} "
      f"E/Q={rtop['E_over_Q']:.12f} dQ/dw={rtop['dQ_domega']:.6e} f_cut_rel={rtop['f_cut_rel']:.3e}")
print(f"  sign of computed dQ/dw over ALL {len(pr_all)} prec rows (valid or not): all negative: "
      f"{all(r['dQ_domega'] < 0 for r in pr_all)}")
tb = [r for r in pr_all if r["setting"] == "base" and r["tag"] == "grid"]
ok = [r for r in tb if r["cut_ok"] == 1]
nok = [r for r in tb if r["cut_ok"] != 1]
print(f"  f-tail fraction of int r^2 f^2 at base (thr 1e-6), grid p values: central cut reached ({len(ok)}): "
      f"[{min(r['tail_frac_f2'] for r in ok):.2e}, {max(r['tail_frac_f2'] for r in ok):.2e}]; central cut missed "
      f"({len(nok)}): " + ", ".join(f"p={r['p']:.1e} f_cut_rel={r['f_cut_rel']:.3e} tail_frac={r['tail_frac_f2']:.2e}"
                                    for r in nok))

print("\n=== 12. r3: low-omega data vs the consistently normalized Levin-Rubakov large-charge estimate (B2-R2-01) ===")
print("Levin & Rubakov, arXiv:1010.0030, Eqs. (4)-(10), with V=0, h=1, phi_1=1, phi=sigma, chi=psi: their energy and")
print("charge are B2's (Q_LR = 2 w int f^2 = Q_B2; energy of the confined quanta = w Q).  Minimizing")
print("E(R) = pi Q/R + 2 pi R gives R = C = sqrt(Q/2), E = 2 sqrt(2) pi sqrt(Q), w = pi/R, hence")
print("C/sqrt(Q) = 1/sqrt(2), Q w^2 = 2 pi^2, E w = 4 pi^2, (E/Q)/w = 2, C w = pi; and, for the box ground state")
print("sin(pi r/R)/r (premise of the estimate), R_rms w = pi sqrt(1/3 - 1/(2 pi^2)).  The literal LPS formula")
print("C = sqrt(Q_LPS/2) = sqrt(Q_B2) would instead give C/sqrt(Q_B2) = 1.")
LR = {"C/sqrt(Q)": 1 / math.sqrt(2), "Q w^2": 2 * math.pi ** 2, "E w": 4 * math.pi ** 2, "(E/Q)/w": 2.0,
      "C w": math.pi, "R_rms w": math.pi * math.sqrt(1 / 3 - 1 / (2 * math.pi ** 2))}
print("   targets: " + ", ".join(f"{k} = {v:.6f}" for k, v in LR.items()))


def lrq(r):
    w = r["omega"]
    return {"C/sqrt(Q)": r["C_sigma"] / math.sqrt(r["Q"]), "Q w^2": r["Q"] * w * w, "E w": r["E"] * w,
            "(E/Q)/w": r["E_over_Q"] / w, "C w": r["C_sigma"] * w, "R_rms w": r["R_rms"] * w}


print("   relative deviation (value/target - 1) along the valid lowp rows (sorted by decreasing omega):")
lps = sorted(valid(lp), key=lambda r: -r["omega"])
devs = [(r["omega"], {k: lrq(r)[k] / LR[k] - 1 for k in LR}) for r in lps]
sel = list(range(0, len(lps), 3)) + ([len(lps) - 1] if (len(lps) - 1) % 3 else [])
for j in sel:
    r, (w, dv) = lps[j], devs[j]
    print(f"   sigma0={r['sigma0']:.2e} omega={w:.6f}  C/sqrt(Q)={lrq(r)['C/sqrt(Q)']:.6f}  " +
          "  ".join(f"{k}:{dv[k]:+.4f}" for k in LR) + f"  [vs literal LPS 1: {lrq(r)['C/sqrt(Q)'] - 1:+.4f}]")
for k in LR:
    a = [abs(dv[k]) for _, dv in devs]
    print(f"   {k:10s}: |deviation| strictly decreasing as omega decreases over the {len(a)} valid lowp rows: "
          f"{all(a[i + 1] < a[i] for i in range(len(a) - 1))}; at lowest omega {a[-1]:.4e}")
rlo = lps[-1]
print(f"   lowest archived lowp row: omega={rlo['omega']:.12f} C/sqrt(Q)={lrq(rlo)['C/sqrt(Q)']:.6f}: "
      f"{(1 / math.sqrt(2) - lrq(rlo)['C/sqrt(Q)']) * math.sqrt(2) * 100:.3f}% below 1/sqrt(2), "
      f"{(1 - lrq(rlo)['C/sqrt(Q)']) * 100:.3f}% below the literal-LPS value 1")
print("   effective power of the C/sqrt(Q) deviation, d ln|dev| / d ln omega, between successive printed rows:")
for a, b in zip(sel[:-1], sel[1:]):
    wa, da = devs[a][0], abs(devs[a][1]["C/sqrt(Q)"])
    wb, db = devs[b][0], abs(devs[b][1]["C/sqrt(Q)"])
    print(f"      omega {wa:.6f} -> {wb:.6f}: {math.log(db / da) / math.log(wb / wa):.4f}")
sbl = valid(sb)
for rt in sorted(set(r["rtol"] for r in sbl)):
    r = min((x for x in sbl if x["rtol"] == rt), key=lambda x: x["omega"])
    print(f"   subnormal control rtol={rt:.0e}: omega={r['omega']:.10f} C/sqrt(Q)={lrq(r)['C/sqrt(Q)']:.6f} "
          f"dev={lrq(r)['C/sqrt(Q)'] * math.sqrt(2) - 1:+.5f}")

print("\n=== 13. r3: extent of the VALID samples (review B2-R2-03) ===")
allv = [("branch", r, "base") for r in valid(br)] + [("refine", r, "base") for r in valid(rf)] + \
       [("lowp", r, "base") for r in valid(lp)] + [("subnormal", r, f"rtol={r['rtol']:.0e}") for r in valid(sb)] + \
       [("prec", r, r["setting"]) for r in valid(pr_all)]
lo = min(allv, key=lambda x: x[1]["omega"])
hi = max(allv, key=lambda x: x[1]["omega"])
print(f"   lowest valid omega:    {lo[1]['omega']:.12f} ({lo[0]}, {lo[2]}, p={lo[1]['p']:.3e})")
print(f"   uppermost valid omega: {hi[1]['omega']:.12f} ({hi[0]}, {hi[2]}, p={hi[1]['p']:.3e})")
print(f"   all valid samples (n={len(allv)}): E/Q<1: {all(x[1]['E_over_Q'] < 1 for x in allv)}; computed dQ/dw<0: "
      f"{all(x[1]['dQ_domega_local' if 'dQ_domega_local' in x[1] else 'dQ_domega'] < 0 for x in allv)}")
print("   invalid branch rows (raw outputs only, not counted above): " + "; ".join(
    f"omega={r['omega']:.9f} cut_ok={int(r['cut_ok'])} stencil=({int(r['cut_ok_plus'])},{int(r['cut_ok_minus'])}) "
    f"E/Q={r['E_over_Q']:.10f} dQ/dw={r['dQ_domega_local']:.4e}" for r in br if r["valid"] != 1))
print(f"   highest valid branch omega: {max(r['omega'] for r in valid(br)):.9f}")
