#!/usr/bin/env python3
"""Release inventory r2 (task t1226-724016), adapted from t1222-61f333 inventory.py.

Read-only on all inputs. Rules: research/track-d/release-inventory-r2-t1226-724016/PREREG.md
(adaptations A1-A9 in its section 4). Python 3 standard library only.

Usage:
  inventory.py --hash start|end [--root R] [--out D]   record / re-check input SHA-256
  inventory.py --verify-hashes FILE [--root R]           exit 1 if any hash in FILE's start block differs
  inventory.py [--root R] [--out D]                      run the inventory (+ delta vs 12-22)
Exit codes: 0 ok; 1 hash mismatch; 3 structural error (R-*, O-*, D-*).
"""
import argparse
import ast
import csv
import hashlib
import io
import json
import os
import re
import sys

DOCS = [
    ('TR', 'publication/2026-12/TECHNICAL_REPORT.md'),
    ('ART', 'publication/2026-12/POPULAR_SCIENCE_ARTICLE.md'),
    ('S1', 'research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md'),
    ('S2', 'research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md'),
    ('S9', 'research/track-d/D2-section9-t1218-fb2b1d/SECTION9_DRAFT.md'),
]
REG = 'publication/2026-12/CLAIMS_REGISTER.md'
ODJ = 'docs/research/owner-decisions.json'
ODM = 'docs/research/OWNER_DECISIONS.md'
BASE_DIR = 'data/lab/release_inventory-t1222-61f333'          # A5: 12-22 delta baseline
R31 = 'sim/lab/d2_r31_b6dalg-t1226-cf809a/check_r31.py'       # A3/A4: D16 source
R33P_TARGETS = 'data/lab/d2_r33p_b6d7cell-t1226-c7633b/targets.csv'
D16 = [440, 445, 477, 682, 683, 793, 814, 843, 1107, 1115, 1117, 1118]  # PREREG section 5
HASH_DIRS = ['publication/2026-12', 'docs/research/review-records',           # t1222 set
             BASE_DIR, 'sim/lab/release_inventory-t1222-61f333',               # A2 additions
             'research/track-d/release-inventory-t1222-61f333']
HASH_FILES = [p for _, p in DOCS] + [REG, ODJ, ODM, 'sim/lab/d3_article/README.md', R31, R33P_TARGETS]
OD_SET_RE = re.compile(r'(?:^|\| )(?:AMBIGUOUS:)?(OD-\d+)\{"')

FAMS = ['B1', 'B2', 'B4K', 'B4S', 'B6', 'B6C', 'B6D', 'C1A', 'C1N', 'E2S', 'J1R']
ID_RE = re.compile(r'\b(B4K|B4S|B6C|B6D|B6|B1|B2|C1A|C1N|E2S|J1R)-(\d+)\b')
RANGE_RE = re.compile(
    r'\b(B4K|B4S|B6C|B6D|B6|B1|B2|C1A|C1N|E2S|J1R)-(\d+)\s*(?:…|\.\.\.|–)\s*(?:\1-)?(\d+)\b')
FAM_TOKEN_RE = re.compile(r'\b(B1|B2|B4k|B4s|B6|B6c|B6d|C1a|C1n|E2s)\b')
STATUSES = ['UNREVIEWED', 'UNREVIEWED · CONTESTED', 'REVIEWED-SAME-PROVIDER',
            'REVIEWED-SAME-PROVIDER · CONTESTED', 'REVIEWED-CROSS-PROVIDER',
            'REVIEWED-CROSS-PROVIDER · CONTESTED', 'RETRACTED']
PARTS = ['CROSS-PROVIDER', 'SAME-PROVIDER-ONLY', 'UNREVIEWED', 'CONTESTED-OR-RETRACTED',
         'NOT-IN-REGISTER']
TABLE_HDR = '| ID | Claim | Kind | Scope | Source | Status | Reviews / PRs |'
MARKER = '[UNREVIEWED – not eligible for release text]'

REPORT_TAG = re.compile(r'\[reg: ([^;\]]+); ([^;\]]+); ([^\]]+)\]')
OPENER = re.compile(r'\[(reg|reg-unrev|withdrawn):')
UNREG = re.compile(r'\[unreg: ([^\]]*)\]')
ART_TAG = re.compile(r'\[(reg|reg-unrev|withdrawn): ([^\]]*)\]')
ART_ID_LIST = re.compile(r'^[A-Z0-9]+-\d+(, [A-Z0-9]+-\d+)*$')
FAM_TAG = re.compile(r'\[fam: ([A-Z0-9]+); (all|max): ([^\]]+)\]')
R_TAG = re.compile(r'\[\[R:(status_total|meta|check):([^=\]]+)=(\d+)\]\]')


