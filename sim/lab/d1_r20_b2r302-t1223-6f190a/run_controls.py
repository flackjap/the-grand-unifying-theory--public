#!/usr/bin/env python3
"""D1 r20 (task t1223-6f190a): negative and seeded controls for the B2-R3-02 wording correction.

Usage (repository root):  python3 -I sim/lab/d1_r20_b2r302-t1223-6f190a/run_controls.py OUTDIR FULLLOGDIR
(OUTDIR gets the combined summary controls_checker.log; FULLLOGDIR, e.g. in $LAB_SCRATCH, gets the full
per-run checker logs, which are not committed because of their size.)

1. Runs the unchanged checker sim/lab/d1_register/check_register.py once without flags (reference run) and then
   with each negative control listed in sim/lab/d1_register/README.md (r1 and r2 sections), plus the two seeded
   controls S2a/S2b. The unedited snapshot already fails the checker with 37 problems that name no B2 entry, so
   exit 1 alone does not discriminate: a control is accepted only if it exits 1 AND adds at least one FAIL
   line that the reference run does not have.
2. Literal-threshold scan (S1): every literal 'K<x' / 'K below x' in the technical-report line citing B2-19,
   the register's D1 r20 note and r20 table, and the B2-19 / B2-20 claim cells, compared with the unrounded
   values in OUTDIR/thresholds.csv. A literal is permissive if x exceeds every unrounded threshold it could
   bound. The seeded control S1 restores 'K<183.8' in the corrected TR line in memory and must be flagged.
Nothing is written outside OUTDIR; the register and report are read only.
"""
import csv
import os
import re
import subprocess
import sys

CHK = 'sim/lab/d1_register/check_register.py'
REG = 'publication/2026-12/CLAIMS_REGISTER.md'
TR = 'publication/2026-12/TECHNICAL_REPORT.md'

README_CONTROLS = [
    ('r1_corrupt', ['--corrupt', 'B1-05:0.00517']),
    ('r1_corrupt2', ['--corrupt', 'B6C-03:+2.504']),
    ('r1_inject', ['--inject', 'B2-02']),
    ('r1_bound', ['--replace', 'C1A-03', '5\\times10^{-12}', '4.9\\times10^{-12}']),
    ('r1_bound2', ['--replace', 'C1A-09', '3.3e-12', '3.2e-12']),
    ('r1_retag', ['--retag', 'B2-42', 'NUMERICAL_OBSERVATION']),
    ('r2_norecord', ['--drop-record', 't1130-15b529']),
    ('r2_revision', ['--cited-revision', 'B2', '2']),
    ('r2_unsupported', ['--promote', 'J1R-12', 'REVIEWED-CROSS-PROVIDER']),
    ('r2_finding', ['--promote', 'B2-19', 'REVIEWED-CROSS-PROVIDER']),
    ('r2_withheld', ['--promote', 'B1-01', 'REVIEWED-CROSS-PROVIDER']),
    ('r2_retracted', ['--promote', 'B2-41', 'REVIEWED-CROSS-PROVIDER']),
    ('r2_tamper', ['--tamper-rule']),
    ('r2_dropcaveat', ['--drop-caveat', 'B2-16']),
    ('r2_b4s_margin', ['--replace', 'B4S-04', '2.76e3', '2.76e4']),
    ('r2_unlabelled', ['--drop-unlabelled', 'J1R-04']),
    # seeded controls of this task (in memory only)
    ('S2a_inject_unrounded_B2-19', ['--r10-reg-replace', 'or $K<183.8$ (local form)', 'or $K<183.7993$ (local form)']),
    ('S2b_inject_B2-19', ['--inject', 'B2-19']),
    ('S3_promote_B2-20', ['--promote', 'B2-20', 'REVIEWED-CROSS-PROVIDER']),
]


def fails(path):
    with open(path, encoding='utf-8') as fh:
        return {l.rstrip('\n') for l in fh if l.startswith('FAIL')}


