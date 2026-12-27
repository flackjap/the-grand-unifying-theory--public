#!/usr/bin/env python3
"""D3 r5 revision 1: sentence-level diff of two article versions, using the checker's own splitter.

Usage (from the repository root):
  python3 -I data/lab/d3_article/r5/sentence_diff.py PRE.md POST.md > OUT.txt
Sentences are split with sim/lab/d3_article/check_article.split_sentences (read-only import) on the
whole file text, and compared index by index (the script aborts if the counts differ). For each changed
sentence it prints both versions and whether the [reg: ...], [reg-unrev: ...] and [withdrawn: ...] tags
are equal. Indices are zero-based.
"""
import os
import re
import sys

sys.dont_write_bytecode = True  # never write __pycache__ next to the read-only checker
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'sim', 'lab', 'd3_article'))
import check_article  # noqa: E402

TAG = re.compile(r'\[(?:reg|reg-unrev|withdrawn)\s*:[^\]]*\]')


def main():
    pre, post = (open(p, encoding='utf-8').read() for p in sys.argv[1:3])
    a, b = check_article.split_sentences(pre), check_article.split_sentences(post)
    print(f'# sentence diff (checker split_sentences, zero-based indices), pre={len(a)} post={len(b)} sentences')
    if len(a) != len(b):
        print('ABORT: sentence counts differ')
        return 2
    changed, tags_ok = 0, True
    for i, (x, y) in enumerate(zip(a, b)):
        if x != y:
            changed += 1
            eq = TAG.findall(x) == TAG.findall(y)
            tags_ok &= eq
            print(f'--- sentence {i}\n- {x}\n+ {y}\n  reg tags equal: {eq}')
    print(f'changed sentences: {changed}')
    print(f'all reg tags equal: {tags_ok}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
