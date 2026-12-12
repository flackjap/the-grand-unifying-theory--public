"""B4k step 3c: pre-registered exact brackets of the T0-forced positive real eigenvalue at (0.90,0.1,60) [#A] and (0.30,0.1,60) [#B],
N=599, on re-exports gated to be bit-identical (SHA256) to the step-3b exports.  Pre-registration:
research/track-b/B4k-krein-index/PREREG_STEP3C.md (hash in PREREG_STEP3C.sha256.txt, checked by run_step3c.sh).
Thin driver only: export_k0 (C++), certify_step2.pencil_selftest / bracket_jobs / peval / bracket_summary are used UNCHANGED.
Python stdlib only.  Run with python3 -IB from the repository root (normally via sim/lab/b4k/run_step3c.sh).

  prep    <scratch> <build>            end-point check vs PREREG P2, pencil self-test, exports, matrix gate -> <scratch>/gate.json
  bracket <scratch> <A|B>              lo and hi peval in parallel (2 workers), hard kill at 570 s -> <scratch>/eval_<tag>_<lo|hi>.json
  finish  <scratch> <outdir>           P5 decision table -> bracket.csv, checks.csv, summary.txt
"""
import json
import os
import subprocess
import sys
import time

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from certify_step2 import pencil_selftest, bracket_jobs, bracket_summary, BRACKET, LAM_BITS  # noqa: E402  (unchanged)
from certify_step3 import tag3, sha256  # noqa: E402  (unchanged)

KILL_S = 570.0
# PREREG_STEP3C P1/P2/P3 (frozen values from data/lab/b4k/step3b/results.csv and SHA256SUMS.txt)
SET = {
    'A': dict(w=0.90, h=0.1, R=60.0, pred='3.572901e-08', nfl=1, nonsing=True, dg_type='IMAG', dg_mag='4.646556e-08',
              sha='1b14b1d4744066720fa432cc64bc16abbf48eefd446dcb6e6ebdb7213c71181c',
              lo='0x1.2fc0000000000p-25', hi='0x1.3600000000000p-25'),
    'B': dict(w=0.30, h=0.1, R=60.0, pred='5.377382e-08', nfl=1, nonsing=True, dg_type='REAL', dg_mag='1.320616e-07',
              sha='cf2ca27fe3f14e3a9916aab3bd66d2f42e3b4df5946081b136b98e5de27cdb01',
              lo='0x1.c940000000000p-25', hi='0x1.d2a0000000000p-25'),
}


def tag(k):
    s = SET[k]
    return tag3(s['w'], s['h'], s['R'])


def export_path(scr, k):
    return os.path.join(scr, 'k0_export_%s.txt' % tag(k))


def rec_of(k):
    s = SET[k]
    return {'tag': tag(k), 'omega': s['w'], 'r_max': s['R'], 'N': 599,
            'floating_pair': {'n_K0fl': s['nfl'], 'pred_mag': float(s['pred']), 'K0fl_nonsingular_certified': s['nonsing'],
                              'A': {'mag': float(s['dg_mag']), 'type': s['dg_type']}}}


def endpoints_ok(k):
    jobs = {n: (l, kind) for (n, l, kind) in bracket_jobs(rec_of(k))}
    s = SET[k]
    return (BRACKET == 1.01 and LAM_BITS == 12 and set(jobs) == {'lo', 'hi'} and float.hex(jobs['lo'][0]) == s['lo']
            and float.hex(jobs['hi'][0]) == s['hi'] and jobs['lo'][1] == 'real' and jobs['hi'][1] == 'real')


def prep(scr, build):
    os.makedirs(scr, exist_ok=True)
    g = {'endpoints': {}, 'selftest': None, 'selftest_lines': [], 'export': {}}
    for k in SET:
        g['endpoints'][k] = endpoints_ok(k)
        print('ENDPOINTS #%s %s: bracket_jobs reproduces PREREG P2 hex end points: %s' % (k, tag(k), 'OK' if g['endpoints'][k] else 'MISMATCH'))
    ok, lines = pencil_selftest()
    g['selftest'], g['selftest_lines'] = ok, lines
    for x in lines:
        print(x)
    for k in SET:
        s, p = SET[k], export_path(scr, k)
        t = time.time()
        rc = subprocess.call([os.path.join(build, 'export_k0'), repr(s['w']), repr(s['h']), '%g' % s['R'], p],
                             stdout=open(os.path.join(scr, 'export_%s.log' % tag(k)), 'w'), stderr=subprocess.STDOUT)
        h = sha256(p) if (rc == 0 and os.path.exists(p)) else ''
        g['export'][k] = {'rc': rc, 'sha': h, 'match': h == s['sha'], 'seconds': time.time() - t}
        print('MATRIX GATE #%s %s: re-export SHA256 %s vs step-3b %s -> %s (export rc %d, %.1f s)' % (
            k, tag(k), h or 'none', s['sha'], 'MATCH' if h == s['sha'] else 'MISMATCH', rc, time.time() - t))
    json.dump(g, open(os.path.join(scr, 'gate.json'), 'w'), indent=1)
    return 0


