#!/usr/bin/env python3
"""D1 r25 (task t1227-9152cc): apply the C2 r3 register proposals PC-02a, 02b, 03a, 06 and the article proposal
PC-04c verbatim from research/track-c/C2-reference-verification/r3-t1227-31ebee/PROPOSED_CORRECTIONS.md
(PREREG.md P3). PC-01a, 04a, 05a, 08 are deferred (see DEFERRED); --ids applies any set to a scratch copy.

Each 'old' string must occur exactly once (str.count, i.e. occurrences, not lines) in its file, both in the
untouched file and immediately before its own application; otherwise nothing is written and the script exits 1.
The old/new strings are not retyped here: they are parsed from PROPOSED_CORRECTIONS.md (the double-backtick
spans after '- old:' / '- new:' under each proposal ID), so the applied text is the C2 r3 text by construction.

Usage (repository root, or a scratch copy):
  python3 -I sim/lab/d1_r25-t1227-9152cc/apply_corrections.py --root ROOT [--dry-run] [--table OUT.csv]
"""
import argparse, csv, hashlib, os, re, sys

PROPOSALS = 'research/track-c/C2-reference-verification/r3-t1227-31ebee/PROPOSED_CORRECTIONS.md'
REG = 'publication/2026-12/CLAIMS_REGISTER.md'
ART = 'publication/2026-12/POPULAR_SCIENCE_ARTICLE.md'
# PREREG.md P3: applied set. The register Claim-cell proposals are deferred: applying them makes the committed
# register checker fail (R14/R17/R19/R23 row snapshots and the R32 r10 baseline; also R1 for PC-05a's '2.2').
APPLY = [('PC-02a', REG), ('PC-02b', REG), ('PC-03a', REG), ('PC-06', REG), ('PC-04c', ART)]
DEFERRED = [('PC-01a', REG), ('PC-04a', REG), ('PC-05a', REG), ('PC-08', REG)]


def parse(path):
    """Return {id: (old, new)} for every '- **PC-xx**' item with '- old:' and '- new:' double-backtick spans."""
    text = open(path, encoding='utf-8').read()
    out = {}
    blocks = re.split(r'\n- \*\*(PC-\d+[a-z]?)\*\*', text)
    for i in range(1, len(blocks), 2):
        pid, body = blocks[i], blocks[i + 1]
        mo = re.search(r'\n  - old: ``(.*?)``(?=\n|$)', body)
        mn = re.search(r'\n  - new: ``(.*?)``(?=\n|$)', body)
        if mo and mn:
            out[pid] = (mo.group(1), mn.group(1))
    return out


def line_of(text, s):
    return text[:text.index(s)].count('\n') + 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', required=True)
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--table')
    ap.add_argument('--ids', help='comma-separated proposal IDs to apply instead of the P3 set (scratch copies only)')
    a = ap.parse_args()
    plan = APPLY
    if a.ids:
        known = dict(APPLY + DEFERRED)
        plan = [(i, known[i]) for i in a.ids.split(',')]
    props = parse(os.path.join(a.root, PROPOSALS))
    texts = {f: open(os.path.join(a.root, f), encoding='utf-8').read() for f in (REG, ART)}
    orig = dict(texts)
    rows, bad = [], []
    for pid, f in plan:
        if pid not in props:
            bad.append('%s not found in proposals file' % pid)
            continue
        old, new = props[pid]
        c0 = orig[f].count(old)
        c1 = texts[f].count(old)
        ln = line_of(texts[f], old) if c1 == 1 else ''
        rows.append({'id': pid, 'file': f, 'line': ln, 'count_in_untouched_file': c0,
                     'count_before_own_application': c1, 'old': old, 'new': new})
        if c0 != 1 or c1 != 1:
            bad.append('%s: old string occurs %d times (untouched) / %d times (before application)' % (pid, c0, c1))
            continue
        texts[f] = texts[f].replace(old, new, 1)
        if texts[f].count(new) < 1:
            bad.append('%s: new string absent after application' % pid)
    for r in rows:
        print('%-7s %-45s line %-5s count %d/%d' % (r['id'], r['file'], r['line'], r['count_in_untouched_file'],
                                                    r['count_before_own_application']))
    if a.table:
        with open(a.table, 'w', newline='', encoding='utf-8') as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0]) + ['status'], lineterminator='\n')
            w.writeheader()
            for r in rows:
                w.writerow(dict(r, status='APPLIED' if not bad else 'NOT-APPLIED'))
    if bad:
        for b in bad:
            print('ERROR: ' + b)
        print('RESULT: NOT APPLIED')
        sys.exit(1)
    for f in (REG, ART):
        print('%s sha256 before %s after %s' % (f, hashlib.sha256(orig[f].encode()).hexdigest(),
                                                hashlib.sha256(texts[f].encode()).hexdigest()))
        if not a.dry_run:
            with open(os.path.join(a.root, f), 'w', encoding='utf-8') as fh:
                fh.write(texts[f])
    print('RESULT: %d proposals %s' % (len(rows), 'checked (dry run)' if a.dry_run else 'applied'))


if __name__ == '__main__':
    main()
