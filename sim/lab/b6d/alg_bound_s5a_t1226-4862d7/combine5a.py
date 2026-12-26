#!/usr/bin/env python3
"""Combiner for the B6d algebraic-error certificate, stage 5a (task t1226-4862d7). Standard library only.

Usage (repository root):  python3 -I sim/lab/b6d/alg_bound_s5a_t1226-4862d7/combine5a.py RAWDIR OUTDIR

No committed combiner is edited. Both committed combiners are loaded from their unmodified files and specialised to
the stage-5a cells by EXACT, COUNTED textual substitutions of cell / solve / grid tables only (PREREG s3):
  * C1 (G_ref R0=36 origin X2): stage-3 combine.s3() (stage-3 Q_tot rule via qdiag, raw-record validation, status
    enforcement, literal-equality re-check) wrapped around the stage-2 combiner run_algb2.py (exact-rational S2 logic).
  * C2 (G_r80 R0=24 two-centre X3): stage-3 combine.s1() (exact-rational stage-1 bound).
  * C3 (G_h16 R0=36 origin X2): NOT-RUN (operational) by design in stage 5a (PREREG s3, s6).
Every substitution is asserted to occur exactly the stated number of times; a mismatch aborts (fail closed).
The process-status wrapper below evaluates the single batch status file once and attributes non-zero exits to the
cell that depends on them; evidence errors ("bad") are attributed to both cells.
"""
import csv
import importlib.util
import os
import re
import sys
import types

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
S2PATH = os.path.join(HERE, "..", "alg_bound_s2_t1225-03ddfb", "run_algb2.py")
S3PATH = os.path.join(HERE, "..", "alg_bound_s3_t1225-91c627", "combine.py")
SEAL5 = "research/track-b/B6d-two-body-solver-control/alg-bound-s5a-t1226-4862d7/PREREG.sha256.txt"
NAMES_C1 = ["ref_two36", "GC_ref_two36", "qdiag_ref_two36"]
NAMES_C2 = ["S1_R23", "S1_R24", "S1_R25", "GC_S1_R24"]
ALL_NAMES = NAMES_C1 + NAMES_C2
ALL_CERT = {"ref_two36", "S1_R23", "S1_R24", "S1_R25"}

SUB_S2 = [  # (old, new, expected count) on run_algb2.py
    ('SOLVES = {"r52_single0": (43, "G_r52", "single0", 0.0), "r52_two36": (59, "G_r52", "two", 36.0),\n'
     '          "h32_two35": (37, "G_h32", "two", 35.0), "h32_two36": (39, "G_h32", "two", 36.0),\n'
     '          "h32_two37": (41, "G_h32", "two", 37.0)}',
     'SOLVES = {"ref_two36": (99, "G_ref", "two", 36.0)}', 1),
    ('CELLS = {"S4": dict(q="X1", grid="G_r52", solves=["r52_two36", "r52_single0"],\n'
     '                    gc={"r52_two36": ("F",), "r52_single0": ("E",)}, thr=Fr(2), vline=195, dline=72, mline=None),\n'
     '         "S3": dict(q="X3", grid="G_h32", solves=["h32_two35", "h32_two36", "h32_two37"],\n'
     '                    gc={"h32_two36": ("E", "F")}, thr=Fr("1.9"), vline=123, dline=29, mline=123),\n'
     '         "S2": dict(q="X2", grid="G_h32", solves=["h32_two36"], gc={"h32_two36": ("F",)}, thr=Fr("1.1"),\n'
     '                    vline=110, dline=28, mline=110)}',
     'CELLS = {"S2": dict(q="X2", grid="G_ref", solves=["ref_two36"], gc={"ref_two36": ("F",)}, thr=Fr("1.1"),\n'
     '                    vline=107, dline=13, mline=107)}', 1),
    ('for s in ("r52_two36", "r52_single0", "h32_two36"):', 'for s in ("ref_two36",):', 1),
    ('om_s, C_s = com["r52_two36"]["S1_omega"], com["r52_two36"]["S1_C_1d"]',
     'om_s, C_s = com["ref_two36"]["S1_omega"], com["ref_two36"]["S1_C_1d"]', 1),
    ('Fh, Fc_, Fa, Ft = box("h32_two36", "F_raw")', 'Fh, Fc_, Fa, Ft = box("ref_two36", "F_raw")', 1),
    ('Lr = float(com["h32_two36"]["Lr"])', 'Lr = float(com["ref_two36"]["Lr"])', 1),
    ('for cell in ("S4", "S3", "S2"):', 'for cell in ("S2",):', 1),
]