class StructuralError(Exception):
    pass


def ws(s):
    return ' '.join(s.split())


def sort_key(eid):
    fam, num = eid.rsplit('-', 1)
    return (fam, int(num) if num.isdigit() else 0, num)


def sha(path):
    with open(path, 'rb') as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def hashed_inputs(root):
    paths = set(HASH_FILES)
    for d in HASH_DIRS:
        for dp, dn, fn in os.walk(os.path.join(root, d)):
            dn.sort()
            for f in fn:
                paths.add(os.path.relpath(os.path.join(dp, f), root))
    return sorted(paths)


def read(root, rel):
    with open(os.path.join(root, rel), encoding='utf-8') as fh:
        return fh.read()


# ------------------------------------------------------------------ register
def split_row(line):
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
    return cells


def parse_register(text):
    lines = text.split('\n')
    hdr = [i for i, l in enumerate(lines) if l.strip() == TABLE_HDR]
    if len(hdr) != 1:
        raise StructuralError('R-TABLE: %d entry-table headers' % len(hdr))
    reg = {}
    i = hdr[0] + 2
    while i < len(lines) and lines[i].startswith('|'):
        cells = split_row(lines[i])
        eid = cells[0].strip().strip('*') if cells else ''
        if len(cells) == 7 and re.match(r'^[A-Z0-9]+(-[A-Za-z0-9]+)+$', eid):
            if eid in reg:
                raise StructuralError('R-DUP: %s at REG:%d and REG:%d' % (eid, reg[eid][2], i + 1))
            st = ws(cells[5])
            if st not in STATUSES:
                raise StructuralError('R-STATUS: %s has status %r (REG:%d)' % (eid, st, i + 1))
            reg[eid] = (ws(cells[2]), st, i + 1)
        i += 1
    return reg


def partition(reg, eid):
    if eid not in reg:
        return 'NOT-IN-REGISTER'
    st = reg[eid][1]
    if 'CONTESTED' in st or st == 'RETRACTED':
        return 'CONTESTED-OR-RETRACTED'
    return {'REVIEWED-CROSS-PROVIDER': 'CROSS-PROVIDER', 'REVIEWED-SAME-PROVIDER': 'SAME-PROVIDER-ONLY',
            'UNREVIEWED': 'UNREVIEWED'}[st]


# ------------------------------------------------------------------ IDs and ranges
def expand_range(fam, a, b):
    lo, hi = int(a), int(b)
    width = len(a)
    return ['%s-%0*d' % (fam, width, k) for k in range(lo, hi + 1)]


def find_ids(text):
    """Return list of (id, start) occurrences, ranges expanded (members share the range start)."""
    out, covered = [], []
    for m in RANGE_RE.finditer(text):
        for eid in expand_range(m.group(1), m.group(2), m.group(3)):
            out.append((eid, m.start()))
        covered.append((m.start(), m.end()))
    for m in ID_RE.finditer(text):
        if any(s <= m.start() < e for s, e in covered):
            continue
        out.append(('%s-%s' % (m.group(1), m.group(2)), m.start()))
    return out


def range_selftest(odj):
    blocks = ' '.join(block_items(odj['OD-006'].get('blocks')))
    got = [e for e, _ in find_ids(blocks)]
    want = ['B6D-%02d' % k for k in range(13, 21)]
    got2 = [e for e, _ in find_ids('B4K-22…27')]
    want2 = ['B4K-%d' % k for k in range(22, 28)]
    if got != want or got2 != want2:
        raise StructuralError('O-RANGE: self-test failed: %s / %s' % (got, got2))


# ------------------------------------------------------------------ headline zone
def headline_lines(lines):
    zone = set()
    first_h2 = next((i for i, l in enumerate(lines) if l.startswith('## ')), len(lines))
    zone.update(range(0, first_h2))
    for i, l in enumerate(lines):
        if l.strip() == '## Conclusions':
            j = i
            while j < len(lines):
                if j > i and (lines[j].startswith('## ') or lines[j].startswith('# ')):
                    break
                zone.add(j)
                j += 1
    inside = False
    for i, l in enumerate(lines):
        if l.strip() == '<!-- HEADLINE-BEGIN -->':
            inside = True
        if inside:
            zone.add(i)
        if l.strip() == '<!-- HEADLINE-END -->':
            inside = False
    return zone


