#!/usr/bin/env python3
"""D1 r25 (task t1227-9152cc): negative controls (PREREG.md P4 + PREREG_AMENDMENT_1.md A1).

Each control gets a fresh scratch copy of the current tree under SCRATCH/<name> (data/lab/scratch and .lab
excluded). One mutation is applied to the copy, the named checker runs in the copy, and the control requires a
non-zero exit together with the expected text. The working tree itself is never modified. One diagnostic (not a
control) is run and reported as observed.
Usage (repository root): python3 -I sim/lab/d1_r25-t1227-9152cc/run_controls.py --scratch DIR [--log FILE]
"""
import argparse, json, os, shutil, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
REG_CHECK = 'sim/lab/d1_register/check_register.py'
R13 = 'sim/lab/d1_register/review_mapping_r13.json'
APPLY = 'sim/lab/d1_r25-t1227-9152cc/apply_corrections.py'
APPLIED = 'sim/lab/d1_r25-t1227-9152cc/check_applied.py'
PROPOSALS = 'research/track-c/C2-reference-verification/r3-t1227-31ebee/PROPOSED_CORRECTIONS.md'
REG = 'publication/2026-12/CLAIMS_REGISTER.md'
ART = 'publication/2026-12/POPULAR_SCIENCE_ARTICLE.md'
TR = 'publication/2026-12/TECHNICAL_REPORT.md'


def copy_tree(dst):
    if os.path.exists(dst):
        shutil.rmtree(dst)
    ign = shutil.ignore_patterns('__pycache__')

    def walk_ignore(d, names):
        rel = os.path.relpath(d, ROOT)
        out = set(ign(d, names))
        if rel == '.':
            out |= {'.lab', '.git'} & set(names)
        if rel == os.path.join('data', 'lab'):
            out |= {'scratch'} & set(names)
        return out
    shutil.copytree(ROOT, dst, ignore=walk_ignore, symlinks=True)


def edit_json(root, fn):
    p = os.path.join(root, R13)
    m = json.load(open(p, encoding='utf-8'))
    fn(m)
    with open(p, 'w', encoding='utf-8') as fh:
        json.dump(m, fh, indent=1, ensure_ascii=False)


def revert(root, path, pid):
    """Replace the C2 r3 'new' string of pid by its 'old' string in path (scratch copy)."""
    sys.path.insert(0, os.path.join(ROOT, os.path.dirname(APPLY)))
    sys.dont_write_bytecode = True
    import apply_corrections as ac
    old, new = ac.parse(os.path.join(root, PROPOSALS))[pid]
    p = os.path.join(root, path)
    t = open(p, encoding='utf-8').read()
    assert t.count(new) == 1, pid
    open(p, 'w', encoding='utf-8').write(t.replace(new, old, 1))


def flip_byte(root, path):
    p = os.path.join(root, path)
    b = bytearray(open(p, 'rb').read())
    b[-2] = ord('X') if b[-2] != ord('X') else ord('Y')
    open(p, 'wb').write(bytes(b))


def py(root, *args):
    return [sys.executable, '-I', os.path.join(root, args[0])] + list(args[1:])


