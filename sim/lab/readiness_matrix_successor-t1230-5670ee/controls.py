#!/usr/bin/env python3
"""Negative controls NC1-NC6 (+NC3b) of PREREG §9, NC7a/NC7b/NC8 of Addendum 3 B5, NC9/NC10 of Addendum 4 C4 and NC11-NC13 of Addendum 5 D4, on scratch copies only.
Usage (repo root): controls.py <root> <scratch_dir> <real_out_dir> <controls_log>"""
import csv, io, os, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
import matrix  # noqa: E402  (the primary is the system under test)

MATRIX = os.path.join(HERE, 'matrix.py')
VERIFY = os.path.join(HERE, 'verify_hashes.py')


def copy_inputs(root, dst):
    if os.path.exists(dst):
        shutil.rmtree(dst)
    for p in matrix.input_files(root):
        os.makedirs(os.path.join(dst, os.path.dirname(p)), exist_ok=True)
        shutil.copyfile(os.path.join(root, p), os.path.join(dst, p))


def run(r, out):
    # PREREG_SUCCESSOR_ADDENDUM_1 E1: mutated copies are run with --control-copy, so that the comparison of a
    # deliberately mutated copy against the unmutated committed r3 matrix is not counted as a run failure.
    p = subprocess.run([sys.executable, '-I', '-B', MATRIX, '--root', r, '--out', out, '--control-copy'],
                       capture_output=True, text=True)
    return p.returncode, p.stdout.strip()


TALLY = os.path.join(HERE, 'tally.py')
N78_OUTS = ('matrix.csv', 'items_n78.csv', 'blockers.csv')


def differs(a, b):
    """Names of N78_OUTS whose bytes differ between output dirs a and b (a missing file counts as different)."""
    out = []
    for f in N78_OUTS:
        pa, pb = os.path.join(a, f), os.path.join(b, f)
        if not (os.path.exists(pa) and os.path.exists(pb)) or open(pa, 'rb').read() != open(pb, 'rb').read():
            out.append(f)
    return out


def rewrite_csv(path, fn):
    """fn(header, records) -> records. Header kept. Raises if nothing changed."""
    recs = list(csv.reader(open(path, encoding='utf-8', newline='')))
    new = fn(recs[0], [list(r) for r in recs[1:]])
    assert [recs[0]] + new != recs, 'mutation had no effect: %s' % path
    with open(path, 'w', encoding='utf-8', newline='') as fh:
        csv.writer(fh, lineterminator='\n').writerows([recs[0]] + new)


