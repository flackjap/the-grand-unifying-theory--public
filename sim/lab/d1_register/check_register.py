#!/usr/bin/env python3
"""D1 claims-register numeric check.

Extracts every numeric token from the Claim and Scope columns of the table in
publication/2026-12/CLAIMS_REGISTER.md and compares each one with the data file
or source line that the value map (value_map.json, next to this script) assigns
to it.

Rules (fail-closed; any violation -> exit 1):
  R1  Every numeric token outside LaTeX math must be covered by a value-map spec
      for that register entry. Inside $...$ math, integers with |n| <= 4 are
      formula constants; every other number must be covered too. Digits that
      belong to identifiers (X3, r3, B2-R3-02, G_r52, P5a, ...), section signs
      (§5.8), equation references and years are stripped before extraction.
      Multiplicity (r1): if a token occurs n times in an entry, the specs for
      that token must account for exactly n occurrences (each spec counts 1, or
      its "count" field). Two occurrences with different meanings need two specs.
  R2  Every spec must match at least one token in its entry (no stale specs).
  R3  Each spec is checked against its source:
        data   : the displayed number must equal the data value to within half a
                 unit in its last displayed digit (scale/transform applied first).
        upper  : data value <= displayed bound, EXACTLY (no rounding slack; r1).
                 With "strict": true, data value < bound.
        lower  : data value >= displayed bound, EXACTLY; "strict": data > bound.
        quote  : the displayed token must occur verbatim on the cited line(s) of
                 the cited file (used for thresholds, parameters and quoted
                 historical or artifact numbers that are not data outputs).
        const  : a declared non-data constant; must carry a non-empty reason.
  R4  Every data/quote file used by an entry's specs must be named in that
      entry's Source cell.
  R5  Every `path:L` or `path:L1–L2` locator in a Source cell must name an
      existing file and lines within its length.
  R6  Qualitative assertions in the value map must evaluate to 1.
  R7  (r1) Coverage table: every entry ID it names exists; every ID in its
      open-question column is OPEN_QUESTION and every ID in its withdrawn
      column is RETRACTED; conversely every OPEN_QUESTION / RETRACTED entry of
      an artifact family is named in that family's column.
  R8  (r1) Kind and status cells use the register vocabulary; RETRACTED rows
      carry a non-empty scope sentence.
  R9  (r1) References: for each key in publication/2026-12/REFERENCES.md, the
      set of register entries whose Source cell names the key equals the
      "Cited by" list of that key.

Negative controls (each must make the script exit 1):
  --corrupt ENTRY:TOKEN    perturb the last digit of TOKEN in ENTRY in the
                           register text AND rename the matching spec token, so
                           that only the data comparison (R3) can catch it.
  --inject ENTRY           append an unmapped number to ENTRY's claim (R1).
  --replace ENTRY OLD NEW  replace the raw text OLD by NEW in ENTRY's claim and
                           rename the matching spec token (used to tighten a
                           bound below its data value; only R3 can catch it).
  --retag ENTRY KIND       change ENTRY's kind cell in memory (e.g. an
                           OPEN_QUESTION to NUMERICAL_OBSERVATION; R7 must catch it).

Usage (from repository root):
  python3 -I sim/lab/d1_register/check_register.py [--log FILE]
"""
import argparse
import csv
import hashlib
import json
import math
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
REGISTER = os.path.join(ROOT, 'publication', '2026-12', 'CLAIMS_REGISTER.md')
REFERENCES = 'publication/2026-12/REFERENCES.md'
KINDS = {'ESTABLISHED', 'MODEL_ASSUMPTION', 'DERIVATION', 'CONDITIONAL_CONSTRUCTION',
         'NUMERICAL_OBSERVATION', 'HYPOTHESIS', 'OPEN_QUESTION'}
STATUSES = {'UNREVIEWED', 'REVIEWED-SAME-PROVIDER', 'REVIEWED-CROSS-PROVIDER',
            'RETRACTED', 'UNREVIEWED · CONTESTED', 'REVIEWED-SAME-PROVIDER · CONTESTED',
            'REVIEWED-CROSS-PROVIDER · CONTESTED'}
# coverage-table row label -> register ID prefix
FAMILIES = {'B1': 'B1-', 'B2': 'B2-', 'C1a': 'C1A-', 'B6': 'B6-', 'B6c': 'B6C-', 'J1R': 'J1R-'}
VALUE_MAP = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'value_map.json')

