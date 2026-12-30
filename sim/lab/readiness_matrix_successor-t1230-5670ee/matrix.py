#!/usr/bin/env python3
"""Successor (task t1230-5670ee; rules research/track-d/readiness-matrix-successor-t1230-5670ee/PREREG_SUCCESSOR.md)
of the primary implementation: publication-readiness matrix (task t1229-1678d3). Only N7/N8 are added; --no-n78 = r3.

Rules: research/track-d/readiness-matrix-t1229-1678d3/PREREG.md (+ ADDENDUM_1; ADDENDUM_2 sensitivity;
ADDENDUM_3 post-collection, governing in revision 1; ADDENDUM_4 post-collection, governing in revision 2;
ADDENDUM_5 post-collection, revision 3: D1 tagged-only attribution, D2 content_checks.csv, D3 exclusion premises;
the sealed-rule classes are still written to rule_comparison.csv).
Read-only on every input. Usage (from repo root):
  python3 -I sim/lab/readiness_matrix-t1229-1678d3/matrix.py --root . --out <dir>
  python3 -I sim/lab/readiness_matrix-t1229-1678d3/matrix.py --root . --hash <file>
Exit 3 on a structural error (e.g. UNKNOWN-OD).
"""
import argparse, csv, glob, hashlib, io, json, os, re, sys

DOCS = [('TR', 'publication/2026-12/TECHNICAL_REPORT.md'),
        ('ART', 'publication/2026-12/POPULAR_SCIENCE_ARTICLE.md'),
        ('S1', 'research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md'),
        ('S2', 'research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md'),
        ('S9', 'research/track-d/D2-section9-t1218-fb2b1d/SECTION9_DRAFT.md')]
DOCP = dict(DOCS)
REG = 'publication/2026-12/CLAIMS_REGISTER.md'
ODJ = 'docs/research/owner-decisions.json'
ODM = 'docs/research/OWNER_DECISIONS.md'
L1 = 'data/lab/prereview_defects-t1227-9a6c4f/ledger.csv'
L2V = 'data/lab/prereview_defects_r2-t1228-1494b9/verdicts.csv'
L2B = 'data/lab/prereview_defects_r2-t1228-1494b9/blockers.csv'
V1 = 'data/lab/c1n04_xverify-t1228-9656a5/verdicts.csv'
V2 = 'data/lab/c1n01_priorart-t1228-20156b/sentence_verdicts.csv'
V3 = 'data/lab/b2b1_xverify-t1228-a581a6/claim_verdicts.csv'
V3S = 'data/lab/b2b1_xverify-t1228-a581a6/sentence_verdicts.csv'
V4 = 'data/lab/c1a_b1_xverify-t1229-41a940/claim_verdicts.csv'
V4S = 'data/lab/c1a_b1_xverify-t1229-41a940/sentence_verdicts.csv'
EXTRA = ['sim/lab/d3_article/run_controls.py']  # addendum A2
SRC_TASKS = ['t1227-9a6c4f', 't1228-1494b9', 't1228-9656a5', 't1228-20156b', 't1228-a581a6', 't1229-41a940']
READS = [('t1224-7274e3', ['3.1', '3.2', '3.3', '3.7', '3.8', '3.10', '3.11', '4.1', '4.2', '4.8', '7.7']),
         ('t1218-812684', ['3.4', '3.5', '3.6', '3.9', '3.12', '7.8']),
         ('t1218-b9a6ae', ['3.%d' % k for k in range(13, 24)] + ['7.4']),
         ('t1218-51f576', ['4.3', '4.4', '4.5', '4.6', '4.7', '7.2', '7.3']),
         ('t1219-0062fc', ['4.%d' % k for k in range(10, 21)] + ['7.5', '7.6', '7.7']),
         ('t1221-0513dd', ['7.1', '7.9', '7.10', '7.11', '7.12']),
         ('t1219-5baaf4', ['8', '8.1', '8.2', '8.3', '8.3a', '8.4', '8.5', '8.6']),
         ('t1222-755f26', ['6'] + ['6.%d' % k for k in range(1, 8)]),
         ('t1223-96f0ef', ['10'] + ['10.%d' % k for k in range(1, 6)]),
         ('t1224-9232a3', ['11'] + ['11.%d' % k for k in range(1, 10)]),
         ('t1224-887bd5', ['S1', 'S2']),
         ('t1217-d9fe6b', ['ART*']), ('t1223-e46c1c', ['ART*'])]
RR = 'docs/research/review-records/'

# ---- Addendum 3 (post-collection, revision 1) fixed tables
# B1: current governing OD of an L1 item: (item, od, blocks index, substring)
A3_ITEM_OD = [('PC-08', 'OD-017', 0, 'PC-08'),
              ('DIV-3', 'OD-017', 1, 'divergence items 3 and 4'),
              ('DIV-4', 'OD-017', 1, 'divergence items 3 and 4')]
A3_CHECKER_PATHS = [('check_register.py', 'sim/lab/d1_register/check_register.py'),
                    ('check_applied.py', 'sim/lab/d1_r25-t1227-9152cc/check_applied.py'),
                    ('check_section9.py', 'sim/lab/d2_report/section9-t1218-fb2b1d/check_section9.py'),
                    ('d3r6_prehash_pin_stage', 'sim/lab/d3_r6_c1n04fix-t1228-9fb17b/reproduce.sh'),
                    ('b2b1_pin_stage', 'data/lab/b2b1_xverify-t1228-a581a6/input_hashes_start.txt')]
A3_CHK_SRC = 'research/track-d/prereview-defects-r2-t1228-1494b9/PREREG_ADDENDUM_R1.md'
# B2: anchors and file-hash sources
V1_PREREG = 'research/track-c/C1N04-xverify-t1228-9656a5/PREREG.md'
V1_REPORT = 'research/track-c/C1N04-xverify-t1228-9656a5/REPORT.md'
A3_ANCHOR_LINES = {'ART-S1': (V1_PREREG, 69), 'ART-S2': (V1_PREREG, 71), 'ART-S3': (V1_PREREG, 73),
                   'C1N-04-CELL': (V1_REPORT, 233)}
A3_FILEHASH = {'V3': 'data/lab/b2b1_xverify-t1228-a581a6/input_hashes_start.txt',
               'V3S': 'data/lab/b2b1_xverify-t1228-a581a6/input_hashes_start.txt',
               'V4': 'data/lab/c1a_b1_xverify-t1229-41a940/input_hashes_start.txt'}
# B3: explicit OD-012 mapping
A3_OD012 = ('OD-012', [(0, 'Review-status labelling of the B4k part of Section 3'), (1, '§§3.13–3.23 and §7.4')],
            ['3.%d' % k for k in range(13, 24)] + ['7.4'], 'REVIEW-LABEL')
# B4: scope documents and tokens
A3_SCOPE = [('t1224-7274e3', 'research/track-d/D2-foundation-xverify-t1224-7274e3/PREREG.md', '§§3.1, 3.2, 3.3, 3.7'),
            ('t1218-812684', 'research/track-d/D2-s3b1b2b4s-xverify-t1218-812684/PREREG.md', '§§3.4, 3.5, 3.6, 3.9, 3.12'),
            ('t1218-b9a6ae', 'research/track-d/D2-s3b4k-xverify-t1218-b9a6ae/PREREG.md', 'headings 7.4 and 7.5'),
            ('t1218-51f576', 'research/track-d/D2-s4force-xverify-t1218-51f576/PREREG.md', '§§4.3–4.7'),
            ('t1219-0062fc', 'research/track-d/D2-s4c1a-xverify-t1219-0062fc/PREREG.md', '4.10–20'),
            ('t1221-0513dd', 'research/track-d/D2-s7rest-xverify-t1221-0513dd/PREREG.md',
             '§7.1, §7.9, §7.10, §7.11, and §7.12'),
            ('t1219-5baaf4', 'research/track-d/D2-s8-xverify-t1219-5baaf4/PREREG.md', '§§8.1–8.6'),
            ('t1222-755f26', 'research/track-c/E2-section6-xverify-t1222-755f26/PREREG.md', 'Historical E2 only'),
            ('t1223-96f0ef', 'research/track-d/D2-s10-xverify-t1223-96f0ef/PREREG.md', '§§10.1–10.5'),
            ('t1224-9232a3', 'research/track-d/D2-s11-xverify-t1224-9232a3/PREREG.md', '§§11.1–11.9'),
            ('t1224-887bd5', 'research/track-d/D2-s1s2-xverify-t1224-887bd5/PREREG.md', 'SECTION1_DRAFT.md'),
            ('t1217-d9fe6b', 'research/track-d/D3-article-xverify-t1217-d9fe6b/PREREG.md', 'POPULAR_SCIENCE_ARTICLE.md'),
            ('t1223-e46c1c', 'research/track-d/D3-article-n3audit-t1223-e46c1c/PREREG.md', 'POPULAR_SCIENCE_ARTICLE.md')]

# ---- Addendum 4 (post-collection, revision 2) fixed tables
A4_NUMERICAL_ONLY = 't1222-755f26'   # C1: not a section read
A4_READ_KIND = {'t1217-d9fe6b': ('TAGGED-ONLY', 'research/track-d/D3-article-xverify-t1217-d9fe6b/PREREG.md',
                                 'Every register-tagged sentence'),
                't1223-e46c1c': ('FULL-BODY', 'research/track-d/D3-article-n3audit-t1223-e46c1c/PREREG.md',
                                 'both tagged and untagged body sentences')}
