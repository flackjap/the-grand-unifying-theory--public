#!/usr/bin/env python3
"""Mechanical tally of register statuses, committed review records, owner-decision
open/resolved markers, and draft-header status consistency (task t1218-fb2b1d).

Definitions: research/track-d/D2-section9-t1218-fb2b1d/PREREG.md (T1-T5).
Standard library only; run as  python3 -I sim/lab/d2_report/section9-t1218-fb2b1d/tally_provenance.py [--out DIR]
Deterministic: sorted iteration, no timestamps in outputs.
"""
import argparse, csv, glob, hashlib, io, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
REGISTER = 'publication/2026-12/CLAIMS_REGISTER.md'
TR = 'publication/2026-12/TECHNICAL_REPORT.md'
ART = 'publication/2026-12/POPULAR_SCIENCE_ARTICLE.md'
OD = 'docs/research/OWNER_DECISIONS.md'
RECDIR = 'docs/research/review-records'
MAPPING_R2 = 'sim/lab/d1_register/review_mapping_r2.json'
OUT_DEFAULT = 'data/lab/d2_report/section9-t1218-fb2b1d'
STATUSES = ['UNREVIEWED · CONTESTED', 'UNREVIEWED', 'REVIEWED-SAME-PROVIDER · CONTESTED',
            'REVIEWED-SAME-PROVIDER', 'REVIEWED-CROSS-PROVIDER · CONTESTED',
            'REVIEWED-CROSS-PROVIDER', 'RETRACTED']
REQ = ['task_id', 'revision', 'task_author_provider', 'reviewer_provider', 'independence',
       'verdict', 'integrated_revision']
TASK_CITED_OD = ['OD-006', 'OD-007', 'OD-010', 'OD-012']


def p(rel):
    return os.path.join(ROOT, rel)


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha_file(rel):
    with open(p(rel), 'rb') as fh:
        return sha_bytes(fh.read())


def read(rel):
    with open(p(rel), encoding='utf-8') as fh:
        return fh.read()


def split_row(line):
    """Same splitting rule as sim/lab/d1_register/check_register.py split_row."""
    cells, cur, in_math, in_code = [], '', False, False
    body = line.strip()
    if body.startswith('|'):
        body = body[1:]
    if body.endswith('|'):
        body = body[:-1]
    i = 0
    while i < len(body):
        ch = body[i]
        if ch == '\\' and i + 1 < len(body) and body[i + 1] == '|':
            cur += '\\|'
            i += 2
            continue
        if ch == '`' and not in_math:
            in_code = not in_code
        elif ch == '$' and not in_code:
            in_math = not in_math
        if ch == '|' and not in_math and not in_code:
            cells.append(cur)
            cur = ''
        else:
            cur += ch
        i += 1
    cells.append(cur)
    return [c.strip() for c in cells]


# ---------------- T1 register ----------------
def tally_register(text):
    L = text.split('\n')
    hdr = [i for i, l in enumerate(L) if l.startswith('| ID | Claim | Kind | Scope | Source | Status |')]
    if len(hdr) != 1:
        raise SystemExit('T1: expected exactly one entry-table header, found %d' % len(hdr))
    s = hdr[0] + 2
    e = s
    while e < len(L) and L[e].startswith('|'):
        e += 1
    rows, odd, unknown = [], [], []
    for k in range(s, e):
        c = split_row(L[k])
        eid = c[0].strip('*')
        st = c[-2]
        if len(c) != 7:
            odd.append((k + 1, eid, len(c)))
        if st not in STATUSES:
            unknown.append((k + 1, eid, st))
        rows.append((eid, eid.rsplit('-', 1)[0], st, k + 1))
    return rows, (s + 1, e), odd, unknown


