#!/usr/bin/env python3
"""Combiner for the B6d algebraic-error certificate, stage 5b (task t1226-994c1b). Standard library only.

Usage (repository root):  python3 -I sim/lab/b6d/alg_bound_s5b_t1226-994c1b/combine5b.py RAWDIR OUTDIR

No committed combiner is edited. The committed stage-2 combiner run_algb2.py and stage-3 combiner combine.py are loaded
from their unmodified files and specialised to C3 (G_h16 R0=36 origin X2) by EXACT, COUNTED textual substitutions
(PREREG s3 items (a)-(p)); a count mismatch aborts (fail closed). This is the stage-5a C1 route
(sim/lab/b6d/alg_bound_s5a_t1226-4862d7/combine5a.py) with ref_two36 -> h16_two36, ladder line 99 -> 19,
G_ref -> G_h16, vline 107 -> 113, dline 13 -> 43, mline 107 -> 113, dims (256, 641) -> (400, 1001), and the gate
threshold 35 -> 45 min (stricter only). combine.s1() is not called. suppress() is the stage-5a r1 rule;
suppress_more() (r0, REPORT D3) and suppress_iter() (r1, REPORT D4) only remove output.
"""
import csv
import os
import re
import sys
import types

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
S2PATH = os.path.join(HERE, "..", "alg_bound_s2_t1225-03ddfb", "run_algb2.py")
S3PATH = os.path.join(HERE, "..", "alg_bound_s3_t1225-91c627", "combine.py")
SEAL5B = "research/track-b/B6d-two-body-solver-control/alg-bound-s5b-t1226-994c1b/PREREG.sha256.txt"
ALL_NAMES = ["h16_two36", "GC_h16_two36", "qdiag_h16_two36"]
ALL_CERT = {"h16_two36"}

SUB_S2 = [  # (old, new, expected count) on run_algb2.py -- PREREG s3 (a)-(g)
    ('SOLVES = {"r52_single0": (43, "G_r52", "single0", 0.0), "r52_two36": (59, "G_r52", "two", 36.0),\n'
     '          "h32_two35": (37, "G_h32", "two", 35.0), "h32_two36": (39, "G_h32", "two", 36.0),\n'
     '          "h32_two37": (41, "G_h32", "two", 37.0)}',
     'SOLVES = {"h16_two36": (19, "G_h16", "two", 36.0)}', 1),
    ('CELLS = {"S4": dict(q="X1", grid="G_r52", solves=["r52_two36", "r52_single0"],\n'
     '                    gc={"r52_two36": ("F",), "r52_single0": ("E",)}, thr=Fr(2), vline=195, dline=72, mline=None),\n'
     '         "S3": dict(q="X3", grid="G_h32", solves=["h32_two35", "h32_two36", "h32_two37"],\n'
     '                    gc={"h32_two36": ("E", "F")}, thr=Fr("1.9"), vline=123, dline=29, mline=123),\n'
     '         "S2": dict(q="X2", grid="G_h32", solves=["h32_two36"], gc={"h32_two36": ("F",)}, thr=Fr("1.1"),\n'
     '                    vline=110, dline=28, mline=110)}',
     'CELLS = {"S2": dict(q="X2", grid="G_h16", solves=["h16_two36"], gc={"h16_two36": ("F",)}, thr=Fr("1.1"),\n'
     '                    vline=113, dline=43, mline=113)}', 1),
    ('for s in ("r52_two36", "r52_single0", "h32_two36"):', 'for s in ("h16_two36",):', 1),
    ('om_s, C_s = com["r52_two36"]["S1_omega"], com["r52_two36"]["S1_C_1d"]',
     'om_s, C_s = com["h16_two36"]["S1_omega"], com["h16_two36"]["S1_C_1d"]', 1),
    ('Fh, Fc_, Fa, Ft = box("h32_two36", "F_raw")', 'Fh, Fc_, Fa, Ft = box("h16_two36", "F_raw")', 1),
    ('Lr = float(com["h32_two36"]["Lr"])', 'Lr = float(com["h16_two36"]["Lr"])', 1),
    ('for cell in ("S4", "S3", "S2"):', 'for cell in ("S2",):', 1),
]

