#!/usr/bin/env python3
"""D2 r24 / D1 r17 (task t1222-d23a88): independent re-check of the t1222-755f26 findings
against committed data only. No physical quantity is newly computed; only committed ensemble
rows and summaries are re-read and re-aggregated. Writes the log to stdout; exit 0 iff all
re-checks agree with the audit's stated values.

Usage: python3 -I sim/lab/d2_report/r24_s6_s10-t1222-d23a88/recheck.py > data/lab/d2_report/r24_s6_s10-t1222-d23a88/recheck.log
"""
import csv, json, math, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
S6 = os.path.join(ROOT, 'data/lab/d2_report/section6')
AX = os.path.join(ROOT, 'data/lab/e2_xverify_t1222-755f26')
fails = []


def rows(p):
    with open(p, newline='') as f:
        return list(csv.DictReader(f))


def check(tag, ok, msg):
    print('%s %s: %s' % ('ok  ' if ok else 'FAIL', tag, msg))
    if not ok:
        fails.append(tag)


# (i) A1: typicality of printed archived ordering fractions (PREREG line 37 rule)
hist = open(os.path.join(S6, 'historical_binary_output_O3.txt')).read()
arch = {}
for d, val in re.findall(r'True d = (\d) .*?f_meas = ([0-9.]+)', hist):
    arch[d] = float(val)
ens2 = rows(os.path.join(S6, 'ens_e2_2.csv'))
K2 = len(ens2)
check('A1-K', K2 == 400, 'E2-2 ensemble size %d' % K2)
expect_q = {'2': 0.5725, '3': 0.235, '4': 0.1325}
expect_cnt = {'2': (229, 171), '3': (94, 306), '4': (53, 347)}
for d in ('2', '3', '4'):
    a = arch[d]
    xs = [float(r['f' + d]) for r in ens2]
    lo = sum(x < a for x in xs); hi = sum(x > a for x in xs); ties = K2 - lo - hi
    q = (lo + 0.5 * ties) / K2
    lab = 'ATYPICAL' if (lo / K2 > 0.975 or hi / K2 > 0.975) else 'TYPICAL'
    check('A1-f%s' % d, (lo, hi) == expect_cnt[d] and abs(q - expect_q[d]) < 1e-12 and lab == 'TYPICAL',
          'archived %.6f below %d above %d ties %d quantile %.4f -> %s' % (a, lo, hi, ties, q, lab))
# cross-check against the audit's verdicts.csv rows
av = {r['id']: r for r in rows(os.path.join(AX, 'verdicts.csv'))}
for d in ('2', '3', '4'):
    r = av['T-f%s' % d]
    check('A1-audit-f%s' % d, r['recomputed'] == 'TYPICAL' and r['original'] == 'unlisted',
          'audit row %s: %s / %s / %s' % (r['id'], r['recomputed'], r['original'], r['inputs']))
# full-precision archived values (reimpl MR row) give the same labels?
mr = [l for l in open(os.path.join(S6, 'reimpl_archived_seeds_O3.txt')) if l.startswith('MR,2,')]
if mr:
    p = mr[0].strip().split(',')
    fp = {'2': float(p[3]), '3': float(p[5]), '4': float(p[7])}
    for d in ('2', '3', '4'):
        xs = [float(r['f' + d]) for r in ens2]
        lo = sum(x < fp[d] for x in xs); hi = sum(x > fp[d] for x in xs)
        q = (lo + 0.5 * (K2 - lo - hi)) / K2
        print('info A1-fullprec-f%s: archived %.17g below %d above %d quantile %.4f' % (d, fp[d], lo, hi, q))

# (ii) A2: mean d_MM - d and f z-values
for d in ('2', '3', '4'):
    b = sum(float(r['d' + d]) for r in ens2) / K2 - int(d)
    check('A2-bias%s' % d, ('%+.4f' % b) in {'2': '-0.0002', '3': '+0.0015', '4': '+0.0008'}[d],
          'mean d_MM-d = %+.6f (rounds %+.4f)' % (b, b))
