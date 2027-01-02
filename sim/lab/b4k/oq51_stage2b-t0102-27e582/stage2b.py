#!/usr/bin/env python3
"""B4k OQ5-1 stage 2b (t0102-27e582): perturbative sufficient criterion 8 ||P_perp T_0 P_perp|| < mu_2 at omega=0.474.
Sturm node-count lower bound E* <= lambda_2(L_omega); Hilbert-Schmidt upper bound on T_0 = M (-Delta)^{-1} M (radial);
nonbinding power-iteration op-norm estimates; controls (i)-(iii).  Python stdlib only.  All parameters fixed by PREREG.md.

Usage: python3 -I stage2b.py OUTDIR BG1 BG2
"""
import math, sys, time

OMEGA = 0.474
H_ODE = (0.02, 0.01)
H_Q = (0.02, 0.01)
R_T = (20.0, 30.0)
E_L0, E_U0 = 0.01, 0.70
R_CAP = 2000.0
NBIS = 30
MARGIN = 0.9


# ------------------------------------------------------------------ background (same interpolation as stage 2a)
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
    def __init__(self, path):
        self.path = path
        self.hdr, r, a, s = load_bg(path)
        self.h = float(self.hdr['h']); self.N = len(r); self.C = float(self.hdr['C'])
        self.rmax = float(self.hdr['r_max'])
        self.a = [0.0] + a; self.s = [0.0] + s
        self.rsw = (self.N - 3) * self.h      # switch to the analytic exterior sigma = 1 - C/r, f = 0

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
            out += lm * (-arr[-jm] if jm < 0 else arr[jm])
        return out

    def f_sigma(self, x):
        if x >= self.rsw:
            return 0.0, 1.0 - self.C / x
        if x == 0.0:
            x = 1e-12
        return self._interp(self.a, x) / x, self._interp(self.s, x) / x

    def sigma(self, x):
        return self.f_sigma(x)[1]


# ------------------------------------------------------------------ Sturm node count
class NodeCounter:
    """rho'' = (V(r) - E) rho, rho(0)=0, rho'(0)=1, RK4 with step h.  V sampled once at spacing h/2 (plus the
    analytic tail beyond the table).  sing=Z means V = c0 - Z/r (Coulomb control) with the r=0 limit handled."""

    def __init__(self, h, Vfun, Vtail, rtab, rno_fun, sing=0.0):
        self.h = h; self.Vtail = Vtail; self.rno_fun = rno_fun; self.sing = sing
        n = int(round(rtab / (0.5 * h)))
        self.tab = [Vfun(k * 0.5 * h) for k in range(n + 1)]
        self.ntab = n

    def V(self, k2):          # k2 = index in half-steps
        return self.tab[k2] if k2 <= self.ntab else self.Vtail(k2 * 0.5 * self.h)

    def qmax_nonpos(self, E):   # largest tabulated r with V - E <= 0 (r_q in PREREG P3a)
        rq = 0.0
        for k in range(self.ntab, -1, -1):
            if self.tab[k] - E <= 0.0:
                rq = k * 0.5 * self.h; break
        return rq

    def count(self, E):
        h = self.h; Z = self.sing
        rno = max(self.rno_fun(E), self.qmax_nonpos(E))
        y, p = 0.0, 1.0; nz = 0; k2 = 0; r = 0.0
        while True:
            if r >= rno and y * p > 0.0:
                return nz, True, rno, r
            if r > R_CAP:
                return nz, False, rno, r
            v0, v1, v2 = self.V(k2) - E, self.V(k2 + 1) - E, self.V(k2 + 2) - E

            def acc(rr, vv, yy, pp):
                if Z != 0.0 and rr == 0.0:
                    return -Z * pp       # lim (-(Z/r) y) at r=0 with y=0, y'=p
                return vv * yy
            k1y, k1p = p, acc(r, v0, y, p)
            k2y, k2p = p + 0.5 * h * k1p, acc(r + 0.5 * h, v1, y + 0.5 * h * k1y, p + 0.5 * h * k1p)
            k3y, k3p = p + 0.5 * h * k2p, acc(r + 0.5 * h, v1, y + 0.5 * h * k2y, p + 0.5 * h * k2p)
            k4y, k4p = p + h * k3p, acc(r + h, v2, y + h * k3y, p + h * k3p)
            yn = y + h / 6.0 * (k1y + 2 * k2y + 2 * k3y + k4y)
            pn = p + h / 6.0 * (k1p + 2 * k2p + 2 * k3p + k4p)
            if yn == 0.0 or (yn > 0.0) != (y > 0.0) and y != 0.0:
                nz += 1
            y, p = yn, pn; r += h; k2 += 2
            sc = abs(y) + abs(p)
            if sc > 1e100:
                y /= sc; p /= sc


