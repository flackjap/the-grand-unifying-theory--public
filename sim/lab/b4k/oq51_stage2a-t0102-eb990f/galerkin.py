#!/usr/bin/env python3
"""B4k OQ5-1 stage 2a (t0102-eb990f): conforming P1-in-r Galerkin Gram matrices of the l=0 UW form q^UW and of the
comparison form q_0 (= q^UW without 2 f^2 w^2) on Dirichlet balls, with EXACT integer inertia (windowed fraction-free
banded LDL^T, Sylvester law / Jacobi leading-minor signs).  Python stdlib only.  Fixed by PREREG.md (same directory tree).

Usage: python3 -I galerkin.py OUTDIR BG_PRIMARY BG_CHECK_RES BG_CHECK_WALL
"""
import math, sys, time

OMEGA = 0.474
QBITS = 56          # quantization grid 2^-56 (PREREG E)
DELTA_BITS = 30     # margin certificate delta = 2^-30 (PREREG E)
GAUSS4 = [(-0.8611363115940526, 0.3478548451374538), (-0.3399810435848563, 0.6521451548625461),
          (0.3399810435848563, 0.6521451548625461), (0.8611363115940526, 0.3478548451374538)]
BAND = 3


# ------------------------------------------------------------------ background
def load_bg(path):
    hdr, r, a, s = {}, [], [], []
    with open(path) as fh:
        for line in fh:
            t = line.split()
            if t[0] == '#':
                hdr[t[1]] = t[2]
            elif t[0] == 'g':
                r.append(float.fromhex(t[1])); a.append(float.fromhex(t[2])); s.append(float.fromhex(t[3]))
    return hdr, r, a, s


class Profile:
    """4-point Lagrange interpolation of a = r f and s = r sigma on the B4s grid r_j = j h (j >= 1), odd extension."""

    def __init__(self, path):
        self.hdr, r, a, s = load_bg(path)
        self.h = float(self.hdr['h']); self.N = len(r)
        self.a = [0.0] + a; self.s = [0.0] + s   # index j <-> r = j h, j = 0..N

    def _val(self, arr, j):
        return -arr[-j] if j < 0 else arr[j]

    def _interp(self, arr, x):
        h = self.h
        j0 = int(math.floor(x / h)) - 1
        j0 = min(j0, self.N - 3)
        out = 0.0
        for m in range(4):
            jm = j0 + m; lm = 1.0
            for k in range(4):
                if k != m:
                    lm *= (x - (j0 + k) * h) / ((jm - (j0 + k)) * h)
            out += lm * self._val(arr, jm)
        return out

    def f_sigma(self, x):
        return self._interp(self.a, x) / x, self._interp(self.s, x) / x


