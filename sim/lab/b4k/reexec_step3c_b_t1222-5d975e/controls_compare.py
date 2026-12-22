#!/usr/bin/env python3
"""Discriminating controls for compare.py (task t1222-5d975e, revision 1, review finding F2).  Stdlib only.

    python3 -I -B sim/lab/b4k/reexec_step3c_b_t1222-5d975e/controls_compare.py [WORKDIR]

For each case, this copies the reference archive and the committed re-run record into a fresh tree under WORKDIR (default
$LAB_SCRATCH/controls_t1222, else $TMPDIR). It mutates the copy as the case describes, runs compare.py with that tree as
working directory, and checks the per-item results and the governing verdict against the PREREG Q3/Q5 expectation.  The
committed record is only read.  Exit status 0 means that every case matches its expectation.
"""
import csv, filecmp, io, json, os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
REF = 'data/lab/b4k/step3c'
NEW = 'data/lab/b4k/reexec_step3c_b-t1222-5d975e'
OUTS = ('verdicts.csv', 'cmp_bracket.txt', 'cmp_summary.txt', 'cmp_scratch_hashes.txt')
DEP = ('I5 n_neg/sign detQ', 'I6 outcome', 'I7 eigenvalue location (statement)', 'I8 dgeev vs location',
       'C2 bracket.csv row B non-timing cells', 'C3 summary.txt line 6 after T2 mask')
NOTRUN = 'NOT RUN (operational): no evaluation output'
BAD_SHA = '0' * 64


def tree(base, name):
    t = os.path.join(base, name)
    shutil.rmtree(t, ignore_errors=True)
    for d in (REF, NEW):
        shutil.copytree(os.path.join(ROOT, d), os.path.join(t, d))
    return t


def edit_csv(path, fn):
    rows = list(csv.reader(open(path, encoding='utf-8')))
    rows = fn(rows)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        csv.writer(f, lineterminator='\n').writerows(rows)


def edit_runs(t, phase, upd, drop=()):
    p = os.path.join(t, NEW, 'runs.json')
    runs = json.load(open(p))
    for r in runs:
        if r['phase'] == phase:
            r.update(upd)
            for k in drop:
                r.pop(k, None)
    json.dump(runs, open(p, 'w'), indent=1)


def row_B_notrun(t):
    """Row B as the committed finish writes it when no eval_w300_*.json exists (certify_step3c.py finish)."""
    def fn(rows):
        h = rows[0]
        for r in rows[1:]:
            if r[0] == 'B':
                d = dict(zip(h, r))
                d.update({'n_neg_lo': 'None', 'n_neg_hi': 'None', 'signdetQ_lo': 'None', 'signdetQ_hi': 'None',
                          'outcome': 'NOT RUN (operational)', 'dgeev_vs_location': 'UNDECIDABLE', 'seconds_lo': '-1.0',
                          'seconds_hi': '-1.0', 'note': '%s | %s' % (NOTRUN, NOTRUN),
                          'statement': 'NOT RUN: %s | %s' % (NOTRUN, NOTRUN)})
                r[:] = [d[c] for c in h]
        return rows
    edit_csv(os.path.join(t, NEW, 'bracket.csv'), fn)
    p = os.path.join(t, NEW, 'summary.txt')
    L = open(p, encoding='utf-8').read().splitlines()
    L[5] = L[5].split(' ; n_neg')[0] + ' ; n_neg None/None ; sign detQ None/None ; seconds -1.0/-1.0 -> NOT RUN (operational)'
    open(p, 'w', encoding='utf-8').write('\n'.join(L) + '\n')


def gate_mismatch(t):
    """checks.csv matrix-gate row B and the regenerated export hash show a MISMATCH (prep still exits 0, as committed)."""
    def fn(rows):
        for r in rows[1:]:
            if r[0].startswith('matrix gate') and r[1] == 'B':
                r[2], r[4] = BAD_SHA, 'MISMATCH'
        return rows
    edit_csv(os.path.join(t, NEW, 'checks.csv'), fn)
    p = os.path.join(t, NEW, 'scratch_hashes.txt')
    s = open(p).read().replace('cf2ca27fe3f14e3a9916aab3bd66d2f42e3b4df5946081b136b98e5de27cdb01  k0_export_w300',
                               BAD_SHA + '  k0_export_w300')
    open(p, 'w').write(s)