def bisect(nc, EL, EU):
    """PREREG P3b/P3c.  Returns dict with ground checks, E*, bracket, certification."""
    out = {'certified': True, 'log': []}
    for E in (-0.01, 0.01):
        n, ok, rno, rend = nc.count(E)
        out['log'].append((E, n, ok, rno, rend))
        out['certified'] &= ok
        out['N(%+.2f)' % E] = n
    out['ground_ok'] = out['certified'] and out['N(-0.01)'] == 0 and out['N(+0.01)'] == 1
    nU, okU, rno, rend = nc.count(EU)
    out['log'].append((EU, nU, okU, rno, rend)); out['certified'] &= okU
    if nU == 1:
        out.update(Estar=EU, EL=EU, EU=None, nbis=0)
        return out
    lo, hi = EL, EU; it = 0
    for it in range(1, NBIS + 1):
        mid = 0.5 * (lo + hi)
        n, ok, rno, rend = nc.count(mid)
        out['log'].append((mid, n, ok, rno, rend))
        if not ok:
            out['certified'] = False; break
        if n >= 2:
            hi = mid
        else:
            lo = mid
        if hi - lo < 1e-8:
            break
    out.update(Estar=lo, EL=lo, EU=hi, nbis=it)
    return out


# ------------------------------------------------------------------ HS quadrature (PREREG K2, P4)
def hs_integral(mfun, R, h):
    """I = 2 int_0^R m^2 A dr, A(r) = int_0^r s^2 m^2 ds; trapezoid (cumulative).  Returns (I, A(R))."""
    n = int(round(R / h))
    g = [mfun(k * h) ** 2 for k in range(n + 1)]
    A = 0.0; I = 0.0
    prevA = 0.0; prevF = 0.0          # F = m^2 A at r=0 is 0
    for k in range(1, n + 1):
        r0, r1 = (k - 1) * h, k * h
        A = prevA + 0.5 * h * (r0 * r0 * g[k - 1] + r1 * r1 * g[k])
        F = g[k] * A
        I += 0.5 * h * (prevF + F)
        prevA, prevF = A, F
    return 2.0 * I, A


def tail_bound(AR, rhoR, R, sbar, kap1):
    tau1 = sbar * sbar * rhoR * rhoR / (2.0 * kap1)
    tau0 = tau1 / (R * R)
    return 2.0 * (AR + tau1) * tau0


# ------------------------------------------------------------------ nonbinding op-norm estimates (PREREG P5)
def power_norm(mfun, rhof, R=30.0, h=0.02, iters=400, project=False):
    n = int(round(R / h))
    r = [k * h for k in range(n + 1)]
    w = [h] * (n + 1); w[0] = 0.5 * h; w[-1] = 0.5 * h
    sw = [math.sqrt(x) for x in w]
    m = [mfun(x) for x in r]
    phi = [sw[k] * rhof(r[k]) for k in range(n + 1)]
    nphi = math.sqrt(sum(x * x for x in phi)); phi = [x / nphi for x in phi]

    def proj(v):
        if not project:
            return v
        c = sum(a * b for a, b in zip(v, phi))
        return [a - c * b for a, b in zip(v, phi)]

    def matvec(v):   # (W^1/2 K W^1/2) v,  K(r,s) = r s m(r) m(s) / max(r,s)
        z = [sw[k] * v[k] for k in range(n + 1)]
        # sum_{j<=i} r_j m_j z_j * (r_i m_i / r_i) + sum_{j>i} m_j z_j * r_i m_i  (since r s / max = min(r,s))
        pre = [0.0] * (n + 1); acc = 0.0
        for j in range(n + 1):
            acc += r[j] * m[j] * z[j]; pre[j] = acc
        suf = [0.0] * (n + 2); acc = 0.0
        for j in range(n, -1, -1):
            suf[j] = acc; acc += m[j] * z[j]
        return [sw[i] * m[i] * (pre[i] + r[i] * suf[i]) for i in range(n + 1)]

    v = proj([sw[k] * (1.0 + 0.3 * math.sin(0.7 * r[k])) * math.exp(-0.2 * r[k]) for k in range(n + 1)])
    nv = math.sqrt(sum(x * x for x in v)); v = [x / nv for x in v]
    lam = 0.0
    for _ in range(iters):
        u = proj(matvec(v))
        lam = sum(a * b for a, b in zip(u, v))
        nu = math.sqrt(sum(x * x for x in u)); v = [x / nu for x in u]
    return lam