# ---------------- T2 records ----------------
def tally_records():
    files = sorted(glob.glob(p(RECDIR + '/*/*.json')))
    allfiles = sorted(f for f in glob.glob(p(RECDIR + '/**/*'), recursive=True) if os.path.isfile(f))
    recs, bad, hashes = [], [], []
    for f in allfiles:
        rel = os.path.relpath(f, ROOT)
        with open(f, 'rb') as fh:
            b = fh.read()
        hashes.append((rel, sha_bytes(b)))
        if f not in files:
            bad.append((rel, 'not a <task>/<file>.json record path'))
            continue
        try:
            d = json.loads(b.decode('utf-8'))
        except Exception as ex:  # noqa: BLE001
            bad.append((rel, 'JSON decode error: %s' % type(ex).__name__))
            continue
        if not isinstance(d, dict):
            bad.append((rel, 'not a JSON object'))
            continue
        miss = [k for k in REQ if k not in d]
        if miss:
            bad.append((rel, 'missing fields: ' + ','.join(miss)))
            continue
        rv = d.get('review')
        recs.append({
            'path': rel, 'schema': d.get('schema', ''), 'task_id': d['task_id'], 'track': d.get('track', ''),
            'revision': d['revision'], 'author': d['task_author_provider'], 'reviewer': d['reviewer_provider'],
            'independence': d['independence'], 'verdict': d['verdict'],
            'integrated': bool(d['integrated_revision']), 'pr': d.get('pr') or '',
            'withheld': rv is None, 'dispositions': isinstance(rv, dict) and 'claim_dispositions' in rv,
            'title': d.get('task_title') or '', 'reviewed_at': str(d.get('reviewed_at') or '')})
    agg = sha_bytes(''.join('%s  %s\n' % (h, r) for r, h in hashes).encode('utf-8'))
    return recs, bad, hashes, agg


# ---------------- T3 rule ----------------
RULE_RE = re.compile(r'<!-- D1-R2-STATUS-RULE-BEGIN -->\n(.*?)<!-- D1-R2-STATUS-RULE-END -->', re.S)


def rule_info(text):
    m = RULE_RE.search(text)
    h = sha_bytes(m.group(1).encode('utf-8'))
    l0 = text[:m.start()].count('\n') + 1
    l1 = text[:m.end()].count('\n') + 1
    with open(p(MAPPING_R2), encoding='utf-8') as fh:
        rec = json.load(fh).get('status_rule_sha256', '')
    return h, rec, l0, l1


# ---------------- T4 owner decisions ----------------
def owner_decisions(text):
    out, cur = {}, None
    for i, l in enumerate(text.split('\n'), 1):
        m = re.match(r'^### (OD-\d{3})\b', l)
        if m:
            cur = m.group(1)
            out[cur] = {'line': i, 'state': 'open'}
            continue
        if cur and l.startswith('- Opened') and 'resolved' in l:
            out[cur]['state'] = 'resolved'
    return out


# ---------------- T5 header consistency ----------------
def related(label, recs):
    rx = re.compile(r'\b' + re.escape(label) + r'(?!\d)')
    return [r for r in recs if rx.search(r['title'])]


def units_of(line):
    bold = re.findall(r'\*\*(.+?)\*\*', line)
    rest = re.sub(r'\*\*(.+?)\*\*', ' ', line).strip().lstrip('>').strip()
    u = list(bold)
    if re.search(r'[A-Za-z]', rest):
        u.append(rest)
    return u


def baseline_for(n):
    best = None
    for f in glob.glob(p('sim/lab/d1_register/r*_status_baseline.json')):
        m = re.match(r'r(\d+)_status_baseline\.json$', os.path.basename(f))
        if m and int(m.group(1)) < n and (best is None or int(m.group(1)) > best[0]):
            best = (int(m.group(1)), f)
    return best


