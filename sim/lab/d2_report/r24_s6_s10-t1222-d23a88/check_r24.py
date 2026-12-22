#!/usr/bin/env python3
"""check_r24.py (v5) -- D2 r24 with D1 r17 (task t1222-d23a88) edit checker.

C0  the two base files match the pre-edit SHA-256 recorded in PREREG.sha256.txt
C1  register: same set of entry rows (no entry added or deleted); for every entry the ID, Kind,
    Status and Reviews cells equal the base (all other cells are compared too and listed)
C2  report: every changed line lies in the header log, in §§6.3-6.6, or in §10.4/§10.5;
    register: the only changes are one inserted block immediately before the D1 r16 revision
    note heading (the D1 r17 revision note) and one block appended at the end of the file
    (the r17 per-entry notes)
C3  every number in the value map occurs on its anchored edited line and equals the value
    recomputed from its committed source file
C4  the G7-2c row of §10.4 is unchanged
C5  the §10.4 heading keeps its line number (no locator into lines above it shifts)
C6  (v3) every numeric token on the full text of every changed line is either a C3-recomputed value-map token or
    a declared literal (c6_declared_literals.json, with provenance); every changed line is declared and every
    declared line is changed, so C6 does not depend on the base text (review R1 of revision 1)
C7a (v3) every ensemble size on a changed line is classified by its clause (frozen / independent audit) and equals
    the size of that ensemble in the data (frozen: rows of ens_e2_*.csv; audit: the K argument in runs.json)
C7b (v3) beta is read from the E2-3 executable; D, the boosted null-depth phase, the boost map and every truncated
    rectangle [0,L/D]x[0,DL] on the report E2S-07 bullet and the register r17/E2S-07 note agree with it
C8  (v4, review R1 of revision 2) ordered attribution: each attributed value is extracted through a pattern that fixes
    its clause and position (E2-2a f quantile triple d=2,3,4 and the full-precision d=4 quantile; frozen K=400 and
    independent K=200 paired z values bound to the zero / finite target and to the verdict word given by the
    |z| <= 3 rule, which is first validated against every recorded label; the G3 setting quoted as completed must be
    the bracket row whose phase completed with its binding items IDENTICAL, the setting quoted as killed / open the
    row whose phase timed out). The ordered tuple must equal the tuple recomputed from the data, and each clause must
    match exactly once.
C8d (v5, review R2 of revision 3, task t1222-c2141f) ordered exact means of E2S-07: on the report E2S-07 derivation line
    the means quoted 'for the massive wave at rest' and 'boosted' and the continuum must equal, in that order and at the
    displayed precision (7 / 7 / 4 decimals), the mass_rest and mass_boost rows of section6/e2_3_quadrature.csv
    (column panels24, column continuum); the 7-decimal values must also equal the audit 2048-panel middle=-2 Simpson
    row of quadrature.csv; the register r17/E2S-07 'Simpson values (rest, boost)' pair must equal that row at 8 decimals.
    The C8 label-rule line also reports the per-file split of the recorded labels and whether the ID sets coincide.

Usage (repository root):
  python3 -I sim/lab/d2_report/r24_s6_s10-t1222-d23a88/check_r24.py \
      --base-report <pre-edit TECHNICAL_REPORT.md> --base-register <pre-edit CLAIMS_REGISTER.md> \
      [--report publication/2026-12/TECHNICAL_REPORT.md] [--register publication/2026-12/CLAIMS_REGISTER.md]
The pre-edit files are the versions on main before this task (hashes in PREREG.sha256.txt).
Exit 0 iff all rules pass.
"""
import argparse, collections, csv, difflib, hashlib, json, math, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
DATA = os.path.join(ROOT, 'data/lab/d2_report/r24_s6_s10-t1222-d23a88')
fails = []


def F(rule, msg):
    fails.append(rule)
    print('FAIL %s %s' % (rule, msg))


def ok(rule, msg):
    print('ok   %s %s' % (rule, msg))


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def rows(p):
    with open(os.path.join(ROOT, p), newline='') as f:
        return list(csv.DictReader(f))


ap = argparse.ArgumentParser()
ap.add_argument('--base-report', required=True)
ap.add_argument('--base-register', required=True)
ap.add_argument('--report', default=os.path.join(ROOT, 'publication/2026-12/TECHNICAL_REPORT.md'))
ap.add_argument('--register', default=os.path.join(ROOT, 'publication/2026-12/CLAIMS_REGISTER.md'))
a = ap.parse_args()

# ---- C0
pre = {}
for line in open(os.path.join(DATA, 'PREREG.sha256.txt')):
    h, p = line.split(None, 1)
    pre[p.strip()] = h
for base, key in ((a.base_report, 'publication/2026-12/TECHNICAL_REPORT.md'), (a.base_register, 'publication/2026-12/CLAIMS_REGISTER.md')):
    if sha(base) == pre.get(key):
        ok('C0', '%s base hash matches PREREG (%s...)' % (key, pre[key][:12]))
    else:
        F('C0', '%s base hash %s does not match PREREG %s' % (key, sha(base)[:12], pre.get(key, '?')[:12]))

B_rep = open(a.base_report).read().split('\n')
N_rep = open(a.report).read().split('\n')
B_reg = open(a.base_register).read().split('\n')
N_reg = open(a.register).read().split('\n')

# ---- C1
ID_RE = re.compile(r'^\| ([A-Z0-9]+(?:-[A-Za-z0-9]+)+) \|')


def entries(lines):
    out = {}
    for i, l in enumerate(lines):
        m = ID_RE.match(l)
        if m:
            cells = [c.strip() for c in l.strip().strip('|').split(' | ')]
            out.setdefault(m.group(1), []).append(cells)
    return out


