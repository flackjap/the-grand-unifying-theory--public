#!/usr/bin/env python3
"""Pre-registered comparison of regenerated B6d stage-1 / stage-2a outputs with the committed files (t1221-6e3d9b).

Standard library only. Run from the repository root with python3 -I:
  compare.py            -> data/lab/b6d/reexec_stage1_2a-t1221-6e3d9b/{verdicts.csv, cmp_*.txt}
Rules: research/track-b/B6d-two-body-solver-control/reexec-stage1-2a-t1221-6e3d9b/PREREG.md secs. 4-6 (sealed).
The functions are also imported by controls.py and checker.py, which apply them to perturbed scratch copies.
Revision r1 (task t1221-2888a9, review finding R2 of t1221-6e3d9b): item gating rewritten to track every producing
phase transitively and to classify coverage before comparing (ADDENDUM-A1.md, additive, non-blind). The sealed
comparison functions (csv_item, within, text_lines_item, summary_item, noflip_item, xbounds, xbounds_item,
pilot_item, governing) are unchanged from r0. Run with python3 -I -B to avoid writing __pycache__.
Revision r2 (task t1221-2888a9 r1; review findings R1-R4 of the t1221-2888a9 r0 review). Each change makes a
comparison stricter or narrows an operational rule. None can turn NOT-REPRODUCED or NOT-EXECUTED into a pass:
  R1  classify(): the explicit S2-secondary rule of PREREG sec. 5 (NOT-EXECUTED if either secondary ladder phase did
      not run) now takes precedence over ADDENDUM-A1 rule 4 (A1 r2 rule 4a).
  R2  pilot_item(): each of the two binding pilot rows must occur exactly once in both files, in the same relative
      order, before their values are compared (PREREG sec. 5 N0 row count/order; A1 r2 rule 6).
  R3  derived-file classes: sealed class-E columns (cap, n_*, ...) are exact in verdict.csv/horder.csv; in the
      stage-1 verdict.csv only the numeric `value` column is class V (PREREG sec. 5 S1-verdict row); key columns
      R0 and all_converged are exact (A1 r2 rule 7).
  R4  summary_item(): REPRODUCED-BYTE-IDENTICAL only on raw-byte equality; a successful line-by-line fallback
      yields REPRODUCED-WITHIN-TOLERANCE (PREREG sec. 5 S2-summary row: "bytes; else line-by-line").
Revision r3 (task t1221-2888a9 r2; review findings R1-R3 of the t1221-2888a9 r1 review; ADDENDUM-A2.md rules 9-11,
additive, non-blind). Each change only makes a comparison stricter:
  R1  csv_item(), xbounds_item(): every row of both files must have exactly the header's cell count, checked before
      column dropping and row filtering; otherwise NOT-REPRODUCED with diagnostic "malformed row" (A2 rule 9).
  R2  text_lines_item(): the ordered non-numeric segments must be identical and the numeric-token counts equal before
      tokens are paired; no placeholder substitution, no truncating zip (A2 rule 10).
  R3  text_lines_item(): numeric tokens are compared with exact decimal arithmetic on the printed strings; the 1e-12
      float allowance is removed; equality at one unit of the committed token's last printed decimal is accepted,
      anything beyond it is rejected (A2 rule 11).
The superseded r2 comparator is kept, hash-pinned, in superseded/compare_r2.py for the discrimination run.
Correction (r4, 2026-12-21; review finding R3 of the t1221-2888a9 r2 review; ADDENDUM-A3 sec. 1): the r3 statement
"each change only makes a comparison stricter" is false relative to the r2 floating-point implementation of the
unit rule. Float subtraction can overestimate a difference by more than the former 1e-12 allowance (e.g. 100000.1 vs
100000.0), so r2 rejected some inputs that the sealed rule accepts; and the r3 row-width check moves the short-row
case from NOT-EXECUTED to NOT-REPRODUCED. What r3/r4 preserve is the sealed mathematical rule, not monotonicity
relative to an earlier floating-point implementation.
Revision r4 (task t1221-2888a9 r3; review findings R1-R2 of the t1221-2888a9 r2 review; ADDENDUM-A3 rules 12-13,
additive, non-blind):
  R1  unit_ok(): exact rational arithmetic (fractions.Fraction built from the printed strings) replaces Decimal,
      whose default 28-digit context rounded the subtraction (A3 rule 12). The sealed tolerance is unchanged.
  R2  pilot_item(): malformed_rows() is applied to both complete pilot.csv files before the binding keys are
      selected (A3 rule 13). The value comparison stays restricted to the two preregistered pilot values.
The superseded r3 comparator is kept, hash-pinned, in superseded/compare_r3.py for the discrimination run.
Revision r5 (task t1221-ce8775; review findings R1-R2 of the t1221-2888a9 r3 review; ADDENDUM-A4 rules 14-15,
additive, non-blind):
  R1  phase_status(): a receipt is clean only on affirmative evidence. `killed_at_cap` must be present and the
      Boolean False; `stdout_tail` must be present and a list of strings; `exit` must be present and an int (not a
      bool); `prereg_sha256` must be present and equal the sealed digest, and a missing sealed digest makes no
      receipt clean. A missing or malformed field makes the phase not clean, with a named diagnostic, so every
      dependent item is NOT-EXECUTED (A4 rule 14). r4 read absent fields through r.get() defaults and so treated
      them as clean.
  R2  unit_ok(): the exact evaluation uses decimal.Decimal built from the printed strings, in a local context whose
      precision is sized from the token lengths and with Inexact and Rounded trapped, instead of fractions.Fraction.
      Fraction(str) goes through int(str) and raised ValueError for tokens beyond sys.get_int_max_str_digits()
      (4300 on the recorded interpreter); Decimal(str) has no such limit. The sealed tolerance is unchanged
      (A4 rule 15).
The superseded r4 comparator is kept, hash-pinned, in superseded/compare_r4.py for the discrimination run.
"""
import csv
import decimal
import json
import math
import os
import re
import sys

