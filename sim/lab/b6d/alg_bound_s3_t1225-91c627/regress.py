#!/usr/bin/env python3
"""Fail-closed regression control for combine.py (task t1225-91c627; PREREG s7). Standard library only.

Usage (repository root):  python3 -I sim/lab/b6d/alg_bound_s3_t1225-91c627/regress.py RAWDIR BOUNDS_CSV WORKDIR
Copies RAWDIR into WORKDIR/<mutation>/ (WORKDIR must be in the scratch area), applies one corruption per copy,
runs the combiner and requires every affected cell to be NOT-CERTIFIED or NOT-RUN. The uncorrupted baseline must
reproduce the verdicts recorded in BOUNDS_CSV. S1 mutations are applied only if S1 was computed (not NOT-RUN).
Exit 1 on any failure.
"""
import contextlib
import csv
import importlib.util
import io
import os
import shutil
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("combine_s3", os.path.join(HERE, "combine.py"))
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)


NR, NC = "NOT-RUN (operational)", "NOT-CERTIFIED"
SCR = None
OKV = (NC, NR)


def drop(pred):
    return lambda lines: [l for l in lines if not pred(l)]


def edit(pred, a, b):
    return lambda lines: [l.replace(a, b, 1) if pred(l) else l for l in lines]


def dup(pred, a, b):
    return lambda lines: lines + [l.replace(a, b) for l in lines if pred(l)]


def ck_field(i, new):
    def tr(lines):
        out = []
        for l in lines:
            if l.startswith("CK,"):
                f = l.rstrip("\n").split(","); f[i] = new(f[i]); l = ",".join(f) + "\n"
            out.append(l)
        return out
    return tr


def last_digit(s):
    return s[:-5] + str((int(s[-5]) + 1) % 10) + s[-4:]      # mantissa last digit of a %.15e string


