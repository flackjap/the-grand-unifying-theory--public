#!/usr/bin/env python3
"""
Exact-arithmetic verification for V1 and V2 (C1N-04 independent cross-provider verification).

Implements the exact algebraic operators from sim/c3_emergent_spin2.cpp using pure
exact rational polynomial arithmetic over Q[s] extended by sqrt(2) (no floating-point
arithmetic anywhere).

Premises (source locators in sim/c3_emergent_spin2.cpp):
  - Basis encoding/decoding: lines 32-44
  - Levi-Civita symbol: lines 47-50
  - Spectral operator build_lattice_dyn_matrix: lines 54-97
  - Real-space packet initialization: lines 187-199
  - Real-space packet operator compute_acc: lines 202-224
  - Unprojected Velocity-Verlet loop: lines 228-235

Outputs:
  - data/lab/c1n04_xverify-t1228-9656a5/symbol_exact.txt
  - data/lab/c1n04_xverify-t1228-9656a5/invariance.txt
"""

from fractions import Fraction
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[3]
OUT_DIR = ROOT / "data" / "lab" / "c1n04_xverify-t1228-9656a5"


class Poly:
    """Exact polynomial in s = kt_z^2 with Fraction coefficients."""

    def __init__(self, coeffs=None):
        if coeffs is None:
            coeffs = {}
        elif isinstance(coeffs, (int, Fraction)):
            coeffs = {0: Fraction(coeffs)} if coeffs != 0 else {}
        else:
            coeffs = {k: Fraction(v) for k, v in coeffs.items() if Fraction(v) != 0}
        self.c = coeffs

    def __add__(self, other):
        if not isinstance(other, Poly):
            other = Poly(other)
        res = dict(self.c)
        for k, v in other.c.items():
            res[k] = res.get(k, Fraction(0)) + v
        return Poly(res)

    def __radd__(self, other):
        return self + other

    def __neg__(self):
        return Poly({k: -v for k, v in self.c.items()})

    def __sub__(self, other):
        return self + (-other if isinstance(other, Poly) else -Poly(other))

    def __rsub__(self, other):
        return Poly(other) - self

    def __mul__(self, other):
        if not isinstance(other, Poly):
            other = Poly(other)
        res = {}
        for k1, v1 in self.c.items():
            for k2, v2 in other.c.items():
                res[k1 + k2] = res.get(k1 + k2, Fraction(0)) + v1 * v2
        return Poly(res)

    def __rmul__(self, other):
        return self * other

    def __eq__(self, other):
        if not isinstance(other, Poly):
            other = Poly(other)
        return self.c == other.c

    def is_zero(self):
        return len(self.c) == 0

    def eval_at(self, val):
        val = Fraction(val)
        total = Fraction(0)
        for deg, coeff in self.c.items():
            total += coeff * (val ** deg)
        return total

    def fmt(self, var="s"):
        if not self.c:
            return "0"
        terms = []
        for deg in sorted(self.c.keys()):
            v = self.c[deg]
            sign = "-" if v < 0 else "+"
            av = abs(v)
            if deg == 0:
                body = f"{av}"
            elif deg == 1:
                body = var if av == 1 else f"{av}*{var}"
            else:
                body = f"{var}^{deg}" if av == 1 else f"{av}*{var}^{deg}"
            if not terms:
                terms.append(f"-{body}" if sign == "-" else body)
            else:
                terms.append(f" {sign} {body}")
        return "".join(terms)

    def __repr__(self):
        return self.fmt()


class QSqrt2Poly:
    """Exact element a + b*sqrt(2) where a, b are Poly(s) over Q[s]."""

    def __init__(self, a=0, b=0):
        self.a = a if isinstance(a, Poly) else Poly(a)
        self.b = b if isinstance(b, Poly) else Poly(b)

    def __add__(self, o):
        if not isinstance(o, QSqrt2Poly):
            o = QSqrt2Poly(o)
        return QSqrt2Poly(self.a + o.a, self.b + o.b)

    def __neg__(self):
        return QSqrt2Poly(-self.a, -self.b)

    def __sub__(self, o):
        if not isinstance(o, QSqrt2Poly):
            o = QSqrt2Poly(o)
        return QSqrt2Poly(self.a - o.a, self.b - o.b)

    def __mul__(self, o):
        if not isinstance(o, QSqrt2Poly):
            o = QSqrt2Poly(o)
        return QSqrt2Poly(
            self.a * o.a + Poly(2) * self.b * o.b,
            self.a * o.b + self.b * o.a,
        )

    def is_rational(self):
        return self.b.is_zero()

    def as_poly(self):
        assert self.is_rational(), f"Non-rational sqrt(2) part: {self.b}"
        return self.a

    def fmt(self, var="s"):
        if self.b.is_zero():
            return self.a.fmt(var)
        if self.a.is_zero():
            return f"({self.b.fmt(var)})*sqrt(2)"
        return f"({self.a.fmt(var)}) + ({self.b.fmt(var)})*sqrt(2)"


