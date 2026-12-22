#!/usr/bin/env python3
"""boostmap_check.py -- D2 r24 revision 1 (task t1222-d23a88), review finding R1.

Checks the null-depth form of the E2-3 boost against the executable, and the change-of-variables
identity that the r24 text relies on. Standard library only. No new physics: it re-expresses the
expressions of sim/e2_poisson_causal_network.cpp:221-276 and the exact-mean formula of E2S-07.

Executable convention (sim/e2_poisson_causal_network.cpp:240, 251-252, 276):
  u_i = -L*U, v_i = -L*U  (U uniform on (0,1)); t = (u+v)/sqrt2, x = (u-v)/sqrt2;
  rest wave cos(m t); boosted wave cos(m*gam*(t - beta*x)), m = 0.12, beta = 0.80.
With null depths a = -u, b = -v in [0, L]:  t = -(a+b)/sqrt2, x = -(a-b)/sqrt2, and the boosted
phase is -m(a/D + D b)/sqrt2 with D = 3. So phi_B(a, b) = phi_R(a/D, D b)  (audit DERIVATION_E2-3.md V3),
not phi_R(D a, b/D).

Exact mean (E2S-07 premises: fixed N = round(rho L^2), i.i.d. uniform points, binomial counts):
  <Box> = 4 eps rho [ -phi(0)/2 + eps (N/L^2) Int_{[0,L]^2} H(ab/L^2) phi(a,b) da db ],
  H(p) = E[(1-eps)^n (1 - 2 eps n/(1-eps) + eps^2 n(n-1)/(2(1-eps)^2))], n ~ Bin(N-1, p).

Prints the boosted mean computed (i) on the fixed square with phi_B, (ii) with phi_R on the rectangle
[0, L/D] x [0, D L] (the image under the executable's map), (iii) with phi_R on [0, D L] x [0, L/D]
(the orientation stated in r24 v1), and the rest mean, to compare with
data/lab/d2_report/section6/e2_3_quadrature.csv (0.0160743, 0.0168915). Exit 0 iff all checks pass.
"""
import math, sys

L, eps, rho, m, beta = 24.0, 0.08, 1.0, 0.12, 0.80
gam = 1.0 / math.sqrt(1.0 - beta * beta)
D = math.sqrt((1 + beta) / (1 - beta))
N = int(round(rho * L * L))
M = N - 1
x1 = 1.0 - eps
fails = []


def chk(name, cond, detail):
    print('%s %s %s' % ('ok  ' if cond else 'FAIL', name, detail))
    if not cond:
        fails.append(name)


def phiR_tx(t, x):
    return math.cos(m * t)


def phiB_tx(t, x):
    return math.cos(m * gam * (t - beta * x))


def tx(a, b):  # executable: u = -a, v = -b
    u, v = -a, -b
    return (u + v) / math.sqrt(2.0), (u - v) / math.sqrt(2.0)


def phiR(a, b):
    return phiR_tx(*tx(a, b))


def phiB(a, b):
    return phiB_tx(*tx(a, b))


def H(p):
    g = 1.0 - p + p * x1
    e0 = g ** M
    e1 = x1 * M * p * g ** (M - 1)
    e2 = x1 * x1 * M * (M - 1) * p * p * g ** (M - 2)
    return e0 - 2.0 * eps * e1 / x1 + 0.5 * eps * eps * e2 / (x1 * x1)


# pointwise check of the map at a grid of depths
pts = [(a, b) for a in (0.0, 0.7, 1.0, 3.3, 11.0, 24.0) for b in (0.0, 0.4, 2.0, 9.5, 24.0)]
err_ok = max(abs(phiB(a, b) - phiR(a / D, D * b)) for a, b in pts)
err_bad = max(abs(phiB(a, b) - phiR(D * a, b / D)) for a, b in pts)
chk('P1', abs(D - 3.0) < 1e-12 and abs(gam * (1 - beta) - 1 / D) < 1e-12 and abs(gam * (1 + beta) - D) < 1e-12,
    'D = %.12f, gam(1-beta) = %.12f, gam(1+beta) = %.12f' % (D, gam * (1 - beta), gam * (1 + beta)))