FILES_READ = {}


def rd(path):
    full = os.path.join(ROOT, path)
    if path not in FILES_READ:
        with open(full, 'rb') as fh:
            data = fh.read()
        FILES_READ[path] = hashlib.sha256(data).hexdigest()
    with open(full, encoding='utf-8') as fh:
        return fh.read()


# ---------------------------------------------------------------- register parsing
def parse_register(text):
    """Return list of (entry_id, claim, scope, source, raw_line) for table rows."""
    rows = []
    for line in text.split('\n'):
        if not line.startswith('| '):
            continue
        cells = split_row(line)
        if len(cells) != 7:
            continue
        eid = cells[0].strip().strip('*')
        if not re.match(r'^[A-Z0-9]+(-[A-Za-z0-9]+)+$', eid):
            continue
        rows.append((eid, cells[1], cells[3], cells[4], line))
    return rows


def parse_meta(text):
    """Return {entry_id: (kind, scope, status)} for register table rows."""
    meta = {}
    for line in text.split('\n'):
        if not line.startswith('| '):
            continue
        cells = split_row(line)
        if len(cells) != 7:
            continue
        eid = cells[0].strip().strip('*')
        if not re.match(r'^[A-Z0-9]+(-[A-Za-z0-9]+)+$', eid):
            continue
        meta[eid] = (cells[2].strip(), cells[3].strip(), cells[5].strip())
    return meta


ID_RE = re.compile(r'\b((?:B1|B2|C1A|B6C|B6|J1R)-)(\d+)\b')


def expand_ids(cell):
    """Entry IDs named in a coverage-table cell; 'X-a … X-b' denotes a range."""
    cell = re.sub(r'`[^`]*`', ' ', cell)
    out = []
    for m in re.finditer(r'\b((?:B1|B2|C1A|B6C|B6|J1R)-)(\d+)\s*(?:…|\.\.\.)\s*\1(\d+)\b', cell):
        lo, hi = int(m.group(2)), int(m.group(3))
        width = len(m.group(2))
        out += ['%s%0*d' % (m.group(1), width, k) for k in range(lo, hi + 1)]
    cell = re.sub(r'\b((?:B1|B2|C1A|B6C|B6|J1R)-)(\d+)\s*(?:…|\.\.\.)\s*\1(\d+)\b', ' ', cell)
    out += [m.group(1) + m.group(2) for m in ID_RE.finditer(cell)]
    return out


def check_coverage(text, meta):
    """R7: validate the coverage table against the register rows."""
    failures = []
    seen = set()
    for line in text.split('\n'):
        if not line.startswith('| '):
            continue
        cells = [c.strip() for c in split_row(line)]
        if len(cells) != 5 or cells[0] not in FAMILIES:
            continue
        fam = cells[0]
        pref = FAMILIES[fam]
        seen.add(fam)
        for col, cell in enumerate(cells[1:], start=1):
            for i in expand_ids(cell):
                if i not in meta:
                    failures.append('coverage table %s col %d names absent entry %s' % (fam, col, i))
        oq = set(expand_ids(cells[3]))
        rt = set(expand_ids(cells[4]))
        for i in oq:
            if i in meta and meta[i][0] != 'OPEN_QUESTION':
                failures.append('coverage table %s: %s listed as open question but kind is %s' % (fam, i, meta[i][0]))
        for i in rt:
            if i in meta and meta[i][2] != 'RETRACTED':
                failures.append('coverage table %s: %s listed as withdrawn but status is %s' % (fam, i, meta[i][2]))
        for i, (kind, scope, status) in meta.items():
            if not i.startswith(pref):
                continue
            if kind == 'OPEN_QUESTION' and i not in oq:
                failures.append('coverage table %s: OPEN_QUESTION entry %s missing from open-question column' % (fam, i))
            if status == 'RETRACTED' and i not in rt:
                failures.append('coverage table %s: RETRACTED entry %s missing from withdrawn column' % (fam, i))
    missing = sorted(set(FAMILIES) - seen)
    if missing:
        failures.append('coverage table lacks rows for %s' % missing)
    return failures


