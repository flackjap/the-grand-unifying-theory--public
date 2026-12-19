#!/usr/bin/env python3
"""Field-by-field comparison of a B4k step-3a/3b re-run against the committed outputs (PREREG.md E2-E4).  Stdlib only;
writes nothing.

    python3 -I compare.py <3a|3b> <ref_dir> <rerun_dir> [runs.json]

Prints a log and, as the last line, `VERDICT <step> <category>`.  Exit code 0 always (the verdict is the output).
"""
import csv, hashlib, io, json, os, re, sys

FILES = {'3a': ['results.csv', 'checks.csv', 'summary.txt', 'bracket.csv'],
         '3b': ['results.csv', 'checks.csv', 'summary.txt', 'bracket.csv', 'dual_tolerance.csv']}
RES_BIND = ['omega', 'r_max', 'h', 'N', 'setting_no', 'status', 'verdict', 'P_certified', 'rule_a', 'rule_a_prime', 'rule_b',
            'rule_c_stored_vs_expected', 'rule_c_stored_vs_this_dgeev', 'failed_binding_checks']
RES_EXCL = ['cert_seconds']
DGEEV_CELLS = ['dgeev_A_z0_re', 'dgeev_A_z0_im', 'dgeev_A_z1_re', 'dgeev_A_z1_im', 'dgeev_A_third_abs', 'obs_type_A', 'obs_mag_A',
               'mag_ratio', 'n_posreal_A', 'max_re_A', 'obs_type_AT', 'n_posreal_AT', 'AT_vs_A', 'stored_max_re', 'prestated_outcome']
CHK_BIND = ['setting', 'omega', 'h', 'r_max', 'check', 'tolerance', 'result', 'role']
BR_BIND = {'3a': ['setting', 'omega', 'r_max', 'N', 'n_K0fl', 'kind', 'lam_lo', 'lam_hi', 'n_neg_lo', 'n_neg_hi', 'signdetQ_lo',
                  'signdetQ_hi', 'certified'],
           '3b': ['setting', 'omega', 'h', 'r_max', 'N', 'n_K0fl', 'kind', 'lam_lo', 'lam_hi', 'n_neg_lo', 'n_neg_hi',
                  'signdetQ_lo', 'signdetQ_hi', 'certified']}
BR_EXCL = ['seconds_lo', 'seconds_hi', 'decision']
DT_BIND = ['step', 'omega', 'h', 'r_max', 'N', 'verdict', 'holds_step1_rule', 'holds_prospective_rule', 'reading',
           'minK3_step1_rule', 'n_K0fl', 'rule_a', 'stored_type', 'stored_n_neg_K']


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def rows(p):
    with open(p, newline='') as f:
        r = list(csv.reader(f))
    return r[0], r[1:]


def cmp_csv(name, ref, new, bind, excl, log, extra_list=None):
    """Return number of binding mismatches; log every differing cell."""
    hr, rr = rows(ref)
    hn, rn = rows(new)
    bad = 0
    if hr != hn:
        log.append('  [BINDING] %s header differs' % name)
        return 1
    if len(rr) != len(rn):
        log.append('  [BINDING] %s row count %d vs %d' % (name, len(rr), len(rn)))
        return 1
    info = 0
    for i, (a, b) in enumerate(zip(rr, rn)):
        for j, col in enumerate(hr):
            if a[j] == b[j]:
                continue
            if col in bind:
                bad += 1
                log.append('  [BINDING] %s row %d %s: committed=%r rerun=%r' % (name, i + 1, col, a[j], b[j]))
            elif col in excl:
                log.append('  [excluded-timing] %s row %d %s: committed=%r rerun=%r' % (name, i + 1, col, a[j], b[j]))
            else:
                info += 1
                tag = 'info-dgeev' if (extra_list is not None and col in DGEEV_CELLS) else 'info'
                log.append('  [%s] %s row %d %s: committed=%r rerun=%r' % (tag, name, i + 1, col, a[j], b[j]))
                if extra_list is not None and col in DGEEV_CELLS:
                    extra_list.append((i + 1, col, a[j], b[j]))
    log.append('  %s: binding mismatches=%d, information-only differing cells=%d' % (name, bad, info))
    return bad


def mask_summary(line):
    """Apply PREREG E3 masks; return (kind, masked_text) with kind in binding/excluded/info."""
    s = line.rstrip('\n')
    st = s.lstrip(' ')
    if st.startswith('PILOT ') or st.startswith('CERTIFY phase elapsed') or st.startswith('RUNTIME '):
        return 'excluded', s
    if st.startswith('GATE export reproduction'):
        return 'binding', s.split(' ; dgeev file SHA256')[0]
    if st.startswith('GATES G1/G2 done'):
        return 'binding', re.sub(r'at elapsed \S+ s', 'at elapsed <t> s', s)
    if (st.startswith('PREREG_STEP3 SHA256') or st.startswith('PREREG_STEP3B SHA256') or st.startswith('GATE ')
            or st.startswith('VERDICT TALLY') or st.startswith('RULE ') or st.startswith('PENCIL SELF-TEST')):
        return 'binding', s
    if st.startswith('PRESTATED OUTCOME'):
        return 'info', re.sub(r' ; cert wall \S+ s$', ' ; cert wall <t> s', s)
    if st.startswith('BRACKET'):
        return 'info', re.sub(r' ; seconds \S+$', ' ; seconds <t>', s)
    return 'info', s


