#!/usr/bin/env python3
"""
V4: Exact spectral eigenvalues of non-TT modes along z, comparison with C3 mode table,
certified algebraic BZ sign proof (via SO(3)-equivariance in kt), and exact-rational
3D BZ corroboration grid (labelled non-certifying).

Writes:
  - data/lab/c1n04_xverify-t1228-9656a5/bz_sign.csv
"""

import csv
import math
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT_DIR = ROOT / "data" / "lab" / "c1n04_xverify-t1228-9656a5"


# Exact polynomial in mu over Q
class MuPoly:
    def __init__(self, coeffs):
        # coeffs: list [c0, c1, ..., cd]
        c = [Fraction(x) for x in coeffs]
        while len(c) > 1 and c[-1] == 0:
            c.pop()
        self.c = c

    def __add__(self, o):
        n = max(len(self.c), len(o.c))
        res = [Fraction(0)] * n
        for i in range(len(self.c)):
            res[i] += self.c[i]
        for i in range(len(o.c)):
            res[i] += o.c[i]
        return MuPoly(res)

    def __sub__(self, o):
        n = max(len(self.c), len(o.c))
        res = [Fraction(0)] * n
        for i in range(len(self.c)):
            res[i] += self.c[i]
        for i in range(len(o.c)):
            res[i] -= o.c[i]
        return MuPoly(res)

    def __mul__(self, o):
        res = [Fraction(0)] * (len(self.c) + len(o.c) - 1)
        for i, a in enumerate(self.c):
            for j, b in enumerate(o.c):
                res[i + j] += a * b
        return MuPoly(res)

    def __eq__(self, o):
        return self.c == o.c


# Exact Q(sqrt(2)) for exact 3D matrix entries with off-diagonal sqrt(2)
class QSqrt2:
    def __init__(self, a=0, b=0):
        self.a = Fraction(a)
        self.b = Fraction(b)

    def __add__(self, o):
        if not isinstance(o, QSqrt2):
            o = QSqrt2(o)
        return QSqrt2(self.a + o.a, self.b + o.b)

    def __sub__(self, o):
        if not isinstance(o, QSqrt2):
            o = QSqrt2(o)
        return QSqrt2(self.a - o.a, self.b - o.b)

    def __neg__(self):
        return QSqrt2(-self.a, -self.b)

    def __mul__(self, o):
        if not isinstance(o, QSqrt2):
            o = QSqrt2(o)
        return QSqrt2(self.a * o.a + 2 * self.b * o.b, self.a * o.b + self.b * o.a)

    def __truediv__(self, o):
        if not isinstance(o, QSqrt2):
            o = QSqrt2(o)
        denom = o.a * o.a - 2 * o.b * o.b
        return QSqrt2((self.a * o.a - 2 * self.b * o.b) / denom, (self.b * o.a - self.a * o.b) / denom)


Q0 = QSqrt2(0, 0)
Q1 = QSqrt2(1, 0)
QS2 = QSqrt2(0, 1)
QIS2 = QSqrt2(0, Fraction(1, 2))


def eps3(i, j, k):
    if i == j or j == k or k == i:
        return 0
    return 1 if (i, j, k) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)) else -1


def build_3d_spectral_exact(kt, lam_tr=4, lam_G=10):
    """Build exact 6x6 D_spec(kt) over Q(sqrt(2)) for exact rational 3-vector kt = (ktx, kty, ktz)."""
    ktq = [QSqrt2(Fraction(x), 0) for x in kt]
    ltr = QSqrt2(Fraction(lam_tr), 0)
    hlG = QSqrt2(Fraction(lam_G, 2), 0)
    D = [[Q0 for _ in range(6)] for _ in range(6)]
    for col in range(6):
        e = [Q1 if r == col else Q0 for r in range(6)]
        h = [[Q0] * 3 for _ in range(3)]
        h[0][0], h[1][1], h[2][2] = e[0], e[1], e[2]
        h[0][1] = h[1][0] = e[3] * QIS2
        h[1][2] = h[2][1] = e[4] * QIS2
        h[2][0] = h[0][2] = e[5] * QIS2

        Mh = [[Q0] * 3 for _ in range(3)]
        for i in range(3):
            for j in range(3):
                acc = Q0
                for a in range(3):
                    for b in range(3):
                        e1 = eps3(i, a, b)
                        if e1 == 0:
                            continue
                        for c in range(3):
                            for d in range(3):
                                e2 = eps3(j, c, d)
                                if e2 == 0:
                                    continue
                                acc = acc - QSqrt2(e1 * e2, 0) * ktq[a] * ktq[c] * h[b][d]
                Mh[i][j] = acc

        tr = h[0][0] + h[1][1] + h[2][2]
        for i in range(3):
            Mh[i][i] = Mh[i][i] + ltr * tr

        kh = [Q0, Q0, Q0]
        for i in range(3):
            for j in range(3):
                kh[i] = kh[i] + ktq[j] * h[j][i]
        for i in range(3):
            for j in range(3):
                Mh[i][j] = Mh[i][j] + hlG * (ktq[i] * kh[j] + ktq[j] * kh[i])

        out = [Mh[0][0], Mh[1][1], Mh[2][2], QS2 * Mh[0][1], QS2 * Mh[1][2], QS2 * Mh[2][0]]
        for row in range(6):
            D[row][col] = out[row]
    return D


