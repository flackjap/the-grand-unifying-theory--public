#!/usr/bin/env python3
"""Independent second implementation (shares no code with matrix.py).

Recomputes per-row partition counts and per-item persistence statuses, then
compares them with matrix.csv / items.csv. Usage (repo root):
  python3 -I sim/lab/readiness_matrix-t1229-1678d3/tally.py <root> <matrix_out_dir> <tally_csv>
Exit 0 = all AGREE, 1 = some DISAGREE.
Successor t1230-5670ee: copied from t1229-1678d3. The N7/N8 extension (S4 override of the prior N4/N6 items and
the S2-S6 checks of tally_n78.py) is applied unless a 4th argument --no-n78 is given.
"""
import sys, os, hashlib

FAMS = ('B4K', 'B4S', 'B6C', 'B6D', 'B6', 'B1', 'B2', 'C1A', 'C1N', 'E2S', 'J1R')
DASHES = ('…', '...', '–')


def txt(root, p):
    f = open(os.path.join(root, p), 'rb')
    b = f.read().decode('utf-8')
    f.close()
    return b


def physical(t):
    out = t.split('\n')
    if out and out[-1] == '':
        out.pop()
    return out


def simple_csv(t):
    """Minimal RFC-4180 reader written by hand: returns (header, list of (line_no, fields))."""
    recs, field, rec, q, i, line, start = [], '', [], False, 0, 1, 1
    while i < len(t):
        c = t[i]
        if q:
            if c == '"':
                if i + 1 < len(t) and t[i + 1] == '"':
                    field += '"'; i += 1
                else:
                    q = False
            else:
                if c == '\n':
                    line += 1
                field += c
        else:
            if c == '"':
                q = True
            elif c == ',':
                rec.append(field); field = ''
            elif c == '\n':
                rec.append(field); recs.append((start, rec)); rec, field = [], ''
                line += 1; start = line
            elif c != '\r':
                field += c
        i += 1
    if field or rec:
        rec.append(field); recs.append((start, rec))
    return recs[0][1], recs[1:]


def is_word(ch):
    return ch.isalnum() or ch == '_'


def scan_ids(s):
    """Token walk: family prefix, '-', digits; optional range continuation."""
    found = set()
    i, n = 0, len(s)
    while i < n:
        hit = None
        if i == 0 or not is_word(s[i - 1]):
            for fam in FAMS:
                if s.startswith(fam + '-', i):
                    j = i + len(fam) + 1
                    k = j
                    while k < n and s[k].isdigit():
                        k += 1
                    if k > j and (k == n or not is_word(s[k])):
                        hit = (fam, s[j:k], k)
                        break
        if not hit:
            i += 1
            continue
        fam, num, k = hit
        # range?
        m = k
        while m < n and s[m] in ' \t':
            m += 1
        rng = None
        for d in DASHES:
            if s.startswith(d, m):
                p = m + len(d)
                while p < n and s[p] in ' \t':
                    p += 1
                if s.startswith(fam + '-', p):
                    p += len(fam) + 1
                q = p
                while q < n and s[q].isdigit():
                    q += 1
                if q > p and (q == n or not is_word(s[q])):
                    rng = (s[p:q], q)
                break
        if rng:
            for v in range(int(num), int(rng[0]) + 1):
                found.add(fam + '-' + str(v).zfill(len(num)))
            i = rng[1]
        else:
            found.add(fam + '-' + num)
            i = k
    return found


