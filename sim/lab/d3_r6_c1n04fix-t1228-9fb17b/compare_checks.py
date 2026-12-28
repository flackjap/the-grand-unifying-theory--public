"""Compare pre/post outputs of check_article.py, run_controls.py (d3_article) and check_register.py.

Usage: python3 -I -B compare_checks.py OUTDIR
Reads OUTDIR/{check_article,controls,check_register}_{pre,post}.txt; prints a summary and exits 1 if
(a) check_article post is not PASS, (b) per-control verdicts differ or the rejected count is not 51/52,
(c) the check_register FAIL-line set changes other than lines naming the register's own SHA-256.
"""
import re
import sys

d = sys.argv[1]


def rd(n):
    with open('%s/%s' % (d, n), encoding='utf-8') as fh:
        return fh.read().split('\n')


ok = True
out = []
ca = rd('check_article_post.txt')
pa = [x for x in ca if x.startswith('RESULT:')]
wc = [x for x in ca if 'body word count' in x]
out.append('check_article post: %s | %s' % (pa, wc))
out.append('check_article pre : %s | %s' % ([x for x in rd('check_article_pre.txt') if x.startswith('RESULT:')],
                                            [x for x in rd('check_article_pre.txt') if 'body word count' in x]))
ok &= pa == ['RESULT: PASS (0 failures)']


def verdicts(lines):
    v = {}
    for x in lines:
        m = re.match(r'^(C\d\d) .*-> (REJECTED \(ok\)|NOT DISCRIMINATING.*)$', x)
        if m:
            v[m.group(1)] = m.group(2)
    return v


va, vb = verdicts(rd('controls_pre.txt')), verdicts(rd('controls_post.txt'))
rej = lambda v: sum(1 for x in v.values() if x.startswith('REJECTED'))
out.append('controls: pre %d/%d rejected, post %d/%d rejected; verdicts identical: %s; non-discriminating pre %s post %s'
           % (rej(va), len(va), rej(vb), len(vb), va == vb,
              sorted(k for k, x in va.items() if not x.startswith('REJ')), sorted(k for k, x in vb.items() if not x.startswith('REJ'))))
ok &= va == vb and rej(vb) == 51 and len(vb) == 52


def fails(lines):
    return sorted(x for x in lines if 'FAIL' in x)


fa, fb = fails(rd('check_register_pre.txt')), fails(rd('check_register_post.txt'))
new = [x for x in fb if x not in fa]
gone = [x for x in fa if x not in fb]
hexre = re.compile(r'[0-9a-f]{64}')
nonhash = [x for x in new + gone if not hexre.search(x)]
out.append('check_register FAIL lines: pre %d post %d; new %d, gone %d, of which not hash-only %d'
           % (len(fa), len(fb), len(new), len(gone), len(nonhash)))
for x in new:
    out.append('  new : ' + x[:200])
for x in gone:
    out.append('  gone: ' + x[:200])
ok &= not nonhash
out.append('COMPARE RESULT: %s' % ('OK' if ok else 'NOT OK'))
print('\n'.join(out))
sys.exit(0 if ok else 1)
