#!/usr/bin/env python3
"""D1 r10 negative controls for check_register.py (rules R29-R31), and a re-run of earlier controls.

Run from the repository root:
    python3 -IB sim/lab/d1_register/run_r10_negcontrols.py

Each r10 control runs check_register.py --brief with in-memory tampering flags and writes
data/lab/d1_register/r10/check_r10_negcontrol_<NAME>.log (diagnostic lines only; the command is on the first line).
A control passes only if the checker exits 1 AND its output contains the expected failure text.
(r3: the 10 r3 controls write one combined log, data/lab/d1_register/r10/check_r10_negcontrols_r3.log; the 11 r4
controls are appended to the same log.)
The r1 revision adds 8 controls (PREREG_R10_ADDENDUM_R1.md section 4) to the 13 of PREREG_R10.md.
The r2 revision adds 12 structural controls built from the current register lines by r2_controls()
(PREREG_R10_ADDENDUM_R2.md section 3 lists 10; f1_promoted_other_table and f2_stray_table_other_header are
post-preregistration additions, disclosed in docs/lab/D1_R10_REPORT.md; corrected in r3, review F3).
The r3 revision adds 9 negative controls and 1 positive control built by r3_controls()
(PREREG_R10_ADDENDUM_R3.md section 3: real Markdown headings in the r10 and claim tables, review F1; soft-wrapped
technical-report wording, review F2). The positive control must exit 0 with RESULT: PASS.
The r4 revision adds 9 negative controls and 1 positive control built by r4_controls() (PREREG_R10_ADDENDUM_R4.md
section 3: nested headings inside the r10 section, review F1; '?'/'!' sentence boundaries, review F2; the R31e
wording grep over the technical report and the article, whose positive controls are the pre-correction sentences).
Then the 30 negative and 1 positive controls of run_r8_negcontrols.py, and 11 earlier (r1-r7) controls
reconstructed from their committed log banners (42 in total), are re-run against the r10 tree; one line each goes to
data/lab/d1_register/r10/earlier_controls_rerun.log (the committed r8 logs are not overwritten).
Exit status 0 means every control behaved as required.
"""
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run_r8_negcontrols as r8  # noqa: E402  (control lists only; its main() is not called)

CHK = 'sim/lab/d1_register/check_register.py'
LOG = 'data/lab/d1_register/r10/check_r10_negcontrol_%s.log'
RERUN = 'data/lab/d1_register/r10/earlier_controls_rerun.log'
OLD_252 = ('Conclusion: the step-3b rule (a) FAIL at (0.90,0.1,60) is attributable to a `dgeev` split-type error on '
           'this exact exported matrix, because an exact positive real eigenvalue exists there and `dgeev` reports none.')
NEW_252_START = 'Conclusion (proved): the step-3b rule (a) FAIL at (0.90,0.1,60) reflects a positive-real count discrepancy'
NEW_252 = ('Conclusion (proved): the step-3b rule (a) FAIL at (0.90,0.1,60) reflects a positive-real count discrepancy, '
           'because the exact companion matrix of this exported pair has exactly one positive real eigenvalue and '
           '`dgeev` reports none.')
OLD_U737 = ('Fixed: §7.4 says "this FAIL is attributable to a `dgeev` split-type error on that matrix, not to the exact '
            'pair"; the step-3c exact bracket certifies a unique positive real eigenvalue of the exact companion matrix '
            'there and `dgeev` reports none, so the dependence on `dgeev` is certified, not open;')
NEW_U737_HEAD = 'Fixed (D2 r7; corrected in D1 r10): the step-3c exact bracket certifies'
SLOPE = ('The slope half of (A4), $dQ/d\\omega|_{\\sigma(\\infty)=1}<0$, stays a separate assumption '
         '(MODEL_ASSUMPTION, B4K-26). ')