def check_vocab(meta):
    """R8: kind/status vocabulary and scope on RETRACTED rows."""
    failures = []
    for i, (kind, scope, status) in meta.items():
        if kind not in KINDS:
            failures.append('%s: kind %r not in vocabulary' % (i, kind))
        if status not in STATUSES:
            failures.append('%s: status %r not in vocabulary' % (i, status))
        if status == 'RETRACTED' and scope.strip() in ('', '—', '-'):
            failures.append('%s: RETRACTED row without a scope sentence' % i)
    return failures


def check_references(rows):
    """R9: REFERENCES.md 'Cited by' lists equal the entries whose Source names the key."""
    failures = []
    text = rd(REFERENCES)
    keys = {}
    for line in text.split('\n'):
        if not line.startswith('| ') or line.startswith('| Key') or line.startswith('|---'):
            continue
        cells = [c.strip() for c in split_row(line)]
        if len(cells) < 6:
            continue
        keys[cells[0]] = set(a + b for a, b in ID_RE.findall(cells[-1]))
    if not keys:
        failures.append('no reference keys parsed from %s' % REFERENCES)
    for key, cited in keys.items():
        using = set(eid for (eid, claim, scope, source, raw) in rows
                    if re.search(r'`%s`' % re.escape(key), source))
        if using != cited:
            failures.append('reference %s: Cited by %s but Source cells name it in %s'
                            % (key, sorted(cited), sorted(using)))
    for (eid, claim, scope, source, raw) in rows:
        if 'REFERENCES.md' in source:
            named = re.findall(r'`([A-Za-z]+[0-9]{4})`', source)
            for k in named:
                if k not in keys:
                    failures.append('%s: Source names unknown reference key %s' % (eid, k))
            if not named:
                failures.append('%s: Source cites REFERENCES.md without a key' % eid)
    return failures, len(keys)


def split_row(line):
    # split on | that are not inside $...$ or `...`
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


# ---------------------------------------------------------------- token extraction
STRIP_PATTERNS = [
    r'`[^`]*`',                                   # inline code (paths, commands, identifiers)
    r'\[[^\]]*\]\([^)]*\)',                       # markdown links
    r'§\s*[0-9][0-9.]*[a-z]?',                    # section refs
    r'\bEqs?\.\s*\([^)]*\)(\s*[–-]\s*\([^)]*\))?',  # equation refs
    r'\b[A-Za-z]+[0-9]+(\.[0-9]+)+\b',            # J1.1 style
    r'\b(?:19|20)[0-9]{2}\b',                     # years
    r'(?<![0-9.])[A-Za-z][A-Za-z_]*[0-9]+[A-Za-z0-9_′\'-]*',  # identifiers with digits (X3, r3, G_r52, B2-R3-02)
    r'\\mathbb\s*R\^\{1,3\}', r'R\^\{1,3\}', r'R\^3\b', r'\\mathbb\s*R\^3',
]
NUM_RE = re.compile(
    r'(?<![A-Za-z0-9_.])'
    r'([+\-−]?\d+(?:\.\d+)?)'
    r'(?:(?!)(x)|e([+\-]?\d+))?'
)


def norm(tok):
    return tok.replace('−', '-').replace(' ', '')


def split_math(text):
    """Yield (segment, is_math)."""
    parts = re.split(r'(\$[^$]*\$)', text)
    for p in parts:
        if p.startswith('$') and p.endswith('$') and len(p) >= 2:
            yield p[1:-1], True
        elif p:
            yield p, False


SCI_RE = re.compile(r'(\d)\s*(?:\\times|×)\s*10\^\{?([+\-−]?\d+)\}?')


def extract_tokens(text):
    toks = []
    text = SCI_RE.sub(lambda m: m.group(1) + 'e' + m.group(2).replace('−', '-'), text)
    for seg, is_math in split_math(text):
        s = seg
        if is_math:
            # drop TeX macro names first, so that e.g. "\to80" or "\ge0.21" is not read as an identifier
            s = re.sub(r'\\mathbb\s*R', 'R', s)
            s = re.sub(r'\\[A-Za-z]+', ' ', s)
        for pat in STRIP_PATTERNS:
            s = re.sub(pat, ' ', s)
        if is_math:
            s = re.sub(r'_\{[^}]*\}|_[A-Za-z0-9]', ' ', s)  # drop subscripts
        for m in NUM_RE.finditer(s):
            mant, exp1, exp2 = m.group(1), m.group(2), m.group(3)
            tok = m.group(0).strip()
            if is_math and exp1 is None and exp2 is None and '.' not in mant:
                if abs(int(norm(mant))) <= 4:
                    continue
            if is_math and exp1 is None and exp2 is None and norm(mant) in ('1/2', '3/2'):
                continue
            toks.append(norm(tok))
    return toks


