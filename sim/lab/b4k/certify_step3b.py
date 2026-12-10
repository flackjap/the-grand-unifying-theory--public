"""B4k step 3b: exact certification at the three remaining h=0.1, r_max=60 l=0 B4s settings (N=599), omega in {0.30, 0.70, 0.90},
plus a PRE-REGISTERED exact bracket of the zero cluster at (0.474, 0.1, 60) on a re-export shown bit-identical (SHA256) to the
step-3a export.  Pre-registration: research/track-b/B4k-krein-index/PREREG_STEP3B.md (frozen before any step-3b computation).
Python stdlib only.  Step-1/2/3a modules are imported UNCHANGED; no earlier file is modified.

Usage (from the repository root; normally called by sim/lab/b4k/run_step3b.sh):
  python3 -I sim/lab/b4k/certify_step3b.py drive <scratch_dir> <build_dir> <b4s_dir> <synthetic_stdout.txt> <out_dir> <t0_epoch> <prereg_line>
Certification of one setting is `certify_step3.py one` (unchanged); bracket evaluations are `certify_step2.py peval` (unchanged).
"""
import csv
import json
import os
import subprocess
import sys
import time
from collections import Counter

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import certify_step3 as s3  # noqa: E402  (step 3a, unchanged)
from certify_step3 import (gate1, gate2, row_values, csv_line, sha256, tag3, notrun, COLS, REG)  # noqa: E402
from certify_step2 import (pencil_selftest, parse_dgeev, cluster_type, dyadic_out, bracket_summary, half_ulp_printed,  # noqa: E402
                           BRACKET, LAM_BITS, WORKERS, START_CUT_S, KILL_AT_S)

# ---- pre-registered settings (PREREG_STEP3B S1)
SETTINGS = [(1, 0.30, 0.1, 60.0), (2, 0.70, 0.1, 60.0), (3, 0.90, 0.1, 60.0)]
BR = (0.474, 0.1, 60.0)                                   # bracket setting (step-3a #5), not a step-3b verdict
BR_EXPORT_SHA = '8f842b77c3b486d5976c9ba6e047e3a664e6c1bd341d8c26897b88f5f99b5aa5'   # data/lab/b4k/step3/SHA256SUMS.txt
BR_DGEEV_SHA = 'fa36d167c6766e72bb906ee8e32caa836fa7cf394fc26199a86a2965e08ad22e'    # idem (secondary)
BR_PRED_MAG = 6.187740e-08          # step-3a results.csv row (0.474,60.0), column pred_mag, as printed (PREREG_STEP3B S5)
BR_NK0FL, BR_NONSING = 1, True      # step-3a results.csv row (0.474,60.0): n_K0fl=1, K0fl_nonsingular=True (exact, same bits)
BR_T399 = 164.6                     # max step-3a bracket endpoint wall time at N=399 (data/lab/b4k/step3/bracket.csv)
BR_PROJ = 1.25 * BR_T399 * (599.0 / 399.0) ** 3.5         # S6 projection for one N=599 endpoint (~853 s)
COLS3B = COLS + ['setting_no', 'stored_n_neg_K', 'prestated_outcome', 'export_sha256']


def prestated(rec):
    """PREREG_STEP3B S0.4 outcome classes (generic)."""
    fp = rec.get('floating_pair', {})
    if rec.get('status') != 'RUN':
        return 'n/a (not run)'
    nfl, ns, npr = fp.get('n_K0fl'), fp.get('K0fl_nonsingular_certified'), fp.get('A', {}).get('n_posreal')
    sn = rec.get('stored', {}).get('n_neg_K')
    agree = 'exact n = stored n_neg_K' if (nfl is not None and str(nfl) == str(sn)) else 'exact n != stored n_neg_K=%s (stored dsyev count unreliable)' % sn
    if not ns:
        return '(P4) not certified nonsingular: rules (a)/(a\') not applicable'
    if nfl % 2 == 1:
        return ('(P1) n odd, dgeev has positive real eigenvalue: RULE (a) PASS' if npr >= 1 else
                '(P2) n odd, no positive real dgeev eigenvalue: RULE (a) FAIL') + ' ; ' + agree
    return '(P3) n even: rule (a) N/A, (a\') %s' % ('FAIL(a\')' if npr % 2 == 1 else 'consistent') + ' ; ' + agree


