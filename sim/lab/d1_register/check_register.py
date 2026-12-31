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

  (r2) R10  Status rule. The register's 'D1 r2 status rule' block must hash to the value
            recorded in review_mapping_r2.json, so the rule cannot change silently.
  (r2) R11  Review-record mapping. The checker reads every committed review record under
            docs/research/review-records/, the mapping file review_mapping_r2.json and the r1
            baseline r1_status_baseline.json. Per artifact it checks: the task's records;
            the cited revision (header/revision-log label, or the unique integrated record);
            the accepting record (accept, integrated, same task, same revision); the
            commit_sha/pr cross-check against the cited merge line; and the hash checks
            that the artifact is unchanged since review, where any exist. Per entry it
            derives the status allowed by rules (a)-(j) and fails if the register status
            differs, whether above or below. Mapping quotes must be verbatim substrings of
            the cited disposition statements, disposition values must match the record,
            caveats must appear in the register's r2 mapping table, and every mapped entry
            must have a row there that names the record, revision, commit prefix,
            dispositions and quotes.
  (r2) R12  Baseline. No r1 entry may be deleted or change kind, and RETRACTED stays
            RETRACTED. Before/after counts per status and per artifact are printed.

  r2 negative controls (each must exit 1):
  --promote ENTRY STATUS       set ENTRY's status in memory (R11 must catch any status
                               above the rule outcome)
  --drop-record TASK           ignore all records of TASK in memory (promoted entries then
                               have no supporting record)
  --cited-revision FAMILY N    override the artifact's cited revision in memory (the
                               accepting record's revision then differs)
  --tamper-rule                change one word of the status-rule block in memory
  --drop-caveat ENTRY          remove ENTRY's caveat text from the register mapping row in
                               memory
  --drop-unlabelled ENTRY      (r2 revision) remove ENTRY's row from the table of artifacts
                               without a revision label, in memory
  --inject-map ENTRY INDEX     (r2 revision) add a full 'supported' mapping of ENTRY to
                               disposition INDEX in memory (used with a RETRACTED entry, or
                               with a negative INDEX)
  --brief                      do not print per-token 'ok' lines (used for control logs)

  r2 revision (after the cross-provider review of r2; findings D1-R2-02, -05, -06):
    - Entries of an artifact without a revision label (B1, B6c, J1R) must each have exactly one
      row in the register section UNLAB_HEADING stating UNLABELLED_FMT, and their r2 mapping-table
      rows must say UNLABELLED_SHORT (rule text 'Cited revision').
    - Disposition indices must be non-negative integers; a RETRACTED entry may not carry
      disposition mappings.
    - New locator 'csv_pair_ratio' (ratio of one column between two rows of each group, then
      min/max over groups), used for the B4S-17 translation-mode ratio.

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
import unicodedata   # r10 r2: R29a ID normalisation

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
REGISTER = os.path.join(ROOT, 'publication', '2026-12', 'CLAIMS_REGISTER.md')
REFERENCES = 'publication/2026-12/REFERENCES.md'
KINDS = {'ESTABLISHED', 'MODEL_ASSUMPTION', 'DERIVATION', 'CONDITIONAL_CONSTRUCTION',
         'NUMERICAL_OBSERVATION', 'HYPOTHESIS', 'OPEN_QUESTION'}
STATUSES = {'UNREVIEWED', 'REVIEWED-SAME-PROVIDER', 'REVIEWED-CROSS-PROVIDER',
            'RETRACTED', 'UNREVIEWED · CONTESTED', 'REVIEWED-SAME-PROVIDER · CONTESTED',
            'REVIEWED-CROSS-PROVIDER · CONTESTED'}
# coverage-table row label -> register ID prefix
FAMILIES = {'B1': 'B1-', 'B2': 'B2-', 'C1a': 'C1A-', 'B6': 'B6-', 'B6c': 'B6C-', 'J1R': 'J1R-',
            'B4s': 'B4S-', 'B4k': 'B4K-', 'B6d': 'B6D-',   # r3: B4K-, B6D- families
            'C1n': 'C1N-',   # r4: C1 novelty-matrix family
            'E2s': 'E2S-'}   # r9: E2 Section 6 audit family (D2 r14)
HERE = os.path.dirname(os.path.abspath(__file__))
VALUE_MAP = os.path.join(HERE, 'value_map.json')
VALUE_MAP_R2 = os.path.join(HERE, 'value_map_r2.json')        # r2: B4S entries
MAPPING = os.path.join(HERE, 'review_mapping_r2.json')         # r2: review mapping
VALUE_MAP_R3 = os.path.join(HERE, 'value_map_r3.json')        # r3: B4K and B6D entries
MAPPING_R3 = os.path.join(HERE, 'review_mapping_r3.json')     # r3: B4k/B6d artifacts, records, mappings
VALUE_MAP_R4 = os.path.join(HERE, 'value_map_r4.json')        # r4: B4K step 4, B6D stage 2b, C1N entries
MAPPING_R4 = os.path.join(HERE, 'review_mapping_r4.json')     # r4: records t1210-*, supersedes r3 record_pending artifacts
VALUE_MAP_R5 = os.path.join(HERE, 'value_map_r5.json')        # r5: B6D stage 2c/2d entries
MAPPING_R5 = os.path.join(HERE, 'review_mapping_r5.json')     # r5: other records only (additive)
R4_ROWS = os.path.join(HERE, 'r4_rows_sha256.json')           # r5: R14 snapshot of r4 rows
VALUE_MAP_R6 = os.path.join(HERE, 'value_map_r6.json')        # r6: B4K step 3c/5 entries, B4S-42, C1A-34, R15/R18 specs
MAPPING_R6 = os.path.join(HERE, 'review_mapping_r6.json')     # r6: stage 2c/2d and step 3c/5 artifacts (additive)
R5_ROWS = os.path.join(HERE, 'r5_rows_sha256.json')           # r6: R17 snapshot of r5 rows
VALUE_MAP_R7 = os.path.join(HERE, 'value_map_r7.json')        # r7: R21/R22 specs (verification verdict words)
MAPPING_R7 = os.path.join(HERE, 'review_mapping_r7.json')     # r7: other records only (additive)
R6_ROWS = os.path.join(HERE, 'r6_rows_sha256.json')           # r7: R19 snapshot of r6 rows
R6_STATUS = os.path.join(HERE, 'r6_status_baseline.json')     # r7: R20 status baseline (no promotion)
VALUE_MAP_R8 = os.path.join(HERE, 'value_map_r8.json')        # r8: R25/R26 specs (B6 verification verdict words)
MAPPING_R8 = os.path.join(HERE, 'review_mapping_r8.json')     # r8: other records only (additive)
R7_ROWS = os.path.join(HERE, 'r7_rows_sha256.json')           # r8: R23 snapshot of r7 rows
R7_STATUS = os.path.join(HERE, 'r7_status_baseline.json')     # r8: R24 status baseline (no promotion)
VALUE_MAP_R9 = os.path.join(HERE, 'value_map_r9.json')        # r9: C1N-05..08, E2S-01..10 specs; declared new rows
R8_STATUS = os.path.join(HERE, 'r8_status_baseline.json')     # r9: R27 status baseline of the unedited r8 register
TECH_REPORT = 'publication/2026-12/TECHNICAL_REPORT.md'           # r9: R28 Section 6 tag check
VALUE_MAP_R10 = os.path.join(HERE, 'value_map_r10.json')      # r10: R29-R31 specs (B4k step-3c/step-5 verification verdicts)
MAPPING_R10 = os.path.join(HERE, 'review_mapping_r10.json')   # r10: other records only (additive)
R9_STATUS = os.path.join(HERE, 'r9_status_baseline.json')     # r10: R29 status baseline of the unedited r9 register
BASELINE = os.path.join(HERE, 'r1_status_baseline.json')       # r2: r1 statuses
RANK = {'UNREVIEWED': 0, 'REVIEWED-SAME-PROVIDER': 1, 'REVIEWED-CROSS-PROVIDER': 2}

FILES_READ = {}
TAMPER = {}   # r6 negative control only (--tamper-sums): path -> in-memory replacement text; never written to disk


def rd(path):
    full = os.path.join(ROOT, path)
    if path not in FILES_READ:
        with open(full, 'rb') as fh:
            data = fh.read()
        FILES_READ[path] = hashlib.sha256(data).hexdigest()
    if path in TAMPER:
        return TAMPER[path]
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


ID_RE = re.compile(r'\b((?:B1|B2|C1A|C1N|B6C|B6D|B6|J1R|B4S|B4K|E2S)-)(\d+)\b')


def expand_ids(cell):
    """Entry IDs named in a coverage-table cell; 'X-a … X-b' denotes a range."""
    cell = re.sub(r'`[^`]*`', ' ', cell)
    out = []
    for m in re.finditer(r'\b((?:B1|B2|C1A|C1N|B6C|B6D|B6|J1R|B4S|B4K|E2S)-)(\d+)\s*(?:…|\.\.\.)\s*\1(\d+)\b', cell):
        lo, hi = int(m.group(2)), int(m.group(3))
        width = len(m.group(2))
        out += ['%s%0*d' % (m.group(1), width, k) for k in range(lo, hi + 1)]
    cell = re.sub(r'\b((?:B1|B2|C1A|C1N|B6C|B6D|B6|J1R|B4S|B4K|E2S)-)(\d+)\s*(?:…|\.\.\.)\s*\1(\d+)\b', ' ', cell)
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
def standalone_in(needle, seg):
    """r3: True if needle occurs in seg not adjacent to a letter, digit, '_' or a decimal point,
    and not as the tail of a hyphenated identifier such as B6C-07."""
    pat = (r'(?<![A-Za-z0-9_.])(?<![A-Za-z0-9]-)' if needle[:1].isalnum() else '') + re.escape(needle) + \
          (r'(?![A-Za-z0-9_])(?!\.\d)' if needle[-1:].isalnum() else '')
    return re.search(pat, seg) is not None


def load_csv(path, span=None):
    text = rd(path)
    if span:  # r2: a CSV block embedded in a text file, lines span[0]..span[1] (1-based, inclusive)
        text = '\n'.join(text.split('\n')[span[0] - 1:span[1]])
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
        rows = [r for r in load_csv(loc['file'], loc.get('lines')) if all(cond_ok(r, c) for c in loc.get('where', []))]
        if len(rows) != 1:
            raise ValueError('csv locator matched %d rows: %r' % (len(rows), loc))
        return float(rows[0][loc['col']])
    if t == 'csv_agg':
        rows = [r for r in load_csv(loc['file'], loc.get('lines')) if all(cond_ok(r, c) for c in loc.get('where', []))]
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
        if agg in ('argmax', 'argmin'):
            if not rows:
                raise ValueError('empty aggregate: %r' % loc)
            pick = max if agg == 'argmax' else min
            best = pick(rows, key=lambda r: float(r[loc['col']]))
            return float(best[loc['key']])
        if 'col_expr' in loc:
            vals = [row_expr(loc['col_expr'], r) for r in rows]
        else:
            vals = [float(r[loc['col']]) for r in rows]
        if not vals:
            raise ValueError('empty aggregate: %r' % loc)
        return {'min': min(vals), 'max': max(vals), 'maxabs': max(abs(v) for v in vals),
                'minabs': min(abs(v) for v in vals), 'sum': sum(vals)}[agg]
    if t == 'csv_pair_ratio':
        # r2 revision: rows grouped by the `key` columns; within each group the ratio
        # col(pivot == num) / col(pivot == den) is formed (each must match exactly one row);
        # the aggregate (min/max) over all groups is returned. Every group must be complete.
        rows = [r for r in load_csv(loc['file'], loc.get('lines')) if all(cond_ok(r, c) for c in loc.get('where', []))]
        groups = {}
        for r in rows:
            groups.setdefault(tuple(r[k] for k in loc['key']), []).append(r)
        ratios = []
        for g, rs in sorted(groups.items()):
            num = [r for r in rs if r[loc['pivot']] == loc['num']]
            den = [r for r in rs if r[loc['pivot']] == loc['den']]
            if len(num) != 1 or len(den) != 1:
                raise ValueError('csv_pair_ratio group %r has %d/%d rows' % (g, len(num), len(den)))
            ratios.append(float(num[0][loc['col']]) / float(den[0][loc['col']]))
        if len(ratios) != loc.get('groups', len(ratios)) or not ratios:
            raise ValueError('csv_pair_ratio: %d groups, expected %r' % (len(ratios), loc.get('groups')))
        return {'min': min(ratios), 'max': max(ratios)}[loc['agg']]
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
                    elif s.get('standalone') and not standalone_in(needle, seg):
                        # r3 (review D1-R3-03): r3 quote specs must match a standalone number,
                        # not digits inside another token (e.g. '9' inside 'N=599', '07' inside 'B6C-07')
                        failures.append('%s: quote %r occurs in %s:%d-%d only inside another token'
                                        % (eid, needle, s['file'], lo, hi))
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
    # R13 (r4): verdict words. The claim of the entry must contain `text`, and the data cell must equal `expect`.
    # A verdict flipped in the register text (e.g. FAILS -> HOLDS) therefore fails, as does a changed data verdict.
    claim_by_id = {eid: claim for (eid, claim, scope, source, raw) in rows}
    for v in vmap.get('verdicts', []):
        eid = v['entry']
        if eid not in claim_by_id:
            failures.append('verdict check names absent entry %s' % eid)
            continue
        if v['text'] not in claim_by_id[eid]:
            failures.append('%s: VERDICT TEXT %r missing from the claim (R13)' % (eid, v['text']))
        try:
            loc = v['loc']
            got = [r[loc['col']] for r in load_csv(loc['file']) if all(cond_ok(r, c) for c in loc.get('where', []))]
            if len(got) != 1 or got[0] != v['expect']:
                failures.append('%s: VERDICT DATA %s is %r, expected %r (R13)' % (eid, loc['file'], got, v['expect']))
            else:
                log('  ok  %-8s verdict %r = %s' % (eid, v['text'], v['expect']))
            if loc['file'] not in src_by_id.get(eid, ''):
                failures.append('%s: verdict data file %s not named in Source cell' % (eid, loc['file']))
        except Exception as exc:
            failures.append('%s: error in verdict check: %s' % (eid, exc))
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


# ---------------------------------------------------------------- r2: review-record mapping (R10-R12)
RULE_RE = re.compile(r'<!-- D1-R2-STATUS-RULE-BEGIN -->\n(.*?)<!-- D1-R2-STATUS-RULE-END -->', re.S)
MAP_HEADING = '### Per-entry notes, r2: review mapping'
MAP_HEADING_R3 = '### Per-entry notes, r3: review mapping'   # r3: rows of the B4K/B6D entries
MAP_HEADING_R4 = '### Per-entry notes, r4: review mapping'   # r4
MAP_HEADING_R6 = '### Per-entry notes, r6: review mapping'   # r6
# r2 revision (finding D1-R2-02): per-entry statement for artifacts without a revision label
UNLAB_HEADING = '### Per-entry notes, r2: artifacts without a revision label'
UNLABELLED_SHORT = 'artifact unlabelled'
UNLABELLED_FMT = 'the artifact carries no revision label; cited revision r%s = the unique integrated record `%s`'
OK_VALUES = ('supported', 'supported_with_caveats')


def load_records(mapping, drop_task=None):
    """{task_id: {relpath: record}} for every committed review record."""
    base = os.path.join(ROOT, mapping['records_dir'])
    out = {}
    for task in sorted(os.listdir(base)):
        d = os.path.join(base, task)
        if not os.path.isdir(d):
            continue
        for fn in sorted(os.listdir(d)):
            if not fn.endswith('.json'):
                continue
            rel = '%s/%s' % (task, fn)
            rec = json.loads(rd('%s/%s' % (mapping['records_dir'], rel)))
            if drop_task and rec.get('task_id') == drop_task:
                continue
            out.setdefault(rec.get('task_id'), {})[rel] = rec
    return out


def file_sha(path):
    rd(path)
    return FILES_READ[path]


def unchanged_checks(fam, a, acc_text, log):
    """Rule (h). Returns (problems, summary)."""
    probs, done = [], []
    for c in a.get('unchanged_checks', []):
        t = c['type']
        # r3 (review D1-R3-01): optional base_dir for manifests that list directory-local names
        base = c.get('base_dir', '')
        if t == 'sums_file':
            n = 0
            for line in rd(c['file']).split('\n'):
                m = re.match(r'^([0-9a-f]{64})\s+(\S+)$', line.strip())
                if not m:
                    continue
                n += 1
                if file_sha(os.path.join(base, m.group(2)) if base else m.group(2)) != m.group(1):
                    probs.append('%s: %s differs from %s' % (fam, m.group(2), c['file']))
            if n == 0:
                probs.append('%s: no hash lines in %s' % (fam, c['file']))
            done.append('%d files vs %s' % (n, c['file']))
        elif t == 'sha_block':
            lo, hi = c['lines']
            n = 0
            for line in rd(c['file']).split('\n')[lo - 1:hi]:
                m = re.match(r'^([0-9a-f]{64})\s+(\S+)$', line.strip())
                if m:
                    n += 1
                    if file_sha(os.path.join(base, m.group(2)) if base else m.group(2)) != m.group(1):
                        probs.append('%s: %s differs from %s:%d-%d' % (fam, m.group(2), c['file'], lo, hi))
            if n == 0:
                probs.append('%s: no hash lines in %s:%d-%d' % (fam, c['file'], lo, hi))
            done.append('%d files vs %s:%d-%d' % (n, c['file'], lo, hi))
        elif t == 'quoted_hash':
            if c['sha256'] not in acc_text:
                probs.append('%s: hash %s not quoted in the accepting record' % (fam, c['sha256'][:12]))
            if file_sha(c['file']) != c['sha256']:
                probs.append('%s: %s differs from the hash quoted in the record' % (fam, c['file']))
            done.append('%s vs record-quoted hash' % c['file'])
        elif t == 'quoted_abbrev_hash':
            # r4 revision 1 (review D1-R4-03): the record quotes only an abbreviated digest 'PREFIX...SUFFIX'.
            # The quote must appear verbatim in the record, must abbreviate the stored full digest, and the file must hash to it.
            q = c['quote']
            pre, _, suf = q.partition('...')
            if q not in acc_text:
                probs.append('%s: abbreviated hash %s not quoted in the accepting record' % (fam, q))
            if not (pre and suf and c['sha256'].startswith(pre) and c['sha256'].endswith(suf)):
                probs.append('%s: quote %s does not abbreviate the stored digest' % (fam, q))
            if file_sha(c['file']) != c['sha256']:
                probs.append('%s: %s differs from the record-quoted hash %s' % (fam, c['file'], q))
            done.append('%s vs record-quoted abbreviated hash' % c['file'])
        elif t == 'head_lines_hash':
            if c['sha256_prefix'] not in acc_text:
                probs.append('%s: prefix %s not quoted in the accepting record' % (fam, c['sha256_prefix']))
            lines = rd(c['file']).split('\n')[:c['lines']]
            h = hashlib.sha256(('\n'.join(lines) + '\n').encode('utf-8')).hexdigest()
            if not h.startswith(c['sha256_prefix']):
                probs.append('%s: first %d lines of %s hash to %s, not %s' % (fam, c['lines'], c['file'], h[:8], c['sha256_prefix']))
            done.append('first %d lines of %s vs record-quoted prefix' % (c['lines'], c['file']))
        else:
            probs.append('%s: unknown unchanged-check type %r' % (fam, t))
    summary = ('verified (' + '; '.join(done) + '); artifact prose unverified') if done else 'unverified'
    # r4 revision 1 (review D1-R4-08a): log wording only; enforcement (probs) is unchanged.
    if probs and done:
        summary = 'FAILED (' + '; '.join(done) + '); artifact prose unverified'
    return probs, summary