DATA = "data/lab/b6d/reexec_stage1_2a-t1221-6e3d9b"
REGEN = os.path.join(DATA, "regen")
REF1, REF2 = "data/lab/b6d", "data/lab/b6d/stage2"
RBI, RWT, NR, NE = ("REPRODUCED-BYTE-IDENTICAL", "REPRODUCED-WITHIN-TOLERANCE", "NOT-REPRODUCED", "NOT-EXECUTED")

# PREREG sec. 5 tolerance classes
P_COLS = {"E_tot", "Q_tot", "Omega_tot", "F_ext", "C_tot", "F_raw", "F_tail", "E_psi_kin", "E_psi_grad", "E_int_pot",
          "E_sig_exact", "sbgA", "sbgB", "w_ref", "S1_omega", "S1_C_1d"}
R_COLS = {"solver_res", "max_update", "rho1", "rho2", "res_max", "res_l2", "res_jac_max", "sigma_err_est",
          "b6c_solver_res"}
I_COLS = {"n", "solver_iters", "iters_min", "iters_max", "pilot_final_n"}
E_COLS = {"phase", "source", "job_done", "max_iter", "cap", "kind", "id", "Lrho", "Lz_req", "h", "Nr", "Nz", "Lz_eff",
          "Lr", "z_mid", "R", "zA", "zB", "converged", "solver_conv", "present", "raw_identical", "cfg_identical",
          "grid"}
TOL = {"P": (1e-15, 1e-9), "R": (0.0, 1e-3), "V": (1e-9, 1e-6)}


def fnum(s):
    try:
        x = float(s)
        return x if math.isfinite(x) else None
    except (TypeError, ValueError):
        return None


def cls_ladder(col):
    if col in E_COLS or col.startswith("n_"):
        return "E"
    if col in R_COLS:
        return "R"
    if col in I_COLS:
        return "I"
    return "P"


def cls_diag(col):
    if col in E_COLS or col.startswith("n_"):
        return "E"
    if col in I_COLS:
        return "I"
    return "R"


# r2 (review R3): exact (class E) columns in the derived files = sealed E list (PREREG sec. 5) plus the key
# columns of A1 r2 rule 7 (R0 identifies the row; all_converged is a 0/1 flag like the sealed `converged`).
DERIVED_KEY_E = {"R0", "all_converged"}


def cls_derived(col):
    """S2-verdict / S2-horder: 'numeric class V', except sealed class-E columns and key columns (exact)."""
    if col in E_COLS or col.startswith("n_") or col in DERIVED_KEY_E:
        return "E"
    return "V"


def cls_s1_verdict(col):
    """S1-verdict (PREREG sec. 5): 'numeric `value` class V; `note`, verdict words E'. The other columns (R0, item,
    cap) are key/configuration columns and are exact (cap is in the sealed E list; A1 r2 rule 7)."""
    return "V" if col == "value" else "E"


def within(cl, a, b):
    """True iff cell strings a (regenerated) and b (committed) agree under class cl."""
    if a == b:
        return True
    x, y = fnum(a), fnum(b)
    if cl == "E" or x is None or y is None:
        return False
    if cl == "I":
        return abs(x - y) <= max(2.0, 1e-3 * abs(y))
    ab, rel = TOL[cl]
    return abs(x - y) <= ab + rel * max(abs(x), abs(y))


def read_csv(p):
    with open(p, newline="") as f:
        return list(csv.reader(f))


def malformed_rows(rows, tag, limit=5):
    """r3 (review R1; A2 rule 9): rows whose cell count differs from the header's (before any normalisation)."""
    w = len(rows[0])
    bad = [(i, len(r)) for i, r in enumerate(rows[1:], 1) if len(r) != w]
    return ["malformed row: %s file data row %d has %d cells, header has %d (PREREG sec. 5 N0; ADDENDUM-A2 rule 9)"
            % (tag, i, n, w) for i, n in bad[:limit]] + (
        ["malformed row: %s file has %d malformed rows in total" % (tag, len(bad))] if len(bad) > limit else [])