ZERO = QSqrt2Poly(0, 0)
ONE = QSqrt2Poly(1, 0)
SQRT2 = QSqrt2Poly(0, 1)
ISQRT2 = QSqrt2Poly(0, Fraction(1, 2))  # 1/sqrt(2) = sqrt(2)/2
S_VAR = QSqrt2Poly(Poly({1: Fraction(1)}), 0)


def eps3(i, j, k):
    """Exact port of sim/c3_emergent_spin2.cpp:47-50."""
    if i == j or j == k or k == i:
        return 0
    if (i, j, k) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
        return 1
    return -1


def vec_to_sym(v):
    """Exact port of sim/c3_emergent_spin2.cpp:32-38."""
    h = [[ZERO for _ in range(3)] for _ in range(3)]
    h[0][0] = v[0]
    h[1][1] = v[1]
    h[2][2] = v[2]
    h[0][1] = h[1][0] = v[3] * ISQRT2
    h[1][2] = h[2][1] = v[4] * ISQRT2
    h[2][0] = h[0][2] = v[5] * ISQRT2
    return h


def sym_to_vec(h):
    """Exact port of sim/c3_emergent_spin2.cpp:40-44."""
    return [
        h[0][0],
        h[1][1],
        h[2][2],
        SQRT2 * h[0][1],
        SQRT2 * h[1][2],
        SQRT2 * h[2][0],
    ]


def build_spectral_symbol_z(lam_tr, lam_G):
    """
    Exact port of build_lattice_dyn_matrix(0, 0, kz, lam_tr, lam_G)
    from sim/c3_emergent_spin2.cpp:54-97.
    Since kt = (0, 0, kt_z), only even products kt_a * kt_c = kt_z^2 = s appear.
    Represent kt_a * kt_c directly by s when a==c==2, else 0.
    """
    ltr = QSqrt2Poly(Fraction(lam_tr), 0)
    lG = QSqrt2Poly(Fraction(lam_G), 0)
    half_lG = QSqrt2Poly(Fraction(lam_G, 2), 0)

    def kt_prod(a, c):
        return S_VAR if (a == 2 and c == 2) else ZERO

    D = [[None for _ in range(6)] for _ in range(6)]
    for col in range(6):
        e = [ONE if r == col else ZERO for r in range(6)]
        h = vec_to_sym(e)

        # 1. Linearized discrete spatial Einstein stiffness (:64-80)
        Mh = [[ZERO for _ in range(3)] for _ in range(3)]
        for i in range(3):
            for j in range(3):
                acc = ZERO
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
                                kp = kt_prod(a, c)
                                if kp.a.is_zero() and kp.b.is_zero():
                                    continue
                                acc = acc - QSqrt2Poly(e1 * e2, 0) * kp * h[b][d]
                Mh[i][j] = acc

        # 2. Tracelessness penalty (:83-84)
        tr = h[0][0] + h[1][1] + h[2][2]
        for i in range(3):
            Mh[i][i] = Mh[i][i] + ltr * tr

        # 3. Vector Gauss / longitudinal penalty (:87-92)
        # 0.5 * lam_G * (kt_i * sum_m kt_m h_{mj} + kt_j * sum_m kt_m h_{mi})
        for i in range(3):
            for j in range(3):
                term = ZERO
                for m in range(3):
                    term = term + kt_prod(i, m) * h[m][j] + kt_prod(j, m) * h[m][i]
                Mh[i][j] = Mh[i][j] + half_lG * term

        out = sym_to_vec(Mh)
        for row in range(6):
            D[row][col] = out[row].as_poly()  # asserts exact cancellation of sqrt(2)
    return D