def bracket(scr, k):
    g = json.load(open(os.path.join(scr, 'gate.json')))
    s = SET[k]
    reason = ''
    if not g['selftest']:
        reason = 'pencil self-test FAIL'
    elif not g['endpoints'][k]:
        reason = 'end points differ from PREREG P2'
    elif not g['export'][k]['match'] or sha256(export_path(scr, k)) != s['sha']:
        reason = 'matrix gate MISMATCH'
    if reason:
        for n in ('lo', 'hi'):
            json.dump({'n_neg': None, 'note': 'NOT RUN: ' + reason}, open(os.path.join(scr, 'eval_%s_%s.json' % (tag(k), n)), 'w'))
        print('BRACKET #%s NOT RUN: %s' % (k, reason))
        return 0
    procs = {}
    t0 = time.time()
    for n in ('lo', 'hi'):
        out = os.path.join(scr, 'peval_%s_%s.json' % (tag(k), n))
        if os.path.exists(out):
            os.remove(out)
        lg = open(os.path.join(scr, 'peval_%s_%s.log' % (tag(k), n)), 'w')
        cmd = [sys.executable, '-IB', os.path.join(HERE, 'certify_step2.py'), 'peval', export_path(scr, k), s[n], 'real', out]
        procs[n] = (subprocess.Popen(cmd, stdout=lg, stderr=subprocess.STDOUT), lg, out)
        print('start peval #%s %s %s lam=%s' % (k, tag(k), n, s[n]), flush=True)
    res = {}
    for n, (p, lg, out) in procs.items():
        try:
            p.wait(timeout=max(1.0, KILL_S - (time.time() - t0)))
        except subprocess.TimeoutExpired:
            p.kill()
            p.wait()
        lg.close()
        wall = time.time() - t0
        if p.returncode == 0 and os.path.exists(out):
            r = json.load(open(out))
            r['note'] = ''
        else:
            r = {'n_neg': None, 'sign_detQ': None, 'seconds': wall,
                 'note': 'NOT RUN (operational): %s' % ('killed at %.0f s hard limit' % KILL_S if wall >= KILL_S - 1 else 'exit code %s' % p.returncode)}
        res[n] = r
        json.dump(r, open(os.path.join(scr, 'eval_%s_%s.json' % (tag(k), n)), 'w'))
        print('done peval #%s %s: n_neg=%s sign_detQ=%s seconds=%.1f %s' % (k, n, r.get('n_neg'), r.get('sign_detQ'), r.get('seconds', -1), r['note']), flush=True)
    return 0


def decide(k, ev):
    """PREREG_STEP3C P5.  Returns (outcome, dgeev_test, statement)."""
    lo, hi = ev.get('lo', {}), ev.get('hi', {})
    m = float(SET[k]['dg_mag'])
    llo, lhi = float.fromhex(SET[k]['lo']), float.fromhex(SET[k]['hi'])
    if 'NOT RUN' in (lo.get('note', '') + hi.get('note', '')):
        return 'NOT RUN (operational)', 'UNDECIDABLE', 'NOT RUN: %s | %s' % (lo.get('note', ''), hi.get('note', ''))
    a, b = lo.get('sign_detQ'), hi.get('sign_detQ')
    if a is None or b is None:
        return 'NOT INTERPRETABLE', 'UNDECIDABLE', 'n_neg None (zero leading minor) at lo/hi: %s/%s' % (lo.get('n_neg'), hi.get('n_neg'))
    if (a, b) == (-1, 1):
        bs = bracket_summary(rec_of(k), ev)
        assert bs['certified']
        return 'CERTIFIED', ('OUTSIDE' if bs['dgeev_outside'] else 'INSIDE'), bs['statement']
    if (a, b) == (-1, -1):
        return 'ABOVE HI', ('UNDECIDABLE' if m > lhi else 'OUTSIDE'), 'one-sided (PREREG P4): lambda* > %.6e; NOT a certification' % lhi
    if (a, b) == (1, 1):
        return 'BELOW LO', ('OUTSIDE' if m >= llo else 'UNDECIDABLE'), 'one-sided (PREREG P4): lambda* < %.6e; NOT a certification' % llo
    return 'NOT INTERPRETABLE', 'UNDECIDABLE', 'sign pattern (+1,-1) contradicts the P4 premises'


