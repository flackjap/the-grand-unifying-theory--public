#!/usr/bin/env python3
"""OD-006 Part A controls (task t1231-09b038; PREREG.md PA0, PA0s, NA1-NA4b).

Copies the original manifest, the LF manifest and the 14 listed files into the
scratch area, applies one corruption per control, and runs check_lf_manifest.py
with --root on the copy. PA0 runs the check on the committed tree.
Writes data/lab/od006_od011_repairs-t1231-09b038/lf_check.log and lf_negative_controls.log.
Run: python3 -I sim/lab/od006_od011_repairs-t1231-09b038/run_lf_negative_controls.py
"""
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.dont_write_bytecode = True  # no __pycache__ in the repository
sys.path.insert(0, HERE)
import check_lf_manifest as C  # noqa: E402

CHECK = os.path.join(HERE, 'check_lf_manifest.py')
SCR = os.path.join(os.environ.get('LAB_SCRATCH', os.path.join(ROOT, 'data', 'lab', 'scratch')), 'od006_lf_controls')
OUT = os.path.join(ROOT, 'data', 'lab', 'od006_od011_repairs-t1231-09b038')
S = 'data/lab/b6d/stage2b/'


def rels():
    orig = C.entries(open(os.path.join(ROOT, C.MAN_REL), encoding='utf-8').read())
    return [C.MAN_REL, C.LF_REL] + [os.path.relpath(C.resolve(ROOT, p), ROOT) for _, p in orig]


def make_copy(name):
    d = os.path.join(SCR, name)
    if os.path.exists(d):
        shutil.rmtree(d)
    for r in rels():
        os.makedirs(os.path.dirname(os.path.join(d, r)), exist_ok=True)
        shutil.copyfile(os.path.join(ROOT, r), os.path.join(d, r))
    return d


def edit(d, rel, fn):
    p = os.path.join(d, rel)
    b = open(p, 'rb').read()
    nb = fn(b)
    assert nb != b, 'control set-up did not change %s' % rel
    open(p, 'wb').write(nb)


def flip_byte(b):
    i = len(b) // 2
    return b[:i] + bytes([b[i] ^ 0x01]) + b[i + 1:]


def stray_cr(b):
    i = b.index(b'\n')
    return b[:i] + b'\r' + b[i:]


def mixed(b):
    parts = b.split(b'\n')
    out = parts[0]
    for k, seg in enumerate(parts[1:], 1):
        out += (b'\r\n' if k % 2 == 0 else b'\n') + seg
    return out


def edit_first_hash(b):
    lines = b.split(b'\n')
    for k, ln in enumerate(lines):
        if ln and not ln.startswith(b'#'):
            c = ln[:1]
            lines[k] = (b'0' if c != b'0' else b'1') + ln[1:]
            break
    return b'\n'.join(lines)


CONTROLS = [
    ('PA0s unmodified scratch copy', None, None, 0),
    ('NA1 one flipped byte in data file pilot.csv', S + 'pilot.csv', flip_byte, 1),
    ('NA2 one stray CR inserted in control.csv', S + 'control.csv', stray_cr, 1),
    ('NA3 mixed line endings in gate.csv', S + 'gate.csv', mixed, 1),
    ('NA4a one line of the original manifest edited', C.MAN_REL, edit_first_hash, 1),
    ('NA4b one line of the LF manifest edited', C.LF_REL, edit_first_hash, 1),
]


def run(root):
    r = subprocess.run([sys.executable, '-I', CHECK, '--root', root], capture_output=True, text=True)
    return r.returncode, r.stdout


def main():
    os.makedirs(OUT, exist_ok=True)
    rc, out = run(ROOT)
    hdr = '# command: python3 -I sim/lab/od006_od011_repairs-t1231-09b038/check_lf_manifest.py (committed tree)\n'
    open(os.path.join(OUT, 'lf_check.log'), 'w', encoding='utf-8').write(hdr + out + 'exit %d\n' % rc)
    lines = ['# OD-006 Part A controls; command: python3 -I sim/lab/od006_od011_repairs-t1231-09b038/run_lf_negative_controls.py',
             '# corrupted copies live in the scratch area (not evidence, not committed)',
             'PA0 committed tree: exit %d (%s) -> %s' % (rc, out.strip().splitlines()[-1], 'PASS as expected' if rc == 0 else 'UNEXPECTED')]
    ok = rc == 0
    for name, rel, fn, want in CONTROLS:
        d = make_copy(name.split()[0])
        if fn:
            edit(d, rel, fn)
        rc, out = run(d)
        fails = [l for l in out.splitlines() if l.startswith('FAIL:')]
        good = (rc == 0) if want == 0 else (rc != 0 and bool(fails))
        ok = ok and good
        lines.append('%s: exit %d, %d FAIL lines -> %s' % (name, rc, len(fails),
                     ('PASS as expected' if want == 0 else 'REJECTED (ok)') if good else 'UNEXPECTED'))
        for f in fails:
            lines.append('    ' + f[:200])
    lines.append('ALL PART A CONTROLS AS PREREGISTERED: %s' % ('yes' if ok else 'NO'))
    text = '\n'.join(lines) + '\n'
    open(os.path.join(OUT, 'lf_negative_controls.log'), 'w', encoding='utf-8').write(text)
    sys.stdout.write(text)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
