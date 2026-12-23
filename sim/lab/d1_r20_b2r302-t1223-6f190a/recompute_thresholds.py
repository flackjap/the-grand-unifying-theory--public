#!/usr/bin/env python3
"""D1 r20 (task t1223-6f190a): standalone recomputation of the B2 r3 gap-construction K_max thresholds.

Written for this task from the definitions in research/track-b/B2_MFLS_BRANCH_CRITERIA.md (r3 construction,
lines 324-339). It does NOT import or copy sim/lab/b2_analyze.py. Inputs (read only): data/lab/b2_refine.csv,
data/lab/b2_mfls_branch.csv, data/lab/b2_prec.csv, data/lab/b2_summary.txt. Standard library only.

Usage (repository root):  python3 -I sim/lab/d1_r20_b2r302-t1223-6f190a/recompute_thresholds.py OUTDIR
Writes OUTDIR/thresholds.csv and OUTDIR/controls.log; exits 0 only if every control passes.
"""
import csv
import math
import os
import sys

DATA = os.path.join('data', 'lab')
LO, HI = 0.22, 0.95          # analysed interval
MARGIN = 1e-5                # outer pool point must lie outside [LO, HI] by at least this (B2 r3 coverage rule)
EPS_LNP = 5.1e-7             # printing bound on ln p for %.6e output (B2 sec. 5.8, P-pos)
FINDING_VALUE = '183.799361468816'   # B2-R3-02 (review record t1129-d71986 r3), 12 decimals as printed
EPS_W = (0.0, 1e-12, 1e-9, 1e-6)
ETAS = (0.0, 1e-2)
ETAMS = (0.0, 1e-4)


def rows(fname):
    with open(os.path.join(DATA, fname), newline='') as fh:
        return list(csv.DictReader(fh))


def pool_of(sample_file, perturb=None):
    """Valid sampled rows plus the two exact-end solves (b2_prec.csv, setting base), ordered by p.
    Tuple: (p, omega, slope dQ/domega, domega/dlnp, E/Q)."""
    pts = []
    for r in rows(sample_file):
        if int(r['valid']) == 1:
            pts.append([float(r['p']), float(r['omega']), float(r['dQ_domega_local']),
                        float(r['domega_dlnp']), float(r['E_over_Q'])])
    for r in rows('b2_prec.csv'):
        if r['tag'].startswith('endpoint') and r['setting'] == 'base' and int(r['valid']) == 1:
            pts.append([float(r['p']), float(r['omega']), float(r['dQ_domega']),
                        float(r['domega_dlnp']), float(r['E_over_Q'])])
    pts.sort(key=lambda t: t[0])
    if perturb is not None:
        perturb(pts)
    return pts


def analyse(sample_file, perturb=None):
    P = pool_of(sample_file, perturb)
    w = [t[1] for t in P]
    if any(w[k + 1] <= w[k] for k in range(len(w) - 1)):
        raise SystemExit('archived omega not strictly increasing in p for ' + sample_file)
    a = max(k for k in range(len(P)) if w[k] <= LO - MARGIN)
    b = min(k for k in range(len(P)) if w[k] >= HI + MARGIN)
    gaps = list(range(a, b))
    s = [t[2] for t in P]
    g = [t[3] for t in P]
    m = [1.0 - t[4] for t in P]
    lnp = [math.log(t[0]) for t in P]
    dw = {k: w[k + 1] - w[k] for k in gaps}
    dl = {k: lnp[k + 1] - lnp[k] for k in gaps}
    Ls = {k: abs(s[k + 1] - s[k]) / dw[k] for k in gaps}       # L_obs reference scales (archived values)
    Lg = {k: abs(g[k + 1] - g[k]) / dl[k] for k in gaps}
    Lm = {k: abs(m[k + 1] - m[k]) / dw[k] for k in gaps}
    info = dict(n_gaps=len(gaps), w_lo=w[a], w_hi=w[b], margin=min(LO - w[a], w[b] - HI),
                ends_ok=all(s[k] < 0 and g[k] > 0 and m[k] > 0 for k in range(a, b + 1)))
    out = {}
    for ew in EPS_W:
        el = 0.0 if ew == 0.0 else EPS_LNP
        for eta in ETAS:
            req_s = {k: (1 - eta) * (abs(s[k]) + abs(s[k + 1])) / (dw[k] + 2 * ew) for k in gaps}
            out[('slope_global', ew, eta)] = min(req_s.values()) / max(Ls.values())
            out[('slope_local', ew, eta)] = min(req_s[k] / max(Ls[j] for j in (k - 1, k, k + 1) if j in Ls)
                                                for k in gaps)
            out[('turning_global', ew, eta)] = (min((1 - eta) * (g[k] + g[k + 1]) / (dl[k] + 2 * el) for k in gaps)
                                                / max(Lg.values()))
        for em in ETAMS:
            out[('eq1_global', ew, em)] = (min((m[k] - em + m[k + 1] - em) / (dw[k] + 2 * ew) for k in gaps)
                                           / max(Lm.values()))
    return info, out


