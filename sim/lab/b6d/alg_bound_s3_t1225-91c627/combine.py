#!/usr/bin/env python3
"""Combiner for the B6d algebraic-error certificate, stage 3 (task t1225-91c627). Standard library only.

Usage (repository root):  python3 -I sim/lab/b6d/alg_bound_s3_t1225-91c627/combine.py RAWDIR OUTDIR
Implements PREREG sections 3-5 (research/track-b/B6d-two-body-solver-control/alg-bound-s3-t1225-91c627/PREREG.md).

S3: imports the UNMODIFIED stage-2 combiner sim/lab/b6d/alg_bound_s2_t1225-03ddfb/run_algb2.py as a module; the only
    change is the module constant FIELDS without Q_tot (PREREG s3 rule 2), plus the qdiag Q_tot comparison
    (PREREG s3 rule 1). Raw files: h32_two{35,36,37}.txt, GC_h32_two36.txt, qdiag_h32_two{35,36,37}.txt.
S1: stage-1 logic (sim/lab/b6d/alg_bound_t1224-4a0c60/run_algb.py) with the PREREG s4 gates, evaluated in exact
    rational arithmetic with outward rounding. Raw files: S1_R{23,24,25}.txt, GC_S1_R24.txt. Absent -> NOT-RUN.
Writes repro.csv, premise_checks.csv, controls.csv, bounds.csv (LF endings) into OUTDIR. Returns {cell: verdict}.
Revision 1 (review F1-F3): strict raw-record validation (validate_cert/validate_qdiag) and per-process exit-status
enforcement from raw/stamps_<cell>.txt (stamps) run in this wrapper before the unchanged earlier logic; repro.csv has
one 8-column schema (REPRO_HDR) whose match flags are re-checked against literal string equality.
Revision 2 (second review r2-F1..F3): abs_sum_checks (E_abs/F_abs triangle inequality), control_consistency (MMS,
MMS_DWR, GRADCHECK flags re-derived from their printed operands by interval arithmetic), safe UTC parsing and gate
recomputation in stamps, and a per-cell fail-closed guard in main. No certificate formula, threshold or verdict rule
changed; the new rules only add routes to NOT-CERTIFIED (or diagnostics).
Revision 3 (third review r3-F1, r3-F2): validate_cert gains a per-format record key schema (SCHEMA), node-count checks
against Nr*Nz and the preregistered grids (_dims_checks) and exact re-derivation of the NEG_a/NEG_b/NEG_c barrier
negative-control flags (_neg_checks). Again no certificate formula, threshold or verdict rule changed.
"""
import csv
import importlib.util
import io
import contextlib
import math
import os
import random
import sys
import tempfile
from fractions import Fraction as Fr

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
S2 = os.path.join(HERE, "..", "alg_bound_s2_t1225-03ddfb", "run_algb2.py")

NOTRUN = "NOT-RUN (operational)"


def load_s2():
    spec = importlib.util.spec_from_file_location("run_algb2_s3", S2)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    m.FIELDS = [f for f in m.FIELDS if f != "Q_tot"]          # PREREG s3 rule 2 (Q_tot moved to the qdiag source)
    return m


def read_csv(path):
    with open(path, newline="") as fh:
        return list(csv.reader(fh))


# ------------------------------------------------------------------- strict raw-record validation (revision 1, F1)
# Applied by this wrapper BEFORE the unchanged stage-2/stage-1 logic sees a file. Any problem -> the cell is
# NOT-CERTIFIED (it is an evidence defect, not an unfinished run). The rules only reject malformed or self-
# contradictory records; they add no new acceptance threshold to any certificate quantity.
POSITIONAL = {"DWR": {"E_tot", "F_ext", "F_raw"}, "ADJOINT": {"E_tot", "F_ext", "F_raw"}}
STRING_KEYS = {"J": {"E_tot", "F_ext", "F_raw"}}
FLAG_KEYS = {"ok", "pass", "rejected", "in_0_1", "conv", "barrier_ok", "q_le_qbar", "passE", "passF", "passFraw",
             "NEG_sign_flip_discriminating", "NEG_sign_flip_rejected", "NEG_drop_qbar_rejected", "NEG_lin_only_rejected"}
INT_KEYS = {"n", "N", "Nr", "Nz", "unset_rows", "offdiag_positive", "diag_nonpositive", "sweeps", "case", "viol"}
NONNEG_KEYS = INT_KEYS | {"rho", "e_eta", "rem_s", "qbar", "s_max", "crude_bound", "absdiff", "allow", "boundary_res_max",
                          "rbar_max", "round_max", "res_max", "res_max_solver", "res_max_tool", "max_update", "absdev",
                          "errJ", "max_e_over_v", "bound_E", "bound_F", "relE", "relF", "relFraw", "lin_only_relF", "|q|",
                          "qbar(amp)", "devE", "allowE", "devF", "allowF", "devFraw", "allowFraw", "normA_inv_UB",
                          "normA_inv_LB", "maxnorm_err_bound", "E_abs", "F_abs", "amp", "v_max", "w_max", "K",
                          "lower_bound", "min_Aw"}


def _hu(s):
    s = s.strip().lstrip("+-").lower()
    mant, ex = s.split("e") if "e" in s else (s, "0")
    nd = len(mant.split(".")[1]) if "." in mant else 0
    if "e" in s and Fr(mant) == 0:
        return Fr(0)          # printf %e prints an exact zero as 0.000e+00; any nonzero value keeps its own exponent
    return Fr(1, 2) * Fr(10) ** (int(ex) - nd)


def _num(s):
    """finite decimal string -> Fraction, else None"""
    try:
        x = float(s)
    except ValueError:
        return None
    if not math.isfinite(x) or s.strip().lower() in ("inf", "nan") or "_" in s:
        return None
    try:
        return Fr(s.strip())
    except (ValueError, ZeroDivisionError):
        return None


# Revision 3 (third review F2): exact key schema of every record, transcribed from the tool printf statements
# (algb.cpp:268,284,291,302,319,325,334,339-342,355,364,393,429-431; algb2.cpp:281,313,334,371-374,462 and the REPRO /
# GRADCHECK / DWR / MMS printfs at the corresponding places). A record whose key set differs from its schema (missing
# operand, extra or renamed key) is an evidence defect -> NOT-CERTIFIED. Verified to accept every genuine tool file.
_GC1 = ["amp", "dE", "gEd", "relE", "dF", "gFd_plus_q", "relF", "|q|", "qbar(amp)", "q_le_qbar"]
_GC2 = ["dFraw", "relFraw", "lin_only_relF", "devE", "allowE", "passE", "devF", "allowF", "passF", "devFraw",
        "allowFraw", "passFraw", "NEG_lin_only_rejected"]
_REPRO1 = ["Nr", "Nz", "n", "max_update", "conv", "E_tot", "F_ext", "F_raw", "res_max"]
SCHEMA_COMMON = {
    "SIGMA_RANGE": ["min", "max", "in_0_1"],
    "PREMISE": ["n", "unset_rows", "offdiag_positive", "diag_nonpositive", "min_rowsum", "min_rowsum_interior"],
    "ASSEMBLY": ["res_max_solver", "res_max_tool", "absdiff", "allow", "boundary_res_max", "rbar_max", "round_max"],
    "BARRIER_E": ["ok", "sweeps", "slack_min", "v_min", "v_max"],
    "BARRIER_NORM": ["ok", "sweeps", "min_Aw", "w_max", "normA_inv_UB", "normA_inv_LB", "maxnorm_err_bound"],
    "NEG_a_shifted_barrier": ["rejected", "min_slack", "v_min"],
    "NEG_b_understated_norm": ["K", "lower_bound", "rejected"],
    "NEG_c_half_barrier": ["rejected", "min_slack"],
    "ADJOINT": ["sweeps"],
    "DWR": ["eta", "rho", "e_eta", "rem_s", "qbar", "s_max", "crude_bound"],
    "MMS": ["case", "barrier_ok", "viol", "max_e_over_v", "dE", "bound_E", "dF", "bound_F", "pass"],
    "MMS_DWR": ["case", "J", "dJ", "eta", "absdev", "rho", "errJ", "q", "qbar", "pass", "NEG_sign_flip_discriminating",
                "NEG_sign_flip_rejected", "NEG_drop_qbar_rejected", "dJ_observe"],
    "WALL": [],
}
SCHEMA = {
    "algb": dict(SCHEMA_COMMON, REPRO=_REPRO1, GRADCHECK=_GC1),
    "algb2": dict(SCHEMA_COMMON, REPRO=_REPRO1 + ["Q_tot", "Lr", "S1_omega", "S1_C_1d"], GRADCHECK=_GC1 + _GC2,
                  EVAL=["E_tot", "F_ext", "F_raw", "E_abs", "F_abs", "Nr", "N"]),
}
# preregistered grids (PREREG s3/s4; TASK: G_h32 for S3, G_h16 = 400 x 1001 nodes for S1)
DIMS_S3, DIMS_S1 = (200, 501), (400, 1001)


