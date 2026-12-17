#!/usr/bin/env python3
"""D1 r11 negative controls for check_register.py (rules R32-R34; PREREG_R11.md section 5).

Run from the repository root:
    python3 -IB sim/lab/d1_register/run_r11_negcontrols.py

Each control runs check_register.py --brief with one in-memory tampering flag (nothing is written to the register,
the technical report or the article) and writes data/lab/d1_register/r11/check_r11_negcontrol_<NAME>.log
(the command on the first line, then the NEGATIVE CONTROL banner, the R32-R34 lines, the FAIL lines and the
RESULT line). A control passes only if the checker exits 1 AND its output contains the expected failure text.
Exit status 0 means all 10 controls were rejected as required.
"""
import os
import subprocess
import sys

CHK = 'sim/lab/d1_register/check_register.py'
LOG = 'data/lab/d1_register/r11/check_r11_negcontrol_%s.log'
REG = 'publication/2026-12/CLAIMS_REGISTER.md'


def reg_line(prefix):
    with open(REG, encoding='utf-8') as fh:
        hits = [l for l in fh.read().split('\n') if l.startswith(prefix)]
    if len(hits) != 1:
        raise SystemExit('control setup: %r found %d times' % (prefix, len(hits)))
    return hits[0]


def controls():
    n26 = reg_line('| r11/B6D-26 |')
    n21 = reg_line('| r11/B6D-21 |')
    old_art = ('when the boundary condition is swapped; for the energy-slope quantity at separation 24 only, the gap '
               'shrinks from 0.3830 to 0.0773 percentage points as the box grows 1.5-fold: a finite-box result there '
               '[reg-unrev: B6D-17, B6D-33]')
    pre_art = ('when the boundary condition is swapped; at separation 24 the energy-slope gap between the conditions '
               'shrinks from 0.3830 to 0.0773 percentage points as the box grows 1.5-fold, so this is a finite-box '
               'result [reg-unrev: B6D-17, B6D-33]')
    return [
        ('verdict_word', ['--r11-reg-replace', n26, n26.replace('| CONFIRMED-WITH-CORRECTION |', '| CONFIRMED |', 1)],
         'R33: r11/B6D-26 verdict'),
        ('drop_note_row', ['--r11-reg-replace', n21 + '\n', ''], 'R33: r11 note r11/B6D-21 missing'),
        ('status_promoted', ['--r11-promote', 'B6D-22', 'REVIEWED-CROSS-PROVIDER'],
         "R32: B6D-22 status 'REVIEWED-CROSS-PROVIDER' differs from the r10 baseline"),
        ('b6d35_claim_cell', ['--r11-reg-replace', 'This is an **upper order**: no nonzero fifth-order coefficient',
                              'This is an **upper order**: no nonzero fifth-order coefficients'],
         'R32: B6D-35 Claim/Kind/Scope/Source cells differ from the r10 baseline'),
        ('tr73_not_rescored', ['--r11-tr-replace', 'The B6c tests were re-scored under that condition in stage 2c',
                               'The B6c tests were not re-scored under that condition'],
         "says 'not re-scored'"),
        ('tr_u738_revert', ['--r11-tr-replace', '(re-scored in stage 2c, the F1 cell PASSES',
                            '(the two-centre values of U7-15 were not re-scored; the F1 cell PASSES'],
         "says 'not re-scored'"),
        ('tr_joint_limit_r36', ['--r11-tr-replace', 'where it is UNDECIDED; no joint-limit result exists at $R_0=36$.',
                                'where it is UNDECIDED; the joint-limit result at $R_0=36$ is UNDECIDED.'],
         'states a joint limit at R_0=36 without a negation'),
        ('tr_twocentre_correct', ['--r11-tr-replace',
                                  'the two-centre passes cannot be stated as the true outcome, and neither condition '
                                  'is designated correct.',
                                  'the two-centre passes cannot be stated as the true outcome, and the two-centre '
                                  'condition is the correct one.'],
         "says 'two-centre condition is the correct'"),
        ('b6d35_drop_premise_p5', ['--r11-reg-replace', '; P5 ($h$-step taken first), which includes', '; which includes'],   # addendum 1 §4: follows the A2 note text
         "R33: r11/B6D-35 note lacks 'P5 ($h$-step taken first)'"),
        ('article_revert', ['--r11-art-replace', old_art, pre_art], 'R34: POPULAR_SCIENCE_ARTICLE.md'),
    ]


def main():
    bad = 0
    for name, flags, expect in controls():
        cmd = [sys.executable, '-IB', CHK, '--brief'] + flags
        p = subprocess.run(cmd, capture_output=True, text=True)
        out = p.stdout + p.stderr
        keep = [l for l in out.split('\n')
                if l.startswith(('NEGATIVE CONTROL', 'R32', 'R33', 'R34', 'FAIL', 'RESULT'))]
        ok = p.returncode == 1 and expect in out
        shown = 'python3 -IB %s --brief %s' % (CHK, ' '.join(
            repr(f) if (' ' in f or not f) else f for f in flags))
        with open(LOG % name, 'w', encoding='utf-8') as fh:
            fh.write('$ %s\n' % shown[:600])
            fh.write('\n'.join(keep) + '\n')
            fh.write('CONTROL %s: exit %d, expected %r %s -> %s\n'
                     % (name, p.returncode, expect, 'present' if expect in out else 'ABSENT',
                        'REJECTED (as required)' if ok else 'NOT DISCRIMINATING'))
        print('%-24s exit %d  %s' % (name, p.returncode, 'REJECTED' if ok else 'NOT DISCRIMINATING'))
        bad += not ok
    print('ALL %d CONTROLS REJECTED: %s' % (len(controls()), 'YES' if not bad else 'NO'))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