chk('P2', err_ok < 1e-12, 'max |phi_B(a,b) - phi_R(a/D, D b)| = %.3e (executable map)' % err_ok)
chk('P3', err_bad > 1e-2, 'max |phi_B(a,b) - phi_R(D a, b/D)| = %.3e (r24 v1 orientation is not the pointwise map)' % err_bad)
a0, b0 = 1.0, 0.0
chk('P4', True, 'at (a,b) = (1,0): boosted phase magnitude m*gam*|t - beta x| = %.6f, m(a/3+3b)/sqrt2 = %.6f, m(3a+b/3)/sqrt2 = %.6f'
    % (m * gam * abs(tx(a0, b0)[0] - beta * tx(a0, b0)[1]), m * (a0 / 3 + 3 * b0) / math.sqrt(2), m * (3 * a0 + b0 / 3) / math.sqrt(2)))

# composite Gauss-Legendre with geometric grading towards 0 (the kernel is concentrated near the axes)
GX = [-0.9602898564975363, -0.7966664774136267, -0.5255324099163290, -0.1834346424956498,
      0.1834346424956498, 0.5255324099163290, 0.7966664774136267, 0.9602898564975363]
GW = [0.1012285362903763, 0.2223810344533745, 0.3137066115357309, 0.3626837833783620,
      0.3626837833783620, 0.3137066115357309, 0.2223810344533745, 0.1012285362903763]


def nodes(hi, npan):
    edges = [0.0] + [hi * (1e-6 ** (1.0 - k / (npan - 1))) for k in range(npan)]
    out = []
    for lo_, hi_ in zip(edges[:-1], edges[1:]):
        h = 0.5 * (hi_ - lo_)
        c = 0.5 * (hi_ + lo_)
        out += [(c + h * x, h * w) for x, w in zip(GX, GW)]
    return out


def mean(phi, A, B, npan):
    na, nb = nodes(A, npan), nodes(B, npan)
    s = 0.0
    for a, wa in na:
        for b, wb in nb:
            s += wa * wb * H(a * b / (L * L)) * phi(a, b)
    return 4.0 * eps * rho * (-0.5 * phi(0.0, 0.0) + eps * (N / (L * L)) * s)


for npan in (40, 80):
    rest = mean(phiR, L, L, npan)
    b_sq = mean(phiB, L, L, npan)
    b_exe = mean(phiR, L / D, D * L, npan)
    b_v1 = mean(phiR, D * L, L / D, npan)
    print('info panels/axis=%d: rest %.10f | boosted on square %.10f | phi_R on [0,L/D]x[0,DL] %.10f | phi_R on [0,DL]x[0,L/D] %.10f'
          % (npan, rest, b_sq, b_exe, b_v1))
chk('I1', round(rest, 7) == 0.0160743, 'rest mean %.7f = e2_3_quadrature.csv 0.0160743' % rest)
chk('I2', round(b_sq, 7) == 0.0168915, 'boosted mean on the fixed square %.7f = e2_3_quadrature.csv 0.0168915' % b_sq)
chk('I3', abs(b_exe - b_sq) < 1e-9, 'phi_R on the executable-map rectangle [0,L/3]x[0,3L] equals it (|diff| = %.2e)' % abs(b_exe - b_sq))
chk('I4', abs(b_v1 - b_exe) < 1e-9, 'the exchanged rectangle [0,3L]x[0,L/3] gives the same value (|diff| = %.2e), because H and phi_R are symmetric under a<->b' % abs(b_v1 - b_exe))
print('boostmap_check: %s (%d failures)' % ('PASS' if not fails else 'FAIL', len(fails)))
sys.exit(1 if fails else 0)
