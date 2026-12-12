#!/usr/bin/env python3
"""D1 r5: snapshot the Claim, Kind, Scope and Source cells of every register row.

Run once on the r4 register, before any r5 edit, to produce r4_rows_sha256.json:
  python3 -IB sim/lab/d1_register/make_r4_rows_sha256.py publication/2026-12/CLAIMS_REGISTER.md
Check R14 of check_register.py compares the current register with this snapshot.
"""
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def split_row(line):
    # same splitting as check_register.split_row: '|' outside backticks and $...$ math
    cells, cur, code, math = [], '', False, False
    body = line.strip()
    if body.startswith('|'):
        body = body[1:]
    if body.endswith('|'):
        body = body[:-1]
    i = 0
    while i < len(body):
        ch = body[i]
        if ch == '\\' and i + 1 < len(body) and body[i + 1] == '|':
            cur += ch + body[i + 1]
            i += 2
            continue
        if ch == '`' and not math:
            code = not code
        elif ch == '$' and not code:
            math = not math
        if ch == '|' and not code and not math:
            cells.append(cur)
            cur = ''
        else:
            cur += ch
        i += 1
    cells.append(cur)
    return cells


def row_hashes(text, splitter):
    out = {}
    for line in text.split('\n'):
        if not line.startswith('| '):
            continue
        cells = splitter(line)
        if len(cells) != 7:
            continue
        eid = cells[0].strip().strip('*')
        if not re.match(r'^[A-Z0-9]+(-[A-Za-z0-9]+)+$', eid):
            continue
        out[eid] = hashlib.sha256('\x1f'.join(cells[1:5]).encode('utf-8')).hexdigest()
    return out


if __name__ == '__main__':
    sys.dont_write_bytecode = True
    sys.path.insert(0, HERE)
    import check_register as c   # use the checker's own row splitter
    text = open(sys.argv[1], encoding='utf-8').read()
    rows = row_hashes(text, c.split_row)
    with open(os.path.join(HERE, 'r4_rows_sha256.json'), 'w', encoding='utf-8') as fh:
        json.dump({'_doc': 'D1 r5: SHA-256 of the Claim, Kind, Scope and Source cells (joined by U+001F) of every '
                           'register row as of r4, taken before any r5 edit. Check R14 requires each to be unchanged.',
                   'rows': rows}, fh, indent=0, sort_keys=True)
        fh.write('\n')
    print(len(rows))
