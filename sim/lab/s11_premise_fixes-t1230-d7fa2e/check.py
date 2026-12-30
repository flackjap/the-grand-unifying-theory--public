#!/usr/bin/env python3
"""Deterministic checker K1-K9 (PREREG P7 plus PREREG_ADDENDUM_R1/R2), task t1230-d7fa2e, revision r2.
Usage: python3 -I check.py <repo_root> <verdicts.csv> <proposals.csv> <input_hashes.txt> <out_checks.csv>
Exit 0 iff every check passes. Reads the audit units file only in columns unit_id, start_line, unit_text_sha256.
Missing, duplicate or malformed records are failures (fail-closed)."""
import csv, hashlib, json, os, re, sys

root, vpath, ppath, hpath, outp = sys.argv[1:6]
HERE = os.path.dirname(os.path.abspath(__file__))
SPEC = json.load(open(os.path.join(HERE, 'spec.json'), encoding='utf-8'))
TRP = 'publication/2026-12/TECHNICAL_REPORT.md'
REGP = 'publication/2026-12/CLAIMS_REGISTER.md'
AUDP = 'data/lab/d2_s11_xverify-t1224-9232a3/units.csv'
FIXED_PINS = [TRP, REGP, AUDP, 'data/lab/known_defects_annex-t1230-774401/items.csv',
              'research/track-d/known-defects-annex-t1230-774401/ANNEX.md',
              'data/lab/readiness_matrix_successor-t1230-5670ee/blockers.csv']
EXPECTED_UNITS = {'N5-U019', 'N5-U020', 'N5-U031', 'N5-U032', 'N5-U035', 'N5-U044', 'N5-U047', 'N5-U048', 'N5-U051'}
CONNECTIVES = ['the register records', 'as recorded:', 'only', 'and', '; ', ', ', ' (', ')', '—', ' ']
NEG = {'not', 'no', 'nor', 'neither', 'never', 'none', 'nothing', 'without', 'cannot', 'only'}
CLAUSE_DELIM = re.compile(r'[.;:](?=\s)|, |\(|\)|\|')


def sha_bytes(p):
    return hashlib.sha256(open(os.path.join(root, p), 'rb').read()).hexdigest()