N1D = 'data/lab/d2_s7rest_xverify_t1221-0513dd/'
N2D = 'data/lab/d2_s10_xverify_t1223-96f0ef/'
N3D = 'data/lab/d3_article_n3audit-t1223-e46c1c/'
N4D = 'data/lab/d2_foundation_xverify-t1224-7274e3/'
N5D = 'data/lab/d2_s11_xverify-t1224-9232a3/'
N6D = 'data/lab/d2_s1s2_xverify_t1224-887bd5/'
NCF = 'data/lab/e2_xverify_t1222-755f26/findings.csv'
A4_SOURCES = [('N1', 't1221-0513dd', N1D + 'verdicts.csv'), ('N2', 't1223-96f0ef', N2D + 'verdicts.csv'),
              ('N3', 't1223-e46c1c', N3D + 'verdicts.csv'), ('N4', 't1224-7274e3', N4D + 'units.csv'),
              ('N5', 't1224-9232a3', N5D + 'units.csv'), ('N6', 't1224-887bd5', N6D + 'units.csv'),
              ('NC', 't1222-755f26', NCF)]
A4_EXCLUDED = [('t1227-31ebee', 'final record independence = same-provider'),
               ('t1228-9fb17b', 'fact checks of a correction, not manuscript verdicts; listed in corrections.csv (C3)')]
A4_AUX = [N1D + 'statements.csv', N1D + 'controls_key.csv', N2D + 'statements.csv', N2D + 'controls_key.csv',
          N3D + 'sentences.csv', N3D + 'inputs_sha256.txt', N4D + 'inputs_sha256.txt', N5D + 'inputs_sha256.txt',
          N6D + 'inputs_sha256.txt']
A4_TRIVIAL = ('FAITHFUL', 'OK', 'CONFIRMED')
A4_CORR = ('t1228-9fb17b', 'research/track-d/D3-r6-c1n04fix-t1228-9fb17b/REPORT.md', '**Applied article text**',
           'C1N-04 cross-provider verdicts and executed-run premise (task t1228-9fb17b')
A4_HIST = ('ABSENT', 'CORRECTION-APPLIED')

# ---- Addendum 5 (post-collection, revision 3) fixed tables
A5_TAGGED_TASK = 't1217-d9fe6b'   # D1: attributed by the historical audited-sentence inventory
A5_TAGGED_DIR = 'data/lab/d3_article_xverify_t1217-d9fe6b/'
A5_TAGGED_FILES = [A5_TAGGED_DIR + 'sentences.csv', A5_TAGGED_DIR + 'verdicts.csv']
A5_TOKENS = [('N4-U084', N4D + 'units.csv', ['max_iter=5000', 'all 140 solves', '1e-11', '1e-13']),   # D2
             ('N4-U085', N4D + 'units.csv', ['X1 existence', 'radial ansatz', 'no static two-body solution exists'])]
# ---- successor t1230-5670ee (PREREG_SUCCESSOR S1-S6)
N78 = True
# PREREG_SUCCESSOR_ADDENDUM_1 E1 (post-collection, procedural): --control-copy is used only by controls.py on mutated
# scratch copies. It stops the comparison against the unmutated committed r3 matrix from counting as a run failure
# (the message is still printed, tagged). It changes no class rule and is never used by a production run.
CONTROL_COPY = False
CTRL_TAG = ''
# PREREG_SUCCESSOR_ADDENDUM_2 (post-collection, reporting only): complete N7/N8 source field (F1) and exported
# reading of the OD reference (F2). The sealed S5 OD_RE extraction still alone decides the item ODs and classes.
# --a2-off reproduces the revision-1 output format; it is used only for the Addendum-2 rule comparison.
A2 = True
A2_GROUP_RE = re.compile(r'\bOD-(\d+)((?:/\d+)+)')
A2_DENIAL = 'no open od covers'
A2_COLS = ['od_ids_sealed_s5', 'od_ids_grouped_shorthand', 'source_denies_direct_od_coverage', 'od_reference_reading']


def a2_reading(btxt):
    """Addendum 2 F2: returns the four A2_COLS values for an N7/N8 blocker field. No class effect."""
    s = btxt or ''
    sealed = sorted(set(OD_RE.findall(s)))
    grouped = sorted(set('OD-' + n for m in A2_GROUP_RE.finditer(s)
                         for n in [m.group(1)] + m.group(2).strip('/').split('/')))
    deny = A2_DENIAL in s.lower()
    if not sealed and not grouped:
        rd = 'NO-OD-REFERENCE'
    else:
        rd = 'INDIRECT-PER-SOURCE' if deny else 'DIRECT-PER-SOURCE'
    return [';'.join(sealed) or 'none', ';'.join(grouped) or 'none', 'yes' if deny else 'no', rd]
N7F = 'data/lab/persistence_xverify-t1229-1943fd/verdicts.csv'
N8F = 'data/lab/s1s2_persistence_xverify-t1229-7a8fb1/verdicts.csv'
N78_SRC = [('N7', 't1229-1943fd', N7F, 'research/track-d/persistence-xverify-t1229-1943fd/'),
           ('N8', 't1229-7a8fb1', N8F, 'research/track-d/s1s2-persistence-xverify-t1229-7a8fb1/')]
N78_SEALS = ['PREREG', 'PREREG_ADDENDUM_1']
N78_FAITH = {'FAITHFUL': 'FAITHFUL', 'NEEDS-REWORDING': 'NEEDS-REWORDING', 'STALE-OR-SUPERSEDED': 'NEEDS-REWORDING',
             'MISSING-PREMISE': 'MISSING-PREMISE', 'ERROR-FOUND': 'ERROR-FOUND'}
N78_OVR = {'DEFECT-PERSISTS': 'PRESENT', 'DEFECT-ADDRESSED': 'CORRECTION-APPLIED', 'TEXT-ABSENT': 'ABSENT',
           'UNDETERMINABLE': None}
R3_MATRIX = 'data/lab/readiness_matrix-t1229-1678d3/matrix.csv'
OD_RANGE = ['OD-%03d' % k for k in range(5, 22)]
A5_EXCL_PREMISE = {'t1227-31ebee': {'independence': 'same-provider'},                               # D3
                   't1228-9fb17b': {'verdict': 'accept', 'independence': 'cross-provider'}}


def a4_tier(raw):
    if raw == 'MISSING-PREMISE':
        return 'MISSING-PREMISE'
    if raw == 'FACTUAL-MISMATCH':
        return 'ERROR-FOUND'
    if raw in A4_TRIVIAL:
        return raw
    return 'NEEDS-REWORDING'
CONFIRMED_P = ('PRESENT', 'MOVED', 'PRESENT-BY-FILE-HASH')
UNRESOLVED_P = ('AMBIGUOUS', 'UNRESOLVED-PERSISTENCE', 'NOT-STRING-CHECKABLE')

ID_RE = re.compile(r'\b(B4K|B4S|B6C|B6D|B6|B1|B2|C1A|C1N|E2S|J1R)-(\d+)\b')
RANGE_RE = re.compile(r'\b(B4K|B4S|B6C|B6D|B6|B1|B2|C1A|C1N|E2S|J1R)-(\d+)\s*(?:…|\.\.\.|–)\s*(?:\1-)?(\d+)\b')
TABLE_HDR = '| ID | Claim | Kind | Scope | Source | Status | Reviews / PRs |'
ORDER = ['ERROR-FOUND', 'MISSING-PREMISE', 'NEEDS-REWORDING', 'CONFIRMED-WITH-CORRECTION',
         'CONFIRMED-WITH-QUALIFICATION']
LIVE_P = ('PRESENT', 'MOVED', 'AMBIGUOUS', 'NOT-STRING-CHECKABLE')
OD_RE = re.compile(r'\bOD-\d+\b')


class Structural(Exception):
    pass


def read(root, rel):
    with open(os.path.join(root, rel), encoding='utf-8') as fh:
        return fh.read()


def lines_of(root, rel):
    t = read(root, rel)
    ls = t.split('\n')
    if t.endswith('\n'):
        ls = ls[:-1]
    return ls


def csv_rows(root, rel):
    """Return list of (csv_physical_line, dict). Header is line 1."""
    text = read(root, rel)
    out = []
    rdr = csv.reader(io.StringIO(text))
    hdr = None
    for rec in rdr:
        if hdr is None:
            hdr = rec
            continue
        out.append((rdr.line_num, dict(zip(hdr, rec))))
    return out


def record_files(root):
    fs = []
    for t, _ in READS:
        fs += sorted(glob.glob(os.path.join(root, RR, t, '*.json')))
    for t in SRC_TASKS:
        fs += sorted(glob.glob(os.path.join(root, RR, t, '*.json')))
    return sorted(set(os.path.relpath(f, root) for f in fs))


def input_files(root):
    a3 = ([V1_PREREG, V1_REPORT, A3_CHK_SRC] + sorted(set(A3_FILEHASH.values()))
          + [p for _, p, _ in A3_SCOPE]
          + [p for _, p in A3_CHECKER_PATHS if os.path.exists(os.path.join(root, p))])
    a4 = ([f for _, _, f in A4_SOURCES] + A4_AUX + [p for _, p, _ in A4_READ_KIND.values()] + [A4_CORR[1]]
          + sorted(glob.glob(os.path.join(root, RR, A4_CORR[0], '*.json'))))
    a4 += A5_TAGGED_FILES + [os.path.relpath(g, root) for t in sorted(A5_EXCL_PREMISE)
                             for g in sorted(glob.glob(os.path.join(root, RR, t, '*.json')))]
    for _, tk, f, pd in N78_SRC:  # successor S1
        a4 += [f, R3_MATRIX] + [pd + s + x for s in N78_SEALS for x in ('.md', '.sha256.txt')]
        a4 += [os.path.relpath(g, root) for g in sorted(glob.glob(os.path.join(root, RR, tk, '*.json')))]
    a4 = [os.path.relpath(os.path.join(root, p), root) for p in a4]  # A5: normalize (rev 2 kept a ./ prefix)
    return sorted(set([p for _, p in DOCS] + [REG, ODJ, ODM, L1, L2V, L2B, V1, V2, V3, V3S, V4, V4S]
                      + EXTRA + record_files(root) + a3 + a4))


def write_hashes(root, path):
    with open(path, 'w') as fh:
        for p in input_files(root):
            with open(os.path.join(root, p), 'rb') as f:
                fh.write('%s  %s\n' % (hashlib.sha256(f.read()).hexdigest(), p))


