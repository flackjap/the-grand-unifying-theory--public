#!/usr/bin/env python3
"""Independent second tally (task t1226-724016, r2 PREREG §8; adapted from t1222-61f333). Shares no code with inventory.py.

Recomputes per-document and article-headline distinct-ID totals per partition and per-ID total
citation counts with a hand-written scanner and naive register reading, then compares them with
partition_totals.csv and cited_ids.csv. Exit 0 if identical, 1 otherwise.

Usage: tally_check.py [--root R] [--data D] [--log FILE]
"""
import argparse
import csv
import os
import sys

FAMILIES = sorted(['B1', 'B2', 'B4K', 'B4S', 'B6', 'B6C', 'B6D', 'C1A', 'C1N', 'E2S', 'J1R'],
                  key=len, reverse=True)
FILES = {
    'TR': 'publication/2026-12/TECHNICAL_REPORT.md',
    'ART': 'publication/2026-12/POPULAR_SCIENCE_ARTICLE.md',
    'S1': 'research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md',
    'S2': 'research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md',
    'S9': 'research/track-d/D2-section9-t1218-fb2b1d/SECTION9_DRAFT.md',
}


def wordch(c):
    return c.isalnum() or c == '_'


def digits_at(s, i):
    j = i
    while j < len(s) and s[j].isdigit():
        j += 1
    return s[i:j], j


