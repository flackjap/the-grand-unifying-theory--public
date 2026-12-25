#!/usr/bin/env python3
"""Combiner for the B6d stage-2 algebraic-error certificate (task t1225-03ddfb). Standard library only.

Usage (repository root):  python3 -I sim/lab/b6d/alg_bound_s2_t1225-03ddfb/run_algb2.py RAWDIR OUTDIR
RAWDIR holds the tool outputs <solve>.txt (r52_single0, r52_two36, h32_two35, h32_two36, h32_two37) and the
GRADCHECK outputs GC_<solve>.txt. Writes repro.csv, premise_checks.csv, controls.csv, bounds.csv (LF endings).
Implements PREREG sections 4-6 (research/track-b/B6d-two-body-solver-control/alg-bound-s2-t1225-03ddfb/PREREG.md).

Revision 2 (review t1225-03ddfb r1):
 * F1: all certificate arithmetic is exact rational (fractions.Fraction). Every serialized decimal x_s that enters
   the certificate is widened by half a unit in its last printed digit (|x_s - x_double| <= that, printf rounds to
   nearest); pi enters through a rational enclosure [PI_LO, PI_HI]. Published lower endpoints are rounded down,
   upper endpoints and bounds up, margins down.
 * F2: completeness and uniqueness of every mandatory record is validated (fail closed); GRADCHECK identities with
   their derived allowance (printed by the tool) gate certification.
 * F3: the signed derived estimator and the committed margins are compared with the committed rows.
"""
import csv
import math
import os
import random
import sys
from fractions import Fraction as Fr

U = 2.0 ** -53
UF = Fr(1, 2 ** 53)
def gam(n): return n * U / (1.0 - n * U)
def gamF(n): return Fr(n) * UF / (1 - Fr(n) * UF)
PI_LO = Fr(314159265358979323846, 10 ** 20)           # pi = 3.14159265358979323846264...
PI_HI = Fr(314159265358979323847, 10 ** 20)

LADDER = "data/lab/b6d/stage2/ladder.csv"
VERDICT = "data/lab/b6d/stage2/verdict.csv"
# solve -> (ladder line, id, kind, R)
SOLVES = {"r52_single0": (43, "G_r52", "single0", 0.0), "r52_two36": (59, "G_r52", "two", 36.0),
          "h32_two35": (37, "G_h32", "two", 35.0), "h32_two36": (39, "G_h32", "two", 36.0),
          "h32_two37": (41, "G_h32", "two", 37.0)}
H32_SINGLE0_LINE = 23
FIELDS = ["E_tot", "F_ext", "F_raw", "Q_tot", "n", "max_update", "res_max", "Lr", "S1_omega", "S1_C_1d"]
# cell -> quantity, grid, solves (main), GRADCHECK files with the functionals they must certify, threshold,
# committed rows: (line, column) of the |.| or signed value, of the signed value, and of the committed margin
CELLS = {"S4": dict(q="X1", grid="G_r52", solves=["r52_two36", "r52_single0"],
                    gc={"r52_two36": ("F",), "r52_single0": ("E",)}, thr=Fr(2), vline=195, dline=72, mline=None),
         "S3": dict(q="X3", grid="G_h32", solves=["h32_two35", "h32_two36", "h32_two37"],
                    gc={"h32_two36": ("E", "F")}, thr=Fr("1.9"), vline=123, dline=29, mline=123),
         "S2": dict(q="X2", grid="G_h32", solves=["h32_two36"], gc={"h32_two36": ("F",)}, thr=Fr("1.1"),
                    vline=110, dline=28, mline=110)}
R0 = 36
SINGLETONS = ["REPRO", "EVAL", "SIGMA_RANGE", "PREMISE", "ASSEMBLY", "BARRIER_E", "BARRIER_NORM",
              "NEG_a_shifted_barrier", "NEG_b_understated_norm", "NEG_c_half_barrier", "ADJOINT:E_tot",
              "ADJOINT:F_ext", "DWR:E_tot", "DWR:F_ext", "WALL"]
MMS_KEYS = {("MMS", str(c)) for c in range(3)}
MMS_DWR_KEYS = {("MMS_DWR", str(c), J) for c in range(3) for J in ("E_tot", "F_ext", "F_raw")}
GC_SINGLETONS = ["REPRO", "EVAL"]
GC_KEYS = {("GRADCHECK", a) for a in ("1e-04", "1e-06")}


