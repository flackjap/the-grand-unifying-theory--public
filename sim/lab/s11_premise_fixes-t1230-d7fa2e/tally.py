#!/usr/bin/env python3
"""Independent tally (shares no code or import with check.py), task t1230-d7fa2e, revision r2.
Re-derives K1 (live line and old text), K2-K5, K7, K8, K9 and K6 (per pin) with different algorithms
(difflib opcodes; regex clause scan; segment-splicing reconstruction of the reviewed insertion positions),
and derives each unit's verdict from the evidence by the ADDENDUM_R1 A4 rule instead of copying it.
It reads spec.json as data (the reviewed anchors), never check.py.
Usage: python3 -I tally.py <repo_root> <verdicts.csv> <proposals.csv> <input_hashes.txt> <out_tally.csv>
Output rows: per unit (unit_id, derived_verdict, has_proposal, k1live, k7, k1, k2, k3, k4, k5, k8, k9, nq),
COUNT rows, PIN rows (one per pinned path), and ALL k6manifest.
Exit 1 on any missing or duplicate record or failed re-derived check."""
import csv
import difflib
import hashlib
import json
import re
import sys
from pathlib import Path

base = Path(sys.argv[1])
spec_units = {}
for su in json.loads((Path(__file__).resolve().parent / 'spec.json').read_text(encoding='utf-8'))['units']:
    spec_units.setdefault(su['unit'], []).append(su)
report = (base / 'publication/2026-12/TECHNICAL_REPORT.md').read_text(encoding='utf-8').splitlines()
register = (base / 'publication/2026-12/CLAIMS_REGISTER.md').read_text(encoding='utf-8').splitlines()
audit = {}
for r in csv.reader((base / 'data/lab/d2_s11_xverify-t1224-9232a3/units.csv').open(encoding='utf-8', newline='')):
    if r[0] != 'unit_id':
        audit['N5-' + r[0]] = (int(r[3]), r[5], r[7])  # start_line, unit_text_sha256, severity
UNITS = sorted(['N5-U0' + x for x in ('19', '20', '31', '32', '35', '44', '47', '48', '51')])
PINS = {'publication/2026-12/TECHNICAL_REPORT.md', 'publication/2026-12/CLAIMS_REGISTER.md',
        'data/lab/d2_s11_xverify-t1224-9232a3/units.csv', 'data/lab/known_defects_annex-t1230-774401/items.csv',
        'research/track-d/known-defects-annex-t1230-774401/ANNEX.md',
        'data/lab/readiness_matrix_successor-t1230-5670ee/blockers.csv'}
VERDICTS = ('MISSING-PREMISE-CONFIRMED', 'MISSING-PREMISE-DISPUTED', 'SEVERITY-DISPUTED', 'NOT-DETERMINED')
GLUE = {';', ',', '(', ')', '—', ':', 'the', 'register', 'records', 'as', 'recorded', 'only', 'and'}
NEGW = ('not', 'no', 'nor', 'neither', 'never', 'none', 'nothing', 'without', 'cannot', 'only')
NEGRX = re.compile(r'(?<![\w-])(' + '|'.join(NEGW) + r')(?![\w-])')
IDRX = re.compile(r'[A-Z0-9]+-\d+')


def simplify(t):
    t = t.casefold()
    for x in ('`', '**', '$', '\\,'):
        t = t.replace(x, '')
    t = t.replace('\\lvert', '|').replace('\\rvert', '|')
    return ' '.join(t.split()).strip('.,;: ')


def sha(b):
    return hashlib.sha256(b).hexdigest()


def k8(q, line):
    s, t = simplify(line), simplify(q['text'])
    at = s.find(t)
    if at < 0 or not t:
        return False
    end = at + len(t)
    if (at and re.match(r'\w', s[at - 1])) or (end < len(s) and re.match(r'\w', s[end])):
        return False
    left = max([m.end() for m in re.finditer(r'[.;:]\s|, |[()|]', s[:at])] + [0])
    right = min([at + len(t) + m.start() for m in re.finditer(r'[.;:]\s|, |[()|]|[.;:]$', s[end:])] + [len(s)])
    if len(NEGRX.findall(s[left:right])) > len(NEGRX.findall(s[at:end])):
        return False
    return sorted(NEGRX.findall(t)) == sorted(q.get('neg', ['?']))


def named_ids(text):
    """IDs in the [reg: ...] tags plus IDs named in the prose before the first tag (ADDENDUM_R1 A2)."""
    return set(re.findall(r'\[reg: ([^;]+);', text)) | set(re.findall(r'\b[A-Z][A-Z0-9]*-\d+\b', text.split('[reg:')[0]))


