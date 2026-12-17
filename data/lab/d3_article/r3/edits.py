#!/usr/bin/env python3
"""D3 r3: the nine audit-finding edits, and the sentence-level verification of them.

  python3 -I data/lab/d3_article/r3/edits.py --apply   # once: pre-edit article -> D3 r3 (refuses unless the live article has the pinned pre-edit hash)
  python3 -I data/lab/d3_article/r3/edits.py           # verify: rebuild the pre-edit article by reversing the edits on the live
                                                        # article, require its SHA-256 to equal the audit-pinned pre-edit hash,
                                                        # then diff body sentences with the checker's own split_sentences and
                                                        # write data/lab/d3_article/r3/diff_sentences.txt

Fragment pairs are (finding, before, after); each `before` occurs exactly once in the pre-edit article and each
`after` exactly once in the edited article. Stdlib only. The checker is imported read-only for split_sentences.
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
CHECK = os.path.join(ROOT, 'sim', 'lab', 'd3_article', 'check_article.py')
OUT = os.path.join(HERE, 'diff_sentences.txt')
PRE_SHA = '48e50dfd3f42e9486b15fa9afbe8765e377f72852a25ea3c3038bb3e6603fd58'  # audit-pinned D3 r2 article

EDITS = [
    ('S042', "The project's equations are identified as a special case of their model [reg-unrev: B1-13]",
             "The project's stationary radial equations are a special case of their model [reg-unrev: B1-13]"),
    ('S069', "At the lowest frequency sampled, the ratio of C",
             "At the lowest frequency of the 31-row sample, the ratio of C"),
    ('S069', "as the frequency decreases over the sampled rows; a finite sample is not a limit [reg: B2-15, B2-43]",
             "as the frequency decreases over those rows; a finite sample is not a limit [reg: B2-15, B2-43]"),
    ('S089', "In this model's two-body computations they attract each other through the massless σ field [reg: B6C-02].",
             "In this model's constrained in-phase two-body computations, at sampled separations, they attract each other through the massless σ field [reg: B6C-02, B6C-14]."),
    ('S096', "and a length of 80 units along the axis, four named grids",
             "and a half-length of 80 units along the axis, four named grids"),
    ('S098', "for some smaller boxes; these failures depend on the exterior condition, being absent on the same grids under the two-centre condition described below, and they cannot be stated as condition-independent [reg: B6C-12, B6D-24].",
             "for some smaller boxes; with converged σ fields these failures depend on the exterior condition, being absent on the same grids under the two-centre condition, and they cannot be stated as condition-independent [reg: B6C-12, B6D-24]."),
    ('S112', "On the four binding grids the force-to-Newton bound on its own has so far held under both tested conditions, but the two-centre evidence for it is not yet reviewed, and this quantity has no admissible extrapolation to the joint limit under the pre-registered rule [reg-unrev: B6D-15, B6D-36]",
             "On the four binding grids the force-to-Newton bound on its own has held with converged σ fields under both tested conditions, on evidence not yet reviewed, and at separation 24 this quantity has no admissible extrapolation to the joint limit under the pre-registered rule [reg-unrev: B6D-04, B6D-15, B6D-36]"),
    ('S139', "Across 16 settings of this radial finite-matrix problem, the outcome depends on which numerical tolerance is used to read printed values: under the prospective reading, 15 of the 15 tested settings return the verdict",
             "Across 16 settings of this radial finite-matrix problem, the outcome at the other 15 depends on which numerical tolerance is used to read printed values: under the prospective reading, all 15 return the verdict"),
    ('S205', "The model has a long-range scalar attraction, but no derived spin-2 sector, no derived light bending and no relativistic gravity [reg: B6-03]",
             "The model has no derived spin-2 sector and no derived light bending [reg: B6-03]"),
    ('S206', "Whether any version of this model class could supply one is open [reg-unrev: B6-13]",
             "Whether any equation of this model class could fix the tensor coupling is open [reg-unrev: B6-13]"),
]


def sha(t):
    return hashlib.sha256(t.encode('utf-8')).hexdigest()


def load_checker():
    spec = importlib.util.spec_from_file_location('check_article_ro', CHECK)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def body_sentences(text, ck):
    """Same paragraphing as check_article.py main(): editorial lines dropped, comments blanked,
    paragraphs split at blank lines and headings, then ck.split_sentences."""
    lines = [l for l in text.split('\n') if not l.lstrip().startswith('*Editorial:*')]
    body = '\n'.join(lines)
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
    out = []
    for p in paras:
        out.extend([p] if p.startswith('#') else ck.split_sentences(p))
    return out


def words(s, ck):
    w = ck.TAG_RE.sub(' ', s).replace(ck.UNREV_MARKER, ' ')
    w = re.sub(r'\$[^$]*\$', ' x ', w)
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-]*", w))


def apply(t):
    for fid, a, b in EDITS:
        if t.count(a) != 1:
            raise SystemExit('apply: %s fragment occurs %d times' % (fid, t.count(a)))
        t = t.replace(a, b)
    return t


def reverse(t):
    for fid, a, b in reversed(EDITS):
        if t.count(b) != 1:
            raise SystemExit('reverse: %s fragment occurs %d times' % (fid, t.count(b)))
        t = t.replace(b, a)
    return t


def main():
    live = open(ART, encoding='utf-8', newline='').read()
    if '--apply' in sys.argv:
        if sha(live) != PRE_SHA:
            raise SystemExit('refusing --apply: live article is not the pinned pre-edit version')
        open(ART, 'w', encoding='utf-8', newline='').write(apply(live))
        print('applied %d fragment edits' % len(EDITS))
        return 0
    ck = load_checker()
    pre = reverse(live)
    ok = sha(pre) == PRE_SHA
    a, b = body_sentences(pre, ck), body_sentences(live, ck)
    rep = ['# D3 r3 sentence-level diff (splitter: split_sentences of sim/lab/d3_article/check_article.py)',
           '# command: python3 -I data/lab/d3_article/r3/edits.py',
           'post-edit article sha256 %s' % sha(live),
           'reconstructed pre-edit article sha256 %s (pinned %s): %s' % (sha(pre), PRE_SHA, 'MATCH' if ok else 'MISMATCH'),
           'body sentences: pre %d, post %d' % (len(a), len(b)), '']
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    nchg = nadd = ndel = untied = 0
    tied = set()
    wdelta = 0
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal':
            continue
        if op == 'replace' and (i2 - i1) == (j2 - j1):
            pairs = list(zip(a[i1:i2], b[j1:j2]))
        else:
            pairs = [(x, None) for x in a[i1:i2]] + [(None, y) for y in b[j1:j2]]
        for x, y in pairs:
            fids = sorted({f for f, fa, fb in EDITS if (x and fa in x) or (y and fb in y)})
            if x is not None and y is not None:
                nchg += 1
                kind = 'CHANGED'
            elif x is None:
                nadd += 1
                kind = 'ADDED'
            else:
                ndel += 1
                kind = 'REMOVED'
            if not fids:
                untied += 1
            tied.update(fids)
            dw = (words(y, ck) if y else 0) - (words(x, ck) if x else 0)
            wdelta += dw
            rep.append('%s  finding=%s  body-words %+d' % (kind, ','.join(fids) or 'NONE', dw))
            rep.append('  - ' + (x or '(none)'))
            rep.append('  + ' + (y or '(none)'))
            rep.append('')
    allf = sorted({f for f, _, _ in EDITS})
    rep.append('changed %d, added %d, removed %d; changes not tied to a finding: %d' % (nchg, nadd, ndel, untied))
    rep.append('findings with a changed sentence: %s (%d of %d)' % (', '.join(sorted(tied)), len(tied), len(allf)))
    rep.append('net body-word change over changed sentences: %+d' % wdelta)
    good = ok and untied == 0 and nadd == 0 and ndel == 0 and tied == set(allf) and nchg == len(allf)
    rep.append('RESULT: %s' % ('OK (every changed body sentence belongs to exactly the APPLIED findings; nothing else changed)' if good else 'FAIL'))
    text = '\n'.join(rep) + '\n'
    open(OUT, 'w', encoding='utf-8', newline='\n').write(text)
    sys.stdout.write(text)
    return 0 if good else 1


if __name__ == '__main__':
    sys.exit(main())
