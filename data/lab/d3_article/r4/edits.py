#!/usr/bin/env python3
"""D3 r4 edits (task t1223-66c8d0; author: Claude, research-author role).

Applies exactly the three sentence rewordings (S003, S176, S222) and the
editorial-banner update to publication/2026-12/POPULAR_SCIENCE_ARTICLE.md.
Refuses to run unless the article is at the audit-pinned hash; each old
string must occur exactly once. Run once, from the repository root:
  python3 -I data/lab/d3_article/r4/edits.py
"""
import hashlib
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
ART = os.path.join(ROOT, 'publication', '2026-12', 'POPULAR_SCIENCE_ARTICLE.md')
PRE = 'e16d654b87a6990fbffe4775be5929512b41422ca10a8d928074afaa886a5172'
EDITS = [
    ('S003',
     "computations and derivations support on that question so far, and where they stop",
     "computations and derivations show in candidate models so far, and where they stop"),
    ('S176',
     "The continuum structure of that mode is now an open question instead [reg: B4S-24].",
     "That mode's unconditional continuum structure is now an open question instead [reg: B4S-24]."),
    ('S222',
     "Its continuum counterpart remains an open question [reg: B4K-17].",
     "Its unconditional continuum counterpart remains an open question [reg: B4K-17]."),
    ('banner',
     "*Editorial:* PROVISIONAL DRAFT (task D3 r2, 2026-12-14, a correction of the D3 r1 draft "
     "of 2026-12-11 to the current register; author: Claude, research-author role).",
     "*Editorial:* PROVISIONAL DRAFT (task D3 r4, 2026-12-23, a correction-only closure of the three "
     "AMBIGUOUS findings of audit t1223-e46c1c; earlier revisions D3 r3, 2026-12-17, and D3 r2, "
     "2026-12-14, the latter a correction of the D3 r1 draft of 2026-12-11 to the then-current register; "
     "author: Claude, research-author role)."),
]


def main():
    raw = open(ART, 'rb').read()
    if hashlib.sha256(raw).hexdigest() != PRE:
        sys.exit('article hash differs from the audit-pinned value; stopping')
    t = raw.decode('utf-8')
    for name, old, new in EDITS:
        n = t.count(old)
        if n != 1:
            sys.exit('%s: old string occurs %d times' % (name, n))
        t = t.replace(old, new, 1)
    with open(ART, 'w', encoding='utf-8', newline='') as fh:
        fh.write(t)
    print('applied %d edits; post sha256 %s' % (len(EDITS), hashlib.sha256(t.encode('utf-8')).hexdigest()))


if __name__ == '__main__':
    main()
