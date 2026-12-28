"""Revision 1 (review finding R2): blocker probe with documented arguments.

The no-argument probe (blocker_probe.py) left 20 checkers at an argument-parsing or prerequisite exit
(19 x exit 2, 1 x exit 3). Here each is run with the invocation documented in its README / usage docstring,
using committed historical inputs and committed reconstruction scripts where they exist. When a documented
argument names a historical pre-task tree that this snapshot does not hold, the current tree copy is
substituted and the row is marked SUBSTITUTE (a failure there is a prerequisite gap, not a checker verdict).

Usage: python3 -I -B blocker_probe_args.py PRE_ROOT POST_ROOT OUT_CSV OUT_TAILS [TIMEOUT_S] [JOBS]
Each run: its own APFS clone of the copy, cwd = clone root, LAB_SCRATCH=TMPDIR=<clone>/data/lab/scratch/p,
PYTHONDONTWRITEBYTECODE=1, command run by sh -c. Blocker = pre exit 0 and post exit != 0.
"""
import concurrent.futures as cf
import hashlib
import os
import re
import shutil
import subprocess
import sys
import time

P = 'python3 -I -B '
R24 = 'sim/lab/d1_r24_b6dnotes-t1226-0cb2e7'
R25 = 'sim/lab/d1_r25-t1227-9152cc'
FX = 'sim/lab/d2_foundation_xverify-t1224-7274e3'
FXD = 'data/lab/d2_foundation_xverify-t1224-7274e3'
D24 = 'sim/lab/d2_report/r24_s6_s10-t1222-d23a88'
D25 = 'sim/lab/d2_report/r25_s10-t1222-1f7457'
PD = 'sim/lab/prereview_defects-t1227-9a6c4f'
S = '"$LAB_SCRATCH"'

# (checker, argument class, shell command)
TABLE = [
    (R24 + '/check_r24.py', 'SUBSTITUTE(--pre=current copy)', P + R24 + '/check_r24.py --pre . --root . --log %s/l.log' % S),
    (R24 + '/existing_checkers.sh', 'SUBSTITUTE($LAB_SCRATCH/before=current copy)',
     'rsync -a --exclude /data/lab/scratch ./ %s/before/ && sh %s/existing_checkers.sh' % (S, R24)),
    (R24 + '/notes.py', 'SUBSTITUTE(--pre=current copy)+committed hits',
     P + R24 + '/notes.py --pre . --hits data/lab/d1_r24_b6dnotes-t1226-0cb2e7/search_hits.csv --emit %s/emit' % S),
    (R24 + '/run_controls.py', 'SUBSTITUTE(--pre=--applied=current copy)',
     P + R24 + '/run_controls.py --pre . --applied . --work %s/ctl --log %s/l.log' % (S, S)),
    (R24 + '/search.py', 'DOCUMENTED', P + R24 + '/search.py --root . --out %s/hits.csv' % S),
    (R25 + '/apply_corrections.py', 'DOCUMENTED(--dry-run)', P + R25 + '/apply_corrections.py --root . --dry-run --table %s/t.csv' % S),
    (R25 + '/run_controls.py', 'DOCUMENTED', P + R25 + '/run_controls.py --scratch %s/c --log %s/l.log' % (S, S)),
    (FX + '/check_coverage.py', 'DOCUMENTED+committed inputs',
     P + FX + '/check_coverage.py --report publication/2026-12/TECHNICAL_REPORT.md --register publication/2026-12/CLAIMS_REGISTER.md'
     ' --units %s/units.csv --trace %s/primary_trace.csv --log-out %s/l.log' % (FXD, FXD, S)),
    (FX + '/check_locators.py', 'DOCUMENTED+committed inputs',
     P + FX + '/check_locators.py --trace %s/primary_trace.csv --units %s/units.csv'
     ' --verification research/track-d/D2-foundation-xverify-t1224-7274e3/VERIFICATION.md --log-out %s/l.log' % (FXD, FXD, S)),
    ('sim/lab/d2_r31_b6dalg-t1226-cf809a/evidence.py', 'DOCUMENTED(--out redirected to scratch)',
     'mkdir -p %s/ev && ' % S + P + 'sim/lab/d2_r31_b6dalg-t1226-cf809a/evidence.py --out %s/ev' % S),
    ('sim/lab/d2_r32_b6ds5-t1226-dac83d/edits.py', 'DOCUMENTED(edit script, on clone)',
     P + 'sim/lab/d2_r32_b6ds5-t1226-dac83d/edits.py --root . --tr378 APPLIED'),
    ('sim/lab/d2_r32_b6ds5-t1226-dac83d/evidence.py', 'DOCUMENTED(--out redirected to scratch)',
     'mkdir -p %s/ev && ' % S + P + 'sim/lab/d2_r32_b6ds5-t1226-dac83d/evidence.py --out %s/ev' % S),
    ('sim/lab/d2_r33p_b6d7cell-t1226-c7633b/proposals.py', 'SUBSTITUTE(--pre=current copy)',
     'mkdir -p %s/em && ' % S + P + 'sim/lab/d2_r33p_b6d7cell-t1226-c7633b/proposals.py --pre . --emit %s/em' % S),
    ('sim/lab/d2_report/foundfix-t1224-90a972/run_controls.py', 'DOCUMENTED',
     P + 'sim/lab/d2_report/foundfix-t1224-90a972/run_controls.py --scratch %s/c --log %s/l.log' % (S, S)),
    ('sim/lab/d2_report/r20_c1a_s4/isolated_verify.sh', 'DOCUMENTED(no arguments)', 'sh sim/lab/d2_report/r20_c1a_s4/isolated_verify.sh'),
    (D24 + '/check_r24.py', 'DOCUMENTED+committed base reconstruction',
     P + D24 + '/recon_base_register.py %s/bg.md && ' % S + P + D24 + '/recon_base_report_approx.py %s/bp.md && ' % S
     + '{ test -f %s/bg.md || { echo "PREREQUISITE UNAVAILABLE: recon_base_register.py wrote no base (hash pin not matched)"; exit 97; }; } && ' % S
     + P + D24 + '/check_r24.py --base-report %s/bp.md --base-register %s/bg.md' % (S, S)),
    (D25 + '/check_r25.py', 'DOCUMENTED+committed base reconstruction',
     P + D25 + '/recon_bases_r25.py publication/2026-12/TECHNICAL_REPORT.md publication/2026-12/CLAIMS_REGISTER.md %s/bp.md %s/bg.md && ' % (S, S)
     + P + D25 + '/check_r25.py --base-report %s/bp.md --base-register %s/bg.md' % (S, S)),
    ('sim/lab/d2_s11_xverify-t1224-9232a3/check_tags_locators.py', 'DOCUMENTED',
     P + 'sim/lab/d2_s11_xverify-t1224-9232a3/check_tags_locators.py --report publication/2026-12/TECHNICAL_REPORT.md'
     ' --register publication/2026-12/CLAIMS_REGISTER.md --out-log %s/l.log' % S),
    (PD + '/probe_checkers.py', 'DOCUMENTED+committed ledger',
     'rsync -a --delete --exclude /data/lab/scratch --exclude /.lab ./ %s/probe/tree/ && ' % S
     + P + PD + '/probe_checkers.py --tree %s/probe/tree --ledger data/lab/prereview_defects-t1227-9a6c4f/ledger.csv --out %s/o' % (S, S)),
    (PD + '/run_controls.py', 'DOCUMENTED', P + PD + '/run_controls.py --root . --scratch %s/controls --out %s/o' % (S, S)),
]