be, ne = entries(B_reg), entries(N_reg)
if set(be) != set(ne):
    F('C1', 'entry set differs: added %s deleted %s' % (sorted(set(ne) - set(be)), sorted(set(be) - set(ne))))
else:
    ok('C1', '%d entry IDs, none added or deleted' % len(be))
changed_cells = []
key_changes = 0
for eid in sorted(set(be) & set(ne)):
    if len(be[eid]) != len(ne[eid]):
        F('C1', '%s row count %d -> %d' % (eid, len(be[eid]), len(ne[eid])))
        continue
    for rb, rn in zip(be[eid], ne[eid]):
        if len(rb) != len(rn):
            F('C1', '%s cell count changed' % eid)
            continue
        if len(rb) >= 7:  # main-table entry row: ID | Claim | Kind | Scope | Source | Status | Reviews
            for idx, name in ((0, 'ID'), (2, 'Kind'), (5, 'Status'), (6, 'Reviews')):
                if rb[idx] != rn[idx]:
                    key_changes += 1
                    F('C1', '%s %s cell changed: %r -> %r' % (eid, name, rb[idx][:60], rn[idx][:60]))
        for k, (x, y) in enumerate(zip(rb, rn)):
            if x != y:
                changed_cells.append((eid, k))
if not key_changes:
    ok('C1', 'no ID, Kind, Status or Reviews cell changed')
if changed_cells:
    F('C1', 'other entry cells changed (none are pre-registered as changing in r17): %s' % changed_cells[:10])
else:
    ok('C1', 'no other entry cell changed (Claim, Scope, Source identical)')
log = os.environ.get('CHECK_R24_FIELDLOG')
if log:
    with open(log, 'w') as f:
        f.write('# register entry rows compared: base (pre-edit, sha256 %s) vs edited\n' % sha(a.base_register))
        for eid in sorted(be):
            rb = be[eid][0]
            rn = ne.get(eid, [[]])[0]
            st = 'IDENTICAL' if be[eid] == ne.get(eid) else 'DIFFERS'
            f.write('%s\tkind=%s\tstatus=%s\t%s\n' % (eid, rb[2] if len(rb) > 2 else '', rb[5] if len(rb) > 5 else '', st))


# ---- C2 report regions (indices in the given line list)
def region_report(lines):
    def idx(pred, start=0):
        for i in range(start, len(lines)):
            if pred(lines[i]):
                return i
        return None
    out = idx(lambda l: l.startswith('## Outline'))
    s63 = idx(lambda l: l.startswith('### 6.3 '))
    s67 = idx(lambda l: l.startswith('### 6.7 '))
    s104 = idx(lambda l: l.startswith('### 10.4 '))
    e10 = idx(lambda l: l.strip() == '<!-- D2-SECTION-10-END -->')
    return [(2, out - 1, 'header log'), (s63, s67 - 1, '§§6.3-6.6'), (s104, e10 - 1, '§§10.4-10.5')]


def inside(regs, i1, i2):
    # half-open [i1, i2); for an insertion (i1 == i2) the insertion point must be strictly inside
    for lo, hi, name in regs:
        if i1 == i2:
            if lo < i1 <= hi + 1 and i1 > lo:
                return name
        elif lo <= i1 and i2 - 1 <= hi:
            return name
    return None


RB, RN = region_report(B_rep), region_report(N_rep)
sm = difflib.SequenceMatcher(None, B_rep, N_rep, autojunk=False)
nrep = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal':
        continue
    nrep += 1
    rb, rn = inside(RB, i1, i2), inside(RN, j1, j2)
    if rb and rn and rb == rn:
        ok('C2', 'report %s base lines %d-%d -> new %d-%d in %s' % (tag, i1 + 1, i2, j1 + 1, j2, rb))
    else:
        F('C2', 'report %s base lines %d-%d -> new %d-%d outside the permitted sections (%s/%s): %r' % (
            tag, i1 + 1, i2, j1 + 1, j2, rb, rn, (N_rep[j1] if j1 < len(N_rep) else B_rep[i1])[:80]))
ok('C2', '%d changed blocks in the report' % nrep)

# register: only pure inserts, before the r16 note heading or at end of file
h16 = [i for i, l in enumerate(B_reg) if l.startswith('## D1 r16 revision note')]
sm = difflib.SequenceMatcher(None, B_reg, N_reg, autojunk=False)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal':
        continue
    block = N_reg[j1:j2]
    core = [l for l in block if l.strip()]
    # the diff may anchor the insertion on the blank line before the r16 heading; the block must then
    # consist of exactly one '## D1 r17 revision note' heading plus non-heading paragraph lines
    if (tag == 'insert' and h16 and i1 in (h16[0] - 1, h16[0]) and core and core[0].startswith('## D1 r17 revision note')
            and not any(l.startswith('#') for l in core[1:])):
        ok('C2', 'register: D1 r17 revision note inserted before the r16 note (%d lines)' % len(block))
    elif tag == 'insert' and i1 >= len(B_reg) - 1 and any(l.startswith('### Per-entry notes, r17') for l in block):
        bad = [l for l in block if l.strip() and not (l.startswith('### Per-entry notes, r17') or l.startswith('| r17/') or l.startswith('| Item |') or l.startswith('|---'))]
        if bad:
            F('C2', 'register: appended block contains non-r17-note lines: %r' % bad[0][:80])
        else:
            ok('C2', 'register: r17 per-entry notes appended at end (%d lines)' % len(block))
    else:
        F('C2', 'register %s base lines %d-%d -> new %d-%d is not a dated-note insertion: %r' % (
            tag, i1 + 1, i2, j1 + 1, j2, (N_reg[j1] if j1 < len(N_reg) else B_reg[i1])[:80]))

