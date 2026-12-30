#!/usr/bin/env python3
"""Independent N7/N8 tally for the successor matrix (PREREG_SUCCESSOR S7). Shares no code with matrix.py.

Recomputes S2-S5 for every N7/N8 row directly from the raw verdict files (tie to current text, item
persistence, tier, prior item, S4 override, OPEN / non-open / unregistered ODs, attached rows) and checks the
attribution of every class change. Called from tally.py (which supplies the independently recomputed r3-rule
persistence of the prior N4/N6 items); it has no command-line entry point of its own.
The mapping tables below are transcribed from PREREG_SUCCESSOR.md S2 and S4, not imported.
"""
import hashlib
import json
import os

FAITH = {'FAITHFUL': 'FAITHFUL', 'NEEDS-REWORDING': 'NEEDS-REWORDING', 'STALE-OR-SUPERSEDED': 'NEEDS-REWORDING',
         'MISSING-PREMISE': 'MISSING-PREMISE', 'ERROR-FOUND': 'ERROR-FOUND'}            # S2
OVR = {'DEFECT-PERSISTS': 'PRESENT', 'DEFECT-ADDRESSED': 'CORRECTION-APPLIED', 'TEXT-ABSENT': 'ABSENT',
       'UNDETERMINABLE': ''}                                                             # S4
UNRES = {'AMBIGUOUS', 'UNRESOLVED-PERSISTENCE', 'NOT-STRING-CHECKABLE'}
MANU = {'publication/2026-12/TECHNICAL_REPORT.md', 'publication/2026-12/POPULAR_SCIENCE_ARTICLE.md',
        'research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md',
        'research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md',
        'research/track-d/D2-section9-t1218-fb2b1d/SECTION9_DRAFT.md'}
REGP = 'publication/2026-12/CLAIMS_REGISTER.md'
SOURCES = (('N7', 'data/lab/persistence_xverify-t1229-1943fd/verdicts.csv', 'target_id', 'current_locator', 'blocker'),
           ('N8', 'data/lab/s1s2_persistence_xverify-t1229-7a8fb1/verdicts.csv', 'unit_id', 'current_line',
            'gating_pin_or_od'))


def _txt(root, p):
    with open(os.path.join(root, p), 'rb') as f:
        return f.read().decode('utf-8')


def _lines(t):
    out = t.split('\n')
    if out and out[-1] == '':
        out.pop()
    return out


def _csv(t):
    """Own RFC-4180 reader. Returns (header, [(end_physical_line, fields)]) -- end line, as csv.reader.line_num."""
    recs, field, rec, q, line = [], '', [], False, 1
    i = 0
    while i < len(t):
        c = t[i]
        if q:
            if c == '"' and t[i + 1:i + 2] == '"':
                field += '"'; i += 1
            elif c == '"':
                q = False
            else:
                field += c
                line += c == '\n'
        elif c == '"':
            q = True
        elif c == ',':
            rec.append(field); field = ''
        elif c == '\n':
            rec.append(field); recs.append((line, rec)); rec, field = [], ''; line += 1
        elif c != '\r':
            field += c
        i += 1
    if field or rec:
        rec.append(field); recs.append((line, rec))
    return recs[0][1], recs[1:]


def _od_ids(s):
    out, i = [], 0
    while True:
        i = s.find('OD-', i)
        if i < 0:
            return out
        j = i + 3
        while j < len(s) and s[j].isdigit():
            j += 1
        left_ok = i == 0 or not (s[i - 1].isalnum() or s[i - 1] == '_')
        right_ok = j == len(s) or not (s[j].isalnum() or s[j] == '_')
        if j > i + 3 and left_ok and right_ok:
            out.append(s[i:j])
        i = j if j > i + 3 else i + 3


def _grouped(s):
    """Addendum 2 F2, own implementation: OD-<n>/<m>/... -> OD-<n>, OD-<m>, ... (only when at least one /<m>)."""
    out, i = [], 0
    while True:
        i = s.find('OD-', i)
        if i < 0:
            return out
        if i > 0 and (s[i - 1].isalnum() or s[i - 1] == '_'):
            i += 3
            continue
        nums, j = [], i + 3
        while True:
            k = j
            while k < len(s) and s[k].isdigit():
                k += 1
            if k == j:
                break
            nums.append(s[j:k])
            if k < len(s) and s[k] == '/' and k + 1 < len(s) and s[k + 1].isdigit():
                j = k + 1
            else:
                j = k
                break
        if len(nums) > 1:
            out += ['OD-' + n for n in nums]
        i = max(j, i + 3)