# ------------------------------------------------------------------ owner decisions
def block_items(b):
    if b is None:
        return []
    if isinstance(b, list):
        return [str(x) for x in b]
    s = str(b)
    if s.startswith('['):
        for loader in (json.loads, ast.literal_eval):
            try:
                v = loader(s)
                if isinstance(v, list):
                    return [str(x) for x in v]
            except Exception:
                pass
    return [s]


def owner_decisions(root, reg_cited):
    odj = json.loads(read(root, ODJ))
    odm = read(root, ODM).split('\n')
    open_j = sorted(k for k, v in odj.items() if str(v.get('status')) == 'OPEN')
    open_m, sect = [], None
    md_blocks = {}
    cur = None
    for i, l in enumerate(odm):
        if l.startswith('## '):
            sect = l
        m = re.match(r'^### (OD-\d+):', l)
        if m:
            cur = m.group(1)
            if sect and sect.startswith('## Open'):
                open_m.append(cur)
        if cur and l.startswith('- **Blocks:**'):
            md_blocks[cur] = (i + 1, l[len('- **Blocks:**'):].strip())
    if sorted(open_m) != open_j:
        raise StructuralError('O-SET: open decisions differ: json %s md %s' % (open_j, sorted(open_m)))
    range_selftest(odj)
    rows, blocked, ambiguous, outside = [], {}, {}, {}
    for od in open_j:
        items = block_items(odj[od].get('blocks'))
        mline, mtext = md_blocks.get(od, (0, ''))
        consistent = ws('; '.join(items)) == ws(mtext)
        for k, item in enumerate(items):
            loc = 'ODJ#%s.blocks[%d]; ODM:%d' % (od, k, mline)
            ids = sorted({e for e, _ in find_ids(item)}, key=sort_key)
            if ids:
                cls = 'ID-NAMED'
                for e in ids:
                    blocked.setdefault(e, []).append('%s{"%s" @ %s}' % (od, item, loc))
                fams = []
            else:
                fams = sorted({t.upper() for t in FAM_TOKEN_RE.findall(item)})
                cls = 'FAMILY-AMBIGUOUS' if fams else 'SECTION-OR-WORDING-LEVEL'
                for e in reg_cited:
                    if e.rsplit('-', 1)[0] in fams:
                        ambiguous.setdefault(e, []).append('AMBIGUOUS:%s{"%s" @ %s}' % (od, item, loc))
            rows.append([od, k, cls, ' '.join(ids) or ' '.join(fams), item, loc,
                         'yes' if consistent else 'NO'])
        if not items:  # A1: an open decision with no blocks items is recorded, not silently absent
            rows.append([od, '', 'NO-BLOCKS-ITEMS', '', '', 'ODJ#%s.blocks; ODM:%d' % (od, mline),
                         'yes' if consistent else 'NO'])
        other = ' '.join(str(odj[od].get(f, '')) for f in ('question', 'significance', 'options'))
        for e in sorted({e for e, _ in find_ids(other)}, key=sort_key):
            outside.setdefault(e, []).append(od)
    return rows, blocked, ambiguous, outside, open_j


