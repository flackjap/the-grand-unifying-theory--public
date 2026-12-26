#!/usr/bin/env python3
"""Fail-closed regression control for combine5a.py (task t1226-4862d7, PREREG s5). Standard library only.

Usage (repository root):  python3 -I sim/lab/b6d/alg_bound_s5a_t1226-4862d7/regress5a.py RAWDIR WORKDIR
WORKDIR must be in the scratch area. For each mutation the raw evidence is copied to WORKDIR/<id>/, one record is
corrupted, and combine5a.main() is re-run.

Revision r1 (review F1/F2; REPORT deviation D2). Expectations are fixed in this file. They are NOT read from the
observed baseline:
  * baseline: verdicts must equal EXPECTED_BASELINE, and the bounds.csv, repro.csv and premise_checks.csv written for
    the baseline must be byte-identical to the committed files in EXPECT_DIR (default: the committed stage-5a data
    directory; override with env S5A_EXPECT_DIR);
  * each mutation: the targeted cells must not be BOUND-BELOW-MARGIN and, where a category is stated, must have
    exactly that category (exit-status and gate mutations: NOT-RUN; reproduction mutations: NOT-CERTIFIED);
    untouched cells must keep their EXPECTED_BASELINE verdict where stated;
  * invariant on every case (baseline included): a cell whose verdict is not a bound verdict has every numerical
    field (Xhat .. proxy_iv) empty in bounds.csv AND in stdout, and no numeric B_tot value in its controls.csv rows.
Prints one line per case and a final SUMMARY line. Exits 0 only if every case behaves as expected.
"""
import contextlib
import csv
import io
import os
import re
import shutil
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import combine5a  # noqa: E402

BBM = "BOUND-BELOW-MARGIN"
BEM = "BOUND-EXCEEDS-MARGIN"
NC = "NOT-CERTIFIED"
NR = "NOT-RUN (operational)"
EXPECTED_BASELINE = {"C1": BBM, "C2": BBM, "C3": NR}      # fixed (r1); not taken from the observed baseline
EXPECT_DIR = os.environ.get("S5A_EXPECT_DIR", os.path.normpath(os.path.join(
    HERE, "..", "..", "..", "..", "data", "lab", "b6d", "alg_bound_s5a-t1226-4862d7")))
BYTE_FILES = ("bounds.csv", "repro.csv", "premise_checks.csv")


def run(raw, out):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        v = combine5a.main(raw, out)
    return v, buf.getvalue()


def leaks(out, stdout):
    """suppression-invariant violations: non-empty fields derived from the iterate of a cell without a bound verdict"""
    bad = []
    rows = list(csv.reader(open(os.path.join(out, "bounds.csv"), newline="")))[1:]
    dead = {r[0] for r in rows if r[13] not in (BBM, BEM)}
    for r in rows:
        if r[0] in dead and any(r[i] for i in range(5, 13)):
            bad.append("bounds.csv:%s" % r[0])
    for l in stdout.split("\n"):
        f = l.split(",")
        if len(f) >= 14 and f[0] in dead and any(f[i] for i in range(5, 13)):
            bad.append("stdout:%s" % f[0])
    for r in list(csv.reader(open(os.path.join(out, "controls.csv"), newline="")))[1:]:
        if r[0] in dead and re.search(r"B_tot=[0-9.]", ",".join(r)):
            bad.append("controls.csv:%s" % r[0])
    if "C3" not in dead:
        bad.append("C3 not suppressed")
    return bad


def kvmut(path, tag, key, fn, nth=0):
    """apply fn to the value of key in the nth line starting with tag+','"""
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
    for i, l in enumerate(lines):
        if l.startswith("CK,"):
            f = l.split(","); f[16] = lastdigit(f[16]); lines[i] = ",".join(f)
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