SUB_S3 = [  # (old, new, expected count) on combine.py -- PREREG s3 (h)-(p)
    ('S3_SOLVES = ("h32_two35", "h32_two36", "h32_two37")', 'S3_SOLVES = ("h16_two36",)', 1),
    ('S3_LINES = {"h32_two35": (37, 35), "h32_two36": (39, 36), "h32_two37": (41, 37)}',
     'S3_LINES = {"h16_two36": (19, 36)}', 1),
    ('"GC_h32_two36"', '"GC_h16_two36"', 2),
    ('DIMS_S3, DIMS_S1 = (200, 501), (400, 1001)', 'DIMS_S3, DIMS_S1 = (400, 1001), (400, 1001)', 1),
    ('r[0] in ("S3", "scalar")', 'r[0] in ("S2", "scalar")', 1),
    ('r[0] == "S3"', 'r[0] == "S2"', 5),
    ('r[0] in ("S3", "S3-sens")', 'r[0] in ("S2",)', 1),
    ('out.append(["S3", "X3", "G_h32", ', 'out.append(["S2", "X2", "G_h16", ', 1),
    ('Fr(g.group(4)) >= 35', 'Fr(g.group(4)) >= 45', 1),
    ('if g.group(4) != "35": bad.append("gate required=%s differs from the preregistered 35 min" % g.group(4))',
     'if g.group(4) != "45": bad.append("gate required=%s differs from the preregistered 45 min" % g.group(4))', 1),
    ('(rem - Fr(2, 60) >= 35) != passed and (rem >= 35) != passed',
     '(rem - Fr(2, 60) >= 45) != passed and (rem >= 45) != passed', 1),
]


def subst(text, subs, what):
    for old, new, cnt in subs:
        n = text.count(old)
        if n != cnt:
            raise SystemExit("substitution count mismatch in %s: expected %d, found %d for %r" % (what, cnt, n, old[:70]))
        text = text.replace(old, new)
    return text


def load_sub(path, subs, name):
    src = open(path).read()
    mod = types.ModuleType(name)
    mod.__file__ = path
    exec(compile(subst(src, subs, os.path.basename(path)), path + " [s5b-specialised]", "exec"), mod.__dict__)
    return mod


def load_s2_5b():
    m = load_sub(S2PATH, SUB_S2, "run_algb2_s5b")
    m.FIELDS = [f for f in m.FIELDS if f != "Q_tot"]      # stage-3 rule 2: Q_tot via qdiag
    return m


def build():
    c = load_sub(S3PATH, SUB_S3, "combine_s5b")
    c.SEAL = SEAL5B
    c.load_s2 = load_s2_5b
    orig = c.stamps

    def stamps5b(rawdir, cell, names, cert_names):
        # single batch status file stamps_s1.txt (stage-5a wrapper); all three processes belong to C3
        return orig(rawdir, "S1", ALL_NAMES, ALL_CERT)
    c.stamps = stamps5b
    return c


LABEL = {"S2": "C3", "S3": "C3"}
BOUND_VERDICTS = ("BOUND-BELOW-MARGIN", "BOUND-EXCEEDS-MARGIN")
NUM_FIELDS = range(5, 13)     # Xhat_pct .. proxy_iv: every field derived from the regenerated iterate
SUPP = "<suppressed: no certified bound>"


def suppress(b, rep, ctl):
    """Stage-5a r1 rule. Can only REMOVE certificates and output, never add them.
    (a) bound verdict kept only if >= 1 reproduction row and every row has match == 1; else NOT-CERTIFIED.
    (b) non-bound verdict: blank all iterate-derived fields; mask B_tot in that cell's controls rows."""
    out, dead = [], set()
    for r in b:
        r = list(r)
        mine = [x for x in rep if x[0] == r[0]]
        if r[13] in BOUND_VERDICTS and (not mine or any(str(x[7]) != "1" for x in mine)):
            r[13] = "NOT-CERTIFIED"
            r[14] = ((r[14] + "; ") if r[14] else "") + "committed-string reproduction failed or missing (fail-closed)"
        if r[13] not in BOUND_VERDICTS:
            dead.add(r[0])
            for i in NUM_FIELDS:
                r[i] = ""
        out.append(r)
    ctl2 = []
    for k in ctl:
        k = list(k)
        if k[0] in dead:
            k = [re.sub(r"B_tot=[^ ,;]+", "B_tot=" + SUPP, str(x)) for x in k]
        ctl2.append(k)
    return out, ctl2


def suppress_more(b, ctl):
    """Stage-5b addition (REPORT deviation D3). Can only REMOVE output. For a cell without a bound verdict the
    stage-5a r1 rule masks only `B_tot=` strings in controls.csv; two further row types carry iterate-derived content:
    the (iv) proxy row (its truth value and CONSISTENT/INCONSISTENT result are functions of B_tot) and the
    `info DWR <functional>` rows (eta, rho, qbar, e_eta, crude bound of the stopped iterate). Both are masked."""
    dead = {r[0] for r in b if r[13] not in BOUND_VERDICTS}
    out = []
    for k in ctl:
        k = list(k)
        if k[0] in dead and (str(k[2]).startswith("(iv) proxy") or str(k[2]).startswith("info DWR")):
            k[3], k[4] = SUPP, "SUPPRESSED"
        out.append(k)
    return out


