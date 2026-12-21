#!/usr/bin/env python3
"""Mechanical comparison for the B4k step-3c re-execution (task t1221-0eef92), implementing PREREG.md R2, R3, R5.  Stdlib only.

    python3 -I sim/lab/b4k/reexec_step3c_t1221-0eef92/compare.py

Reads only committed files: the reference data/lab/b4k/step3c/{bracket.csv,checks.csv,summary.txt,SHA256SUMS.txt} and the
re-run record data/lab/b4k/reexec_step3c-t1221-0eef92/{bracket.csv,checks.csv,summary.txt,scratch_hashes.txt,runs.json,
archive_check_*.txt}.  Writes cmp_*.txt and verdicts.csv into the record directory.
Rows/lines of a compared file that are produced by a phase that timed out / failed are NOT-DETERMINED (R3); an item made of
several rows is DIFFERS if any determined row differs, else NOT-DETERMINED if any row is, else IDENTICAL.
"""
import csv, io, json, os, re, sys

REF = 'data/lab/b4k/step3c'
NEW = 'data/lab/b4k/reexec_step3c-t1221-0eef92'
TIMING_COLS = ('seconds_lo', 'seconds_hi')                       # T1
T2 = re.compile(r'seconds [0-9.\-]+/[0-9.\-]+')                   # T2
EXPORT = {'A': ('k0_export_w900_r60_h01.txt', '1b14b1d4744066720fa432cc64bc16abbf48eefd446dcb6e6ebdb7213c71181c'),
          'B': ('k0_export_w300_r60_h01.txt', 'cf2ca27fe3f14e3a9916aab3bd66d2f42e3b4df5946081b136b98e5de27cdb01')}
ID, DIF, ND = 'IDENTICAL', 'DIFFERS', 'NOT-DETERMINED'


def rd(p):
    return open(p, encoding='utf-8').read()


def rows(p):
    return list(csv.reader(io.StringIO(rd(p))))


def hashes(p):
    out = {}
    for ln in rd(p).splitlines():
        if ln and not ln.startswith('#'):
            h, name = ln.split(None, 1)
            out[name.strip()] = h
    return out


def combine(rs):
    if DIF in rs:
        return DIF
    if ND in rs:
        return ND
    return ID


