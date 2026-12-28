"""Blocker probe (PREREG §6): run every sim/lab checker that reads the article or the register
in a pre and a post scratch copy, and flag any that passes (exit 0) pre and fails post.

Usage: python3 -I -B blocker_probe.py PRE_ROOT POST_ROOT OUT_CSV [TIMEOUT_S] [JOBS] [ONLY_LIST_FILE]
Each run gets its own LAB_SCRATCH/TMPDIR inside its copy, cwd = copy root, no arguments,
python3 -I -B for *.py and sh for *.sh, PYTHONDONTWRITEBYTECODE=1.
"""
import concurrent.futures as cf
import hashlib
import os
import shutil
import subprocess
import sys
import time

PATTERNS = ('POPULAR_SCIENCE_ARTICLE', 'CLAIMS_REGISTER')


def enumerate_checkers(root):
    out = []
    base = os.path.join(root, 'sim', 'lab')
    for d, dirs, files in os.walk(base):
        dirs[:] = sorted(x for x in dirs if x != '__pycache__')
        for f in sorted(files):
            if not (f.endswith('.py') or f.endswith('.sh')):
                continue
            p = os.path.join(d, f)
            rel = os.path.relpath(p, root)
            if rel.startswith('sim/lab/d3_r6_c1n04fix-t1228-9fb17b/'):
                continue  # this task's own scripts are not pre-existing checkers
            with open(p, encoding='utf-8', errors='replace') as fh:
                t = fh.read()
            if any(x in t for x in PATTERNS):
                out.append(rel)
    return sorted(out)


def run_one(root, rel, idx, timeout):
    """Run one checker in its own fresh clone of root (isolation: several probed scripts are edit
    scripts that rewrite files in the tree they run in). The clone is deleted afterwards; stdout is kept
    in ROOT/../probe_out/<copyname>_<idx>.txt."""
    base = os.path.dirname(os.path.abspath(root)); tag = os.path.basename(os.path.abspath(root))
    clone = os.path.join(base, 'probe_runs', '%s_%03d' % (tag, idx))
    outd = os.path.join(base, 'probe_out'); os.makedirs(outd, exist_ok=True)
    os.makedirs(os.path.dirname(clone), exist_ok=True)
    shutil.rmtree(clone, ignore_errors=True)
    subprocess.run(['cp', '-cR', root, clone], check=True)
    scr = os.path.join(clone, 'data', 'lab', 'scratch', 'probe_tmp')
    os.makedirs(scr, exist_ok=True)
    env = dict(os.environ)
    env.update(LAB_SCRATCH=scr, TMPDIR=scr, PYTHONDONTWRITEBYTECODE='1')
    cmd = (['python3', '-I', '-B', rel] if rel.endswith('.py') else ['sh', rel])
    t0 = time.time()
    try:
        r = subprocess.run(cmd, cwd=clone, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                           timeout=timeout, stdin=subprocess.DEVNULL)
        rc = r.returncode; out = r.stdout
    except subprocess.TimeoutExpired as e:
        rc = 'TIMEOUT'; out = e.stdout or b''
    dt = time.time() - t0
    out = out.replace(clone.encode(), b'ROOT')
    with open(os.path.join(outd, '%s_%03d.txt' % (tag, idx)), 'wb') as fh:
        fh.write(out)
    shutil.rmtree(clone, ignore_errors=True)
    return rc, hashlib.sha256(out).hexdigest()[:16], round(dt, 1)


def main():
    pre, post, out_csv = sys.argv[1], sys.argv[2], sys.argv[3]
    timeout = int(sys.argv[4]) if len(sys.argv) > 4 else 120
    jobs = int(sys.argv[5]) if len(sys.argv) > 5 else 8
    checkers = enumerate_checkers(pre)
    if checkers != enumerate_checkers(post):
        print('checker sets differ between copies'); return 2
    if len(sys.argv) > 6:
        only = set(open(sys.argv[6]).read().split())
        idx_map = [(i, c) for i, c in enumerate(checkers) if c in only]
    else:
        idx_map = list(enumerate(checkers))
    res = {}
    with cf.ThreadPoolExecutor(max_workers=jobs) as ex:
        futs = {}
        for i, c in idx_map:
            futs[ex.submit(run_one, pre, c, i, timeout)] = (c, 'pre')
            futs[ex.submit(run_one, post, c, i, timeout)] = (c, 'post')
        for f in cf.as_completed(futs):
            res[futs[f]] = f.result()
    blocked = []
    with open(out_csv, 'w') as fh:
        fh.write('checker,pre_exit,post_exit,pre_out_sha16,post_out_sha16,output_identical,blocker\n')
        for i, c in idx_map:
            a = res[(c, 'pre')]; b = res[(c, 'post')]
            blk = (a[0] == 0 and b[0] != 0)
            if blk:
                blocked.append(c)
            fh.write('%s,%s,%s,%s,%s,%s,%s\n' % (c, a[0], b[0], a[1], b[1], a[1] == b[1], 'BLOCKER' if blk else 'no'))
    n0 = sum(1 for i, c in idx_map if res[(c, 'pre')][0] == 0)
    print('checkers: %d; pre exit 0: %d; blockers: %d %s' % (len(idx_map), n0, len(blocked), blocked))
    return 1 if blocked else 0


if __name__ == '__main__':
    sys.exit(main())
