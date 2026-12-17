#!/usr/bin/env python3
"""Negative controls for check_article.py (task D3 r1; C19-C27 added in revision 1, C28-C39 in revision 2, C40-C52 in revision 3, after cross-provider review).

Each control copies the article into the scratch area, applies one corruption,
runs the checker on the copy, and requires a non-zero exit together with the
expected failure text. Writes data/lab/d3_article/controls.txt.
Run: python3 -I sim/lab/d3_article/run_controls.py
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
ART = os.path.join(ROOT, 'publication', '2026-12', 'POPULAR_SCIENCE_ARTICLE.md')
CHECK = os.path.join(HERE, 'check_article.py')
SCRATCH = os.path.join(os.environ.get('LAB_SCRATCH', os.path.join(ROOT, 'data', 'lab', 'scratch')), 'd3_controls')
OUT = os.path.join(ROOT, 'data', 'lab', 'd3_article', 'controls.txt')

MARK = ' [UNREVIEWED – not eligible for release text]'


def sub_once(old, new):
    def f(t):
        if old not in t:
            raise SystemExit('control set-up: anchor not found: %r' % old)
        return t.replace(old, new, 1)
    return f


def truncate(t):
    # keep the title block and Conclusions, drop sections 3-9 (word count below range)
    a = t.index('## 3. What a self-sustaining lump needs')
    b = t.index('<!-- HEADLINE-BEGIN -->\n## Conclusions')
    return t[:a] + t[b:]


def inflate(t):
    # duplicate sections 3-7 under new headings (word count above range)
    a = t.index('## 3. What a self-sustaining lump needs')
    b = t.index('## 8. How the work was done')
    return t[:b] + t[a:b].replace('## ', '## Copy ') + t[b:]


CONTROLS = [
    ('C01 nonexistent ID', sub_once('[reg: B4K-02]', '[reg: B4K-99]'), 'does not exist'),
    ('C02 RETRACTED ID cited as support', sub_once('[reg: B4S-24]', '[reg: B4S-33]'), 'RETRACTED and cited as support'),
    ('C03 CONTESTED ID cited', sub_once('[reg: C1A-19]', '[reg: J1R-12]'), 'CONTESTED'),
    ('C04 UNREVIEWED ID as plain reg (no marker)', sub_once('[reg-unrev: B6D-16]' + MARK, '[reg: B6D-16]'), 'without the UNREVIEWED marker'),
    ('C05 reg-unrev tag with marker removed', sub_once('[reg-unrev: B6D-17, B6D-33]' + MARK, '[reg-unrev: B6D-17, B6D-33]'), 'not followed by the visible marker'),
    ('C06 same-provider entry in headline (Conclusions)', sub_once('[reg: B4K-17]', '[reg: B4K-22]'), 'needs REVIEWED-CROSS-PROVIDER'),
    ('C07 same-provider entry in headline (standfirst)', sub_once('[reg: B4S-13]', '[reg: B4S-13, B4K-22]'), 'needs REVIEWED-CROSS-PROVIDER'),
    ('C08 UNREVIEWED entry in headline', sub_once('[reg: B4K-17]', '[reg-unrev: B4K-20]' + MARK), 'in a headline zone'),
    ('C09 forbidden phrase', sub_once('Some examples follow.', 'This confirms the hypothesis.'), 'forbidden phrase'),
    ('C10 forbidden novelty phrase', sub_once('Theorem T is not new as a theorem [reg: B4K-22].', 'Theorem T is a new theorem [reg: B4K-22].'), "'new theorem'"),
    ('C11 "proven" with fp-ok but without both OD-005 readings',
     sub_once('Either way, that verdict name means', 'The verdict is proven at all settings <!-- fp-ok: x --> [reg: B4K-12]. Either way, that verdict name means'),
     'without OD-005'),
    ('C12 word count below range', truncate, 'word count'),
    ('C13 word count above range', inflate, 'word count'),
    ('C14 reference not in REFERENCES.md', sub_once('[ESTABLISHED: LPS2018]', '[ESTABLISHED: Weinberg1965]'), 'in neither REFERENCES.md'),
    ('C15 untagged claim sentence', sub_once('Some examples follow.', 'The model found 3 stable particles.'), 'claim-like sentence'),
    ('C16 headline markers removed', lambda t: t.replace('<!-- HEADLINE-BEGIN -->', '').replace('<!-- HEADLINE-END -->', ''), 'headline zones'),
    ('C17 required caveat B4K-22 removed', lambda t: t.replace('[reg: B4K-22]', '[reg: B4K-01]').replace('B4K-22, ', ''), 'B4K-22'),
    ('C18 N3 scope sentence removed', lambda t: t.replace('neither confirm nor exclude', 'do not address'), 'N3 scope sentence'),
    # r1 revision: the four independent bypasses found by the cross-provider review (F3, F4)
    ('C19 standfirst moved out of markers, same-provider ID in standfirst (review F3)',
     lambda t: sub_once('[reg: B4S-13]', '[reg: B4K-22]')(
         t.replace('<!-- HEADLINE-END -->\n', '', 1).replace(
             '# What If Matter Is a Motion of Space Itself?\n',
             '# What If Matter Is a Motion of Space Itself?\n<!-- HEADLINE-END -->\n', 1)),
     'needs REVIEWED-CROSS-PROVIDER'),
    ('C20 citation appended on a headline marker line (review F3)',
     sub_once('<!-- HEADLINE-BEGIN -->\n## Conclusions', '<!-- HEADLINE-BEGIN --> [reg: B4K-22]\n## Conclusions'),
     'marker must occupy its own line'),
    ('C21 affirmative reuse of a withdrawn estimate (review F4)',
     sub_once('An early fall-off estimate in the virial work was withdrawn and replaced by a more careful statement [withdrawn: C1A-25].',
              'The early fall-off estimate is valid [withdrawn: C1A-25].'),
     'without an explicit withdrawal statement'),
    ('C22 Theorem T caveat reversed, ID kept (review F4)',
     sub_once('Theorem T is not new as a theorem [reg: B4K-22].', 'Theorem T is unprecedented [reg: B4K-22].'),
     'required caveat missing'),
    ('C23 B6C-12 cited without the origin-centred Robin qualifier (review F1)',
     sub_once('So, on the tested finite grids and of the two exterior conditions tested, the combined three-bound result of B6C-12 held with the origin-centred Robin condition and failed with the two-centre condition, and it should never be quoted without the origin-centred Robin condition attached [reg: B6C-12]',
              'So the two-body force agrees with Newton to within 1% [reg: B6C-12]'),
     'mandatory qualifier'),
    ('C24 continuum count stripped of its radial scope (review F2)',
     lambda t: t.replace('radial', 'general'),
     'radial'),
    ('C25 novelty asserted in a sentence that keeps its caveat',
     sub_once('Theorem T is not new as a theorem [reg: B4K-22].',
              'Theorem T is not new as a theorem, but the project proof is a new result [reg: B4K-22].'),
     'novelty assertion'),
    ('C26 Conclusions section with an unmarked trailing paragraph citing same-provider entry',
     sub_once('<!-- HEADLINE-END -->\n\n## What this draft',
              '<!-- HEADLINE-END -->\n\nThe continuum count is conditional, not established [reg: B4K-25].\n\n## What this draft'),
     'outside HEADLINE markers'),
    ('C27 withdrawn tag satisfying a required citation (B6-01 swapped to withdrawn)',
     lambda t: t.replace('[reg-unrev: B6-01] [UNREVIEWED – not eligible for release text]', '[withdrawn: B6-18]'),
     'B6-01'),
    # r2 revision: the reviewer's three independent bypasses (R1-R3) and the new R3-R6 rules
    ('C28 same-provider citation split across lines in Conclusions (review R1)',
     sub_once('remains an open question [reg: B4K-17]', 'remains an open question [reg:\n B4K-25]'),
     'split across lines'),
    ('C29 negated withdrawal asserting validity (review R2, reviewer wording)',
     sub_once('An early fall-off estimate in the virial work was withdrawn and replaced by a more careful statement [withdrawn: C1A-25].',
              'An early fall-off estimate in the virial work was never withdrawn and remains valid [withdrawn: C1A-25].'),
     'withdrawn tag'),
    ('C30 lower-case untagged assertion appended after a tagged sentence (review R3, reviewer wording)',
     sub_once('Theorem T is not new as a theorem [reg: B4K-22].',
              'Theorem T is not new as a theorem [reg: B4K-22]. theorem t establishes nonlinear stability.'),
     'claim-like sentence'),
    ('C31 untagged factual sentence without trigger words (allowlist rule, review R3)',
     sub_once('Some examples follow.', 'Some examples follow. The lumps are stable.'),
     'not on the audited allowlist'),
    ('C32 untagged clause after the last tag of a sentence (review R3)',
     sub_once('Theorem T is not new as a theorem [reg: B4K-22].',
              'Theorem T is not new as a theorem [reg: B4K-22] and it implies nonlinear stability.'),
     'text after the last tag'),
    ('C33 ESTABLISHED key below the content-checked level (review R5)',
     sub_once('these conditions are sufficient for that conclusion [ESTABLISHED: ref needed]',
              'these conditions are sufficient for that conclusion [ESTABLISHED: Giulini2018]'),
     'Content checked'),
    ('C34 purely imaginary eigenvalues without the nonzero qualifier (review R4)',
     lambda t: t.replace('nonzero purely imaginary', 'purely imaginary'),
     'nonzero'),
    ('C35 symmetry zero mode sentence removed (review R4)',
     lambda t: t.replace('that symmetry zero mode remains', 'that mode is irrelevant'),
     'symmetry zero mode'),
    ('C36 B6C-12 separations widened to a continuous interval (review R6)',
     sub_once('only the three sampled separations 24, 30 and 36 units', 'separations between 24 and 36 units'),
     '24, 30 and 36'),
    ('C37 C1A-01 fall-off premise reduced to the 1/r tail (review R6)',
     lambda t: t.replace('gradient', 'size'),
     'gradient'),
    ('C39 withdrawal form kept but validity reasserted (negation rule, review R2)',
     sub_once('An early fall-off estimate in the virial work was withdrawn and replaced by a more careful statement [withdrawn: C1A-25].',
              'An early fall-off estimate in the virial work was withdrawn, yet it still holds [withdrawn: C1A-25].'),
     'negation or reinstatement'),
    # r3 revision: the reviewer's three bypasses (D3-R2-01/02, reviewer wording) and the D3-R2-03..05 rules
    ('C40 affirmative title (review D3-R2-01, reviewer wording)',
     sub_once('# What If Matter Is a Motion of Space Itself?', '# Matter Is a Motion of Space Itself'),
     'approved title'),
    ('C41 unsupported heading inside Conclusions (review D3-R2-01, reviewer wording)',
     sub_once('## Conclusions\n', '## Conclusions\n\n### The radial lumps are nonlinearly stable\n'),
     'approved-heading list'),
    ('C42 literal sentinel impersonating an fp-ok annotation (review D3-R2-02, reviewer wording)',
     sub_once('Some examples follow.', 'This confirms the hypothesis FPOKSENTINEL [HYPOTHESIS].'),
     'FPOKSENTINEL'),
    ('C43 private-use exemption token typed into visible prose (review D3-R2-02)',
     sub_once('Some examples follow.', 'This confirms the hypothesis \ue000 [HYPOTHESIS].'),
     'U+E000'),
    ('C44 same-provider entry cited in a tagged heading inside Conclusions (review D3-R2-01)',
     sub_once('## Conclusions\n', '## Conclusions\n\n### Theorem T is not new as a theorem [reg: B4K-22]\n'),
     'needs REVIEWED-CROSS-PROVIDER'),
    ('C45 untagged unapproved body heading (review D3-R2-01)',
     sub_once('## 7. The value of being wrong', '## 7. Why the lumps are stable'),
     'approved-heading list'),
    ('C46 second level-1 heading (review D3-R2-01)',
     sub_once('## 10. An invitation', '# Space is matter\n\n## 10. An invitation'),
     'approved title'),
    ('C47 A2 paraphrased as a zero-energy direction (review D3-R2-03)',
     sub_once('that the lump\'s phase symmetry generates the only radial direction that the energy operator maps to zero (A2)', 'that the only radial zero-energy direction of the energy operator is the one generated by the lump\'s phase symmetry (A2)'),
     'kernel of the energy operator'),
    ('C48 A3 without the fixed far-field qualifier (review D3-R2-03)',
     sub_once(', taken with the far-field value of σ held fixed,', ''),
     'far-field value'),
    ('C49 B6C-12 box dimensions replaced by "large computational boxes" (review D3-R2-04)',
     # D3 r3: anchor re-anchored ("a length" -> "a half-length", audit finding S096); corruption unchanged
     sub_once('computational boxes with a radial extent of at least 64 units and a half-length of 80 units along the axis', 'large computational boxes'),
     '64'),
    ('C50 boundary comparison generalized beyond the two tested conditions (review D3-R2-04)',
     lambda t: t.replace('of the two exterior conditions tested, ', ''),
     'two exterior conditions tested'),
    ('C51 radial scope removed from the finite-matrix verdict paragraph (review D3-R2-05)',
     lambda t: t.replace('which describe only spherically symmetric (radial, l = 0) disturbances, ', '').replace(
         'Across 16 settings of this radial finite-matrix problem', 'Across 16 settings').replace(
         'Absence of growing eigenvalues also does not by itself rule out disturbances that grow slowly',
         'Absence of growing eigenvalues also does not by itself rule out slow growth').replace(
         'about linear eigenvalues of radial disturbances only [reg: B4K-25]', 'about linear eigenvalues only [reg: B4K-25]'),
     'B4K-12'),
    ('C52 title exemption reused on a later approved-looking title copy (one title only)',
     sub_once('## 10. An invitation', '# What If Matter Is a Motion of Space Itself?\n\n## 10. An invitation'),
     'approved title'),
    ('C38 tag with a space after the bracket (malformed-tag rule)',
     sub_once('[reg: B4K-02]', '[ reg: B4K-99]'),
     'malformed tag'),
]


def main():
    os.makedirs(SCRATCH, exist_ok=True)
    base = open(ART, encoding='utf-8').read()
    lines = ['# D3 r1 negative controls for sim/lab/d3_article/check_article.py',
             '# command: python3 -I sim/lab/d3_article/run_controls.py',
             '# each corrupted copy lives in the scratch area (not evidence, not committed)',
             '']
    r = subprocess.run([sys.executable, '-I', CHECK, '--article', ART], capture_output=True, text=True)
    lines.append('BASELINE unmodified article: exit %d (%s)' % (r.returncode, r.stdout.strip().splitlines()[-1]))
    ok = r.returncode == 0
    for name, fn, expect in CONTROLS:
        txt = fn(base)
        p = os.path.join(SCRATCH, name.split()[0] + '.md')
        with open(p, 'w', encoding='utf-8') as fh:
            fh.write(txt)
        r = subprocess.run([sys.executable, '-I', CHECK, '--article', p], capture_output=True, text=True)
        fails = [l for l in r.stdout.splitlines() if l.startswith('FAIL:')]
        hit = any(expect in l for l in fails)
        good = r.returncode != 0 and hit
        ok = ok and good
        lines.append('%s: exit %d, expected failure %s, %d FAIL lines -> %s' % (
            name, r.returncode, 'present' if hit else 'ABSENT', len(fails), 'REJECTED (ok)' if good else 'NOT DISCRIMINATING'))
        first = next((l for l in fails if expect in l), fails[0] if fails else '(none)')
        lines.append('    ' + first[:200])
    lines.append('')
    lines.append('ALL CONTROLS REJECTED: %s' % ('yes' if ok else 'NO'))
    text = '\n'.join(lines) + '\n'
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, 'w', encoding='utf-8') as fh:
        fh.write(text)
    sys.stdout.write(text)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