# ---------------------------------------------------------------- register
def split_row(line):
    cells, cur, m, c = [], '', False, False
    body = line.strip()
    body = body[1:] if body.startswith('|') else body
    body = body[:-1] if body.endswith('|') else body
    i = 0
    while i < len(body):
        ch = body[i]
        if ch == '\\' and i + 1 < len(body) and body[i + 1] == '|':
            cur += '\\|'; i += 2; continue
        if ch == '`' and not m:
            c = not c
        elif ch == '$' and not c:
            m = not m
        if ch == '|' and not m and not c:
            cells.append(cur); cur = ''
        else:
            cur += ch
        i += 1
    cells.append(cur)
    return cells


def parse_register(lines):
    hdr = [i for i, l in enumerate(lines) if l.strip() == TABLE_HDR]
    if len(hdr) != 1:
        raise Structural('R-TABLE: %d headers' % len(hdr))
    reg, byline = {}, {}
    i = hdr[0] + 2
    while i < len(lines) and lines[i].startswith('|'):
        cells = split_row(lines[i])
        eid = cells[0].strip().strip('*')
        if len(cells) == 7 and re.match(r'^[A-Z0-9]+(-[A-Za-z0-9]+)+$', eid):
            if eid in reg:
                raise Structural('R-DUP %s' % eid)
            reg[eid] = (' '.join(cells[5].split()), i + 1)
            byline[i + 1] = eid
        i += 1
    return reg, byline


def partition(reg, eid):
    if eid not in reg:
        return 'NIR'
    st = reg[eid][0]
    if 'CONTESTED' in st or st == 'RETRACTED':
        return 'CR'
    return {'REVIEWED-CROSS-PROVIDER': 'X', 'REVIEWED-SAME-PROVIDER': 'S', 'UNREVIEWED': 'U'}.get(st, 'BAD:' + st)


def find_ids(text):
    out, cov = set(), []
    for m in RANGE_RE.finditer(text):
        a, b = m.group(2), m.group(3)
        for k in range(int(a), int(b) + 1):
            out.add('%s-%0*d' % (m.group(1), len(a), k))
        cov.append((m.start(), m.end()))
    for m in ID_RE.finditer(text):
        if not any(s <= m.start() < e for s, e in cov):
            out.add('%s-%s' % (m.group(1), m.group(2)))
    return out


def sort_key(e):
    f, n = e.rsplit('-', 1)
    return (f, int(n))


# ---------------------------------------------------------------- rows
HEAD_RE = re.compile(r'^(#{1,3}) (.*)$')
NUM_RE = re.compile(r'^(\d+(?:\.\d+[a-z]?)?)')


def build_rows(root):
    rows = []
    for doc, path in DOCS:
        ls = lines_of(root, path)
        if doc in ('S1', 'S2', 'S9'):
            rows.append(dict(row_id=doc, doc=doc, path=path, heading=ls[1].strip() if len(ls) > 1 else '',
                             num=doc, start=1, end=len(ls)))
            continue
        lvl = 3 if doc == 'TR' else 2
        heads = []
        for i, l in enumerate(ls, 1):
            m = HEAD_RE.match(l)
            if m and len(m.group(1)) <= lvl and (doc == 'TR' or len(m.group(1)) == 2):
                heads.append((i, l))
        if doc == 'ART' or (heads and heads[0][0] != 1) or (heads and not heads[0][1].startswith('# ')):
            pre_end = (heads[0][0] - 1) if heads else len(ls)
            if pre_end >= 1:
                rows.append(dict(row_id=doc + ':preamble', doc=doc, path=path, heading='(preamble)',
                                 num='', start=1, end=pre_end))
        for k, (i, l) in enumerate(heads):
            end = heads[k + 1][0] - 1 if k + 1 < len(heads) else len(ls)
            text = HEAD_RE.match(l).group(2)
            nm = NUM_RE.match(text)
            num = nm.group(1).rstrip('.') if nm else ''
            if l.startswith('# '):
                rid = doc + ':preamble'
            else:
                rid = '%s:%d:%s' % (doc, i, num if num else text[:40])
            rows.append(dict(row_id=rid, doc=doc, path=path, heading=l.strip(), num=num, start=i, end=end))
    return rows


def row_of(rows, path, line):
    for r in rows:
        if r['path'] == path and r['start'] <= line <= r['end']:
            return r
    return None


# ---------------------------------------------------------------- persistence
def persist_substr(ls, s, rec_line):
    if not s:
        return 'NOT-STRING-CHECKABLE', ''
    hits = [i for i, l in enumerate(ls, 1) if s in l]
    if rec_line in hits:
        return 'PRESENT', str(rec_line)
    if len(hits) == 1:
        return 'MOVED', str(hits[0])
    if len(hits) > 1:
        return 'AMBIGUOUS', ';'.join(map(str, hits))
    return 'ABSENT', ''


def persist_hash(ls, h, rec_line):
    hs = [i for i, l in enumerate(ls, 1) if hashlib.sha256((l + '\n').encode()).hexdigest() == h]
    if rec_line in hs:
        return 'PRESENT', str(rec_line)
    if len(hs) == 1:
        return 'MOVED', str(hs[0])
    if len(hs) > 1:
        return 'AMBIGUOUS', ';'.join(map(str, hs))
    return 'ABSENT', ''


def rank(v):
    return ORDER.index(v) if v in ORDER else len(ORDER)


# ---------------------------------------------------------------- owner decisions
def load_ods(root):
    odj = json.loads(read(root, ODJ))
    return {k: v for k, v in odj.items()}


def blocks_items(v):
    b = v.get('blocks')
    if isinstance(b, list):
        return [str(x) for x in b]
    return [str(b)] if b else []


SEC_RE = re.compile(r'§§?\s*(\d+(?:\.\d+[a-z]?)?(?:\s*(?:,|and|–)\s*\d+(?:\.\d+[a-z]?)?)*)')


def expand_secs(s):
    out = []
    for part in re.split(r'\s*(?:,|and)\s*', s.strip()):
        if '–' in part:
            a, b = [x.strip() for x in part.split('–')]
            ma, mb = a.split('.'), b.split('.')
            if len(ma) == 2 and len(mb) == 2 and ma[0] == mb[0]:
                out += ['%s.%d' % (ma[0], k) for k in range(int(ma[1]), int(mb[1]) + 1)]
            else:
                out += [a, b]
        elif part:
            out.append(part)
    return out


def od_section_blocks(ods):
    """Return list of (od, doc, sec, item_index, item_text)."""
    res = []
    for od in sorted(ods):
        if ods[od].get('status') != 'OPEN':
            continue
        for k, it in enumerate(blocks_items(ods[od])):
            low = it.lower()
            for m in SEC_RE.finditer(it):
                before = low[:m.start()]
                pa, pr = before.rfind('article'), before.rfind('report')
                if pa < 0 and pr < 0:
                    continue
                doc = 'ART' if pa > pr else 'TR'
                for s in expand_secs(m.group(1)):
                    res.append((od, doc, s, k, it))
    return res


def od_id_blocks(ods):
    res = []
    for od in sorted(ods):
        if ods[od].get('status') != 'OPEN':
            continue
        for k, it in enumerate(blocks_items(ods[od])):
            for e in sorted(find_ids(it), key=sort_key):
                res.append((od, e, k, it))
    return res


def sec_match(row, doc, sec):
    if row['doc'] != doc or not row['num']:
        return False
    return row['num'] == sec or ('.' not in sec and row['num'].split('.')[0] == sec)