def artifact_states(mapping, records, cited_override, log):
    """Per artifact: accepting-record validity (rules a, b, e, h). Returns (states, failures)."""
    failures, states = [], {}
    known = set(a['task_id'] for a in mapping['artifacts'].values()) | set(mapping.get('other_records', {}))
    for task in records:
        if task not in known:
            failures.append('review records of task %s are not accounted for in the mapping file' % task)
    for fam, a in mapping['artifacts'].items():
        recs = records.get(a['task_id'], {})
        st = {'ok': False, 'withheld': False, 'level': None, 'record': None, 'rev': None,
              'commit': None, 'reason': '', 'unchanged': 'unverified'}
        integrated = sorted(p for p, r in recs.items() if r.get('integrated_revision') is True)
        lab = a.get('revision_label')
        if fam in cited_override:
            cited = cited_override[fam]
            log('NEGATIVE CONTROL: cited revision of %s overridden to r%d' % (fam, cited))
        elif lab:
            line = rd(lab['file']).split('\n')[lab['line'] - 1]
            if lab['text'] not in line:
                failures.append('%s: revision label %r not found at %s:%d' % (fam, lab['text'], lab['file'], lab['line']))
            cited = lab['value']
        elif len(integrated) == 1:
            cited = recs[integrated[0]].get('revision')
        else:
            cited = None
            st['reason'] = 'no revision label and %d integrated records' % len(integrated)
        acc = a.get('accepting_record')
        r = recs.get(acc)
        why = []
        if r is None:
            why.append('accepting record %s absent' % acc)
        else:
            if r.get('task_id') != a['task_id']:
                why.append('record task %s differs' % r.get('task_id'))
            if r.get('verdict') != 'accept':
                why.append('verdict %s' % r.get('verdict'))
            if r.get('integrated_revision') is not True:
                why.append('not the integrated revision')
            if cited is None or r.get('revision') != cited:
                why.append('record revision r%s differs from cited revision r%s' % (r.get('revision'), cited))
            if r.get('independence') not in ('cross-provider', 'same-provider'):
                why.append('independence %r' % r.get('independence'))
            mr = a.get('merge_record')
            if mr:
                line = rd(mr['file']).split('\n')[mr['line'] - 1]
                m = re.search(r'pull/(\d+) @ ([0-9a-f]{7,40})', line)
                if not m:
                    why.append('no "PR @ sha" in merge line %s:%d' % (mr['file'], mr['line']))
                else:
                    if not str(r.get('pr') or '').endswith('/pull/' + m.group(1)):
                        why.append('PR #%s in merge line differs from record pr %s' % (m.group(1), r.get('pr')))
                    if not str(r.get('commit_sha') or '').startswith(m.group(2)):
                        why.append('merge-line SHA %s differs from record commit_sha' % m.group(2))
                    st['merge'] = 'PR #%s @ %s matches record (%s:%d)' % (m.group(1), m.group(2), mr['file'], mr['line'])
            else:
                st['merge'] = 'no merge line in the repository'
            acc_text = rd('%s/%s' % (mapping['records_dir'], acc))
            probs, st['unchanged'] = unchanged_checks(fam, a, acc_text, log)
            why += probs
            st['withheld'] = r.get('review') is None
            st['record'], st['rev'], st['commit'] = acc, r.get('revision'), r.get('commit_sha')
            st['level'] = 'REVIEWED-CROSS-PROVIDER' if r.get('independence') == 'cross-provider' else 'REVIEWED-SAME-PROVIDER'
        st['cited'], st['unlabelled'] = cited, (not lab and fam not in cited_override)
        if a.get('record_pending'):   # r3: no committed record yet; entries stay at their base status
            st['unlabelled'] = False
            why.append('record pending (%s)' % a['record_pending'])
        if why:
            st['reason'] = '; '.join(why)
        else:
            st['ok'] = True
        states[fam] = st
        log('artifact %-4s task %s cited r%s | accepting %s | %s%s | merge: %s | unchanged since review: %s'
            % (fam, a['task_id'], cited, acc, ('OK ' + st['level']) if st['ok'] else 'NOT VALID (' + st['reason'] + ')',
               ' | review text WITHHELD' if st['withheld'] else '', st.get('merge', '-'), st['unchanged']))
    return states, failures


def family_of(eid, mapping):
    for fam, a in mapping['artifacts'].items():
        if 'ids' in a:   # r3: several artifacts share one prefix; membership is explicit
            if eid in a['ids']:
                return fam
        elif eid.startswith(a['prefix']):
            return fam
    return None


def derive(eid, base, st, e):
    """Status allowed by rules (a)-(j), given the r1 status `base`."""
    if base == 'RETRACTED':
        return 'RETRACTED', 'rule (f)'
    if st is None or not st['ok']:
        return base, 'no valid accepting record'
    if st['withheld']:
        return base, 'rule (e): review text withheld'
    if e is None:
        return base, 'unmapped'
    vals = [m[1] for m in e['maps']]
    if 'unsupported' in vals:
        return 'UNREVIEWED · CONTESTED', 'rule (d): unsupported disposition'
    if not vals or e['coverage'] != 'full':
        return base, 'rule (d): coverage %s' % e['coverage']
    if any(v not in OK_VALUES for v in vals):
        return base, 'rule (d): %s' % ','.join(v for v in vals if v not in OK_VALUES)
    if 'CONTESTED' in base and not e.get('adjudicates'):
        return st['level'] + ' · CONTESTED', 'rule (g): contest not adjudicated'
    return st['level'], 'rules (a)-(c)' + (' and (g)' if 'CONTESTED' in base else '')


def map_table_rows(text):
    """r2 mapping table rows {ID: cells} after MAP_HEADING (and, r3, MAP_HEADING_R3), up to the next heading."""
    rows = {}
    found = False
    for head in (MAP_HEADING, MAP_HEADING_R3, MAP_HEADING_R4, MAP_HEADING_R6):
        i = text.find(head)
        if i < 0:
            continue
        found = True
        for line in text[i + len(head):].split('\n'):
            if line.startswith('#'):
                break
            if not line.startswith('| '):
                continue
            cells = [c.strip() for c in split_row(line)]
            if len(cells) == 5 and re.match(r'^[A-Z0-9]+-\d+$', cells[0]):
                rows.setdefault(cells[0], []).append(cells)
    return rows if found else None


def unlabelled_rows(text):
    """r2 revision: rows {ID: [note, ...]} of the two-column table after UNLAB_HEADING, up to the next heading."""
    i = text.find(UNLAB_HEADING)
    if i < 0:
        return None
    rows = {}
    for line in text[i + len(UNLAB_HEADING):].split('\n'):
        if line.startswith('#'):
            break
        if not line.startswith('| '):
            continue
        cells = [c.strip() for c in split_row(line)]
        if len(cells) == 2 and re.match(r'^[A-Z0-9]+-\d+$', cells[0]):
            rows.setdefault(cells[0], []).append(cells[1])
    return rows


def check_reviews(text, mapping, baseline, records, cited_override, log):
    failures = []
    # R10: status rule hash
    m = RULE_RE.search(text)
    if not m:
        failures.append('status-rule block not found in the register')
    else:
        h = hashlib.sha256(m.group(1).encode('utf-8')).hexdigest()
        if h != mapping['status_rule_sha256']:
            failures.append('status-rule block hash %s differs from the recorded %s (rule changed without a recorded amendment)'
                            % (h[:16], mapping['status_rule_sha256'][:16]))
        else:
            log('status rule: hash %s matches the value recorded before any r2 status change' % h[:16])
    meta = parse_meta(text)
    base_entries = baseline['entries']
    # R12: baseline integrity
    for i, (kind, status) in base_entries.items():
        if i not in meta:
            failures.append('r1 entry %s is missing from the register (deletion)' % i)
            continue
        if meta[i][0] != kind:
            failures.append('%s: kind changed from r1 %s to %s' % (i, kind, meta[i][0]))
        if status == 'RETRACTED' and meta[i][2] != 'RETRACTED':
            failures.append('%s: RETRACTED in r1 but now %s (rule f)' % (i, meta[i][2]))
    states, f2 = artifact_states(mapping, records, cited_override, log)
    failures += f2
    emap = mapping['entries']
    # validate mapping entries against the records
    for eid, e in emap.items():
        if eid not in meta:
            failures.append('mapping names absent entry %s' % eid)
            continue
        fam = family_of(eid, mapping)
        st = states.get(fam)
        rec = None
        if st and st['record']:
            rec = records.get(mapping['artifacts'][fam]['task_id'], {}).get(st['record'])
        disps = ((rec or {}).get('review') or {}).get('claim_dispositions') or []
        if e['maps'] and not disps:
            failures.append('%s: mapped to dispositions, but the accepting record has none available' % eid)
        for idx, val, quote in e['maps']:
            if not isinstance(idx, int) or idx < 0:   # r2 revision (finding D1-R2-06): no negative indexing
                failures.append('%s: disposition index %r is not a non-negative integer' % (eid, idx))
                continue
            if idx >= len(disps):
                if disps:
                    failures.append('%s: disposition [%d] does not exist' % (eid, idx))
                continue
            if disps[idx]['disposition'] != val:
                failures.append('%s: disposition [%d] is %r in the record, mapping says %r' % (eid, idx, disps[idx]['disposition'], val))
            if quote not in disps[idx]['statement']:
                failures.append('%s: quote not found in the statement of disposition [%d]: %r' % (eid, idx, quote[:60]))
        if e.get('adjudicates') and not any(e['adjudicates'] in disps[i]['statement'] for i, _, _ in e['maps'] if isinstance(i, int) and 0 <= i < len(disps)):
            failures.append('%s: adjudication quote not found in a mapped disposition statement' % eid)
        if e['coverage'] == 'full' and any(v == 'supported_with_caveats' for _, v, _ in e['maps']) and not e.get('caveat'):
            failures.append('%s: supported_with_caveats mapping without a carried caveat (rule c)' % eid)
    # derive statuses (rule i: equality)
    rows = map_table_rows(text)
    if rows is None:
        failures.append('register lacks the section %r' % MAP_HEADING)
        rows = {}
    derived = {}
    for eid, (kind, scope, status) in meta.items():
        base = base_entries.get(eid, [kind, None])[1]
        if base is None:   # new in r2: starts UNREVIEWED unless withdrawn
            base = 'RETRACTED' if status == 'RETRACTED' else 'UNREVIEWED'
        fam = family_of(eid, mapping)
        want, why = derive(eid, base, states.get(fam), emap.get(eid))
        derived[eid] = (base, want, why)
        if status != want:
            rel = 'EXCEEDS' if (RANK.get(status.split(' · ')[0], 0) > RANK.get(want.split(' · ')[0], 0)
                                or ('CONTESTED' in want and 'CONTESTED' not in status)) else 'differs from'
            failures.append('%s: status %r %s the rule outcome %r (%s)' % (eid, status, rel, want, why))
        # r2 revision (finding D1-R2-06): a withdrawn entry (r1 or new) may not carry disposition mappings,
        # so that marking a new entry RETRACTED cannot hide a mapped claim (rule f)
        if (status == 'RETRACTED' or base == 'RETRACTED') and emap.get(eid, {}).get('maps'):
            failures.append('%s: RETRACTED entry has disposition mappings in the mapping file (rule f)' % eid)
    # register mapping table must carry every mapping (record path, revision, commit prefix, dispositions, quotes)
    for eid, e in emap.items():
        if eid not in meta:
            continue
        fam = family_of(eid, mapping)
        st = states.get(fam) or {}
        r = rows.get(eid)
        if not r:
            failures.append('%s: no row in the register r2 mapping table' % eid)
            continue
        if len(r) > 1:
            failures.append('%s: %d rows in the register r2 mapping table' % (eid, len(r)))
        cells = r[0]
        base, want, _ = derived[eid]
        trans = '%s → %s' % ('—' if eid not in base_entries else base, meta[eid][2])
        if cells[1] != trans:
            failures.append('%s: mapping-table status cell %r, expected %r' % (eid, cells[1], trans))
        a = mapping['artifacts'][fam]
        for need in (a['accepting_record'], 'r%s' % st.get('rev'), (st.get('commit') or '????????')[:7]):
            if need not in cells[2]:
                failures.append('%s: mapping-table record cell lacks %r' % (eid, need))
        if st.get('unlabelled') and UNLABELLED_SHORT not in cells[2]:   # r2 revision (finding D1-R2-02)
            failures.append('%s: mapping-table record cell lacks %r (artifact has no revision label)' % (eid, UNLABELLED_SHORT))
        for idx, val, quote in e['maps']:
            if '[%d] %s' % (idx, val) not in cells[3] or quote not in cells[3]:
                failures.append('%s: mapping-table disposition cell lacks "[%d] %s" or its quote' % (eid, idx, val))
        if not cells[4].startswith(e['coverage']):
            failures.append('%s: mapping-table coverage cell does not start with %r' % (eid, e['coverage']))
        if e.get('caveat') and e['caveat'] not in cells[4]:
            failures.append('%s: caveat not carried into the register mapping row (rule c)' % eid)
    for eid in rows:
        if eid not in emap:
            failures.append('%s: row in the register r2 mapping table but not in the mapping file' % eid)
    # r2 revision (finding D1-R2-02): rule text 'Cited revision' requires each entry of an artifact without a
    # revision label to state that the artifact carries no label. One row per entry in UNLAB_HEADING.
    urows = unlabelled_rows(text)
    if urows is None:
        failures.append('register lacks the section %r' % UNLAB_HEADING)
        urows = {}
    n_unlab = 0
    for eid in meta:
        fam = family_of(eid, mapping)
        st = states.get(fam) or {}
        r = urows.get(eid, [])
        if st.get('unlabelled'):
            n_unlab += 1
            need = UNLABELLED_FMT % (st.get('cited'), mapping['artifacts'][fam]['accepting_record'])
            if len(r) != 1:
                failures.append('%s: %d rows in %r, expected 1 (artifact has no revision label)' % (eid, len(r), UNLAB_HEADING))
            elif need not in r[0]:
                failures.append('%s: unlabelled-artifact row lacks %r' % (eid, need))
        elif r:
            failures.append('%s: row in %r, but its artifact has a revision label' % (eid, UNLAB_HEADING))
    for eid in urows:
        if eid not in meta:
            failures.append('%s: row in %r names an absent entry' % (eid, UNLAB_HEADING))
    log('unlabelled-artifact statements: %d entries checked' % n_unlab)
    # per-record disposition -> entries summary
    for fam, st in states.items():
        if not st['record']:
            continue
        rec = records.get(mapping['artifacts'][fam]['task_id'], {}).get(st['record'])
        disps = ((rec or {}).get('review') or {}).get('claim_dispositions') or []
        parts = []
        for i, d in enumerate(disps):
            full = [k for k, e in emap.items() if e['coverage'] == 'full' and any(x[0] == i for x in e['maps']) and family_of(k, mapping) == fam]
            part = [k for k, e in emap.items() if e['coverage'] != 'full' and any(x[0] == i for x in e['maps']) and family_of(k, mapping) == fam]
            parts.append('[%d] %s -> %s%s' % (i, d['disposition'], ','.join(full) or 'no full mapping',
                                               (' (partial: %s)' % ','.join(part)) if part else ''))
        if parts:
            log('dispositions %s: %s' % (st['record'], ' | '.join(parts)))
    # before / after counts
    order = ['UNREVIEWED', 'UNREVIEWED · CONTESTED', 'REVIEWED-SAME-PROVIDER', 'REVIEWED-SAME-PROVIDER · CONTESTED',
             'REVIEWED-CROSS-PROVIDER', 'REVIEWED-CROSS-PROVIDER · CONTESTED', 'RETRACTED']
    def counts(pairs):
        c = {}
        for eid, s in pairs:
            fam = family_of(eid, mapping) or '?'
            c.setdefault(fam, {}).setdefault(s, 0)
            c[fam][s] += 1
            c.setdefault('ALL', {}).setdefault(s, 0)
            c['ALL'][s] += 1
        return c
    before = counts((i, s) for i, (k, s) in base_entries.items())
    after = counts((i, v[2]) for i, v in meta.items())
    log('STATUS COUNTS before (r1 baseline, %d entries) -> after (this register, %d entries)' % (len(base_entries), len(meta)))
    log('| Artifact | ' + ' | '.join(order) + ' | total |')
    for fam in list(mapping['artifacts']) + ['ALL']:
        b, a_ = before.get(fam, {}), after.get(fam, {})
        line = ('| %s | ' % fam + ' | '.join('%d → %d' % (b.get(s, 0), a_.get(s, 0)) for s in order)
                + ' | %d → %d |' % (sum(b.values()), sum(a_.values())))
        log(line)
        # r2 revision: the counts table quoted in the register header must equal the checker's output
        if '\n' + line + '\n' not in text:
            failures.append('register header does not quote the current counts line %r' % line)
    changed = sorted(eid for eid, (b, w, _) in derived.items() if eid in base_entries and meta[eid][2] != base_entries[eid][1])
    log('status changes vs r1: %d (%s)' % (len(changed), ', '.join(changed)))
    if 'The %d r1 entries whose status changed are' % len(changed) not in text:
        failures.append('register header does not state the current number of status changes (%d)' % len(changed))
    return failures


