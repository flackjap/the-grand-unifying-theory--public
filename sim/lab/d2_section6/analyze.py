#!/usr/bin/env python3
"""Apply the pre-registered verdict rules (research/track-c/E2-section6-audit/PREREG.md §5).

Usage (repo root):
  python3 -I sim/lab/d2_section6/analyze.py --dir data/lab/d2_report/section6 \
      --reimpl-out <reimpl 'all' output at archived seeds> --hist-out <historical binary output>
Writes control_comparison.txt, ensemble_summary.csv, verdicts.csv, e2_3_quadrature.txt.
Standard library only.
"""
import argparse
import csv
import math
import os
import re
import statistics as st

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
DOC = os.path.join(ROOT, 'docs', 'Faza_E2_Kauzalna_Mreza_i_Lorencova_Simetrija.md')
SRC = os.path.join(ROOT, 'sim', 'e2_poisson_causal_network.cpp')

# Archived (printed) values, quoted from the historical document tables (checked below to occur there).
ARCH = {
    'rest_dtp': '1.1915', 'rest_dtm': '1.2048', 'rest_ratio': '0.9889',
    'boost_dtp': '1.2544', 'boost_dtm': '1.2517', 'boost_ratio': '1.0022',
    'd2': '1.9969', 'd3': '3.0269', 'd4': '4.0512',
    'f2': '0.250574', 'f3': '0.111828', 'f4': '0.047889',
    'L20': '23.0', 'L40': '54.0', 'L60': '80.0', 'L120': '155.0',
    'quad': '-1.8712', 'light': '+0.0110', 'mass_rest': '+0.0155', 'mass_boost': '+0.0228',
}
DOC_LINE = {  # document line numbers holding the archived values
    'rest_dtp': 76, 'rest_dtm': 76, 'rest_ratio': 76, 'boost_dtp': 76, 'boost_dtm': 76, 'boost_ratio': 76,
    'd2': 84, 'd3': 85, 'd4': 86, 'f2': 84, 'f3': 85, 'f4': 86,
    'L20': 92, 'L40': 93, 'L60': 94, 'L120': 95,
    'quad': 101, 'light': 102, 'mass_rest': 103, 'mass_boost': 104,
}
NDIG = {k: len(v.split('.')[1]) for k, v in ARCH.items()}
# r1: all historical table rows (document line numbers), checked token-by-token against the printed output.
TABLE_LINES = {'1': [75, 76], '2': [84, 85, 86, 92, 93, 94, 95], '3': [101, 102, 103, 104]}


def fmt(x, nd, sign=False):
    return ('%+.*f' if sign else '%.*f') % (nd, x)


def read_csv(p):
    with open(p) as fh:
        return list(csv.DictReader(fh))


def mr_lines(path):
    out = {}
    for l in open(path):
        if l.startswith('MR,'):
            f = l.strip().split(',')
            out[f[1]] = [float(x) for x in f[3:]]
    return out


def gl_nodes(n):
    """Gauss-Legendre nodes/weights on [-1,1] by Newton iteration."""
    xs, ws = [], []
    for i in range(1, n + 1):
        x = math.cos(math.pi * (i - 0.25) / (n + 0.5))
        for _ in range(100):
            p0, p1 = 1.0, x
            for k in range(2, n + 1):
                p0, p1 = p1, ((2 * k - 1) * x * p1 - (k - 1) * p0) / k
            dp = n * (x * p1 - p0) / (x * x - 1)
            dx = p1 / dp
            x -= dx
            if abs(dx) < 1e-15:
                break
        xs.append(x)
        ws.append(2 / ((1 - x * x) * dp * dp))
    return xs, ws