def successor_controls(root, scr, log, res):
    """PREREG_SUCCESSOR S7 NC14-NC19, plus NC20 (Addendum 1 E3: tally sensitivity)."""
    bo = os.path.join(scr, 'base_out')
    BN = list(csv.DictReader(open(os.path.join(bo, 'items_n78.csv'))))
    first = {s: [x for x in BN if x['source'] == s and x['item_persistence'] == 'PRESENT'][0] for s in ('N7', 'N8')}
    for nc, sid, kind in (('NC14', 'N7', 'flip'), ('NC15', 'N7', 'remove'), ('NC16', 'N8', 'flip'),
                          ('NC17', 'N8', 'remove')):
        f = matrix.N7F if sid == 'N7' else matrix.N8F
        c = os.path.join(scr, nc.lower()); copy_inputs(root, c)
        if kind == 'flip':
            ln = int(first[sid]['source_record_line'].rsplit(':', 1)[1])

            def fl(h, R, ln=ln):
                k = h.index('faithfulness_verdict')
                R[ln - 2][k] = 'ERROR-FOUND' if R[ln - 2][k] == 'FAITHFUL' else 'FAITHFUL'
                return R
            rewrite_csv(os.path.join(c, f), fl)
            what = 'faithfulness of %s %s -> %s' % (first[sid]['item'], first[sid]['raw_faithfulness'],
                                                     'ERROR-FOUND' if first[sid]['raw_faithfulness'] == 'FAITHFUL' else 'FAITHFUL')
        else:
            rewrite_csv(os.path.join(c, f), lambda h, R: R[1:])
            what = 'first %s data row removed' % sid
        rc, _ = run(c, c + '_out')
        d = differs(bo, c + '_out')
        ok = rc == 0 and bool(d)
        res[nc] = ok
        log.append('%s %s: exit %d, changed %s -> %s' % (nc, what, rc, ','.join(d) or 'nothing',
                                                       'DETECTED' if ok else 'NOT DETECTED'))
    # NC18: one byte of quoted_text of the first PRESENT N8 row -> that item UNRESOLVED-PERSISTENCE, prior not overridden
    x = first['N8']
    c = os.path.join(scr, 'nc18'); copy_inputs(root, c)
    ln = int(x['source_record_line'].rsplit(':', 1)[1])

    def mq(h, R):
        k = h.index('quoted_text')
        q = R[ln - 2][k]
        R[ln - 2][k] = q[:-1] + ('#' if q[-1:] != '#' else '%')
        return R
    rewrite_csv(os.path.join(c, matrix.N8F), mq)
    rc, _ = run(c, c + '_out')
    M = {y['item']: y for y in csv.DictReader(open(os.path.join(c + '_out', 'items_n78.csv')))}
    ok = (rc == 0 and M[x['item']]['item_persistence'] == 'UNRESOLVED-PERSISTENCE'
          and M[x['item']]['prior_override'] == 'none' and bool(differs(bo, c + '_out')))
    res['NC18'] = ok
    log.append('NC18 last byte of quoted_text of %s mutated: exit %d, item %s -> %s, prior override %s -> %s, changed %s -> %s'
               % (x['item'], rc, x['item_persistence'], M[x['item']]['item_persistence'], x['prior_override'],
                  M[x['item']]['prior_override'], ','.join(differs(bo, c + '_out')), 'DETECTED' if ok else 'NOT DETECTED'))
    # NC19: independence of the N7 final record -> same-provider -> exit 3
    c = os.path.join(scr, 'nc19'); copy_inputs(root, c)
    edit(os.path.join(c, matrix.RR, 't1229-1943fd', 'r1-claude-inv790.json'),
         lambda t: t.replace('"independence": "cross-provider"', '"independence": "same-provider"', 1))
    rc, so = run(c, c + '_out')
    ok = rc == 3 and 'STRUCTURAL' in so and 'N7' in so
    res['NC19'] = ok
    log.append('NC19 N7 final record independence -> same-provider: exit %d, "%s" -> %s'
               % (rc, so, 'DETECTED' if ok else 'NOT DETECTED'))
    # NC20 (Addendum 1 E3): the independent tally must AGREE on the baseline copy and reject a one-cell corruption
    t0 = subprocess.run([sys.executable, '-I', '-B', TALLY, os.path.join(scr, 'base'), bo,
                         os.path.join(scr, 'nc20_base_tally.csv')], capture_output=True, text=True)
    c = os.path.join(scr, 'nc20_out')
    if os.path.exists(c):
        shutil.rmtree(c)
    shutil.copytree(bo, c)

    def co(h, R):
        k, j = h.index('prior_override'), h.index('item')
        for r in R:
            if r[k] != 'none':
                r[k] = 'none'
                return R
        return R
    rewrite_csv(os.path.join(c, 'items_n78.csv'), co)
    t1 = subprocess.run([sys.executable, '-I', '-B', TALLY, os.path.join(scr, 'base'), c,
                         os.path.join(scr, 'nc20_tally.csv')], capture_output=True, text=True)
    ok = t0.returncode == 0 and t1.returncode == 1
    res['NC20'] = ok
    log.append('NC20 tally on baseline copy: exit %d (%s); first prior_override cell of items_n78.csv blanked: exit %d (%s) -> %s'
               % (t0.returncode, t0.stdout.strip(), t1.returncode, t1.stdout.strip(), 'DETECTED' if ok else 'NOT DETECTED'))
    addendum2_controls(root, scr, log, res, t0)


