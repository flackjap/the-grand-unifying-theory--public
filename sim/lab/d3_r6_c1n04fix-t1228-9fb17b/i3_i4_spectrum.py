"""I3 and I4: exact z-axis spectrum, packet symbol, SO(3)-equivariance and 3D characteristic polynomial
of build_lattice_dyn_matrix (sim/c3_emergent_spin2.cpp:55-98).

Usage: python3 -I -B i3_i4_spectrum.py OUTDIR
Writes OUTDIR/I3_zaxis.txt, OUTDIR/I4_charpoly.txt, OUTDIR/controls_i3_i4.csv.
Exact arithmetic only (Fractions, Q(sqrt2)); the input variable is kt = (kx, ky, kz) in [-2,2]^3.
"""
import os
import sys
from fractions import Fraction as F

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from exactlib import Poly, QS2, SQRT2, ISQRT2, charpoly, mat_eq  # noqa: E402
from i1_i2_dynamics import compute_acc  # noqa: E402

KX, KY, KZ, MU = (Poly.var(v) for v in ('kx', 'ky', 'kz', 'mu'))


def eps3(i, j, k):
    if i == j or j == k or k == i:
        return 0
    return 1 if (i, j, k) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)) else -1


def vec_to_sym(v):
    h = [[Poly() for _ in range(3)] for _ in range(3)]
    h[0][0] = Poly.lift(v[0]); h[1][1] = Poly.lift(v[1]); h[2][2] = Poly.lift(v[2])
    h[0][1] = h[1][0] = Poly.lift(v[3]).scale(ISQRT2)
    h[1][2] = h[2][1] = Poly.lift(v[4]).scale(ISQRT2)
    h[2][0] = h[0][2] = Poly.lift(v[5]).scale(ISQRT2)
    return h


def sym_to_vec(h):
    return [h[0][0], h[1][1], h[2][2], h[0][1].scale(SQRT2), h[1][2].scale(SQRT2), h[2][0].scale(SQRT2)]


def build_D(kt, lam_tr, lam_G, terms=('curl', 'tr', 'div'), noncovariant=False):
    """Port of build_lattice_dyn_matrix with kt given directly (cpp:56 maps k -> kt)."""
    kt = [Poly.lift(x) for x in kt]
    D = [[Poly() for _ in range(6)] for _ in range(6)]
    for col in range(6):
        e = [0] * 6; e[col] = 1
        h = vec_to_sym(e)
        Mh = [[Poly() for _ in range(3)] for _ in range(3)]
        if 'curl' in terms:
            for i in range(3):
                for j in range(3):
                    acc = Poly()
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
                                    acc = acc - (kt[a] * kt[c] * h[b][d]).scale(QS2(e1 * e2))
                    Mh[i][j] = acc
        if 'tr' in terms:
            tr = h[0][0] + h[1][1] + h[2][2]
            for i in range(3):
                Mh[i][i] = Mh[i][i] + tr.scale(QS2(lam_tr))
        if 'div' in terms:
            kh = [Poly(), Poly(), Poly()]
            for i in range(3):
                for j in range(3):
                    kh[i] = kh[i] + kt[j] * h[j][i]
            for i in range(3):
                for j in range(3):
                    Mh[i][j] = Mh[i][j] + (kt[i] * kh[j] + kt[j] * kh[i]).scale(QS2(F(1, 2) * lam_G))
        if noncovariant:  # control: cubic-anisotropic diagonal term diag(kx^2, ky^2, kz^2) h_ii
            for i in range(3):
                Mh[i][i] = Mh[i][i] + kt[i] * kt[i] * h[i][i]
        out = sym_to_vec(Mh)
        for row in range(6):
            D[row][col] = out[row]
    return D


def rot_from_quat(w, x, y, z):
    n = w * w + x * x + y * y + z * z
    R = [[w*w + x*x - y*y - z*z, 2*(x*y - w*z), 2*(x*z + w*y)],
         [2*(x*y + w*z), w*w - x*x + y*y - z*z, 2*(y*z - w*x)],
         [2*(x*z - w*y), 2*(y*z + w*x), w*w - x*x - y*y + z*z]]
    return [[F(R[i][j], n) for j in range(3)] for i in range(3)]