def k9(uid, old, new, quals):
    """Splice the reviewed insertion blocks into the live line at the end offsets of their anchors, located in
    the old text (or, for an anchor that ends inside an earlier block, in the partially spliced text), applied
    right-to-left by offset; require equality with the proposed text and set-equality of the qualifier lists."""
    sus = spec_units.get(uid, [])
    if len(sus) != 1:
        return False
    su = sus[0]
    if report[su['line'] - 1] != old or not su['insertions']:
        return False
    cur, offs = old, []
    for ins in su['insertions']:
        hits = [m.end() for m in re.finditer(re.escape(ins['after']), cur)]
        if len(hits) != 1:
            return False
        cur = cur[:hits[0]] + ins['block'] + cur[hits[0]:]
        offs.append(hits[0])
    # independent second derivation: splice in the old text only, when all anchors lie in the old text
    olds = [[m.end() for m in re.finditer(re.escape(ins['after']), old)] for ins in su['insertions']]
    if all(len(h) == 1 for h in olds):
        pieces, last = [], 0
        for (pos,), ins in sorted(zip(olds, su['insertions']), key=lambda z: z[0][0]):
            pieces += [old[last:pos], ins['block']]
            last = pos
        pieces.append(old[last:])
        if ''.join(pieces) != cur:
            return False
    canon = lambda qs: sorted(json.dumps(q, sort_keys=True, ensure_ascii=False) for q in qs)
    return cur == new and canon([q for ins in su['insertions'] for q in ins['qualifiers']]) == canon(quals)


fail = []
vrows = list(csv.reader(Path(sys.argv[2]).open(encoding='utf-8', newline='')))
vh, verdicts = vrows[0], vrows[1:]
col = {n: i for i, n in enumerate(vh)}
vids = [v[0] for v in verdicts]
if sorted(vids) != UNITS:
    fail.append('verdict-rows:' + ','.join(vids))
prows = list(csv.reader(Path(sys.argv[3]).open(encoding='utf-8', newline='')))[1:]
pids = [r[0] for r in prows]
if len(set(pids)) != len(pids):
    fail.append('duplicate-proposal')
props = {r[0]: r for r in prows}
# K6, independently: expected pins = fixed set plus every primary-locator file; one PIN row per path
prim = {loc.rsplit(':', 1)[0] for v in verdicts for loc in v[col['primary_locators']].split(';') if loc}
want = PINS | prim
recs, malformed = {}, 0
for line in Path(sys.argv[4]).read_text(encoding='utf-8').splitlines():
    if line.strip():
        f = line.split()
        if len(f) != 3 or f[0] not in ('START', 'END'):
            malformed += 1
            continue
        recs.setdefault((f[0], f[2]), []).append(f[1])
paths = {p for _, p in recs}
k6manifest = paths == want and malformed == 0 and all(len(recs.get((k, p), [])) == 1 for p in want for k in ('START', 'END'))
pinrows = []
for p in sorted(want | paths):
    s, e = recs.get(('START', p), []), recs.get(('END', p), [])
    now = sha((base / p).read_bytes()) if (base / p).is_file() else None
    pinrows.append(['PIN', p, 'PASS' if len(s) == 1 and len(e) == 1 and now is not None and s[0] == e[0] == now else 'FAIL'])
