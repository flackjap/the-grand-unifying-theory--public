#!/usr/bin/env python3
"""Fail-closed regression control for combine5b.py (task t1226-994c1b, PREREG s5). Standard library only.

Usage (repository root):  python3 -I sim/lab/b6d/alg_bound_s5b_t1226-994c1b/regress5b.py RAWDIR WORKDIR
WORKDIR must be in the scratch area. For each mutation the raw evidence is copied to WORKDIR/<id>/, one record is
corrupted, and combine5b.main() is re-run. Adapted from the stage-5a r1 regression (regress5a.py).

Expectations fixed in this file:
  * baseline: verdict == EXPECTED_BASELINE (the outcome of the single batch, written here after the batch and
    disclosed in REPORT s7 because the outcome is the question), AND an independent re-check: a bound verdict requires
    >= 1 repro row, every repro row literally equal (committed == compared) with flag 1, and the bounds.csv strings
    B_tot / margin giving the stated inequality (BBM iff B_tot < margin, exact decimal arithmetic);
    bounds.csv, repro.csv, premise_checks.csv byte-identical to the committed files in EXPECT_DIR;
  * each mutation m01-m19 (PREREG s5): C3 not BOUND-BELOW-MARGIN, and in the stated category set;
  * suppression invariant on every case: no iterate-derived number for a non-bound verdict (bounds.csv, stdout,
    controls.csv B_tot; revision 1: also any digit in the value column of premise_checks.csv / controls.csv outside
    the fixed allowlist ALLOW_PRE / ALLOW_CTL).
Revision 1: S5B_MODE=synthetic selects the scratch-only forced-certificate case (make_synth); its expected baseline is
"any bound verdict" and the bound category / numbers are never printed. Exits 0 only if every case behaves as expected.
"""
import contextlib
import csv
import io
import os
import re
import shutil
import sys
from fractions import Fraction as Fr

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import combine5b  # noqa: E402

BBM = "BOUND-BELOW-MARGIN"
BEM = "BOUND-EXCEEDS-MARGIN"
NC = "NOT-CERTIFIED"
NR = "NOT-RUN (operational)"
EXPECTED_BASELINE = {"C3": NC}      # outcome of the single batch (REPORT D2); the pre-run placeholder was BBM
EXPECTED_BASELINE_SYNTH = {"C3": frozenset([BBM, BEM])}   # r1 synthetic forced-certificate case: any bound verdict
EXPECT_DIR = os.environ.get("S5B_EXPECT_DIR", os.path.normpath(os.path.join(
    HERE, "..", "..", "..", "..", "data", "lab", "b6d", "alg_bound_s5b-t1226-994c1b")))
BYTE_FILES = ("bounds.csv", "repro.csv", "premise_checks.csv")
J = os.path.join


def run(raw, out):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        v = combine5b.main(raw, out)
    return v, buf.getvalue()


def leaks(out, stdout):
    bad = []
    rows = list(csv.reader(open(J(out, "bounds.csv"), newline="")))[1:]
    dead = {r[0] for r in rows if r[13] not in (BBM, BEM)}
    for r in rows:
        if r[0] in dead and any(r[i] for i in range(5, 13)):
            bad.append("bounds.csv:%s" % r[0])
    for l in stdout.split("\n"):
        f = l.split(",")
        if len(f) >= 14 and f[0] in dead and any(f[i] for i in range(5, 13)):
            bad.append("stdout:%s" % f[0])
    for r in list(csv.reader(open(J(out, "controls.csv"), newline="")))[1:]:
        if r[0] in dead and re.search(r"B_tot=[0-9.]", ",".join(r)):
            bad.append("controls.csv:%s" % r[0])
        if r[0] in dead and (r[2].startswith("(iv) proxy") or r[2].startswith("info DWR")) and r[4] != "SUPPRESSED":
            bad.append("controls.csv:%s:%s" % (r[0], r[2][:20]))
        # r1 (review R1): any digit in the value column of a non-allowlisted row is a leak
        if r[0] in dead and r[2] not in ALLOW_CTL and re.search(r"\d", r[3]):
            bad.append("controls.csv:value:%s:%s" % (r[0], r[2][:24]))
    for r in list(csv.reader(open(J(out, "premise_checks.csv"), newline="")))[1:]:
        if r[0] in dead and r[2] not in ALLOW_PRE and re.search(r"\d", r[3]):
            bad.append("premise_checks.csv:value:%s:%s" % (r[0], r[2][:24]))
    return bad


# r1 allowlist, written here independently of combine5b.KEEP_PRE / KEEP_CTL (rows not derived from the stopped
# iterate: matrix-only quantities of A(psi2), process exit status, committed-string Q_tot reproduction evidence)
ALLOW_PRE = frozenset(["unset_rows==0", "offdiag_positive==0 (Z-matrix)", "diag_nonpositive==0", "barrier ok",
                       "norm barrier ok", "info normA_inv in [LB,UB]", "info min_rowsum"])
