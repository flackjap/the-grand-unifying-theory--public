#!/usr/bin/env python3
"""D1 r25 (task t1227-9152cc): applied/deferred proposal table and register/report/article wording divergence.

For every C2 r3 proposal with old/new strings (PC-01a ... PC-08) it records the target file, the disposition in this
task (APPLIED / DEFERRED-CHECKER / DEFERRED-REPORT-OD016), the reason, and the current state of the target (old xN,
new xN, line). Read-only.
Usage (repository root): python3 -I sim/lab/d1_r25-t1227-9152cc/divergence.py OUT.csv
"""
import csv, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import apply_corrections as ac  # noqa: E402

ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
TR = 'publication/2026-12/TECHNICAL_REPORT.md'
FILE = {'PC-01a': ac.REG, 'PC-02a': ac.REG, 'PC-02b': ac.REG, 'PC-03a': ac.REG, 'PC-04a': ac.REG, 'PC-05a': ac.REG,
        'PC-06': ac.REG, 'PC-08': ac.REG, 'PC-04c': ac.ART, 'PC-01b': TR, 'PC-02c': TR, 'PC-03b': TR, 'PC-04b': TR,
        'PC-04d': TR, 'PC-05b': TR, 'PC-05c': TR, 'PC-07a': TR}
COUNTERPART = {'PC-01a': 'PC-01b', 'PC-02a': '-', 'PC-02b': 'PC-02c', 'PC-03a': 'PC-03b', 'PC-04a': 'PC-04b, PC-04d',
               'PC-04c': 'PC-04a, PC-04b, PC-04d', 'PC-05a': 'PC-05b, PC-05c', 'PC-06': '-', 'PC-08': 'PC-07a',
               'PC-01b': 'PC-01a', 'PC-02c': 'PC-02b', 'PC-03b': 'PC-03a', 'PC-04b': 'PC-04a, PC-04c',
               'PC-04d': 'PC-04a, PC-04c', 'PC-05b': 'PC-05a', 'PC-05c': 'PC-05a', 'PC-07a': 'PC-08'}
R_CHK = ('register checker fails: R14/R17/R19/R23 row snapshots and R32 r10 baseline (Claim cell is frozen by '
         'existing checks and snapshot files outside scope)')
R_TR = 'technical-report edit makes sim/lab/d2_report/foundfix-t1224-90a972/line_diff.py fail (OD-016)'


def main():
    props = ac.parse(os.path.join(ROOT, ac.PROPOSALS))
    props.setdefault('PC-05b', props['PC-05a'])   # C2 r3: PC-05a and PC-05b share one item ("identical substring")
    applied = {p for p, _ in ac.APPLY}
    texts = {}
    rows = []
    for pid in sorted(FILE, key=lambda s: (s[:5], s)):
        f = FILE[pid]
        t = texts.setdefault(f, open(os.path.join(ROOT, f), encoding='utf-8').read())
        old, new = props[pid]
        no, nn = t.count(old), t.count(new)
        s = new if nn == 1 else old if no == 1 else None
        line = t[:t.index(s)].count('\n') + 1 if s else ''
        if pid in applied:
            disp, why = 'APPLIED', 'verbatim; old string x1 before application'
        elif f == TR:
            disp, why = 'DEFERRED-REPORT-OD016', R_TR
        else:
            disp, why = 'DEFERRED-CHECKER', R_CHK + ('; also R1 unmapped token 2.2' if pid == 'PC-05a' else '')
        rows.append({'id': pid, 'file': os.path.basename(f), 'line': line, 'disposition': disp, 'reason': why,
                     'old_count_now': no, 'new_count_now': nn, 'counterparts': COUNTERPART[pid]})
    with open(sys.argv[1], 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    for r in rows:
        print('%-7s %-28s %-5s %-22s old x%d new x%d' % (r['id'], r['file'], r['line'], r['disposition'],
                                                       r['old_count_now'], r['new_count_now']))


if __name__ == '__main__':
    main()