def _a2(field, ids):
    """Addendum 2 F2 columns, recomputed from the raw field."""
    sealed = sorted(set(ids))
    grouped = sorted(set(_grouped(field)))
    deny = 'no open od covers' in field.lower()
    rd = 'NO-OD-REFERENCE' if not sealed and not grouped else ('INDIRECT-PER-SOURCE' if deny else 'DIRECT-PER-SOURCE')
    return dict(od_ids_sealed_s5=';'.join(sealed) or 'none', od_ids_grouped_shorthand=';'.join(grouped) or 'none',
                source_denies_direct_od_coverage='yes' if deny else 'no', od_reference_reading=rd)


def _reg_line_ids(L):
    """Register line number -> entry id, for table rows of the claims table (7 cells, id-like first cell)."""
    hdr = [k for k, l in enumerate(L) if l.strip() == '| ID | Claim | Kind | Scope | Source | Status | Reviews / PRs |']
    out = {}
    j = hdr[0] + 2
    while j < len(L) and L[j].startswith('|'):
        row = L[j].strip()[1:]
        row = row[:-1] if row.endswith('|') else row
        cells, cur, m, c, k = 0, '', False, False, 0
        first = None
        while k < len(row):
            ch = row[k]
            if ch == '\\' and row[k + 1:k + 2] == '|':
                cur += '\\|'; k += 2; continue
            if ch == '`' and not m:
                c = not c
            elif ch == '$' and not c:
                m = not m
            if ch == '|' and not m and not c:
                if first is None:
                    first = cur
                cells += 1; cur = ''
            else:
                cur += ch
            k += 1
        cells += 1
        key = (first if first is not None else cur).strip().strip('*')
        if cells == 7 and '-' in key and key.replace('-', '').isalnum() and key[0].isupper():
            out[j + 1] = key
        j += 1
    return out