# ---------------------------------------------------------------- r5 revision 1: R15 crosswalk, R16 limit sentences
def report_items(path, verdict_head, negative_head):
    """R15: source items of a report, extracted from the report itself.
    verdict: every data row of the table in the section whose heading starts with verdict_head;
    negative: every top-level bullet of the section whose heading starts with negative_head;
    open: every line starting with '- **[OQ]**' anywhere in the report.  Returns {line_no: category}."""
    lines = rd(path).split('\n')
    items = {}
    sect = None
    for n, l in enumerate(lines, start=1):
        if l.startswith('## '):
            sect = 'v' if l.startswith(verdict_head) else ('n' if l.startswith(negative_head) else None)
            continue
        if l.startswith('- **[OQ]**'):
            items[n] = 'open'
        elif sect == 'v' and l.startswith('| ') and not (n < len(lines) and lines[n].startswith('|---')):
            items[n] = 'verdict'
        elif sect == 'n' and l.startswith('- '):
            items[n] = 'negative'
    return items


def report_items_rules(path, rules):
    """R15 for r6 (B4k step 3c and step 5): source items extracted from the report itself by rules.
    Each rule has a 'category', a 'section' (heading prefix; the section runs to the next heading of the same
    or higher level) and a 'match': 'table' (every data row of every table in the section; header and
    separator rows excluded) or a regular expression applied to each line of the section.
    Returns {line_no: category}; a line claimed by two rules is an error (raised, so the checker fails closed)."""
    lines = rd(path).split('\n')
    items = {}
    for rule in rules:
        head = rule['section']
        level = len(head) - len(head.lstrip('#'))
        inside = False
        hit = 0
        for n, l in enumerate(lines, start=1):
            if l.startswith('#'):
                lv = len(l) - len(l.lstrip('#'))
                if l.startswith(head):
                    inside = True
                    continue
                if inside and lv <= level:
                    inside = False
                continue
            if not inside:
                continue
            if rule['match'] == 'table':
                ok = (l.startswith('| ') and not l.startswith('|---')
                      and not (n < len(lines) and lines[n].startswith('|---')))
            else:
                ok = re.match(rule['match'], l) is not None
            if ok:
                if n in items:
                    raise ValueError('R15: %s:%d claimed by two extraction rules' % (path, n))
                items[n] = rule['category']
                hit += 1
        if hit == 0:
            raise ValueError('R15: extraction rule %r found no item in %s' % (rule, path))
    return items


def check_crosswalk(text, spec, log):
    """R15 (r5 revision, review R5-02): every source verdict, negative result and open question of the
    stage-2c/2d reports maps to exactly one register entry in the crosswalk table, and that entry cites it."""
    failures = []
    head = spec['heading']
    i = text.find(head)
    if i < 0:
        return ['R15: crosswalk heading %r missing' % head]
    rows = []
    for line in text[i + len(head):].split('\n'):
        if line.startswith('#'):
            break
        if line.startswith('| ') and not line.startswith('|---'):
            cells = [c.strip() for c in split_row(line)]
            if len(cells) == 4 and cells[0].startswith('`'):
                rows.append(cells)
    meta = parse_meta(text)
    src = {eid: source for (eid, claim, scope, source, raw) in parse_register(text)}
    cov = None
    for line in text.split('\n'):
        if line.startswith('| '):
            cells = [c.strip() for c in split_row(line)]
            if len(cells) == 5 and cells[0] == spec['family']:
                cov = set(x for c in cells[1:] for x in expand_ids(c))
    if cov is None:
        failures.append('R15: coverage-table row %s missing' % spec['family'])
        cov = set()
    expected = {}
    for rep in spec['reports']:
        base = os.path.basename(rep['file'])
        # r6: a report spec with 'rules' uses the rule-based extractor; r5 specs keep report_items unchanged
        items = (report_items_rules(rep['file'], rep['rules']) if 'rules' in rep
                 else report_items(rep['file'], rep['verdict_section'], rep['negative_section']))
        for n, cat in items.items():
            expected['%s:%d' % (base, n)] = (rep['file'], n, cat)
    seen = {}
    for cells in rows:
        loc, cat, label, eid = cells[0].strip('`'), cells[1], cells[2], cells[3]
        seen.setdefault(loc, []).append(eid)
        if loc not in expected:
            failures.append('R15: crosswalk row %s names no extracted source item' % loc)
            continue
        path, n, ecat = expected[loc]
        if cat != ecat:
            failures.append('R15: %s is a %s item, crosswalk says %s' % (loc, ecat, cat))
        if eid not in meta:
            failures.append('R15: %s maps to absent entry %s' % (loc, eid))
            continue
        if ecat == 'open' and meta[eid][0] != 'OPEN_QUESTION' and not label.startswith('answered'):
            failures.append('R15: open question %s maps to %s entry %s without being marked answered'
                            % (loc, meta[eid][0], eid))
        rng = [(int(a), int(b or a)) for a, b in
               re.findall(re.escape(os.path.basename(path)) + r':(\d+)(?:[–-](\d+))?', src.get(eid, ''))]
        if not any(a <= n <= b for a, b in rng):
            failures.append('R15: %s does not cite %s in its Source cell' % (eid, loc))
        if eid not in cov:
            failures.append('R15: destination %s of %s not named in the %s coverage-table row' % (eid, loc, spec['family']))
    for loc in sorted(expected):
        k = len(seen.get(loc, []))
        if k != 1:
            failures.append('R15: source item %s (%s) mapped %d times, expected exactly 1' % (loc, expected[loc][2], k))
    cats = {}
    for loc, (p, n, c) in expected.items():
        cats[c] = cats.get(c, 0) + 1
    log('R15: %d source items (%s), %d crosswalk rows' % (len(expected), ', '.join('%s=%d' % kv for kv in sorted(cats.items())),
                                                         len(rows)))
    return failures


SENT_SPLIT = re.compile(r'(?<=\.)\s+')


def limit_texts(text, spec):
    """R16: (label, text) for the claims of spec['entries'] and the r5 notes of spec['note_entries']."""
    out = []
    claims = {eid: claim for (eid, claim, scope, source, raw) in parse_register(text)}
    for eid in spec['entries']:
        out.append((eid, claims.get(eid, '')))
    head = spec['note_heading']
    i = text.find(head)
    if i >= 0:
        for line in text[i + len(head):].split('\n'):
            if line.startswith('#'):
                break
            if line.startswith('| '):
                cells = [c.strip() for c in split_row(line)]
                if len(cells) == 3 and cells[0] in spec['note_entries']:
                    out.append(('r5 note ' + cells[0], cells[1]))
    return out


def check_limit_sentences(text, spec, log):
    """R16 (r5 revision, review R5-01): in the r5 entries and r5 notes, (A) every sentence that carries a
    hold/fail/pass verdict word must be one of the approved sentences, so a contradictory verdict cannot be
    added beside the required wording; (B) no sentence may affirm a hold or a fail 'in the limit' without a
    negation, whether approved or not."""
    failures = []
    vword = re.compile(spec['verdict_word_re'], re.I)
    limit = re.compile(spec['limit_word_re'], re.I)
    neg = re.compile(spec['negator_re'], re.I)
    approved = set(spec['approved'])
    n_sent = n_verd = 0
    used = set()
    texts = limit_texts(text, spec)
    found = set(lbl for lbl, t in texts if t)
    for eid in spec['entries'] + ['r5 note ' + e for e in spec['note_entries']]:
        if eid not in found:
            failures.append('R16: %s not found' % eid)
    for lbl, t in texts:
        for s in SENT_SPLIT.split(t.strip()):
            n_sent += 1
            if not vword.search(s):
                continue
            n_verd += 1
            if s not in approved:
                failures.append('R16: %s: unapproved verdict sentence %r' % (lbl, s))
            else:
                used.add(s)
            if limit.search(s) and not neg.search(s):
                failures.append('R16: %s: sentence affirms a hold/fail in the limit: %r' % (lbl, s))
    for s in sorted(approved - used):
        failures.append('R16: approved sentence no longer present (stale): %r' % s)
    log('R16: %d sentences in %d texts, %d with verdict words, all approved and none affirming a limit hold/fail'
        % (n_sent, len(texts), n_verd) if not failures else 'R16: %d problems' % len(failures))
    return failures


def r6_texts(text, spec):
    """R18: (label, text) for the claims of the r6 entries and every section of the register whose heading
    contains one of spec['section_markers'] (the r6 revision note and the r6 note tables)."""
    out = []
    claims = {eid: claim for (eid, claim, scope, source, raw) in parse_register(text)}
    for eid in spec['entries']:
        out.append((eid, claims.get(eid)))
    lines = text.split('\n')
    for k, l in enumerate(lines):
        if l.startswith('#') and any(mk in l for mk in spec['section_markers']):
            level = len(l) - len(l.lstrip('#'))
            body = []
            for l2 in lines[k + 1:]:
                if l2.startswith('#') and len(l2) - len(l2.lstrip('#')) <= level:
                    break
                body.append(l2)
            out.append((l.strip('# ').strip(), '\n'.join(body)))
    return out


def check_r6_words(text, spec, log):
    """R18 (r6): (A) every required verdict word is present, exactly, in its entry's claim and on the cited
    report line, so step 5's words ONE-SIDED-DERIVED, REDUCED-TO-STATED-CONDITION and CONFIRMED (and step 3c's
    CERTIFIED / OUTSIDE) are kept verbatim; (B) in the r6 entries and r6 sections, no sentence may say that
    something is proven/established/stable or that the 1.9% bound holds/fails unless it carries a negation."""
    failures = []
    texts = r6_texts(text, spec)
    claims = dict(texts)
    for eid in spec['entries']:
        if not claims.get(eid):
            failures.append('R18: entry %s not found' % eid)
    for need in spec['required']:
        c = claims.get(need['entry']) or ''
        if need['word'] not in c:
            failures.append('R18: %s lacks the verdict word %r' % (need['entry'], need['word']))
        src = rd(need['file']).split('\n')[need['line'] - 1]
        if need.get('source_text', need['word']) not in src:
            failures.append('R18: %r not on %s:%d' % (need.get('source_text', need['word']), need['file'], need['line']))
    over = re.compile(spec['overclaim_re'], re.I)
    neg = re.compile(spec['negator_re'], re.I)
    n_sent = n_hit = 0
    for lbl, t in texts:
        for s in SENT_SPLIT.split((t or '').strip()):
            n_sent += 1
            hits = list(over.finditer(s))
            if hits:
                n_hit += 1
            for m in hits:
                # a proof/stability word must be negated in its own clause, before it (the text after the last
                # ',', ';' or ':' that precedes it); a negator elsewhere in the sentence does not count.
                # A 1.9% hold/fail sentence needs a negator anywhere in it.
                if m.group(1):
                    clause = re.split(r'[,;:]', s[:m.start()])[-1]
                    ok = neg.search(clause) is not None
                else:
                    ok = neg.search(s) is not None
                if not ok:
                    failures.append('R18: %s: sentence affirms proof, stability or a 1.9%% hold/fail: %r' % (lbl, s[:160]))
                    break
    found = [lbl for lbl, t in texts if t and lbl not in spec['entries']]
    if len(found) < spec.get('min_sections', 0):
        failures.append('R18: only %d r6 sections found, expected at least %d' % (len(found), spec['min_sections']))
    log('R18: %d verdict words checked; %d sentences in %d texts (%d r6 sections), %d with proof/stability/bound words, all negated'
        % (len(spec['required']), n_sent, len(texts), len(found), n_hit) if not failures else 'R18: %d problems' % len(failures))
    return failures


def r7_rows(text, heading):
    """R21 (r7): {ID: (verdict cell, note cell)} of the 3-column r7 per-entry table, up to the next heading."""
    i = text.find(heading)
    if i < 0:
        return None
    rows = {}
    for line in text[i + len(heading):].split('\n')[1:]:
        if line.startswith('#'):
            break
        if line.startswith('| '):
            cells = [c.strip() for c in split_row(line)]
            if len(cells) == 3 and re.match(r'^[A-Z0-9]+-\d+$', cells[0]):
                rows[cells[0]] = (cells[1], cells[2])
    return rows


def r8_rows_strict(text, heading):
    """R25 (r8, revision 1): like r7_rows, but also returns the IDs that occur more than once in the table, so a
    duplicate row cannot silently overwrite an earlier one. r7_rows itself is unchanged."""
    i = text.find(heading)
    if i < 0:
        return None, []
    rows, dups = {}, []
    for line in text[i + len(heading):].split('\n')[1:]:
        if line.startswith('#'):
            break
        if line.startswith('| '):
            cells = [c.strip() for c in split_row(line)]
            if len(cells) == 3 and re.match(r'^[A-Z0-9]+-\d+$', cells[0]):
                if cells[0] in rows:
                    dups.append(cells[0])
                rows[cells[0]] = (cells[1], cells[2])
    return rows, dups


B6V_TOKEN = re.compile(r'B6V:\s*\d+(?:\s*[–\-]\s*\d+)?')
# revision 2 (review F2): a complete citation expression is 'B6V:' plus one item (line or range) and any number of
# continuations ', item', '; item', ' and item' or ' & item'. Every listed item is expanded into its own token, so an
# appended line number ('B6V:13, 999') is a cited line and fails the exact-set test. A 'B6V:' mention that does not
# start a well-formed expression, or an expression glued to further characters ('B6V:13a', 'B6V:13.5', 'B6V:13-'),
# is reported as unparseable.
B6V_ITEM = r'\d+(?:\s*[–\-]\s*\d+)?'
B6V_SEP = r'\s*(?:,|;|&|\band\b)\s*'
B6V_EXPR = re.compile(r'B6V:\s*(' + B6V_ITEM + r'(?:' + B6V_SEP + B6V_ITEM + r')*)')


def b6v_citations(note):
    """R25 (r8, revision 2): all B6V line tokens of a note, and the unparseable B6V citation fragments."""
    toks, bad, starts = set(), [], set()
    for m in B6V_EXPR.finditer(note):
        starts.add(m.start())
        if re.match(r'[0-9A-Za-z–\-]|\.\d', note[m.end():m.end() + 2]):
            bad.append(note[m.start():m.end() + 6])
        for it in re.split(B6V_SEP, m.group(1)):
            toks.add('B6V:' + re.sub(r'\s+', '', it).replace('-', '–'))
    for m in re.finditer(r'B6V\s*[:0-9]', note):
        if m.start() not in starts:
            bad.append(note[m.start():m.start() + 20])
    return toks, bad


def tr_section(text, head):
    i = text.find('\n' + head)
    if i < 0:
        return None
    rest = text[i + 1:]
    m = re.search(r'\n#{2,3} ', rest[len(head):])
    return rest if not m else rest[:len(head) + m.start()]


