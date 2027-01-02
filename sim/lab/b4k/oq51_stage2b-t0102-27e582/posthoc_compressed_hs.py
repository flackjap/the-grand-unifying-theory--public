#!/usr/bin/env python3
"""POST-HOC, NONBINDING (PREREG addendum A1, 2027-01-02): HS norm of the compression P_perp T_0 P_perp,
  ||P T P||_HS^2 = ||T||_HS^2 - 2 ||T phi||^2 + <T phi, phi>^2   (phi = normalized rho_f = r f in L^2(dr)),
evaluated by trapezoid quadrature (h in {0.02, 0.01}, [0,30]).  Not an upper bound (quadrature on a subtracted term);
no verdict depends on it.  Usage: python3 -I posthoc_compressed_hs.py OUTFILE BG1 BG2"""
import math, sys, os
sys.dont_write_bytecode = True   # no __pycache__ in the committed tree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stage2b as S   # noqa: E402  (same directory; imported for the identical background interpolation)


def compressed(pr, R, h):
    n = int(round(R / h)); r = [k * h for k in range(n + 1)]
    w = [h] * (n + 1); w[0] = w[-1] = 0.5 * h
    fs = [pr.f_sigma(x if x > 0 else 1e-9) for x in r]
    m = [a * b for a, b in fs]
    rho = [r[k] * fs[k][0] for k in range(n + 1)]
    nr = math.sqrt(sum(w[k] * rho[k] ** 2 for k in range(n + 1)))
    phi = [x / nr for x in rho]
    # (T phi)(r_i) = sum_j w_j min(r_i,r_j) m_i m_j phi_j
    pre = [0.0] * (n + 1); acc = 0.0
    for j in range(n + 1):
        acc += w[j] * r[j] * m[j] * phi[j]; pre[j] = acc
    suf = [0.0] * (n + 2); acc = 0.0
    for j in range(n, -1, -1):
        suf[j] = acc; acc += w[j] * m[j] * phi[j]
    Tphi = [m[i] * (pre[i] + r[i] * suf[i]) for i in range(n + 1)]
    nT2 = sum(w[k] * Tphi[k] ** 2 for k in range(n + 1))
    q = sum(w[k] * Tphi[k] * phi[k] for k in range(n + 1))
    hs2, _ = S.hs_integral(lambda x: (lambda t: t[0] * t[1])(pr.f_sigma(x if x > 0 else 1e-9)), R, h)
    return hs2, nT2, q, hs2 - 2 * nT2 + q * q


def main():
    out = sys.argv[1]; P = [S.Profile(p) for p in sys.argv[2:4]]
    L = ['# POST-HOC NONBINDING diagnostic (PREREG addendum A1). Columns: background h R HS^2 ||Tphi||^2 <Tphi,phi> '
         'HS_c^2 8*HS_c']
    for bi, pr in enumerate(P):
        for h in (0.02, 0.01):
            hs2, nT2, q, c2 = compressed(pr, 30.0, h)
            L.append('B%d %.2f 30 %.10e %.10e %.10e %.10e %.8f' % (bi + 1, h, hs2, nT2, q, c2, 8 * math.sqrt(max(c2, 0))))
    with open(out, 'w') as fh:
        fh.write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