# ------------------------------------------------------------------ assembly
def assemble(h, R, coef):
    """coef(r) -> (Vu, Vw, Cuw). Form int_0^R [u'^2 + Vu u^2 + w'^2 + Vw w^2 + Cuw u w] r^2 dr (Cuw = full coefficient
    of the cross term u w). Returns (A, M) as dicts {(i,j): value} for i<=j, interleaved (u_i -> 2i, w_i -> 2i+1),
    nodes i = 0..N-1 (node N at R is Dirichlet). M is the L^2(r^2 dr) mass matrix (block diagonal in u,w)."""
    N = int(round(R / h)); n = 2 * N
    A, M = {}, {}

    def add(D, i, j, v):
        if i > j: i, j = j, i
        if j >= n: return
        D[(i, j)] = D.get((i, j), 0.0) + v

    for e in range(N):
        rl, rr = e * h, (e + 1) * h
        loc = [[0.0] * 4 for _ in range(4)]; mloc = [[0.0] * 2 for _ in range(2)]
        for xi, wq in GAUSS4:
            r = 0.5 * (rl + rr) + 0.5 * h * xi; wt = 0.5 * h * wq * r * r
            phi = [(rr - r) / h, (r - rl) / h]; dphi = [-1.0 / h, 1.0 / h]
            Vu, Vw, Cuw = coef(r)
            for p in range(2):
                for q in range(2):
                    k = dphi[p] * dphi[q] + 0.0
                    mm = phi[p] * phi[q]
                    loc[2 * p][2 * q] += wt * (k + Vu * mm)
                    loc[2 * p + 1][2 * q + 1] += wt * (k + Vw * mm)
                    loc[2 * p][2 * q + 1] += wt * 0.5 * Cuw * mm
                    loc[2 * p + 1][2 * q] += wt * 0.5 * Cuw * mm
                    mloc[p][q] += wt * mm
        gi = [2 * e, 2 * e + 1, 2 * e + 2, 2 * e + 3]
        for p in range(4):
            for q in range(p, 4):
                if gi[p] <= gi[q]:
                    add(A, gi[p], gi[q], loc[p][q])
                else:
                    add(A, gi[q], gi[p], loc[p][q])
        for p in range(2):
            for q in range(2):
                if p <= q:
                    add(M, 2 * (e + p), 2 * (e + q), mloc[p][q]); add(M, 2 * (e + p) + 1, 2 * (e + q) + 1, mloc[p][q])
    return n, A, M


def quantize(n, A):
    Q = {}
    for (i, j), v in A.items():
        Q[(i, j)] = round(v * (1 << QBITS))   # v*2^56 exact in binary64 (power-of-two scaling); round -> int exactly
    return Q


# ------------------------------------------------------------------ exact inertia
def exact_inertia(n, Aint, shift=0):
    """Exact inertia of the symmetric banded integer matrix Aint + shift*I (half-bandwidth BAND) by windowed
    fraction-free elimination.  Window entries W_ij = bordered leading minors, so S^(k)_ij = W_ij / Delta_k; the update
    W'_ij = (W_ij W_00 - W_i0 W_0j) / Delta_k is exact (Sylvester determinant identity; asserted).
    Returns (n_minus, n_zero_flag, n_plus, min_bits) ; a zero leading minor sets zero_flag and stops."""
    b = BAND

    def a(i, j):
        if i > j: i, j = j, i
        v = Aint.get((i, j), 0)
        return v + shift if i == j else v

    m = min(b + 1, n)
    W = [[a(i, j) for j in range(m)] for i in range(m)]
    dprev = 1; neg = pos = 0
    for k in range(n):
        p = W[0][0]
        if p == 0:
            return neg, True, pos, k
        if (p > 0) == (dprev > 0): pos += 1
        else: neg += 1
        sz = len(W)
        newsz = min(b + 1, n - k - 1)
        Wn = [[0] * newsz for _ in range(newsz)]
        for i in range(1, sz):
            for j in range(i, sz):
                num = W[i][j] * p - W[i][0] * W[0][j]
                qv, rem = divmod(num, dprev)
                if rem != 0:
                    raise RuntimeError('inexact Bareiss division at k=%d' % k)
                Wn[i - 1][j - 1] = qv; Wn[j - 1][i - 1] = qv
        mnew = k + b + 1
        if mnew < n and newsz == b + 1:
            for j in range(1, b + 1):
                v = a(mnew, k + j) * p
                Wn[b][j - 1] = v; Wn[j - 1][b] = v
            Wn[b][b] = a(mnew, mnew) * p
        W = Wn; dprev = p
    return neg, False, pos, n