cons = {r['id']: r for r in rows(os.path.join(S6, 'consistency.csv'))}
for d, z in (('2', '+0.31'), ('3', '-0.64'), ('4', '+0.03')):
    check('A2-z-f%s' % d, cons['C-E2-2-f%s' % d]['z'] == z and cons['C-E2-2-f%s' % d]['verdict'] == 'CONSISTENT',
          'consistency.csv z=%s' % cons['C-E2-2-f%s' % d]['z'])

# (iii) A3: frozen K=400 paired boost-minus-rest from raw ensemble
ens3 = rows(os.path.join(S6, 'ens_e2_3.csv'))
K3 = len(ens3)
dif = [float(r['mass_boost']) - float(r['mass_rest']) for r in ens3]
m = sum(dif) / K3
se = math.sqrt(sum((x - m) ** 2 for x in dif) / (K3 - 1) / K3)
z0 = m / se
c0 = cons['C-E2-3-boost-minus-rest-0']
check('A3-K400', K3 == 400 and '%+.2f' % z0 == c0['z'] == '+3.27' and c0['verdict'] == 'INCONSISTENT'
      and abs(z0) > 3, 'K=%d mean %.6g SE %.6g z %+.4f; consistency.csv z=%s %s (frozen)' % (K3, m, se, z0, c0['z'], c0['verdict']))
cq = cons['C-E2-3-boost-minus-rest-quad']
check('A3-K400-quad', cq['z'] == '+1.51' and cq['verdict'] == 'CONSISTENT', 'vs exact finite value z=%s %s' % (cq['z'], cq['verdict']))

# (iv) A3/A4: independent K=200 classification from mc_summary.csv, 3-SE rule
mc = {r['field']: r for r in rows(os.path.join(AX, 'mc_summary.csv'))}
br = mc['boost-rest']
zf = (float(br['mean']) - float(br['finite'])) / float(br['SE'])
zc = (float(br['mean']) - float(br['continuum'])) / float(br['SE'])
check('A3-K200-zero', '%+.2f' % zc == '+2.66' and abs(zc) <= 3, 'z vs zero %+.4f -> %s' % (zc, 'CONSISTENT' if abs(zc) <= 3 else 'INCONSISTENT'))
check('A3-K200-finite', '%+.2f' % zf == '+1.49' and abs(zf) <= 3, 'z vs exact finite %+.4f -> %s' % (zf, 'CONSISTENT' if abs(zf) <= 3 else 'INCONSISTENT'))
check('A3-K200-finite-sign', float(br['finite']) > 0, 'exact finite boost-minus-rest %.8f' % float(br['finite']))
for fld, c400 in (('light', 'C-E2-3-cont-light'), ('rest', 'C-E2-3-cont-mass_rest'), ('boost', 'C-E2-3-cont-mass_boost'), ('quad', 'C-E2-3-cont-quad')):
    r = mc[fld]
    z = (float(r['mean']) - float(r['continuum'])) / float(r['SE'])
    lab200 = 'CONSISTENT' if abs(z) <= 3 else 'INCONSISTENT'
    check('A4-%s' % fld, lab200 == cons[c400]['verdict'],
          'K=200 vs continuum z %+.2f %s; K=400 %s %s' % (z, lab200, cons[c400]['z'], cons[c400]['verdict']))

# (v) A6: quadrature agreement
q = [r for r in rows(os.path.join(AX, 'quadrature.csv')) if r['panels'] == '2048' and r['middle'] == '-2'][0]
gq = {r['field']: r for r in rows(os.path.join(S6, 'e2_3_quadrature.csv'))}
for a, b in (('quad', 'quad'), ('light', 'light'), ('rest', 'mass_rest'), ('boost', 'mass_boost')):
    check('A6-%s' % a, '%.7f' % float(q[a]) == gq[b]['panels48'], 'Simpson %.10f vs GL %s' % (float(q[a]), gq[b]['panels48']))