def _neg_checks(name, recs):
    """Revision 3 (third review F2): the barrier negative-control flags re-derived from their printed operands
    (identical predicates at algb2.cpp:371-374 and algb.cpp:339-342):
      NEG_a: rejected = (min_slack <= 0 || v_min <= 0);  NEG_c: rejected = (min_slack <= 0)
        -- exact: printf %e preserves the sign of a double and prints zero (either sign) as a zero mantissa;
      NEG_b: K = 0.5*normLB, rejected = (K < normLB), lower_bound printed from the same double as BARRIER_NORM
        normA_inv_LB with the same %.6e format -> the two strings must be identical; K is checked against
        0.5*lower_bound and the flag against K < lower_bound by the interval rules used for the other controls."""
    bad = []
    one = lambda k: recs[k][0] if len(recs.get(k, [])) == 1 else None
    a, b, c, bn = one("NEG_a_shifted_barrier"), one("NEG_b_understated_norm"), one("NEG_c_half_barrier"), one("BARRIER_NORM")
    try:
        if a and {"rejected", "min_slack", "v_min"} <= set(a):
            if a["rejected"] != str(int(Fr(a["min_slack"]) <= 0 or Fr(a["v_min"]) <= 0)):
                bad.append("%s NEG_a rejected=%s contradicts min_slack=%s v_min=%s" % (name, a["rejected"], a["min_slack"], a["v_min"]))
        if c and {"rejected", "min_slack"} <= set(c):
            if c["rejected"] != str(int(Fr(c["min_slack"]) <= 0)):
                bad.append("%s NEG_c rejected=%s contradicts min_slack=%s" % (name, c["rejected"], c["min_slack"]))
        if b and {"K", "lower_bound", "rejected"} <= set(b):
            K, LB = _iv(b["K"]), _iv(b["lower_bound"])
            if _disjoint(K, (LB[0] / 2, LB[1] / 2)):
                bad.append("%s NEG_b K=%s is not 0.5*lower_bound=%s" % (name, b["K"], b["lower_bound"]))
            # flag claims K < LB  <=>  not (LB <= K): _rel_flag(flag', LB, K, False) with flag' = not flag
            if _rel_flag("0" if b["rejected"] == "1" else "1", LB, K, False):
                bad.append("%s NEG_b rejected=%s contradicts K=%s vs lower_bound=%s" % (name, b["rejected"], b["K"], b["lower_bound"]))
            if bn and b["lower_bound"] != bn.get("normA_inv_LB"):
                bad.append("%s NEG_b lower_bound=%s differs from BARRIER_NORM normA_inv_LB=%s" % (name, b["lower_bound"], bn.get("normA_inv_LB")))
    except (ValueError, ZeroDivisionError, TypeError) as ex:
        bad.append("%s NEG operand check failed: %r" % (name, ex))
    return bad


def _dims_checks(name, recs, dims):
    """Revision 3 (third review F1): node counts. algb2.cpp:29,281-282 and algb.cpp: N = Nr*Nz (all nodes); EVAL.N
    enters the stage-2 rounding allowance (run_algb2.py:280-286) and PREMISE.n counts the assembled rows. Require
    REPRO (Nr,Nz) = the preregistered grid (if given), EVAL.Nr = REPRO.Nr, EVAL.N = PREMISE.n = Nr*Nz."""
    bad = []
    one = lambda k: recs[k][0] if len(recs.get(k, [])) == 1 else None
    rp, ev, pr = one("REPRO"), one("EVAL"), one("PREMISE")
    isint = lambda d, k: d is not None and d.get(k, "").isdigit()
    nr = nz = None
    if isint(rp, "Nr") and isint(rp, "Nz"):
        nr, nz = int(rp["Nr"]), int(rp["Nz"])
    if dims is not None:
        if (nr, nz) != tuple(dims) and rp is not None:
            bad.append("%s REPRO grid (Nr,Nz)=(%s,%s) differs from the preregistered %dx%d" % (name, nr, nz, dims[0], dims[1]))
        nr, nz = dims
    if nr is None:
        return bad
    if ev is not None:
        if isint(ev, "Nr") and int(ev["Nr"]) != nr: bad.append("%s EVAL Nr=%s != %d" % (name, ev["Nr"], nr))
        if isint(ev, "N") and int(ev["N"]) != nr * nz: bad.append("%s EVAL N=%s != Nr*Nz=%d" % (name, ev["N"], nr * nz))
    if pr is not None and isint(pr, "n") and int(pr["n"]) != nr * nz:
        bad.append("%s PREMISE n=%s != Nr*Nz=%d" % (name, pr["n"], nr * nz))
    return bad


