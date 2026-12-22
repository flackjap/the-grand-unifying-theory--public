#!/usr/bin/env python3
"""Negative controls for check_r24.py (v5: v5 adds two controls for review R2 of revision 3 (task t1222-c2141f): the rest and boosted exact means exchanged on the report E2S-07 derivation line, and the Simpson pair exchanged in register r17/E2S-07, expected rule C8; v4: v4 adds five ordered-attribution controls, review R1 of revision 2, expected rule C8; v3: the eight v2 controls are kept; v3 adds four fault controls for review
finding R2 of revision 1 and a base-independence control for finding R1). Each control copies the edited report and register to a temporary directory (under $TMPDIR),
injects exactly one fault, runs the checker on the copies and requires exit 1 with the expected rule in
the FAIL lines. A clean copy must PASS.

Usage: python3 -I sim/lab/d2_report/r24_s6_s10-t1222-d23a88/run_controls_r24.py <base report> <base register> [approx-report-base]
With the optional third argument the base report is declared to be an approximate reconstruction whose C0
hash cannot match: the clean copy must then fail on exactly that one C0 line and nothing else, and every
fault control must still produce its own expected rule.
"""
import os, subprocess, sys, tempfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
CHK = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'check_r24.py')
REP = os.path.join(ROOT, 'publication/2026-12/TECHNICAL_REPORT.md')
REG = os.path.join(ROOT, 'publication/2026-12/CLAIMS_REGISTER.md')
base_rep, base_reg = sys.argv[1], sys.argv[2]
APPROX = len(sys.argv) > 3 and sys.argv[3] == 'approx-report-base'
C0REP = 'FAIL C0 publication/2026-12/TECHNICAL_REPORT.md base hash'


def inject_status(rep, reg):
    lines = reg.split('\n')
    for i, l in enumerate(lines):
        if l.startswith('| E2S-06 |'):
            c = l.split(' | ')
            assert c[5] == 'UNREVIEWED'
            c[5] = 'REVIEWED-SAME-PROVIDER'
            lines[i] = ' | '.join(c)
            return rep, '\n'.join(lines)
    raise SystemExit('E2S-06 row not found')


def inject_outside(rep, reg):
    a = '### 7.1 What counts as a negative result here'
    assert rep.count(a) == 1
    return rep.replace(a, a + '\n\n- injected out-of-section sentence.'), reg


def inject_number(rep, reg):
    a = 'gave CONSISTENT with zero ($z$ = +2.66)'
    assert rep.count(a) == 1
    return rep.replace(a, 'gave CONSISTENT with zero ($z$ = +2.76)'), reg


def inject_register_claim(rep, reg):
    a = 'boosted-minus-rest difference of the massive wave is **INCONSISTENT** with zero ($z$ = +3.27)'
    assert reg.count(a) == 1
    return rep, reg.replace(a, a.replace('**INCONSISTENT**', '**CONSISTENT**'))


def inject_arch_fraction(rep, reg):  # the corruption demonstrated by the cross-provider review (R2)
    a = '$f_{\\rm meas}$: 0.250574, 0.111828, 0.047889 (printed)'
    assert rep.count(a) == 1, a
    return rep.replace(a, a.replace('0.111828', '0.999999')), reg


def inject_s105(rep, reg):  # a corruption inside §10.5 (U10-20 item count)
    a = '12 IDENTICAL, 0 DIFFERS, 6 NOT-DETERMINED; prep items'
    assert rep.count(a) == 1
    return rep.replace(a, a.replace('12 IDENTICAL', '13 IDENTICAL')), reg


def inject_literal(rep, reg):  # an altered declared non-data literal in §10.5 (setting in U10-20)
    lines = rep.split('\n')
    i = [k for k, l in enumerate(lines) if l.startswith('| U10-20 |')][0]
    assert '(0.30, 0.1, 60)' in lines[i]
    lines[i] = lines[i].replace('(0.30, 0.1, 60)', '(0.31, 0.1, 60)', 1)
    return '\n'.join(lines), reg


def inject_ens_swap(rep, reg):  # review R2: exchange the frozen and independent ensemble sizes on the E2-3 row
    a = 'the frozen K=400 verdicts of record. Beside them (r24): the independent K=200 paired'
    assert rep.count(a) == 1
    return rep.replace(a, a.replace('K=400', 'K=@').replace('K=200', 'K=400').replace('K=@', 'K=200')), reg