def Q_of_R(R):
    """6x6 matrix of h -> R h R^T in the orthonormal 6-basis (entries in Q(sqrt2))."""
    Q = [[Poly() for _ in range(6)] for _ in range(6)]
    for col in range(6):
        e = [0] * 6; e[col] = 1
        h = vec_to_sym(e)
        Rh = [[sum((h[k][l].scale(QS2(R[i][k] * R[j][l])) for k in range(3) for l in range(3)), Poly())
               for j in range(3)] for i in range(3)]
        out = sym_to_vec(Rh)
        for row in range(6):
            Q[row][col] = out[row]
    return Q


def transpose(A):
    return [[A[j][i] for j in range(len(A))] for i in range(len(A))]


def matmul(A, B):
    n = len(A)
    return [[sum((A[i][k] * B[k][j] for k in range(n)), Poly()) for j in range(n)] for i in range(n)]


def equivariant(R, lam_tr, lam_G, terms, noncovariant=False):
    Rk = [sum((KV.scale(QS2(R[i][j])) for j, KV in enumerate((KX, KY, KZ))), Poly()) for i in range(3)]
    lhs = build_D(Rk, lam_tr, lam_G, terms, noncovariant)
    Q = Q_of_R(R)
    rhs = matmul(matmul(Q, build_D((KX, KY, KZ), lam_tr, lam_G, terms, noncovariant)), transpose(Q))
    return mat_eq(lhs, rhs)


def expected_charpoly(s, lam_tr=4, lam_G=10, corrupt=False):
    c76 = 77 if corrupt else 76
    quad = MU * MU - (Poly.const(12) + s.scale(QS2(9))) * MU + s * (Poly.const(c76) - s.scale(QS2(10)))
    return (MU - s) * (MU - s) * (MU - s.scale(QS2(5))) * (MU - s.scale(QS2(5))) * quad


def packet_symbol(lam_tr=F(4), lam_G=F(10), mutate_yz=False):
    """Fourier symbol D_pkt(s) of compute_acc (ported exactly), derived from its stencil:
    acc = -D_pkt h, with neighbour coupling a1 and self coupling a0: symbol = -(a0 + a1 (2 - s)),
    since e^{ik} + e^{-ik} = 2 cos k = 2 - s with s = 4 sin^2(k/2)."""
    s = KZ * KZ
    N, n0 = 7, 3
    D = [[Poly() for _ in range(6)] for _ in range(6)]
    for c in range(6):
        fld = [[F(0)] * 6 for _ in range(N)]
        fld[n0][c] = F(1)
        out = compute_acc(fld, lam_tr, lam_G)
        for r in range(6):
            a0 = out[n0][r]; a1 = out[n0 + 1][r]
            assert out[n0 - 1][r] == a1
            if mutate_yz and r in (4, 5):
                a0, a1 = a0 / 2, a1 / 2
            D[r][c] = -(Poly.const(a0) + (Poly.const(2) - s).scale(QS2(a1)))
    return D