def e2_3_expectation(phi, panels, order=8, L=24.0, eps=0.08, rho=1.0):
    """Exact finite-setup mean of the E2-3 estimator (DERIVATION; premises in the section text):
    N = round(rho L^2) i.i.d. uniform points in the past null square u,v in [-L,0]; for a point at
    (u,v), n ~ Binomial(N-1, p), p = u v / L^2; E[f(n,eps)] = (1-eps p)^(M-2) [(1-eps p)^2
    - 2 eps M p (1-eps p) + eps^2 M (M-1) p^2 / 2], M = N-1.
    E[Box] = 4 eps rho [ -phi(0,0)/2 + eps N <G(p) phi>_square ]."""
    N = int(round(rho * L * L))
    M = N - 1
    xs, ws = gl_nodes(order)
    h = L / panels
    nodes = []
    for k in range(panels):
        a = -L + k * h
        for x, w in zip(xs, ws):
            nodes.append((a + 0.5 * h * (x + 1), 0.5 * h * w))
    s = 0.0
    r2 = math.sqrt(2.0)
    for u, wu in nodes:
        for v, wv in nodes:
            p = u * v / (L * L)
            q = 1 - eps * p
            G = q ** (M - 2) * (q * q - 2 * eps * M * p * q + 0.5 * eps * eps * M * (M - 1) * p * p)
            s += wu * wv * G * phi((u + v) / r2, (u - v) / r2)
    avg = s / (L * L)
    return 4 * eps * rho * (-0.5 * phi(0.0, 0.0) + eps * N * avg)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dir', required=True)
    ap.add_argument('--reimpl-out', required=True)
    ap.add_argument('--hist-out', required=True)
    a = ap.parse_args()
    D = a.dir
    doc = open(DOC, encoding='utf-8').read().splitlines()

    # ---- control (PREREG §2)
    lines = ['# Control: reimplementation at archived seeds vs historical binary vs document tables']
    re_txt = [l for l in open(a.reimpl_out) if not l.startswith('MR,')]
    hi_txt = open(a.hist_out).readlines()
    same = re_txt == hi_txt
    lines.append('printed output of reimplementation == historical binary (byte-identical, all lines): %s' % same)
    mr = mr_lines(a.reimpl_out)
    v1, v2, v3 = mr['1'], mr['2'], mr['3']
    full = {'rest_dtp': v1[0], 'rest_dtm': v1[1], 'rest_ratio': v1[2], 'boost_dtp': v1[3], 'boost_dtm': v1[4],
            'boost_ratio': v1[5], 'f2': v2[0], 'd2': v2[1], 'f3': v2[2], 'd3': v2[3], 'f4': v2[4], 'd4': v2[5],
            'L20': v2[6], 'L40': v2[7], 'L60': v2[8], 'L120': v2[9],
            'quad': v3[0], 'light': v3[2], 'mass_rest': v3[4], 'mass_boost': v3[6]}
    ctrl_ok = {'1': same, '2': same, '3': same}
    test_of = lambda k: '1' if k in ('rest_dtp', 'rest_dtm', 'rest_ratio', 'boost_dtp', 'boost_dtm', 'boost_ratio') else (
        '3' if k in ('quad', 'light', 'mass_rest', 'mass_boost') else '2')
    for k, s in ARCH.items():
        sign = s.startswith('+') or s.startswith('-')
        rep = fmt(full[k], NDIG[k], sign=sign and test_of(k) == '3')
        in_doc = s.lstrip('+') in doc[DOC_LINE[k] - 1]
        ok = (rep == s) and in_doc
        ctrl_ok[test_of(k)] &= ok
        lines.append('%-11s doc=%-9s reimpl=%-9s doc_line=%d present=%s match=%s' % (k, s, rep, DOC_LINE[k], in_doc, ok))
    # r1 (review F-05): every decimal number in the historical document table rows (lattice row, exact f(d),
    # tau_emerg, tau_emerg/tau, BDJ column, E2-3 errors and exact Box values) must occur as a token of the
    # printed output (which is byte-identical between reimplementation and historical binary when same=True).
    # Agreement-column entries of the form '1.0\sigma' are derived prose, not printed output, and are skipped.
    num_re = re.compile(r'[+-]?\d+\.\d+')
    # r2 (review R1-04): tokens are scoped per test. The printed output is split at the '=== TEST E2-k' header
    # lines, and each test's document rows are checked only against that test's own output block, so a token
    # missing from one test's block cannot be masked by the same token printed by another test.
    blocks = {'1': [], '2': [], '3': []}
    cur = None
    for l in re_txt:
        m = re.match(r'=== TEST E2-([123])\b', l)
        if m:
            cur = m.group(1)
        if cur is not None:
            blocks[cur].append(l)
    out_tokens = {t: set(x.lstrip('+') for x in num_re.findall(''.join(blocks[t]))) for t in '123'}
    lines.append('# r1 extension (r2: scoped per test block): decimal tokens of each test\'s document table rows '
                 'vs that test\'s printed output block')
    for t, rows in (('1', TABLE_LINES['1']), ('2', TABLE_LINES['2']), ('3', TABLE_LINES['3'])):
        if not blocks[t]:
            ctrl_ok[t] = False
        for ln in rows:
            s = doc[ln - 1]
            toks = [m.group(0) for m in num_re.finditer(s)
                    if not s[m.end():].lstrip().startswith('\\sigma')]
            missing = [x for x in toks if x.lstrip('+') not in out_tokens[t]]
            ctrl_ok[t] &= not missing
            lines.append('doc_line=%d test=E2-%s tokens=%d missing=%s' % (ln, t, len(toks), missing if missing else 'none'))
    for t in '123':
        lines.append('CONTROL E2-%s: %s' % (t, 'REPRODUCED' if ctrl_ok[t] else 'NOT-REPRODUCED'))
    open(os.path.join(D, 'control_comparison.txt'), 'w').write('\n'.join(lines) + '\n')

    # ---- ensembles
    E = {t: read_csv(os.path.join(D, 'ens_e2_%s.csv' % t)) for t in '123'}
    col = lambda t, c: [float(r[c]) for r in E[t]]
    summ = [['item', 'K', 'mean', 'sd', 'se', 'q025', 'q975', 'archived', 'arch_quantile', 'typicality']]
    verd = [['id', 'item', 'rule', 'value', 'verdict']]
    consrows = [['id', 'K', 'mean', 'expect', 'se', 'z', 'verdict']]

    def typ(t, c):
        x = col(t, c)
        K = len(x)
        arch = float(ARCH[c])
        lo = sum(1 for y in x if y < arch) / K
        hi = sum(1 for y in x if y > arch) / K
        ties = sum(1 for y in x if y == arch) / K
        sx = sorted(x)
        q025, q975 = sx[int(0.025 * K)], sx[int(math.ceil(0.975 * K)) - 1]
        v = 'ATYPICAL' if (lo > 0.975 or hi > 0.975) else 'TYPICAL'
        m, sd = st.mean(x), st.stdev(x)
        summ.append([c, K, '%.6g' % m, '%.6g' % sd, '%.3g' % (sd / math.sqrt(K)), '%.6g' % q025, '%.6g' % q975,
                     ARCH[c], '%.4f' % (lo + 0.5 * ties), v])
        verd.append(['T-' + c, 'archived %s=%s position in seed ensemble' % (c, ARCH[c]), 'PREREG 5 TYPICAL/ATYPICAL',
                     'quantile %.4f' % (lo + 0.5 * ties), v if ctrl_ok[t] else 'NOT-USED (control failed)'])

    for c in ['rest_dtp', 'rest_dtm', 'rest_ratio', 'boost_dtp', 'boost_dtm', 'boost_ratio']:
        typ('1', c)
    for c in ['d2', 'd3', 'd4', 'L20', 'L40', 'L60', 'L120']:
        typ('2', c)
    for c in ['quad', 'light', 'mass_rest', 'mass_boost']:
        typ('3', c)

    def cons(idn, item, x, expect, t, note=''):
        K = len(x)
        m, se = st.mean(x), st.stdev(x) / math.sqrt(K)
        z = (m - expect) / se
        v = 'CONSISTENT' if abs(m - expect) <= 3 * se else 'INCONSISTENT'
        consrows.append([idn, K, '%.6g' % m, '%.6g' % expect, '%.3g' % se, '%+.2f' % z, v])
        verd.append([idn, item, 'PREREG 5 |mean-exp|<=3SE' + note,
                     'mean=%.6g exp=%.6g se=%.3g z=%+.2f' % (m, expect, se, z),
                     v if ctrl_ok[t] else 'NOT-USED (control failed)'])
        return v

    # E2-1
    r1 = []
    for side in ('dtp', 'dtm'):
        d = [b - r for b, r in zip(col('1', 'boost_' + side), col('1', 'rest_' + side))]
        r1.append(cons('C-E2-1-paired-' + side, 'boost minus rest <%s> (paired)' % side, d, 0.0, '1'))
    for fr in ('rest', 'boost'):
        lr = [math.log(x) for x in col('1', fr + '_ratio')]
        r1.append(cons('C-E2-1-lnratio-' + fr, 'ln(%s ratio)' % fr, lr, 0.0, '1'))
    # E2-2a
    f0 = lambda d: math.gamma(d + 1) * math.gamma(d / 2) / (4 * math.gamma(1.5 * d))
    for d in (2, 3, 4):
        cons('C-E2-2-f%d' % d, 'f_meas d=%d vs f0(d)' % d, col('2', 'f%d' % d), f0(d), '2')
        x = col('2', 'd%d' % d)
        summ.append(['dMM_bias_d%d' % d, len(x), '%.6g' % (st.mean(x) - d), '%.6g' % st.stdev(x),
                     '%.3g' % (st.stdev(x) / math.sqrt(len(x))), '', '', '', '', 'descriptive'])
    # E2-2b
    M1 = -1.7711
    for tau in (20, 40, 60, 120):
        N = int(round(0.5 * tau * tau))
        cons('C-E2-2-L%d' % tau, 'E[L_max] N=%d vs 2sqrtN+M1 N^(1/6)' % N, col('2', 'L%d' % tau),
             2 * math.sqrt(N) + M1 * N ** (1 / 6), '2')
    # E2-3
    m_, b_, g_ = 0.12, 0.80, 1 / math.sqrt(1 - 0.64)
    fields = {
        'quad': (lambda t, x: 0.5 * (t * t - x * x), -2.0),
        'light': (lambda t, x: math.cos(0.20 * (t - x)), 0.0),
        'mass_rest': (lambda t, x: math.cos(m_ * t), m_ * m_),
        'mass_boost': (lambda t, x: math.cos(m_ * g_ * (t - b_ * x)), m_ * m_),
    }
    qlines = ['# Exact finite-setup expectation of the E2-3 estimator by composite Gauss-Legendre quadrature',
              '# field, panels=24 (order 8), panels=48 (order 8), |diff|, continuum Box phi']
    qv = {}
    qcsv = [['field', 'panels24', 'panels48', 'absdiff', 'continuum']]
    for k, (phi, ex) in fields.items():
        a24 = e2_3_expectation(phi, 24)
        a48 = e2_3_expectation(phi, 48)
        qv[k] = a48
        qlines.append('%s %.10f %.10f %.2e %+.4f' % (k, a24, a48, abs(a24 - a48), ex))
        qcsv.append([k, '%.7f' % a24, '%.7f' % a48, '%.2e' % abs(a24 - a48), '%+.4f' % ex])
    open(os.path.join(D, 'e2_3_quadrature.txt'), 'w').write('\n'.join(qlines) + '\n')
    s1 = []
    for k, (phi, ex) in fields.items():
        s1.append(cons('C-E2-3-cont-' + k, 'E2-3 %s mean vs continuum Box phi' % k, col('3', k), ex, '3'))
        cons('C-E2-3-quad-' + k, 'E2-3 %s mean vs exact finite-setup expectation' % k, col('3', k), qv[k], '3')
    dd = [b - r for b, r in zip(col('3', 'mass_boost'), col('3', 'mass_rest'))]
    s1.append(cons('C-E2-3-boost-minus-rest-0', 'massive wave boost minus rest (paired) vs 0', dd, 0.0, '3'))
    cons('C-E2-3-boost-minus-rest-quad', 'massive wave boost minus rest (paired) vs quadrature difference', dd,
         qv['mass_boost'] - qv['mass_rest'], '3')
    # interpretive sentences
    srcs = open(SRC).read()
    multi_field = bool(re.search(r'c_g|c_gamma|photon|graviton', srcs))
    verd.append(['S1', "'recovers exact Lorentz-invariant d'Alembertian'", 'PREREG 5 S1', 'E2-3 items',
                 'SUPPORTED' if ctrl_ok['3'] and all(v == 'CONSISTENT' for v in s1) else 'UNSUPPORTED'])
    verd.append(['S2', "'naturally protects c_g = c_gamma'", 'PREREG 5 S2 (code inspection)',
                 'multi-field propagation in code: %s' % multi_field, 'NOT-ASSESSED' if multi_field else 'UNSUPPORTED'])
    verd.append(['S3', "'no preferred frame' (ensemble property of supplied sprinkling)", 'PREREG 5 S3', 'E2-1 items',
                 'SUPPORTED' if ctrl_ok['1'] and all(v == 'CONSISTENT' for v in r1) else 'UNSUPPORTED'])
    verd.append(['S4', 'everpresent-Lambda row; entanglement material', 'out of scope', '-', 'NOT-ASSESSED'])
    for t in '123':
        verd.insert(1, ['CTRL-E2-%s' % t, 'archived-seed re-execution', 'PREREG 2', 'see control_comparison.txt',
                        'REPRODUCED' if ctrl_ok[t] else 'NOT-REPRODUCED'])
    with open(os.path.join(D, 'ensemble_summary.csv'), 'w', newline='') as fh:
        csv.writer(fh, lineterminator='\n').writerows(summ)
    with open(os.path.join(D, 'consistency.csv'), 'w', newline='') as fh:
        csv.writer(fh, lineterminator='\n').writerows(consrows)
    with open(os.path.join(D, 'e2_3_quadrature.csv'), 'w', newline='') as fh:
        csv.writer(fh, lineterminator='\n').writerows(qcsv)
    with open(os.path.join(D, 'verdicts.csv'), 'w', newline='') as fh:
        csv.writer(fh, lineterminator='\n').writerows(verd)
    for r in verd:
        print(' | '.join(str(x) for x in r))


if __name__ == '__main__':
    main()
