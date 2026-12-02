#!/usr/bin/env python3
"""B6c post-hoc diagnostic (not pre-registered, not used in any verdict).

Single soliton displaced to z0 = R/2 on the grids with position-matched singles
(G_ref, G_h32, G_h16).  Fits E1(z0) - E1(0) = k * z0^2 by least squares and
reports k and the max residual.  The residual bounds the sub-cell "pinning"
energy (soliton centre off grid nodes); k measures a smooth box potential.
Also reports the implied spurious force on a body at z0 = R0/2 relative to F_N.

Usage (repo root):  python3 -I sim/lab/b6c/pinning_check.py
"""
import csv
import math

rows = list(csv.DictReader(open("data/lab/b6c/configs.csv")))
for g in ("G_ref", "G_h32", "G_h16"):
    rr = [r for r in rows if r["grid"] == g and r["E1_pm"] != "NA"]
    z = [float(r["R"]) / 2 for r in rr]
    d = [float(r["E1_pm"]) - float(r["E1"]) for r in rr]
    dq = [float(r["Q1_pm"]) - float(r["Q1"]) for r in rr]
    E1 = float(rr[0]["E1"])
    k = sum(di * zi ** 2 for di, zi in zip(d, z)) / sum(zi ** 4 for zi in z)
    res = [di - k * zi ** 2 for di, zi in zip(d, z)]
    print("%s: k = %+.5e  (E1(z0)-E1(0) = k z0^2), max|residual| = %.2e, max|Q1(z0)-Q1(0)| = %.2e"
          % (g, k, max(abs(x) for x in res), max(abs(x) for x in dq)))
    for R0 in (24.0, 30.0, 36.0):
        fN = E1 * E1 / (4 * math.pi * R0 * R0)
        fbox = 2 * abs(k) * (R0 / 2)
        print("    R0=%2.0f: |box force on one displaced single| = 2|k|z0 = %.3e = %.2f%% of |F_N|"
              % (R0, fbox, 100 * fbox / fN))