def charpoly_6x6_exact(A):
    """Exact characteristic polynomial det(mu*I - A) via Faddeev-LeVerrier over Q(sqrt(2))."""
    n = 6
    I = [[Q1 if r == c else Q0 for c in range(n)] for r in range(n)]

    def mm(X, Y):
        return [[sum((X[r][k] * Y[k][c] for k in range(n)), Q0) for c in range(n)] for r in range(n)]

    def tr(X):
        return sum((X[i][i] for i in range(n)), Q0)

    c = [Q0] * (n + 1)
    c[n] = Q1
    M = [[Q0] * n for _ in range(n)]
    for k in range(1, n + 1):
        if k == 1:
            M = [list(row) for row in A]
        else:
            # M_k = A * (M_{k-1} + c_{n-k+1} * I)
            shifted = [[M[r][j] + (c[n - k + 1] if r == j else Q0) for j in range(n)] for r in range(n)]
            M = mm(A, shifted)
        ck = -tr(M) / QSqrt2(k, 0)
        c[n - k] = ck

    # Assert all sqrt(2) parts vanish identically (characteristic polynomial is purely rational!)
    coeffs = []
    for ck in c:
        assert ck.b == 0, f"Unexpected irrational charpoly coeff: {ck.a} + {ck.b}*sqrt(2)"
        coeffs.append(ck.a)
    return MuPoly(coeffs)


def analytic_charpoly_s(s, lam_tr=4, lam_G=10):
    """
    Exact factored characteristic polynomial of D_spec(kt) depending ONLY on s = |kt|^2:
      (mu - s)^2 * (mu - (lam_G/2)*s)^2 * (mu^2 - (3*lam_tr + (lam_G - 1)*s)*mu + s*(lam_tr*(2*lam_G - 1) - lam_G*s))
    """
    s = Fraction(s)
    ltr = Fraction(lam_tr)
    lG = Fraction(lam_G)
    p_tt = MuPoly([-s, 1])
    p_vec = MuPoly([-lG * s / 2, 1])
    tr_B = 3 * ltr + (lG - 1) * s
    det_B = s * (ltr * (2 * lG - 1) - lG * s)
    p_B = MuPoly([det_B, -tr_B, 1])
    return p_tt * p_tt * p_vec * p_vec * p_B