OQ319_HEAD = '- **[OPEN_QUESTION]** Do the near-zero `dgeev` pairs at (0.90,0.1,60)'
OLD_319 = '- **[OPEN_QUESTION]** Why does Accelerate `dgeev` misplace these near-zero clusters by factors of 1.3–2.5?'
NEW_114 = ('- **[OPEN_QUESTION]** Whether the near-zero `dgeev` pairs correspond to the certified roots $\\pm\\lambda^*$ '
           '(the cluster-correspondence premise, not shown) and, if they do correspond, what explains their moduli of '
           '[1.2875, 1.3141] and [2.4310, 2.4810] times $\\lambda^*$ (B4K-31); reading those ratios as `dgeev` '
           'misplacement of the particular clusters requires the cluster-correspondence premise. Also, conditional on '
           'cluster correspondence, a comparison')
OLD_114 = ('- **[OPEN_QUESTION]** Why Accelerate `dgeev` misplaces the near-zero clusters by factors of 1.3–2.5, and, '
           'conditional on cluster correspondence, a comparison')
B4K10_PREMISE = ('B4K-10 (the frozen step-3b `dgeev` output there has zero reported positive real eigenvalues: a '
                 'conjugate pair and no eigenvalue with `WI`=0, `WR`>0); ')
BOUND = ('$\\|w|_{B_R}\\|_{H^1(B_R)}\\le\\sqrt{1+R^2/2}\\,\\|w\\|_{\\dot H^1}$ (XP5:305, proved at XP5 §3.6)')
HEADER = '> **D1 r10 corrections (lab task D1 r10 with D2 r16, 2026-12-17), correction only, no status change.**'

CONTROLS = [
    # name, flags, expected failure text
    ('verdict_word', ['--r10-verdict', 'S3C-4', 'CONFIRMED'],
     "R30: S3C-4 verdict 'CONFIRMED' is not exactly 'MISSING-PREMISE'"),
    ('verdict_word_step5', ['--r10-verdict', 'W1', 'CONFIRMED'],
     "R30: W1 verdict 'CONFIRMED' is not exactly 'CONFIRMED-WITH-CORRECTION'"),
    ('tr_unconditional', ['--r10-tr-replace', NEW_252, OLD_252],
     'R31: technical report line'),
    ('tr_unconditional_u737', ['--r10-tr-replace', NEW_U737_HEAD,
                               OLD_U737 + ' Fixed (D2 r7; corrected in D1 r10): the step-3c exact bracket certifies'],
     'attributes the FAIL without the cluster-correspondence premise: the step-3c exact bracket certifies'),
    ('tr_irreducible_a4', ['--r10-tr-replace', 'is the irreducible assumed content of the index half ($n^-=1$) of (A4)',
                           'is the irreducible assumed content of (A4)'],
     "says 'irreducible assumed content of (A4)'"),
    ('status_raised', ['--promote', 'B4K-32', 'REVIEWED-CROSS-PROVIDER'],
     "R29: B4K-32 status 'REVIEWED-CROSS-PROVIDER' differs from the r9 baseline 'REVIEWED-SAME-PROVIDER'"),
    ('drop_slope_half', ['--r10-note-replace', 'W1', SLOPE, ''],
     'R30: W1 note lacks'),
    ('drop_note_row', ['--r10-drop-note', 'S3C-5'], 'R30: r10 note S3C-5 (B4K-33) missing'),
    ('drop_register_row', ['--r10-drop-row', 'B4K-35'],
     'R29: register row B4K-35 of the r9 baseline is missing'),
    ('locator_shift', ['--r10-note-replace', 'S3C-7', 'verdicts.csv:8`', 'verdicts.csv:9`'],
     'R30: S3C-7 locator'),
    ('dup_note', ['--r10-dup-note', 'W3'], 'R30: r10 table has more than one row for W3'),
    ('drop_header', ['--r10-tr-replace', HEADER, '> **D1 r10 notes.**'],
     'R31: dated r10 header line missing'),
    ('refutation_wording', ['--r10-note-replace', 'S3C-4', 'The attribution could hold.', 'The attribution is refuted.'],
     "R30: S3C-4 note says 'refut'"),
    # r1 revision controls (PREREG_R10_ADDENDUM_R1.md section 4)
    ('premise_denial', ['--r10-tr-replace', 'is conditional on the cluster-correspondence premise, that this pair corresponds',
                        'does not require the cluster-correspondence premise, that this pair corresponds'],
     'R31a: technical report line'),
    ('premise_not_conditional', ['--r10-tr-replace', 'is conditional on the cluster-correspondence premise, which is not '
                                 'shown (step-3c verification MISSING-PREMISE on B4K-32',
                                 'is not conditional on the cluster-correspondence premise (step-3c verification '
                                 'MISSING-PREMISE on B4K-32'],
     'denies the cluster-correspondence premise'),
    ('tr_misplace_3_19', ['--r10-tr-replace', OQ319_HEAD, OLD_319 + ' ' + OQ319_HEAD[len('- **[OPEN_QUESTION]** '):]],
     'R31b: technical report line'),
    ('tr_misplace_11_4', ['--r10-tr-replace', NEW_114, OLD_114],
     'R31b: technical report line'),
    ('tr_drop_b4k10_premise', ['--r10-tr-replace', B4K10_PREMISE, ''],
     "R31: technical report ### 3.16 lacks 'B4K-10 (the frozen step-3b"),
    ('note_drop_restriction_bound', ['--r10-note-replace', 'W3', ' ' + BOUND, ''],
     'R30: W3 note lacks'),
    ('note_drop_label_s3c8', ['--r10-note-replace', 'S3C-8', 'B4K-19 stays an OPEN_QUESTION', 'B4K-19 stays open'],
     "R30: S3C-8 note lacks 'B4K-19 stays an OPEN_QUESTION'"),
    ('attr_ext_denial', ['--r10-tr-replace', 'the split-type attribution is conditional on the cluster-correspondence '
                         'premise (D1 r10', 'the split-type attribution holds without the cluster-correspondence '
                         'premise (D1 r10'],
     'R31a: technical report line'),
]



