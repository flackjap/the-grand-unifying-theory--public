#!/usr/bin/env python3
"""D1 r25 (task t1227-9152cc): post-condition check of the applied C2 r3 proposals (PREREG.md P4 control iv-b).

For each applied proposal (apply_corrections.APPLY): new string occurs exactly once and old string zero times in
the final file. For each deferred register proposal: old string still occurs exactly once (not partially applied).
The technical report's SHA-256 equals its pre-task value. Exit 0 iff all hold.
Usage: python3 -I sim/lab/d1_r25-t1227-9152cc/check_applied.py --root ROOT
"""
import argparse, hashlib, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import apply_corrections as ac  # noqa: E402

TR = 'publication/2026-12/TECHNICAL_REPORT.md'
TR_PRETASK_SHA256 = '2ae5bb61cb4373e117b9a3b21bbf1cb996e5230bd0e01bd553d12044edc1d6e1'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', required=True)
    a = ap.parse_args()
    props = ac.parse(os.path.join(a.root, ac.PROPOSALS))
    texts = {f: open(os.path.join(a.root, f), encoding='utf-8').read() for f in (ac.REG, ac.ART)}
    bad = []
    for pid, f in ac.APPLY:
        old, new = props[pid]
        n_new, n_old = texts[f].count(new), texts[f].count(old)
        print('%-7s applied   new x%d old x%d' % (pid, n_new, n_old))
        if n_new != 1 or n_old != 0:
            bad.append('%s: new x%d, old x%d (want 1, 0)' % (pid, n_new, n_old))
    for pid, f in ac.DEFERRED:
        old, new = props[pid]
        n_old, n_new = texts[f].count(old), texts[f].count(new)
        print('%-7s deferred  old x%d new x%d' % (pid, n_old, n_new))
        if n_old != 1 or n_new != 0:
            bad.append('%s (deferred): old x%d, new x%d (want 1, 0)' % (pid, n_old, n_new))
    h = hashlib.sha256(open(os.path.join(a.root, TR), 'rb').read()).hexdigest()
    print('technical report sha256 %s (pre-task %s)' % (h, TR_PRETASK_SHA256))
    if h != TR_PRETASK_SHA256:
        bad.append('technical report differs from its pre-task state')
    for b in bad:
        print('FAIL: ' + b)
    print('RESULT: %s' % ('PASS' if not bad else 'FAIL (%d problems)' % len(bad)))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