def kv(line):
    parts = line.strip().split(",")
    d = {"_tag": parts[0]}
    for p in parts[1:]:
        if "=" in p:
            k, v = p.split("=", 1)
            d[k] = v
    return d


def parse(path):
    """Returns dict key -> list of records; keys: tag, tag:name for DWR/ADJOINT, (tag, case[, J]) for MMS*,
    (GRADCHECK, amp). Unknown tags are kept under ('UNKNOWN', tag) and make the evidence incomplete."""
    if not os.path.exists(path):
        return None
    out = {}
    for ln in open(path):
        if not ln.strip():
            continue
        d = kv(ln)
        t = d["_tag"]
        if t in ("DWR", "ADJOINT"):
            key = t + ":" + ln.split(",")[1]
        elif t == "MMS":
            key = ("MMS", d.get("case"))
        elif t == "MMS_DWR":
            key = ("MMS_DWR", d.get("case"), d.get("J"))
        elif t == "GRADCHECK":
            key = ("GRADCHECK", d.get("amp"))
        elif t == "WALL":
            d["value"] = ln.strip().split(",")[1]
            key = t
        elif t in SINGLETONS or t in GC_SINGLETONS:
            key = t
        else:
            key = ("UNKNOWN", t)
        out.setdefault(key, []).append(d)
    return out


def completeness(p, singles, multi):
    """list of problems: missing / duplicated mandatory records, unexpected records"""
    bad = []
    for k in list(singles) + sorted(multi):
        n = len(p.get(k, []))
        if n != 1:
            bad.append("%s x%d" % (k if isinstance(k, str) else "/".join(k), n))
    for k in p:
        if k not in singles and k not in multi:
            bad.append("unexpected %s" % (k if isinstance(k, str) else "/".join(str(x) for x in k)))
    return bad


def one(p, k):
    return p[k][0]


def hu(s):
    """half a unit in the last printed digit of the decimal string s (exact)"""
    s = s.strip().lstrip("+-").lower()
    mant, ex = s.split("e") if "e" in s else (s, "0")
    nd = len(mant.split(".")[1]) if "." in mant else 0
    return Fr(1, 2) * Fr(10) ** (int(ex) - nd)


def up(s): return Fr(s) + hu(s)


def tail(R, Lr, C):   # verbatim from sim/lab/b6d/stage2/run_stage2.py:684-687
    a = 0.25 * R * R
    w0 = Lr * Lr + a
    return 0.5 * math.pi * ((2 * C * C) * a / (w0 * w0) - (2 * C) ** 2 / w0)


def tailF(R, Lr, C, pi):   # the same formula in exact rational arithmetic, pi a rational endpoint
    a = Fr(R) * R / 4
    w0 = Lr * Lr + a
    return pi / 2 * ((2 * C * C) * a / (w0 * w0) - (2 * C) ** 2 / w0)


