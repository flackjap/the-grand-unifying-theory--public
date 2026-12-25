#!/usr/bin/env python3
"""C4 combiner smoke test (task t1225-e152b2; PREREG s4 C4). Standard library only.

Usage (repository root):  python3 -I sim/lab/b6d/alg_bound_s4a_t1225-e152b2/smoke4.py SCRATCHDIR OUTCSV
Applies the stage-3 S1 branch combine.s1() to the COMMITTED stage-1 P1 raw files (G_ref, R=23/24/25 + GRADCHECK).
combine.py itself is not modified: a scratch copy is made in SCRATCHDIR with the grid/cell constants and literals listed
in SUBS substituted (each substitution must match exactly the stated number of times), and its `stamps` is replaced
by combine4.stamps4 via combine4.run_s1. The segment status records used here are SYNTHETIC (written now, after the
seal) and only exercise the stage-4 status mapping; they are not provenance of the committed stage-1 P1 files.
"""
import csv
import datetime as dt
import os
import shutil
import sys
from fractions import Fraction as Fr

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import combine4  # noqa: E402

ROOT = os.getcwd()
S3DIR = os.path.join(ROOT, "sim/lab/b6d/alg_bound_s3_t1225-91c627")
RAW1 = "data/lab/b6d/alg_bound-t1224-4a0c60"
B3_STAGE1 = Fr("5.873619e-4")             # stage-1 bounds.csv P1 row, B_pp
TOL_REL = Fr(1, 10 ** 4)                   # PREREG s4 C4
SUBS = [  # (old, new, expected count) -- P1 = G_ref, R0=24, bc=two (stage-1 cell)
    ('HERE = os.path.dirname(os.path.abspath(__file__))', 'HERE = %r' % S3DIR, 1),
    ('DIMS_S3, DIMS_S1 = (200, 501), (400, 1001)', 'DIMS_S3, DIMS_S1 = (200, 501), (256, 641)', 1),
    ('S1_LINES = {23: 45, 24: 47, 25: 49}', 'S1_LINES = {23: 5, 24: 7, 25: 9}', 1),
    ('S1_SINGLE = 43', 'S1_SINGLE = 3', 1),
    ('head = ["S1", "100|X3-1|", "G_h16", "%s:34" % VER_B, "1.9263"]', 'head = ["P1", "100|X3-1|", "G_ref", "%s:28" % VER_B, "1.9015"]', 1),
    ('assert c["id"] == "G_h16"', 'assert c["id"] == "G_ref"', 1),
    ('assert s0["id"] == "G_h16"', 'assert s0["id"] == "G_ref"', 1),
    ('r["grid"] == "G_h16" and r["bc"] == "two" and r["R0"] == "24"', 'r["grid"] == "G_ref" and r["bc"] == "two" and r["R0"] == "24"', 1),
    ('open(VER_B).read().split("\\n")[33]', 'open(VER_B).read().split("\\n")[27]', 1),
    ('assert vrow[:4] == ["Q1-cell", "X3", "G_h16", "24"]', 'assert vrow[:4] == ["Q1-cell", "X3", "G_ref", "24"]', 1),
    ('"0.0263"', '"0.0015"', 2),
]
FILES = {"S1_R23": "raw_P1_R23.txt", "S1_R24": "raw_P1_R24.txt", "S1_R25": "raw_P1_R25.txt", "GC_S1_R24": "raw_GRADCHECK_R24.txt"}


def make_copy(scr):
    s = open(os.path.join(S3DIR, "combine.py")).read()
    for a, b, n in SUBS:
        assert s.count(a) == n, (a, s.count(a))
        s = s.replace(a, b)
    dst = os.path.join(scr, "combine_p1_smoke.py")
    open(dst, "w").write(s)
    return combine4.load_module(dst, "combine_p1_smoke")


def ts(t):
    return t.strftime("%Y-%m-%dT%H:%M:%SZ")


def make_segdir(scr, name="segs"):
    """Synthetic 2-segment status records for the committed P1 files (main runs: seg1 exit 75, seg2 exit 0; GC: seg1 0)."""
    d = os.path.join(scr, name)
    shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    t0 = dt.datetime.now(dt.timezone.utc).replace(microsecond=0, tzinfo=None)
    te = t0 + dt.timedelta(minutes=60)
    L = ["GATE4 seg=1 t_now=%s T_end=%s remaining_min=60.00 required=50 -> START" % (ts(t0), ts(te)), "S1 start %s" % ts(t0)]
    for n, f in FILES.items():
        body = open(os.path.join(RAW1, f), "rb").read()
        if n.startswith("GC"):
            open(os.path.join(d, n + ".seg1.out"), "wb").write(body)
            L.append("%s seg=1 exit=0 start=%s end=%s" % (n, ts(t0), ts(t0)))
        else:
            open(os.path.join(d, n + ".seg1.out"), "wb").write(b"".join(body.splitlines(True)[:3]))
            open(os.path.join(d, n + ".seg2.out"), "wb").write(body)
            L.append("%s seg=1 exit=75 start=%s end=%s" % (n, ts(t0), ts(t0)))
        open(os.path.join(d, n + ".txt"), "wb").write(body)
    L.append("GATE4 seg=2 t_now=%s T_end=%s remaining_min=60.00 required=12 -> START" % (ts(t0), ts(te)))
    for n in FILES:
        if not n.startswith("GC"):
            L.append("%s seg=2 exit=0 start=%s end=%s" % (n, ts(t0), ts(t0)))
    L.append("S1 end %s" % ts(t0))
    open(os.path.join(d, "segments_s1.txt"), "w").write("\n".join(L) + "\n")
    return d