def cmp_summary(ref, new, log):
    A = [mask_summary(l) for l in open(ref)]
    B = [mask_summary(l) for l in open(new)]
    bad = 0
    ab = [t for k, t in A if k == 'binding']
    bb = [t for k, t in B if k == 'binding']
    if len(ab) != len(bb):
        bad += 1
        log.append('  [BINDING] summary.txt binding line count %d vs %d' % (len(ab), len(bb)))
    for x, y in zip(ab, bb):
        if x != y:
            bad += 1
            log.append('  [BINDING] summary.txt line differs:\n      committed: %s\n      rerun:     %s' % (x, y))
        if 'CHANGED' in y and 'UNCHANGED' not in y:
            log.append('  [FINDING] re-run reports a CHANGED frozen preregistration: %s' % y)
    ai = [t for k, t in A if k == 'info']
    bi = [t for k, t in B if k == 'info']
    info = 0
    if len(ai) != len(bi):
        info += 1
        log.append('  [info] summary.txt information line count %d vs %d' % (len(ai), len(bi)))
    for x, y in zip(ai, bi):
        if x != y:
            info += 1
            log.append('  [info] summary.txt line differs:\n      committed: %s\n      rerun:     %s' % (x, y))
    ae = [t for k, t in A if k == 'excluded']
    be = [t for k, t in B if k == 'excluded']
    for x, y in zip(ae, be):
        if x != y:
            log.append('  [excluded-timing] summary.txt:\n      committed: %s\n      rerun:     %s' % (x, y))
    log.append('  summary.txt: binding lines=%d, binding mismatches=%d, information-only differing lines=%d' % (len(ab), bad, info))
    return bad


def main(step, refd, newd, runs_path=None):
    log = ['COMPARE step %s: reference=%s rerun=%s (rules: PREREG.md E2-E4)' % (step, refd, newd)]
    op = None
    if runs_path:
        runs = [r for r in json.load(open(runs_path)) if r['step'] == step]
        if not runs:
            op = 'no run record'
        else:
            r = runs[0]
            log.append('run: start %s end %s wall %.1f s exit %s timed_out %s missing %s' % (
                r['start_utc'], r['end_utc'], r['wall_seconds'], r['exit_code'], r['timed_out'], r['missing_outputs']))
            if r['timed_out']:
                op = 'killed at the 1200 s cap'
            elif r['exit_code'] != 0:
                op = 'nonzero exit %s' % r['exit_code']
            elif r['missing_outputs']:
                op = 'missing outputs %s' % r['missing_outputs']
    missing = [f for f in FILES[step] if not os.path.exists(os.path.join(newd, f))]
    if missing and op is None:
        op = 'missing outputs %s' % missing
    if op is not None:
        log.append('OPERATIONAL: ' + op)
        log.append('VERDICT %s NOT-DETERMINED (operational)' % step)
        return log
    ident = {}
    for f in FILES[step]:
        ident[f] = sha(os.path.join(refd, f)) == sha(os.path.join(newd, f))
        log.append('file %s: committed sha256 %s rerun sha256 %s -> %s' % (
            f, sha(os.path.join(refd, f))[:16], sha(os.path.join(newd, f))[:16], 'BYTE-IDENTICAL' if ident[f] else 'differs'))
    bad = 0
    dg = []
    J = lambda f: (os.path.join(refd, f), os.path.join(newd, f))
    log.append('results.csv:')
    bad += cmp_csv('results.csv', *J('results.csv'), RES_BIND, RES_EXCL, log, dg)
    log.append('checks.csv:')
    bad += cmp_csv('checks.csv', *J('checks.csv'), CHK_BIND, [], log)
    log.append('bracket.csv:')
    bad += cmp_csv('bracket.csv', *J('bracket.csv'), BR_BIND[step], BR_EXCL, log)
    if step == '3b':
        log.append('dual_tolerance.csv:')
        bad += cmp_csv('dual_tolerance.csv', *J('dual_tolerance.csv'), DT_BIND, [], log)
    log.append('summary.txt:')
    bad += cmp_summary(*J('summary.txt'), log)
    log.append('dgeev-derived results.csv cells that differ from the committed value: %d' % len(dg))
    for row, col, a, b in dg:
        log.append('  DGEEV-DIFF row %d %s: committed=%r rerun=%r' % (row, col, a, b))
    log.append('binding mismatches total: %d' % bad)
    if all(ident.values()):
        v = 'REPRODUCED-BYTE-IDENTICAL'
    elif bad == 0:
        v = 'REPRODUCED-WITHIN-TOLERANCE'
    else:
        v = 'NOT-REPRODUCED'
    log.append('VERDICT %s %s' % (step, v))
    return log


if __name__ == '__main__':
    print('\n'.join(main(*sys.argv[1:5])))