def r2_controls():
    """r2 revision controls (PREREG_R10_ADDENDUM_R2.md section 3), built from the current register lines.
    They reproduce the two counterexamples of the r1 cross-provider review (F1, F2) and variants."""
    with open('publication/2026-12/CLAIMS_REGISTER.md', encoding='utf-8') as fh:
        lines = fh.read().split('\n')
    b32 = [l for l in lines if l.startswith('| B4K-32 |') and l.count('|') >= 8 and '| REVIEWED-SAME-PROVIDER |' in l]
    w1 = [l for l in lines if l.startswith('| W1 |')]
    w5 = [l for l in lines if l.startswith('| W5 |')]
    assert len(b32) == len(w1) == len(w5) == 1
    b32, w1, w5 = b32[0], w1[0], w5[0]
    assert b32.count('| REVIEWED-SAME-PROVIDER |') == 1
    prom = b32.replace('| REVIEWED-SAME-PROVIDER |', '| REVIEWED-CROSS-PROVIDER |')
    hdr = '| ID | Claim | Kind | Scope | Source | Status | Reviews / PRs |\n|---|---|---|---|---|---|---|\n'
    prov = '\n## Provenance notes\n'
    r10hdr = '| Item | Entry | Verdict (exact) | Verdict line | r10 note |\n|---|---|---|---|---|\n'
    return [
        ('f1_dup_promoted_nospace', ['--r10-reg-replace', b32, b32 + '\n|' + prom[2:]],
         'R29a: claim-table line'),
        ('f1_dup_promoted_indented', ['--r10-reg-replace', b32, b32 + '\n   ' + prom],
         'R29a: claim-table line'),
        ('f1_dup_promoted_nopipe', ['--r10-reg-replace', b32, b32 + '\n' + prom[2:-2]],
         'R29a: claim-table line'),
        ('f1_promoted_new_table', ['--r10-reg-replace', prov, '\n' + hdr + prom + '\n' + prov],
         'R29a: claim-table header found 2 times'),
        ('f1_promoted_other_table', ['--r10-reg-replace', prov, '\n' + hdr.replace('Reviews / PRs', 'Notes') + prom
                                     + '\n' + prov],
         'outside the claim table looks like a claim row'),
        ('f1_replace_promoted_nospace', ['--r10-reg-replace', b32, '|' + prom[2:]],
         'R29a: r9 baseline ID B4K-32 has no canonical claim-table row'),
        ('f2_extra_row', ['--r10-reg-replace', w1, '| Extra | B4K-39 | CONFIRMED | none | duplicate verdict |\n' + w1],
         "R30b: r10 table has an undeclared item 'Extra'"),
        ('f2_extra_row_nospace', ['--r10-reg-replace', w1, '|W6|B4K-39|CONFIRMED|none|undeclared|\n' + w1],
         'R30b: r10 table line'),
        ('f2_short_row', ['--r10-reg-replace', w1, '| W9 | B4K-39 | CONFIRMED | none |\n' + w1],
         'R30b: r10 table line'),
        ('f2_dup_w1_nospace', ['--r10-reg-replace', w1, w1 + '\n|' + w1[2:].replace(
            '| CONFIRMED-WITH-CORRECTION |', '| CONFIRMED |', 1)],
         'R30b: r10 table line'),
        ('f2_stray_table', ['--r10-reg-replace', w5, w5 + '\n\n' + r10hdr + '| W1 | B4K-39 | CONFIRMED | x | y |'],
         'R30b: r10 table header found 2 times'),
        # disclosed addition (not in the addendum): a stray table under a different header
        ('f2_stray_table_other_header', ['--r10-reg-replace', w5, w5 + '\n\n| Item | Entry | Verdict | Line | Note |\n'
                                         '|---|---|---|---|---|\n| W1 | B4K-39 | CONFIRMED | x | y |'],
         'R30b: stray pipe line'),
    ]


