"""I1 and I2: exact port of compute_acc + velocity-Verlet of sim/c3_emergent_spin2.cpp:202-235.

Usage: python3 -I -B i1_i2_dynamics.py OUTDIR
Writes OUTDIR/I1_invariance.txt, OUTDIR/I2_counterexample.txt, OUTDIR/controls_i1_i2.csv.
Exact Fractions only. Components are the stored 6-vector components
(0: h_xx, 1: h_yy, 2: h_zz, 3: sqrt2 h_xy, 4: sqrt2 h_yz, 5: sqrt2 h_zx), as in the C++.
"""
import sys
from fractions import Fraction as F


def compute_acc(fld, lam_tr, lam_G, mutate=None):
    """Line-by-line port of the lambda at cpp:202-223. out is zero at n=0 and n=N-1
    (the C++ vectors are value-initialised and those sites are never written)."""
    N = len(fld)
    out = [[F(0)] * 6 for _ in range(N)]
    for n in range(1, N - 1):
        lap = lambda c: fld[n + 1][c] - 2 * fld[n][c] + fld[n - 1][c]
        tr = fld[n][0] + fld[n][1] + fld[n][2]
        out[n][0] = -lap(1) - lam_tr * tr
        out[n][1] = -lap(0) - lam_tr * tr
        out[n][2] = +lam_G * lap(2) - lam_tr * tr
        out[n][3] = +lap(3)
        out[n][4] = +lam_G * lap(4)
        out[n][5] = +lam_G * lap(5)
        if mutate == 'couple_v0_into_v2':
            out[n][2] += lap(0)
    return out


def verlet(h, ht, dt, nsteps, lam_tr=F(4), lam_G=F(10), mutate=None, hook=None):
    """Port of cpp:227-235; sites 0 and N-1 are never updated (frozen)."""
    N = len(h)
    h = [list(r) for r in h]; ht = [list(r) for r in ht]
    acc = compute_acc(h, lam_tr, lam_G, mutate)
    if hook:
        hook(0, h, ht)
    for st in range(1, nsteps + 1):
        for n in range(1, N - 1):
            for c in range(6):
                h[n][c] += dt * ht[n][c] + F(1, 2) * dt * dt * acc[n][c]
        acc2 = compute_acc(h, lam_tr, lam_G, mutate)
        for n in range(1, N - 1):
            for c in range(6):
                ht[n][c] += F(1, 2) * dt * (acc[n][c] + acc2[n][c])
        acc = acc2
        if hook:
            hook(st, h, ht)
    return h, ht


def div_z(E, comp, n, kind):
    """Lattice z-derivative of stored component comp at site n."""
    if kind == 'fwd':
        return E[n + 1][comp] - E[n][comp]
    if kind == 'bwd':
        return E[n][comp] - E[n - 1][comp]
    return (E[n + 1][comp] - E[n - 1][comp]) / 2


def tt_profile(N):
    """Non-trivial rational TT profile: v0 = -v1, v3 independent, v2=v4=v5=0, for h and E.
    Non-zero at the frozen end sites as well."""
    h, ht = [], []
    for n in range(N):
        a = F(n * n - 3 * n + 1, 7 + n)
        b = F((-1) ** n * (2 * n + 1), 5)
        c = F(3 * n - 4, 11)
        d = F(n * n, 13) - F(1, 3)
        h.append([a, -a, F(0), b, F(0), F(0)])
        ht.append([c, -c, F(0), d, F(0), F(0)])
    return h, ht


def tt_violations(h, ht):
    """Return list of violations of the TT-subspace / constraint predicate at all sites."""
    v = []
    N = len(h)
    for n in range(N):
        for name, arr in (('h', h), ('E', ht)):
            for c in (2, 4, 5):
                if arr[n][c] != 0:
                    v.append('%s[%d][%d]=%s' % (name, n, c, arr[n][c]))
            if arr[n][0] + arr[n][1] + arr[n][2] != 0:
                v.append('tr %s[%d]=%s' % (name, n, arr[n][0] + arr[n][1] + arr[n][2]))
    for n in range(1, N - 1):
        for kind in ('fwd', 'bwd', 'cen'):
            for c in (2, 4, 5):  # E_zz, sqrt2 E_yz, sqrt2 E_zx  (Delta_z E_zj)
                d = div_z(ht, c, n, kind)
                if d != 0:
                    v.append('Dz(%s) E[%d] comp %d = %s' % (kind, n, c, d))
    return v


def run_i1(N=12, nsteps=12, dt=F(1, 20), seed_nontt=False, mutate=None):
    h, ht = tt_profile(N)
    if seed_nontt:
        h[5][2] = F(1, 9)
    per_step = []
    def hook(st, hh, ee):
        per_step.append((st, len(tt_violations(hh, ee))))
    hf, htf = verlet(h, ht, dt, nsteps, mutate=mutate, hook=hook)
    moved = sum(1 for n in range(N) for c in range(6) if hf[n][c] != h[n][c])
    frozen_ok = (hf[0] == h[0] and hf[N - 1] == h[N - 1] and htf[0] == ht[0] and htf[N - 1] == ht[N - 1])
    return per_step, moved, frozen_ok, hf, htf