J = os.path.join
MUTS = [
    # id, description, function(dir), targeted cell(s), required category or None (= any non-BBM), untouched cells
    # m05, m06, m15, m19 (status record says exit=0 but the output is empty, missing or lacks WALL): the stamps
    # wrapper in combine5a.py attributes such status-evidence errors to BOTH cells (fail closed), so no expectation
    # is placed on the untouched cell (REPORT deviation D1; first run: combiner_regression_first_run.txt).
    ("m01", "C1 REPRO F_raw last digit", lambda d: kvmut(J(d, "ref_two36.txt"), "REPRO", "F_raw", lastdigit), ["C1"], NC, ["C2"]),
    ("m02", "C1 qdiag CK Q_tot (field 17) last digit", lambda d: ck17(J(d, "qdiag_ref_two36.txt")), ["C1"], NC, ["C2"]),
    ("m03", "C1 BARRIER_E ok=0", lambda d: kvmut(J(d, "ref_two36.txt"), "BARRIER_E", "ok", lambda v: "0"), ["C1"], NC, ["C2"]),
    ("m04", "C1 PREMISE offdiag_positive=1", lambda d: kvmut(J(d, "ref_two36.txt"), "PREMISE", "offdiag_positive", lambda v: "1"), ["C1"], NC, ["C2"]),
    ("m05", "C1 WALL record removed", lambda d: delete_lines(J(d, "ref_two36.txt"), "WALL,"), ["C1"], None, []),
    ("m06", "C1 GRADCHECK file removed", lambda d: os.remove(J(d, "GC_ref_two36.txt")), ["C1"], None, []),
    ("m07", "C1 GRADCHECK passF=0 (amp 1e-04)", lambda d: kvmut(J(d, "GC_ref_two36.txt"), "GRADCHECK", "passF", lambda v: "0"), ["C1"], NC, ["C2"]),
    ("m08", "C1 MMS case 0 pass=0", lambda d: kvmut(J(d, "ref_two36.txt"), "MMS", "pass", lambda v: "0"), ["C1"], NC, ["C2"]),
    ("m09", "C1 NEG_a rejected=0", lambda d: kvmut(J(d, "ref_two36.txt"), "NEG_a_shifted_barrier", "rejected", lambda v: "0"), ["C1"], NC, ["C2"]),
    ("m10", "C1 DWR:F_ext rho inflated to 1e-2", lambda d: kvmut(J(d, "ref_two36.txt"), "DWR", "rho", lambda v: "1.000000e-02", nth=1), ["C1"], BEM, ["C2"]),
    ("m11", "C2 R23 REPRO E_tot last digit", lambda d: kvmut(J(d, "S1_R23.txt"), "REPRO", "E_tot", lastdigit), ["C2"], NC, ["C1"]),
    ("m12", "C2 R24 REPRO F_ext last digit", lambda d: kvmut(J(d, "S1_R24.txt"), "REPRO", "F_ext", lastdigit), ["C2"], NC, ["C1"]),
    ("m13", "C2 R25 BARRIER_E ok=0", lambda d: kvmut(J(d, "S1_R25.txt"), "BARRIER_E", "ok", lambda v: "0"), ["C2"], NC, ["C1"]),
    ("m14", "C2 R24 PREMISE offdiag_positive=1", lambda d: kvmut(J(d, "S1_R24.txt"), "PREMISE", "offdiag_positive", lambda v: "1"), ["C2"], NC, ["C1"]),
    ("m15", "C2 GRADCHECK file removed", lambda d: os.remove(J(d, "GC_S1_R24.txt")), ["C2"], None, []),
    ("m16", "C2 R23 MMS case 0 pass=0", lambda d: kvmut(J(d, "S1_R23.txt"), "MMS", "pass", lambda v: "0"), ["C2"], NC, ["C1"]),
    ("m17", "C2 R25 NEG_c rejected=0", lambda d: kvmut(J(d, "S1_R25.txt"), "NEG_c_half_barrier", "rejected", lambda v: "0"), ["C2"], NC, ["C1"]),
    ("m18", "C2 R24 DWR:F_ext rho inflated to 1e-2", lambda d: kvmut(J(d, "S1_R24.txt"), "DWR", "rho", lambda v: "1.000000e-02", nth=1), ["C2"], BEM, ["C1"]),
    ("m19", "C2 R25 output file removed", lambda d: os.remove(J(d, "S1_R25.txt")), ["C2"], None, []),
    ("m20", "status: S1_R24 exit=142 (alarm)", lambda d: stamp_exit(J(d, "stamps_s1.txt"), "S1_R24", 142), ["C2"], NR, ["C1"]),
    ("m21", "status: ref_two36 exit=142 (alarm)", lambda d: stamp_exit(J(d, "stamps_s1.txt"), "ref_two36", 142), ["C1"], NR, ["C2"]),
    ("m22", "status file missing", lambda d: os.remove(J(d, "stamps_s1.txt")), ["C1", "C2"], NC, []),
    ("m23", "gate START -> NOT-RUN with remaining 10.00", lambda d: (sub_text(J(d, "stamps_s1.txt"), "-> S1 START", "-> S1 NOT-RUN"),
                                                                    sub_gate(J(d, "stamps_s1.txt"))), ["C1", "C2"], NR, []),
    ("m24", "C2 GRADCHECK q_le_qbar=0 (amp 1e-06)", lambda d: kvmut(J(d, "GC_S1_R24.txt"), "GRADCHECK", "q_le_qbar", lambda v: "0", nth=1), ["C2"], NC, ["C1"]),
    # added in revision r1 (review F2): R25 REPRO digit, literal exit=1 for each cell, further REPRO digits
    ("m25", "C2 R25 REPRO E_tot last digit", lambda d: kvmut(J(d, "S1_R25.txt"), "REPRO", "E_tot", lastdigit), ["C2"], NC, ["C1"]),
    ("m26", "status: S1_R23 exit=1", lambda d: stamp_exit(J(d, "stamps_s1.txt"), "S1_R23", 1), ["C2"], NR, ["C1"]),
    ("m27", "status: ref_two36 exit=1", lambda d: stamp_exit(J(d, "stamps_s1.txt"), "ref_two36", 1), ["C1"], NR, ["C2"]),
    ("m28", "status: qdiag_ref_two36 exit=1", lambda d: stamp_exit(J(d, "stamps_s1.txt"), "qdiag_ref_two36", 1), ["C1"], NR, ["C2"]),
    ("m29", "C1 REPRO E_tot last digit", lambda d: kvmut(J(d, "ref_two36.txt"), "REPRO", "E_tot", lastdigit), ["C1"], NC, ["C2"]),
    ("m30", "C2 R24 REPRO E_tot last digit", lambda d: kvmut(J(d, "S1_R24.txt"), "REPRO", "E_tot", lastdigit), ["C2"], NC, ["C1"]),
]