def csv_item(new, ref, drop=(), cls=cls_ladder, row_filter=None):
    """PREREG N0. Returns (verdict, detail lines)."""
    if not os.path.exists(new):
        return NE, ["regenerated file missing: %s" % new]
    A, B = read_csv(new), read_csv(ref)
    ha, hb = A[0], B[0]
    mal = malformed_rows(A, "regenerated") + malformed_rows(B, "committed")
    if mal:
        return NR, ["regenerated: %s" % new, "committed:   %s" % ref] + mal
    ka = [i for i, c in enumerate(ha) if c not in drop]
    kb = [i for i, c in enumerate(hb) if c not in drop]
    hda, hdb = [ha[i] for i in ka], [hb[i] for i in kb]
    det = ["regenerated: %s" % new, "committed:   %s" % ref, "dropped (timing, PREREG sec. 4): %s" % (list(drop),)]
    if hda != hdb:
        return NR, det + ["header mismatch after normalisation: %s vs %s" % (hda, hdb)]
    ra = [[r[i] for i in ka] for r in A[1:]]
    rb = [[r[i] for i in kb] for r in B[1:]]
    if row_filter is not None:
        ra = [r for r in ra if row_filter(dict(zip(hda, r)))]
        rb = [r for r in rb if row_filter(dict(zip(hdb, r)))]
    det.append("rows: regenerated %d, committed %d; columns compared %d" % (len(ra), len(rb), len(hda)))
    if len(ra) != len(rb):
        return NR, det + ["row count mismatch"]
    if len(ra) == 0:
        return NE, det + ["no rows to compare"]
    diffs, bad = {}, []
    for i, (x, y) in enumerate(zip(ra, rb)):
        for c, a, b in zip(hda, x, y):
            if a != b:
                cl = cls(c)
                ok = within(cl, a, b)
                d = diffs.setdefault(c, [cl, 0, 0.0, 0.0, 0])
                d[1] += 1
                fa, fb = fnum(a), fnum(b)
                if fa is not None and fb is not None:
                    d[2] = max(d[2], abs(fa - fb))
                    d[3] = max(d[3], abs(fa - fb) / max(abs(fa), abs(fb), 1e-300))
                if not ok:
                    d[4] += 1
                    if len(bad) < 10:
                        bad.append("row %d col %s: regenerated %r committed %r (class %s)" % (i + 1, c, a, b, cl))
    ncell = len(ra) * len(hda)
    if not diffs:
        return RBI, det + ["all %d cells identical after normalisation" % ncell]
    det.append("cells differing: %d of %d" % (sum(d[1] for d in diffs.values()), ncell))
    for c, d in sorted(diffs.items()):
        det.append("  column %s class %s: %d differ, max|abs| %.3e, max rel %.3e, out of tolerance %d" % (
            c, d[0], d[1], d[2], d[3], d[4]))
    det += bad
    return (NR if bad else RWT), det


NUM = re.compile(r"[-+]?\d+\.\d+|[-+]?\d+")


def unit_ok(ta, tb):
    """r3 (review R3; A2 rule 11): exact comparison on the printed tokens. True iff |ta - tb| <= one unit of the last
    printed decimal of the committed token tb. Boundary equality is accepted; no float allowance.
    r4 (review R1 of the t1221-2888a9 r2 review; A3 rule 12): the r3 Decimal subtraction ran in the default 28-digit
    context and rounded long tokens. Exact rationals (fractions.Fraction from the printed strings, which NUM restricts
    to [-+]?digits[.digits]) involve no rounding step.
    r5 (review R2 of the t1221-2888a9 r3 review; A4 rule 15): Fraction(str) converts through int(str), which raises
    ValueError beyond sys.get_int_max_str_digits(). Decimal(str) is exact and has no such limit. The subtraction runs
    in a local context with precision len(ta) + len(tb) + 3, which exceeds the digit count of any exact difference
    of two NUM tokens, and with Inexact and Rounded trapped, so any rounding would raise instead of passing."""
    for t in (ta, tb):
        if not NUM.fullmatch(t):
            raise ValueError("not a NUM token: %r" % (t[:40],))
    dec = len(tb.split(".")[1]) if "." in tb else 0
    with decimal.localcontext() as ctx:
        ctx.prec = len(ta) + len(tb) + 3
        ctx.Emax, ctx.Emin = decimal.MAX_EMAX, decimal.MIN_EMIN
        ctx.traps[decimal.Inexact] = ctx.traps[decimal.Rounded] = True
        diff = abs(decimal.Decimal(ta) - decimal.Decimal(tb))
        return diff <= decimal.Decimal(1).scaleb(-dec)