def compute(root, matrix_rows, prior_state):
    """matrix_rows: list of dicts with path, line_start, line_end, cited_ids, row_id (spans read from matrix.csv).
    prior_state: item id -> r3-rule persistence (independently recomputed by tally.py). Mutated by overrides.
    Returns (records, problems)."""
    ods = json.loads(_txt(root, 'docs/research/owner-decisions.json'))
    reg_ids = _reg_line_ids(_lines(_txt(root, REGP)))
    cache = {}
    recs, problems = [], []
    for sid, f, kid, kloc, kblk in SOURCES:
        h, rs = _csv(_txt(root, f))
        for ln, r in rs:
            d = dict(zip(h, r))
            ident, loc, path, q = d[kid], d[kloc].strip(), d['target_file'], d['quoted_text']
            raw, pv = d['faithfulness_verdict'], d['persistence_verdict']
            if raw not in FAITH or pv not in OVR or (path not in MANU and path != REGP):
                problems.append('%s:%d invalid token or target' % (f, ln))
                continue
            a = 0
            if loc == 'ABSENT':
                pers = 'ABSENT'
            else:
                s = loc[1:] if loc[:1] == 'L' else loc
                lo, _, hi = s.partition('-')
                hi = hi[1:] if hi[:1] == 'L' else hi
                a = int(lo); b = int(hi) if hi else a
                if path not in cache:
                    cache[path] = _lines(_txt(root, path))
                window = '\n'.join(cache[path][a - 1:b])
                ok = q != '' and window.find(q) >= 0 and hashlib.sha256(q.encode('utf-8')).hexdigest() == d['quoted_text_sha256']
                pers = 'PRESENT' if ok else 'UNRESOLVED-PERSISTENCE'
            ids = _od_ids(d[kblk] or '')
            op = sorted(set(o for o in ids if o in ods and ods[o].get('status') == 'OPEN'))
            other = sorted(set(o for o in ids if o in ods and ods[o].get('status') != 'OPEN')
                           | set('UNREGISTERED:' + o for o in ids if o not in ods))
            if a == 0:
                att = []
            elif path == REGP:
                eid = reg_ids.get(a)
                att = [m['row_id'] for m in matrix_rows if eid and eid in m['cited_ids'].split(';')]
            else:
                att = [m['row_id'] for m in matrix_rows
                       if m['path'] == path and int(m['line_start']) <= a <= int(m['line_end'])][:1]
            prior = ('N6-' + ident) if sid == 'N8' else (ident if ident[:4] == 'N4-U' and ident[4:].isdigit() else '')
            ovr, note = 'none', 'none'
            if prior:
                if prior not in prior_state:
                    problems.append('%s:%d prior %s missing' % (f, ln, prior))
                    prior = ''
                else:
                    st = prior_state[prior]
                    if st in UNRES and pers == 'PRESENT' and OVR[pv]:
                        ovr = '%s->%s' % (st, OVR[pv])
                        prior_state[prior] = OVR[pv]
                    elif st not in UNRES:
                        note = 'prior persistence %s determined mechanically; kept' % st
                    else:
                        note = 'not overridden (%s)' % ('untied' if pers != 'PRESENT' else pv)
            recs.append(dict(source=sid, item='%s-%s' % (sid, ident), source_record_line='%s:%d' % (f, ln),
                             target_file=path, locator=d[kloc], item_persistence=pers, raw_faithfulness=raw,
                             tier=FAITH[raw], persistence_verdict=pv, prior_item=prior or 'none', prior_override=ovr,
                             note=note, open_ods=';'.join(op) or 'none',
                             non_open_or_unregistered_ods=';'.join(other) or 'none', rows=';'.join(att) or '(none)',
                             source_blocker_field=d[kblk] or '(empty)', **_a2(d[kblk] or '', ids)))
    keys = [x['item'] for x in recs]
    for k in sorted(set(keys)):
        if keys.count(k) > 1:
            problems.append('item key %s recomputed %d times' % (k, keys.count(k)))
    priors = [x['prior_item'] for x in recs if x['prior_item'] != 'none']
    for p in sorted(set(priors)):
        if priors.count(p) > 1:
            problems.append('prior %s mapped by %d rows' % (p, priors.count(p)))
    return recs, problems