# ---- C3 value map
S6 = 'data/lab/d2_report/section6/'
AX = 'data/lab/e2_xverify_t1222-755f26/'
cons = {r['id']: r for r in rows(S6 + 'consistency.csv')}
mc = {r['field']: r for r in rows(AX + 'mc_summary.csv')}
ens2 = rows(S6 + 'ens_e2_2.csv')
hist = open(os.path.join(ROOT, S6 + 'historical_binary_output_O3.txt')).read()
arch = dict(re.findall(r'True d = (\d) .*?f_meas = ([0-9.]+)', hist))
mr = [l for l in open(os.path.join(ROOT, S6 + 'reimpl_archived_seeds_O3.txt')) if l.startswith('MR,2,')][0].split(',')


def quant(a_, key):
    xs = [float(r[key]) for r in ens2]
    lo = sum(x < a_ for x in xs); hi = sum(x > a_ for x in xs)
    return '%.4f' % ((lo + 0.5 * (len(xs) - lo - hi)) / len(xs))


def zmc(field, tgt):
    r = mc[field]
    return '%+.2f' % ((float(r['mean']) - float(r[tgt])) / float(r['SE']))


quad = [r for r in rows(AX + 'quadrature.csv') if r['panels'] == '2048' and r['middle'] == '-2'][0]
g3 = {(r['item'], r['setting']): r for r in rows('data/lab/b4k/reexec_step3c-t1221-0eef92/verdicts.csv')}
g3cnt = re.search(r'IDENTICAL (\d+), DIFFERS (\d+), NOT-DETERMINED (\d+)', g3[('OVERALL', 'all')]['note']).groups()
g3runs = {r['phase']: r for r in json.load(open(os.path.join(ROOT, 'data/lab/b4k/reexec_step3c-t1221-0eef92/runs.json')))}
br = {r['setting']: r for r in rows('data/lab/b4k/step3c/bracket.csv')}
b6 = rows('data/lab/b6d/reexec_stage1_2a-t1221-6e3d9b/verdicts.csv')
b6runs = json.load(open(os.path.join(ROOT, 'data/lab/b6d/reexec_stage1_2a-t1221-6e3d9b/runs.json')))
cmpf = open(os.path.join(ROOT, AX + 'cmp_files.txt')).read()
bias = {d: '%+.4f' % (sum(float(r['d' + d]) for r in ens2) / len(ens2) - int(d)) for d in '234'}