def validate_cert(path, fmt=None, dims=None):
    """list of problems in a certificate output file (algb2 or algb format); [] if valid. Missing file -> []
    (absence is handled by the completeness / NOT-RUN logic). fmt: 'algb2' (stage-2 tool, S3), 'algb' (stage-1
    tool, S1) or None (inferred: algb2 iff an EVAL record is present). dims: preregistered (Nr, Nz) or None."""
    if not os.path.exists(path):
        return []
    bad, recs, ctlrecs = [], {}, []
    raw = open(path, "rb").read()
    if b"\r" in raw:
        bad.append("CR byte in file")
    name = os.path.basename(path)
    text = raw.decode("utf-8", "replace")
    if fmt is None:
        fmt = "algb2" if any(l.startswith("EVAL,") for l in text.split("\n")) else "algb"
    sch = SCHEMA[fmt]
    for i, ln in enumerate(text.split("\n"), 1):
        if not ln.strip():
            continue
        parts = ln.split(",")
        tag, d, where = parts[0], {}, "%s:%d" % (name, i)
        if tag not in sch:
            bad.append("%s record %r not in the %s schema" % (where, tag[:40], fmt))
        else:
            ks = [p.split("=", 1)[0] for p in parts[1:] if "=" in p]
            if ks != sch[tag]:
                bad.append("%s %s keys %s differ from schema (missing %s, extra %s)" % (
                    where, tag, "/".join(ks)[:60], sorted(set(sch[tag]) - set(ks)), sorted(set(ks) - set(sch[tag]))))
            if tag in POSITIONAL and (len(parts) < 2 or parts[1] not in POSITIONAL[tag]):
                bad.append("%s %s functional name missing" % (where, tag))
            if tag == "WALL" and len(parts) != 2:
                bad.append("%s WALL record malformed" % where)
        for j, p in enumerate(parts[1:], 1):
            if "=" not in p:
                if j == 1 and tag in POSITIONAL and p in POSITIONAL[tag]:
                    continue
                if j == 1 and tag == "WALL" and len(parts) == 2:
                    v = _num(p)
                    if v is None or v < 0: bad.append("%s WALL value invalid %r" % (where, p))
                    continue
                bad.append("%s token without '=' %r" % (where, p)); continue
            k, v = p.split("=", 1)
            if not k:
                bad.append("%s empty key" % where); continue
            if k in d:
                bad.append("%s duplicate key %s" % (where, k)); continue
            d[k] = v
            if k in STRING_KEYS:
                if v not in STRING_KEYS[k]: bad.append("%s %s=%r not allowed" % (where, k, v))
                continue
            x = _num(v)
            if x is None:
                bad.append("%s %s=%r not a finite number" % (where, k, v)); continue
            if k in FLAG_KEYS and v not in ("0", "1"):
                bad.append("%s flag %s=%r not 0/1" % (where, k, v))
            if k in INT_KEYS and not v.isdigit():
                bad.append("%s %s=%r not a nonnegative integer string" % (where, k, v))
            if k in NONNEG_KEYS and x < 0:
                bad.append("%s %s=%s negative radius/count" % (where, k, v))
        F = lambda k: _num(d[k]) if k in d and _num(d[k]) is not None else None
        # interval endpoints and self-consistency inside one record
        if tag == "SIGMA_RANGE" and None not in (F("min"), F("max")):
            if F("min") > F("max"): bad.append("%s sigma min>max" % where)
            if d.get("in_0_1") in ("0", "1") and int(d["in_0_1"]) != int(F("min") >= 0 and F("max") <= 1):
                bad.append("%s in_0_1 flag contradicts min/max" % where)
        if tag == "BARRIER_NORM" and None not in (F("normA_inv_LB"), F("normA_inv_UB")) and F("normA_inv_LB") > F("normA_inv_UB"):
            bad.append("%s normA_inv_LB>normA_inv_UB" % where)
        if tag == "BARRIER_E" and None not in (F("v_min"), F("v_max")) and F("v_min") > F("v_max"):
            bad.append("%s v_min>v_max" % where)
        if tag in ("DWR", "MMS_DWR") and None not in (F("rho"), F("e_eta"), F("rem_s"), F("qbar")):
            # tool: rho = (e_eta + rem_s + qbar)(1+8u) (algb2.cpp:394,456; algb.cpp:362,424); printed rho must not understate
            lo = sum(F(k) - _hu(d[k]) for k in ("e_eta", "rem_s", "qbar"))
            if F("rho") + _hu(d["rho"]) < lo: bad.append("%s rho below e_eta+rem_s+qbar" % where)
        if tag == "ASSEMBLY" and None not in (F("res_max_solver"), F("res_max_tool"), F("absdiff")):
            if abs(F("res_max_solver") - F("res_max_tool")) > F("absdiff") + _hu(d["absdiff"]):
                bad.append("%s absdiff understates |res_tool-res_solver|" % where)
        key = tag + (":" + parts[1] if tag in POSITIONAL and len(parts) > 1 else "")
        if tag in ("MMS", "MMS_DWR", "GRADCHECK"):
            key = None
            ctlrecs.append((tag, d, where))
        if key: recs.setdefault(key, []).append(d)
    # cross-record consistency (only where both records exist exactly once; completeness is checked downstream)
    o = lambda k: recs[k][0] if len(recs.get(k, [])) == 1 else None
    rp, ev, pr, asm = o("REPRO"), o("EVAL"), o("PREMISE"), o("ASSEMBLY")
    if rp and ev:
        for k in ("E_tot", "F_ext", "F_raw"):
            if k in rp and k in ev and None not in (_num(rp[k]), _num(ev[k])) and abs(_num(rp[k]) - _num(ev[k])) > _hu(rp[k]):
                bad.append("%s EVAL %s inconsistent with REPRO %s" % (name, k, k))
        if "Nr" in rp and "Nr" in ev and rp["Nr"] != ev["Nr"]: bad.append("%s EVAL Nr != REPRO Nr" % name)
    if ev and pr and "N" in ev and "n" in pr and ev["N"] != pr["n"]:
        bad.append("%s EVAL N != PREMISE n" % name)
    if rp and asm and None not in (_num(rp.get("res_max", "x")), _num(asm.get("res_max_solver", "x"))):
        if abs(_num(rp["res_max"]) - _num(asm["res_max_solver"])) > _hu(rp["res_max"]):
            bad.append("%s ASSEMBLY res_max_solver inconsistent with REPRO res_max" % name)
    if ev:
        bad += abs_sum_checks(name, ev)
    bad += _dims_checks(name, recs, dims)          # revision 3 (F1)
    bad += _neg_checks(name, recs)                 # revision 3 (F2)
    if not bad:                    # operand checks need well-formed numbers; malformed records are already rejected
        bad += control_consistency(ctlrecs)
    return bad


# ------------------------------------------------------- revision 2 (review F1, F2): interval consistency checks
# Every printed decimal string s stands for the real interval [s - hu(s), s + hu(s)] (serialization half-unit);
# interval arithmetic on these is exact (Fractions). The tool evaluates each relation in double precision, so the two
# sides are widened by REL = 1e-9 relative (>> the O(10u) relative error of those few operations) at the comparison. A flag is rejected only if the printed operands DECIDE the opposite of the
# flag (fail closed against demonstrably false flags; undecidable cases are accepted, as the flag is then the only
# information). No certificate quantity, threshold or formula is changed by these checks.
REL = Fr(1, 10 ** 9)
ABS_SUM_REL = Fr(1, 10 ** 6)


def _iv(s):
    x, h = Fr(s.strip()), _hu(s)
    return (x - h, x + h)


def _w(a):
    """widen by REL relative: covers the few double operations (relative error O(u)) in the tool's own expression"""
    return None if a is None else (a[0] - abs(a[0]) * REL, a[1] + abs(a[1]) * REL)


def _add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def _sub(a, b):
    return (a[0] - b[1], a[1] - b[0])


def _abs(a):
    if a[0] <= 0 <= a[1]:
        return (Fr(0), max(-a[0], a[1]))
    return (min(abs(a[0]), abs(a[1])), max(abs(a[0]), abs(a[1])))


def _mul(a, b):
    c = [a[i] * b[j] for i in (0, 1) for j in (0, 1)]
    return (min(c), max(c))


def _div(a, b):
    if b[0] <= 0 <= b[1]:
        return None                # undecidable
    return _mul(a, (1 / b[1], 1 / b[0]) if b[0] > 0 else (1 / b[1], 1 / b[0]))


def _disjoint(a, b):
    if a is None or b is None:
        return False
    a, b = _w(a), _w(b)
    return a[1] < b[0] or b[1] < a[0]


def _rel_flag(flag, a, b, strict):
    """flag claims (a <= b) [strict=False] or (a > b) [strict=True]; True if the intervals decide the opposite"""
    if a is None or b is None:
        return False
    a, b = _w(a), _w(b)
    le_true, le_false = a[1] <= b[0], a[0] > b[1]          # a<=b certainly / certainly not
    claim = (flag == "1")
    if strict:
        return (claim and le_true) or ((not claim) and le_false)
    return (claim and le_false) or ((not claim) and le_true)


def abs_sum_checks(name, ev):
    """F1 (review r2). Tool (algb2.cpp:142-197): E_tot = sum t_i and E_abs = sum |t_i| over the same summands;
    F_raw = sum dS (Tzz_sig+Tzz_psi) and F_abs = sum dS (termwise absolute values), with m_sigma = 0 and dS >= 0, so
    |F_raw| <= F_abs termwise. In exact arithmetic |E_tot| <= E_abs and |F_raw| <= F_abs (triangle inequality). In
    floating point the two sides differ by at most ~gamma_K relative (K ~ 4(Nr-1)(Nz-2) summands; gamma_K < 1e-10 for
    the grids used); the check allows ABS_SUM_REL = 1e-6 relative plus both serialization half-units. An absolute sum
    understated below that is impossible for genuine tool output and makes the cell NOT-CERTIFIED."""
    bad = []
    for a, s in (("E_abs", "E_tot"), ("F_abs", "F_raw")):
        if a in ev and s in ev and None not in (_num(ev[a]), _num(ev[s])):
            hi_abs = (_num(ev[a]) + _hu(ev[a])) * (1 + ABS_SUM_REL)
            lo_sum = abs(_num(ev[s])) - _hu(ev[s])
            if hi_abs < lo_sum:
                bad.append("%s EVAL %s=%s below |%s|=%s (triangle inequality violated)" % (name, a, ev[a], s, ev[s].lstrip("-")))
    return bad


