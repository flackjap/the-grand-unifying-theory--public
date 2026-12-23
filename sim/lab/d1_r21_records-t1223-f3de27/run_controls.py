#!/usr/bin/env python3
"""D1 r21 (task t1223-f3de27): negative controls (PREREG.md S7) on a scratch copy of the workspace.

Each control mutates one file in the copy, runs the unchanged-rule checker there, and must exit 1 with at least one
FAIL line absent from the unmutated baseline run. The committed workspace is never modified.
Usage (repository root): python3 -I sim/lab/d1_r21_records-t1223-f3de27/run_controls.py SCRATCH_DIR
"""
import json, os, shutil, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
WS = os.path.join(os.path.abspath(sys.argv[1]), 'ctl_ws')
R12 = 'sim/lab/d1_register/review_mapping_r12.json'
TR = 'publication/2026-12/TECHNICAL_REPORT.md'


def copy():
    if os.path.exists(WS):
        shutil.rmtree(WS)
    shutil.copytree(ROOT, WS, symlinks=True,
                    ignore=lambda d, names: [n for n in names if os.path.join(d, n) in
                                             (os.path.join(ROOT, 'data/lab/scratch'), os.path.join(ROOT, '.lab'))])


def run():
    p = subprocess.run([sys.executable, '-I', os.path.join(WS, 'sim/lab/d1_register/check_register.py')],
                       cwd=WS, capture_output=True, text=True)
    out = p.stdout + p.stderr
    fails = [l for l in out.split('\n') if l.startswith('FAIL') or l.startswith('PRE') or 'ERROR' in l]
    res = [l for l in out.split('\n') if l.startswith('RESULT')]
    return p.returncode, fails, res[-1] if res else '(no RESULT line)'


def edit_json(fn):
    p = os.path.join(WS, R12)
    m = json.load(open(p, encoding='utf-8'))
    fn(m)
    json.dump(m, open(p, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)


def edit_text(path, old, new):
    p = os.path.join(WS, path)
    t = open(p, encoding='utf-8').read()
    assert t.count(old) == 1, old
    open(p, 'w', encoding='utf-8').write(t.replace(old, new, 1))


def r10_key():
    return sorted(json.load(open(os.path.join(ROOT, 'sim/lab/d1_register/review_mapping_r10.json')))['other_records'])[0]


CONTROLS = [
    ('(i) drop record t1222-d60bf4 from r12', lambda: edit_json(lambda m: m['other_records'].pop('t1222-d60bf4'))),
    ('(ii) inject an artifact entry into r12', lambda: edit_json(lambda m: m['artifacts'].update(
        {'CTRL': {'prefix': 'B6D-', 'ids': ['B6D-29'], 'task_id': 't1217-ccc35d'}}))),
    ('(iii) redefine r10 other_records key in r12', lambda: edit_json(lambda m: m['other_records'].update(
        {r10_key(): 'redefined by control'}))),
    ('(iv-a) unconditional split-type attribution re-inserted into U7-36', lambda: edit_text(
        TR, 'No `dgeev` split-type attribution of a particular pair, which would be conditional on the '
            'cluster-correspondence premise, is made at these settings',
        'The FAILs are attributed to a `dgeev` split-type error of a particular pair at these settings')),
    ('(iv-b) U7-37 premise removed (pre-r21 wording restored)', lambda: edit_text(
        TR, 'its split-type attribution, which is conditional on the cluster-correspondence premise, are audited',
        'its conditional attribution are audited')),
    ('(v) changed status-rule hash in r12', lambda: edit_json(lambda m: m.update({'status_rule_sha256': '0' * 64}))),
]


def main():
    copy()
    rc0, f0, res0 = run()
    print('baseline (unmutated copy): exit %d; %s; %d FAIL lines' % (rc0, res0, len(f0)))
    ok = rc0 == 0 and not f0
    for name, mut in CONTROLS:
        copy()
        mut()
        rc, f, res = run()
        new = [l for l in f if l not in f0]
        disc = rc == 1 and bool(new)
        ok &= disc
        print('%s: exit %d; %s; %s' % (name, rc, res, 'DISCRIMINATES' if disc else 'DOES NOT DISCRIMINATE'))
        for l in new[:4]:
            print('    new: ' + l[:220])
    shutil.rmtree(WS)
    print('CONTROLS: %s' % ('ALL DISCRIMINATE' if ok else 'FAILURE'))
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