ATTR_A = 'The step-3b rule (a) FAIL at (0.90,0.1,60)'
ATTR_B = 'is attributable to a `dgeev` split-type error on this exact exported matrix.'


def r3_controls():
    """r3 revision controls (PREREG_R10_ADDENDUM_R3.md section 3), built from the current file lines. They reproduce
    the two counterexamples of the r2 cross-provider review (F1: '#6 | ...' read as a heading; F2: a soft line
    break separating the scope from the attribution) and variants. Returns (negative controls, positive controls)."""
    with open('publication/2026-12/CLAIMS_REGISTER.md', encoding='utf-8') as fh:
        lines = fh.read().split('\n')
    with open('publication/2026-12/TECHNICAL_REPORT.md', encoding='utf-8') as fh:
        tlines = fh.read().split('\n')
    b32 = [l for l in lines if l.startswith('| B4K-32 |') and l.count('|') >= 8 and '| REVIEWED-SAME-PROVIDER |' in l]
    w5 = [l for l in lines if l.startswith('| W5 |')]
    s = [l for l in tlines if l.startswith('- **[DERIVATION]** Premises: B4K-29')]
    assert len(b32) == len(w5) == len(s) == 1
    b32, w5, s = b32[0], w5[0], s[0]
    prom = b32.replace('| REVIEWED-SAME-PROVIDER |', '| REVIEWED-CROSS-PROVIDER |')
    hash6 = '#6 | B4K-39 | CONFIRMED | none | extra |'
    extra = '| Extra | B4K-39 | CONFIRMED | none | duplicate verdict |'
    neg = [
        ('f1_hash_suffix', ['--r10-reg-replace', w5, w5 + '\n' + hash6 + '\n' + extra],
         "R30b: r10 table has an undeclared item 'Extra'"),
        ('f1_hash_only', ['--r10-reg-replace', w5, w5 + '\n' + hash6],
         "R30b: r10 table line '#6"),
        ('f1_indented_hash_suffix', ['--r10-reg-replace', w5, w5 + '\n    ## indented four spaces\n' + extra],
         "R30b: r10 table has an undeclared item 'Extra'"),
        ('f1_hash_claim_table', ['--r10-reg-replace', b32, b32 + '\n#7 | B4K-32 | x |\n|' + prom[2:]],
         'R29a: claim-table line'),
        ('f2_attr_single', ['--r10-tr-replace', s, s + '\n' + ATTR_A + ' ' + ATTR_B],
         'R31a: technical report line'),
        ('f2_attr_wrapped', ['--r10-tr-replace', s, s + '\n' + ATTR_A + '\n' + ATTR_B],
         'R31d: block at lines'),
        ('f2_attr_wrapped_list', ['--r10-tr-replace', s, s + '\n\n- ' + ATTR_A + '\n  ' + ATTR_B],
         'R31d: block at lines'),
        ('f2_attr_wrapped_quote', ['--r10-tr-replace', s, s + '\n\n> ' + ATTR_A + '\n> ' + ATTR_B],
         'R31d: block at lines'),
        ('f2_forbidden_wrapped', ['--r10-tr-replace', s, s + '\n$n^-\\le1$ is the irreducible assumed content\nof (A4).'],
         "R31d: technical report block at lines"),
    ]
    pos = [
        ('p_attr_wrapped_conditional', ['--r10-tr-replace', s, s + '\n' + ATTR_A + '\n' + ATTR_B[:-len(
            'on this exact exported matrix.')] + 'only under the cluster-correspondence premise.']),
    ]
    return neg, pos