def run(outdir, name, flags):
    log = os.path.join(sys.argv[2], 'negctl_%s.log' % name)
    p = subprocess.run([sys.executable, '-I', CHK, '--brief'] + flags + ['--log', log],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return p.returncode, log


LIT = re.compile(r'K\s*(?:<|\\lt|below)\s*\$?\s*([0-9]+(?:\.[0-9]+)?)')


def literals(text):
    return [float(x) for x in LIT.findall(text)]


def scan(texts, thr):
    """Return list of (where, literal, verdict). A literal x is safe iff x <= some unrounded threshold U with
    x within the same decade as U's display (i.e. it is the bound for that test): we pair each literal with the
    nearest unrounded threshold and require x <= U."""
    res = []
    for where, t in texts:
        for x in literals(t):
            U = min(thr, key=lambda u: abs(u - x))
            res.append((where, x, U, 'SAFE' if x <= U else 'PERMISSIVE'))
    return res


def main():
    outdir = sys.argv[1]
    lines = []
    with open(os.path.join(outdir, 'thresholds.csv'), newline='') as fh:
        thr = [float(r['unrounded_repr']) for r in csv.DictReader(fh)]
    os.makedirs(sys.argv[2], exist_ok=True)
    rc0, ref = run(outdir, 'reference_noflags', [])
    F0 = fails(ref)
    lines.append('reference run (no flags): exit %d, %d FAIL lines, %d naming B2-19 or B2-20'
                 % (rc0, len(F0), sum(('B2-19' in f or 'B2-20' in f) for f in F0)))
    allok = True
    for name, flags in README_CONTROLS:
        rc, log = run(outdir, name, flags)
        new = sorted(fails(log) - F0)
        ok = rc == 1 and len(new) >= 1
        allok &= ok
        lines.append('%-28s flags %r: exit %d, new FAIL lines %d: %s'
                     % (name, flags, rc, len(new), 'REJECTED (discriminating)' if ok else 'NOT DISCRIMINATING'))
        lines += ['      + ' + f[:220] for f in new[:12]]
        if len(new) > 12:
            lines.append('      + ... (%d more)' % (len(new) - 12))
    # literal scan
    with open(REG, encoding='utf-8') as fh:
        reg = fh.read()
    with open(TR, encoding='utf-8') as fh:
        tr = fh.read().split('\n')
    tr_b219 = [l for l in tr if '[reg: B2-19;' in l]
    i0 = reg.index('## D1 r20 revision note')
    i1 = reg.index('## D1 r19 revision note')
    note = reg[i0:i1]
    tab = reg[reg.index('### Per-entry notes, r20'):]
    cells = {}
    for l in reg.split('\n'):
        for e in ('B2-19', 'B2-20'):
            c = [x.strip() for x in l.split(' | ')]
            if l.startswith('| %s |' % e) and len(c) == 7:      # main 7-column entry row
                cells[e] = c[1] + ' ' + c[3]                    # Claim + Scope
    texts = [('TR line citing B2-19', ' '.join(tr_b219)), ('register D1 r20 note', note),
             ('register r20 table', tab)]
    texts += [('register %s Claim+Scope cell (frozen)' % e, cells[e]) for e in sorted(cells)]
    lines.append('literal-threshold scan (unrounded values from thresholds.csv):')
    res = scan(texts, thr)
    for where, x, U, v in res:
        lines.append('   %-45s K < %-8g nearest unrounded %-22r %s' % (where, x, U, v))
    corrected = [r for r in res if not r[0].endswith('(frozen)')]
    s0 = all(r[3] == 'SAFE' for r in corrected)
    allok &= s0
    lines.append('S0 corrected wording (TR line, r20 note, r20 table): %s'
                 % ('all literals SAFE' if s0 else 'PERMISSIVE literal present'))
    frozen = [r for r in res if r[0].endswith('(frozen)') and r[3] == 'PERMISSIVE']
    lines.append('frozen B2-19/B2-20 cells: %d permissive literal(s) remain (cells not editable; read via r20 note)'
                 % len(frozen))
    # S1: restore the permissive literal in the corrected TR line (in memory)
    seeded = ' '.join(tr_b219).replace('$K<183.7$', '$K<183.8$', 1)
    s1 = any(v == 'PERMISSIVE' for _, _, _, v in scan([('S1', seeded)], thr)) and seeded != ' '.join(tr_b219)
    allok &= s1
    lines.append('S1 seeded (TR line: K<183.7 -> K<183.8, in memory): %s'
                 % ('REJECTED (flagged PERMISSIVE)' if s1 else 'NOT REJECTED'))
    lines.append('RESULT: ' + ('ALL CONTROLS DISCRIMINATE' if allok else 'SOME CONTROL DID NOT DISCRIMINATE'))
    with open(os.path.join(outdir, 'controls_checker.log'), 'w') as fh:
        fh.write('\n'.join(lines) + '\n')
    print('\n'.join(lines))
    return 0 if allok else 1


if __name__ == '__main__':
    sys.exit(main())