def main(raw, work):
    os.makedirs(work, exist_ok=True)
    fails = 0
    bo = J(work, "base_out")
    base, bstd = run(raw, bo)
    okv = all(base.get(c) == v for c, v in EXPECTED_BASELINE.items())
    diff = [f for f in BYTE_FILES if open(J(bo, f), "rb").read() != open(J(EXPECT_DIR, f), "rb").read()]
    lk = leaks(bo, bstd)
    okb = okv and not diff and not lk
    print("BASELINE,%s,verdicts=%s,expected=%s,byte_mismatch=%s,leaks=%s" % (
        "PASS" if okb else "FAIL", base, EXPECTED_BASELINE, diff, lk))
    fails += 0 if okb else 1
    for mid, desc, fn, tgt, cat, keep in MUTS:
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
        except BaseException as ex:      # a combiner crash is not accepted as fail-closed behaviour
            print("%s,COMBINER-RAISED,%s,%r" % (mid, desc, ex)); fails += 1; continue
        ok = all(v.get(c) != BBM for c in tgt)
        if cat is not None:
            ok &= all(v.get(c) == cat for c in tgt)
        ok &= all(v.get(c) == EXPECTED_BASELINE[c] for c in keep)
        lk = leaks(J(d, "out"), std)
        ok &= not lk
        print("%s,%s,%s,%s,leaks=%s" % (mid, "PASS" if ok else "FAIL", desc, {c: v.get(c) for c in ("C1", "C2")}, lk))
        fails += 0 if ok else 1
    print("SUMMARY,%d mutations + baseline,%d failures" % (len(MUTS), fails))
    return fails


if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1], sys.argv[2]) else 0)