def check(root, mdir, recs, items_rows):
    """Compare recs with items_n78.csv and check the S6 attribution. Returns list of (kind,key,mine,prim,ok)."""
    out = []
    h, rs = _csv(_txt(mdir, 'items_n78.csv'))
    prim = {}
    pkeys = [dict(zip(h, r)).get('item', '') for _, r in rs]
    dup = sorted(set(k for k in pkeys if pkeys.count(k) > 1))
    out.append(('n78', 'items_n78.csv item keys unique', 'unique', ' '.join(dup) or 'unique', not dup))
    for _, r in rs:
        d = dict(zip(h, r))
        prim[d['item']] = d
    mine = {x['item']: x for x in recs}
    for k in sorted(set(mine) | set(prim)):
        for col in ('source', 'source_blocker_field', 'od_ids_sealed_s5', 'od_ids_grouped_shorthand',
                    'source_denies_direct_od_coverage', 'od_reference_reading', 'source_record_line', 'target_file', 'locator', 'item_persistence', 'raw_faithfulness', 'tier',
                    'persistence_verdict', 'prior_item', 'prior_override', 'note', 'open_ods',
                    'non_open_or_unregistered_ods', 'rows'):
            a = mine.get(k, {}).get(col, '(not computed)')
            b = prim.get(k, {}).get(col, '(absent)')
            out.append(('n78', '%s|%s' % (k, col), a, b, a == b))
    # effect rows: rows of new items, plus rows of overridden prior items (prior rows from items.csv)
    prow = {d['item']: d['rows'] for d in items_rows}
    eff = {}
    for x in recs:
        if x['rows'] != '(none)':
            for rid in x['rows'].split(';'):
                eff.setdefault(rid, set()).add(x['item'])
        if x['prior_override'] != 'none':
            for rid in [y for y in prow.get(x['prior_item'], '').split(';') if y]:
                eff.setdefault(rid, set()).add(x['prior_item'])
    h, rs = _csv(_txt(mdir, 'matrix.csv'))
    now = {dict(zip(h, r))['row_id']: dict(zip(h, r))['readiness_class'] for _, r in rs}
    h, rs = _csv(_txt(root, 'data/lab/readiness_matrix-t1229-1678d3/matrix.csv'))
    r3 = {dict(zip(h, r))['row_id']: dict(zip(h, r))['readiness_class'] for _, r in rs}
    h, rs = _csv(_txt(mdir, 'class_changes.csv'))
    cc = {}
    for _, r in rs:
        d = dict(zip(h, r))
        cc[d['row_id']] = d
    changed = sorted(k for k in now if now[k] != r3.get(k))
    out.append(('attr', 'row set equals r3', str(len(now)), str(len(r3)), set(now) == set(r3)))
    out.append(('attr', 'class_changes rows', ' '.join(changed), ' '.join(sorted(cc)), changed == sorted(cc)))
    for k in sorted(now):
        if k in eff:
            continue
        out.append(('attr', 'no-effect row keeps r3 class|%s' % k, r3.get(k, '(absent)'), now[k], r3.get(k) == now[k]))
    for k in changed:
        got = set(s.split('[', 1)[0] for s in cc.get(k, {}).get('attributing_items', '').split(';') if s)
        want = eff.get(k, set())
        out.append(('attr', 'changed row has effect|%s' % k, ' '.join(sorted(want)), ' '.join(sorted(got)),
                    bool(want) and want == got))
        c = cc.get(k, {})
        out.append(('attr', 'changed row classes|%s' % k, '%s->%s' % (r3.get(k), now[k]),
                    '%s->%s' % (c.get('class_r3'), c.get('class_successor')),
                    (c.get('class_r3'), c.get('class_successor')) == (r3.get(k), now[k])))
    # od_dependency: one COUNTERFACTUAL row per OD-005..OD-021
    h, rs = _csv(_txt(mdir, 'od_dependency.csv'))
    od = [dict(zip(h, r)) for _, r in rs]
    want = ['OD-%03d' % k for k in range(5, 22)]
    out.append(('od', 'od_dependency ids', ' '.join(want), ' '.join(d['od'] for d in od), [d['od'] for d in od] == want))
    out.append(('od', 'od_dependency label', 'COUNTERFACTUAL', ' '.join(sorted(set(d['label'] for d in od))),
                all(d['label'] == 'COUNTERFACTUAL' for d in od)))
    # blockers: every tied N7/N8 item of tier ERROR-FOUND/MISSING-PREMISE is listed (inherited inclusion rule)
    h, rs = _csv(_txt(mdir, 'blockers.csv'))
    bl = set(dict(zip(h, r))['item'] for _, r in rs)
    # Addendum 2 F1/F2/F3: complete source field and OD-reference columns for N7/N8 blocker rows; assignment column
    for _, r in rs:
        d = dict(zip(h, r))
        want = 'ASSIGNED' if d['blocking'] != 'none' else 'UNASSIGNED-NO-OD-OR-CHECKER-RECORDED'
        out.append(('blk', 'blocking_assignment|%s' % d['item'], want, d.get('blocking_assignment', '(absent)'),
                    d.get('blocking_assignment') == want))
        x = mine.get(d['item'])
        if x is None:
            continue
        for col, val in (('record_evidence', 'N7/N8 blocker field: ' + x['source_blocker_field']),
                         ('od_ids_sealed_s5', x['od_ids_sealed_s5']),
                         ('od_ids_grouped_shorthand', x['od_ids_grouped_shorthand']),
                         ('source_denies_direct_od_coverage', x['source_denies_direct_od_coverage']),
                         ('od_reference_reading', x['od_reference_reading'])):
            out.append(('blk', '%s|%s' % (d['item'], col), val, d.get(col, '(absent)'), d.get(col) == val))
    need = sorted(x['item'] for x in recs if x['tier'] in ('ERROR-FOUND', 'MISSING-PREMISE')
                  and x['item_persistence'] in ('PRESENT', 'UNRESOLVED-PERSISTENCE'))
    out.append(('blk', 'N7/N8 ERROR-FOUND/MISSING-PREMISE items in blockers.csv', ' '.join(need),
                ' '.join(sorted(x for x in bl if x in need)), all(x in bl for x in need)))
    return out