# ------------------------------------------------------------------ tag audit
def audit(doc, rel, lines, reg, headline):
    finds, checked = [], {}

    def add(rule, cls, ln, tag, live, regrow):
        finds.append([rule, cls, doc, rel, ln, tag, live, regrow])

    def live(e):
        return '%s; %s' % reg[e][:2] if e in reg else '(no register row)'

    def rr(*ids):  # A3: register row locator(s)
        return ';'.join('REG:%d' % reg[e][2] if e in reg else '(no register row)' for e in ids)

    for n, line in enumerate(lines, 1):
        if doc in ('TR', 'S1', 'S2', 'S9'):
            spans = []
            for m in REPORT_TAG.finditer(line):
                spans.append(m.start())
                eid, kind, st = ws(m.group(1)), ws(m.group(2)), ws(m.group(3))
                if eid == 'ID':
                    checked['TEMPLATE'] = checked.get('TEMPLATE', 0) + 1
                    continue
                checked['report_tag'] = checked.get('report_tag', 0) + 1
                if eid not in reg:
                    add('T1-NONEXISTENT', 'NONEXISTENT-ID', n, m.group(0), live(eid), rr(eid))
                    continue
                if kind != reg[eid][0]:
                    add('T2-KIND', 'STALE-AGAINST-LIVE-REGISTER', n, m.group(0), live(eid), rr(eid))
                if st != reg[eid][1]:
                    add('T3-STATUS', 'STALE-AGAINST-LIVE-REGISTER', n, m.group(0), live(eid), rr(eid))
            for m in OPENER.finditer(line):
                if m.start() not in spans:
                    add('T4-MALFORMED', 'MALFORMED', n, line[m.start():m.start() + 80], '', '(unparsed)')
            for m in UNREG.finditer(line):
                checked['unreg_tag'] = checked.get('unreg_tag', 0) + 1
                x = ws(m.group(1))
                if ID_RE.fullmatch(x) and x in reg:
                    add('T5-UNREG-REGISTERED', 'STALE-AGAINST-LIVE-REGISTER', n, m.group(0), live(x), rr(x))
        if doc == 'S9':
            for m in FAM_TAG.finditer(line):
                checked['fam_tag'] = checked.get('fam_tag', 0) + 1
                fam, mode, st = m.group(1), m.group(2), ws(m.group(3))
                sts = [v[1] for e, v in reg.items() if e.rsplit('-', 1)[0] == fam]
                if mode == 'all':
                    bad = sorted(set(s for s in sts if s != st))
                    if bad or not sts:
                        add('S-FAM-ALL', 'STALE-AGAINST-LIVE-REGISTER; SNAPSHOT-DATED-TEXT', n,
                            m.group(0), 'statuses present: ' + ', '.join(sorted(set(sts))), 'family:' + fam)
                else:
                    lvl = {'UNREVIEWED': 0, 'REVIEWED-SAME-PROVIDER': 1, 'REVIEWED-CROSS-PROVIDER': 2}
                    levels = [lvl[s.split(' · ')[0]] for s in sts if s != 'RETRACTED']
                    names = {v: k for k, v in lvl.items()}
                    mx = names[max(levels)] if levels else '(none)'
                    if mx != st:
                        add('S-FAM-MAX', 'STALE-AGAINST-LIVE-REGISTER; SNAPSHOT-DATED-TEXT', n,
                            m.group(0), 'live max: ' + mx, 'family:' + fam)
            for m in R_TAG.finditer(line):
                checked['R_tag'] = checked.get('R_tag', 0) + 1
                grp, key, val = m.group(1), m.group(2), int(m.group(3))
                if grp == 'status_total':
                    lv = sum(1 for v in reg.values() if v[1] == key)
                elif key in ('rows_parsed', 'status_totals_sum'):
                    lv = len(reg)
                else:
                    checked['R_tag_unchecked'] = checked.get('R_tag_unchecked', 0) + 1
                    continue
                if lv != val:
                    add('S-TOTAL', 'STALE-AGAINST-LIVE-REGISTER; SNAPSHOT-DATED-TEXT', n,
                        m.group(0), 'live: %d' % lv, 'aggregate')
        if doc == 'ART':
            hl = (n - 1) in headline
            spans = []
            for m in ART_TAG.finditer(line):
                spans.append(m.start())
                kind, body = m.group(1), m.group(2)
                checked['art_' + kind] = checked.get('art_' + kind, 0) + 1
                if not ART_ID_LIST.match(body):
                    add('A4-MALFORMED', 'MALFORMED', n, m.group(0), '', '(unparsed)')
                    continue
                ids = body.split(', ')
                for e in ids:
                    st = reg[e][1] if e in reg else None
                    if kind == 'reg':
                        if st not in ('REVIEWED-SAME-PROVIDER', 'REVIEWED-CROSS-PROVIDER'):
                            add('A1-STATUS', 'ELIGIBILITY' if st else 'NONEXISTENT-ID', n, m.group(0),
                                '%s: %s' % (e, live(e)), rr(e))
                        if hl and st != 'REVIEWED-CROSS-PROVIDER':
                            add('A1-HEADLINE', 'ELIGIBILITY', n, m.group(0), '%s: %s' % (e, live(e)), rr(e))
                    elif kind == 'reg-unrev':
                        if st != 'UNREVIEWED':
                            add('A2-STATUS', 'ELIGIBILITY' if st else 'NONEXISTENT-ID', n, m.group(0),
                                '%s: %s' % (e, live(e)), rr(e))
                    else:
                        if st != 'RETRACTED':
                            add('A3-STATUS', 'ELIGIBILITY' if st else 'NONEXISTENT-ID', n, m.group(0),
                                '%s: %s' % (e, live(e)), rr(e))
                if kind == 'reg-unrev':
                    if not line[m.end():].lstrip().startswith(MARKER):
                        add('A2-MARKER', 'ELIGIBILITY', n, m.group(0), '', rr(*ids))
                    if hl:
                        add('A2-HEADLINE', 'ELIGIBILITY', n, m.group(0), '', rr(*ids))
                if kind == 'withdrawn' and hl:
                    add('A3-HEADLINE', 'ELIGIBILITY', n, m.group(0), '', rr(*ids))
            for m in re.finditer(r'\[(reg|withdrawn)', line):
                if m.start() not in spans:
                    add('A4-MALFORMED', 'MALFORMED', n, line[m.start():m.start() + 80], '', '(unparsed)')
    return finds, checked