def control_consistency(ctlrecs):
    """F2 (review r2). Every MMS / MMS_DWR / GRADCHECK pass or negative-control flag is re-derived from its printed
    operands, following the tool expressions (algb2.cpp:283-320, 420-426, 446-463; algb.cpp:284, 393-394, 426-430):
      MMS:      pass = barrier_ok && viol==0 && dE<=bound_E && dF<=bound_F;  viol==0 <=> max_e_over_v<=1
      MMS_DWR:  absdev = |dJ-eta|; pass = barrier_ok(MMS same case) && absdev<=rho+errJ;
                NEG_sign_flip_discriminating = |eta| > rho+errJ; NEG_sign_flip_rejected = |dJ+eta| > rho+errJ;
                NEG_drop_qbar_rejected = absdev > rho - qbar(1+8u) + errJ   (rho = (e_eta+rem_s+qbar)(1+8u))
      GRADCHECK (both formats): relE = |dE-gEd|/|gEd|; relF = |dF-gFd_plus_q|/|gFd_plus_q|; q_le_qbar = |q|<=qbar(amp)
      GRADCHECK (algb2 only): devE = |dE-gEd|, passE = devE<=allowE; devF = |dF-gFd_plus_q|, passF = devF<=allowF;
                devFraw = |dFraw-gFd_plus_q|, relFraw = devFraw/|gFd_plus_q|, passFraw = devFraw<=allowFraw;
                NEG_lin_only_rejected = lin_only_relF*|gFd_plus_q| > allowF.
    Returns a list of contradictions (fail closed)."""
    bad = []
    u8 = 1 + 8 * Fr(1, 2 ** 53)
    mms = {}
    for tag, d, w in ctlrecs:
        if tag == "MMS" and "case" in d:
            mms.setdefault(d["case"], []).append(d)
    V = lambda d, k: _iv(d[k]) if k in d else None
    for tag, d, w in ctlrecs:
        try:
            if tag == "MMS":
                if "viol" in d and "max_e_over_v" in d:
                    me = _num(d["max_e_over_v"])
                    if (d["viol"] == "0" and me > Fr(100005, 100000)) or (d["viol"] != "0" and me < Fr(99995, 100000)):
                        bad.append("%s MMS viol=%s contradicts max_e_over_v=%s" % (w, d["viol"], d["max_e_over_v"]))
                if d.get("pass") == "1":
                    if d.get("barrier_ok") != "1" or d.get("viol") != "0":
                        bad.append("%s MMS pass=1 with barrier_ok=%s viol=%s" % (w, d.get("barrier_ok"), d.get("viol")))
                    for a, b in (("dE", "bound_E"), ("dF", "bound_F")):
                        if _rel_flag("1", V(d, a), V(d, b), False):
                            bad.append("%s MMS pass=1 but %s=%s > %s=%s" % (w, a, d[a], b, d[b]))
                elif d.get("pass") == "0" and d.get("barrier_ok") == "1" and d.get("viol") == "0" and \
                        all(V(d, a) and V(d, b) and V(d, a)[1] <= V(d, b)[0] for a, b in (("dE", "bound_E"), ("dF", "bound_F"))):
                    bad.append("%s MMS pass=0 contradicts its operands" % w)
            elif tag == "MMS_DWR":
                dJ, eta, dev, rho, eJ = V(d, "dJ"), V(d, "eta"), V(d, "absdev"), V(d, "rho"), V(d, "errJ")
                if None in (dJ, eta, dev, rho, eJ):
                    bad.append("%s MMS_DWR operand missing" % w); continue
                if _disjoint(dev, _abs(_sub(dJ, eta))):
                    bad.append("%s MMS_DWR absdev=%s inconsistent with |dJ-eta| (dJ=%s eta=%s)" % (w, d["absdev"], d["dJ"], d["eta"]))
                lim = _add(rho, eJ)
                bo = [m.get("barrier_ok") for m in mms.get(d.get("case"), [])]
                if d.get("pass") == "1" and bo != ["1"]:
                    bad.append("%s MMS_DWR pass=1 but MMS case %s barrier_ok=%s" % (w, d.get("case"), bo))
                if d.get("pass") == "1" and _rel_flag("1", dev, lim, False):
                    bad.append("%s MMS_DWR pass=1 but absdev=%s > rho+errJ (rho=%s errJ=%s)" % (w, d["absdev"], d["rho"], d["errJ"]))
                if d.get("pass") == "0" and bo == ["1"] and _rel_flag("0", dev, lim, False):
                    bad.append("%s MMS_DWR pass=0 contradicts absdev<=rho+errJ" % w)
                if "NEG_sign_flip_discriminating" in d and _rel_flag(d["NEG_sign_flip_discriminating"], _abs(eta), lim, True):
                    bad.append("%s NEG_sign_flip_discriminating=%s contradicts |eta| vs rho+errJ" % (w, d["NEG_sign_flip_discriminating"]))
                if "NEG_sign_flip_rejected" in d and _rel_flag(d["NEG_sign_flip_rejected"], _abs(_add(dJ, eta)), lim, True):
                    bad.append("%s NEG_sign_flip_rejected=%s contradicts |dJ+eta| vs rho+errJ" % (w, d["NEG_sign_flip_rejected"]))
                if "NEG_drop_qbar_rejected" in d and "qbar" in d:
                    q = V(d, "qbar")
                    nq = _add(_sub(rho, (q[0] * u8, q[1] * u8)), eJ)
                    if _rel_flag(d["NEG_drop_qbar_rejected"], dev, nq, True):
                        bad.append("%s NEG_drop_qbar_rejected=%s contradicts its operands" % (w, d["NEG_drop_qbar_rejected"]))
            elif tag == "GRADCHECK":
                dE, gE, dF, gF = V(d, "dE"), V(d, "gEd"), V(d, "dF"), V(d, "gFd_plus_q")
                if None in (dE, gE, dF, gF):
                    bad.append("%s GRADCHECK operand missing" % w); continue
                devE, devF = _abs(_sub(dE, gE)), _abs(_sub(dF, gF))
                for nm, val, expr in (("relE", V(d, "relE"), _div(devE, _abs(gE))), ("relF", V(d, "relF"), _div(devF, _abs(gF))),
                                      ("devE", V(d, "devE"), devE if "devE" in d else None),
                                      ("devF", V(d, "devF"), devF if "devF" in d else None)):
                    if val is not None and _disjoint(val, expr):
                        bad.append("%s GRADCHECK %s=%s inconsistent with its operands" % (w, nm, d[nm]))
                if "q_le_qbar" in d and _rel_flag(d["q_le_qbar"], V(d, "|q|"), V(d, "qbar(amp)"), False):
                    bad.append("%s GRADCHECK q_le_qbar=%s contradicts |q|=%s qbar(amp)=%s" % (w, d["q_le_qbar"], d.get("|q|"), d.get("qbar(amp)")))
                if "dFraw" in d:
                    dFr = _abs(_sub(V(d, "dFraw"), gF))
                    for nm, val, expr in (("devFraw", V(d, "devFraw"), dFr), ("relFraw", V(d, "relFraw"), _div(dFr, _abs(gF)))):
                        if val is not None and _disjoint(val, expr):
                            bad.append("%s GRADCHECK %s=%s inconsistent with its operands" % (w, nm, d[nm]))
                for fl, a, b in (("passE", "devE", "allowE"), ("passF", "devF", "allowF"), ("passFraw", "devFraw", "allowFraw")):
                    if fl in d and _rel_flag(d[fl], V(d, a), V(d, b), False):
                        bad.append("%s GRADCHECK %s=%s contradicts %s vs %s" % (w, fl, d[fl], a, b))
                if "NEG_lin_only_rejected" in d and "lin_only_relF" in d and "allowF" in d:
                    if _rel_flag(d["NEG_lin_only_rejected"], _mul(V(d, "lin_only_relF"), _abs(gF)), V(d, "allowF"), True):
                        bad.append("%s GRADCHECK NEG_lin_only_rejected=%s contradicts its operands" % (w, d["NEG_lin_only_rejected"]))
        except (ValueError, ZeroDivisionError, TypeError, KeyError) as ex:
            bad.append("%s %s operand check failed: %r" % (w, tag, ex))
    return bad


def validate_qdiag(path):
    if not os.path.exists(path):
        return []
    bad = []
    raw = open(path, "rb").read()
    if b"\r" in raw: bad.append("CR byte in qdiag file")
    for i, ln in enumerate(raw.decode("utf-8", "replace").split("\n"), 1):
        if ln.startswith("CK,"):
            f = ln.split(",")
            if len(f) != 44: bad.append("%s:%d CK has %d fields, expected 44" % (os.path.basename(path), i, len(f)))
            for j, v in enumerate(f[4:], 5):
                if _num(v) is None: bad.append("%s:%d CK field %d=%r not a finite number" % (os.path.basename(path), i, j, v))
    return bad


# ---------------------------------------------------------------- process exit-status enforcement (revision 1, F2)
SEAL = "research/track-b/B6d-two-body-solver-control/alg-bound-s3-t1225-91c627/PREREG.sha256.txt"
STAMP_RE = None


