#!/usr/bin/env python3
"""D1 r11 addendum 1 controls for check_register.py (PREREG_R11_ADDENDUM_1.md sections 2 and 4).

Run from the repository root, after `python3 -IB sim/lab/d1_register/make_r11_precorrection.py` has written the
byte-exact pre-correction drafts to data/lab/scratch/r11_precorrection/:
    python3 -IB sim/lab/d1_register/run_r11_addendum1_controls.py

PC1 is a positive control: the R34 wording rule must flag the pre-correction technical report and article.
NC11-NC14 are negative controls (in-memory tampering; nothing is written to the drafts or the register). Each must
exit 1 with its expected failure text. Logs: data/lab/d1_register/r11/check_r11a1_<NAME>.log. Exit 0 means all
five behaved as required.
"""
import os
import subprocess
import sys

CHK = 'sim/lab/d1_register/check_register.py'
LOG = 'data/lab/d1_register/r11/check_r11a1_%s.log'
PRE = 'data/lab/scratch/r11_precorrection'
NEW73 = ('as rendered in the stage-2b report. That $X_3$ value is a double rounding: the stage-2b report rounds the '
         'underlying value first to the four decimals given in §4.5 and then rounds that rendering again, so it is not '
         'a direct three-decimal rounding of the underlying value (as noted by the cross-provider verification).')
OLD73 = 'rounded to three decimals as in the stage-2b report (§4.5 gives four).'


def controls():
    return [
        ('pc1_precorrection_drafts',
         ['--r11-r34-sources', os.path.join(PRE, 'TECHNICAL_REPORT.md'), os.path.join(PRE, 'POPULAR_SCIENCE_ARTICLE.md')],
         ["TECHNICAL_REPORT.md line", "says 'not re-scored'", "POPULAR_SCIENCE_ARTICLE.md line",
          "says '1.5-fold, so this is a finite-box result'", 'R34: dated r11 header line missing']),
        ('b6d33_promote', ['--r11-promote', 'B6D-33', 'REVIEWED-CROSS-PROVIDER'],
         ["R32: B6D-33 status 'REVIEWED-CROSS-PROVIDER' differs from the r10 baseline"]),
        ('b6d37_promote', ['--r11-promote', 'B6D-37', 'REVIEWED-CROSS-PROVIDER'],
         ["R32: B6D-37 status 'REVIEWED-CROSS-PROVIDER' differs from the r10 baseline"]),
        ('b6d35_drop_axisymmetry', ['--r11-reg-replace', ', and axisymmetry, which the verifier', ', which the verifier'],
         ["R33: r11/B6D-35 note lacks 'and axisymmetry'"]),
        ('tr73_rounding_revert', ['--r11-tr-replace', NEW73, OLD73],
         ["says 'rounded to three decimals as in the stage-2b report'",
          "R34: technical report unit P1 (§7.3) lacks 'That $X_3$ value is a double rounding'"]),
    ]


def main():
    bad = 0
    for name, flags, expect in controls():
        cmd = [sys.executable, '-IB', CHK, '--brief'] + flags
        p = subprocess.run(cmd, capture_output=True, text=True)
        out = p.stdout + p.stderr
        keep = [l for l in out.split('\n')
                if l.startswith(('NEGATIVE CONTROL', 'POSITIVE CONTROL', 'R32', 'R33', 'R34', 'FAIL', 'RESULT'))]
        miss = [e for e in expect if e not in out]
        ok = p.returncode == 1 and not miss
        shown = 'python3 -IB %s --brief %s' % (CHK, ' '.join(repr(f) if (' ' in f or not f) else f for f in flags))
        with open(LOG % name, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write('$ %s\n' % shown[:600])
            fh.write('\n'.join(keep) + '\n')
            fh.write('CONTROL %s: exit %d, expected texts %d/%d present%s -> %s\n'
                     % (name, p.returncode, len(expect) - len(miss), len(expect),
                        '' if not miss else ' (absent: %r)' % miss,
                        ('FLAGGED (as required)' if name.startswith('pc') else 'REJECTED (as required)') if ok
                        else 'NOT DISCRIMINATING'))
        print('%-26s exit %d  %s' % (name, p.returncode, 'OK' if ok else 'NOT DISCRIMINATING'))
        bad += not ok
    print('ALL %d ADDENDUM-1 CONTROLS BEHAVED AS REQUIRED: %s' % (len(controls()), 'YES' if not bad else 'NO'))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
