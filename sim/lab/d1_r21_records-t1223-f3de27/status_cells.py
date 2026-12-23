#!/usr/bin/env python3
"""D1 r21 (task t1223-f3de27): before/after comparison of the Kind, Status, Reviews and Scope cells (and Claim,
Source) of every 7-cell register row with an entry ID (PREREG.md S5). Uses the checker's own row splitter.
Usage (repository root): python3 -I sim/lab/d1_r21_records-t1223-f3de27/status_cells.py BEFORE.md AFTER.md OUT.csv
Exit 0 iff the row sets are identical and no compared cell differs.
"""
import csv, hashlib, importlib.util, os, re, sys
sys.dont_write_bytecode = True   # no __pycache__ beside the checker

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
spec = importlib.util.spec_from_file_location('cr', os.path.join(ROOT, 'sim/lab/d1_register/check_register.py'))
cr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cr)
COLS = ['Claim', 'Kind', 'Scope', 'Source', 'Status', 'Reviews']


def rows(path):
    out = {}
    for line in open(path, encoding='utf-8').read().split('\n'):
        if not line.startswith('| '):
            continue
        c = cr.split_row(line)
        if len(c) != 7:
            continue
        eid = c[0].strip().strip('*')
        if re.match(r'^[A-Z0-9]+(-[A-Za-z0-9]+)+$', eid):
            out.setdefault(eid, []).append([x.strip() for x in c[1:]])
    return out


b, a = rows(sys.argv[1]), rows(sys.argv[2])
diff = 0
with open(sys.argv[3], 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh, lineterminator='\n')
    w.writerow(['entry_id', 'status_before', 'status_after', 'kind_before', 'kind_after',
                'scope_sha256_equal', 'reviews_sha256_equal', 'claim_source_sha256_equal', 'all_equal'])
    for eid in sorted(set(b) | set(a)):
        rb, ra = b.get(eid, [[''] * 6]), a.get(eid, [[''] * 6])
        if len(rb) != 1 or len(ra) != 1:
            diff += 1
        x, y = rb[0], ra[0]
        h = lambda s: hashlib.sha256(s.encode('utf-8')).hexdigest()
        eq = x == y
        diff += 0 if eq else 1
        w.writerow([eid, x[4], y[4], x[1], y[1], h(x[2]) == h(y[2]), h(x[5]) == h(y[5]),
                    h(x[0] + x[3]) == h(y[0] + y[3]), eq])
print('status cells: %d rows before, %d after, %d rows differ in any compared cell' % (len(b), len(a), diff))
sys.exit(1 if diff or set(a) != set(b) else 0)