def stamps(rawdir, cell, names, cert_names):
    """Enforces PREREG s6 from the per-process status records written by run.sh (stamps_<cell>.txt).
    Returns (notrun, bad): notrun = list of reasons for NOT-RUN (operational) (non-zero exit / alarm, failed gate);
    bad = list of reasons for NOT-CERTIFIED (status evidence missing, duplicated, malformed or contradicting raw files)."""
    import re
    import datetime as dt
    path = os.path.join(rawdir, "stamps_%s.txt" % cell.lower())
    if not os.path.exists(path):
        return [], ["status file %s missing" % os.path.basename(path)]
    tsr = r"(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)"
    job = re.compile(r"^(\S+) exit=(\d+) start=%s end=%s$" % (tsr, tsr))
    se = re.compile(r"^%s (start|end) %s$" % (cell, tsr))
    gate = re.compile(r"^GATE t_now=%s T_end=%s remaining_min=(-?[0-9.]+) required=([0-9.]+) -> S1 (START|NOT-RUN)$" % (tsr, tsr))
    notrun, bad, recs, se_t, gates = [], [], {}, {}, []

    def T(s):           # revision 2 (review F3): an invalid calendar value is an evidence error, never a crash
        try:
            return dt.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ")
        except ValueError:
            bad.append("invalid UTC timestamp %r" % s)
            return None
    seal = None
    try:
        for l in open(SEAL):
            if l.startswith("sealed_utc="): seal = T(l.strip().split("=", 1)[1])
    except OSError:
        pass
    raw = open(path, "rb").read()
    if b"\r" in raw: bad.append("CR byte in status file")
    for l in raw.decode("utf-8", "replace").split("\n"):
        if not l.strip():
            continue
        mj, ms, mg = job.match(l), se.match(l), gate.match(l)
        if mj:
            recs.setdefault(mj.group(1), []).append((int(mj.group(2)), T(mj.group(3)), T(mj.group(4))))
        elif ms:
            if ms.group(1) in se_t: bad.append("duplicate %s %s line" % (cell, ms.group(1)))
            tt = T(ms.group(2))
            if tt is not None: se_t[ms.group(1)] = tt
        elif mg and cell == "S1":
            gates.append(mg)
        else:
            bad.append("unrecognised status line %r" % l[:80])
    if set(se_t) != {"start", "end"}: bad.append("%s start/end lines missing" % cell)
    elif se_t["start"] > se_t["end"]: bad.append("%s start after end" % cell)
    if seal is None: bad.append("PREREG seal time unreadable")
    for n in recs:
        if n not in names: bad.append("unexpected status record %s" % n)
    for n in names:
        r = recs.get(n, [])
        if len(r) != 1:
            bad.append("status record %s x%d" % (n, len(r))); continue
        ex, t0, t1 = r[0]
        if t0 is None or t1 is None:
            continue                          # already recorded as an invalid timestamp (evidence error)
        if t0 > t1: bad.append("%s start after end" % n)
        if seal is not None and t0 < seal: bad.append("%s started before the PREREG seal" % n)
        if set(se_t) == {"start", "end"} and not (se_t["start"] <= t0 and t1 <= se_t["end"]):
            bad.append("%s outside the %s start/end window" % (n, cell))
        if ex != 0:
            notrun.append("%s exit=%d" % (n, ex)); continue
        f = os.path.join(rawdir, n + ".txt")
        if not os.path.exists(f) or os.path.getsize(f) == 0:
            bad.append("%s exit=0 but output missing/empty" % n)
        elif n in cert_names and not any(l.startswith("WALL,") for l in open(f)):
            bad.append("%s exit=0 but no WALL record" % n)
    if cell == "S1":
        if len(gates) != 1:
            notrun.append("runtime gate record x%d" % len(gates))
        else:
            g = gates[0]
            passed = Fr(g.group(3)) >= Fr(g.group(4)) and Fr(g.group(4)) >= 35
            if (g.group(5) == "START") != passed: bad.append("gate decision contradicts its arithmetic")
            if g.group(5) != "START" or not passed: notrun.append("runtime gate failed")
            if g.group(4) != "35": bad.append("gate required=%s differs from the preregistered 35 min" % g.group(4))
            tn, te = T(g.group(1)), T(g.group(2))
            if tn is not None and te is not None:
                # revision 2 (review F3): recompute the gate from the parsed UTC stamps. run.sh prints t_now from one
                # `date` call and computes remaining_min from a second one (run.sh:27-28), so the printed value may
                # differ from (T_end - t_now)/60 by the %.2f rounding (0.005 min) plus up to 2 s of clock advance.
                rem = Fr(int((te - tn).total_seconds()), 60)
                if abs(Fr(g.group(3)) - rem) > Fr(5, 1000) + Fr(2, 60):
                    bad.append("gate remaining_min=%s contradicts T_end - t_now = %.4f min" % (g.group(3), float(rem)))
                if (rem - Fr(2, 60) >= 35) != passed and (rem >= 35) != passed:
                    bad.append("gate decision contradicts the recomputed remaining time %.4f min" % float(rem))
                if seal is not None and tn < seal: bad.append("gate evaluated before the PREREG seal")
                s3e = s3_end(rawdir)
                if s3e == "bad": bad.append("S3 end stamp unreadable (gate must follow S3)")
                elif s3e is not None and tn < s3e: bad.append("gate evaluated before S3 ended")
            if set(se_t) == {"start", "end"} and tn is not None and tn > se_t["start"]: bad.append("gate evaluated after S1 start")
    return notrun, bad


def s3_end(rawdir):
    """UTC of the 'S3 end' line of stamps_s3.txt; None if absent, 'bad' if unparsable (revision 2, F3)"""
    import datetime as dt
    p = os.path.join(rawdir, "stamps_s3.txt")
    if not os.path.exists(p):
        return None
    for l in open(p, errors="replace"):
        if l.startswith("S3 end "):
            try:
                return dt.datetime.strptime(l.split()[2], "%Y-%m-%dT%H:%M:%SZ")
            except (ValueError, IndexError):
                return "bad"
    return None


# ----------------------------------------------------------------------------------------------------------- S3
S3_SOLVES = ("h32_two35", "h32_two36", "h32_two37")
S3_LINES = {"h32_two35": (37, 35), "h32_two36": (39, 36), "h32_two37": (41, 37)}


QRULE = "PREREG s3 rule 1 (qdiag CK field 17, solver run_one cap 1)"


