#!/usr/bin/env python3
"""Checker for the standalone Section 9 draft (task t1218-fb2b1d). Rules S1-S12 of
research/track-d/D2-section9-t1218-fb2b1d/PREREG.md section 5, plus the r1 additions S8b and S13-S18
(disclosed post-PREREG in REPORT.md section 7), and the r2 additions S7b, S8c, S9b, S16b and S19-S22
(REPORT.md section 7, item 15). Standard library only.

  python3 -I sim/lab/d2_report/section9-t1218-fb2b1d/check_section9.py [--draft PATH] [--log PATH]
Exit 0 iff no rule fails.
"""
import argparse, csv, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
DATA = os.path.join(ROOT, 'data', 'lab', 'd2_report', 'section9-t1218-fb2b1d')
DRAFT = os.path.join(ROOT, 'research', 'track-d', 'D2-section9-t1218-fb2b1d', 'SECTION9_DRAFT.md')
LABELS = {'ESTABLISHED', 'MODEL_ASSUMPTION', 'DERIVATION', 'CONDITIONAL_CONSTRUCTION',
          'NUMERICAL_OBSERVATION', 'HYPOTHESIS', 'OPEN_QUESTION'}
STATUSES = ['UNREVIEWED · CONTESTED', 'UNREVIEWED', 'REVIEWED-SAME-PROVIDER · CONTESTED',
            'REVIEWED-SAME-PROVIDER', 'REVIEWED-CROSS-PROVIDER · CONTESTED',
            'REVIEWED-CROSS-PROVIDER', 'RETRACTED']
RANK = {'UNREVIEWED · CONTESTED': 0, 'UNREVIEWED': 1, 'REVIEWED-SAME-PROVIDER · CONTESTED': 2,
        'REVIEWED-SAME-PROVIDER': 2, 'REVIEWED-CROSS-PROVIDER · CONTESTED': 3, 'REVIEWED-CROSS-PROVIDER': 3}
HEADINGS = ['### 9.1 ', '### 9.2 ', '### 9.3 ', '### 9.4 ', '### 9.5 ', '### 9.6 ', '### 9.7 ', '### 9.8 ', '### 9.9 ']
ALLOWED_ID = re.compile(r'\b(?:OD-\d{3}|N\d|K\d[ab]?|X\d|T\d|S\d+|D\d r\d+|r\d+|t\d{4}-[0-9a-f]{6}|[A-Z][A-Z0-9]*-\d+)\b|§[\d.]+')
LABEL_RE = re.compile(r'\*\*\[([A-Z_]+)\]\*\*')


