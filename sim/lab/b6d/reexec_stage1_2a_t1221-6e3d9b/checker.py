#!/usr/bin/env python3
"""Checker for the B6d stage-1/2a re-execution record (task t1221-2888a9, continuing t1221-6e3d9b).

Standard library only. Run from the repository root with python3 -I. Writes:
  data/lab/b6d/reexec_stage1_2a-t1221-6e3d9b/checker_log.txt   (hash checks, negative controls, gap controls)
  data/lab/b6d/reexec_stage1_2a-t1221-6e3d9b/coverage.csv      (B6D-01 ... B6D-12 coverage map)
Perturbed copies live only in $LAB_SCRATCH/reexec12a_t1221/checker/. Exit 0 iff every check behaves as stated.

Sections
  H  sealed PREREG.md and ADDENDUM-A1..A4 hashes; verdicts.csv on disk equals a fresh evaluation
  N  negative controls: one mutated binding field per binding item (13) plus row/header mutations; each must give
     the item NOT-REPRODUCED, the family GOVERNING NOT-REPRODUCED, and a named diagnostic in the item detail
  G  operational-gap controls (review finding R2; ADDENDUM-A1 rules 1-5)
  X  (r2) controls for review findings R1-R4 of the t1221-2888a9 r0 review: mixed secondary gap, duplicate and
     reordered binding pilot rows, class-E fields changed inside the class-V tolerance, CRLF summary.txt
  Y  (r3) controls for review findings R1-R3 of the t1221-2888a9 r1 review: extra/short CSV cells, missing or
     placeholder numeric tokens in summary.txt, exact decimal boundary (ADDENDUM-A2 rules 9-11)
  Z  (r4) controls for review findings R1-R3 of the t1221-2888a9 r2 review: unit-rule tokens longer than the
     28-digit Decimal context on both sides of the boundary, a malformed nonbinding pilot.csv row (extra or missing
     cell), and the exact boundary at large magnitude that the r2 float implementation rejected (ADDENDUM-A3)
  W  (r5) controls for review findings R1-R2 of the t1221-2888a9 r3 review: receipts with a missing or malformed
     killed_at_cap / stdout_tail / exit / prereg_sha256 field, an unavailable sealed digest, unit-rule tokens beyond
     the interpreter's int-string digit limit, and a seeded cross-check of unit_ok against fractions.Fraction
     (ADDENDUM-A4 rules 14-15); W0 re-renders every cmp_*.txt of the complete records byte for byte
  M  register coverage map: each numeric/label token of B6D-01 ... B6D-12 located in a reproduced binding field,
     derived from reproduced fields (observed match outside the binding rules), or not covered
"""
import copy
import csv
import hashlib
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compare as C  # noqa: E402

RES = "research/track-b/B6d-two-body-solver-control/reexec-stage1-2a-t1221-6e3d9b"
SCR = os.path.join(os.environ.get("LAB_SCRATCH", "data/lab/scratch"), "reexec12a_t1221", "checker")
R1, R2 = os.path.join(C.REGEN, "stage1"), os.path.join(C.REGEN, "stage2")
L, OK = [], [True]


def rec(name, ok, info):
    OK[0] &= bool(ok)
    L.append("%s  %s" % ("PASS" if ok else "FAIL", name))
    L.append("      " + info)


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def fresh(tag):
    d = os.path.join(SCR, tag)
    if os.path.exists(d):
        shutil.rmtree(d)
    shutil.copytree(R1, os.path.join(d, "stage1"))
    shutil.copytree(R2, os.path.join(d, "stage2"))
    return os.path.join(d, "stage1"), os.path.join(d, "stage2")