def register(root):
    L = physical(txt(root, 'publication/2026-12/CLAIMS_REGISTER.md'))
    h = None
    for idx in range(len(L)):
        if L[idx].strip() == '| ID | Claim | Kind | Scope | Source | Status | Reviews / PRs |':
            h = idx
    st = {}
    j = h + 2
    while j < len(L) and L[j][:1] == '|':
        row = L[j].strip()[1:]
        if row.endswith('|'):
            row = row[:-1]
        parts, buf, inmath, incode, k = [], [], 0, 0, 0
        while k < len(row):
            c = row[k]
            if c == '\\' and row[k + 1:k + 2] == '|':
                buf.append('\\|'); k += 2; continue
            if c == '`' and not inmath:
                incode ^= 1
            if c == '$' and not incode:
                inmath ^= 1
            if c == '|' and not inmath and not incode:
                parts.append(''.join(buf)); buf = []
            else:
                buf.append(c)
            k += 1
        parts.append(''.join(buf))
        key = parts[0].strip().strip('*')
        if len(parts) == 7 and '-' in key and key.replace('-', '').isalnum() and key[0].isupper():
            st[key] = ' '.join(parts[5].split())
        j += 1
    return st


def bucket(st, e):
    if e not in st:
        return 4
    s = st[e]
    if 'CONTESTED' in s or s == 'RETRACTED':
        return 3
    return {'REVIEWED-CROSS-PROVIDER': 0, 'REVIEWED-SAME-PROVIDER': 1, 'UNREVIEWED': 2}[s]


def spans(root):
    docs = [('TR', 'publication/2026-12/TECHNICAL_REPORT.md'), ('ART', 'publication/2026-12/POPULAR_SCIENCE_ARTICLE.md'),
            ('S1', 'research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md'),
            ('S2', 'research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md'),
            ('S9', 'research/track-d/D2-section9-t1218-fb2b1d/SECTION9_DRAFT.md')]
    res = []
    for d, p in docs:
        L = physical(txt(root, p))
        if d in ('S1', 'S2', 'S9'):
            res.append((d, 1, len(L), L)); continue
        starts = []
        for no, l in enumerate(L, 1):
            if d == 'TR' and (l.startswith('# ') or l.startswith('## ') or l.startswith('### ')):
                starts.append(no)
            if d == 'ART' and l.startswith('## '):
                starts.append(no)
        if d == 'ART':
            starts = [1] + starts
        for a in range(len(starts)):
            b = starts[a + 1] - 1 if a + 1 < len(starts) else len(L)
            res.append((d, starts[a], b, L))
    return res