# ------------------------------------------------------------------ floating diagnostics
def float_count_below(n, A, M, mu):
    """# of generalized eigenvalues of (A,M) below mu: negative pivots of float LDL^T of A - mu M (banded)."""
    b = BAND
    def g(i, j):
        if i > j: i, j = j, i
        return A.get((i, j), 0.0) - mu * M.get((i, j), 0.0)
    m = min(b + 1, n)
    W = [[g(i, j) for j in range(m)] for i in range(m)]
    cnt = 0
    for k in range(n):
        p = W[0][0]
        if p == 0.0: p = 1e-300
        if p < 0: cnt += 1
        sz = len(W); newsz = min(b + 1, n - k - 1)
        Wn = [[0.0] * newsz for _ in range(newsz)]
        for i in range(1, sz):
            for j in range(i, sz):
                v = W[i][j] - W[i][0] * W[0][j] / p
                Wn[i - 1][j - 1] = v; Wn[j - 1][i - 1] = v
        mnew = k + b + 1
        if mnew < n and newsz == b + 1:
            for j in range(1, b + 1):
                v = g(mnew, k + j); Wn[b][j - 1] = v; Wn[j - 1][b] = v
            Wn[b][b] = g(mnew, mnew)
        W = Wn
    return cnt


def lowest_eigs(n, A, M, kmax=3, lo=-64.0, hi=4.0, tol=1e-10):
    out = []
    for k in range(1, kmax + 1):
        a_, b_ = lo, hi
        if float_count_below(n, A, M, b_) < k:
            out.append(float('nan')); continue
        while b_ - a_ > tol:
            c = 0.5 * (a_ + b_)
            if float_count_below(n, A, M, c) >= k: b_ = c
            else: a_ = c
        out.append(0.5 * (a_ + b_))
    return out


# ------------------------------------------------------------------ forms
def make_coef(prof, form, lam=1.0):
    w2 = OMEGA * OMEGA; c = 4.0 * math.sqrt(2.0) * lam
    def coef(r):
        f, sg = prof.f_sigma(r)
        vw = 2.0 * f * f if form == 'qUW' else 0.0
        return sg * sg - w2, vw, c * sg * f
    return coef


def synth_coef(r):
    return (-math.pi ** 2 if r < 2.0 else 0.0), 1.0, 0.0


def certify(n, A):
    Aq = quantize(n, A)
    d = 1 << (QBITS - DELTA_BITS)
    t0 = time.time()
    nm, z, npl, _ = exact_inertia(n, Aq)
    nmm, zm, _, _ = exact_inertia(n, Aq, -d)
    nmp, zp, _, _ = exact_inertia(n, Aq, +d)
    margin_ok = (not z) and (not zm) and (not zp) and nmm == nm and nmp == nm
    return dict(n_minus=nm, zero=z, n_plus=npl, n_minus_shift_minus=nmm, n_minus_shift_plus=nmp,
                margin_ok=margin_ok, t_exact=time.time() - t0), Aq