def summary_lines(out, base):
    """The 16 r3 rows of one pool in b2_summary.txt Sec. 4, in its display format; base = first line number."""
    res = []
    for j, ew in enumerate(EPS_W):
        el = 0.0 if ew == 0.0 else EPS_LNP
        for i, eta in enumerate(ETAS):
            res.append((base + 4 * j + i,
                        f"     eps_w={ew:.0e} eps_lnp={el:.1e} eta={eta:.0e}: dQ/dw sign change K_max global="
                        f"{out[('slope_global', ew, eta)]:.3f}, local={out[('slope_local', ew, eta)]:.1f}; "
                        f"omega(p) turning K_max global={out[('turning_global', ew, eta)]:.2f}"))
        for i, em in enumerate(ETAMS):
            res.append((base + 4 * j + 2 + i,
                        f"     eps_w={ew:.0e} eta_m={em:.0e}: E/Q=1 crossing K_max global="
                        f"{out[('eq1_global', ew, em)]:.2f}"))
    return res


def floor_to(x, nd):
    q = 10 ** nd
    return math.floor(x * q) / q


def main():
    outdir = sys.argv[1]
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(DATA, 'b2_summary.txt'), encoding='utf-8') as fh:
        summ = fh.read().split('\n')
    log = []
    ok = True
    ib, ob = analyse('b2_mfls_branch.csv')
    ir, orf = analyse('b2_refine.csv')
    for nm, inf in (('branch', ib), ('refine', ir)):
        log.append('%s pool: %d gaps, outer omega %.12f / %.12f, coverage margin %.3e, all chain-point signs ok: %s'
                   % (nm, inf['n_gaps'], inf['w_lo'], inf['w_hi'], inf['margin'], inf['ends_ok']))
    allrows = dict(summary_lines(ob, 142) + summary_lines(orf, 161))
    # Control C1: string-for-string match with b2_summary.txt lines 155 and 174-176 (1-based)
    for ln in (155, 174, 175, 176):
        same = summ[ln - 1] == allrows[ln]
        ok &= same
        log.append('C1 line %d: %s' % (ln, 'MATCH' if same else 'MISMATCH summary=%r mine=%r'
                                       % (summ[ln - 1], allrows[ln])))
    # Control C1b (additional): every r3 K_max row of both pools, lines 142-157 and 161-176
    nb = sum(summ[ln - 1] == txt for ln, txt in allrows.items())
    ok &= nb == len(allrows)
    log.append('C1b all r3 K_max rows (lines 142-157, 161-176): %d of %d MATCH' % (nb, len(allrows)))
    # Control C2: the finding's value to the 12 decimals it prints
    kl = orf[('slope_local', 1e-6, 1e-2)]
    c2 = '%.12f' % kl == FINDING_VALUE
    ok &= c2
    log.append('C2 refine local form eps_w=1e-6 eta=1e-2: %.12f vs finding %s: %s'
               % (kl, FINDING_VALUE, 'MATCH' if c2 else 'MISMATCH'))

    # Control C3 (negative): a 1e-3 relative change of the slope at the refine gap that sets the global minimum
    # must change at least one C1 line, so the C1 match is not vacuous.
    def bump(pts):
        k = min(range(len(pts) - 1), key=lambda i: abs(pts[i][1] - 0.95))
        pts[k][2] *= 1.001
    _, opert = analyse('b2_refine.csv', bump)
    pert = dict(summary_lines(opert, 161))
    changed = sum(summ[ln - 1] != pert[ln] for ln in (174, 175, 176))
    c3 = changed >= 1
    ok &= c3
    log.append('C3 negative control (slope at the pool point nearest omega=0.95 scaled by 1.001): %d of 3 refine '
               'C1 lines change: %s' % (changed, 'DISCRIMINATES' if c3 else 'DOES NOT DISCRIMINATE'))
    tokens = [
        ('B2-19', '1.727', 'dQ/domega sign change, global form, refine', orf, ('slope_global', 1e-6, 1e-2), 3),
        ('B2-19', '183.8', 'dQ/domega sign change, local form, refine', orf, ('slope_local', 1e-6, 1e-2), 1),
        ('B2-19', '67.80', 'omega(p) turning, global, refine', orf, ('turning_global', 1e-6, 1e-2), 2),
        ('B2-19', '34.36', 'E/Q=1 crossing, global, refine (eta_m=1e-4)', orf, ('eq1_global', 1e-6, 1e-4), 2),
        ('B2-20', '0.210', 'dQ/domega sign change, global form, coarse branch', ob, ('slope_global', 1e-6, 1e-2), 3),
        ('B2-20', '1.42', 'omega(p) turning, global, coarse branch', ob, ('turning_global', 1e-6, 1e-2), 2),
    ]
    with open(os.path.join(outdir, 'thresholds.csv'), 'w', newline='') as fh:
        wr = csv.writer(fh, lineterminator='\n')
        wr.writerow(['entry', 'token', 'quantity', 'eps_w', 'eta_or_eta_m', 'unrounded_repr',
                     'display_minus_unrounded', 'direction', 'floor_same_digits',
                     'literal_K_less_than_token', 'disposition'])
        for ent, tok, q, out, key, nd in tokens:
            v = out[key]
            disp = float(tok)
            rounded_ok = ('%.*f' % (nd, v)) == tok
            ok &= rounded_ok
            direction = 'ABOVE' if disp > v else ('BELOW' if disp < v else 'EQUAL')
            lit = 'yes' if ent == 'B2-19' else 'no'
            if lit == 'yes':
                dispo = 'CORRECTED' if disp > v else 'NOT-A-DEFECT'
            else:
                dispo = 'NOT-A-DEFECT'
            wr.writerow([ent, tok, q, '%.0e' % key[1], '%.0e' % key[2], repr(v), '%.3e' % (disp - v),
                         direction, '%.*f' % (nd, floor_to(v, nd)), lit, dispo])
            log.append('token %s %s: unrounded %r; display %s unrounded; nearest rounding reproduced: %s; %s'
                       % (ent, tok, v, direction, rounded_ok, dispo))
    kt = orf[('turning_global', 1e-6, 1e-2)]
    log.append('D4 precondition, refine eps_w=1e-6 eta=1e-2: K_max(local slope)=%r exceeds K_max(turning)=%r: %s'
               % (kl, kt, kl > kt))
    log.append('RESULT: ' + ('ALL CONTROLS PASS' if ok else 'CONTROL FAILURE'))
    with open(os.path.join(outdir, 'controls.log'), 'w') as fh:
        fh.write('\n'.join(log) + '\n')
    print('\n'.join(log))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
