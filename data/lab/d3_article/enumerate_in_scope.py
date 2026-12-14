#!/usr/bin/env python3
"""D3 r2 in-scope sentence enumeration (pre-registered selection rule, D3_R2_REPORT.md §1).

Splits every body line of the article with the checker's own sentence splitter
(imported read-only from sim/lab/d3_article/check_article.py) and prints
  R1  every sentence whose tags cite a B6C-, B6D-, B4K- or B4S- entry;
  R2  every other sentence whose tag-stripped text matches the keyword screen
      for two-body bounds, exterior/boundary conditions or the finite-matrix count.
R2 hits are candidates; the report's audit table records which of them describe
those topics (in scope) and which only share a keyword (out of scope, with reason).
Usage: python3 -I data/lab/d3_article/enumerate_in_scope.py [ARTICLE]
"""
import hashlib
import importlib.util
import os
import re
import sys

sys.dont_write_bytecode = True  # do not leave __pycache__ next to the checker
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
spec = importlib.util.spec_from_file_location('check_article', os.path.join(ROOT, 'sim', 'lab', 'd3_article', 'check_article.py'))
ca = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ca)

art = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'publication', '2026-12', 'POPULAR_SCIENCE_ARTICLE.md')
data = open(art, 'rb').read()
print('article sha256', hashlib.sha256(data).hexdigest())

TAG = re.compile(r'\[(reg|reg-unrev|withdrawn):\s*([^\]]*)\]')
FAMILY = re.compile(r'\b(B6C|B6D|B4K|B4S)-\d+\b')
KEYWORDS = re.compile(r'two-body|two lumps|two-centre|origin-centred|\bbounds?\b|exterior|boundary|'
                      r'finite[- ]matrix|finite matri|\bcount|Newton|\bforce\b|\bbox', re.I)
r1 = r2 = 0
for ln, line in enumerate(data.decode('utf-8').split('\n'), 1):
    s = line.strip()
    if not s or s.startswith('<!--') or s.startswith('*Editorial:*') or s.startswith('#'):
        continue
    for sent in ca.split_sentences(s):
        ids = sorted({m.group(0) for t in TAG.finditer(sent) for m in FAMILY.finditer(t.group(2))})
        text = re.sub(r'\[[^\]]*\]', '', re.sub(r'<!--.*?-->', '', sent)).strip()
        if ids:
            r1 += 1
            print('R1 L%d [%s] %s' % (ln, ', '.join(ids), text[:160]))
        elif KEYWORDS.search(text):
            r2 += 1
            print('R2 L%d [-] %s' % (ln, text[:160]))
print('R1 sentences: %d; R2 keyword candidates: %d' % (r1, r2))