def s3(rawdir, m):
    vbad = []
    for s in S3_SOLVES + ("GC_h32_two36",):
        vbad += validate_cert(os.path.join(rawdir, s + ".txt"), "algb2", DIMS_S3)
    for s in S3_SOLVES:
        vbad += validate_qdiag(os.path.join(rawdir, "qdiag_%s.txt" % s))
    st_notrun, st_bad = stamps(rawdir, "S3", list(S3_SOLVES) + ["GC_h32_two36"] + ["qdiag_" + s for s in S3_SOLVES],
                               set(S3_SOLVES))   # GRADCHECK mode prints no WALL record
    tmp = tempfile.mkdtemp(prefix="s3comb_")
    # stage-2 module needs only the h32 files; r52 files absent -> its S4 row is NOT-RUN and is discarded
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            m.main(rawdir, tmp)
        rep = read_csv(os.path.join(tmp, "repro.csv"))[1:]
        pre = read_csv(os.path.join(tmp, "premise_checks.csv"))[1:]
        ctl = read_csv(os.path.join(tmp, "controls.csv"))[1:]
        bnd = read_csv(os.path.join(tmp, "bounds.csv"))
    except Exception as ex:                    # fail closed: unusable evidence never certifies
        if not vbad: vbad.append("stage-2 logic raised %r" % ex)
        rep, pre, ctl, bnd = [], [], [], [[]]
    keep = lambda r: r[0] in S3_SOLVES or r[0] in ("S3", "scalar")
    # normalized schema (revision 1, F3): cell, rule, source, solve, field, committed, compared, match
    nrep = []
    for r in rep:
        if r[0] in S3_SOLVES:          # stage-2 per-solve row: solve, source, field, committed, regenerated, match
            nrep.append(["S3", "PREREG s3 rule 2 (tool REPRO, stage-2 byte match)", r[1], r[0], r[2], r[3], r[4], r[5]])
        elif r[0] == "S3":             # stage-2 cell row: cell, name, quantity, committed, displayed, match
            comp = r[4]
            if r[1] == "margin vs committed":
                # run_algb2.py:374 compares "%.8g" % mgn_f with the committed string but displays "%.10g" % mgn_f.
                # Recover the compared %.8g string from the %.10g display; refuse if the 10-digit rounding interval
                # does not determine a unique 8-digit string (double-rounding ambiguity).
                v, h = Fr(r[4]), _hu(r[4])
                cands = {"%.8g" % float(v - h), "%.8g" % float(v + h), "%.8g" % float(r[4])}
                comp = cands.pop() if len(cands) == 1 else "AMBIGUOUS(%s)" % r[4]
            nrep.append(["S3", "PREREG s3 rule 2 (derived cell string, stage-2 byte match)", r[1], r[0], r[2], r[3], comp, r[5]])
    rep = nrep
    pre = [["S3"] + r for r in pre if keep(r)]
    ctl = [["S3"] + r for r in ctl if keep(r) and not (r[0] == "scalar")]
    b3 = [r for r in bnd[1:] if r[0] in ("S3", "S3-sens")]
    lad = open(m.LADDER).read().split("\n")
    hdr = lad[0].split(",")
    why, notrun = [], False
    for s in S3_SOLVES:
        ln, R = S3_LINES[s]
        row = dict(zip(hdr, lad[ln - 1].split(",")))
        p = os.path.join(rawdir, "qdiag_%s.txt" % s)
        if not os.path.exists(p):
            notrun = True
            rep.append(["S3", QRULE, "%s:%d" % (m.LADDER, ln), s, "Q_tot", row["Q_tot"], "file missing", 0]); continue
        ck = [l.rstrip("\n").split(",") for l in open(p) if l.startswith("CK,")]
        if len(ck) != 1:
            why.append("qdiag %s: %d CK lines" % (s, len(ck)))
            rep.append(["S3", QRULE, "%s:%d" % (m.LADDER, ln), s, "Q_tot", row["Q_tot"], "CK lines=%d" % len(ck), 0]); continue
        f = ck[0]
        hdr_ok = len(f) >= 17 and f[1] == "1" and f[2] == "two" and f[12] == "%.4f" % R
        q = f[16] if len(f) >= 17 else ""
        okq = hdr_ok and q == row["Q_tot"]
        if not hdr_ok: why.append("qdiag %s: CK header fields mismatch" % s)
        if q != row["Q_tot"]: why.append("Q_tot mismatch (qdiag) in %s" % s)
        rep.append(["S3", QRULE, "%s:%d" % (m.LADDER, ln), s, "Q_tot", row["Q_tot"], q, int(okq)])
        # INFO (not gating): the certificate tool's own Q_tot string
        try:
            tp = m.parse(os.path.join(rawdir, s + ".txt"))
        except Exception:
            tp = None
        tq = tp["REPRO"][0].get("Q_tot") if tp and len(tp.get("REPRO", [])) == 1 else "n/a"
        ctl.append(["S3", s, "INFO tool REPRO Q_tot vs committed (not gating, PREREG s3 rule 3)", "%s vs %s" % (tq, row["Q_tot"]),
                    "INFO match=%d" % int(tq == row["Q_tot"])])
    # literal-equality re-check of every reproduction flag (F3): a flag that disagrees with byte equality, or any
    # mismatch at all, makes the cell NOT-CERTIFIED regardless of what the imported logic concluded
    for r in rep:
        lit = int(r[5] == r[6])
        if str(r[7]) != str(lit): why.append("repro flag inconsistent with literal equality: %s %s" % (r[3], r[4]))
        if lit != 1 and r[6] != "file missing": why.append("repro mismatch %s %s" % (r[3], r[4]))
    if vbad: why.append("raw-record validation: " + "; ".join(vbad[:6]) + ("" if len(vbad) <= 6 else "; +%d more" % (len(vbad) - 6)))
    if st_bad: why.append("status evidence: " + "; ".join(st_bad))
    ctl.append(["S3", "all", "raw-record validation (revision 1)", "; ".join(vbad) if vbad else "valid", "FAIL" if vbad else "PASS"])
    ctl.append(["S3", "all", "process exit status / status-record consistency (revision 1)",
                "; ".join(st_notrun + st_bad) if st_notrun or st_bad else "all exit=0, records consistent",
                "FAIL" if st_notrun or st_bad else "PASS"])
    out = []
    for r in b3:
        r = list(r)
        if r[0] == "S3" and st_notrun:          # PREREG s6: non-zero exit / alarm of a required process
            r[13] = NOTRUN; r[14] = "; ".join(filter(None, [r[14]] + st_notrun)); out.append(r); continue
        if r[0] == "S3" and (st_bad or vbad):   # status records contradict the raw files, or invalid records
            r[13] = "NOT-CERTIFIED"; r[14] = "; ".join(filter(None, [r[14]] + why)); out.append(r); continue
        if r[0] == "S3":
            if notrun and r[13] != NOTRUN:
                r[13] = NOTRUN; r[14] = "; ".join(filter(None, [r[14], "qdiag file missing"]))
            elif why and r[13] != NOTRUN:
                r[13] = "NOT-CERTIFIED"; r[14] = "; ".join(filter(None, [r[14]] + why))
        out.append(r)
    if not any(r[0] == "S3" for r in out):
        out.append(["S3", "X3", "G_h32", "", "", "", "", "", "", "", "", "", "", "NOT-CERTIFIED", "S3 row missing"])
    return out, rep, pre, ctl


# ----------------------------------------------------------------------------------------------------------- S1
LAD_B = "data/lab/b6d/stage2b/ladder.csv"
VER_B = "data/lab/b6d/stage2b/verdict.csv"
TOL_C = "data/lab/b6d/stage2c/tolerance.csv"
S1_LINES = {23: 45, 24: 47, 25: 49}
S1_SINGLE = 43
S1_SINGLETONS = ["REPRO", "SIGMA_RANGE", "PREMISE", "ASSEMBLY", "BARRIER_E", "BARRIER_NORM", "NEG_a_shifted_barrier",
                 "NEG_b_understated_norm", "NEG_c_half_barrier", "ADJOINT:E_tot", "ADJOINT:F_ext", "DWR:E_tot",
                 "DWR:F_ext", "WALL"]
S1_MULTI = {("MMS", str(c)) for c in range(3)} | {("MMS_DWR", str(c), J) for c in range(3) for J in ("E_tot", "F_ext")}
S1_REPRO = ("E_tot", "F_ext", "F_raw", "n", "max_update", "res_max")
F_EVAL_UNCERT = Fr(1, 10 ** 10)          # PREREG s4: uncertified F evaluation-rounding allowance (MODEL_ASSUMPTION)
THR1 = Fr(19, 10)


def parse1(path):
    """stage-1 output -> key -> list of kv dicts (fail-closed bookkeeping; mirrors run_algb2.parse)"""
    if not os.path.exists(path):
        return None
    out = {}
    for ln in open(path):
        if not ln.strip():
            continue
        parts = ln.strip().split(",")
        t = parts[0]
        d = {"_line": ln.strip()}
        for p in parts[1:]:
            if "=" in p:
                a, b = p.split("=", 1); d[a] = b
        if t in ("DWR", "ADJOINT"):
            key = t + ":" + parts[1]
        elif t == "MMS":
            key = ("MMS", d.get("case"))
        elif t == "MMS_DWR":
            key = ("MMS_DWR", d.get("case"), d.get("J"))
        elif t == "GRADCHECK":
            key = ("GRADCHECK", d.get("amp"))
        elif t == "WALL":
            d["value"] = parts[1] if len(parts) > 1 else ""; key = t
        elif t in S1_SINGLETONS:
            key = t
        else:
            key = ("UNKNOWN", t)
        out.setdefault(key, []).append(d)
    return out