# ------------------------------------------------------------------ main
def main():
    outdir, bgp = sys.argv[1], sys.argv[2:4]
    t0 = time.time()
    lines = []

    def log(s):
        lines.append(s); print(s, flush=True)

    # ---- background check
    P = [Profile(p) for p in bgp]
    bgl = []
    bg_ok = True
    for pr in P:
        res = float(pr.hdr['newton_res']); nl = int(pr.hdr['nodeless'])
        ok = res <= 1e-9 and nl == 1
        bg_ok &= ok
        bgl.append('profile h=%s r_max=%s newton_res=%.3e nodeless=%d Q=%s C=%s %s' % (
            pr.hdr['h'], pr.hdr['r_max'], res, nl, pr.hdr['Q'], pr.hdr['C'], 'OK' if ok else 'FAIL'))
    df = ds = 0.0
    for k in range(1, 4001):
        x = 0.01 * k
        f1, s1 = P[0].f_sigma(x); f2, s2 = P[1].f_sigma(x)
        df = max(df, abs(f1 - f2)); ds = max(ds, abs(s1 - s2))
    bg_ok &= df <= 1e-5 and ds <= 1e-5
    bgl.append('max|df|=%.3e max|dsigma|=%.3e on (0,40] (tol 1e-5)' % (df, ds))
    # sigma_0 bounds used by D3/D4
    for pr in P:
        smin = min(pr.sigma(0.01 * k) for k in range(1, int(pr.rmax * 100)))
        smax = max(pr.sigma(0.01 * k) for k in range(1, int(pr.rmax * 100)))
        bgl.append('profile h=%s: min sigma_0=%.6f max sigma_0=%.9f on (0,r_max)' % (pr.hdr['h'], smin, smax))
    bgl.append('BACKGROUND_CHECK %s' % ('PASS' if bg_ok else 'FAIL'))
    with open(outdir + '/background_check.txt', 'w') as fh:
        fh.write('\n'.join(bgl) + '\n')
    for s in bgl:
        log(s)

    # ---- control (i): Coulomb node count, exact levels 1 - 1/n^2
    c1_ok = True; c1rows = []
    for h in H_ODE:
        nc = NodeCounter(h, lambda r: (1.0 - 2.0 / r) if r > 0 else 0.0, lambda r: 1.0 - 2.0 / r, 50.0,
                         lambda E: 2.0 / (1.0 - E), sing=2.0)
        b = bisect(nc, 0.01, 0.80)
        ok = b['certified'] and b['ground_ok'] and abs(b['Estar'] - 0.75) <= 1e-4 and b['EU'] is not None \
            and b['EL'] <= 0.75 <= b['EU']
        c1_ok &= ok
        c1rows.append('C(i) h_ode=%.3f N(-0.01)=%d N(+0.01)=%d E*=%.9f bracket=(%.9f, %s] |E*-0.75|=%.2e certified=%s %s' % (
            h, b['N(-0.01)'], b['N(+0.01)'], b['Estar'], b['EL'], '%.9f' % b['EU'] if b['EU'] else 'None',
            abs(b['Estar'] - 0.75), b['certified'], 'PASS' if ok else 'FAIL'))
        log(c1rows[-1])

    # ---- control (ii): HS of m = e^{-r}
    exact = 1.0 / 32.0
    c2_ok = True; c2rows = []
    mexp = lambda r: math.exp(-r)
    for R in (2.0, 4.0, 20.0, 30.0):
        Ih = {h: hs_integral(mexp, R, h) for h in H_Q}
        Iup = max(Ih[h][0] for h in H_Q) + abs(Ih[H_Q[0]][0] - Ih[H_Q[1]][0])
        AR = Ih[H_Q[1]][1]
        # exact tail 2 int_R^inf e^{-2r} A(r) dr, A(r) = 1/4 - e^{-2r}(r^2/2 + r/2 + 1/4)
        ex_tail = math.exp(-2 * R) / 4.0 - 2.0 * math.exp(-4 * R) * (R * R / 8 + R / 16 + 1 / 64 + R / 8 + 1 / 32 + 1 / 16)
        # exact A(R) is used for the tail bound check (the bound is a statement about the continuum tail)
        AR_ex = 0.25 - math.exp(-2 * R) * (R * R / 2 + R / 2 + 0.25)
        tb = tail_bound(AR_ex, R * math.exp(-R), R, 1.0, 1.0 - 1.0 / R)
        tail_ok = tb >= ex_tail
        up = math.sqrt(Iup + tb)
        hs_ok = True
        if R >= 20.0:
            hs_ok = (up >= math.sqrt(exact)) and (up <= math.sqrt(exact) * (1 + 1e-3))
        ok = tail_ok and hs_ok
        c2_ok &= ok
        c2rows.append('C(ii) R=%g I(0.02)=%.12f I(0.01)=%.12f exact_R=%.12f tailbound=%.3e exact_tail=%.3e HS_up=%.10f '
                      'HS_exact=%.10f %s' % (R, Ih[0.02][0], Ih[0.01][0], exact - ex_tail, tb, ex_tail, up,
                                             math.sqrt(exact), 'PASS' if ok else 'FAIL'))
        log(c2rows[-1])
    lam_c2 = power_norm(mexp, lambda r: r * math.exp(-r), R=30.0)
    log('C(ii) nonbinding: power-iteration ||T||_op,est=%.8f <= HS=%.8f : %s' % (
        lam_c2, math.sqrt(exact), lam_c2 <= math.sqrt(exact)))

    # ---- node count on L_omega
    w2 = OMEGA * OMEGA
    nrows = ['background,h_ode,N(-0.01),N(+0.01),ground_ok,E_star,lambda2_lo,lambda2_hi,n_bisect,certified,'
             'r_no_at_Estar,r_end_at_Estar,t_s']
    Es = {}
    all_cert = True
    for bi, pr in enumerate(P):
        C = pr.C
        Vfun = lambda r, pr=pr: pr.sigma(r) ** 2 - w2 if r > 0 else pr.sigma(1e-9) ** 2 - w2
        Vtail = lambda r, C=C: (1.0 - C / r) ** 2 - w2

        def rplus(E, C=C):
            k2 = 1.0 - w2 - E
            return C * (1.0 + math.sqrt(1.0 - k2)) / k2
        for h in H_ODE:
            ts = time.time()
            nc = NodeCounter(h, Vfun, Vtail, pr.rsw, rplus)
            b = bisect(nc, E_L0, E_U0)
            ok = b['certified'] and b['ground_ok']
            all_cert &= ok
            Es[(bi, h)] = b['Estar'] if ok else None
            last = [x for x in b['log'] if x[0] == b['Estar']]
            rno, rend = (last[-1][3], last[-1][4]) if last else (float('nan'), float('nan'))
            nrows.append('B%d(h=%s;rmax=%s),%.3f,%d,%d,%s,%.10f,%.10f,%s,%d,%s,%.3f,%.3f,%.1f' % (
                bi + 1, pr.hdr['h'], pr.hdr['r_max'], h, b['N(-0.01)'], b['N(+0.01)'], b['ground_ok'], b['Estar'],
                b['EL'], '%.10f' % b['EU'] if b['EU'] else 'NA', b['nbis'], b['certified'], rno, rend,
                time.time() - ts))
            log('NODE ' + nrows[-1])
    with open(outdir + '/node_count.csv', 'w') as fh:
        fh.write('\n'.join(nrows) + '\n')

    # ---- HS bound on T_0
    hrows = ['background,R_t,I_h0.02,I_h0.01,I_up,A_R,rho_f_R,sigma_bar,kappa1,tail,HS_up,8HS_up,'
             'opnorm_est,compressed_est,8compressed_est,HS_over_op']
    HS = {}
    OPS = {}
    for bi, pr in enumerate(P):
        mfun = lambda r, pr=pr: (lambda fs: fs[0] * fs[1])(pr.f_sigma(r)) if r > 0 else \
            (lambda fs: fs[0] * fs[1])(pr.f_sigma(1e-9))
        rhof = lambda r, pr=pr: r * pr.f_sigma(r)[0] if r > 0 else 0.0
        op = power_norm(mfun, rhof, R=30.0)
        opc = power_norm(mfun, rhof, R=30.0, project=True)
        OPS[bi] = (op, opc)
        for R in R_T:
            Ih = {h: hs_integral(mfun, R, h) for h in H_Q}
            Iup = max(Ih[h][0] for h in H_Q) + abs(Ih[H_Q[0]][0] - Ih[H_Q[1]][0])
            AR = max(Ih[h][1] for h in H_Q)
            kk = [pr.sigma(R + 0.01 * k) ** 2 - w2 for k in range(int((pr.rmax - R) * 100) + 1)]
            kap1sq = min(min(kk), (1.0 - pr.C / pr.rmax) ** 2 - w2)
            kap1 = math.sqrt(kap1sq)
            sbar = max(1.0, max(pr.sigma(R + 0.01 * k) for k in range(int((pr.rmax - R) * 100) + 1)))
            rR = rhof(R)
            tb = tail_bound(AR, rR, R, sbar, kap1)
            up = math.sqrt(Iup + tb)
            HS[(bi, R)] = up
            hrows.append('B%d(h=%s;rmax=%s),%g,%.12e,%.12e,%.12e,%.6e,%.6e,%.9f,%.6f,%.3e,%.10f,%.8f,%.8f,%.8f,%.8f,%.4f' % (
                bi + 1, pr.hdr['h'], pr.hdr['r_max'], R, Ih[0.02][0], Ih[0.01][0], Iup, AR, rR, sbar, kap1, tb, up,
                8 * up, op, opc, 8 * opc, up / op))
            log('HS ' + hrows[-1])
    with open(outdir + '/hs_bound.csv', 'w') as fh:
        fh.write('\n'.join(hrows) + '\n')

    # ---- criterion + control (iii)
    vl = []
    met = []; met2 = []
    for bi in range(2):
        for h in H_ODE:
            for R in R_T:
                E = Es[(bi, h)]
                if E is None:
                    met.append(None); continue
                lhs = 8 * HS[(bi, R)]
                m1 = lhs <= MARGIN * E; m2 = 4 * lhs <= MARGIN * E
                met.append(m1); met2.append(m2)
                vl.append('B%d h_ode=%.3f R_t=%g: 8*HS_up=%.8f  0.9*E*=%.8f  ratio 8HS_up/E*=%.4f  %s | lambda=2: '
                          '32*HS_up=%.8f %s' % (bi + 1, h, R, lhs, MARGIN * E, lhs / E, 'MET' if m1 else 'NOT-MET',
                                                4 * lhs, 'MET' if m2 else 'NOT-MET'))
    c3_ok = len(met2) == 8 and not any(met2)
    runtime = time.time() - t0
    for bi in range(2):
        EU = [x for x in nrows[1:] if x.startswith('B%d' % (bi + 1))]
        vl.append('nonbinding B%d: ||T_0||_op,est=%.8f  ||P_perp T_0 P_perp||_est=%.8f  8*compressed_est=%.8f' % (
            bi + 1, OPS[bi][0], OPS[bi][1], 8 * OPS[bi][1]))
    if not (bg_ok and c1_ok and c2_ok and c3_ok and all_cert) or None in met:
        verdict = 'UNCERTIFIED'
    elif all(met):
        verdict = 'CRITERION-MET'
    elif not any(met):
        verdict = 'CRITERION-NOT-MET'
    else:
        verdict = 'UNCERTIFIED'
    summ = ['BACKGROUND_CHECK %s' % ('PASS' if bg_ok else 'FAIL')] + c1rows + \
           ['CONTROL(i) %s' % ('PASS' if c1_ok else 'FAIL')] + c2rows + \
           ['CONTROL(ii) %s' % ('PASS' if c2_ok else 'FAIL'),
            'CONTROL(iii) %s (criterion at lambda=2 NOT MET on all %d combinations)' % (
                'PASS' if c3_ok else 'FAIL', len(met2)),
            'NODE_COUNTS certified+ground_ok on all (background,h_ode): %s' % all_cert] + vl + \
           ['python_runtime_s %.1f' % runtime, 'VERDICT %s' % verdict]
    with open(outdir + '/controls_and_verdict.txt', 'w') as fh:
        fh.write('\n'.join(summ) + '\n')
    for s in summ:
        log(s)
    return 0


if __name__ == '__main__':
    sys.exit(main())