def header_checks(recs, reg_status):
    rows = []
    tr = read(TR).split('\n')
    stmt = []
    for i, l in enumerate(tr, 1):
        if l.startswith('## '):
            break
        if l.startswith('> '):
            stmt.append((TR, i, l))
    art = read(ART)
    for i, l in enumerate(art.split('\n'), 1):
        if l.startswith('*Editorial:* PROVISIONAL DRAFT'):
            stmt.append((ART, i, l))
    for f, ln, line in stmt:
        prev = ''
        for k, u in enumerate(units_of(line), 1):
            m = re.search(r'D[123] r\d+', u)
            label = m.group(0) if m else prev
            prev = label
            loc = '%s:%d:u%d' % (f, ln, k)
            rel = related(label, recs) if label else []
            relids = ';'.join(sorted({r['path'] for r in rel}))
            low = u.lower()

            def add(chk, verdict, detail):
                rows.append([loc, label, chk, verdict, detail, relids])
            if 'not peer-reviewed' in low:
                ok = all(r['schema'] == 'gutlab-review-record/1' for r in recs)
                add('K0', 'CONSISTENT' if ok else 'MISMATCH', 'all committed records are lab records (schema gutlab-review-record/1)' if ok else 'non-lab record schema present')
            if 'UNREVIEWED' in u:
                acc = [r for r in rel if r['verdict'] == 'accept' and r['integrated']]
                if not rel:
                    add('K1', 'UNCHECKABLE', 'no committed record with a task_title naming %s' % (label or '(no label)'))
                elif acc:
                    add('K1', 'MISMATCH', 'header says UNREVIEWED; accepting integrated record(s): ' + ';'.join('%s (%s, %s)' % (r['path'], r['independence'], r['verdict']) for r in acc))
                else:
                    add('K1', 'CONSISTENT', 'related records exist, none accepting and integrated')
            if 'after a same-provider review' in low or 'after same-provider reviews' in low:
                sp = [r for r in rel if r['independence'] == 'same-provider']
                add('K2a', 'CONSISTENT' if sp else ('MISMATCH' if rel else 'UNCHECKABLE'),
                    '%d related same-provider record(s)' % len(sp) if rel else 'no related record')
            if ('same-provider review only' in low or 'at most a same-provider review' in low
                    or 'at most same-provider review' in low):
                xp = [r for r in rel if r['independence'] == 'cross-provider']
                xpa = [r for r in xp if r['verdict'] == 'accept']
                sp = [r for r in rel if r['independence'] == 'same-provider']
                if not rel:
                    add('K2b', 'UNCHECKABLE', 'no related record')
                elif xpa:
                    add('K2b', 'MISMATCH', 'cross-provider accepting record(s) exist')
                elif sp and not xp:
                    add('K2b', 'CONSISTENT', '%d same-provider record(s), no cross-provider record' % len(sp))
                elif not sp and not xp:
                    add('K2b', 'CONSISTENT-PENDING', 'related records, none same-provider')
                else:
                    add('K2b', 'CONSISTENT', 'cross-provider record(s) exist but none accepting')
            if 'after a cross-provider review' in low or 'after the second cross-provider review' in low:
                xp = [r for r in rel if r['independence'] == 'cross-provider']
                add('K3', 'CONSISTENT' if xp else ('MISMATCH' if rel else 'UNCHECKABLE'),
                    '%d related cross-provider record(s)' % len(xp) if rel else 'no committed record with a task_title naming %s' % label)
            if 'no status change' in low:
                m1 = re.search(r'D1 r(\d+)', u)
                b = baseline_for(int(m1.group(1))) if m1 else None
                if not b:
                    add('K4', 'UNCHECKABLE', 'no D1 label or no earlier baseline')
                else:
                    with open(b[1], encoding='utf-8') as fh:
                        base = json.load(fh)['status']
                    diff = sorted(k for k, v in base.items() if reg_status.get(k) != v)
                    add('K4', 'CONSISTENT' if not diff else 'INDETERMINATE',
                        'register statuses equal r%d baseline on its %d IDs' % (b[0], len(base)) if not diff else 'differs from r%d baseline: %s' % (b[0], ','.join(diff)))
            if 'cite only reviewed-cross-provider entries' in low:
                zone = re.search(r'<!-- HEADLINE-BEGIN -->(.*?)<!-- HEADLINE-END -->', art, re.S).group(1)
                mc = re.search(r'\n## Conclusions\n(.*?)(\n## |\Z)', art, re.S)
                zone += mc.group(1) if mc else ''
                ids = sorted(set(re.findall(r'\[reg: ([A-Z][A-Z0-9]*-\d+)', zone)))
                bad = [i for i in ids if reg_status.get(i) != 'REVIEWED-CROSS-PROVIDER']
                add('K5', 'MISMATCH' if bad else 'CONSISTENT',
                    ('%d headline-zone reg IDs; not REVIEWED-CROSS-PROVIDER: ' % len(ids) + ','.join(bad)) if bad else '%d headline-zone reg IDs, all REVIEWED-CROSS-PROVIDER' % len(ids))
    return rows