def check_r7(text, spec, status_base, log):
    """R20-R22 (r7). R20: every register status equals the r6 baseline. R21: every r7 note carries its exact
    verdict word, the word is on the cited line of the verification report, the note cites that line, and the
    required correction phrases are present. R22: 'factor one' is never asserted (each occurrence is negated in
    its sentence, or sits in a 7-cell row whose Reviews cell withdraws it); required/forbidden TR wording."""
    failures = []
    cur = {}
    for line in text.split('\n'):
        if line.startswith('| '):
            cells = split_row(line)
            eid = cells[0].strip().strip('*') if len(cells) == 7 else ''
            if re.match(r'^[A-Z0-9]+(-[A-Za-z0-9]+)+$', eid):
                cur[eid] = cells[5].strip()
    for eid, st in sorted(status_base.items()):
        if cur.get(eid) != st:
            failures.append('R20: %s status %r differs from the r6 baseline %r' % (eid, cur.get(eid), st))
    log('R20: %d of %d statuses equal the r6 baseline' % (len(status_base) - len(failures), len(status_base)))
    n0 = len(failures)
    rows = r7_rows(text, spec['r7_heading'])
    if rows is None:
        failures.append('R21: r7 per-entry table not found')
        rows = {}
    head = text[text.find(spec['r7_heading']):] if spec['r7_heading'] in text else ''
    for src in spec['sources']:
        if src not in head[:2000]:
            failures.append('R21: r7 notes do not cite %s' % src)
    for need in spec['required']:
        eid = need['entry']
        if eid not in rows:
            failures.append('R21: r7 note of %s missing' % eid)
            continue
        verdict, note = rows[eid]
        if verdict != need['word']:
            failures.append('R21: %s verdict %r is not exactly %r' % (eid, verdict, need['word']))
        src = rd(need['file']).split('\n')[need['line'] - 1]
        if need.get('source_text', '| %s |' % need['word']) not in src:
            failures.append('R21: %r not on %s:%d' % (need.get('source_text', need['word']), need['file'], need['line']))
        if need['cite'] not in note:
            failures.append('R21: %s note does not cite %s' % (eid, need['cite']))
        for extra in need.get('also', []):
            # r7 revision (R7-REV-05): an additional cited line (e.g. the line naming the affected entry) must carry
            # its source text and be cited by the note; the verdict word itself is checked on need['line'] above.
            xsrc = rd(extra.get('file', need['file'])).split('\n')[extra['line'] - 1]
            if extra['source_text'] not in xsrc:
                failures.append('R21: %r not on %s:%d' % (extra['source_text'], extra.get('file', need['file']),
                                                         extra['line']))
            if extra['cite'] not in note:
                failures.append('R21: %s note does not cite %s' % (eid, extra['cite']))
        for ph in need.get('phrases', []):
            if ph not in note:
                failures.append('R21: %s note lacks %r' % (eid, ph))
    log('R21: %d r7 notes checked (verdict words, source lines, citations, correction phrases)' % len(spec['required'])
        if len(failures) == n0 else 'R21: %d problems' % (len(failures) - n0))
    n0 = len(failures)
    f1 = re.compile(spec['factor_one_re'], re.I)
    negr = re.compile(spec['factor_one_negator_re'])
    csplit = re.compile(spec['factor_one_clause_split_re'])
    n_occ = 0
    for path in spec['factor_one_files']:
        body = text if path.endswith('CLAIMS_REGISTER.md') else rd(path)
        for line in body.split('\n'):
            if not f1.search(line):
                continue
            cells = split_row(line) if line.startswith('| ') else []
            withdrawn = len(cells) == 7 and re.search(r'factor one.{0,3} withdrawn', cells[6]) is not None
            for s in SENT_SPLIT.split(line):
                # r7 revision (R7-REV-03): the negator must stand in the same clause as the match, so an unrelated
                # 'not' elsewhere in the sentence cannot whitelist an asserted factor-one / 'equals S exactly' claim.
                for c in csplit.split(s):
                    if f1.search(c):
                        n_occ += 1
                        if not (withdrawn or negr.search(c)):
                            failures.append('R22: %s asserts the factor-one equality: %r' % (path, c.strip()[:160]))
    tr = rd('publication/2026-12/TECHNICAL_REPORT.md')
    for head_, ph in spec['tr_required']:
        sec = tr_section(tr, head_)
        if sec is None or ph not in sec:
            failures.append('R22: technical report %s lacks %r' % (head_, ph))
    for head_, ph in spec['tr_forbidden']:
        sec = tr_section(tr, head_) or ''
        if ph in sec:
            failures.append('R22: technical report %s still says %r' % (head_, ph))
    log('R22: %d factor-one occurrences, all negated or withdrawn; %d required and %d forbidden TR phrases checked'
        % (n_occ, len(spec['tr_required']), len(spec['tr_forbidden'])) if len(failures) == n0
        else 'R22: %d problems' % (len(failures) - n0))
    return failures


def check_r8(text, spec, status_base, log, r9_new=()):
    """R24-R26 (r8). R24: every register status equals the r7 baseline. R25: the r8 per-entry table holds exactly
    the verified B6 cells; every note carries its exact verdict word, the word is on the cited line of the B6
    verification report, the note cites that line and every additional supporting line (whose text is checked),
    and the required correction phrases are present. R26: required/forbidden wording in TR sections and U7 rows,
    in every article sentence citing a listed entry, and forbidden tokens anywhere in the technical report and
    article."""
    failures = []
    cur = {}
    for line in text.split('\n'):
        if line.startswith('| '):
            cells = split_row(line)
            eid = cells[0].strip().strip('*') if len(cells) == 7 else ''
            if re.match(r'^[A-Z0-9]+(-[A-Za-z0-9]+)+$', eid):
                if eid in cur:
                    failures.append('R24: register row %s occurs more than once' % eid)
                cur[eid] = cells[5].strip()
    for eid, st in sorted(status_base.items()):
        if cur.get(eid) != st:
            failures.append('R24: %s status %r differs from the r7 baseline %r' % (eid, cur.get(eid), st))
    for eid in sorted(set(cur) - set(status_base) - set(r9_new)):   # r9: only the declared r9 rows are exempt
        failures.append('R24: %s is not in the r7 baseline (r8 adds no entry; not a declared r9 row)' % eid)
    log('R24: %d of %d statuses equal the r7 baseline' % (len(status_base) - len(failures), len(status_base)))
    n0 = len(failures)
    rows, dups = r8_rows_strict(text, spec['r8_heading'])
    if rows is None:
        failures.append('R25: r8 per-entry table not found')
        rows = {}
    for eid in dups:
        failures.append('R25: r8 table has more than one note for %s' % eid)
    head = text[text.find(spec['r8_heading']):] if spec['r8_heading'] in text else ''
    for src in spec['sources']:
        if src not in head[:2000]:
            failures.append('R25: r8 notes do not cite %s' % src)
    want = set(n['entry'] for n in spec['required'])
    for extra in sorted(set(rows) - want):
        failures.append('R25: r8 table has a note for %s, which the verification does not check' % extra)
    for need in spec['required']:
        eid = need['entry']
        if eid not in rows:
            failures.append('R25: r8 note of %s missing' % eid)
            continue
        verdict, note = rows[eid]
        if verdict != need['word']:
            failures.append('R25: %s verdict %r is not exactly %r' % (eid, verdict, need['word']))
        src = rd(need['file']).split('\n')[need['line'] - 1]
        if not src.startswith('| %s | %s |' % (eid, need['word'])):
            failures.append('R25: %r not on %s:%d' % ('| %s | %s |' % (eid, need['word']), need['file'], need['line']))
        if not re.search(re.escape(need['cite']) + r'(?![0-9])', note):
            failures.append('R25: %s note does not cite %s' % (eid, need['cite']))
        for extra in need.get('also', []):
            xsrc = rd(extra.get('file', need['file'])).split('\n')[extra['line'] - 1]
            if extra['source_text'] not in xsrc:
                failures.append('R25: %r not on %s:%d' % (extra['source_text'], extra.get('file', need['file']),
                                                         extra['line']))
            if not re.search(re.escape(extra['cite']) + r'(?![0-9])', note):
                failures.append('R25: %s note does not cite %s' % (eid, extra['cite']))
        # revision 1: the complete set of B6V citation tokens must equal the expected set (verdict line plus
        # every supporting line), so a changed, widened or added citation fails even if the expected one remains
        want_cites = set([need['cite']] + [x['cite'] for x in need.get('also', [])])
        got_cites, bad_cites = b6v_citations(note)
        for c in bad_cites:
            failures.append('R25: %s note has an unparseable B6V citation %r' % (eid, c))
        for c in sorted(got_cites - want_cites):
            failures.append('R25: %s note cites %s, which its spec does not list' % (eid, c))
        for c in sorted(want_cites - got_cites):
            failures.append('R25: %s note lacks the exact citation token %s' % (eid, c))
        for ph in need.get('phrases', []):
            if ph not in note:
                failures.append('R25: %s note lacks %r' % (eid, ph))
        for ph in need.get('forbid', []):
            if ph in note:
                failures.append('R25: %s note still says %r' % (eid, ph))
    log('R25: %d r8 notes checked (exact set, verdict words, source lines, citations, correction phrases)'
        % len(spec['required']) if len(failures) == n0 else 'R25: %d problems' % (len(failures) - n0))
    n0 = len(failures)
    trp = 'publication/2026-12/TECHNICAL_REPORT.md'
    arp = 'publication/2026-12/POPULAR_SCIENCE_ARTICLE.md'
    tr = rd(trp)
    for head_, req, forb in spec['tr_sections']:
        sec = tr_section(tr, head_)
        if sec is None:
            failures.append('R26: technical report section %r not found' % head_)
            continue
        for ph in req:
            if ph not in sec:
                failures.append('R26: technical report %s lacks %r' % (head_, ph))
        for ph in forb:
            if ph in sec:
                failures.append('R26: technical report %s still says %r' % (head_, ph))
    for rid, req, forb in spec['tr_rows']:
        rl = [l for l in tr.split('\n') if l.startswith('| %s |' % rid)]
        if len(rl) != 1:
            failures.append('R26: technical report row %s found %d times' % (rid, len(rl)))
            continue
        for ph in req:
            if ph not in rl[0]:
                failures.append('R26: technical report row %s lacks %r' % (rid, ph))
        for ph in forb:
            if ph in rl[0]:
                failures.append('R26: technical report row %s still says %r' % (rid, ph))
    art = rd(arp)
    n_art = 0
    seen = set()
    for para in art.split('\n'):
        for s in SENT_SPLIT.split(para):
            for eid, (req, forb) in sorted(spec['article_cites'].items()):
                if not re.search(re.escape(eid) + r'(?![0-9])', s):
                    continue
                n_art += 1
                for ph in req:
                    if ph in s:
                        seen.add((eid, ph))
                for ph in forb:
                    if ph in s:
                        failures.append('R26: article sentence citing %s still says %r' % (eid, ph))
                # revision 1: rules that every sentence citing the entry must meet, also for entries the article
                # does not cite today, so a newly introduced citation needs the corrected qualification
                each = spec.get('article_each', {}).get(eid, {})
                for ph in each.get('require', []):
                    if ph not in s:
                        failures.append('R26: article sentence citing %s lacks %r: %s' % (eid, ph, s[:120]))
                for ph in each.get('forbid', []):
                    if ph.lower() in s.lower():
                        failures.append('R26: article sentence citing %s says %r: %s' % (eid, ph, s[:120]))
                for trig, ph in each.get('if_contains', []):
                    if trig in s and ph not in s:
                        failures.append('R26: article sentence citing %s says %r without %r' % (eid, trig, ph))
    # revision 2 (review F3): a sentence (article) or tagged line (technical report) citing the entry that asserts
    # suppression must carry the displayed-comparison qualification and must not generalise it
    n_sup = 0
    for eid, sr in sorted(spec.get('suppression_rules', {}).items()):
        units = [('article sentence', s) for para in art.split('\n') for s in SENT_SPLIT.split(para)
                 if re.search(re.escape(eid) + r'(?![0-9])', s)]
        units += [('technical report line %d' % (i + 1), l) for i, l in enumerate(tr.split('\n'))
                  if re.search(r'\[reg(?:-unrev)?:[^\]]*' + re.escape(eid) + r'(?![0-9])', l)]
        for where, u in units:
            if not re.search(sr['trigger'], u):
                continue
            n_sup += 1
            for ph in sr['require']:
                if ph not in u:
                    failures.append('R26: %s citing %s asserts suppression without %r: %s' % (where, eid, ph, u[:120]))
            rest = u
            for ex in sr.get('exempt', []):
                rest = rest.replace(ex, '')
            for m in re.finditer(sr['generaliser'], rest):
                failures.append('R26: %s citing %s generalises the suppression with %r: %s'
                                % (where, eid, m.group(0), u[:120]))
    log('R26 (rev2): %d sentences or lines citing an entry with a suppression rule assert suppression' % n_sup)
    for eid in sorted(spec.get('article_each', {})):
        if eid not in spec['article_cites']:
            failures.append('R26: article_each lists %s, which article_cites does not' % eid)
    for eid, (req, forb) in sorted(spec['article_cites'].items()):
        for ph in req:
            # the corrected wording must stand in a sentence that cites the entry
            if (eid, ph) not in seen:
                failures.append('R26: no article sentence citing %s says %r' % (eid, ph))
    n_tok = 0
    for path in spec['forbidden_tokens']['files']:
        body = tr if path == trp else (art if path == arp else rd(path))
        for pat in spec['forbidden_tokens']['tokens']:
            for m in re.finditer(pat, body):
                n_tok += 1
                ln = body.count('\n', 0, m.start()) + 1
                failures.append('R26: %s:%d contains the withdrawn token %r' % (path, ln, m.group(0)))
    log('R26: %d TR sections, %d TR rows, %d article sentences citing listed entries, %d forbidden-token hits'
        % (len(spec['tr_sections']), len(spec['tr_rows']), n_art, n_tok) if len(failures) == n0
        else 'R26: %d problems' % (len(failures) - n0))
    return failures


def check_r9(text, spec, log):
    """R27-R28 (r9). R27: every row of the unedited r8 register keeps its status (r8_status_baseline.json); the
    rows added in r9 are exactly the declared ones and each has the declared status; each declared row's
    Reviews cell names its provenance note. R28: Section 6 of the technical report lies between its markers;
    every [reg: ID; KIND; STATUS] tag there quotes the register exactly; every declared r9 row is cited there;
    the N3 scope sentence is present."""
    failures = []
    with open(R8_STATUS, encoding='utf-8') as fh:
        base = json.load(fh)['status']
    file_sha(os.path.relpath(R8_STATUS, ROOT))   # r9 rev1 (review F-04): log the repo-relative path only
    cur, kind = {}, {}
    for line in text.split('\n'):
        if line.startswith('| '):
            cells = split_row(line)
            eid = cells[0].strip().strip('*') if len(cells) == 7 else ''
            if re.match(r'^[A-Z0-9]+(-[A-Za-z0-9]+)+$', eid):
                cur[eid] = (cells[5].strip(), cells[6].strip())
                kind[eid] = cells[2].strip()
    n_ok = 0
    for eid, st in sorted(base.items()):
        if eid not in cur or cur[eid][0] != st:
            failures.append('R27: %s status %r differs from the r8 baseline %r' % (eid, cur.get(eid, (None,))[0], st))
        else:
            n_ok += 1
    new = set(cur) - set(base)
    want = set(spec['r9_new_ids'])
    for eid in sorted(new - want):
        failures.append('R27: %s is new but not a declared r9 row' % eid)
    for eid in sorted(want - new):
        failures.append('R27: declared r9 row %s is missing' % eid)
    for eid in sorted(new & want):
        if cur[eid][0] != spec['r9_new_status']:
            failures.append('R27: r9 row %s has status %r, not %r' % (eid, cur[eid][0], spec['r9_new_status']))
        note = 'PN-E2S-R9' if eid.startswith('E2S-') else 'PN-C1N-R9'
        if note not in cur[eid][1]:
            failures.append('R27: r9 row %s does not name %s' % (eid, note))
    log('R27: %d of %d r8 statuses unchanged; %d declared r9 rows present' % (n_ok, len(base), len(new & want)))
    n0 = len(failures)
    tr = rd(TECH_REPORT)
    b, e = spec['r9_section6_markers']
    if tr.count(b) != 1 or tr.count(e) != 1 or tr.find(b) > tr.find(e):
        failures.append('R28: Section 6 markers missing or out of order in %s' % TECH_REPORT)
    else:
        sec = tr[tr.find(b):tr.find(e)]
        tags = re.findall(r'\[reg: ([^\]]+)\]', sec)
        cited = set()
        for tg in tags:
            for part in tg.split(' · '):
                f = [x.strip() for x in part.split(';')]
                if len(f) != 3:
                    failures.append('R28: malformed tag %r' % part)
                    continue
                eid, kd, st = f
                cited.add(eid)
                if eid not in cur:
                    failures.append('R28: tag names absent entry %s' % eid)
                elif kind[eid] != kd or cur[eid][0] != st:
                    failures.append('R28: tag %r does not quote the register (%s; %s)' % (part, kind[eid], cur[eid][0]))
        for eid in sorted(want - cited):
            failures.append('R28: declared r9 row %s is not cited in Section 6' % eid)
        if 'nothing in this section bears on M-FLS' not in sec:
            failures.append('R28: Section 6 lacks the N3 scope sentence')
        log('R28: %d register tags in Section 6 checked' % len(tags))
    log('R27/R28: %d problems' % len(failures))
    return failures


def md_heading(line):
    """r10 r3 (PREREG_R10_ADDENDUM_R3.md section 2, review F1): True iff the line opens a CommonMark ATX heading:
    at most three leading spaces, 1-6 '#', then a space, a tab or the end of the line. '#6 | ...' and a
    four-space-indented '## ...' are not headings."""
    return re.match(r'^ {0,3}#{1,6}(?:[ \t]|$)', line) is not None


MD_BREAK_RE = r'^ {0,3}(?:#{1,6}(?:[ \t]|$)|\||```|~~~|<|(?:[-*_=][ \t]*){3,}$|=+[ \t]*$)'
MD_ITEM_RE = r'^[ \t]*(?:[-*+]|\d{1,9}[.)])(?:[ \t]+|$)'


def md_blocks(text):
    """r10 r3 (PREREG_R10_ADDENDUM_R3.md section 2, review F2): logical Markdown blocks [(first line, last line,
    joined text)]. Blockquote markers are stripped; a blank line ends a block; a heading, a line starting with '|',
    a fence, a thematic break / setext underline or a line starting with '<' is a block of its own; a list-item
    marker starts a new block; any other line is a soft-wrapped continuation joined with one space. Whitespace runs
    are collapsed. An approximation of CommonMark paragraph continuation (see the addendum, section 5)."""
    out, cur, first = [], [], 0

    def flush(last):
        if cur:
            out.append((first, last, re.sub(r'\s+', ' ', ' '.join(cur)).strip()))
            cur.clear()

    for k, raw in enumerate(text.split('\n'), 1):
        s = re.sub(r'^ {0,3}(?:>[ \t]?)+', '', raw)
        if not s.strip():
            flush(k - 1)
            continue
        if re.match(MD_BREAK_RE, s):
            flush(k - 1)
            out.append((k, k, re.sub(r'\s+', ' ', s).strip()))
            continue
        if re.match(MD_ITEM_RE, s) or not cur:
            flush(k - 1)
            first = k
        cur.append(s.strip())
    flush(len(text.split('\n')))
    return out


SENT_RE = r'(?<=[.;])\s+|(?<=[?!])\s*'