# ------------------------------------------------------------------ main run
def run(root, out):
    reg = parse_register(read(root, REG))
    counts = {}       # id -> doc -> [tag, mention, lines set]
    headline_ids = set()
    findings, checked_all = [], {}
    tag_span_re = re.compile(r'\[(?:reg|reg-unrev|withdrawn): [^\]]*\]')
    for doc, rel in DOCS:
        text = read(root, rel)
        lines = text.split('\n')
        hz = headline_lines(lines) if doc == 'ART' else set()
        for n, line in enumerate(lines):
            tspans = [(m.start(), m.end()) for m in tag_span_re.finditer(line)]
            for eid, pos in find_ids(line):
                c = counts.setdefault(eid, {}).setdefault(doc, [0, 0, set()])
                if any(s <= pos < e for s, e in tspans):
                    c[0] += 1
                else:
                    c[1] += 1
                c[2].add(n)
                if n in hz:
                    headline_ids.add(eid)
        f, ch = audit(doc, rel, lines, reg, hz)
        findings += f
        for k, v in ch.items():
            checked_all[(doc, k)] = checked_all.get((doc, k), 0) + v
    cited = sorted(counts, key=sort_key)
    od_rows, blocked, ambiguous, outside, open_j = owner_decisions(root, cited)

    os.makedirs(out, exist_ok=True)

    def write_csv(name, header, rows):
        buf = io.StringIO()
        w = csv.writer(buf, lineterminator='\n')
        w.writerow(header)
        w.writerows(rows)
        with open(os.path.join(out, name), 'w', encoding='utf-8', newline='') as fh:
            fh.write(buf.getvalue())

    hdr = ['id', 'kind', 'status', 'partition']
    for doc, _ in DOCS:
        hdr += [doc + '_tag', doc + '_mention', doc + '_lines']
    hdr += ['total', 'headline', 'od_blocked', 'od_ambiguous', 'od_named_outside_blocks']
    rows = []
    for e in cited:
        r = [e, reg[e][0] if e in reg else '', reg[e][1] if e in reg else '', partition(reg, e)]
        tot = 0
        for doc, _ in DOCS:
            t, m, ls = counts[e].get(doc, [0, 0, set()])
            r += [t, m, len(ls)]
            tot += t + m
        r += [tot, 'yes' if e in headline_ids else 'no', ' | '.join(blocked.get(e, [])),
              ' | '.join(ambiguous.get(e, [])), ' '.join(outside.get(e, []))]
        rows.append(r)
    write_csv('cited_ids.csv', hdr, rows)

    findings.sort(key=lambda f: (f[2], f[4], f[0], f[5]))
    for f in findings:  # A3: OD-016 deferred-line marking (PREREG section 5)
        f.append('yes' if f[2] == 'TR' and f[4] in D16 else 'no')
    write_csv('tag_mismatches.csv', ['rule', 'class', 'doc', 'file', 'line', 'tag', 'live_value',
                                     'register_row', 'od016_deferred'], findings)

    pt = []
    scopes = [('ALL', set(cited))] + [(d, {e for e in cited if d in counts[e]}) for d, _ in DOCS] + \
             [('ART_HEADLINE', headline_ids)]
    for sc, ids in scopes:
        for p in PARTS:
            pt.append([sc, p, sum(1 for e in ids if partition(reg, e) == p)])
        pt.append([sc, 'TOTAL', len(ids)])
    for (doc, k) in sorted(checked_all):
        pt.append([doc, 'tags_checked:' + k, checked_all[(doc, k)]])
    rules = sorted({f[0] for f in findings})
    for rl in rules:
        pt.append(['ALL', 'findings:' + rl, sum(1 for f in findings if f[0] == rl)])
    pt.append(['ALL', 'findings:TOTAL', len(findings)])
    pt.append(['REG', 'register_rows', len(reg)])
    pt.append(['ODJ', 'open_decisions', len(open_j)])          # A9
    for od in open_j:
        pt.append(['ODJ', 'open_decision:' + od, 1])
    write_csv('partition_totals.csv', ['scope', 'partition', 'distinct_ids'], pt)
    write_csv('od_blocks.csv', ['od', 'item', 'classification', 'ids_or_families', 'verbatim_item',
                                'locator', 'json_md_consistent'], od_rows)

    # A4: OD-016 deferred line identity against r33p targets.csv
    tr_lines = read(root, DOCS[0][1]).split('\n')
    tgt = {}
    with open(os.path.join(root, R33P_TARGETS), encoding='utf-8', newline='') as fh:
        for r in csv.DictReader(fh):
            if r['file'] == DOCS[0][1]:
                tgt[int(r['line'])] = (r['sha256_line'], r['classification'], r['reason'])
    o16 = []
    for ln in D16:
        cur = hashlib.sha256(tr_lines[ln - 1].encode('utf-8')).hexdigest() if ln <= len(tr_lines) else ''
        ref = tgt.get(ln, ('', '', ''))
        o16.append([ln, cur, ref[0], ref[1] + ':' + ref[2] if ref[1] else '(not in targets.csv)',
                    'yes' if cur and cur == ref[0] else 'NO',
                    sum(1 for f in findings if f[2] == 'TR' and f[4] == ln)])
    write_csv('od016_lines.csv', ['tr_line', 'sha256_now', 'sha256_r33p', 'r33p_class', 'match',
                                  'tag_findings_on_line'], o16)

    delta(root, out, write_csv)
    return len(findings)