def finish(scr, outdir):
    os.makedirs(outdir, exist_ok=True)
    g = json.load(open(os.path.join(scr, 'gate.json')))
    bl = ['setting,omega,h,r_max,N,n_K0fl,pred_mag,lam_lo,lam_hi,lam_lo_hex,lam_hi_hex,n_neg_lo,n_neg_hi,signdetQ_lo,signdetQ_hi,outcome,'
          'dgeev_mag,dgeev_type,dgeev_vs_location,seconds_lo,seconds_hi,note,statement']
    ck = ['check,setting,value,reference,result']
    S = ['B4k step 3c (PREREG_STEP3C.md): exact brackets at (0.90,0.1,60) [#A] and (0.30,0.1,60) [#B], l=0, N=599; '
         'BRACKET=%s LAM_BITS=%d; changes no verdict; the step-3b rule (a) FAIL at (0.90,0.1,60) stays counted as a FAIL' % (BRACKET, LAM_BITS)]
    ck.append('pencil self-test (unchanged certify_step2.pencil_selftest),all,"%s",PASS,%s' % (
        ' | '.join(g['selftest_lines']).replace('"', "'"), 'OK' if g['selftest'] else 'FAIL'))
    S.append('PENCIL SELF-TEST: %s' % ('PASS' if g['selftest'] else 'FAIL'))
    for k in SET:
        s, e = SET[k], g['export'][k]
        ck.append('end points = PREREG P2 (unchanged bracket_jobs),%s,"%s/%s",PREREG P2,%s' % (k, s['lo'], s['hi'], 'OK' if g['endpoints'][k] else 'FAIL'))
        ck.append('matrix gate: re-export SHA256 = step-3b,%s,%s,%s,%s' % (k, e['sha'], s['sha'], 'MATCH' if e['match'] else 'MISMATCH'))
        S.append('MATRIX GATE #%s (%.2f,%.1f,%.0f): %s' % (k, s['w'], s['h'], s['R'], 'MATCH' if e['match'] else 'MISMATCH'))
        ev = {}
        for n in ('lo', 'hi'):
            p = os.path.join(scr, 'eval_%s_%s.json' % (tag(k), n))
            ev[n] = json.load(open(p)) if os.path.exists(p) else {'n_neg': None, 'note': 'NOT RUN (operational): no evaluation output'}
        out, dv, st = decide(k, ev)
        lo, hi = ev['lo'], ev['hi']
        bl.append(','.join(str(x) for x in [k, s['w'], s['h'], s['R'], 599, s['nfl'], s['pred'], '%.6e' % float.fromhex(s['lo']),
                                            '%.6e' % float.fromhex(s['hi']), s['lo'], s['hi'], lo.get('n_neg'), hi.get('n_neg'),
                                            lo.get('sign_detQ'), hi.get('sign_detQ'), out, s['dg_mag'], s['dg_type'], dv,
                                            '%.1f' % lo.get('seconds', -1), '%.1f' % hi.get('seconds', -1),
                                            '"%s | %s"' % (lo.get('note', ''), hi.get('note', '')), '"%s"' % st]))
        S.append('BRACKET #%s (%.2f,%.1f,%.0f): lo %s hi %s ; n_neg %s/%s ; sign detQ %s/%s ; seconds %.1f/%.1f -> %s ; dgeev %s |lambda|=%s: %s ; %s' % (
            k, s['w'], s['h'], s['R'], s['lo'], s['hi'], lo.get('n_neg'), hi.get('n_neg'), lo.get('sign_detQ'), hi.get('sign_detQ'),
            lo.get('seconds', -1), hi.get('seconds', -1), out, s['dg_type'], s['dg_mag'], dv, st))
    for name, L in (('bracket.csv', bl), ('checks.csv', ck), ('summary.txt', S)):
        with open(os.path.join(outdir, name), 'w') as f:
            f.write('\n'.join(L) + '\n')
    print('\n'.join(S))
    return 0


if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'prep':
        sys.exit(prep(sys.argv[2], sys.argv[3]))
    if m == 'bracket':
        sys.exit(bracket(sys.argv[2], sys.argv[3]))
    if m == 'finish':
        sys.exit(finish(sys.argv[2], sys.argv[3]))
    sys.exit('unknown mode ' + m)