check('A6-diff', '%.8f' % (-float(q['rest_minus_boost'])) == '0.00081728', 'boost minus rest %.11f' % (-float(q['rest_minus_boost'])))

# (vi) A7: S-labels
for k, v in (('S1', 'UNSUPPORTED'), ('S2', 'UNSUPPORTED'), ('S3', 'SUPPORTED'), ('S4', 'NOT-ASSESSED')):
    check('A7-%s' % k, av[k]['recomputed'] == v == av[k]['original'], '%s %s/%s' % (k, av[k]['recomputed'], av[k]['original']))
moved = [r['id'] for r in av.values() if r['original'] not in ('unlisted',) and r['recomputed'] != r['original']]
check('A7-nolabelmoved', not moved, 'audit labels that differ from original: %s' % (moved or 'none'))
fd = {r['entry']: r['verdict'] for r in rows(os.path.join(AX, 'findings.csv'))}
print('info findings.csv: ' + ', '.join('%s=%s' % kv for kv in sorted(fd.items())))

# (vii) record binding fields
cf = open(os.path.join(AX, 'cmp_files.txt')).read()
check('B3-cmp', 'overall REPRODUCED-BYTE-IDENTICAL' in cf and cf.count('REPRODUCED-BYTE-IDENTICAL') == 9 and 'O2-IDENTICAL' in cf,
      'E2 replay: 8 files + overall REPRODUCED-BYTE-IDENTICAL, O2-IDENTICAL')
g3 = {(r['item'], r['setting']): r for r in rows(os.path.join(ROOT, 'data/lab/b4k/reexec_step3c-t1221-0eef92/verdicts.csv'))}
ov = g3[('OVERALL', 'all')]
check('B1-G3', ov['result'] == 'NOT-DETERMINED' and 'IDENTICAL 12, DIFFERS 0, NOT-DETERMINED 6' in ov['note'], 'OVERALL %s; %s' % (ov['result'], ov['note']))
nd = sorted(k for k, r in g3.items() if r['result'] == 'NOT-DETERMINED' and k[0] != 'OVERALL')
print('info B1 NOT-DETERMINED items: %s' % nd)
check('B1-G3-A', all(g3[(i, 'A')]['result'] == 'IDENTICAL' for i in ('I5 n_neg/sign detQ', 'I6 outcome', 'I7 eigenvalue location (statement)', 'I8 dgeev vs location')), '#A I5-I8 IDENTICAL')
b6 = rows(os.path.join(ROOT, 'data/lab/b6d/reexec_stage1_2a-t1221-6e3d9b/verdicts.csv'))
gov = {r['family']: r['verdict'] for r in b6 if r['item'] == 'GOVERNING'}
nb = sum(1 for r in b6 if r['binding'] == '1' and r['item'] != 'GOVERNING')
check('B2-B6d', gov == {'stage1': 'REPRODUCED-BYTE-IDENTICAL', 'stage2a': 'REPRODUCED-BYTE-IDENTICAL'} and nb == 13,
      'governing %s; %d binding items' % (gov, nb))

# (viii) review records
rr = os.path.join(ROOT, 'docs/research/review-records')
for t in ('t1221-0eef92', 't1221-ce8775', 't1221-6e3d9b', 't1221-2888a9', 't1222-755f26'):
    d = os.path.join(rr, t)
    if os.path.isdir(d):
        v = [json.load(open(os.path.join(d, f))).get('verdict') for f in sorted(os.listdir(d)) if f.endswith('.json')]
        print('info review record %s: %s' % (t, v))
    else:
        print('info review record %s: ABSENT from snapshot' % t)

print('RECHECK: %s (%d failures)' % ('PASS' if not fails else 'FAIL', len(fails)))
sys.exit(1 if fails else 0)