def inject_rect(rep, reg):  # review R2: rectangle L/3 -> L/9 in the section 6.4 change of variables
    a = 'rectangle $[0,L/3]\\times[0,3L]$ of equal area'
    assert rep.count(a) == 1, a
    return rep.replace(a, a.replace('L/3', 'L/9')), reg


def inject_revmap(rep, reg):  # the reversed boost map stated as the map in register r17/E2S-07
    a = 'composed with $(u,v)\\to(u/D,Dv)$'
    assert reg.count(a) == 1, a
    return rep, reg.replace(a, 'composed with $(u,v)\\to(Du,v/D)$')


def inject_pre(rep, reg):  # a pre-r24 number on an r24-changed line (full-line pin of C6 v3)
    a = '| 1.9969, 3.0269, 4.0512;'
    assert rep.count(a) == 1
    return rep.replace(a, a.replace('1.9969', '1.9968')), reg


def swap_on(text, sel, a, b, count=1):  # exchange two substrings on the single line starting with sel
    lines = text.split('\n')
    i = [k for k, l in enumerate(lines) if l.startswith(sel)]
    assert len(i) == 1 and lines[i[0]].count(a) == count and lines[i[0]].count(b) == count, (sel, a, b)
    lines[i[0]] = lines[i[0]].replace(a, '@SWAP@').replace(b, a).replace('@SWAP@', b)
    return '\n'.join(lines)


def perm_quant(rep, reg):  # review R1 (revision 2), mutation 1: E2-2a quantiles 0.5725 <-> 0.2350
    return swap_on(rep, '| E2-2a $d_{\\rm MM}$', '0.5725', '0.2350'), reg


def perm_z(rep, reg):  # review R1, mutation 2: independent paired z +2.66 (zero) <-> +1.49 (finite)
    return swap_on(rep, '| E2-3 four test fields |', '+2.66', '+1.49'), reg


def perm_g3(rep, reg):  # review R1, mutation 3: G3 settings 0.90 <-> 0.30 (completed result moved to the timed-out setting)
    # a pure transposition of the completed-setting clause and the not-completed-setting clause, so the multiset of
    # numbers on the line (C6) is preserved and only the attribution changes
    return _perm_g3(rep), reg


def _perm_g3(rep):
    lines = rep.split('\n')
    i = [k for k, l in enumerate(lines) if l.startswith('| G3 |')]
    a, b = 'for (0.90, 0.1, 60) only the binding fields', 'The (0.30, 0.1, 60) evaluations were not completed'
    assert len(i) == 1 and lines[i[0]].count(a) == 1 and lines[i[0]].count(b) == 1
    lines[i[0]] = lines[i[0]].replace(a, a.replace('0.90', '0.30')).replace(b, b.replace('0.30', '0.90'))
    return '\n'.join(lines)


def perm_frozen_z(rep, reg):  # additional: frozen paired z +3.27 (zero) <-> +1.51 (finite) on the E2-3 row
    return swap_on(rep, '| E2-3 four test fields |', '(+3.27)', '(+1.51)'), reg


def perm_reg_verdict(rep, reg):  # additional: register r17/E2S-06 verdict words swapped (frozen INCONSISTENT <-> independent CONSISTENT)
    return rep, swap_on(reg, '| r17/E2S-06 |', '**INCONSISTENT** with zero', '**CONSISTENT** with zero')


def perm_means(rep, reg):  # review R2 (revision 3): rest 0.0160743 <-> boosted 0.0168915 on the report E2S-07 derivation line
    a = '0.0160743 for the massive wave at rest and 0.0168915 boosted'
    assert rep.count(a) == 1
    return rep.replace(a, '0.0168915 for the massive wave at rest and 0.0160743 boosted'), reg


def perm_reg_means(rep, reg):  # additional (v5): register r17/E2S-07 Simpson pair (rest, boost) exchanged
    return rep, swap_on(reg, '| r17/E2S-07 |', '0.01607427', '0.01689155')