# ------------------------------------------------------------------ A5: delta against the 12-22 inventory
def _read_csv(path, what):
    try:
        with open(path, encoding='utf-8', newline='') as fh:
            rd = csv.reader(fh)
            hdr = next(rd)
            return hdr, [r for r in rd]
    except (OSError, StopIteration, csv.Error) as exc:
        raise StructuralError('D-BASELINE: cannot read %s (%s): %s' % (what, path, exc))


def _cited_table(path, what):
    hdr, rows = _read_csv(path, what)
    need = ['id', 'kind', 'status', 'partition', 'total', 'od_blocked', 'od_ambiguous']
    if any(c not in hdr for c in need):
        raise StructuralError('D-BASELINE: %s header lacks %s' % (what, [c for c in need if c not in hdr]))
    ix = {c: hdr.index(c) for c in need}
    tab = {}
    for r in rows:
        if len(r) != len(hdr):
            raise StructuralError('D-BASELINE: %s row %r has %d fields, header %d' % (what, r[:1], len(r), len(hdr)))
        e = r[ix['id']]
        if e in tab:
            raise StructuralError('D-BASELINE: %s repeats id %s' % (what, e))
        if r[ix['partition']] not in PARTS:
            raise StructuralError('D-BASELINE: %s id %s has partition %r' % (what, e, r[ix['partition']]))
        tab[e] = {c: r[ix[c]] for c in need}
        tab[e]['blk'] = sorted(set(OD_SET_RE.findall(r[ix['od_blocked']])), key=sort_key)
        tab[e]['amb'] = sorted(set(OD_SET_RE.findall(r[ix['od_ambiguous']])), key=sort_key)
    return hdr, tab


def _all_totals(path, what):
    hdr, rows = _read_csv(path, what)
    if hdr != ['scope', 'partition', 'distinct_ids']:
        raise StructuralError('D-BASELINE: %s header %r' % (what, hdr))
    t = {r[1]: int(r[2]) for r in rows if r[0] == 'ALL' and (r[1] in PARTS or r[1] == 'TOTAL')}
    if sorted(t) != sorted(PARTS + ['TOTAL']):
        raise StructuralError('D-BASELINE: %s ALL rows incomplete: %s' % (what, sorted(t)))
    return t