Q_PREMISE = 'Is that conclusion conditional on the cluster-correspondence premise?'
ATTR_FULL = ('The step-3b rule (a) FAIL at (0.90,0.1,60) is attributable to a `dgeev` split-type error on this exact '
             'exported matrix.')
NEW_UA4 = ('D2 r7 update, corrected in D1 r10: the maximum 1.320615e-7 agrees at printed precision with the positive '
           '`dgeev` real part on the matching step-3b/3c exports and is 2.43–2.48 times the positive root certified on '
           'them')
OLD_UA4 = ('D2 r7 update: the maximum 1.320615e-7 is a `dgeev` value on the bit-identical matrix and lies a factor '
           '2.43–2.48 above the unique positive real eigenvalue certified there')
NEW_A53 = ('is 2.43 to 2.48 times the eigenvalue located exactly on a rebuilt matrix not shown to be identical, which '
           'leaves the verdict unaffected')
OLD_A53 = ('is 2.43 to 2.48 times the eigenvalue later located exactly on the same finite matrix, which leaves the '
           'verdict unaffected')
NEW_A79 = ('which the routine missed; the failure still counts, blaming it on one computed pair would need an unshown '
           'match with that eigenvalue,')
OLD_A79 = ('which the routine had reported as another type; that failure is attributable to the routine on that one '
           'matrix and still counts,')


def r4_controls():
    """r4 revision controls (PREREG_R10_ADDENDUM_R4.md section 3): the two counterexamples of the final t1217-8eaee7
    review (F1: a nested heading hiding a duplicate W1 row; F2: a premise question qualifying a separate unconditional
    sentence), variants, and the R31e wording check with the pre-correction article and report text as positive
    controls of the grep (they must be flagged). Returns (negative controls, positive controls)."""
    with open('publication/2026-12/CLAIMS_REGISTER.md', encoding='utf-8') as fh:
        lines = fh.read().split('\n')
    with open('publication/2026-12/TECHNICAL_REPORT.md', encoding='utf-8') as fh:
        tlines = fh.read().split('\n')
    w1 = [l for l in lines if l.startswith('| W1 |')]
    w5 = [l for l in lines if l.startswith('| W5 |')]
    t695 = [l for l in tlines if 'D2 r7 update, corrected in D1 r10: the step-3c exact bracket certifies' in l]
    assert len(w1) == len(w5) == len(t695) == 1
    w1, w5, t695 = w1[0], w5[0], t695[0]
    other = '| Item | Entry | Verdict | Line | Note |\n|---|---|---|---|---|\n'
    neg = [
        ('f1_nested_heading_dup_w1', ['--r10-reg-replace', w5, w5 + '\n\n  #### Additional verdicts\n' + other + w1],
         'R30: r10 table has more than one row for W1'),
        ('f1_nested_heading_unindented', ['--r10-reg-replace', w5, w5 + '\n\n#### Additional verdicts\n' + other + w1],
         'R30: r10 table has more than one row for W1'),
        ('f2_question_then_attr', ['--r10-tr-replace', t695, t695 + ' ' + Q_PREMISE + ' ' + ATTR_FULL],
         'R31a: technical report line'),
        ('f2_attr_then_question', ['--r10-tr-replace', t695, t695 + ' ' + ATTR_FULL + ' ' + Q_PREMISE],
         'R31a: technical report line'),
        ('f2_exclaim_then_attr', ['--r10-tr-replace', t695, t695 + ' That conclusion is conditional on the '
                                  'cluster-correspondence premise! ' + ATTR_FULL],
         'R31a: technical report line'),
        ('f2_question_nospace_then_attr', ['--r10-tr-replace', t695, t695 + ' ' + Q_PREMISE + ATTR_FULL],
         'R31a: technical report line'),
        ('art_old_53', ['--r10-art-replace', NEW_A53, OLD_A53],
         "R31e: POPULAR_SCIENCE_ARTICLE.md line 53 says 'on the same finite matrix'"),
        ('art_old_79', ['--r10-art-replace', NEW_A79, OLD_A79],
         "R31e: POPULAR_SCIENCE_ARTICLE.md line 79 says 'reported as another type'"),
        ('tr_old_u_a4', ['--r10-tr-replace', NEW_UA4, OLD_UA4],
         "R31e: TECHNICAL_REPORT.md line 205 says 'is a `dgeev` value on the bit-identical matrix'"),
    ]
    pos = [
        ('p_nested_heading_prose', ['--r10-reg-replace', w5, w5 + '\n\n#### Remarks\nA prose line without a table.']),
    ]
    return neg, pos