def sha_s(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()


def lines(p):
    return open(os.path.join(root, p), encoding='utf-8').read().split('\n')


def norm(s):
    s = s.lower()
    for a, b in (('\\lvert', '|'), ('\\rvert', '|'), ('`', ''), ('**', ''), ('$', ''), ('\\,', '')):
        s = s.replace(a, b)
    s = re.sub(r'\s+', ' ', s)
    return s.strip(' .,;:')


def neg_tokens(s):
    return sorted(t for t in (x.strip('*`$().,;:"\'') for x in s.lower().split()) if t in NEG)


def polarity_ok(q, src):
    """K8: the qualifier sits on word boundaries of its (normalised) source, every negation/restrictor token of
    every source clause it overlaps lies inside the qualifier, and the declared polarity equals the qualifier's."""
    ns, nq = norm(src), norm(q['text'])
    i = ns.find(nq)
    if i < 0 or not nq:
        return False, 'not-found'
    j = i + len(nq)
    if (i > 0 and ns[i - 1].isalnum()) or (j < len(ns) and ns[j].isalnum()):
        return False, 'not-word-bounded'
    cuts = [0] + [m.start() for m in CLAUSE_DELIM.finditer(ns)] + [len(ns)]
    for a, b in zip(cuts, cuts[1:]):
        if b <= i or a >= j:
            continue
        lost = [t for t in neg_tokens(ns[a:b]) if neg_tokens(ns[a:b]).count(t) > neg_tokens(ns[max(a, i):min(b, j)]).count(t)]
        if lost:
            return False, 'negation-dropped:' + ','.join(sorted(set(lost)))
    if neg_tokens(q['text']) != sorted(q.get('neg', ['<undeclared>'])):
        return False, f"polarity-declared={q.get('neg')} actual={neg_tokens(q['text'])}"
    return True, ''


TR, REG = lines(TRP), lines(REGP)
audit = {}
with open(os.path.join(root, AUDP), encoding='utf-8', newline='') as f:
    for r in csv.DictReader(f):
        audit['N5-' + r['unit_id']] = (int(r['start_line']), r['unit_text_sha256'])

rows = []


def rec(u, k, ok, d=''):
    rows.append([u, k, 'PASS' if ok else 'FAIL', d])


def tags(text):
    return set(re.findall(r'\[reg: ([A-Z0-9]+-\d+);', text))


def owners(text):
    """IDs tagged on the unit, plus IDs named in its prose before the first tag (ADDENDUM_R1 A2)."""
    prose = text.split('[reg:', 1)[0]
    return tags(text) | set(re.findall(r'\b[A-Z][A-Z0-9]*-\d+\b', prose))


def min_block_alignment(old, new):
    """Align old as a subsequence of new, minimising the number of inserted runs (after peeling the
    common prefix and suffix). Returns the inserted blocks in order, or None if old is not a subsequence."""
    p = 0
    while p < len(old) and p < len(new) and old[p] == new[p]:
        p += 1
    s = 0
    while s < len(old) - p and s < len(new) - p and old[-1 - s] == new[-1 - s]:
        s += 1
    o, w = old[p:len(old) - s], new[p:len(new) - s]
    n, m = len(o), len(w)
    if n == 0:
        return [(p, w)] if w else []
    INF = 10 ** 9
    # D0[i][j]: min blocks with old[:i] placed in new[:j], new[j-1] matched (or i=j=0); D1: new[j-1] inserted
    D0 = [[INF] * (m + 1) for _ in range(n + 1)]
    D1 = [[INF] * (m + 1) for _ in range(n + 1)]
    D0[0][0] = 0
    for i in range(n + 1):
        for j in range(1, m + 1):
            if i > 0 and o[i - 1] == w[j - 1]:
                D0[i][j] = min(D0[i - 1][j - 1], D1[i - 1][j - 1])
            D1[i][j] = min(D1[i][j - 1], D0[i][j - 1] + 1)
    if min(D0[n][m], D1[n][m]) >= INF:
        return None
    i, j = n, m
    st = 0 if D0[n][m] <= D1[n][m] else 1
    ins = [False] * m
    while j > 0:
        if st == 0:
            st = 0 if D0[i - 1][j - 1] <= D1[i - 1][j - 1] else 1
            i, j = i - 1, j - 1
        else:
            ins[j - 1] = True
            st = 1 if D1[i][j - 1] <= D0[i][j - 1] + 1 else 0
            j -= 1
    if i != 0:
        return None
    blocks, cur, st = [], '', 0
    for k in range(m):
        if ins[k]:
            if not cur:
                st = k + p
            cur += w[k]
        elif cur:
            blocks.append((st, cur))
            cur = ''
    if cur:
        blocks.append((st, cur))
    return blocks


def shifts(new, st, b):
    """All equivalent placements of an inserted block b at new[st:st+len(b)] (r1: alignment-tie invariance)."""
    out, s0, t0 = [b], st, b
    while s0 > 0 and new[s0 - 1] == t0[-1]:
        t0 = new[s0 - 1] + t0[:-1]; s0 -= 1; out.append(t0)
    s0, t0 = st, b
    while s0 + len(t0) < len(new) and new[s0 + len(t0)] == t0[0]:
        t0 = t0[1:] + new[s0 + len(t0)]; s0 += 1; out.append(t0)
    return out


def leftover_ok(rest):
    while rest:
        for c in CONNECTIVES:
            if rest.startswith(c):
                rest = rest[len(c):]
                break
        else:
            return False, rest
    return True, ''


# K7 verdict rows (read first: the primary files define part of the expected pin set)
with open(vpath, encoding='utf-8', newline='') as f:
    V = list(csv.DictReader(f))
seen = set()
prim_files = set()
for v in V:
    u = v.get('unit_id', '')
    ok = u not in seen and u in EXPECTED_UNITS and u in audit and v.get('verdict') in (
        'MISSING-PREMISE-CONFIRMED', 'MISSING-PREMISE-DISPUTED', 'SEVERITY-DISPUTED', 'NOT-DETERMINED')
    seen.add(u)
    rec(u, 'K7:one-verdict', ok, v.get('verdict'))
    line = int(v['tr_line'])
    al, ah = audit.get(u, (None, None))
    k1 = line == al and line <= len(TR) and sha_s(TR[line - 1]) == ah
    rec(u, 'K1:unit-live', k1, f'line={line}')
    live = TR[line - 1] if line <= len(TR) else ''
    rl = [int(x) for x in v['register_lines'].split(';') if x]
    gl = int(v['governing_quote_line'])
    rec(u, 'K7:governing-quote', bool(rl) and gl in rl and bool(v['governing_quote']) and v['governing_quote'] in REG[gl - 1], f'reg:{gl}')
    rec(u, 'K7:governing-owned', bool(owners(live) & set(re.findall(r'[A-Z0-9]+-\d+', REG[gl - 1]))), '')
    locs = [x for x in v['primary_locators'].split(';') if x]
    loclines = []
    for loc in locs:
        p, n = loc.rsplit(':', 1)
        prim_files.add(p)
        n = int(re.match(r'\d+', n).group())
        loclines.append(lines(p)[n - 1] if os.path.exists(os.path.join(root, p)) else None)
    quotes = [q for q in v['primary_quotes'].split(' || ') if q]
    rec(u, 'K7:primary-quote', bool(locs) and bool(quotes) and None not in loclines
        and all(any(q in L for L in loclines) for q in quotes), f'{len(quotes)} quotes / {len(locs)} locators')
    if v['verdict'] in ('MISSING-PREMISE-CONFIRMED', 'SEVERITY-DISPUTED'):
        rec(u, 'K7:omitted-stated', bool(v['omitted_qualifications'].strip()), '')
    if v['verdict'] == 'MISSING-PREMISE-DISPUTED':
        ap = v.get('already_present', '')
        rec(u, 'K7:already-present', bool(ap) and norm(ap) in norm(live), ap)
need = {v['unit_id'] for v in V if v['verdict'] in ('MISSING-PREMISE-CONFIRMED', 'SEVERITY-DISPUTED')}
rec('ALL', 'K7:nine-units', seen == EXPECTED_UNITS and len(V) == 9, str(len(V)))

# K6 input hashes: the complete expected pin set, each path exactly one START and one END line
expected = set(FIXED_PINS) | prim_files
hs, dup, bad = {}, [], []
for ln in open(hpath, encoding='utf-8'):
    p = ln.split()
    if not p:
        continue
    if len(p) != 3 or p[0] not in ('START', 'END'):
        bad.append(ln.strip()[:40])
        continue
    if p[0] in hs.setdefault(p[2], {}):
        dup.append(p[2])
    hs[p[2]][p[0]] = p[1]
rec('ALL', 'K6:manifest-complete', set(hs) == expected and not dup and not bad,
    f'missing={sorted(expected - set(hs))} extra={sorted(set(hs) - expected)} dup={dup} bad={len(bad)}')
for path in sorted(expected | set(hs)):
    st, en = hs.get(path, {}).get('START'), hs.get(path, {}).get('END')
    now = sha_bytes(path) if os.path.exists(os.path.join(root, path)) else 'MISSING'
    ok = st is not None and st == en == now
    rec('ALL', 'K6:' + path, ok, '' if ok else f'start={st} end={en} now={now}')

# proposals
with open(ppath, encoding='utf-8', newline='') as f:
    P = list(csv.DictReader(f))
pu = [p['unit_id'] for p in P]
rec('ALL', 'M5:one-proposal-per-confirmed', sorted(pu) == sorted(need) and len(set(pu)) == len(pu), ','.join(pu))
SPECU = {s['unit']: s for s in SPEC['units']}
for p in P:
    u, line, old, new = p['unit_id'], int(p['tr_line']), p['old_text'], p['new_text']
    al, ah = audit.get(u, (None, None))
    k1 = line == al and line <= len(TR) and old == TR[line - 1] and sha_s(old) == p['old_sha256'] == ah
    rec(u, 'K1:old-text', k1, f'line={line}')
    blocks = min_block_alignment(old, new)
    rec(u, 'K2:insertion-only', blocks is not None and len(blocks) > 0, f'blocks={None if blocks is None else len(blocks)}')
    quals = json.loads(p['qualifiers_json'])
    own_ids = owners(old)
    for qi, q in enumerate(quals):
        src = REG[q['src_line'] - 1]
        d4 = f"reg:{q['src_line']} {q['mode']}"
        if q['mode'] == 'verbatim':
            k4 = q['text'] in src
        else:
            k4 = q['mode'] == 'normalised' and norm(q['text']) in norm(src)
            # r2 (M2): record both strings — the raw source span (located case-insensitively when the
            # normalisation is case-only) and the inserted string, plus their common normal form
            at = src.lower().find(q['text'].lower())
            raw = src[at:at + len(q['text'])] if at >= 0 else '<span differs beyond case; see N-form>'
            d4 += f" | source={raw!r} | inserted={q['text']!r} | N={norm(q['text'])!r}"
        rec(u, f'K4:q{qi}', k4, d4)
        own = bool(own_ids & set(re.findall(r'[A-Z0-9]+-\d+', src)))
        if q['role'] == 'POSITIVE':
            m = re.match(r'\| ([A-Z0-9]+-\d+) \|', src)
            own = own and bool(m) and m.group(1) in own_ids and q['src_line'] < 740
        rec(u, f'K5:q{qi}', own and q['role'] in ('RESTRICTION', 'POSITIVE'), q['role'])
        k8, d8 = polarity_ok(q, src)
        rec(u, f'K8:q{qi}', k8, d8)
    # K9 position and span binding: new text = old text + the reviewed insertions of spec.json, at their anchors
    su = SPECU.get(u)
    k9, d9 = su is not None and old == TR[su['line'] - 1], ''
    if k9:
        exp, eq = old, []
        for ins in su['insertions']:
            if exp.count(ins['after']) != 1:
                k9, d9 = False, 'anchor-not-unique'
                break
            i = exp.index(ins['after']) + len(ins['after'])
            exp = exp[:i] + ins['block'] + exp[i:]
            eq += ins['qualifiers']
        if k9 and exp != new:
            k9, d9 = False, 'new-text-differs-from-reviewed-insertions'
        if k9 and json.dumps(eq, sort_keys=True, ensure_ascii=False) != json.dumps(quals, sort_keys=True, ensure_ascii=False):
            k9, d9 = False, 'qualifiers-differ-from-reviewed-spans'
    rec(u, 'K9:bound', k9, d9)
    # K3 coverage: every inserted block = qualifiers + connectives only, each qualifier used once
    k3, detail = blocks is not None, ''
    if blocks is not None:
        qtexts = [q['text'] for q in quals]
        used = [False] * len(qtexts)
        for st, b0 in blocks:
            best = None
            for b in shifts(new, st, b0):
                rest, u_ = b, list(used)
                for qi, qt in enumerate(qtexts):
                    if not u_[qi] and qt in rest:
                        rest = rest.replace(qt, '', 1)
                        u_[qi] = True
                ok, bad_ = leftover_ok(rest)
                if ok:
                    best = u_
                    break
            if best is None:
                k3, detail = False, f'uncovered:{b0!r}'
            else:
                used = best
        if not all(used):
            k3, detail = False, detail + ' unused-qualifier'
    rec(u, 'K3:covered', k3, detail)

ok_all = bool(rows) and all(r[2] == 'PASS' for r in rows)
with open(outp, 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, lineterminator='\n')
    w.writerow(['unit_id', 'check', 'result', 'detail'])
    w.writerows(rows)
    w.writerow(['ALL', 'OVERALL', 'PASS' if ok_all else 'FAIL', f'{sum(r[2] == "PASS" for r in rows)}/{len(rows)}'])
print('check:', 'PASS' if ok_all else 'FAIL', f'{sum(r[2] == "PASS" for r in rows)}/{len(rows)}')
sys.exit(0 if ok_all else 1)