def step3a_row5():
    with open('data/lab/b4k/step3/results.csv', newline='') as f:
        rows = list(csv.reader(f))
    head = rows[0]
    return next((dict(zip(head, r)) for r in rows[1:] if r[0] == '0.474' and r[1] == '60.0'), None)


def drive(scratch, build, b4s_dir, syn, outdir, t0, prereg_line):
    here3 = os.path.abspath(s3.__file__)
    step2_here = os.path.join(os.path.dirname(here3), 'certify_step2.py')
    el = lambda: time.time() - t0
    log = []

    def say(s):
        print(s, flush=True)
        log.append(s)
    say(prereg_line)
    synA = 'SYNTHETIC batch A(preregistered,binding) result: PASS' in open(syn).read()
    say('GATE synthetic control batch A: %s' % ('PASS' if synA else 'FAIL'))
    g1_ok, g1_line, g1_notes = gate1()
    say(g1_line)
    for x in g1_notes:
        say('  ' + x)
    st_ok, st_lines = pencil_selftest()
    for x in st_lines:
        say(x)
    # ---- G2 regression (unchanged from step 3a; sequential, foreground)
    w, h, R = REG
    rt = tag3(w, h, R)
    rexp, rdg, rjs = [os.path.join(scratch, x % rt) for x in ('k0_export_%s.txt', 'dgeev_%s.txt', 'cert_%s.json')]
    reg_rec, reg_sha = None, ''
    rc = subprocess.call([os.path.join(build, 'export_k0'), repr(w), repr(h), '%g' % R, rexp],
                         stdout=open(os.path.join(scratch, 'export_%s.log' % rt), 'w'), stderr=subprocess.STDOUT)
    if rc == 0:
        reg_sha = sha256(rexp)
        rc = subprocess.call([os.path.join(build, 'floating_split'), rexp, rdg],
                             stdout=open(os.path.join(scratch, 'dgeev_%s.log' % rt), 'w'), stderr=subprocess.STDOUT)
    if rc == 0:
        rc = subprocess.call([sys.executable, '-I', here3, 'one', rexp, rdg, b4s_dir, syn, '-', rjs],
                             stdout=open(os.path.join(scratch, 'certify_%s.log' % rt), 'w'), stderr=subprocess.STDOUT)
    if rc == 0 and os.path.exists(rjs):
        reg_rec = json.load(open(rjs))
    g2_ok, g2_lines, g2_detail = gate2(reg_rec, reg_sha, 'data/lab/b4k/step2/results.csv')
    for x in g2_lines:
        say(x)
    say('GATES G1/G2 done at elapsed %.0f s: G1 %s, G2 %s' % (el(), 'PASS' if g1_ok else 'FAIL', 'PASS' if g2_ok else 'FAIL'))
    gate_path = os.path.join(scratch, 'gate.json')
    json.dump({'G1': g1_ok, 'G2': g2_ok}, open(gate_path, 'w'))
    # ---- worker pool
    sett = {no: (w, h, R) for (no, w, h, R) in SETTINGS}
    sett[0] = BR
    files = {no: [os.path.join(scratch, x % tag3(*sett[no])) for x in ('k0_export_%s.txt', 'dgeev_%s.txt', 'cert_%s.json')] for no in sett}
    exp_state, recs, cert_started = {}, {}, set()
    queue = [('exp', no, None) for no in (0, 1, 2, 3)]          # S6 order: reproduction export first
    br = {'decision': None, 'evals': {}, 'repro_sha': '', 'repro_dgeev_sha': '', 'reason': ''}
    row5 = step3a_row5()
    running = []
    br_pending = []
    while True:
        e = el()
        if e >= KILL_AT_S and running:
            for (job, p, lg, ts) in running:
                p.terminate()
                p.wait()
                lg.close()
                kind, no, extra = job
                if kind == 'cert':
                    recs[no] = notrun(no, *sett[no], 'terminated at the runtime cap (elapsed %.0f s)' % e)
                elif kind == 'exp':
                    exp_state[no] = 'fail'
                else:
                    br['evals'][extra[0]] = {'n_neg': None, 'note': 'terminated at the runtime cap (elapsed %.0f s)' % e}
            running = []
        # bracket decision (S5/S6): once the reproduction export + dgeev is finished
        if br['decision'] is None and exp_state.get(0) is not None:
            exp0, dg0 = files[0][0], files[0][1]
            if exp_state[0] == 'ok':
                br['repro_sha'] = sha256(exp0)
                br['repro_dgeev_sha'] = sha256(dg0)
            hash_ok = br['repro_sha'] == BR_EXPORT_SHA
            row_ok = row5 is not None and row5.get('n_K0fl') == str(BR_NK0FL) and row5.get('K0fl_nonsingular') == 'True' \
                and row5.get('pred_mag') == '%.6e' % BR_PRED_MAG
            proj_ok = el() + BR_PROJ <= START_CUT_S
            say('GATE export reproduction (0.474,0.1,60): SHA256 %s vs step-3a %s -> %s ; dgeev file SHA256 %s vs step-3a %s -> %s (secondary)' % (
                br['repro_sha'][:16] or 'none', BR_EXPORT_SHA[:16], 'MATCH' if hash_ok else 'DIFFER',
                br['repro_dgeev_sha'][:16] or 'none', BR_DGEEV_SHA[:16], 'MATCH' if br['repro_dgeev_sha'] == BR_DGEEV_SHA else 'DIFFER'))
            if not hash_ok:
                br['decision'], br['reason'] = 'NOT RUN', 'reproduced export SHA256 differs from step-3a (or export failed)'
            elif not st_ok:
                br['decision'], br['reason'] = 'NOT RUN', 'pencil premise self-test FAIL'
            elif not row_ok:
                br['decision'], br['reason'] = 'NOT RUN', 'step-3a results row (0.474,60.0) does not carry the pre-registered n_K0fl/nonsingular/pred_mag'
            elif not proj_ok:
                br['decision'], br['reason'] = 'NOT RUN', 'projection %.0f s at elapsed %.0f s exceeds the 1080 s no-new-start bound' % (BR_PROJ, el())
            else:
                br['decision'] = 'GO'
                lo, hi = dyadic_out(BR_PRED_MAG / BRACKET, False), dyadic_out(BR_PRED_MAG * BRACKET, True)
                br_pending = [('bracket', 0, ('lo', lo, 'real')), ('bracket', 0, ('hi', hi, 'real'))]
            say('BRACKET decision at elapsed %.0f s: projected endpoint time %.0f s ; %s%s' % (
                el(), BR_PROJ, br['decision'], (' (' + br['reason'] + ')') if br['reason'] else ''))
        # job selection (S6): exports first, then cert #1 (0.30), bracket lo, bracket hi, cert #2 (0.70), cert #3 (0.90)
        cand = []
        if queue:
            cand.append(queue[0])
        for no in (1, 2, 3):
            if no not in cert_started and no not in recs and exp_state.get(no) == 'ok':
                cand.append(('cert', no, None))
            elif no not in recs and exp_state.get(no) == 'fail':
                recs[no] = notrun(no, *sett[no], 'export or dgeev step failed')
        cand.sort(key=lambda j: {'exp': 0}.get(j[0], 0) if j[0] == 'exp' else {1: 1, 2: 4, 3: 5}[j[1]])
        if br_pending:
            ordered = []
            for j in cand:
                if j[0] == 'exp':
                    ordered.append(j)
            certs = [j for j in cand if j[0] == 'cert']
            c1 = [j for j in certs if j[1] == 1]
            rest = [j for j in certs if j[1] != 1]
            ordered += c1 + list(br_pending) + rest
            cand = ordered
        while len(running) < WORKERS and cand:
            job = cand.pop(0)
            kind, no, extra = job
            if kind == 'exp':
                queue.pop(0)
            elif kind == 'bracket':
                br_pending.remove(job)
            w, h, R = sett[no]
            tg = tag3(w, h, R)
            exp, dgf, js = files[no]
            if el() >= START_CUT_S:
                if kind == 'cert':
                    recs[no] = notrun(no, w, h, R, 'not started: elapsed >= %.0f s' % START_CUT_S)
                elif kind == 'exp':
                    exp_state[no] = 'fail'
                else:
                    br['evals'][extra[0]] = {'n_neg': None, 'note': 'not started: elapsed >= %.0f s' % START_CUT_S}
                continue
            if kind == 'exp':
                lg = open(os.path.join(scratch, 'export_dgeev_%s.log' % tg), 'w')
                cmd = ['sh', '-c', '"$0" "$1" "$2" "$3" "$4" && "$5" "$4" "$6"', os.path.join(build, 'export_k0'), repr(w), repr(h),
                       '%g' % R, exp, os.path.join(build, 'floating_split'), dgf]
            elif kind == 'cert':
                cert_started.add(no)
                lg = open(os.path.join(scratch, 'certify_%s.log' % tg), 'w')
                cmd = [sys.executable, '-I', here3, 'one', exp, dgf, b4s_dir, syn, gate_path, js]
            else:
                name, lam, pk = extra
                lg = open(os.path.join(scratch, 'bracket_%s_%s.log' % (tg, name)), 'w')
                cmd = [sys.executable, '-I', step2_here, 'peval', exp, float.hex(lam), pk, os.path.join(scratch, 'bracket_%s_%s.json' % (tg, name))]
            say('start %s #%d %s%s at elapsed %.0f s' % (kind, no, tg, '' if extra is None else ' ' + extra[0], el()))
            running.append((job, subprocess.Popen(cmd, stdout=lg, stderr=subprocess.STDOUT), lg, time.time()))
        still = []
        for (job, p, lg, ts) in running:
            if p.poll() is None:
                still.append((job, p, lg, ts))
                continue
            lg.close()
            kind, no, extra = job
            tg = tag3(*sett[no])
            exp, dgf, js = files[no]
            if kind == 'exp':
                exp_state[no] = 'ok' if (p.returncode == 0 and os.path.exists(exp) and os.path.exists(dgf)) else 'fail'
                say('done export+dgeev #%d %s: %s at elapsed %.0f s' % (no, tg, exp_state[no], el()))
            elif kind == 'cert':
                if p.returncode == 0 and os.path.exists(js):
                    recs[no] = json.load(open(js))
                    say('done cert #%d %s after %.0f s wall: %s at elapsed %.0f s' % (no, tg, time.time() - ts, recs[no]['verdict'], el()))
                else:
                    recs[no] = notrun(no, *sett[no], 'certification process exited with code %s' % p.returncode)
            else:
                jsb = os.path.join(scratch, 'bracket_%s_%s.json' % (tg, extra[0]))
                if p.returncode == 0 and os.path.exists(jsb):
                    br['evals'][extra[0]] = json.load(open(jsb))
                else:
                    br['evals'][extra[0]] = {'n_neg': None, 'note': 'exit code %s' % p.returncode}
                say('done bracket %s after %.0f s wall at elapsed %.0f s' % (extra[0], time.time() - ts, el()))
        running = still
        done = (not running and not queue and br['decision'] is not None and not br_pending and all(no in recs for no in (1, 2, 3)))
        if done:
            break
        if not running and el() >= START_CUT_S:
            for no in (1, 2, 3):
                if no not in recs:
                    recs[no] = notrun(no, *sett[no], 'not started: elapsed >= %.0f s' % START_CUT_S)
            for j in br_pending:
                br['evals'][j[2][0]] = {'n_neg': None, 'note': 'not started: elapsed >= %.0f s' % START_CUT_S}
            br_pending = []
            if br['decision'] is None:
                br['decision'], br['reason'] = 'NOT RUN', 'reproduction export not finished before 1080 s'
            break
        time.sleep(0.25)
    write_outputs(recs, files, scratch, outdir, el(), log, g1_line, g2_lines, g2_detail, st_ok, st_lines, synA, reg_sha, exp_state, br, row5)
    return 0


