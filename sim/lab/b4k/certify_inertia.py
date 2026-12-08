"""B4k step 1: exact-rational certification of the inertia of the B4s l=0 K_0, of the exact-kernel target, and of the sign
of the constraint scalar S, at the single pre-registered setting; then the pre-registered verdict.  Python stdlib only.

Usage (from the repository root):
  python3 -I sim/lab/b4k/certify_inertia.py <export.txt> <b4s_data_dir> <synthetic_stdout.txt> <inertia_out.txt> <summary_out.txt>

Method (research/track-b/B4k-krein-index/PREREG.md §P3-P4, fixed before any run):
  * every exported double is converted EXACTLY to fractions.Fraction (float.fromhex, Fraction(float) are exact);
  * inertia by banded LDL^T without pivoting in exact rational arithmetic; Sylvester's law of inertia: inertia(K) =
    inertia(D) when K = L D L^T with L unit lower triangular.  A zero pivot aborts that certification (no pivoting);
  * tau = 1e-8 exactly; eta^2 = 2|K_VV a|^2/|a|^2 compared exactly with (tau/2)^2;
  * S = |a|^2 + sum_i a_i G[V_i,U_i] x_U[i], with K_UW x = (-G[U_i,V_i] a_i, 0) solved exactly.
No floating-point quantity enters any certified sign; floats are printed only for readability.
"""
import sys
import math
from fractions import Fraction

TAU = Fraction(1, 10**8)


def parse_export(path):
    hdr, K, G, a = {}, {}, {}, {}
    with open(path) as f:
        for line in f:
            p = line.split()
            if not p:
                continue
            if p[0] == '#':
                if len(p) == 3:
                    hdr[p[1]] = p[2]
                continue
            if p[0] == 'K':
                K[(int(p[1]), int(p[2]))] = Fraction(float.fromhex(p[3]))
            elif p[0] == 'G':
                G[(int(p[1]), int(p[2]))] = Fraction(float.fromhex(p[3]))
            elif p[0] == 'a':
                a[int(p[1])] = Fraction(float.fromhex(p[2]))
    return hdr, K, G, a


def ldl_band(m, bw, lower):
    """lower: dict (p, q) -> Fraction with p >= q, p - q <= bw.  Returns (pivots, Lfac) or (None, k_fail)."""
    A = [dict() for _ in range(m)]
    for (p, q), v in lower.items():
        A[p][q] = A[p].get(q, 0) + v
    Lf = [dict() for _ in range(m)]
    piv = []
    for k in range(m):
        d = A[k].get(k, Fraction(0))
        if d == 0:
            return None, k
        piv.append(d)
        for i in range(k + 1, min(m, k + bw + 1)):
            aik = A[i].get(k, 0)
            if aik == 0:
                continue
            l = aik / d
            Lf[i][k] = l
            for j in range(k + 1, i + 1):
                ajk = A[j].get(k, 0)
                if ajk:
                    A[i][j] = A[i].get(j, 0) - l * ajk
    return piv, Lf


def ldl_solve(piv, Lf, b):
    m = len(piv)
    y = list(b)
    for i in range(m):
        s = y[i]
        for k, l in Lf[i].items():
            s -= l * y[k]
        y[i] = s
    z = [y[i] / piv[i] for i in range(m)]
    # transpose: column structure of L
    cols = [dict() for _ in range(m)]
    for i in range(m):
        for k, l in Lf[i].items():
            cols[k][i] = l
    x = [Fraction(0)] * m
    for i in range(m - 1, -1, -1):
        s = z[i]
        for j, l in cols[i].items():
            s -= l * x[j]
        x[i] = s
    return x


def inertia(piv):
    neg = sum(1 for d in piv if d < 0)
    return neg, len(piv) - neg, 0


def read_csv_row(path, key_fn):
    with open(path) as f:
        head = f.readline().strip().split(',')
        for line in f:
            p = line.strip().split(',')
            if key_fn(p):
                return dict(zip(head, p))
    return None