def series_small_root(order=4):
    """Power series in s of the smaller root of mu^2 - (12+9s) mu + s(76-10s), by the exact
    fixed point mu = s(76-10s) / (12 + 9s - mu), truncated."""
    def mul(a, b):
        r = [F(0)] * (order + 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                if i + j <= order:
                    r[i + j] += x * y
        return r

    def inv(a):
        r = [F(0)] * (order + 1); r[0] = 1 / a[0]
        for n in range(1, order + 1):
            r[n] = -sum(a[k] * r[n - k] for k in range(1, n + 1) if k < len(a)) / a[0]
        return r
    num = [F(0), F(76), F(-10)] + [F(0)] * (order - 2)
    mu = [F(0)] * (order + 1)
    for _ in range(order + 2):
        den = [F(12) - mu[0], F(9) - mu[1]] + [-x for x in mu[2:]]
        mu = mul(num, inv(den))
    return mu


def small_root_sign(s):
    """Exact sign of the smaller root of the quadratic factor at rational s (real roots: D is symmetric)."""
    S = 12 + 9 * s; P = s * (76 - 10 * s)
    if P > 0 and S > 0:
        return 1
    if P == 0:
        return 0 if S > 0 else None
    return -1  # P < 0: roots of opposite sign


def fmt_mat(D):
    return '\n'.join('  [' + ', '.join(repr(x) for x in row) + ']' for row in D)


def main(outdir):
    res = {}
    # ---------- I3 ----------
    L = []
    Dz = build_D((0, 0, KZ), 4, 10)
    s = KZ * KZ
    L.append('I3: D_spec on the z-axis, kt=(0,0,kz), entries as polynomials in kz (s = kz^2):')
    L.append(fmt_mat(Dz))
    cpz = charpoly(Dz)
    i3_cp = (cpz == expected_charpoly(s))
    L.append('I3: det(mu - D_spec) == (mu-s)^2 (mu-5s)^2 (mu^2-(12+9s)mu+s(76-10s)) identically: %s' % i3_cp)
    # explicit eigenvectors
    def apply(D, v):
        return [sum((D[r][c] * Poly.lift(v[c]) for c in range(6)), Poly()) for r in range(6)]
    tt_plus = [1, -1, 0, 0, 0, 0]; tt_x = [0, 0, 0, 1, 0, 0]
    yz = [0, 0, 0, 0, 1, 0]; zx = [0, 0, 0, 0, 0, 1]
    ev = {}
    for name, v, lam in (('TT+ (xx-yy)', tt_plus, s), ('TTx (xy)', tt_x, s), ('yz', yz, s.scale(QS2(5))), ('zx', zx, s.scale(QS2(5)))):
        Av = apply(Dz, v)
        ok = all(Av[r] == lam * Poly.lift(v[r]) for r in range(6))
        ev[name] = ok
        L.append('I3: D_spec %s = %r * %s : %s' % (v, lam, name, ok))
    ser = series_small_root()
    L.append('I3: mixed mode omega^2(s) series = %s' % ' + '.join('(%s) s^%d' % (c, i) for i, c in enumerate(ser)))
    L.append('I3: mixed-mode slope = %s ; gapped mode limit at s->0 = 12 + 9*0 - 0 = 12' % ser[1])
    slope_ok = ser[0] == 0 and ser[1] == F(19, 3)
    Dp = packet_symbol()
    L.append('I3: D_pkt (symbol of ported compute_acc):')
    L.append(fmt_mat(Dp))
    diff = [[Dp[i][j] - Dz[i][j] for j in range(6)] for i in range(6)]
    exp_diff = [[(s.scale(QS2(5)) if (i == j and i in (4, 5)) else Poly()) for j in range(6)] for i in range(6)]
    diff_ok = mat_eq(diff, exp_diff)
    pk_ok = Dp[4][4] == s.scale(QS2(10)) and Dp[5][5] == s.scale(QS2(10))
    L.append('I3: D_pkt yz,zx diagonal = 10 s : %s ; D_pkt - D_spec == diag(0,0,0,0,5s,5s): %s' % (pk_ok, diff_ok))
    i3 = i3_cp and all(ev.values()) and slope_ok and diff_ok and pk_ok
    L.append('I3 RESULT: %s' % ('AGREE' if i3 else 'DISAGREE'))
    res['I3'] = i3
    with open(outdir + '/I3_zaxis.txt', 'w') as fh:
        fh.write('\n'.join(L) + '\n')

    # ---------- I4 ----------
    L = []
    rots = [(1, 2, 3, 4), (2, 1, 1, 1), (3, 1, 0, 2), (1, 1, 0, 0)]
    eq_all = True
    for q in rots:
        R = rot_from_quat(*q)
        row = []
        for terms in (('curl',), ('tr',), ('div',), ('curl', 'tr', 'div')):
            ok = equivariant(R, 4, 10, terms)
            row.append('%s=%s' % ('+'.join(terms), ok))
            eq_all = eq_all and ok
        L.append('I4(i): quaternion %s: D(R kt) == Q(R) D(kt) Q(R)^T symbolically in kt: %s' % (q, ', '.join(row)))
    D3 = build_D((KX, KY, KZ), 4, 10)
    cp3 = charpoly(D3)
    s3 = KX * KX + KY * KY + KZ * KZ
    cp_ok = (cp3 == expected_charpoly(s3))
    L.append('I4(ii): full symbolic det(mu - D(kt)) == expected polynomial with s = kx^2+ky^2+kz^2: %s (charpoly has %d monomials)' % (cp_ok, len(cp3.t)))
    pts = [(F(1, 2), F(1, 3), F(1, 5)), (F(7, 4), F(3, 2), F(1)), (F(2), F(2), F(1)), (F(-1, 3), F(5, 4), F(2, 7)),
           (F(6, 5), F(8, 5), F(2)), (F(1), F(-2), F(2)), (F(2), F(2), F(2)), (F(-3, 2), F(1, 7), F(-9, 8))]
    pt_ok = True
    for p in pts:
        Dp_ = build_D(p, 4, 10)
        cpp = charpoly(Dp_)
        sv = sum(x * x for x in p)
        exp = expected_charpoly(Poly.const(sv))
        ok = cpp == exp
        pt_ok = pt_ok and ok
        sg = small_root_sign(sv)
        L.append('I4(iii): kt=%s s=%s : exact charpoly matches: %s ; mixed-mode sign %+d' % (tuple(str(x) for x in p), sv, ok, sg))
    # (iv) sign on (0,12]
    L.append('I4(iv): product of quadratic roots = s(76-10s), sum = 12+9s > 0 for s >= 0; roots real (D symmetric).')
    L.append('I4(iv): => smaller root > 0 for 0<s<38/5, = 0 at s=38/5, < 0 for 38/5<s<=12 (DERIVATION).')
    grid = [F(k, 10) for k in range(1, 121)] + [F(38, 5)]
    signs = {sv: small_root_sign(sv) for sv in grid}
    sign_ok = all((signs[sv] == 1) == (sv < F(38, 5)) and (signs[sv] == 0) == (sv == F(38, 5)) and (signs[sv] == -1) == (sv > F(38, 5)) for sv in grid)
    L.append('I4(iv): exact sign check on s = k/10, k=1..120, and s=38/5: consistent with threshold 38/5: %s' % sign_ok)
    L.append('I4(iv): 1D z-slice range s in [0,4] lies inside the positive region (4 < 38/5).')
    attain = small_root_sign(F(12))
    L.append('I4(iv): s=12 attained at kt=(2,2,2) (k=(pi,pi,pi)); sign there %+d' % attain)
    i4 = eq_all and cp_ok and pt_ok and sign_ok and attain == -1
    L.append('I4 RESULT: %s' % ('AGREE' if i4 else 'DISAGREE'))
    res['I4'] = i4
    with open(outdir + '/I4_charpoly.txt', 'w') as fh:
        fh.write('\n'.join(L) + '\n')

    # ---------- controls ----------
    rows = []
    cp_flip = charpoly(build_D((0, 0, KZ), -4, 10))
    rows.append(('I3-C1', 'flip sign of lam_tr (-4)', 'z-axis charpoly check fails', not (cp_flip == expected_charpoly(s))))
    Dpm = packet_symbol(mutate_yz=True)
    diffm = [[Dpm[i][j] - Dz[i][j] for j in range(6)] for i in range(6)]
    rows.append(('I3-C2', 'packet yz/zx factor lam_G -> lam_G/2', 'diag(0,0,0,0,5s,5s) mismatch check fails', not mat_eq(diffm, exp_diff)))
    rows.append(('I4-C1', 'corrupt coefficient 76 -> 77 in expected polynomial', '3D identity check fails',
                 not (cp3 == expected_charpoly(s3, corrupt=True))))
    R = rot_from_quat(1, 2, 3, 4)
    rows.append(('I4-C2', 'add non-covariant diag(kx^2,ky^2,kz^2) term', 'equivariance check fails',
                 not equivariant(R, 4, 10, ('curl', 'tr', 'div'), noncovariant=True)))
    pnt = (F(7, 4), F(3, 2), F(1))
    rows.append(('I4-C3', 'corrupt coefficient 76 -> 77 at point kt=(7/4,3/2,1)', 'point check fails',
                 not (charpoly(build_D(pnt, 4, 10)) == expected_charpoly(Poly.const(sum(x * x for x in pnt)), corrupt=True))))
    with open(outdir + '/controls_i3_i4.csv', 'w') as fh:
        fh.write('control_id,perturbation,expected_detection,detected\n')
        for r in rows:
            fh.write('%s,%s,%s,%s\n' % r)
    for k, v in res.items():
        print(k, 'AGREE' if v else 'DISAGREE')
    for r in rows:
        print(r)
    return 0 if all(res.values()) and all(r[3] for r in rows) else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