MUT3 = [
    ("qdiag Q_tot last mantissa digit altered", "qdiag_h32_two37.txt", ck_field(16, last_digit)),
    ("qdiag CK line duplicated", "qdiag_h32_two35.txt", dup(lambda l: l.startswith("CK,"), "CK,", "CK,")),
    ("qdiag CK line deleted", "qdiag_h32_two36.txt", drop(lambda l: l.startswith("CK,"))),
    ("qdiag cap field not 1", "qdiag_h32_two36.txt", ck_field(1, lambda s: "2")),
    ("qdiag R field altered", "qdiag_h32_two35.txt", ck_field(12, lambda s: "36.0000")),
    ("qdiag file deleted", "qdiag_h32_two37.txt", lambda lines: None),
    ("tool REPRO E_tot altered", "h32_two35.txt", edit(lambda l: l.startswith("REPRO"), "E_tot=4.", "E_tot=5.")),
    ("delete MMS_DWR J=F_raw records", "h32_two36.txt", drop(lambda l: l.startswith("MMS_DWR") and ",J=F_raw," in l)),
    ("unexpected record", "h32_two36.txt", lambda lines: lines + ["BOGUS,x=1\n"]),
    ("duplicate DWR E_tot with smaller rho", "h32_two37.txt", dup(lambda l: l.startswith("DWR,E_tot,"), "rho=", "rho=0")),
    ("MMS_DWR F_raw case 1 pass=0", "h32_two36.txt", edit(lambda l: l.startswith("MMS_DWR,case=1,J=F_raw,"), "pass=1", "pass=0")),
    ("GRADCHECK passFraw=0", "GC_h32_two36.txt", edit(lambda l: l.startswith("GRADCHECK,amp=1e-06"), "passFraw=1", "passFraw=0")),
    ("GRADCHECK amp=1e-06 record deleted", "GC_h32_two36.txt", drop(lambda l: l.startswith("GRADCHECK,amp=1e-06"))),
    ("GRADCHECK file deleted", "GC_h32_two36.txt", lambda lines: None),
    ("WALL deleted (crash)", "h32_two35.txt", drop(lambda l: l.startswith("WALL"))),
    ("Z-matrix premise fails", "h32_two37.txt", edit(lambda l: l.startswith("PREMISE"), "offdiag_positive=0", "offdiag_positive=1")),
    ("barrier slack negative", "h32_two36.txt", edit(lambda l: l.startswith("BARRIER_E"), "slack_min=", "slack_min=-")),
    # ---- revision 1 (review F1): invalid numbers, duplicate keys, negative radii, inconsistent endpoints
    ("F1 DWR F_ext rho negated", "h32_two36.txt", edit(lambda l: l.startswith("DWR,F_ext,"), "rho=", "rho=-")),
    ("F1 duplicate key offdiag_positive=1,offdiag_positive=0", "h32_two35.txt",
     edit(lambda l: l.startswith("PREMISE"), "offdiag_positive=0", "offdiag_positive=1,offdiag_positive=0")),
    ("F1 DWR E_tot rho=nan", "h32_two37.txt", edit(lambda l: l.startswith("DWR,E_tot,"), "rho=5", "rho=nan,x5=5")),
    ("F1 DWR E_tot eta=inf", "h32_two35.txt", edit(lambda l: l.startswith("DWR,E_tot,"), "eta=", "eta=inf,y=")),
    ("F1 DWR E_tot rho understated (below e_eta+rem_s+qbar)", "h32_two36.txt", edit(lambda l: l.startswith("DWR,E_tot,"), "rho=5.", "rho=1.")),
    ("F1 normA_inv LB>UB", "h32_two37.txt", edit(lambda l: l.startswith("BARRIER_NORM"), "normA_inv_LB=2.", "normA_inv_LB=9.")),
    ("F1 sigma min>max with in_0_1=1", "h32_two35.txt", edit(lambda l: l.startswith("SIGMA_RANGE"), "min=3.", "min=9.9")),
    ("F1 sigma max>1 with in_0_1=1", "h32_two36.txt", edit(lambda l: l.startswith("SIGMA_RANGE"), "max=9.", "max=1.9")),
    ("F1 EVAL E_tot inconsistent with REPRO", "h32_two37.txt", edit(lambda l: l.startswith("EVAL"), "E_tot=4.", "E_tot=3.")),
    ("F1 flag value 2", "h32_two35.txt", edit(lambda l: l.startswith("BARRIER_E"), "ok=1", "ok=2")),
    ("F1 MMS_DWR absdev negative", "h32_two36.txt", edit(lambda l: l.startswith("MMS_DWR,case=2,J=E_tot,"), "absdev=", "absdev=-")),
    ("F1 qdiag CK numeric field nan", "qdiag_h32_two36.txt", ck_field(20, lambda s: "nan")),
    ("F1 CRLF line endings", "h32_two37.txt", lambda lines: [l.replace("\n", "\r\n") for l in lines]),
    # ---- revision 1 (review F2): process status records
    ("F2 h32_two35 exit=142 with complete output", "stamps_s3.txt", edit(lambda l: l.startswith("h32_two35 "), "exit=0", "exit=142"), {NR}),
    ("F2 qdiag_h32_two36 exit=1", "stamps_s3.txt", edit(lambda l: l.startswith("qdiag_h32_two36 "), "exit=0", "exit=1"), {NR}),
    ("F2 status record h32_two36 missing", "stamps_s3.txt", drop(lambda l: l.startswith("h32_two36 ")), {NC}),
    ("F2 status record h32_two37 duplicated", "stamps_s3.txt", dup(lambda l: l.startswith("h32_two37 "), "exit=0", "exit=0"), {NC}),
    ("F2 status file deleted", "stamps_s3.txt", lambda lines: None, {NC}),
    ("F2 job started before PREREG seal", "stamps_s3.txt", edit(lambda l: l.startswith("GC_h32_two36 "), "start=2026-12-25T09:34:04Z", "start=2026-12-25T09:30:00Z"), {NC}),
    ("F2 exit=0 but output empty", "h32_two36.txt", lambda lines: [], {NC}),
    ("F2 unrecognised status line", "stamps_s3.txt", lambda lines: lines + ["h32_two35 exit=0 maybe\n"], {NC}),
    ("F2 S3 end line missing", "stamps_s3.txt", drop(lambda l: l.startswith("S3 end")), {NC}),
    # ---- revision 2 (review r2 F1): understated absolute sums (evaluation-rounding magnitudes)
    ("R2-F1 EVAL E_abs=0 (reviewer counterexample)", "h32_two35.txt",
     edit(lambda l: l.startswith("EVAL"), "E_abs=4.92535592370273108e+01", "E_abs=0.00000000000000000e+00"), {NC}),
    ("R2-F1 EVAL E_abs understated 2% below |E_tot|", "h32_two36.txt", edit(lambda l: l.startswith("EVAL"), "E_abs=4.9", "E_abs=4.8"), {NC}),
    ("R2-F1 EVAL F_abs understated below |F_raw|", "h32_two37.txt", edit(lambda l: l.startswith("EVAL"), "F_abs=3.", "F_abs=1."), {NC}),
    # ---- revision 2 (review r2 F2): control flags contradicting their printed operands
    ("R2-F2 MMS_DWR absdev=1.137e+03 with pass=1 (reviewer counterexample)", "h32_two35.txt",
     edit(lambda l: l.startswith("MMS_DWR,case=0,J=E_tot,"), "absdev=1.137e-13", "absdev=1.137e+03"), {NC}),
    ("R2-F2 MMS_DWR rho shrunk below absdev with pass=1", "h32_two36.txt",
     edit(lambda l: l.startswith("MMS_DWR,case=0,J=F_ext,"), "rho=5.661e-07", "rho=5.661e-17"), {NC}),
    ("R2-F2 MMS_DWR sign-flip discriminating flag 1->0 (hides the test)", "h32_two37.txt",
     edit(lambda l: l.startswith("MMS_DWR,case=0,J=E_tot,"), "NEG_sign_flip_discriminating=1", "NEG_sign_flip_discriminating=0"), {NC}),
    ("R2-F2 MMS pass=1 with dE above bound_E", "h32_two35.txt", edit(lambda l: l.startswith("MMS,case=0,"), "dE=7.316e-07", "dE=7.316e-03"), {NC}),
    ("R2-F2 MMS viol=0 with max_e_over_v=2.0000", "h32_two36.txt", edit(lambda l: l.startswith("MMS,case=1,"), "max_e_over_v=0.0000", "max_e_over_v=2.0000"), {NC}),
    ("R2-F2 MMS_DWR pass=1 with MMS barrier_ok=0", "h32_two37.txt", edit(lambda l: l.startswith("MMS,case=2,"), "barrier_ok=1", "barrier_ok=0"), {NC}),
    ("R2-F2 GRADCHECK devE inflated with passE=1", "GC_h32_two36.txt", edit(lambda l: l.startswith("GRADCHECK,amp=1e-04"), "devE=1.687e-13", "devE=1.687e-03"), {NC}),
    ("R2-F2 GRADCHECK allowE shrunk below devE with passE=1", "GC_h32_two36.txt", edit(lambda l: l.startswith("GRADCHECK,amp=1e-04"), "allowE=1.097e-09", "allowE=1.097e-19"), {NC}),
    ("R2-F2 GRADCHECK |q| above qbar with q_le_qbar=1", "GC_h32_two36.txt", edit(lambda l: l.startswith("GRADCHECK,amp=1e-04"), "|q|=3.224e-05", "|q|=3.224e-03"), {NC}),
    ("R2-F2 GRADCHECK relE inconsistent with dE,gEd", "GC_h32_two36.txt", edit(lambda l: l.startswith("GRADCHECK,amp=1e-06"), "relE=1.291e-06", "relE=1.291e-16"), {NC}),
    ("R2-F2 GRADCHECK devFraw inconsistent with dFraw,gFd_plus_q", "GC_h32_two36.txt", edit(lambda l: l.startswith("GRADCHECK,amp=1e-06"), "devFraw=4.033e-17", "devFraw=4.033e-07"), {NC}),
    ("R2-F2 GRADCHECK NEG_lin_only_rejected flag 1->0", "GC_h32_two36.txt", edit(lambda l: l.startswith("GRADCHECK,amp=1e-04"), "NEG_lin_only_rejected=1", "NEG_lin_only_rejected=0"), {NC}),
    # ---- revision 2 (review r2 F3): malformed calendar values -> evidence error, never a crash
    ("R2-F3 S3 timestamp 09:34:99Z (reviewer counterexample)", "stamps_s3.txt",
     edit(lambda l: l.startswith("S3 start"), "09:34:04Z", "09:34:99Z"), {NC}),
    ("R2-F3 job timestamp month 13", "stamps_s3.txt", edit(lambda l: l.startswith("h32_two36 "), "end=2026-12-25", "end=2026-13-25"), {NC}),
]
MUT3R3 = [   # revision 3 (third review F1, F2); appended after MUT1S so that m00-m65 keep their revision-2 numbering
    # ---- revision 3 (third review F1): node counts must equal Nr*Nz and the preregistered grid
    ("R3-F1 EVAL N and PREMISE n both 100200->10020 (reviewer counterexample)", "h32_two35.txt",
     lambda lines: [l.replace("100200", "10020") for l in lines], {NC}),
    ("R3-F1 EVAL N alone 100200->100000", "h32_two36.txt", edit(lambda l: l.startswith("EVAL"), "N=100200", "N=100000"), {NC}),
    ("R3-F1 PREMISE n alone 100200->100000", "h32_two37.txt", edit(lambda l: l.startswith("PREMISE"), "n=100200", "n=100000"), {NC}),
    ("R3-F1 self-consistent but non-preregistered grid Nr=100 (REPRO,EVAL Nr; N=n=50100)", "h32_two35.txt",
     lambda lines: [l.replace("Nr=200", "Nr=100").replace("N=100200", "N=50100").replace("n=100200", "n=50100") for l in lines], {NC}),
    ("R3-F1 GRADCHECK file EVAL N altered", "GC_h32_two36.txt", edit(lambda l: l.startswith("EVAL"), "N=100200", "N=10020"), {NC}),
    # ---- revision 3 (third review F2): mandatory keys and barrier negative-control predicates
    ("R3-F2 MMS case 0 dE deleted (reviewer counterexample)", "h32_two35.txt",
     edit(lambda l: l.startswith("MMS,case=0,"), ",dE=7.316e-07", ""), {NC}),
    ("R3-F2 MMS_DWR errJ deleted", "h32_two36.txt", edit(lambda l: l.startswith("MMS_DWR,case=1,J=E_tot,"), ",errJ=", ",errJ_x="), {NC}),
    ("R3-F2 DWR F_ext e_eta deleted", "h32_two37.txt", edit(lambda l: l.startswith("DWR,F_ext,"), ",e_eta=2.", ",x=2."), {NC}),
    ("R3-F2 GRADCHECK allowF deleted", "GC_h32_two36.txt", edit(lambda l: l.startswith("GRADCHECK,amp=1e-04"), ",allowF=2.651e-15", ""), {NC}),
    ("R3-F2 extra key appended to BARRIER_E", "h32_two35.txt", edit(lambda l: l.startswith("BARRIER_E"), "\n", ",extra=1\n"), {NC}),
    ("R3-F2 NEG_c min_slack sign flipped with rejected=1 (reviewer counterexample)", "h32_two35.txt",
     edit(lambda l: l.startswith("NEG_c_half_barrier"), "min_slack=-1.533e-11", "min_slack=1.533e-11"), {NC}),
    ("R3-F2 NEG_a min_slack and v_min positive with rejected=1", "h32_two36.txt",
     lambda lines: [l.replace("min_slack=-", "min_slack=").replace("v_min=-", "v_min=") if l.startswith("NEG_a") else l for l in lines], {NC}),
    ("R3-F2 NEG_b K doubled (= lower_bound) with rejected=1", "h32_two37.txt",
     lambda lines: [l.replace(l.split(",")[1], "K=" + l.split(",")[2].split("=")[1]) if l.startswith("NEG_b") else l for l in lines], {NC}),
    ("R3-F2 NEG_b lower_bound differs from BARRIER_NORM normA_inv_LB", "h32_two35.txt",
     edit(lambda l: l.startswith("NEG_b"), "lower_bound=2.329213e+04", "lower_bound=2.329214e+04"), {NC}),
]
MUT1 = [
    ("S1 tool REPRO F_ext altered", "S1_R24.txt", edit(lambda l: l.startswith("REPRO"), "F_ext=-", "F_ext=+")),
    ("S1 delete MMS_DWR case 0 F_ext", "S1_R24.txt", drop(lambda l: l.startswith("MMS_DWR,case=0,J=F_ext,"))),
    ("S1 delete NEG_c", "S1_R23.txt", drop(lambda l: l.startswith("NEG_c_half_barrier"))),
    ("S1 duplicate DWR F_ext with smaller rho", "S1_R24.txt", dup(lambda l: l.startswith("DWR,F_ext,"), "rho=", "rho=0")),
    ("S1 unexpected record", "S1_R25.txt", lambda lines: lines + ["BOGUS,x=1\n"]),
    ("S1 WALL deleted (crash)", "S1_R25.txt", drop(lambda l: l.startswith("WALL"))),
    ("S1 Z-matrix premise fails", "S1_R23.txt", edit(lambda l: l.startswith("PREMISE"), "offdiag_positive=0", "offdiag_positive=1")),
    ("S1 barrier slack negative", "S1_R24.txt", edit(lambda l: l.startswith("BARRIER_E"), "slack_min=", "slack_min=-")),
    ("S1 sigma range flag 0", "S1_R25.txt", edit(lambda l: l.startswith("SIGMA_RANGE"), "in_0_1=1", "in_0_1=0")),
    ("S1 MMS case 1 pass=0", "S1_R23.txt", edit(lambda l: l.startswith("MMS,case=1,"), "pass=1", "pass=0")),
    ("S1 GRADCHECK q_le_qbar=0", "GC_S1_R24.txt", edit(lambda l: l.startswith("GRADCHECK,amp=1e-04"), "q_le_qbar=1", "q_le_qbar=0")),
    ("S1 GRADCHECK relF too large", "GC_S1_R24.txt", edit(lambda l: l.startswith("GRADCHECK,amp=1e-06"), "relF=", "relF=9")),
    ("S1 GRADCHECK amp=1e-04 record deleted", "GC_S1_R24.txt", drop(lambda l: l.startswith("GRADCHECK,amp=1e-04"))),
    ("S1 GRADCHECK file deleted", "GC_S1_R24.txt", lambda lines: None),
    ("S1 NEG_b not rejected", "S1_R24.txt", edit(lambda l: l.startswith("NEG_b_understated_norm"), "rejected=1", "rejected=0")),
]


