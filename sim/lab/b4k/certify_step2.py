"""B4k step 2: exact-rational certification at the 7 remaining h=0.2, l=0 B4s settings, the pre-registered verdicts, and
the floating-pair parity test (research/track-b/B4k-krein-index/PREREG_STEP2.md, frozen before any step-2 computation).
Python stdlib only.  The exact-arithmetic kernels are imported, unmodified, from the step-1 file certify_inertia.py.

Usage (from the repository root; normally called by sim/lab/b4k/run_step2.sh):
  python3 -I sim/lab/b4k/certify_step2.py one   <export.txt> <dgeev.txt> <b4s_dir> <synthetic_stdout.txt> <out.json>
  python3 -I sim/lab/b4k/certify_step2.py drive <scratch_dir> <b4s_dir> <synthetic_stdout.txt> <out_dir> <t0_epoch>

  python3 -I sim/lab/b4k/certify_step2.py peval <export.txt> <lambda_hexfloat> <real|imag> <out.json>
  python3 -I sim/lab/b4k/certify_step2.py selftest

'selftest' (review r1, F1) checks that pencil_matrix rejects pencils violating the premises of Lemmas B1/B2
(K = K_UW (+) K_VV, G pattern) and cross-checks pencil_matrix + Bareiss against independent exact routes on random valid
pencils; 'drive' runs it first and skips the post-hoc bracket if it fails.

'one' certifies one setting and writes a JSON record.  'drive' runs the settings in the pre-registered order O on at most 4
concurrent worker processes under the pre-registered runtime cap (S6), then writes results.csv, checks.csv, summary.txt.
'peval' (POST HOC, non-binding; REPORT_STEP2 D2) gives the exact inertia of a real symmetric matrix congruent to the
pencil Q(z) = z^2 I + z G + K_0^fl at z = lambda (real) or z = i*lambda (imag); 'drive' queues these after all
pre-registered certifications and writes bracket.csv.
No floating-point quantity enters any certified sign; floats are printed only for readability.
"""
import json
import math
import os
import subprocess
import sys
import time
from fractions import Fraction

sys.dont_write_bytecode = True   # no __pycache__ next to the sources (python -I ignores PYTHONDONTWRITEBYTECODE)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from certify_inertia import parse_export, ldl_band, ldl_solve, inertia, read_csv_row, TAU  # noqa: E402  (unchanged step-1 code)

# ---- pre-registered constants (PREREG_STEP2.md); thresholds copied from step-1 PREREG.md §P3-P5
H = 0.2
ORDER = [(0.70, 40.0), (0.90, 40.0), (0.30, 40.0), (0.70, 60.0), (0.474, 60.0), (0.90, 60.0), (0.30, 60.0)]
CAP_S, START_CUT_S, KILL_AT_S, WORKERS = 1200.0, 1080.0, 1170.0, 4
RUN_TO_RUN = 1e-8          # S3 absolute run-to-run allowance
BG_TOL = 1e-7              # PREREG.md:42
SDIR_REL_TOL = 1e-6        # PREREG.md:44
ZC, AMB_HI, STORED_TOL = 1e-5, 1e-3, 1e-6   # PREREG.md:55-60, :64
MAG_FACTOR = 1.25          # S5(b)
IMAG_REL = 0.1             # S5(b): |WR| <= 0.1 |WI| for an IMAG pair


def tag_of(w, R):
    return 'w%03d_r%d' % (round(w * 1000), int(R))


def half_ulp_printed(s):
    """Half a unit in the last place of a stored '%.6e' string, from the exponent of the string itself."""
    mant, exp = s.strip().lower().split('e')
    if '.' not in mant or len(mant.split('.')[1]) != 6:
        raise ValueError('stored field %r is not %%.6e' % s)
    return 0.5 * 10.0 ** (int(exp) - 6)


def parse_dgeev(path):
    d = {}
    with open(path) as f:
        for line in f:
            p = line.split()
            if not p or p[0].startswith('#'):
                continue
            d[p[0]] = p[1:]
    return d


def cluster_type(z0, z1, z2):
    """Pre-registered S5(b) classification of the two smallest-modulus eigenvalues (dgeev WR, WI)."""
    a0, a1, a2 = math.hypot(*z0), math.hypot(*z1), math.hypot(*z2)
    valid = a0 <= ZC and a1 <= ZC and a2 > ZC
    if z0[1] == 0.0 and z1[1] == 0.0 and (z0[0] > 0) != (z1[0] > 0) and z0[0] != 0 and z1[0] != 0:
        t = 'REAL'
    elif z0[1] != 0.0 and z1[1] == -z0[1] and abs(z0[0]) <= IMAG_REL * abs(z0[1]) and abs(z1[0]) <= IMAG_REL * abs(z1[1]):
        t = 'IMAG'
    else:
        t = 'OTHER'
    return valid, t, math.sqrt(a0 * a1)