def mutate_csv(p, match, col, fn):
    rows = list(csv.reader(open(p, newline="")))
    h, hit = rows[0], 0
    for r in rows[1:]:
        if match(dict(zip(h, r))):
            r[h.index(col)] = fn(r[h.index(col)])
            hit += 1
    assert hit == 1, (p, col, hit)
    with open(p, "w", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows(rows)


def drop_rows(p, match):
    rows = list(csv.reader(open(p, newline="")))
    h = rows[0]
    keep = [rows[0]] + [r for r in rows[1:] if not match(dict(zip(h, r)))]
    with open(p, "w", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows(keep)
    return len(rows) - len(keep)


def ev(r1, r2, R=None):
    res = C.evaluate(r1, r2, runs_list=C.runs() if R is None else R)
    items = {it: (v, det) for fam, it, b, v, det in res if b}
    gov = {fam: C.governing([v for f2, it, b, v, d in res if b and f2 == fam]) for fam in ("stage1", "stage2a")}
    return items, gov


def section_h():
    L.append("== H: sealed hashes and on-disk verdicts")
    for f in ("PREREG", "ADDENDUM-A1", "ADDENDUM-A2", "ADDENDUM-A3", "ADDENDUM-A4"):
        want = open(os.path.join(RES, f + ".sha256.txt")).read().split()[0]
        got = sha(os.path.join(RES, f + ".md"))
        rec("H %s.md sha256 equals %s.sha256.txt" % (f, f), got == want, "sha256 %s" % got)
    rec("H PREREG sealed digest is the d0201398... digest carried by all 21 receipts",
        all(r.get("prereg_sha256") == C.sealed_hash() for r in C.runs()) and len(C.runs()) == 21,
        "receipts %d" % len(C.runs()))
    items, gov = ev(R1, R2)
    disk = {(r["family"], r["item"]): r["verdict"] for r in csv.DictReader(open(os.path.join(C.DATA, "verdicts.csv")))}
    same = all(disk.get(("stage1" if k.startswith("S1") else "stage2a", k)) == v for k, (v, _) in items.items()) and \
        all(disk.get((fam, "GOVERNING")) == g for fam, g in gov.items())
    rec("H fresh evaluation equals verdicts.csv on disk", same, "governing %s" % gov)
    rec("H both governing verdicts REPRODUCED-BYTE-IDENTICAL", set(gov.values()) == {C.RBI}, str(gov))


def section_n():
    L.append("== N: negative controls (mutated binding fields); expect item NOT-REPRODUCED + named diagnostic")
    two = lambda g, R, cap="1000000": (lambda d: d.get("id") == g and d.get("kind") == "two" and
                                       float(d.get("R")) == R and d.get("cap") == cap)
    s1two = lambda R: (lambda d: d["phase"] == "ladder" and d["kind"] == "two" and float(d["R"]) == R and
                       d["cap"] == "1000000")
    rel = lambda f: (lambda s: "%.15e" % (float(s) * f))
    cases = [
        ("N01", "S1-reguard", "stage1", "reguard.csv", lambda d: d["kind"] == "two" and float(d["R"]) == 30.0,
         "solver_iters", lambda s: str(int(s) + 50), "solver_iters"),
        ("N02", "S1-ladder", "stage1", "ladder.csv", s1two(30.0), "F_ext", rel(1 + 1e-6), "F_ext"),
        ("N03", "S1-verdict", "stage1", "verdict.csv", lambda d: d["R0"] == "overall", "value",
         lambda s: "CAP-NEGLIGIBLE", "value"),
        ("N04", "S2-gate", "stage2", "gate.csv", None, "identical", lambda s: "0" if s == "1" else "1", "identical"),
        ("N05", "S2-pilot", "stage2", "pilot.csv", lambda d: d["key"] == "pilot_final_n", "value",
         lambda s: str(int(s) + 100), "pilot_final_n"),
        ("N06", "S2-ladder", "stage2", "ladder.csv", two("G_h32", 36.0), "F_ext", rel(1 + 1e-5), "F_ext"),
        ("N07", "S2-verdict", "stage2", "verdict.csv",
         lambda d: d["section"] == "bound" and d["grid"] == "G_h32" and d["R0"] == "36" and d["item"] == "X3",
         "margin_pp", rel(1 + 1e-3), "margin_pp"),
        ("N08", "S2-horder", "stage2", "horder.csv", lambda d: d["quantity"] == "E_int_Q" and d["R0"] == "24",
         "converged_p", rel(1 + 1e-3), "converged_p"),
        ("N09", "S2-diagnostics", "stage2", "diagnostics.csv",
         lambda d: d["grid"] == "G_ref" and d["cap"] == "1000000", "n_converged", lambda s: "9", "n_converged"),
        ("N10", "S2-secondary", "stage2", "ladder.csv", two("G_r52", 36.0), "F_ext", rel(1 + 1e-6), "F_ext"),
    ]
    for cid, item, sub, fn, match, col, f, diag in cases:
        r1, r2 = fresh(cid)
        p = os.path.join(r1 if sub == "stage1" else r2, fn)
        if fn == "pilot.csv":  # key/value layout: header row then (key, value)
            rows = list(csv.reader(open(p, newline="")))
            for r in rows[1:]:
                if r[0] == "pilot_final_n":
                    r[1] = f(r[1])
            with open(p, "w", newline="") as fh:
                csv.writer(fh, lineterminator="\n").writerows(rows)
        elif match is None:
            rows = list(csv.reader(open(p, newline="")))
            i = rows[0].index(col)
            rows[1][i] = f(rows[1][i])
            with open(p, "w", newline="") as fh:
                csv.writer(fh, lineterminator="\n").writerows(rows)
        else:
            mutate_csv(p, match, col, f)
        items, gov = ev(r1, r2)
        v, det = items[item]
        fam = "stage1" if item.startswith("S1") else "stage2a"
        named = any(diag in l for l in det)
        rec("%s %s: %s %s mutated -> %s" % (cid, item, fn, col, item), v == C.NR and gov[fam] == C.NR and named,
            "item %s, governing %s, diagnostic names '%s': %s | %s" % (v, gov[fam], diag, named,
                                                                       [l for l in det if diag in l][:1]))
    # textual items
    for cid, item, old, new, diag in (("N11", "S2-summary", "margin 0.0082 pp", "margin 0.0092 pp", "line"),
                                      ("N12", "S2-noflip", None, None, "line")):
        r1, r2 = fresh(cid)
        p = os.path.join(r2, "summary.txt")
        t = open(p).read()
        if item == "S2-summary":
            assert t.count(old) == 1
            t = t.replace(old, new)
        else:
            ls = t.splitlines(True)
            k = next(i for i, l in enumerate(ls) if l.startswith("  c    G_h32            R0=36 no-flip"))
            ls[k] = ls[k].replace("no-flip", "FLIP")
            t = "".join(ls)
        open(p, "w").write(t)
        items, gov = ev(r1, r2)
        v, det = items[item]
        named = any(diag in l and ("skeleton" in l or "exceeds" in l) for l in det)
        rec("%s %s: summary.txt token mutated -> %s" % (cid, item, item),
            v == C.NR and gov["stage2a"] == C.NR and named, "item %s, governing %s, diagnostic: %s" % (
                v, gov["stage2a"], [l for l in det if diag in l][:1]))
    # X-bounds (same mutation as N06, checked on the S2-Xbounds item)
    r1, r2 = fresh("N13")
    mutate_csv(os.path.join(r2, "ladder.csv"), two("G_h32", 36.0), "F_ext", rel(1 + 1e-5))
    items, gov = ev(r1, r2)
    v, det = items["S2-Xbounds"]
    named = any("X3 margin differs" in l for l in det)
    rec("N13 S2-Xbounds: X3-maximising cell F_ext x(1+1e-5) -> S2-Xbounds", v == C.NR and named,
        "item %s; diagnostic: %s" % (v, [l for l in det if "X3 margin" in l][:1]))
    # structural mutations
    r1, r2 = fresh("N14")
    n = drop_rows(os.path.join(r1, "ladder.csv"), s1two(36.0))
    items, gov = ev(r1, r2)
    v, det = items["S1-ladder"]
    rec("N14 S1-ladder: one row deleted -> row count mismatch", v == C.NR and "row count mismatch" in det,
        "rows deleted %d; item %s; governing %s" % (n, v, gov["stage1"]))
    r1, r2 = fresh("N15")
    p = os.path.join(r2, "gate.csv")
    rows = list(csv.reader(open(p, newline="")))
    rows[0][rows[0].index("mismatch")] = "mismatch_renamed"
    with open(p, "w", newline="") as fh:
        csv.writer(fh, lineterminator="\n").writerows(rows)
    items, gov = ev(r1, r2)
    v, det = items["S2-gate"]
    rec("N15 S2-gate: header column renamed -> header mismatch", v == C.NR and any("header mismatch" in l for l in det),
        "item %s; governing %s" % (v, gov["stage2a"]))


def section_g():
    L.append("== G: operational-gap controls (review finding R2); expect NOT-EXECUTED, never a false mismatch/pass")
    base = C.runs()

    def without(*labels, fam="s2"):
        return [r for r in base if not (r["family"] == fam and r["phase"] in labels)]

    def patched(fam, label, **kw):
        R = copy.deepcopy(base)
        for r in R:
            if r["family"] == fam and r["phase"] == label:
                r.update(kw)
        return R

    def run(cid, desc, R, prep, expect_items, expect_gov):
        r1, r2 = fresh(cid)
        prep(r1, r2)
        try:
            items, gov = ev(r1, r2, R)
            got = {k: items[k][0] for k in expect_items}
            ok = got == expect_items and all(gov[f] == g for f, g in expect_gov.items())
            info = "items %s; governing %s" % (got, {f: gov[f] for f in expect_gov})
        except Exception as e:  # noqa: BLE001
            ok, info = False, "raised %s: %s" % (type(e).__name__, e)
        rec("%s %s" % (cid, desc), ok, info)

    nop = lambda r1, r2: None
    sec_rows = lambda r1, r2: drop_rows(os.path.join(r2, "ladder.csv"), lambda d: d["source"] == "stage2_ladder_r52")
    an = {k: C.NE for k in ("S2-verdict", "S2-horder", "S2-summary", "S2-noflip", "S2-diagnostics")}
    run("G1", "r52 receipt and its 20 ladder rows removed", without("ladder r52"), sec_rows,
        dict({"S2-secondary": C.NE, "S2-ladder": C.NE, "S2-Xbounds": C.RBI, "S2-pilot": C.RBI}, **an),
        {"stage2a": C.NE, "stage1": C.RBI})
    run("G2", "stage-1 ladder receipt removed, outputs retained", without("ladder --nref 1000000 --r0 30,36", fam="s1"),
        nop, {"S1-ladder": C.NE, "S1-verdict": C.NE, "S1-reguard": C.RBI}, {"stage1": C.NE, "stage2a": C.RBI})
    run("G3", "stage-2a pilot.csv removed (receipt and timing.csv present)", base,
        lambda r1, r2: os.remove(os.path.join(r2, "pilot.csv")), {"S2-pilot": C.NE}, {"stage2a": C.NE})
    run("G4", "r52 receipt removed AND G_h32 R0=36 F_ext x(1+1e-5): genuine mismatch preserved",
        without("ladder r52"), lambda r1, r2: mutate_csv(
            os.path.join(r2, "ladder.csv"), lambda d: d["id"] == "G_h32" and d["kind"] == "two" and
            float(d["R"]) == 36.0 and d["cap"] == "1000000", "F_ext", lambda s: "%.15e" % (float(s) * (1 + 1e-5))),
        {"S2-ladder": C.NR, "S2-Xbounds": C.NR, "S2-secondary": C.NE}, {"stage2a": C.NR})
    run("G5", "z60 receipt reports SKIP", patched("s2", "ladder z60", stdout_tail=["ladder z60 SKIP (budget)"]), nop,
        {"S2-secondary": C.NE, "S2-ladder": C.NE, "S2-Xbounds": C.RBI}, {"stage2a": C.NE})
    run("G6", "diag receipt carries a different prereg hash", patched("s2", "diag", prereg_sha256="0" * 64), nop,
        {"S2-diagnostics": C.NE, "S2-summary": C.RBI}, {"stage2a": C.NE})
    run("G7", "stage-1 pilot NO-GO exit 7 (PREREG sec. 3: does not stop the plan)", patched("s1", "pilot", exit=7),
        nop, {"S1-ladder": C.RBI, "S1-verdict": C.RBI}, {"stage1": C.RBI})
    run("G8", "collect#2 receipt missing (ladder file not attributable)", without("collect#2"), nop,
        {"S2-ladder": C.NE, "S2-secondary": C.NE, "S2-Xbounds": C.NE, "S2-gate": C.RBI}, {"stage2a": C.NE})
    run("G9", "ladder h32 killed at cap", patched("s2", "ladder h32", killed_at_cap=True), nop,
        {"S2-Xbounds": C.NE, "S2-ladder": C.NE, "S2-secondary": C.RBI}, {"stage2a": C.NE})
    run("G10", "all receipts missing", [], nop, {k: C.NE for k in C.ITEMS}, {"stage1": C.NE, "stage2a": C.NE})
    # descriptive reporting tolerates missing files
    r1, r2 = fresh("G11")
    for f in ("timing.csv", "pilot.csv"):
        os.remove(os.path.join(r2, f))
    os.remove(os.path.join(r1, "timing.csv"))
    try:
        d1, d2 = C.timing_desc("stage1", r1, C.REF1, base), C.timing_desc("stage2a", r2, C.REF2, base)
        rec("G11 timing_desc with timing.csv and pilot.csv missing does not raise", True, "%s | %s" % (d1[-1], d2[-1]))
    except Exception as e:  # noqa: BLE001
        rec("G11 timing_desc with timing.csv and pilot.csv missing does not raise", False, repr(e))


def section_x():
    """r2: controls for the four false-positive / rule-override cases of the t1221-2888a9 r0 review (R1-R4)."""
    L.append("== X: review-finding controls (t1221-2888a9 r0 review R1-R4); expect the stated verdict + diagnostic")
    base = C.runs()

    def write_rows(p, rows):
        with open(p, "w", newline="") as fh:
            csv.writer(fh, lineterminator="\n").writerows(rows)

    def run(cid, desc, R, prep, expect, gov_expect, diags):
        """expect: item -> verdict; diags: item -> substring that must appear in that item's detail."""
        r1, r2 = fresh(cid)
        try:
            note = prep(r1, r2)
            items, gov = ev(r1, r2, R)
            got = {k: items[k][0] for k in expect}
            named = {k: any(s in l for l in items[k][1]) for k, s in diags.items()}
            ok = got == expect and all(gov[f] == g for f, g in gov_expect.items()) and all(named.values())
            info = "items %s; governing %s; diagnostics named %s; %s" % (
                got, {f: gov[f] for f in gov_expect}, named, note or "")
            for k, s in diags.items():
                info += " | %s: %s" % (k, [l for l in items[k][1] if s in l][:1])
        except Exception as e:  # noqa: BLE001
            ok, info = False, "raised %s: %s" % (type(e).__name__, e)
        rec("%s %s" % (cid, desc), ok, info)

    # X1 (R1): mixed gap. r52 receipt and rows removed; first z60 row F_ext set to 99 (genuine mismatch).
    def x1(r1, r2):
        p = os.path.join(r2, "ladder.csv")
        n = drop_rows(p, lambda d: d["source"] == "stage2_ladder_r52")
        rows = list(csv.reader(open(p, newline="")))
        h = rows[0]
        k = next(i for i, r in enumerate(rows[1:], 1) if r[h.index("source")] == "stage2_ladder_z60")
        old = rows[k][h.index("F_ext")]
        rows[k][h.index("F_ext")] = "99"
        write_rows(p, rows)
        return "r52 rows removed %d; z60 row %d F_ext %s -> 99" % (n, k, old)
    run("X1", "R1 mixed gap: r52 missing AND z60 F_ext=99 -> S2-secondary NOT-EXECUTED (sealed rule), S2-ladder "
        "NOT-REPRODUCED", [r for r in base if not (r["family"] == "s2" and r["phase"] == "ladder r52")], x1,
        {"S2-secondary": C.NE, "S2-ladder": C.NR}, {"stage2a": C.NR},
        {"S2-secondary": "S2-secondary rule", "S2-ladder": "col F_ext"})

    # X2 (R2): conflicting duplicate binding pilot row inserted before the original
    def x2(r1, r2):
        p = os.path.join(r2, "pilot.csv")
        rows = list(csv.reader(open(p, newline="")))
        k = next(i for i, r in enumerate(rows) if r and r[0] == "pilot_final_n")
        rows.insert(k, ["pilot_final_n", "0"])
        write_rows(p, rows)
        return "inserted pilot_final_n,0 before row %d" % k
    run("X2", "R2 duplicate binding pilot row (pilot_final_n,0 before the original) -> S2-pilot NOT-REPRODUCED",
        base, x2, {"S2-pilot": C.NR}, {"stage2a": C.NR}, {"S2-pilot": "duplicate or missing binding pilot row"})

    # X3 (R2): the two binding pilot rows swapped (values unchanged)
    def x3(r1, r2):
        p = os.path.join(r2, "pilot.csv")
        rows = list(csv.reader(open(p, newline="")))
        i = next(i for i, r in enumerate(rows) if r and r[0] == "pilot_final_n")
        j = next(i for i, r in enumerate(rows) if r and r[0] == "pilot_final_converged")
        rows[i], rows[j] = rows[j], rows[i]
        write_rows(p, rows)
        return "swapped rows %d and %d" % (i, j)
    run("X3", "R2 binding pilot rows reordered (values unchanged) -> S2-pilot NOT-REPRODUCED", base, x3,
        {"S2-pilot": C.NR}, {"stage2a": C.NR}, {"S2-pilot": "row order differs"})

    # X4-X7 (R3): class-E field changed by less than the class-V tolerance
    def exact_change(fname, sub, match, col, new):
        def prep(r1, r2):
            p = os.path.join(r1 if sub == "stage1" else r2, fname)
            rows = list(csv.reader(open(p, newline="")))
            h = rows[0]
            k = next(i for i, r in enumerate(rows[1:], 1) if match(dict(zip(h, r))))
            old = rows[k][h.index(col)]
            rows[k][h.index(col)] = new
            write_rows(p, rows)
            inside_v = C.within("V", new, old)
            return "row %d %s %s -> %s; within class-V tolerance: %s" % (k, col, old, new, inside_v)
        return prep
    run("X4", "R3 S1 verdict.csv first cap 5000 -> 5000.001 (inside class V) -> S1-verdict NOT-REPRODUCED", base,
        exact_change("verdict.csv", "stage1", lambda d: d["cap"] == "5000", "cap", "5000.001"),
        {"S1-verdict": C.NR}, {"stage1": C.NR}, {"S1-verdict": "col cap"})
    run("X5", "R3 S1 verdict.csv first R0 30 -> 30.00001 (inside class V) -> S1-verdict NOT-REPRODUCED", base,
        exact_change("verdict.csv", "stage1", lambda d: d["R0"] == "30", "R0", "30.00001"),
        {"S1-verdict": C.NR}, {"stage1": C.NR}, {"S1-verdict": "col R0"})
    run("X6", "R3 S2 verdict.csv first R0 24 -> 24.00001 (inside class V) -> S2-verdict NOT-REPRODUCED", base,
        exact_change("verdict.csv", "stage2", lambda d: d["R0"] == "24", "R0", "24.00001"),
        {"S2-verdict": C.NR}, {"stage2a": C.NR}, {"S2-verdict": "col R0"})
    run("X7", "R3 S2 horder.csv first all_converged 1 -> 1.0000001 (inside class V) -> S2-horder NOT-REPRODUCED",
        base, exact_change("horder.csv", "stage2", lambda d: d["all_converged"] == "1", "all_converged", "1.0000001"),
        {"S2-horder": C.NR}, {"stage2a": C.NR}, {"S2-horder": "col all_converged"})
    run("X8", "R3 audit: S2 diagnostics.csv first cap 5000 -> 5000.001 -> S2-diagnostics NOT-REPRODUCED", base,
        exact_change("diagnostics.csv", "stage2", lambda d: d["cap"] == "5000", "cap", "5000.001"),
        {"S2-diagnostics": C.NR}, {"stage2a": C.NR}, {"S2-diagnostics": "col cap"})
    # X9: a small change in a genuine class-V column must still be accepted (the V tolerance is not tightened)
    run("X9", "R3 insensitivity: S1 verdict.csv first nonzero value x(1+1e-8) (class V) -> S1-verdict "
        "WITHIN-TOLERANCE", base, lambda r1, r2: _scale_value(r1),
        {"S1-verdict": C.RWT}, {"stage1": C.RWT}, {"S1-verdict": "column value class V"})

    # X10 (R4): summary.txt LF -> CRLF (all line contents identical, raw bytes differ)
    def x10(r1, r2):
        p = os.path.join(r2, "summary.txt")
        b = open(p, "rb").read()
        open(p, "wb").write(b.replace(b"\n", b"\r\n"))
        return "bytes %d -> %d" % (len(b), os.path.getsize(p))
    run("X10", "R4 summary.txt LF->CRLF -> S2-summary WITHIN-TOLERANCE, never BYTE-IDENTICAL", base, x10,
        {"S2-summary": C.RWT, "S2-noflip": C.RBI}, {"stage2a": C.RWT}, {"S2-summary": "raw bytes differ"})


def _summary_edit(r2, pick, old, new):
    """Replace the first occurrence of `old` by `new` in one line of regenerated summary.txt chosen by pick(lines)."""
    p = os.path.join(r2, "summary.txt")
    lines = open(p, newline="").read().split("\n")
    k = pick(lines)
    assert lines[k].count(old) >= 1, (k, old, lines[k])
    if old.endswith("$"):
        old = old[:-1]
        assert lines[k].endswith(old), (k, old, lines[k])
        lines[k] = lines[k][:len(lines[k]) - len(old)] + new
    else:
        lines[k] = lines[k].replace(old, new, 1)
    open(p, "w", newline="").write("\n".join(lines))
    return "summary.txt line %d: %r -> %r" % (k + 1, old, new)


def _first(sub):
    return lambda lines: next(i for i, l in enumerate(lines) if sub in l)


def _last_noflip_thr(lines):
    i0 = next(i for i, l in enumerate(lines) if l.startswith("(ii)"))
    i1 = next(i for i, l in enumerate(lines) if l.startswith("(iii)"))
    return max(i for i in range(i0, i1) if "flip" in lines[i].lower() and " thr " in lines[i])


def _last_thr_edit(r2, new):
    """Replace the numeric token after the final ' thr ' of the last thresholded flip line of section (ii)."""
    p = os.path.join(r2, "summary.txt")
    lines = open(p, newline="").read().split("\n")
    k = _last_noflip_thr(lines)
    head, tok = lines[k].rsplit(" thr ", 1)
    assert C.NUM.fullmatch(tok), (k, lines[k])
    lines[k] = head + " thr " + new
    open(p, "w", newline="").write("\n".join(lines))
    return "summary.txt line %d: last threshold token %r -> %r" % (k + 1, tok, new)


def _first_noflip_thr(lines):
    i0 = next(i for i, l in enumerate(lines) if l.startswith("(ii)"))
    return next(i for i in range(i0, len(lines)) if "no-flip" in lines[i] and " thr " in lines[i])


def section_y():
    """r3: controls for the comparator false positives of the t1221-2888a9 r1 review (R1-R3; ADDENDUM-A2)."""
    L.append("== Y: review-finding controls (t1221-2888a9 r1 review R1-R3); expect the stated verdict + diagnostic")
    base = C.runs()

    def run(cid, desc, prep, expect, gov_expect, diags):
        r1, r2 = fresh(cid)
        try:
            note = prep(r1, r2)
            items, gov = ev(r1, r2, base)
            got = {k: items[k][0] for k in expect}
            named = {k: any(s_ in l for l in items[k][1]) for k, s_ in diags.items()}
            ok = got == expect and all(gov[f] == g for f, g in gov_expect.items()) and all(named.values())
            info = "items %s; governing %s; diagnostics named %s; %s" % (
                got, {f: gov[f] for f in gov_expect}, named, note or "")
            for k, s_ in diags.items():
                info += " | %s: %s" % (k, [l for l in items[k][1] if s_ in l][:1])
        except Exception as e:  # noqa: BLE001
            ok, info = False, "raised %s: %s" % (type(e).__name__, e)
        rec("%s %s" % (cid, desc), ok, info)

    def csv_line_edit(sub, fname, fn):
        def prep(r1, r2):
            p = os.path.join(r1 if sub == "stage1" else r2, fname)
            lines = open(p, newline="").read().split("\n")
            old = lines[1]
            lines[1] = fn(old)
            open(p, "w", newline="").write("\n".join(lines))
            return "%s/%s data row 1: %d -> %d cells" % (sub, fname, len(next(csv.reader([old]))),
                                                          len(next(csv.reader([lines[1]]))))
        return prep

    MAL = "malformed row"
    # R1: extra / short cells
    run("Y1", "R1 S1 verdict.csv first data row + ',EXTRA' (header unchanged) -> S1-verdict NOT-REPRODUCED",
        csv_line_edit("stage1", "verdict.csv", lambda l: l + ",EXTRA"),
        {"S1-verdict": C.NR}, {"stage1": C.NR}, {"S1-verdict": MAL})
    run("Y2", "R1 S2 ladder.csv first data row loses its last cell -> S2-ladder and S2-Xbounds NOT-REPRODUCED",
        csv_line_edit("stage2", "ladder.csv", lambda l: l.rsplit(",", 1)[0]),
        {"S2-ladder": C.NR, "S2-Xbounds": C.NR}, {"stage2a": C.NR}, {"S2-ladder": MAL, "S2-Xbounds": MAL})
    run("Y3", "R1 S2 gate.csv first data row + one empty trailing cell -> S2-gate NOT-REPRODUCED",
        csv_line_edit("stage2", "gate.csv", lambda l: l + ","),
        {"S2-gate": C.NR}, {"stage2a": C.NR}, {"S2-gate": MAL})
    # R2: missing / placeholder numeric tokens
    run("Y4", "R2 first 'thr 0.02000' -> 'thr #' (reviewer's case) -> S2-summary and S2-noflip NOT-REPRODUCED",
        lambda r1, r2: _summary_edit(r2, _first("thr 0.02000"), "thr 0.02000", "thr #"),
        {"S2-summary": C.NR, "S2-noflip": C.NR}, {"stage2a": C.NR},
        {"S2-summary": "numeric token count differs", "S2-noflip": "numeric token count differs"})
    run("Y5", "R2 last threshold token of section (ii) deleted -> S2-summary and S2-noflip NOT-REPRODUCED",
        lambda r1, r2: _last_thr_edit(r2, ""),
        {"S2-summary": C.NR, "S2-noflip": C.NR}, {"stage2a": C.NR},
        {"S2-summary": "numeric token count differs", "S2-noflip": "numeric token count differs"})
    run("Y6", "R2 last threshold token of section (ii) replaced by '#' -> S2-summary and S2-noflip NOT-REPRODUCED",
        lambda r1, r2: _last_thr_edit(r2, "#"),
        {"S2-summary": C.NR, "S2-noflip": C.NR}, {"stage2a": C.NR},
        {"S2-summary": "numeric token count differs", "S2-noflip": "numeric token count differs"})
    run("Y7", "R2 segment check: first 'thr 0.02000' -> 'thr=0.02000' (same token count) -> S2-summary and "
        "S2-noflip NOT-REPRODUCED", lambda r1, r2: _summary_edit(r2, _first("thr 0.02000"), "thr 0.02000",
                                                                 "thr=0.02000"),
        {"S2-summary": C.NR, "S2-noflip": C.NR}, {"stage2a": C.NR},
        {"S2-summary": "skeleton differs", "S2-noflip": "skeleton differs"})
    # R3: exact decimal boundary
    run("Y8", "R3 '0.0082 pp' -> '0.0083000000005 pp' (reviewer's case, beyond one unit) -> S2-summary "
        "NOT-REPRODUCED", lambda r1, r2: _summary_edit(r2, _first("margin 0.0082 pp"), "0.0082 pp",
                                                       "0.0083000000005 pp"),
        {"S2-summary": C.NR}, {"stage2a": C.NR}, {"S2-summary": "exceeds one unit of last decimal"})
    run("Y9", "R3 boundary: '0.0082 pp' -> '0.0083 pp' (exactly one unit) -> S2-summary WITHIN-TOLERANCE",
        lambda r1, r2: _summary_edit(r2, _first("margin 0.0082 pp"), "0.0082 pp", "0.0083 pp"),
        {"S2-summary": C.RWT}, {"stage2a": C.RWT}, {"S2-summary": "lines differing: 1 of"})
    run("Y10", "R3 beyond boundary, same printed precision: '0.0082 pp' -> '0.0084 pp' -> S2-summary NOT-REPRODUCED",
        lambda r1, r2: _summary_edit(r2, _first("margin 0.0082 pp"), "0.0082 pp", "0.0084 pp"),
        {"S2-summary": C.NR}, {"stage2a": C.NR},
        {"S2-summary": "exceeds one unit of last decimal"})
    run("Y11", "R3 boundary on a no-flip line: 'converged -0.08947' -> '-0.08948' (one unit) -> S2-summary and "
        "S2-noflip WITHIN-TOLERANCE",
        lambda r1, r2: _summary_edit(r2, _first_noflip_thr, "converged -0.08947", "converged -0.08948"),
        {"S2-summary": C.RWT, "S2-noflip": C.RWT}, {"stage2a": C.RWT},
        {"S2-noflip": "lines differing: 1 of"})
    run("Y12", "R3 beyond boundary by 5e-16 on a no-flip line: '-0.08947' -> '-0.0894800000000005' -> S2-summary "
        "and S2-noflip NOT-REPRODUCED",
        lambda r1, r2: _summary_edit(r2, _first_noflip_thr, "converged -0.08947", "converged -0.0894800000000005"),
        {"S2-summary": C.NR, "S2-noflip": C.NR}, {"stage2a": C.NR},
        {"S2-summary": "exceeds one unit of last decimal", "S2-noflip": "exceeds one unit of last decimal"})


def section_z():
    """r4: controls for review findings R1-R3 of the t1221-2888a9 r2 review (ADDENDUM-A3 rules 12-13, sec. 1)."""
    L.append("== Z: review-finding controls (t1221-2888a9 r2 review R1-R3); expect the stated verdict + diagnostic")
    base = C.runs()

    def run(cid, desc, prep, expect, gov_expect, diags):
        r1, r2 = fresh(cid)
        try:
            note = prep(r1, r2)
            items, gov = ev(r1, r2, base)
            got = {k: items[k][0] for k in expect}
            named = {k: any(s_ in l for l in items[k][1]) for k, s_ in diags.items()}
            ok = got == expect and all(gov[f] == g for f, g in gov_expect.items()) and all(named.values())
            info = "items %s; governing %s; diagnostics named %s; %s" % (
                got, {f: gov[f] for f in gov_expect}, named, note or "")
            for k, s_ in diags.items():
                info += " | %s: %s" % (k, [l for l in items[k][1] if s_ in l][:1])
        except Exception as e:  # noqa: BLE001
            ok, info = False, "raised %s: %s" % (type(e).__name__, e)
        rec("%s %s" % (cid, desc), ok, info)

    def pilot_line_edit(old, new):
        def prep(r1, r2):
            p = os.path.join(r2, "pilot.csv")
            lines = open(p, newline="").read().split("\n")
            k = next(i for i, l in enumerate(lines) if l.startswith(old))
            before = lines[k]
            lines[k] = new + before[len(old):]
            open(p, "w", newline="").write("\n".join(lines))
            return "pilot.csv line %d: %r -> %r" % (k + 1, before, lines[k])
        return prep

    EXC, MAL = "exceeds one unit of last decimal", "malformed row"
    long_up = "0.0083" + "0" * 32 + "1"
    run("Z1", "R1 reviewer's case: 'margin 0.0082 pp' -> '0.0083' + 32 zeros + '1 pp' (beyond one unit by 1e-37) -> "
        "S2-summary NOT-REPRODUCED", lambda r1, r2: _summary_edit(r2, _first("margin 0.0082 pp"), "0.0082 pp",
                                                                  long_up + " pp"),
        {"S2-summary": C.NR}, {"stage2a": C.NR}, {"S2-summary": EXC})
    run("Z2", "R1 exact-boundary companion: '0.0082 pp' -> '0.0083' + 32 zeros + ' pp' (exactly one unit) -> "
        "S2-summary WITHIN-TOLERANCE", lambda r1, r2: _summary_edit(r2, _first("margin 0.0082 pp"), "0.0082 pp",
                                                                    "0.0083" + "0" * 32 + " pp"),
        {"S2-summary": C.RWT}, {"stage2a": C.RWT}, {"S2-summary": "lines differing: 1 of"})
    run("Z3", "R1 lower side: '0.0082 pp' -> '0.0080' + 40 nines + ' pp' (below by one unit + 1e-44) -> S2-summary "
        "NOT-REPRODUCED", lambda r1, r2: _summary_edit(r2, _first("margin 0.0082 pp"), "0.0082 pp",
                                                       "0.0080" + "9" * 40 + " pp"),
        {"S2-summary": C.NR}, {"stage2a": C.NR}, {"S2-summary": EXC})
    run("Z4", "R2 reviewer's case: regenerated pilot.csv 'pilot_start_utc,' -> 'pilot_start_utc,EXTRA,' (nonbinding "
        "row) -> S2-pilot NOT-REPRODUCED", pilot_line_edit("pilot_start_utc,", "pilot_start_utc,EXTRA,"),
        {"S2-pilot": C.NR}, {"stage2a": C.NR}, {"S2-pilot": MAL})
    run("Z5", "R2 short nonbinding row: regenerated pilot.csv 'pilot_killed,0' -> 'pilot_killed' -> S2-pilot "
        "NOT-REPRODUCED", pilot_line_edit("pilot_killed,0", "pilot_killed"),
        {"S2-pilot": C.NR}, {"stage2a": C.NR}, {"S2-pilot": MAL})
    # R3: direct calls of the line comparator; these document the sealed rule at large magnitude.
    for cid, a, b, want, desc in (
            ("Z6", "100000.1", "100000.0", C.RWT, "R3 reviewer's case: exactly one unit at magnitude 1e5 (float "
             "subtraction gives 0.10000000000582077) -> WITHIN-TOLERANCE under the sealed rule"),
            ("Z7", "100000.2", "100000.0", C.NR, "R3 companion: two units at magnitude 1e5 -> NOT-REPRODUCED")):
        try:
            v, det = C.text_lines_item(["x " + a], ["x " + b])
            ok, info = v == want, "text_lines_item(['x %s'], ['x %s']) -> %s; %s" % (a, b, v, det)
        except Exception as e:  # noqa: BLE001
            ok, info = False, "raised %s: %s" % (type(e).__name__, e)
        rec("%s %s" % (cid, desc), ok, info)


def section_w():
    """r5: controls for review findings R1-R2 of the t1221-2888a9 r3 review (ADDENDUM-A4 rules 14-15).

    Each info line starts with verdicts_ok=<bool> diag_ok=<bool>, so that discriminate_r4.py can separate a false
    pass (wrong verdict) from a correct failing verdict that lacks the r5 diagnostic."""
    L.append("== W: review-finding controls (t1221-2888a9 r3 review R1-R2); expect the stated verdict + diagnostic")
    import fractions
    import random
    base = C.runs()
    S1_ITEMS = {"S1-reguard": C.NE, "S1-ladder": C.NE, "S1-verdict": C.NE}

    def wrec(name, vok, dok, info):
        rec(name, vok and dok, "verdicts_ok=%s diag_ok=%s; %s" % (vok, dok, info))

    # W0: the complete records are unchanged under r5 (every cmp_*.txt and verdicts.csv re-rendered byte for byte)
    try:
        res = C.evaluate(R1, R2)
        same, n = True, 0
        for fam, item, binding, v, det in res:
            txt = "%s (%s, %s): %s\n" % (item, fam, "binding" if binding else "descriptive", v) + "\n".join(det) + "\n"
            same &= open(os.path.join(C.DATA, "cmp_%s.txt" % item)).read() == txt
            n += 1
        gov = {fam: C.governing([v for f2, it, b, v, d in res if b and f2 == fam]) for fam in ("stage1", "stage2a")}
        vok = set(gov.values()) == {C.RBI} and all(v == C.RBI for f, it, b, v, d in res if b)
        wrec("W0 complete records: fresh evaluation re-renders all %d cmp_*.txt files byte for byte; 13 items and "
             "both governing verdicts REPRODUCED-BYTE-IDENTICAL" % n, vok, same, "governing %s" % gov)
    except Exception as e:  # noqa: BLE001
        wrec("W0 complete records unchanged", False, False, "raised %s: %s" % (type(e).__name__, e))

    def receipt_case(cid, desc, fam, label, edit, expect, gov_expect, diag, want_hash="sealed"):
        R = copy.deepcopy(base)
        hit = [r for r in R if r["family"] == fam and r["phase"] == label]
        assert len(hit) == 1, (fam, label)
        edit(hit[0])
        try:
            res = C.evaluate(R1, R2, runs_list=R, want_hash=want_hash)
            items = {it: (v, det) for f2, it, b, v, det in res if b}
            gov = {f: C.governing([v for f2, it, b, v, d in res if b and f2 == f]) for f in ("stage1", "stage2a")}
            got = {k: items[k][0] for k in expect}
            vok = got == expect and all(gov[f] == g for f, g in gov_expect.items())
            dok = all(any(diag in l for l in items[k][1]) for k in expect if expect[k] == C.NE)
            hint = [l for l in items[next(iter(expect))][1] if "coverage" in l][:1]
            info = "items %s; governing %s; %s" % (got, {f: gov[f] for f in gov_expect}, hint)
        except Exception as e:  # noqa: BLE001
            vok, dok, info = False, False, "raised %s: %s" % (type(e).__name__, e)
        wrec("%s %s" % (cid, desc), vok, dok, info)

    def drop(*keys):
        return lambda r: [r.pop(k) for k in keys]

    def setf(k, v):
        return lambda r: r.__setitem__(k, v)

    g1 = {"stage1": C.NE, "stage2a": C.RBI}
    rg = ("s1", "reguard")
    receipt_case("W1", "R1 missing field: stage-1 reguard receipt without killed_at_cap -> S1 items NOT-EXECUTED",
                 *rg, drop("killed_at_cap"), S1_ITEMS, g1, "killed_at_cap missing")
    receipt_case("W2", "R1 missing field: stage-1 reguard receipt without stdout_tail -> S1 items NOT-EXECUTED",
                 *rg, drop("stdout_tail"), S1_ITEMS, g1, "stdout_tail missing")
    receipt_case("W3", "R1 reviewer's case: reguard receipt without stdout_tail and killed_at_cap -> NOT-EXECUTED",
                 *rg, drop("stdout_tail", "killed_at_cap"), S1_ITEMS, g1, "missing (ADDENDUM-A4 rule 14)")
    receipt_case("W4", "R1 missing field: reguard receipt without exit -> NOT-EXECUTED", *rg, drop("exit"),
                 S1_ITEMS, g1, "exit missing")
    receipt_case("W5", "R1 missing field: reguard receipt without prereg_sha256 -> NOT-EXECUTED", *rg,
                 drop("prereg_sha256"), S1_ITEMS, g1, "prereg_sha256 missing")
    receipt_case("W6", "R1 malformed field: killed_at_cap = None -> NOT-EXECUTED", *rg, setf("killed_at_cap", None),
                 S1_ITEMS, g1, "killed_at_cap malformed")
    receipt_case("W7", "R1 malformed field: killed_at_cap = 0 (falsy, not Boolean) -> NOT-EXECUTED", *rg,
                 setf("killed_at_cap", 0), S1_ITEMS, g1, "killed_at_cap malformed")
    receipt_case("W8", "R1 malformed field: killed_at_cap = 'false' (string) -> NOT-EXECUTED", *rg,
                 setf("killed_at_cap", "false"), S1_ITEMS, g1, "killed_at_cap malformed")
    receipt_case("W9", "R1 malformed field: stdout_tail = 'ok' (string, not list) -> NOT-EXECUTED", *rg,
                 setf("stdout_tail", "ok"), S1_ITEMS, g1, "stdout_tail malformed")
    receipt_case("W10", "R1 malformed field: stdout_tail = [None] (non-string element) -> NOT-EXECUTED", *rg,
                 setf("stdout_tail", [None]), S1_ITEMS, g1, "stdout_tail malformed")
    receipt_case("W11", "R1 malformed field: exit = False (bool, equal to 0 in Python) -> NOT-EXECUTED", *rg,
                 setf("exit", False), S1_ITEMS, g1, "exit malformed")
    receipt_case("W12", "R1 malformed field: exit = '0' (string) -> NOT-EXECUTED", *rg, setf("exit", "0"),
                 S1_ITEMS, g1, "exit malformed")
    receipt_case("W13", "R1 stage 2a: ladder h32 receipt without killed_at_cap -> S2-ladder, S2-Xbounds "
                 "NOT-EXECUTED; S2-secondary unaffected", "s2", "ladder h32", drop("killed_at_cap"),
                 {"S2-ladder": C.NE, "S2-Xbounds": C.NE, "S2-secondary": C.RBI}, {"stage2a": C.NE, "stage1": C.RBI},
                 "killed_at_cap missing")
    receipt_case("W14", "R1 sealed digest unavailable (want_hash=None) -> every item NOT-EXECUTED", *rg,
                 lambda r: None, {k: C.NE for k in C.ITEMS}, {"stage1": C.NE, "stage2a": C.NE},
                 "sealed prereg digest unavailable", want_hash=None)

    # R2: unit-rule tokens beyond the interpreter's int-string digit limit (sys.get_int_max_str_digits())
    lim = sys.get_int_max_str_digits() if hasattr(sys, "get_int_max_str_digits") else 0

    def summary_case(cid, desc, new, want, diag):
        r1, r2 = fresh(cid)
        try:
            _summary_edit(r2, _first("margin 0.0082 pp"), "0.0082 pp", new + " pp")
            items, gov = ev(r1, r2, base)
            v, det = items["S2-summary"]
            vok = v == want and gov["stage2a"] == want and gov["stage1"] == C.RBI
            dok = any(diag in l for l in det)
            info = "token of %d characters; S2-summary %s; governing %s; %s" % (
                len(new), v, gov, [l[:160] for l in det if diag in l][:1])
        except Exception as e:  # noqa: BLE001
            vok, dok, info = False, False, "raised %s: %s" % (type(e).__name__, e)
        wrec("%s %s" % (cid, desc), vok, dok, info + "; interpreter int-string digit limit %d" % lim)

    EXC = "exceeds one unit of last decimal"
    summary_case("W15", "R2 reviewer's case: '0.0083' + 4300 zeros (exactly one unit; beyond the int-string limit) "
                 "-> S2-summary WITHIN-TOLERANCE", "0.0083" + "0" * 4300, C.RWT, "lines differing: 1 of")
    summary_case("W16", "R2 '0.0083' + 4299 zeros + '1' (beyond one unit by 1e-4304) -> NOT-REPRODUCED",
                 "0.0083" + "0" * 4299 + "1", C.NR, EXC)
    summary_case("W17", "R2 lower side: '0.0080' + 4400 nines (below by one unit + 1e-4404) -> NOT-REPRODUCED",
                 "0.0080" + "9" * 4400, C.NR, EXC)
    summary_case("W18", "R2 '0.0083' + 100000 zeros (exactly one unit, 100006 characters) -> WITHIN-TOLERANCE",
                 "0.0083" + "0" * 100000, C.RWT, "lines differing: 1 of")

    # W19: r5 unit_ok against an independent exact reference (fractions.Fraction) inside Fraction's domain
    rng = random.Random(20261221)

    def tok(nint, nfrac):
        s = rng.choice(["", "", "-", "+"]) + str(rng.randint(0, 9)) + "".join(
            rng.choice("0123456789") for _ in range(nint - 1))
        return s + ("." + "".join(rng.choice("0123456789") for _ in range(nfrac)) if nfrac else "")

    def fmt(q, nfrac):
        # exact decimal string of a Fraction with a power-of-ten denominator dividing 10**nfrac
        num = q * 10 ** nfrac
        assert num.denominator == 1
        n = num.numerator
        sgn, n = ("-" if n < 0 else ""), abs(n)
        s = str(n).rjust(nfrac + 1, "0")
        return sgn + (s[:-nfrac] + "." + s[-nfrac:] if nfrac else s)

    mism, n_pairs, n_bound = [], 0, 0
    for i in range(20000):
        nf_b = rng.randint(0, 30)
        tb = tok(rng.randint(1, 30), nf_b)
        unit = fractions.Fraction(1, 10 ** nf_b)
        mode = i % 4
        if mode == 0:
            ta = tok(rng.randint(1, 30), rng.randint(0, 30))
        else:
            k = {1: rng.choice([-1, 1]), 2: 0, 3: rng.choice([-1, 1])}[mode]
            extra = rng.randint(0, 30)
            eps = fractions.Fraction(rng.choice([-1, 0, 1]), 10 ** (nf_b + extra)) if mode == 3 else 0
            ta = fmt(fractions.Fraction(tb) + k * unit + eps, nf_b + (extra if mode == 3 else 0))
            n_bound += mode == 1
        want = abs(fractions.Fraction(ta) - fractions.Fraction(tb)) <= unit
        try:
            got = C.unit_ok(ta, tb)
        except Exception as e:  # noqa: BLE001
            got = "raised %s" % type(e).__name__
        n_pairs += 1
        if got != want and len(mism) < 5:
            mism.append((ta, tb, got, want))
        elif got != want:
            mism.append(None)
    wrec("W19 unit_ok equals the exact Fraction reference on %d seeded pairs (seed 20261221; %d exact-boundary "
         "pairs), tokens of at most 62 characters" % (n_pairs, n_bound), not mism, True,
         "mismatches %d: %s" % (len(mism), [m for m in mism if m][:5]))


def _scale_value(r1):
    p = os.path.join(r1, "verdict.csv")
    rows = list(csv.reader(open(p, newline="")))
    h = rows[0]
    k = next(i for i, r in enumerate(rows[1:], 1) if C.fnum(r[h.index("value")]) not in (None, 0.0))
    old = rows[k][h.index("value")]
    rows[k][h.index("value")] = "%.15e" % (float(old) * (1 + 1e-8))
    with open(p, "w", newline="") as fh:
        csv.writer(fh, lineterminator="\n").writerows(rows)
    return "row %d value %s -> %s" % (k, old, rows[k][h.index("value")])


def rd(p):
    return list(csv.DictReader(open(p)))


def section_m():
    """Coverage map. Classes: FIELD (token is a field of a reproduced binding item, or its stated rounding),
    DERIVED (arithmetic on reproduced fields; observed match OUTSIDE the binding rules), NONE (no binding field)."""
    L.append("== M: register coverage map B6D-01 ... B6D-12 (checked on regenerated AND committed files)")
    outs = {}

    def row(entry, token, cls, item, locator, value, ok):
        out.append(dict(entry=entry, token=token, coverage=cls, binding_item=item, locator=locator, value=value,
                        check="OK" if ok else ("NOT-COVERED" if cls == "NONE" else "FAIL")))
        if outs.get("regenerated") is out:
            OK[0] &= bool(ok) or cls == "NONE"

    for tag, d1, d2 in (("regenerated", R1, R2), ("committed", C.REF1, C.REF2)):
        v1 = {(r["R0"], r["item"], r["cap"]): r for r in rd(os.path.join(d1, "verdict.csv"))}
        v2 = rd(os.path.join(d2, "verdict.csv"))
        g = lambda sec, grid, R0, item: next(r for r in v2 if r["section"] == sec and r["grid"] == grid and
                                             r["R0"] == str(R0) and r["item"] == item)
        dg = rd(os.path.join(d2, "diagnostics.csv"))
        hz = rd(os.path.join(d2, "horder.csv"))
        sm = open(os.path.join(d2, "summary.txt")).read()
        xb = C.xbounds(os.path.join(d2, "ladder.csv"))
        out = []
        outs[tag] = out
        e = "B6D-01"
        for R0, w in (("30", "CAP-NEGLIGIBLE"), ("36", "CAP-SMALL"), ("overall", "CAP-SMALL")):
            row(e, "%s verdict %s" % (R0, w), "FIELD", "S1-verdict", "verdict.csv R0=%s item=verdict" % R0,
                v1[(R0, "verdict", "")]["value"], v1[(R0, "verdict", "")]["value"] == w)
        for R0 in ("30", "36"):
            row(e, "no flips R0=%s" % R0, "FIELD", "S1-verdict", "verdict.csv R0=%s verdict note" % R0,
                v1[(R0, "verdict", "")]["note"], "flips=none" in v1[(R0, "verdict", "")]["note"])
            row(e, "reference solves converged R0=%s" % R0, "FIELD", "S1-verdict", "ref_all_converged",
                v1[(R0, "ref_all_converged", "ref")]["value"], v1[(R0, "ref_all_converged", "ref")]["value"] == "1")
        e = "B6D-02"
        want = {("30", "dX1_pp"): "-0.0047", ("36", "dX1_pp"): "-0.0107", ("30", "dX2_pp"): "-0.0043",
                ("36", "dX2_pp"): "-0.0115", ("30", "dX3_pp"): "0.0734", ("36", "dX3_pp"): "0.1359"}
        for (R0, it), w in want.items():
            x = v1[(R0, it, "5000")]["value"]
            row(e, "%s R0=%s %s pp" % (it, R0, w), "FIELD", "S1-verdict", "verdict.csv cap=5000", x,
                "%.4f" % float(x) == w)
        e = "B6D-03"
        for R0 in (30, 36):
            c, k = g("cell", "G_ref", R0, "X3-1_pct"), None
            row(e, "test (c) moves away from agreement R0=%d (|X3-1| converged > capped)" % R0, "DERIVED",
                "S2-verdict (cell rows from S1-ladder rows)", "stage2 verdict.csv cell G_ref X3-1_pct",
                "%s -> %s" % (c["capped"], c["converged"]), abs(float(c["converged"])) > abs(float(c["capped"])))
            ok = all(abs(float(g("cell", "G_ref", R0, "X%d-1_pct" % i)["converged"])) <= b
                     for i, b in ((1, 1.0), (2, 1.1), (3, 1.9)))
            row(e, "G_ref R0=%d within B6C-12 bounds (1/1.1/1.9 %%)" % R0, "DERIVED", "S2-verdict", "cell G_ref",
                "", ok)
        row(e, "stage-1 analyze stdout table (REPORT.md:25 source)", "NONE", "-", "stdout, not a committed file",
            "", False)
        e = "B6D-04"
        for k, mx, mg in (("X1", "0.9346", "0.065"), ("X2", "1.0892", "0.011"), ("X3", "1.8918", "0.008")):
            row(e, "%s max %s%% margin %s pp at R0=36" % (k, mx, mg), "FIELD", "S2-Xbounds + S2-summary",
                "summary.txt bound line; recomputed", "%.10f/%.10f R0=%d" % (xb[k]["max_pct"], xb[k]["margin_pp"],
                                                                             xb[k]["R0"]),
                "%.4f" % xb[k]["max_pct"] == mx and "%.3f" % xb[k]["margin_pp"] == mg and xb[k]["R0"] == 36
                and xb[k]["verdict"] == "BOUND-HOLDS")
        row(e, "12 binding cells converged", "FIELD", "S2-Xbounds", "ladder.csv converged",
            str(xb["X1"]["cells"]), xb["X1"]["cells"] == 12 and xb["X1"]["all_converged"])
        row(e, "'the bounds are not conservative' (interpretive)", "NONE", "-", "prose", "", False)
        e = "B6D-05"
        c = g("cell", "G_r52", 36, "X1-1_pct")
        row(e, "G_r52 R0=36 |F_corr/F_N-1| 1.9932 capped / 2.0065 converged", "FIELD", "S2-verdict",
            "verdict.csv cell G_r52 36 X1-1_pct", "%s/%s" % (c["capped"], c["converged"]),
            "%.4f" % float(c["capped"]) == "1.9932" and "%.4f" % float(c["converged"]) == "2.0065")
        a3 = g("secondary", "G_r52", 36, "a3")
        row(e, "(a3) FLIP at G_r52 R0=36", "FIELD", "S2-verdict + S2-noflip", "verdict.csv secondary a3",
            a3["value"], a3["value"] == "FLIP")
        f1 = [r for r in v2 if r["section"] == "F1"][0]
        row(e, "F1 CONFIRMED", "FIELD", "S2-verdict", "verdict.csv section F1", f1["value"][:40],
            "CONFIRMED" in f1["value"] or "CONFIRMED" in f1["note"])
        row(e, "test (a) FAILS on six-grid set", "FIELD", "S2-summary", "summary.txt", "",
            any(l.strip().startswith("full-set aggregate a (a1&a2&a3): FLIP") and "converged=FAIL" in l
                for l in sm.splitlines()))
        bind_a = [r for r in v2 if r["section"] == "test" and r["item"].startswith("a")]
        row(e, "test (a) passes on four binding grids capped and converged", "FIELD", "S2-verdict",
            "verdict.csv test a*", "%d rows" % len(bind_a),
            len(bind_a) > 0 and all(r["note"].endswith("capped=P converged=P") or
                                   "capped=PASS converged=PASS" in r["value"] for r in bind_a))
        row(e, "B6c (a1) cells outside the retest set not recomputed (omission statement)", "NONE", "-", "prose", "",
            False)
        e = "B6D-06"
        b = g("secondary", "G_r52", 36, "b")
        row(e, "(b) G_r52 R0=36 +2.520%", "FIELD", "S2-verdict", "secondary b converged", b["converged"],
            "%.3f" % (100 * float(b["converged"])) == "2.520" and b["note"] == "capped=F converged=F")
        for grid, w in (("G_r52", "-3.8895"), ("G_z60", "-2.390")):
            c = g("cell", grid, 36, "X3-1_pct")
            nd = len(w.split(".")[1])
            row(e, "(c) %s R0=36 %s%%" % (grid, w), "FIELD", "S2-verdict", "cell X3-1_pct converged",
                c["converged"], ("%%.%df" % nd) % float(c["converged"]) == w)
        flips = [r for r in v2 if r["section"] == "test" and "FLIP" in r["value"]]
        row(e, "no flip on binding grids", "FIELD", "S2-verdict + S2-noflip", "verdict.csv section test",
            "%d flips" % len(flips), not flips)
        row(e, "'same points as in B6c' (comparison with B6c records)", "NONE", "-", "B6c files not an item", "",
            False)
        e = "B6D-07"
        m = [l for l in sm.splitlines() if l.strip().startswith("B6C-07:")]
        row(e, "B6C-07 NOT-SUPPORTED, 9 of 12 converged, 0/12 capped", "FIELD", "S2-summary", "summary.txt B6C-07",
            m[0].strip()[:60] if m else "", bool(m) and "NOT-SUPPORTED" in m[0] and "9 of 12" in m[0]
            and "0/12" in m[0])
        fc = [r for r in hz if r["quantity"] == "F_corr"]
        row(e, "F_corr order inadmissible at all three R0", "FIELD", "S2-horder", "horder.csv F_corr converged_p",
            ",".join(r["converged_p"] for r in fc), len(fc) == 3 and all(r["converged_p"] == "NA" for r in fc))
        ed = [r for r in hz if r["quantity"] in ("E_int_Q", "D1_Q")]
        nc = sum(r["converged_p"] != "NA" for r in ed)
        ncap = sum(r["capped_p"] != "NA" for r in ed)
        row(e, "E_int and D1 alone: 0/6 capped, 6/6 converged", "DERIVED", "S2-horder", "horder.csv E_int_Q, D1_Q",
            "%d/6 capped, %d/6 converged" % (ncap, nc), len(ed) == 6 and nc == 6 and ncap == 0)
        row(e, "'does not test dominated by' (interpretive)", "NONE", "-", "prose", "", False)
        e = "B6D-08"
        ref = [r for r in dg if r["cap"] == "1000000"]
        nconv = sum(int(r["n_converged"]) for r in ref)
        row(e, "60 reference solves met the stopping rule", "DERIVED", "S2-diagnostics",
            "diagnostics.csv cap=1000000 n_converged summed", str(nconv), nconv == 60 and len(ref) == 6)
        lo = min(int(r["iters_min"]) for r in ref) / 5000.0
        hi = max(int(r["iters_max"]) for r in ref) / 5000.0
        row(e, "2.2-8.2 times the iteration cap (cap 5000)", "DERIVED", "S2-diagnostics", "iters_min/max / 5000",
            "%.4f-%.4f" % (lo, hi), "%.1f" % lo == "2.2" and "%.1f" % hi == "8.2")
        cells = [r for r in v2 if r["section"] == "cell" and r["item"].startswith("X")]
        d12 = max(abs(float(r["delta_pp"])) for r in cells if r["item"] in ("X1-1_pct", "X2-1_pct"))
        d3 = max(abs(float(r["delta_pp"])) for r in cells if r["item"] == "X3-1_pct")
        row(e, "cap changes X1,X2 by <= 0.044 pp and X3 by <= 0.55 pp", "DERIVED", "S2-verdict",
            "max |delta_pp| over all cell rows (binding+secondary)", "%.6f / %.6f" % (d12, d3),
            "%.3f" % d12 == "0.044" and "%.2f" % d3 == "0.55")
        row("B6D-09", "MODEL_ASSUMPTION (meaning of 'converged'; configuration)", "NONE", "-",
            "no regenerable field", "", False)
        row("B6D-10", "OPEN_QUESTION (historical; answered r4 by stage-2b entries B6D-15...B6D-17)", "NONE", "-",
            "stage 2b is not in this record", "", False)
        row("B6D-11", "OPEN_QUESTION (algebraic-error bound)", "NONE", "-", "no regenerable field", "", False)
        row("B6D-12", "OPEN_QUESTION (F_corr h-order)", "NONE", "-", "no regenerable field", "", False)
    out = outs["regenerated"]
    same = [(r["value"], r["check"]) for r in out] == [(r["value"], r["check"]) for r in outs["committed"]]
    rec("M coverage tokens identical on committed files (value and check columns)", same,
        "%d rows compared" % len(out))
    with open(os.path.join(C.DATA, "coverage.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(out)
    bad = [r for r in out if r["check"] == "FAIL" and r["coverage"] != "NONE"]
    rec("M every FIELD/DERIVED token located and matching (%d tokens; %d NONE rows are not-covered markers)" % (
        sum(r["coverage"] != "NONE" for r in out), sum(r["coverage"] == "NONE" for r in out)), not bad,
        "failures: %s" % [(r["entry"], r["token"]) for r in bad])


def main():
    if os.path.exists(SCR):
        shutil.rmtree(SCR)
    os.makedirs(SCR)
    L.append("B6d stage 1 / 2a re-execution checker (sim/lab/b6d/reexec_stage1_2a_t1221-6e3d9b/checker.py), "
             "task t1221-2888a9")
    L.append("perturbed copies live in $LAB_SCRATCH only; comparison functions are those of compare.py (r5)")
    section_h()
    section_n()
    section_g()
    section_x()
    section_y()
    section_z()
    section_w()
    section_m()
    L.append("")
    L.append("CHECKER %s" % ("ALL CHECKS BEHAVED AS STATED" if OK[0] else "NOT ALL AS STATED"))
    open(os.path.join(C.DATA, "checker_log.txt"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))
    return 0 if OK[0] else 1


if __name__ == "__main__":
    sys.exit(main())