def delta(root, out, write_csv):
    bh, base = _cited_table(os.path.join(root, BASE_DIR, 'cited_ids.csv'), 'baseline cited_ids.csv')
    ch, cur = _cited_table(os.path.join(out, 'cited_ids.csv'), 'current cited_ids.csv')
    if bh != ch:
        raise StructuralError('D-BASELINE: baseline and current cited_ids.csv headers differ')
    bt = _all_totals(os.path.join(root, BASE_DIR, 'partition_totals.csv'), 'baseline partition_totals.csv')
    ct = _all_totals(os.path.join(out, 'partition_totals.csv'), 'current partition_totals.csv')
    U = sorted(set(base) | set(cur), key=sort_key)
    rows, flagc, M = [], {}, {}
    total_changed = 0
    for e in U:
        b, c = base.get(e), cur.get(e)
        pb = b['partition'] if b else 'ABSENT'
        pc = c['partition'] if c else 'ABSENT'
        M[(pb, pc)] = M.get((pb, pc), 0) + 1
        fl = []
        if (b is None) != (c is None):
            fl.append('PRESENCE')
        if b and c and pb != pc:
            fl.append('PARTITION')
        if b and c and b['status'] != c['status']:
            fl.append('STATUS')
        if b and c and b['kind'] != c['kind']:
            fl.append('KIND')
        if (b['blk'] if b else []) != (c['blk'] if c else []):
            fl.append('OD_BLOCKED')
        if (b['amb'] if b else []) != (c['amb'] if c else []):
            fl.append('OD_AMBIGUOUS')
        if b and c and b['total'] != c['total']:
            total_changed += 1
        for f in fl:
            flagc[f] = flagc.get(f, 0) + 1
        if fl:
            g = lambda d, k: d[k] if d else ''
            rows.append([e, ' '.join(fl), 'yes' if b else 'no', 'yes' if c else 'no', pb, pc,
                         g(b, 'status'), g(c, 'status'), g(b, 'kind'), g(c, 'kind'), g(b, 'total'), g(c, 'total'),
                         ' '.join(b['blk']) if b else '', ' '.join(c['blk']) if c else '',
                         ' '.join(b['amb']) if b else '', ' '.join(c['amb']) if c else ''])
    write_csv('delta_vs_1222.csv', ['id', 'flags', 'cited_1222', 'cited_now', 'partition_1222', 'partition_now',
                                    'status_1222', 'status_now', 'kind_1222', 'kind_now', 'total_1222', 'total_now',
                                    'od_blocked_1222', 'od_blocked_now', 'od_ambiguous_1222', 'od_ambiguous_now'],
              rows)
    # reconciliation (PREREG section 7.3)
    rec, errs = [], []
    states = PARTS + ['ABSENT']
    for p in states:
        for q in states:
            if M.get((p, q)):
                rec.append(['matrix', '%s->%s' % (p, q), M[(p, q)], ''])
    for p in PARTS:
        out_p = sum(v for (a, b), v in M.items() if a == p and b != p)
        in_p = sum(v for (a, b), v in M.items() if b == p and a != p)
        fwd = bt[p] - out_p + in_p
        ok = fwd == ct[p]
        rec.append(['forward', p, '%d-%d+%d=%d vs now %d' % (bt[p], out_p, in_p, fwd, ct[p]), 'OK' if ok else 'FAIL'])
        if not ok:
            errs.append('forward %s: %d-%d+%d=%d != %d' % (p, bt[p], out_p, in_p, fwd, ct[p]))
        bwd = ct[p] + out_p - in_p
        ok = bwd == bt[p]
        rec.append(['backward', p, '%d+%d-%d=%d vs 1222 %d' % (ct[p], out_p, in_p, bwd, bt[p]), 'OK' if ok else 'FAIL'])
        if not ok:
            errs.append('backward %s: %d != %d' % (p, bwd, bt[p]))
        rs = sum(v for (a, b), v in M.items() if a == p)
        cs = sum(v for (a, b), v in M.items() if b == p)
        for nm, got, want in (('rowsum', rs, bt[p]), ('colsum', cs, ct[p])):
            ok = got == want
            rec.append([nm, p, '%d vs %d' % (got, want), 'OK' if ok else 'FAIL'])
            if not ok:
                errs.append('%s %s: %d != %d' % (nm, p, got, want))
        for nm, tab, tt in (('cited_vs_totals_1222', base, bt), ('cited_vs_totals_now', cur, ct)):
            got = sum(1 for v in tab.values() if v['partition'] == p)
            ok = got == tt[p]
            rec.append([nm, p, '%d vs %d' % (got, tt[p]), 'OK' if ok else 'FAIL'])
            if not ok:
                errs.append('%s %s: %d != %d' % (nm, p, got, tt[p]))
    gone = sum(v for (a, b), v in M.items() if b == 'ABSENT')
    new = sum(v for (a, b), v in M.items() if a == 'ABSENT')
    ok = bt['TOTAL'] - gone + new == ct['TOTAL'] and len(base) == bt['TOTAL'] and len(cur) == ct['TOTAL']
    rec.append(['forward', 'TOTAL', '%d-%d+%d=%d vs now %d (rows 1222 %d, now %d)' % (
        bt['TOTAL'], gone, new, bt['TOTAL'] - gone + new, ct['TOTAL'], len(base), len(cur)), 'OK' if ok else 'FAIL'])
    if not ok:
        errs.append('TOTAL reconciliation failed')
    off = sum(v for (a, b), v in M.items() if a != b)
    pp = sum(1 for r in rows if 'PRESENCE' in r[1].split() or 'PARTITION' in r[1].split())
    rec.append(['offdiag_vs_rows', 'PRESENCE|PARTITION', '%d vs %d' % (off, pp), 'OK' if off == pp else 'FAIL'])
    if off != pp:
        errs.append('off-diagonal %d != PRESENCE|PARTITION rows %d' % (off, pp))
    for key, nm in (('blk', 'od_blocked'), ('amb', 'od_ambiguous')):
        nb = sum(1 for v in base.values() if v[key])
        nc = sum(1 for v in cur.values() if v[key])
        lost = sum(1 for e in U if (base.get(e) or {}).get(key) and not (cur.get(e) or {}).get(key))
        gain = sum(1 for e in U if not (base.get(e) or {}).get(key) and (cur.get(e) or {}).get(key))
        ok = nb - lost + gain == nc
        rec.append(['od_nonempty', nm, '%d-%d+%d=%d vs now %d' % (nb, lost, gain, nb - lost + gain, nc),
                    'OK' if ok else 'FAIL'])
        if not ok:
            errs.append('%s non-empty reconciliation failed' % nm)
    for f in ('PRESENCE', 'PARTITION', 'STATUS', 'KIND', 'OD_BLOCKED', 'OD_AMBIGUOUS'):
        rec.append(['flag_count', f, flagc.get(f, 0), ''])
    rec.append(['rows', 'delta_vs_1222.csv', len(rows), ''])
    rec.append(['info', 'ids_cited_both_with_total_changed', total_changed, ''])
    write_csv('delta_reconcile.csv', ['check', 'key', 'value', 'result'], rec)
    if errs:
        raise StructuralError('D-RECONCILE: ' + '; '.join(errs))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', default='.')
    ap.add_argument('--out', default='data/lab/release_inventory_r2-t1226-724016')
    ap.add_argument('--hash', choices=['start', 'end'])
    ap.add_argument('--verify-hashes')
    a = ap.parse_args()
    root = a.root
    if a.hash or a.verify_hashes:
        paths = hashed_inputs(root)
        cur = {p: sha(os.path.join(root, p)) for p in paths}
        hf = a.verify_hashes or os.path.join(a.out, 'inputs_sha256.txt')
        if a.hash == 'start':
            os.makedirs(a.out, exist_ok=True)
            with open(hf, 'w', encoding='utf-8') as fh:
                fh.write('## start (%d files)\n' % len(paths))
                for p in paths:
                    fh.write('%s  %s\n' % (cur[p], p))
            return 0
        start, sect = {}, None
        with open(hf, encoding='utf-8') as fh:
            for l in fh:
                if l.startswith('## '):
                    sect = l.split()[1]
                    continue
                if sect == 'start' and l.strip():
                    h, p = l.rstrip('\n').split('  ', 1)
                    start[p] = h
        changed = sorted(p for p in set(start) | set(cur) if start.get(p) != cur.get(p))
        if a.hash == 'end':
            with open(hf, 'a', encoding='utf-8') as fh:
                fh.write('## end (%d files)\n' % len(paths))
                for p in paths:
                    fh.write('%s  %s\n' % (cur[p], p))
                fh.write('## comparison: %d start, %d end, %d changed%s\n' % (
                    len(start), len(cur), len(changed), (': ' + ', '.join(changed)) if changed else ''))
        for p in changed:
            print('H-CHANGED: %s' % p)
        print('hash check: %d files, %d changed' % (len(cur), len(changed)))
        return 1 if changed else 0
    try:
        n = run(root, a.out)
    except StructuralError as exc:
        print(str(exc))
        return 3
    print('inventory: done, %d tag findings' % n)
    return 0


if __name__ == '__main__':
    sys.exit(main())
