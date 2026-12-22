#!/usr/bin/env python3
"""Thin re-execution driver for B4k step 3c, bracket #B only (task t1222-5d975e, PREREG.md Q1).  Stdlib only.

From the repository root, in this order (B is the single background command; never concurrent):
    python3 -I sim/lab/b4k/reexec_step3c_b_t1222-5d975e/run_phase.py check before
    python3 -I sim/lab/b4k/reexec_step3c_b_t1222-5d975e/run_phase.py prep      # sh sim/lab/b4k/run_step3c.sh prep, cap 300 s
    python3 -I sim/lab/b4k/reexec_step3c_b_t1222-5d975e/run_phase.py B         # committed certify_step3c.bracket(scr,'B'),
                                                                               # KILL_S overridden to 1500 s, outer cap 1620 s
    python3 -I sim/lab/b4k/reexec_step3c_b_t1222-5d975e/run_phase.py finish    # sh sim/lab/b4k/run_step3c.sh finish, cap 300 s
    python3 -I sim/lab/b4k/reexec_step3c_b_t1222-5d975e/run_phase.py check after
No committed file under sim/lab/b4k/ is edited: phase B imports certify_step3c unchanged and only rebinds its KILL_S constant.
"""
import datetime, glob, hashlib, json, os, shutil, signal, subprocess, sys, time

KILL_S_OVERRIDE = 1500.0                      # PREREG Q1 (committed value 570.0)
CAPS = {'prep': 300.0, 'B': 1620.0, 'finish': 300.0}
ORDER = ['check_before', 'prep', 'B', 'finish', 'check_after']
EXPORT_B = ('k0_export_w300_r60_h01.txt', 'cf2ca27fe3f14e3a9916aab3bd66d2f42e3b4df5946081b136b98e5de27cdb01')
ROOT = os.getcwd()
PRE = 'research/track-b/B4k-krein-index/reexec-step3c-b-t1222-5d975e/PREREG.md'
PRE_SHA = 'research/track-b/B4k-krein-index/reexec-step3c-b-t1222-5d975e/PREREG.sha256.txt'
REC = 'data/lab/b4k/reexec_step3c_b-t1222-5d975e'
ARCH = 'data/lab/b4k/step3c'
B4K = 'sim/lab/b4k'


def utc():
    return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def prereg_ok():
    h = sha(PRE)
    return h, h == open(PRE_SHA).read().split()[0]


def load():
    return subprocess.run(['sysctl', '-n', 'vm.loadavg'], capture_output=True, text=True).stdout.strip()


def paths():
    base = os.path.join(os.environ.get('LAB_SCRATCH') or os.path.join(ROOT, 'data/lab/scratch'), 'reexec_t1222')
    d = {k: os.path.join(base, k) for k in ('out', 'scr', 'tmp')}
    for v in d.values():
        os.makedirs(v, exist_ok=True)
    return d


def env_for(d):
    env = dict(os.environ)
    env.update({'B4K3C_OUT': d['out'], 'B4K3C_SCRATCH': d['scr'], 'TMPDIR': d['tmp']})
    return env


def check(which):
    """PREREG Q2: archive (first three lines of SHA256SUMS.txt) and committed top-level sim/lab/b4k code."""
    lines = open(os.path.join(ARCH, 'SHA256SUMS.txt')).read().splitlines()[:3]
    p = subprocess.run(['shasum', '-a', '256', '-c'], cwd=ARCH, input='\n'.join(lines) + '\n', capture_output=True, text=True)
    with open(os.path.join(REC, 'archive_check_%s.txt' % which), 'w') as f:
        f.write(p.stdout + p.stderr + 'exit %d\n' % p.returncode)
    files = sorted(glob.glob(os.path.join(B4K, '*.py')) + glob.glob(os.path.join(B4K, '*.cpp')) + glob.glob(os.path.join(B4K, '*.sh')))
    pyc = os.path.isdir(os.path.join(B4K, '__pycache__'))
    with open(os.path.join(REC, 'code_check_%s.txt' % which), 'w') as f:
        for fn in files:
            f.write('%s  %s\n' % (sha(fn), fn))
        f.write('__pycache__ present in %s: %s\n' % (B4K, pyc))
    return p.returncode == 0 and p.stdout.count(': OK') == 3, {'archive_exit': p.returncode, 'pycache': pyc}


def child_B(scr):
    """Runs inside the capped process group.  Repeats run_step3c.sh's own A|B checks, then the committed bracket()."""
    pre3 = 'research/track-b/B4k-krein-index/PREREG_STEP3C.md'
    rec3 = open('research/track-b/B4k-krein-index/PREREG_STEP3C.sha256.txt').read().split()[0]
    h = sha(pre3)
    if h != rec3:
        print('PREREG_STEP3C SHA256 %s != recorded %s: CHANGED, refusing to run' % (h, rec3))
        return 2
    print('PREREG_STEP3C SHA256 %s = recorded value: UNCHANGED' % h)
    assert os.environ.get('VECLIB_MAXIMUM_THREADS') == '1' and os.environ.get('OMP_NUM_THREADS') == '1'
    sys.path.insert(0, os.path.join(ROOT, B4K))
    import certify_step3c as c3                # committed module, unchanged
    print('KILL_S committed %.1f -> runtime override %.1f' % (c3.KILL_S, KILL_S_OVERRIDE), flush=True)
    c3.KILL_S = KILL_S_OVERRIDE
    t0 = time.time()
    rc = c3.bracket(scr, 'B')
    print('RUNTIME step=B %ds (exit %s)' % (int(time.time() - t0), rc))
    return rc


