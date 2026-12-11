#!/usr/bin/env python3
"""Strongest-claims audit for the C1a part of Section 4 (lab task D2 r4), rows U4C-21 ... U4C-25.

Reads only committed files (data/lab/c1_virial/*.csv, the C1a AUDIT.md, the
claims register, the report) and prints the recomputed quantities behind each
audit row. Exit 1 if any recomputation disagrees with the quoted value.
"""
import csv
import re
import sys

D = "data/lab/c1_virial/"
AUD = "research/track-c/C1-virial-identity/AUDIT.md"
NM = "research/track-c/C1-novelty-matrix/NOVELTY_MATRIX.md"
REG = "publication/2026-12/CLAIMS_REGISTER.md"
BAD = []


def rows(f):
    return list(csv.DictReader(open(D + f, encoding="utf-8")))


def check(tag, cond, msg):
    print("%s %s: %s" % ("ok  " if cond else "FAIL", tag, msg))
    if not cond:
        BAD.append(tag)


def line(path, n):
    return open(path, encoding="utf-8").read().split("\n")[n - 1]


def main():
    # U4C-21: identity vs the M_g = M_i reading
    a416, nm377 = line(AUD, 416), line(NM, 377)
    reg01 = [l for l in open(REG, encoding="utf-8") if l.startswith("| C1A-01 |")][0]
    check("U4C-21", "\\frac{M_g}{M_i}\\equiv\\frac{4\\pi C}{E}" in a416, "AUDIT.md:416 defines M_g/M_i as 4piC/E (a definition)")
    check("U4C-21", "adds the model identification" in nm377, "NOVELTY_MATRIX.md:377 marks the M_g=M_i reading as an added identification")
    check("U4C-21", "M_g" not in reg01, "register C1A-01 does not mention M_g -> NEEDS-QUALIFICATION")
    # U4C-22: C1A-03 maxima
    fam = rows("family.csv")
    mx = {c: max(abs(float(r[c])) for r in fam) for c in ("dev_ratio", "V1_ident1", "V2_ident2")}
    check("U4C-22", (mx["dev_ratio"], mx["V1_ident1"], mx["V2_ident2"]) == (4.937e-12, 3.596e-12, 3.942e-12),
          "maxima %r" % mx)
    check("U4C-22", "It is not independent physical evidence" in line(AUD, 702), "AUDIT.md:702 scope sentence")
    # U4C-23: b5 rows
    b5 = [r for r in rows("nonsolution_controls.csv") if r["control"].startswith("b5")]
    dev = max(abs(float(r["dev"])) for r in b5)
    v1 = [float(r["V1"]) for r in b5]
    v2 = [float(r["V2"]) for r in b5]
    pe = [float(r["psi_eq_L2rel"]) for r in b5]
    check("U4C-23", dev == 1.110223e-16 and min(pe) == 0.1315 and max(pe) == 3.124,
          "b5: max|dev| %.6e, psi residual %.4g..%.4g (non-solutions)" % (dev, min(pe), max(pe)))
    check("U4C-23", min(v1) == -0.2231 and max(v1) == 0.008851, "b5: V1 %.4g..%.4g" % (min(v1), max(v1)))
    small = min(min(abs(x), abs(y)) for x, y in zip(v1, v2))
    print("info U4C-23: smallest b5 separate-residual magnitude %.4g (vs ~1e-12 for solutions; margin not uniform) -> NEEDS-QUALIFICATION" % small)
    # U4C-24: bare mass
    ab = [r for r in rows("alpha_b_control.csv") if r["h"] == "0.010"]
    dd = max(abs(float(r["direct_minus_derived"])) for r in ab)
    dr = [abs(float(r["direct_minus_report"])) for r in ab]
    rat = {r["omega_hat"]: float(r["ratio_direct"]) for r in ab}
    check("U4C-24", dd <= 3.3e-12, "max |direct - derived| = %.4g <= 3.3e-12" % dd)
    check("U4C-24", (min(dr), max(dr)) == (1.138e-4, 6.015e-4), "|direct - report| range %.4g..%.4g" % (min(dr), max(dr)))
    check("U4C-24", round(rat["0.37612"], 4) == 0.9562 and round(rat["0.82982"], 4) == 0.9871,
          "M_g/M_i %.10f, %.10f" % (rat["0.37612"], rat["0.82982"]))
    eta = re.search(r"direct=([0-9.e+\-]+) report_formula=([0-9.e+\-]+)", open(D + "alpha_b_control.csv").read())
    check("U4C-24", round(float(eta.group(1)), 5) == 0.03181 and round(float(eta.group(2)), 5) == 0.03150,
          "eta direct %s, formula %s" % eta.groups())
    check("U4C-24", "(1-\\alpha_b)\\hat E" in line(AUD, 425), "AUDIT.md:425 corrected formula")
    # U4C-25: C extraction, relative differences at print precision (12 decimals)
    for r in fam:
        if float(r["omega"]) < 0.45:
            continue
        cf = float(r["C_flux"])
        d = {c: abs(float(r[c]) - cf) / cf for c in ("C_flux_half", "C_flux_3q", "C_fit", "C_fit_free", "C_src")}
        print("info U4C-25 omega=%s: %s" % (r["omega"], ", ".join("%s %.2e" % kv for kv in d.items())))
    r45 = [r for r in fam if r["omega"] == "0.450000"][0]
    rel = abs(float(r45["C_flux_half"]) - float(r45["C_flux"])) / float(r45["C_flux"])
    check("U4C-25", abs(rel - 2.51e-10) < 0.01e-10, "omega=0.45 flux at R/2: %.3e (exceeds 3e-12; unqualified audit sentence UNSUPPORTED)" % rel)
    print("AUDIT: %s" % ("ALL CONSISTENT" if not BAD else "INCONSISTENT: " + ", ".join(BAD)))
    return 1 if BAD else 0


if __name__ == "__main__":
    sys.exit(main())