def run(t):
    cmp_py = os.environ.get('CONTROLS_COMPARE_PY') or os.path.join(HERE, 'compare.py')   # override only to show the pre-fix failure
    r = subprocess.run([sys.executable, '-I', '-B', cmp_py], cwd=t, capture_output=True, text=True)
    if r.returncode != 0:
        return None, r.stderr
    v = {row[0]: row[4] for row in csv.reader(open(os.path.join(t, NEW, 'verdicts.csv'), encoding='utf-8'))}
    return v, ''


def main():
    base = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.environ.get('LAB_SCRATCH') or tempfile.gettempdir(), 'controls_t1222')
    os.makedirs(base, exist_ok=True)
    cases = []

    # 0: unmodified copy -> outputs byte-identical to the committed record
    t = tree(base, 'c0_unmodified')
    v, err = run(t)
    same = v is not None and all(filecmp.cmp(os.path.join(t, NEW, o), os.path.join(ROOT, NEW, o), shallow=False) for o in OUTS)
    cases.append(('c0 unmodified copy: outputs byte-identical to committed record', same, v and v['OVERALL']))

    # 1: corrupted n_neg_lo -> I5, C2 DIFFERS; NOT-REPRODUCED
    t = tree(base, 'c1_nneg')
    edit_csv(os.path.join(t, NEW, 'bracket.csv'), lambda R: [r if r[0] != 'B' else r[:11] + ['601'] + r[12:] for r in R])
    v, err = run(t)
    cases.append(('c1 n_neg_lo 600->601: I5 and C2 DIFFERS, OVERALL NOT-REPRODUCED',
                  v is not None and v['I5 n_neg/sign detQ'] == 'DIFFERS' and v['C2 bracket.csv row B non-timing cells'] == 'DIFFERS'
                  and v['OVERALL'] == 'NOT-REPRODUCED', v and v['OVERALL']))

    # 2: operational outer-cap timeout of B with the NOT RUN note -> dependents NOT-DETERMINED
    t = tree(base, 'c2_timeout')
    edit_runs(t, 'B', {'timed_out': True, 'exit_code': -9})
    row_B_notrun(t)
    v, err = run(t)
    cases.append(('c2 B timed out (operational): I5-I8, C2, C3 NOT-DETERMINED, OVERALL NOT-DETERMINED',
                  v is not None and all(v[k] == 'NOT-DETERMINED' for k in DEP) and v['OVERALL'] == 'NOT-DETERMINED', v and v['OVERALL']))

    # 3: B exit 0 but certifier hard kill left the NOT RUN (operational) note -> NOT-DETERMINED
    t = tree(base, 'c3_hardkill')
    row_B_notrun(t)
    v, err = run(t)
    cases.append(('c3 B exit 0 with NOT RUN (operational) note: dependents NOT-DETERMINED, OVERALL NOT-DETERMINED',
                  v is not None and all(v[k] == 'NOT-DETERMINED' for k in DEP) and v['OVERALL'] == 'NOT-DETERMINED', v and v['OVERALL']))

    # 4 (F2): export gate MISMATCH -> B not started for the gate reason, finish writes NOT RUN -> dependents DIFFERS
    t = tree(base, 'c4_gatefail')
    gate_mismatch(t)
    edit_runs(t, 'B', {'not_started': 'export gate: export.B.match false', 'exit_code': None, 'timed_out': False},
              drop=('wall_seconds',))
    row_B_notrun(t)
    v, err = run(t)
    cases.append(('c4 export-gate failure (F2): I3 and I5-I8, C2, C3 DIFFERS, OVERALL NOT-REPRODUCED',
                  v is not None and v['I3 matrix gate'] == 'DIFFERS' and all(v[k] == 'DIFFERS' for k in DEP)
                  and v['OVERALL'] == 'NOT-REPRODUCED', v and v['OVERALL']))

    # 5: B not started for a non-gate reason (PREREG hash) -> integrity failure, NOT-DETERMINED
    t = tree(base, 'c5_prereg')
    edit_runs(t, 'B', {'not_started': 'PREREG hash mismatch', 'exit_code': None, 'prereg_ok_start': False})
    row_B_notrun(t)
    v, err = run(t)
    cases.append(('c5 B not started for PREREG hash mismatch: dependents NOT-DETERMINED, OVERALL NOT-DETERMINED (Q5.1)',
                  v is not None and all(v[k] == 'NOT-DETERMINED' for k in DEP) and v['OVERALL'] == 'NOT-DETERMINED', v and v['OVERALL']))

    ok = all(c[1] for c in cases)
    for name, good, overall in cases:
        print('%-4s %s  [OVERALL %s]' % ('PASS' if good else 'FAIL', name, overall))
    print('CONTROLS: %d/%d passed' % (sum(c[1] for c in cases), len(cases)))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