# Revision 1 (review finding R1; REPORT deviation D4). Output-removing only.
# For a cell without a bound verdict, every numeric value in premise_checks.csv and controls.csv is masked EXCEPT the
# rows below, which are not functions of the stopped iterate sigma-hat:
#   * matrix-only rows: algb2.cpp:325 assembles A from the fixed field psi2 (`assemble(g, Fd.psi2)`), and the norm
#     barrier solves A w >= 1, independent of sigma-hat; integer counts and ok flags are pass/fail evidence;
#   * the process-status row (exit codes);
#   * the INFO tool-REPRO Q_tot row, which is committed-string reproduction evidence of the same type as repro.csv.
# Iterate-dependent rows (sigma range; barrier slack_min / v_min / v_max -- the error barrier is built from the
# stopped-iterate residual, algb2.cpp:336-357; assembly residuals; MMS / MMS-DWR; negative-control values; GRADCHECK
# deviations; (iv) and DWR rows) have their value masked; their ok / PASS / FAIL flags are kept.
KEEP_PRE = {"unset_rows==0", "offdiag_positive==0 (Z-matrix)", "diag_nonpositive==0", "barrier ok", "norm barrier ok",
            "info normA_inv in [LB,UB]", "info min_rowsum"}
KEEP_CTL = {"(iii-b) understated norm rejected", "process exit status / status-record consistency (revision 1)",
            "INFO tool REPRO Q_tot vs committed (not gating, PREREG s3 rule 3)"}
NUMTOK = re.compile(r"\d")


def suppress_iter(b, pre, ctl):
    """Mask the value column of iterate-derived premise / control rows for a cell without a bound verdict."""
    dead = {r[0] for r in b if r[13] not in BOUND_VERDICTS}
    pre2, ctl2 = [], []
    for k in pre:
        k = list(k)
        if k[0] in dead and k[2] not in KEEP_PRE and NUMTOK.search(str(k[3])):
            k[3] = SUPP
        pre2.append(k)
    for k in ctl:
        k = list(k)
        if k[0] in dead and k[2] not in KEEP_CTL and NUMTOK.search(str(k[3])):
            k[3] = SUPP
        ctl2.append(k)
    return pre2, ctl2


def main(rawdir, outdir):
    c = build()
    m = c.load_s2()
    os.makedirs(outdir, exist_ok=True)
    try:
        b1, r1, p1, k1 = c.s3(rawdir, m)
    except Exception as ex:
        b1, r1, p1, k1 = [["S2", "X2", "G_h16"] + [""] * 10 + ["NOT-CERTIFIED", "combiner exception %r" % ex]], [], [], []
    relab = lambda rows: [[LABEL.get(r[0], r[0])] + list(r[1:]) for r in rows]
    b, rep, pre, ctl = relab(b1), relab(r1), relab(p1), relab(k1)
    if len([r for r in b if r[0] == "C3"]) != 1:
        b = [["C3", "X2", "G_h16"] + [""] * 10 + ["NOT-CERTIFIED", "expected exactly one C3 row, got %d" % len(b)]]
    b, ctl = suppress(b, rep, ctl)
    ctl = suppress_more(b, ctl)
    pre, ctl = suppress_iter(b, pre, ctl)

    def w(name, header, rows):
        with open(os.path.join(outdir, name), "w", newline="") as fh:
            wr = csv.writer(fh, lineterminator="\n"); wr.writerow(header); wr.writerows(rows)
    w("repro.csv", c.REPRO_HDR, rep)
    w("premise_checks.csv", ["cell", "solve", "check", "value", "ok"], pre)
    w("controls.csv", ["cell", "solve", "control", "value", "result"], ctl)
    w("bounds.csv", ["cell", "quantity", "grid", "committed_source", "committed_pct", "Xhat_pct", "margin_pp_rounded_down",
                     "B_alg_pp_rounded_up", "B_eval_pp_rounded_up", "B_tot_pp_rounded_up", "enclosure_lo_pct_rounded_down",
                     "enclosure_hi_pct_rounded_up", "proxy_iv", "verdict", "reason"], b)
    for r in b:
        print(",".join(str(x) for x in r))
    print("repro mismatches:", [(r[0], r[3], r[4]) for r in rep if str(r[7]) != "1"])
    print("control failures:", [(r[0], r[1], r[2]) for r in ctl if r[4] == "FAIL"])
    return {r[0]: r[13] for r in b}


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
    sys.exit(0)