def text_lines_item(la, lb):
    """Line-by-line: skeleton exact, each numeric token within one unit of its last printed decimal.
    r3 (review R2; A2 rule 10): the skeleton is the ordered list of non-numeric segments (re.split on the numeric-token
    pattern), compared exactly; token counts are compared explicitly before pairing."""
    if la == lb:
        return RBI, ["%d lines identical (line content; line terminators not compared)" % len(la)]
    if len(la) != len(lb):
        return NR, ["line count %d vs %d" % (len(la), len(lb))]
    det, bad, nd = [], [], 0
    for i, (a, b) in enumerate(zip(la, lb)):
        if a == b:
            continue
        nd += 1
        ta_l, tb_l = NUM.findall(a), NUM.findall(b)
        if len(ta_l) != len(tb_l):
            bad.append("line %d numeric token count differs: %d vs %d: %r vs %r" % (i + 1, len(ta_l), len(tb_l), a, b))
            continue
        if NUM.split(a) != NUM.split(b):
            bad.append("line %d skeleton differs (non-numeric segments): %r vs %r" % (i + 1, a, b)); continue
        for ta, tb in zip(ta_l, tb_l):
            if ta == tb:
                continue
            if not unit_ok(ta, tb):
                bad.append("line %d token %s vs %s exceeds one unit of last decimal (exact decimal arithmetic)" % (
                    i + 1, ta, tb))
    det.append("lines differing: %d of %d" % (nd, len(la)))
    return (NR if bad else RWT), det + bad[:10]


def summary_item(new, ref):
    if not os.path.exists(new):
        return NE, ["regenerated file missing"]
    if open(new, "rb").read() == open(ref, "rb").read():
        return RBI, ["summary.txt byte-identical (%d bytes)" % os.path.getsize(ref)]
    # r2 (review R4): raw bytes differ, so only the sealed fallback applies; it can never yield BYTE-IDENTICAL.
    det = ["raw bytes differ (%d vs %d bytes); sealed line-by-line fallback applied" % (
        os.path.getsize(new), os.path.getsize(ref))]
    v, d2 = text_lines_item(open(new, newline="").read().splitlines(), open(ref, newline="").read().splitlines())
    if v == RBI:
        return RWT, det + d2 + ["every line identical but raw bytes differ (line terminators or trailing bytes): "
                                "REPRODUCED-WITHIN-TOLERANCE, not BYTE-IDENTICAL"]
    return v, det + d2


def noflip_lines(p):
    L = open(p).read().splitlines()
    i0 = next(i for i, l in enumerate(L) if l.startswith("(ii)"))
    i1 = next(i for i, l in enumerate(L) if l.startswith("(iii)"))
    return [l for l in L[i0:i1] if "flip" in l.lower()]


def noflip_item(new, ref):
    if not os.path.exists(new):
        return NE, ["regenerated summary missing"]
    la, lb = noflip_lines(new), noflip_lines(ref)
    v, det = text_lines_item(la, lb)
    n_nf = sum(1 for l in lb if "no-flip" in l)
    return v, ["%d capped->converged lines compared (%d no-flip, %d FLIP in committed)" % (
        len(lb), n_nf, len(lb) - n_nf)] + det


# ---------------- X-bound recomputation (formulas of run_stage2.py Q(), PREREG sec. 5 S2-Xbounds)
BINDING = ["G_ref", "G_h32", "G_h16", "G_r80"]
R0S = [24, 30, 36]
BOUND = {"X1": 1.0, "X2": 1.1, "X3": 1.9}
NREF = 1000000


def tail(R, Lr, C):
    a = 0.25 * R * R
    w0 = Lr * Lr + a
    return 0.5 * math.pi * ((2 * C * C) * a / (w0 * w0) - (2 * C) ** 2 / w0)


def xbounds(ladder):
    rows = list(csv.DictReader(open(ladder)))
    sols = {(r["S1_omega"], r["S1_C_1d"]) for r in rows}
    assert len(sols) == 1
    om, C = map(float, next(iter(sols)))
    idx = {(r["id"], r["kind"], float(r["R"]), int(r["cap"])): r for r in rows}
    res = {}
    for k, Bk in BOUND.items():
        worst, conv_all, cells = None, True, 0
        for g in BINDING:
            for R0 in R0S:
                s0 = idx.get((g, "single0", 0.0, NREF))
                rs = {R: idx.get((g, "two", float(R), NREF)) for R in (R0 - 1, R0, R0 + 1)}
                if s0 is None or any(v is None for v in rs.values()):
                    conv_all = False; continue
                sol = [s0] + list(rs.values())
                conv_all &= all(int(s["converged"]) == 1 for s in sol)
                E1, Q1 = float(s0["E_tot"]), float(s0["Q_tot"])
                EQ = lambda R: (float(rs[R]["E_tot"]) - 2 * E1) - (1.0 - C / R) * om * (float(rs[R]["Q_tot"]) - 2 * Q1)
                c = rs[R0]
                Fc, Fr, Lr = float(c["F_ext"]), float(c["F_raw"]), float(c["Lr"])
                FN = -(E1 * E1) / (4 * math.pi * R0 * R0)
                X = {"X1": Fc / FN, "X2": Fr / (tail(R0, 0.0, C) - tail(R0, Lr, C)),
                     "X3": (-(EQ(R0 + 1) - EQ(R0 - 1)) / 2.0) / Fc}[k]
                v = abs(100 * (X - 1))
                cells += 1
                if worst is None or v > worst[0]:
                    worst = (v, g, R0)
        if not conv_all or cells != 12:
            verdict = "NOT-DETERMINED"
        else:
            verdict = "BOUND-HOLDS" if worst[0] <= Bk else "BOUND-EXCEEDED"
        res[k] = dict(verdict=verdict, max_pct=worst[0], grid=worst[1], R0=worst[2], margin_pp=Bk - worst[0],
                      cells=cells, all_converged=conv_all)
    return res