def build_packet_symbol_z(lam_tr, lam_G):
    """
    Exact Fourier symbol D_pkt(s) of compute_acc in sim/c3_emergent_spin2.cpp:202-224.
    For a plane wave exp(i * kz * n), lap(c) = (e^{i kz} - 2 + e^{-i kz}) * fld[c] = -s * fld[c].
    compute_acc defines acc = -D_pkt * fld, so D_pkt * fld = -acc:
      out[0] = -lap(1) - lam_tr * tr       => (D_pkt v)[0] = -s*v[1] + lam_tr*(v[0]+v[1]+v[2])
      out[1] = -lap(0) - lam_tr * tr       => (D_pkt v)[1] = -s*v[0] + lam_tr*(v[0]+v[1]+v[2])
      out[2] = +lam_G*lap(2) - lam_tr * tr => (D_pkt v)[2] = +lam_G*s*v[2] + lam_tr*(v[0]+v[1]+v[2])
      out[3] = +lap(3)                     => (D_pkt v)[3] = +s*v[3]
      out[4] = +lam_G*lap(4)               => (D_pkt v)[4] = +lam_G*s*v[4]
      out[5] = +lam_G*lap(5)               => (D_pkt v)[5] = +lam_G*s*v[5]
    """
    ltr = Poly(Fraction(lam_tr))
    lG = Poly(Fraction(lam_G))
    s = Poly({1: Fraction(1)})

    D = [[Poly(0) for _ in range(6)] for _ in range(6)]
    for col in range(6):
        v = [Poly(1) if r == col else Poly(0) for r in range(6)]
        lap = [-s * v[c] for c in range(6)]
        tr = v[0] + v[1] + v[2]
        acc = [
            -lap[1] - ltr * tr,
            -lap[0] - ltr * tr,
            lG * lap[2] - ltr * tr,
            lap[3],
            lG * lap[4],
            lG * lap[5],
        ]
        for row in range(6):
            D[row][col] = -acc[row]
    return D


def mat_vec_poly(M, v):
    return [sum((M[r][c] * v[c] for c in range(len(v))), Poly(0)) for r in range(len(M))]


def format_matrix_poly(M, labels):
    cols = len(labels)
    strs = [[M[r][c].fmt("s") for c in range(cols)] for r in range(len(M))]
    widths = [max(len(labels[c]), *(len(strs[r][c]) for r in range(len(M)))) for c in range(cols)]
    lines = []
    header = " " * 12 + "  ".join(labels[c].rjust(widths[c]) for c in range(cols))
    lines.append(header)
    for r in range(len(M)):
        row_s = "  ".join(strs[r][c].rjust(widths[c]) for c in range(cols))
        lines.append(f"{labels[r]:>10}: {row_s}")
    return "\n".join(lines)


def compute_acc_realspace_exact(fld, lam_tr, lam_G):
    """Exact rational port of sim/c3_emergent_spin2.cpp:214-222."""
    N = len(fld)
    out = [[Fraction(0)] * 6 for _ in range(N)]
    for n in range(1, N - 1):
        lap = [fld[n + 1][c] - 2 * fld[n][c] + fld[n - 1][c] for c in range(6)]
        tr = fld[n][0] + fld[n][1] + fld[n][2]
        out[n][0] = -lap[1] - lam_tr * tr
        out[n][1] = -lap[0] - lam_tr * tr
        out[n][2] = lam_G * lap[2] - lam_tr * tr
        out[n][3] = lap[3]
        out[n][4] = lam_G * lap[4]
        out[n][5] = lam_G * lap[5]
    return out


def vv_step_realspace_exact(h, ht, acc, dt, lam_tr, lam_G):
    """Exact rational port of Velocity-Verlet loop in sim/c3_emergent_spin2.cpp:229-235."""
    N = len(h)
    half_dt = dt / 2
    half_dt2 = dt * dt / 2
    h_new = [list(row) for row in h]
    ht_new = [list(row) for row in ht]
    for n in range(1, N - 1):
        for c in range(6):
            h_new[n][c] = h[n][c] + dt * ht[n][c] + half_dt2 * acc[n][c]
    acc2 = compute_acc_realspace_exact(h_new, lam_tr, lam_G)
    for n in range(1, N - 1):
        for c in range(6):
            ht_new[n][c] = ht[n][c] + half_dt * (acc[n][c] + acc2[n][c])
    return h_new, ht_new, acc2


