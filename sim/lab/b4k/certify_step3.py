"""B4k step 3a: exact certification at the four h=0.1, r_max=40 B4s settings (N=399), with a timed pilot that decides
whether the N=599 setting (0.474, 0.1, 60) is attempted, and the floating-pair parity test.
Pre-registration: research/track-b/B4k-krein-index/PREREG_STEP3.md (frozen before any step-3 computation).
Python stdlib only.  Step-1 and step-2 code is imported unchanged; no file of step 1 or step 2 is modified.

Route (PREREG_STEP3 S2): exact inertias by fraction-free Bareiss elimination (step-2 `bareiss_band_inertia`, unchanged) and
the exact constraint scalar S from a BORDERED Bareiss elimination of [[K_UW, r], [r^T, 0]] (Schur determinant formula):
S = |a|^2 + r^T K_UW^{-1} r = |a|^2 - D_{m+1}/D_m.  Gating controls G1 (random agreement with step-1 ldl_band/ldl_solve)
and G2 (bit-for-bit regression on step-2 setting (0.70, 0.2, 40)) must PASS before any h=0.1 result is used.

Usage (from the repository root; normally called by sim/lab/b4k/run_step3.sh):
  python3 -I sim/lab/b4k/certify_step3.py one   <export.txt> <dgeev.txt> <b4s_dir> <synthetic_stdout.txt> <gate.json|-> <out.json>
  python3 -I sim/lab/b4k/certify_step3.py gate1
  python3 -I sim/lab/b4k/certify_step3.py drive <scratch_dir> <build_dir> <b4s_dir> <synthetic_stdout.txt> <out_dir> <t0_epoch> <prereg_line>
No floating-point quantity enters any certified sign; floats are printed only for readability.
"""
import csv
import hashlib
import json
import math
import os
import random
import subprocess
import sys
import time
from collections import Counter
from fractions import Fraction

sys.dont_write_bytecode = True   # no __pycache__ next to the sources
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from certify_inertia import parse_export, ldl_band, ldl_solve, inertia, read_csv_row, TAU  # noqa: E402  (step 1, unchanged)
import certify_step2 as s2  # noqa: E402  (step 2, unchanged)
from certify_step2 import (bareiss_band_inertia, cluster_type, parse_dgeev, half_ulp_printed, pencil_selftest,  # noqa: E402
                           bracket_jobs, bracket_summary, RUN_TO_RUN, BG_TOL, SDIR_REL_TOL, ZC, AMB_HI, STORED_TOL,
                           MAG_FACTOR, START_CUT_S, KILL_AT_S, WORKERS, CAP_S, BRACKET, LAM_BITS)

# ---- pre-registered settings (PREREG_STEP3 S1)
REG = (0.70, 0.2, 40.0)                                  # G2 regression setting (step 2), not a step-3 verdict
REG_EXPORT_SHA = '6fd0584b9fe663557f76c9aa2102887aa81d8c41bf85b016f44e254aad64bfa0'
SETTINGS = [(1, 0.474, 0.1, 40.0), (2, 0.30, 0.1, 40.0), (3, 0.90, 0.1, 40.0), (4, 0.70, 0.1, 40.0), (5, 0.474, 0.1, 60.0)]
PILOT, COND = 1, 5
EXPORT_ORDER = [5, 1, 2, 3, 4]
GATE_EXP, GATE_LOAD, GATE_BOUND = 3.5, 1.25, 1080.0     # S6 pilot gate
G2_BINDING = ['verdict', 'P_certified', 'n_UW', 'nUW_minus_tau', 'nUW_plus_tau', 'nVV_minus_tau', 'nVV_unprojected', 'nVV_plus_tau',
              'n_K0fl', 'K0fl_nonsingular', 'eta', 'S_sign', 'S', 'eightpihS', 'S_dir_rel', 'bgQ_delta', 'bgC_delta', 'minK_delta',
              'minK3_delta', 'mu1', 'pred_type', 'pred_mag', 'failed_binding_checks']
G2_SECONDARY = ['obs_type_A', 'n_posreal_A', 'obs_type_AT', 'rule_a', 'rule_a_prime', 'rule_b', 'stored_type', 'rule_c_stored_vs_expected']
COLS = ['omega', 'r_max', 'h', 'N', 'status', 'verdict', 'P_certified', 'n_UW', 'nUW_minus_tau', 'nUW_plus_tau', 'nVV_minus_tau', 'nVV_unprojected',
        'nVV_plus_tau', 'n_K0fl', 'K0fl_nonsingular', 'eta', 'S_sign', 'S', 'eightpihS', 'S_dir_stored', 'S_dir_rel',
        'bgQ_delta', 'bgC_delta', 'minK_run', 'minK_stored', 'minK_delta', 'minK_tol', 'minK3_run', 'minK3_stored', 'minK3_delta', 'minK3_tol',
        'minK2_run', 'minK2_stored', 'step1rule_minK_ok', 'step1rule_minK3_ok', 'stored_consistent_with_0', 'stored_max_re',
        'mu1', 'pred_type', 'pred_mag', 'dgeev_A_z0_re', 'dgeev_A_z0_im', 'dgeev_A_z1_re', 'dgeev_A_z1_im', 'dgeev_A_third_abs', 'obs_type_A', 'obs_mag_A',
        'mag_ratio', 'n_posreal_A', 'max_re_A', 'obs_type_AT', 'n_posreal_AT', 'rule_a', 'rule_a_prime', 'rule_b', 'stored_type', 'rule_c_stored_vs_expected',
        'rule_c_stored_vs_this_dgeev', 'AT_vs_A', 'failed_binding_checks', 'cert_seconds']          # = step-2 columns, same order