SUMRE = re.compile(r"^\s+(X\d) bound ([\d.]+)%: (\S+) \| max over converged cells ([\d.]+)% at (\S+) R0=(\d+) \| "
                   r"margin ([\d.]+) pp")


def summary_bounds(p):
    out = {}
    for l in open(p):
        m = SUMRE.match(l)
        if m:
            out[m.group(1)] = dict(verdict=m.group(3), max_pct=m.group(4), grid=m.group(5), R0=int(m.group(6)),
                                   margin=m.group(7))
    return out


def xbounds_item(new_ladder, ref_ladder, ref_summary):
    if not os.path.exists(new_ladder):
        return NE, ["regenerated ladder missing"]
    mal = malformed_rows(read_csv(new_ladder), "regenerated ladder") + malformed_rows(read_csv(ref_ladder),
                                                                                       "committed ladder")
    if mal:
        return NR, mal
    xn, xr, sb = xbounds(new_ladder), xbounds(ref_ladder), summary_bounds(ref_summary)
    det, bad = [], []
    for k in ("X1", "X2", "X3"):
        n, r, s = xn[k], xr[k], sb[k]
        dm = abs(n["margin_pp"] - r["margin_pp"])
        det.append("%s: regenerated %s max %.10f%% at %s R0=%d margin %.10f pp | committed-ladder recompute margin "
                   "%.10f pp | committed summary %s max %s%% at %s R0=%d margin %s pp | |d margin| %.3e pp" % (
                       k, n["verdict"], n["max_pct"], n["grid"], n["R0"], n["margin_pp"], r["margin_pp"],
                       s["verdict"], s["max_pct"], s["grid"], s["R0"], s["margin"], dm))
        if n["verdict"] != s["verdict"]:
            bad.append("%s verdict %s != committed %s" % (k, n["verdict"], s["verdict"]))
        if (n["grid"], n["R0"]) != (s["grid"], s["R0"]):
            bad.append("%s maximising cell differs" % k)
        if dm > 1e-6:
            bad.append("%s margin differs by %.3e pp > 1e-6 pp" % (k, dm))
        if "%.4f" % n["margin_pp"] != s["margin"]:
            bad.append("%s regenerated margin %.4f != committed printed %s" % (k, n["margin_pp"], s["margin"]))
        if r["verdict"] != s["verdict"] or "%.4f" % r["margin_pp"] != s["margin"]:
            bad.append("%s recomputation on the committed ladder does not reproduce committed summary "
                       "(comparison code check)" % k)
    if bad:
        return NR, det + bad
    exact = all(xn[k]["margin_pp"] == xr[k]["margin_pp"] for k in xn)
    return (RBI if exact else RWT), det + ["margins %s between regenerated and committed-ladder recomputations" % (
        "bit-identical" if exact else "within 1e-6 pp")]


def pilot_item(new, ref):
    if not os.path.exists(new):
        return NE, ["regenerated pilot.csv missing"]
    keys = ("pilot_final_n", "pilot_final_converged")
    A, B = read_csv(new), read_csv(ref)
    # r2 (review R2): N0 row count and order on the selected binding rows, checked before any value comparison.
    det, bad = [], []
    if A[:1] != B[:1]:
        return NR, ["pilot.csv header mismatch: %s vs %s" % (A[:1], B[:1])]
    # r4 (review R2 of the t1221-2888a9 r2 review; A3 rule 13): every data row of both complete files is
    # width-checked before the binding keys are selected; the value comparison stays restricted to the two keys.
    mal = malformed_rows(A, "regenerated pilot.csv") + malformed_rows(B, "committed pilot.csv")
    if mal:
        return NR, ["structural check of the complete pilot.csv files failed (ADDENDUM-A3 rule 13)"] + mal
    sa = [r for r in A[1:] if r and r[0] in keys]
    sb = [r for r in B[1:] if r and r[0] in keys]
    for tag, sel in (("regenerated", sa), ("committed", sb)):
        for k in keys:
            m = sum(1 for r in sel if r[0] == k)
            if m != 1:
                bad.append("%s pilot.csv has %d rows for binding key %s (exactly 1 required): duplicate or missing "
                           "binding pilot row" % (tag, m, k))
        if any(len(r) != 2 for r in sel):
            bad.append("%s pilot.csv binding row cell counts %s (2 required)" % (tag, [len(r) for r in sel]))
    if not bad and [r[0] for r in sa] != [r[0] for r in sb]:
        bad.append("binding pilot row order differs: regenerated %s vs committed %s" % (
            [r[0] for r in sa], [r[0] for r in sb]))
    if bad:
        return NR, ["binding-row structure check failed (N0 row count/order)"] + bad
    det.append("binding rows: each key exactly once in both files, same order %s" % ([r[0] for r in sa],))
    a = {r[0]: r[1] for r in sa}
    b = {r[0]: r[1] for r in sb}
    for k, cl in (("pilot_final_n", "I"), ("pilot_final_converged", "E")):
        det.append("%s: regenerated %s committed %s" % (k, a.get(k), b.get(k)))
        if a.get(k) != b.get(k) and not within(cl, a.get(k), b.get(k)):
            bad.append(k)
    if bad:
        return NR, det + ["out of tolerance: %s" % bad]
    same = all(a.get(k) == b.get(k) for k in ("pilot_final_n", "pilot_final_converged"))
    return (RBI if same else RWT), det