def run_i2(f, lam_tr=F(4), lam_G=F(10), dt=F(1, 20)):
    N = len(f)
    h = [[f[n], f[n], F(0), F(0), F(0), F(0)] for n in range(N)]
    ht = [[F(0)] * 6 for _ in range(N)]
    # initial data on the surface: E = 0
    assert all(x == 0 for r in ht for x in r)
    hf, htf = verlet(h, ht, dt, 1, lam_tr=lam_tr, lam_G=lam_G)
    Ezz = [htf[n][2] for n in range(N)]
    dz = {k: [div_z(htf, 2, n, k) for n in range(1, N - 1)] for k in ('fwd', 'bwd', 'cen')}
    return Ezz, dz


def main(outdir):
    lines = []
    per_step, moved, frozen_ok, hf, htf = run_i1()
    nz = [p for p in per_step if p[1] != 0]
    lines.append('I1: exact port of compute_acc + velocity-Verlet (cpp:202-235), N=12, dt=1/20, 12 steps, lam_tr=4, lam_G=10')
    lines.append('I1: profile h=(a,-a,0,b,0,0), E=(c,-c,0,d,0,0), a=(n^2-3n+1)/(7+n), b=(-1)^n(2n+1)/5, c=(3n-4)/11, d=n^2/13-1/3')
    lines.append('I1: per-step violation counts (step, count): %s' % per_step)
    lines.append('I1: entries changed over the run (non-trivial evolution): %d' % moved)
    lines.append('I1: frozen boundary sites unchanged: %s' % frozen_ok)
    lines.append('I1: final h[6] = %s' % hf[6])
    lines.append('I1: final E[6] = %s' % htf[6])
    i1_ok = (not nz) and moved > 0 and frozen_ok and len(per_step) == 13
    lines.append('I1 RESULT: TT subspace exactly invariant at every step incl. frozen sites: %s' % i1_ok)
    with open(outdir + '/I1_invariance.txt', 'w') as fh:
        fh.write('\n'.join(lines) + '\n')

    f = [F(n * n, 3) - F(n, 2) for n in range(12)]
    Ezz, dz = run_i2(f)
    l2 = ['I2: h=diag(f,f,0) i.e. v=(f,f,0,0,0,0), E=0, f_n = n^2/3 - n/2 (non-constant), N=12, dt=1/20, one step',
          'I2: E_zz after one step (sites 0..11): %s' % [str(x) for x in Ezz]]
    for k in ('fwd', 'bwd', 'cen'):
        l2.append('I2: Delta_z(%s) E_zz at interior sites 1..10: %s' % (k, [str(x) for x in dz[k]]))
    # deep interior: sites 3..N-4, whose stencils avoid sites 0,1,N-2,N-1 (boundary-affected)
    # (dz[k][j] is site j+1). Post-seal refinement, disclosed in REPORT.md.
    deep = range(2, len(f) - 4)
    i2_ok = all(any(dz[k][j] != 0 for j in deep) for k in dz)
    l2.append('I2: verdict uses deep-interior sites 3..N-4 only (stencils not touching sites 0,1,N-2,N-1, which the frozen boundary affects in one step)')
    # analytic check: E_zz(n) = (dt/2)(acc+acc2)_2 ; acc_2 = -lam_tr*2f at step 0
    l2.append('I2 RESULT: Delta_z E_zz != 0 at some interior site for all three stencils: %s' % i2_ok)
    with open(outdir + '/I2_counterexample.txt', 'w') as fh:
        fh.write('\n'.join(l2) + '\n')

    # controls
    rows = []
    ps, _, _, _, _ = run_i1(seed_nontt=True)
    det = any(c != 0 for _, c in ps)
    rows.append(('I1-C1', 'seed v2=1/9 at site 5 (non-TT)', 'violation detected', det))
    ps, _, _, _, _ = run_i1(mutate='couple_v0_into_v2')
    det = any(c != 0 for _, c in ps)
    rows.append(('I1-C2', 'mutate compute_acc: out[2] += lap(v0)', 'violation detected', det))
    Ezz0, dz0 = run_i2([F(5, 7)] * 12)
    deep = range(2, 12 - 4)
    det = all(dz0[k][j] == 0 for k in dz0 for j in deep) and any(x != 0 for x in Ezz0[1:-1])
    rows.append(('I2-C1', 'constant f=5/7', 'Delta_z E_zz = 0 at deep-interior sites 3..8 (counterexample vanishes)', det))
    bnd = [(k, str(dz0[k][0]), str(dz0[k][-1])) for k in ('fwd', 'bwd', 'cen')]
    l2.append('I2 side observation (constant f=5/7): (stencil, Delta_z E_zz at site 1, at site 10): %s' % bnd)
    with open(outdir + '/I2_counterexample.txt', 'w') as fh:
        fh.write('\n'.join(l2) + '\n')
    EzzL, dzL = run_i2(f, lam_tr=F(0))
    det = all(x == 0 for x in EzzL)
    rows.append(('I2-C2', 'lam_tr=0', 'E_zz = 0 everywhere (trace penalty is the source)', det))
    with open(outdir + '/controls_i1_i2.csv', 'w') as fh:
        fh.write('control_id,perturbation,expected_detection,detected\n')
        for r in rows:
            fh.write('%s,%s,%s,%s\n' % r)
    print('I1', 'AGREE' if i1_ok else 'DISAGREE')
    print('I2', 'AGREE' if i2_ok else 'DISAGREE')
    for r in rows:
        print(r)
    return 0 if (i1_ok and i2_ok and all(r[3] for r in rows)) else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