def main():
    out, bgp, bgr, bgw = sys.argv[1:5]
    T0 = time.time()
    log = []
    def P(s):
        print(s); log.append(s)
    P('# B4k OQ5-1 stage 2a galerkin.py  omega=%.3f  QBITS=%d  delta=2^-%d' % (OMEGA, QBITS, DELTA_BITS))
    prim, chr_, chw = Profile(bgp), Profile(bgr), Profile(bgw)
    # ---- background check (PREREG B)
    bgok = True; lines = []
    for name, pr in (('primary', prim), ('check_res', chr_), ('check_wall', chw)):
        res = float(pr.hdr['newton_res']); nod = pr.hdr['nodeless'] == '1'
        ok = res <= 1e-9 and nod; bgok &= ok
        lines.append('BG %s h=%s r_max=%s newton_res=%.3e nodeless=%s Q=%s C=%s %s' % (
            name, pr.hdr['h'], pr.hdr['r_max'], res, nod, pr.hdr['Q'], pr.hdr['C'], 'OK' if ok else 'FAIL'))
    for name, pr in (('check_res', chr_), ('check_wall', chw)):
        df = ds = 0.0
        for j in range(1, prim.N + 1):
            x = j * prim.h
            if x > 40.0 + 1e-9: break
            f1, s1 = prim.f_sigma(x); f2, s2 = pr.f_sigma(x)
            df = max(df, abs(f1 - f2)); ds = max(ds, abs(s1 - s2))
        ok = df <= 1e-5 and ds <= 1e-5; bgok &= ok
        lines.append('BGDIFF primary-vs-%s on [0,40]: max|df|=%.3e max|dsigma|=%.3e tol=1e-5 %s' % (
            name, df, ds, 'PASS' if ok else 'FAIL'))
    lines.append('BACKGROUND_CHECK %s' % ('PASS' if bgok else 'FAIL'))
    for s in lines: P(s)
    with open(out + '/background_check.txt', 'w') as fh:
        fh.write('\n'.join(lines) + '\n')

    cases = [(0.2, 20.0), (0.2, 40.0), (0.1, 20.0), (0.1, 40.0)]
    rows = ['form,h,R,n,n_minus,zero_pivot,n_plus,n_minus(A-d),n_minus(A+d),margin_ok,lam1_float,lam2_float,lam3_float,t_exact_s']
    counts = {}
    ctl = []
    # ---- control (i) synthetic
    synth_ok = True
    for h, R in cases:
        n, A, M = assemble(h, R, synth_coef)
        c, _ = certify(n, A)
        ev = lowest_eigs(n, A, M)
        ok = c['n_minus'] == 2 and c['margin_ok']; synth_ok &= ok
        rows.append('synthetic,%g,%g,%d,%d,%d,%d,%d,%d,%d,%.9e,%.9e,%.9e,%.2f' % (h, R, n, c['n_minus'], c['zero'], c['n_plus'],
                    c['n_minus_shift_minus'], c['n_minus_shift_plus'], c['margin_ok'], ev[0], ev[1], ev[2], c['t_exact']))
        P(rows[-1])
    ctl.append('CONTROL_i synthetic square well sqrt(V0)a=2pi, analytic count 2: %s' % ('PASS' if synth_ok else 'FAIL'))
    # ---- the two forms
    dirok = True
    for form in ('qUW', 'q0'):
        for h, R in cases:
            n, A, M = assemble(h, R, make_coef(prim, form))
            c, Aq = certify(n, A)
            ev = lowest_eigs(n, A, M)
            counts[(form, h, R)] = c
            rows.append('%s,%g,%g,%d,%d,%d,%d,%d,%d,%d,%.9e,%.9e,%.9e,%.2f' % (form, h, R, n, c['n_minus'], c['zero'], c['n_plus'],
                        c['n_minus_shift_minus'], c['n_minus_shift_plus'], c['margin_ok'], ev[0], ev[1], ev[2], c['t_exact']))
            P(rows[-1])
            if form == 'qUW':
                # control (ii): direction (f, -eps f), nodal interpolant, last node already Dirichlet-zeroed
                N = n // 2
                fv = [prim.f_sigma(i * h)[0] if i > 0 else (prim.f_sigma(1e-6)[0]) for i in range(N)]
                def qf(x):
                    s = 0.0
                    for (i, j), v in A.items():
                        s += v * x[i] * x[j] * (1.0 if i == j else 2.0)
                    return s
                xu = [0.0] * n; xw = [0.0] * n; xuw = [0.0] * n
                for i in range(N):
                    xu[2 * i] = fv[i]; xw[2 * i + 1] = fv[i]; xuw[2 * i] = fv[i]; xuw[2 * i + 1] = fv[i]
                a0 = qf(xu); a2 = qf(xw); a1 = qf(xuw) - a0 - a2   # q(u, -e w) = a0 - e a1 + e^2 a2
                eps_star = (a1 + math.sqrt(max(a1 * a1 - 4 * a0 * a2, 0.0))) / (2 * a2)
                eps = 0.5 * eps_star
                x = [0.0] * n
                for i in range(N):
                    x[2 * i] = fv[i]; x[2 * i + 1] = -eps * fv[i]
                qx = qf(x)
                # exact rational value of x^T Aq x with x rounded to dyadic: use integers
                sc = 1 << 40
                xi = [round(v * sc) for v in x]
                qe = 0
                for (i, j), v in Aq.items():
                    qe += v * xi[i] * xi[j] * (1 if i == j else 2)
                ok = c['n_minus'] >= 1 and qx < 0 and qe < 0; dirok &= ok
                ctl.append('CONTROL_ii h=%g R=%g: n_minus=%d  q(f,0)=%.3e  eps*=%.6f  q(f,-eps*/2 f)=%.6e (float) sign_exact=%s %s' % (
                    h, R, c['n_minus'], a0, eps_star, qx, '-' if qe < 0 else '+/0', 'PASS' if ok else 'FAIL'))
    ctl.append('CONTROL_ii overall: %s' % ('PASS' if dirok else 'FAIL'))
    for form in ('qUW', 'q0'):
        for h in (0.2, 0.1):
            a20, a40 = counts[(form, h, 20.0)]['n_minus'], counts[(form, h, 40.0)]['n_minus']
            ctl.append('NESTING %s h=%g: n_minus(R=20)=%d <= n_minus(R=40)=%d : %s' % (form, h, a20, a40, 'OK' if a20 <= a40 else 'VIOLATED'))
    # ---- control (iii): coupling scale on (0.2, 40)
    evals = []
    def cnt(lam):
        n, A, M = assemble(0.2, 40.0, make_coef(prim, 'qUW', lam))
        c, _ = certify(n, A)
        evals.append((lam, c['n_minus'], c['margin_ok'])); return c['n_minus']
    lo, hi = None, None
    for lam in (1.0, 2.0, 4.0, 8.0, 16.0):
        k = cnt(lam)
        if k >= 2: hi = lam; break
        lo = lam
    if hi is not None and lo is not None:
        while len(evals) < 10:
            mid = 0.5 * (lo + hi)
            if cnt(mid) >= 2: hi = mid
            else: lo = mid
    for lam, k, mok in evals:
        ctl.append('CONTROL_iii lambda=%.6f n_minus=%d margin_ok=%d' % (lam, k, mok))
    if hi is not None:
        ctl.append('CONTROL_iii PASS: count rises to >=2; Galerkin critical lambda_2 in (%.6f, %.6f] at (h,R)=(0.2,40) '
                   '[OPTIMISTIC margin indicator: Galerkin counts are lower bounds; true threshold <= Galerkin one]' % (lo, hi))
    else:
        ctl.append('CONTROL_iii FAIL: no rise to >=2 up to lambda=16')
    # ---- verdicts (PREREG V)
    verd = []
    for form in ('qUW', 'q0'):
        cs = [counts[(form, h, R)] for h, R in cases]
        allcert = bgok and synth_ok and all(c['margin_ok'] and not c['zero'] for c in cs)
        ns = set(c['n_minus'] for c in cs)
        if not allcert or len(ns) != 1:
            v = 'UNCERTIFIED'
        else:
            k = ns.pop()
            v = 'GALERKIN-COUNT>=2' if k >= 2 else ('GALERKIN-COUNT=1' if k == 1 else 'UNCERTIFIED')
        verd.append('VERDICT %s: %s  (n_minus per case (0.2,20),(0.2,40),(0.1,20),(0.1,40) = %s; conditional on background accuracy)'
                    % (form, v, [c['n_minus'] for c in cs]))
    for s in ctl + verd: P(s)
    P('RUNTIME galerkin.py %.1fs' % (time.time() - T0))
    with open(out + '/inertia_table.csv', 'w') as fh:
        fh.write('\n'.join(rows) + '\n')
    with open(out + '/controls_and_verdicts.txt', 'w') as fh:
        fh.write('\n'.join(ctl + verd) + '\nRUNTIME galerkin.py %.1fs\n' % (time.time() - T0))


if __name__ == '__main__':
    main()