def run_v1_v2():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    lam_tr = Fraction(4)
    lam_G = Fraction(10)
    labels = ["h_xx", "h_yy", "h_zz", "s2*h_xy", "s2*h_yz", "s2*h_zx"]

    D_spec = build_spectral_symbol_z(lam_tr, lam_G)
    D_pkt = build_packet_symbol_z(lam_tr, lam_G)
    D_diff = [[D_pkt[r][c] - D_spec[r][c] for c in range(6)] for r in range(6)]

    # Symmetry check
    for r in range(6):
        for c in range(6):
            assert D_spec[r][c] == D_spec[c][r], f"D_spec not symmetric at ({r},{c})"
            assert D_pkt[r][c] == D_pkt[c][r], f"D_pkt not symmetric at ({r},{c})"

    # Counterexample h = diag(1, 1, 0), E = 0
    v_cex = [Poly(1), Poly(1), Poly(0), Poly(0), Poly(0), Poly(0)]
    stiff_spec_cex = mat_vec_poly(D_spec, v_cex)
    acc_spec_cex = [-x for x in stiff_spec_cex]
    stiff_pkt_cex = mat_vec_poly(D_pkt, v_cex)
    acc_pkt_cex = [-x for x in stiff_pkt_cex]

    assert stiff_spec_cex[2] == Poly(8)
    assert acc_spec_cex[2] == Poly(-8)
    assert stiff_pkt_cex[2] == Poly(8)
    assert acc_pkt_cex[2] == Poly(-8)

    # TT control h = diag(1, -1, 0)
    v_tt_plus = [Poly(1), Poly(-1), Poly(0), Poly(0), Poly(0), Poly(0)]
    stiff_spec_tt = mat_vec_poly(D_spec, v_tt_plus)
    stiff_pkt_tt = mat_vec_poly(D_pkt, v_tt_plus)
    assert stiff_spec_tt == [Poly({1: 1}), Poly({1: -1}), Poly(0), Poly(0), Poly(0), Poly(0)]
    assert stiff_pkt_tt == stiff_spec_tt

    # Cross polarization control h_xy = 1/sqrt(2) -> v = (0,0,0,1,0,0)
    v_tt_cross = [Poly(0), Poly(0), Poly(0), Poly(1), Poly(0), Poly(0)]
    stiff_spec_cross = mat_vec_poly(D_spec, v_tt_cross)
    stiff_pkt_cross = mat_vec_poly(D_pkt, v_tt_cross)
    assert stiff_spec_cross == [Poly(0), Poly(0), Poly(0), Poly({1: 1}), Poly(0), Poly(0)]
    assert stiff_pkt_cross == stiff_spec_cross

    # Verify exact factor-of-2 discrepancy entries
    nonzero_diffs = []
    for r in range(6):
        for c in range(6):
            if not D_diff[r][c].is_zero():
                nonzero_diffs.append((labels[r], labels[c], D_spec[r][c].fmt("s"), D_pkt[r][c].fmt("s"), D_diff[r][c].fmt("s")))
    assert len(nonzero_diffs) == 2
    assert nonzero_diffs[0][0] == "s2*h_yz" and nonzero_diffs[1][0] == "s2*h_zx"

    # Write V1 output: symbol_exact.txt
    sym_lines = [
        "# V1: Exact-Arithmetic 6x6 Symbols along z (k = (0, 0, k_z), s = kt_z^2 = 4*sin^2(k_z/2))",
        "# Parameters: lam_tr = 4, lam_G = 10, a = 1, c_g = 1",
        "# Basis: [h_xx, h_yy, h_zz, sqrt(2)*h_xy, sqrt(2)*h_yz, sqrt(2)*h_zx]",
        "# Exact arithmetic: Python fractions.Fraction polynomials in s over Q(sqrt(2));",
        "# all sqrt(2) parts verified to cancel identically to 0.",
        "",
        "## 1. Spectral operator D_spec(0, 0, k_z) [sim/c3_emergent_spin2.cpp:60-97]",
        format_matrix_poly(D_spec, labels),
        "",
        "## 2. Real-space packet operator D_pkt(0, 0, k_z) [sim/c3_emergent_spin2.cpp:202-224]",
        format_matrix_poly(D_pkt, labels),
        "",
        "## 3. Exact entrywise difference D_pkt - D_spec",
        format_matrix_poly(D_diff, labels),
        "",
        "Nonzero entries of D_pkt - D_spec (factor-of-2 divergence-penalty mismatch):",
    ]
    for rlab, clab, dspec_s, dpkt_s, ddiff_s in nonzero_diffs:
        sym_lines.append(f"  ({rlab}, {clab}): D_spec = {dspec_s}, D_pkt = {dpkt_s}, ratio D_pkt/D_spec = 2, diff = {ddiff_s}")
    sym_lines.append(f"  (h_zz, h_zz): D_spec = {D_spec[2][2].fmt('s')}, D_pkt = {D_pkt[2][2].fmt('s')}, diff = {D_diff[2][2].fmt('s')} (AGREE)")
    sym_lines.extend([
        "",
        "## 4. NOVELTY_MATRIX §12.3 Counterexample: h = diag(1, 1, 0), E = 0",
        f"  v = [1, 1, 0, 0, 0, 0]",
        f"  D_spec * v   = [{', '.join(x.fmt('s') for x in stiff_spec_cex)}]",
        f"  -D_spec * v  = [{', '.join(x.fmt('s') for x in acc_spec_cex)}]",
        f"  D_pkt * v    = [{', '.join(x.fmt('s') for x in stiff_pkt_cex)}]",
        f"  -D_pkt * v   = [{', '.join(x.fmt('s') for x in acc_pkt_cex)}]",
        f"  zz stiffness (M*h)_zz = {stiff_pkt_cex[2].fmt('s')}  (independent of s)",
        f"  zz acceleration acc_zz = {acc_pkt_cex[2].fmt('s')} (independent of s)",
        "  VERDICT_COUNTEREXAMPLE: CONFIRMED (stiffness = +8, acceleration = -8; exact, independent of s)",
        "",
        "## 5. TT Controls: h_+ = diag(1, -1, 0) and h_x = (e_x e_y + e_y e_x)/sqrt(2)",
        f"  D_spec * v_+ = [{', '.join(x.fmt('s') for x in stiff_spec_tt)}]",
        f"  D_pkt  * v_+ = [{', '.join(x.fmt('s') for x in stiff_pkt_tt)}]",
        f"  zz acceleration for v_+ = {(-stiff_pkt_tt[2]).fmt('s')}",
        f"  D_spec * v_x = [{', '.join(x.fmt('s') for x in stiff_spec_cross)}]",
        f"  D_pkt  * v_x = [{', '.join(x.fmt('s') for x in stiff_pkt_cross)}]",
        f"  zz acceleration for v_x = {(-stiff_pkt_cross[2]).fmt('s')}",
    ])
    (OUT_DIR / "symbol_exact.txt").write_text("\n".join(sym_lines) + "\n", encoding="utf-8")

    # =========================================================================
    # V2: Exact constraint-surface preservation & TT-subspace invariance
    # =========================================================================

    # V2(b)-1: Exact symbolic block decomposition into V_TT (+) V_TT^perp
    # Basis P columns (unnormalized orthogonal basis with exact integers, so P^T P = diag(2, 1, 2, 1, 1, 1)):
    #   b0 = (1, -1, 0, 0, 0, 0)  [TT +]
    #   b1 = (0,  0, 0, 1, 0, 0)  [TT x]
    #   b2 = (1,  1, 0, 0, 0, 0)  [transverse trace]
    #   b3 = (0,  0, 1, 0, 0, 0)  [longitudinal zz]
    #   b4 = (0,  0, 0, 0, 1, 0)  [longitudinal yz]
    #   b5 = (0,  0, 0, 0, 0, 1)  [longitudinal zx]
    P = [
        [1, 0, 1, 0, 0, 0],
        [-1, 0, 1, 0, 0, 0],
        [0, 0, 0, 1, 0, 0],
        [0, 1, 0, 0, 0, 0],
        [0, 0, 0, 0, 1, 0],
        [0, 0, 0, 0, 0, 1],
    ]
    # Compute G_pkt = P^T D_pkt P and G_spec = P^T D_spec P in exact Q[s]
    def congruence(D):
        DP = [[sum((D[r][k] * Poly(P[k][c]) for k in range(6)), Poly(0)) for c in range(6)] for r in range(6)]
        PTDP = [[sum((Poly(P[k][r]) * DP[k][c] for k in range(6)), Poly(0)) for c in range(6)] for r in range(6)]
        return PTDP

    G_spec = congruence(D_spec)
    G_pkt = congruence(D_pkt)
    # Verify exact zero off-diagonal blocks between TT {0,1} and non-TT {2,3,4,5}
    for r in (0, 1):
        for c in (2, 3, 4, 5):
            assert G_spec[r][c].is_zero() and G_spec[c][r].is_zero()
            assert G_pkt[r][c].is_zero() and G_pkt[c][r].is_zero()

    # Verify exact non-zero coupling INSIDE non-TT between transverse-trace (b2) and zz (b3)
    # Note b2 = (1,1,0,0,0,0) has norm^2 = 2, b3 = (0,0,1,0,0,0) has norm^2 = 1.
    # G_pkt[2][3] = b2^T D_pkt b3 = 2*lam_tr = 8 != 0!
    assert G_pkt[2][3] == Poly(8) and G_pkt[3][2] == Poly(8)

    # V2(a)-1: Exact Fourier-space Velocity-Verlet single step on counterexample
    # Take s = 1 (kt_z = 1, k_z = pi/3), dt = 1/20 (historical dt = 0.05), h^(0) = (1,1,0,0,0,0), E^(0) = 0
    s_test = Fraction(1)
    dt = Fraction(1, 20)
    D_pkt_s1 = [[D_pkt[r][c].eval_at(s_test) for c in range(6)] for r in range(6)]

    def mv(M, v):
        return [sum(M[r][c] * v[c] for c in range(6)) for r in range(6)]

    h0_f = [Fraction(1), Fraction(1), Fraction(0), Fraction(0), Fraction(0), Fraction(0)]
    E0_f = [Fraction(0)] * 6
    a0_f = [-x for x in mv(D_pkt_s1, h0_f)]
    h1_f = [h0_f[c] + dt * E0_f[c] + (dt * dt / 2) * a0_f[c] for c in range(6)]
    a1_f = [-x for x in mv(D_pkt_s1, h1_f)]
    E1_f = [E0_f[c] + (dt / 2) * (a0_f[c] + a1_f[c]) for c in range(6)]
    # Constraint violation at step 1: kt_z * E1_zz (with kt_z = 1)
    assert E1_f[2] != 0 and h1_f[2] != 0

    # V2(a)-2: Exact real-space finite-lattice counterexample (Reading R1: discrete divergence Delta_z E_zz)
    N_rs = 12
    h_rs = [[Fraction(0)] * 6 for _ in range(N_rs)]
    E_rs = [[Fraction(0)] * 6 for _ in range(N_rs)]
    # Non-constant interior transverse-trace bump: h_xx = h_yy = f(n), h_zz=h_xy=h_yz=h_zx=0, E=0
    h_rs[5][0] = h_rs[5][1] = Fraction(1)
    h_rs[6][0] = h_rs[6][1] = Fraction(1, 2)
    acc_rs0 = compute_acc_realspace_exact(h_rs, lam_tr, lam_G)
    h_rs1, E_rs1, acc_rs1 = vv_step_realspace_exact(h_rs, E_rs, acc_rs0, dt, lam_tr, lam_G)
    # Check discrete divergence Delta_z E_zz(n) = E_zz(n+1) - E_zz(n)
    div_E0 = [E_rs[n + 1][2] - E_rs[n][2] for n in range(N_rs - 1)]
    div_E1 = [E_rs1[n + 1][2] - E_rs1[n][2] for n in range(N_rs - 1)]
    assert all(x == 0 for x in div_E0)
    assert any(x != 0 for x in div_E1)
    max_div_E1 = max(abs(x) for x in div_E1)

    # V2(a)-3: Reading R2 (spatially uniform h = diag(1,1,0) on fixed-boundary C3 lattice vs periodic)
    h_unif = [[Fraction(1), Fraction(1), Fraction(0), Fraction(0), Fraction(0), Fraction(0)] for _ in range(N_rs)]
    E_unif = [[Fraction(0)] * 6 for _ in range(N_rs)]
    acc_unif0 = compute_acc_realspace_exact(h_unif, lam_tr, lam_G)
    h_unif1, E_unif1, _ = vv_step_realspace_exact(h_unif, E_unif, acc_unif0, dt, lam_tr, lam_G)
    # Interior sites n=2..N-3 have uniform E_zz != 0 (so interior Delta_z E_zz = 0, while pointwise E_zz != 0);
    # Boundary interface n=0 -> 1 has Delta_z E_zz = E_zz(1) - 0 != 0 because C3 freezes n=0 and n=N-1!
    assert E_unif1[5][2] != 0
    assert E_unif1[5][2] - E_unif1[4][2] == 0
    assert E_unif1[1][2] - E_unif1[0][2] != 0

    # V2(b)-2: Exact real-space Velocity-Verlet invariance test on arbitrary rational TT profile (20 steps)
    N_tt = 16
    h_tt = [[Fraction(0)] * 6 for _ in range(N_tt)]
    E_tt = [[Fraction(0)] * 6 for _ in range(N_tt)]
    for n in range(N_tt):
        # Arbitrary non-trivial rational TT state across ALL sites including n=0 and n=N-1
        c_val = Fraction(n * n - 7 * n + 3, 13)
        s_val = Fraction(2 * n - 5, 11)
        ct_val = Fraction(-3 * n + 1, 7)
        st_val = Fraction(n + 4, 17)
        h_tt[n][0] = c_val
        h_tt[n][1] = -c_val
        h_tt[n][3] = s_val
        E_tt[n][0] = ct_val
        E_tt[n][1] = -ct_val
        E_tt[n][3] = st_val
    acc_tt = compute_acc_realspace_exact(h_tt, lam_tr, lam_G)
    n_tt_steps = 20
    for st in range(1, n_tt_steps + 1):
        h_tt, E_tt, acc_tt = vv_step_realspace_exact(h_tt, E_tt, acc_tt, dt, lam_tr, lam_G)
        for n in range(N_tt):
            assert h_tt[n][0] + h_tt[n][1] == 0
            assert h_tt[n][2] == 0 and h_tt[n][4] == 0 and h_tt[n][5] == 0
            assert E_tt[n][0] + E_tt[n][1] == 0
            assert E_tt[n][2] == 0 and E_tt[n][4] == 0 and E_tt[n][5] == 0
            assert acc_tt[n][0] + acc_tt[n][1] == 0
            assert acc_tt[n][2] == 0 and acc_tt[n][4] == 0 and acc_tt[n][5] == 0
    # Verify non-trivial evolution actually occurred in TT sector
    assert any(h_tt[n][0] != Fraction(n * n - 7 * n + 3, 13) for n in range(1, N_tt - 1))

    # Write V2 output: invariance.txt
    basis_labels = ["TT_+", "TT_x", "Tr_perp", "L_zz", "L_yz", "L_zx"]
    inv_lines = [
        "# V2: Exact-Arithmetic Constraint-Surface Preservation and TT-Subspace Invariance",
        "# Parameters: lam_tr = 4, lam_G = 10, dt = 1/20 (= 0.05)",
        "# Premises: sim/c3_emergent_spin2.cpp:187-199 (TT init), :202-224 (compute_acc), :228-235 (VV loop)",
        "",
        "## 1. Exact Orthogonal Block Decomposition of D_pkt(s) (P^T D_pkt P)",
        "# Basis columns of P: TT_+=(1,-1,0,0,0,0), TT_x=(0,0,0,1,0,0),",
        "#   Tr_perp=(1,1,0,0,0,0), L_zz=(0,0,1,0,0,0), L_yz=(0,0,0,0,1,0), L_zx=(0,0,0,0,0,1)",
        format_matrix_poly(G_pkt, basis_labels),
        "",
        "Block coupling verification (TT {TT_+, TT_x} <-> non-TT {Tr_perp, L_zz, L_yz, L_zx}):",
        "  All 8 off-diagonal coupling entries in P^T D_pkt P = 0 identically in Q[s].",
        "  All 8 off-diagonal coupling entries in P^T D_spec P = 0 identically in Q[s].",
        f"  Internal non-TT coupling (Tr_perp <-> L_zz): (P^T D_pkt P)[Tr_perp, L_zz] = {G_pkt[2][3].fmt('s')} != 0.",
        "",
        "## 2. V2(a): General Initial Data on Constraint Surface Delta_i E_ij = 0",
        "### Reading R1 (Fourier mode kt_z = 1, s = 1; h^(0) = diag(1,1,0), E^(0) = 0, dt = 1/20):",
        f"  At t = 0:      kt_z * E_zz^(0) = 0  (on constraint surface Delta_i E_ij = 0)",
        f"  At t = 0:      acc^(0) = -D_pkt(1)*h^(0) = [{', '.join(str(x) for x in a0_f)}]",
        f"  Instantaneous: d/dt (kt_z * E_zz)|_(t=0) = kt_z * acc_zz^(0) = {a0_f[2]} != 0",
        f"  After 1 VV step (dt=1/20):",
        f"    h^(1) = [{', '.join(str(x) for x in h1_f)}]",
        f"    E^(1) = [{', '.join(str(x) for x in E1_f)}]",
        f"    h_zz^(1) = {h1_f[2]} ({float(h1_f[2]):.8e})",
        f"    E_zz^(1) = {E1_f[2]} ({float(E1_f[2]):.8e})",
        f"    kt_z * E_zz^(1) = {E1_f[2]} != 0  => LEAVES CONSTRAINT SURFACE Delta_i E_ij = 0",
        "",
        "### Reading R1 (Real-space finite lattice N=12, non-constant bump h_xx=h_yy at n=5 (1), n=6 (1/2), E^(0)=0, dt=1/20):",
        f"  At t = 0:      max|Delta_z E_zz^(0)| = 0 (exact)",
        f"  At t = 0:      acc_zz^(0)[5] = {acc_rs0[5][2]}, acc_zz^(0)[6] = {acc_rs0[6][2]}",
        f"  After 1 VV step (dt=1/20):",
        f"    E_zz^(1)[4] = {E_rs1[4][2]}, E_zz^(1)[5] = {E_rs1[5][2]}, E_zz^(1)[6] = {E_rs1[6][2]}, E_zz^(1)[7] = {E_rs1[7][2]}",
        f"    Delta_z E_zz^(1)[4] = E_zz(5)-E_zz(4) = {div_E1[4]} ({float(div_E1[4]):.8e})",
        f"    Delta_z E_zz^(1)[5] = E_zz(6)-E_zz(5) = {div_E1[5]} ({float(div_E1[5]):.8e})",
        f"    Delta_z E_zz^(1)[6] = E_zz(7)-E_zz(6) = {div_E1[6]} ({float(div_E1[6]):.8e})",
        f"    max|Delta_z E_zz^(1)| = {max_div_E1} ({float(max_div_E1):.8e}) != 0 => LEAVES CONSTRAINT SURFACE",
        "",
        "### Reading R2 (Spatially uniform h = diag(1,1,0), E^(0) = 0, dt = 1/20):",
        f"  On periodic lattice (k_z = 0): interior E_zz^(1) = {E_unif1[5][2]} != 0 (fails pointwise E_zj = 0),",
        f"    while Delta_z E_zz^(1) = {E_unif1[5][2] - E_unif1[4][2]} (trivially zero only because k_z = 0).",
        f"  On C3's fixed-boundary lattice (n=0, N-1 frozen): boundary interface Delta_z E_zz^(1)[0] = {E_unif1[1][2] - E_unif1[0][2]} != 0.",
        "",
        "  VERDICT_V2A: NOT_PRESERVED (unprojected update rule fails to preserve Delta_i E_ij = 0 for general initial data).",
        "",
        "## 3. V2(b): Exact Invariance of TT Subspace V_TT Spanned by C3's Initial Packet",
        "  Definition: V_TT = {(h, E) : h_xx + h_yy = 0, h_zz = h_yz = h_zx = 0, E_xx + E_yy = 0, E_zz = E_yz = E_zx = 0 at all n}.",
        "  Initialization check (sim/c3_emergent_spin2.cpp:187-199):",
        "    h[n][0] = +c_p/sqrt(2), h[n][1] = -c_p/sqrt(2), h[n][3] = 0.5*s_p, h[n][2]=h[n][4]=h[n][5]=0;",
        "    ht[n][0] = +ct_p/sqrt(2), ht[n][1] = -ct_p/sqrt(2), ht[n][3] = 0.5*st_p, ht[n][2]=ht[n][4]=ht[n][5]=0.",
        "    => Initial state (including boundary sites n=0 and n=N-1) lies strictly in V_TT.",
        "    Note on IEEE-754 floating point: unary negation '-c_p / sqrt(2.0)' flips only the sign bit,",
        "    so h[n][0] + h[n][1] == 0.0 and ht[n][0] + ht[n][1] == 0.0 identically (exact zero, no rounding error).",
        "  Induction step (compute_acc :214-222 and VV update :229-235):",
        "    If (h, E) in V_TT at step k, then at every interior n = 1..N-2:",
        "      tr = h[n][0] + h[n][1] + h[n][2] = 0",
        "      lap(1) = -lap(0), lap(2) = lap(4) = lap(5) = 0",
        "      acc[n][0] = -lap(1) = +lap(0), acc[n][1] = -lap(0) = -acc[n][0]",
        "      acc[n][2] = acc[n][4] = acc[n][5] = 0, acc[n][3] = +lap(3).",
        "    Hence h^(k+1) and E^(k+1) remain strictly in V_TT at every step k >= 0.",
        f"  Exact rational VV verification (N={N_tt}, {n_tt_steps} steps, dt=1/20, arbitrary rational TT profile):",
        "    max|Tr h| = 0, max|long h| = 0, max|Tr E| = 0, max|long E| = 0, max|Delta_z E_zj| = 0 at ALL 20 steps (exact 0).",
        "    (TT sector evolved nontrivially; e.g. h_xx[8] changed from "
        f"{Fraction(8*8 - 7*8 + 3, 13)} to {h_tt[8][0]}.)",
        "",
        "  VERDICT_V2B: INVARIANT (V_TT is an exact invariant subspace of D_pkt and of C3's unprojected VV integrator;",
        "    C3's TT-initialised run stays identically on Tr h = 0, h_long = 0, and Delta_i E_ij = 0 by subspace invariance,",
        "    not because the penalties enforce the constraint).",
    ]
    (OUT_DIR / "invariance.txt").write_text("\n".join(inv_lines) + "\n", encoding="utf-8")

    print("V1 & V2 exact arithmetic complete:")
    print(f"  wrote {OUT_DIR / 'symbol_exact.txt'}")
    print(f"  wrote {OUT_DIR / 'invariance.txt'}")


if __name__ == "__main__":
    run_v1_v2()