COLS3 = COLS + ['setting_no', 'stored_n_neg_K', 'prestated_outcome', 'export_sha256']


def tag3(w, h, R):
    return 'w%03d_r%d_h%02d' % (round(w * 1000), int(R), round(h * 10))


def sha256(path):
    d = hashlib.sha256()
    with open(path, 'rb') as f:
        for blk in iter(lambda: f.read(1 << 20), b''):
            d.update(blk)
    return d.hexdigest()


# ---------------------------------------------------------------------------------------------------------------------
def bareiss_bordered(m, bw, lower, b, c):
    """Fraction-free (Bareiss) elimination without pivoting of the symmetric bordered matrix
         M = [[K, b], [b^T, c]],  K symmetric banded (lower: dict (p, q) -> Fraction, p >= q, p - q <= bw), b in Q^m, c in Q,
    with the border LAST.  All entries are scaled by one positive common denominator `den`.  The k-th pivot is the scaled
    leading principal minor D'_{k+1} = den^{k+1} D_{k+1}.  Returns (n_neg, n_pos, schur) where n_neg is the number of sign
    changes in 1, D_1, ..., D_m (inertia of K, Jacobi rule) and schur = D_{m+1}/D_m = c - b^T K^{-1} b (exact Fraction,
    Schur determinant formula), or None if some leading minor D_1..D_m is 0.
    Lazy initialisation (as in step-2 bareiss_band_inertia): a band row, or a border entry, entering the active window at
    step k has no nonzero coupling to columns < k, so its current value is (original value) * D'_k exactly."""
    for (p, q) in lower:
        if not (0 <= q <= p < m and p - q <= bw):
            raise ValueError('bareiss_bordered: entry (%d,%d) outside the lower band of width %d' % (p, q, bw))
    if len(b) != m:
        raise ValueError('bareiss_bordered: border length %d != m=%d' % (len(b), m))
    vals = list(lower.values()) + list(b) + [c]
    den = 1
    for v in vals:
        v = Fraction(v)
        den = den * v.denominator // math.gcd(den, v.denominator)
    sc = lambda v: Fraction(v).numerator * (den // Fraction(v).denominator)
    orig = {(p, q): sc(v) for (p, q), v in lower.items()}
    ob = [sc(v) for v in b]
    C = sc(c)
    W = {}
    for i in range(min(m, bw + 1)):
        for j in range(max(0, i - bw), i + 1):
            W[(i, j)] = orig.get((i, j), 0)
    B = {i: ob[i] for i in range(min(m, bw + 1))}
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
        bk = B.pop(k)
        for i in range(k + 1, hi + 1):
            aik = col[i]
            for j in range(k + 1, i + 1):
                W[(i, j)] = (p * W[(i, j)] - aik * col[j]) // prev
            B[i] = (p * B[i] - bk * aik) // prev
        C = (p * C - bk * bk) // prev
        i = k + bw + 1
        if i < m:
            for j in range(k + 1, i + 1):
                W[(i, j)] = orig.get((i, j), 0) * p
            B[i] = ob[i] * p
        prev = p
    return neg, m - neg, Fraction(C, prev) / den


def gate1(seed=20261209):
    """G1 (PREREG_STEP3 S2): agreement of bareiss_band_inertia and bareiss_bordered with step-1 ldl_band / ldl_solve on 240
    random symmetric banded rational matrices.  Returns (ok, line, details)."""
    rng = random.Random(seed)
    mism, compared, nvals, ssigns, zero_both = 0, 0, set(), set(), 0
    notes = []
    for t in range(240):
        m = rng.randint(3, 40)
        bw = rng.choice([1, 2, 4, 6])
        low = {}
        dbl = t >= 160
        shift = rng.randint(-6, 6)
        for p in range(m):
            for q in range(max(0, p - bw), p + 1):
                if dbl:
                    v = Fraction(rng.uniform(-1, 1) * 10.0 ** rng.randint(-15, 1))
                    if p == q:
                        v += Fraction(rng.uniform(-2, 2))
                else:
                    v = Fraction(rng.randint(-9, 9), rng.randint(1, 8)) + (shift if p == q else 0)
                    if rng.random() < 0.15 and p != q:
                        v = Fraction(0)
                if v != 0:
                    low[(p, q)] = v
        if dbl:
            b = [Fraction(rng.uniform(-1, 1) * 10.0 ** rng.randint(-15, 1)) for _ in range(m)]
            c = Fraction(rng.uniform(-3, 3))
        else:
            b = [Fraction(rng.randint(-9, 9), rng.randint(1, 8)) for _ in range(m)]
            c = Fraction(rng.randint(-9, 9), rng.randint(1, 8))
        piv, Lf = ldl_band(m, bw, low)
        r1 = bareiss_band_inertia(m, bw, low)
        r2 = bareiss_bordered(m, bw, low, b, c)
        if piv is None:
            if r1 is None and r2 is None:
                zero_both += 1
            else:
                mism += 1
                notes.append('trial %d: ldl zero pivot but Bareiss did not report a zero minor' % t)
            continue
        ng, _, _ = inertia(piv)
        x = ldl_solve(piv, Lf, b)
        schur_ref = c - sum(b[i] * x[i] for i in range(m))
        ok = r1 is not None and r2 is not None and r1[0] == ng and r2[0] == ng and r2[2] == schur_ref
        compared += 1
        nvals.add(ng)
        if schur_ref != 0:
            ssigns.add(1 if schur_ref > 0 else -1)
        if not ok:
            mism += 1
            notes.append('trial %d: mismatch (ldl n=%d, bareiss %s, bordered %s)' % (t, ng, r1, None if r2 is None else r2[:2]))
    ok = mism == 0 and compared >= 200 and len(nvals) >= 4 and len(ssigns) == 2
    line = ('GATE G1 (Bareiss vs step-1 ldl_band/ldl_solve, seed %d, 240 random banded rational matrices): compared=%d zero-pivot-agree=%d '
            'mismatches=%d n_neg values seen=%d schur signs seen=%s -> %s' % (seed, compared, zero_both, mism, len(nvals), sorted(ssigns),
                                                                            'PASS' if ok else 'FAIL'))
    return ok, line, notes[:10]


# ---------------------------------------------------------------------------------------------------------------------
def certify_one(exp_path, dg_path, b4s_dir, syn_path, gate_path, json_out):
    """Step-2 certify_one (PREREG_STEP2 S2-S5), with the Bareiss route of PREREG_STEP3 S2 for the six inertias and S.
    gate_path '-' = regression mode (G2 itself; no gate check row)."""
    t_start = time.time()
    hdr, K, G, a = parse_export(exp_path)
    N, n = int(hdr['N']), int(hdr['n'])
    h, w, R = float(hdr['h']), float(hdr['omega']), float(hdr['r_max'])
    checks = []
    fails = []

    def chk(name, cond, value='', tol='', binding=True):
        checks.append([name, value, tol, 'OK' if cond else 'FAIL', 'binding' if binding else 'secondary'])
        if binding and not cond:
            fails.append(name)
        return cond

    blk = lambda i: i // N
    # ---- structure (exact), unchanged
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

    # ---- exact S data: r_{U_i} = -G_{U_i V_i} a_i (interleaved position 2i), r_{W_i} = 0
    av = [a[i] for i in range(N)]
    rvec = [Fraction(0)] * (2 * N)
    for i in range(N):
        rvec[2 * i] = -G[(i, N + i)] * a[i]
    # ---- exact inertias, Bareiss route (PREREG_STEP3 S2)
    res, inert = {}, {}
    schur = None
    for name, low, m, bw in (('UW', lowUW, 2 * N, bwUW), ('VV', lowVV, N, bwVV)):
        for sname, s in (('-tau', -TAU), ('0', Fraction(0)), ('+tau', TAU)):
            key = 'K_%s%s' % (name, '' if sname == '0' else (' ' + sname + ' I'))
            if name == 'UW' and sname == '0':
                rb = bareiss_bordered(m, bw, low, rvec, Fraction(0))
                if rb is not None:
                    schur = rb[2]
                    rb = rb[:2]
            else:
                rb = bareiss_band_inertia(m, bw, shifted(low, m, s))
            if rb is None:
                res[(name, sname)] = None
                inert[key] = {'n_neg': None, 'zero_leading_minor': True}
                continue
            res[(name, sname)] = rb[0]
            inert[key] = {'n_neg': rb[0], 'n_pos': rb[1], 'n_zero': 0}
    allpiv = all(v is not None for v in res.values())
    chk('all six exact LDL^T factorizations without zero pivot', allpiv)   # name kept from step 2 (Bareiss: no zero leading minor)
    nUW = res[('UW', '0')]
    nVV0 = res[('VV', '0')]
    if allpiv:
        chk('K_UW: n(K-tau I) = n(K) = n(K+tau I) (no eigenvalue in [-tau,tau])',
            res[('UW', '-tau')] == nUW == res[('UW', '+tau')], '%d/%d/%d' % (res[('UW', '-tau')], nUW, res[('UW', '+tau')]), 'equal')
        chk('K_VV: n(K_VV+tau I)=0 and n(K_VV-tau I)=1 (one eigenvalue in (-tau,tau))',
            res[('VV', '+tau')] == 0 and res[('VV', '-tau')] == 1, '%d/%d' % (res[('VV', '+tau')], res[('VV', '-tau')]), '0/1')
    # ---- exact-kernel target, unchanged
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
        # replaces the step-2 check 'exact solve: K_UW X1 = -G Phi holds with zero residual' (PREREG_STEP3 S2)
        chk('exact S via bordered Bareiss: all leading minors of K_UW nonzero, D_{m+1}/D_m exact', schur is not None)
        S = a2 - schur        # = |a|^2 + r^T K_UW^{-1} r = |a|^2 + sum_i a_i G_{V_i U_i} x_{U_i}  (G_VU = -G_UV, checked)
        chk('S != 0 (exact)', S != 0, '%.9e' % float(S), '!=0')
    # ---- consistency with stored B4s data (PREREG_STEP2 S3, unchanged)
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
    if gate_path != '-':
        g = json.load(open(gate_path))
        chk('Bareiss-route gating controls G1 and G2 PASS (PREREG_STEP3 S2)', bool(g.get('G1')) and bool(g.get('G2')),
            'G1=%s G2=%s' % (g.get('G1'), g.get('G2')), 'both PASS')
    # ---- prediction and verdict (logic identical to step 1 / step 2)
    cert_names = ('K_0 = K_UW', 'G nonzero only', 'export: K exactly', 'all six exact', 'K_UW: n(K-tau', 'K_VV: n(K_VV+tau',
                  'eta <= tau/2', 'exact S via bordered', 'S != 0')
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
    # ---- floating-pair test (PREREG_STEP2 S5 = PREREG_STEP3 S5, unchanged)
    fp = {}
    dg = parse_dgeev(dg_path)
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
        rb_ = 'INVALID-CLUSTER'
    elif fp['pred_type'] == 'UNDEFINED':
        rb_ = 'UNDEFINED'
    elif A['type'] != fp['pred_type']:
        rb_ = 'TYPE-DISAGREE'
    else:
        ratio = A['mag'] / fp['pred_mag']
        rb_ = 'AGREE' if (1 / MAG_FACTOR <= ratio <= MAG_FACTOR) else 'MAG-DISAGREE'
    fp['mag_ratio_obs_over_pred'] = (A['mag'] / fp['pred_mag']) if fp['pred_mag'] else None
    fp['rule_b'] = rb_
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
    checks.append(["floating-pair rule (a): n(K0fl) odd & nonsingular => dgeev(A) has >=1 eigenvalue with WI==0, WR>0",
                   'n(K0fl)=%s nonsingular=%s n_posreal=%d' % (nfl, nonsing, npr), '>=1 if n odd', fp['rule_a'], 'floating-pair-binding'])
    checks.append(["floating-pair rule (a'): parity of #(WI==0, WR>0) in dgeev(A) = parity of n(K0fl)",
                   'n_posreal=%d n(K0fl)=%s' % (npr, nfl), 'equal parity', fp['rule_a_prime'], 'floating-pair-secondary'])
    checks.append(['floating-pair rule (b): first-order type and magnitude (factor 1.25)',
                   'pred %s %.4e / obs %s %.4e' % (fp['pred_type'], fp['pred_mag'] or 0, A['type'], A['mag']), 'type equal, ratio in [0.8,1.25]',
                   rb_, 'floating-pair-nonbinding'])
    checks.append(['floating-pair rule (c): stored split type vs expected', 'stored %s expected %s' % (st_type, parity_type), 'equal',
                   fp['rule_c_stored_vs_expected'], 'floating-pair-secondary'])
    rec = {'omega': w, 'h': h, 'r_max': R, 'N': N, 'n': n, 'tag': tag3(w, h, R), 'status': 'RUN',
           'inertia': inert, 'n_UW': nUW, 'n_VV_unprojected': nVV0, 'eta': eta, 'abs_KVV_a': math.sqrt(float(r2)), 'abs_a': math.sqrt(float(a2)),
           'S_sign': None if S is None else (1 if S > 0 else -1), 'S': None if S is None else float(S),
           'S_exact_num_bits': None if S is None else S.numerator.bit_length(), 'S_exact_den_bits': None if S is None else S.denominator.bit_length(),
           'eightpihS': None if S is None else 8 * math.pi * h * float(S), 'S_dir_stored': sdir_stored, 'S_dir_rel': sdir_rel,
           'P_certified': Pcert, 'consistency': cons, 'stored': stored, 'checks': checks, 'failed_binding_checks': fails,
           'verdict': verdict, 'floating_pair': fp, 'cert_seconds': time.time() - t_start}
    with open(json_out, 'w') as f:
        json.dump(rec, f, indent=1)
    print('CERTIFIED %s verdict=%s P=%s n(K0fl)=%s rule_a=%s rule_b=%s seconds=%.1f' % (
        rec['tag'], verdict, Pcert, nfl, fp['rule_a'], rb_, rec['cert_seconds']))
    return 0


# ---------------------------------------------------------------------------------------------------------------------
def row_values(r):
    """Cells of one results.csv row, formatted exactly as step-2 write_outputs does (same columns, same formats)."""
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
    return ['' if v is None else str(v) for v in vals]


def csv_line(vals):
    return ','.join('"%s"' % v if (',' in v or ';' in v) else v for v in vals)


def gate2(rec, export_sha, step2_results):
    """G2 (PREREG_STEP3 S2): export SHA256 and the listed exact cells must equal step-2 results.csv row (0.7, 40.0)."""
    with open(step2_results, newline='') as f:
        rows = list(csv.reader(f))
    head = rows[0]
    ref = next((dict(zip(head, rw)) for rw in rows[1:] if rw[0] == '0.7' and rw[1] == '40.0'), None)
    mine = dict(zip(COLS, row_values(rec))) if rec else {}
    lines, ok = [], True
    sha_ok = export_sha == REG_EXPORT_SHA
    ok = ok and sha_ok
    lines.append('GATE G2 export SHA256 %s vs step-2 %s -> %s' % (export_sha[:16], REG_EXPORT_SHA[:16], 'MATCH' if sha_ok else 'DIFFER'))
    bad, bad2 = [], []
    if ref is None or not mine:
        ok = False
        lines.append('GATE G2 reference or regression record missing')
    else:
        bad = [k for k in G2_BINDING if mine.get(k) != ref.get(k)]
        bad2 = [k for k in G2_SECONDARY if mine.get(k) != ref.get(k)]
        ok = ok and not bad
    lines.append('GATE G2 (bit-for-bit regression on step-2 setting (0.70,0.2,40), %d binding cells): mismatches=%s ; secondary %d cells: '
                 'mismatches=%s -> %s' % (len(G2_BINDING), bad or 'none', len(G2_SECONDARY), bad2 or 'none', 'PASS' if ok else 'FAIL'))
    detail = [[k, mine.get(k, ''), ref.get(k, '') if ref else '', 'binding' if k in G2_BINDING else 'secondary']
              for k in G2_BINDING + G2_SECONDARY]
    return ok, lines, detail


def prestated(no, rec):
    fp = rec.get('floating_pair', {})
    if rec.get('status') != 'RUN' or no == 5:
        return 'n/a'
    nfl, ns, npr = fp.get('n_K0fl'), fp.get('K0fl_nonsingular_certified'), fp.get('A', {}).get('n_posreal')
    if no in (1, 2, 3):
        if not ns:
            return '(iv) not certified nonsingular'
        if nfl % 2 == 0:
            return '(i) n even: stored dsyev n_neg_K=1 unreliable' + (' ; FAIL(a\')' if npr % 2 == 1 else '')
        return '(ii) n odd, no positive real dgeev eigenvalue: RULE (a) FAIL' if npr == 0 else '(iii) n odd, dgeev real: rule (a) PASS, (c) vs stored'
    if no == 4:
        if not ns:
            return 'not certified nonsingular'
        if nfl % 2 == 1:
            return "(i') n odd: stored dsyev n_neg_K=2 unreliable"
        return "(ii') n even, odd #posreal: FAIL(a')" if npr % 2 == 1 else "neither (i') nor (ii'): n even, (a') consistent"
    return 'n/a'


def notrun(no, w, h, R, reason):
    return {'omega': w, 'h': h, 'r_max': R, 'N': int(round(R / h)) - 1, 'tag': tag3(w, h, R), 'status': 'NOT RUN (operational): ' + reason,
            'verdict': 'UNCERTIFIED', 'checks': [], 'failed_binding_checks': ['NOT RUN (operational): ' + reason], 'floating_pair': {}}


# ---------------------------------------------------------------------------------------------------------------------
def drive(scratch, build, b4s_dir, syn, outdir, t0, prereg_line):
    here = os.path.abspath(__file__)
    step2_here = os.path.join(os.path.dirname(here), 'certify_step2.py')
    el = lambda: time.time() - t0
    log = []

    def say(s):
        print(s, flush=True)
        log.append(s)
    say(prereg_line)
    # ---- G1 (in-process, before any worker)
    g1_ok, g1_line, g1_notes = gate1()
    say(g1_line)
    for x in g1_notes:
        say('  ' + x)
    st_ok, st_lines = pencil_selftest()
    for x in st_lines:
        say(x)
    # ---- G2 regression (sequential, foreground)
    w, h, R = REG
    rt = tag3(w, h, R)
    rexp, rdg, rjs = [os.path.join(scratch, x % rt) for x in ('k0_export_%s.txt', 'dgeev_%s.txt', 'cert_%s.json')]
    reg_rec, reg_sha = None, ''
    rc = subprocess.call([os.path.join(build, 'export_k0'), repr(w), repr(h), '%g' % R, rexp],
                         stdout=open(os.path.join(scratch, 'export_%s.log' % rt), 'w'), stderr=subprocess.STDOUT)
    if rc == 0:
        reg_sha = sha256(rexp)
        rc = subprocess.call([os.path.join(build, 'floating_split'), rexp, rdg],
                             stdout=open(os.path.join(scratch, 'dgeev_%s.log' % rt), 'w'), stderr=subprocess.STDOUT)
    if rc == 0:
        rc = subprocess.call([sys.executable, '-I', here, 'one', rexp, rdg, b4s_dir, syn, '-', rjs],
                             stdout=open(os.path.join(scratch, 'certify_%s.log' % rt), 'w'), stderr=subprocess.STDOUT)
    if rc == 0 and os.path.exists(rjs):
        reg_rec = json.load(open(rjs))
    g2_ok, g2_lines, g2_detail = gate2(reg_rec, reg_sha, 'data/lab/b4k/step2/results.csv')
    for x in g2_lines:
        say(x)
    say('GATES done at elapsed %.0f s: G1 %s, G2 %s' % (el(), 'PASS' if g1_ok else 'FAIL', 'PASS' if g2_ok else 'FAIL'))
    gate_path = os.path.join(scratch, 'gate.json')
    json.dump({'G1': g1_ok, 'G2': g2_ok}, open(gate_path, 'w'))
    # ---- worker pool: export+dgeev, pilot, gate, certifications, optional bracket
    sett = {no: (w, h, R) for (no, w, h, R) in SETTINGS}
    files = {no: [os.path.join(scratch, x % tag3(*sett[no])) for x in ('k0_export_%s.txt', 'dgeev_%s.txt', 'cert_%s.json')] for no in sett}
    exp_state = {}           # no -> 'ok' / 'fail'
    recs, cert_started, pilot = {}, set(), {}
    queue = [('exp', no, None) for no in EXPORT_ORDER]
    cert_queue = []          # settings whose certification is admitted (pilot first; the rest after the gate)
    admitted = {PILOT}
    bracket_pending, pev = [], {}
    gate_decided = False
    running = []
    while True:
        e = el()
        if e >= KILL_AT_S and running:
            for (job, p, lg, ts) in running:
                p.terminate()
                p.wait()
                lg.close()
                kind, no, extra = job
                if kind == 'cert':
                    recs[no] = notrun(no, *sett[no], 'terminated at the runtime cap (elapsed %.0f s)' % e)
                elif kind == 'exp':
                    exp_state[no] = 'fail'
                else:
                    pev.setdefault(no, {})[extra[0]] = {'n_neg': None, 'note': 'terminated at the runtime cap'}
            running = []
        # admit certifications whose export is ready
        for no in sorted(admitted):
            if no in cert_started or no in recs or any(j[0] == 'cert' and j[1] == no for j in cert_queue):
                continue
            if exp_state.get(no) == 'ok':
                cert_queue.append(('cert', no, None))
            elif exp_state.get(no) == 'fail':
                recs[no] = notrun(no, *sett[no], 'export or dgeev step failed')
        all_certs_started = gate_decided and all((no in cert_started or no in recs) for no in admitted)
        while len(running) < WORKERS and (cert_queue or queue or (all_certs_started and bracket_pending)):
            if cert_queue:
                job = cert_queue.pop(0)
            elif queue:
                job = queue.pop(0)
            else:
                bracket_pending.sort(key=lambda j: (j[1] if j[1] in (1, 2, 3) else 10 + j[1]))
                job = bracket_pending.pop(0)
            kind, no, extra = job
            w, h, R = sett[no]
            tg = tag3(w, h, R)
            exp, dgf, js = files[no]
            if el() >= START_CUT_S:
                if kind == 'cert':
                    recs[no] = notrun(no, w, h, R, 'not started: elapsed >= %.0f s' % START_CUT_S)
                elif kind == 'exp':
                    exp_state[no] = 'fail'
                else:
                    pev.setdefault(no, {})[extra[0]] = {'n_neg': None, 'note': 'not started: elapsed >= %.0f s' % START_CUT_S}
                continue
            if kind == 'exp':
                lg = open(os.path.join(scratch, 'export_dgeev_%s.log' % tg), 'w')
                cmd = ['sh', '-c', '"$0" "$1" "$2" "$3" "$4" && "$5" "$4" "$6"', os.path.join(build, 'export_k0'), repr(w), repr(h),
                       '%g' % R, exp, os.path.join(build, 'floating_split'), dgf]
            elif kind == 'cert':
                cert_started.add(no)
                lg = open(os.path.join(scratch, 'certify_%s.log' % tg), 'w')
                cmd = [sys.executable, '-I', here, 'one', exp, dgf, b4s_dir, syn, gate_path, js]
            else:
                name, lam, pk = extra
                lg = open(os.path.join(scratch, 'bracket_%s_%s.log' % (tg, name)), 'w')
                cmd = [sys.executable, '-I', step2_here, 'peval', exp, float.hex(lam), pk, os.path.join(scratch, 'bracket_%s_%s.json' % (tg, name))]
            say('start %s #%d %s%s at elapsed %.0f s' % (kind, no, tg, '' if extra is None else ' ' + extra[0], el()))
            running.append((job, subprocess.Popen(cmd, stdout=lg, stderr=subprocess.STDOUT), lg, time.time()))
        still = []
        for (job, p, lg, ts) in running:
            if p.poll() is None:
                still.append((job, p, lg, ts))
                continue
            lg.close()
            kind, no, extra = job
            w, h, R = sett[no]
            tg = tag3(w, h, R)
            exp, dgf, js = files[no]
            if kind == 'exp':
                exp_state[no] = 'ok' if (p.returncode == 0 and os.path.exists(exp) and os.path.exists(dgf)) else 'fail'
                say('done export+dgeev #%d %s: %s at elapsed %.0f s' % (no, tg, exp_state[no], el()))
            elif kind == 'cert':
                if p.returncode == 0 and os.path.exists(js):
                    recs[no] = json.load(open(js))
                    say('done cert #%d %s after %.0f s wall: %s at elapsed %.0f s' % (no, tg, time.time() - ts, recs[no]['verdict'], el()))
                    if st_ok and no != COND:
                        for bj in bracket_jobs(recs[no]):
                            bracket_pending.append(('bracket', no, bj))
                else:
                    recs[no] = notrun(no, w, h, R, 'certification process exited with code %s' % p.returncode)
                if no == PILOT:
                    pilot['t_p'] = time.time() - ts if recs[no]['status'] == 'RUN' else None
            else:
                jsb = os.path.join(scratch, 'bracket_%s_%s.json' % (tg, extra[0]))
                if p.returncode == 0 and os.path.exists(jsb):
                    pev.setdefault(no, {})[extra[0]] = json.load(open(jsb))
                else:
                    pev.setdefault(no, {})[extra[0]] = {'n_neg': None, 'note': 'exit code %s' % p.returncode}
                say('done bracket #%d %s %s at elapsed %.0f s' % (no, tg, extra[0], el()))
        running = still
        # pilot gate (S6)
        if not gate_decided and PILOT in recs:
            gate_decided = True
            t_dec, tp = el(), pilot.get('t_p')
            if tp is None:
                pilot.update({'t_dec': t_dec, 'T599': None, 'decision': 'NO-GO (pilot failed operationally; no measurement)'})
            else:
                T = GATE_LOAD * tp * (599.0 / 399.0) ** GATE_EXP
                go = t_dec + T <= GATE_BOUND
                pilot.update({'t_dec': t_dec, 'T599': T, 'decision': 'GO' if go else 'NO-GO'})
            for no in (2, 3, 4):
                admitted.add(no)
            if pilot['decision'] == 'GO':
                admitted.add(COND)
            else:
                recs[COND] = notrun(COND, *sett[COND], 'pilot gate %s; left for step 3b' % pilot['decision'])
            say('PILOT #1 (0.474,0.1,40) certification wall time t_p=%s s ; decision at elapsed t_dec=%.0f s ; projected N=599 time '
                'T599 = %.2f * t_p * (599/399)^%.1f = %s s ; t_dec + T599 = %s s vs bound %.0f s -> %s' % (
                    '%.1f' % tp if tp is not None else 'n/a', t_dec, GATE_LOAD, GATE_EXP, '%.0f' % pilot['T599'] if pilot['T599'] else 'n/a',
                    '%.0f' % (t_dec + pilot['T599']) if pilot['T599'] else 'n/a', GATE_BOUND, pilot['decision']))
        done = (gate_decided and not running and not queue and not cert_queue and all(no in recs for no in admitted)
                and (not bracket_pending or el() >= START_CUT_S))
        if done:
            for j in bracket_pending:
                pev.setdefault(j[1], {})[j[2][0]] = {'n_neg': None, 'note': 'not started: elapsed >= %.0f s' % START_CUT_S}
            break
        time.sleep(0.25)
    for no in sett:
        if no not in recs:
            recs[no] = notrun(no, *sett[no], 'not admitted')
    brs = []
    for no in (1, 2, 3, 4):
        if recs[no].get('status') == 'RUN' and no in pev:
            brs.append((no, bracket_summary(recs[no], pev[no])))
    write_outputs(recs, files, scratch, outdir, el(), log, g1_line, g2_lines, g2_detail, pilot, brs, st_lines, reg_sha, exp_state, sett)
    return 0


def write_outputs(recs, files, scratch, outdir, elapsed, log, g1_line, g2_lines, g2_detail, pilot, brs, st_lines, reg_sha, exp_state, sett):
    os.makedirs(outdir, exist_ok=True)
    lines = [','.join(COLS3)]
    chk_lines = ['setting,omega,h,r_max,check,value,tolerance,result,role']
    order = [1, 2, 3, 4, 5]
    for no in order:
        r = recs[no]
        exp = files[no][0]
        esha = sha256(exp) if exp_state.get(no) == 'ok' and os.path.exists(exp) else ''
        vals = row_values(r) + [str(no), str(r.get('stored', {}).get('n_neg_K', '')), prestated(no, r), esha]
        lines.append(csv_line(vals))
        for x in r.get('checks', []):
            chk_lines.append('%d,%s,%s,%s,"%s","%s","%s",%s,%s' % (no, r['omega'], r['h'], r['r_max'], x[0], x[1], x[2], x[3], x[4]))
        if r['status'] != 'RUN':
            chk_lines.append('%d,%s,%s,%s,"%s","","",FAIL,binding' % (no, r['omega'], r['h'], r['r_max'], r['status']))
    chk_lines.append('G1,,,,"%s","","",%s,gate-binding' % (g1_line.replace('"', "'"), 'OK' if g1_line.endswith('PASS') else 'FAIL'))
    for k, mine, ref, role in g2_detail:
        chk_lines.append('G2,0.7,0.2,40.0,"regression cell %s","%s","step-2 %s",%s,gate-%s' % (k, mine, ref, 'OK' if mine == ref else 'FAIL', role))
    chk_lines.append('G2,0.7,0.2,40.0,"regression export SHA256","%s","%s",%s,gate-binding' % (reg_sha, REG_EXPORT_SHA,
                                                                                               'OK' if reg_sha == REG_EXPORT_SHA else 'FAIL'))
    with open(os.path.join(outdir, 'results.csv'), 'w') as f:
        f.write('\n'.join(lines) + '\n')
    with open(os.path.join(outdir, 'checks.csv'), 'w') as f:
        f.write('\n'.join(chk_lines) + '\n')
    S = ['B4k step 3a (PREREG_STEP3.md): l=0, h=0.1; settings #1 (0.474,40) pilot, #2 (0.30,40), #3 (0.90,40), #4 (0.70,40) [N=399], '
         '#5 (0.474,60) [N=599, conditional on the pilot gate]; verdicts pre-registered and binding',
         'step-1 setting (0.474,0.2,40): NOT re-adjudicated, stays UNCERTIFIED ; step-2 verdicts final, not re-adjudicated']
    S.append(log[0])
    S.append(g1_line)
    S.extend(g2_lines)
    S.extend(x for x in log if x.startswith('PILOT'))
    for no in order:
        r = recs[no]
        fp = r.get('floating_pair', {})
        if r['status'] != 'RUN':
            S.append('SETTING #%d omega=%.3f h=%.1f r_max=%.0f N=%d: %s -> VERDICT UNCERTIFIED (NOT RUN, operational)' % (
                no, r['omega'], r['h'], r['r_max'], r['N'], r['status']))
            if no == 5 and exp_state.get(5) == 'ok':
                dg = parse_dgeev(files[5][1])
                zs = [(float(dg['A_z%d' % k][0]), float(dg['A_z%d' % k][1])) for k in range(3)]
                v, t, mg = cluster_type(*zs)
                S.append('  INFO ONLY (no rule evaluated): dgeev(A) cluster of the exported N=599 pair: %s |lam|=%.4e n_posreal=%s' % (
                    t, mg, dg['A_n_posreal'][0]))
            continue
        inr = r['inertia']
        S.append('SETTING #%d omega=%.3f h=%.1f r_max=%.0f N=%d: n(K_UW -tau,0,+tau)=%s/%s/%s n(K_VV -tau,0,+tau)=%s/%s/%s eta=%.3e S=%.9e (sign %+d) '
                 '8pihS=%.6f S_dir_rel=%.2e P=%s failed=[%s] -> VERDICT %s' % (
                     no, r['omega'], r['h'], r['r_max'], r['N'], inr['K_UW -tau I']['n_neg'], inr['K_UW']['n_neg'], inr['K_UW +tau I']['n_neg'],
                     inr['K_VV -tau I']['n_neg'], inr['K_VV']['n_neg'], inr['K_VV +tau I']['n_neg'], r['eta'], r['S'] or 0, r['S_sign'] or 0,
                     r['eightpihS'] or 0, r['S_dir_rel'] or -1, r['P_certified'], '; '.join(r['failed_binding_checks']), r['verdict']))
        c = r['consistency']
        S.append('  CONSISTENCY minK d=%.3e tol=%.3e ; minK3 d=%.3e tol=%.3e ; step-1 rule (1e-8, secondary): minK %s minK3 %s ; bgQ d=%.1e bgC d=%.1e' % (
            c['minK']['delta'], c['minK']['tol'], c['minK3']['delta'], c['minK3']['tol'],
            'OK' if c['minK']['delta'] <= 1e-8 else 'FAIL', 'OK' if c['minK3']['delta'] <= 1e-8 else 'FAIL', c['bg_Q']['delta'], c['bg_C']['delta']))
        A, AT = fp['A'], fp['AT']
        S.append('  FLOATING n(K0fl)=%s nonsingular=%s mu1=%.4e pred=%s |lam|~%.4e ; dgeev(A) cluster %s (%+.4e%+.4ei, %+.4e%+.4ei) |lam|=%.4e ratio=%s '
                 'n_posreal=%d ; dgeev(A^T) %s n_posreal=%d ; rule(a)=%s rule(a\')=%s rule(b)=%s [%s] ; stored=%s (stored n_neg_K=%s) '
                 '(c: vs expected %s, vs this dgeev %s)' % (
                     fp['n_K0fl'], fp['K0fl_nonsingular_certified'], fp['mu1'], fp['pred_type'], fp['pred_mag'] or 0, A['type'],
                     A['z'][0][0], A['z'][0][1], A['z'][1][0], A['z'][1][1], A['mag'],
                     '%.4f' % fp['mag_ratio_obs_over_pred'] if fp['mag_ratio_obs_over_pred'] else 'n/a', A['n_posreal'], AT['type'], AT['n_posreal'],
                     fp['rule_a'], fp['rule_a_prime'], fp['rule_b'], fp['rule_b_status'], fp['stored_type'], r['stored'].get('n_neg_K'),
                     fp['rule_c_stored_vs_expected'], fp['rule_c_stored_vs_this_dgeev']))
        S.append('  PRESTATED OUTCOME (PREREG_STEP3 S0.4): %s ; cert wall %.1f s' % (prestated(no, r), r.get('cert_seconds', -1)))
    rl = [recs[no] for no in order]
    vc = Counter(r['verdict'] for r in rl)
    S.append('VERDICT TALLY: ' + ', '.join('%s=%d' % (k, vc.get(k, 0)) for k in ('INDEX-ZERO-PROVEN', 'INDEX-MISMATCH', 'UNCERTIFIED'))
             + ' ; of which UNCERTIFIED (NOT RUN, operational)=%d' % sum(1 for r in rl if r['status'] != 'RUN'))
    for key, lab in (('rule_a', 'RULE (a) binding'), ('rule_a_prime', "RULE (a') secondary"), ('rule_b', 'RULE (b) non-binding'),
                     ('rule_c_stored_vs_expected', 'RULE (c) stored vs expected'), ('rule_c_stored_vs_this_dgeev', 'RULE (c) stored vs this dgeev'),
                     ('AT_vs_A_type', 'DIAG dgeev(A^T) vs dgeev(A) type')):
        cc = Counter(r.get('floating_pair', {}).get(key, 'NOT RUN') for r in rl)
        S.append('%s: %s' % (lab, ', '.join('%s=%d' % kv for kv in sorted(cc.items()))))
        if key == 'rule_b':
            for stv, slab in (('non-binding', 'even n(K0fl), rule applies'), ('info-only (n odd or uncertified)', 'odd n(K0fl), info only')):
                c2 = Counter(r['floating_pair']['rule_b'] for r in rl if r.get('floating_pair', {}).get('rule_b_status') == stv)
                S.append('  RULE (b) %s: %s' % (slab, ', '.join('%s=%d' % kv for kv in sorted(c2.items())) or 'none'))
    S.append('PRESTATED OUTCOMES rows 1-4: ' + ' | '.join('#%d %s' % (no, prestated(no, recs[no])) for no in (1, 2, 3, 4)))
    S.extend(st_lines)
    if brs:
        S.append('POST-HOC (optional, non-binding; PREREG_STEP3 S7) exact bracket, factor %.2f, end points rounded outward to %d-bit dyadics:' % (
            BRACKET, LAM_BITS))
        bl = ['setting,omega,r_max,N,n_K0fl,kind,pred_mag,lam_lo,lam_hi,n_neg_lo,n_neg_hi,signdetQ_lo,signdetQ_hi,certified,dgeev_mag,'
              'dgeev_outside_certified_interval,net_inertia_change,seconds_lo,seconds_hi,statement']
        for no, b in brs:
            lo, hi = b['evals'].get('lo', {}), b['evals'].get('hi', {})
            S.append('  BRACKET #%d omega=%.3f r_max=%.0f %s: %s' % (no, b['omega'], b['r_max'], b['kind'], b['statement']))
            bl.append(','.join(str(x) for x in [no, b['omega'], b['r_max'], b['N'], b['n_K0fl'], b['kind'], '%.6e' % b['pred_mag'],
                                                '%.6e' % b['lam_lo'] if b['lam_lo'] is not None else '', '%.6e' % b['lam_hi'] if b['lam_hi'] is not None else '',
                                                lo.get('n_neg'), hi.get('n_neg'), lo.get('sign_detQ', ''), hi.get('sign_detQ', ''),
                                                b['certified'], '%.6e' % b['dgeev_mag'], b['dgeev_outside'], b.get('net_inertia_change', ''),
                                                '%.1f' % lo.get('seconds', -1), '%.1f' % hi.get('seconds', -1), '"%s"' % b['statement']]))
        with open(os.path.join(outdir, 'bracket.csv'), 'w') as f:
            f.write('\n'.join(bl) + '\n')
    else:
        S.append('POST-HOC bracket (optional, PREREG_STEP3 S7): not run')
    S.append('CERTIFY phase elapsed (from run start) %.0f s' % elapsed)
    with open(os.path.join(outdir, 'summary.txt'), 'w') as f:
        f.write('\n'.join(S) + '\n')
    with open(os.path.join(scratch, 'driver_log.txt'), 'w') as f:
        f.write('\n'.join(log) + '\n')
    print('\n'.join(S))


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'one':
        sys.exit(certify_one(*sys.argv[2:8]))
    elif mode == 'gate1':
        ok_, line_, notes_ = gate1()
        print(line_)
        print('\n'.join(notes_))
        sys.exit(0 if ok_ else 1)
    elif mode == 'drive':
        sys.exit(drive(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6], float(sys.argv[7]), sys.argv[8]))
    else:
        sys.exit('unknown mode ' + mode)
