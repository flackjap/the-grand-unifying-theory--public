#!/usr/bin/env python3
"""Run the pre-registered seed ensembles (PREREG §3) of the E2 reimplementation.

Usage (repo root):
  python3 -I sim/lab/d2_section6/run_ensemble.py --bin <path/to/e2_reimpl> --out data/lab/d2_report/section6 [--jobs 8]
Seeds 1..400 for each test (fixed in PREREG.md before any run). A failing seed is a reported failure
(non-zero exit); no seed is replaced. Writes ens_e2_1.csv, ens_e2_2.csv, ens_e2_3.csv.
"""
import argparse
import concurrent.futures as cf
import os
import subprocess
import sys

SEEDS = list(range(1, 401))
HEAD = {
    '1': 'seed,rest_dtp,rest_dtm,rest_ratio,boost_dtp,boost_dtm,boost_ratio,n_rest,n_boost',
    '2': 'seed,f2,d2,f3,d3,f4,d4,L20,L40,L60,L120',
    '3': 'seed,quad,quad_err,light,light_err,mass_rest,mass_rest_err,mass_boost,mass_boost_err',
}


def run_one(binary, test, seed):
    p = subprocess.run([binary, test, str(seed)], capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError('test %s seed %d exit %d' % (test, seed, p.returncode))
    mr = [l for l in p.stdout.splitlines() if l.startswith('MR,')]
    if len(mr) != 1:
        raise RuntimeError('test %s seed %d: %d MR lines' % (test, seed, len(mr)))
    f = mr[0].split(',')
    assert f[1] == test and int(f[2]) == seed
    return ','.join(f[2:])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--bin', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--jobs', type=int, default=8)
    ap.add_argument('--tests', default='123')
    a = ap.parse_args()
    fails = 0
    for test in a.tests:
        with cf.ThreadPoolExecutor(a.jobs) as ex:
            futs = {s: ex.submit(run_one, a.bin, test, s) for s in SEEDS}
            rows = []
            for s in SEEDS:
                try:
                    rows.append(futs[s].result())
                except Exception as e:  # reported, never replaced
                    print('FAIL', e, file=sys.stderr)
                    fails += 1
        path = os.path.join(a.out, 'ens_e2_%s.csv' % test)
        with open(path, 'w') as fh:
            fh.write(HEAD[test] + '\n' + '\n'.join(rows) + '\n')
        print('test', test, 'seeds', len(rows), '->', path)
    sys.exit(1 if fails else 0)


if __name__ == '__main__':
    main()