ALLOW_CTL = frozenset(["(iii-b) understated norm rejected",
                       "process exit status / status-record consistency (revision 1)",
                       "INFO tool REPRO Q_tot vs committed (not gating, PREREG s3 rule 3)"])
# r1 (review R2): synthetic forced-certificate mode, scratch only. The committed E_tot string is written into the
# REPRO and EVAL records of both tool files so that the bound path is exercised. It is a SOFTWARE control: its bound
# category and every number are withheld from all printed output (they would be uncertified iterate-derived numbers).
SYNTH = os.environ.get("S5B_MODE") == "synthetic"
SYN_REPRO = ("E_tot=4.929375182285297e+01", "E_tot=4.929375182285298e+01")
SYN_EVAL = ("EVAL,E_tot=4.92937518228529683e+01", "EVAL,E_tot=4.92937518228529800e+01")


def make_synth(raw, dst):
    if os.path.exists(dst):
        shutil.rmtree(dst)
    shutil.copytree(raw, dst)
    for f in ("h16_two36.txt", "GC_h16_two36.txt"):
        p = J(dst, f)
        t = open(p).read()
        for old, new in (SYN_REPRO, SYN_EVAL):
            assert t.count(old) == 1, (f, old)
            t = t.replace(old, new)
        open(p, "w").write(t)


def show(v):
    """category printed to logs; in synthetic mode a bound category is withheld"""
    if isinstance(v, dict):
        return {k: show(x) for k, x in v.items()}
    if isinstance(v, (set, frozenset)):
        return sorted(show(x) for x in v)
    return "BOUND-(category withheld)" if SYNTH and v in (BBM, BEM) else v


def independent(out, verdict):
    """independent re-check of a bound verdict from the written CSVs; returns list of problems"""
    if verdict not in (BBM, BEM):
        return []
    prob = []
    rep = list(csv.reader(open(J(out, "repro.csv"), newline="")))[1:]
    mine = [r for r in rep if r[0] == "C3"]
    if not mine: prob.append("no repro rows")
    for r in mine:
        if r[5] != r[6] or r[7] != "1": prob.append("repro row not literal match: %s %s" % (r[3], r[4]))
    b = [r for r in list(csv.reader(open(J(out, "bounds.csv"), newline="")))[1:] if r[0] == "C3"]
    if len(b) != 1:
        return prob + ["C3 rows=%d" % len(b)]
    b = b[0]
    try:
        bt, mg = Fr(b[9]), Fr(b[6])
        if (verdict == BBM) != (bt < mg): prob.append("verdict contradicts B_tot=%s vs margin=%s" % (b[9], b[6]))
        if b[4] != "1.0881538": prob.append("committed string %r" % b[4])
    except (ValueError, ZeroDivisionError):
        prob.append("unparsable B_tot/margin %r %r" % (b[9], b[6]))
    return prob


def kvmut(path, tag, key, fn, nth=0):
    lines = open(path).read().split("\n")
    k = 0
    for i, l in enumerate(lines):
        if l.startswith(tag + ","):
            if k == nth:
                m = re.search(r"(,%s=)([^,]*)" % re.escape(key), l)
                assert m, (path, tag, key)
                lines[i] = l[:m.start(2)] + fn(m.group(2)) + l[m.end(2):]
                open(path, "w").write("\n".join(lines))
                return
            k += 1
    raise AssertionError("record %s not found in %s" % (tag, path))


def lastdigit(v):
    m = re.search(r"\d(?=(e[-+]\d+)?$)", v)
    d = v[m.start()]
    return v[:m.start()] + ("1" if d != "1" else "2") + v[m.end():]


def delete_lines(path, prefix):
    lines = [l for l in open(path).read().split("\n") if not l.startswith(prefix)]
    open(path, "w").write("\n".join(lines))


def sub_text(path, old, new):
    t = open(path).read()
    assert old in t, (path, old)
    open(path, "w").write(t.replace(old, new, 1))


def ck17(path):
    lines = open(path).read().split("\n")
    n = 0
    for i, l in enumerate(lines):
        if l.startswith("CK,"):
            f = l.split(","); f[16] = lastdigit(f[16]); lines[i] = ",".join(f); n += 1
    assert n == 1, n
    open(path, "w").write("\n".join(lines))


def stamp_exit(path, name, code):
    t = open(path).read()
    new = re.sub(r"^(%s) exit=0 " % re.escape(name), r"\1 exit=%d " % code, t, flags=re.M)
    assert new != t
    open(path, "w").write(new)


def sub_gate(path):
    t = open(path).read()
    t = re.sub(r"remaining_min=[0-9.]+", "remaining_min=10.00", t)
    open(path, "w").write(t)