def token_value(tok):
    t = norm(tok)
    m = re.match(r'^([+\-]?\d+(?:\.\d+)?)(?:(?:\\times|×)10\^\{?([+\-]?\d+)\}?|e([+\-]?\d+))?$', t)
    if not m:
        raise ValueError('cannot parse token %r' % tok)
    mant = m.group(1)
    exp = m.group(2) or m.group(3)
    dec = len(mant.split('.')[1]) if '.' in mant else 0
    e = int(exp) if exp else 0
    val = float(mant) * 10 ** e
    half_ulp = 0.5 * 10 ** (e - dec)
    return val, half_ulp


# ---------------------------------------------------------------- data access
def load_csv(path):
    text = rd(path)
    lines = [l for l in text.split('\n') if l and not l.startswith('#')]
    return list(csv.DictReader(lines))


def cond_ok(row, cond):
    col, op, val = cond
    x = row.get(col)
    if x is None:
        return False
    if op == '==':
        return x == val
    if op == '!=':
        return x != val
    if op == 'startswith':
        return x.startswith(val)
    if op == 'in':
        return x in val
    if op == 'notin':
        return x not in val
    if op == 'prefix_in':
        return any(x.startswith(v) for v in val)
    xf = float(x)
    v = float(val)
    return {'<': xf < v, '<=': xf <= v, '>': xf > v, '>=': xf >= v}[op]


def row_expr(expr, row):
    env = {}
    for k, v in row.items():
        key = re.sub(r'\W', '_', k or '')
        try:
            env[key] = float(v)
        except (TypeError, ValueError):
            pass
    return float(eval(expr, {'__builtins__': {}, 'abs': abs, 'log': math.log, 'sqrt': math.sqrt}, env))


def get_value(loc):
    t = loc['type']
    if t == 'csv':
        rows = [r for r in load_csv(loc['file']) if all(cond_ok(r, c) for c in loc.get('where', []))]
        if len(rows) != 1:
            raise ValueError('csv locator matched %d rows: %r' % (len(rows), loc))
        return float(rows[0][loc['col']])
    if t == 'csv_agg':
        rows = [r for r in load_csv(loc['file']) if all(cond_ok(r, c) for c in loc.get('where', []))]
        agg = loc['agg']
        if agg == 'count':
            return float(len(rows))
        if agg == 'argmax_absdev':
            # value of column `key` in the row whose `col` deviates most from the first row's `col`
            if not rows:
                raise ValueError('empty aggregate: %r' % loc)
            ref = float(rows[0][loc['col']])
            best = max(rows, key=lambda r: abs(float(r[loc['col']]) - ref))
            return float(best[loc['key']])
        if agg == 'strictly_increasing':
            # 1.0 if col_expr is strictly increasing when rows are sorted by `sort` ascending
            srt = sorted(rows, key=lambda r: float(r[loc['sort']]))
            vals = [row_expr(loc['col_expr'], r) for r in srt]
            if len(vals) < 2:
                raise ValueError('monotonicity needs >= 2 rows: %r' % loc)
            return 1.0 if all(b > a for a, b in zip(vals, vals[1:])) else 0.0
        if agg == 'argmax':
            if not rows:
                raise ValueError('empty aggregate: %r' % loc)
            best = max(rows, key=lambda r: float(r[loc['col']]))
            return float(best[loc['key']])
        if 'col_expr' in loc:
            vals = [row_expr(loc['col_expr'], r) for r in rows]
        else:
            vals = [float(r[loc['col']]) for r in rows]
        if not vals:
            raise ValueError('empty aggregate: %r' % loc)
        return {'min': min(vals), 'max': max(vals), 'maxabs': max(abs(v) for v in vals),
                'minabs': min(abs(v) for v in vals), 'sum': sum(vals)}[agg]
    if t == 'regex':
        text = rd(loc['file'])
        if 'line' in loc:
            text = text.split('\n')[loc['line'] - 1]
        elif 'lines' in loc:
            lo, hi = loc['lines']
            text = '\n'.join(text.split('\n')[lo - 1:hi])
        ms = re.findall(loc['pattern'], text, flags=re.M)
        if 'count' in loc:
            return float(len(ms))
        if len(ms) < 1:
            raise ValueError('regex not found: %r' % loc)
        if 'agg' in loc:
            vals = [float(m[loc.get('group', 1) - 1] if isinstance(m, tuple) else m) for m in ms]
            return {'min': min(vals), 'max': max(vals)}[loc['agg']]
        idx = loc.get('index', 0)
        m = ms[idx]
        if isinstance(m, tuple):
            m = m[loc.get('group', 1) - 1]
        return float(m)
    if t == 'sha256_equal':
        # 1.0 if all listed files have the same SHA-256 and, if given, it starts with
        # the hex prefix recorded on the given line of the given hash-record file
        digests = set()
        for f in loc['files']:
            rd(f)
            digests.add(FILES_READ[f])
        ok = len(digests) == 1
        if ok and 'record' in loc:
            line = rd(loc['record']['file']).split('\n')[loc['record']['line'] - 1]
            ok = line.split()[0] == next(iter(digests))
        return 1.0 if ok else 0.0
    if t == 'expr':
        env = {k: get_value(v) for k, v in loc['vars'].items()}
        return float(eval(loc['expr'], {'__builtins__': {}, 'abs': abs, 'max': max, 'min': min,
                                        'sqrt': math.sqrt, 'pi': math.pi, 'log': math.log}, env))
    raise ValueError('unknown locator type %r' % t)