_s1ok = edit(lambda l: l.startswith("S1_R"), "exit=142", "exit=0")
MUT1S = [   # revision 1 (F2): S1 status records (meaningful even though S1 is NOT-RUN in the baseline)
    ("F2 S1 exits rewritten to 0 while outputs are empty (contradiction)", "stamps_s1.txt", _s1ok, {NC}),
    ("F2 S1 exits 0 but runtime gate failed", "stamps_s1.txt",
     lambda lines: [l.replace("T_end=2026-12-25T10:29:30Z", "T_end=2026-12-25T09:57:40Z").replace("remaining_min=51.83", "remaining_min=20.00")
                    .replace("-> S1 START", "-> S1 NOT-RUN") for l in _s1ok(lines)], {NR}, "runtime gate failed"),
    ("F2 S1 exits 0 but gate record missing", "stamps_s1.txt", lambda lines: [l for l in _s1ok(lines) if not l.startswith("GATE")], {NR}),
    ("F2 S1 status file deleted", "stamps_s1.txt", lambda lines: None, {NC}),
    # ---- revision 2 (review r2 F3): the gate is recomputed from the parsed stamps. With the committed alarms the
    # verdict stays NOT-RUN (PREREG s6); the contradiction must appear as an explicit diagnostic in the reason.
    ("R2-F3 S1 T_end moved to 09:38:00Z, printed remaining_min/START kept (reviewer counterexample)", "stamps_s1.txt",
     edit(lambda l: l.startswith("GATE"), "T_end=2026-12-25T10:29:30Z", "T_end=2026-12-25T09:38:00Z"), {NR}, "gate remaining_min=51.83 contradicts"),
    ("R2-F3 same T_end change with exits rewritten to 0", "stamps_s1.txt",
     lambda lines: [l.replace("T_end=2026-12-25T10:29:30Z", "T_end=2026-12-25T09:38:00Z") for l in _s1ok(lines)], set(OKV), "gate remaining_min=51.83 contradicts"),
    ("R2-F3 gate t_now before S3 end", "stamps_s1.txt",
     edit(lambda l: l.startswith("GATE"), "t_now=2026-12-25T09:37:40Z T_end=2026-12-25T10:29:30Z", "t_now=2026-12-25T09:35:00Z T_end=2026-12-25T10:26:50Z"), {NR}, "gate evaluated before S3 ended"),
    ("R2-F3 gate required=30 (not the preregistered 35)", "stamps_s1.txt", edit(lambda l: l.startswith("GATE"), "required=35", "required=30"), {NR}, "differs from the preregistered 35"),
    ("R2-F3 S1 gate t_now invalid calendar value", "stamps_s1.txt", edit(lambda l: l.startswith("GATE"), "t_now=2026-12-25T09:37:40Z", "t_now=2026-12-25T09:37:61Z"), {NR}, "invalid UTC timestamp"),
    ("R2-F3 S1 job end invalid calendar value", "stamps_s1.txt", edit(lambda l: l.startswith("GC_S1_R24 "), "end=2026-12-25T09:38:17Z", "end=2026-12-32T09:38:17Z"), {NR}, "invalid UTC timestamp"),
]