VM = [
    # (file, anchor on the same line, token, recomputed value)
    ('report', '$f_{\\rm meas}$: 0.250574', '0.5725', quant(float(arch['2']), 'f2')),
    ('report', '$f_{\\rm meas}$: 0.250574', '0.2350', quant(float(arch['3']), 'f3')),
    ('report', '$f_{\\rm meas}$: 0.250574', '0.1325', quant(float(arch['4']), 'f4')),
    ('report', '$f_{\\rm meas}$: 0.250574', '0.1300', quant(float(mr[7]), 'f4')),
    # v2 (review finding R2): v1 compared arch['2'] with itself and did not check d=3, d=4; all three
    # printed archived fractions are now literal tokens compared with the printed historical output
    ('report', '$f_{\\rm meas}$: 0.250574', ': 0.250574,', ': %s,' % arch['2']),
    ('report', '$f_{\\rm meas}$: 0.250574', ' 0.111828, 0.047889 (printed)', ' %s, %s (printed)' % (arch['3'], arch['4'])),
    ('report', '$f_{\\rm meas}$: 0.250574', '+0.31, −0.64, +0.03', ', '.join(cons['C-E2-2-f%s' % d]['z'] for d in '234').replace('-', '−')),
    ('report', 'E2-3 four test fields', '(+3.27)', '(%s)' % cons['C-E2-3-boost-minus-rest-0']['z']),
    ('report', 'E2-3 four test fields', '(+1.51)', '(%s)' % cons['C-E2-3-boost-minus-rest-quad']['z']),
    ('report', 'E2-3 four test fields', '$z$ = +2.66', '$z$ = ' + zmc('boost-rest', 'continuum')),
    ('report', 'E2-3 four test fields', '$z$ = +1.49', '$z$ = ' + zmc('boost-rest', 'finite')),
    ('report', 'stands on the three INCONSISTENT', '+6.72, +3.29, +6.56', ', '.join(zmc(f, 'continuum') for f in ('light', 'rest', 'boost'))),
    ('report', 'cannot isolate a violation of Lorentz covariance; its nonzero exact value', '0.0008173', '%.7f' % (-float(quad['rest_minus_boost']))),
    ('report', '| E2-R |', '$z$ = +2.66', '$z$ = ' + zmc('boost-rest', 'continuum')),
    ('report', '| E2-R |', '$z$ = +3.27', '$z$ = ' + cons['C-E2-3-boost-minus-rest-0']['z']),
    ('report', '| E2-R |', 'eight committed section-6 data files', '%s committed section-6 data files' % {8: 'eight'}.get(cmpf.count('REPRODUCED-BYTE-IDENTICAL') - 1, '?')),
    ('report', '| G3 |', 'with 12 items IDENTICAL, 0 DIFFERS and 6 NOT-DETERMINED', 'with %s items IDENTICAL, %s DIFFERS and %s NOT-DETERMINED' % g3cnt),
    ('report', '| G3 |', '526.5 s phase A', '%.1f s phase A' % g3runs['A']['wall_seconds']),
    ('report', '| G3 |', 'killed at 540.1 s (cap 540 s)', 'killed at %.1f s (cap %d s)' % (g3runs['B']['wall_seconds'], g3runs['B']['cap_seconds'])),
    ('report', '| G3 |', '323.2/316.4 s (A) and 390.4/395.3 s (B)', '%s/%s s (A) and %s/%s s (B)' % (br['A']['seconds_lo'], br['A']['seconds_hi'], br['B']['seconds_lo'], br['B']['seconds_hi'])),
    ('report', '| G3 |', '$[3.536115, 3.608875]\\times10^{-8}$', '$[%s, %s]\\times10^{-8}$' % ('%.6f' % (float(br['A']['lam_lo']) * 1e8), '%.6f' % (float(br['A']['lam_hi']) * 1e8))),
    ('report', '| G3 |', '`n_neg` 600/599, `sign detQ` −1/+1', '`n_neg` %s/%s, `sign detQ` %s/+%s' % (br['A']['n_neg_lo'], br['A']['n_neg_hi'], br['A']['signdetQ_lo'].replace('-', '−'), br['A']['signdetQ_hi'])),
    ('report', '| B6d-S1/2a |', 'over the 13 binding items', 'over the %d binding items' % sum(1 for r in b6 if r['binding'] == '1' and r['item'] != 'GOVERNING')),
    ('report', '| B6d-S1/2a |', '(21 receipts', '(%d receipts' % len(b6runs)),
    ('register', '| r17/E2S-04 |', '0.5725, 0.2350, 0.1325', ', '.join(quant(float(arch[d]), 'f' + d) for d in '234')),
    ('register', '| r17/E2S-04 |', '0.1300', quant(float(mr[7]), 'f4')),
    ('register', '| r17/E2S-04 |', '(−0.0002, +0.0015, +0.0008)', '(%s)' % ', '.join(bias[d] for d in '234').replace('-', '−')),
    ('register', '| r17/E2S-06 |', '($z$ = +3.27)', '($z$ = %s)' % cons['C-E2-3-boost-minus-rest-0']['z']),
    ('register', '| r17/E2S-06 |', '($z$ = +2.66)', '($z$ = %s)' % zmc('boost-rest', 'continuum')),
    ('register', '| r17/E2S-06 |', '($z$ = +1.49)', '($z$ = %s)' % zmc('boost-rest', 'finite')),
    ('register', '| r17/E2S-06 |', '+6.72, +3.29, +6.56', ', '.join(zmc(f, 'continuum') for f in ('light', 'rest', 'boost'))),
    ('register', '| r17/E2S-07 |', '(0.01607427, 0.01689155)', '(%.8f, %.8f)' % (float(quad['rest']), float(quad['boost']))),
    # v2 (review findings R2, R4): §10.5 rows and further repeated quotations
    ('report', '| U10-22 |', 'CONSISTENT ($z$ = +2.66)', 'CONSISTENT ($z$ = %s)' % zmc('boost-rest', 'continuum')),
    ('report', '| U10-22 |', 'INCONSISTENT ($z$ = +3.27)', 'INCONSISTENT ($z$ = %s)' % cons['C-E2-3-boost-minus-rest-0']['z']),
    ('report', '| U10-22 |', 'eight section-6 files', '%s section-6 files' % {8: 'eight'}.get(cmpf.count('REPRODUCED-BYTE-IDENTICAL') - 1, '?')),
    ('report', '| U10-20 |', '12 IDENTICAL, 0 DIFFERS, 6 NOT-DETERMINED', '%s IDENTICAL, %s DIFFERS, %s NOT-DETERMINED' % g3cnt),
    ('report', '| U10-20 |', 'sealed 540 s cap', 'sealed %d s cap' % g3runs['B']['cap_seconds']),
    ('register', '| r17/E2S-04 |', 'fractions 0.250574, 0.111828 and 0.047889 (printed', 'fractions %s, %s and %s (printed' % (arch['2'], arch['3'], arch['4'])),
    ('register', '| r17/E2S-04 |', '(+0.31, −0.64, +0.03)', '(%s)' % ', '.join(cons['C-E2-2-f%s' % d]['z'] for d in '234').replace('-', '−')),
    ('report', '| B6d-S1/2a |', '(3 stage-1, 10 stage-2a)', '(%d stage-1, %d stage-2a)' % tuple(sum(1 for r in b6 if r['binding'] == '1' and r['item'] != 'GOVERNING' and r['family'] == f) for f in ('stage1', 'stage2a'))),
    ('report', '| U10-21 |', 'over 13 binding items', 'over %d binding items' % sum(1 for r in b6 if r['binding'] == '1' and r['item'] != 'GOVERNING')),
]
for fname, anchor, token, val in VM:
    lines = N_rep if fname == 'report' else N_reg
    hit = [l for l in lines if anchor in l]
    if not hit:
        F('C3', '%s: anchor %r not found' % (fname, anchor))
    elif not any(token in l for l in hit):
        F('C3', '%s: token %r not on the anchored line %r' % (fname, token, anchor))
    elif token != val:
        F('C3', '%s: token %r != recomputed %r' % (fname, token, val))
    else:
        ok('C3', '%s %r = %r' % (fname, token, val))