CONTROLS = [('clean', None, None), ('status-change E2S-06', inject_status, 'C1'),
            ('out-of-section edit §7.1', inject_outside, 'C2'), ('corrupted number +2.66->+2.76', inject_number, 'C3'),
            ('frozen K=400 verdict relabelled in E2S-06 claim cell', inject_register_claim, 'C1'),
            ('archived fraction 0.111828->0.999999 (review R2)', inject_arch_fraction, 'C3'),
            ('§10.5 U10-20 count 12->13 IDENTICAL', inject_s105, 'C3'),
            ('§10.5 U10-20 setting 0.30->0.31 (declared literal)', inject_literal, 'C6'),
            ('E2-3 row frozen K=400 <-> independent K=200 (review R2)', inject_ens_swap, 'C7a'),
            ('§6.4 rectangle L/3 -> L/9 (review R2)', inject_rect, 'C7b'),
            ('register E2S-07 reversed boost map', inject_revmap, 'C7b'),
            ('pre-r24 value 1.9969->1.9968 on changed E2-2a row', inject_pre, 'C6'),
            ('E2-2a quantiles 0.5725<->0.2350 (review R1 rev2)', perm_quant, 'C8'),
            ('indep. paired z +2.66<->+1.49 (review R1 rev2)', perm_z, 'C8'),
            ('G3 settings 0.90<->0.30 (review R1 rev2)', perm_g3, 'C8'),
            ('frozen paired z +3.27<->+1.51 on E2-3 row', perm_frozen_z, 'C8'),
            ('r17/E2S-06 verdict words swapped', perm_reg_verdict, 'C8'),
            ('E2S-07 rest<->boosted means on report line (review R2 rev3)', perm_means, 'C8'),
            ('r17/E2S-07 Simpson pair rest<->boost (v5)', perm_reg_means, 'C8')]
rep0, reg0 = open(REP).read(), open(REG).read()
bad = 0
for name, fn, rule in CONTROLS:
    rep, reg = (rep0, reg0) if fn is None else fn(rep0, reg0)
    with tempfile.TemporaryDirectory() as d:
        pr, pg = os.path.join(d, 'r.md'), os.path.join(d, 'g.md')
        open(pr, 'w').write(rep); open(pg, 'w').write(reg)
        p = subprocess.run([sys.executable, '-I', CHK, '--base-report', base_rep, '--base-register', base_reg,
                            '--report', pr, '--register', pg], capture_output=True, text=True)
    fl = [l for l in p.stdout.splitlines() if l.startswith('FAIL')]
    if rule is None:
        good = (p.returncode == 0 and not fl) if not APPROX else (p.returncode == 1 and len(fl) == 1 and fl[0].startswith(C0REP))
        exp = 'PASS' if not APPROX else 'only the disclosed C0 report-base line'
    else:
        good = p.returncode == 1 and any(l.startswith('FAIL ' + rule) for l in fl)
        exp = 'FAIL ' + rule
    bad += not good
    shown = [l for l in fl if rule and l.startswith('FAIL ' + rule)] or [l for l in fl if not (APPROX and l.startswith(C0REP))] or fl
    print('%s control %-55s exit %d expected %s; %s' % ('PASS' if good else 'FAIL', name, p.returncode, exp,
          ('%d FAIL line(s), first expected: ' % len(fl)) + shown[0][:110] if shown else p.stdout.strip().splitlines()[-1]))
# base-independence control (review R1): the G3 row of the base is replaced by two different stand-ins (a short
# placeholder and one that reuses many words and numbers of the new row). C1-C7 output must be identical to the
# run with the given base; only the C0 report-base line may differ.
def run_out(brep):
    p = subprocess.run([sys.executable, '-I', CHK, '--base-report', brep, '--base-register', base_reg], capture_output=True, text=True)
    return [l for l in p.stdout.splitlines() if not l.startswith(('FAIL C0', 'ok   C0', 'check_r24'))]
ref = run_out(base_rep)
bl = open(base_rep).read().split('\n')
g = [i for i, l in enumerate(bl) if l.startswith('| G3 |')]
assert len(g) == 1
newg = [l for l in rep0.split('\n') if l.startswith('| G3 |')][0]
variants = ['| G3 | **[OPEN_QUESTION]** B4k step 3c | x | y | [unreg: U10-8] |',
            '| G3 | **[OPEN_QUESTION]** B4k step 3c (exact brackets), ' + ' '.join(newg.split(' ')[40:140]) + ' | [unreg: U10-8] |']
same = 0
with tempfile.TemporaryDirectory() as d:
    for k, v in enumerate(variants):
        b2 = list(bl); b2[g[0]] = v
        pb = os.path.join(d, 'b%d.md' % k); open(pb, 'w').write('\n'.join(b2))
        same += run_out(pb) == ref
good = same == len(variants)
bad += not good
print('%s control %-55s identical C1-C8 output for %d/%d alternative G3 base rows' % ('PASS' if good else 'FAIL', 'base-independence of C1-C8 for G3 base rows', same, len(variants)))
print('negative controls: %d/%d behaved as required' % (len(CONTROLS) + 1 - bad, len(CONTROLS) + 1))
sys.exit(1 if bad else 0)
