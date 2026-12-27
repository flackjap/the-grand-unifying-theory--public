#!/usr/bin/env python3
"""C2 r3: infer printed numbers of equations and theorem-like environments in a section of the
Lin-Zeng v4 TeX (article class, \\numberwithin{equation}{section}; theorem, corollary, definition,
lemma, proposition, remark each have their own counter [section], per the preamble lines 23-45).

Usage: python3 -I -B lz_numbers.py lz.tex SECTION_INDEX
Heuristic: equation/align/eqnarray/gather/multline rows are numbered unless starred or \\nonumber/\\notag.
"""
import re, sys

L = open(sys.argv[1], encoding='latin-1').read().split('\n')
want = int(sys.argv[2])
sec, n, env = 0, 0, None
cnt = {}
THM = ('theorem', 'corollary', 'definition', 'lemma', 'proposition', 'remark')
for i, l in enumerate(L, 1):
    if re.match(r'\s*\\section', l):
        sec += 1; n = 0; cnt = {}
    if sec != want:
        continue
    for t in re.findall(r'\\begin\{(%s)\}' % '|'.join(THM), l):
        cnt[t] = cnt.get(t, 0) + 1
        lab = re.findall(r'\\label\{([^}]*)\}', ' '.join(L[i - 1:i + 2]))
        print('%s %d.%d  line %d  %s' % (t.capitalize(), want, cnt[t], i, lab[:1]))
    m = re.search(r'\\begin\{(equation|align|eqnarray|gather|multline|alignat)(\*?)\}', l)
    if m and env is None:
        env = [m.group(1), m.group(2), i, []]
    if env is not None:
        env[3].append(l)
        if re.search(r'\\end\{' + env[0], l):
            body = '\n'.join(env[3])
            if env[1] != '*':
                rows = [body] if env[0] == 'equation' else re.split(r'\\\\', body)
                for r in rows:
                    if '\\nonumber' in r or '\\notag' in r:
                        continue
                    n += 1
                    print('Eq. (%d.%d)  line %d  %s' % (want, n, env[2], re.findall(r'\\label\{([^}]*)\}', r)))
            env = None