def addendum2_controls(root, scr, log, res, t0):
    """PREREG_SUCCESSOR_ADDENDUM_2 F4: NC21-NC24."""
    bo = os.path.join(scr, 'base_out')
    # NC21 / NC22: tally must reject a source-cell corruption and a duplicated item key in items_n78.csv
    for nc, what in (('NC21', 'source cell of first items_n78.csv row switched'),
                     ('NC22', 'first items_n78.csv data row duplicated')):
        c = os.path.join(scr, nc.lower() + '_out')
        if os.path.exists(c):
            shutil.rmtree(c)
        shutil.copytree(bo, c)

        def mut(h, R, nc=nc):
            if nc == 'NC21':
                k = h.index('source')
                R[0][k] = 'N8' if R[0][k] == 'N7' else 'N7'
                return R
            return R[:1] + [list(R[0])] + R[1:]
        rewrite_csv(os.path.join(c, 'items_n78.csv'), mut)
        t1 = subprocess.run([sys.executable, '-I', '-B', TALLY, os.path.join(scr, 'base'), c,
                             os.path.join(scr, nc.lower() + '_tally.csv')], capture_output=True, text=True)
        ok = t0.returncode == 0 and t1.returncode == 1
        res[nc] = ok
        log.append('%s %s: tally exit %d (%s) -> %s' % (nc, what, t1.returncode, t1.stdout.strip(),
                                                       'DETECTED' if ok else 'NOT DETECTED'))
    BN = {x['item']: x for x in csv.DictReader(open(os.path.join(bo, 'items_n78.csv')))}
    # NC23: remove the grouped, qualified OD reference -> open_ods and reading change, blockers.csv changes
    # NC24: remove only the denial phrase -> reading INDIRECT -> DIRECT with open_ods unchanged
    for nc, frag, what in (('NC23', ' (OD-006/007/010/017 are ID-level ODs on S2 cited register entries)',
                            'grouped qualified OD reference removed from N8 rows'),
                           ('NC24', 'no OPEN OD covers these S2 lines directly ', 'denial phrase removed from N8 rows')):
        c = os.path.join(scr, nc.lower()); copy_inputs(root, c)

        def mut(h, R, frag=frag):
            k = h.index('gating_pin_or_od')
            for r in R:
                r[k] = r[k].replace(frag, '')
            return R
        rewrite_csv(os.path.join(c, matrix.N8F), mut)
        rc, _ = run(c, c + '_out')
        M = {x['item']: x for x in csv.DictReader(open(os.path.join(c + '_out', 'items_n78.csv')))} if rc == 0 else {}
        hit = [k for k in BN if BN[k]['od_reference_reading'] == 'INDIRECT-PER-SOURCE']
        d = differs(bo, c + '_out')
        if nc == 'NC23':
            ok = (rc == 0 and bool(hit) and 'blockers.csv' in d
                  and all(M[k]['open_ods'] == 'none' and M[k]['od_reference_reading'] == 'NO-OD-REFERENCE' for k in hit))
        else:
            ok = (rc == 0 and bool(hit) and all(M[k]['open_ods'] == BN[k]['open_ods']
                                                and M[k]['od_reference_reading'] == 'DIRECT-PER-SOURCE' for k in hit))
        res[nc] = ok
        log.append('%s %s: exit %d, items %s: open_ods %s -> %s, reading %s -> %s, changed %s -> %s'
                   % (nc, what, rc, ' '.join(hit), ' '.join(sorted(set(BN[k]['open_ods'] for k in hit))),
                      ' '.join(sorted(set(M.get(k, {}).get('open_ods', '?') for k in hit))),
                      ' '.join(sorted(set(BN[k]['od_reference_reading'] for k in hit))),
                      ' '.join(sorted(set(M.get(k, {}).get('od_reference_reading', '?') for k in hit))),
                      ','.join(d) or 'nothing', 'DETECTED' if ok else 'NOT DETECTED'))


def rows(out):
    return list(csv.DictReader(open(os.path.join(out, 'matrix.csv'))))