def run(d):
    with contextlib.redirect_stdout(io.StringIO()):
        return C.main(d, os.path.join(d, "out"))


def repro_checks(path, tag):
    """F3: one explicit 8-column schema; every match flag equals literal string equality"""
    rows = list(csv.reader(open(path, newline="")))
    bad = []
    if rows[0] != C.REPRO_HDR: bad.append("header %r" % rows[0])
    for i, r in enumerate(rows[1:], 2):
        if len(r) != len(C.REPRO_HDR): bad.append("line %d has %d fields" % (i, len(r))); continue
        if r[7] != str(int(r[5] == r[6])): bad.append("line %d flag %s vs literal %d" % (i, r[7], r[5] == r[6]))
    print("%s,repro.csv schema (%d rows x %d fields) and literal-equality flags,%s,%s" % (
        tag, len(rows) - 1, len(C.REPRO_HDR), "; ".join(bad) if bad else "consistent", "FAIL" if bad else "PASS"))
    return rows, len(bad)


def validator_smoke():
    """S1-side validator on REAL stage-1 (algb.cpp) outputs: valid as committed, invalid after corruption"""
    d1 = "data/lab/b6d/alg_bound-t1224-4a0c60"
    fails = 0
    for fn in ("raw_P1_R23.txt", "raw_P1_R24.txt", "raw_P1_R25.txt", "raw_GRADCHECK_R24.txt"):
        p = os.path.join(d1, fn)
        b = C.validate_cert(p)
        fails += bool(b)
        print("v-%s,validator on committed stage-1 file,%s,%s" % (fn, "; ".join(b) or "valid", "FAIL" if b else "PASS"))
    lines = open(os.path.join(d1, "raw_P1_R24.txt")).readlines()
    for name, tr in (("negated DWR F_ext rho", edit(lambda l: l.startswith("DWR,F_ext,"), "rho=", "rho=-")),
                     ("duplicate key offdiag_positive", edit(lambda l: l.startswith("PREMISE"), "offdiag_positive=0", "offdiag_positive=1,offdiag_positive=0")),
                     ("rho=nan", edit(lambda l: l.startswith("DWR,E_tot,"), "rho=", "rho=nan,z=")),
                     ("normA_inv LB>UB", edit(lambda l: l.startswith("BARRIER_NORM"), "normA_inv_LB=", "normA_inv_LB=9"))):
        new = tr(lines)
        q = os.path.join(SCR, "smoke.txt")
        open(q, "w").writelines(new)
        b = C.validate_cert(q)
        ok = bool(b) and new != lines
        fails += not ok
        print("v-P1_R24,%s,%s,%s" % (name, "; ".join(b) or "accepted", "PASS (rejected)" if ok else "FAIL"))
    # revision 2 (review r2 F2): operand-consistency checks on the stage-1 (algb.cpp) record formats, which S1 uses
    gl = open(os.path.join(d1, "raw_GRADCHECK_R24.txt")).readlines()
    for fn, src, name, tr in (
            ("P1_R24", lines, "MMS_DWR absdev=2.071e-04 with pass=1",
             edit(lambda l: l.startswith("MMS_DWR,case=1,J=E_tot,"), "absdev=2.071e-14", "absdev=2.071e-04")),
            ("P1_R24", lines, "MMS_DWR rho shrunk below absdev with pass=1",
             edit(lambda l: l.startswith("MMS_DWR,case=1,J=E_tot,"), "rho=1.628e-08", "rho=1.628e-18")),
            ("P1_R24", lines, "MMS pass=1 with viol=3",
             edit(lambda l: l.startswith("MMS,case=1,"), "viol=0", "viol=3")),
            ("P1_R24", lines, "MMS pass=1 with dF above bound_F",
             edit(lambda l: l.startswith("MMS,case=1,"), "dF=6.274e-11", "dF=6.274e-01")),
            ("GRADCHECK_R24", gl, "GRADCHECK relF deflated (inconsistent with dF,gFd_plus_q)",
             edit(lambda l: l.startswith("GRADCHECK,amp=1e-04"), "relF=3.262e-13", "relF=3.262e-23")),
            ("GRADCHECK_R24", gl, "GRADCHECK relE deflated (inconsistent with dE,gEd)",
             edit(lambda l: l.startswith("GRADCHECK,amp=1e-06"), "relE=6.628e-07", "relE=6.628e-17")),
            ("GRADCHECK_R24", gl, "GRADCHECK q_le_qbar=1 with |q| above qbar(amp)",
             edit(lambda l: l.startswith("GRADCHECK,amp=1e-04"), "|q|=2.869e-05", "|q|=2.869e-02")),
            # revision 3 (third review F1, F2) on the stage-1 (algb.cpp) format used by S1
            ("P1_R24", lines, "R3 PREMISE n=16409 (not Nr*Nz=164096)",
             edit(lambda l: l.startswith("PREMISE"), "n=164096", "n=16409")),
            ("P1_R24", lines, "R3 MMS case 1 dF deleted",
             edit(lambda l: l.startswith("MMS,case=1,"), ",dF=6.274e-11", "")),
            ("P1_R24", lines, "R3 DWR E_tot rem_s deleted",
             edit(lambda l: l.startswith("DWR,E_tot,"), ",rem_s=", ",remS=")),
            ("P1_R24", lines, "R3 NEG_c min_slack positive with rejected=1",
             edit(lambda l: l.startswith("NEG_c_half_barrier"), "min_slack=-", "min_slack=")),
            ("P1_R24", lines, "R3 NEG_a min_slack and v_min positive with rejected=1",
             lambda ls: [l.replace("=-", "=") if l.startswith("NEG_a") else l for l in ls]),
            ("P1_R24", lines, "R3 NEG_b K = lower_bound with rejected=1",
             edit(lambda l: l.startswith("NEG_b"), "K=1.920696e+04", "K=3.841392e+04")),
            ("GRADCHECK_R24", gl, "R3 GRADCHECK relF deleted",
             edit(lambda l: l.startswith("GRADCHECK,amp=1e-06"), ",relF=", ",relf="))):
        new = tr(src)
        q = os.path.join(SCR, "smoke.txt")
        open(q, "w").writelines(new)
        b = C.validate_cert(q)
        ok = bool(b) and new != src
        fails += not ok
        print("v-%s,R2 %s,%s,%s" % (fn, name, "; ".join(b) or "accepted", "PASS (rejected)" if ok else "FAIL"))
    # revision 3 (F1): preregistered-grid check in the S1 configuration ('algb' format, G_h16 = 400 x 1001)
    b = C.validate_cert("data/lab/b6d/alg_bound_s3-t1225-91c627/raw/GC_S1_R24.txt", "algb", C.DIMS_S1)
    fails += bool(b)
    print("v-GC_S1_R24,R3 genuine G_h16 GRADCHECK file under S1 schema and grid,%s,%s" % ("; ".join(b) or "valid", "FAIL" if b else "PASS"))
    b = C.validate_cert(os.path.join(d1, "raw_P1_R24.txt"), "algb", C.DIMS_S1)
    fails += not b
    print("v-P1_R24,R3 genuine G_ref file presented as S1 (wrong grid 256x641),%s,%s" % ("; ".join(b) or "accepted", "PASS (rejected)" if b else "FAIL"))
    return fails