def certify_one(exp_path, dg_path, b4s_dir, syn_path, json_out):
    t_start = time.time()
    hdr, K, G, a = parse_export(exp_path)
    N, n = int(hdr['N']), int(hdr['n'])
    h, w, R = float(hdr['h']), float(hdr['omega']), float(hdr['r_max'])
    checks = []   # (name, value, tolerance, OK/FAIL, binding)
    fails = []

    def chk(name, cond, value='', tol='', binding=True):
        checks.append([name, value, tol, 'OK' if cond else 'FAIL', 'binding' if binding else 'secondary'])
        if binding and not cond:
            fails.append(name)
        return cond

    blk = lambda i: i // N
    # ---- structure (exact), PREREG.md:40, :45
    chk('export: K exactly symmetric, G exactly skew, K in band (C++)',
        hdr['K_asym_entries'] == '0' and hdr['G_nonskew_entries'] == '0' and hdr['K_offband_nnz'] == '0',
        'asym=%s nonskew=%s offband=%s' % (hdr['K_asym_entries'], hdr['G_nonskew_entries'], hdr['K_offband_nnz']), '0')
    blockok = chk('K_0 = K_UW (+) K_VV: no U-V or V-W entry', all(not ({blk(i), blk(j)} in ({0, 1}, {1, 2})) for (i, j) in K))
    gpat = all(((blk(i), blk(j)) in ((0, 1), (1, 0))) and (i % N == j % N) for (i, j) in G)
    gskew = all(G.get((j, i), 0) == -v for (i, j), v in G.items())
    chk('G nonzero only on (U_i,V_i),(V_i,U_i); G_VU = -G_UV exactly', gpat and gskew and len(G) == 2 * N, 'nnz=%d' % len(G), '2N')
    chk('background vector a has N entries, all > 0 (nodeless)', len(a) == N and all(a[i] > 0 for i in range(N)))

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

    def shifted(low, m, s):
        d = dict(low)
        for i in range(m):
            d[(i, i)] = d.get((i, i), 0) + s
        return d

    # ---- exact inertia, PREREG.md:46-49
    res, inert = {}, {}
    for name, low, m, bw in (('UW', lowUW, 2 * N, bwUW), ('VV', lowVV, N, bwVV)):
        for sname, s in (('-tau', -TAU), ('0', Fraction(0)), ('+tau', TAU)):
            piv, Lf = ldl_band(m, bw, shifted(low, m, s))
            key = 'K_%s%s' % (name, '' if sname == '0' else (' ' + sname + ' I'))
            if piv is None:
                res[(name, sname)] = None
                inert[key] = {'n_neg': None, 'zero_pivot_step': Lf}
                continue
            ng, ps, _ = inertia(piv)
            res[(name, sname)] = (piv, Lf, ng)
            inert[key] = {'n_neg': ng, 'n_pos': ps, 'n_zero': 0, 'min_abs_pivot': float(min(abs(d) for d in piv)),
                          'max_den_bits': max(d.denominator.bit_length() for d in piv)}
    allpiv = all(v is not None for v in res.values())
    chk('all six exact LDL^T factorizations without zero pivot', allpiv)
    # unshifted inertias depend only on the unshifted factorizations (review r1 F4); the verdict still requires all six
    # factorizations through the 'all six exact' entry of cert_names below, so verdict semantics are unchanged.
    nUW = res[('UW', '0')][2] if res[('UW', '0')] is not None else None
    nVV0 = res[('VV', '0')][2] if res[('VV', '0')] is not None else None
    if allpiv:
        chk('K_UW: n(K-tau I) = n(K) = n(K+tau I) (no eigenvalue in [-tau,tau])',
            res[('UW', '-tau')][2] == nUW == res[('UW', '+tau')][2],
            '%d/%d/%d' % (res[('UW', '-tau')][2], nUW, res[('UW', '+tau')][2]), 'equal')
        chk('K_VV: n(K_VV+tau I)=0 and n(K_VV-tau I)=1 (one eigenvalue in (-tau,tau))',
            res[('VV', '+tau')][2] == 0 and res[('VV', '-tau')][2] == 1,
            '%d/%d' % (res[('VV', '+tau')][2], res[('VV', '-tau')][2]), '0/1')
    # ---- exact-kernel target, PREREG.md:50
    av = [a[i] for i in range(N)]
    rv = []
    for i in range(N):
        s = Fraction(0)
        for j in range(max(0, i - 2), min(N, i + 3)):
            s += K.get((N + min(i, j), N + max(i, j)), 0) * av[j]
        rv.append(s)
    r2 = sum(x * x for x in rv)
    a2 = sum(x * x for x in av)
    eta = math.sqrt(float(2 * r2 / a2))
    chk('eta <= tau/2  (exact: 8|K_VV a|^2 <= tau^2 |a|^2)', 8 * r2 <= TAU * TAU * a2, '%.4e' % eta, '5e-9')
    S = None
    if allpiv:
        piv, Lf, _ = res[('UW', '0')]
        rhs = [Fraction(0)] * (2 * N)
        for i in range(N):
            rhs[2 * i] = -G[(i, N + i)] * a[i]
        x = ldl_solve(piv, Lf, rhs)
        rowmap = [dict() for _ in range(2 * N)]
        for (p, q), v in lowUW.items():
            rowmap[p][q] = v
            rowmap[q][p] = v
        resid_zero = all(sum(v * x[q] for q, v in rowmap[p].items()) == rhs[p] for p in range(2 * N))
        chk('exact solve: K_UW X1 = -G Phi holds with zero residual', resid_zero)
        S = a2 + sum(a[i] * G[(N + i, i)] * x[2 * i] for i in range(N))
        chk('S != 0 (exact)', S != 0, '%.9e' % float(S), '!=0')
    # ---- consistency with stored B4s data, PREREG_STEP2 S3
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
    cons = {}
    if row is not None:
        dQ = abs(float(hdr['bg_Q']) - float(row['bg_Q']))
        dC = abs(float(hdr['bg_C']) - float(row['bg_C']))
        chk('|bg_Q - stored| <= 1e-7', dQ <= BG_TOL, '%.3e' % dQ, '1e-7')
        chk('|bg_C - stored| <= 1e-7', dC <= BG_TOL, '%.3e' % dC, '1e-7')
        for fld, hk in (('minK', 'dsyev_minK'), ('minK3', 'dsyev_minK3')):
            d = abs(float(hdr[hk]) - float(row[fld]))
            try:
                tol = half_ulp_printed(row[fld]) + RUN_TO_RUN
            except ValueError:
                tol = -1.0
            chk('|dsyev %s - stored| <= ulp/2 + 1e-8 (S3, print resolution)' % fld, tol >= 0 and d <= tol, '%.3e' % d, '%.3e' % tol)
            chk('|dsyev %s - stored| <= 1e-8 (step-1 rule, secondary)' % fld, d <= 1e-8, '%.3e' % d, '1e-8', binding=False)
            cons[fld] = {'run': hdr[hk], 'stored': row[fld], 'delta': d, 'tol': tol}
        cons['bg_Q'] = {'run': hdr['bg_Q'], 'stored': row['bg_Q'], 'delta': dQ}
        cons['bg_C'] = {'run': hdr['bg_C'], 'stored': row['bg_C'], 'delta': dC}
        cons['minK2'] = {'run': hdr['dsyev_minK2'], 'stored': row['minK2']}
    sdir_rel = None
    if S is not None and sdir_stored is not None:
        sdir_rel = abs(8 * math.pi * h * float(S) - sdir_stored) / abs(sdir_stored)
        chk('|8 pi h S - S_dir(stored)|/|S_dir| <= 1e-6', sdir_rel <= SDIR_REL_TOL, '%.3e' % sdir_rel, '1e-6')
    syn = open(syn_path).read()
    chk('synthetic control batch A (pre-registered) PASS', 'SYNTHETIC batch A(preregistered,binding) result: PASS' in syn)
    # ---- prediction and verdict, PREREG.md:51, :53-61 (logic identical to step 1)
    cert_names = ('K_0 = K_UW', 'G nonzero only', 'export: K exactly', 'all six exact', 'K_UW: n(K-tau', 'K_VV: n(K_VV+tau',
                  'eta <= tau/2', 'exact solve', 'S != 0')
    cert_ok = nUW is not None and S is not None and not any(f.startswith(cert_names) for f in fails)
    Pcert = (nUW - (1 if S < 0 else 0)) if cert_ok else None
    P = Pcert if not fails else None
    verdict, stored = 'UNCERTIFIED', {}
    if row is not None:
        maxre, z1, z2, z3 = float(row['max_re']), float(row['zero1_abs']), float(row['zero2_abs']), float(row['third_abs'])
        tops = []
        with open(b4s_dir + '/top_eigenvalues.csv') as f:
            f.readline()
            for line in f:
                p = line.strip().split(',')
                if abs(float(p[0]) - w) < 1e-9 and p[1] == '0' and abs(float(p[2]) - h) < 1e-9 and abs(float(p[3]) - R) < 1e-9:
                    tops.append((p[4], float(p[5]), float(p[6])))
        outside = [t for t in tops if math.hypot(t[1], t[2]) > ZC]
        max_out = max([t[1] for t in outside] + [maxre if z1 > ZC else -1e300])
        cluster_ok = z1 <= ZC and z2 <= ZC and z3 > ZC
        consistent0 = cluster_ok and maxre <= STORED_TOL
        stored = {'max_re': maxre, 'im_at_max_re': float(row['im_at_max_re']), 'zero1_abs': z1, 'zero2_abs': z2, 'third_abs': z3,
                  'max_re_outside_cluster': max_out, 'n_top_rows': len(tops), 'cluster_mult2': cluster_ok, 'consistent_with_0': consistent0,
                  'n_neg_K': row['n_neg_K']}
        if P is not None:
            contradict_cluster = z2 > AMB_HI or z3 <= ZC
            if P == 0 and consistent0:
                verdict = 'INDEX-ZERO-PROVEN'
            elif (P == 0 and max_out >= AMB_HI) or (P % 2 == 1 and consistent0) or contradict_cluster:
                verdict = 'INDEX-MISMATCH'
    # ---- floating-pair test, PREREG_STEP2 S5
    fp = {}
    dg = parse_dgeev(dg_path)
    # K_0^fl = K_UW (+) K_VV (exact block check above) is nonsingular iff both unshifted LDL^T have no zero pivot
    nonsing = blockok and nUW is not None and nVV0 is not None
    nfl = (nUW + nVV0) if nonsing else None
    mu1 = sum(av[i] * rv[i] for i in range(N)) / a2
    fp['n_K0fl'] = nfl
    fp['K0fl_nonsingular_certified'] = nonsing
    fp['mu1'] = float(mu1)
    fp['mu1_sign'] = (mu1 > 0) - (mu1 < 0)
    if S is not None and mu1 != 0:
        lam2 = -mu1 * a2 / S
        fp['pred_type'] = 'REAL' if lam2 > 0 else 'IMAG'
        fp['pred_mag'] = math.sqrt(abs(float(lam2)))
    else:
        fp['pred_type'], fp['pred_mag'] = 'UNDEFINED', None
    for tg in ('A', 'AT'):
        zs = [(float(dg['%s_z%d' % (tg, k)][0]), float(dg['%s_z%d' % (tg, k)][1])) for k in range(4)]
        valid, typ, mag = cluster_type(zs[0], zs[1], zs[2])
        fp[tg] = {'z': zs, 'cluster_valid': valid, 'type': typ, 'mag': mag, 'n_posreal': int(dg['%s_n_posreal' % tg][0]),
                  'posreal_list': [float(v) for v in dg['%s_posreal_list' % tg]], 'max_re': float(dg['%s_max_re' % tg][0]),
                  'im_at_max_re': float(dg['%s_im_at_max_re' % tg][0]), 'eps_normA': float(dg['%s_eps_normA' % tg][0]),
                  'dgeev_s': float(dg['%s_dgeev_s' % tg][0])}
    npr = fp['A']['n_posreal']
    if not nonsing:
        fp['rule_a'] = 'NOT-APPLICABLE'
        fp['rule_a_prime'] = 'NOT-APPLICABLE'
    else:
        fp['rule_a'] = ('PASS' if npr >= 1 else 'FAIL') if nfl % 2 == 1 else 'N/A'
        fp['rule_a_prime'] = 'CONSISTENT' if (npr % 2) == (nfl % 2) else 'FAIL(a\')'
    A = fp['A']
    if not A['cluster_valid']:
        rb = 'INVALID-CLUSTER'
    elif fp['pred_type'] == 'UNDEFINED':
        rb = 'UNDEFINED'
    elif A['type'] != fp['pred_type']:
        rb = 'TYPE-DISAGREE'
    else:
        ratio = A['mag'] / fp['pred_mag']
        rb = 'AGREE' if (1 / MAG_FACTOR <= ratio <= MAG_FACTOR) else 'MAG-DISAGREE'
    fp['mag_ratio_obs_over_pred'] = (A['mag'] / fp['pred_mag']) if fp['pred_mag'] else None
    fp['rule_b'] = rb
    fp['rule_b_status'] = 'non-binding' if (nfl is not None and nfl % 2 == 0) else 'info-only (n odd or uncertified)'
    if stored:
        st_type = ('REAL' if (stored['im_at_max_re'] == 0 and stored['max_re'] >= 0.5 * stored['zero1_abs'])
                   else 'IMAG' if stored['max_re'] <= 1e-3 * stored['zero1_abs'] else 'OTHER')
    else:
        st_type = 'MISSING'
    fp['stored_type'] = st_type
    parity_type = None if nfl is None else ('REAL' if nfl % 2 == 1 else fp['pred_type'])
    fp['expected_type'] = parity_type
    fp['rule_c_stored_vs_expected'] = 'AGREE' if st_type == parity_type else 'DISAGREE'
    fp['rule_c_stored_vs_this_dgeev'] = 'AGREE' if st_type == A['type'] else 'DISAGREE'
    fp['AT_vs_A_type'] = 'SAME' if fp['AT']['type'] == A['type'] else 'DIFFERENT (rounding-sensitive)'
    # floating-pair rows for checks.csv (own roles; they never enter `fails` or the verdict)
    checks.append(["floating-pair rule (a): n(K0fl) odd & nonsingular => dgeev(A) has >=1 eigenvalue with WI==0, WR>0",
                   'n(K0fl)=%s nonsingular=%s n_posreal=%d' % (nfl, nonsing, npr), '>=1 if n odd', fp['rule_a'], 'floating-pair-binding'])
    checks.append(["floating-pair rule (a'): parity of #(WI==0, WR>0) in dgeev(A) = parity of n(K0fl)",
                   'n_posreal=%d n(K0fl)=%s' % (npr, nfl), 'equal parity', fp['rule_a_prime'], 'floating-pair-secondary'])
    checks.append(['floating-pair rule (b): first-order type and magnitude (factor 1.25)',
                   'pred %s %.4e / obs %s %.4e' % (fp['pred_type'], fp['pred_mag'] or 0, A['type'], A['mag']), 'type equal, ratio in [0.8,1.25]',
                   rb, 'floating-pair-nonbinding'])
    checks.append(['floating-pair rule (c): stored split type vs expected', 'stored %s expected %s' % (st_type, parity_type), 'equal',
                   fp['rule_c_stored_vs_expected'], 'floating-pair-secondary'])
    rec = {'omega': w, 'h': h, 'r_max': R, 'N': N, 'n': n, 'tag': tag_of(w, R), 'status': 'RUN',
           'inertia': inert, 'n_UW': nUW, 'n_VV_unprojected': nVV0, 'eta': eta, 'abs_KVV_a': math.sqrt(float(r2)), 'abs_a': math.sqrt(float(a2)),
           'S_sign': None if S is None else (1 if S > 0 else -1), 'S': None if S is None else float(S),
           'S_exact_num_bits': None if S is None else S.numerator.bit_length(), 'S_exact_den_bits': None if S is None else S.denominator.bit_length(),
           'eightpihS': None if S is None else 8 * math.pi * h * float(S), 'S_dir_stored': sdir_stored, 'S_dir_rel': sdir_rel,
           'P_certified': Pcert, 'consistency': cons, 'stored': stored, 'checks': checks, 'failed_binding_checks': fails,
           'verdict': verdict, 'floating_pair': fp, 'cert_seconds': time.time() - t_start}
    with open(json_out, 'w') as f:
        json.dump(rec, f, indent=1)
    print('CERTIFIED %s verdict=%s P=%s n(K0fl)=%s rule_a=%s rule_b=%s seconds=%.1f' % (
        rec['tag'], verdict, Pcert, nfl, fp['rule_a'], rb, rec['cert_seconds']))
    return 0


