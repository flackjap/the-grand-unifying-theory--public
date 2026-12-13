#!/usr/bin/env python3
"""D1 r6: snapshot the Claim, Kind, Scope and Source cells of every register row as of r5.

Run once on the unedited r5 register, before any r6 edit, to produce r5_rows_sha256.json:
  python3 -IB sim/lab/d1_register/make_r5_rows_sha256.py publication/2026-12/CLAIMS_REGISTER.md
Check R17 of check_register.py compares the current register with this snapshot.
The row hashing is make_r4_rows_sha256.row_hashes (unchanged), with the checker's own splitter.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

if __name__ == '__main__':
    sys.dont_write_bytecode = True
    sys.path.insert(0, HERE)
    import check_register as c          # the checker's own row splitter
    import make_r4_rows_sha256 as m4    # the unchanged row-hash definition (its __main__ block is not run)
    raw = open(sys.argv[1], 'rb').read()
    rows = m4.row_hashes(raw.decode('utf-8'), c.split_row)
    with open(os.path.join(HERE, 'r5_rows_sha256.json'), 'w', encoding='utf-8') as fh:
        json.dump({'_doc': 'D1 r6: SHA-256 of the Claim, Kind, Scope and Source cells (joined by U+001F) of every '
                           'register row as of r5, taken from the unedited r5 register before any r6 edit. '
                           'Check R17 requires each to be unchanged.',
                   'register_sha256_at_snapshot': hashlib.sha256(raw).hexdigest(),
                   'rows': rows}, fh, indent=0, sort_keys=True)
        fh.write('\n')
    print(len(rows), hashlib.sha256(raw).hexdigest())