# ---------------- r1 addition (disclosed post-PREREG; REPORT.md section 7, item 6) ----------------
# For every K1 unit: the technical-report section editorial lines that name the same task label
# ("*Editorial:* ... lab task <label>"), the review conventions stated there and in the header unit
# itself, and a reading with fixed precedence. Also the direction of every MISMATCH verdict.
# This does not change any K1 verdict; it records the section-local context of each verdict.
CONV_PATTERNS = [
    ('record-accept-rule', r'until a review record of task D2 accepts it'),
    ('same-provider-read-no-change', r'same-provider read does not change'),
    ('cross-provider-read-pending',
     r'no cross-provider read|needs a cross-provider read|cross-provider read (?:is )?(?:still )?(?:needed|required)'),
    ('same-provider-review-mentioned',
     r'at most (?:a )?same-provider review|same-provider review only|after (?:a )?same-provider reviews?'),
]
READINGS = ['RULE-AS-K1', 'SP-READ-NO-CHANGE', 'XP-READ-PENDING', 'NOT-STATED']
OVERSTATING_CHECKS = {'K0', 'K2a', 'K3', 'K5'}   # MISMATCH = header claims more than the records show
UNDERSTATING_CHECKS = {'K1', 'K2b'}              # MISMATCH = header claims less than the records show


def conventions(text):
    c = [name for name, rx in CONV_PATTERNS if re.search(rx, text)]
    return c or ['none-stated']


def reading(ed, hd):
    if 'record-accept-rule' in ed:
        return 'RULE-AS-K1'
    if 'same-provider-read-no-change' in ed:
        return 'SP-READ-NO-CHANGE'
    if 'cross-provider-read-pending' in ed or 'cross-provider-read-pending' in hd:
        return 'XP-READ-PENDING'
    return 'NOT-STATED'


def header_interpretation(hrows):
    tr = read(TR).split('\n')
    eds = [(i, l) for i, l in enumerate(tr, 1) if l.startswith('*Editorial:*')]
    out, cnt = [], {}
    for loc, label, chk, verdict, _d, _r in hrows:
        if chk != 'K1':
            continue
        ln, u = int(loc.split(':')[1]), int(loc.split(':u')[-1])
        unit = units_of(tr[ln - 1])[u - 1]
        rx = re.compile(r'lab task ' + re.escape(label) + r'(?!\d)')
        hits = [(i, l) for i, l in eds if rx.search(l)]
        edc = sorted({c for _, l in hits for c in conventions(l)}) if hits else ['no-editorial']
        hdc = conventions(unit)
        rd = reading(edc, hdc)
        out.append(['conv', loc, '|'.join([label, ';'.join('TR:%d' % i for i, _ in hits) or '-',
                                            ';'.join(edc), ';'.join(hdc), verdict, rd])])
        if verdict == 'MISMATCH':
            cnt[rd] = cnt.get(rd, 0) + 1
    for rd in READINGS:
        out.append(['k1_mismatch_reading', rd, cnt.get(rd, 0)])
    out.append(['direction', 'overstating_mismatch',
                sum(1 for r in hrows if r[3] == 'MISMATCH' and r[2] in OVERSTATING_CHECKS)])
    out.append(['direction', 'understating_mismatch',
                sum(1 for r in hrows if r[3] == 'MISMATCH' and r[2] in UNDERSTATING_CHECKS)])
    out.append(['direction', 'mismatch_total', sum(1 for r in hrows if r[3] == 'MISMATCH')])
    return out


# ---------------- r2 additions (disclosed post-PREREG; REPORT.md section 7, items 13-14) ----------------
# (a) Input drift: PREREG.md section 2 hashes versus the hashes of the snapshot actually tallied.
PREREG_HASHES = [
    ('publication/2026-12/CLAIMS_REGISTER.md', '6fc704c79cd4b6de85b94e80841e40461bad432ccb04592bfa1e1a489c69df7f'),
    ('publication/2026-12/TECHNICAL_REPORT.md', '81a2d0cf3c8747f4eb0abd231871c17c667718b834b2f20809d1204ce55da61e'),
    ('publication/2026-12/POPULAR_SCIENCE_ARTICLE.md', 'e16d654b87a6990fbffe4775be5929512b41422ca10a8d928074afaa886a5172'),
    ('docs/research/OWNER_DECISIONS.md', 'dfe23e56cada45e26e8e1b563d932be95dec384a23613b6d9776e0753b242fde'),
    ('sim/lab/d1_register/r10_status_baseline.json', '29ba254f86516a1c15963ee65aa1c3fbd7590be8857c4357f7d6bbd6401ba239'),
]
# Aggregate recorded in revisions r0/r1 (PREREG.md gives the formula, not the value).
PRIOR_RECORD_AGGREGATE = '75160af269a5db027669d5ba8bef2796e41bfa0e8225a918da3e853cb9a2ebcc'