def sentences(text):
    """r10 r4 (PREREG_R10_ADDENDUM_R4.md section 2, review F2): the one sentence splitter of R31, R31a, R31b and R31d.
    A boundary follows '.' or ';' plus whitespace, or directly follows '?' or '!', so a question or exclamation that
    names the premise cannot qualify a separate unconditional sentence. (Before r4: '.;' in R31/R31a/R31d, '.;?'
    in R31b, each requiring whitespace.)"""
    return [x for x in re.split(SENT_RE, text) if x]


def md_heading_level(line):
    """r10 r4 (review F1): the ATX level (1-6) of a real Markdown heading line, else 0."""
    m = re.match(r'^ {0,3}(#{1,6})(?:[ \t]|$)', line)
    return len(m.group(1)) if m else 0


def section_end(line, level):
    """r10 r4 (review F1): True iff the line ends a section opened by a heading of the given level, i.e. it is a
    real ATX heading of that level or higher (fewer '#'). Deeper headings stay inside the section."""
    k = md_heading_level(line)
    return 0 < k <= level


def check_r31d(tr, ts, log):
    """R31d (r10 r3, review F2): the R31/R31a/R31b lexical guards applied again to each logical Markdown block of
    the technical report, so that a soft line break cannot separate the scope, the attribution or a forbidden
    phrase. The physical-line R31/R31a/R31b loops in check_r10 are unchanged."""
    failures = []
    n_blk = n_multi = n_attr = n_pre = 0
    for a, b, blk in md_blocks(tr):
        n_blk += 1
        n_multi += b > a
        where = 'lines %d-%d' % (a, b) if b > a else 'line %d' % a
        for rx in ts['forbidden_re']:
            m = re.search(rx, blk)
            if m:
                failures.append('R31d: technical report block at %s says %r' % (where, m.group(0)))
        for sent in sentences(blk):
            if re.search(ts['presup_re'], sent):
                n_pre += 1
                for cl in re.split(r',\s+', sent):
                    if re.search(ts['presup_re'], cl) and not re.search(ts['presup_affirm_re'], cl):
                        failures.append('R31d: block at %s presupposes cluster correspondence unconditionally: %s'
                                        % (where, cl[:140]))
                for rx in ts['deny_re']:
                    if re.search(rx, sent):
                        failures.append('R31d: block at %s denies the cluster-correspondence premise: %s'
                                        % (where, sent[:140]))
        if not re.search(ts['attribution_scope_re'], blk):
            continue
        for sent in sentences(blk):
            plain = re.search(ts['attribution_re'], sent, re.I)
            if plain or re.search(ts['attribution_ext_re'], sent, re.I):
                n_attr += 1
                if not re.search(ts['affirm_re'], sent):
                    failures.append('R31d: block at %s attributes without an affirmative conditional on the '
                                    'cluster-correspondence premise: %s' % (where, sent[:140]))
                if plain and ts['attribution_need'] not in sent:
                    failures.append('R31d: block at %s attributes the FAIL without the %s: %s'
                                    % (where, ts['attribution_need'], sent[:140]))
                for rx in ts['deny_re']:
                    if re.search(rx, sent):
                        failures.append('R31d: block at %s denies the cluster-correspondence premise: %s'
                                        % (where, sent[:140]))
    log('R31d (r3): %d logical blocks (%d soft-wrapped over several lines); %d attribution and %d presupposition '
        'sentences, all conditional' % (n_blk, n_multi, n_attr, n_pre)
        if not failures else 'R31d: %d problems' % len(failures))
    return failures


ARTICLE = 'publication/2026-12/POPULAR_SCIENCE_ARTICLE.md'
R31E_FORBIDDEN = [
    # r10 r4 (PREREG_R10_ADDENDUM_R4.md section 2): superseded wording that the step-3c verification marks
    # MISSING-PREMISE (archive-matrix identity, V3C:6; split type of a particular pair, V3C:5 and V3C:9)
    r'on the same finite matrix',
    r'reported as another type',
    r'attributable to the routine on that one matrix',
    r'is a `dgeev` value on the bit-identical matrix',
    r'attributable to a `dgeev` split-type error on (?:this|that) (?:exact )?(?:exported )?matrix',
]
R31E_ARTICLE_REQUIRE = [
    # r4: the corrected article sentences (lines 53 and 79) keep their caveats; see D1_R10_REPORT.md section 12
    'located exactly on a rebuilt matrix not shown to be identical',
    'blaming it on one computed pair would need an unshown match with that eigenvalue',
]


def check_r31e(log):
    """R31e (r10 r4, PREREG_R10_ADDENDUM_R4.md section 2): grep for the superseded archive-identity and split-type
    wording in every physical line and every logical Markdown block of the technical report and the article; the
    corrected article sentences must keep their caveats."""
    failures = []
    n = 0
    for path in (TECH_REPORT, ARTICLE):
        text = rd(path)
        units = [('line %d' % k, l) for k, l in enumerate(text.split('\n'), 1)]
        units += [('block at lines %d-%d' % (a, b), blk) for a, b, blk in md_blocks(text)]
        for where, u in units:
            n += 1
            for rx in R31E_FORBIDDEN:
                m = re.search(rx, u)
                if m:
                    failures.append('R31e: %s %s says %r' % (os.path.basename(path), where, m.group(0)))
    art = rd(ARTICLE)
    for ph in R31E_ARTICLE_REQUIRE:
        if art.count(ph) != 1:
            failures.append('R31e: article contains %r %d times, not once' % (ph, art.count(ph)))
    log('R31e (r4): %d forbidden patterns, 0 hits in %d lines and logical blocks of the technical report and the '
        'article; %d required article caveats present' % (len(R31E_FORBIDDEN), n, len(R31E_ARTICLE_REQUIRE))
        if not failures else 'R31e: %d problems' % len(failures))
    return sorted(set(failures))


def r10_rows(text, heading):
    """R30 (r10): occurrences of the heading, and [(item, entry cell, verdict, locator, note)] of the 5-column
    r10 table up to the next heading. Duplicates are kept, so they can be detected."""
    n = text.count(heading)
    i = text.find(heading)
    if i < 0:
        return n, []
    rows = []
    lev = md_heading_level(heading)
    for line in text[i + len(heading):].split('\n')[1:]:
        if section_end(line, lev):   # r10 r4 (review F1): deeper headings stay in the section; r3: md_heading(line)
            break
        if line.startswith('| '):
            cells = [c.strip() for c in split_row(line)]
            if len(cells) == 5 and re.match(r'^(S3C-\d+|W\d+)$', cells[0]):
                rows.append(tuple(cells))
    return n, rows


def r10_source_verdict(spec):
    """R30 (r10): the verdict word parsed from the cited verification line, or None if the line does not name
    the declared entry. csv: field 2, with field 1 equal to source_id; md: the bold third table cell, the
    line naming every declared entry in backticks."""
    lines = rd(spec['file']).split('\n')
    if not 1 <= spec['line'] <= len(lines):
        return None
    ln = lines[spec['line'] - 1]
    if spec['format'] == 'csv':
        f = ln.split(',', 3)
        return f[1] if len(f) == 4 and f[0] == spec['source_id'] else None
    cells = [c.strip() for c in ln.strip().strip('|').split('|')]
    if len(cells) < 4 or not all('`%s`' % e in cells[1] for e in spec['entries']):
        return None
    m = re.match(r'^\*\*([^*]+)\*\*$', cells[2])
    return m.group(1) if m else None


CLAIM_HEADER = ['ID', 'Claim', 'Kind', 'Scope', 'Source', 'Status', 'Reviews / PRs']
R10_HEADER = ['Item', 'Entry', 'Verdict (exact)', 'Verdict line', 'r10 note']
R29A_ID_RE = r'^[A-Z0-9]+(-[A-Za-z0-9]+)+$'
DELIM_RE = r'^:?-+:?$'


def norm_id(cell):
    """R29a (r10 r2): a first cell normalised for ID recognition: NFKC, Unicode dashes -> '-', whitespace, '*' and
    backticks stripped."""
    s = unicodedata.normalize('NFKC', cell)
    for d in '‐‑‒–—―−﹣－':
        s = s.replace(d, '-')
    return s.strip().strip('*`').strip()


def table_body(lines, start, ncols):
    """R29a/R30b (r10 r2): the line indices of a GFM table body after the header at `start`: the delimiter row is
    lines[start+1]; the body runs to the first blank line or heading. Returns (delimiter ok, [body indices])."""
    ok = start + 1 < len(lines)
    if ok:
        d = [c.strip() for c in split_row(lines[start + 1])]
        ok = len(d) == ncols and all(re.match(DELIM_RE, c) for c in d)
    body = []
    j = start + 2
    while j < len(lines) and lines[j].strip() and not md_heading(lines[j]):   # r3 (F1): was lstrip().startswith('#')
        body.append(j)
        j += 1
    return ok, body


def canonical_row(line, ncols):
    """R29a/R30b (r10 r2): canonical source form `| c1 | ... | cn |` with exactly n cells."""
    return line.startswith('| ') and line.endswith(' |') and len(split_row(line)) == ncols


def check_r29a(text, base, log):
    """R29a (r10 r2, PREREG_R10_ADDENDUM_R2.md section 2): whitespace-independent structure of the claim table."""
    failures = []
    lines = text.split('\n')
    heads = [i for i, l in enumerate(lines) if '|' in l and [c.strip() for c in split_row(l)] == CLAIM_HEADER]
    if len(heads) != 1:
        failures.append('R29a: claim-table header found %d times' % len(heads))
        log('R29a: %d problems' % len(failures))
        return failures
    ok, body = table_body(lines, heads[0], 7)
    if not ok:
        failures.append('R29a: claim-table delimiter row malformed')
    seen = {}
    for j in body:
        l = lines[j]
        cells = split_row(l)
        eid = norm_id(cells[0]) if cells else ''
        if not canonical_row(l, 7):
            failures.append('R29a: claim-table line %d is not a canonical 7-cell row: %r' % (j + 1, l[:60]))
            continue
        if eid not in base:
            failures.append('R29a: claim-table line %d has ID %r, not in the r9 baseline' % (j + 1, eid))
            continue
        seen[eid] = seen.get(eid, 0) + 1
        if cells[5].strip() != base[eid]:
            failures.append('R29a: %s status %r differs from the r9 baseline %r' % (eid, cells[5].strip(), base[eid]))
    for eid in sorted(e for e, k in seen.items() if k > 1):
        failures.append('R29a: claim-table ID %s occurs %d times' % (eid, seen[eid]))
    for eid in sorted(set(base) - set(seen)):
        failures.append('R29a: r9 baseline ID %s has no canonical claim-table row' % eid)
    inside = set(body) | {heads[0], heads[0] + 1}
    n_out = 0
    for i, l in enumerate(lines):
        if i in inside or '|' not in l:
            continue
        cells = split_row(l)
        if len(cells) >= 6 and re.match(R29A_ID_RE, norm_id(cells[0])):
            n_out += 1
            failures.append('R29a: line %d outside the claim table looks like a claim row (%d cells, ID %r)'
                            % (i + 1, len(cells), norm_id(cells[0])))
    log('R29a (r2): claim table has %d body lines, %d distinct baseline IDs, %d claim-like lines outside it'
        % (len(body), len(seen), n_out) if not failures else 'R29a: %d problems' % len(failures))
    return failures


def check_r30b(text, spec, log):
    """R30b (r10 r2, PREREG_R10_ADDENDUM_R2.md section 2): the r10 table holds exactly the declared rows in canonical
    5-cell form and no other pipe line occurs in the r10 section."""
    failures = []
    i = text.find(spec['r10_heading'])
    if i < 0:
        return ['R30b: r10 heading missing']
    lines = text[i:].split('\n')
    lev = md_heading_level(lines[0])   # r4 (F1): the section ends only at a heading of level <= the r10 heading's
    end = next((k for k in range(1, len(lines)) if section_end(lines[k], lev)), len(lines))
    lines = lines[:end]
    heads = [k for k, l in enumerate(lines) if '|' in l and [c.strip() for c in split_row(l)] == R10_HEADER]
    if len(heads) != 1:
        failures.append('R30b: r10 table header found %d times' % len(heads))
        log('R30b: %d problems' % len(failures))
        return failures
    ok, body = table_body(lines, heads[0], 5)
    if not ok:
        failures.append('R30b: r10 table delimiter row malformed')
    want = [r['item'] for r in spec['rows']]
    got = []
    for k in body:
        l = lines[k]
        cells = [c.strip() for c in split_row(l)]
        if not canonical_row(l, 5):
            failures.append('R30b: r10 table line %r is not a canonical 5-cell row' % l[:60])
        elif cells[0] not in want:
            failures.append('R30b: r10 table has an undeclared item %r' % cells[0])
        else:
            got.append(cells[0])
    for it in sorted(set(x for x in got if got.count(x) > 1)):
        failures.append('R30b: r10 table item %s occurs %d times' % (it, got.count(it)))
    for it in sorted(set(want) - set(got)):
        failures.append('R30b: declared r10 item %s has no canonical row' % it)
    inside = set(body) | {heads[0], heads[0] + 1}
    for k, l in enumerate(lines):
        if k not in inside and '|' in l:
            failures.append('R30b: stray pipe line in the r10 section: %r' % l[:60])
    log('R30b (r2): r10 table has %d body lines, exactly the %d declared items' % (len(body), len(want))
        if not failures else 'R30b: %d problems' % len(failures))
    return failures


def check_r10(text, spec, log):
    """R29-R31 (r10). R29: every register status equals r9_status_baseline.json and the set of register rows
    equals the baseline set (no row added, removed or duplicated). R30: the r10 per-entry table holds exactly the
    declared rows; each verdict cell equals the declared word, which is byte-exactly the verdict parsed from the
    cited verification line; each note cites its locator and tokens, has the required and lacks the forbidden
    phrases; each mapped entry's Reviews cell names its r10 note. R31: technical-report wording: no sentence near
    the (0.90,0.1,60) FAIL attributes it to a split-type error without the cluster-correspondence premise;
    forbidden superseded phrases are absent; required phrases are present; the dated header exists; every
    [reg: ...] tag of the edited sections quotes the register's Kind and Status exactly."""
    failures = []
    with open(R9_STATUS, encoding='utf-8') as fh:
        base = json.load(fh)['status']
    file_sha(os.path.relpath(R9_STATUS, ROOT))
    cur, kind, seen = {}, {}, {}
    for line in text.split('\n'):
        if line.startswith('| '):
            cells = split_row(line)
            eid = cells[0].strip().strip('*') if len(cells) == 7 else ''
            if re.match(r'^[A-Z0-9]+(-[A-Za-z0-9]+)+$', eid):
                seen[eid] = seen.get(eid, 0) + 1
                cur[eid] = (cells[5].strip(), cells[6].strip())
                kind[eid] = cells[2].strip()
    for eid in sorted(e for e, k in seen.items() if k > 1):
        failures.append('R29: register row %s occurs %d times' % (eid, seen[eid]))
    n_ok = 0
    for eid, st in sorted(base.items()):
        if eid not in cur:
            failures.append('R29: register row %s of the r9 baseline is missing' % eid)
        elif cur[eid][0] != st:
            failures.append('R29: %s status %r differs from the r9 baseline %r' % (eid, cur[eid][0], st))
        else:
            n_ok += 1
    for eid in sorted(set(cur) - set(base)):
        failures.append('R29: register row %s is not in the r9 baseline (r10 adds no entry)' % eid)
    log('R29: %d of %d statuses equal the r9 baseline; %d register rows' % (n_ok, len(base), len(cur)))
    failures += check_r29a(text, base, log)   # r10 r2 (review F1), additive
    n0 = len(failures)
    nh, rows = r10_rows(text, spec['r10_heading'])
    if nh != 1:
        failures.append('R30: r10 per-entry heading found %d times' % nh)
    items = [r[0] for r in rows]
    for it in sorted(set(i for i in items if items.count(i) > 1)):
        failures.append('R30: r10 table has more than one row for %s' % it)
    want = {r['item']: r for r in spec['rows']}
    for it in sorted(set(items) - set(want)):
        failures.append('R30: r10 table has an undeclared row %s' % it)
    got = {r[0]: r for r in rows}
    for it, need in sorted(want.items()):
        if it not in got:
            failures.append('R30: r10 note %s (%s) missing' % (it, need['entry_cell']))
            continue
        _, ecell, verdict, loc, note = got[it]
        if ecell != need['entry_cell']:
            failures.append('R30: %s entry cell %r is not %r' % (it, ecell, need['entry_cell']))
        if verdict != need['word']:
            failures.append('R30: %s verdict %r is not exactly %r' % (it, verdict, need['word']))
        src = r10_source_verdict(need)
        if src != need['word']:
            failures.append('R30: %s:%d gives verdict %r for %s, not %r'
                            % (need['file'], need['line'], src, need['entry_cell'], need['word']))
        if src != verdict:
            failures.append('R30: %s verdict cell %r differs from the source verdict %r' % (it, verdict, src))
        if loc != '`%s:%d`' % (need['file'], need['line']):
            failures.append('R30: %s locator %r is not `%s:%d`' % (it, loc, need['file'], need['line']))
        for c in need['cite']:
            if c not in note:
                failures.append('R30: %s note does not cite %s' % (it, c))
        for ph in need['require'] + need.get('require_r1', []):   # require_r1: R30a (r1), additive
            if ph not in note:
                failures.append('R30: %s note lacks %r' % (it, ph))
        for ph in need['forbid']:
            if ph in note:
                failures.append('R30: %s note says %r' % (it, ph))
        for eid in need['entries']:
            rev = cur.get(eid, ('', ''))[1]
            if not re.search(r'r10 note: [^·]*\b%s(?: [^·(]*)? \(no status change\)' % re.escape(need['word']), rev):
                failures.append('R30: Reviews cell of %s does not name its r10 note (%s)' % (eid, need['word']))
    log('R30: %d r10 notes checked (exact set, verdict words against source lines, locators, citations, phrases)'
        % len(rows) if len(failures) == n0 else 'R30: %d problems' % (len(failures) - n0))
    failures += check_r30b(text, spec, log)   # r10 r2 (review F2), additive
    n0 = len(failures)
    tr = rd(TECH_REPORT)
    ts = spec['tr']
    if not any(l.startswith(ts['header']) for l in tr.split('\n')):
        failures.append('R31: dated r10 header line missing from the technical report')
    n_attr = 0
    n_r1 = [0, 0]   # r1 (PREREG_R10_ADDENDUM_R1.md): R31a attribution sentences, R31b presupposition sentences
    for k, line in enumerate(tr.split('\n'), 1):
        for rx in ts['forbidden_re']:
            m = re.search(rx, line)
            if m:
                failures.append('R31: technical report line %d says %r' % (k, m.group(0)))
        for sent in sentences(line):   # R31b (r1): presuppositions of the misplacement question
            if re.search(ts['presup_re'], sent):
                n_r1[1] += 1
                # clause level: a condition elsewhere in the sentence does not qualify the misplacement clause
                for cl in re.split(r',\s+', sent):
                    if re.search(ts['presup_re'], cl) and not re.search(ts['presup_affirm_re'], cl):
                        failures.append('R31b: technical report line %d presupposes cluster correspondence '
                                        'unconditionally: %s' % (k, cl[:140]))
                for rx in ts['deny_re']:
                    if re.search(rx, sent):
                        failures.append('R31b: technical report line %d denies the cluster-correspondence '
                                        'premise: %s' % (k, sent[:140]))
        if not re.search(ts['attribution_scope_re'], line):
            continue
        for sent in sentences(line):   # R31a (r1): affirmative conditional, no denial
            if re.search(ts['attribution_re'], sent, re.I) or re.search(ts['attribution_ext_re'], sent, re.I):
                n_r1[0] += 1
                if not re.search(ts['affirm_re'], sent):
                    failures.append('R31a: technical report line %d attributes without an affirmative conditional '
                                    'on the cluster-correspondence premise: %s' % (k, sent[:140]))
                for rx in ts['deny_re']:
                    if re.search(rx, sent):
                        failures.append('R31a: technical report line %d denies the cluster-correspondence '
                                        'premise: %s' % (k, sent[:140]))
        for sent in sentences(line):
            if re.search(ts['attribution_re'], sent, re.I):
                n_attr += 1
                if ts['attribution_need'] not in sent:
                    failures.append('R31: technical report line %d attributes the FAIL without the %s: %s'
                                    % (k, ts['attribution_need'], sent[:140]))
    for sp in ts['sections'] + ts.get('sections_r1', []):   # sections_r1: R31c (r1), additive
        sec = tr_section(tr, sp['head'])
        if sec is None:
            failures.append('R31: technical report section %r not found' % sp['head'])
            continue
        for ph in sp['phrases']:
            if ph not in sec:
                failures.append('R31: technical report %s lacks %r' % (sp['head'].strip(), ph))
    for rw in ts['rows']:
        rl = [l for l in tr.split('\n') if l.startswith('| %s |' % rw['row'])]
        if len(rl) != 1:
            failures.append('R31: technical report row %s found %d times' % (rw['row'], len(rl)))
            continue
        for ph in rw['phrases']:
            if ph not in rl[0]:
                failures.append('R31: technical report row %s lacks %r' % (rw['row'], ph))
    n_tags = 0
    for head in ts['tag_sections']:
        sec = tr_section(tr, head) or ''
        for tg in re.findall(r'\[reg: ([^\]]+)\]', sec):
            for part in tg.split(' · '):
                f = [x.strip() for x in part.split(';')]
                if len(f) != 3:
                    continue   # short-form tags ([reg: ID]) carry no Kind/Status to compare
                n_tags += 1
                eid, kd, st = f
                if eid not in cur:
                    failures.append('R31: tag in %s names absent entry %s' % (head.strip(), eid))
                elif kind[eid] != kd or cur[eid][0] != st:
                    failures.append('R31: tag %r in %s does not quote the register (%s; %s)'
                                    % (part, head.strip(), kind[eid], cur[eid][0]))
    log('R31: header, %d forbidden patterns, %d attribution sentences (all conditional), %d sections, %d rows, '
        '%d register tags checked' % (len(ts['forbidden_re']), n_attr, len(ts['sections']), len(ts['rows']), n_tags)
        if len(failures) == n0 else 'R31: %d problems' % (len(failures) - n0))
    log('R31a/R31b (r1): %d attribution sentences affirmatively conditional and undenied; %d presupposition '
        'sentences conditional on cluster correspondence; %d r1 sections' % (n_r1[0], n_r1[1], len(ts.get('sections_r1', []))))
    failures += check_r31d(tr, ts, log)   # r10 r3 (review F2), additive
    failures += check_r31e(log)   # r10 r4 (new task: article and report wording), additive
    log('R29-R31: %d problems' % len(failures))
    return failures