CONTROLS = [
    # name, mutation(root), command(root), expected text
    ('i-flag  --drop-record t1226-dac83d (as preregistered)', None,
     lambda r: py(r, REG_CHECK, '--brief', '--drop-record', 't1226-dac83d'),
     'review records of task t1226-dac83d are not accounted for'),
    ('i-map   r13 copy without other_records[t1226-dac83d]',
     lambda r: edit_json(r, lambda m: m['other_records'].pop('t1226-dac83d')),
     lambda r: py(r, REG_CHECK, '--brief'), 'review records of task t1226-dac83d are not accounted for'),
    ('ii      r13 copy with an artifact mapping',
     lambda r: edit_json(r, lambda m: m['artifacts'].update({'X-r25': {'task_id': 't1226-dac83d', 'ids': []}})),
     lambda r: py(r, REG_CHECK, '--brief'), 'review_mapping_r13.json must add no artifact and no entry mapping'),
    ('ii-b    r13 copy with an entry mapping',
     lambda r: edit_json(r, lambda m: m['entries'].update({'B4K-25': {'maps': [], 'coverage': 'full', 'why': 'x'}})),
     lambda r: py(r, REG_CHECK, '--brief'), 'review_mapping_r13.json must add no artifact and no entry mapping'),
    ('iii     r13 copy redefining r12 other_record t1222-d40302',
     lambda r: edit_json(r, lambda m: m['other_records'].update({'t1222-d40302': 'redefined'})),
     lambda r: py(r, REG_CHECK, '--brief'), 'review_mapping_r13.json redefines other_records t1222-d40302'),
    ('iii-b   r13 copy with a different status-rule hash',
     lambda r: edit_json(r, lambda m: m.update({'status_rule_sha256': '0' * 64})),
     lambda r: py(r, REG_CHECK, '--brief'), 'review_mapping_r13.json records a different status-rule hash'),
    ('iv-a    deferred PC-08 applied to a scratch register',
     lambda r: subprocess.run(py(r, APPLY, '--root', r, '--ids', 'PC-08'), check=True, capture_output=True),
     lambda r: py(r, REG_CHECK, '--brief'), 'B4K-25: Claim/Kind/Scope/Source differ from the r4 snapshot (R14)'),
    ('iv-b1   PC-06 reverted in a scratch register (post-condition check)',
     lambda r: revert(r, REG, 'PC-06'), lambda r: py(r, APPLIED, '--root', r), 'FAIL: PC-06'),
    ('iv-b2   PC-04c reverted in a scratch article (post-condition check)',
     lambda r: revert(r, ART, 'PC-04c'), lambda r: py(r, APPLIED, '--root', r), 'FAIL: PC-04c'),
    ('iv-b3   one byte of a scratch technical report altered (post-condition check)',
     lambda r: flip_byte(r, TR), lambda r: py(r, APPLIED, '--root', r),
     'FAIL: technical report differs from its pre-task state'),
]
DIAGNOSTIC = ('diag    PC-06 reverted in a scratch register (register checker; observation only)',
              lambda r: revert(r, REG, 'PC-06'), lambda r: py(r, REG_CHECK, '--brief'))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--scratch', required=True)
    ap.add_argument('--log')
    a = ap.parse_args()
    out = []

    def log(s):
        print(s)
        out.append(s)
    n_ok = 0
    for name, mut, cmd, want in CONTROLS:
        d = os.path.join(a.scratch, name.split()[0])
        copy_tree(d)
        if mut:
            mut(d)
        p = subprocess.run(cmd(d), cwd=d, capture_output=True, text=True)
        txt = p.stdout + p.stderr
        ok = p.returncode != 0 and want in txt
        n_ok += ok
        res = [l for l in txt.split('\n') if l.startswith('RESULT')]
        log('%s: exit %d, expected text %s, %s -> %s' % (name, p.returncode, 'present' if want in txt else 'absent',
                                                         res[-1] if res else 'no RESULT line',
                                                         'DISCRIMINATES' if ok else 'NOT DISCRIMINATING'))
        shutil.rmtree(d)
    name, mut, cmd = DIAGNOSTIC
    d = os.path.join(a.scratch, 'diag')
    copy_tree(d)
    mut(d)
    p = subprocess.run(cmd(d), cwd=d, capture_output=True, text=True)
    res = [l for l in (p.stdout + p.stderr).split('\n') if l.startswith('RESULT')]
    log('%s: exit %d, %s (observation)' % (name, p.returncode, res[-1] if res else 'no RESULT line'))
    shutil.rmtree(d)
    log('CONTROLS: %d of %d discriminate%s' % (n_ok, len(CONTROLS),
                                               ' (all controls discriminate)' if n_ok == len(CONTROLS) else ''))
    if a.log:
        with open(a.log, 'w', encoding='utf-8') as fh:
            fh.write('\n'.join(out) + '\n')
    sys.exit(0 if n_ok == len(CONTROLS) else 1)


if __name__ == '__main__':
    main()