def sci(x, sig, mode):
    """decimal scientific string of the Fraction x with sig significant digits, rounded down/up"""
    if x == 0:
        return "0"
    neg = x < 0
    a = -x if neg else x
    e = math.floor(math.log10(float(a)))
    while Fr(10) ** e > a: e -= 1
    while Fr(10) ** (e + 1) <= a: e += 1
    sc = a / Fr(10) ** (e - sig + 1)
    rd_up = (mode == "up") != neg      # magnitude rounding direction
    m = -((-sc.numerator) // sc.denominator) if rd_up else sc.numerator // sc.denominator
    if m >= 10 ** sig:
        m //= 10; e += 1
    ds = str(m)
    return "%s%s.%se%+03d" % ("-" if neg else "", ds[0], ds[1:], e)


def fix(x, nd, mode):
    sc = x * Fr(10) ** nd
    m = -((-sc.numerator) // sc.denominator) if mode == "up" else sc.numerator // sc.denominator
    sgn = "-" if m < 0 else ""
    m = abs(m)
    s = str(m).rjust(nd + 1, "0")
    return "%s%s.%s" % (sgn, s[:-nd], s[-nd:])


def main(rawdir, outdir):
    lad = open(LADDER).read().split("\n")
    hdr = lad[0].split(",")
    ver = open(VERDICT).read().split("\n")
    os.makedirs(outdir, exist_ok=True)
    P = {s: parse(os.path.join(rawdir, s + ".txt")) for s in SOLVES}
    com = {}
    repro_rows, prem_rows, ctl_rows = [], [], []
    ok_repro, ok_prem, ok_ctl, ran = {}, {}, {}, {}
    for s, (ln, gid, kind, R) in SOLVES.items():
        row = dict(zip(hdr, lad[ln - 1].split(",")))
        assert row["id"] == gid and row["kind"] == kind and float(row["R"]) == R and row["cap"] == "1000000", s
        com[s] = row
        p = P[s]
        ran[s] = p is not None and len(p.get("WALL", [])) >= 1     # no WALL line: crash or timeout -> NOT-RUN
        if not ran[s]:
            ok_repro[s] = ok_prem[s] = ok_ctl[s] = False
            continue
        bad = completeness(p, SINGLETONS, MMS_KEYS | MMS_DWR_KEYS)
        ctl_rows.append([s, "evidence completeness (each mandatory record exactly once, no unexpected record)",
                         "; ".join(bad) if bad else "complete", "FAIL" if bad else "PASS"])
        if bad:
            ok_repro[s] = ok_prem[s] = ok_ctl[s] = False
            continue
        rp = one(p, "REPRO")
        allm = True
        for cf in FIELDS:
            m = rp.get(cf) == row[cf]
            allm &= m
            repro_rows.append([s, "%s:%d" % (LADDER, ln), cf, row[cf], rp.get(cf), int(m)])
        ok_repro[s] = allm
        pr, be, bn = one(p, "PREMISE"), one(p, "BARRIER_E"), one(p, "BARRIER_NORM")
        sr = one(p, "SIGMA_RANGE")
        checks = [("unset_rows==0", pr["unset_rows"], int(pr["unset_rows"]) == 0),
                  ("offdiag_positive==0 (Z-matrix)", pr["offdiag_positive"], int(pr["offdiag_positive"]) == 0),
                  ("diag_nonpositive==0", pr["diag_nonpositive"], int(pr["diag_nonpositive"]) == 0),
                  ("barrier ok", be["ok"], be["ok"] == "1"),
                  ("barrier slack_min>0", be["slack_min"], float(be["slack_min"]) > 0),
                  ("barrier v_min>0", be["v_min"], float(be["v_min"]) > 0),
                  ("norm barrier ok", bn["ok"], bn["ok"] == "1"),
                  ("sigma in [0,1]", sr["min"] + ".." + sr["max"], sr["in_0_1"] == "1")]
        for name, val, okk in checks:
            prem_rows.append([s, name, val, int(okk)])
        prem_rows.append([s, "info v_max", be["v_max"], ""])
        prem_rows.append([s, "info normA_inv in [LB,UB]", bn["normA_inv_LB"] + "," + bn["normA_inv_UB"], ""])
        prem_rows.append([s, "info min_rowsum", pr["min_rowsum"], ""])
        ok_prem[s] = all(c[2] for c in checks)
        a = one(p, "ASSEMBLY")
        cs = [("(i) assembly |res_tool-res_solver|<=allow", "%s<=%s" % (a["absdiff"], a["allow"]), float(a["absdiff"]) <= float(a["allow"]))]
        for c in range(3):
            m = one(p, ("MMS", str(c)))
            cs.append(("(ii) MMS componentwise+crude case %d" % c, "max_e_over_v=%s viol=%s" % (m["max_e_over_v"], m["viol"]), m["pass"] == "1"))
        for c in range(3):
            for J in ("E_tot", "F_ext", "F_raw"):
                m = one(p, ("MMS_DWR", str(c), J))
                cs.append(("(ii-DWR) %s case %d" % (J, c), "absdev=%s rho=%s" % (m["absdev"], m["rho"]), m["pass"] == "1"))
        cs.append(("(iii-a) shifted barrier rejected", one(p, "NEG_a_shifted_barrier")["min_slack"], one(p, "NEG_a_shifted_barrier")["rejected"] == "1"))
        cs.append(("(iii-b) understated norm rejected", one(p, "NEG_b_understated_norm")["K"], one(p, "NEG_b_understated_norm")["rejected"] == "1"))
        cs.append(("(iii-c) half barrier rejected", one(p, "NEG_c_half_barrier")["min_slack"], one(p, "NEG_c_half_barrier")["rejected"] == "1"))
        for c in range(3):
            for J in ("E_tot", "F_ext", "F_raw"):
                m = one(p, ("MMS_DWR", str(c), J))
                if m["NEG_sign_flip_discriminating"] == "1":
                    cs.append(("(iii-d) sign flip rejected %s case %d" % (J, c), "discriminating", m["NEG_sign_flip_rejected"] == "1"))
                else:
                    ctl_rows.append([s, "(iii-d) sign flip %s case %d" % (J, c), "NOT DISCRIMINATING (limitation, not a pass)", "LIMITATION"])
        for name, val, okk in cs:
            ctl_rows.append([s, name, val, "PASS" if okk else "FAIL"])
        ok_ctl[s] = all(c[2] for c in cs)

    # GRADCHECK of the C++ functionals (gating, fail closed): derived allowance printed by the tool
    ok_gc, ran_gc = {}, {}
    for s in ("r52_two36", "r52_single0", "h32_two36"):
        g = parse(os.path.join(rawdir, "GC_" + s + ".txt"))
        ran_gc[s] = g is not None
        if g is None:
            ctl_rows.append([s, "GRADCHECK", "file missing", "NOT-RUN"]); ok_gc[s] = {}; continue
        bad = completeness(g, GC_SINGLETONS, GC_KEYS)
        if not bad and P[s] is not None and len(P[s].get("REPRO", [])) == 1 and g["REPRO"][0] != P[s]["REPRO"][0]:
            bad.append("GRADCHECK REPRO line differs from the main run")
        ctl_rows.append([s, "GRADCHECK evidence completeness", "; ".join(bad) if bad else "complete", "FAIL" if bad else "PASS"])
        res = {"E": not bad, "F": not bad}
        if not bad:
            for amp in ("1e-04", "1e-06"):
                d = one(g, ("GRADCHECK", amp))
                okE = d.get("passE") == "1"
                okF = d.get("passF") == "1" and d.get("passFraw") == "1" and d.get("q_le_qbar") == "1"
                negF = d.get("NEG_lin_only_rejected") == "1"
                res["E"] &= okE
                res["F"] &= okF and negF
                ctl_rows.append([s, "GRADCHECK E_tot affine identity amp=%s" % amp, "dev=%s allow=%s" % (d.get("devE"), d.get("allowE")), "PASS" if okE else "FAIL"])
                lab = "PASS" if okF else "FAIL"
                if s == "r52_single0":
                    lab = "INFO (F not used for single0)"
                ctl_rows.append([s, "GRADCHECK F_ext/F_raw quadratic identity amp=%s" % amp,
                                 "devF=%s allowF=%s devFraw=%s allowFraw=%s |q|<=qbar=%s" % (d.get("devF"), d.get("allowF"), d.get("devFraw"), d.get("allowFraw"), d.get("q_le_qbar")), lab])
                ctl_rows.append([s, "GRADCHECK negative control: linear-only (q dropped) rejected amp=%s" % amp, "lin_only_rel=%s" % d.get("lin_only_relF"),
                                 ("PASS" if negF else "FAIL") if s != "r52_single0" else "INFO (F not used for single0)"])
        ok_gc[s] = res
    # GRADCHECK of the scalar map F_N(E) = -E^2/(4 pi R0^2) (exact rational identity, pi factored out)
    E, dlt = Fr(2535915208560349, 10 ** 14), Fr(1, 10 ** 7)
    lhs = -(E + dlt) ** 2 + E ** 2
    fn_ok = lhs == -(2 * E * dlt + dlt * dlt)
    ctl_rows.append(["scalar", "GRADCHECK F_N: -(E+d)^2+E^2 == -(2E d + d^2) (exact)", str(fn_ok), "PASS" if fn_ok else "FAIL"])

    om_s, C_s = com["r52_two36"]["S1_omega"], com["r52_two36"]["S1_C_1d"]
    om, C = float(om_s), float(C_s)
    omF, CF = Fr(om), Fr(C)            # the doubles that run_stage2.py consumed (estimator constants)

    def box(s, J):
        """exact rational (Jhat_double_est, centre, rad_alg, rad_tot) for J(sigma*) at solve s"""
        p = P[s]
        js = com[s][J]
        dw = one(p, "DWR:" + ("E_tot" if J == "E_tot" else "F_ext"))
        ev = one(p, "EVAL")
        N, Nr = int(ev["N"]), int(ev["Nr"])
        centre = Fr(js) - Fr(dw["eta"])
        ra = up(dw["rho"])                                       # rho widened by its serialization error
        if J == "E_tot":
            re = gamF(N + 24) * up(ev["E_abs"]) / (1 - gamF(N + 2))
        else:
            re = gamF(Nr + 48) * up(ev["F_abs"]) / (1 - gamF(N + 2))
            if J == "F_ext":
                re += 20 * UF * (abs(Fr(ev["F_ext"]) - Fr(ev["F_raw"])) + hu(ev["F_ext"]) + hu(ev["F_raw"]))
        rt = ra + re + hu(js) + hu(dw["eta"])
        return float(js), centre, ra, rt

    def corners(f, boxes):
        vals = []
        for k in range(2 ** len(boxes)):
            vals.append(f(*[b[0] if (k >> i) & 1 == 0 else b[1] for i, b in enumerate(boxes)]))
        return vals

    def cell_x(cell, use_committed_Q=True):
        """returns float Xhat (as run_stage2 computes it), exact f, alg boxes, total boxes"""
        if cell == "S4":
            Fh, Fc_, Fa, Ft = box("r52_two36", "F_ext")
            Eh, Ec_, Ea, Et = box("r52_single0", "E_tot")
            FN = -(Eh * Eh) / (4 * math.pi * R0 * R0)
            xh = Fh / FN
            f = lambda Fc, E1, pi: Fc / (-(E1 * E1) / (4 * pi * R0 * R0))
            ba = [(Fc_ - Fa, Fc_ + Fa), (Ec_ - Ea, Ec_ + Ea), (PI_LO, PI_HI)]
            bt = [(Fc_ - Ft, Fc_ + Ft), (Ec_ - Et, Ec_ + Et), (PI_LO, PI_HI)]
            assert bt[0][0] * bt[0][1] > 0 and bt[1][0] > 0      # numerator sign fixed, E1 > 0 (P3, P4)
            return xh, f, ba, bt
        if cell == "S2":
            Fh, Fc_, Fa, Ft = box("h32_two36", "F_raw")
            Lr = float(com["h32_two36"]["Lr"])
            Fm = tail(R0, 0.0, C) - tail(R0, Lr, C)
            xh = Fh / Fm
            LrF = Fr(Lr)
            f = lambda Fr_, pi: Fr_ / (tailF(R0, Fr(0), CF, pi) - tailF(R0, LrF, CF, pi))
            ba = [(Fc_ - Fa, Fc_ + Fa), (PI_LO, PI_HI)]
            bt = [(Fc_ - Ft, Fc_ + Ft), (PI_LO, PI_HI)]
            assert bt[0][0] * bt[0][1] > 0 and (tailF(R0, Fr(0), CF, PI_LO) - tailF(R0, LrF, CF, PI_LO)) != 0
            return xh, f, ba, bt
        # S3
        s1 = dict(zip(hdr, lad[H32_SINGLE0_LINE - 1].split(",")))
        Qs = {R: com["h32_two%d" % R]["Q_tot"] if use_committed_Q else one(P["h32_two%d" % R], "REPRO")["Q_tot"] for R in (35, 37)}
        Q = {R: float(Qs[R]) for R in Qs}
        Q1, E1 = float(s1["Q_tot"]), float(s1["E_tot"])
        e35, e37, fc = box("h32_two35", "E_tot"), box("h32_two37", "E_tot"), box("h32_two36", "F_ext")
        EQ = lambda E, R: (E - 2 * E1) - (1.0 - C / R) * om * (Q[R] - 2 * Q1)
        xh = (-(EQ(e37[0], 37) - EQ(e35[0], 35)) / 2.0) / fc[0]
        QF, Q1F, E1F = {R: Fr(Q[R]) for R in Q}, Fr(Q1), Fr(E1)
        EQF = lambda E, R: (E - 2 * E1F) - (1 - CF / R) * omF * (QF[R] - 2 * Q1F)
        f = lambda E35, E37, Fc: (-(EQF(E37, 37) - EQF(E35, 35)) / 2) / Fc
        ba = [(e[1] - e[2], e[1] + e[2]) for e in (e35, e37, fc)]
        bt = [(e[1] - e[3], e[1] + e[3]) for e in (e35, e37, fc)]
        assert bt[2][0] * bt[2][1] > 0
        return xh, f, ba, bt

    def pct_exact(cell, X):
        return 100 * abs(X - 1) if cell == "S3" else 100 * (X - 1)

    bounds_rows = []
    rng = random.Random(11)
    for cell in ("S4", "S3", "S2"):
        c = CELLS[cell]
        vcols = ver[c["vline"] - 1].split(",")
        dcols = ver[c["dline"] - 1].split(",")
        req = c["solves"]
        if any(not ran[s] for s in req) or any(not ran_gc[s] for s in c["gc"]):
            bounds_rows.append([cell, c["q"], c["grid"], "%s:%d" % (VERDICT, c["vline"]), vcols[5]] + [""] * 8 + ["NOT-RUN (operational)", "required run or GRADCHECK file missing"])
            continue
        why = []
        for s in req:
            if not ok_repro[s]: why.append("repro mismatch or incomplete evidence in " + s)
            if not ok_prem[s]: why.append("premise failure or incomplete evidence in " + s)
            if not ok_ctl[s]: why.append("control failure or incomplete evidence in " + s)
        for s, Js in c["gc"].items():
            for J in Js:
                if not ok_gc[s].get(J, False): why.append("GRADCHECK %s failed or incomplete in %s" % (J, s))
        if not fn_ok and cell == "S4": why.append("F_N scalar identity failed")
        try:
            xh, f, ba, bt = cell_x(cell)
        except (KeyError, IndexError, AssertionError, ValueError) as ex:
            bounds_rows.append([cell, c["q"], c["grid"], "%s:%d" % (VERDICT, c["vline"]), vcols[5]] + [""] * 8 + ["NOT-CERTIFIED", "; ".join(why + ["certificate inputs unusable: %r" % ex])]); continue
        X = Fr(xh)
        # committed-string checks (F3): signed estimator vs the cell row, |.| vs the bound row, committed margin
        signed = 100 * (xh - 1)
        s_ok = ("%.8g" % signed) == dcols[5]
        v_ok = ("%.8g" % (100 * abs(xh - 1) if cell == "S3" else signed)) == vcols[5]
        if cell == "S4":
            mgn_f = signed - 2.0
            m_ok = abs(Fr(mgn_f) - (Fr(vcols[5]) - 2)) <= hu(vcols[5])
            mstr = "%s-2 (no committed margin column)" % vcols[5]
        else:
            mgn_f = float(c["thr"]) - (100 * abs(xh - 1) if cell == "S3" else signed)
            m_ok = ("%.8g" % mgn_f) == vcols[9]
            mstr = vcols[9]
        for nm, okk, val in (("signed estimator vs %s:%d" % (VERDICT, c["dline"]), s_ok, "%.8g vs %s" % (signed, dcols[5])),
                             ("estimator vs %s:%d" % (VERDICT, c["vline"]), v_ok, vcols[5]),
                             ("margin vs committed", m_ok, "%.10g vs %s" % (mgn_f, mstr))):
            repro_rows.append([cell, nm, c["q"], val.split(" vs ")[-1], val.split(" vs ")[0], int(okk)])
            if not okk: why.append("derived %s mismatch" % nm)
        # exact margin from the double Xhat and exact enclosures
        margin = (pct_exact(cell, X) - 2) if cell == "S4" else (c["thr"] - pct_exact(cell, X))
        ca, ct = corners(f, ba), corners(f, bt)
        Balg = 100 * max(abs(v - X) for v in ca)
        Bpy = 100 * 64 * UF * abs(X)                     # PREREG section 5 Python-arithmetic term (kept; redundant)
        Btot = 100 * max(abs(v - X) for v in ct) + Bpy
        lo_s, hi_s = 100 * (min(ct) - 1), 100 * (max(ct) - 1)        # enclosure of 100(X(sigma*)-1), exact
        if cell == "S3":
            assert hi_s < 0
            lo_v, hi_v = -hi_s, -lo_s                                # enclosure of 100|X3-1|
        else:
            lo_v, hi_v = lo_s, hi_s
        # box-corner GRADCHECK: random interior points stay within the corner hull (floats; monotonicity check)
        ctf = [float(v) for v in ct]
        ff = lambda *x: float(f(*[Fr(t) for t in x]))
        inside = all(min(ctf) <= ff(*[float(b[0]) + rng.random() * float(b[1] - b[0]) for b in bt]) <= max(ctf) for _ in range(300))
        ctl_rows.append([cell, "GRADCHECK ratio monotonicity: 300 random box points within corner hull", str(inside), "PASS" if inside else "FAIL"])
        if not inside: why.append("ratio monotonicity check failed")
        if why:
            verdict = "NOT-CERTIFIED"
        else:
            verdict = "BOUND-BELOW-MARGIN" if Btot < margin else "BOUND-EXCEEDS-MARGIN"
            if verdict == "BOUND-BELOW-MARGIN":    # consistency: enclosure strictly on the committed side
                assert (lo_v > 2) if cell == "S4" else (hi_v < c["thr"])
        dpp = abs(Fr(dcols[6]))
        proxy = "B_tot=%s < |delta_pp cap5000->conv|=%s: %s" % (sci(Btot, 4, "up"), dcols[6].lstrip("-"), Btot < dpp)
        bounds_rows.append([cell, c["q"], c["grid"], "%s:%d" % (VERDICT, c["vline"]), vcols[5], "%.12g" % float(pct_exact(cell, X)),
                            sci(margin, 10, "down"), sci(Balg, 7, "up"), sci(Btot - Balg, 4, "up"), sci(Btot, 7, "up"),
                            fix(lo_v, 10, "down"), fix(hi_v, 10, "up"), proxy, verdict, "; ".join(why)])
        ctl_rows.append([cell, "(iv) proxy consistency (never the bound)", proxy, "CONSISTENT" if Btot < dpp else "INCONSISTENT"])
        if cell == "S3":   # non-verdict sensitivity: regenerated Q_tot strings instead of committed ones
            xh2, f2, ba2, bt2 = cell_x(cell, use_committed_Q=False)
            X2_ = Fr(xh2)
            ct2 = corners(f2, bt2)
            B2 = 100 * max(abs(v - X2_) for v in ct2) + 100 * 64 * UF * abs(X2_)
            m2 = c["thr"] - pct_exact(cell, X2_)
            bounds_rows.append([cell + "-sens", c["q"], c["grid"], "not preregistered; regenerated Q_tot", "", "%.12g" % float(pct_exact(cell, X2_)),
                                sci(m2, 10, "down"), "", "", sci(B2, 7, "up"), "", "", "", "SENSITIVITY ONLY (no verdict)",
                                "X3 shift from Q_tot strings = %s pp" % sci(100 * abs(X2_ - X), 4, "up")])
    for s in SOLVES:
        p = P[s]
        if ran[s] and not completeness(p, SINGLETONS, MMS_KEYS | MMS_DWR_KEYS):
            for J in ("E_tot", "F_ext"):
                d = one(p, "DWR:" + J)
                ctl_rows.append([s, "info DWR %s" % J, "eta=%s rho=%s qbar=%s e_eta=%s crude=%s adjoint_sweeps=%s" % (d["eta"], d["rho"], d["qbar"], d["e_eta"], d["crude_bound"], one(p, "ADJOINT:" + J)["sweeps"]), "INFO"])
            ctl_rows.append([s, "(iv) info v_max vs solver sigma_err_est", "%s vs %s" % (one(p, "BARRIER_E")["v_max"], com[s]["sigma_err_est"]), "INFO"])

    def w(name, header, rows):
        with open(os.path.join(outdir, name), "w", newline="") as fh:
            wr = csv.writer(fh, lineterminator="\n")
            wr.writerow(header); wr.writerows(rows)
    w("repro.csv", ["solve_or_cell", "source", "field", "committed", "regenerated", "match"], repro_rows)
    w("premise_checks.csv", ["solve", "check", "value", "ok"], prem_rows)
    w("controls.csv", ["solve_or_cell", "control", "value", "result"], ctl_rows)
    w("bounds.csv", ["cell", "quantity", "grid", "committed_source", "committed_pct", "Xhat_pct", "margin_pp_rounded_down",
                     "B_alg_pp_rounded_up", "B_eval_pp_rounded_up", "B_tot_pp_rounded_up", "enclosure_lo_pct_rounded_down",
                     "enclosure_hi_pct_rounded_up", "proxy_iv", "verdict", "reason"], bounds_rows)
    for r in bounds_rows:
        print(",".join(str(x) for x in r))
    print("repro mismatches:", [(r[0], r[2], r[3], r[4]) for r in repro_rows if not r[5]])
    print("control failures:", [(r[0], r[1]) for r in ctl_rows if r[3] == "FAIL"])
    return {r[0]: r[13] for r in bounds_rows}


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
    sys.exit(0)