def load(name):
    out = {}
    with open(os.path.join(DATA, name), encoding='utf-8') as fh:
        for row in csv.reader(fh):
            out[(row[0], row[1])] = row[2] if len(row) > 2 else ''
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--draft', default=DRAFT)
    ap.add_argument('--log', default=None)
    a = ap.parse_args()
    R = load('register_status_tally.csv')
    V = load('review_records_tally.csv')
    I = load('header_interpretation.csv')  # r1 addition
    with open(os.path.join(DATA, 'header_consistency.csv'), encoding='utf-8') as fh:
        H = list(csv.reader(fh))[1:]
    with open(a.draft, encoding='utf-8') as fh:
        text = fh.read()
    lines = text.split('\n')
    fails, notes = [], []

    def fail(rule, ln, msg):
        fails.append('%s line %d: %s' % (rule, ln, msg))

    # S12 headings
    for h in HEADINGS:
        if not any(l.startswith(h) for l in lines):
            fail('S12', 0, 'missing heading %r' % h)
    # S10 header hashes
    for field, val in [('register_sha256', R.get(('meta', 'register_sha256'))),
                       ('status_rule_sha256', R.get(('rule', 'status_rule_sha256'))),
                       ('review_records_aggregate_sha256', V.get(('meta', 'review_records_aggregate_sha256')))]:
        m = re.search(field + r': `([0-9a-f]{64})`', text)
        if not m or m.group(1) != val:
            fail('S10', 0, '%s missing or differs from tally' % field)
    start = next((i for i, l in enumerate(lines) if l.startswith('### 9.1 ')), len(lines))
    fams = sorted(k for (kind, k) in R if kind == 'family_total')
    ods = {k: v for (kind, k), v in R.items() if kind == 'owner_decision'}
    table, t94, t95, t97, t97l = None, {}, {}, [], []
    n_units = 0
    conv_seen = set()
    post_seen = set()
    prov_tags = []
    provs = sorted({x for (kind, k) in V if kind == 'pair_verdict' for x in k.split('|')[0].split('>')})
    for i in range(start, len(lines)):
        ln, l = i + 1, lines[i]
        if l.startswith('### '):
            table = l[4:7]
            continue
        is_bullet = l.startswith('- ')
        is_row = l.startswith('|') and not re.match(r'^\|\s*Label\s*\|', l) and not re.match(r'^\|[-| ]+\|$', l)
        if not (is_bullet or is_row):
            if l.strip() and not l.startswith('|'):
                fail('S1', ln, 'text outside a statement unit')
            continue
        n_units += 1
        labs = LABEL_RE.findall(l)
        if len(labs) != 1:
            fail('S1', ln, 'expected exactly one label, found %d' % len(labs))
        elif labs[0] not in LABELS:
            fail('S1', ln, 'label %r not allowed' % labs[0])
        if is_bullet and not l.startswith('- **['):
            fail('S1', ln, 'bullet does not open with its label')
        if '[src:' not in l:
            fail('S2', ln, 'no [src: ...] citation')
        # S3 number binding
        for m in re.finditer(r'\[\[([RVHI]):([^:\]]+):(.+?)=([^\]]+)\]\]', l):
            src = {'R': R, 'V': V, 'I': I}.get(m.group(1))
            got = src.get((m.group(2), m.group(3))) if src is not None else None
            if got is None or got != m.group(4):
                fail('S3', ln, 'bound number %s does not match tally (%r)' % (m.group(0), got))
        strip = re.sub(r'`[^`]*`', ' ', l)
        strip = re.sub(r'\[\[[^\]]*\]\]', ' ', strip)
        strip = re.sub(r'\[src:[^\]]*\]', ' ', strip)
        strip = re.sub(r'\[(?:fam|rec|conv|post|providers):[^\]]*\]', ' ', strip)
        strip = ALLOWED_ID.sub(' ', strip)
        if is_bullet and re.search(r'\d', strip):
            fail('S3', ln, 'bare digit outside a bound context: %r' % re.findall(r'\S*\d\S*', strip)[:3])
        # ---- r1 additions S13-S18 (disclosed post-PREREG; REPORT.md section 7, item 7) ----
        # S13: digits inside [src: ...] may only be identifiers, family names, paths in backticks,
        # TR line locators (TR:n) or csv row keys; no free counts.
        for m in re.finditer(r'\[src:([^\]]*)\]', l):
            sc = re.sub(r'`[^`]*`', ' ', m.group(1))
            sc = re.sub(r'\bTR:\d+\b', ' ', sc)
            sc = re.sub(r'#\S+', ' ', sc)
            sc = re.sub(r'\bPN-[A-Z0-9-]+\b', ' ', sc)
            sc = re.sub(r'\b[a-z][a-z0-9]*(?:_[a-z0-9]+)+\b', ' ', sc)   # snake_case csv keys
            sc = re.sub(r'\b(?:%s)\b' % '|'.join(re.escape(f) for f in fams), ' ', sc)
            sc = re.sub(r'\bD[123]\b', ' ', sc)                            # task-track labels
            sc = ALLOWED_ID.sub(' ', sc)
            if re.search(r'\d', sc):
                fail('S13', ln, 'free digit inside a src citation: %r' % re.findall(r'\S*\d\S*', sc)[:3])
        # S14: a backticked bare line range must be the tally's entry-table or status-rule range.
        for m in re.finditer(r'`(\d+-\d+)`', l):
            if m.group(1) not in (R.get(('meta', 'entry_table_lines')), R.get(('rule', 'status_rule_lines'))):
                fail('S14', ln, 'line range %s is not a tally range' % m.group(1))
        # S15: conv tags must equal header_interpretation.csv.
        for m in re.finditer(r'\[conv: ([^;\]]+); editorial=([^;\]]+); reading=([A-Z0-9-]+)\]', l):
            row = I.get(('conv', m.group(1)))
            if row is None:
                fail('S15', ln, 'no conv row for %s' % m.group(1))
                continue
            f_ = row.split('|')
            if (f_[1], f_[5]) != (m.group(2), m.group(3)):
                fail('S15', ln, 'conv tag %s disagrees with tally %r' % (m.group(1), (f_[1], f_[5])))
            conv_seen.add(m.group(1))
        # S16: a REVIEWED-* token in prose may not exceed the highest status present in any family
        # named on the same line (family names not followed by an entry number).
        if is_bullet:
            pr = re.sub(r'\[(?:fam|rec|conv|src):[^\]]*\]', ' ', l)
            toks = re.findall(r'(?<![A-Z])REVIEWED-(SAME|CROSS)-PROVIDER', pr)
            if toks:
                prank = max(2 if t == 'SAME' else 3 for t in toks)
                for f in fams:
                    if re.search(r'(?<![A-Za-z0-9-])%s(?![A-Za-z0-9]|-\d)' % re.escape(f), pr):
                        present = [s for s in STATUSES if int(R[('family_status', '%s|%s' % (f, s))]) > 0]
                        mx = max((RANK[s] for s in present if s in RANK), default=-1)
                        if prank > mx:
                            fail('S16', ln, 'prose names %s with a status above its highest present' % f)
        # S17: provider names may not appear in the prose of a line carrying a rec tag (the tag is
        # the only provider statement for that record).
        if '[rec:' in l:
            pr = re.sub(r'\[(?:rec|src):[^\]]*\]', ' ', l).lower()
            if re.search(r'\b(claude|codex|antigravity)\b', pr):
                fail('S17', ln, 'provider named in prose next to a rec tag')
        # ---- r2 additions (disclosed post-PREREG; REPORT.md section 7, item 15) ----
        prose = re.sub(r'\[(?:fam|rec|conv|src|post|providers):[^\]]*\]', ' ', l)
        lowp = prose.lower()
        low = l.lower()
        # S16b: whole-family quantifier plus a REVIEWED-* token: every entry of each named family must
        # have exactly that status.
        if is_bullet and re.search(r'\b(?:every|each|all)\s+(?:\w+\s+){0,2}entr(?:y|ies)\b|\bas a whole\b|\bwhole famil|\bentire(?:ly)?\b|\bthroughout\b', lowp):
            toks = re.findall(r'(?<![A-Z])(REVIEWED-(?:SAME|CROSS)-PROVIDER)', prose)
            for f in fams:
                if toks and re.search(r'(?<![A-Za-z0-9-])%s(?![A-Za-z0-9]|-\d)' % re.escape(f), prose):
                    present = [s_ for s_ in STATUSES if int(R[('family_status', '%s|%s' % (f, s_))]) > 0]
                    if any(present != [t] for t in toks):
                        fail('S16b', ln, 'whole-family REVIEWED wording for %s; family has %r' % (f, present))
        # S9b: daily-report lines may not describe promotion or a review level.
        if 'daily report' in low and re.search(r'promot|same-provider level|cross-provider level|reviewed level|raise|upgrad|toward (?:a|the|its) status', low):
            fail('S9', ln, 'daily-report line describes a promotion or review level (S9b)')
        # S8c: no recommendation, adoption or acceptance wording on a line naming an open OD.
        for od in set(re.findall(r'OD-\d{3}', l)):
            if ods.get(od) == 'open' and re.search(r'\b(?:recommend\w*|should|propos\w*|accepted|adopted|suggest\w*|ought|endorse\w*)\b', low):
                fail('S8', ln, '%s is open but the line recommends or reports an outcome (S8c)' % od)
        # S7b: no refereeing or external-review wording applied to lab review.
        r7 = re.sub(r'not refereed|not an? external review|not external review', ' ', low)
        if re.search(r'referee|external(?:ly)? review|journal review', r7):
            fail('S7', ln, 'refereeing or external-review wording applied to lab review (S7b)')
        # S19: providers are stated only by the [providers: ...] tag, which must equal the provider set
        # of the pair_verdict rows; that line may name no provider or backticked token in prose.
        for m in re.finditer(r'\[providers: ([^\]]*)\]', l):
            prov_tags.append(ln)
            if sorted(x.strip() for x in m.group(1).split(',')) != provs:
                fail('S19', ln, 'providers tag differs from tally %r' % provs)
            pr = re.sub(r'\[(?:providers|src):[^\]]*\]', ' ', l)
            if '`' in pr or re.search(r'\b(claude|codex|antigravity|gemini|gpt\S*|openai|anthropic|google)\b', pr.lower()):
                fail('S19', ln, 'provider named in prose next to the providers tag')
        # S20: labels of bound numbers and of tables; ESTABLISHED is not used in this section (no
        # external literature is cited, so no statement can carry the exact citation it requires).
        if labs and labs[0] == 'ESTABLISHED':
            fail('S20', ln, 'ESTABLISHED used without an external citation')
        if (is_row or '[[' in l) and labs and labs[0] not in ('NUMERICAL_OBSERVATION', 'DERIVATION'):
            fail('S20', ln, 'bound numbers or table row under label %r' % labs[0])
        # S21: a section, family or artifact does not inherit review from cited entries or records.
        r21 = re.sub(r'not thereby reviewed', ' ', lowp)
        if re.search(r'thereby reviewed|inherits? (?:the |its )?(?:review|status)|counts? as reviewed', r21):
            fail('S21', ln, 'review status transferred to a section, family or artifact')
        # S22: post tags must equal header_interpretation.csv post_review_n rows.
        for m in re.finditer(r'\[post: ([^;\]]+); later=(\d+)\]', l):
            got = I.get(('post_review_n', m.group(1)))
            if got != m.group(2):
                fail('S22', ln, 'post tag %s later=%s differs from tally (%r)' % (m.group(1), m.group(2), got))
            post_seen.add(m.group(1))
        # S5 fam tags
        for m in re.finditer(r'\[fam: ([A-Z0-9]+); (all|max): ([^\]]+)\]', l):
            f, mode, st = m.groups()
            if f not in fams or st not in STATUSES:
                fail('S5', ln, 'unknown family/status in %s' % m.group(0))
                continue
            present = [s for s in STATUSES if int(R[('family_status', '%s|%s' % (f, s))]) > 0]
            if mode == 'all' and present != [st]:
                fail('S5', ln, '%s: family has %r' % (m.group(0), present))
            if mode == 'max':
                mx = max((RANK[s] for s in present if s in RANK), default=-1)
                if RANK.get(st) != mx:
                    fail('S5', ln, '%s: highest rank present is %d' % (m.group(0), mx))
        # S6 rec tags
        for m in re.finditer(r'\[rec: ([^;\]]+); author=([a-z]+); reviewer=([a-z]+); independence=([a-z-]+); verdict=([a-z]+)\]', l):
            rec = V.get(('record', m.group(1)))
            if rec is None:
                fail('S6', ln, 'no such record %s' % m.group(1))
                continue
            fld = rec.split('|')
            if (fld[3], fld[4], fld[5], fld[6]) != m.groups()[1:]:
                fail('S6', ln, 'rec tag %s disagrees with tally %r' % (m.group(1), fld[3:7]))
        # S7 peer review
        low = l.lower()
        rest = low
        for ok in ('not peer review', 'not peer-reviewed', 'never called peer review'):
            rest = rest.replace(ok, ' ')
        if re.search(r'peer[- ]?review', rest):
            fail('S7', ln, 'peer review applied to lab review')
        # S8 owner decisions
        for od in set(re.findall(r'OD-\d{3}', l)):
            if ods.get(od) == 'open':
                if not re.search(r'\bopen\b', low):
                    fail('S8', ln, '%s is open but the line does not say so' % od)
                r2 = re.sub(r'unresolved|not resolved|not decided', ' ', low)
                if re.search(r'\b(resolved|decided|approved|answered)\b', r2):
                    fail('S8', ln, '%s is open but the line describes a resolution' % od)
                # r1 addition (S8b): further resolution wording
                if re.search(r'\b(settled|closed|determined|in name only|no longer open)\b', r2):
                    fail('S8', ln, '%s is open but the line describes a resolution (S8b)' % od)
        # S9 daily reports
        if 'daily report' in low:
            if 'counts toward no status' not in low or 'REVIEWED-' in l:
                fail('S9', ln, 'daily-report review not marked as counting toward no status')
        # S4 / S11 tables
        if is_row:
            c = [x.strip() for x in l.strip().strip('|').split('|')]
            if table == '9.4':
                t94[c[1]] = c[2:2 + len(STATUSES) + 1]
            elif table == '9.5':
                t95[c[1].strip('`')] = c[2:4]
            elif table == '9.7':
                t97.append((c[1].strip('`'), c[3], c[4]))
                t97l.append((c[1].strip('`'), c[2], c[3]))
            else:
                fail('S4', ln, 'table row outside 9.4/9.5/9.7')
    # S4 table 9.4
    exp94 = {f: [R[('family_status', '%s|%s' % (f, s))] for s in STATUSES] + [R[('family_total', f)]] for f in fams}
    exp94['ALL'] = [R[('status_total', s)] for s in STATUSES] + [R[('meta', 'rows_parsed')]]
    if t94 != exp94:
        diff = sorted(k for k in set(t94) | set(exp94) if t94.get(k) != exp94.get(k))
        fail('S4', 0, '§9.4 table differs from tally for %r' % diff)
    # S5 table never above register: covered by exact equality above.
    pv = {k: v for (kind, k), v in V.items() if kind == 'pair_verdict'}
    pairs = sorted({k.split('|')[0] for k in pv})
    vs = sorted({k.split('|')[1] for k in pv})
    exp95 = {p: [pv['%s|%s' % (p, x)] for x in vs] for p in pairs}
    if t95 != exp95:
        fail('S4', 0, '§9.5 table differs from tally for %r' % sorted(k for k in set(t95) | set(exp95) if t95.get(k) != exp95.get(k)))
    exp97 = [(h[0], h[2], h[3]) for h in H]
    if t97 != exp97:
        fail('S11', 0, '§9.7 table differs from header_consistency.csv')
    mism = [h for h in H if h[3] == 'MISMATCH']
    if sum(1 for r in t97 if r[2] == 'MISMATCH') != len(mism):
        fail('S11', 0, 'MISMATCH count differs')
    # S18 (r1 addition): §9.7 task-label column equals header_consistency.csv, and every K1
    # MISMATCH unit carries a conv tag somewhere in the draft.
    exp97l = [(h[0], h[1] or '—', h[2]) for h in H]
    if t97l != exp97l:
        fail('S18', 0, '§9.7 task-label column differs from header_consistency.csv')
    for h in mism:
        if h[2] == 'K1' and h[0] not in conv_seen:
            fail('S18', 0, 'K1 MISMATCH unit %s has no conv tag' % h[0])
    # S19/S22 global (r2)
    if len(prov_tags) != 1:
        fail('S19', 0, 'expected exactly one [providers: ...] tag, found %d' % len(prov_tags))
    for h in mism:
        if h[2] == 'K1' and h[0] not in post_seen:
            fail('S22', 0, 'K1 MISMATCH unit %s has no post tag' % h[0])
    out = ['check_section9: draft=%s' % os.path.relpath(a.draft, ROOT) if a.draft.startswith(ROOT) else 'check_section9: draft=<mutated copy>',
           'statement units checked: %d' % n_units]
    out += ['FAIL ' + f for f in fails]
    out.append('RESULT: %s (%d failures)' % ('PASS' if not fails else 'FAIL', len(fails)))
    s = '\n'.join(out) + '\n'
    sys.stdout.write(s)
    if a.log:
        with open(a.log, 'w', encoding='utf-8') as fh:
            fh.write(s)
    return 0 if not fails else 1


if __name__ == '__main__':
    sys.exit(main())