def loc_files(loc):
    if loc['type'] == 'sha256_equal':
        return list(loc['files']) + ([loc['record']['file']] if 'record' in loc else [])
    if loc['type'] == 'expr':
        out = []
        for v in loc['vars'].values():
            out += loc_files(v)
        return out
    return [loc['file']]


# ---------------------------------------------------------------- checks
def check(register_text, vmap, corrupt=None, inject=None, replace=None, retag=None, log=print):
    failures = []
    if retag:
        rt_e, rt_kind = retag
        lines = register_text.split('\n')
        hit = False
        for i, l in enumerate(lines):
            if l.startswith('| %s |' % rt_e):
                cells = split_row(l)
                if len(cells) == 7:
                    old = cells[2].strip()
                    cells[2] = ' %s ' % rt_kind
                    lines[i] = '|' + '|'.join(cells) + '|'
                    log('NEGATIVE CONTROL: %s kind %s -> %s (only R7/R8 can catch it)' % (rt_e, old, rt_kind))
                    hit = True
        register_text = '\n'.join(lines)
        if not hit:
            failures.append('retag target %s not found' % rt_e)
    rows = parse_register(register_text)
    meta = parse_meta(register_text)
    ids = [r[0] for r in rows]
    dup = sorted(set(i for i in ids if ids.count(i) > 1))
    if dup:
        failures.append('duplicate entry IDs: %s' % dup)
    specs = {e['entry']: e for e in vmap['entries']}
    unknown = sorted(set(specs) - set(ids))
    if unknown:
        failures.append('value map names entries absent from register: %s' % unknown)

    # apply negative-control mutations
    if corrupt:
        ce, ct = corrupt.split(':', 1)
        new_rows = []
        done = False
        for (eid, claim, scope, source, raw) in rows:
            if eid == ce and not done and ct in claim:
                digits = re.sub(r'.*?(\d)(?!.*\d).*', r'\1', ct)
                last = int(digits)
                bumped = ct[::-1].replace(str(last), str((last + 3) % 10), 1)[::-1]
                claim = claim.replace(ct, bumped, 1)
                for s in specs.get(eid, {}).get('values', []):
                    if s['token'] == norm(ct):
                        s['token'] = norm(bumped)
                log('NEGATIVE CONTROL: %s token %s -> %s (spec renamed; only R3 can catch it)' % (eid, ct, bumped))
                done = True
            new_rows.append((eid, claim, scope, source, raw))
        rows = new_rows
        if not done:
            failures.append('corrupt target %s not found' % corrupt)
    if inject:
        rows = [(eid, claim + ' 7.777' if eid == inject else claim, scope, source, raw)
                for (eid, claim, scope, source, raw) in rows]
        log('NEGATIVE CONTROL: injected unmapped token 7.777 into %s' % inject)
    if replace:
        re_e, re_old, re_new = replace
        old_t, new_t = extract_tokens(re_old), extract_tokens(re_new)
        if len(old_t) != 1 or len(new_t) != 1:
            failures.append('replace control needs exactly one numeric token in OLD and NEW: %r %r' % (old_t, new_t))
        else:
            done = False
            new_rows = []
            for (eid, claim, scope, source, raw) in rows:
                if eid == re_e and not done and re_old in claim:
                    claim = claim.replace(re_old, re_new, 1)
                    for s in specs.get(eid, {}).get('values', []):
                        if norm(s['token']) == old_t[0]:
                            s['token'] = new_t[0]
                    log('NEGATIVE CONTROL: %s text %r -> %r (spec token %s -> %s; only R3 can catch it)'
                        % (eid, re_old, re_new, old_t[0], new_t[0]))
                    done = True
                new_rows.append((eid, claim, scope, source, raw))
            rows = new_rows
            if not done:
                failures.append('replace target %s %r not found' % (re_e, re_old))

    # R7, R8, R9
    failures += check_coverage(register_text, meta)
    failures += check_vocab(meta)
    ref_fail, n_refs = check_references(rows)
    failures += ref_fail

    n_tokens = n_data = n_quote = n_const = n_bound = 0
    for (eid, claim, scope, source, raw) in rows:
        toks = extract_tokens(claim) + extract_tokens(scope)
        n_tokens += len(toks)
        espec = specs.get(eid, {'values': []})['values']
        by_tok = {}
        for s in espec:
            by_tok.setdefault(norm(s['token']), []).append(s)
        occ = {}
        for tok in toks:
            occ[tok] = occ.get(tok, 0) + 1
        for tok, n in occ.items():
            if tok not in by_tok:
                failures.append('%s: unmapped numeric token %r' % (eid, tok))
                continue
            m = sum(int(s.get('count', 1)) for s in by_tok[tok])
            if m != n:
                failures.append('%s: token %r occurs %d time(s) but specs account for %d' % (eid, tok, n, m))
        for tok, slist in by_tok.items():
            if tok not in occ:
                failures.append('%s: stale spec, token %r not present in claim/scope' % (eid, tok))
        # R3
        for s in espec:
            tok = norm(s['token'])
            kind = s['kind']
            try:
                if kind == 'const':
                    n_const += 1
                    if not s.get('why'):
                        failures.append('%s: const %r without reason' % (eid, tok))
                    continue
                if kind == 'quote':
                    n_quote += 1
                    lines = rd(s['file']).split('\n')
                    lo, hi = s['lines']
                    seg = '\n'.join(lines[lo - 1:hi]).replace('−', '-')
                    needle = s.get('text', tok).replace('−', '-')
                    if needle not in seg:
                        failures.append('%s: quote %r not found in %s:%d-%d' % (eid, needle, s['file'], lo, hi))
                    if s['file'] not in source:
                        failures.append('%s: quoted file %s not named in Source cell' % (eid, s['file']))
                    continue
                val = get_value(s['loc'])
                val = val * s.get('scale', 1.0)
                if s.get('transform') == 'neg':
                    val = -val
                disp, half = token_value(tok)
                if kind == 'data':
                    n_data += 1
                    tol = half * (1 + 1e-9) + 1e-300
                    ok = abs(disp - val) <= tol
                    detail = 'display %s vs data %.12g (|diff| %.3g, tol %.3g)' % (tok, val, abs(disp - val), tol)
                elif kind == 'upper':
                    # exact: no rounding slack (r1, review D1-R0-01)
                    n_bound += 1
                    strict = bool(s.get('strict'))
                    ok = (val < disp) if strict else (val <= disp)
                    detail = 'bound %s %s data %.12g' % (tok, '>' if strict else '>=', val)
                elif kind == 'lower':
                    n_bound += 1
                    strict = bool(s.get('strict'))
                    ok = (val > disp) if strict else (val >= disp)
                    detail = 'bound %s %s data %.12g' % (tok, '<' if strict else '<=', val)
                else:
                    failures.append('%s: unknown spec kind %r' % (eid, kind))
                    continue
                if not ok:
                    failures.append('%s: MISMATCH %s' % (eid, detail))
                else:
                    log('  ok  %-8s %-6s %s' % (eid, kind, detail))
                for f in loc_files(s['loc']):
                    if f not in source:
                        failures.append('%s: data file %s not named in Source cell' % (eid, f))
            except Exception as exc:  # fail closed
                failures.append('%s: error checking %r: %s' % (eid, tok, exc))
        # R5
        for m in re.finditer(r'`([A-Za-z0-9_./\-]+\.(?:md|cpp|csv|txt|py|log|json))(?::(\d+)(?:[–-](\d+))?)?', source):
            path, l1, l2 = m.group(1), m.group(2), m.group(3)
            full = os.path.join(ROOT, path)
            if not os.path.isfile(full):
                failures.append('%s: Source path does not exist: %s' % (eid, path))
                continue
            if l1:
                nlines = rd(path).count('\n') + (0 if rd(path).endswith('\n') else 1)
                top = int(l2 or l1)
                if int(l1) < 1 or top > nlines or int(l1) > top:
                    failures.append('%s: Source line range %s:%s-%s outside file (%d lines)' % (eid, path, l1, l2 or l1, nlines))
    # R6: qualitative assertions ("at every valid point", "strictly monotone", ...) that carry
    # no numeric token of their own but must hold in the data for the entry to stand.
    src_by_id = {eid: source for (eid, claim, scope, source, raw) in rows}
    n_assert = 0
    for a in vmap.get('assertions', []):
        n_assert += 1
        eid = a['entry']
        if eid not in src_by_id:
            failures.append('assertion %s names absent entry %s' % (a['id'], eid))
            continue
        try:
            val = get_value(a['loc'])
            if val != 1.0:
                failures.append('%s: ASSERTION FALSE %s: %s' % (eid, a['id'], a['desc']))
            else:
                log('  ok  %-8s assert %s: %s' % (eid, a['id'], a['desc']))
            for f in loc_files(a['loc']):
                if f not in src_by_id[eid]:
                    failures.append('%s: assertion data file %s not named in Source cell' % (eid, f))
        except Exception as exc:
            failures.append('%s: error in assertion %s: %s' % (eid, a['id'], exc))
    log('entries=%d numeric_tokens=%d data_checks=%d bound_checks=%d quote_checks=%d declared_consts=%d assertions=%d reference_keys=%d'
        % (len(rows), n_tokens, n_data, n_bound, n_quote, n_const, n_assert, n_refs))
    kinds = {}
    stats = {}
    for i, (kind, scope, status) in meta.items():
        kinds[kind] = kinds.get(kind, 0) + 1
        stats[status] = stats.get(status, 0) + 1
    log('kinds: ' + ', '.join('%s=%d' % kv for kv in sorted(kinds.items())))
    log('statuses: ' + ', '.join('%s=%d' % kv for kv in sorted(stats.items())))
    return failures


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--corrupt', help='ENTRY:TOKEN negative control')
    ap.add_argument('--inject', help='ENTRY negative control (unmapped number)')
    ap.add_argument('--replace', nargs=3, metavar=('ENTRY', 'OLD', 'NEW'),
                    help='negative control: replace raw claim text and rename the spec token')
    ap.add_argument('--retag', nargs=2, metavar=('ENTRY', 'KIND'),
                    help='negative control: change the kind cell of ENTRY in memory')
    ap.add_argument('--log', help='write the full log to this file as well')
    args = ap.parse_args()
    out = []

    def log(msg):
        out.append(msg)
        print(msg)

    reg_text = rd(os.path.relpath(REGISTER, ROOT))
    with open(VALUE_MAP, encoding='utf-8') as fh:
        vmap = json.load(fh)
    failures = check(reg_text, vmap, corrupt=args.corrupt, inject=args.inject,
                     replace=args.replace, retag=args.retag, log=log)
    log('files read (SHA-256):')
    for p in sorted(FILES_READ):
        log('  %s  %s' % (FILES_READ[p], p))
    for f in failures:
        log('FAIL: ' + f)
    if failures:
        log('RESULT: FAIL (%d problems)' % len(failures))
        rc = 1
    else:
        log('RESULT: PASS (all numeric tokens mapped and matched)')
        rc = 0
    if args.log:
        with open(args.log, 'w', encoding='utf-8') as fh:
            fh.write('\n'.join(out) + '\n')
    sys.exit(rc)


if __name__ == '__main__':
    main()
