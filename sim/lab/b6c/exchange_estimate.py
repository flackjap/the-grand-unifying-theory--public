#!/usr/bin/env python3
"""B6c post-hoc estimate (not pre-registered, not used in any verdict).

Phase-dependent ("exchange") part of the in-phase interaction energy, estimated from the
ORIGINAL program's TEST 3A columns E_int|_Q(dtheta=0) and E_int|_Q(dtheta=pi):
    E_x(R) = [E(0) - E(pi)] / 2,
and the implied force -dE_x/dR ~ -k E_x with the local exponential decay rate k.
Input: data/lab/b6c/raw/guard_param_full.txt (byte-identical to the original's stdout).
Usage (repo root): python3 -I sim/lab/b6c/exchange_estimate.py
"""
import math

rows = {}
in3a = False
for line in open("data/lab/b6c/raw/guard_param_full.txt"):
    if line.startswith("=== TEST 3A"):
        in3a = True
        continue
    if in3a and line.startswith("Power-law"):
        break
    if in3a:
        p = line.split()
        try:
            R = float(p[0])
        except (ValueError, IndexError):
            continue
        rows[int(R)] = (float(p[1]), float(p[2]), float(p[6]))
x = {R: 0.5 * (v[0] - v[1]) for R, v in rows.items()}
for R in (20, 24, 30, 36):
    print("R=%d  E_x=[E(0)-E(pi)]/2=%+.6f" % (R, x[R]))
k1 = math.log(x[20] / x[24]) / 4
k2 = math.log(x[24] / x[30]) / 6
print("local decay rates: 20-24: %.3f, 24-30: %.3f" % (k1, k2))
for R, k in ((20, k1), (24, 0.5 * (k1 + k2)), (30, k2)):
    print("R=%d  -dE_x/dR ~ -k*E_x = %+.5f  = %.2f%% of F_stress" % (R, k * x[R], 100 * k * x[R] / rows[R][2]))
