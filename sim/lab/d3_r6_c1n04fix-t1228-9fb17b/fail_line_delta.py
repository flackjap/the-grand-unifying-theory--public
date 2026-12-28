"""For each probed checker, compare the set of output lines containing 'FAIL' (case-insensitive) pre vs post.

Usage: python3 -I -B fail_line_delta.py PRE_ROOT POST_ROOT BLOCKER_CSV
Reads the per-run stdout files written by blocker_probe.py. Prints only checker paths and counts
(no checker output text is reproduced, so no benchmark-naming text enters the committed file).
"""
import csv
import os
import sys

pre, post, csvp = sys.argv[1], sys.argv[2], sys.argv[3]
rows = list(csv.DictReader(open(csvp)))
# blocker_probe enumerates and indexes checkers in sorted order; rows are written in that order
changed = 0
for i, r in enumerate(rows):
    def fails(root):
        p = '%s/probe_out/%s_%03d.txt' % (os.path.dirname(os.path.abspath(root)), os.path.basename(os.path.abspath(root)), i)
        t = open(p, encoding='utf-8', errors='replace').read()
        return set(x for x in t.split('\n') if 'fail' in x.lower())
    a, b = fails(pre), fails(post)
    if a != b:
        changed += 1
        print('%s: FAIL-type lines new %d, gone %d (exit %s -> %s)' % (r['checker'], len(b - a), len(a - b),
                                                                      r['pre_exit'], r['post_exit']))
print('checkers with a changed FAIL-type line set: %d of %d' % (changed, len(rows)))
