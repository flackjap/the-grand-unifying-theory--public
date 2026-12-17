#!/usr/bin/env python3
"""D1 r10: snapshot the status cell of every register row of the unedited r9 register.

Run once, before any r10 edit of CLAIMS_REGISTER.md:
  python3 -I sim/lab/d1_register/make_r9_status_baseline.py
Writes sim/lab/d1_register/r9_status_baseline.json (used by check R29 in check_register.py).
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
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r9_status_baseline.json')


def main():
    raw = open(REG, 'rb').read()
    text = raw.decode('utf-8')
    status = {}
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
    json.dump({'_doc': 'D1 r10: status of every row of the unedited r9 register (R29 baseline).',
               'register_sha256': hashlib.sha256(raw).hexdigest(),
               'status': status}, open(OUT, 'w', encoding='utf-8'), indent=1, ensure_ascii=False, sort_keys=True)
    print('wrote %s (%d rows)' % (OUT, len(status)))


if __name__ == '__main__':
    main()
