#!/usr/bin/env python3
"""Mechanical comparison for the B4k step-3c #B re-execution (task t1222-5d975e), implementing PREREG.md Q2, Q3, Q5.  Stdlib only.

    python3 -I sim/lab/b4k/reexec_step3c_b_t1222-5d975e/compare.py

Reads only committed files: the reference data/lab/b4k/step3c/{bracket.csv,checks.csv,summary.txt,SHA256SUMS.txt} and the
re-run record data/lab/b4k/reexec_step3c_b-t1222-5d975e/{bracket.csv,checks.csv,summary.txt,scratch_hashes.txt,runs.json,
archive_check_*.txt,code_check_*.txt}.  Writes cmp_*.txt and verdicts.csv into the record directory.
"""
import csv, io, json, os, re, sys

REF = 'data/lab/b4k/step3c'
NEW = 'data/lab/b4k/reexec_step3c_b-t1222-5d975e'
TIMING_COLS = ('seconds_lo', 'seconds_hi')                       # T1
T2 = re.compile(r'seconds [0-9.\-]+/[0-9.\-]+')                   # T2
EXPORT_B = ('k0_export_w300_r60_h01.txt', 'cf2ca27fe3f14e3a9916aab3bd66d2f42e3b4df5946081b136b98e5de27cdb01')
ID, DIF, ND = 'IDENTICAL', 'DIFFERS', 'NOT-DETERMINED'


def rd(p):
    return open(p, encoding='utf-8').read() if os.path.exists(p) else None


def rows(p):
    t = rd(p)
    return list(csv.reader(io.StringIO(t))) if t is not None else []


def hashes(p):
    out = {}
    for ln in (rd(p) or '').splitlines():
        if ln and not ln.startswith('#'):
            h, name = ln.split(None, 1)
            out[name.strip()] = h
    return out