def runs():
    p = os.path.join(DATA, "runs.json")
    return json.load(open(p)) if os.path.exists(p) else []


# ---------------- Operational coverage (revision r1, task t1221-2888a9; ADDENDUM-A1.md, additive, non-blind)
# r0 gated items on a subset of phases only (review finding R2). r1 tracks every producing phase transitively.
PREREG_PATH = "research/track-b/B6d-two-body-solver-control/reexec-stage1-2a-t1221-6e3d9b/PREREG.md"
S1_ALL = ["build", "reguard", "pilot", "ladder --nref 1000000 --r0 30,36", "collect", "analyze"]
S2_BIND_LADDERS = ["ladder " + c for c in ("h32", "h16_24", "h16_30", "h16_36", "r80", "ref_24")]
S2_SEC_LADDERS = ["ladder r52", "ladder z60"]
S2_UP = ["build", "gate", "collect", "pilot"]
S2_ALL = S2_UP + S2_BIND_LADDERS + S2_SEC_LADDERS + ["collect#2", "analyze", "diag"]
# (family, transitive dependency set, file-writing phase, row partition) per binding item (A1 rule 1)
S1_ROWPHASE = {"reguard": "reguard", "pilot": "pilot", "ladder": "ladder --nref 1000000 --r0 30,36"}


def s2_rowphase(src):
    if src == "stage1_ladder":
        return "collect#2"          # committed stage-1 input rows, copied by collect (PREREG sec. 3)
    if src == "stage2_pilot":
        return "pilot"
    if src.startswith("stage2_ladder_"):
        return "ladder " + src[len("stage2_ladder_"):]
    return None                     # unknown source: never attributable to an executed phase


DEPS = {
    "S1-reguard": ("s1", ["build", "reguard", "collect"], "collect", None),
    "S1-ladder": ("s1", ["build", "reguard", "pilot", "ladder --nref 1000000 --r0 30,36", "collect"], "collect",
                  lambda d: S1_ROWPHASE.get(d.get("phase"))),
    "S1-verdict": ("s1", S1_ALL, "analyze", None),
    "S2-gate": ("s2", ["build", "gate", "collect"], "collect", None),
    "S2-pilot": ("s2", S2_UP, "pilot", None),
    "S2-ladder": ("s2", S2_UP + S2_BIND_LADDERS + S2_SEC_LADDERS + ["collect#2"], "collect#2",
                  lambda d: s2_rowphase(d.get("source", ""))),
    "S2-verdict": ("s2", S2_ALL[:-1], "analyze", None),
    "S2-horder": ("s2", S2_ALL[:-1], "analyze", None),
    "S2-summary": ("s2", S2_ALL[:-1], "analyze", None),
    "S2-noflip": ("s2", S2_ALL[:-1], "analyze", None),
    "S2-diagnostics": ("s2", S2_ALL, "diag", None),
    "S2-Xbounds": ("s2", S2_UP + S2_BIND_LADDERS + ["collect#2"], "collect#2", None),
    "S2-secondary": ("s2", S2_UP + S2_SEC_LADDERS + ["collect#2"], "collect#2",
                     lambda d: s2_rowphase(d.get("source", ""))),
}


def sealed_hash():
    p = PREREG_PATH.replace("PREREG.md", "PREREG.sha256.txt")
    return open(p).read().split()[0] if os.path.exists(p) else None


def phase_status(R, fam, label, want_hash):
    """A1 rule 2: (clean?, reason) for one phase receipt.
    r5 (review R1 of the t1221-2888a9 r3 review; A4 rule 14): clean only on affirmative evidence. Every field that
    A1 rule 2 tests must be present with the expected type; absence or a malformed value is never read as clean."""
    recs = [r for r in R if isinstance(r, dict) and r.get("family") == fam and r.get("phase") == label]
    if not recs:
        return False, "no receipt"
    if len(recs) > 1:
        return False, "duplicate receipts"
    r = recs[0]
    for k in ("killed_at_cap", "stdout_tail", "exit", "prereg_sha256"):
        if k not in r:
            return False, "receipt field %s missing (ADDENDUM-A4 rule 14)" % k
    if r["killed_at_cap"] is True:
        return False, "killed at cap"
    if r["killed_at_cap"] is not False:
        return False, "receipt field killed_at_cap malformed: %r, Boolean false required (ADDENDUM-A4 rule 14)" % (
            r["killed_at_cap"],)
    tl = r["stdout_tail"]
    if not isinstance(tl, list) or not all(isinstance(l, str) for l in tl):
        return False, "receipt field stdout_tail malformed: %s, list of strings required (ADDENDUM-A4 rule 14)" % (
            type(tl).__name__,)
    if any("SKIP" in l for l in tl):
        return False, "driver reported SKIP"
    if want_hash is None:
        return False, "sealed prereg digest unavailable (ADDENDUM-A4 rule 14)"
    if r["prereg_sha256"] != want_hash:
        return False, "receipt prereg hash differs from sealed hash"
    ex = r["exit"]
    if type(ex) is not int:
        return False, "receipt field exit malformed: %r, integer required (ADDENDUM-A4 rule 14)" % (ex,)
    # PREREG sec. 3: a stage-1 pilot NO-GO exit (driver run_b6d.py returns 7) does not stop the plan
    if fam == "s1" and label == "pilot" and ex == 7:
        return True, "NO-GO exit 7 (PREREG sec. 3)"
    if ex != 0:
        return False, "exit %r" % (ex,)
    return True, "exit 0"


