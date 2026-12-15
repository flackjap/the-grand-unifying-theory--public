#!/usr/bin/env python3
"""D1 r8: snapshot the r7 register before any r8 edit.

Run once on the unedited r7 register (done 2026-12-15, register SHA-256 8e2651bb...; 283 rows):
  python3 -IB sim/lab/d1_register/make_r7_rows_sha256.py publication/2026-12/CLAIMS_REGISTER.md
Writes r7_rows_sha256.json (Claim, Kind, Scope and Source cells of every row; check R23) and
r7_status_baseline.json (the Status cell of every row; check R24). Row hashing is
make_r4_rows_sha256.row_hashes (unchanged), with the checker's own splitter.
"""
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

if __name__ == '__main__':
    sys.dont_write_bytecode = True
    sys.path.insert(0, HERE)
    import check_register as c
    import make_r4_rows_sha256 as m4
    raw = open(sys.argv[1], 'rb').read()
    text = raw.decode('utf-8')
    rows = m4.row_hashes(text, c.split_row)
    status = {}
    for line in text.split('\n'):
        if line.startswith('| '):
            cells = c.split_row(line)
            eid = cells[0].strip().strip('*') if len(cells) == 7 else ''
            if re.match(r'^[A-Z0-9]+(-[A-Za-z0-9]+)+$', eid):
                status[eid] = cells[5].strip()
    sha = hashlib.sha256(raw).hexdigest()
    with open(os.path.join(HERE, 'r7_rows_sha256.json'), 'w', encoding='utf-8') as fh:
        json.dump({'_doc': 'D1 r8: SHA-256 of the Claim, Kind, Scope and Source cells (joined by U+001F) of every '
                           'register row as of r7, taken from the unedited r7 register before any r8 edit. '
                           'Check R23 requires each to be unchanged.',
                   'register_sha256_at_snapshot': sha, 'rows': rows}, fh, indent=0, sort_keys=True)
        fh.write('\n')
    with open(os.path.join(HERE, 'r7_status_baseline.json'), 'w', encoding='utf-8') as fh:
        json.dump({'_doc': 'D1 r8: Status cell of every register row as of r7, taken from the unedited r7 register '
                           'before any r8 edit. Check R24 requires every status to be unchanged in r8 '
                           '(no promotion: OD-006 and OD-010 are open).',
                   'register_sha256_at_snapshot': sha, 'status': status}, fh, indent=0, sort_keys=True)
        fh.write('\n')
    print(len(rows), len(status), sha)