def edit(path, fn):
    t = open(path, encoding='utf-8').read()
    t2 = fn(t)
    assert t2 != t, 'mutation had no effect: %s' % path
    open(path, 'w', encoding='utf-8').write(t2)


def main():
    root, scr, real, logp = sys.argv[1:5]
    os.makedirs(scr, exist_ok=True)
    log = []
    base = os.path.join(scr, 'base')
    copy_inputs(root, base)
    rc, _ = run(base, os.path.join(scr, 'base_out'))
    B = {r['row_id']: r for r in rows(os.path.join(scr, 'base_out'))}
    log.append('baseline copy run: exit %d, %d rows' % (rc, len(B)))
    res = {}

    # NC1: first cited CROSS-PROVIDER id -> UNREVIEWED
    reg_lines = matrix.lines_of(base, matrix.REG)
    reg, _ = matrix.parse_register(reg_lines)
    cited = sorted(set(e for r in B.values() for e in r['cited_ids'].split(';') if e), key=matrix.sort_key)
    target = [e for e in cited if matrix.partition(reg, e) == 'X'][0]
    c = os.path.join(scr, 'nc1'); copy_inputs(root, c)
    ln = reg[target][1]
    L = open(os.path.join(c, matrix.REG), encoding='utf-8').read().split('\n')
    L[ln - 1] = L[ln - 1].replace('| REVIEWED-CROSS-PROVIDER |', '| UNREVIEWED |', 1)
    open(os.path.join(c, matrix.REG), 'w', encoding='utf-8').write('\n'.join(L))
    run(c, c + '_out')
    R = {r['row_id']: r for r in rows(c + '_out')}
    hit = [k for k in B if int(R[k]['n_cross']) < int(B[k]['n_cross']) and int(R[k]['n_unreviewed']) > int(B[k]['n_unreviewed'])]
    res['NC1'] = bool(hit)
    log.append('NC1 register status of %s (REG:%d) -> UNREVIEWED: rows changed %s -> %s' % (target, ln, hit, 'DETECTED' if hit else 'NOT DETECTED'))

    # NC2: first HOLDS-AS-WORDED in V2 -> ERROR-FOUND
    c = os.path.join(scr, 'nc2'); copy_inputs(root, c)
    vp = os.path.join(c, matrix.V2)
    recs = list(csv.reader(open(vp, encoding='utf-8')))
    k = [i for i, r in enumerate(recs) if i > 0 and r[3] == 'HOLDS-AS-WORDED'][0]
    recs[k][3] = 'ERROR-FOUND'
    loc = recs[k][0]
    buf = io.StringIO(); csv.writer(buf, lineterminator='\n').writerows(recs)
    open(vp, 'w', encoding='utf-8').write(buf.getvalue())
    run(c, c + '_out')
    R = rows(c + '_out')
    path, line = loc.rsplit(':', 1)
    row = [r for r in R if r['path'] == path and int(r['line_start']) <= int(line) <= int(r['line_end'])][0]
    # A4 output format is '<tier>(<raw>)@<record line>'; the criterion (worst = ERROR-FOUND from V2) is unchanged
    w = row['worst_live_verdict']
    ok = w.split('(')[0].split('@')[0] == 'ERROR-FOUND' and ('@' + matrix.V2 + ':') in w
    res['NC2'] = ok
    log.append('NC2 V2 verdict at %s -> ERROR-FOUND: row %s worst=%s -> %s' % (loc, row['row_id'], row['worst_live_verdict'], 'DETECTED' if ok else 'NOT DETECTED'))

    # NC3 / NC3b: injected fake defect string
    fake = 'ZZQ-INJECTED-FAKE-DEFECT-0001'
    for tag, inject_doc in (('NC3', False), ('NC3b', True)):
        c = os.path.join(scr, tag.lower()); copy_inputs(root, c)
        lp = os.path.join(c, matrix.L1)
        recs = list(csv.reader(open(lp, encoding='utf-8')))
        h = recs[0]
        new = [''] * len(h)
        vals = dict(item_id='FAKE-0001', target_file=matrix.DOCP['TR'], target_line_recorded='1', check_string=fake,
                    severity='S1', live='yes')
        for kk, v in vals.items():
            new[h.index(kk)] = v
        recs.append(new)
        buf = io.StringIO(); csv.writer(buf, lineterminator='\n').writerows(recs)
        open(lp, 'w', encoding='utf-8').write(buf.getvalue())
        if inject_doc:
            edit(os.path.join(c, matrix.DOCP['TR']), lambda t: t.replace('\n', ' ' + fake + '\n', 1))
        run(c, c + '_out')
        I = list(csv.DictReader(open(os.path.join(c + '_out', 'items.csv'))))
        it = [x for x in I if x['item'] == 'FAKE-0001'][0]
        R = {r['row_id']: r for r in rows(c + '_out')}
        pre = R['TR:preamble']
        if not inject_doc:
            ok = it['persistence'] == 'ABSENT' and pre['readiness_class'] == B['TR:preamble']['readiness_class']
        else:
            ok = it['persistence'] == 'PRESENT' and pre['readiness_class'] == 'BLOCKED-BY-LIVE-ERROR' and 'FAKE-0001@PRESENT' in pre['ledger_defects']
        res[tag] = ok
        log.append('%s fake defect (doc injection: %s): persistence=%s, TR:preamble class=%s -> %s' % (tag, inject_doc, it['persistence'], pre['readiness_class'], 'DETECTED' if ok else 'NOT DETECTED'))

    # NC4: delete heading '### 3.9 Limitations'
    c = os.path.join(scr, 'nc4'); copy_inputs(root, c)
    edit(os.path.join(c, matrix.DOCP['TR']), lambda t: '\n'.join(l for l in t.split('\n') if not l.startswith('### 3.9 Limitations')))
    run(c, c + '_out')
    R = {r['row_id']: r for r in rows(c + '_out')}
    missing = sorted(set(k for k in B if k.endswith(':3.9')) - set(k for k in R if k.endswith(':3.9')))
    ok = bool(missing) and set(R) != set(B)
    res['NC4'] = ok
    log.append('NC4 heading 3.9 deleted: baseline rows %d, mutated rows %d, missing 3.9 row %s -> %s' % (len(B), len(R), missing, 'DETECTED' if ok else 'NOT DETECTED'))

    # NC5: fabricated OD id
    c = os.path.join(scr, 'nc5'); copy_inputs(root, c)
    lp = os.path.join(c, matrix.L1)
    recs = list(csv.reader(open(lp, encoding='utf-8')))
    recs[1][recs[0].index('blocking_od')] = 'OD-099'
    buf = io.StringIO(); csv.writer(buf, lineterminator='\n').writerows(recs)
    open(lp, 'w', encoding='utf-8').write(buf.getvalue())
    rc, so = run(c, c + '_out')
    ok = rc == 3 and 'UNKNOWN-OD: OD-099' in so
    res['NC5'] = ok
    log.append('NC5 fabricated OD-099 in L1 row 2: exit %d, "%s" -> %s' % (rc, so, 'DETECTED' if ok else 'NOT DETECTED'))

    # Addendum 3 B5 controls
    def items_of(out):
        return {x['source_record_line']: x for x in csv.DictReader(open(os.path.join(out, 'items.csv')))}

    def blockers_of(out):
        return list(csv.DictReader(open(os.path.join(out, 'blockers.csv'))))
    BI = items_of(os.path.join(scr, 'base_out'))
    cell = [x for x in BI.values() if x['item'] == 'C1N-04-CELL'][0]
    s2 = [x for x in BI.values() if x['item'] == 'ART-S2'][0]
    # NC7a: the C1N-04-CELL anchor line replaced by 'Removed.' (register copy)
    c = os.path.join(scr, 'nc7a'); copy_inputs(root, c)
    fl = int((cell['found_lines'] or cell['recorded_line']).split(';')[0])
    L = open(os.path.join(c, matrix.REG), encoding='utf-8').read().split('\n')
    L[fl - 1] = 'Removed.'
    open(os.path.join(c, matrix.REG), 'w', encoding='utf-8').write('\n'.join(L))
    rc, _ = run(c, c + '_out')
    I = items_of(c + '_out')
    Bk = [b for b in blockers_of(c + '_out') if b['item'] == 'C1N-04-CELL' and b['confirmed_live'] == 'yes']
    ok = (cell['persistence'] == 'PRESENT' and rc == 0 and I[cell['source_record_line']]['persistence'] == 'ABSENT'
          and not Bk)
    res['NC7a'] = ok
    log.append('NC7a C1N-04-CELL anchor line REG:%d -> "Removed.": baseline %s, mutated %s, confirmed-live blocker rows %d -> %s'
               % (fl, cell['persistence'], I[cell['source_record_line']]['persistence'], len(Bk), 'DETECTED' if ok else 'NOT DETECTED'))
    # NC7b: original ART-S2 sentence re-inserted into the article line 71 (article copy)
    c = os.path.join(scr, 'nc7b'); copy_inputs(root, c)
    al = matrix.lines_of(base, matrix.V1_PREREG)[matrix.A3_ANCHOR_LINES['ART-S2'][1] - 1]
    orig = al[al.find('> "') + 3:al.rstrip().rfind('"')]
    ap = os.path.join(c, matrix.DOCP['ART'])
    L = open(ap, encoding='utf-8').read().split('\n')
    L[int(s2['recorded_line']) - 1] += ' ' + orig
    open(ap, 'w', encoding='utf-8').write('\n'.join(L))
    rc, _ = run(c, c + '_out')
    I = items_of(c + '_out')
    Bk = [b for b in blockers_of(c + '_out') if b['item'] == 'ART-S2' and b['confirmed_live'] == 'yes'
          and b['verdict_or_severity'] == 'ERROR-FOUND']
    ok = s2['persistence'] == 'ABSENT' and I[s2['source_record_line']]['persistence'] == 'PRESENT' and len(Bk) == 1
    res['NC7b'] = ok
    log.append('NC7b original ART-S2 sentence re-inserted at ART:%s: baseline %s, mutated %s, confirmed-live ERROR-FOUND blocker rows %d -> %s'
               % (s2['recorded_line'], s2['persistence'], I[s2['source_record_line']]['persistence'], len(Bk), 'DETECTED' if ok else 'NOT DETECTED'))
    # NC8: one byte of the article changed -> every V3S item UNRESOLVED-PERSISTENCE
    c = os.path.join(scr, 'nc8'); copy_inputs(root, c)
    ap = os.path.join(c, matrix.DOCP['ART'])
    b = bytearray(open(ap, 'rb').read())
    b[-2:-1] = b'#' if b[-2:-1] != b'#' else b'%'
    open(ap, 'wb').write(bytes(b))
    rc, _ = run(c, c + '_out')
    I = items_of(c + '_out')
    v3s = [x for x in I.values() if x['src'] == 'V3S']
    bv3s = [x for x in BI.values() if x['src'] == 'V3S']
    ok = (bool(v3s) and all(x['persistence'] == 'PRESENT-BY-FILE-HASH' for x in bv3s)
          and all(x['persistence'] == 'UNRESOLVED-PERSISTENCE' for x in v3s))
    res['NC8'] = ok
    log.append('NC8 one article byte changed: V3S items %d, baseline %s, mutated %s -> %s'
               % (len(v3s), sorted(set(x['persistence'] for x in bv3s)), sorted(set(x['persistence'] for x in v3s)),
                  'DETECTED' if ok else 'NOT DETECTED'))

    # Addendum 4 C4 controls
    # NC9: first N3 AMBIGUOUS sentence that is ABSENT at baseline appended to its recorded line -> PRESENT
    amb = sorted([x for x in BI.values() if x['src'] == 'N3' and x['raw_verdict'] == 'AMBIGUOUS'
                  and x['persistence'] == 'ABSENT'], key=lambda x: int(x['source_record_line'].rsplit(':', 1)[1]))
    ok, desc = False, 'no ABSENT AMBIGUOUS N3 item at baseline'
    if amb:
        x = amb[0]
        sid = x['item'].split('-', 1)[1]
        sent = [d for d in csv.DictReader(open(os.path.join(base, matrix.N3D + 'sentences.csv')))
                if d['sentence_id'] == sid][0]['text']
        c = os.path.join(scr, 'nc9'); copy_inputs(root, c)
        ap = os.path.join(c, matrix.DOCP['ART'])
        L = open(ap, encoding='utf-8').read().split('\n')
        L[int(x['recorded_line']) - 1] += ' ' + sent
        open(ap, 'w', encoding='utf-8').write('\n'.join(L))
        rc, _ = run(c, c + '_out')
        I = items_of(c + '_out')
        ok = rc == 0 and I[x['source_record_line']]['persistence'] == 'PRESENT'
        desc = '%s re-inserted at ART:%s: baseline ABSENT, mutated %s' % (x['item'], x['recorded_line'],
                                                                         I[x['source_record_line']]['persistence'])
    res['NC9'] = ok
    log.append('NC9 %s -> %s' % (desc, 'DETECTED' if ok else 'NOT DETECTED'))
    # NC10: FULL-BODY token removed from the t1223-e46c1c scope document -> no ART row READY-AS-LABELLED
    c = os.path.join(scr, 'nc10'); copy_inputs(root, c)
    kind, sp, tok = matrix.A4_READ_KIND['t1223-e46c1c']
    edit(os.path.join(c, sp), lambda t: t.replace(tok, 'REMOVED-BY-CONTROL'))
    rc, _ = run(c, c + '_out')
    M10 = rows(c + '_out')
    b_ral = sum(1 for r in B.values() if r['doc'] == 'ART' and r['readiness_class'] == 'READY-AS-LABELLED')
    m_ral = sum(1 for r in M10 if r['doc'] == 'ART' and r['readiness_class'] == 'READY-AS-LABELLED')
    ok = rc == 0 and b_ral > 0 and m_ral == 0
    res['NC10'] = ok
    log.append('NC10 FULL-BODY token removed from %s: ART READY-AS-LABELLED rows baseline %d, mutated %d -> %s'
               % (sp, b_ral, m_ral, 'DETECTED' if ok else 'NOT DETECTED'))

    # NC11 (Addendum 5 D4): delete the tagged-only audit verdicts of article section 3 -> ART:29:3 loses the attribution
    tag = 't1217-d9fe6b/'
    has = lambda R, rid: tag in R[rid]['section_xp_read']
    c = os.path.join(scr, 'nc11'); copy_inputs(root, c)
    vp = os.path.join(c, matrix.A5_TAGGED_DIR + 'verdicts.csv')
    recs = list(csv.reader(open(vp, encoding='utf-8', newline='')))
    si = recs[0].index('section')
    keep = [recs[0]] + [x for x in recs[1:] if x[si] != '3. What a self-sustaining lump needs']
    assert len(keep) < len(recs), 'NC11 mutation had no effect'
    with open(vp, 'w', encoding='utf-8', newline='') as fh:
        csv.writer(fh, lineterminator='\n').writerows(keep)
    rc, _ = run(c, c + '_out')
    M11 = {r['row_id']: r for r in rows(c + '_out')}
    zero = ('ART:11:1', 'ART:21:2', 'ART:123:10')
    ok = (rc == 0 and has(B, 'ART:29:3') and not any(has(B, z) for z in zero) and not has(M11, 'ART:29:3'))
    res['NC11'] = ok
    log.append('NC11 section-3 tagged-only verdicts deleted (%d rows): baseline ART:29:3 attributed %s, zero-audited rows '
               'attributed %s, mutated ART:29:3 attributed %s -> %s'
               % (len(recs) - len(keep), has(B, 'ART:29:3'), [z for z in zero if has(B, z)], has(M11, 'ART:29:3'),
                  'DETECTED' if ok else 'NOT DETECTED'))

    # NC12 (Addendum 5 D2): remove one named premise token from TR line 378 -> N4-U084 content check fails
    def cc(out):
        return {r['item']: r['item_result'] for r in csv.DictReader(open(os.path.join(out, 'content_checks.csv')))}
    c = os.path.join(scr, 'nc12'); copy_inputs(root, c)
    trp = os.path.join(c, matrix.DOCP['TR'])

    def m12(t):
        L = t.split('\n')
        L[377] = L[377].replace('max_iter=5000', 'max_iter=CONTROL')
        return '\n'.join(L)
    edit(trp, m12)
    rc, _ = run(c, c + '_out')
    b12, m12r = cc(os.path.join(scr, 'base_out')).get('N4-U084', ''), cc(c + '_out').get('N4-U084', '') if rc == 0 else ''
    ok = rc == 0 and b12 == 'ALL-NAMED-TOKENS-PRESENT' and m12r.startswith('TOKENS-MISSING')
    res['NC12'] = ok
    log.append('NC12 max_iter=5000 removed from TR:378: N4-U084 baseline %s, mutated %s -> %s'
               % (b12, m12r, 'DETECTED' if ok else 'NOT DETECTED'))

    # NC13 (Addendum 5 D3): exclusion premise of t1227-31ebee falsified -> structural error
    c = os.path.join(scr, 'nc13'); copy_inputs(root, c)
    import glob as _g
    rec13 = sorted(_g.glob(os.path.join(c, matrix.RR, 't1227-31ebee', '*.json')))[-1]
    edit(rec13, lambda t: t.replace('"independence": "same-provider"', '"independence": "cross-provider"'))
    rc, so = run(c, c + '_out')
    ok = rc == 3 and 'STRUCTURAL' in so and 't1227-31ebee' in so
    res['NC13'] = ok
    log.append('NC13 t1227-31ebee independence -> cross-provider: exit %d, "%s" -> %s'
               % (rc, so, 'DETECTED' if ok else 'NOT DETECTED'))

    successor_controls(root, scr, log, res)

    # NC6: corrupted copy of matrix.csv rejected by hash verifier
    c = os.path.join(scr, 'nc6')
    if os.path.exists(c):
        shutil.rmtree(c)
    os.makedirs(c)
    shutil.copyfile(os.path.join(real, 'matrix.csv'), os.path.join(c, 'matrix.csv'))
    good = subprocess.run([sys.executable, '-I', VERIFY, os.path.join(real, 'SHA256SUMS.txt'), real], capture_output=True, text=True)
    sums = os.path.join(c, 'SUMS_matrix_only.txt')
    with open(sums, 'w') as f:
        f.write([l for l in open(os.path.join(real, 'SHA256SUMS.txt')) if l.rstrip('\n').endswith('  matrix.csv')][0])
    acc = subprocess.run([sys.executable, '-I', VERIFY, sums, c], capture_output=True, text=True)
    b = bytearray(open(os.path.join(c, 'matrix.csv'), 'rb').read())
    b[len(b) // 2] = (b[len(b) // 2] + 1) % 256 or 65
    open(os.path.join(c, 'matrix.csv'), 'wb').write(bytes(b))
    rej = subprocess.run([sys.executable, '-I', VERIFY, sums, c], capture_output=True, text=True)
    ok = good.returncode == 0 and acc.returncode == 0 and rej.returncode == 1
    res['NC6'] = ok
    log.append('NC6 hash verifier: real outputs exit %d, uncorrupted copy exit %d, corrupted copy exit %d -> %s' % (good.returncode, acc.returncode, rej.returncode, 'DETECTED' if ok else 'NOT DETECTED'))

    n = sum(res.values())
    log.append('controls: %d of %d detected (%s)' % (n, len(res), ' '.join('%s=%s' % (k, 'ok' if v else 'MISSED') for k, v in res.items())))
    open(logp, 'w').write('\n'.join(log) + '\n')
    print(log[-1])
    return 0 if n == len(res) else 1


if __name__ == '__main__':
    sys.exit(main())