def governing(vs):
    if NR in vs:
        return NR
    if NE in vs:
        return NE
    if RWT in vs:
        return RWT
    return RBI


def item_comparisons(regen1, regen2):
    """The sealed comparisons (PREREG sec. 5), unchanged from r0: item -> (thunk, sealed row filter)."""
    j = os.path.join
    sec = lambda r: r["id"] in ("G_r52", "G_z60")
    return {
        "S1-reguard": (lambda f=None: csv_item(j(regen1, "reguard.csv"), j(REF1, "reguard.csv"), drop=("wall_s",)),
                       None),
        "S1-ladder": (lambda f=None: csv_item(j(regen1, "ladder.csv"), j(REF1, "ladder.csv"), drop=("wall_s",),
                                              row_filter=f), None),
        "S1-verdict": (lambda f=None: csv_item(j(regen1, "verdict.csv"), j(REF1, "verdict.csv"), cls=cls_s1_verdict),
                       None),
        "S2-gate": (lambda f=None: csv_item(j(regen2, "gate.csv"), j(REF2, "gate.csv"), drop=("attempt",)), None),
        "S2-pilot": (lambda f=None: pilot_item(j(regen2, "pilot.csv"), j(REF2, "pilot.csv")), None),
        "S2-ladder": (lambda f=None: csv_item(j(regen2, "ladder.csv"), j(REF2, "ladder.csv"), drop=("wall_s",),
                                              row_filter=f), None),
        "S2-verdict": (lambda f=None: csv_item(j(regen2, "verdict.csv"), j(REF2, "verdict.csv"), cls=cls_derived),
                       None),
        "S2-horder": (lambda f=None: csv_item(j(regen2, "horder.csv"), j(REF2, "horder.csv"), cls=cls_derived),
                      None),
        "S2-diagnostics": (lambda f=None: csv_item(j(regen2, "diagnostics.csv"), j(REF2, "diagnostics.csv"),
                                                   drop=("wall_s_max",), cls=cls_diag), None),
        "S2-summary": (lambda f=None: summary_item(j(regen2, "summary.txt"), j(REF2, "summary.txt")), None),
        "S2-Xbounds": (lambda f=None: xbounds_item(j(regen2, "ladder.csv"), j(REF2, "ladder.csv"),
                                                   j(REF2, "summary.txt")), None),
        "S2-noflip": (lambda f=None: noflip_item(j(regen2, "summary.txt"), j(REF2, "summary.txt")), None),
        "S2-secondary": (lambda f=None: csv_item(j(regen2, "ladder.csv"), j(REF2, "ladder.csv"), drop=("wall_s",),
                                                 row_filter=f or sec), sec),
    }


ITEMS = ["S1-reguard", "S1-ladder", "S1-verdict", "S2-gate", "S2-pilot", "S2-ladder", "S2-verdict", "S2-horder",
         "S2-diagnostics", "S2-summary", "S2-Xbounds", "S2-noflip", "S2-secondary"]


def classify(item, thunk, sealed_filter, R, want_hash):
    """A1 rules 3-5. Coverage is classified BEFORE comparing; the comparison itself is the sealed one."""
    fam, deps, writer, rowphase = DEPS[item]
    st = {p: phase_status(R, fam, p, want_hash) for p in deps}
    missing = ["%s (%s)" % (p, st[p][1]) for p in deps if not st[p][0]]
    try:
        if not missing:
            v, det = thunk()
            return v, ["coverage complete: %d producing phases clean (%s)" % (len(deps), ", ".join(deps))] + det
        head = ["coverage incomplete (ADDENDUM-A1 rule 3): %s" % "; ".join(missing)]
        if item == "S2-secondary" and any(not st[p][0] for p in S2_SEC_LADDERS):
            # r2 (review R1): the explicit PREREG sec. 5 S2-secondary rule is not overridden (A1 r2 rule 4a).
            return NE, head + ["PREREG sec. 5 S2-secondary rule: a secondary ladder phase did not run -> "
                               "NOT-EXECUTED (ADDENDUM-A1 rule 4 not applied; rule 4a)"]
        if rowphase is None or not st[writer][0]:
            return NE, head + ["item not compared: non-partitionable item or file-writing phase '%s' not clean"
                               % writer]
        ok_phases = {p for p in deps if st[p][0]}

        def executed(d):
            return rowphase(d) in ok_phases and (sealed_filter is None or sealed_filter(d))
        v, det = thunk(executed)
        det = head + ["executed-row subset compared with the sealed rules (ADDENDUM-A1 rule 4)"] + det
        if v == NR:
            return NR, det + ["genuine mismatch in rows of cleanly executed phases (ADDENDUM-A1 rule 4)"]
        return NE, det + ["executed-row subset agrees; item NOT-EXECUTED because coverage is incomplete"]
    except Exception as e:  # noqa: BLE001  operational failure is never a scientific verdict (A1 rule 5)
        return NE, ["comparison raised %s: %s (ADDENDUM-A1 rule 5)" % (type(e).__name__, e)]