# (b) Post-review edits. K1 ignores the record's revision and any edit made after the review. For each
# K1 MISMATCH unit this lists the OTHER technical-report header units that (1) use edit wording,
# (2) carry a date on or after the latest accepting record's reviewed_at date, and (3) name a section
# reference (Section N, §N, §N.x, §§N.x-...) with the same top-level number as a section named in the
# unit or in another unit with the same label on the same header line. Granularity is the top-level section, so the list is over-inclusive by construction. Same-date
# units are listed as SAME-DAY (order not determinable from dates). This changes no verdict.
EDIT_RX = re.compile(r'correct|qualif|replac|revis', re.I)
SEC_RX = re.compile(r'(?:Section|§§?)\s*(\d+)')
DATE_RX = re.compile(r'\d{4}-\d{2}-\d{2}')


def tr_units():
    tr = read(TR).split('\n')
    out = []
    for i, l in enumerate(tr, 1):
        if l.startswith('## '):
            break
        if not l.startswith('> '):
            continue
        prev_l, prev_d = '', ''
        for k, u in enumerate(units_of(l), 1):
            m = re.search(r'D[123] r\d+', u)
            lab = m.group(0) if m else prev_l
            d = DATE_RX.search(u)
            dt = d.group(0) if d else prev_d
            prev_l, prev_d = lab, dt
            out.append(('%s:%d:u%d' % (TR, i, k), lab, dt, u))
    return out


def post_review_edits(hrows, recs):
    units = tr_units()
    out, n_with, n_without = [], 0, 0
    for loc, label, chk, verdict, _d, _r in hrows:
        if chk != 'K1' or verdict != 'MISMATCH':
            continue
        u = next(x for x in units if x[0] == loc)
        # sections named by all units on the same header line that carry the same task label
        ln_ = loc.rsplit(':u', 1)[0] + ':u'
        secs = sorted({int(s) for x in units if x[0].startswith(ln_) and x[1] == label for s in SEC_RX.findall(x[3])})
        acc = [r for r in related(label, recs) if r['verdict'] == 'accept' and r['integrated']]
        rdate = max(r['reviewed_at'][:10] for r in acc)
        later = []
        for oloc, olab, odt, otext in units:
            if olab == label or not odt or odt < rdate or not EDIT_RX.search(otext):
                continue
            hit = sorted({int(s) for s in SEC_RX.findall(otext)} & set(secs))
            if hit:
                later.append('%s(%s;%s;%s;sections=%s)' % (oloc.split('.md:')[1], olab, odt,
                             'AFTER' if odt > rdate else 'SAME-DAY', ','.join(map(str, hit))))
        acc_s = ';'.join('%s@r%s@%s' % (r['path'].split('review-records/')[1], r['revision'], r['reviewed_at'][:10])
                         for r in sorted(acc, key=lambda r: r['path']))
        out.append(['post_review', loc, '|'.join([label, 'sections=' + ','.join(map(str, secs)), 'accepting=' + acc_s,
                                                   'later=' + (';'.join(later) or '-')])])
        out.append(['post_review_n', loc, len(later)])
        n_with += 1 if later else 0
        n_without += 0 if later else 1
    out.append(['post_review_count', 'k1_mismatch_with_later_edit_units', n_with])
    out.append(['post_review_count', 'k1_mismatch_without_later_edit_units', n_without])
    return out


def input_drift(agg):
    out = []
    for rel, h in PREREG_HASHES:
        cur = sha_file(rel)
        out.append(['input_drift', rel, 'prereg=%s|current=%s|%s' % (h, cur, 'SAME' if h == cur else 'CHANGED')])
    out.append(['input_drift', RECDIR + '/** (aggregate)', 'r0r1=%s|current=%s|%s' % (
        PRIOR_RECORD_AGGREGATE, agg, 'SAME' if agg == PRIOR_RECORD_AGGREGATE else 'CHANGED')])
    out.append(['input_drift_count', 'changed', sum(1 for r in out if r[2].endswith('CHANGED'))])
    return out