# ---- C6 (v3, review findings R1/R2 of revision 1) completeness, base-independent.
# v2 examined only the words r24 inserted relative to the most similar base line; that word diff depends on the
# base text, and on the exact base it attributed an extra `3` to row G3 (review R1). v3 examines the FULL new text
# of every changed line. Every occurrence of every C3 value-map token whose anchor is on the line is masked (a
# value-map token is masked only after C3 recomputed it). The numeric tokens that remain must equal, as a
# multiset, the declared literals of that line (DECL: each line lists the tokens r24 wrote and the pre-r24 tokens
# kept on the line, with reasons). So any altered, added or deleted number on a changed line fails C6. Every
# declared line must be a changed line, so the examined set does not depend on the base either.
# NUM v3 no longer skips digits that follow `/` (review R2: `L/9` escaped v2).
NUM = re.compile(r'(?<![A-Za-z0-9_.\-^{])\d+(?:\.\d+)?')
DECL = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c6_declared_literals.json')))
DECL = {k: v for k, v in DECL.items() if not k.startswith('_')}


def lkey(l):
    if l.startswith('> **D2 r22'):
        return 'header'
    m = re.match(r'\| ([^|]+?) \|', l)
    if m:
        return m.group(1)
    tags = re.findall(r'\[reg: ([A-Z0-9]+-\d+);', l)
    if tags:
        return 'bullet ' + tags[0]
    return l[:40]


def changed_lines(B, N):
    out = []
    sm_ = difflib.SequenceMatcher(None, B, N, autojunk=False)
    for tag, i1, i2, j1, j2 in sm_.get_opcodes():
        if tag != 'equal':
            out.extend(N[j1:j2])
    return out


vm_ok = {(f, an, tok) for f, an, tok, val in VM if tok == val}
c6n = 0
seen = set()
CH = {}
for fname, B, N in (('report', B_rep, N_rep), ('register', B_reg, N_reg)):
    CH[fname] = [l for l in changed_lines(B, N) if l.strip()]
    for line in CH[fname]:
        k = lkey(line)
        seen.add(fname + ' ' + k)
        masked = line
        for f, an, tok in sorted(vm_ok, key=lambda x: -len(x[2])):
            if f == fname and an in line:
                masked = masked.replace(tok, ' VMTOKEN ')
        got = sorted(NUM.findall(masked))
        if fname + ' ' + k not in DECL:
            F('C6', '%s changed line %r is not declared' % (fname, k[:40]))
        d = DECL.get(fname + ' ' + k, {})
        want = sorted(d.get('r24', []) + d.get('pre_r24', []))
        c6n += len(got)
        if got != want:
            extra = sorted((collections.Counter(got) - collections.Counter(want)).elements())
            missing = sorted((collections.Counter(want) - collections.Counter(got)).elements())
            F('C6', '%s line %r: undeclared or unchecked numbers %s; declared but absent %s' % (fname, k[:40], extra, missing))
        else:
            ok('C6', '%s line %r: %d numeric tokens outside the value map, all declared' % (fname, k[:40], len(got)))
for k in sorted(set(DECL) - seen):
    F('C6', 'declared line %r is not a changed line' % k[:60])
ok('C6', '%d numeric tokens examined on %d changed lines' % (c6n, len(seen)))

# ---- C7 (v3, review finding R2) meaning checks that a multiset cannot make.
# C7a ensemble attribution: every ensemble-size token on a changed line is classified by its clause and must equal
# the size of the ensemble the clause names. Frozen size = data rows of the frozen section-6 ensemble files;
# audit size = the argument of the recorded command that wrote the audit's MC output (runs.json).
K_FROZEN = {len(rows(S6 + f)) for f in ('ens_e2_1.csv', 'ens_e2_2.csv', 'ens_e2_3.csv')}
K_AUDIT = {int(x) for r in json.load(open(os.path.join(ROOT, AX + 'runs.json'))) for x in re.findall(r'\$W/ind (\d+) >\$W/mc\b', r['command'])}
if len(K_FROZEN) != 1 or len(K_AUDIT) != 1:
    F('C7a', 'ensemble sizes not unique in the data: frozen %s audit %s' % (K_FROZEN, K_AUDIT))
KF, KA = min(K_FROZEN), min(K_AUDIT)
CLAUSES = [  # (pattern capturing the size, ensemble named by the clause)
    (r'frozen K=(\d+)', 'frozen'),
    (r'as at K=(\d+)', 'frozen'),
    (r'K=(\d+) rows of `data/lab/d2_report/section6/', 'frozen'),
    (r'(\d+)-seed ensembles?\b', 'frozen'),
    (r'independent K=(\d+)', 'audit'),
    (r'K=(\d+) rows of `data/lab/e2_xverify_t1222-755f26/', 'audit'),
    (r'\(K=(\d+): \$z\$ = \+6\.72, \+3\.29, \+6\.56\)', 'audit'),  # the audit's continuum z values (C3)
]
TOK = re.compile(r'K=(\d+)|(\d+)-seed')
c7a = 0
for fname in ('report', 'register'):
    for line in CH[fname]:
        for m in TOK.finditer(line):
            cls = []
            for pat, ens in CLAUSES:
                for mm in re.finditer(pat, line):
                    if mm.start(1) == m.start(1 if m.group(1) else 2):
                        cls.append(ens)
            c7a += 1
            v = int(m.group(1) or m.group(2))
            ctx = line[max(0, m.start() - 40):m.end() + 30]
            if len(cls) != 1:
                F('C7a', '%s %r: ensemble size in an unclassified clause: %r' % (fname, lkey(line)[:30], ctx))
            elif v != {'frozen': KF, 'audit': KA}[cls[0]]:
                F('C7a', '%s %r: %s ensemble given as %d, data say %d: %r' % (fname, lkey(line)[:30], cls[0], v, {'frozen': KF, 'audit': KA}[cls[0]], ctx))
ok('C7a', '%d ensemble-size tokens examined (frozen K=%d, audit K=%d)' % (c7a, KF, KA))