# ---------------------------------------------------------------- main computation
def run(root, out):
    rows = build_rows(root)
    reg_lines = lines_of(root, REG)
    reg, reg_byline = parse_register(reg_lines)
    ods = load_ods(root)
    doc_lines = {p: lines_of(root, p) for _, p in DOCS}
    doc_lines[REG] = reg_lines
    for p in EXTRA:
        doc_lines[p] = lines_of(root, p)

    def od_check(val, where):
        ids = OD_RE.findall(val or '')
        for o in ids:
            if o not in ods:
                raise Structural('UNKNOWN-OD: %s in %s' % (o, where))
        return [o for o in ids if ods[o].get('status') == 'OPEN'], [o for o in ids if ods[o].get('status') != 'OPEN']

    # cited ids per row
    for r in rows:
        txt = '\n'.join(doc_lines[r['path']][r['start'] - 1:r['end']])
        r['ids'] = sorted(find_ids(txt), key=sort_key)
        parts = [partition(reg, e) for e in r['ids']]
        for p in parts:
            if p.startswith('BAD:'):
                raise Structural('R-STATUS %s' % p)
        r['n'] = {k: parts.count(k) for k in ('X', 'S', 'U', 'CR', 'NIR')}
        r['items'] = []  # (kind, label, verdict_or_sev, persistence, blocker list, recline)

    # section reads
    reads_info = []
    # A5 D1: article rows with >= 1 audited (register-tagged) sentence in the tagged-only audit
    art_rows = {('Title block' if r['heading'] == '(preamble)' else r['heading'][3:]): r['row_id']
                for r in rows if r['doc'] == 'ART'}
    tagged_rows = set()
    for _, d in csv_rows(root, A5_TAGGED_DIR + 'verdicts.csv'):
        if d['section'] not in art_rows:
            raise Structural('A5 D1: historical section %r matches no current article row' % d['section'])
        tagged_rows.add(art_rows[d['section']])
    attributed = {}
    for t, secs in READS:
        fs = sorted(glob.glob(os.path.join(root, RR, t, '*.json')))
        best = None
        for f in fs:
            d = json.loads(open(f, encoding='utf-8').read())
            rv = int(str(d.get('revision', '0')) or 0)
            if best is None or rv > best[0]:
                best = (rv, os.path.relpath(f, os.path.join(root, RR)), d)
        ok = bool(best) and best[2].get('verdict') == 'accept' and best[2].get('independence') == 'cross-provider'
        reads_info.append((t, best[1] if best else '', ok))
        if not ok:
            continue
        for r in rows:
            hit = (('ART*' in secs and r['doc'] == 'ART') or (r['doc'] in ('S1', 'S2') and r['doc'] in secs)
                   or (r['doc'] == 'TR' and r['num'] != '' and r['num'] in secs))
            if hit:
                r.setdefault('reads_a3', []).append(best[1])
                if t == A5_TAGGED_TASK and r['row_id'] not in tagged_rows:  # addendum 5 D1
                    continue
                if t != A4_NUMERICAL_ONLY:  # addendum 4 C1
                    attributed.setdefault(t, []).append(r['row_id'])
                    kind = 'SECTION'
                    if t in A4_READ_KIND:
                        k_, p_, tok_ = A4_READ_KIND[t]
                        kind = k_ if any(tok_ in l for l in lines_of(root, p_)) else 'TAGGED-ONLY'
                    r.setdefault('reads', []).append('%s[%s]' % (best[1], kind))

    l2b = csv_rows(root, L2B)
    items = []  # global list of item dicts

    # ---- Addendum 3 helpers
    def a3_anchor(target):
        f, n = A3_ANCHOR_LINES[target]
        ln = lines_of(root, f)[n - 1]
        if target == 'C1N-04-CELL':
            a, b = ln.find('*"'), ln.find('"*')
            if a < 0 or b < a:
                raise Structural('A3-ANCHOR missing in %s:%d' % (f, n))
            s = ln[a + 2:b].split('$')[0].strip()
        else:
            a = ln.find('> "')
            if a < 0 or not ln.rstrip().endswith('"'):
                raise Structural('A3-ANCHOR missing in %s:%d' % (f, n))
            s = ln[a + 3:ln.rstrip().rfind('"')]
        if not s:
            raise Structural('A3-ANCHOR empty in %s:%d' % (f, n))
        return s, '%s:%d' % (f, n)

    def a3_filehash(src, path):
        hf = A3_FILEHASH[src]
        want = None
        for l in lines_of(root, hf):
            parts = l.split()
            if len(parts) == 2 and parts[1] == path:
                want = parts[0]
        if want is None:
            return 'UNRESOLVED-PERSISTENCE', '', 'no hash for %s in %s' % (path, hf)
        with open(os.path.join(root, path), 'rb') as fh:
            cur = hashlib.sha256(fh.read()).hexdigest()
        return ('PRESENT-BY-FILE-HASH' if cur == want else 'UNRESOLVED-PERSISTENCE'), '', 'filehash:%s' % hf

    item_od = {}
    for item, od, k, sub in A3_ITEM_OD:
        if od not in ods or ods[od].get('status') != 'OPEN':
            raise Structural('A3-ITEM-OD %s not OPEN/known' % od)
        bi = blocks_items(ods[od])
        if k >= len(bi) or sub not in bi[k]:
            raise Structural('A3-ITEM-OD substring %r not in %s blocks[%d]' % (sub, od, k))
        item_od.setdefault(item, []).append(od)

    def chk_paths(clause):
        out = []
        for tok, p in A3_CHECKER_PATHS:
            if tok in clause:
                out.append('%s=%s(%s)' % (tok, p, 'exists' if os.path.exists(os.path.join(root, p)) else 'MISSING'))
        return out

    def attach(item, path, line):
        if path in DOCP.values():
            r = row_of(rows, path, line)
            item['rows'] = [r['row_id']] if r else []
        elif path == REG:
            eid = reg_byline.get(line)
            item['reg_id'] = eid or ''
            item['rows'] = [r['row_id'] for r in rows if eid and eid in r['ids']]
        else:
            item['rows'] = []

    # L1 ledger
    for ln, d in csv_rows(root, L1):
        path = d['target_file']
        rec = int(d['target_line_recorded']) if d['target_line_recorded'].strip().isdigit() else 0
        p, found = persist_substr(doc_lines[path], d['check_string'], rec)
        op, cl = od_check(d.get('blocking_od', ''), '%s:%d' % (L1, ln))
        fl = int(found.split(';')[0]) if found else rec
        it = dict(src='L1', item=d['item_id'], recline='%s:%d' % (L1, ln), path=path, rec=rec, found=found,
                  persistence=p, verdict='', severity=d['severity'], ods=op, closed_ods=cl, checkers=[],
                  l1_live=d.get('live', ''), unblock=d.get('blocker_evidence', ''), check=d['check_string'])
        it['persistence_a1'] = p
        it['ods_a1'] = list(op)
        it['l1_blocking_od'] = d.get('blocking_od', '')
        it['l1_applicability'] = d.get('applicability', '')
        # addendum 2 (post-collection, sensitivity only)
        it['alt_chk'] = (['checker:L1-applicability(%s)' % d['item_id']]
                         if d.get('applicability') == 'CHECKER-BLOCKED-NO-OD' and not op else [])
        # addendum 3 B1 (governing in revision 1)
        it['ods'] = sorted(set(op + item_od.get(d['item_id'], [])))
        it['chk_paths'] = []
        if d.get('applicability') == 'CHECKER-BLOCKED-NO-OD':
            ev = d.get('blocker_evidence', '')
            a = ev.find('LIVE:')
            clause = (ev[a:].split(';')[0].strip() if a >= 0 else ev.split(';')[0].strip())
            it['checkers'] = ['checker:L1[%s]' % clause]
            it['chk_paths'] = chk_paths(clause)
        attach(it, path, fl)
        items.append(it)
    # L2V
    for ln, d in csv_rows(root, L2V):
        a4o = bool(d['verdict'] not in ('ERROR-FOUND', 'NEEDS-REWORDING'))  # addendum 4: trivial verdicts kept, A4-only
        path, rec = d['path'], int(d['line'])
        s = d['correction_old'] if d['correction_old'] else d['anchor']
        p, found = persist_substr(doc_lines[path], s, rec)
        ods_, chk, ctx = [], [], []
        for bl, b in l2b:
            if b['path'] == path and b['line'] == d['line'] and b['verdict'] == d['verdict']:
                if b['outcome'] == 'LIVE-BLOCK':
                    op, _ = od_check(b['governing_od'], '%s:%d' % (L2B, bl))
                    if OD_RE.search(b['governing_od']):
                        ods_ += op
                    else:
                        chk.append('checker:%s(%s:%d)' % (b['check'], L2B, bl))
                elif b['outcome'] == 'ADDS-FAILURE':
                    od_check(b['governing_od'], '%s:%d' % (L2B, bl))
                    ctx.append(b['check'])
        fl = int(found.split(';')[0]) if found else rec
        it = dict(src='L2V', item='L2V-%s:%d' % (d['target'], rec), recline='%s:%d' % (L2V, ln), path=path,
                  rec=rec, found=found, persistence=p, verdict=d['verdict'], severity='', ods=sorted(set(ods_)),
                  closed_ods=[], checkers=sorted(set(chk)), l1_live='', unblock=';'.join(sorted(set(ctx))), check=s)
        attach(it, path, fl)
        it['a4only'] = a4o
        items.append(it)
    # V1
    for ln, d in csv_rows(root, V1):
        a4o = bool(rank(d['verdict']) >= len(ORDER))  # addendum 4: trivial verdicts kept, A4-only
        loc = d['source_locator']
        path, rest = loc.split(':', 1)
        rec = int(re.match(r'\d+', rest).group(0))
        p, found, anc = 'UNRESOLVED-PERSISTENCE', '', ''
        if d['target_id'] in A3_ANCHOR_LINES:
            s, anc = a3_anchor(d['target_id'])
            p, found = persist_substr(doc_lines[path], s, rec)
        it = dict(src='V1', item=d['target_id'], recline='%s:%d' % (V1, ln), path=path, rec=rec, found=found,
                  persistence=p, verdict=d['verdict'], severity='', ods=[], closed_ods=[],
                  checkers=[], l1_live='', unblock='', check=('anchor:' + anc) if anc else '')
        it['persistence_a1'] = 'NOT-STRING-CHECKABLE'
        fl = int(found.split(';')[0]) if found else rec
        attach(it, path, fl)
        it['a4only'] = a4o
        items.append(it)
    # V2
    for ln, d in csv_rows(root, V2):
        a4o = bool(rank(d['verdict']) >= len(ORDER))  # addendum 4: trivial verdicts kept, A4-only
        path, rec = d['location'].split(':')
        rec = int(rec)
        p, found = persist_hash(doc_lines[path], d['line_sha256_of_sed_output_incl_LF'], rec)
        fl = int(found.split(';')[0]) if found else rec
        it = dict(src='V2', item='V2-%s:%d' % (path.split('/')[-1], rec), recline='%s:%d' % (V2, ln), path=path,
                  rec=rec, found=found, persistence=p, verdict=d['verdict'], severity='', ods=[], closed_ods=[],
                  checkers=[], l1_live='', unblock='', check='sha256:' + d['line_sha256_of_sed_output_incl_LF'])
        attach(it, path, fl)
        it['a4only'] = a4o
        items.append(it)
    # V3S, V4S (article)
    art = DOCP['ART']
    for src, f in (('V3S', V3S), ('V4S', V4S)):
        for ln, d in csv_rows(root, f):
            a4o = bool(rank(d['verdict']) >= len(ORDER))  # addendum 4: trivial verdicts kept, A4-only
            rec = int(d['line'])
            chk = ''
            if src == 'V4S':
                p, found = persist_substr(doc_lines[art], d['sentence'], rec)
                pa1 = p
            else:
                p, found, chk = a3_filehash(src, art)
                pa1 = 'NOT-STRING-CHECKABLE'
            fl = int(found.split(';')[0]) if found else rec
            it = dict(src=src, item='%s-ART:%d' % (src, rec), recline='%s:%d' % (f, ln), path=art, rec=rec,
                      found=found, persistence=p, verdict=d['verdict'], severity='', ods=[], closed_ods=[],
                      checkers=[], l1_live='', unblock='', check=chk)
            it['persistence_a1'] = pa1
            attach(it, art, fl)
            it['a4only'] = a4o
            items.append(it)
    # V3, V4 per-claim
    for src, f, key in (('V3', V3, 'claim'), ('V4', V4, 'entry')):
        for ln, d in csv_rows(root, f):
            a4o = bool(rank(d['verdict']) >= len(ORDER))  # addendum 4: trivial verdicts kept, A4-only
            eid = d[key]
            line = reg[eid][1] if eid in reg else 0
            p, _, chk = a3_filehash(src, REG)
            it = dict(src=src, item='%s-%s' % (src, eid), recline='%s:%d' % (f, ln), path=REG, rec=line,
                      found='', persistence=p, verdict=d['verdict'], severity='', ods=[],
                      closed_ods=[], checkers=[], l1_live='', unblock='', check=chk, reg_id=eid)
            it['persistence_a1'] = 'NOT-STRING-CHECKABLE'
            it['rows'] = [r['row_id'] for r in rows if eid in r['ids']]
            it['a4only'] = a4o
            items.append(it)

    # ---- Addendum 4 C2: verdict sources N1-N6 (all verdicts, trivial included; a4only)
    def txt_persist(path, s, rec):
        full = '\n'.join(doc_lines[path])
        starts, pos = [], 0
        while s:
            k = full.find(s, pos)
            if k < 0:
                break
            starts.append(full.count('\n', 0, k) + 1)
            pos = k + 1
        hits = sorted(set(starts))
        if not s:
            return 'NOT-STRING-CHECKABLE', ''
        if rec and rec in hits:
            return 'PRESENT', str(rec)
        if len(starts) == 1:
            return 'MOVED', str(hits[0])
        if len(starts) > 1:
            return 'AMBIGUOUS', ';'.join(map(str, hits))
        return 'ABSENT', ''

    def span_hash(path, a, b):
        return hashlib.sha256('\n'.join(doc_lines[path][a - 1:b]).encode('utf-8')).hexdigest()

    def unit_persist(path, h, a, b, hfile):
        ls = doc_lines[path]
        if 1 <= a <= b <= len(ls) and span_hash(path, a, b) == h:
            return 'PRESENT', str(a)
        w = b - a
        other = [s for s in range(1, len(ls) - w + 1) if s != a and span_hash(path, s, s + w) == h]
        if len(other) == 1:
            return 'MOVED', str(other[0])
        return a4_filehash(hfile, path)

    def a4_filehash(hfile, path):
        want = None
        for l in lines_of(root, hfile):
            parts = l.split()
            if len(parts) == 2 and parts[1] == path:
                want = parts[0]
        with open(os.path.join(root, path), 'rb') as fh:
            cur = hashlib.sha256(fh.read()).hexdigest()
        return ('PRESENT-BY-FILE-HASH' if want == cur else 'UNRESOLVED-PERSISTENCE'), ''

    def n_item(src, ident, recline, path, rec, p, found, raw, check, ods=None):
        it = dict(src=src, item='%s-%s' % (src, ident), recline=recline, path=path, rec=rec, found=found,
                  persistence=p, verdict=a4_tier(raw), raw=raw, severity='', ods=sorted(set(ods or [])),
                  closed_ods=[], checkers=[], l1_live='', unblock='', check=check, a4only=True)
        it['persistence_a1'] = 'n/a'
        fl = int(found.split(';')[0]) if found else rec
        attach(it, path, fl)
        items.append(it)

    TRP, ARTP = DOCP['TR'], DOCP['ART']
    ctl = {d['opaque_id'] for _, d in csv_rows(root, N1D + 'controls_key.csv') if d['is_control'] == '1'}
    st = {d['opaque_id']: d['text'] for _, d in csv_rows(root, N1D + 'statements.csv')}
    for ln, d in csv_rows(root, N1D + 'verdicts.csv'):
        if d['opaque_id'] in ctl:
            continue
        p, found = txt_persist(TRP, st.get(d['opaque_id'], ''), int(d['line']))
        n_item('N1', d['opaque_id'], '%sverdicts.csv:%d' % (N1D, ln), TRP, int(d['line']), p, found, d['verdict'],
               'text:statements.csv')
    mut = {d['audit_id'] for _, d in csv_rows(root, N2D + 'controls_key.csv') if d['is_mutant'] == '1'}
    st = {d['audit_id']: d['text'] for _, d in csv_rows(root, N2D + 'statements.csv')}
    for ln, d in csv_rows(root, N2D + 'verdicts.csv'):
        if d['audit_id'] in mut:
            continue
        p, found = txt_persist(TRP, st.get(d['audit_id'], ''), 0)
        n_item('N2', d['audit_id'], '%sverdicts.csv:%d' % (N2D, ln), TRP, 0, p, found, d['verdict'],
               'text:statements.csv')
    st = {d['sentence_id']: d['text'] for _, d in csv_rows(root, N3D + 'sentences.csv')}
    for ln, d in csv_rows(root, N3D + 'verdicts.csv'):
        p, found = txt_persist(ARTP, st.get(d['sentence_id'], ''), int(d['line_start']))
        n_item('N3', d['sentence_id'], '%sverdicts.csv:%d' % (N3D, ln), ARTP, int(d['line_start']), p, found,
               d['verdict'], 'text:sentences.csv')
    for ln, d in csv_rows(root, N4D + 'units.csv'):
        rec = int(d['report_line'])
        p, found = a4_filehash(N4D + 'inputs_sha256.txt', TRP)
        if p != 'PRESENT-BY-FILE-HASH' and d['proposed_wording'] not in ('', 'NONE'):
            if d['proposed_wording'] in '\n'.join(doc_lines[TRP]):
                p = 'CORRECTION-APPLIED'
        op, _ = od_check(d['od_dependencies'], '%sunits.csv:%d' % (N4D, ln))
        n_item('N4', d['unit_id'], '%sunits.csv:%d' % (N4D, ln), TRP, rec, p, found, d['verdict'],
               'filehash+proposed_wording', ods=op)
    for ln, d in csv_rows(root, N5D + 'units.csv'):
        a, b = int(d['start_line']), int(d['end_line'])
        p, found = unit_persist(TRP, d['unit_text_sha256'], a, b, N5D + 'inputs_sha256.txt')
        n_item('N5', d['unit_id'], '%sunits.csv:%d' % (N5D, ln), TRP, a, p, found, d['verdict'],
               'unit_sha256:' + d['unit_text_sha256'][:16])
    for ln, d in csv_rows(root, N6D + 'units.csv'):
        path = DOCP[d['section']]
        a = int(d['draft_line'])
        p, found = unit_persist(path, d['unit_text_sha256'], a, a, N6D + 'inputs_sha256.txt')
        n_item('N6', d['unit_id'], '%sunits.csv:%d' % (N6D, ln), path, a, p, found, d['verdict'],
               'unit_sha256:' + d['unit_text_sha256'][:16])
    # ---- successor S1-S5: N7 / N8 (skipped entirely with --no-n78)
    n78 = []
    n78_best = {}
    byid = {it['item']: it for it in items}
    for sid, tk, f, pd in (N78_SRC if N78 else []):
        for s in N78_SEALS:  # S1: source seals (operational check, never a manuscript finding)
            want = lines_of(root, pd + s + '.sha256.txt')[0].split()[0]
            got = hashlib.sha256(open(os.path.join(root, pd + s + '.md'), 'rb').read()).hexdigest()
            if want != got:
                raise Structural('S1: seal %s%s.md does not match' % (pd, s))
        best = None
        for g in sorted(glob.glob(os.path.join(root, RR, tk, '*.json'))):
            dd = json.loads(open(g, encoding='utf-8').read())
            rv = int(str(dd.get('revision', '0')) or 0)
            if best is None or rv > best[0]:
                best = (rv, os.path.relpath(g, os.path.join(root, RR)), dd)
        if not (best and best[2].get('verdict') == 'accept' and best[2].get('independence') == 'cross-provider'
                and best[2].get('integrated_revision') is True):
            raise Structural('S1: source %s (%s) does not qualify' % (sid, tk))
        n78_best[sid] = best[1]
        for ln, d in csv_rows(root, f):
            ident = d['target_id'] if sid == 'N7' else d['unit_id']
            loc = d['current_locator'] if sid == 'N7' else d['current_line']
            path = d['target_file']
            if path not in doc_lines:
                raise Structural('S3: %s target_file %s not a manuscript or the register' % (sid, path))
            raw = d['faithfulness_verdict']
            if raw not in N78_FAITH:
                raise Structural('S2: unknown faithfulness token %r at %s:%d' % (raw, f, ln))
            pv = d['persistence_verdict']
            if pv not in N78_OVR:
                raise Structural('S4: unknown persistence token %r at %s:%d' % (pv, f, ln))
            q = d['quoted_text']
            if loc.strip() == 'ABSENT':
                p, a = 'ABSENT', 0
            else:
                m = re.match(r'^L?(\d+)(?:-L?(\d+))?$', loc.strip())
                if not m:
                    raise Structural('S3: bad locator %r at %s:%d' % (loc, f, ln))
                a = int(m.group(1)); b = int(m.group(2) or a)
                sl = '\n'.join(doc_lines[path][a - 1:b])
                tied = bool(q) and q in sl and hashlib.sha256(q.encode('utf-8')).hexdigest() == d['quoted_text_sha256']
                p = 'PRESENT' if tied else 'UNRESOLVED-PERSISTENCE'
            btxt = d['blocker'] if sid == 'N7' else d['gating_pin_or_od']
            oids = OD_RE.findall(btxt or '')
            op = sorted(set(o for o in oids if o in ods and ods[o].get('status') == 'OPEN'))
            nonop = sorted(set(o for o in oids if o in ods and ods[o].get('status') != 'OPEN'))
            unreg = sorted(set('UNREGISTERED:' + o for o in oids if o not in ods))
            it = dict(src=sid, item='%s-%s' % (sid, ident), recline='%s:%d' % (f, ln), path=path, rec=a,
                      found=str(a) if p == 'PRESENT' else '', persistence=p, verdict=N78_FAITH[raw], raw=raw,
                      severity='', ods=op, closed_ods=nonop + unreg, checkers=[], l1_live='',
                      unblock=(('N7/N8 blocker field: ' + (btxt or '(empty)')) if A2
                              else ('N7/N8 blocker field: ' + (btxt or '(empty)'))[:240]), check='quote+sha256@' + loc,
                      a4only=True)
            it['persistence_a1'] = 'n/a'
            it['a2'] = a2_reading(btxt)
            attach(it, path, a)
            items.append(it)
            prior = ''
            if sid == 'N8' or re.match(r'^N4-U\d+$', ident):
                prior = ('N6-' + ident) if sid == 'N8' else ident
                if prior not in byid:
                    raise Structural('S4: prior item %s of %s:%d does not exist' % (prior, f, ln))
            ovr, note = '', ''
            if prior:
                pit = byid[prior]
                if pit['persistence'] in UNRESOLVED_P and p == 'PRESENT' and N78_OVR[pv]:
                    ovr = '%s->%s' % (pit['persistence'], N78_OVR[pv])
                    pit['persistence_r3'] = pit['persistence']
                    pit['persistence'] = N78_OVR[pv]
                    pit['n78_by'] = it['item']
                    pit['found'] = str(a) if N78_OVR[pv] == 'PRESENT' else pit['found']
                elif pit['persistence'] not in UNRESOLVED_P:
                    note = 'prior persistence %s determined mechanically; kept' % pit['persistence']
                else:
                    note = 'not overridden (%s)' % ('untied' if p != 'PRESENT' else pv)
            n78.append([sid, it['item'], it['recline'], path, loc, p, raw, it['verdict'], pv, prior or 'none',
                        ovr or 'none', note or 'none', ';'.join(op) or 'none', ';'.join(nonop + unreg) or 'none',
                        ';'.join(it['rows']) or '(none)'] + ([btxt or '(empty)'] + it['a2'] if A2 else []))
    # NC numerical corroboration (no rubric effect)
    ncorr = {}
    for ln, d in csv_rows(root, NCF):
        ncorr.setdefault(d['entry'], []).append('%s@%s:%d' % (d['verdict'], NCF, ln))
    # C3 correction record and register qualification
    crec = sorted(glob.glob(os.path.join(root, RR, A4_CORR[0], '*.json')))
    cbest = None
    for f in crec:
        dd = json.loads(open(f, encoding='utf-8').read())
        rv = int(str(dd.get('revision', '0')) or 0)
        if cbest is None or rv > cbest[0]:
            cbest = (rv, os.path.relpath(f, os.path.join(root, RR)), dd)
    c_ok = bool(cbest) and cbest[2].get('verdict') == 'accept' and cbest[2].get('independence') == 'cross-provider'
    c_rep = next(('%s:%d' % (A4_CORR[1], n) for n, l in enumerate(lines_of(root, A4_CORR[1]), 1) if A4_CORR[2] in l),
                 'not located')
    c_reg = next(('%s:%d' % (REG, n) for n, l in enumerate(reg_lines, 1) if A4_CORR[3] in l), 'not located')
    corrections = [[A4_CORR[0], cbest[1] if cbest else 'none', 'yes' if c_ok else 'no', 'ART-S2',
                    'applied replacement article text quoted at ' + c_rep,
                    'correction record; no standalone verdict in the enumerated corpus; C1N-04 status unchanged'],
                   [A4_CORR[0], cbest[1] if cbest else 'none', 'yes' if c_ok else 'no', 'C1N-04-CELL',
                    'additive register note at ' + c_reg,
                    'qualification present elsewhere in the register; Claim cell and UNREVIEWED status unchanged']]
    for it in items:
        if it['item'] == 'C1N-04-CELL':
            it['regq'] = ('additive note %s (%s, accepted cross-provider=%s) supplies the premise; cell unchanged'
                          % (c_reg, A4_CORR[0], 'yes' if c_ok else 'no'))
        if it['item'] == 'ART-S2':
            it['regq'] = 'replacement text quoted by correction record %s (%s)' % (A4_CORR[0], c_rep)

    rowmap = {r['row_id']: r for r in rows}
    for it in items:
        for rid in it['rows']:
            rowmap[rid]['items'].append(it)

    sblocks = od_section_blocks(ods)
    iblocks = od_id_blocks(ods)
    # addendum 3 B3: explicit OD-012 mapping (REVIEW-LABEL scope)
    od12, subs, secs12, kind12 = A3_OD012
    if od12 not in ods or ods[od12].get('status') != 'OPEN':
        raise Structural('A3-OD012 not OPEN/known')
    bi12 = blocks_items(ods[od12])
    for k, sub in subs:
        if k >= len(bi12) or sub not in bi12[k]:
            raise Structural('A3-OD012 substring %r not in blocks[%d]' % (sub, k))
    for r in rows:
        r['sec_ods'] = sorted(set(od for od, doc, s, k, t in sblocks if sec_match(r, doc, s)))
        r['id_ods'] = sorted(set(od for od, e, k, t in iblocks if e in r['ids'] and partition(reg, e) != 'X'))
        r['label_ods'] = [od12] if (r['doc'] == 'TR' and r['num'] in secs12) else []

    for it in items:
        it.setdefault('persistence_a1', it['persistence'])
        it.setdefault('ods_a1', list(it['ods']))
        it.setdefault('checkers_a1', [] if it['src'] == 'L1' else list(it['checkers']))
        it.setdefault('chk_paths', [])
        it.setdefault('l1_blocking_od', '')
        it.setdefault('l1_applicability', '')

    def is_live(it):  # revision 1 (A3): confirmed live
        return it['persistence'] in CONFIRMED_P

    def is_unres(it):
        return it['persistence'] in UNRESOLVED_P

    def isdefect(it):
        return (it['verdict'] in ('ERROR-FOUND', 'MISSING-PREMISE', 'NEEDS-REWORDING')
                or it['severity'] in ('S1', 'S2'))

    def iserr(it):
        return it['verdict'] == 'ERROR-FOUND' or it['severity'] == 'S1'

    def classify(r, mode):
        """mode: 'a1' = sealed PREREG + A1; 'a2' = A2 sensitivity variant; 'a3' = revision 1;
        'a4' = governing (revision 2, Addendum 4)."""
        base = [it for it in r['items'] if mode == 'a4' or not it.get('a4only')]
        reads = (r.get('reads_a3') if mode != 'a4' else
                 [x for x in r.get('reads', []) if not x.endswith('[TAGGED-ONLY]')])
        if mode in ('a3', 'a4'):
            pers = lambda it: it['persistence']
            live = [it for it in base if is_live(it)]
            unres = [it for it in base if is_unres(it)]
            ods_of = lambda it: it['ods']
            chks = lambda it: it['checkers']
            extra_ods = r['label_ods']
        else:
            pers = lambda it: it['persistence_a1']
            live = [it for it in base if it['persistence_a1'] in LIVE_P]
            unres = []
            ods_of = lambda it: it['ods_a1']
            chks = lambda it: it['checkers_a1'] + (it.get('alt_chk', []) if mode == 'a2' else [])
            extra_ods = []
        defect = [it for it in live if isdefect(it)]
        err = [it for it in live if iserr(it)]
        od_items = sorted(set(o for it in defect for o in ods_of(it)))
        chk_items = sorted(set(c for it in defect if not ods_of(it) for c in chks(it)))
        all_ods = sorted(set(od_items + r['sec_ods'] + r['id_ods'] + extra_ods))
        if any(pers(it) in ('PRESENT', 'MOVED', 'PRESENT-BY-FILE-HASH') for it in err):
            cls = 'BLOCKED-BY-LIVE-ERROR'
        elif all_ods:
            cls = 'BLOCKED-BY-OWNER-DECISION'
        elif chk_items:
            cls = 'BLOCKED-BY-FROZEN-CHECKER-NO-OD'
        elif (err or any(not ods_of(it) and not chks(it) for it in defect) or r['n']['NIR']
              or any(isdefect(it) for it in unres)):
            cls = 'NOT-DETERMINED'
        elif ((r['n']['S'] + r['n']['U'] + r['n']['CR']) or not reads or any(nontriv(it) for it in live)
              or any(nontriv(it) for it in unres)):
            cls = 'READY-WITH-DISCLOSED-LIMITATION'
        else:
            cls = 'READY-AS-LABELLED'
        return cls, live, all_ods, chk_items

    def nontriv(it):  # A4: trivial verdicts (kept for the worst-verdict column) carry no limitation
        return bool(it['severity']) or rank(it['verdict']) < len(ORDER)

    for r in rows:
        cls, live, all_ods, chk_items = classify(r, 'a4')
        r['class_a1'] = classify(r, 'a1')[0]
        r['class_variant'] = classify(r, 'a2')[0]
        r['class_a3'] = classify(r, 'a3')[0]
        r['class'] = cls
        sc = (['%s:SECTION-AS-WORDED' % o for o in r['sec_ods']] + ['%s:ID' % o for o in r['id_ods']]
              + ['%s:%s' % (o, kind12) for o in r['label_ods']]
              + ['%s:%s' % (o, 'ITEM-DEPENDENCY' if it['src'] in ('N4', 'N7', 'N8') else 'ITEM')
                 for it in live if isdefect(it) for o in it['ods']])
        r['od_scopes'] = ';'.join(sorted(set(sc))) or 'none'
        r['unres'] = ';'.join('%s@%s' % (it['item'], it['persistence']) for it in
                              sorted([it for it in r['items'] if is_unres(it) and isdefect(it)],
                                     key=lambda it: it['recline'])) or 'none'
        bl = ['OD:' + o for o in all_ods] + chk_items
        r['blocker'] = ';'.join(bl) if bl else 'none'
        vs = sorted([it for it in live if it['verdict']], key=lambda it: (rank(it['verdict']), it['recline']))
        r['worst'] = ('%s(%s)@%s' % (vs[0]['verdict'], vs[0].get('raw', vs[0]['verdict']), vs[0]['recline'])
                      if vs else 'none')
        r['ledger'] = ';'.join('%s@%s' % (it['item'], it['persistence']) for it in
                               sorted([it for it in r['items'] if it['src'] in ('L1', 'L2V') and not it.get('a4only')],
                                      key=lambda it: it['recline']))
        r['hist'] = ';'.join('%s(%s)@%s' % (it['item'], it.get('raw', it['verdict']), it['persistence']) for it in
                             sorted([it for it in r['items'] if it['persistence'] in A4_HIST and isdefect(it)],
                                    key=lambda it: it['recline'])) or 'none'
        nc = sorted(set(x for e in r['ids'] for x in ncorr.get(e, [])))
        r['ncorr'] = ('%s: %s' % (A4_NUMERICAL_ONLY, ';'.join(nc))) if nc else 'none'

    os.makedirs(out, exist_ok=True)

    def wcsv(name, hdr, data):
        with open(os.path.join(out, name), 'w', newline='') as fh:
            w = csv.writer(fh, lineterminator='\n')
            w.writerow(hdr)
            for d in data:
                w.writerow(d)

    wcsv('matrix.csv', ['row_id', 'doc', 'path', 'heading', 'line_start', 'line_end', 'cited_ids', 'n_cross',
                        'n_same_only', 'n_unreviewed', 'n_contested_or_retracted', 'n_not_in_register',
                        'section_xp_read', 'worst_live_verdict', 'ledger_defects', 'od_section_blocks',
                        'od_id_blocks', 'od_scopes', 'unresolved_defects', 'historical_nonlive', 'numerical_corroboration',
                        'blocker', 'readiness_class'],
         [[r['row_id'], r['doc'], r['path'], r['heading'], r['start'], r['end'], ';'.join(r['ids']), r['n']['X'],
           r['n']['S'], r['n']['U'], r['n']['CR'], r['n']['NIR'], ';'.join(r.get('reads', [])) or 'none',
           r['worst'], r['ledger'] or 'none', ';'.join(r['sec_ods']) or 'none', ';'.join(r['id_ods']) or 'none',
           r['od_scopes'], r['unres'], r['hist'], r['ncorr'], r['blocker'], r['class']] for r in rows])

    wcsv('items.csv', ['item', 'src', 'source_record_line', 'path', 'recorded_line', 'found_lines', 'persistence',
                       'persistence_prereg', 'check', 'verdict', 'severity', 'l1_live_field', 'open_ods',
                       'non_open_ods', 'checkers', 'reg_id', 'rows', 'raw_verdict', 'a4_only', 'register_or_correction_note'],
         [[it['item'], it['src'], it['recline'], it['path'], it['rec'], it['found'], it['persistence'],
           it['persistence_a1'], it['check'][:120], it['verdict'], it['severity'], it['l1_live'], ';'.join(it['ods']),
           ';'.join(it['closed_ods']), ';'.join(it['checkers']), it.get('reg_id', ''), ';'.join(it['rows']),
           it.get('raw', it['verdict']), 'yes' if it.get('a4only') else 'no', it.get('regq', '')]
          for it in items])

    # A5 D2: disclosed content comparison (annotation only; no effect on persistence or class)
    cchk, cres = [], {}
    for item, src, toks in A5_TOKENS:
        sl = [(ln, d) for ln, d in csv_rows(root, src) if 'N4-' + d['unit_id'] == item]
        if len(sl) != 1:
            raise Structural('A5 D2: %s not found once in %s' % (item, src))
        ln, d = sl[0]
        tl = int(d['report_line'])
        text = doc_lines[TRP][tl - 1]
        miss = [k for k in toks if k not in text]
        res_ = 'ALL-NAMED-TOKENS-PRESENT' if not miss else 'TOKENS-MISSING:' + '|'.join(miss)
        dep = d['od_dependencies'] if d['od_dependencies'] != 'NONE' else 'none'
        cres[item] = '%s@%s:%d (content_checks.csv); review-status dependency per %s:%d: %s' % (
            res_, TRP, tl, src, ln, dep)
        for k in toks:
            cchk.append([item, '%s:%d' % (src, ln), '%s:%d' % (TRP, tl), k, 'yes' if k in text else 'no', res_, dep])
    wcsv('content_checks.csv', ['item', 'source_record_line', 'tr_line', 'token', 'token_present', 'item_result',
                                'od_dependencies_recorded'], cchk)

    def sev(it):
        if it['verdict'] == 'ERROR-FOUND' or it['severity'] == 'S1':
            return 0
        if it['verdict'] == 'MISSING-PREMISE':
            return 1
        return 2
    qual = lambda it: it['verdict'] in ('ERROR-FOUND', 'MISSING-PREMISE') or it['severity'] in ('S1', 'S2')
    bl = [it for it in items if (is_live(it) or is_unres(it)) and qual(it)]
    bl.sort(key=lambda it: (0 if is_live(it) else 1, sev(it), it['path'],
                            int((it['found'] or str(it['rec'])).split(';')[0]), it['recline']))

    def unblock(it):
        u = []
        for o in it['ods']:
            idx = [k for item, od, k, _ in A3_ITEM_OD if item == it['item'] and od == o]
            bi = blocks_items(ods[o])
            quoted = [bi[k] for k in idx] if idx else bi
            u.append('owner decision %s (OPEN); its blocks item(s): %s' % (o, ' / '.join(quoted)[:300]))
        for c in it['checkers']:
            u.append('checker named by record: %s' % c)
        if it['chk_paths']:
            u.append('checker paths (A3 B1 map): %s' % ', '.join(it['chk_paths']))
        if it.get('regq'):
            u.append('record note (A4 C3): ' + it['regq'])
        if not u:
            u.append('no OD and no checker recorded for this item')
        return ' | '.join(u)
    wcsv('blockers.csv', ['severity_rank', 'item', 'source_record_line', 'file_line', 'verdict_or_severity',
                          'persistence', 'confirmed_live', 'decision_flag', 'blocking', 'l1_blocking_od_historical',
                          'l1_applicability_historical', 'affected_rows', 'unblock_per_records', 'record_evidence',
                          'content_check'] + (A2_COLS + ['blocking_assignment'] if A2 else []),
         [[sev(it), it['item'], it['recline'], '%s:%s' % (it['path'], (it['found'] or str(it['rec']))),
           it['verdict'] or it['severity'], it['persistence'], 'yes' if is_live(it) else 'no',
           'none' if is_live(it) else 'CONSERVATIVE-UNRESOLVED',
           ';'.join(['OD:' + o for o in it['ods']] + it['checkers']) or 'none',
           it['l1_blocking_od'] or 'n/a', it['l1_applicability'] or 'n/a', ';'.join(it['rows']) or '(none)',
           unblock(it), it['unblock'], cres.get(it['item'], 'n/a')] +
          ((it.get('a2') or ['n/a'] * len(A2_COLS)) +
           ['ASSIGNED' if (it['ods'] or it['checkers']) else 'UNASSIGNED-NO-OD-OR-CHECKER-RECORDED'] if A2 else [])
          for it in bl])

    wcsv('rule_comparison.csv', ['row_id', 'class_prereg_a1', 'class_a2_variant', 'class_a3_rev1',
                                 'class_a4_governing', 'changed_vs_prereg', 'changed_vs_rev1'],
         [[r['row_id'], r['class_a1'], r['class_variant'], r['class_a3'], r['class'],
           'yes' if r['class'] != r['class_a1'] else 'no', 'yes' if r['class'] != r['class_a3'] else 'no']
          for r in rows])
    scope = {}
    for t, p, tok in A3_SCOPE:
        loc = 'not located'
        if os.path.exists(os.path.join(root, p)):
            for n, l in enumerate(lines_of(root, p), 1):
                if tok in l:
                    loc = '%s:%d' % (p, n)
                    break
        scope[t] = loc
    wcsv('section_reads.csv', ['task', 'final_record', 'counts_as_xp_accept', 'scope_locator', 'rows_attributed'],
         [[t, f, 'yes' if ok else 'no', scope.get(t, 'not located'), len(attributed.get(t, []))]
          for t, f, ok in reads_info])
    wcsv('od_blocks.csv', ['od', 'kind', 'target', 'item_index', 'item_text'],
         [[od, 'SECTION-AS-WORDED', doc + ' ' + s, k, t] for od, doc, s, k, t in sblocks] +
         [[od, 'ID', e, k, t] for od, e, k, t in iblocks] +
         [[od12, kind12, 'TR ' + s, ';'.join(str(k) for k, _ in subs), ' / '.join(bi12)] for s in secs12] +
         [[od, 'ITEM', item, k, blocks_items(ods[od])[k]] for item, od, k, _ in A3_ITEM_OD])
    src_recs = []
    for t in SRC_TASKS:
        fs = sorted(glob.glob(os.path.join(root, RR, t, '*.json')))
        if not fs:
            src_recs.append([t, 'no committed review record', ''])
        for f in fs:
            d = json.loads(open(f, encoding='utf-8').read())
            src_recs.append([t, os.path.relpath(f, os.path.join(root, RR)), d.get('verdict', '')])
    wcsv('source_records.csv', ['task', 'record', 'verdict'], src_recs)
    wcsv('corrections.csv', ['task', 'final_record', 'accepted_cross_provider', 'item', 'locator', 'note'],
         corrections)
    vsrc = []
    for sid, t, f in A4_SOURCES:
        fs = sorted(glob.glob(os.path.join(root, RR, t, '*.json')))
        best = None
        for g in fs:
            dd = json.loads(open(g, encoding='utf-8').read())
            rv = int(str(dd.get('revision', '0')) or 0)
            if best is None or rv > best[0]:
                best = (rv, os.path.relpath(g, os.path.join(root, RR)), dd)
        q = bool(best) and best[2].get('verdict') == 'accept' and best[2].get('independence') == 'cross-provider' \
            and best[2].get('integrated_revision') is True
        if not q:
            raise Structural('A4 source %s (%s) does not qualify' % (sid, t))
        its = [it for it in items if it['src'] == sid]
        cnt = {}
        for it in its:
            k = '%s/%s' % (it.get('raw', it['verdict']), it['persistence'])
            cnt[k] = cnt.get(k, 0) + 1
        vsrc.append([sid, t, f, best[1], 'included' + (' (numerical corroboration; no rubric effect)' if sid == 'NC' else ''),
                     len(its) if sid != 'NC' else len(csv_rows(root, NCF)), ';'.join('%s=%d' % kv for kv in sorted(cnt.items()))])
    for t, why in A4_EXCLUDED:  # A5 D3: validate the exclusion premise against the final record
        fs = sorted(glob.glob(os.path.join(root, RR, t, '*.json')))
        if not fs or t not in A5_EXCL_PREMISE:
            raise Structural('A5 D3: excluded task %s has no final record or no premise' % t)
        best = None
        for g in fs:
            dd = json.loads(open(g, encoding='utf-8').read())
            rv = int(str(dd.get('revision', '0')) or 0)
            if best is None or rv > best[0]:
                best = (rv, g, dd)
        for k, v in sorted(A5_EXCL_PREMISE[t].items()):
            if best[2].get(k) != v:
                raise Structural('A5 D3: exclusion premise of %s fails: %s = %r, expected %r'
                                 % (t, k, best[2].get(k), v))
        rel = os.path.relpath(best[1], root)
        kl = [n for n, l in enumerate(lines_of(root, rel), 1) if l.strip().startswith('"independence"')]
        vsrc.append(['-', t, '-', os.path.relpath(best[1], os.path.join(root, RR)),
                     'excluded: %s [premise %s validated at %s:%s]'
                     % (why, ','.join('%s=%s' % kv for kv in sorted(A5_EXCL_PREMISE[t].items())), rel,
                        kl[0] if kl else '?'), 0, ''])
    wcsv('verdict_sources.csv', ['source', 'task', 'file', 'final_record', 'disposition', 'n_items',
                                 'raw_verdict/persistence counts'], vsrc)
    # totals
    tot = {}
    for r in rows:
        k = ('TR-family' if r['doc'] in ('TR', 'S1', 'S2', 'S9') else 'ART', r['class'])
        tot[k] = tot.get(k, 0) + 1
    for it in bl:
        k = ('BLOCKERS-' + ('CONFIRMED-LIVE' if is_live(it) else 'UNRESOLVED'),
             {0: 'ERROR-FOUND-or-S1', 1: 'MISSING-PREMISE', 2: 'S2'}[sev(it)])
        tot[k] = tot.get(k, 0) + 1
    wcsv('totals.csv', ['manuscript', 'readiness_class', 'rows'], [[a, b, tot[(a, b)]] for a, b in sorted(tot)])
    return successor_outputs(root, out, rows, items, n78, n78_best, classify, ods, wcsv)