def write_csv(path, header, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator='\n')
    w.writerow(header)
    for r in rows:
        w.writerow(r)
    with open(path, 'w', encoding='utf-8', newline='') as fh:
        fh.write(buf.getvalue())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default=OUT_DEFAULT)
    a = ap.parse_args()
    out = p(a.out) if not os.path.isabs(a.out) else a.out
    os.makedirs(out, exist_ok=True)
    fails = []
    regtext = read(REGISTER)
    rows, block, odd, unknown = tally_register(regtext)
    if unknown:
        fails.append('T1 unknown statuses: %r' % unknown)
    fams = sorted({r[1] for r in rows})
    cnt = {(f, s): 0 for f in fams for s in STATUSES}
    for _, f, s, _ in rows:
        if s in STATUSES:
            cnt[(f, s)] += 1
    reg_status = {r[0]: r[2] for r in rows}
    rrows = [['meta', 'register_path', REGISTER], ['meta', 'register_sha256', sha_file(REGISTER)],
             ['meta', 'entry_table_lines', '%d-%d' % (block[0], block[1])],
             ['meta', 'rows_parsed', len(rows)], ['meta', 'rows_cellcount_not_7', len(odd)],
             ['meta', 'rows_unknown_status', len(unknown)]]
    for f in fams:
        for s in STATUSES:
            rrows.append(['family_status', '%s|%s' % (f, s), cnt[(f, s)]])
        rrows.append(['family_total', f, sum(cnt[(f, s)] for s in STATUSES)])
    for s in STATUSES:
        rrows.append(['status_total', s, sum(cnt[(f, s)] for f in fams)])
    tot_s = sum(cnt.values())
    tot_f = sum(sum(cnt[(f, s)] for s in STATUSES) for f in fams)
    rrows.append(['check', 'status_totals_sum', tot_s])
    rrows.append(['check', 'family_totals_sum', tot_f])
    rrows.append(['check', 'reconciled', 'yes' if tot_s == tot_f == len(rows) and not unknown else 'NO'])
    if not (tot_s == tot_f == len(rows)):
        fails.append('T1 reconciliation failed')
    rh, rrec, rl0, rl1 = rule_info(regtext)
    rrows += [['rule', 'status_rule_sha256', rh], ['rule', 'status_rule_sha256_recorded_review_mapping_r2', rrec],
              ['rule', 'status_rule_match', 'yes' if rh == rrec else 'NO'],
              ['rule', 'status_rule_lines', '%d-%d' % (rl0, rl1)]]
    ods = owner_decisions(read(OD))
    rrows.append(['meta', 'owner_decisions_sha256', sha_file(OD)])
    for k in sorted(ods):
        rrows.append(['owner_decision', k, ods[k]['state']])
    for k in TASK_CITED_OD:
        if k not in ods:
            rrows.append(['owner_decision_absent', k, 'not in %s' % OD])
    rrows.append(['owner_decision_count', 'open', sum(1 for v in ods.values() if v['state'] == 'open')])
    rrows.append(['owner_decision_count', 'resolved', sum(1 for v in ods.values() if v['state'] == 'resolved')])
    for ln, eid, n in odd:
        rrows.append(['row_cellcount', '%s@%d' % (eid, ln), n])
    write_csv(os.path.join(out, 'register_status_tally.csv'), ['kind', 'key', 'value'], rrows)

    recs, bad, hashes, agg = tally_records()
    vrows = [['meta', 'records_dir', RECDIR], ['meta', 'files_total', len(hashes)],
             ['meta', 'records_parsed', len(recs)], ['meta', 'records_unparseable', len(bad)],
             ['meta', 'review_records_aggregate_sha256', agg],
             ['meta', 'task_ids', len({r['task_id'] for r in recs})]]
    for rel, why in bad:
        vrows.append(['unparseable', rel, why])
    pairs = sorted({(r['author'], r['reviewer']) for r in recs})
    verdicts = sorted({r['verdict'] for r in recs})
    s = 0
    for a_, b_ in pairs:
        for v in verdicts:
            n = sum(1 for r in recs if (r['author'], r['reviewer'], r['verdict']) == (a_, b_, v))
            s += n
            vrows.append(['pair_verdict', '%s>%s|%s' % (a_, b_, v), n])
    for ind in sorted({r['independence'] for r in recs}):
        for v in verdicts:
            vrows.append(['independence_verdict', '%s|%s' % (ind, v),
                          sum(1 for r in recs if (r['independence'], r['verdict']) == (ind, v))])
    for v in verdicts:
        vrows.append(['verdict_total', v, sum(1 for r in recs if r['verdict'] == v)])
    vrows.append(['derived', 'accept_integrated', sum(1 for r in recs if r['verdict'] == 'accept' and r['integrated'])])
    vrows.append(['derived', 'withheld', sum(1 for r in recs if r['withheld'])])
    vrows.append(['derived', 'with_claim_dispositions', sum(1 for r in recs if r['dispositions'])])
    vrows.append(['derived', 'empty_task_title', sum(1 for r in recs if not r['title'])])
    # r1 addition (disclosed post-PREREG): tasks whose records name more than one provider.
    tids = sorted({r['task_id'] for r in recs})
    vrows.append(['derived', 'tasks_multi_reviewer_provider',
                  sum(1 for t in tids if len({r['reviewer'] for r in recs if r['task_id'] == t}) > 1)])
    vrows.append(['derived', 'tasks_multi_author_provider',
                  sum(1 for t in tids if len({r['author'] for r in recs if r['task_id'] == t}) > 1)])
    for tr_ in sorted({r['track'] for r in recs}):
        vrows.append(['track', tr_, sum(1 for r in recs if r['track'] == tr_)])
    inc = [r for r in recs if (r['author'] == r['reviewer']) != (r['independence'] == 'same-provider')]
    vrows.append(['check', 'independence_label_inconsistent', len(inc)])
    for r in inc:
        vrows.append(['finding', r['path'], 'independence label vs provider pair'])
    vrows.append(['check', 'pair_verdict_sum', s])
    vrows.append(['check', 'reconciled', 'yes' if s == len(recs) and len(recs) + len(bad) == len(hashes) else 'NO'])
    if not (s == len(recs) and len(recs) + len(bad) == len(hashes)):
        fails.append('T2 reconciliation failed')
    for r in recs:
        vrows.append(['record', r['path'], '|'.join([r['task_id'], r['track'], 'r%s' % r['revision'], r['author'],
                      r['reviewer'], r['independence'], r['verdict'], 'integrated' if r['integrated'] else 'not-integrated',
                      'withheld' if r['withheld'] else 'text', 'dispositions' if r['dispositions'] else 'no-dispositions',
                      r['title'][:60].replace('|', '/')])])
    for rel, h in hashes:
        vrows.append(['sha256', rel, h])
    write_csv(os.path.join(out, 'review_records_tally.csv'), ['kind', 'key', 'value'], vrows)

    hrows = header_checks(recs, reg_status)
    write_csv(os.path.join(out, 'header_consistency.csv'),
              ['locator', 'task_label', 'check', 'verdict', 'detail', 'related_records'], hrows)
    # r1: the input hashes (revision 0 wrote them to a separate inputs_sha256.txt) are written as
    # `input_sha256` rows of header_interpretation.csv, to keep the patch within the file limit.
    inputs = [REGISTER, TR, ART, OD, MAPPING_R2] + sorted(
        os.path.relpath(f, ROOT) for f in glob.glob(p('sim/lab/d1_register/r*_status_baseline.json')))
    irows = [['input_sha256', rel, sha_file(rel)] for rel in inputs]
    irows.append(['input_sha256', RECDIR + '/** (aggregate)', agg])
    write_csv(os.path.join(out, 'header_interpretation.csv'), ['kind', 'key', 'value'],
              header_interpretation(hrows) + post_review_edits(hrows, recs) + irows + input_drift(agg))
    print('T1 rows=%d families=%d reconciled=%s' % (len(rows), len(fams), 'yes' if tot_s == tot_f == len(rows) and not unknown else 'NO'))
    print('T2 files=%d parsed=%d unparseable=%d reconciled=%s' % (len(hashes), len(recs), len(bad), 'yes' if s == len(recs) else 'NO'))
    print('T3 rule hash match=%s' % ('yes' if rh == rrec else 'NO'))
    print('T5 header rows=%d MISMATCH=%d' % (len(hrows), sum(1 for r in hrows if r[3] == 'MISMATCH')))
    if fails:
        print('FAIL: ' + '; '.join(fails))
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
