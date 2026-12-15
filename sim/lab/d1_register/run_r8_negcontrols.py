#!/usr/bin/env python3
"""D1 r8 negative controls for check_register.py (rules R24-R26).

Run from the repository root:
    python3 -IB sim/lab/d1_register/run_r8_negcontrols.py

Each control runs check_register.py --brief with in-memory tampering flags and writes
data/lab/d1_register/check_r8_negcontrol_<NAME>.log. A control passes only if the checker exits 1 AND
its output contains the expected failure text, so a control cannot pass for an unrelated reason
(for example a missing file). Exit status 0 means every control failed the checker as intended.
The committed log keeps only the diagnostic lines (banner, rule summaries, failures, result, exit status);
the full output is reproduced by rerunning the command recorded on the log's first line.

Revision 1 (review F1-F3) adds the controls marked 'rev1'. The ten original r8 controls are unchanged.
Revision 2 (review of t1215-b8afee, F2-F3) adds the controls marked 'rev2' and one positive control (POSITIVE), which
must exit 0 so the F3 rule is shown not to be a blanket ban. The 23 earlier controls are unchanged.
"""
import re
import subprocess
import sys

CHK = 'sim/lab/d1_register/check_register.py'
LOG = 'data/lab/d1_register/check_r8_negcontrol_%s.log'
S41 = '### 4.1 Derived versus imposed'
S76 = '### 7.6 (e) B6: interactions and sectors imposed rather than derived'
B602_NEW = 'was set by hand: by convention it has the same G value as the scalar sector'
B605_NEW = 'the initial data, the boundary treatment and an explicit charge correction to the interaction energy are'
ANCHOR = 'If matter is a disturbance'

CONTROLS = [
    # name, flags, expected failure text
    ('verdict_word', ['--r8-verdict', 'B6-05', 'CONFIRMED'], "R25: B6-05 verdict 'CONFIRMED' is not exactly 'ERROR-FOUND'"),
    ('drop_note', ['--r8-drop-note', 'B6-23'], 'R25: r8 note of B6-23 missing'),
    ('cite_line', ['--r8-cite', 'B6-19', 'B6V:23', 'B6V:24'], 'R25: B6-19 note does not cite B6V:23'),
    ('repulsive', ['--r8-tr-inject', S76, 'The historical Yukawa control shows a repulsive interaction at R = 12. [reg: B6-23]'],
     "withdrawn token 'repulsive'"),
    ('first_order', ['--r8-tr-inject', S76, 'C1A-09 finds the historical bare-mass formula wrong at first order. [reg: B6-07]'],
     "withdrawn token 'wrong at first order'"),
    ('robust', ['--r8-tr-inject', S76, 'The qualitative Yukawa suppression is robust. [reg: B6-23]'],
     "withdrawn token 'suppression is robust'"),
    ('promote', ['--promote', 'B6-07', 'REVIEWED-CROSS-PROVIDER'], 'R24: B6-07 status'),
    ('article_b602', ['--r8-article-revert', B602_NEW, 'was set by hand to equal the scalar value'],
     "R26: article sentence citing B6-02 still says 'set by hand to equal the scalar value'"),
    ('article_b605', ['--r8-article-revert', B605_NEW, 'the initial data and the boundary treatment are'],
     "R26: no article sentence citing B6-05 says 'explicit charge correction to the interaction energy'"),
    ('b619_tr', ['--r8-tr-inject', S41, "The analytic tails are exact for the model's exterior sigma equation and not an assumption. [reg: B6-19]"],
     "still says \"are exact for the model's exterior\""),
    # rev1 (F3): exact citation tokens and duplicate rows
    ('cite_support', ['--r8-cite', 'B6-06', 'B6V:56–65', 'B6V:12–13'], 'R25: B6-06 note cites B6V:12–13'),
    ('cite_range', ['--r8-cite', 'B6-05', 'B6V:17', 'B6V:17–27'], 'R25: B6-05 note cites B6V:17–27'),
    ('dup_note', ['--r8-dup-note', 'B6-05', 'CONFIRMED'], 'R25: r8 table has more than one note for B6-05'),
    ('dup_note_same', ['--r8-dup-note', 'B6-19', 'MISSING-PREMISE'], 'R25: r8 table has more than one note for B6-19'),
    ('dup_row', ['--r8-dup-row', 'B6-07'], 'R24: register row B6-07 occurs more than once'),
    # rev1 (F1): observable of the charge estimator
    ('b605_static_force_tr', ['--r8-tr-inject', S41, 'The charge estimator enters the static force estimate. [reg: B6-05]'],
     "withdrawn token 'static force estimate'"),
    ('b605_static_force_note', ['--r8-cite', 'B6-05', '**TEST 3A like-charge interaction-energy estimate**', 'static force estimate'],
     "R25: B6-05 note still says 'static force estimate'"),
    ('article_b605_force', ['--r8-article-revert', 'charge correction to the interaction energy', 'charge correction to the force'],
     "R26: article sentence citing B6-05 says 'correction to the force'"),
    # rev1 (F2): article sentences citing entries the article does not cite today
    ('article_b619_denial', ['--r8-article-revert', ANCHOR,
                             'The analytic tails are exact for the model’s exterior and need no assumption [reg: B6-19]. ' + ANCHOR],
     "R26: article sentence citing B6-19 lacks 'static source-free spherical exterior'"),
    ('article_b622_premise', ['--r8-article-revert', ANCHOR,
                              'No scalar metric of this kind can give the observed light bending [reg: B6-22]. ' + ANCHOR],
     "R26: article sentence citing B6-22 lacks 'static monopole'"),
    ('article_b607_order', ['--r8-article-revert', ANCHOR,
                            'The historical bare-mass formula was found badly wrong [reg: B6-07]. ' + ANCHOR],
     "R26: article sentence citing B6-07 lacks 'second order'"),
    ('article_b623_force', ['--r8-article-revert', ANCHOR,
                            'The massive-mediator control shows the two lumps pushing each other apart at short range [reg: B6-23]. ' + ANCHOR],
     "R26: article sentence citing B6-23 lacks 'trial'"),
    ('article_b604_quote', ['--r8-article-revert', ANCHOR,
                            'The model predicts a frame-dragging rate of 39.2 mas/yr [reg: B6-04]. ' + ANCHOR],
     "R26: article sentence citing B6-04 says '39.2' without 'quoted figure'"),
    # rev2 (review F2): complete citation expressions; the reviewer's counterexample first
    ('cite_append_comma', ['--r8-cite', 'B6-01', 'B6V:13', 'B6V:13, 999'],
     'R25: B6-01 note cites B6V:999, which its spec does not list'),
    ('cite_append_and', ['--r8-cite', 'B6-01', 'B6V:13', 'B6V:13 and 999'],
     'R25: B6-01 note cites B6V:999, which its spec does not list'),
    ('cite_glued', ['--r8-cite', 'B6-01', 'B6V:13', 'B6V:13a'], 'R25: B6-01 note has an unparseable B6V citation'),
    # rev2 (review F3): suppression must be restricted to the displayed comparison; the reviewer's counterexample first
    ('article_b623_all_separations', ['--r8-article-revert', ANCHOR,
                                      'The trial shows Yukawa suppression at all separations [reg: B6-23]. ' + ANCHOR],
     "R26: article sentence citing B6-23 asserts suppression without 'displayed comparison'"),
    ('article_b623_generalised', ['--r8-article-revert', ANCHOR,
                                  'The trial shows Yukawa suppression in the displayed comparison across unlike '
                                  'estimators, and so at all separations [reg: B6-23]. ' + ANCHOR],
     "R26: article sentence citing B6-23 generalises the suppression with 'all separations'"),
    ('article_b623_robust', ['--r8-article-revert', ANCHOR,
                             'The displayed comparison across unlike estimators shows a robust suppression '
                             '[reg: B6-23]. ' + ANCHOR],
     "R26: article sentence citing B6-23 generalises the suppression with 'robust'"),
    ('tr_b623_screen', ['--r8-tr-inject', S76,
                        'The massive mediator screens the interaction at all separations. '
                        '[reg: B6-23; NUMERICAL_OBSERVATION; UNREVIEWED]'],
     "citing B6-23 asserts suppression without 'displayed comparison'"),
]

