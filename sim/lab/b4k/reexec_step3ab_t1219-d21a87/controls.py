#!/usr/bin/env python3
"""Positive and negative controls for compare.py (PREREG.md E6).  Works only on scratch copies of the committed references.

    python3 -I sim/lab/b4k/reexec_step3ab_t1219-d21a87/controls.py [<log path>]

Each control copies data/lab/b4k/step3 (3a) or data/lab/b4k/step3b (3b) to $LAB_SCRATCH/reexec_t1219/controls/<name>/,
applies one alteration, runs compare.main(step, committed, altered) and checks the verdict against the expected outcome.
Exit code 0 iff every control behaves as expected.
"""
import csv, os, re, shutil, sys

sys.dont_write_bytecode = True   # no __pycache__ in the repository
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import compare  # noqa: E402

REF = {'3a': 'data/lab/b4k/step3', '3b': 'data/lab/b4k/step3b'}
SCR = os.path.join(os.environ.get('LAB_SCRATCH') or 'data/lab/scratch', 'reexec_t1219', 'controls')
REPRO = ('REPRODUCED-BYTE-IDENTICAL', 'REPRODUCED-WITHIN-TOLERANCE')


def edit_cell(path, row, col, fn):
    with open(path, newline='') as f:
        r = list(csv.reader(f))
    j = r[0].index(col)
    old = r[row][j]
    r[row][j] = fn(old)
    assert r[row][j] != old
    with open(path, 'w', newline='') as f:
        csv.writer(f, lineterminator='\n').writerows(r)
    return '%s row %d %s: %r -> %r' % (os.path.basename(path), row, col, old, r[row][j])


def edit_line(path, prefix, fn):
    L = open(path).read().split('\n')
    for i, l in enumerate(L):
        if l.lstrip(' ').startswith(prefix):
            old = l
            L[i] = fn(l)
            assert L[i] != old
            open(path, 'w').write('\n'.join(L))
            return 'summary.txt %r -> %r' % (old[:70], L[i][:70])
    raise SystemExit('prefix not found: ' + prefix)


def last_digit(s):
    m = re.match(r'^(.*\d)(e[-+]\d+)$', s)
    body, ex = m.group(1), m.group(2)
    d = body[-1]
    return body[:-1] + ('1' if d != '1' else '2') + ex


def tally(l):
    return re.sub(r'FAIL=(\d+)', lambda m: 'FAIL=%d' % (int(m.group(1)) + 1), l, count=1)


CONTROLS = [
    # name, expectation ('BYTE' | 'REJECT' | 'ND' | 'WITHIN'), alteration(dir) -> description
    ('positive_self', 'BYTE', lambda d: 'none (committed vs itself)'),
    ('neg_i_verdict', 'REJECT', lambda d: edit_cell(d + '/results.csv', 1, 'verdict', lambda v: 'INDEX-MISMATCH')),
    ('neg_ii_rule_a', 'REJECT', lambda d: edit_cell(d + '/results.csv', 1, 'rule_a', lambda v: 'PASS' if v == 'FAIL' else 'FAIL')),
    ('neg_iii_bracket_lam_hi_last_digit', 'REJECT', lambda d: edit_cell(d + '/bracket.csv', 1, 'lam_hi', last_digit)),
    ('neg_iv_gate_G1', 'REJECT', lambda d: edit_line(d + '/summary.txt', 'GATE G1', lambda l: l.replace('-> PASS', '-> FAIL'))),
    ('neg_v_rule_a_tally', 'REJECT', lambda d: edit_line(d + '/summary.txt', 'RULE (a) binding', tally)),
    ('neg_vi_missing_bracket', 'ND', lambda d: (os.remove(d + '/bracket.csv'), 'bracket.csv removed')[1]),
    ('neg_vii_timing_only', 'WITHIN', lambda d: edit_cell(d + '/results.csv', 1, 'cert_seconds', lambda v: '999.9') + ' ; '
     + edit_line(d + '/summary.txt', 'RUNTIME ', lambda l: l.replace('total=', 'total=9'))),
    ('neg_viii_rule_a_checks_result', 'REJECT', lambda d: edit_cell(
        d + '/checks.csv', [i for i, r in enumerate(csv.reader(open(d + '/checks.csv'))) if r[-1] == 'floating-pair-binding'][0],
        'result', lambda v: 'PASS' if v == 'FAIL' else 'FAIL')),
]


def main(logp=None):
    out = []
    ok_all = True
    for step in ('3a', '3b'):
        for name, exp, alter in CONTROLS:
            d = os.path.join(SCR, step, name)
            if os.path.exists(d):
                shutil.rmtree(d)
            shutil.copytree(REF[step], d)
            desc = alter(d)
            log = compare.main(step, REF[step], d)
            v = log[-1].split(' ', 2)[2]
            ok = {'BYTE': v == 'REPRODUCED-BYTE-IDENTICAL', 'REJECT': v not in REPRO and v == 'NOT-REPRODUCED',
                  'ND': v == 'NOT-DETERMINED (operational)', 'WITHIN': v == 'REPRODUCED-WITHIN-TOLERANCE'}[exp]
            ok_all &= ok
            out.append('CONTROL %s %-34s expect %-6s got %-29s -> %s | %s' % (step, name, exp, v, 'OK' if ok else 'UNEXPECTED', desc))
    out.append('CONTROLS: %s' % ('ALL AS EXPECTED' if ok_all else 'SOME UNEXPECTED'))
    txt = '\n'.join(out) + '\n'
    sys.stdout.write(txt)
    if logp:
        open(logp, 'w').write(txt)
    return 0 if ok_all else 1


if __name__ == '__main__':
    sys.exit(main(*sys.argv[1:2]))