def br_rec(row5, dg0):
    """Minimal record for certify_step2.bracket_summary, from the frozen step-3a row (same exported bits, SHA256-checked)
    and this run's dgeev of the reproduced matrix."""
    dg = parse_dgeev(dg0)
    zs = [(float(dg['A_z%d' % k][0]), float(dg['A_z%d' % k][1])) for k in range(3)]
    valid, typ, mag = cluster_type(*zs)
    return {'tag': tag3(*BR), 'omega': BR[0], 'r_max': BR[2], 'N': 599, 'n_UW': int(row5['n_UW']), 'n_VV_unprojected': int(row5['nVV_unprojected']),
            'floating_pair': {'n_K0fl': BR_NK0FL, 'pred_mag': BR_PRED_MAG, 'K0fl_nonsingular_certified': BR_NONSING,
                              'A': {'mag': mag, 'type': typ, 'n_posreal': int(dg['A_n_posreal'][0])}}}


def write_outputs(recs, files, scratch, outdir, elapsed, log, g1_line, g2_lines, g2_detail, st_ok, st_lines, synA, reg_sha, exp_state, br, row5):
    os.makedirs(outdir, exist_ok=True)
    lines = [','.join(COLS3B)]
    chk = ['setting,omega,h,r_max,check,value,tolerance,result,role']
    dual = ['step,omega,h,r_max,N,verdict,minK_delta,minK_tol_prosp,holds_step1_rule,holds_prospective_rule,reading,minK3_step1_rule,'
            'n_K0fl,rule_a,obs_type_A,stored_type,stored_n_neg_K,minK2_run,minK2_stored']
    for no in (1, 2, 3):
        r = recs[no]
        exp = files[no][0]
        esha = sha256(exp) if exp_state.get(no) == 'ok' and os.path.exists(exp) else ''
        lines.append(csv_line(row_values(r) + [str(no), str(r.get('stored', {}).get('n_neg_K', '')), prestated(r), esha]))
        for x in r.get('checks', []):
            chk.append('%d,%s,%s,%s,"%s","%s","%s",%s,%s' % (no, r['omega'], r['h'], r['r_max'], x[0], x[1], x[2], x[3], x[4]))
        if r['status'] != 'RUN':
            chk.append('%d,%s,%s,%s,"%s","","",FAIL,binding' % (no, r['omega'], r['h'], r['r_max'], r['status']))
            dual.append('3b,%s,%s,%s,%s,UNCERTIFIED (NOT RUN; operational),,,,,,,,,,,,,' % (r['omega'], r['h'], r['r_max'], r['N']))
            continue
        c, fp = r['consistency'], r['floating_pair']
        s1 = c['minK']['delta'] <= 1e-8
        pr = c['minK']['tol'] >= 0 and c['minK']['delta'] <= c['minK']['tol']
        reading = 'both' if (s1 and pr) else 'prospective only' if pr else 'step-1 only' if s1 else 'neither'
        dual.append(','.join(str(x) for x in ['3b', r['omega'], r['h'], r['r_max'], r['N'], r['verdict'], '%.3e' % c['minK']['delta'],
                                                '%.3e' % c['minK']['tol'], 'yes' if s1 else 'no', 'yes' if pr else 'no', reading,
                                                'OK' if c['minK3']['delta'] <= 1e-8 else 'FAIL', fp['n_K0fl'], fp['rule_a'], fp['A']['type'],
                                                fp['stored_type'], r['stored'].get('n_neg_K', ''), c['minK2']['run'], c['minK2']['stored']]))
    chk.append('GATE,,,,"synthetic control batch A (pre-registered) PASS","","",%s,gate-binding' % ('OK' if synA else 'FAIL'))
    chk.append('GATE,,,,"%s","","",%s,gate-binding' % (' | '.join(st_lines).replace('"', "'"), 'OK' if st_ok else 'FAIL'))
    chk.append('G1,,,,"%s","","",%s,gate-binding' % (g1_line.replace('"', "'"), 'OK' if g1_line.endswith('PASS') else 'FAIL'))
    for k, mine, ref, role in g2_detail:
        chk.append('G2,0.7,0.2,40.0,"regression cell %s","%s","step-2 %s",%s,gate-%s' % (k, mine, ref, 'OK' if mine == ref else 'FAIL', role))
    chk.append('G2,0.7,0.2,40.0,"regression export SHA256","%s","%s",%s,gate-binding' % (reg_sha, s3.REG_EXPORT_SHA,
                                                                                       'OK' if reg_sha == s3.REG_EXPORT_SHA else 'FAIL'))
    chk.append('REPRO,0.474,0.1,60.0,"export reproduction: SHA256 of re-export equals step-3a value","%s","%s",%s,gate-binding (bracket only)' % (
        br['repro_sha'], BR_EXPORT_SHA, 'OK' if br['repro_sha'] == BR_EXPORT_SHA else 'FAIL'))
    chk.append('REPRO,0.474,0.1,60.0,"dgeev output file SHA256 equals step-3a value","%s","%s",%s,secondary' % (
        br['repro_dgeev_sha'], BR_DGEEV_SHA, 'OK' if br['repro_dgeev_sha'] == BR_DGEEV_SHA else 'DIFFER'))
    with open(os.path.join(outdir, 'results.csv'), 'w') as f:
        f.write('\n'.join(lines) + '\n')
    with open(os.path.join(outdir, 'checks.csv'), 'w') as f:
        f.write('\n'.join(chk) + '\n')
    with open(os.path.join(outdir, 'dual_tolerance.csv'), 'w') as f:
        f.write('\n'.join(dual) + '\n')
    # ---- bracket
    bl = ['setting,omega,h,r_max,N,n_K0fl,kind,pred_mag,lam_lo,lam_hi,n_neg_lo,n_neg_hi,signdetQ_lo,signdetQ_hi,certified,dgeev_mag,'
          'dgeev_type,dgeev_inside_certified_interval,seconds_lo,seconds_hi,decision,statement']
    bline = 'BRACKET (0.474,0.1,60) [pre-registered, PREREG_STEP3B S5; changes no verdict]: '
    if br['decision'] == 'GO' and os.path.exists(files[0][1]):
        rec = br_rec(row5, files[0][1])
        b = bracket_summary(rec, br['evals'])
        lo, hi = br['evals'].get('lo', {}), br['evals'].get('hi', {})
        inside = '' if not b['certified'] else ('no' if b['dgeev_outside'] else 'yes')
        bl.append(','.join(str(x) for x in ['B', BR[0], BR[1], BR[2], 599, BR_NK0FL, 'real', '%.6e' % BR_PRED_MAG,
                                            '%.6e' % b['lam_lo'] if b['lam_lo'] is not None else '', '%.6e' % b['lam_hi'] if b['lam_hi'] is not None else '',
                                            lo.get('n_neg'), hi.get('n_neg'), lo.get('sign_detQ', ''), hi.get('sign_detQ', ''), b['certified'],
                                            '%.6e' % rec['floating_pair']['A']['mag'], rec['floating_pair']['A']['type'], inside,
                                            '%.1f' % lo.get('seconds', -1), '%.1f' % hi.get('seconds', -1), 'GO', '"%s"' % b['statement']]))
        bline += b['statement'] + ' ; lo/hi n_neg %s/%s sign detQ %s/%s ; seconds %.1f/%.1f' % (
            lo.get('n_neg'), hi.get('n_neg'), lo.get('sign_detQ'), hi.get('sign_detQ'), lo.get('seconds', -1), hi.get('seconds', -1))
        if lo.get('note') or hi.get('note'):
            bline += ' ; notes: %s | %s' % (lo.get('note', ''), hi.get('note', ''))
    else:
        bl.append('B,%s,%s,%s,599,%d,real,%.6e,,,,,,,False,,,,,,NOT RUN,"NOT RUN: %s"' % (BR[0], BR[1], BR[2], BR_NK0FL, BR_PRED_MAG, br['reason']))
        bline += 'NOT RUN (%s)' % br['reason']
    with open(os.path.join(outdir, 'bracket.csv'), 'w') as f:
        f.write('\n'.join(bl) + '\n')
    # ---- summary
    S = ['B4k step 3b (PREREG_STEP3B.md): l=0, h=0.1, r_max=60, N=599; settings #1 (0.30), #2 (0.70), #3 (0.90); '
         'pre-registered bracket at (0.474,0.1,60); verdicts pre-registered and binding; earlier verdicts not re-adjudicated', log[0]]
    S += [x for x in log if x.startswith('GATE')]
    S += st_lines
    for no in (1, 2, 3):
        r = recs[no]
        if r['status'] != 'RUN':
            S.append('SETTING #%d omega=%.3f h=%.1f r_max=%.0f N=%d: %s -> VERDICT UNCERTIFIED (NOT RUN, operational)' % (
                no, r['omega'], r['h'], r['r_max'], r['N'], r['status']))
            continue
        inr, c, fp = r['inertia'], r['consistency'], r['floating_pair']
        S.append('SETTING #%d omega=%.3f h=%.1f r_max=%.0f N=%d: n(K_UW -tau,0,+tau)=%s/%s/%s n(K_VV -tau,0,+tau)=%s/%s/%s eta=%.3e S=%.9e (sign %+d) '
                 '8pihS=%.6f S_dir_rel=%.2e P=%s failed=[%s] -> VERDICT %s' % (
                     no, r['omega'], r['h'], r['r_max'], r['N'], inr['K_UW -tau I']['n_neg'], inr['K_UW']['n_neg'], inr['K_UW +tau I']['n_neg'],
                     inr['K_VV -tau I']['n_neg'], inr['K_VV']['n_neg'], inr['K_VV +tau I']['n_neg'], r['eta'], r['S'] or 0, r['S_sign'] or 0,
                     r['eightpihS'] or 0, r['S_dir_rel'] or -1, r['P_certified'], '; '.join(r['failed_binding_checks']), r['verdict']))
        S.append('  CONSISTENCY minK d=%.3e tol(prospective)=%.3e -> %s ; step-1 rule (1e-8): minK %s ; minK3 d=%.3e tol=%.3e ; bgQ d=%.1e bgC d=%.1e' % (
            c['minK']['delta'], c['minK']['tol'], 'OK' if c['minK']['delta'] <= c['minK']['tol'] else 'FAIL',
            'OK' if c['minK']['delta'] <= 1e-8 else 'FAIL', c['minK3']['delta'], c['minK3']['tol'], c['bg_Q']['delta'], c['bg_C']['delta']))
        A, AT = fp['A'], fp['AT']
        S.append('  FLOATING n(K0fl)=%s nonsingular=%s mu1=%.4e pred=%s |lam|~%.4e ; dgeev(A) cluster %s (%+.4e%+.4ei, %+.4e%+.4ei) |lam|=%.4e '
                 'n_posreal=%d ; dgeev(A^T) %s n_posreal=%d ; rule(a)=%s rule(a\')=%s rule(b)=%s [%s] ; stored=%s (stored n_neg_K=%s) '
                 '(c: vs expected %s, vs this dgeev %s)' % (
                     fp['n_K0fl'], fp['K0fl_nonsingular_certified'], fp['mu1'], fp['pred_type'], fp['pred_mag'] or 0, A['type'],
                     A['z'][0][0], A['z'][0][1], A['z'][1][0], A['z'][1][1], A['mag'], A['n_posreal'], AT['type'], AT['n_posreal'],
                     fp['rule_a'], fp['rule_a_prime'], fp['rule_b'], fp['rule_b_status'], fp['stored_type'], r['stored'].get('n_neg_K'),
                     fp['rule_c_stored_vs_expected'], fp['rule_c_stored_vs_this_dgeev']))
        S.append('  PRESTATED OUTCOME (PREREG_STEP3B S0.4): %s ; cert wall %.1f s' % (prestated(r), r.get('cert_seconds', -1)))
    rl = [recs[no] for no in (1, 2, 3)]
    vc = Counter(r['verdict'] for r in rl)
    S.append('VERDICT TALLY: ' + ', '.join('%s=%d' % (k, vc.get(k, 0)) for k in ('INDEX-ZERO-PROVEN', 'INDEX-MISMATCH', 'UNCERTIFIED'))
             + ' ; of which UNCERTIFIED (NOT RUN, operational)=%d' % sum(1 for r in rl if r['status'] != 'RUN'))
    for key, lab in (('rule_a', 'RULE (a) binding'), ('rule_a_prime', "RULE (a') secondary"), ('rule_b', 'RULE (b) non-binding'),
                     ('rule_c_stored_vs_expected', 'RULE (c) stored vs expected'), ('rule_c_stored_vs_this_dgeev', 'RULE (c) stored vs this dgeev'),
                     ('AT_vs_A_type', 'DIAG dgeev(A^T) vs dgeev(A) type')):
        cc = Counter(r.get('floating_pair', {}).get(key, 'NOT RUN') for r in rl)
        S.append('%s: %s' % (lab, ', '.join('%s=%d' % kv for kv in sorted(cc.items()))))
    S.append(bline)
    S.append('CERTIFY phase elapsed (from run start) %.0f s' % elapsed)
    with open(os.path.join(outdir, 'summary.txt'), 'w') as f:
        f.write('\n'.join(S) + '\n')
    with open(os.path.join(scratch, 'driver_log.txt'), 'w') as f:
        f.write('\n'.join(log) + '\n')
    print('\n'.join(S))


if __name__ == '__main__':
    if sys.argv[1] == 'drive':
        sys.exit(drive(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6], float(sys.argv[7]), sys.argv[8]))
    sys.exit('unknown mode ' + sys.argv[1])
