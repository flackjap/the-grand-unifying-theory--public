#!/usr/bin/env python3
"""D3 r5 revisions 1-2: rebuild the pre (original), r0 (revision 0), r1 (revision 1) and post (current) files.

Run from the repository root: python3 -I data/lab/d3_article/r5/reconstruct_versions.py OUTDIR
It reverses the recorded edits on the current files, checks every result against the SHA-256 recorded in
data/lab/d3_article/r5/input_sha256.txt, and writes OUTDIR/{pre,r0,post}_{article,refs}.md and OUTDIR/r1_refs.md.
Exit 1 on mismatch. Revision 2 changed only REFERENCES.md (BJK2012 row), so the r1 article equals the post article.
"""
import hashlib
import os
import sys

ART = 'publication/2026-12/POPULAR_SCIENCE_ARTICLE.md'
REF = 'publication/2026-12/REFERENCES.md'
EXPECT = {
    'pre_article': '13eb381e710cce1925d745a73c73c1cd02bbb6ae8a1d2257d68ca6303fe3f210',
    'pre_refs': '09ad8f24df67c175520e7e443f7b7fe676502b0a0e4e81e2d6ec3f93fd88deb8',
    'r0_article': '589cd26f37f718d4436a4dcf4922bb5a1339bdb9bc951278e12b29f93210b3d7',
    'r0_refs': '5102ca6e4530fb9a9a4edbed68d9b46fbd1c50eadf686a1f3bf9a2462a3495a2',
    'post_article': '75f13d76ca51a6338398b196cfe4ac1070d0bb8d998dbc3c8e14c25dfb79691b',
    'r1_refs': '37e21fba5dd7d53f0184ee1e9fcacbdceef68972a4da78e6012a4f9514895a6d',
    'post_refs': 'cee14ffcf5baf58eb49ecc8b9abc433ad76934793432ab7e72de2b097973af6a',
}
# revision 2 edit of the BJK2012 row: the zero-space paragraph inserted between these two anchors, and every
# restriction bar "|_" written as "\vert_" (Markdown-safe); reversed below.
R2_START = '(line 1336). This is the **printed summation convention**'
R2_END = ' Conclusion $k_r+k_c+k_i^-'
R1_JOIN = ('(line 1336)', '; conclusion $k_r+k_c+k_i^-')
# revision 1 edits of the article, as (r0 text, post text)
ART_R1 = [
    ("flat spacetime whose energy-momentum is conserved",
     "flat spacetime whose symmetric energy-momentum tensor is conserved"),
    ("lists a content-checked modern restatement, but it also requires a symmetric energy-momentum tensor, which the summary above omits, so the reference stays a placeholder here",
     "lists a content-checked modern restatement with these hypotheses, but the citation is not yet attached in this draft, so the reference stays a placeholder here"),
]
# revision 0 edits of the article, as (original text, r0 text)
ART_R0 = [
    ("they are held together by a conserved charge [ESTABLISHED: ref needed]",
     "they carry a conserved charge [ESTABLISHED: LPS2018]"),
    ("The project's reference ledger lists a modern restatement of the theorem, but its content has not yet been checked at the level the ledger requires for article use, so the reference stays a placeholder here",
     "The project's reference ledger lists a content-checked modern restatement, but it also requires a symmetric energy-momentum tensor, which the summary above omits, so the reference stays a placeholder here"),
    ("Einstein's theory [reg-unrev: B6-21] [UNREVIEWED – not eligible for release text] [ESTABLISHED: ref needed]",
     "Einstein's theory [reg-unrev: B6-21] [UNREVIEWED – not eligible for release text] [ESTABLISHED: Deser1970]"),
]
OLD_COUNTS = ("Counts: $k_r$, $k_c$ are positive real and complex eigenvalues with positive real part of the reduced problem (3.7); "
              "$k_i^-(\\lambda)=\\mathrm n(\\mathcal L|_{E_\\lambda})$ with $\\mathcal L=\\mathrm{diag}(\\mathcal A,\\mathcal C^{-1})$, "
              "rewritten in pencil form as (3.8); $k_i^-$ sums over $\\sigma(\\mathcal P_2)\\cap i\\mathbb R$")
TAIL_POST = "This says nothing about any continuum operator, nonlinear or orbital stability. |"
TAIL_R0 = ("This says nothing about any continuum operator, nonlinear or orbital stability; the Jordan-chain "
           "qualification of (3.8) is the register's r7 note and is not restated here. |")


def back(text, pairs):
    for old, new in pairs:
        assert text.count(new) == 1, new[:60]
        text = text.replace(new, old)
    return text


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    v = {}
    v['post_article'] = open(ART, encoding='utf-8').read()
    v['post_refs'] = open(REF, encoding='utf-8').read()
    v['r0_article'] = back(v['post_article'], ART_R1)
    v['pre_article'] = back(v['r0_article'], ART_R0)
    lines = v['post_refs'].split('\n')
    k = [n for n, l in enumerate(lines) if l.startswith('| BJK2012 |')]
    assert len(k) == 1
    row = lines[k[0]]
    a = row.find(R2_START)
    b = row.find(R2_END, a)
    assert a > 0 and b > a and row.count(R2_START) == 1
    row = row[:a] + R1_JOIN[0] + R1_JOIN[1] + row[b + len(R2_END):]
    lines[k[0]] = row.replace('\\vert_', '|_')
    v['r1_refs'] = '\n'.join(lines)
    t = v['r1_refs']
    i = t.find('Counts, **all counting multiplicity**')
    j = t.find('; conclusion $k_r+k_c+k_i^-', i)
    assert i > 0 and j > i
    r0 = t[:i] + OLD_COUNTS + t[j:]
    assert r0.count(TAIL_POST) == 1
    v['r0_refs'] = r0.replace(TAIL_POST, TAIL_R0)
    v['pre_refs'] = '\n'.join(l for l in v['r0_refs'].split('\n') if not l.startswith('| BJK2012 |'))
    bad = 0
    for k in sorted(v):
        h = hashlib.sha256(v[k].encode('utf-8')).hexdigest()
        ok = h == EXPECT[k]
        bad += not ok
        print(f'{k:13s} {h} {"OK" if ok else "MISMATCH"}')
        with open(os.path.join(out, k + '.md'), 'w', encoding='utf-8') as fh:
            fh.write(v[k])
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