def run_one(root, idx, cmd, timeout):
    base = os.path.dirname(os.path.abspath(root)); tag = os.path.basename(os.path.abspath(root))
    clone = os.path.join(base, 'probe_args_runs', '%s_%02d' % (tag, idx))
    os.makedirs(os.path.dirname(clone), exist_ok=True)
    shutil.rmtree(clone, ignore_errors=True)
    subprocess.run(['cp', '-cR', root, clone], check=True)
    scr = os.path.join(clone, 'data', 'lab', 'scratch', 'p')
    os.makedirs(scr, exist_ok=True)
    env = dict(os.environ)
    env.update(LAB_SCRATCH=scr, TMPDIR=scr, PYTHONDONTWRITEBYTECODE='1')
    t0 = time.time()
    try:
        r = subprocess.run(['sh', '-c', cmd], cwd=clone, env=env, stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT, timeout=timeout, stdin=subprocess.DEVNULL)
        rc, out = r.returncode, r.stdout
    except subprocess.TimeoutExpired as e:
        rc, out = 'TIMEOUT', (e.stdout or b'')
    dt = time.time() - t0
    out = out.replace(clone.encode(), b'ROOT')
    out = re.sub(rb'\d+\.\d+ ?s\b', b'<t>s', out)  # elapsed-time strings
    shutil.rmtree(clone, ignore_errors=True)
    return rc, out, round(dt, 1)


def tail(out):
    lines = [l for l in out.decode('utf-8', 'replace').splitlines() if l.strip()]
    lines = [l for l in lines if not re.search(r'J1|J2|stage0|stage 0', l, re.I)]
    return (lines[-1] if lines else '').replace(',', ';')[:160]


def main():
    pre, post, out_csv, out_tails = sys.argv[1:5]
    timeout = int(sys.argv[5]) if len(sys.argv) > 5 else 300
    jobs = int(sys.argv[6]) if len(sys.argv) > 6 else 8
    res = {}
    with cf.ThreadPoolExecutor(max_workers=jobs) as ex:
        futs = {}
        for i, (c, cls, cmd) in enumerate(TABLE):
            for side, root in (('pre', pre), ('post', post)):
                futs[ex.submit(run_one, root, i, cmd, timeout)] = (i, side)
        for f in cf.as_completed(futs):
            res[futs[f]] = f.result()
    blocked = []
    with open(out_csv, 'w') as fh, open(out_tails, 'w') as ft:
        fh.write('checker,arg_class,pre_exit,post_exit,output_identical,blocker,pre_seconds,post_seconds\n')
        for i, (c, cls, cmd) in enumerate(TABLE):
            a, b = res[(i, 'pre')], res[(i, 'post')]
            blk = (a[0] == 0 and b[0] != 0)
            if blk:
                blocked.append(c)
            same = hashlib.sha256(a[1]).digest() == hashlib.sha256(b[1]).digest()
            fh.write('%s,%s,%s,%s,%s,%s,%s,%s\n' % (c, cls.replace(',', ';'), a[0], b[0], same,
                                                    'BLOCKER' if blk else 'no', a[2], b[2]))
            ft.write('%s\n  cmd: %s\n  pre  last line: %s\n  post last line: %s\n' % (c, cmd, tail(a[1]), tail(b[1])))
    n0 = sum(1 for i in range(len(TABLE)) if res[(i, 'pre')][0] == 0)
    print('argument probe: checkers %d; pre exit 0: %d; blockers: %d %s' % (len(TABLE), n0, len(blocked), blocked))
    return 1 if blocked else 0


if __name__ == '__main__':
    sys.exit(main())
