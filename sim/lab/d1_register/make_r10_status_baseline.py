#!/usr/bin/env python3
"""D1 r11: snapshot the status cell of every register row of the unedited r10 register.

Run once, before any r11 edit of CLAIMS_REGISTER.md:
  python3 -I sim/lab/d1_register/make_r10_status_baseline.py
Writes sim/lab/d1_register/r10_status_baseline.json (used by check R32 in check_register.py).
"""
import hashlib
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_register import split_row  # same row splitter as the checker (R24, R29)

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
REG = os.path.join(ROOT, 'publication', '2026-12', 'CLAIMS_REGISTER.md')
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r10_status_baseline.json')


def main():
    raw = open(REG, 'rb').read()
    text = raw.decode('utf-8')
    status = {}
    cellsha = {}
    for line in text.split('\n'):
        if not line.startswith('| '):
            continue
        cells = split_row(line)
        if len(cells) != 7:
            continue
        eid = cells[0].strip().strip('*')
        if re.match(r'^[A-Z0-9]+(-[A-Za-z0-9]+)+$', eid):
            if eid in status:
                raise SystemExit('duplicate row %s' % eid)
            status[eid] = cells[5].strip()
            # r11: SHA-256 of the Claim, Kind, Scope and Source cells (R32 binds them for every row)
            cellsha[eid] = hashlib.sha256('\x1f'.join(c.strip() for c in cells[1:5]).encode('utf-8')).hexdigest()
    json.dump({'_doc': 'D1 r11: status and Claim/Kind/Scope/Source cell hash of every row of the unedited r10 '
                       'register (R32 baseline).',
               'register_sha256': hashlib.sha256(raw).hexdigest(),
               'status': status, 'cells_sha256': cellsha}, open(OUT, 'w', encoding='utf-8'), indent=1, ensure_ascii=False, sort_keys=True)
    print('wrote %s (%d rows)' % (OUT, len(status)))


if __name__ == '__main__':
    main()
