"""Revision 1 (review finding R1): I2 is existential, not universal.

Usage: python3 -I -B i2_scope_check.py OUTDIR   -> OUTDIR/I2_scope_check.txt; exit 0 iff both checks hold.

Uses the exact port verlet() of i1_i2_dynamics.py (cpp:202-235). One step, N=12, dt=1/20, lam_tr=4, lam_G=10,
h=diag(f,f,0), E=0.
 (A) The reviewer's profile: f0=1570, f1=1, f2=0, f[n+1] = -1570 f[n]/9 - f[n-1] (n=2..9), f11 = 1570 f10 + 9 f9.
     It is non-constant, yet E_zz = 0 at all 12 sites after one step, so "non-constant f implies Delta_z E_zz != 0"
     is false for this construction.
 (B) Discriminating control: the same profile with f0 -> f0+1 gives E_zz != 0 (reviewer: E_zz(1) = 1/4000).
 Also re-states that the tested profile f_n = n^2/3 - n/2 does leave the surface (the existential I2 statement).
"""
import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from i1_i2_dynamics import verlet, run_i2  # noqa: E402


def profile(f0):
    f = [F(0)] * 12
    f[0], f[1], f[2] = F(f0), F(1), F(0)
    for n in range(2, 10):
        f[n + 1] = -F(1570) * f[n] / 9 - f[n - 1]
    f[11] = 1570 * f[10] + 9 * f[9]
    return f


def ezz_one_step(f):
    h = [[x, x, F(0), F(0), F(0), F(0)] for x in f]
    E = [[F(0)] * 6 for _ in f]
    hh, ee = verlet(h, E, F(1, 20), 1)
    return [e[2] for e in ee]


def main(outdir):
    fa = profile(1570)
    ea = ezz_one_step(fa)
    a_ok = len(set(fa)) > 1 and all(x == 0 for x in ea)
    fb = profile(1571)
    eb = ezz_one_step(fb)
    b_ok = any(x != 0 for x in eb)
    ft = [F(n * n, 3) - F(n, 2) for n in range(12)]
    Ezz, dz = run_i2(ft)
    t_ok = all(any(dz[k][j] != 0 for j in range(2, 8)) for k in dz)
    L = ['I2-scope: one step, N=12, dt=1/20, lam_tr=4, lam_G=10, h=diag(f,f,0), E=0',
         '(A) reviewer profile f = %s' % [str(x) for x in fa],
         '(A) distinct values in f: %d; E_zz after one step = %s' % (len(set(fa)), [str(x) for x in ea]),
         '(A) RESULT non-constant f with E_zz == 0 at all sites (universal reading false): %s' % a_ok,
         '(B) control f0=1571: E_zz after one step = %s' % [str(x) for x in eb],
         '(B) RESULT perturbation detected (E_zz != 0 somewhere): %s' % b_ok,
         '(T) tested profile f_n=n^2/3-n/2: Delta_z E_zz != 0 at deep-interior sites for all stencils: %s' % t_ok,
         'CONCLUSION: I2 holds as an existential statement for the tested profile; it is not a property of every non-constant f.']
    with open(os.path.join(outdir, 'I2_scope_check.txt'), 'w') as fh:
        fh.write('\n'.join(L) + '\n')
    print('\n'.join(L[3:4] + L[5:]))
    return 0 if (a_ok and b_ok and t_ok) else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
