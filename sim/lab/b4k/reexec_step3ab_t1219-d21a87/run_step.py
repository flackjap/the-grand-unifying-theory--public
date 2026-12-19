#!/usr/bin/env python3
"""Re-execution driver for B4k steps 3a/3b (task t1219-d21a87).  Stdlib only.

Usage (from the repository root, ONE command per step, never concurrently):
    python3 -I sim/lab/b4k/reexec_step3ab_t1219-d21a87/run_step.py 3a
    python3 -I sim/lab/b4k/reexec_step3ab_t1219-d21a87/run_step.py 3b

What it does (PREREG.md E1-E6):
  1. builds a fresh scratch working copy  $LAB_SCRATCH/reexec_t1219/wc_<step>/  holding copies of  sim/, data/lab/b4s/,
     data/lab/b4k/ (WITHOUT the step's own output directory, so every output is regenerated) and
     research/track-b/B4k-krein-index/ (the runner checks its frozen PREREG SHA-256 there);
  2. runs the committed runner unchanged, `sh sim/lab/b4k/run_step3.sh` or `sh sim/lab/b4k/run_step3b.sh`, with the
     working copy as cwd, LAB_SCRATCH and TMPDIR pointing inside it, in its own process group, with a hard 1200 s kill;
  3. copies the regenerated outputs (results.csv, checks.csv, summary.txt, bracket.csv, [dual_tolerance.csv],
     SHA256SUMS.txt) and the runner stdout into  data/lab/b4k/reexec_step3ab-t1219-d21a87/step<step>/  and records the
     run (UTC start/end, wall seconds, exit code, timed_out) in runs.json there.
Committed files are never written: the working copy is the only place the runner writes.
"""
import json, os, shutil, signal, subprocess, sys, time, datetime

CAP = 1200.0
ROOT = os.getcwd()
OUTROOT = os.path.join(ROOT, 'data/lab/b4k/reexec_step3ab-t1219-d21a87')
STEPS = {
    '3a': ('sim/lab/b4k/run_step3.sh', 'data/lab/b4k/step3', ['results.csv', 'checks.csv', 'summary.txt', 'bracket.csv', 'SHA256SUMS.txt']),
    '3b': ('sim/lab/b4k/run_step3b.sh', 'data/lab/b4k/step3b',
           ['results.csv', 'checks.csv', 'summary.txt', 'bracket.csv', 'dual_tolerance.csv', 'SHA256SUMS.txt']),
}


def utc():
    return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def main(step):
    runner, outrel, files = STEPS[step]
    scr = os.environ.get('LAB_SCRATCH') or os.path.join(ROOT, 'data/lab/scratch')
    wc = os.path.join(scr, 'reexec_t1219', 'wc_' + step)
    if os.path.exists(wc):
        shutil.rmtree(wc)
    os.makedirs(wc)
    shutil.copytree('sim', os.path.join(wc, 'sim'))
    shutil.copytree('data/lab/b4s', os.path.join(wc, 'data/lab/b4s'))
    shutil.copytree('data/lab/b4k', os.path.join(wc, 'data/lab/b4k'),
                    ignore=shutil.ignore_patterns('reexec_step3ab-t1219-d21a87'))
    shutil.rmtree(os.path.join(wc, outrel))            # the step's own outputs must be regenerated
    shutil.copytree('research/track-b/B4k-krein-index', os.path.join(wc, 'research/track-b/B4k-krein-index'))
    env = dict(os.environ)
    env['LAB_SCRATCH'] = os.path.join(wc, 'scratch')
    env['TMPDIR'] = os.path.join(wc, 'tmp')
    for k in ('B4K3_OUT', 'B4K3_SCRATCH', 'B4K3B_OUT', 'B4K3B_SCRATCH'):
        env.pop(k, None)
    os.makedirs(env['LAB_SCRATCH']); os.makedirs(env['TMPDIR'])
    outdir = os.path.join(OUTROOT, 'step' + step)
    os.makedirs(outdir, exist_ok=True)
    logp = os.path.join(outdir, 'runner_stdout.txt')
    rec = {'step': step, 'command': 'sh ' + runner, 'cwd': 'scratch working copy $LAB_SCRATCH/reexec_t1219/wc_' + step,
           'cap_seconds': CAP, 'start_utc': utc()}
    t0 = time.time()
    timed_out = False
    with open(logp, 'w') as lg:
        p = subprocess.Popen(['sh', runner], cwd=wc, env=env, stdout=lg, stderr=subprocess.STDOUT, start_new_session=True)
        try:
            rc = p.wait(timeout=CAP)
        except subprocess.TimeoutExpired:
            timed_out = True
            os.killpg(p.pid, signal.SIGKILL)
            rc = p.wait()
    rec['end_utc'] = utc()
    rec['wall_seconds'] = round(time.time() - t0, 1)
    rec['exit_code'] = rc
    rec['timed_out'] = timed_out
    missing = []
    for f in files:
        src = os.path.join(wc, outrel, f)
        if os.path.exists(src):
            shutil.copyfile(src, os.path.join(outdir, f))
        else:
            missing.append(f)
    rec['missing_outputs'] = missing
    rp = os.path.join(OUTROOT, 'runs.json')
    runs = json.load(open(rp)) if os.path.exists(rp) else []
    runs = [r for r in runs if r['step'] != step] + [rec]
    with open(rp, 'w') as f:
        json.dump(sorted(runs, key=lambda r: r['step']), f, indent=1)
        f.write('\n')
    print(json.dumps(rec))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
