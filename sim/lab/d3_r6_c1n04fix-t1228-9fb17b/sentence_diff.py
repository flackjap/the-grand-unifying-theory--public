"""Sentence-level diff of the article, pre vs post, using check_article.split_sentences.

Usage: python3 -I -B sentence_diff.py PRE_ROOT POST_ROOT OUT
Imports the checker from PRE_ROOT (a scratch copy) with bytecode writing disabled.
"""
import re
import sys

sys.dont_write_bytecode = True
pre, post, out = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, pre + '/sim/lab/d3_article')
import check_article as CA  # noqa: E402

ART = '/publication/2026-12/POPULAR_SCIENCE_ARTICLE.md'
TAGRE = re.compile(r'\[(?:reg|reg-unrev|withdrawn)\s*:[^\]]*\]|\[UNREVIEWED[^\]]*\]')


def sents(root):
    with open(root + ART, encoding='utf-8') as fh:
        return CA.split_sentences(fh.read())


A, B = sents(pre), sents(post)
L = ['sentences pre=%d post=%d' % (len(A), len(B))]
changed = [i for i in range(max(len(A), len(B))) if i >= len(A) or i >= len(B) or A[i] != B[i]]
L.append('changed sentence indices (zero-based): %s' % changed)
for i in changed:
    L.append('--- [%d] PRE : %s' % (i, A[i] if i < len(A) else None))
    L.append('+++ [%d] POST: %s' % (i, B[i] if i < len(B) else None))
tags_a = [TAGRE.findall(s) for s in A]
tags_b = [TAGRE.findall(s) for s in B]
L.append('per-sentence tag lists identical: %s' % (tags_a == tags_b))
L.append('total tags pre=%d post=%d' % (sum(map(len, tags_a)), sum(map(len, tags_b))))
with open(pre + ART, encoding='utf-8') as fh:
    la = fh.read().split('\n')
with open(post + ART, encoding='utf-8') as fh:
    lb = fh.read().split('\n')
dl = [i + 1 for i in range(max(len(la), len(lb))) if i >= len(la) or i >= len(lb) or la[i] != lb[i]]
L.append('changed file lines (1-based): %s ; line counts pre=%d post=%d' % (dl, len(la), len(lb)))
tac = 'tachy'
L.append('post article mentions "%s": %s' % (tac, tac in open(post + ART, encoding='utf-8').read().lower()))
with open(out, 'w', encoding='utf-8') as fh:
    fh.write('\n'.join(L) + '\n')
print('\n'.join(L[:2] + L[-4:]))
