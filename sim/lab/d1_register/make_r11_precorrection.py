#!/usr/bin/env python3
"""D1 r11 addendum 1: reconstruct the pre-correction technical report and article (positive control for R34).

Run from the repository root:
    python3 -IB sim/lab/d1_register/make_r11_precorrection.py [OUTDIR]

OUTDIR defaults to data/lab/scratch/r11_precorrection (the sanctioned scratch area; nothing there is evidence).
The script reverses every D1 r11 edit of publication/2026-12/TECHNICAL_REPORT.md and POPULAR_SCIENCE_ARTICLE.md
by exact, unique string replacement and compares the SHA-256 of the result with the pre-edit digests recorded in
data/lab/d1_register/r11/PREREG_R11.md. Exit 0 only if both reconstructions are byte-exact. It writes nothing
outside OUTDIR and edits no draft.
"""
import hashlib
import os
import sys

TR = 'publication/2026-12/TECHNICAL_REPORT.md'
ART = 'publication/2026-12/POPULAR_SCIENCE_ARTICLE.md'
WANT = {TR: '9a0a8664b79319fee657b826c2475ba66398a2ea6898c2bff7eee29b390410ac',     # PREREG_R11.md, timing paragraph
        ART: '90b35d8101c46c5bf9708a1e92399840760dc2cc9b9100c6e318f8e6b99f5166'}


def one_line(text, anchor):
    hits = [l for l in text.split('\n') if anchor in l]
    if len(hits) != 1:
        raise SystemExit('setup: anchor %r found on %d lines' % (anchor, len(hits)))
    return hits[0]


def rep(text, old, new):
    if text.count(old) != 1:
        raise SystemExit('setup: %r found %d times' % (old[:70], text.count(old)))
    return text.replace(old, new, 1)


def reverse_tr(t):
    t = rep(t, one_line(t, '> **D1 r11 corrections (lab task D1 r11 with D2 r17') + '\n', '')
    b73 = one_line(t, '- **[NUMERICAL_OBSERVATION]** Under the two-centre exterior condition the G_r52, $R_0=36$ cell')
    t = rep(t, b73, '- **[NUMERICAL_OBSERVATION]** Under the two-centre exterior condition the G_r52, $R_0=36$ cell '
                    'becomes −0.240% ($X_1$), −0.303% ($X_2$) and +0.040% ($X_3$); the B6c tests were not re-scored '
                    'under that condition, so whether the stage-2a failures at that cell are artefacts of the '
                    'origin-centred condition is open. [unreg: U7-15] [reg: B6D-20; OPEN_QUESTION; UNREVIEWED]')
    u15 = one_line(t, '| U7-15 |')
    u15b = rep(u15, '; the B6c tests were re-scored there in stage 2c and PASS under the two-centre condition on the '
                    'tested finite grids (B6D-22, B6D-23).', '; B6c tests not re-scored there.')
    u15b = rep(u15b, '; `publication/2026-12/CLAIMS_REGISTER.md` rows B6D-22, B6D-23 |', ' |')
    t = rep(t, u15, u15b)
    u38 = one_line(t, '| U7-38 |')
    i = u38.index('(re-scored in stage 2c, the F1 cell PASSES')
    j = u38.index('; open question [reg: B6D-20', i)
    t = rep(t, u38, u38[:i] + '(the two-centre values of U7-15 were not re-scored)' + u38[j:])
    u39 = one_line(t, '| U7-39 |')
    i = u39.index('; re-scored in stage 2c, (b) and (c) PASS')
    j = u39.index('; open question [reg: B6D-20', i)
    t = rep(t, u39, u39[:i] + ', which were not re-scored under the two-centre condition' + u39[j:])
    t = rep(t, 'test (a) was re-scored there in stage 2c (D2 r6 update; the earlier contrary wording was removed in '
               'D1 r11): the failure', 'test (a) was not re-scored there. D2 r6 update: re-scored in stage 2c; the failure')
    t = rep(t, '($X_3$); re-scored in stage 2c (D2 r6 update; the earlier contrary wording was removed in D1 r11): '
               'the (b)/(c)', '($X_3$); not re-scored. D2 r6 update: re-scored in stage 2c; the (b)/(c)')
    return t


def reverse_art(t):
    return rep(t, 'when the boundary condition is swapped; for the energy-slope quantity at separation 24 only, the gap '
                  'shrinks from 0.3830 to 0.0773 percentage points as the box grows 1.5-fold: a finite-box result there '
                  '[reg-unrev: B6D-17, B6D-33]',
               'when the boundary condition is swapped; at separation 24 the energy-slope gap between the conditions '
               'shrinks from 0.3830 to 0.0773 percentage points as the box grows 1.5-fold, so this is a finite-box '
               'result [reg-unrev: B6D-17, B6D-33]')


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else 'data/lab/scratch/r11_precorrection'
    os.makedirs(out, exist_ok=True)
    bad = 0
    for path, fn in ((TR, reverse_tr), (ART, reverse_art)):
        with open(path, 'rb') as fh:
            cur = fh.read().decode('utf-8')
        pre = fn(cur).encode('utf-8')
        dig = hashlib.sha256(pre).hexdigest()
        dst = os.path.join(out, os.path.basename(path))
        with open(dst, 'wb') as fh:
            fh.write(pre)
        ok = dig == WANT[path]
        bad += not ok
        print('%s: %s -> %s sha256 %s (%s)' % ('OK' if ok else 'MISMATCH', path, dst, dig,
                                              'equals the PREREG_R11.md pre-edit digest' if ok else
                                              'expected ' + WANT[path]))
    print('RECONSTRUCTION: %s' % ('BYTE-EXACT' if not bad else 'NOT BYTE-EXACT'))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