M, G, Q, ST = "h16_two36.txt", "GC_h16_two36.txt", "qdiag_h16_two36.txt", "stamps_s1.txt"
NOTBOUND = {NC, NR}
MUTS = [  # (id, description, mutation, allowed categories for C3) -- PREREG s5 list m01-m19
    ("m01", "REPRO F_raw last digit", lambda d: kvmut(J(d, M), "REPRO", "F_raw", lastdigit), {NC}),
    ("m02", "REPRO E_tot last digit", lambda d: kvmut(J(d, M), "REPRO", "E_tot", lastdigit), {NC}),
    ("m03", "REPRO F_ext last digit", lambda d: kvmut(J(d, M), "REPRO", "F_ext", lastdigit), {NC}),
    ("m04", "qdiag CK Q_tot (field 17) last digit", lambda d: ck17(J(d, Q)), {NC}),
    ("m05", "BARRIER_E ok=0", lambda d: kvmut(J(d, M), "BARRIER_E", "ok", lambda v: "0"), {NC}),
    ("m06", "PREMISE offdiag_positive=1", lambda d: kvmut(J(d, M), "PREMISE", "offdiag_positive", lambda v: "1"), {NC}),
    ("m07", "WALL record removed", lambda d: delete_lines(J(d, M), "WALL,"), NOTBOUND),
    ("m08", "GRADCHECK file removed", lambda d: os.remove(J(d, G)), NOTBOUND),
    ("m09", "GRADCHECK passF=0", lambda d: kvmut(J(d, G), "GRADCHECK", "passF", lambda v: "0"), {NC}),
    ("m10", "MMS case 0 pass=0", lambda d: kvmut(J(d, M), "MMS", "pass", lambda v: "0"), {NC}),
    ("m11", "NEG_a rejected=0", lambda d: kvmut(J(d, M), "NEG_a_shifted_barrier", "rejected", lambda v: "0"), {NC}),
    ("m12", "NEG_c rejected=0", lambda d: kvmut(J(d, M), "NEG_c_half_barrier", "rejected", lambda v: "0"), {NC}),
    ("m13", "DWR:F_ext rho inflated to 1e-2", lambda d: kvmut(J(d, M), "DWR", "rho", lambda v: "1.000000e-02", nth=1), {BEM, NC}),
    ("m14", "status: h16_two36 exit=142 (alarm)", lambda d: stamp_exit(J(d, ST), "h16_two36", 142), {NR}),
    ("m15", "status: h16_two36 exit=1", lambda d: stamp_exit(J(d, ST), "h16_two36", 1), {NR}),
    ("m16", "status: qdiag_h16_two36 exit=1", lambda d: stamp_exit(J(d, ST), "qdiag_h16_two36", 1), {NR}),
    ("m17", "status file missing", lambda d: os.remove(J(d, ST)), {NC}),
    ("m18", "gate START -> NOT-RUN with remaining 10.00", lambda d: (sub_text(J(d, ST), "-> S1 START", "-> S1 NOT-RUN"),
                                                                    sub_gate(J(d, ST))), {NR}),
    ("m19", "main output file removed", lambda d: os.remove(J(d, M)), NOTBOUND),
]


def main(raw, work):
    os.makedirs(work, exist_ok=True)
    fails = 0
    bo = J(work, "base_out")
    base, bstd = run(raw, bo)
    if SYNTH:
        okv = all(base.get(c) in EXPECTED_BASELINE_SYNTH[c] for c in EXPECTED_BASELINE_SYNTH)
    else:
        okv = all(base.get(c) == v for c, v in EXPECTED_BASELINE.items())
    diff = [f for f in BYTE_FILES if not os.path.exists(J(EXPECT_DIR, f))
            or open(J(bo, f), "rb").read() != open(J(EXPECT_DIR, f), "rb").read()]
    ind = independent(bo, base.get("C3"))
    lk = leaks(bo, bstd)
    okb = okv and not diff and not lk and not ind
    print("BASELINE,%s,verdicts=%s,expected=%s,byte_mismatch=%s,independent=%s,leaks=%s" % (
        "PASS" if okb else "FAIL", show(base), show(EXPECTED_BASELINE_SYNTH if SYNTH else EXPECTED_BASELINE), diff,
        ("%d problem(s)" % len(ind)) if SYNTH else ind, lk))
    fails += 0 if okb else 1
    for mid, desc, fn, cats in MUTS:
        d = J(work, mid)
        if os.path.exists(d):
            shutil.rmtree(d)
        shutil.copytree(raw, d)
        try:
            fn(d)
        except Exception as ex:
            print("%s,MUTATION-NOT-APPLIED,%s,%r" % (mid, desc, ex)); fails += 1; continue
        try:
            v, std = run(d, J(d, "out"))
        except BaseException as ex:
            print("%s,COMBINER-RAISED,%s,%r" % (mid, desc, ex)); fails += 1; continue
        c3 = v.get("C3")
        lk = leaks(J(d, "out"), std)
        ok = c3 != BBM and c3 in cats and not lk and not independent(J(d, "out"), c3)
        print("%s,%s,%s,C3=%s,allowed=%s,leaks=%s" % (mid, "PASS" if ok else "FAIL", desc, show(c3),
                                                      sorted(cats) if not SYNTH else show(set(cats)), lk))
        fails += 0 if ok else 1
    print("SUMMARY,%d mutations + baseline,%d failures" % (len(MUTS), fails))
    return fails


if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1], sys.argv[2]) else 0)
