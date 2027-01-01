#!/usr/bin/env python3
"""OD-011 dated C33 control repair, 2026-12-31 (task t1231-09b038; PREREG.md Part B).

Additive successor to sim/lab/d3_article/run_controls.py; neither that runner,
check_article.py, data/lab/d3_article/controls.txt nor publication/2026-12/REFERENCES.md
is modified.

before: imports the original runner as a module and calls its main() with its
        CONTROLS list unmodified; only its OUT path and SCRATCH directory are
        redirected (OUT -> data/lab/od006_od011_repairs-t1231-09b038/c33_before.txt)
        so the recorded controls.txt is not rewritten. The output is compared
        byte-for-byte with the recorded controls.txt.
after:  C33R, P1, N1, N2 with a scratch copy of REFERENCES.md holding the
        synthetic row SynthOD011Ctl (checker rule unchanged; --references used).
Writes data/lab/od006_od011_repairs-t1231-09b038/c33_before.txt and c33_after.txt.
Run: python3 -I sim/lab/od006_od011_repairs-t1231-09b038/run_controls_c33_successor.py
"""
import hashlib
import importlib.util
import io
import os
import subprocess
import sys
from contextlib import redirect_stdout

sys.dont_write_bytecode = True  # never write __pycache__ into sim/lab/d3_article/

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
ORIG = os.path.join(ROOT, 'sim', 'lab', 'd3_article', 'run_controls.py')
CHECK = os.path.join(ROOT, 'sim', 'lab', 'd3_article', 'check_article.py')
RECORDED = os.path.join(ROOT, 'data', 'lab', 'd3_article', 'controls.txt')
ART = os.path.join(ROOT, 'publication', '2026-12', 'POPULAR_SCIENCE_ARTICLE.md')
REFS = os.path.join(ROOT, 'publication', '2026-12', 'REFERENCES.md')
SCR = os.path.join(os.environ.get('LAB_SCRATCH', os.path.join(ROOT, 'data', 'lab', 'scratch')), 'od011_c33')
OUT = os.path.join(ROOT, 'data', 'lab', 'od006_od011_repairs-t1231-09b038')

KEY = 'SynthOD011Ctl'
ANCHOR = 'these conditions are sufficient for that conclusion [ESTABLISHED: ref needed]'
REPAIRED = 'these conditions are sufficient for that conclusion [ESTABLISHED: %s]' % KEY
EXPECT_C33 = 'Content checked'           # the original C33 expected text, unchanged
EXPECT_N2 = 'in neither REFERENCES.md nor a register cell'
ROW = ('| %s | SYNTHETIC CONTROL ROW (OD-011, 2026-12-31), not a reference | none | '
       'negative control only | %s | none |\n')
LEVEL_LOW = '**Record only**, 2026-12-31 synthetic OD-011 control row, not a reference'
LEVEL_CC = '**Content checked**, 2026-12-31 synthetic OD-011 control row, not a reference'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def refs_with_row(level):
    """Insert the synthetic row directly after the last existing table row (PREREG)."""
    lines = open(REFS, encoding='utf-8').read().splitlines(keepends=True)
    last = max(i for i, l in enumerate(lines) if l.startswith('| '))
    return ''.join(lines[:last + 1]) + ROW % (KEY, level) + ''.join(lines[last + 1:])


def write(name, text):
    p = os.path.join(SCR, name)
    with open(p, 'w', encoding='utf-8', newline='') as fh:
        fh.write(text)
    return p


def check(article, refs):
    r = subprocess.run([sys.executable, '-I', CHECK, '--article', article, '--references', refs],
                       capture_output=True, text=True)
    return r.returncode, [l for l in r.stdout.splitlines() if l.startswith('FAIL:')], r.stdout


def before():
    spec = importlib.util.spec_from_file_location('d3_run_controls_orig', ORIG)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.OUT = os.path.join(OUT, 'c33_before.txt')
    mod.SCRATCH = os.path.join(SCR, 'before')
    buf = io.StringIO()
    with redirect_stdout(buf):
        rc = mod.main()
    got = open(mod.OUT, 'rb').read()
    rec = open(RECORDED, 'rb').read()
    c33 = [l for l in got.decode('utf-8').splitlines() if l.startswith('C33 ')]
    rej = sum(1 for l in got.decode('utf-8').splitlines() if l.endswith('-> REJECTED (ok)'))
    nd = [l.split(':')[0] for l in got.decode('utf-8').splitlines() if l.endswith('-> NOT DISCRIMINATING')]
    return dict(rc=rc, identical=(got == rec), sha_got=sha(got), sha_rec=sha(rec), c33=c33,
                n_controls=len(mod.CONTROLS), rejected=rej, not_discr=nd)