# C7b boost map and truncated rectangle: beta is read from the E2-3 executable; D = sqrt((1+beta)/(1-beta)) and the
# null-depth phase coefficients gamma(1-beta) = 1/D, gamma(1+beta) = D are recomputed; on the two lines that state
# the change of variables the phase, the map, D and every rectangle [0,L/n]x[0,nL] must agree with them, and the
# reversed map may appear only as the named replaced map.
src = open(os.path.join(ROOT, 'sim/e2_poisson_causal_network.cpp')).read()
bm = re.search(r'double m = ([0-9.]+), beta = ([0-9.]+), gam = 1\.0 / std::sqrt\(1\.0 - beta \* beta\);', src)
phase = 'std::cos(m * gam * (t - beta * x))' in src and 'double t_i = (u[i] + v[i]) / std::sqrt(2.0);' in src and 'double x_i = (u[i] - v[i]) / std::sqrt(2.0);' in src
if not bm or not phase:
    F('C7b', 'E2-3 parameters or boosted phase not found in sim/e2_poisson_causal_network.cpp')
else:
    beta = float(bm.group(2)); gam = 1 / math.sqrt(1 - beta * beta); Dv = math.sqrt((1 + beta) / (1 - beta))
    Di = int(round(Dv))
    if abs(Dv - Di) > 1e-12 or abs(gam * (1 - beta) - 1 / Dv) > 1e-12 or abs(gam * (1 + beta) - Dv) > 1e-12:
        F('C7b', 'D = %r is not an integer or the phase coefficients do not reduce to 1/D, D' % Dv)
    targets = [('report', l) for l in N_rep if '[reg: E2S-07; DERIVATION; UNREVIEWED]' in l and 'change of variables' in l] + \
              [('register', l) for l in N_reg if l.startswith('| r17/E2S-07 |')]
    if len(targets) != 2:
        F('C7b', 'expected the report E2S-07 bullet and the register r17/E2S-07 note, found %d lines' % len(targets))
    for fname, l in targets:
        req = {'beta': '$\\beta=%s$' % bm.group(2), 'phase': '$-m(u/D+Dv)/\\sqrt2$ with $D=%d$' % Di,
               'map': '$(u,v)\\to(u/D,Dv)$', 't': '$t=-(u+v)/\\sqrt2$', 'x': '$x=-(u-v)/\\sqrt2$'}
        for name, s in req.items():
            if s not in l:
                F('C7b', '%s E2S-07: required %s expression %r missing or altered' % (fname, name, s))
        rect = re.findall(r'\[0,L/(\d+)\]\\times\[0,(\d+)L\]', l)
        if not rect or len(rect) != l.count('[0,L/') or any(int(p) != Di or int(q) != Di for p, q in rect):
            F('C7b', '%s E2S-07: truncated rectangle(s) %s do not equal [0,L/%d]x[0,%dL] (count of "[0,L/" = %d)' % (fname, rect, Di, Di, l.count('[0,L/')))
        Dset = set(re.findall(r'\$D=(\d+)\$', l))
        if Dset != {str(Di)}:
            F('C7b', '%s E2S-07: D values %s, expected {%d}' % (fname, sorted(Dset), Di))
        rev = [m.start() for m in re.finditer(r'\(u,v\)\\to\(Du,v/D\)|u\\to Du\$, \$v\\to v/D', l)]
        if any('reversed map' not in l[max(0, p - 20):p] for p in rev):
            F('C7b', '%s E2S-07: reversed boost map stated outside the named replaced-map clause' % fname)
        if not any(x == 'C7b' for x in fails):
            ok('C7b', '%s E2S-07: beta=%s, D=%d, phase, map and rectangle [0,L/%d]x[0,%dL] agree with the executable' % (fname, bm.group(2), Di, Di, Di))

# ---- C8 (v4, review finding R1 of revision 2) ordered attribution. C3 checks that each quoted token occurs on its
# anchored line and C6 checks the multiset of numbers per line; neither fixes WHICH quantity a number is quoted for,
# so a permutation of two correct values passed. C8 extracts every attributed value through a pattern that fixes its
# scientific clause and position and compares the ORDERED tuple with the tuple recomputed from the data. Each pattern
# must match exactly once on its target line (a reworded or missing clause fails, it is never skipped).
def norm(s):
    return s.replace('−', '-').replace('**', '')


def LAB(z):  # paired / continuum consistency label: CONSISTENT iff |z| <= 3 (validated below against the records)
    return 'INCONSISTENT' if abs(float(z)) > 3 else 'CONSISTENT'


bad_lab = [r['id'] for r in cons.values() if LAB(r['z']) != r['verdict']]
ax_ver = {r['id']: r for r in rows(AX + 'verdicts.csv')}
bad_lab += [k for k, r in ax_ver.items() if k.startswith('C-') and LAB(r['inputs'].split()[-1]) != r['recomputed']]
if bad_lab:
    F('C8', 'the |z| <= 3 label rule does not reproduce recorded labels: %s' % bad_lab)
else:
    ok('C8', 'the |z| <= 3 label rule reproduces all %d recorded consistency labels (frozen consistency.csv and audit verdicts.csv)' % (
        len(cons) + sum(1 for k in ax_ver if k.startswith('C-'))))
_axc = {k for k in ax_ver if k.startswith('C-')}
ok('C8', 'label split (v5, review R3): %d frozen labels in consistency.csv + %d audit labels in verdicts.csv; ID sets %s (%d common IDs)' % (
    len(cons), len(_axc), 'identical' if set(cons) == _axc else 'DIFFERENT', len(set(cons) & _axc)))
