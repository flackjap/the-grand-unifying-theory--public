#!/usr/bin/env python3
"""Print the Markdown tables used in REPORT.md from data/lab/b6c/force_table.csv.
Usage (repo root): python3 -I sim/lab/b6c/report_tables.py > data/lab/b6c/report_tables.md
"""
import csv

rows = list(csv.DictReader(open("data/lab/b6c/force_table.csv")))
meta = {"G_ref": "64/80/0.25", "G_h32": "64/80/0.32", "G_h16": "64/80/0.16", "G_r40": "40/80/0.25",
        "G_r52": "52/80/0.25", "G_r80": "80/80/0.25", "G_z60": "64/60/0.25"}


def f(x, n=6, sign=True):
    if x == "NA":
        return "NA"
    return ("%+." + str(n) + "f" if sign else "%." + str(n) + "f") % float(x)


print("### Table 1 - forces (code units)\n")
print("| grid | $L_\\rho/L_z/h$ | $R_0$ | $F_{\\rm raw}$ | $F_{\\rm tail}$ | $F_{\\rm corr}$ | $F_{\\rm mono,trunc}$ | $F_N$ |"
      " $D_1$ | $D_2$ | $D_{\\rm Rich}$ |")
print("|---|---|---|---|---|---|---|---|---|---|---|")
for r in rows:
    print("| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
        r["grid"], meta[r["grid"]], r["R0"], f(r["F_raw"]), f(r["F_tail"]), f(r["F_corr"]), f(r["F_mono_trunc"]),
        f(r["F_N"]), f(r["D1_Q"]), f(r["D2_Q"]), f(r["DR_Q"])))

print("\n### Table 2 - ratios\n")
print("| grid | $R_0$ | $F_{\\rm raw}/F_{\\rm mono}$ | $F_{\\rm corr}/F_N$ | $F_{\\rm raw}/F_N$ | $D_1/F_N$ | $D_2/F_N$ |"
      " $D_{\\rm Rich}/F_N$ | $D_1/F_{\\rm corr}$ | $D_{\\rm Rich}/F_{\\rm corr}$ | $D_1^{\\rm raw}/F_{\\rm corr}$ |"
      " $D_2^{\\rm raw}/F_{\\rm corr}$ | $D_1^{\\rm pm}/F_{\\rm corr}$ | $D_1/F_{\\rm raw}$ | $E^Q_{\\rm int}/E_N$ |")
print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for r in rows:
    print("| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
        r["grid"], r["R0"], f(r["Fraw_over_Fmono"], 4, False), f(r["Fcorr_over_FN"], 4, False),
        f(r["Fraw_over_FN"], 4, False), f(r["D1_Q_over_FN"], 4, False), f(r["D2_Q_over_FN"], 4, False),
        f(r["DR_Q_over_FN"], 4, False), f(r["D1_Q_over_Fcorr"], 4, False), f(r["DR_Q_over_Fcorr"], 4, False),
        f(r["D1_raw_over_Fcorr"], 4, False), f(r["D2_raw_over_Fcorr"], 4, False),
        f(r["D1_Qpm_over_Fcorr"], 4, False), f(r["D1_Q_over_Fraw"], 4, False), f(r["EQ_over_EN"], 4, False)))

print("\n### Table 3 - interaction energies\n")
print("| grid | $R_0$ | $E^Q_{\\rm int}$ (fixed-Q, TEST 3A form) | $E^{\\rm raw}_{\\rm int}$ (TEST 3B form) | $E^{Q,\\rm pm}_{\\rm int}$ |")
print("|---|---|---|---|---|")
for r in rows:
    print("| %s | %s | %s | %s | %s |" % (r["grid"], r["R0"], f(r["E_int_Q"]), f(r["E_int_raw"]), f(r["E_int_Q_pm"])))