def main(rawdir, bounds, workdir):
    global SCR
    SCR = workdir
    os.makedirs(workdir, exist_ok=True)
    exp = {r["cell"]: r["verdict"] for r in csv.DictReader(open(bounds, newline="")) if r["cell"] in ("S3", "S1")}
    failures = 0
    base = os.path.join(workdir, "baseline")
    shutil.rmtree(base, ignore_errors=True)
    shutil.copytree(rawdir, base)
    v0 = run(base)
    ok = all(v0.get(k) == e for k, e in exp.items()) and set(exp) == {"S3", "S1"}
    failures += not ok
    print("baseline,%s,%s" % (";".join("%s=%s" % (k, v0.get(k)) for k in sorted(exp)), "PASS" if ok else "FAIL"))
    _, nb = repro_checks(os.path.join(base, "out", "repro.csv"), "baseline")
    failures += nb
    failures += validator_smoke()
    # S1 mutations only when S1 was actually computed (an unfinished run leaves empty files and is NOT-RUN)
    have_s1 = exp.get("S1") not in (None, NR)
    norm = lambda t, c: (t[0], t[1], t[2], c, (t[3] if len(t) > 3 else set(OKV), t[4] if len(t) > 4 else None))
    muts = [norm(t, "S3") for t in MUT3] + [norm(t, "S1") for t in MUT1S] + [norm(t, "S3") for t in MUT3R3] + \
        ([norm(t, "S1") for t in MUT1] if have_s1 else [])
    for i, (name, fn, tr, cell, want) in enumerate(muts):
        d = os.path.join(workdir, "m%02d" % i)
        shutil.rmtree(d, ignore_errors=True)
        shutil.copytree(rawdir, d)
        path = os.path.join(d, fn)
        lines = open(path).readlines()
        new = tr(lines)
        if new is None:
            os.remove(path)
        else:
            if new == lines:
                print("m%02d,%s,mutation did not change the file,FAIL" % (i, name)); failures += 1; continue
            open(path, "w", newline="").writelines(new)
        try:
            v = run(d)
        except Exception as ex:
            print("m%02d,%s,combiner raised %r,FAIL" % (i, name, ex)); failures += 1; continue
        want, need = want
        ok = v.get(cell) in want
        extra = ""
        if need is not None:                         # revision 2: required diagnostic in the cell's reason column
            rs = [r["reason"] for r in csv.DictReader(open(os.path.join(d, "out", "bounds.csv"), newline="")) if r["cell"] == cell]
            hit = len(rs) == 1 and need in rs[0]
            ok = ok and hit
            extra = " (diagnostic '%s' present=%d)" % (need, int(hit))
        if name == "tool REPRO E_tot altered":       # F3: the altered tool-REPRO field must appear as a mismatch row
            rows, nb = repro_checks(os.path.join(d, "out", "repro.csv"), "m%02d" % i)
            hit = [r for r in rows[1:] if r[3] == "h32_two35" and r[4] == "E_tot" and r[7] == "0"]
            ok = ok and len(hit) == 1 and nb == 0
            extra = " (E_tot mismatch row present=%d)" % len(hit)
        failures += not ok
        print("m%02d,%s,%s=%s%s,%s" % (i, name, cell, v.get(cell), extra, "PASS (rejected as %s)" % "/".join(sorted(want)) if ok else "FAIL"))
    if not have_s1:
        print("S1 evidence mutations skipped: S1 is NOT-RUN (operational) in the baseline; there is no certified S1 evidence to corrupt (status-record mutations above still apply)")
    print("SUMMARY,%d mutations + baseline + repro-schema + validator smoke,%d failures" % (len(muts), failures))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2], sys.argv[3]))