mcz = {f: (float(r['zcontinuum']), float(r['zfinite'])) for f, r in mc.items()}
Z = lambda x: '%+.2f' % x
fq = tuple(quant(float(arch[d]), 'f' + d) for d in '234')
tf_all_typical = all(ax_ver['T-f' + d]['recomputed'] == 'TYPICAL' for d in '234')
# G3: completed vs not-completed setting from runs.json (timed_out) joined with bracket.csv (setting letter = phase)
# and the per-setting binding items of verdicts.csv
g3done = [p for p in ('A', 'B') if str(g3runs[p]['timed_out']) == 'False' and all(
    g3[(it, p)]['result'] == 'IDENTICAL' for it in ('I5 n_neg/sign detQ', 'I6 outcome', 'I7 eigenvalue location (statement)', 'I8 dgeev vs location'))]
g3open = [p for p in ('A', 'B') if str(g3runs[p]['timed_out']) == 'True' and all(
    g3[(it, p)]['result'] == 'NOT-DETERMINED' for it in ('I5 n_neg/sign detQ', 'I6 outcome', 'I7 eigenvalue location (statement)'))]
SET = lambda p: '(%.2f, %s, %d)' % (float(br[p]['omega']), br[p]['h'], int(float(br[p]['r_max'])))
if len(g3done) != 1 or len(g3open) != 1:
    F('C8', 'G3 data do not give exactly one completed and one timed-out setting: %s %s' % (g3done, g3open))
    g3done, g3open = g3done or ['?'], g3open or ['?']
SETD = SET(g3done[0]) if g3done[0] != '?' else '?'
SETO = SET(g3open[0]) if g3open[0] != '?' else '?'
V = r'([+−-]?[0-9.]+)'
# C8d (v5): ordered exact means of E2S-07 from the section-6 Gauss-Legendre file, cross-checked against the audit Simpson row
q6 = {r['field']: r for r in rows(S6 + 'e2_3_quadrature.csv')}
QM = ('%.7f' % float(q6['mass_rest']['panels24']), '%.7f' % float(q6['mass_boost']['panels24']),
      '%.4f' % float(q6['mass_rest']['continuum']))
if q6['mass_rest']['continuum'] != q6['mass_boost']['continuum']:
    F('C8', 'C8d: rest and boosted continuum values differ in e2_3_quadrature.csv')
if QM[:2] != ('%.7f' % float(quad['rest']), '%.7f' % float(quad['boost'])):
    F('C8', 'C8d: section-6 means %s disagree with the audit Simpson row at 7 decimals' % (QM[:2],))
