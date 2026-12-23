#!/usr/bin/env python3
"""D3 r4 sentence-level diff (task t1223-66c8d0; author: Claude, research-author role).

Reconstructs the pre-edit article from the live (post-edit) article by inverting
the EDITS of edits.py, verifies that the reconstruction has the audit-pinned
SHA-256, then splits both versions into body sentences with split_sentences
imported from sim/lab/d3_article/check_article.py and prints every difference.

Body extraction mirrors check_article.py main(): editorial lines dropped, fp-ok
comments replaced by the checker's FPOK token, other comments blanked,
paragraphs separated by blank lines and headings; headings are kept as units.

Run from the repository root:
  python3 -I data/lab/d3_article/r4/diff_sentences.py > data/lab/d3_article/r4/diff_sentences.txt
"""
import difflib
import hashlib
import importlib.util
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
ART = os.path.join(ROOT, 'publication', '2026-12', 'POPULAR_SCIENCE_ARTICLE.md')


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


ca = load('check_article', os.path.join(ROOT, 'sim', 'lab', 'd3_article', 'check_article.py'))
ed = load('edits', os.path.join(HERE, 'edits.py'))


def units(text):
    lines = text.split('\n')
    editorial = [l for l in lines if l.lstrip().startswith('*Editorial:*')]
    body = '\n'.join(l for l in lines if not l.lstrip().startswith('*Editorial:*'))
    body = re.sub(r'<!--\s*fp-ok:.*?-->', ' ' + ca.FPOK + ' ', body)
    body = re.sub(r'<!--.*?-->', ' ', body, flags=re.S)
    paras, cur = [], []
    for l in body.split('\n'):
        if not l.strip() or l.startswith('#'):
            if cur:
                paras.append(' '.join(cur))
                cur = []
            if l.startswith('#'):
                paras.append(l)
            continue
        cur.append(l.strip())
    if cur:
        paras.append(' '.join(cur))
    sents = []
    for p in paras:
        if p.startswith('#'):
            sents.append(p)
        else:
            sents.extend(ca.split_sentences(p))
    return [ca.norm_sentence(s).replace(ca.FPOK, '<fp-ok>') for s in sents], editorial


def words(s):
    w = ca.TAG_RE.sub(' ', s).replace(ca.UNREV_MARKER, ' ').replace('<fp-ok>', ' ')
    w = re.sub(r'\$[^$]*\$', ' x ', w)
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-]*", w))


def main():
    post = open(ART, encoding='utf-8').read()
    pre = post
    for name, old, new in ed.EDITS:
        if pre.count(new) != 1:
            sys.exit('%s: new string occurs %d times in the live article' % (name, pre.count(new)))
        pre = pre.replace(new, old, 1)
    hpre = hashlib.sha256(pre.encode('utf-8')).hexdigest()
    hpost = hashlib.sha256(post.encode('utf-8')).hexdigest()
    out = ['# D3 r4 sentence-level diff; splitter: split_sentences imported from sim/lab/d3_article/check_article.py',
           '# command: python3 -I data/lab/d3_article/r4/diff_sentences.py',
           'pre  (reconstructed) sha256 %s  audit-pinned match: %s' % (hpre, 'yes' if hpre == ed.PRE else 'NO'),
           'post (live)          sha256 %s' % hpost]
    a, ea = units(pre)
    b, eb = units(post)
    out.append('body units (sentences + headings): pre %d, post %d' % (len(a), len(b)))
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    changed = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            continue
        out.append('opcode %s pre[%d:%d] post[%d:%d]' % (tag, i1, i2, j1, j2))
        for k in range(i1, i2):
            out.append('  - [unit %d, %d words] %s' % (k + 1, words(a[k]), a[k]))
        for k in range(j1, j2):
            out.append('  + [unit %d, %d words] %s' % (k + 1, words(b[k]), b[k]))
        changed.append((tag, i2 - i1, j2 - j1))
    n_rep = sum(1 for t, x, y in changed if t == 'replace' and x == y)
    n_other = sum(1 for t, x, y in changed if not (t == 'replace' and x == y))
    dw = sum(words(s) for s in b) - sum(words(s) for s in a)
    out.append('summary: %d one-for-one replaced unit(s) (total %d sentences), %d insert/delete/unequal opcode(s), net word change %+d' % (
        n_rep, sum(x for t, x, y in changed if t == 'replace' and x == y), n_other, dw))
    out.append('editorial lines: pre %d, post %d, changed: %s' % (len(ea), len(eb), 'yes' if ea != eb else 'no'))
    for l in ea:
        if l not in eb:
            out.append('  - ' + l)
    for l in eb:
        if l not in ea:
            out.append('  + ' + l)
            out.append('    register-like tags in new editorial line: %d' % len(re.findall(r'\[\s*(reg|withdrawn)', l)))
    print('\n'.join(out))
    return 0 if (hpre == ed.PRE and n_other == 0 and len(a) == len(b)) else 1


if __name__ == '__main__':
    sys.exit(main())
