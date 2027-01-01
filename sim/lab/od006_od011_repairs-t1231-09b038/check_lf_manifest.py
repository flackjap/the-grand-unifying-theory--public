#!/usr/bin/env python3
"""OD-006 option A check (task t1231-09b038; PREREG.md checks 1-6).

Verifies, under --root (default: repository root):
 1. the original manifest data/lab/b6d/stage2b/SHA256SUMS.txt has the SHA-256 in the LF header;
 2. the LF manifest lists exactly the original's paths, in the same order;
 3. each of the listed files contains zero CR bytes;
 4. each file's SHA-256 equals its LF-manifest hash;
 5. each file's LF->CRLF-transformed SHA-256 equals its original-manifest hash;
 6. re-deriving the LF manifest body from the files reproduces the committed body.
Exit 0 only if all checks hold. Read-only.
Run: python3 -I sim/lab/od006_od011_repairs-t1231-09b038/check_lf_manifest.py [--root R] [--lf PATH]
"""
import argparse
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
MAN_REL = 'data/lab/b6d/stage2b/SHA256SUMS.txt'
LF_REL = 'data/lab/b6d/stage2b_lf_manifest-t1231-09b038/SHA256SUMS_LF.txt'
HDR_KEY = '# source manifest sha256: '


def sha(b):
    return hashlib.sha256(b).hexdigest()


def resolve(root, path):
    if '/' in path:
        return os.path.join(root, path)
    return os.path.join(root, os.path.dirname(MAN_REL), path)


def entries(text):
    out = []
    for ln in text.splitlines():
        if not ln.strip() or ln.startswith('#'):
            continue
        if '  ' not in ln:
            out.append(('MALFORMED', ln))
            continue
        h, p = ln.split('  ', 1)
        out.append((h.strip().lower(), p))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', default=ROOT)
    ap.add_argument('--lf', default=None, help='LF manifest path (default: <root>/%s)' % LF_REL)
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    lfp = a.lf or os.path.join(root, LF_REL)
    fails = []
    man_b = open(os.path.join(root, MAN_REL), 'rb').read()
    lf_b = open(lfp, 'rb').read()
    if b'\r' in lf_b:
        fails.append('LF manifest itself contains CR bytes')
    lf_t = lf_b.decode('utf-8')
    hdr = [l for l in lf_t.splitlines() if l.startswith(HDR_KEY)]
    if len(hdr) != 1:
        fails.append('check 1: LF header must carry exactly one source-manifest hash line')
    elif hdr[0][len(HDR_KEY):].strip() != sha(man_b):
        fails.append('check 1: original manifest sha256 %s != LF header %s' % (sha(man_b), hdr[0][len(HDR_KEY):].strip()))
    orig = entries(man_b.decode('utf-8'))
    lfe = entries(lf_t)
    if [p for _, p in orig] != [p for _, p in lfe]:
        fails.append('check 2: LF manifest paths differ from the original (order or content)')
    lfmap = dict((p, h) for h, p in lfe)
    body = []
    for oh, p in orig:
        fp = resolve(root, p)
        try:
            b = open(fp, 'rb').read()
        except OSError as e:
            fails.append('%s: unreadable (%s)' % (p, e))
            continue
        cr = b.count(b'\r')
        if cr:
            fails.append('check 3: %s contains %d CR bytes' % (p, cr))
        if sha(b) != lfmap.get(p):
            fails.append('check 4: %s sha256 %s != LF manifest %s' % (p, sha(b), lfmap.get(p)))
        if sha(b) != oh and sha(b.replace(b'\n', b'\r\n')) != oh:
            fails.append('check 5: %s: neither raw nor LF->CRLF sha256 reproduces original manifest %s' % (p, oh))
        body.append('%s  %s' % (sha(b), p))
    committed_body = [l for l in lf_t.splitlines() if l.strip() and not l.startswith('#')]
    if body != committed_body:
        fails.append('check 6: re-derived LF manifest body differs from the committed body')
    for f in fails:
        print('FAIL: ' + f)
    print('entries checked: %d; original manifest sha256: %s; LF manifest sha256: %s' % (len(orig), sha(man_b), sha(lf_b)))
    print('RESULT: %s (%d failures)' % ('PASS' if not fails else 'FAIL', len(fails)))
    return 0 if not fails else 1


if __name__ == '__main__':
    sys.exit(main())