def evaluate(regen1, regen2, runs_list=None, want_hash="sealed"):
    """Returns list of (family, item, binding, verdict, detail lines). r1: dependency-tracked coverage (A1)."""
    R = runs() if runs_list is None else runs_list
    if want_hash == "sealed":
        want_hash = sealed_hash()
    comps = item_comparisons(regen1, regen2)
    out = []
    for item in ITEMS:
        thunk, sf = comps[item]
        v, det = classify(item, thunk, sf, R, want_hash)
        out.append(("stage1" if item.startswith("S1") else "stage2a", item, True, v, det))
    for fam, reg, ref in (("stage1", regen1, REF1), ("stage2a", regen2, REF2)):
        out.append((fam, "S%s-timing" % fam[5], False, "DESCRIPTIVE", timing_desc(fam, reg, ref, R)))
    return out


def _dict_rows(p):
    return {r[0]: r[1] for r in read_csv(p)[1:] if len(r) >= 2} if os.path.exists(p) else {}


def timing_desc(fam, reg, ref, R=None):
    """Descriptive only; tolerates missing files (r1, review finding R2)."""
    det = ["descriptive only (PREREG sec. 4/5); never enters a verdict"]
    for r in (runs() if R is None else R):
        if r.get("family") == ("s1" if fam == "stage1" else "s2"):
            det.append("phase %-36s exit %s wall %6.1f s left_min %s" % (r.get("phase"), r.get("exit"),
                                                                       float(r.get("wall_s") or 0.0),
                                                                       r.get("invocation_left_min") or "-"))
    p = os.path.join(reg, "timing.csv")
    if not os.path.exists(p):
        return det + ["regenerated timing.csv missing (descriptive gap only)"]
    rows = list(csv.DictReader(open(p)))
    if fam == "stage1":
        for r in rows:
            if r.get("phase") == "pilot_gate" and r.get("job") in ("decision", "N_ref", "tau_s_per_iter", "u_20000",
                                                                    "rho1_20000"):
                det.append("regenerated pilot_gate %s = %s" % (r["job"], r.get("wall_s")))
        rp = os.path.join(ref, "timing.csv")
        for r in (csv.DictReader(open(rp)) if os.path.exists(rp) else []):
            if r.get("phase") == "pilot_gate" and r.get("job") in ("decision", "u_20000", "rho1_20000"):
                det.append("committed   pilot_gate %s = %s" % (r["job"], r.get("wall_s")))
    else:
        tot = [r for r in rows if r.get("phase") == "TOTAL"]
        det.append("regenerated compute total: %s s" % (tot[0].get("wall_s") if tot else "NA"))
        pa, pb = _dict_rows(os.path.join(reg, "pilot.csv")), _dict_rows(os.path.join(ref, "pilot.csv"))
        if not pa:
            det.append("regenerated pilot.csv missing (descriptive gap only)")
        for k in ("pilot_wall_s_tp", "T_proj_s", "decision"):
            det.append("pilot %s: regenerated %s committed %s" % (k, pa.get(k), pb.get(k)))
    return det


def main():
    res = evaluate(os.path.join(REGEN, "stage1"), os.path.join(REGEN, "stage2"))
    rows = []
    for fam, item, binding, v, det in res:
        with open(os.path.join(DATA, "cmp_%s.txt" % item), "w") as f:
            f.write("%s (%s, %s): %s\n" % (item, fam, "binding" if binding else "descriptive", v))
            f.write("\n".join(det) + "\n")
        rows.append(dict(family=fam, item=item, binding=int(binding), verdict=v, detail=det[-1][:200]))
    for fam in ("stage1", "stage2a"):
        g = governing([r["verdict"] for r in rows if r["family"] == fam and r["binding"]])
        rows.append(dict(family=fam, item="GOVERNING", binding=1, verdict=g,
                         detail="ordered rule PREREG sec. 6 over binding items"))
    with open(os.path.join(DATA, "verdicts.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["family", "item", "binding", "verdict", "detail"], lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow(r)
    for r in rows:
        print("%-8s %-15s %s %s" % (r["family"], r["item"], r["binding"], r["verdict"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