def scan(line):
    """Hand-written scanner: list of IDs (ranges expanded)."""
    out, i = [], 0
    while i < len(line):
        if i > 0 and wordch(line[i - 1]):
            i += 1
            continue
        fam = None
        for f in FAMILIES:
            if line.startswith(f + '-', i):
                fam = f
                break
        if fam is None:
            i += 1
            continue
        num, j = digits_at(line, i + len(fam) + 1)
        if not num or (j < len(line) and wordch(line[j])):
            i += 1
            continue
        # look for a range continuation
        k = j
        while k < len(line) and line[k] == ' ':
            k += 1
        sep = None
        for s in ('…', '...', '–'):
            if line.startswith(s, k):
                sep = s
                break
        end = None
        if sep:
            k2 = k + len(sep)
            while k2 < len(line) and line[k2] == ' ':
                k2 += 1
            if line.startswith(fam + '-', k2):
                k2 += len(fam) + 1
            num2, k3 = digits_at(line, k2)
            if num2 and not (k3 < len(line) and wordch(line[k3])):
                end, j = num2, k3
        if end is None:
            out.append(fam + '-' + num)
        else:
            for v in range(int(num), int(end) + 1):
                out.append(fam + '-' + str(v).zfill(len(num)))
        i = j
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', default='.')
    ap.add_argument('--data', default='data/lab/release_inventory_r2-t1226-724016')
    ap.add_argument('--baseline', default='data/lab/release_inventory-t1222-61f333/cited_ids.csv')
    ap.add_argument('--log', default=None)
    a = ap.parse_args()
    msgs = []

    status = {}
    in_table = False
    for line in open(os.path.join(a.root, 'publication/2026-12/CLAIMS_REGISTER.md'), encoding='utf-8'):
        if line.startswith('| ID | Claim |'):
            in_table = True
            continue
        if in_table:
            if not line.startswith('|'):
                in_table = False
                continue
            # row is '| c1 | ... | c7 |': split gives ['', c1, ..., c7, ''], so Status (c6) is parts[-3]
            parts = line.rstrip('\n').split('|')
            eid = parts[1].strip()
            if eid.startswith('---') or not eid:
                continue
            status[eid] = ' '.join(parts[-3].split())

    def part(e):
        s = status.get(e)
        if s is None:
            return 'NOT-IN-REGISTER'
        if s == 'RETRACTED' or s.endswith('CONTESTED'):
            return 'CONTESTED-OR-RETRACTED'
        if s == 'REVIEWED-CROSS-PROVIDER':
            return 'CROSS-PROVIDER'
        if s == 'REVIEWED-SAME-PROVIDER':
            return 'SAME-PROVIDER-ONLY'
        if s == 'UNREVIEWED':
            return 'UNREVIEWED'
        return 'UNKNOWN:' + s

    per_doc, total = {}, {}
    headline = set()
    for doc, rel in FILES.items():
        lines = open(os.path.join(a.root, rel), encoding='utf-8').read().split('\n')
        zone = [False] * len(lines)
        if doc == 'ART':
            seen_h2, marked, concl = False, False, False
            for n, l in enumerate(lines):
                s = l.strip()
                if l.startswith('## '):
                    seen_h2 = True
                    concl = (s == '## Conclusions')
                elif l.startswith('# ') and seen_h2:
                    concl = False
                if s == '<!-- HEADLINE-BEGIN -->':
                    marked = True
                zone[n] = (not seen_h2) or concl or marked
                if s == '<!-- HEADLINE-END -->':
                    marked = False
        ids = set()
        for n, l in enumerate(lines):
            for e in scan(l):
                ids.add(e)
                total[e] = total.get(e, 0) + 1
                if zone[n]:
                    headline.add(e)
        per_doc[doc] = ids
    per_doc['ALL'] = set(total)
    per_doc['ART_HEADLINE'] = headline

    mine = {}
    for sc, ids in per_doc.items():
        for e in ids:
            mine[(sc, part(e))] = mine.get((sc, part(e)), 0) + 1
        mine[(sc, 'TOTAL')] = len(ids)

    theirs = {}
    for r in csv.DictReader(open(os.path.join(a.data, 'partition_totals.csv'), encoding='utf-8')):
        if r['scope'] in per_doc and ':' not in r['partition']:
            theirs[(r['scope'], r['partition'])] = int(r['distinct_ids'])
    bad = 0
    for k in sorted(set(mine) | set(theirs)):
        mv, tv = mine.get(k, 0), theirs.get(k, 0)
        flag = 'OK' if mv == tv else 'DIFF'
        bad += mv != tv
        msgs.append('%-13s %-24s tally=%4d inventory=%4d %s' % (k[0], k[1], mv, tv, flag))
    cid = {r['id']: int(r['total']) for r in
           csv.DictReader(open(os.path.join(a.data, 'cited_ids.csv'), encoding='utf-8'))}
    id_diff = sorted(e for e in set(cid) | set(total) if cid.get(e) != total.get(e))
    for e in id_diff:
        msgs.append('per-ID total DIFF %s tally=%s inventory=%s' % (e, total.get(e), cid.get(e)))
    msgs.append('register rows (naive read): %d' % len(status))
    msgs.append('per-ID totals compared: %d IDs, %d differ' % (len(set(cid) | set(total)), len(id_diff)))
    msgs.append('partition cells compared: %d, %d differ' % (len(set(mine) | set(theirs)), bad))
    # A7 (r2 PREREG section 8): own recomputation of presence/partition changes vs the 12-22 baseline.
    # Naive comma split: id and partition are fields 1 and 4 of every row and never contain commas.
    base_part = {}
    for k, line in enumerate(open(a.baseline, encoding='utf-8').read().split('\n')):
        if k == 0 or not line:
            continue
        f = line.split(',')
        base_part[f[0]] = f[3]
    my_presence = set(base_part) ^ set(total)
    my_partition = {e for e in set(base_part) & set(total) if base_part[e] != part(e)}
    their_presence, their_partition = set(), set()
    for k, line in enumerate(open(os.path.join(a.data, 'delta_vs_1222.csv'), encoding='utf-8').read().split('\n')):
        if k == 0 or not line:
            continue
        f = line.split(',')
        words = f[1].split(' ')
        if 'PRESENCE' in words:
            their_presence.add(f[0])
        if 'PARTITION' in words:
            their_partition.add(f[0])
    dd = 0
    for nm, mine_s, th in (('presence', my_presence, their_presence), ('partition', my_partition, their_partition)):
        diff = sorted(mine_s ^ th)
        dd += len(diff)
        msgs.append('delta %s changes: tally=%d inventory=%d, %d differ%s' % (
            nm, len(mine_s), len(th), len(diff), (': ' + ' '.join(diff)) if diff else ''))
    msgs.append('baseline ids (naive read): %d' % len(base_part))
    ok = bad == 0 and not id_diff and dd == 0
    msgs.append('TALLY CHECK: %s' % ('AGREE' if ok else 'DISAGREE'))
    text = '\n'.join(msgs) + '\n'
    if a.log:
        with open(a.log, 'w', encoding='utf-8') as fh:
            fh.write(text)
    sys.stdout.write(text if not ok else msgs[-1] + '\n')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