# ---------------------------------------------------------------------------------------------------------------------
# POST HOC, NON-BINDING supplementary stage (REPORT_STEP2.md, Deviation D2).  Not in PREREG_STEP2.md; it changes no
# verdict, threshold or rule.  Exact bracket of the zero-cluster eigenvalue of the exported FLOATING pair (K_0^fl, G).
BRACKET = 1.01      # fixed before the first bracket evaluation; no retries with other factors
LAM_BITS = 12       # bracket end points are rounded OUTWARD to dyadics with 12 significant bits (smaller exact integers)


def bareiss_band_inertia(m, bw, lower):
    """Exact inertia of a symmetric banded matrix by fraction-free (Bareiss) elimination without pivoting.
    lower: dict (p, q) -> Fraction, p >= q, p - q <= bw.  All entries are scaled by one positive common denominator.
    The k-th pivot is the leading principal minor D_{k+1} (exact integer); the LDL^T pivots are D_{k+1}/D_k, so
    n_neg = number of sign changes in 1, D_1, ..., D_m (Sylvester / Jacobi).  Rows entering the active band window are
    initialised lazily as a_ij * D_k, which is exact because such a row has no entry in columns < k.
    Returns (n_neg, n_pos) or None if some leading minor is 0 (not certified)."""
    for (p, q) in lower:
        if not (0 <= q <= p < m and p - q <= bw):
            raise ValueError('bareiss_band_inertia: entry (%d,%d) outside the lower band of width %d' % (p, q, bw))
    den = 1
    for v in lower.values():
        den = den * v.denominator // math.gcd(den, v.denominator)
    orig = {(p, q): v.numerator * (den // v.denominator) for (p, q), v in lower.items()}
    W = {}
    for i in range(min(m, bw + 1)):
        for j in range(max(0, i - bw), i + 1):
            W[(i, j)] = orig.get((i, j), 0)
    prev, neg, last_sign = 1, 0, 1
    for k in range(m):
        p = W.pop((k, k))
        if p == 0:
            return None
        s = 1 if p > 0 else -1
        if s != last_sign:
            neg += 1
        last_sign = s
        hi = min(m - 1, k + bw)
        col = {i: W.pop((i, k), 0) for i in range(k + 1, hi + 1)}
        for i in range(k + 1, hi + 1):
            aik = col[i]
            for j in range(k + 1, i + 1):
                W[(i, j)] = (p * W[(i, j)] - aik * col[j]) // prev
        i = k + bw + 1
        if i < m:
            for j in range(k + 1, i + 1):
                W[(i, j)] = orig.get((i, j), 0) * p
        prev = p
    return neg, m - neg


def check_pencil_premises(hdr, K, G):
    """Fail closed unless the premises of Lemmas B1/B2 (REPORT_STEP2 section 5) hold EXACTLY (review r1, finding F1):
    (S)   K exactly symmetric, stored as its upper triangle (the export format; C++ header K_asym_entries == 0);
    (D)   K = K_UW (+) K_VV, i.e. K_UV = 0 and K_VW = 0 (no entry coupling block V to block U or W);
    (Gp)  G nonzero exactly at (U_i,V_i) and (V_i,U_i), i = 0..N-1, with G_{V_i U_i} = -G_{U_i V_i} (exact skew);
    (Bw)  every K entry within the interleaved bandwidth 6 assumed by bareiss_band_inertia.
    Without (D), J Q(lam) is not symmetric and D^* Q(i mu) D is not real, so neither lemma holds."""
    N = int(hdr['N'])
    blk = lambda g: g // N
    pos = lambda g: 3 * (g % N) + g // N
    if hdr.get('K_asym_entries') != '0':
        raise ValueError('pencil premise (S) violated: export header reports K asymmetric entries')
    for (i, j) in K:
        if not (0 <= i <= j < 3 * N):
            raise ValueError('pencil premise (S) violated: K entry (%d,%d) is not in upper-triangular storage' % (i, j))
        if {blk(i), blk(j)} in ({0, 1}, {1, 2}):
            raise ValueError('pencil premise (D) violated: K_UV or K_VW entry at (%d,%d); K is not K_UW (+) K_VV' % (i, j))
        if abs(pos(i) - pos(j)) > 6:
            raise ValueError('pencil premise (Bw) violated: K entry (%d,%d) outside interleaved bandwidth 6' % (i, j))
    want = set()
    for i in range(N):
        want.add((i, N + i))
        want.add((N + i, i))
    if set(G) != want:
        raise ValueError('pencil premise (Gp) violated: G support differs from {(U_i,V_i),(V_i,U_i)}')
    for i in range(N):
        if G[(N + i, i)] != -G[(i, N + i)]:
            raise ValueError('pencil premise (Gp) violated: G_VU != -G_UV at i=%d' % i)


def pencil_matrix(hdr, K, G, lam, imaginary):
    """Real symmetric matrix congruent to the quadratic pencil Q(z) = z^2 I + z G + K_0^fl (lower band, interleaved).
    PREMISES (checked exactly by check_pencil_premises; ValueError otherwise): K exactly symmetric with K = K_UW (+) K_VV
    (K_UV = K_VW = 0); G nonzero only on (U_i,V_i),(V_i,U_i) with G_VU = -G_UV.
    real z = lam:        J Q(lam), J = diag(I_U, -I_V, I_W), is then symmetric; det Q(lam) = (-1)^N det(J Q(lam)), so
                         sign det Q(lam) = (-1)^(N + n_neg(J Q)).
    imaginary z = i lam: Q(i lam) = K - lam^2 I + i lam G is Hermitian; with the unitary D = diag(I_U, i I_V, I_W),
                         D^* Q D = K - lam^2 I + M, M_{U_i V_i} = M_{V_i U_i} = -lam G_{U_i V_i}: real symmetric, same inertia.
    Order (U_i, V_i, W_i) -> (3i, 3i+1, 3i+2); bandwidth 6."""
    check_pencil_premises(hdr, K, G)
    if not isinstance(lam, Fraction):
        raise ValueError('pencil_matrix: lam must be an exact Fraction')
    N = int(hdr['N'])
    pos = lambda g: 3 * (g % N) + g // N
    low = {}
    l2 = lam * lam
    for (i, j), v in K.items():
        p, q = pos(i), pos(j)
        if p < q:
            p, q = q, p
        sgn = -1 if (not imaginary and i // N == 1 and j // N == 1) else 1
        low[(p, q)] = low.get((p, q), 0) + sgn * v
    for i in range(3 * N):
        g = (i % 3) * N + i // 3
        low[(i, i)] = low.get((i, i), 0) + (-l2 if (imaginary or g // N == 1) else l2)
    for i in range(N):
        gu = G[(i, N + i)]
        low[(3 * i + 1, 3 * i)] = (-lam * gu) if imaginary else (lam * gu)
    return low


def _dense_det_sign(M):
    """Exact sign of det M (list of lists of Fraction) by Gaussian elimination with row pivoting."""
    A = [row[:] for row in M]
    n, sgn = len(A), 1
    for k in range(n):
        piv = next((r for r in range(k, n) if A[r][k] != 0), None)
        if piv is None:
            return 0
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            sgn = -sgn
        if A[k][k] < 0:
            sgn = -sgn
        for r in range(k + 1, n):
            f = A[r][k] / A[k][k]
            if f:
                for c in range(k, n):
                    A[r][c] -= f * A[k][c]
    return sgn


def pencil_selftest(seed=20261208, trials=60):
    """Tooling control for the post-hoc bracket (review r1, F1).  Deterministic; Python stdlib only.
    (i)  Premise violations must be rejected: the reviewer's two N=1 counterexamples (K_UV != 0), a K_VW != 0 case and a
         G_VU != -G_UV case.  (ii) On random VALID pencils (K = K_UW (+) K_VV, N = 2, 3) the pencil_matrix + Bareiss route
         must agree with independent routes: real z -> exact sign of det Q(lam) by dense elimination of Q itself;
         imaginary z -> n_neg of the Hermitian Q(i mu) = A + iB via its realification [[A, -B], [B, A]] (each eigenvalue
         doubled), factored by the step-1 Fraction LDL^T.  Returns (ok, list of summary lines)."""
    import random
    rng = random.Random(seed)
    lines, ok = [], True
    viol = []
    hdr1 = {'N': '1', 'K_asym_entries': '0'}
    G1 = {(0, 1): Fraction(1), (1, 0): Fraction(-1)}
    viol.append(('reviewer r1 counterexample 1 (K_UV=3, real lam=1)', hdr1,
                 {(0, 0): Fraction(1), (0, 1): Fraction(3), (1, 1): Fraction(1), (2, 2): Fraction(1)}, G1, False))
    viol.append(('reviewer r1 counterexample 2 (K_UV=3, imag mu=1)', hdr1,
                 {(0, 0): Fraction(3), (0, 1): Fraction(3), (1, 1): Fraction(3), (2, 2): Fraction(3)}, G1, True))
    viol.append(('K_VW != 0', hdr1, {(0, 0): Fraction(1), (1, 1): Fraction(1), (1, 2): Fraction(1, 2), (2, 2): Fraction(1)}, G1, False))
    viol.append(('G_VU != -G_UV', hdr1, {(0, 0): Fraction(1), (1, 1): Fraction(1), (2, 2): Fraction(1)},
                 {(0, 1): Fraction(1), (1, 0): Fraction(1)}, False))
    rej = 0
    for name, hd, Kx, Gx, im in viol:
        try:
            pencil_matrix(hd, Kx, Gx, Fraction(1), im)
        except ValueError:
            rej += 1
        else:
            lines.append('  PENCIL SELF-TEST FAIL: premise violation not rejected: ' + name)
    ok = ok and rej == len(viol)
    lines.append('PENCIL SELF-TEST (tooling control, review r1 F1): premise violations rejected %d/%d' % (rej, len(viol)))
    rnd = lambda: Fraction(rng.randint(-9, 9), rng.randint(1, 4))
    agree = {'real': 0, 'imag': 0}
    tested = {'real': 0, 'imag': 0}
    seen_sign, seen_n = set(), set()
    for t in range(trials):
        N = 2 + t % 2
        m = 3 * N
        K = {}
        for i in range(m):
            for j in range(i, m):
                bi, bj = i // N, j // N
                if {bi, bj} in ({0, 1}, {1, 2}):
                    continue
                if abs(3 * (i % N) + bi - 3 * (j % N) - bj) > 6:
                    continue
                v = rnd() + (Fraction(4) if i == j else 0)
                if v != 0:
                    K[(i, j)] = v
        G = {}
        for i in range(N):
            g = rnd() or Fraction(1)
            G[(i, N + i)] = g
            G[(N + i, i)] = -g
        hd = {'N': str(N), 'K_asym_entries': '0'}
        Kf = [[Fraction(0)] * m for _ in range(m)]
        for (i, j), v in K.items():
            Kf[i][j] = v
            Kf[j][i] = v
        Gf = [[Fraction(0)] * m for _ in range(m)]
        for (i, j), v in G.items():
            Gf[i][j] = v
        lam = Fraction(rng.randint(1, 40), 10)
        imag = t % 4 >= 2
        r = bareiss_band_inertia(m, 6, pencil_matrix(hd, K, G, lam, imag))
        if r is None:
            continue
        if not imag:
            Q = [[lam * lam * (i == j) + lam * Gf[i][j] + Kf[i][j] for j in range(m)] for i in range(m)]
            sd = _dense_det_sign(Q)
            if sd == 0:
                continue
            tested['real'] += 1
            seen_sign.add(sd)
            agree['real'] += int(sd == (-1) ** ((N + r[0]) % 2))
        else:
            # Q(i mu) = A + iB with A = K - mu^2 I (symmetric), B = mu G (skew); realification R = [[A, -B], [B, A]]
            low = {}
            for i in range(m):
                for j in range(i + 1):
                    a = Kf[i][j] - (lam * lam if i == j else 0)
                    b = lam * Gf[i][j]
                    for (p, q, v) in ((i, j, a), (m + i, m + j, a), (m + i, j, b), (m + j, i, -b)):
                        if v != 0:
                            pp, qq = max(p, q), min(p, q)
                            low[(pp, qq)] = v
            piv, _ = ldl_band(2 * m, 2 * m - 1, low)
            if piv is None:
                continue
            nr, _, _ = inertia(piv)
            tested['imag'] += 1
            seen_n.add(r[0])
            agree['imag'] += int(nr == 2 * r[0])
    ok = ok and agree == tested and tested['real'] >= 10 and tested['imag'] >= 10 and len(seen_sign) == 2 and len(seen_n) >= 2
    lines.append('PENCIL SELF-TEST random valid pencils (seed %d): real sign det Q agree %d/%d (signs seen %s); imaginary n(Q(i mu)) '
                 'agree %d/%d (n values seen %s) -> %s' % (seed, agree['real'], tested['real'], sorted(seen_sign), agree['imag'],
                                                            tested['imag'], sorted(seen_n), 'PASS' if ok else 'FAIL'))
    return ok, lines


def dyadic_out(x, up):
    m, e = math.frexp(x)
    s = (math.ceil if up else math.floor)(m * 2 ** LAM_BITS)
    return math.ldexp(s, e - LAM_BITS)


def peval(exp_path, lam_hex, kind, out_json):
    t_start = time.time()
    hdr, K, G, _ = parse_export(exp_path)
    N = int(hdr['N'])
    lam = Fraction(float.fromhex(lam_hex))
    r = bareiss_band_inertia(3 * N, 6, pencil_matrix(hdr, K, G, lam, kind == 'imag'))
    out = {'lam': float(lam), 'lam_hex': lam_hex, 'kind': kind, 'N': N, 'n_neg': None if r is None else r[0],
           'sign_detQ': (None if r is None else (-1) ** ((N + r[0]) % 2)) if kind == 'real' else None, 'seconds': time.time() - t_start}
    with open(out_json, 'w') as f:
        json.dump(out, f)
    print('PEVAL %s kind=%s lam=%.6e n_neg=%s seconds=%.1f' % (exp_path, kind, float(lam), out['n_neg'], out['seconds']))
    return 0


def bracket_jobs(rec):
    """Jobs for one certified setting: (name, lam, kind).  real (n(K0fl) odd): zero control (N=199 only), lo, hi.
    imaginary (n even): lo, hi."""
    fp = rec['floating_pair']
    if fp.get('n_K0fl') is None or not fp.get('pred_mag'):
        return []
    real = fp['n_K0fl'] % 2 == 1
    kind = 'real' if real else 'imag'
    jobs = [('lo', dyadic_out(fp['pred_mag'] / BRACKET, False), kind), ('hi', dyadic_out(fp['pred_mag'] * BRACKET, True), kind)]
    if real and rec['N'] == 199:
        jobs = [('zero_control', 0.0, 'real')] + jobs
    return jobs


def bracket_summary(rec, ev):
    fp = rec['floating_pair']
    nfl, mpred, mobs, N = fp['n_K0fl'], fp['pred_mag'], fp['A']['mag'], rec['N']
    out = {'tag': rec['tag'], 'omega': rec['omega'], 'r_max': rec['r_max'], 'N': N, 'n_K0fl': nfl, 'pred_mag': mpred, 'dgeev_mag': mobs,
           'kind': 'real' if nfl % 2 == 1 else 'imaginary', 'evals': ev}
    lo, hi = ev.get('lo', {}), ev.get('hi', {})
    out['lam_lo'], out['lam_hi'] = lo.get('lam'), hi.get('lam')
    if out['kind'] == 'real':
        zc = ev.get('zero_control')
        if zc is not None:
            exp_neg = rec['n_UW'] + (N - rec['n_VV_unprojected'])   # J Q(0) = K_UW (+) (-K_VV): cross-check vs the Fraction LDL inertias
            out['zero_control'] = 'OK' if (zc.get('n_neg') == exp_neg and zc.get('sign_detQ') == (-1) ** nfl) else 'FAIL'
        else:
            out['zero_control'] = 'not run (N=299)'
        # Corollary T0 with n(K_0^fl) = 1 and K_0^fl nonsingular: k_r + 2k_c + 2k_i^- = 1, so k_r = 1: exactly one positive real
        # eigenvalue lambda*, algebraically simple; det Q(lam) has the sign of det K_0^fl (< 0) on (0, lambda*) and is > 0 beyond.
        ok = nfl == 1 and fp['K0fl_nonsingular_certified'] and lo.get('sign_detQ') == -1 and hi.get('sign_detQ') == 1
        out['certified'] = bool(ok)
        out['dgeev_outside'] = bool(ok and not (out['lam_lo'] <= mobs <= out['lam_hi']))
        out['statement'] = ('unique positive real eigenvalue in [%.6e, %.6e]; dgeev(A) |lambda| = %.6e is %s' % (
            out['lam_lo'], out['lam_hi'], mobs, 'OUTSIDE (dgeev magnitude off by factor %.3f)' % (mobs / mpred) if out['dgeev_outside'] else 'inside')
            if ok else 'NOT certified (lo/hi signs %s/%s)' % (lo.get('sign_detQ'), hi.get('sign_detQ')))
    else:
        a, b = lo.get('n_neg'), hi.get('n_neg')
        ok = a is not None and b is not None and a != b
        out['certified'] = bool(ok)
        out['net_inertia_change'] = None if (a is None or b is None) else b - a
        out['dgeev_outside'] = None
        out['statement'] = ('inertia of Q(i mu) changes by %+d between mu = %.6e and %.6e: some eigenvalue i mu* lies in between '
                            '(net -1 is the sign of a negative-Krein crossing); dgeev(A) |lambda| = %.6e (%s the interval; uniqueness not certified)' % (
                                b - a, out['lam_lo'], out['lam_hi'], mobs, 'inside' if out['lam_lo'] <= mobs <= out['lam_hi'] else 'outside')
                            if ok else 'NOT certified (n_neg lo/hi %s/%s)' % (a, b))
    return out


def notrun(w, R, reason):
    return {'omega': w, 'h': H, 'r_max': R, 'N': int(round(R / H)) - 1, 'tag': tag_of(w, R), 'status': 'NOT RUN (operational): ' + reason,
            'verdict': 'UNCERTIFIED', 'checks': [], 'failed_binding_checks': ['NOT RUN (operational): ' + reason], 'floating_pair': {}}


def drive(scratch, b4s_dir, syn, outdir, t0):
    """FIFO job queue on <= WORKERS processes.  All pre-registered certifications are queued first, in order O; post-hoc
    bracket evaluations of a setting are appended when its certification finishes, so they never delay the start of a
    pre-registered certification.  Stop rule (S6) applies to every job."""
    here = os.path.abspath(__file__)
    st_ok, st_lines = pencil_selftest()   # tooling control for the post-hoc bracket only (review r1 F1); < 1 s
    print('\n'.join(st_lines), flush=True)
    queue = [('cert', (w, R), None) for (w, R) in ORDER]
    running, recs, pev = [], {}, {}
    while queue or running:
        el = time.time() - t0
        if el >= KILL_AT_S:
            for (job, p, log) in running:
                p.terminate()
                p.wait()
                log.close()
                if job[0] == 'cert':
                    recs[job[1]] = notrun(job[1][0], job[1][1], 'terminated at the runtime cap (elapsed %.0f s)' % el)
                else:
                    pev.setdefault(job[1], {})[job[2][0]] = {'n_neg': None, 'note': 'terminated at the runtime cap'}
            running = []
        while queue and len(running) < WORKERS:
            job = queue.pop(0)
            kind, (w, R), extra = job
            tg = tag_of(w, R)
            exp = os.path.join(scratch, 'k0_export_%s.txt' % tg)
            if time.time() - t0 >= START_CUT_S:
                if kind == 'cert':
                    recs[(w, R)] = notrun(w, R, 'not started: elapsed >= %.0f s' % START_CUT_S)
                else:
                    pev.setdefault((w, R), {})[extra[0]] = {'n_neg': None, 'note': 'not started: elapsed >= %.0f s' % START_CUT_S}
                continue
            if kind == 'cert':
                dgf = os.path.join(scratch, 'dgeev_%s.txt' % tg)
                if os.path.exists(os.path.join(scratch, tg + '.opfail')) or not (os.path.exists(exp) and os.path.exists(dgf)):
                    recs[(w, R)] = notrun(w, R, 'export or dgeev step failed')
                    continue
                log = open(os.path.join(scratch, 'certify_%s.log' % tg), 'w')
                cmd = [sys.executable, '-I', here, 'one', exp, dgf, b4s_dir, syn, os.path.join(scratch, 'cert_%s.json' % tg)]
            else:
                name, lam, pk = extra
                log = open(os.path.join(scratch, 'bracket_%s_%s.log' % (tg, name)), 'w')
                cmd = [sys.executable, '-I', here, 'peval', exp, float.hex(lam), pk, os.path.join(scratch, 'bracket_%s_%s.json' % (tg, name))]
            running.append((job, subprocess.Popen(cmd, stdout=log, stderr=subprocess.STDOUT), log))
        still = []
        for (job, p, log) in running:
            if p.poll() is None:
                still.append((job, p, log))
                continue
            log.close()
            kind, (w, R), extra = job
            tg = tag_of(w, R)
            if kind == 'cert':
                js = os.path.join(scratch, 'cert_%s.json' % tg)
                if p.returncode == 0 and os.path.exists(js):
                    with open(js) as f:
                        recs[(w, R)] = json.load(f)
                    print('done %s after %.0f s elapsed: %s' % (tg, time.time() - t0, recs[(w, R)]['verdict']), flush=True)
                    for bj in (bracket_jobs(recs[(w, R)]) if st_ok else []):
                        queue.append(('bracket', (w, R), bj))
                else:
                    recs[(w, R)] = notrun(w, R, 'certification process exited with code %s' % p.returncode)
            else:
                js = os.path.join(scratch, 'bracket_%s_%s.json' % (tg, extra[0]))
                if p.returncode == 0 and os.path.exists(js):
                    with open(js) as f:
                        pev.setdefault((w, R), {})[extra[0]] = json.load(f)
                else:
                    pev.setdefault((w, R), {})[extra[0]] = {'n_neg': None, 'note': 'exit code %s' % p.returncode}
                print('done bracket %s %s after %.0f s elapsed' % (tg, extra[0], time.time() - t0), flush=True)
        running = still
        time.sleep(0.5)
    brs = [bracket_summary(recs[k], pev[k]) for k in ORDER if recs[k]['status'] == 'RUN' and k in pev]
    write_outputs([recs[k] for k in ORDER], scratch, outdir, time.time() - t0, brs, st_lines)
    return 0


def write_outputs(recs, scratch, outdir, elapsed, brs=(), selftest_lines=()):
    os.makedirs(outdir, exist_ok=True)
    cols = ['omega', 'r_max', 'h', 'N', 'status', 'verdict', 'P_certified', 'n_UW', 'nUW_minus_tau', 'nUW_plus_tau', 'nVV_minus_tau', 'nVV_unprojected',
            'nVV_plus_tau', 'n_K0fl', 'K0fl_nonsingular', 'eta', 'S_sign', 'S', 'eightpihS', 'S_dir_stored', 'S_dir_rel',
            'bgQ_delta', 'bgC_delta', 'minK_run', 'minK_stored', 'minK_delta', 'minK_tol', 'minK3_run', 'minK3_stored', 'minK3_delta', 'minK3_tol',
            'minK2_run', 'minK2_stored', 'step1rule_minK_ok', 'step1rule_minK3_ok', 'stored_consistent_with_0', 'stored_max_re',
            'mu1', 'pred_type', 'pred_mag', 'dgeev_A_z0_re', 'dgeev_A_z0_im', 'dgeev_A_z1_re', 'dgeev_A_z1_im', 'dgeev_A_third_abs', 'obs_type_A', 'obs_mag_A',
            'mag_ratio', 'n_posreal_A', 'max_re_A', 'obs_type_AT', 'n_posreal_AT', 'rule_a', 'rule_a_prime', 'rule_b', 'stored_type', 'rule_c_stored_vs_expected',
            'rule_c_stored_vs_this_dgeev', 'AT_vs_A', 'failed_binding_checks', 'cert_seconds']
    lines = [','.join(cols)]
    chk_lines = ['omega,r_max,check,value,tolerance,result,role']
    for r in recs:
        fp = r.get('floating_pair', {})
        inr = r.get('inertia', {})
        g = lambda k: (inr.get(k) or {}).get('n_neg')
        c = r.get('consistency', {})
        sec = {x[0]: x[3] for x in r.get('checks', []) if x[4] == 'secondary'}
        A, AT = fp.get('A', {}), fp.get('AT', {})
        z = A.get('z', [[None, None]] * 4)
        vals = [r['omega'], r['r_max'], r['h'], r['N'], r['status'], r['verdict'], r.get('P_certified'), r.get('n_UW'), g('K_UW -tau I'), g('K_UW +tau I'),
                g('K_VV -tau I'), r.get('n_VV_unprojected'), g('K_VV +tau I'), fp.get('n_K0fl'), fp.get('K0fl_nonsingular_certified'),
                '%.4e' % r['eta'] if 'eta' in r else '', r.get('S_sign'), '%.12e' % r['S'] if r.get('S') is not None else '',
                '%.6f' % r['eightpihS'] if r.get('eightpihS') is not None else '', r.get('S_dir_stored'),
                '%.3e' % r['S_dir_rel'] if r.get('S_dir_rel') is not None else '',
                '%.3e' % c['bg_Q']['delta'] if 'bg_Q' in c else '', '%.3e' % c['bg_C']['delta'] if 'bg_C' in c else '']
        for fld in ('minK', 'minK3'):
            d = c.get(fld)
            vals += [d['run'], d['stored'], '%.3e' % d['delta'], '%.3e' % d['tol']] if d else ['', '', '', '']
        vals += [c.get('minK2', {}).get('run', ''), c.get('minK2', {}).get('stored', ''),
                 sec.get('|dsyev minK - stored| <= 1e-8 (step-1 rule, secondary)', ''), sec.get('|dsyev minK3 - stored| <= 1e-8 (step-1 rule, secondary)', ''),
                 r.get('stored', {}).get('consistent_with_0', ''), r.get('stored', {}).get('max_re', ''),
                 '%.6e' % fp['mu1'] if 'mu1' in fp else '', fp.get('pred_type', ''), '%.6e' % fp['pred_mag'] if fp.get('pred_mag') else '',
                 '%.10e' % z[0][0] if z[0][0] is not None else '', '%.10e' % z[0][1] if z[0][1] is not None else '',
                 '%.10e' % z[1][0] if z[1][0] is not None else '', '%.10e' % z[1][1] if z[1][1] is not None else '',
                 '%.6e' % math.hypot(*z[2]) if z[2][0] is not None else '', A.get('type', ''), '%.6e' % A['mag'] if 'mag' in A else '',
                 '%.4f' % fp['mag_ratio_obs_over_pred'] if fp.get('mag_ratio_obs_over_pred') else '', A.get('n_posreal', ''),
                 '%.6e' % A['max_re'] if 'max_re' in A else '', AT.get('type', ''), AT.get('n_posreal', ''),
                 fp.get('rule_a', 'NOT RUN'), fp.get('rule_a_prime', 'NOT RUN'), fp.get('rule_b', 'NOT RUN'), fp.get('stored_type', ''),
                 fp.get('rule_c_stored_vs_expected', ''), fp.get('rule_c_stored_vs_this_dgeev', ''), fp.get('AT_vs_A_type', ''),
                 '; '.join(r.get('failed_binding_checks', [])) or 'none', '%.1f' % r['cert_seconds'] if 'cert_seconds' in r else '']
        lines.append(','.join('"%s"' % v if isinstance(v, str) and (',' in v or ';' in v) else ('' if v is None else str(v)) for v in vals))
        for x in r.get('checks', []):
            chk_lines.append('%s,%s,"%s","%s","%s",%s,%s' % (r['omega'], r['r_max'], x[0], x[1], x[2], x[3], x[4]))
        if r['status'] != 'RUN':
            chk_lines.append('%s,%s,"%s","","",FAIL,binding' % (r['omega'], r['r_max'], r['status']))
    with open(os.path.join(outdir, 'results.csv'), 'w') as f:
        f.write('\n'.join(lines) + '\n')
    with open(os.path.join(outdir, 'checks.csv'), 'w') as f:
        f.write('\n'.join(chk_lines) + '\n')
    # ---- summary
    S = ['B4k step 2 (PREREG_STEP2.md): 7 settings, l=0, h=0.2, execution order O; per-setting verdicts are pre-registered and binding',
         'step-1 setting (0.474,0.2,40): NOT re-adjudicated; its binding step-1 verdict remains UNCERTIFIED']
    for r in recs:
        fp = r.get('floating_pair', {})
        if r['status'] != 'RUN':
            S.append('SETTING omega=%.3f r_max=%.0f N=%d: %s -> VERDICT UNCERTIFIED (NOT RUN, operational)' % (r['omega'], r['r_max'], r['N'], r['status']))
            continue
        inr = r['inertia']
        S.append('SETTING omega=%.3f r_max=%.0f N=%d: n(K_UW -tau,0,+tau)=%s/%s/%s n(K_VV -tau,0,+tau)=%s/%s/%s eta=%.3e S=%.9e (sign %+d) 8pihS=%.6f '
                 'S_dir_rel=%.2e P=%s failed=[%s] -> VERDICT %s' % (
                     r['omega'], r['r_max'], r['N'], inr['K_UW -tau I']['n_neg'], inr['K_UW']['n_neg'], inr['K_UW +tau I']['n_neg'],
                     inr['K_VV -tau I']['n_neg'], inr['K_VV']['n_neg'], inr['K_VV +tau I']['n_neg'], r['eta'], r['S'] or 0, r['S_sign'] or 0,
                     r['eightpihS'] or 0, r['S_dir_rel'] or -1, r['P_certified'], '; '.join(r['failed_binding_checks']), r['verdict']))
        c = r['consistency']
        S.append('  CONSISTENCY minK d=%.3e tol=%.3e ; minK3 d=%.3e tol=%.3e ; step-1 rule (1e-8, secondary): minK %s minK3 %s ; bgQ d=%.1e bgC d=%.1e' % (
            c['minK']['delta'], c['minK']['tol'], c['minK3']['delta'], c['minK3']['tol'],
            'OK' if c['minK']['delta'] <= 1e-8 else 'FAIL', 'OK' if c['minK3']['delta'] <= 1e-8 else 'FAIL', c['bg_Q']['delta'], c['bg_C']['delta']))
        A, AT = fp['A'], fp['AT']
        S.append('  FLOATING n(K0fl)=%s nonsingular=%s mu1=%.4e pred=%s |lam|~%.4e ; dgeev(A) cluster %s (%+.4e%+.4ei, %+.4e%+.4ei) |lam|=%.4e ratio=%s '
                 'n_posreal=%d ; dgeev(A^T) %s n_posreal=%d ; rule(a)=%s rule(a\')=%s rule(b)=%s [%s] ; stored=%s (c: vs expected %s, vs this dgeev %s)' % (
                     fp['n_K0fl'], fp['K0fl_nonsingular_certified'], fp['mu1'], fp['pred_type'], fp['pred_mag'] or 0, A['type'],
                     A['z'][0][0], A['z'][0][1], A['z'][1][0], A['z'][1][1], A['mag'],
                     '%.4f' % fp['mag_ratio_obs_over_pred'] if fp['mag_ratio_obs_over_pred'] else 'n/a', A['n_posreal'], AT['type'], AT['n_posreal'],
                     fp['rule_a'], fp['rule_a_prime'], fp['rule_b'], fp['rule_b_status'], fp['stored_type'], fp['rule_c_stored_vs_expected'],
                     fp['rule_c_stored_vs_this_dgeev']))
    from collections import Counter
    vc = Counter(r['verdict'] for r in recs)
    S.append('VERDICT TALLY: ' + ', '.join('%s=%d' % (k, vc.get(k, 0)) for k in ('INDEX-ZERO-PROVEN', 'INDEX-MISMATCH', 'UNCERTIFIED'))
             + ' ; NOT RUN (operational)=%d' % sum(1 for r in recs if r['status'] != 'RUN'))
    for key, lab in (('rule_a', 'RULE (a) binding'), ('rule_a_prime', "RULE (a') secondary"), ('rule_b', 'RULE (b) non-binding'),
                     ('rule_c_stored_vs_expected', 'RULE (c) stored vs expected'), ('rule_c_stored_vs_this_dgeev', 'RULE (c) stored vs this dgeev'),
                     ('AT_vs_A_type', 'DIAG dgeev(A^T) vs dgeev(A) type')):
        cc = Counter(r.get('floating_pair', {}).get(key, 'NOT RUN') for r in recs)
        S.append('%s: %s' % (lab, ', '.join('%s=%d' % kv for kv in sorted(cc.items()))))
        if key == 'rule_b':   # review r1 F4: disaggregate; (b) applies only to even n(K0fl) (PREREG_STEP2 S5(b))
            for stv, slab in (('non-binding', 'even n(K0fl), rule applies'), ('info-only (n odd or uncertified)', 'odd n(K0fl), info only')):
                c2 = Counter(r['floating_pair']['rule_b'] for r in recs if r.get('floating_pair', {}).get('rule_b_status') == stv)
                S.append('  RULE (b) %s: %s' % (slab, ', '.join('%s=%d' % kv for kv in sorted(c2.items())) or 'none'))
    # ---- post-hoc, non-binding bracket stage (REPORT_STEP2 D2)
    S.extend(selftest_lines)
    S.append('POST-HOC (non-binding, not pre-registered) exact bracket of the zero-cluster eigenvalue of the floating pair, factor %.2f, '
             'end points rounded outward to %d-bit dyadics:' % (BRACKET, LAM_BITS))
    bl = ['omega,r_max,N,n_K0fl,kind,pred_mag,lam_lo,lam_hi,n_neg_lo,n_neg_hi,signdetQ_lo,signdetQ_hi,zero_control,certified,dgeev_mag,'
          'dgeev_outside_certified_interval,net_inertia_change,seconds_lo,seconds_hi,statement']
    done_tags = set()
    for b in brs:
        done_tags.add(b['tag'])
        lo, hi = b['evals'].get('lo', {}), b['evals'].get('hi', {})
        S.append('  BRACKET omega=%.3f r_max=%.0f %s: %s' % (b['omega'], b['r_max'], b['kind'], b['statement']))
        bl.append(','.join(str(x) for x in [b['omega'], b['r_max'], b['N'], b['n_K0fl'], b['kind'], '%.6e' % b['pred_mag'],
                                            '%.6e' % b['lam_lo'] if b['lam_lo'] is not None else '', '%.6e' % b['lam_hi'] if b['lam_hi'] is not None else '',
                                            lo.get('n_neg'), hi.get('n_neg'), lo.get('sign_detQ', ''), hi.get('sign_detQ', ''),
                                            b.get('zero_control', 'n/a'), b['certified'], '%.6e' % b['dgeev_mag'], b['dgeev_outside'],
                                            b.get('net_inertia_change', ''), '%.1f' % lo.get('seconds', -1), '%.1f' % hi.get('seconds', -1),
                                            '"%s"' % b['statement']]))
    for r in recs:
        if r['tag'] not in done_tags:
            S.append('  BRACKET omega=%.3f r_max=%.0f: NOT RUN' % (r['omega'], r['r_max']))
    with open(os.path.join(outdir, 'bracket.csv'), 'w') as f:
        f.write('\n'.join(bl) + '\n')
    S.append('CERTIFY phase elapsed (from run start) %.0f s' % elapsed)
    with open(os.path.join(outdir, 'summary.txt'), 'w') as f:
        f.write('\n'.join(S) + '\n')
    print('\n'.join(S))


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'one':
        sys.exit(certify_one(*sys.argv[2:7]))
    elif mode == 'selftest':
        ok_, ls_ = pencil_selftest()
        print('\n'.join(ls_))
        sys.exit(0 if ok_ else 1)
    elif mode == 'peval':
        sys.exit(peval(*sys.argv[2:6]))
    elif mode == 'drive':
        sys.exit(drive(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], float(sys.argv[6])))
    else:
        sys.exit('unknown mode ' + mode)