def main():
    exp_path, b4s_dir, syn_path, inertia_out, summary_out = sys.argv[1:6]
    hdr, K, G, a = parse_export(exp_path)
    N, n = int(hdr['N']), int(hdr['n'])
    h, w, R = float(hdr['h']), float(hdr['omega']), float(hdr['r_max'])
    out = []
    ok = True
    fails = []

    def chk(name, cond):
        nonlocal ok
        out.append('CHECK %-58s %s' % (name, 'OK' if cond else 'FAIL'))
        if not cond:
            ok = False
            fails.append(name)

    # ---- structure (exact)
    blk = lambda i: i // N
    chk('export: K exactly symmetric, G exactly skew, K in band (C++)',
        hdr['K_asym_entries'] == '0' and hdr['G_nonskew_entries'] == '0' and hdr['K_offband_nnz'] == '0')
    chk('K_0 = K_UW (+) K_VV: no U-V or V-W entry', all(not ({blk(i), blk(j)} in ({0, 1}, {1, 2})) for (i, j) in K))
    gpat = all(((blk(i), blk(j)) in ((0, 1), (1, 0))) and (i % N == j % N) for (i, j) in G)
    gskew = all(G.get((j, i), 0) == -v for (i, j), v in G.items())
    chk('G nonzero only on (U_i,V_i),(V_i,U_i); G_VU = -G_UV exactly', gpat and gskew and len(G) == 2 * N)
    chk('background vector a has N entries, all > 0 (nodeless)', len(a) == N and all(a[i] > 0 for i in range(N)))

    # ---- K_UW in interleaved order (U_i -> 2i, W_i -> 2i+1), bandwidth 4
    def uw_pos(g):
        b, i = blk(g), g % N
        return 2 * i if b == 0 else 2 * i + 1
    lowUW, lowVV = {}, {}
    for (i, j), v in K.items():
        if blk(i) != 1 and blk(j) != 1:
            p, q = uw_pos(i), uw_pos(j)
            if p < q:
                p, q = q, p
            lowUW[(p, q)] = v
        elif blk(i) == 1 and blk(j) == 1:
            p, q = i - N, j - N
            if p < q:
                p, q = q, p
            lowVV[(p, q)] = v
    bwUW = max(p - q for (p, q) in lowUW)
    bwVV = max(p - q for (p, q) in lowVV)
    out.append('INFO K_UW dim %d bandwidth %d nnz(lower) %d ; K_VV dim %d bandwidth %d' % (2 * N, bwUW, len(lowUW), N, bwVV))

    def shifted(low, m, s):
        d = dict(low)
        for i in range(m):
            d[(i, i)] = d.get((i, i), 0) + s
        return d

    res = {}
    for name, low, m, bw in (('UW', lowUW, 2 * N, bwUW), ('VV', lowVV, N, bwVV)):
        for sname, s in (('-tau', -TAU), ('0', Fraction(0)), ('+tau', TAU)):
            piv, Lf = ldl_band(m, bw, shifted(low, m, s))
            if piv is None:
                out.append('INERTIA K_%s%s: zero pivot at step %d -> not certified' % (name, '' if sname == '0' else ('' + sname), Lf))
                res[(name, sname)] = None
                continue
            ng, ps, z = inertia(piv)
            negidx = [k for k, d in enumerate(piv) if d < 0]
            minabs = min(abs(d) for d in piv)
            bits = max(d.denominator.bit_length() for d in piv)
            label = {'-tau': '-tau I', '0': '', '+tau': '+tau I'}[sname]
            out.append('INERTIA K_%s %-6s (exact LDL^T): n_neg=%d n_pos=%d n_zero=%d  negative-pivot steps=%s  min|pivot|=%.3e  max pivot denominator bits=%d'
                       % (name, label, ng, ps, z, negidx[:5], float(minabs), bits))
            res[(name, sname)] = (piv, Lf, ng)
    allpiv = all(v is not None for v in res.values())
    chk('all six exact LDL^T factorizations without zero pivot', allpiv)
    if allpiv:
        nUW = res[('UW', '0')][2]
        chk('K_UW: n(K-tau I) = n(K) = n(K+tau I) (no eigenvalue in [-tau,tau])',
            res[('UW', '-tau')][2] == nUW == res[('UW', '+tau')][2])
        chk('K_VV: n(K_VV+tau I)=0 and n(K_VV-tau I)=1 (one eigenvalue in (-tau,tau))',
            res[('VV', '+tau')][2] == 0 and res[('VV', '-tau')][2] == 1)
        nVV0 = res[('VV', '0')][2]
        out.append('INFO exact inertia of the UNPROJECTED stored K_0: n_neg = n(K_UW)+n(K_VV) = %d + %d = %d (z=0); not used for the verdict'
                   % (nUW, nVV0, nUW + nVV0))
    else:
        nUW = None
    # ---- exact-kernel target: eta
    av = [a[i] for i in range(N)]
    rv = []
    for i in range(N):
        s = Fraction(0)
        for j in range(max(0, i - 2), min(N, i + 3)):
            v = K.get((N + min(i, j), N + max(i, j)), 0)
            s += v * av[j]
        rv.append(s)
    r2 = sum(x * x for x in rv)
    a2 = sum(x * x for x in av)
    eta2 = 2 * r2 / a2
    chk('eta <= tau/2  (exact: 8|K_VV a|^2 <= tau^2 |a|^2)', 8 * r2 <= TAU * TAU * a2)
    out.append('INFO |K_VV a| = %.3e  |a| = %.6f  eta = sqrt2|K_VV a|/|a| = %.3e  tau = %.1e' % (math.sqrt(float(r2)), math.sqrt(float(a2)), math.sqrt(float(eta2)), float(TAU)))
    # ---- exact S
    S = None
    if allpiv:
        piv, Lf, _ = res[('UW', '0')]
        rhs = [Fraction(0)] * (2 * N)
        for i in range(N):
            rhs[2 * i] = -G[(i, N + i)] * a[i]
        x = ldl_solve(piv, Lf, rhs)
        # exact residual check K_UW x == rhs
        full = {}
        for (p, q), v in lowUW.items():
            full[(p, q)] = v
            full[(q, p)] = v
        resid_zero = True
        rowmap = [dict() for _ in range(2 * N)]
        for (p, q), v in full.items():
            rowmap[p][q] = v
        for p in range(2 * N):
            if sum(v * x[q] for q, v in rowmap[p].items()) != rhs[p]:
                resid_zero = False
                break
        chk('exact solve: K_UW X1 = -G Phi holds with zero residual', resid_zero)
        S = a2 + sum(a[i] * G[(N + i, i)] * x[2 * i] for i in range(N))
        chk('S != 0 (exact)', S != 0)
        out.append('EXACT S = <Phi,Phi+G X1> (Phi=(0,a,0)): sign %+d, value %.9e ; 8*pi*h*S = %.6f (B4s S_dir scaling)'
                   % (1 if S > 0 else -1, float(S), 8 * math.pi * h * float(S)))
    # ---- consistency with stored B4s data (P3.2)
    row = read_csv_row(b4s_dir + '/spectrum_summary.csv',
                       lambda p: abs(float(p[0]) - w) < 1e-9 and p[1] == '0' and abs(float(p[2]) - h) < 1e-9 and abs(float(p[3]) - R) < 1e-9)
    sdir_stored = None
    with open(b4s_dir + '/r2_checks.txt') as f:
        for line in f:
            p = line.strip().split(',')
            if len(p) > 7 and p[0] == '%.3f' % w and p[1] == '%.3f' % h and p[2] == '%.1f' % R:
                sdir_stored = float(p[6])
                break
    chk('stored B4s rows found (spectrum_summary, r2_checks S_dir)', row is not None and sdir_stored is not None)
    if row is not None:
        chk('|bg_Q - stored| <= 1e-7', abs(float(hdr['bg_Q']) - float(row['bg_Q'])) <= 1e-7)
        chk('|bg_C - stored| <= 1e-7', abs(float(hdr['bg_C']) - float(row['bg_C'])) <= 1e-7)
        chk('|dsyev minK - stored| <= 1e-8', abs(float(hdr['dsyev_minK']) - float(row['minK'])) <= 1e-8)
        chk('|dsyev minK3 - stored| <= 1e-8', abs(float(hdr['dsyev_minK3']) - float(row['minK3'])) <= 1e-8)
        out.append('INFO this run: bg_Q=%s bg_C=%s minK=%s minK2=%s minK3=%s ; stored: %s %s %s %s %s'
                   % (hdr['bg_Q'], hdr['bg_C'], hdr['dsyev_minK'], hdr['dsyev_minK2'], hdr['dsyev_minK3'],
                      row['bg_Q'], row['bg_C'], row['minK'], row['minK2'], row['minK3']))
    if S is not None and sdir_stored is not None:
        rel = abs(8 * math.pi * h * float(S) - sdir_stored) / abs(sdir_stored)
        chk('|8 pi h S - S_dir(stored)|/|S_dir| <= 1e-6', rel <= 1e-6)
        out.append('INFO S_dir stored = %.6f ; relative difference %.3e' % (sdir_stored, rel))
    # ---- synthetic control
    syn = open(syn_path).read()
    synA = 'SYNTHETIC batch A(preregistered,binding) result: PASS' in syn
    chk('synthetic control batch A (pre-registered) PASS', synA)
    # ---- prediction and comparison with the stored spectrum (P4)
    # certified prediction for the exact-kernel target: needs only the exact inertia/gap/eta/S steps (P3.3-P3.5)
    cert_names = ('K_0 = K_UW', 'G nonzero only', 'export: K exactly', 'all six exact', 'K_UW: n(K-tau', 'K_VV: n(K_VV+tau',
                  'eta <= tau/2', 'exact solve', 'S != 0')
    cert_ok = nUW is not None and S is not None and not any(f.startswith(cert_names) for f in fails)
    Pcert = (nUW - (1 if S < 0 else 0)) if cert_ok else None
    P = Pcert if ok else None
    # NON-BINDING (added after the run, REPORT §8): the stored minK/minK3 fields are printed with %.6e, i.e. resolution
    # half a unit in the 7th significant digit.  Re-evaluate those two checks with that resolution; nothing else changes.
    if row is not None:
        def res6(s):
            v = float(s)
            return 0.5 * 10 ** (math.floor(math.log10(abs(v))) - 6) if v != 0 else 0.0
        nb = [abs(float(hdr['dsyev_minK']) - float(row['minK'])) <= res6(row['minK']),
              abs(float(hdr['dsyev_minK3']) - float(row['minK3'])) <= res6(row['minK3'])]
        out.append('NONBINDING minK/minK3 checks at the print resolution of the stored fields (%.1e, %.1e): %s, %s'
                   % (res6(row['minK']), res6(row['minK3']), 'OK' if nb[0] else 'FAIL', 'OK' if nb[1] else 'FAIL'))
        other_fails = [f for f in fails if not f.startswith(('|dsyev minK - stored', '|dsyev minK3 - stored'))]
        nb_all = all(nb) and not other_fails
    # first-order splitting of the zero cluster of the UNPROJECTED stored matrix (non-binding observation):
    # mu1 ~ Rayleigh quotient a^T K_VV a/|a|^2 (exact), lambda^2 ~ -mu1 |a|^2 / S
    rq = sum(av[i] * rv[i] for i in range(N)) / a2
    if S is not None:
        lam2 = -float(rq) * float(a2) / float(S)
        out.append('NONBINDING Rayleigh quotient a.K_VV a/|a|^2 = %.4e (exact rational, rounded); first-order zero-cluster split lambda^2 ~ -mu1|a|^2/S = %.4e -> %s pair |lambda| ~ %.4e'
                   % (float(rq), lam2, 'real' if lam2 > 0 else 'imaginary', math.sqrt(abs(lam2))))
    verdict = 'UNCERTIFIED'
    cmp_lines = []
    if row is not None:
        maxre, z1, z2, z3 = float(row['max_re']), float(row['zero1_abs']), float(row['zero2_abs']), float(row['third_abs'])
        tops = []
        with open(b4s_dir + '/top_eigenvalues.csv') as f:
            f.readline()
            for line in f:
                p = line.strip().split(',')
                if abs(float(p[0]) - w) < 1e-9 and p[1] == '0' and abs(float(p[2]) - h) < 1e-9 and abs(float(p[3]) - R) < 1e-9:
                    tops.append((p[4], float(p[5]), float(p[6])))
        outside = [t for t in tops if math.hypot(t[1], t[2]) > 1e-5]
        max_out = max([t[1] for t in outside] + [maxre if z1 > 1e-5 else -1e300])
        cluster_ok = z1 <= 1e-5 and z2 <= 1e-5 and z3 > 1e-5
        consistent0 = cluster_ok and maxre <= 1e-6
        cmp_lines.append('STORED zero1_abs=%.3e zero2_abs=%.3e third_abs=%.3e max_re(all)=%.3e max Re among stored top rows with |lambda|>1e-5 = %.3e'
                         % (z1, z2, z3, maxre, max_out))
        cmp_lines.append('STORED cluster multiplicity-2 structure: %s ; consistent-with-0: %s' % (cluster_ok, consistent0))
        if P is not None:
            contradict_cluster = z2 > 1e-3 or z3 <= 1e-5
            if P == 0 and consistent0:
                verdict = 'INDEX-ZERO-PROVEN'
            elif (P == 0 and max_out >= 1e-3) or (P % 2 == 1 and consistent0) or contradict_cluster:
                verdict = 'INDEX-MISMATCH'
            else:
                verdict = 'UNCERTIFIED'
    lines = ['B4k step 1 certification, setting omega=%s h=%s r_max=%s (l=0, N=%d)' % (hdr['omega'], hdr['h'], hdr['r_max'], N)] + out + cmp_lines
    lines.append('PREDICTION (certified steps P3.3-P3.5 only) P = k_r + 2k_c + 2k_i^- for (K~_0, G) = n(K~_0) - n(S) = %s' % (
        'not certified' if Pcert is None else '%d - %d = %d' % (nUW, 1 if S < 0 else 0, Pcert)))
    lines.append('FAILED CHECKS: %s' % (', '.join(fails) if fails else 'none'))
    lines.append('VERDICT (pre-registered, binding, this setting only): %s' % verdict)
    if row is not None and Pcert is not None:
        lines.append('NONBINDING reading with print-resolution tolerance for minK/minK3 only: all checks %s; mapping would give %s (NOT the verdict)'
                     % ('pass' if nb_all else 'do not pass', 'INDEX-ZERO-PROVEN' if (nb_all and Pcert == 0 and consistent0) else 'no change'))
    with open(inertia_out, 'w') as f:
        f.write('\n'.join(lines) + '\n')
    summ = [l for l in syn.splitlines() if l.startswith('SYNTHETIC')]
    summ += [l for l in lines if l.startswith(('INERTIA', 'EXACT', 'PREDICTION', 'FAILED', 'VERDICT', 'STORED', 'NONBINDING'))]
    summ += [l for l in lines if l.startswith('INFO eta') or l.startswith('INFO |K_VV') or l.startswith('INFO exact inertia') or l.startswith('INFO S_dir')]
    with open(summary_out, 'w') as f:
        f.write('\n'.join(summ) + '\n')
    print('\n'.join(lines))
    return 0


if __name__ == '__main__':
    sys.exit(main())
