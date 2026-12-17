#!/usr/bin/env python3
"""D1 r11 addendum 1: before/after runs of the read-only D2 section checkers and the article checker.

Run from the repository root:
    python3 -IB sim/lab/d1_register/run_r11_a1_section_checkers.py

'before' = a copy of this tree in data/lab/scratch/r11_a1_before/ in which the two addendum-1 edits (A1 in the
technical report, A2 in the register) are reversed, i.e. the inherited t1217-27cbc0 state; 'after' = a copy of
this tree in data/lab/scratch/r11_a1_after/. Checkers run only on the copies, so no checker output or cache is
written into the working tree. The FAIL-line diff is written to data/lab/d1_register/r11/section_checkers_a1.log.
"""
import os
from collections import Counter
import subprocess
import sys

ROOT = os.getcwd()
SCR = os.path.join(ROOT, 'data/lab/scratch')
OUT = 'data/lab/d1_register/r11/section_checkers_a1.log'
TR = 'publication/2026-12/TECHNICAL_REPORT.md'
REG = 'publication/2026-12/CLAIMS_REGISTER.md'
A1_NEW = ('as rendered in the stage-2b report. That $X_3$ value is a double rounding: the stage-2b report rounds the '
          'underlying value first to the four decimals given in §4.5 and then rounds that rendering again, so it is not '
          'a direct three-decimal rounding of the underlying value (as noted by the cross-provider verification).')
A1_OLD = 'rounded to three decimals as in the stage-2b report (§4.5 gives four).'
A2_NEW_START = 'P5 ($h$-step taken first), which includes'
A2_NEW_END = 'remainder $O(RL^{-5})$ without a logarithm, VER:128).'
A2_OLD = ('P5 ($h$-step taken first); coercivity and the scattering bound $w=e-E=O(L^{-5})$; fixed aspect ratio and '
          '$L_z>R/2$; inner-region stress matching.')
CHECKERS = [['python3', '-IB', 'sim/lab/d2_report/check_section7.py'],
            ['python3', '-IB', 'sim/lab/d2_report/check_section4_force.py'],
            ['python3', '-IB', 'sim/lab/d2_report/check_section4_force_r6.py'],
            ['python3', '-IB', 'sim/lab/d3_article/check_article.py']]


def copy_tree(dst):
    subprocess.run(['rsync', '-a', '--delete', '--exclude', 'data/lab/scratch/', '--exclude', '.lab/',
                    ROOT + '/', dst + '/'], check=True)


def rep(path, old, new):
    with open(path, encoding='utf-8', newline='') as fh:
        t = fh.read()
    if t.count(old) != 1:
        raise SystemExit('setup: %r found %d times in %s' % (old[:60], t.count(old), path))
    with open(path, 'w', encoding='utf-8', newline='') as fh:
        fh.write(t.replace(old, new, 1))


def run(tree, cmd):
    p = subprocess.run([sys.executable if c == 'python3' else c for c in cmd], cwd=tree, capture_output=True,
                       text=True, env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'))
    out = p.stdout + p.stderr
    return p.returncode, [l for l in out.split('\n') if l.startswith('FAIL')], \
        [l for l in out.split('\n') if l.startswith(('RESULT', 'body word count'))]


def main():
    before, after = os.path.join(SCR, 'r11_a1_before'), os.path.join(SCR, 'r11_a1_after')
    copy_tree(before)
    copy_tree(after)
    rep(os.path.join(before, TR), A1_NEW, A1_OLD)
    reg = open(os.path.join(before, REG), encoding='utf-8', newline='').read()
    i = reg.index(A2_NEW_START)
    j = reg.index(A2_NEW_END, i) + len(A2_NEW_END)
    with open(os.path.join(before, REG), 'w', encoding='utf-8', newline='') as fh:
        fh.write(reg[:i] + A2_OLD + reg[j:])
    lines = ['# D1 r11 addendum 1 checker runs. Read-only checkers, unchanged. before = inherited t1217-27cbc0 state '
             '(A1 and A2 reversed in a scratch copy); after = final tree (scratch copy).', '']
    for cmd in CHECKERS:
        rb, fb, sb = run(before, cmd)
        ra, fa, sa = run(after, cmd)
        new = list((Counter(fa) - Counter(fb)).elements())   # multiset difference: duplicates count
        gone = list((Counter(fb) - Counter(fa)).elements())
        lines.append('$ %s' % ' '.join(cmd))
        lines.append('exit %d (before: exit %d); FAIL lines before: %d, after: %d' % (ra, rb, len(fb), len(fa)))
        lines += ['summary after: ' + s for s in sa]
        lines.append('FAIL lines new in addendum 1: ' + ('none' if not new else ''))
        lines += ['  + ' + l for l in new]
        lines.append('FAIL lines removed in addendum 1: ' + ('none' if not gone else ''))
        lines += ['  - ' + l for l in gone]
        lines.append('')
    with open(OUT, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('\n'.join(lines))
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