def stage1_radii_exact():
    """Diagnostic only (explains B_alg - B3): exact-rational corners with the stage-1 radii (no half-unit widening)."""
    def rec(path, key, J=None):
        for ln in open(path):
            p = ln.strip().split(",")
            if p[0] == key and (J is None or p[1] == J):
                return dict(x.split("=", 1) for x in p[1:] if "=" in x)
    lad = open("data/lab/b6d/stage2b/ladder.csv").read().split("\n")
    hdr = lad[0].split(",")
    com = {R: dict(zip(hdr, lad[l - 1].split(","))) for R, l in ((23, 5), (24, 7), (25, 9))}
    s0 = dict(zip(hdr, lad[2].split(",")))
    om, C, E1, Q1 = (Fr(float(s0[k])) for k in ("S1_omega", "S1_C_1d", "E_tot", "Q_tot"))
    Q = {R: Fr(float(com[R]["Q_tot"])) for R in (23, 25)}
    EQ = lambda E, R: (E - 2 * E1) - (1 - C / R) * om * (Q[R] - 2 * Q1)
    f = lambda a, b, c: (-(EQ(b, 25) - EQ(a, 23)) / 2) / c
    bx = []
    for R, J in ((23, "E_tot"), (25, "E_tot"), (24, "F_ext")):
        d = rec(os.path.join(RAW1, "raw_P1_R%d.txt" % R), "DWR", J)
        c = Fr(float(com[R][J])) - Fr(float(d["eta"]))
        bx.append((c - Fr(float(d["rho"])), c + Fr(float(d["rho"]))))
    srcf = {R: (float(com[R]["E_tot"]), float(com[R]["Q_tot"]), float(com[R]["F_ext"])) for R in (23, 24, 25)}
    E1f, Q1f, omf, Cf = float(s0["E_tot"]), float(s0["Q_tot"]), float(s0["S1_omega"]), float(s0["S1_C_1d"])
    EQf = lambda R: (srcf[R][0] - 2 * E1f) - (1.0 - Cf / R) * omf * (srcf[R][1] - 2 * Q1f)
    X = Fr((-(EQf(25) - EQf(23)) / 2.0) / srcf[24][2])
    cs = [f(*[b[(k >> i) & 1] for i, b in enumerate(bx)]) for k in range(8)]
    return 100 * max(abs(v - X) for v in cs)


def main(scr, outcsv):
    os.makedirs(scr, exist_ok=True)
    comb = make_copy(scr)
    seg = make_segdir(scr)
    b, r, p, c = combine4.run_s1(seg, comb)
    combine4.write_all(os.path.join(scr, "smoke_out"), b, r, p, c, comb)
    row = b[0]
    verdict, why = row[13], row[14]
    Balg, Btot = (Fr(row[7]), Fr(row[9])) if row[7] else (None, None)
    rel = (Balg / B3_STAGE1 - 1) if Balg is not None else None
    ok = rel is not None and abs(rel) <= TOL_REL
    Bnw = stage1_radii_exact()
    hdr = ["cell", "B_alg_pp_rounded_up", "B_eval_pp_rounded_up", "B_tot_pp_rounded_up", "B3_stage1_pp", "rel_diff_Balg_vs_B3",
           "tolerance_rel", "C4_pass", "diag_B_exact_stage1_radii_pp", "diag_widening_share_of_diff", "margin_pp_rounded_down",
           "verdict_under_stage3_rules_P1", "reason", "repro_mismatches", "control_FAIL_rows"]
    nrep = sum(1 for x in r if str(x[7]) != "1" or x[5] != x[6])
    nfail = sum(1 for x in c if x[4] == "FAIL")
    share = ((Balg - Bnw) / (Balg - B3_STAGE1)) if (Balg is not None and Balg != B3_STAGE1) else ""
    out = [row[0], row[7], row[8], row[9], "5.873619e-04", "%.3e" % float(rel) if rel is not None else "", "1e-04", int(ok),
           "%.10e" % float(Bnw), "%.4f" % float(share) if share != "" else "", row[6], verdict, why, nrep, nfail]
    with open(outcsv, "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n"); w.writerow(hdr); w.writerow(out)
    print(",".join(hdr)); print(",".join(str(x) for x in out))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