def s1(rawdir, m):
    rep, pre, ctl = [], [], []
    files = {R: os.path.join(rawdir, "S1_R%d.txt" % R) for R in (23, 24, 25)}
    gcf = os.path.join(rawdir, "GC_S1_R24.txt")
    head = ["S1", "100|X3-1|", "G_h16", "%s:34" % VER_B, "1.9263"]
    names = ["S1_R23", "S1_R24", "S1_R25", "GC_S1_R24"]
    st_notrun, st_bad = stamps(rawdir, "S1", names, {"S1_R23", "S1_R24", "S1_R25"})
    ctl.append(["S1", "all", "process exit status / runtime gate / status-record consistency (revision 1)",
                "; ".join(st_notrun + st_bad) if st_notrun or st_bad else "all exit=0, gate passed, records consistent",
                "FAIL" if st_bad else ("NOT-RUN" if st_notrun else "PASS")])
    if st_notrun:                                # PREREG s6: alarm / non-zero exit / failed gate -> NOT-RUN
        return [head + [""] * 8 + [NOTRUN, "; ".join(st_notrun + st_bad)]], rep, pre, ctl
    vbad = []
    for n in names:
        vbad += validate_cert(os.path.join(rawdir, n + ".txt"), "algb", DIMS_S1)
    ctl.append(["S1", "all", "raw-record validation (revision 1)", "; ".join(vbad) if vbad else "valid", "FAIL" if vbad else "PASS"])
    P = {R: parse1(files[R]) for R in files}
    G = parse1(gcf)
    if vbad or st_bad:       # contradictory status evidence or invalid records: never certify, never call it NOT-RUN
        return [head + [""] * 8 + ["NOT-CERTIFIED", "; ".join(st_bad + vbad[:6])]], rep, pre, ctl
    if any(P[R] is None or len(P[R].get("WALL", [])) < 1 for R in P) or G is None or \
            len(G.get(("GRADCHECK", "1e-06"), [])) < 1:
        miss = [os.path.basename(files[R]) for R in P if P[R] is None or len(P[R].get("WALL", [])) < 1]
        if G is None or len(G.get(("GRADCHECK", "1e-06"), [])) < 1: miss.append("GC_S1_R24.txt")
        return [head + [""] * 8 + [NOTRUN, "required run absent or unfinished: " + ",".join(miss)]], rep, pre, ctl
    why = []
    lad = list(csv.DictReader(open(LAD_B, newline="")))
    raw_lad = open(LAD_B).read().split("\n")
    hdr = raw_lad[0].split(",")
    com = {R: dict(zip(hdr, raw_lad[S1_LINES[R] - 1].split(","))) for R in S1_LINES}
    s0 = dict(zip(hdr, raw_lad[S1_SINGLE - 1].split(",")))
    for R, c in com.items():
        assert c["id"] == "G_h16" and c["bc"] == "two" and c["kind"] == "two" and c["cap"] == "1000000" and float(c["R"]) == R
    assert s0["id"] == "G_h16" and s0["kind"] == "single0" and s0["cap"] == "1000000" and s0["bc"] == "two"
    # completeness
    for R in (23, 24, 25):
        bad = m.completeness(P[R], S1_SINGLETONS, S1_MULTI)
        ctl.append(["S1", "R%d" % R, "evidence completeness", "; ".join(bad) if bad else "complete", "FAIL" if bad else "PASS"])
        if bad: why.append("incomplete evidence R%d" % R)
    gbad = m.completeness(G, ["REPRO"], {("GRADCHECK", a) for a in ("1e-04", "1e-06")})
    if not gbad and not why and G["REPRO"][0]["_line"] != P[24]["REPRO"][0]["_line"]:
        gbad.append("GRADCHECK REPRO differs from main R=24 REPRO")
    ctl.append(["S1", "GC_R24", "GRADCHECK evidence completeness", "; ".join(gbad) if gbad else "complete", "FAIL" if gbad else "PASS"])
    if gbad: why.append("GRADCHECK evidence incomplete")
    if why:
        return [head + [""] * 8 + ["NOT-CERTIFIED", "; ".join(why)]], rep, pre, ctl
    one = lambda R, k: P[R][k][0]
    # reproduction
    for R in (23, 24, 25):
        g = one(R, "REPRO")
        for f in S1_REPRO:
            ok = g.get(f) == com[R][f]
            rep.append(["S1", "PREREG s4 (tool REPRO, stage-1 byte match)", "%s:%d" % (LAD_B, S1_LINES[R]), "R%d" % R, f, com[R][f], g.get(f), int(ok)])
            if not ok: why.append("repro mismatch R%d %s" % (R, f))
    om, C = float(s0["S1_omega"]), float(s0["S1_C_1d"])
    E1, Q1 = float(s0["E_tot"]), float(s0["Q_tot"])

    def X3(src):   # verbatim stage-1 float arithmetic (run_algb.py X3)
        def EQ(R):
            return (src[R][0] - 2 * E1) - (1.0 - C / R) * om * (src[R][1] - 2 * Q1)
        D1 = -(EQ(25) - EQ(23)) / 2.0
        return D1 / src[24][2]
    src_c = {R: (float(com[R]["E_tot"]), float(com[R]["Q_tot"]), float(com[R]["F_ext"])) for R in (23, 24, 25)}
    src_g = {R: (float(one(R, "REPRO")["E_tot"]), float(com[R]["Q_tot"]), float(one(R, "REPRO")["F_ext"])) for R in (23, 24, 25)}
    xh, xg = X3(src_c), X3(src_g)
    tol = [r for r in csv.DictReader(open(TOL_C, newline="")) if r["grid"] == "G_h16" and r["bc"] == "two" and r["R0"] == "24"]
    assert len(tol) == 1
    tol = tol[0]
    vrow = open(VER_B).read().split("\n")[33].split(",")
    assert vrow[:4] == ["Q1-cell", "X3", "G_h16", "24"]
    for nm, a, b, src in (("X3_1e-11 (regenerated E,F)", tol["X3_1e-11"], "%.10f" % xg, TOL_C + ":4"),
                          ("100|X3-1| %.4f (committed strings)", vrow[4], "%.4f" % (100 * abs(xh - 1)), VER_B + ":34")):
        ok = a == b
        rep.append(["S1", "PREREG s4 (derived string)", src, "R0=24", nm, a, b, int(ok)])
        if not ok: why.append("derived string mismatch: " + nm)
    # premises
    for R in (23, 24, 25):
        p, be, bn, sr = one(R, "PREMISE"), one(R, "BARRIER_E"), one(R, "BARRIER_NORM"), one(R, "SIGMA_RANGE")
        checks = [("unset_rows==0", p["unset_rows"], int(p["unset_rows"]) == 0),
                  ("offdiag_positive==0 (Z-matrix)", p["offdiag_positive"], int(p["offdiag_positive"]) == 0),
                  ("diag_nonpositive==0", p["diag_nonpositive"], int(p["diag_nonpositive"]) == 0),
                  ("barrier ok", be["ok"], be["ok"] == "1"),
                  ("barrier slack_min>0", be["slack_min"], float(be["slack_min"]) > 0),
                  ("barrier v_min>0", be["v_min"], float(be["v_min"]) > 0),
                  ("norm barrier ok", bn["ok"], bn["ok"] == "1"),
                  ("norm barrier min_Aw>0", bn["min_Aw"], float(bn["min_Aw"]) > 0),
                  ("sigma in [0,1]", sr["min"] + ".." + sr["max"], sr["in_0_1"] == "1")]
        for nm, val, ok in checks:
            pre.append(["S1", "R%d" % R, nm, val, int(ok)])
            if not ok: why.append("premise %s failed R%d" % (nm, R))
        pre.append(["S1", "R%d" % R, "info v_max; normA_inv in [LB,UB]; min_rowsum", "%s; %s,%s; %s" % (be["v_max"], bn["normA_inv_LB"], bn["normA_inv_UB"], p["min_rowsum"]), ""])
    # controls (i)-(iii)
    for R in (23, 24, 25):
        a = one(R, "ASSEMBLY")
        cs = [("(i) assembly absdiff<=allow", "%s<=%s" % (a["absdiff"], a["allow"]), float(a["absdiff"]) <= float(a["allow"]))]
        for c in range(3):
            mm = one(R, ("MMS", str(c)))
            cs.append(("(ii) MMS case %d" % c, "max_e_over_v=%s viol=%s" % (mm["max_e_over_v"], mm["viol"]), mm["pass"] == "1"))
            for J in ("E_tot", "F_ext"):
                md = one(R, ("MMS_DWR", str(c), J))
                cs.append(("(ii-DWR) %s case %d" % (J, c), "absdev=%s rho=%s" % (md["absdev"], md["rho"]), md["pass"] == "1"))
                if md["NEG_sign_flip_discriminating"] == "1":
                    cs.append(("(iii-DWR) sign flip rejected %s case %d" % (J, c), "discriminating", md["NEG_sign_flip_rejected"] == "1"))
                else:
                    ctl.append(["S1", "R%d" % R, "(iii-DWR) sign flip %s case %d" % (J, c), "NOT DISCRIMINATING (limitation, not a pass)", "LIMITATION"])
        for nk in ("NEG_a_shifted_barrier", "NEG_b_understated_norm", "NEG_c_half_barrier"):
            kv = one(R, nk)
            cs.append(("(iii) " + nk + " rejected", ";".join("%s=%s" % t for t in kv.items() if t[0] != "_line"), kv["rejected"] == "1"))
        for nm, val, ok in cs:
            ctl.append(["S1", "R%d" % R, nm, val, "PASS" if ok else "FAIL"])
            if not ok: why.append("control %s failed R%d" % (nm, R))
        for J in ("E_tot", "F_ext"):
            d = one(R, "DWR:" + J)
            ctl.append(["S1", "R%d" % R, "info DWR %s" % J, "eta=%s rho=%s qbar=%s e_eta=%s crude=%s sweeps=%s" % (d["eta"], d["rho"], d["qbar"], d["e_eta"], d["crude_bound"], one(R, "ADJOINT:" + J)["sweeps"]), "INFO"])
        ctl.append(["S1", "R%d" % R, "info WALL s", one(R, "WALL")["value"], "INFO"])
    # GRADCHECK gate (PREREG s4)
    N = int(one(24, "PREMISE")["n"])
    Et = abs(Fr(one(24, "REPRO")["E_tot"]))
    for amp in ("1e-04", "1e-06"):
        d = G[("GRADCHECK", amp)][0]
        dE, gEd = Fr(d["dE"]), Fr(d["gEd"])
        allowE = 4 * m.gamF(N + 24) * Et + Fr(1, 10 ** 6) * abs(gEd)
        okE = abs(dE - gEd) <= allowE
        okF = float(d["relF"]) <= 1e-6 and d["q_le_qbar"] == "1"
        negF = abs(float(d["|q|"])) / abs(float(d["dF"])) > 1e-6
        for nm, val, ok in (("GRADCHECK E amp=%s |dE-gEd|<=4g(N+24)|E|+1e-6|gEd|" % amp, "%.3e<=%.3e" % (float(abs(dE - gEd)), float(allowE)), okE),
                            ("GRADCHECK F amp=%s relF<=1e-6 and q_le_qbar" % amp, "relF=%s q_le_qbar=%s" % (d["relF"], d["q_le_qbar"]), okF),
                            ("GRADCHECK negative control linear-only rejected amp=%s (|q|/|dF|>1e-6)" % amp, "%.3e" % (abs(float(d["|q|"])) / abs(float(d["dF"]))), negF)):
            ctl.append(["S1", "GC_R24", nm, val, "PASS" if ok else "FAIL"])
            if not ok: why.append(nm + " failed")
    # bound (exact rational, outward)
    up, hu, gamF, UF = m.up, m.hu, m.gamF, m.UF

    def box(R, J):
        js = com[R][J]
        dw = one(R, "DWR:" + J)
        c = Fr(js) - Fr(dw["eta"])
        ra = up(dw["rho"]) + hu(js) + hu(dw["eta"])
        re = gamF(N + 24) * up(js.lstrip("-")) / (1 - gamF(N + 2)) if J == "E_tot" else F_EVAL_UNCERT
        return c, ra, ra + re
    omF, CF, E1F, Q1F = Fr(om), Fr(C), Fr(E1), Fr(Q1)
    QF = {R: Fr(float(com[R]["Q_tot"])) for R in (23, 25)}
    EQF = lambda E, R: (E - 2 * E1F) - (1 - CF / R) * omF * (QF[R] - 2 * Q1F)
    f = lambda E23, E25, F24: (-(EQF(E25, 25) - EQF(E23, 23)) / 2) / F24
    bx = [box(23, "E_tot"), box(25, "E_tot"), box(24, "F_ext")]
    ba = [(c - a, c + a) for c, a, t in bx]
    bt = [(c - t, c + t) for c, a, t in bx]
    if not bt[2][0] * bt[2][1] > 0: why.append("F box contains 0")
    X = Fr(xh)
    if not X > 1: why.append("Xhat<=1")
    corners = lambda bb: [f(*[b[0] if (k >> i) & 1 == 0 else b[1] for i, b in enumerate(bb)]) for k in range(8)]
    ca, ct = corners(ba), corners(bt)
    Balg = 100 * max(abs(v - X) for v in ca)
    Btot = 100 * max(abs(v - X) for v in ct) + 100 * 64 * UF * abs(X)
    lo, hi = 100 * (min(ct) - 1), 100 * (max(ct) - 1)
    margin = 100 * (X - 1) - THR1
    rng = random.Random(11)
    ctf = [float(v) for v in ct]
    inside = all(min(ctf) <= float(f(*[Fr(float(b[0]) + rng.random() * float(b[1] - b[0])) for b in bt])) <= max(ctf) for _ in range(300))
    ctl.append(["S1", "cell", "GRADCHECK ratio monotonicity: 300 random box points within corner hull", str(inside), "PASS" if inside else "FAIL"])
    if not inside: why.append("ratio monotonicity failed")
    mstr = m.fix(margin, 4, "down")
    ok = mstr == "0.0263"
    rep.append(["S1", "PREREG s4 (derived string)", "stage-1 bounds.csv S1 row", "R0=24", "margin pp (rounded down, 4 dp)", "0.0263", mstr, int(ok)])
    if not ok: why.append("margin string mismatch")
    dpp = abs(Fr(tol["dX3_pp"]))
    okp = Btot >= dpp
    ctl.append(["S1", "cell", "(iv) proxy falsification test B_tot >= |dX3_pp| (stage2c tolerance.csv:4)", "B_tot=%s |dX3|=%s" % (m.sci(Btot, 4, "up"), tol["dX3_pp"].lstrip("-")), "PASS" if okp else "FAIL"])
    if not okp: why.append("proxy falsification test failed")
    if why:
        verdict = "NOT-CERTIFIED"
    else:
        verdict = "BOUND-BELOW-MARGIN" if Btot < margin else "BOUND-EXCEEDS-MARGIN"
        if verdict == "BOUND-BELOW-MARGIN":
            assert lo > THR1
    row = head + ["%.12g" % float(100 * (X - 1)), m.sci(margin, 10, "down"), m.sci(Balg, 7, "up"), m.sci(Btot - Balg, 4, "up"),
                  m.sci(Btot, 7, "up"), m.fix(lo, 10, "down"), m.fix(hi, 10, "up"), "B_tot>=|dX3 1e-11->1e-13|=%s: %s" % (tol["dX3_pp"].lstrip("-"), okp),
                  verdict, "; ".join(why)]
    return [row], rep, pre, ctl


