#!/usr/bin/env python3
"""B6 audit helper: size of the analytic outside-box tail term in the TEST 3A/3B
stress-tensor force of sim/e7_two_body.cpp.

This script does NOT re-run any simulation. It evaluates, with plain arithmetic,
the closed-form correction that sim/e7_two_body.cpp:404-408 adds to the on-grid
midplane stress integral F_raw:

    F_ext = F_raw + (pi/2) * [ (CA^2 + CB^2) * a / w0^2 - (CA + CB)^2 / w0 ],
    a = R^2 / 4,  w0 = Lr^2 + a,  Lr = (Nr - 1) * h,  Nr = round(Lrho / h)

(the exterior integral, rho in [Lr, inf), of T_zz^sigma on z = 0 for two exact
superposed monopole tails sigma = 1 - CA/rA - CB/rB). It then subtracts this term
from the *reported* F_z values to obtain the implied on-grid part F_raw, and
compares both with the Newtonian reference used by the code,
F_N = -E1^2 / (4 pi R^2).

Inputs are the numbers printed in docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md
lines 218-239 (and reproduced by the run recorded in NUMERICAL_CHECKS.md).
Usage:  python3 -I tail_correction.py
"""
import math

C1 = 2.018      # report line 218 (C~_1); the code uses S1.C_1d
E1 = 25.359     # report line 218 (E~_1); the code uses single1.E_tot (2D)


def lr_eff(Lrho, h):
    Nr = int(round(Lrho / h))
    return (Nr - 1) * h


def tail(R, Lr, CA=C1, CB=C1):
    a = 0.25 * R * R
    w0 = Lr * Lr + a
    return 0.5 * math.pi * ((CA * CA + CB * CB) * a / (w0 * w0) - (CA + CB) ** 2 / w0)


def fN(R):
    return -(E1 * E1) / (4.0 * math.pi * R * R)


def powfit(Rs, Ys):
    xs = [math.log(r) for r in Rs]
    ys = [math.log(abs(y)) for y in Ys]
    n = len(xs)
    sx, sy = sum(xs), sum(ys)
    sxx = sum(x * x for x in xs)
    sxy = sum(x * y for x, y in zip(xs, ys))
    p = -(n * sxy - sx * sy) / (n * sxx - sx * sx)
    A = math.exp((sy + p * sx) / n)
    return p, A


# TEST 3A, grid 64 x 80, h = 0.25 (report lines 218-228)
rep = {12.0: -0.22927, 16.0: -0.21264, 20.0: -0.13291, 24.0: -0.08947,
       30.0: -0.05703, 36.0: -0.03985, 44.0: -0.02698}
Lr = lr_eff(64.0, 0.25)
print("TEST 3A (Lrho=64, h=0.25, Lr_eff=%.2f)" % Lr)
print("   R    F_rep      tail      tail/F_rep   F_raw     F_rep/F_N  F_raw/F_N")
raw = {}
for R, F in rep.items():
    t = tail(R, Lr)
    raw[R] = F - t
    print("  %4.0f  %+9.5f  %+9.5f   %6.2f%%    %+9.5f   %7.4f    %7.4f"
          % (R, F, t, 100 * t / F, raw[R], F / fN(R), raw[R] / fN(R)))
Rw = [24.0, 30.0, 36.0, 44.0]
p_rep, A_rep = powfit(Rw, [rep[r] for r in Rw])
p_raw, A_raw = powfit(Rw, [raw[r] for r in Rw])
print("Power-law fit R in [24,44]: reported |F| = %.2f R^-%.4f ; on-grid part only |F_raw| = %.2f R^-%.4f ; Newton %.2f R^-2"
      % (A_rep, p_rep, A_raw, p_raw, E1 * E1 / (4 * math.pi)))

# TEST 3B at R = 30 (report lines 235-239)
print("\nTEST 3B (R = 30)")
for (Lrho, h, ratio) in [(40, 0.25, 1.0254), (52, 0.25, 1.0092), (64, 0.25, 1.0030), (52, 0.16, 1.0091)]:
    L = lr_eff(Lrho, h)
    t = tail(30.0, L)
    Frep = ratio * fN(30.0)
    print("  Lrho=%2d h=%.2f Lr_eff=%.2f | F/F_N reported %.4f | tail/F_N = %+.4f | on-grid F_raw/F_N = %.4f"
          % (Lrho, h, L, ratio, t / fN(30.0), (Frep - t) / fN(30.0)))

# ---------------------------------------------------------------------------
# Discriminating control (added in revision r1, review finding F1).
# Baseline: what would the on-grid part be if sigma were EXACTLY the two-monopole
# superposition 1 - C/rA - C/rB everywhere on z = 0 (no cores)?  For that field the
# full-plane midplane integral equals tail(R, Lr=0) = -4 pi C^2 / R^2 (an exact 1/R^2
# law; equal to F_N up to (4 pi C / E)^2), so the part on rho in [0, Lr] is
#     F_mono_grid(R, Lr) = tail(R, 0) - tail(R, Lr).
# A truncated exact 1/R^2 force is NOT itself a power law R^-2; the correct baseline
# for the observed on-grid part F_raw is F_mono_grid, not R^-2.
# ---------------------------------------------------------------------------
print("\nCONTROL (exact two-monopole sigma on z=0, same truncation Lr)")
print("  full-plane monopole force / F_N at R=30: %.6f  [(4 pi C/E)^2 = %.6f]"
      % (tail(30.0, 0.0) / fN(30.0), (4 * math.pi * C1 / E1) ** 2))
mono = {}
print("   R    F_mono_grid   F_raw(obs)   F_raw/F_mono_grid   F_mono_grid/F_N")
for R in rep:
    mono[R] = tail(R, 0.0) - tail(R, Lr)
    print("  %4.0f   %+9.5f    %+9.5f       %7.4f            %7.4f"
          % (R, mono[R], raw[R], raw[R] / mono[R], mono[R] / fN(R)))
p_mono, A_mono = powfit(Rw, [mono[r] for r in Rw])
print("Power-law fit R in [24,44]: exact-monopole truncated on-grid |F| = %.2f R^-%.4f ; observed on-grid R^-%.4f"
      % (A_mono, p_mono, p_raw))
print("TEST 3B control at R = 30:")
for (Lrho, h, ratio) in [(40, 0.25, 1.0254), (52, 0.25, 1.0092), (64, 0.25, 1.0030), (52, 0.16, 1.0091)]:
    L = lr_eff(Lrho, h)
    m = (tail(30.0, 0.0) - tail(30.0, L)) / fN(30.0)
    o = (ratio * fN(30.0) - tail(30.0, L)) / fN(30.0)
    print("  Lrho=%2d h=%.2f | monopole on-grid/F_N = %.4f | observed on-grid/F_N = %.4f | obs/mono = %.4f"
          % (Lrho, h, m, o, o / m))