def main():
    runs = {r['phase']: r for r in json.load(open(os.path.join(NEW, 'runs.json')))}
    def phase_ok(ph):
        r = runs.get(ph)
        return bool(r) and r.get('exit_code') == 0 and not r.get('timed_out') and 'not_started' not in r
    integrity = all(r.get('prereg_ok_start') and r.get('prereg_ok_end') for r in runs.values()) and len(runs) == 4
    arch = {w: rd(os.path.join(NEW, 'archive_check_%s.txt' % w)) for w in ('before', 'after')}
    arch_ok = all(t.count(': OK') == 3 and 'exit 0' in t for t in arch.values())
    prep_ok, fin_ok = phase_ok('prep'), phase_ok('finish')
    set_ok = {'A': prep_ok and phase_ok('A') and fin_ok, 'B': prep_ok and phase_ok('B') and fin_ok}

    rb, nb = rows(os.path.join(REF, 'bracket.csv')), rows(os.path.join(NEW, 'bracket.csv'))
    rc_, nc = rd(os.path.join(REF, 'checks.csv')), rd(os.path.join(NEW, 'checks.csv'))
    rs, ns = rd(os.path.join(REF, 'summary.txt')).splitlines(), rd(os.path.join(NEW, 'summary.txt')).splitlines()
    rh, nh = hashes(os.path.join(REF, 'SHA256SUMS.txt')), hashes(os.path.join(NEW, 'scratch_hashes.txt'))
    hdr = rb[0]
    rbd = {r[0]: dict(zip(hdr, r)) for r in rb[1:]}
    nbd = {r[0]: dict(zip(nb[0], r)) for r in nb[1:]} if nb and nb[0] == hdr else {}
    rck = {(r[0], r[1]): r for r in rows(os.path.join(REF, 'checks.csv'))[1:]}
    nck = {(r[0], r[1]): r for r in rows(os.path.join(NEW, 'checks.csv'))[1:]}

    V = []   # (item, setting, reference, observed, result, note)

    def item(name, k, ref, obs, determined, note=''):
        V.append((name, k, ref, obs, (ID if ref == obs else DIF) if determined else ND, note))

    # I1 self-test (prep)
    st_key = [x for x in rck if x[0].startswith('pencil self-test')][0]
    item('I1 selftest', 'all', rck[st_key][4] + ' + PENCIL SELF-TEST: PASS',
         (nck.get(st_key, ['', '', '', '', 'missing'])[4]) + (' + PENCIL SELF-TEST: PASS' if 'PENCIL SELF-TEST: PASS' in ns else ' + line missing'),
         prep_ok and fin_ok)
    for k in ('A', 'B'):
        ep = [x for x in rck if x[0].startswith('end points') and x[1] == k][0]
        mg = [x for x in rck if x[0].startswith('matrix gate') and x[1] == k][0]
        bref, bnew = rbd[k], nbd.get(k, {})
        f = lambda d, cols: '|'.join(d.get(c, 'missing') for c in cols)
        item('I2 endpoints', k, '|'.join(rck[ep][2:5]) + '|' + f(bref, ('lam_lo_hex', 'lam_hi_hex', 'lam_lo', 'lam_hi')),
             '|'.join(nck.get(ep, ['', '', 'missing', '', ''])[2:5]) + '|' + f(bnew, ('lam_lo_hex', 'lam_hi_hex', 'lam_lo', 'lam_hi')),
             prep_ok and fin_ok)
        item('I3 matrix gate', k, '|'.join(rck[mg][2:5]), '|'.join(nck.get(mg, ['', '', 'missing', '', ''])[2:5]), prep_ok and fin_ok)
        fn, rec = EXPORT[k]
        item('I4 export hash', k, rec + ' (recorded: ' + rh.get(fn, 'missing') + ')', nh.get(fn, 'missing') + ' (recorded: ' + rh.get(fn, 'missing') + ')',
             prep_ok and fin_ok, fn)
        item('I5 n_neg/sign detQ', k, f(bref, ('n_neg_lo', 'n_neg_hi', 'signdetQ_lo', 'signdetQ_hi')),
             f(bnew, ('n_neg_lo', 'n_neg_hi', 'signdetQ_lo', 'signdetQ_hi')), set_ok[k],
             '' if set_ok[k] else 'phase %s timed out / failed (runs.json): operational, not evidence about the bracket' % k)
        item('I6 outcome', k, bref['outcome'], bnew.get('outcome', 'missing'), set_ok[k], '' if set_ok[k] else 'operational (phase %s)' % k)
        item('I7 eigenvalue location (statement)', k, bref['statement'], bnew.get('statement', 'missing'), set_ok[k],
             '' if set_ok[k] else 'operational (phase %s)' % k)
        item('I8 dgeev vs location', k, f(bref, ('dgeev_vs_location', 'dgeev_mag', 'dgeev_type')),
             f(bnew, ('dgeev_vs_location', 'dgeev_mag', 'dgeev_type')), set_ok[k],
             '' if set_ok[k] else 'operational (phase %s); dgeev_mag/type are frozen step-3b inputs' % k)

    # C1 checks.csv byte identity (prep + finish only)
    c1 = ID if rc_ == nc else DIF
    if not (prep_ok and fin_ok):
        c1 = ND
    V.append(('C1 checks.csv byte identity', 'all', 'sha256 ' + rh.get('checks.csv', ''), 'sha256 ' + nh.get('checks.csv', ''), c1, ''))
    with open(os.path.join(NEW, 'cmp_checks.txt'), 'w') as fo:
        fo.write('C1 checks.csv: reference %s vs re-run %s -> %s\n' % (rh.get('checks.csv'), nh.get('checks.csv'), c1))

    # C2 bracket.csv every non-T1 cell
    lines, sub = [], []
    if not nb or nb[0] != hdr or len(nb) != len(rb):
        sub.append(DIF if fin_ok else ND)
        lines.append('header/row count: reference %d rows, re-run %d rows, header equal %s' % (len(rb), len(nb), bool(nb) and nb[0] == hdr))
    for k in ('A', 'B'):
        bref, bnew = rbd[k], nbd.get(k, {})
        diffs = [c for c in hdr if c not in TIMING_COLS and bref.get(c) != bnew.get(c)]
        tdiff = ['%s %s->%s' % (c, bref.get(c), bnew.get(c)) for c in TIMING_COLS if bref.get(c) != bnew.get(c)]
        r = (DIF if diffs else ID) if set_ok[k] else ND
        sub.append(r)
        lines.append('row %s: %s; non-timing cells differing: %s; timing (T1, excluded) differences: %s' % (
            k, r, '; '.join('%s: %r -> %r' % (c, bref.get(c), bnew.get(c)) for c in diffs) or 'none', ', '.join(tdiff) or 'none'))
    c2 = combine(sub)
    V.append(('C2 bracket.csv non-timing cells', 'all', 'rows A,B', ' / '.join(s for s in sub), c2, 'per-row results; see cmp_bracket.txt'))
    with open(os.path.join(NEW, 'cmp_bracket.txt'), 'w') as fo:
        fo.write('\n'.join(lines + ['C2 -> %s' % c2]) + '\n')

    # C3 summary.txt after T2 mask
    lines, sub = [], []
    if len(rs) != len(ns):
        sub.append(DIF if fin_ok else ND)
        lines.append('line count: reference %d, re-run %d' % (len(rs), len(ns)))
    for i, (a, b) in enumerate(zip(rs, ns)):
        ma, mb = T2.sub('seconds <T>', a), T2.sub('seconds <T>', b)
        k = 'B' if a.startswith('BRACKET #B') else ('A' if a.startswith('BRACKET #A') else None)
        det = (set_ok[k] if k else (prep_ok and fin_ok))
        r = (ID if ma == mb else DIF) if det else ND
        sub.append(r)
        lines.append('line %d [%s]: %s%s%s' % (i + 1, a[:24], r, '' if ma == mb else '\n   ref: %s\n   new: %s' % (ma, mb),
                                               '' if a == b else '\n   (raw lines differ; T2 tokens: %s vs %s)' % (T2.findall(a), T2.findall(b))))
    c3 = combine(sub)
    V.append(('C3 summary.txt non-timing tokens', 'all', '%d lines' % len(rs), ' / '.join(sub), c3, 'per-line results; see cmp_summary.txt'))
    with open(os.path.join(NEW, 'cmp_summary.txt'), 'w') as fo:
        fo.write('\n'.join(lines + ['C3 -> %s' % c3]) + '\n')

    # R4 timing diagnostics (not binding)
    with open(os.path.join(NEW, 'cmp_scratch_hashes.txt'), 'w') as fo:
        fo.write('R4 information only (timing-dependent per PREREG R2 T3/T4/T6 unless noted)\n')
        for name in sorted(set(rh) | set(nh)):
            tag = ('BINDING (I4)' if name.startswith('k0_export') else 'BINDING (C1, byte identity)' if name == 'checks.csv'
                   else 'timing-dependent, not binding')
            fo.write('%-32s ref %s  new %s  %s  [%s]\n' % (name, rh.get(name, '-' * 8)[:16], nh.get(name, 'absent')[:16],
                                                          'equal' if rh.get(name) == nh.get(name) else 'differ', tag))
        for ph in ('prep', 'A', 'B', 'finish'):
            r = runs.get(ph, {})
            fo.write('phase %-6s wall %s s exit %s timed_out %s cap %s\n' % (ph, r.get('wall_seconds'), r.get('exit_code'), r.get('timed_out'), r.get('cap_seconds')))

    # R5 governing verdict
    res = [v[4] for v in V]
    byte = all(rd(os.path.join(REF, f)) == rd(os.path.join(NEW, f)) for f in ('bracket.csv', 'checks.csv', 'summary.txt'))
    if not integrity or not arch_ok:
        overall, why = 'NOT-DETERMINED', 'R5.1 integrity (prereg ok %s, archive ok %s)' % (integrity, arch_ok)
    elif DIF in res:
        overall, why = 'NOT-REPRODUCED', 'R5.2: %d item(s) DIFFERS' % res.count(DIF)
    elif ND in res:
        overall, why = 'NOT-DETERMINED', 'R5.3 operational: %d item(s) NOT-DETERMINED, 0 DIFFERS' % res.count(ND)
    elif byte:
        overall, why = 'REPRODUCED-BYTE-IDENTICAL', 'R5.4'
    else:
        overall, why = 'REPRODUCED-WITHIN-TOLERANCE', 'R5.5: differences confined to T1-T6'
    with open(os.path.join(NEW, 'verdicts.csv'), 'w', newline='') as fo:
        w = csv.writer(fo, lineterminator='\n')
        w.writerow(['item', 'setting', 'reference', 'observed', 'result', 'note'])
        for v in V:
            w.writerow(v)
        w.writerow(['OVERALL', 'all', 'PREREG R5', why, overall, 'counts: IDENTICAL %d, DIFFERS %d, NOT-DETERMINED %d' % (
            res.count(ID), res.count(DIF), res.count(ND))])
    for v in V:
        print('%-36s %-3s %s' % (v[0], v[1], v[4]))
    print('OVERALL %s (%s)' % (overall, why))
    return 0


if __name__ == '__main__':
    sys.exit(main())
