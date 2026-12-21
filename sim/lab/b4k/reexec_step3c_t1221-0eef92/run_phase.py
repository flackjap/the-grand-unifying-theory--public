#!/usr/bin/env python3
"""Thin re-execution driver for B4k step 3c (task t1221-0eef92, PREREG.md R1).  Stdlib only.

Usage, from the repository root, ONE foreground command per phase, in order, never concurrently:
    python3 -I sim/lab/b4k/reexec_step3c_t1221-0eef92/run_phase.py prep
    python3 -I sim/lab/b4k/reexec_step3c_t1221-0eef92/run_phase.py A
    python3 -I sim/lab/b4k/reexec_step3c_t1221-0eef92/run_phase.py B
    python3 -I sim/lab/b4k/reexec_step3c_t1221-0eef92/run_phase.py finish

Runs the committed `sh sim/lab/b4k/run_step3c.sh <phase>` unchanged, with B4K3C_OUT / B4K3C_SCRATCH / TMPDIR pointing into
$LAB_SCRATCH/reexec_t1221/, in its own process group, killed at min(540, 1500 - used) s.  Checks the PREREG.md SHA-256 at the
start and end of the phase and appends a record to data/lab/b4k/reexec_step3c-t1221-0eef92/runs.json.
"""
import datetime, hashlib, json, os, shutil, signal, subprocess, sys, time

PHASES = ['prep', 'A', 'B', 'finish']
PHASE_CAP, TOTAL_CAP = 540.0, 1500.0
ROOT = os.getcwd()
PRE = 'research/track-b/B4k-krein-index/reexec-step3c-t1221-0eef92/PREREG.md'
PRE_SHA = 'research/track-b/B4k-krein-index/reexec-step3c-t1221-0eef92/PREREG.sha256.txt'
REC = 'data/lab/b4k/reexec_step3c-t1221-0eef92'


def utc():
    return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def prereg_ok():
    h = hashlib.sha256(open(PRE, 'rb').read()).hexdigest()
    return h, h == open(PRE_SHA).read().split()[0]


def main(phase):
    if phase not in PHASES:
        sys.exit('phase must be one of %s' % PHASES)
    rp = os.path.join(REC, 'runs.json')
    runs = json.load(open(rp)) if os.path.exists(rp) else []
    done = [r['phase'] for r in runs]
    if done != PHASES[:PHASES.index(phase)]:
        sys.exit('refusing: phases recorded so far %s; %s must follow exactly %s' % (done, phase, PHASES[:PHASES.index(phase)]))
    used = sum(r['wall_seconds'] for r in runs)
    h0, ok0 = prereg_ok()
    rec = {'phase': phase, 'command': 'sh sim/lab/b4k/run_step3c.sh ' + phase, 'cwd': 'repository root',
           'overrides': {'B4K3C_OUT': '$LAB_SCRATCH/reexec_t1221/out', 'B4K3C_SCRATCH': '$LAB_SCRATCH/reexec_t1221/scr',
                         'TMPDIR': '$LAB_SCRATCH/reexec_t1221/tmp'},
           'prereg_sha_start': h0, 'prereg_ok_start': ok0, 'total_used_before_s': round(used, 1)}
    if not ok0 or used >= TOTAL_CAP:
        rec.update({'start_utc': utc(), 'end_utc': utc(), 'wall_seconds': 0.0, 'exit_code': None, 'timed_out': False,
                    'not_started': 'PREREG hash mismatch' if not ok0 else 'total cap 1500 s exhausted',
                    'prereg_sha_end': h0, 'prereg_ok_end': ok0})
    else:
        scr = os.environ.get('LAB_SCRATCH') or os.path.join(ROOT, 'data/lab/scratch')
        base = os.path.join(scr, 'reexec_t1221')
        env = dict(os.environ)
        env['B4K3C_OUT'] = os.path.join(base, 'out')
        env['B4K3C_SCRATCH'] = os.path.join(base, 'scr')
        env['TMPDIR'] = os.path.join(base, 'tmp')
        for d in ('out', 'scr', 'tmp'):
            os.makedirs(os.path.join(base, d), exist_ok=True)
        cap = min(PHASE_CAP, TOTAL_CAP - used)
        rec['cap_seconds'] = round(cap, 1)
        rec['start_utc'] = utc()
        t0 = time.time()
        timed_out = False
        with open(os.path.join(REC, 'stdout_%s.txt' % phase), 'w') as lg:
            p = subprocess.Popen(['sh', 'sim/lab/b4k/run_step3c.sh', phase], cwd=ROOT, env=env, stdout=lg,
                                 stderr=subprocess.STDOUT, start_new_session=True)
            try:
                rc = p.wait(timeout=cap)
            except subprocess.TimeoutExpired:
                timed_out = True
                os.killpg(p.pid, signal.SIGKILL)
                rc = p.wait()
        rec['end_utc'] = utc()
        rec['wall_seconds'] = round(time.time() - t0, 1)
        rec['exit_code'] = rc
        rec['timed_out'] = timed_out
        h1, ok1 = prereg_ok()
        rec['prereg_sha_end'], rec['prereg_ok_end'] = h1, ok1
        if phase == 'finish':
            missing = []
            for src, dst in (('bracket.csv', 'bracket.csv'), ('checks.csv', 'checks.csv'), ('summary.txt', 'summary.txt'),
                             ('SHA256SUMS.txt', 'scratch_hashes.txt')):
                s = os.path.join(env['B4K3C_OUT'], src)
                if os.path.exists(s):
                    shutil.copyfile(s, os.path.join(REC, dst))
                else:
                    missing.append(src)
            rec['missing_outputs'] = missing
    runs.append(rec)
    with open(rp, 'w') as f:
        json.dump(runs, f, indent=1)
        f.write('\n')
    print(json.dumps(rec))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