def successor_outputs(root, out, rows, items, n78, n78_best, classify, ods, wcsv):
    """PREREG_SUCCESSOR S6. Returns 0, or 1 if a class difference cannot be attributed (or --no-n78 differs)."""
    r3 = {d['row_id']: d['readiness_class'] for _, d in csv_rows(root, R3_MATRIX)}
    fail = 0
    if set(r3) != set(r['row_id'] for r in rows):
        print('SUCCESSOR: row set differs from r3')
        fail += 1
    wcsv('items_n78.csv', ['source', 'item', 'source_record_line', 'target_file', 'locator', 'item_persistence',
                           'raw_faithfulness', 'tier', 'persistence_verdict', 'prior_item', 'prior_override',
                           'note', 'open_ods', 'non_open_or_unregistered_ods', 'rows'] +
         (['source_blocker_field'] + A2_COLS if A2 else []), n78)
    reg_rows = []
    for r in rows:
        reg_rows.append([r['row_id'], r3.get(r['row_id'], '(absent)'), r['class'],
                         'IDENTICAL' if r3.get(r['row_id']) == r['class'] else 'DIFFERENT'])
    wcsv('class_vs_r3.csv', ['row_id', 'class_r3', 'class_this_run', 'comparison'], reg_rows)

    def effects(r):
        e = [('new', it) for it in r['items'] if it['src'] in ('N7', 'N8')]
        e += [('override', it) for it in r['items'] if it.get('n78_by')]
        return e

    def cls_without(r, eff):
        saved = list(r['items'])
        restore = []
        for kind, it in eff:
            if kind == 'new':
                r['items'] = [x for x in r['items'] if x is not it]
            else:
                restore.append((it, it['persistence']))
                it['persistence'] = it['persistence_r3']
        c = classify(r, 'a4')[0]
        r['items'] = saved
        for it, p in restore:
            it['persistence'] = p
        return c
    cc = []
    for r in rows:
        eff = effects(r)
        if r3.get(r['row_id']) == r['class']:
            continue
        if not eff:
            print('%sSUCCESSOR: unattributed class change on %s' % (CTRL_TAG, r['row_id']))
            fail += 0 if CONTROL_COPY else 1
        loo = ['%s:%s' % (it['item'] if k == 'new' else '%s(override by %s)' % (it['item'], it['n78_by']),
                          cls_without(r, [(k, it)])) for k, it in eff]
        cc.append([r['row_id'], r3.get(r['row_id']), r['class'],
                   ';'.join('%s[%s%s]@%s' % (it['item'], it.get('raw', it['verdict']),
                                            '' if k == 'new' else ',%s->%s by %s' % (it['persistence_r3'],
                                                                                      it['persistence'], it['n78_by']),
                                            it['persistence']) for k, it in eff),
                   cls_without(r, eff), ' | '.join(loo), r['blocker']])
    wcsv('class_changes.csv', ['row_id', 'class_r3', 'class_successor', 'attributing_items',
                               'class_with_all_n78_effects_removed', 'leave_one_out_class', 'blocker_now'], cc)
    for c in cc:
        if c[4] != c[1]:
            print('%sSUCCESSOR: removing all N7/N8 effects on %s does not restore r3' % (CTRL_TAG, c[0]))
            fail += 0 if CONTROL_COPY else 1
    if not N78:
        nd = sum(1 for x in reg_rows if x[3] != 'IDENTICAL')
        print('regression (--no-n78): %d of %d rows identical to r3, %d different' % (len(reg_rows) - nd, len(reg_rows), nd))
        return 0 if nd == 0 and not fail else 1

    # S6 od_dependency (COUNTERFACTUAL): remove exactly one OD everywhere, everything else fixed
    def cls_minus(r, od):
        sv = (r['sec_ods'], r['id_ods'], r['label_ods'])
        r['sec_ods'] = [o for o in r['sec_ods'] if o != od]
        r['id_ods'] = [o for o in r['id_ods'] if o != od]
        r['label_ods'] = [o for o in r['label_ods'] if o != od]
        saved = [(it, it['ods']) for it in r['items']]
        for it in r['items']:
            it['ods'] = [o for o in it['ods'] if o != od]
        c = classify(r, 'a4')[0]
        r['sec_ods'], r['id_ods'], r['label_ods'] = sv
        for it, o in saved:
            it['ods'] = o
        return c
    odd = []
    for od in OD_RANGE:
        st = ods[od].get('status', '?') if od in ods else 'NOT-IN-SNAPSHOT-REGISTER'
        blocked = [r for r in rows if r['class'] == 'BLOCKED-BY-OWNER-DECISION' and ('OD:' + od) in r['blocker'].split(';')]
        cf = [(r['row_id'], cls_minus(r, od)) for r in blocked]
        sole = [rid for rid, c in cf if c in ('READY-WITH-DISCLOSED-LIMITATION', 'READY-AS-LABELLED')]
        dist = {}
        for _, c in cf:
            dist[c] = dist.get(c, 0) + 1
        named = sorted(set(it['item'] for it in items if 'UNREGISTERED:' + od in it.get('closed_ods', [])))
        odd.append(['COUNTERFACTUAL', od, st, len(blocked), len(sole), ';'.join(sole) or 'none',
                    ';'.join('%s=%d' % kv for kv in sorted(dist.items())) or 'none', ';'.join(named) or 'none',
                    'not a resolution; OD stays as the register records it'])
    wcsv('od_dependency.csv', ['label', 'od', 'register_status', 'rows_blocked_by_od', 'rows_only_blocker_this_od',
                               'rows_only_blocker_this_od_ids', 'counterfactual_class_of_blocked_rows',
                               'n78_items_naming_unregistered_od', 'note'], odd)
    with open(os.path.join(out, 'n78_sources.csv'), 'w') as fh:
        fh.write('source,task,file,final_record\n')
        for sid, tk, f, _ in N78_SRC:
            fh.write('%s,%s,%s,%s\n' % (sid, tk, f, n78_best.get(sid, '')))
    return 1 if fail else 0


def main():
    global N78, CONTROL_COPY, CTRL_TAG, A2
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', default='.')
    ap.add_argument('--out')
    ap.add_argument('--hash')
    ap.add_argument('--no-n78', action='store_true')
    ap.add_argument('--control-copy', action='store_true')
    ap.add_argument('--a2-off', action='store_true')
    a = ap.parse_args()
    if a.a2_off:
        A2 = False
    if a.control_copy:
        CONTROL_COPY, CTRL_TAG = True, '[control copy, not counted] '
    if a.no_n78:
        N78 = False
    if a.hash:
        write_hashes(a.root, a.hash)
        return 0
    try:
        return run(a.root, a.out)
    except Structural as e:
        print('STRUCTURAL: %s' % e)
        return 3


if __name__ == '__main__':
    sys.exit(main())
