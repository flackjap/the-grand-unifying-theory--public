#!/usr/bin/env python3
"""Checker for the t1225-35a8c1 synthesis (PREREG sec. 6), with negative controls N1-N5 (sealed) and N6-N8 (revision 1).

Usage: python3 -I check.py ROOT DATADIR   (DATADIR holds coverage.csv, recheck.csv,
inventory.csv, coverage_summary.txt). Prints a log; exit 0 iff baseline PASS and
every negative control is REJECTED.
"""
import copy, csv, io, os, re, sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import synth  # this task's own extraction code (imports no stage combiner)

FORBID = ["all b6d verdicts", "all cited verdicts", "does not change the b6d verdicts", "every verdict",
          # revision 1 (review F4; disclosed deviation D8): wider forbid list
          "does not affect", "any of the cited", "the b6d verdicts", "all verdicts", "every cited"]
CLASSES = {"SUPERSEDED-FOR-CERTIFIED-CELLS", "STILL-CORRECT", "NEEDS-QUALIFICATION"}
# revision 1 (review F4): (grid, R0) keys of the five certified cells; a clause asserting that a named grid
# (with or without R0) "is/are (also) certified" must name one of these.
CERT_GR = {("G_ref", "24"), ("G_h16", "24"), ("G_h32", "36"), ("G_r52", "36")}
CERT_G = {g for g, _ in CERT_GR}
RX_GR = re.compile(r"\b(G_\w+?)\b[^.;]*?R0\s*=\s*(\d+)[^.;]*?\b(?:is|are) (?:also |now )?certified\b")
RX_G = re.compile(r"\b(G_\w+?)\b[^.;]*?\b(?:is|are) (?:also |now )?certified\b")


def prose_overreach(t):
    """Lexical/structural screen only (REPORT sec. 7): flags clauses asserting certification of a
    grid/R0 that is not one of the five certified keys."""
    bad = []
    for g, r0 in RX_GR.findall(t):
        if (g, r0) not in CERT_GR:
            bad.append(f"{g} R0={r0}")
    for g in RX_G.findall(t):
        if g not in CERT_G:
            bad.append(g)
    return bad