# ---------------------------------------------------------------- r11 (D1 r11 with D2 r17), additive
R10_STATUS = os.path.join(HERE, 'r10_status_baseline.json')    # r11: R32 baseline of the unedited r10 register
VALUE_MAP_R11 = os.path.join(HERE, 'value_map_r11.json')      # r11: R33/R34 draft-wording and value specs
MAPPING_R11 = os.path.join(HERE, 'review_mapping_r11.json')   # r11: verdict map (B6D-21 ... B6D-37); no record
R11_ID_RE = r'^[A-Z0-9]+(-[A-Za-z0-9]+)+$'


def r11_section(text, heading):
    """R33 (r11): (number of heading occurrences, lines after the first occurrence up to the next real heading)."""
    n = sum(1 for l in text.split('\n') if l.strip() == heading)
    lines = text.split('\n')
    idx = [i for i, l in enumerate(lines) if l.strip() == heading]
    if not idx:
        return n, []
    out = []
    for l in lines[idx[0] + 1:]:
        if md_heading_level(l):
            break
        out.append(l)
    return n, out


def check_r11(text, vmap, rmap, log):
    """R32-R34 (r11, PREREG_R11.md section 4). R32: every register status and the SHA-256 of every row's
    Claim/Kind/Scope/Source cells equal r10_status_baseline.json; same row set; no duplicate; the dated r11 revision
    note exists once. R33: the r11 notes table has exactly the 17 declared rows; each verdict cell equals the
    declared word, byte-exactly the verdict field of the declared verdicts.csv line and of the declared
    VERIFICATION.md table line; the locator is exact; required phrases present, forbidden phrases absent; each
    Reviews/PRs cell carries its r11 flag; every decimal in the block is a value-map literal held by its source.
    R34: technical-report and article wording (header, forbidden patterns, required phrases, exact tags,
    the R_0=36 joint-limit sentence rule, the article restriction)."""
    failures = []
    with open(R10_STATUS, encoding='utf-8') as fh:
        base = json.load(fh)
    file_sha(os.path.relpath(R10_STATUS, ROOT))
    cur, kind, rowline, seen = {}, {}, {}, {}
    for line in text.split('\n'):
        if line.startswith('| '):
            cells = split_row(line)
            eid = cells[0].strip().strip('*') if len(cells) == 7 else ''
            if re.match(R11_ID_RE, eid):
                seen[eid] = seen.get(eid, 0) + 1
                h = hashlib.sha256('\x1f'.join(c.strip() for c in cells[1:5]).encode('utf-8')).hexdigest()
                cur[eid] = (cells[5].strip(), h, cells[6])
                kind[eid] = cells[2].strip()
                rowline[eid] = line
    for eid in sorted(e for e, k in seen.items() if k > 1):
        failures.append('R32: register row %s occurs %d times' % (eid, seen[eid]))
    n_st = n_cell = 0
    for eid, st in sorted(base['status'].items()):
        if eid not in cur:
            failures.append('R32: register row %s of the r10 baseline is missing' % eid)
            continue
        if cur[eid][0] != st:
            failures.append('R32: %s status %r differs from the r10 baseline %r' % (eid, cur[eid][0], st))
        else:
            n_st += 1
        if cur[eid][1] != base['cells_sha256'][eid]:
            failures.append('R32: %s Claim/Kind/Scope/Source cells differ from the r10 baseline' % eid)
        else:
            n_cell += 1
    for eid in sorted(set(cur) - set(base['status'])):
        failures.append('R32: register row %s is not in the r10 baseline (r11 adds no entry)' % eid)
    nrev = sum(1 for l in text.split('\n') if l.startswith(rmap['revision_heading']))
    if nrev != 1:
        failures.append('R32: r11 revision note heading found %d times' % nrev)
    log('R32: %d of %d statuses and %d of %d Claim/Kind/Scope/Source cell hashes equal the r10 baseline; '
        '%d register rows' % (n_st, len(base['status']), n_cell, len(base['cells_sha256']), len(cur)))
    # R33: notes table
    n0 = len(failures)
    nh, sec = r11_section(text, rmap['notes_heading'])
    if nh != 1:
        failures.append('R33: r11 notes heading found %d times' % nh)
    rows = []
    for l in sec:
        if l.startswith('|'):
            c = [x.strip() for x in split_row(l)]
            if c and c[0] not in ('Item',) and not re.match(r'^-+$', c[0]):
                rows.append(c)
    items = [r[0] for r in rows]
    want = {r['item']: r for r in rmap['rows']}
    for it in sorted(set(i for i in items if items.count(i) > 1)):
        failures.append('R33: r11 table has more than one row for %s' % it)
    for it in sorted(set(items) - set(want)):
        failures.append('R33: r11 table has an undeclared row %s' % it)
    if len(rmap['rows']) != 17:
        failures.append('R33: review_mapping_r11.json declares %d rows, not 17' % len(rmap['rows']))
    csv_lines = rd(rmap['verdicts_csv']).split('\n')
    ver_lines = rd(rmap['verification']).split('\n')
    bad_words = [re.compile(p, re.I) for p in rmap['forbidden_note_re']]
    for it, need in sorted(want.items()):
        got = [r for r in rows if r[0] == it]
        if not got:
            failures.append('R33: r11 note %s missing' % it)
            continue
        r = got[0]
        if len(r) != 4:
            failures.append('R33: r11 note %s has %d cells, not 4' % (it, len(r)))
            continue
        _, verdict, loc, note = r
        if verdict != need['word']:
            failures.append('R33: %s verdict %r is not exactly %r' % (it, verdict, need['word']))
        f = next(csv.reader([csv_lines[need['csv_line'] - 1]]))
        if f[0] != need['entry'] or f[2] != verdict:
            failures.append('R33: %s:%d gives %r for %s, not the note verdict %r'
                            % (rmap['verdicts_csv'], need['csv_line'], f[2], f[0], verdict))
        vc = [x.strip() for x in split_row(ver_lines[need['ver_line'] - 1])]
        if len(vc) < 3 or vc[0].strip('*') != need['entry'] or vc[2].strip('`') != verdict:
            failures.append('R33: VERIFICATION.md:%d does not give verdict %r for %s'
                            % (need['ver_line'], verdict, need['entry']))
        want_loc = '`%s:%d` · `VERIFICATION.md:%d`' % (rmap['verdicts_csv'], need['csv_line'], need['ver_line'])
        if loc != want_loc:
            failures.append('R33: %s locator %r is not %r' % (it, loc, want_loc))
        for ph in need['require']:
            if ph not in note:
                failures.append('R33: %s note lacks %r' % (it, ph))
        for rx in bad_words:
            m = rx.search(note)
            if m:
                failures.append('R33: %s note says %r' % (it, m.group(0)))
        eid = need['entry']
        if eid not in cur or need['reviews_flag'] not in cur[eid][2]:
            failures.append('R33: Reviews/PRs cell of %s lacks %r' % (eid, need['reviews_flag']))
    block = '\n'.join(sec)
    masked = block
    for v in vmap['values']:
        if v['literal'] not in block:
            continue
        masked = masked.replace(v['literal'], ' ')
        src = rowline.get(v['register'], '') if 'register' in v else rd(v['file'])
        if v['literal'] not in src:
            failures.append('R33: value %r is not held by its source %s' % (v['literal'], v.get('register', v.get('file'))))
    masked = re.sub(r'§\d+(?:\.\d+)*', ' ', masked)   # section references are not values
    for m in re.finditer(r'\d+\.\d+', masked):
        failures.append('R33: r11 notes contain the unmapped number %r' % m.group(0))
    log('R33: %d r11 notes checked (exact set, verdict words against verdicts.csv and VERIFICATION.md lines, '
        'locators, phrases, Reviews flags, values)' % len(rows) if len(failures) == n0
        else 'R33: %d problems' % (len(failures) - n0))
    # R34: draft wording
    n0 = len(failures)
    tr = rd(TECH_REPORT)
    art = rd(ARTICLE)
    if not any(l.startswith(vmap['tr_header']) for l in tr.split('\n')):
        failures.append('R34: dated r11 header line missing from the technical report')
    forb = [re.compile(p) for p in vmap['forbidden_re']]
    joint = re.compile(vmap['joint36']['subject_re'])
    neg = re.compile(vmap['joint36']['negation_re'])
    nu = 0
    for path, body in ((TECH_REPORT, tr), (ARTICLE, art)):
        units = [('line %d' % k, l) for k, l in enumerate(body.split('\n'), 1)]
        units += [('block at lines %d-%d' % (a, b), blk) for a, b, blk in md_blocks(body)]
        for where, u in units:
            nu += 1
            for rx in forb:
                m = rx.search(u)
                if m:
                    failures.append('R34: %s %s says %r' % (os.path.basename(path), where, m.group(0)))
            for s in sentences(u):
                if joint.search(s) and not neg.search(s):
                    failures.append('R34: %s %s states a joint limit at R_0=36 without a negation: %r'
                                    % (os.path.basename(path), where, s[:120]))
    n_tags = 0
    for un in vmap['tr_units']:
        hits = [l for l in tr.split('\n') if un['anchor'] in l]
        if len(hits) != 1:
            failures.append('R34: technical report unit %s found %d times' % (un['name'], len(hits)))
            continue
        for ph in un['require']:
            if ph not in hits[0]:
                failures.append('R34: technical report unit %s lacks %r' % (un['name'], ph))
        for tg in re.findall(r'\[reg: ([^\]]+)\]', hits[0]):
            fl = [x.strip() for x in tg.split(';')]
            if len(fl) != 3:
                continue
            n_tags += 1
            if fl[0] not in cur:
                failures.append('R34: tag in %s names absent entry %s' % (un['name'], fl[0]))
            elif kind[fl[0]] != fl[1] or cur[fl[0]][0] != fl[2]:
                failures.append('R34: tag %r in %s does not quote the register (%s; %s)'
                                % (tg, un['name'], kind[fl[0]], cur[fl[0]][0]))
    for ph in vmap['article_require']:
        if art.count(ph) != 1:
            failures.append('R34: article contains %r %d times, not once' % (ph, art.count(ph)))
    log('R34: header, %d forbidden patterns and the R_0=36 joint-limit rule over %d lines and blocks of the '
        'technical report and the article, %d units, %d register tags, %d article phrases'
        % (len(forb), nu, len(vmap['tr_units']), n_tags, len(vmap['article_require']))
        if len(failures) == n0 else 'R34: %d problems' % (len(failures) - n0))
    log('R32-R34: %d problems' % len(failures))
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
    ap.add_argument('--promote', nargs=2, metavar=('ENTRY', 'STATUS'),
                    help='r2 negative control: set ENTRY status in memory')
    ap.add_argument('--drop-record', metavar='TASK', help='r2 negative control: ignore the records of TASK')
    ap.add_argument('--cited-revision', nargs=2, metavar=('FAMILY', 'N'),
                    help='r2 negative control: override the cited revision of FAMILY')
    ap.add_argument('--tamper-rule', action='store_true', help='r2 negative control: alter the status-rule block')
    ap.add_argument('--drop-caveat', metavar='ENTRY', help='r2 negative control: drop ENTRY caveat from its mapping row')
    ap.add_argument('--drop-unlabelled', metavar='ENTRY',
                    help='r2 negative control: remove ENTRY row from the unlabelled-artifact table in memory')
    ap.add_argument('--inject-map', nargs=2, metavar=('ENTRY', 'INDEX'),
                    help='r2 negative control: add a full "supported" mapping of ENTRY to disposition INDEX in memory')
    ap.add_argument('--flip-text', nargs=3, metavar=('ENTRY', 'OLD', 'NEW'),
                    help='r4 negative control: replace raw text in the row of ENTRY in memory (no spec change)')
    ap.add_argument('--drop-crosswalk', metavar='LOCATOR',
                    help='r5 negative control: remove the crosswalk row of LOCATOR (e.g. REPORT_STAGE2D.md:27) in memory')
    ap.add_argument('--tamper-sums', metavar='PATH',
                    help='r6 negative control: alter the first hash line of the manifest PATH in memory')
    ap.add_argument('--r7-verdict', nargs=2, metavar=('ENTRY', 'WORD'),
                    help='r7 negative control: replace the verdict cell of ENTRY in the r7 notes in memory')
    ap.add_argument('--r7-drop-note', metavar='ENTRY', help='r7 negative control: remove the r7 note of ENTRY in memory')
    ap.add_argument('--r7-factor-one', action='store_true',
                    help='r7 negative control: reinstate the factor-one equality in TR section 3.13 in memory')
    ap.add_argument('--r8-verdict', nargs=2, metavar=('ENTRY', 'WORD'),
                    help='r8 negative control: replace the verdict cell of ENTRY in the r8 notes in memory')
    ap.add_argument('--r8-drop-note', metavar='ENTRY', help='r8 negative control: remove the r8 note of ENTRY in memory')
    ap.add_argument('--r8-cite', nargs=3, metavar=('ENTRY', 'OLD', 'NEW'),
                    help='r8 negative control: replace citation OLD by NEW in the r8 note of ENTRY in memory')
    ap.add_argument('--r8-tr-inject', nargs=2, metavar=('HEADING', 'TEXT'),
                    help='r8 negative control: insert bullet TEXT at the end of the TR section HEADING in memory')
    ap.add_argument('--r8-article-revert', nargs=2, metavar=('NEW', 'OLD'),
                    help='r8 negative control: replace corrected article text NEW by the earlier OLD in memory')
    ap.add_argument('--r8-dup-note', nargs=2, metavar=('ENTRY', 'WORD'),
                    help='r8 negative control: append a second r8 note of ENTRY with verdict WORD in memory')
    ap.add_argument('--r8-dup-row', metavar='ENTRY',
                    help='r8 negative control: duplicate the register row of ENTRY in memory')
    ap.add_argument('--r7-tr-inject', metavar='TEXT',
                    help='r7 revision negative control: insert bullet TEXT at the end of TR section 3.13 in memory')
    ap.add_argument('--r10-verdict', nargs=2, metavar=('ITEM', 'WORD'),
                    help='r10 negative control: replace the verdict cell of ITEM in the r10 notes in memory')
    ap.add_argument('--r10-drop-note', metavar='ITEM', help='r10 negative control: remove the r10 note ITEM in memory')
    ap.add_argument('--r10-dup-note', metavar='ITEM', help='r10 negative control: duplicate the r10 note ITEM in memory')
    ap.add_argument('--r10-note-replace', nargs=3, metavar=('ITEM', 'OLD', 'NEW'),
                    help='r10 negative control: replace OLD by NEW in the r10 note ITEM (all cells) in memory')
    ap.add_argument('--r10-tr-replace', nargs=2, metavar=('OLD', 'NEW'),
                    help='r10 negative control: replace OLD by NEW in the technical report in memory')
    ap.add_argument('--r10-drop-row', metavar='ENTRY',
                    help='r10 negative control: delete the register row of ENTRY in memory')
    ap.add_argument('--r10-reg-replace', nargs=2, metavar=('OLD', 'NEW'),
                    help='r10 r2 negative control: replace one exact occurrence of OLD by NEW in the register in memory')
    ap.add_argument('--r10-art-replace', nargs=2, metavar=('OLD', 'NEW'),
                    help='r10 r4 control: replace one exact occurrence of OLD by NEW in the article in memory')
    ap.add_argument('--r11-reg-replace', nargs=2, metavar=('OLD', 'NEW'),
                    help='r11 negative control: replace one exact occurrence of OLD by NEW in the register in memory')
    ap.add_argument('--r11-tr-replace', nargs=2, metavar=('OLD', 'NEW'),
                    help='r11 negative control: replace one exact occurrence of OLD by NEW in the technical report')
    ap.add_argument('--r11-art-replace', nargs=2, metavar=('OLD', 'NEW'),
                    help='r11 negative control: replace one exact occurrence of OLD by NEW in the article in memory')
    ap.add_argument('--r11-promote', nargs=2, metavar=('ENTRY', 'STATUS'),
                    help='r11 negative control: set the status cell of register row ENTRY in memory')
    ap.add_argument('--r11-r34-sources', nargs=2, metavar=('TR', 'ART'),
                    help='r11 addendum 1 positive control: read the technical report and the article from these files '
                         '(for example the reconstructed pre-correction drafts in data/lab/scratch/) in memory')
    ap.add_argument('--brief', action='store_true', help="do not print per-token 'ok' lines")
    args = ap.parse_args()
    out = []

    def log(msg):
        if args.brief and msg.startswith('  ok  '):
            return
        out.append(msg)
        print(msg)

    reg_text = rd(os.path.relpath(REGISTER, ROOT))
    with open(VALUE_MAP, encoding='utf-8') as fh:
        vmap = json.load(fh)
    with open(VALUE_MAP_R2, encoding='utf-8') as fh:   # r2: specs for the B4S entries
        vmap2 = json.load(fh)
    vmap['entries'] += vmap2['entries']
    vmap['assertions'] += vmap2['assertions']
    with open(MAPPING, encoding='utf-8') as fh:
        mapping = json.load(fh)
    with open(BASELINE, encoding='utf-8') as fh:
        baseline = json.load(fh)
    # r3: B4K/B6D value-map specs and review mapping are added; nothing of r1/r2 is replaced or relaxed
    with open(VALUE_MAP_R3, encoding='utf-8') as fh:
        vmap3 = json.load(fh)
    for e in vmap3['entries']:  # r3 (review D1-R3-03): every r3 quote spec is a standalone match
        for sp in e['values']:
            if sp['kind'] == 'quote':
                sp['standalone'] = True
    vmap['entries'] += vmap3['entries']
    vmap['assertions'] += vmap3['assertions']
    with open(MAPPING_R3, encoding='utf-8') as fh:
        mapping3 = json.load(fh)
    pre0 = []
    if mapping3['status_rule_sha256'] != mapping['status_rule_sha256']:
        pre0.append('review_mapping_r3.json records a different status-rule hash than review_mapping_r2.json')
    for k in ('artifacts', 'other_records', 'entries'):
        for key in mapping3[k]:
            if key in mapping[k]:
                pre0.append('review_mapping_r3.json redefines %s %s of review_mapping_r2.json' % (k, key))
        mapping[k].update(mapping3[k])
    # r4: value map and review mapping for B4k step 4, B6d stage 2b and the C1 novelty matrix. r4 may
    # supersede an r3 artifact only if r3 marked it record_pending and the artifact path and ids are equal;
    # it may not redefine any other r2/r3 artifact, record or entry. Nothing of r1-r3 is relaxed.
    with open(VALUE_MAP_R4, encoding='utf-8') as fh:
        vmap4 = json.load(fh)
    for e in vmap4['entries']:
        for sp in e['values']:
            if sp['kind'] == 'quote':
                sp['standalone'] = True
    vmap['entries'] += vmap4['entries']
    vmap['assertions'] += vmap4.get('assertions', [])
    vmap.setdefault('verdicts', []).extend(vmap4.get('verdicts', []))
    with open(MAPPING_R4, encoding='utf-8') as fh:
        mapping4 = json.load(fh)
    if mapping4['status_rule_sha256'] != mapping['status_rule_sha256']:
        pre0.append('review_mapping_r4.json records a different status-rule hash than review_mapping_r2.json')
    for k in ('artifacts', 'other_records', 'entries'):
        for key, val in mapping4[k].items():
            if key in mapping[k]:
                old = mapping[k][key]
                if (k == 'artifacts' and old.get('record_pending') and not val.get('record_pending')
                        and old.get('artifact') == val.get('artifact') and old.get('ids') == val.get('ids')):
                    print('r4: artifact %s supersedes the r3 record_pending definition (task %s)' % (key, val['task_id']))
                else:
                    pre0.append('review_mapping_r4.json redefines %s %s of an earlier mapping' % (k, key))
        mapping[k].update(mapping4[k])
    # r5: value map for B6D-21 ... B6D-37 (B6d stages 2c/2d) and review mapping r5 (other records only).
    # Additive: r5 may not redefine any earlier artifact, record or entry, and it relaxes nothing of r1-r4.
    with open(VALUE_MAP_R5, encoding='utf-8') as fh:
        vmap5 = json.load(fh)
    for e in vmap5['entries']:
        for sp in e['values']:
            if sp['kind'] == 'quote':
                sp['standalone'] = True
    vmap['entries'] += vmap5['entries']
    vmap['assertions'] += vmap5.get('assertions', [])
    vmap['verdicts'].extend(vmap5.get('verdicts', []))
    with open(MAPPING_R5, encoding='utf-8') as fh:
        mapping5 = json.load(fh)
    if mapping5['status_rule_sha256'] != mapping['status_rule_sha256']:
        pre0.append('review_mapping_r5.json records a different status-rule hash than review_mapping_r2.json')
    for k in ('artifacts', 'other_records', 'entries'):
        for key in mapping5[k]:
            if key in mapping[k]:
                pre0.append('review_mapping_r5.json redefines %s %s of an earlier mapping' % (k, key))
        mapping[k].update(mapping5[k])
    # r6: value map for B4K-29 ... B4K-44, B4S-42 and C1A-34, and review mapping r6 (stage 2c/2d and
    # step 3c/5 artifacts). Additive: r6 may not redefine any earlier artifact, record or entry.
    with open(VALUE_MAP_R6, encoding='utf-8') as fh:
        vmap6 = json.load(fh)
    for e in vmap6['entries']:
        for sp in e['values']:
            if sp['kind'] == 'quote':
                sp['standalone'] = True
    vmap['entries'] += vmap6['entries']
    vmap['assertions'] += vmap6.get('assertions', [])
    vmap['verdicts'].extend(vmap6.get('verdicts', []))
    with open(MAPPING_R6, encoding='utf-8') as fh:
        mapping6 = json.load(fh)
    if mapping6['status_rule_sha256'] != mapping['status_rule_sha256']:
        pre0.append('review_mapping_r6.json records a different status-rule hash than review_mapping_r2.json')
    for k in ('artifacts', 'other_records', 'entries'):
        for key in mapping6[k]:
            if key in mapping[k]:
                pre0.append('review_mapping_r6.json redefines %s %s of an earlier mapping' % (k, key))
        mapping[k].update(mapping6[k])
    with open(MAPPING_R7, encoding='utf-8') as fh:
        mapping7 = json.load(fh)
    if mapping7['status_rule_sha256'] != mapping['status_rule_sha256']:
        pre0.append('review_mapping_r7.json records a different status-rule hash than review_mapping_r2.json')
    for k in ('artifacts', 'other_records', 'entries'):
        for key in mapping7[k]:
            if key in mapping[k]:
                pre0.append('review_mapping_r7.json redefines %s %s of an earlier mapping' % (k, key))
        mapping[k].update(mapping7[k])
    with open(VALUE_MAP_R7, encoding='utf-8') as fh:
        vmap7 = json.load(fh)
    # r8: other review records (additive, no artifact or entry) and the R25/R26 specs
    with open(MAPPING_R8, encoding='utf-8') as fh:
        mapping8 = json.load(fh)
    if mapping8['status_rule_sha256'] != mapping['status_rule_sha256']:
        pre0.append('review_mapping_r8.json records a different status-rule hash than review_mapping_r2.json')
    for k in ('artifacts', 'other_records', 'entries'):
        for key in mapping8[k]:
            if key in mapping[k]:
                pre0.append('review_mapping_r8.json redefines %s %s of an earlier mapping' % (k, key))
        mapping[k].update(mapping8[k])
    with open(VALUE_MAP_R8, encoding='utf-8') as fh:
        vmap8 = json.load(fh)
    # r10: other review records only (additive; may not redefine anything earlier)
    with open(MAPPING_R10, encoding='utf-8') as fh:
        mapping10 = json.load(fh)
    if mapping10['status_rule_sha256'] != mapping['status_rule_sha256']:
        pre0.append('review_mapping_r10.json records a different status-rule hash than review_mapping_r2.json')
    if mapping10['artifacts'] or mapping10['entries']:
        pre0.append('review_mapping_r10.json must add no artifact and no entry mapping')
    for k in ('artifacts', 'other_records', 'entries'):
        for key in mapping10[k]:
            if key in mapping[k]:
                pre0.append('review_mapping_r10.json redefines %s %s of an earlier mapping' % (k, key))
        mapping[k].update(mapping10[k])
    # r12 (D1 r21): other review records only (additive; may not redefine anything earlier)
    with open(os.path.join(HERE, 'review_mapping_r12.json'), encoding='utf-8') as fh:
        mapping12 = json.load(fh)
    if mapping12['status_rule_sha256'] != mapping['status_rule_sha256']:
        pre0.append('review_mapping_r12.json records a different status-rule hash than review_mapping_r2.json')
    if mapping12['artifacts'] or mapping12['entries']:
        pre0.append('review_mapping_r12.json must add no artifact and no entry mapping')
    for k in ('artifacts', 'other_records', 'entries'):
        for key in mapping12[k]:
            if key in mapping[k]:
                pre0.append('review_mapping_r12.json redefines %s %s of an earlier mapping' % (k, key))
        mapping[k].update(mapping12[k])
    # r13 (D1 r25): other review records only (additive; may not redefine anything earlier)
    with open(os.path.join(HERE, 'review_mapping_r13.json'), encoding='utf-8') as fh:
        mapping13 = json.load(fh)
    if mapping13['status_rule_sha256'] != mapping['status_rule_sha256']:
        pre0.append('review_mapping_r13.json records a different status-rule hash than review_mapping_r2.json')
    if mapping13['artifacts'] or mapping13['entries']:
        pre0.append('review_mapping_r13.json must add no artifact and no entry mapping')
    for k in ('artifacts', 'other_records', 'entries'):
        for key in mapping13[k]:
            if key in mapping[k]:
                pre0.append('review_mapping_r13.json redefines %s %s of an earlier mapping' % (k, key))
        mapping[k].update(mapping13[k])
    # r14 (D1 r26, t1231-8241d4): other review records only (additive; may not redefine anything earlier)
    with open(os.path.join(HERE, 'review_mapping_r14.json'), encoding='utf-8') as fh:
        mapping14 = json.load(fh)
    if mapping14['status_rule_sha256'] != mapping['status_rule_sha256']:
        pre0.append('review_mapping_r14.json records a different status-rule hash than review_mapping_r2.json')
    if mapping14['artifacts'] or mapping14['entries']:
        pre0.append('review_mapping_r14.json must add no artifact and no entry mapping')
    for k in ('artifacts', 'other_records', 'entries'):
        for key in mapping14[k]:
            if key in mapping[k]:
                pre0.append('review_mapping_r14.json redefines %s %s of an earlier mapping' % (k, key))
        mapping[k].update(mapping14[k])
    with open(VALUE_MAP_R10, encoding='utf-8') as fh:
        vmap10 = json.load(fh)
    if args.r10_verdict or args.r10_drop_note or args.r10_dup_note or args.r10_note_replace:
        tgt = (args.r10_verdict or args.r10_note_replace or [args.r10_drop_note or args.r10_dup_note])[0]
        i10 = reg_text.find(vmap10['r10_heading'])
        lines = reg_text[i10:].split('\n')
        hit = False
        for i, l in enumerate(lines):
            if l.startswith('| %s |' % tgt) and len(split_row(l)) == 5:
                cells = split_row(l)
                if args.r10_verdict:
                    cells[2] = ' %s ' % args.r10_verdict[1]
                    lines[i] = '|' + '|'.join(cells) + '|'
                    log('NEGATIVE CONTROL: r10 verdict of %s -> %s in memory (R30 must catch it)' % (tgt, args.r10_verdict[1]))
                elif args.r10_note_replace:
                    if args.r10_note_replace[1] not in l:
                        break
                    lines[i] = l.replace(args.r10_note_replace[1], args.r10_note_replace[2])
                    log('NEGATIVE CONTROL: r10 note %s: %r -> %r in memory (R30 must catch it)'
                        % (tgt, args.r10_note_replace[1], args.r10_note_replace[2]))
                elif args.r10_drop_note:
                    lines[i] = ''
                    log('NEGATIVE CONTROL: r10 note %s removed in memory (R30 must catch it)' % tgt)
                else:
                    lines.insert(i + 1, l)
                    log('NEGATIVE CONTROL: r10 note %s duplicated in memory (R30 must catch it)' % tgt)
                hit = True
                break
        if not hit:
            pre0.append('r10 control target %s not found' % tgt)
        reg_text = reg_text[:i10] + '\n'.join(lines)
    if args.r10_drop_row:
        lines = reg_text.split('\n')
        hit = [i for i, l in enumerate(lines) if l.startswith('| %s |' % args.r10_drop_row) and len(split_row(l)) == 7]
        if len(hit) != 1:
            pre0.append('r10 control row %s found %d times' % (args.r10_drop_row, len(hit)))
        else:
            del lines[hit[0]]
            reg_text = '\n'.join(lines)
            log('NEGATIVE CONTROL: register row %s deleted in memory (R29 must catch it)' % args.r10_drop_row)
    if args.r10_reg_replace:   # r10 r2 (PREREG_R10_ADDENDUM_R2.md section 3)
        if reg_text.count(args.r10_reg_replace[0]) != 1:
            pre0.append('r10 register control text found %d times' % reg_text.count(args.r10_reg_replace[0]))
        else:
            reg_text = reg_text.replace(args.r10_reg_replace[0], args.r10_reg_replace[1], 1)
            log('NEGATIVE CONTROL: register text replaced in memory (R29a/R30b must catch it): %r -> %r'
                % (args.r10_reg_replace[0][:60], args.r10_reg_replace[1][:60]))
    if args.r10_tr_replace:
        trt = TAMPER.get(TECH_REPORT, rd(TECH_REPORT))
        if trt.count(args.r10_tr_replace[0]) != 1:
            pre0.append('r10 TR control text found %d times' % trt.count(args.r10_tr_replace[0]))
        TAMPER[TECH_REPORT] = trt.replace(args.r10_tr_replace[0], args.r10_tr_replace[1], 1)
        log('NEGATIVE CONTROL: technical report text replaced in memory (R31 must catch it): %r -> %r'
            % (args.r10_tr_replace[0][:80], args.r10_tr_replace[1][:80]))
    if args.r10_art_replace:   # r10 r4 (PREREG_R10_ADDENDUM_R4.md section 3)
        art = TAMPER.get(ARTICLE, rd(ARTICLE))
        if art.count(args.r10_art_replace[0]) != 1:
            pre0.append('r10 article control text found %d times' % art.count(args.r10_art_replace[0]))
        TAMPER[ARTICLE] = art.replace(args.r10_art_replace[0], args.r10_art_replace[1], 1)
        log('NEGATIVE CONTROL: article text replaced in memory (R31e must catch it): %r -> %r'
            % (args.r10_art_replace[0][:80], args.r10_art_replace[1][:80]))
    # r11 (PREREG_R11.md section 4): spec files and in-memory negative controls, additive
    with open(MAPPING_R11, encoding='utf-8') as fh:
        mapping11 = json.load(fh)
    if mapping11['status_rule_sha256'] != mapping['status_rule_sha256']:
        pre0.append('review_mapping_r11.json records a different status-rule hash than review_mapping_r2.json')
    if mapping11['artifacts'] or mapping11['entries'] or mapping11['other_records']:
        pre0.append('review_mapping_r11.json must add no artifact, record or entry mapping')
    with open(VALUE_MAP_R11, encoding='utf-8') as fh:
        vmap11 = json.load(fh)
    if args.r11_reg_replace:
        if reg_text.count(args.r11_reg_replace[0]) != 1:
            pre0.append('r11 register control text found %d times' % reg_text.count(args.r11_reg_replace[0]))
        else:
            reg_text = reg_text.replace(args.r11_reg_replace[0], args.r11_reg_replace[1], 1)
            log('NEGATIVE CONTROL: register text replaced in memory (R32/R33 must catch it): %r -> %r'
                % (args.r11_reg_replace[0][:60], args.r11_reg_replace[1][:60]))
    if args.r11_promote:
        lines = reg_text.split('\n')
        hit = 0
        for i, l in enumerate(lines):
            c = split_row(l) if l.startswith('| ') else []
            if len(c) == 7 and c[0].strip().strip('*') == args.r11_promote[0]:
                c[5] = ' %s ' % args.r11_promote[1]
                lines[i] = '|' + '|'.join(c) + '|'
                hit += 1
        if hit != 1:
            pre0.append('r11 promote target %s found %d times' % (args.r11_promote[0], hit))
        reg_text = '\n'.join(lines)
        log('NEGATIVE CONTROL: status of %s set to %s in memory (R32 must catch it)' % tuple(args.r11_promote))
    if args.r11_r34_sources:   # r11 addendum 1 (PREREG_R11_ADDENDUM_1.md section 3): positive control, in memory
        for src, path in zip(args.r11_r34_sources, (TECH_REPORT, ARTICLE)):
            rd(path)
            with open(src, encoding='utf-8') as fh:
                TAMPER[path] = fh.read()
            log('POSITIVE CONTROL: %s read from %s in memory (R34 must flag it)' % (os.path.basename(path), src))
    for flag, path in ((args.r11_tr_replace, TECH_REPORT), (args.r11_art_replace, ARTICLE)):
        if flag:
            t = TAMPER.get(path, rd(path))
            if t.count(flag[0]) != 1:
                pre0.append('r11 control text found %d times in %s' % (t.count(flag[0]), path))
            TAMPER[path] = t.replace(flag[0], flag[1], 1)
            log('NEGATIVE CONTROL: %s text replaced in memory (R34 must catch it): %r -> %r'
                % (os.path.basename(path), flag[0][:80], flag[1][:80]))
    if args.r8_verdict or args.r8_drop_note or args.r8_cite:
        tgt = (args.r8_verdict or args.r8_cite or [args.r8_drop_note])[0]
        i8 = reg_text.find(vmap8['r8_heading'])
        lines = reg_text[i8:].split('\n')
        hit = False
        for i, l in enumerate(lines):
            if l.startswith('| %s |' % tgt) and len(split_row(l)) == 3:
                cells = split_row(l)
                if args.r8_verdict:
                    cells[1] = ' %s ' % args.r8_verdict[1]
                    log('NEGATIVE CONTROL: r8 verdict of %s -> %s in memory (only R25 can catch it)' % (tgt, args.r8_verdict[1]))
                elif args.r8_cite:
                    if args.r8_cite[1] not in cells[2]:
                        break
                    cells[2] = cells[2].replace(args.r8_cite[1], args.r8_cite[2])
                    log('NEGATIVE CONTROL: r8 note of %s cites %s instead of %s in memory (only R25 can catch it)'
                        % (tgt, args.r8_cite[2], args.r8_cite[1]))
                lines[i] = '' if args.r8_drop_note else '|' + '|'.join(cells) + '|'
                if args.r8_drop_note:
                    log('NEGATIVE CONTROL: r8 note of %s removed in memory (only R25 can catch it)' % tgt)
                hit = True
                break
        if not hit:
            pre0.append('r8 control target %s not found' % tgt)
        reg_text = reg_text[:i8] + '\n'.join(lines)
    if args.r8_dup_note:
        tgt, word = args.r8_dup_note
        i8 = reg_text.find(vmap8['r8_heading'])
        lines = reg_text[i8:].split('\n')
        hit = False
        for i, l in enumerate(lines):
            if l.startswith('| %s |' % tgt) and len(split_row(l)) == 3:
                cells = split_row(l)
                cells[1] = ' %s ' % word
                lines.insert(i + 1, '|' + '|'.join(cells) + '|')
                log('NEGATIVE CONTROL: second r8 note of %s with verdict %s appended in memory (only R25 can catch it)'
                    % (tgt, word))
                hit = True
                break
        if not hit:
            pre0.append('r8 control target %s not found' % tgt)
        reg_text = reg_text[:i8] + '\n'.join(lines)
    if args.r8_dup_row:
        lines = reg_text.split('\n')
        hit = [i for i, l in enumerate(lines) if l.startswith('| %s |' % args.r8_dup_row) and len(split_row(l)) == 7]
        if len(hit) != 1:
            pre0.append('r8 control row %s found %d times' % (args.r8_dup_row, len(hit)))
        else:
            lines.insert(hit[0] + 1, lines[hit[0]])
            reg_text = '\n'.join(lines)
            log('NEGATIVE CONTROL: register row %s duplicated in memory (R24 must catch it)' % args.r8_dup_row)
    if args.r8_tr_inject:
        trp = 'publication/2026-12/TECHNICAL_REPORT.md'
        trt = TAMPER.get(trp, rd(trp))
        sec = tr_section(trt, args.r8_tr_inject[0])
        if sec is None:
            pre0.append('r8 control section %s not found' % args.r8_tr_inject[0])
        else:
            k = trt.find(sec) + len(sec.rstrip('\n'))
            TAMPER[trp] = trt[:k] + '\n- ' + args.r8_tr_inject[1] + trt[k:]
            log('NEGATIVE CONTROL: bullet %r inserted at the end of TR %s in memory (only R26 can catch it)'
                % (args.r8_tr_inject[1], args.r8_tr_inject[0]))
    if args.r8_article_revert:
        arp = 'publication/2026-12/POPULAR_SCIENCE_ARTICLE.md'
        art = TAMPER.get(arp, rd(arp))
        if args.r8_article_revert[0] not in art:
            pre0.append('r8 article control text not found')
        TAMPER[arp] = art.replace(args.r8_article_revert[0], args.r8_article_revert[1], 1)
        log('NEGATIVE CONTROL: article text %r reverted to %r in memory (only R26 can catch it)'
            % tuple(args.r8_article_revert))
    if args.r7_verdict or args.r7_drop_note:
        tgt = args.r7_verdict[0] if args.r7_verdict else args.r7_drop_note
        i7 = reg_text.find(vmap7['r7_heading'])
        lines = reg_text[i7:].split('\n')
        hit = False
        for i, l in enumerate(lines):
            if l.startswith('| %s |' % tgt) and len(split_row(l)) == 3:
                cells = split_row(l)
                if args.r7_verdict:
                    cells[1] = ' %s ' % args.r7_verdict[1]
                    lines[i] = '|' + '|'.join(cells) + '|'
                    log('NEGATIVE CONTROL: r7 verdict of %s -> %s in memory (only R21 can catch it)' % (tgt, args.r7_verdict[1]))
                else:
                    lines[i] = ''
                    log('NEGATIVE CONTROL: r7 note of %s removed in memory (only R21 can catch it)' % tgt)
                hit = True
                break
        if not hit:
            pre0.append('r7 control target %s not found' % tgt)
        reg_text = reg_text[:i7] + '\n'.join(lines)
    if args.r7_factor_one:
        trp = 'publication/2026-12/TECHNICAL_REPORT.md'
        trt = rd(trp)
        k = trt.find('\n### 3.14')
        TAMPER[trp] = trt[:k] + '\n- BJK\'s constraint equals $S$ exactly (factor one).' + trt[k:]
        log('NEGATIVE CONTROL: factor-one equality reinstated in TR section 3.13 in memory (only R22 can catch it)')
    if args.r7_tr_inject:
        # r7 revision negative control (R7-REV-03): insert an arbitrary bullet at the end of TR section 3.13
        trp = 'publication/2026-12/TECHNICAL_REPORT.md'
        trt = TAMPER.get(trp, rd(trp))
        k = trt.find('\n### 3.14')
        TAMPER[trp] = trt[:k] + '\n- ' + args.r7_tr_inject + trt[k:]
        log('NEGATIVE CONTROL: bullet %r inserted in TR section 3.13 in memory' % args.r7_tr_inject)
    if args.tamper_sums:
        # r6 negative control: flip the first hex digit of the first hash line of a manifest, in memory only
        t = rd(args.tamper_sums)
        m = re.search(r'^([0-9a-f])', t, re.M)
        if not m:
            pre0.append('tamper-sums target %s has no hash line' % args.tamper_sums)
        else:
            c0 = m.group(1)
            TAMPER[args.tamper_sums] = t[:m.start()] + ('0' if c0 != '0' else '1') + t[m.start() + 1:]
            log('NEGATIVE CONTROL: first hash of %s altered in memory (only rule (h) can catch it)' % args.tamper_sums)
    if args.flip_text:
        fe, fo, fn = args.flip_text
        lines = reg_text.split('\n')
        hit = False
        for i, l in enumerate(lines):
            if l.startswith('| %s |' % fe) and fo in l:
                lines[i] = l.replace(fo, fn, 1)
                hit = True
                log('NEGATIVE CONTROL: %s text %r -> %r (only R13 can catch it)' % (fe, fo, fn))
                break
        if not hit:
            pre0.append('flip-text target %s %r not found' % (fe, fo))
        reg_text = '\n'.join(lines)
    if args.drop_crosswalk:
        lines = reg_text.split('\n')
        keep = [l for l in lines if not l.startswith('| `%s` |' % args.drop_crosswalk)]
        if len(keep) == len(lines):
            pre0.append('drop-crosswalk target %s not found' % args.drop_crosswalk)
        reg_text = '\n'.join(keep)
        log('NEGATIVE CONTROL: crosswalk row %s removed in memory (only R15 can catch it)' % args.drop_crosswalk)
    pre = list(pre0)
    if args.promote:
        pe, ps = args.promote
        lines = reg_text.split('\n')
        hit = False
        for i, l in enumerate(lines):
            if l.startswith('| %s |' % pe):
                cells = split_row(l)
                if len(cells) == 7:
                    old = cells[5].strip()
                    cells[5] = ' %s ' % ps
                    lines[i] = '|' + '|'.join(cells) + '|'
                    log('NEGATIVE CONTROL: %s status %s -> %s (only R11 can catch it)' % (pe, old, ps))
                    hit = True
        if not hit:
            pre.append('promote target %s not found' % pe)
        reg_text = '\n'.join(lines)
    if args.tamper_rule:
        reg_text = reg_text.replace('are never promoted and stay', 'are rarely promoted and stay', 1)
        log('NEGATIVE CONTROL: status-rule text altered in memory (only R10 can catch it)')
    if args.drop_caveat:
        cav = mapping['entries'].get(args.drop_caveat, {}).get('caveat')
        if not cav:
            pre.append('drop-caveat target %s has no caveat' % args.drop_caveat)
        else:
            reg_text = '\n'.join(l.replace(cav, 'caveat omitted') if l.startswith('| %s |' % args.drop_caveat) else l
                                 for l in reg_text.split('\n'))
            log('NEGATIVE CONTROL: caveat of %s removed from its register mapping row (only R11 can catch it)' % args.drop_caveat)
    if args.drop_unlabelled:
        lines = reg_text.split('\n')
        keep = [l for l in lines if not (l.startswith('| %s |' % args.drop_unlabelled) and len(split_row(l)) == 2)]
        if len(keep) == len(lines):
            pre.append('drop-unlabelled target %s not found' % args.drop_unlabelled)
        reg_text = '\n'.join(keep)
        log('NEGATIVE CONTROL: unlabelled-artifact row of %s removed in memory (only R11 can catch it)' % args.drop_unlabelled)
    if args.inject_map:
        ie, ii = args.inject_map[0], int(args.inject_map[1])
        mapping['entries'][ie] = {'maps': [[ii, 'supported', '']], 'coverage': 'full', 'why': 'negative control'}
        log('NEGATIVE CONTROL: %s mapped in memory to disposition [%d] with full coverage (only R11 can catch it)' % (ie, ii))
    if args.drop_record:
        log('NEGATIVE CONTROL: records of task %s ignored (only R11 can catch it)' % args.drop_record)
    cited_override = {}
    if args.cited_revision:
        cited_override[args.cited_revision[0]] = int(args.cited_revision[1])
    # r9: specs of the new C1N/E2S rows are added; nothing earlier is replaced or relaxed
    with open(VALUE_MAP_R9, encoding='utf-8') as fh:
        vmap9 = json.load(fh)
    for e in vmap9['entries']:
        for sp in e['values']:
            if sp['kind'] == 'quote' and not sp.get('standalone'):
                pre.append('value_map_r9.json: quote spec %s/%s is not standalone' % (e['entry'], sp['token']))
    vmap['entries'] += vmap9['entries']
    vmap['assertions'] += vmap9['assertions']
    failures = pre + check(reg_text, vmap, corrupt=args.corrupt, inject=args.inject,
                           replace=args.replace, retag=args.retag, log=log)
    # R14 (r5): the Claim, Kind, Scope and Source cells of every r4 row are byte-identical to the r4 snapshot.
    with open(R4_ROWS, encoding='utf-8') as fh:
        r4rows = json.load(fh)['rows']
    cur = {}
    for line in reg_text.split('\n'):
        if line.startswith('| '):
            cells = split_row(line)
            eid = cells[0].strip().strip('*') if len(cells) == 7 else ''
            if re.match(r'^[A-Z0-9]+(-[A-Za-z0-9]+)+$', eid):
                cur[eid] = hashlib.sha256('\x1f'.join(cells[1:5]).encode('utf-8')).hexdigest()
    n14 = 0
    for eid, h in sorted(r4rows.items()):
        if cur.get(eid) != h:
            failures.append('%s: Claim/Kind/Scope/Source differ from the r4 snapshot (R14)' % eid)
        else:
            n14 += 1
    log('R14: %d of %d r4 rows unchanged in Claim, Kind, Scope and Source' % (n14, len(r4rows)))
    # R15/R16 (r5 revision 1, review findings R5-02 and R5-01); specs in value_map_r5.json.
    failures += check_crosswalk(reg_text, vmap5['crosswalk'], log)
    failures += check_limit_sentences(reg_text, vmap5['limit_sentences'], log)
    # R17 (r6): the Claim, Kind, Scope and Source cells of every r5 row are byte-identical to the r5 snapshot,
    # which make_r5_rows_sha256.py took from the unedited r5 register before any r6 edit.
    with open(R5_ROWS, encoding='utf-8') as fh:
        r5rows = json.load(fh)['rows']
    n17 = 0
    for eid, h in sorted(r5rows.items()):
        if cur.get(eid) != h:
            failures.append('%s: Claim/Kind/Scope/Source differ from the r5 snapshot (R17)' % eid)
        else:
            n17 += 1
    log('R17: %d of %d r5 rows unchanged in Claim, Kind, Scope and Source' % (n17, len(r5rows)))
    # R15 for r6 (B4k steps 3c and 5) and R18 (verdict words and overclaim guard)
    failures += check_crosswalk(reg_text, vmap6['crosswalk'], log)
    failures += check_r6_words(reg_text, vmap6['r6_words'], log)
    # R19 (r7): the Claim, Kind, Scope and Source cells of every r6 row are byte-identical to the r6 snapshot,
    # which make_r6_rows_sha256.py took from the unedited r6 register before any r7 edit.
    with open(R6_ROWS, encoding='utf-8') as fh:
        r6rows = json.load(fh)['rows']
    n19 = 0
    for eid, h in sorted(r6rows.items()):
        if cur.get(eid) != h:
            failures.append('%s: Claim/Kind/Scope/Source differ from the r6 snapshot (R19)' % eid)
        else:
            n19 += 1
    log('R19: %d of %d r6 rows unchanged in Claim, Kind, Scope and Source' % (n19, len(r6rows)))
    with open(R6_STATUS, encoding='utf-8') as fh:
        r6status = json.load(fh)['status']
    failures += check_r7(reg_text, vmap7, r6status, log)
    # R23 (r8): the Claim, Kind, Scope and Source cells of every r7 row are byte-identical to the r7 snapshot,
    # which make_r7_rows_sha256.py took from the unedited r7 register before any r8 edit.
    with open(R7_ROWS, encoding='utf-8') as fh:
        r7rows = json.load(fh)['rows']
    n23 = 0
    for eid, h in sorted(r7rows.items()):
        if cur.get(eid) != h:
            failures.append('%s: Claim/Kind/Scope/Source differ from the r7 snapshot (R23)' % eid)
        else:
            n23 += 1
    for eid in sorted(set(cur) - set(r7rows) - set(vmap9['r9_new_ids'])):   # r9: only declared r9 rows exempt
        failures.append('%s: row not in the r7 snapshot (R23; r8 adds no entry; not a declared r9 row)' % eid)
    log('R23: %d of %d r7 rows unchanged in Claim, Kind, Scope and Source' % (n23, len(r7rows)))
    with open(R7_STATUS, encoding='utf-8') as fh:
        r7status = json.load(fh)['status']
    failures += check_r8(reg_text, vmap8, r7status, log, r9_new=vmap9['r9_new_ids'])
    failures += check_r9(reg_text, vmap9, log)
    failures += check_r10(reg_text, vmap10, log)   # r10: R29-R31 (additive)
    failures += check_r11(reg_text, vmap11, mapping11, log)   # r11: R32-R34 (additive)
    records = load_records(mapping, drop_task=args.drop_record)
    failures += check_reviews(reg_text, mapping, baseline, records, cited_override, log)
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
