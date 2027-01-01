#!/usr/bin/env python3
"""OD-006 option A, Part A classification (task t1231-09b038; PREREG.md in
research/track-d/od006-od011-repairs-t1231-09b038/).

For each entry of data/lab/b6d/stage2b/SHA256SUMS.txt record the committed
SHA-256, the manifest SHA-256, CR/LF byte counts and the SHA-256 after the
LF->CRLF transform, and classify RAW-MATCH / LINE-ENDING-ONLY / OTHER-DISCREPANCY.
Stop rule: the LF manifest is written only if no entry is OTHER-DISCREPANCY.

Read-only on every input. Writes only
  data/lab/b6d/stage2b_lf_manifest-t1231-09b038/classification.csv
  data/lab/b6d/stage2b_lf_manifest-t1231-09b038/SHA256SUMS_LF.txt  (only if stop rule not hit)
Run: python3 -I sim/lab/od006_od011_repairs-t1231-09b038/classify_stage2b.py
"""
import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
MAN_REL = 'data/lab/b6d/stage2b/SHA256SUMS.txt'
OUTDIR_REL = 'data/lab/b6d/stage2b_lf_manifest-t1231-09b038'
DATE = '2026-12-31'
RULE = ('committed bytes contain no CR (0x0D); SHA-256 of bytes.replace(LF, CRLF) '
        'equals the original manifest hash; listed hash = SHA-256 of the committed LF bytes')


def sha(b):
    return hashlib.sha256(b).hexdigest()


def resolve(root, path):
    """PREREG path rule: no '/' -> relative to the manifest directory; else repo-relative."""
    if '/' in path:
        return os.path.join(root, path)
    return os.path.join(root, os.path.dirname(MAN_REL), path)


def parse_manifest(text):
    out = []
    for ln in text.splitlines():
        if not ln.strip() or ln.startswith('#'):
            continue
        h, p = ln.split('  ', 1)
        out.append((h.strip().lower(), p))
    return out


def classify(root=ROOT):
    man_bytes = open(os.path.join(root, MAN_REL), 'rb').read()
    entries = parse_manifest(man_bytes.decode('utf-8'))
    rows = []
    for mh, p in entries:
        fp = resolve(root, p)
        try:
            b = open(fp, 'rb').read()
        except OSError as e:
            rows.append(dict(path=p, resolved=os.path.relpath(fp, root), committed_sha256='MISSING',
                             manifest_sha256=mh, cr_bytes='', lf_bytes='', crlf_sha256='',
                             klass='OTHER-DISCREPANCY', note='unreadable: %s' % e))
            continue
        ch = sha(b)
        cr = b.count(b'\r')
        lf = b.count(b'\n')
        crlf = sha(b.replace(b'\n', b'\r\n'))
        if ch == mh:
            k = 'RAW-MATCH'
        elif cr == 0 and crlf == mh:
            k = 'LINE-ENDING-ONLY'
        else:
            k = 'OTHER-DISCREPANCY'
        rows.append(dict(path=p, resolved=os.path.relpath(fp, root), committed_sha256=ch,
                         manifest_sha256=mh, cr_bytes=cr, lf_bytes=lf, crlf_sha256=crlf,
                         klass=k, note=''))
    return man_bytes, entries, rows


def lf_manifest_text(man_bytes, rows):
    hdr = ['# SHA256SUMS_LF.txt -- additive LF-normalized manifest (OD-006 option A), dated %s' % DATE,
           '# task: t1231-09b038; generator: sim/lab/od006_od011_repairs-t1231-09b038/classify_stage2b.py',
           '# source manifest: %s (left untouched)' % MAN_REL,
           '# source manifest sha256: %s' % sha(man_bytes),
           '# normalization rule: %s' % RULE,
           '# path rule: entry without "/" is relative to data/lab/b6d/stage2b/; otherwise repository-relative',
           '# scope: file-integrity provenance only; no statement about solver correctness or convergence']
    body = ['%s  %s' % (r['committed_sha256'], r['path']) for r in rows]
    return '\n'.join(hdr + body) + '\n'


def main():
    man_bytes, entries, rows = classify()
    outdir = os.path.join(ROOT, OUTDIR_REL)
    os.makedirs(outdir, exist_ok=True)
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator='\n')
    cols = ['path', 'resolved', 'committed_sha256', 'manifest_sha256', 'cr_bytes', 'lf_bytes',
            'crlf_sha256', 'klass', 'note']
    w.writerow(cols)
    for r in rows:
        w.writerow([r[c] for c in cols])
    open(os.path.join(outdir, 'classification.csv'), 'w', encoding='utf-8', newline='').write(buf.getvalue())
    counts = {}
    for r in rows:
        counts[r['klass']] = counts.get(r['klass'], 0) + 1
        print('%-18s %s' % (r['klass'], r['path']))
    print('entries: %d; source manifest sha256: %s' % (len(rows), sha(man_bytes)))
    print('class counts: %s' % ', '.join('%s=%d' % kv for kv in sorted(counts.items())))
    if counts.get('OTHER-DISCREPANCY'):
        print('STOP RULE HIT: OTHER-DISCREPANCY present; no LF manifest written')
        return 2
    open(os.path.join(outdir, 'SHA256SUMS_LF.txt'), 'w', encoding='utf-8', newline='').write(
        lf_manifest_text(man_bytes, rows))
    print('LF manifest written: %s/SHA256SUMS_LF.txt' % OUTDIR_REL)
    return 0


if __name__ == '__main__':
    sys.exit(main())
