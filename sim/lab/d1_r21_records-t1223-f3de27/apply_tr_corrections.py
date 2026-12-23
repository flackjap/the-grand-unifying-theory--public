#!/usr/bin/env python3
"""D1 r21 / D2 r28 (task t1223-f3de27): the three DEFECT-CORRECTED row edits of technical-report section 7.12
(PREREG.md P2) and the dated D2 r28 editorial line. Each replacement must match exactly once. The edits only add
the cluster-correspondence premise; no fact, label, premise or conditional is removed.
Usage (repository root): python3 -I sim/lab/d1_r21_records-t1223-f3de27/apply_tr_corrections.py [--dry-run]
"""
import os, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
TR = os.path.join(ROOT, 'publication/2026-12/TECHNICAL_REPORT.md')

EDITS = [
    ('U7-23',
     'No `dgeev` split-type attribution of a particular pair is made at this setting (none is in the Claim cell of B4K-11;',
     'No `dgeev` split-type attribution of a particular pair, which would be conditional on the cluster-correspondence '
     'premise, is made at this setting (none is in the Claim cell of B4K-11;'),
    ('U7-36',
     'No `dgeev` split-type attribution of a particular pair is made at these settings (none is in the Claim cell of B4K-08;',
     'No `dgeev` split-type attribution of a particular pair, which would be conditional on the cluster-correspondence '
     'premise, is made at these settings (none is in the Claim cell of B4K-08;'),
    ('U7-37',
     'split in D2 r23, the count discrepancy and its conditional attribution are audited in row U7-47)',
     'split in D2 r23, the count discrepancy and its split-type attribution, which is conditional on the '
     'cluster-correspondence premise, are audited in row U7-47)'),
]
ANCHOR = 'These corrections have at most a same-provider (fresh Claude) review, pending OD-009. Dispositions and before/after text: `docs/lab/D2_R23_REPORT.md`.\n'
EDITORIAL = ('\n*Editorial:* D2 r28 (lab task D1 r21 + D2 r28, t1223-f3de27, 2026-12-23; author: Claude, research-author '
             'role), correction only: no register Kind, Status, Reviews or Scope cell and no audit verdict label is '
             'changed. The §7.12 rows U7-23, U7-36 and U7-37 now state that the split-type attribution they deny or '
             'refer to is conditional on the cluster-correspondence premise, in the wording of row U7-47; no fact, '
             'premise or conditional is removed. Same-provider review only. Adjudications: '
             '`docs/lab/D1_R21_REPORT.md`.\n')


def main():
    t = open(TR, encoding='utf-8').read()
    for row, old, new in EDITS:
        lines = [l for l in t.split('\n') if l.startswith('| %s |' % row)]
        assert len(lines) == 1 and lines[0].count(old) == 1 and t.count(old) == 1, row
        t = t.replace(old, new, 1)
    # The editorial line is appended at the end of the file, after the closing rule, so that no existing line
    # number moves (several committed historical checkers pin line numbers of later sections).
    assert t.count(ANCHOR) == 1 and 'D2 r28 (lab task' not in t and t.endswith('\n')
    t = t + EDITORIAL
    if '--dry-run' not in sys.argv:
        with open(TR, 'w', encoding='utf-8') as fh:
            fh.write(t)
    print('applied %d row edits and the D2 r28 editorial line%s' % (len(EDITS), ' (dry run)' if '--dry-run' in sys.argv else ''))


if __name__ == '__main__':
    main()