k6 = k6manifest and all(r[2] == 'PASS' for r in pinrows)
out = [['unit_id', 'derived_verdict', 'has_proposal', 'k1live', 'k7', 'k1', 'k2', 'k3', 'k4', 'k5', 'k8', 'k9', 'nq']]
counts = {}
need = set()
PF = lambda b: 'PASS' if b else 'FAIL'
for v in sorted(verdicts):
    uid = v[0]
    if uid not in audit:
        fail.append('unknown-unit:' + uid)
        continue
    ln_v = int(v[col['tr_line']])
    live = report[audit[uid][0] - 1]
    r1live = ln_v == audit[uid][0] and sha(live.encode('utf-8')) == audit[uid][1]
    # K7, independently
    rl = [int(x) for x in v[col['register_lines']].split(';') if x.strip()]
    gl, gq = int(v[col['governing_quote_line']]), v[col['governing_quote']]
    r7 = v[col['verdict']] in VERDICTS and bool(rl) and gl in rl and bool(gq) and gq in register[gl - 1]
    r7 = r7 and bool(named_ids(live) & set(IDRX.findall(register[gl - 1])))
    loctext = []
    for loc in [x for x in v[col['primary_locators']].split(';') if x]:
        p, n = loc.rsplit(':', 1)
        fp = base / p
        body = fp.read_text(encoding='utf-8').split('\n') if fp.is_file() else []
        n = int(re.match(r'\d+', n).group())
        loctext.append(body[n - 1] if 0 < n <= len(body) else None)
    pq = [q for q in v[col['primary_quotes']].split(' || ') if q]
    r7 = r7 and bool(loctext) and bool(pq) and None not in loctext and all(any(q in t for t in loctext) for q in pq)
    if v[col['verdict']] in ('MISSING-PREMISE-CONFIRMED', 'SEVERITY-DISPUTED'):
        need.add(uid)
        r7 = r7 and bool(v[col['omitted_qualifications']].strip())
    if v[col['verdict']] == 'MISSING-PREMISE-DISPUTED':
        ap = v[col['already_present']]
        r7 = r7 and bool(ap) and simplify(ap) in simplify(live)
    if not (r1live and r7):
        fail.append('recheck-k1live-k7:' + uid)
    if uid not in props:
        ap = v[col['already_present']]
        derived = 'MISSING-PREMISE-DISPUTED' if ap and simplify(ap) in simplify(live) else 'NOT-DETERMINED'
        out.append([uid, derived, 'no', PF(r1live), PF(r7), '-', '-', '-', '-', '-', '-', '-', '0'])
        counts[derived] = counts.get(derived, 0) + 1
        continue
    _, ln, oh, old, new, qj = props[uid]
    ln = int(ln)
    r1 = report[ln - 1] == old and sha(old.encode()) == oh and audit[uid][:2] == (ln, oh)
    ops = difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes()
    r2 = all(op in ('equal', 'insert') for op, *_ in ops) and any(op == 'insert' for op, *_ in ops)
    quals = json.loads(qj)
    residue = new
    for q in sorted(quals, key=lambda q: -len(q['text'])):
        residue = residue.replace(q['text'], ' ', 1) if q['text'] in residue else residue + ' <MISSING-QUALIFIER>'
    extra = difflib.SequenceMatcher(None, old, residue, autojunk=False).get_opcodes()
    words = ' '.join(residue[b_lo:b_hi] for op, _a0, _a1, b_lo, b_hi in extra if op in ('insert', 'replace'))
    words = re.sub(r'([;,()—:])', r' \1 ', words).split()
    r3 = r2 and all(w in GLUE for w in words) and '<MISSING-QUALIFIER>' not in residue
    r4 = all((q['text'] in register[q['src_line'] - 1]) if q['mode'] == 'verbatim'
             else (simplify(q['text']) in simplify(register[q['src_line'] - 1])) for q in quals)
    named = named_ids(old)
    r5 = all(named & set(IDRX.findall(register[q['src_line'] - 1])) for q in quals)
    r8 = all(k8(q, register[q['src_line'] - 1]) for q in quals)
    r9 = k9(uid, old, new, quals)
    omitted = bool(quals) and all(simplify(q['text']) not in simplify(old) for q in quals)
    if not omitted:
        derived = 'NOT-DETERMINED'
    elif v[col['my_grade']] == audit[uid][2]:
        derived = 'MISSING-PREMISE-CONFIRMED'
    else:
        derived = 'SEVERITY-DISPUTED'
    counts[derived] = counts.get(derived, 0) + 1
    out.append([uid, derived, 'yes', PF(r1live), PF(r7), *(PF(x) for x in (r1, r2, r3, r4, r5, r8, r9)), str(len(quals))])
    if not all((r1, r2, r3, r4, r5, r8, r9)):
        fail.append('recheck:' + uid)
if set(pids) != need:
    fail.append('proposal-set')
for k in sorted(counts):
    out.append(['COUNT', k, str(counts[k])] + [''] * 10)
out += [r + [''] * 10 for r in pinrows]
out.append(['ALL', 'k6manifest', PF(k6manifest)] + [''] * 10)
if not k6:
    fail.append('k6')
with Path(sys.argv[5]).open('w', encoding='utf-8', newline='') as fh:
    csv.writer(fh, lineterminator='\n').writerows(out)
print('tally:', ', '.join(f'{k}={counts[k]}' for k in sorted(counts)), '| k6', PF(k6),
      '| failures:', ';'.join(fail) or 'none')
sys.exit(1 if fail else 0)