SUB_S3 = [  # (old, new, expected count) on combine.py
    ('S3_SOLVES = ("h32_two35", "h32_two36", "h32_two37")', 'S3_SOLVES = ("ref_two36",)', 1),
    ('S3_LINES = {"h32_two35": (37, 35), "h32_two36": (39, 36), "h32_two37": (41, 37)}',
     'S3_LINES = {"ref_two36": (99, 36)}', 1),
    ('"GC_h32_two36"', '"GC_ref_two36"', 2),
    ('DIMS_S3, DIMS_S1 = (200, 501), (400, 1001)', 'DIMS_S3, DIMS_S1 = (256, 641), (320, 641)', 1),
    ('r[0] in ("S3", "scalar")', 'r[0] in ("S2", "scalar")', 1),
    ('r[0] == "S3"', 'r[0] == "S2"', 5),
    ('r[0] in ("S3", "S3-sens")', 'r[0] in ("S2",)', 1),
    ('out.append(["S3", "X3", "G_h32", ', 'out.append(["S2", "X2", "G_ref", ', 1),
    ('S1_LINES = {23: 45, 24: 47, 25: 49}', 'S1_LINES = {23: 65, 24: 67, 25: 69}', 1),
    ('S1_SINGLE = 43', 'S1_SINGLE = 63', 1),
    ('head = ["S1", "100|X3-1|", "G_h16", "%s:34" % VER_B, "1.9263"]',
     'head = ["S1", "100|X3-1|", "G_r80", "%s:37" % VER_B, "1.8808"]', 1),
    ('assert c["id"] == "G_h16"', 'assert c["id"] == "G_r80"', 1),
    ('assert s0["id"] == "G_h16"', 'assert s0["id"] == "G_r80"', 1),
    ('    tol = [r for r in csv.DictReader(open(TOL_C, newline="")) if r["grid"] == "G_h16" and r["bc"] == "two" and r["R0"] == "24"]\n'
     '    assert len(tol) == 1\n'
     '    tol = tol[0]\n'
     '    vrow = open(VER_B).read().split("\\n")[33].split(",")\n'
     '    assert vrow[:4] == ["Q1-cell", "X3", "G_h16", "24"]\n'
     '    for nm, a, b, src in (("X3_1e-11 (regenerated E,F)", tol["X3_1e-11"], "%.10f" % xg, TOL_C + ":4"),\n'
     '                          ("100|X3-1| %.4f (committed strings)", vrow[4], "%.4f" % (100 * abs(xh - 1)), VER_B + ":34")):',
     '    vrow = open(VER_B).read().split("\\n")[36].split(",")\n'
     '    assert vrow[:4] == ["Q1-cell", "X3", "G_r80", "24"]\n'
     '    for nm, a, b, src in (("X3 %.17g regenerated E,F == committed strings (no stage2c row for G_r80)", "%.17g" % xh, "%.17g" % xg, LAD_B),\n'
     '                          ("100|X3-1| %.4f (committed strings)", vrow[4], "%.4f" % (100 * abs(xh - 1)), VER_B + ":37")):', 1),
    ('    margin = 100 * (X - 1) - THR1\n', '    margin = THR1 - 100 * (X - 1)\n', 1),
    ('    ok = mstr == "0.0263"\n'
     '    rep.append(["S1", "PREREG s4 (derived string)", "stage-1 bounds.csv S1 row", "R0=24", "margin pp (rounded down, 4 dp)", "0.0263", mstr, int(ok)])',
     '    ok = abs(margin - (THR1 - Fr("1.8808"))) <= Fr(5, 10 ** 5)\n'
     '    rep.append(["S1", "PREREG s5a s3 (|margin-(1.9-1.8808)|<=5e-5)", VER_B + ":37", "R0=24", "margin pp (rounded down, 4 dp); within half unit=%d" % int(ok), "0.0192", mstr, int(ok)])', 1),
    ('    dpp = abs(Fr(tol["dX3_pp"]))\n'
     '    okp = Btot >= dpp\n'
     '    ctl.append(["S1", "cell", "(iv) proxy falsification test B_tot >= |dX3_pp| (stage2c tolerance.csv:4)", "B_tot=%s |dX3|=%s" % (m.sci(Btot, 4, "up"), tol["dX3_pp"].lstrip("-")), "PASS" if okp else "FAIL"])\n'
     '    if not okp: why.append("proxy falsification test failed")\n',
     '    okp = None\n'
     '    ctl.append(["S1", "cell", "(iv) proxy falsification test: no stage2c tolerance row for G_r80 (PREREG s5a s3)", "B_tot=%s" % m.sci(Btot, 4, "up"), "NOT AVAILABLE"])\n', 1),
    ('            assert lo > THR1\n', '            assert hi < THR1\n', 1),
    ('"B_tot>=|dX3 1e-11->1e-13|=%s: %s" % (tol["dX3_pp"].lstrip("-"), okp)', '"(iv) NOT AVAILABLE"', 1),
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
    exec(compile(subst(src, subs, os.path.basename(path)), path + " [s5a-specialised]", "exec"), mod.__dict__)
    return mod


def load_s2_5a():
    m = load_sub(S2PATH, SUB_S2, "run_algb2_s5a")
    m.FIELDS = [f for f in m.FIELDS if f != "Q_tot"]      # stage-3 rule 2: Q_tot via qdiag (PREREG s5a s3)
    return m


def build():
    c = load_sub(S3PATH, SUB_S3, "combine_s5a")
    c.SEAL = SEAL5
    c.load_s2 = load_s2_5a
    orig = c.stamps

    def stamps5(rawdir, cell, names, cert_names):
        notrun, bad = orig(rawdir, "S1", ALL_NAMES, ALL_CERT)
        mine = set(names)
        # a non-zero exit counts against the cell that depends on it; gate failures and evidence errors count for all
        notrun = [r for r in notrun if (r.split(" exit=")[0] in mine) or " exit=" not in r]
        return notrun, bad
    c.stamps = stamps5
    return c


LABEL = {"S2": "C1", "S3": "C1", "S1": "C2"}
BOUND_VERDICTS = ("BOUND-BELOW-MARGIN", "BOUND-EXCEEDS-MARGIN")
NUM_FIELDS = range(5, 13)     # Xhat_pct .. proxy_iv: every field derived from the regenerated iterate
SUPP = "<suppressed: no certified bound>"


def suppress(b, rep, ctl):
    """Revision r1 (review F1; REPORT deviation D2). Can only REMOVE certificates and output, never add them.
    (a) A cell keeps a bound verdict only if it has >= 1 reproduction row and every one of its rows has match == 1
        (independent re-check of the inherited rule); otherwise it becomes NOT-CERTIFIED.
    (b) For every cell whose verdict is not a bound verdict, all numerical fields derived from the regenerated iterate
        (Xhat, margin, B_alg, B_eval, B_tot, enclosure, proxy) are blanked in bounds.csv / stdout, and any B_tot value
        in that cell's controls.csv rows is replaced by a suppression marker."""
    out, dead = [], set()
    for r in b:
        r = list(r)
        mine = [x for x in rep if x[0] == r[0]]
        if r[13] in BOUND_VERDICTS and (not mine or any(str(x[7]) != "1" for x in mine)):
            r[13] = "NOT-CERTIFIED"
            r[14] = ((r[14] + "; ") if r[14] else "") + "committed-string reproduction failed or missing (s5a fail-closed)"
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


def main(rawdir, outdir):
    c = build()
    m = c.load_s2()
    os.makedirs(outdir, exist_ok=True)
    try:
        b1, r1, p1, k1 = c.s3(rawdir, m)
    except Exception as ex:
        b1, r1, p1, k1 = [["S2", "X2", "G_ref"] + [""] * 10 + ["NOT-CERTIFIED", "combiner exception %r" % ex]], [], [], []
    try:
        b2, r2, p2, k2 = c.s1(rawdir, m)
    except Exception as ex:
        b2, r2, p2, k2 = [["S1", "100|X3-1|", "G_r80"] + [""] * 10 + ["NOT-CERTIFIED", "combiner exception %r" % ex]], [], [], []
    relab = lambda rows: [[LABEL.get(r[0], r[0])] + list(r[1:]) for r in rows]
    b = relab(b1) + relab(b2)
    b.append(["C3", "X2", "G_h16", "data/lab/b6d/stage2/verdict.csv:113", "1.0881538"] + [""] * 8 +
             ["NOT-RUN (operational)", "not run in stage 5a by design (PREREG s3, s6); runtime projection only"])
    rep, pre, ctl = relab(r1) + relab(r2), relab(p1) + relab(p2), relab(k1) + relab(k2)
    b, ctl = suppress(b, rep, ctl)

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
