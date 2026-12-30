#!/usr/bin/env python3
"""Compare checker and independent tally (r2, fail-closed). Usage: compare.py <checks.csv> <tally.csv> <verdicts.csv>
r2 (review F1/F2): the checker's record set must equal exactly the set expected from verdicts.csv and the tally
(per-unit K7/K1 records, per-proposal K1/K2/K3/K9 and K4/K5/K8 per qualifier, one K6 record per pinned path plus
K6:manifest-complete, K7:nine-units, M5, OVERALL), with no duplicates. OVERALL must be PASS and consistent with
the other records. Per unit, every checker family K1-K5, K7, K8, K9 is compared with the tally's re-derivation;
K6 is compared per pinned path; the recorded verdict is compared with the tally's evidence-derived verdict.
Exit 1 on any disagreement, missing, extra or duplicate record."""
import csv, sys
from collections import Counter

ch = list(csv.reader(open(sys.argv[1], encoding='utf-8', newline='')))
ta = list(csv.reader(open(sys.argv[2], encoding='utf-8', newline='')))
vr = list(csv.reader(open(sys.argv[3], encoding='utf-8', newline='')))
bad = []
if not ch or ch[0] != ['unit_id', 'check', 'result', 'detail']:
    bad.append('checks-header')
if not ta or ta[0][:13] != ['unit_id', 'derived_verdict', 'has_proposal', 'k1live', 'k7', 'k1', 'k2', 'k3', 'k4',
                            'k5', 'k8', 'k9', 'nq']:
    bad.append('tally-header')
ch, ta, vr = ch[1:], ta[1:], vr[1:]
ve = {r[0]: r[2] for r in vr}
if len(ve) != len(vr) or len(vr) != 9:
    bad.append('verdict-rows')
units = {r[0]: r for r in ta if r[0].startswith('N5-')}
pins = [r for r in ta if r[0] == 'PIN']
if len(units) != len([r for r in ta if r[0].startswith('N5-')]) or set(units) != set(ve):
    bad.append('tally-unit-set')
k6m = [r for r in ta if r[0] == 'ALL' and r[1] == 'k6manifest']
if len(k6m) != 1 or not pins or len({r[1] for r in pins}) != len(pins):
    bad.append('tally-k6-rows')

# expected checker record set
exp = {('ALL', 'K7:nine-units'), ('ALL', 'K6:manifest-complete'), ('ALL', 'M5:one-proposal-per-confirmed'),
       ('ALL', 'OVERALL')} | {('ALL', 'K6:' + r[1]) for r in pins}
for u, verdict in ve.items():
    exp |= {(u, 'K7:one-verdict'), (u, 'K1:unit-live'), (u, 'K7:governing-quote'), (u, 'K7:governing-owned'),
            (u, 'K7:primary-quote')}
    if verdict in ('MISSING-PREMISE-CONFIRMED', 'SEVERITY-DISPUTED'):
        exp.add((u, 'K7:omitted-stated'))
    if verdict == 'MISSING-PREMISE-DISPUTED':
        exp.add((u, 'K7:already-present'))
    t = units.get(u)
    if t and t[2] == 'yes':
        exp |= {(u, 'K1:old-text'), (u, 'K2:insertion-only'), (u, 'K3:covered'), (u, 'K9:bound')}
        exp |= {(u, f'{k}:q{i}') for k in ('K4', 'K5', 'K8') for i in range(int(t[12]))}
got = Counter((r[0], r[1]) for r in ch)
dups = sorted(k for k, n in got.items() if n > 1)
missing, extra = sorted(exp - set(got)), sorted(set(got) - exp)
if dups:
    bad.append(f'duplicate-records:{len(dups)} e.g. {dups[0]}')
if missing:
    bad.append(f'missing-records:{len(missing)} e.g. {missing[0]}')
if extra:
    bad.append(f'extra-records:{len(extra)} e.g. {extra[0]}')
res = {(r[0], r[1]): r[2] for r in ch}
if any(r[2] not in ('PASS', 'FAIL') for r in ch):
    bad.append('result-values')
others_pass = all(r[2] == 'PASS' for r in ch if r[1] != 'OVERALL')
if res.get(('ALL', 'OVERALL')) != 'PASS':
    bad.append('checker-OVERALL-not-PASS')
if (res.get(('ALL', 'OVERALL')) == 'PASS') != others_pass:
    bad.append('OVERALL-inconsistent')


def fam(u, prefixes):
    keys = [k for (uu, k) in res if uu == u and any(k.startswith(p) for p in prefixes)]
    return 'PASS' if keys and all(res[(u, k)] == 'PASS' for k in keys) else 'FAIL'


for u, t in sorted(units.items()):
    if ve.get(u) != t[1]:
        bad.append(f'{u}:verdict {ve.get(u)}!={t[1]}')
    if fam(u, ['K1:unit-live']) != t[3]:
        bad.append(f'{u}:K1-live')
    if fam(u, ['K7:']) != t[4]:
        bad.append(f'{u}:K7')
    has = any(k == 'K1:old-text' for (uu, k) in res if uu == u)
    if (t[2] == 'yes') != has:
        bad.append(f'{u}:proposal-coverage')
    if t[2] == 'yes' and has:
        for i, key in enumerate(('K1:old-text', 'K2:', 'K3:', 'K4:', 'K5:', 'K8:', 'K9:')):
            if fam(u, [key]) != t[5 + i]:
                bad.append(f'{u}:{key.rstrip(":")}')
for r in pins:
    if res.get(('ALL', 'K6:' + r[1])) != r[2]:
        bad.append('K6:' + r[1].rsplit('/', 1)[-1])
if k6m and res.get(('ALL', 'K6:manifest-complete')) != k6m[0][2]:
    bad.append('K6:manifest')
n_cmp = len(exp)
print(f'checker records expected/found: {n_cmp}/{len(ch)}; checker-vs-tally disagreements: {len(bad)}'
      + (' [' + '; '.join(bad[:12]) + ']' if bad else ''))
sys.exit(1 if bad else 0)