def main():
    root, mdir, outp = sys.argv[1], sys.argv[2], sys.argv[3]
    st = register(root)
    mh, mrows = simple_csv(txt(mdir, 'matrix.csv'))
    ih, irows = simple_csv(txt(mdir, 'items.csv'))
    M = [dict(zip(mh, r)) for _, r in mrows]
    I = [dict(zip(ih, r)) for _, r in irows]
    out = ['kind,key,independent,primary,agree']
    bad = 0
    sp = spans(root)
    if len(sp) != len(M):
        out.append('rows,count,%d,%d,DISAGREE' % (len(sp), len(M))); bad += 1
    for (d, a, b, L), m in zip(sp, M):
        ids = set()
        for x in L[a - 1:b]:
            ids |= scan_ids(x)
        c = [0] * 5
        for e in ids:
            c[bucket(st, e)] += 1
        mine = '%d/%d/%d/%d/%d;%d-%d' % (c[0], c[1], c[2], c[3], c[4], a, b)
        prim = '%s/%s/%s/%s/%s;%s-%s' % (m['n_cross'], m['n_same_only'], m['n_unreviewed'],
                                          m['n_contested_or_retracted'], m['n_not_in_register'], m['line_start'],
                                          m['line_end'])
        ok = mine == prim
        bad += not ok
        out.append('row,%s,%s,%s,%s' % (m['row_id'].replace(',', ' '), mine, prim, 'AGREE' if ok else 'DISAGREE'))
    # persistence: re-derive from the source files directly
    cache = {}

    def lines(p):
        if p not in cache:
            cache[p] = physical(txt(root, p))
        return cache[p]

    def by_sub(p, s, rec):
        if s == '':
            return 'NOT-STRING-CHECKABLE'
        where = [n for n, l in enumerate(lines(p), 1) if l.find(s) >= 0]
        return ('PRESENT' if rec in where else 'MOVED' if len(where) == 1 else
                'AMBIGUOUS' if len(where) > 1 else 'ABSENT')

    def by_hash(p, h, rec):
        where = [n for n, l in enumerate(lines(p), 1) if hashlib.sha256(l.encode() + b'\n').hexdigest() == h]
        return ('PRESENT' if rec in where else 'MOVED' if len(where) == 1 else
                'AMBIGUOUS' if len(where) > 1 else 'ABSENT')

    mine = {}
    h, rs = simple_csv(txt(root, 'data/lab/prereview_defects-t1227-9a6c4f/ledger.csv'))
    for ln, r in rs:
        d = dict(zip(h, r))
        rec = int(d['target_line_recorded']) if d['target_line_recorded'].strip().isdigit() else 0
        mine['data/lab/prereview_defects-t1227-9a6c4f/ledger.csv:%d' % ln] = by_sub(d['target_file'], d['check_string'], rec)
    h, rs = simple_csv(txt(root, 'data/lab/prereview_defects_r2-t1228-1494b9/verdicts.csv'))
    for ln, r in rs:
        d = dict(zip(h, r))
        if True:  # A4: all verdicts
            s = d['correction_old'] or d['anchor']
            mine['data/lab/prereview_defects_r2-t1228-1494b9/verdicts.csv:%d' % ln] = by_sub(d['path'], s, int(d['line']))
    h, rs = simple_csv(txt(root, 'data/lab/c1n01_priorart-t1228-20156b/sentence_verdicts.csv'))
    for ln, r in rs:
        d = dict(zip(h, r))
        if True:  # A4: all verdicts
            p, l = d['location'].rsplit(':', 1)
            mine['data/lab/c1n01_priorart-t1228-20156b/sentence_verdicts.csv:%d' % ln] = by_hash(
                p, d['line_sha256_of_sed_output_incl_LF'], int(l))
    # Addendum 3 B2, own implementation: quoted anchors (V1) and recorded whole-file hashes (V3, V3S, V4)
    nontriv = ('ERROR-FOUND', 'MISSING-PREMISE', 'NEEDS-REWORDING', 'CONFIRMED-WITH-CORRECTION',
               'CONFIRMED-WITH-QUALIFICATION')
    pre_l = physical(txt(root, 'research/track-c/C1N04-xverify-t1228-9656a5/PREREG.md'))
    rep_l = physical(txt(root, 'research/track-c/C1N04-xverify-t1228-9656a5/REPORT.md'))

    def quote_between(s, opener, closer):
        i = s.index(opener) + len(opener)
        j = s.rindex(closer)
        return s[i:j]
    anchors = {'ART-S1': quote_between(pre_l[68], '"', '"'), 'ART-S2': quote_between(pre_l[70], '"', '"'),
               'ART-S3': quote_between(pre_l[72], '"', '"')}
    cellq = quote_between(rep_l[232], '*"', '"*')
    anchors['C1N-04-CELL'] = cellq[:cellq.index('$')].rstrip() if '$' in cellq else cellq.strip()
    V1p = 'data/lab/c1n04_xverify-t1228-9656a5/verdicts.csv'
    h, rs = simple_csv(txt(root, V1p))
    for ln, r in rs:
        d = dict(zip(h, r))
        if True:  # A4: all verdicts
            p, rest = d['source_locator'].split(':', 1)
            num = ''
            for ch in rest:
                if not ch.isdigit():
                    break
                num += ch
            a = anchors.get(d['target_id'])
            mine['%s:%d' % (V1p, ln)] = by_sub(p, a, int(num)) if a else 'UNRESOLVED-PERSISTENCE'

    def recorded_hash(hfile, target):
        val = None
        for l in physical(txt(root, hfile)):
            if l.endswith('  ' + target):
                val = l[:64]
        return val

    def filestate(hfile, target):
        want = recorded_hash(hfile, target)
        f = open(os.path.join(root, target), 'rb')
        now = hashlib.sha256(f.read()).hexdigest()
        f.close()
        return 'PRESENT-BY-FILE-HASH' if (want is not None and want == now) else 'UNRESOLVED-PERSISTENCE'
    for vf, col, hfile, target in (
            ('data/lab/b2b1_xverify-t1228-a581a6/sentence_verdicts.csv', 'verdict',
             'data/lab/b2b1_xverify-t1228-a581a6/input_hashes_start.txt', 'publication/2026-12/POPULAR_SCIENCE_ARTICLE.md'),
            ('data/lab/b2b1_xverify-t1228-a581a6/claim_verdicts.csv', 'verdict',
             'data/lab/b2b1_xverify-t1228-a581a6/input_hashes_start.txt', 'publication/2026-12/CLAIMS_REGISTER.md'),
            ('data/lab/c1a_b1_xverify-t1229-41a940/claim_verdicts.csv', 'verdict',
             'data/lab/c1a_b1_xverify-t1229-41a940/input_hashes_start.txt', 'publication/2026-12/CLAIMS_REGISTER.md')):
        h, rs = simple_csv(txt(root, vf))
        for ln, r in rs:
            if True:  # A4: all verdicts
                mine['%s:%d' % (vf, ln)] = filestate(hfile, target)

    v4s = 'data/lab/c1a_b1_xverify-t1229-41a940/sentence_verdicts.csv'
    h, rs = simple_csv(txt(root, v4s))
    for ln, r in rs:
        d = dict(zip(h, r))
        if True:  # A4: all verdicts
            mine['%s:%d' % (v4s, ln)] = by_sub('publication/2026-12/POPULAR_SCIENCE_ARTICLE.md', d['sentence'],
                                               int(d['line']))
    # ---- Addendum 4 C2, own implementation (overlapping regex scan, bisect line location, byte windows)
    import re as _re, bisect as _bis

    def locate_all(path, needle):
        body = txt(root, path)
        offs = [0] + [m.end() for m in _re.finditer('\n', body)]
        return sorted(set(_bis.bisect_right(offs, m.start()) for m in
                          _re.finditer('(?=' + _re.escape(needle) + ')', body))), \
            len([1 for _ in _re.finditer('(?=' + _re.escape(needle) + ')', body)])

    def text_state(path, needle, rec):
        if needle == '':
            return 'NOT-STRING-CHECKABLE'
        where, n = locate_all(path, needle)
        if rec and rec in where:
            return 'PRESENT'
        return 'MOVED' if n == 1 else ('AMBIGUOUS' if n > 1 else 'ABSENT')

    def window_state(path, h, a, b, hfile):
        L = [x.encode('utf-8') for x in physical(txt(root, path))]
        k = b - a + 1
        hit = [i + 1 for i in range(0, len(L) - k + 1) if hashlib.sha256(b'\n'.join(L[i:i + k])).hexdigest() == h]
        if a in hit:
            return 'PRESENT'
        if len([x for x in hit if x != a]) == 1:
            return 'MOVED'
        return filestate(hfile, path)

    def table(p, key, flt=None):
        h, rs = simple_csv(txt(root, p))
        out = {}
        for ln, r in rs:
            d = dict(zip(h, r))
            out[d[key]] = d
        return out
    TRp, ARTp = 'publication/2026-12/TECHNICAL_REPORT.md', 'publication/2026-12/POPULAR_SCIENCE_ARTICLE.md'
    n1 = 'data/lab/d2_s7rest_xverify_t1221-0513dd/'
    ck = table(n1 + 'controls_key.csv', 'opaque_id')
    stt = table(n1 + 'statements.csv', 'opaque_id')
    h, rs = simple_csv(txt(root, n1 + 'verdicts.csv'))
    for ln, r in rs:
        d = dict(zip(h, r))
        if ck.get(d['opaque_id'], {}).get('is_control') == '1':
            continue
        mine['%sverdicts.csv:%d' % (n1, ln)] = text_state(TRp, stt.get(d['opaque_id'], {}).get('text', ''), int(d['line']))
    n2 = 'data/lab/d2_s10_xverify_t1223-96f0ef/'
    ck = table(n2 + 'controls_key.csv', 'audit_id')
    stt = table(n2 + 'statements.csv', 'audit_id')
    h, rs = simple_csv(txt(root, n2 + 'verdicts.csv'))
    for ln, r in rs:
        d = dict(zip(h, r))
        if ck.get(d['audit_id'], {}).get('is_mutant') == '1':
            continue
        mine['%sverdicts.csv:%d' % (n2, ln)] = text_state(TRp, stt.get(d['audit_id'], {}).get('text', ''), 0)
    n3 = 'data/lab/d3_article_n3audit-t1223-e46c1c/'
    stt = table(n3 + 'sentences.csv', 'sentence_id')
    h, rs = simple_csv(txt(root, n3 + 'verdicts.csv'))
    for ln, r in rs:
        d = dict(zip(h, r))
        mine['%sverdicts.csv:%d' % (n3, ln)] = text_state(ARTp, stt.get(d['sentence_id'], {}).get('text', ''),
                                                           int(d['line_start']))
    n4 = 'data/lab/d2_foundation_xverify-t1224-7274e3/'
    body = txt(root, TRp)
    h, rs = simple_csv(txt(root, n4 + 'units.csv'))
    for ln, r in rs:
        d = dict(zip(h, r))
        st_ = filestate(n4 + 'inputs_sha256.txt', TRp)
        if st_ != 'PRESENT-BY-FILE-HASH' and d['proposed_wording'] not in ('', 'NONE') and body.find(d['proposed_wording']) >= 0:
            st_ = 'CORRECTION-APPLIED'
        mine['%sunits.csv:%d' % (n4, ln)] = st_
    n5 = 'data/lab/d2_s11_xverify-t1224-9232a3/'
    h, rs = simple_csv(txt(root, n5 + 'units.csv'))
    for ln, r in rs:
        d = dict(zip(h, r))
        mine['%sunits.csv:%d' % (n5, ln)] = window_state(TRp, d['unit_text_sha256'], int(d['start_line']),
                                                          int(d['end_line']), n5 + 'inputs_sha256.txt')
    n6 = 'data/lab/d2_s1s2_xverify_t1224-887bd5/'
    drafts = {'S1': 'research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md',
              'S2': 'research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md'}
    h, rs = simple_csv(txt(root, n6 + 'units.csv'))
    for ln, r in rs:
        d = dict(zip(h, r))
        a = int(d['draft_line'])
        mine['%sunits.csv:%d' % (n6, ln)] = window_state(drafts[d['section']], d['unit_text_sha256'], a, a,
                                                          n6 + 'inputs_sha256.txt')
    # ---- successor S4/S7 (own implementation, tally_n78.py; shares no code with matrix.py):
    # the prior N4/N6 items' r3-rule states computed above are overridden from the raw N7/N8 files, and every
    # new N7/N8 item's persistence is added. Disabled with a 4th argument --no-n78 (regression run).
    n78_lines = []
    if '--no-n78' not in sys.argv[4:]:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import tally_n78
        key_of = {}
        for pre, src in (('N4-', n4 + 'units.csv'), ('N6-', n6 + 'units.csv')):
            h, rs = simple_csv(txt(root, src))
            for ln, r in rs:
                key_of[pre + dict(zip(h, r))['unit_id']] = '%s:%d' % (src, ln)
        pstate = {k: mine[v] for k, v in key_of.items() if v in mine}
        recs, probs = tally_n78.compute(root, M, pstate)
        for x in recs:
            mine[x['source_record_line']] = x['item_persistence']
            if x['prior_override'] != 'none':
                mine[key_of[x['prior_item']]] = pstate[x['prior_item']]
        for pr in probs:
            n78_lines.append(('n78', 'problem', pr, '', False))
        n78_lines += tally_n78.check(root, mdir, recs, I)
    prim = {d['source_record_line']: d['persistence'] for d in I}
    # revision 1: every primary item must be independently recomputed (no silent omission)
    for k in sorted(set(mine) | set(prim)):
        a, b = mine.get(k, '(not computed)'), prim.get(k, '(absent)')
        ok = a == b
        bad += not ok
        out.append('item,%s,%s,%s,%s' % (k, a, b, 'AGREE' if ok else 'DISAGREE'))
    # revision 3 (Addendum 5 D5): D1 tagged-only attribution, recomputed from the historical verdict inventory
    vh, vr = simple_csv(txt(root, 'data/lab/d3_article_xverify_t1217-d9fe6b/verdicts.csv'))
    vsec = vh.index('section')
    audited = set(r[vsec] for _, r in vr)
    want = []
    for (d, a, b, L), m in zip(sp, M):
        if d != 'ART':
            continue
        name = 'Title block' if a == 1 else L[a - 1][3:].strip()
        if name in audited:
            want.append(m['row_id'])
    got = [m['row_id'] for m in M if 't1217-d9fe6b/' in m['section_xp_read']]
    ok = sorted(want) == sorted(got)
    bad += not ok
    out.append('d1,t1217-d9fe6b rows,%s,%s,%s' % (' '.join(sorted(want)).replace(',', ' '),
                                                   ' '.join(sorted(got)).replace(',', ' '), 'AGREE' if ok else 'DISAGREE'))
    sh_, sr_ = simple_csv(txt(mdir, 'section_reads.csv'))
    cnt = [r[sh_.index('rows_attributed')] for _, r in sr_ if r[0] == 't1217-d9fe6b']
    ok = cnt == [str(len(want))]
    bad += not ok
    out.append('d1,t1217-d9fe6b rows_attributed,%d,%s,%s' % (len(want), ';'.join(cnt), 'AGREE' if ok else 'DISAGREE'))
    # D2 token checks: tokens transcribed from PREREG_ADDENDUM_5.md D2 table
    toks = {'U084': ['max_iter=5000', 'all 140 solves', '1e-11', '1e-13'],
            'U085': ['X1 existence', 'radial ansatz', 'no static two-body solution exists']}
    uh, ur = simple_csv(txt(root, 'data/lab/d2_foundation_xverify-t1224-7274e3/units.csv'))
    trl = physical(txt(root, 'publication/2026-12/TECHNICAL_REPORT.md'))
    cmine = {}
    for _, r in ur:
        u = dict(zip(uh, r))
        if u['unit_id'] in toks:
            line_ = trl[int(u['report_line']) - 1]
            for k in toks[u['unit_id']]:
                cmine['N4-%s|%s' % (u['unit_id'], k)] = 'yes' if line_.find(k) >= 0 else 'no'
    ch_, cr_ = simple_csv(txt(mdir, 'content_checks.csv'))
    cprim = {'%s|%s' % (r[0], r[ch_.index('token')]): r[ch_.index('token_present')] for _, r in cr_}
    for k in sorted(set(cmine) | set(cprim)):
        a, b = cmine.get(k, '(not computed)'), cprim.get(k, '(absent)')
        ok = a == b
        bad += not ok
        out.append('d2,%s,%s,%s,%s' % (k.replace(',', ' '), a, b, 'AGREE' if ok else 'DISAGREE'))
    for kind, key, a, b, ok in n78_lines:
        bad += not ok
        out.append('%s,%s,%s,%s,%s' % (kind, key.replace(',', ' '), a.replace(',', ' '), b.replace(',', ' '),
                                       'AGREE' if ok else 'DISAGREE'))
    out.append('summary,all,%s,,%d disagreements' % ('AGREE' if bad == 0 else 'DISAGREE', bad))
    with open(outp, 'w') as f:
        f.write('\n'.join(out) + '\n')
    print('tally: %s (%d disagreements, %d rows, %d items, %d N7/N8 checks)'
          % ('AGREE' if bad == 0 else 'DISAGREE', bad, len(M), len(mine), len(n78_lines)))
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