def main():
    runs = {r['phase']: r for r in json.load(open(os.path.join(NEW, 'runs.json')))}

    def phase_ok(ph):
        r = runs.get(ph)
        return bool(r) and r.get('exit_code') == 0 and not r.get('timed_out') and 'not_started' not in r

    order = ['check_before', 'prep', 'B', 'finish', 'check_after']
    integrity = [p for p in order if p not in runs] == [] and all(r.get('prereg_ok_start') and r.get('prereg_ok_end') for r in runs.values())
    arch = {w: rd(os.path.join(NEW, 'archive_check_%s.txt' % w)) or '' for w in ('before', 'after')}
    arch_ok = all(t.count(': OK') == 3 and 'exit 0' in t for t in arch.values())
    code = {w: rd(os.path.join(NEW, 'code_check_%s.txt' % w)) for w in ('before', 'after')}
    code_ok = (code['before'] is not None and code['before'] == code['after']
               and code['before'].rstrip().endswith('__pycache__ present in sim/lab/b4k: False'))
    prep_ok, fin_ok = phase_ok('prep'), phase_ok('finish')
    gate_fail = 'export gate' in runs.get('B', {}).get('not_started', '')   # not operational (t1221 R3)
    b_ok = prep_ok and fin_ok and (phase_ok('B') or gate_fail)

    rb, nb = rows(os.path.join(REF, 'bracket.csv')), rows(os.path.join(NEW, 'bracket.csv'))
    rs = rd(os.path.join(REF, 'summary.txt')).splitlines()
    ns = (rd(os.path.join(NEW, 'summary.txt')) or '').splitlines()
    rh, nh = hashes(os.path.join(REF, 'SHA256SUMS.txt')), hashes(os.path.join(NEW, 'scratch_hashes.txt'))
    hdr = rb[0]
    bref = dict(zip(hdr, [r for r in rb[1:] if r[0] == 'B'][0]))
    bnew = dict(zip(nb[0], [r for r in nb[1:] if r[0] == 'B'][0])) if nb and nb[0] == hdr and any(r[0] == 'B' for r in nb[1:]) else {}
    rck = {(r[0], r[1]): r for r in rows(os.path.join(REF, 'checks.csv'))[1:]}
    nck = {(r[0], r[1]): r for r in rows(os.path.join(NEW, 'checks.csv'))[1:]}
    # an operational NOT RUN in the needed evaluations is NOT-DETERMINED even if the phase exited 0 (Q3).
    # Revision 1 (review F2): when B did not start because the export gate failed, the committed finish still writes
    # 'NOT RUN (operational): no evaluation output'; that note must not override the gate-failure rule (Q1/Q3: DIFFERS).
    if not gate_fail and 'NOT RUN (operational)' in bnew.get('note', '') + bnew.get('statement', ''):
        b_ok = False

    V = []

    def item(name, k, ref, obs, determined, note=''):
        V.append((name, k, ref, obs, (ID if ref == obs else DIF) if determined else ND, note))

    f = lambda d, cols: '|'.join(str(d.get(c, 'missing')) for c in cols)
    st_key = [x for x in rck if x[0].startswith('pencil self-test')][0]
    item('I1 selftest', 'all', rck[st_key][4] + ' + PENCIL SELF-TEST: PASS',
         nck.get(st_key, ['', '', '', '', 'missing'])[4] + (' + PENCIL SELF-TEST: PASS' if 'PENCIL SELF-TEST: PASS' in ns else ' + line missing'),
         prep_ok and fin_ok)
    ep = [x for x in rck if x[0].startswith('end points') and x[1] == 'B'][0]
    mg = [x for x in rck if x[0].startswith('matrix gate') and x[1] == 'B'][0]
    item('I2 endpoints', 'B', '|'.join(rck[ep][2:5]) + '|' + f(bref, ('lam_lo_hex', 'lam_hi_hex', 'lam_lo', 'lam_hi')),
         '|'.join(nck.get(ep, ['', '', 'missing', '', ''])[2:5]) + '|' + f(bnew, ('lam_lo_hex', 'lam_hi_hex', 'lam_lo', 'lam_hi')), prep_ok and fin_ok)
    item('I3 matrix gate', 'B', '|'.join(rck[mg][2:5]), '|'.join(nck.get(mg, ['', '', 'missing', '', ''])[2:5]), prep_ok and fin_ok)
    item('I4 export hash', 'B', EXPORT_B[1] + ' (recorded: ' + rh.get(EXPORT_B[0], 'missing') + ')',
         nh.get(EXPORT_B[0], 'missing') + ' (recorded: ' + rh.get(EXPORT_B[0], 'missing') + ')', prep_ok and fin_ok, EXPORT_B[0])
    opn = '' if b_ok else 'operational (runs.json / NOT RUN note): not evidence about the bracket'
    item('I5 n_neg/sign detQ', 'B', f(bref, ('n_neg_lo', 'n_neg_hi', 'signdetQ_lo', 'signdetQ_hi')),
         f(bnew, ('n_neg_lo', 'n_neg_hi', 'signdetQ_lo', 'signdetQ_hi')), b_ok, opn)
    item('I6 outcome', 'B', bref['outcome'], bnew.get('outcome', 'missing'), b_ok, opn)
    item('I7 eigenvalue location (statement)', 'B', bref['statement'], bnew.get('statement', 'missing'), b_ok, opn)
    item('I8 dgeev vs location', 'B', f(bref, ('dgeev_vs_location', 'dgeev_mag', 'dgeev_type')),
         f(bnew, ('dgeev_vs_location', 'dgeev_mag', 'dgeev_type')), b_ok,
         (opn + '; ' if opn else '') + 'dgeev_mag/type are frozen step-3b inputs (not re-run)')

    # C2 row B
    diffs = [c for c in hdr if c not in TIMING_COLS and bref.get(c) != bnew.get(c)]
    hdr_ok = bool(nb) and nb[0] == hdr
    c2 = ((DIF if (diffs or not hdr_ok) else ID) if b_ok else ND)
    tdiff = ['%s %s->%s' % (c, bref.get(c), bnew.get(c)) for c in TIMING_COLS]
    V.append(('C2 bracket.csv row B non-timing cells', 'B', '%d non-T1 cells' % (len(hdr) - 2),
              'header equal %s; %d non-T1 cells differ' % (hdr_ok, len(diffs)), c2, 'see cmp_bracket.txt'))
    rowA = [r for r in nb[1:] if r and r[0] == 'A'] if nb else []
    with open(os.path.join(NEW, 'cmp_bracket.txt'), 'w') as fo:
        fo.write('C2 row B: %s; header equal %s; non-timing cells differing: %s\n' % (
            c2, hdr_ok, '; '.join('%s: %r -> %r' % (c, bref.get(c), bnew.get(c)) for c in diffs) or 'none'))
        fo.write('T1 (excluded, information only): %s\n' % ', '.join(tdiff))
        fo.write('row B raw line byte-identical incl. timing: %s\n' % (
            [r for r in rb[1:] if r[0] == 'B'][0] == ([r for r in nb[1:] if r[0] == 'B'] or [None])[0]))
        fo.write('row A (not binding; phase A not run by design, PREREG Q1/Q4): outcome %s\n' % (
            dict(zip(hdr, rowA[0])).get('outcome') if rowA else 'missing'))

    # C3 line 6
    ref6 = rs[5]
    new6 = ns[5] if len(ns) >= 6 else 'missing'
    m_ref, m_new = T2.sub('seconds <T>', ref6), T2.sub('seconds <T>', new6)
    c3 = (ID if m_ref == m_new else DIF) if b_ok else ND
    V.append(('C3 summary.txt line 6 after T2 mask', 'B', 'BRACKET #B line', 'equal after mask: %s' % (m_ref == m_new), c3, 'see cmp_summary.txt'))
    with open(os.path.join(NEW, 'cmp_summary.txt'), 'w') as fo:
        fo.write('C3 line 6: %s\n  ref: %s\n  new: %s\n' % (c3, m_ref, m_new))
        fo.write('T2 tokens (excluded): ref %s new %s\n' % (T2.findall(ref6), T2.findall(new6)))
        fo.write('line 6 raw byte-identical: %s\n' % (ref6 == new6))
        fo.write('line count ref %d new %d\n' % (len(rs), len(ns)))
        for i, (a, b) in enumerate(zip(rs, ns)):
            if i != 5:
                fo.write('line %d (not binding, Q4): %s\n' % (i + 1, 'equal after T2 mask' if T2.sub('seconds <T>', a) == T2.sub('seconds <T>', b)
                                                              else 'differs: new = %s' % b[:160]))

    # Q4 information: hashes and timings
    with open(os.path.join(NEW, 'cmp_scratch_hashes.txt'), 'w') as fo:
        fo.write('Q4 information only (timing-dependent per T3/T4/T6 unless noted)\n')
        for name in sorted(set(rh) | set(nh)):
            tag = ('BINDING (I4)' if name == EXPORT_B[0] else 'information (C1, not re-adjudicated)' if name == 'checks.csv'
                   else 'information (#A export)' if name.startswith('k0_export') else 'timing-dependent, not binding')
            fo.write('%-32s ref %s  new %s  %s  [%s]\n' % (name, rh.get(name, '-' * 8)[:16], nh.get(name, 'absent')[:16],
                                                          'equal' if rh.get(name) == nh.get(name) else 'differ', tag))
        for ph in order:
            r = runs.get(ph, {})
            fo.write('phase %-12s wall %s s exit %s timed_out %s cap %s load %s -> %s\n' % (
                ph, r.get('wall_seconds'), r.get('exit_code'), r.get('timed_out'), r.get('cap_seconds'), r.get('load_before'), r.get('load_after')))

    res = [v[4] for v in V]
    byte = ([r for r in rb[1:] if r[0] == 'B'][0] == ([r for r in nb[1:] if r[0] == 'B'] or [None])[0]) and ref6 == new6
    if not (integrity and arch_ok and code_ok):
        overall, why = 'NOT-DETERMINED', 'Q5.1 integrity (prereg ok %s, archive ok %s, code ok %s)' % (integrity, arch_ok, code_ok)
    elif DIF in res:
        overall, why = 'NOT-REPRODUCED', 'Q5.2: %d item(s) DIFFERS' % res.count(DIF)
    elif ND in res:
        overall, why = 'NOT-DETERMINED', 'Q5.3 operational: %d item(s) NOT-DETERMINED, 0 DIFFERS' % res.count(ND)
    elif byte:
        overall, why = 'REPRODUCED-BYTE-IDENTICAL', 'Q5.4'
    else:
        overall, why = 'REPRODUCED-WITHIN-TOLERANCE', 'Q5.5: #B differences confined to T1-T6'
    with open(os.path.join(NEW, 'verdicts.csv'), 'w', newline='') as fo:
        w = csv.writer(fo, lineterminator='\n')
        w.writerow(['item', 'setting', 'reference', 'observed', 'result', 'note'])
        for v in V:
            w.writerow(v)
        w.writerow(['OVERALL', 'B', 'PREREG Q5', why, overall, 'counts: IDENTICAL %d, DIFFERS %d, NOT-DETERMINED %d' % (
            res.count(ID), res.count(DIF), res.count(ND))])
    for v in V:
        print('%-40s %-3s %s' % (v[0], v[1], v[4]))
    print('OVERALL %s (%s)' % (overall, why))
    return 0


if __name__ == '__main__':
    sys.exit(main())
