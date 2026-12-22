#!/usr/bin/env python3
"""Revision 4 (task t1222-c2141f), review R2 of revision 3: the set of failing check_r24 rules for each of the two
rest/boost reversal controls. With v5, C1-C7 accept the reversal (the reviewer's observation), and only C8 rejects it.
C0 is the disclosed approximate-report-base line, and C3 is expected for the register pair (an anchored joined string).

Usage: python3 -I sim/lab/d2_report/r24_s6_s10-t1222-d23a88/rules_v5.py <base report> <base register>
"""
import importlib.util, os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('rc', os.path.join(HERE, 'run_controls_r24.py'))
src = open(os.path.join(HERE, 'run_controls_r24.py')).read()
src = src[:src.index('rep0, reg0 = open(REP).read()')]  # definitions only, without running the controls
ns = {'__file__': os.path.join(HERE, 'run_controls_r24.py')}
sys.argv = [sys.argv[0], sys.argv[1], sys.argv[2]]
exec(compile(src, 'run_controls_r24.py', 'exec'), ns)
rep0, reg0 = open(ns['REP']).read(), open(ns['REG']).read()
for name, fn in (('clean', None), ('perm_means', ns['perm_means']), ('perm_reg_means', ns['perm_reg_means'])):
    rep, reg = (rep0, reg0) if fn is None else fn(rep0, reg0)
    with tempfile.TemporaryDirectory() as d:
        pr, pg = os.path.join(d, 'r.md'), os.path.join(d, 'g.md')
        open(pr, 'w').write(rep); open(pg, 'w').write(reg)
        p = subprocess.run([sys.executable, '-I', ns['CHK'], '--base-report', sys.argv[1], '--base-register', sys.argv[2],
                            '--report', pr, '--register', pg], capture_output=True, text=True)
    rules = sorted({l.split()[1] for l in p.stdout.splitlines() if l.startswith('FAIL')})
    print('%-15s exit %d failing rules %s' % (name, p.returncode, rules))