def main():
    os.makedirs(SCR, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    b = before()
    art = open(ART, encoding='utf-8').read()
    if art.count(ANCHOR) < 1:
        raise SystemExit('set-up: C33 anchor not found')
    art_r = art.replace(ANCHOR, REPAIRED, 1)
    p_art_r = write('C33R_article.md', art_r)
    refs_low = refs_with_row(LEVEL_LOW)
    refs_cc = refs_with_row(LEVEL_CC)
    refs_del = open(REFS, encoding='utf-8').read()  # synthetic row deleted == original bytes
    p_low = write('REFERENCES_record_only.md', refs_low)
    p_cc = write('REFERENCES_content_checked.md', refs_cc)
    p_del = write('REFERENCES_row_deleted.md', refs_del)

    L = ['# OD-011 dated C33 repair (2026-12-31), task t1231-09b038 -- "after" runs',
         '# command: python3 -I sim/lab/od006_od011_repairs-t1231-09b038/run_controls_c33_successor.py',
         '# checker: sim/lab/d3_article/check_article.py (unchanged), called with --article and --references',
         '# scratch inputs (not evidence, regenerated by this script): sha256',
         '#   C33R article          %s' % sha(art_r.encode('utf-8')),
         '#   refs Record only      %s' % sha(refs_low.encode('utf-8')),
         '#   refs Content checked  %s' % sha(refs_cc.encode('utf-8')),
         '#   refs row deleted      %s (original REFERENCES.md %s)' % (
             sha(refs_del.encode('utf-8')), sha(open(REFS, 'rb').read())),
         '# synthetic row (Record only): ' + (ROW % (KEY, LEVEL_LOW)).strip(),
         '',
         'BEFORE (original runner, CONTROLS unmodified): main() returned %d; %d controls; %d REJECTED (ok); NOT DISCRIMINATING: %s' % (
             b['rc'], b['n_controls'], b['rejected'], ', '.join(b['not_discr']) or 'none'),
         'BEFORE output byte-identical to recorded data/lab/d3_article/controls.txt: %s (sha256 %s vs %s)' % (
             'yes' if b['identical'] else 'NO', b['sha_got'], b['sha_rec']),
         'BEFORE C33 line: ' + (b['c33'][0] if b['c33'] else '(absent)'),
         '']
    ok = b['identical'] and b['not_discr'] == ['C33 ESTABLISHED key below the content-checked level (review R5)'] \
        and b['rejected'] == b['n_controls'] - 1

    def rec(name, rc, fails, good, note):
        L.append('%s: exit %d, %d FAIL lines -> %s' % (name, rc, len(fails), 'AS PREREGISTERED' if good else 'UNEXPECTED'))
        L.append('    ' + note)
        for f in fails:
            L.append('    ' + f[:240])
        return good

    rc, fails, _ = check(p_art_r, p_low)
    hit = [f for f in fails if EXPECT_C33 in f and KEY in f]
    ok &= rec('C33R repaired C33 (synthetic key at Record only)', rc, fails, rc != 0 and bool(hit),
              "expected: exit != 0 and a FAIL line with %r naming %s -> %s" % (EXPECT_C33, KEY, 'REJECTED (ok)' if rc != 0 and hit else 'NOT DISCRIMINATING'))
    rc, fails, out = check(ART, p_low)
    ok &= rec('P1 unmodified article, scratch REFERENCES copy with synthetic row', rc, fails, rc == 0,
              'expected: exit 0; checker last line: %s' % out.strip().splitlines()[-1])
    rc, fails, out = check(p_art_r, p_cc)
    n1 = not any(EXPECT_C33 in f for f in fails)
    ok &= rec('N1 synthetic key at Content checked', rc, fails, n1 and rc == 0,
              "expected: no FAIL line with %r and exit 0; checker last line: %s" % (EXPECT_C33, out.strip().splitlines()[-1]))
    rc, fails, _ = check(p_art_r, p_del)
    n2 = rc != 0 and any(EXPECT_N2 in f for f in fails) and not any(EXPECT_C33 in f for f in fails)
    ok &= rec('N2 synthetic row deleted from the copy', rc, fails, n2,
              "expected: exit != 0, a FAIL line with %r, none with %r" % (EXPECT_N2, EXPECT_C33))
    L.append('')
    L.append('ALL PART B PREDICTIONS AS PREREGISTERED: %s' % ('yes' if ok else 'NO'))
    # POST-HOC (added after the byte-identity prediction failed; not preregistered and
    # does not change the verdict line above): per-control verdict-level comparison.
    def verdicts(path):
        v = {}
        for l in open(path, encoding='utf-8').read().splitlines():
            if l.startswith('C') and ': exit ' in l:
                name, rest = l.split(': exit ', 1)
                v[name] = (rest.split(',')[0] != '0', 'expected failure present' in rest,
                           rest.rsplit('-> ', 1)[1])
            elif l.startswith('BASELINE') or l.startswith('ALL CONTROLS'):
                v[l.split(':')[0]] = l.split('(')[0].strip() if l.startswith('BASELINE') else l
        return v
    vr, vg = verdicts(RECORDED), verdicts(os.path.join(OUT, 'c33_before.txt'))
    same = [k for k in vr if vg.get(k) == vr[k]]
    diff = [k for k in set(vr) | set(vg) if vg.get(k) != vr.get(k)]
    L.append('')
    L.append('POST-HOC (not preregistered): verdict-level comparison of BEFORE vs recorded controls.txt '
             '(per control: exit non-zero, expected failure present, verdict; plus baseline and final lines)')
    L.append('POST-HOC: %d keys identical, %d differing%s' % (len(same), len(diff), (': ' + ', '.join(sorted(diff))) if diff else ''))
    L.append('POST-HOC: byte-level differences are in FAIL-line counts, one word count and one line number '
             '(see REPORT.md); the checker baseline on the current article: %s' % check(ART, REFS)[2].strip().splitlines()[-1])
    text = '\n'.join(L) + '\n'
    with open(os.path.join(OUT, 'c33_after.txt'), 'w', encoding='utf-8') as fh:
        fh.write(text)
    sys.stdout.write(text)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