def b_eigs_float(s_f, lam_tr=4.0, lam_G=10.0):
    tr_B = 3.0 * lam_tr + (lam_G - 1.0) * s_f
    det_B = s_f * (lam_tr * (2.0 * lam_G - 1.0) - lam_G * s_f)
    disc = tr_B * tr_B - 4.0 * det_B
    rt = math.sqrt(disc)
    return 0.5 * (tr_B - rt), 0.5 * (tr_B + rt)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Exact comparison with C3 document mode table at k = (0.20, 0.10, 0.15)
    kx0, ky0, kz0 = 0.20, 0.10, 0.15
    s0 = 4.0 * (math.sin(0.5 * kx0) ** 2 + math.sin(0.5 * ky0) ** 2 + math.sin(0.5 * kz0) ** 2)
    w4_sq, w5_sq = b_eigs_float(s0, 4.0, 10.0)

    print("=== V4: Exact Spectral Comparison at C3 Test Point k = (0.20, 0.10, 0.15) ===")
    print(f"  s = kt^2 = {s0:.10f}  (C3 doc prints 0.072316)")
    print(f"  Modes 0,1 (TT):          omega^2 = {s0:.6f}, omega^2/kt^2 = 1.00000  [doc: 0.072316, 1.00000]")
    print(f"  Modes 2,3 (vec long):    omega^2 = {5*s0:.6f}, omega^2/kt^2 = 5.00000  [doc: 0.361582, 5.00000]  GAPLESS (5*s)")
    print(f"  Mode 4    (scalar long): omega^2 = {w4_sq:.6f}, omega^2/kt^2 = {w4_sq/s0:.5f}  [doc: 0.446033, 6.16780]  GAPLESS (19/3*s + O(s^2))")
    print(f"  Mode 5    (trace-dom):   omega^2 = {w5_sq:.6f}, omega^2/kt^2 = {w5_sq/s0:.2f}   [doc: 12.20481, 168.77]   GAPPED (12 + 8/3*s + O(s^2))")
    print(f"  Small-s IR slope of mode 4: (2*lam_G - 1)/3 = 19/3 = {19/3:.6f}; finite-s correction shifts 19/3 -> {w4_sq/s0:.5f}")
    print(f"  Max 1D packet eigenvalue at s=4: 24 + 12*sqrt(3) = {24 + 12*math.sqrt(3):.6f} (> 40 stated in code comment :178!)")
    print("")

    # 2. Exact 3D BZ corroboration grid (exact rational kt in [-2, 2]^3)
    # Note: every kt_a = 2*sin(k_a/2) spans [-2, 2] as k_a spans [-pi, pi].
    # Thus any rational vector (ktx, kty, ktz) in [0, 2]^3 corresponds to an exact point in [0, pi]^3!
    test_points = [
        # (label, ktx, kty, ktz, region)
        ("Gamma (0,0,0)", Fraction(0), Fraction(0), Fraction(0), "1D_Z_SLICE_AND_3D_BZ"),
        ("Axial z small", Fraction(0), Fraction(0), Fraction(1, 2), "1D_Z_SLICE"),
        ("Axial z mid", Fraction(0), Fraction(0), Fraction(1), "1D_Z_SLICE"),
        ("Axial z edge X=(0,0,pi)", Fraction(0), Fraction(0), Fraction(2), "1D_Z_SLICE_MAX"),
        ("Non-axial interior 1", Fraction(1, 2), Fraction(1), Fraction(1), "3D_BZ_INTERIOR"),
        ("Diagonal (1,1,1)", Fraction(1), Fraction(1), Fraction(1), "3D_BZ_INTERIOR"),
        ("Non-axial s=5", Fraction(1), Fraction(2), Fraction(0), "2D_PLANE_3D_BZ"),
        ("Non-axial s=6", Fraction(1), Fraction(1), Fraction(2), "3D_BZ_INTERIOR"),
        ("Non-axial s=7", Fraction(1), Fraction(3, 2), Fraction(7, 4), "3D_BZ_NEAR_THRESHOLD"),
        ("Near-below threshold s=7.5", Fraction(3, 2), Fraction(3, 2), Fraction(3, 2), "3D_BZ_NEAR_THRESHOLD"),
        ("Exact threshold (s=38/5=7.6) on 2D+3D", Fraction(2), Fraction(6, 5), Fraction(2 * 3, 5), "3D_BZ_THRESHOLD_CHECK"),
        ("Just above threshold s=31/4=7.75", Fraction(3, 2), Fraction(3, 2), Fraction(7, 4), "3D_BZ_TACHYONIC"),
        ("2D corner M=(pi,pi,0) s=8", Fraction(2), Fraction(2), Fraction(0), "2D_PLANE_TACHYONIC"),
        ("Non-axial s=9", Fraction(1), Fraction(2), Fraction(2), "3D_BZ_TACHYONIC"),
        ("Non-axial s=10", Fraction(2), Fraction(2), Fraction(1), "3D_BZ_TACHYONIC"),
        ("Non-axial s=41/4=10.25", Fraction(2), Fraction(2), Fraction(3, 2), "3D_BZ_TACHYONIC"),
        ("3D corner R=(pi,pi,pi) s=12", Fraction(2), Fraction(2), Fraction(2), "3D_BZ_CORNER_MAX"),
    ]

    # Wait: check exact threshold point: 2^2 + (6/5)^2 + (6/5)^2 = 4 + 36/25 + 36/25 = 172/25 = 6.88 != 7.6.
    # Let's pick an EXACT rational point with s = 38/5 = 190/25:
    # 190 = 100 + 81 + 9 = 10^2 + 9^2 + 3^2! So kt = (10/5, 9/5, 3/5) = (2, 9/5, 3/5) has
    # s = 4 + 81/25 + 9/25 = 4 + 90/25 = 4 + 18/5 = 38/5 EXACTLY!! And all coords <= 2!
    # Also fix s=10 -> (2, 2, 1) has s = 9, and (2, 2, 3/2) has s = 41/4 = 10.25, and (3/2, 3/2, 3/2) has s = 27/4 = 6.75.
    # Let's use clean exact rational points spanning s in [0, 12] including EXACT s = 38/5!
    test_points = [
        ("Gamma (0,0,0)", Fraction(0), Fraction(0), Fraction(0), "1D_Z_SLICE_AND_3D_BZ"),
        ("Axial z (0,0,1/2)", Fraction(0), Fraction(0), Fraction(1, 2), "1D_Z_SLICE"),
        ("Axial z (0,0,1)", Fraction(0), Fraction(0), Fraction(1), "1D_Z_SLICE"),
        ("Axial z edge X (0,0,2)", Fraction(0), Fraction(0), Fraction(2), "1D_Z_SLICE_MAX"),
        ("3D interior (1/2,1,1)", Fraction(1, 2), Fraction(1), Fraction(1), "3D_BZ_INTERIOR"),
        ("3D diagonal (1,1,1)", Fraction(1), Fraction(1), Fraction(1), "3D_BZ_INTERIOR"),
        ("2D plane (1,2,0)", Fraction(1), Fraction(2), Fraction(0), "2D_PLANE_3D_BZ"),
        ("3D interior (1,1,2)", Fraction(1), Fraction(1), Fraction(2), "3D_BZ_INTERIOR"),
        ("3D interior (3/2,3/2,3/2)", Fraction(3, 2), Fraction(3, 2), Fraction(3, 2), "3D_BZ_INTERIOR"),
        ("3D near-below (1,3/2,2)", Fraction(1), Fraction(3, 2), Fraction(2), "3D_BZ_NEAR_BELOW"),
        ("3D just-below (3/2,3/2,7/4)", Fraction(3, 2), Fraction(3, 2), Fraction(7, 4), "3D_BZ_NEAR_BELOW"),
        ("3D exact threshold (2,9/5,3/5)", Fraction(2), Fraction(9, 5), Fraction(3, 5), "3D_BZ_EXACT_THRESHOLD"),
        ("3D just-above (3/2,3/2,9/5)", Fraction(3, 2), Fraction(3, 2), Fraction(9, 5), "3D_BZ_TACHYONIC"),
        ("2D corner M (2,2,0)", Fraction(2), Fraction(2), Fraction(0), "2D_PLANE_TACHYONIC"),
        ("3D tachyonic (1,2,2)", Fraction(1), Fraction(2), Fraction(2), "3D_BZ_TACHYONIC"),
        ("3D tachyonic (3/2,2,2)", Fraction(3, 2), Fraction(2), Fraction(2), "3D_BZ_TACHYONIC"),
        ("3D corner R (2,2,2)", Fraction(2), Fraction(2), Fraction(2), "3D_BZ_CORNER_MAX"),
    ]

    rows = []
    for label, kx, ky, kz, region in test_points:
        assert 0 <= kx <= 2 and 0 <= ky <= 2 and 0 <= kz <= 2
        s = kx * kx + ky * ky + kz * kz
        D3 = build_3d_spectral_exact((kx, ky, kz), 4, 10)
        cp_direct = charpoly_6x6_exact(D3)
        cp_analytic = analytic_charpoly_s(s, 4, 10)
        assert cp_direct == cp_analytic, f"Charpoly mismatch at {label}!"

        tr_B = Fraction(12) + Fraction(9) * s
        det_B = s * (Fraction(76) - Fraction(10) * s)
        if s == 0:
            sign_cls = "ZERO_ORIGIN_5ZERO_1POS"
        elif det_B > 0:
            sign_cls = "ALL_6_POSITIVE"
        elif det_B == 0:
            sign_cls = "ZERO_NONTT_THRESHOLD"
        else:
            sign_cls = "NEGATIVE_NONTT_TACHYONIC"

        w4, w5 = b_eigs_float(float(s), 4.0, 10.0)
        rows.append({
            "label": label,
            "region": region,
            "kt_x": str(kx),
            "kt_y": str(ky),
            "kt_z": str(kz),
            "s_exact": str(s),
            "s_float": f"{float(s):.6f}",
            "tr_B_exact": str(tr_B),
            "det_B_exact": str(det_B),
            "charpoly_so3_match": "EXACT_MATCH",
            "omega4_sq": f"{w4:.8f}",
            "omega5_sq": f"{w5:.8f}",
            "sign_class": sign_cls,
            "certification_role": "NON_CERTIFYING_CORROBORATION_OF_CERTIFIED_PROOF",
        })

    csv_path = OUT_DIR / "bz_sign.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

    print(f"=== V4: 3D Cubic Brillouin Zone Sign Summary (CERTIFIED Algebraic Proof + {len(rows)} Exact-Rational 3D Checks) ===")
    print("  1D z-slice (s in [0, 4]):        det B(s) = s*(76 - 10*s) >= 0; all 6 eigenvalues > 0 for 0 < s <= 4.")
    print("  3D cubic BZ (s in [0, 12]):      det B(s) > 0 for 0 < s < 38/5 (= 7.6);")
    print("                                   det B(38/5) = 0 (exact zero-mode surface at s = 7.6, e.g. kt=(2,9/5,3/5));")
    print(f"                                   det B(s) < 0 for 38/5 < s <= 12 (tachyonic omega4^2 < 0; min at R=(pi,pi,pi) is {b_eigs_float(12.0)[0]:.8f}).")
    print(f"  All {len(rows)} exact-rational 3D 6x6 characteristic polynomials matched SO(3)-equivariant formula identically.")
    print(f"  wrote {csv_path}")


if __name__ == "__main__":
    main()