W = r'\**([A-Z]+)\**'
ST = r'(\([0-9.]+, [0-9.]+, [0-9]+\))'
C8 = [  # (label, file, line selector, pattern, expected ordered tuple)
    ('C8a E2-2a f quantiles (d=2,3,4) + full-precision d=4', 'report', '| E2-2a $d_{\\rm MM}$',
     r'\$f_\{\\rm meas\}\$ \(audit t1222-755f26 .*?\): all ([A-Z]+) \(quantiles ' + V + ', ' + V + ', ' + V +
     r' with the printed archived values; with the full-precision archived \$f\$ for \$d=4\$ the quantile is ' + V + r', still ([A-Z]+)\)',
     ('TYPICAL' if tf_all_typical else '?',) + fq + (quant(float(mr[7]), 'f4'), 'TYPICAL')),
    ('C8a E2-2a f quantiles (d=2,3,4) + full-precision d=4', 'register', '| r17/E2S-04 |',
     W + r' \(quantiles ' + V + ', ' + V + ', ' + V + r'; with the full-precision archived value for \$d=4\$, ' + V + r', still ([A-Z]+)\)',
     ('TYPICAL' if tf_all_typical else '?',) + fq + (quant(float(mr[7]), 'f4'), 'TYPICAL')),
    ('C8b frozen K=400 continuum (light, rest, boost)', 'report', '| E2-3 four test fields |',
     r'vs continuum \$\\Box\\phi\$, ([A-Z]+) for the lightlike wave \(\$z\$ = ' + V + r'\), massive wave at rest \(' + V + r'\) and boosted \(' + V + r'\)',
     (LAB(cons['C-E2-3-cont-light']['z']), cons['C-E2-3-cont-light']['z'], cons['C-E2-3-cont-mass_rest']['z'], cons['C-E2-3-cont-mass_boost']['z'])),
    ('C8b frozen K=400 paired (zero, finite)', 'report', '| E2-3 four test fields |',
     r'paired boost-minus-rest ([A-Z]+) with zero \(' + V + r'\) and ([A-Z]+) with the exact finite-setup difference \(' + V + r'\), the frozen K=(\d+) verdicts',
     (cons['C-E2-3-boost-minus-rest-0']['verdict'], cons['C-E2-3-boost-minus-rest-0']['z'], cons['C-E2-3-boost-minus-rest-quad']['verdict'],
      cons['C-E2-3-boost-minus-rest-quad']['z'], str(KF))),
    ('C8b independent K=200 paired (zero, finite)', 'report', '| E2-3 four test fields |',
     r'the independent K=(\d+) paired classification of audit t1222-755f26 \(`mc_summary\.csv`\) gave ([A-Z]+) with zero \(\$z\$ = ' + V +
     r'\) and ([A-Z]+) with the exact finite value \(\$z\$ = ' + V + r'\)',
     (str(KA), LAB(mcz['boost-rest'][0]), Z(mcz['boost-rest'][0]), LAB(mcz['boost-rest'][1]), Z(mcz['boost-rest'][1]))),
    ('C8b frozen K=400 paired zero test', 'register', '| r17/E2S-06 |',
     r'paired boosted-minus-rest verdict ' + W + r' with zero \(\$z\$ = ' + V + r'\) is the frozen K=(\d+) result',
     (cons['C-E2-3-boost-minus-rest-0']['verdict'], cons['C-E2-3-boost-minus-rest-0']['z'], str(KF))),
    ('C8b independent K=200 paired (zero, finite)', 'register', '| r17/E2S-06 |',
     r'independent K=(\d+) paired classification gave ' + W + r' with zero \(\$z\$ = ' + V + r'\) and ' + W +
     r' with the exact finite value \(\$z\$ = ' + V + r'\)',
     (str(KA), LAB(mcz['boost-rest'][0]), Z(mcz['boost-rest'][0]), LAB(mcz['boost-rest'][1]), Z(mcz['boost-rest'][1]))),
    ('C8b independent K=200 continuum (light, rest, boost)', 'register', '| r17/E2S-06 |',
     r'continuum comparisons are ([A-Z]+) in both ensembles \(K=(\d+): \$z\$ = ' + V + ', ' + V + ', ' + V + r'\)',
     (('INCONSISTENT' if all(LAB(mcz[f][0]) == LAB(cons['C-E2-3-cont-' + g]['z']) == 'INCONSISTENT' for f, g in (('light', 'light'), ('rest', 'mass_rest'), ('boost', 'mass_boost'))) else 'NOT-ALL-INCONSISTENT'),
      str(KA)) + tuple(Z(mcz[f][0]) for f in ('light', 'rest', 'boost'))),
    ('C8b independent zero test vs frozen (U10-22)', 'report', '| U10-22 |',
     r'independent K=(\d+) paired zero test ([A-Z]+) \(\$z\$ = ' + V + r'\) beside the frozen K=(\d+) ([A-Z]+) \(\$z\$ = ' + V + r'\)',
     (str(KA), LAB(mcz['boost-rest'][0]), Z(mcz['boost-rest'][0]), str(KF), cons['C-E2-3-boost-minus-rest-0']['verdict'], cons['C-E2-3-boost-minus-rest-0']['z'])),
    ('C8d exact means on the fixed square (rest, boosted, continuum)', 'report', '- **DERIVATION** (premises: fixed count $N$ in E2-3',
     r'at \$\\epsilon=0\.08\$, \$L=24\$ is ' + V + r' for the massive wave at rest and ' + V + r' boosted, against the continuum ' + V + r'\.',
     QM),
    ('C8d audit Simpson values (rest, boost)', 'register', '| r17/E2S-07 |',
     r'its Simpson values \(' + V + ', ' + V + r'\) agree with the quadrature values here',
     ('%.8f' % float(quad['rest']), '%.8f' % float(quad['boost']))),
    ('C8c G3 completed setting (binding fields)', 'report', '| G3 |',
     r'and for ' + ST + r' only the binding fields `n_neg` ', (SETD,)),
    ('C8c G3 timed-out setting and phase', 'report', '| G3 |',
     r'The ' + ST + r' evaluations were not completed by the committed pipeline in this record: phase ([A-Z]) hit the sealed (\d+) s per-phase cap and was killed',
     (SETO, g3open[0], '%d' % float(g3runs[g3open[0]]['cap_seconds']) if g3open[0] != '?' else '?')),
    ('C8c G3 open setting', 'report', '| G3 |', r'G3 stays open for ' + ST, (SETO,)),
    ('C8c G3 completed and killed settings (U10-20)', 'report', '| U10-20 |',
     r'prep items and ' + ST + r' binding fields identical; ' + ST + r' evaluations killed at the sealed', (SETD, SETO)),
]
for lab, fname, sel, pat, want in C8:
    lines = [l for l in (N_rep if fname == 'report' else N_reg) if l.startswith(sel)]
    ms = [m for l in lines for m in re.finditer(pat, l)]
    if len(lines) != 1 or len(ms) != 1:
        F('C8', '%s %s: target line count %d, clause matches %d (expected 1, 1)' % (fname, lab, len(lines), len(ms)))
        continue
    got = tuple(norm(x) for x in ms[0].groups())
    want = tuple(norm(str(x)) for x in want)
    if got != want:
        F('C8', '%s %s: quoted %s, data give %s' % (fname, lab, got, want))
    else:
        ok('C8', '%s %s: %s' % (fname, lab, ', '.join(got)))

# ---- C4 G7-2c row unchanged
b = [l for l in B_rep if l.startswith('| G7-2c |')]
n = [l for l in N_rep if l.startswith('| G7-2c |')]
if b and b == n:
    ok('C4', 'G7-2c row unchanged')
else:
    F('C4', 'G7-2c row changed or missing')

# ---- C5 line-number locators: report lines up to the §10.4 heading keep their numbers, so that
# existing `TECHNICAL_REPORT.md:<line>` locators (all below §10.4) stay valid
hb = [i for i, l in enumerate(B_rep) if l.startswith('### 10.4 ')]
hn = [i for i, l in enumerate(N_rep) if l.startswith('### 10.4 ')]
if hb and hb == hn:
    ok('C5', 'the §10.4 heading stays at line %d; no line number above it shifts' % (hb[0] + 1))
else:
    F('C5', '§10.4 heading moved from %s to %s: line-number locators into the report would go stale' % (hb, hn))

print('check_r24 v5: %s (%d failures; rules %s)' % ('PASS' if not fails else 'FAIL', len(fails), ','.join(sorted(set(fails))) or '-'))
sys.exit(1 if fails else 0)
