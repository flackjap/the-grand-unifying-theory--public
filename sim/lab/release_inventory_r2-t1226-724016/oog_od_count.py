#!/usr/bin/env python3
"""Post-review amendment check (REPORT section 7, review finding F1), task t1226-724016.

This is NOT part of the sealed PREREG grammar, and inventory.py is unchanged.
It lists every [[R:<key>:...=N]] tag in the Section 9 draft whose key lies outside
the reused t1222 R_TAG grammar (status_total|meta|check). For the key
owner_decision_count it compares the value with three things: the live
owner-decisions.json status counts, the CSV the tag cites
(register_status_tally.csv), and the 12-22 open set recorded in the t1222 REPORT
heading. It is read-only and stdlib-only, and it writes one CSV.
"""
import argparse
import csv
import json
import os
import re
import sys

S9 = 'research/track-d/D2-section9-t1218-fb2b1d/SECTION9_DRAFT.md'
ODJ = 'docs/research/owner-decisions.json'
SRC = 'data/lab/d2_report/section9-t1218-fb2b1d/register_status_tally.csv'
T1222_REPORT = 'research/track-d/release-inventory-t1222-61f333/REPORT.md'
ANY_R = re.compile(r'\[\[R:([A-Za-z_]+):([^=\]]+)=(\d+)\]\]')
IN_GRAMMAR = {'status_total', 'meta', 'check'}
HEAD_1222 = re.compile(r'open decisions (OD-(\d{3})) \u2026 (OD-(\d{3}))')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', default='.')
    ap.add_argument('--out', default='data/lab/release_inventory_r2-t1226-724016/out_of_grammar_tags.csv')
    a = ap.parse_args()
    p = lambda r: os.path.join(a.root, r)

    odj = json.load(open(p(ODJ), encoding='utf-8'))
    live = {'open': sum(1 for v in odj.values() if v.get('status') == 'OPEN'),
            'resolved': sum(1 for v in odj.values() if v.get('status') == 'RESOLVED')}
    src = {}
    with open(p(SRC), encoding='utf-8', newline='') as f:
        for row in csv.reader(f):
            if len(row) == 3 and row[0] == 'owner_decision_count':
                src[row[1]] = int(row[2])
    m = HEAD_1222.search(open(p(T1222_REPORT), encoding='utf-8').read())
    if not m:
        print('oog: ERROR t1222 open-set heading not found', file=sys.stderr)
        return 2
    open_1222 = int(m.group(4)) - int(m.group(2)) + 1
    v1222 = {'open': open_1222, 'resolved': ''}

    rows = []
    for n, line in enumerate(open(p(S9), encoding='utf-8'), 1):
        for t in ANY_R.finditer(line):
            key, sub, val = t.group(1), t.group(2), int(t.group(3))
            if key in IN_GRAMMAR:
                continue
            if key == 'owner_decision_count':
                lv, sv, bv = live.get(sub, ''), src.get(sub, ''), v1222.get(sub, '')
                verdict = 'AGREES_LIVE' if lv == val else 'DIFFERS_FROM_LIVE'
            else:
                lv = sv = bv = ''
                verdict = 'NO_COMPARATOR'
            rows.append(['S9', S9, n, t.group(0), val, lv, sv, bv, verdict])
    os.makedirs(os.path.dirname(a.out) or '.', exist_ok=True)
    with open(a.out, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['doc', 'file', 'line', 'tag', 'tag_value', 'live_odj_value',
                    'cited_src_csv_value', 'value_1222_t1222_report', 'verdict'])
        w.writerows(rows)
    nd = sum(1 for r in rows if r[-1] != 'AGREES_LIVE')
    print(f'oog: {len(rows)} out-of-grammar R tags, {nd} not agreeing with live ODJ '
          f'(live open={live["open"]}, resolved={live["resolved"]}; 12-22 open={open_1222})')
    return 0


if __name__ == '__main__':
    sys.exit(main())