# rev2: positive control. Correctly restricted B6-23 wording must NOT fail, so the F3 rule is not a blanket ban.
POSITIVE = [
    ('b623_restricted', ['--r8-article-revert', ANCHOR,
                         'In the displayed comparison across unlike estimators, the trial value at R = 44 is smaller '
                         'in magnitude, so the comparison suggests suppression there only [reg: B6-23]. ' + ANCHOR]),
]
POSLOG = 'data/lab/d1_register/check_r8_poscontrol_%s.log'


def main():
    bad = 0
    for name, flags, expect in CONTROLS:
        cmd = [sys.executable, '-IB', CHK, '--brief'] + flags + ['--log', LOG % name]
        p = subprocess.run(cmd, capture_output=True, text=True)
        ok = p.returncode == 1 and expect in p.stdout
        bad += not ok
        # keep the committed log small (patch-size limit): only the control banner, the inventory line, the
        # rule summaries, the status-rule line, the failures and the result, plus the exit status
        keep = [l for l in p.stdout.split('\n')
                if re.match(r'^(NEGATIVE CONTROL|entries=|R\d+[a-z]?: |status rule|FAIL|RESULT)', l)]
        with open(LOG % name, 'w', encoding='utf-8') as fh:
            fh.write('$ python3 -IB %s --brief %s\n' % (CHK, ' '.join(repr(f) for f in flags)))
            fh.write('\n'.join(keep) + '\nexit status: %d; expected failure text present: %s\n'
                     % (p.returncode, expect in p.stdout))
        print('%-24s exit %d  %s  (expects %r)' % (name, p.returncode, 'OK' if ok else 'CONTROL FAILED', expect))
    print('r8 negative controls: %d of %d behave as required' % (len(CONTROLS) - bad, len(CONTROLS)))
    pbad = 0
    for name, flags in POSITIVE:
        cmd = [sys.executable, '-IB', CHK, '--brief'] + flags + ['--log', POSLOG % name]
        p = subprocess.run(cmd, capture_output=True, text=True)
        ok = p.returncode == 0 and 'NEGATIVE CONTROL' in p.stdout and 'RESULT: PASS' in p.stdout
        pbad += not ok
        keep = [l for l in p.stdout.split('\n')
                if re.match(r'^(NEGATIVE CONTROL|entries=|R\d+[a-z]?(?: \(rev2\))?: |status rule|FAIL|RESULT)', l)]
        with open(POSLOG % name, 'w', encoding='utf-8') as fh:
            fh.write('$ python3 -IB %s --brief %s\n' % (CHK, ' '.join(repr(f) for f in flags)))
            fh.write('\n'.join(keep) + '\nexit status: %d; expected: exit 0 (positive control)\n' % p.returncode)
        print('%-24s exit %d  %s  (positive control, expects exit 0)' % (name, p.returncode, 'OK' if ok else 'CONTROL FAILED'))
    print('r8 positive controls: %d of %d behave as required' % (len(POSITIVE) - pbad, len(POSITIVE)))
    return 1 if (bad or pbad) else 0


if __name__ == '__main__':
    sys.exit(main())