def load(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def check(root, cov, rc_rows, inv, summary, reader=None):
    errs = []
    log = []
    ref = synth.build_coverage(root, log)
    key = lambda r: (r["source"], str(r["line"]))
    refk = {key(r): r for r in ref}
    covk = {key(r): r for r in cov}
    if set(refk) != set(covk):
        errs.append(f"coverage row set differs from sealed extraction: extra={sorted(set(covk)-set(refk))[:3]} missing={sorted(set(refk)-set(covk))[:3]}")
    certsrc = {(p, str(l)): c for (p, l), c in synth.CERT_SRC.items()}
    for k, r in covk.items():
        st = r["status"]
        if st.startswith("CERTIFIED-BELOW-MARGIN"):
            cid = certsrc.get(k)
            if cid is None or f"({cid}:" not in st:
                errs.append(f"mislabelled CERTIFIED at {k}")
        if st == "UNCERTIFIED":
            if k in certsrc:
                errs.append(f"certified source labelled UNCERTIFIED at {k}")
            m = F(r["margin_pp"])
            want = "THIN" if m <= synth.B_STAR else ("MODERATE" if m <= 10 * synth.B_STAR else "WIDE")
            if r["band"] != want:
                errs.append(f"band mismatch at {k}: {r['band']} vs {want}")
            v, t = F(r["value"]), F(r["threshold"])
            if abs(F(r["margin_pp"]) - synth.floor_e10(synth.margin(v, t))) > F(1, 10**9):
                errs.append(f"margin mismatch at {k}")
        if k in refk and refk[k]["status"] != st:
            errs.append(f"status differs from sealed rule at {k}: {st} vs {refk[k]['status']}")
    if synth.thin_answer(cov).strip() != summary.strip():
        errs.append("thin-margin answer (coverage_summary.txt) does not match the coverage rows")
    if synth.thin_answer(cov).strip() != synth.thin_answer(ref).strip():
        errs.append("thin-margin answer differs from the sealed re-extraction")
    # re-check
    rc = synth.recheck(root, ref, reader=reader)
    for r in rc:
        for c in ("R1", "R1b_indep_margin", "R2", "R3", "R4", "R5_enc_copy"):
            if r.get(c) != "PASS":
                errs.append(f"recheck {r['cell']} {c}={r.get(c)}")
    if [dict((k, str(v)) for k, v in r.items()) for r in rc] != rc_rows:
        errs.append("recheck.csv differs from recomputation")
    # inventory
    matches = synth.wording(root, [])
    mk = {(m["file"], str(m["line"])) for m in matches}
    ik = {}
    for r in inv:
        ik[(r["file"], str(r["line"]))] = r
    if mk - set(ik):
        errs.append(f"matched lines missing from inventory: {sorted(mk - set(ik))}")
    if set(ik) - mk:
        errs.append(f"inventory rows not matched by sealed patterns: {sorted(set(ik) - mk)}")
    for k, r in ik.items():
        t = r["proposed_text"]
        if r["classification"] not in CLASSES:
            errs.append(f"bad class at {k}")
        if "UNDECIDED" not in t:
            errs.append(f"replacement lacks UNDECIDED at {k}")
        if "finite-grid" not in t:
            errs.append(f"replacement lacks finite-grid at {k}")
        if "A3–A6" not in t and "A3-A6" not in t:
            errs.append(f"replacement lacks A3–A6 at {k}")
        tl = t.lower()
        for ph in FORBID:
            if ph in tl:
                errs.append(f"forbidden generalisation '{ph}' at {k}")
        for cid in re.findall(r"\b[PS]\d+\b", t):
            if cid not in {"P1", "S1", "S2", "S3", "S4"}:
                errs.append(f"unknown certificate id {cid} at {k}")
        for b in prose_overreach(t):
            errs.append(f"prose asserts certification of a non-certified key {b} at {k}")
        # STILL-CORRECT rows keep the draft line; the other two classes replace or qualify it
        if (r["classification"] == "STILL-CORRECT") != t.startswith("Keep verbatim"):
            errs.append(f"class/proposal form mismatch at {k}")
    return errs


def main():
    root, dd = sys.argv[1], sys.argv[2]
    cov = load(os.path.join(dd, "coverage.csv"))
    rc = load(os.path.join(dd, "recheck.csv"))
    inv = load(os.path.join(dd, "inventory.csv"))
    summ = open(os.path.join(dd, "coverage_summary.txt"), encoding="utf-8").read()
    out = []
    base = check(root, cov, rc, inv, summ)
    out.append(f"BASELINE: {'PASS' if not base else 'FAIL'} ({len(base)} errors) {base[:5]}")
    ok = not base

    # N1: injected thin-margin uncertified cell (labelled WIDE)
    c1 = copy.deepcopy(cov)
    inj = dict(c1[0]); inj.update(source="data/lab/b6d/stage2b/verdict.csv", line="999", grid="G_fake", value="1.8950000000",
                                   threshold="1.9000000000", margin_pp="0.0050000000", status="UNCERTIFIED", band="WIDE")
    c1.append(inj)
    # N2: S1 B_tot mutated to >= margin (in the bounds text read by the re-check)
    s4b = "data/lab/b6d/alg_bound_s4b-t1225-a6a97b/bounds.csv"
    def reader2(p):
        txt = open(os.path.join(root, p), encoding="utf-8", newline="").read()
        return txt.replace(",8.464364e-03,", ",2.700000e-02,") if p == s4b else txt
    # N3: deleted inventory row
    i3 = copy.deepcopy(inv)[1:]
    # N4: replacement dropping UNDECIDED
    i4 = copy.deepcopy(inv); i4[0]["proposed_text"] = i4[0]["proposed_text"].replace("UNDECIDED", "open")
    # N5: uncertified cell mislabelled CERTIFIED
    c5 = copy.deepcopy(cov)
    for r in c5:
        if r["status"] == "UNCERTIFIED" and r["grid"] == "G_r80" and r["R0"] == "24" and r["quantity"] == "X3" and r["bc"] == "two":
            r["status"] = "CERTIFIED-BELOW-MARGIN (S1: fake)"; r["band"] = ""
            break
    # N6-N8 (revision 1, review F4): prose-level controls
    i6 = copy.deepcopy(inv); i6[1]["proposed_text"] += " Hence solver algebraic error does not affect any of the cited B6d verdicts."
    i7 = copy.deepcopy(inv); i7[1]["proposed_text"] += " The G_r80 R0=24 two-centre cell is also certified (S1)."
    i8 = copy.deepcopy(inv)
    for r in i8:
        if r["classification"] == "NEEDS-QUALIFICATION":
            r["classification"] = "STILL-CORRECT"
            break
    controls = [("N1 injected thin uncertified cell", dict(cov=c1)),
                ("N2 S1 B_tot >= margin", dict(reader=reader2)),
                ("N3 deleted inventory row", dict(inv=i3)),
                ("N4 replacement without UNDECIDED", dict(inv=i4)),
                ("N5 G_r80 R0=24 X3 mislabelled CERTIFIED", dict(cov=c5)),
                ("N6 overgeneralising prose appended", dict(inv=i6)),
                ("N7 prose claims G_r80 R0=24 certified", dict(inv=i7)),
                ("N8 NEEDS-QUALIFICATION row reclassified STILL-CORRECT", dict(inv=i8))]
    for name, kw in controls:
        e = check(root, kw.get("cov", cov), rc, kw.get("inv", inv), summ, reader=kw.get("reader"))
        rej = bool(e)
        ok &= rej
        out.append(f"{name}: {'REJECTED' if rej else 'NOT REJECTED'} ({len(e)} errors) first={e[:2]}")
    out.append(f"OVERALL: {'PASS' if ok else 'FAIL'}")
    print("\n".join(out))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