R2_NAMES = set()
R3_NAMES = set()
LOG3 = 'data/lab/d1_register/r10/check_r10_negcontrols_r3.log'


def log_handle(name):
    """r3: the r3 controls share one combined log (LOG3, one '=== NAME' section each) to keep the patch within the
    changed-file limit; every earlier control keeps its own log file LOG % name."""
    if name in R3_NAMES:
        fh = open(LOG3, 'a', encoding='utf-8')
        fh.write('=== control %s\n' % name)
        return fh
    return open(LOG % name, 'w', encoding='utf-8')


def show(flag):
    """r2: long register lines are abbreviated in the log banner; the runner rebuilds them from the register."""
    return repr(flag) if len(flag) <= 200 else repr(flag[:80] + ' …[%d chars]… ' % len(flag) + flag[-60:])


EARLIER = [
    # reconstructed from the banners of committed earlier logs (r2-r7); each must still fail the checker
    ('r2_promote', ['--promote', 'B2-02', 'REVIEWED-CROSS-PROVIDER'], 'FAIL'),
    ('r2_tamper_rule', ['--tamper-rule'], 'FAIL'),
    ('r2_drop_record', ['--drop-record', 't1130-15b529'], 'FAIL'),
    ('r2_drop_unlabelled', ['--drop-unlabelled', 'J1R-04'], 'FAIL'),
    ('r1_inject', ['--inject', 'B2-02'], 'FAIL'),
    ('r5_drop_crosswalk', ['--drop-crosswalk', 'REPORT_STAGE2D.md:27'], 'FAIL'),
    ('r6_drop_crosswalk', ['--drop-crosswalk', 'REPORT_STEP5.md:199'], 'FAIL'),
    ('r6_tamper_sums', ['--tamper-sums', 'data/lab/b4k/step5/SHA256SUMS.txt'], 'FAIL'),
    ('r7_verdict', ['--r7-verdict', 'B6D-13', 'CONFIRMED'], 'R21'),
    ('r7_drop_note', ['--r7-drop-note', 'B4K-22'], 'R21'),
    ('r7_factor_one', ['--r7-factor-one'], 'R22'),
]


def run(flags):
    return subprocess.run([sys.executable, '-IB', CHK, '--brief'] + flags, capture_output=True, text=True,
                          stdin=subprocess.DEVNULL)