REPRO_HDR = ["cell", "rule", "committed_source", "solve", "field", "committed", "compared", "match"]


def main(rawdir, outdir):
    m = load_s2()
    os.makedirs(outdir, exist_ok=True)
    # revision 2 (review F3): any unexpected exception while reading evidence fails closed as NOT-CERTIFIED
    try:
        b3, r3, p3, c3 = s3(rawdir, m)
    except Exception as ex:
        b3, r3, p3, c3 = [["S3", "X3", "G_h32"] + [""] * 10 + ["NOT-CERTIFIED", "combiner exception %r" % ex]], [], [], []
    try:
        b1, r1, p1, c1 = s1(rawdir, m)
    except Exception as ex:
        b1, r1, p1, c1 = [["S1", "100|X3-1|", "G_h16"] + [""] * 10 + ["NOT-CERTIFIED", "combiner exception %r" % ex]], [], [], []

    def w(name, header, rows):
        with open(os.path.join(outdir, name), "w", newline="") as fh:
            wr = csv.writer(fh, lineterminator="\n")
            wr.writerow(header); wr.writerows(rows)
    for r in r3 + r1:
        assert len(r) == len(REPRO_HDR), r          # one explicit schema (F3)
    w("repro.csv", REPRO_HDR, r3 + r1)
    w("premise_checks.csv", ["cell", "solve", "check", "value", "ok"], p3 + p1)
    w("controls.csv", ["cell", "solve", "control", "value", "result"], c3 + c1)
    w("bounds.csv", ["cell", "quantity", "grid", "committed_source", "committed_pct", "Xhat_pct", "margin_pp_rounded_down",
                     "B_alg_pp_rounded_up", "B_eval_pp_rounded_up", "B_tot_pp_rounded_up", "enclosure_lo_pct_rounded_down",
                     "enclosure_hi_pct_rounded_up", "proxy_iv", "verdict", "reason"], b3 + b1)
    for r in b3 + b1:
        print(",".join(str(x) for x in r))
    print("repro mismatches:", [(r[0], r[3], r[4]) for r in r3 + r1 if str(r[7]) != "1" or r[5] != r[6]])
    print("control failures:", [(r[0], r[1], r[2]) for r in c3 + c1 if r[4] == "FAIL"])
    return {r[0]: r[13] for r in b3 + b1}


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
    sys.exit(0)