def gate_B(scr):
    try:
        g = json.load(open(os.path.join(scr, 'gate.json')))
    except Exception as e:  # noqa: BLE001
        return 'gate.json unreadable: %s' % e
    p = os.path.join(scr, EXPORT_B[0])
    if not g.get('selftest'):
        return 'pencil self-test FAIL'
    if not g['endpoints'].get('B'):
        return 'end points differ from PREREG P2'
    if not g['export']['B']['match'] or not os.path.exists(p) or sha(p) != EXPORT_B[1]:
        return 'matrix gate MISMATCH (export SHA-256 != cf2ca27f...db01)'
    return ''


def main(argv):
    phase = argv[0]
    if phase == '_child_B':
        return child_B(argv[1])
    if phase == 'check':
        phase = 'check_' + argv[1]
    if phase not in ORDER:
        sys.exit('phase must be one of %s' % ORDER)
    rp = os.path.join(REC, 'runs.json')
    runs = json.load(open(rp)) if os.path.exists(rp) else []
    done = [r['phase'] for r in runs]
    if done != ORDER[:ORDER.index(phase)]:
        sys.exit('refusing: phases recorded so far %s; %s must follow exactly %s' % (done, phase, ORDER[:ORDER.index(phase)]))
    d = paths()
    h0, ok0 = prereg_ok()
    rec = {'phase': phase, 'prereg_sha_start': h0, 'prereg_ok_start': ok0, 'load_before': load(), 'start_utc': utc()}
    t0 = time.time()
    if phase.startswith('check_'):
        ok, info = check(phase[6:])
        rec.update({'command': 'shasum -a 256 -c (archive) + sha256 of sim/lab/b4k/*.py,*.cpp,*.sh', 'check_ok': ok, **info,
                    'exit_code': 0, 'timed_out': False})
    elif not ok0:
        rec.update({'not_started': 'PREREG hash mismatch', 'exit_code': None, 'timed_out': False})
    else:
        env = env_for(d)
        rec['overrides'] = {'B4K3C_OUT': '$LAB_SCRATCH/reexec_t1222/out', 'B4K3C_SCRATCH': '$LAB_SCRATCH/reexec_t1222/scr',
                            'TMPDIR': '$LAB_SCRATCH/reexec_t1222/tmp'}
        rec['cap_seconds'] = CAPS[phase]
        reason = ''
        if phase == 'B':
            env.update({'VECLIB_MAXIMUM_THREADS': '1', 'OMP_NUM_THREADS': '1'})
            cmd = [sys.executable, '-IB', os.path.abspath(__file__), '_child_B', d['scr']]
            rec['command'] = ('python3 -IB run_phase.py _child_B <scr>: import sim/lab/b4k/certify_step3c.py (unchanged), '
                              'KILL_S=%.1f, bracket(scr, "B")' % KILL_S_OVERRIDE)
            rec['kill_s_override'] = KILL_S_OVERRIDE
            reason = gate_B(d['scr'])
            rec['export_gate_B'] = reason or 'PASS (gate.json selftest/endpoints/match true; export SHA-256 = cf2ca27f...db01)'
        else:
            cmd = ['sh', 'sim/lab/b4k/run_step3c.sh', phase]
            rec['command'] = 'sh sim/lab/b4k/run_step3c.sh ' + phase
        if reason:
            rec.update({'not_started': 'export gate: ' + reason, 'exit_code': None, 'timed_out': False})
        else:
            timed_out = False
            with open(os.path.join(REC, 'stdout_%s.txt' % phase), 'w') as lg:
                p = subprocess.Popen(cmd, cwd=ROOT, env=env, stdout=lg, stderr=subprocess.STDOUT, start_new_session=True)
                try:
                    rc = p.wait(timeout=CAPS[phase])
                except subprocess.TimeoutExpired:
                    timed_out = True
                    os.killpg(p.pid, signal.SIGKILL)
                    rc = p.wait()
            rec.update({'exit_code': rc, 'timed_out': timed_out})
            if phase == 'prep':
                tc = subprocess.run('date -u +date_utc\\ %Y-%m-%dT%H:%M:%SZ; uname -a; sw_vers; echo hw.ncpu $(sysctl -n hw.ncpu); '
                                    'sysctl -n machdep.cpu.brand_string; g++ --version 2>&1; python3 --version; '
                                    'echo "LAPACK: macOS Accelerate framework (run_step3c.sh on Darwin)"',
                                    shell=True, capture_output=True, text=True, env=env)
                open(os.path.join(REC, 'toolchain.txt'), 'w').write(tc.stdout)
            if phase == 'finish':
                missing = []
                for src, dst in (('bracket.csv', 'bracket.csv'), ('checks.csv', 'checks.csv'), ('summary.txt', 'summary.txt'),
                                 ('SHA256SUMS.txt', 'scratch_hashes.txt')):
                    s = os.path.join(d['out'], src)
                    if os.path.exists(s):
                        shutil.copyfile(s, os.path.join(REC, dst))
                    else:
                        missing.append(src)
                rec['missing_outputs'] = missing
    rec['end_utc'] = utc()
    rec['wall_seconds'] = round(time.time() - t0, 1)
    h1, ok1 = prereg_ok()
    rec.update({'prereg_sha_end': h1, 'prereg_ok_end': ok1, 'load_after': load()})
    runs.append(rec)
    with open(rp, 'w') as f:
        json.dump(runs, f, indent=1)
        f.write('\n')
    print(json.dumps(rec))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