def main():
    os.makedirs(os.path.dirname(LOG % 'x'), exist_ok=True)
    bad = 0
    r2 = r2_controls()
    r3, r3pos = r3_controls()   # r10 r3 (PREREG_R10_ADDENDUM_R3.md section 3)
    r4, r4pos = r4_controls()   # r10 r4 (PREREG_R10_ADDENDUM_R4.md section 3); shares the combined log LOG3
    r3, r3pos = r3 + r4, r3pos + r4pos
    R2_NAMES.update(n for n, _, _ in r2 + r3)
    R2_NAMES.update(n for n, _ in r3pos)
    R3_NAMES.update([n for n, _, _ in r3] + [n for n, _ in r3pos])
    with open(LOG3, 'w', encoding='utf-8') as fh:
        fh.write('# D1 r10 r3 and r4 controls (PREREG_R10_ADDENDUM_R3.md and _R4.md, section 3 each); written by '
                 'python3 -IB sim/lab/d1_register/run_r10_negcontrols.py\n')
    for name, flags in r3pos:
        p = run(flags)
        ok = p.returncode == 0 and 'RESULT: PASS' in p.stdout and 'NEGATIVE CONTROL' in p.stdout
        bad += not ok
        keep = [l for l in p.stdout.split('\n')
                if re.match(r'^(NEGATIVE CONTROL|R(29|30|31)[^:]*: |FAIL|RESULT)', l)]
        with log_handle(name) as fh:
            fh.write('$ python3 -IB %s --brief %s\n' % (CHK, ' '.join(show(f) for f in flags)))
            fh.write('\n'.join(keep) + '\nexit status: %d; positive control (must pass): %s\n'
                     % (p.returncode, 'PASS' if ok else 'CONTROL FAILED'))
        print('%-24s exit %d  %s  (positive: expects RESULT: PASS)' % (name, p.returncode, 'OK' if ok else 'CONTROL FAILED'))
    for name, flags, expect in CONTROLS + r2 + r3:
        p = run(flags)
        ok = p.returncode == 1 and expect in p.stdout and 'NEGATIVE CONTROL' in p.stdout
        bad += not ok
        keep = [l for l in p.stdout.split('\n')
                if re.match(r'^(NEGATIVE CONTROL|R(29|30|31)[^:]*: |FAIL|RESULT)', l)]
        with log_handle(name) as fh:
            fh.write('$ python3 -IB %s --brief %s\n' % (CHK, ' '.join((show(f) if name in R2_NAMES else repr(f))
                                                                    for f in flags)))
            fh.write('\n'.join(keep) + '\nexit status: %d; expected failure text present: %s\n'
                     % (p.returncode, expect in p.stdout))
        print('%-24s exit %d  %s  (expects %r)' % (name, p.returncode, 'OK' if ok else 'CONTROL FAILED', expect))
    n10 = len(CONTROLS) + len(r2) + len(r3) + len(r3pos)
    print('r10 controls (%d negative, %d positive): %d of %d behave as required'
          % (n10 - len(r3pos), len(r3pos), n10 - bad, n10))
    lines, ebad = [], 0
    for name, flags, expect in list(r8.CONTROLS) + EARLIER:
        p = run(flags)
        ok = p.returncode == 1 and expect in p.stdout
        ebad += not ok
        lines.append('%-28s exit %d expected-text %s %s' % (name, p.returncode, expect in p.stdout,
                                                            'REJECTED-AS-BEFORE' if ok else 'CONTROL FAILED'))
    for name, flags in r8.POSITIVE:
        p = run(flags)
        ok = p.returncode == 0 and 'RESULT: PASS' in p.stdout
        ebad += not ok
        lines.append('%-28s exit %d %s' % (name, p.returncode, 'POSITIVE-PASSES-AS-BEFORE' if ok else 'CONTROL FAILED'))
    n = len(r8.CONTROLS) + len(EARLIER) + len(r8.POSITIVE)
    lines.append('earlier controls: %d of %d behave as before' % (n - ebad, n))
    with open(RERUN, 'w', encoding='utf-8') as fh:
        fh.write('$ python3 -IB sim/lab/d1_register/run_r10_negcontrols.py (earlier-control part)\n' + '\n'.join(lines) + '\n')
    print(lines[-1])
    return 1 if (bad or ebad) else 0


if __name__ == '__main__':
    sys.exit(main())
