#!/usr/bin/env python3
"""Task t1231-ac7673: consolidated technical-report correction set (prepared, NOT applied). PREREG §2-§6.

    python3 -I sim/lab/tr_corrections_consolidated-t1231-ac7673/build.py --root . --outdir OUTDIR --scratch SCRATCH

Parses the 26 units (13 r33p from proposals.json; 13 from the t1231-5a12d9 edit_spec.csv, re-parsed by that
task's unchanged parse_sources.py into SCRATCH and compared byte-for-byte), classifies them under rule L,
applies rule M, assigns verdicts, runs the seven-cell clause trace (K1-K10) and the ratio re-check, and dry-runs
the approved set on a scratch copy. Reads only outside OUTDIR and SCRATCH. Deterministic output.
"""
import argparse, csv, hashlib, io, json, os, re, subprocess, sys
from fractions import Fraction

sys.dont_write_bytecode = True
TR = "publication/2026-12/TECHNICAL_REPORT.md"
REG = "publication/2026-12/CLAIMS_REGISTER.md"
HEAD = "2ae5bb61cb4373e117b9a3b21bbf1cb996e5230bd0e01bd553d12044edc1d6e1"
R33P = "data/lab/d2_r33p_b6d7cell-t1226-c7633b/proposals.json"
PREV_SPEC = "data/lab/tr_corrections_prep-t1231-5a12d9/edit_spec.csv"
PREV_PARSER = "sim/lab/tr_corrections_prep-t1231-5a12d9/parse_sources.py"
S11P = "data/lab/s11_premise_fixes-t1230-d7fa2e/proposals.csv"
B6 = "data/lab/b6d/"
RB = "research/track-b/B6d-two-body-solver-control/"
REC = B6 + "alg_bound_synthesis-t1225-35a8c1/recheck.csv"
COV = B6 + "alg_bound_synthesis-t1225-35a8c1/coverage.csv"
S5A = B6 + "alg_bound_s5a-t1226-4862d7/"
S5B = B6 + "alg_bound_s5b-t1226-994c1b/"
R5A = RB + "alg-bound-s5a-t1226-4862d7/REPORT.md"
R5B = RB + "alg-bound-s5b-t1226-994c1b/REPORT.md"
R4B = RB + "alg-bound-s4b-t1225-a6a97b/REPORT.md"
R1 = RB + "alg-bound-t1224-4a0c60/REPORT.md"
RSYN = RB + "alg-bound-synthesis-t1225-35a8c1/REPORT.md"
KINDS = {"ESTABLISHED", "MODEL_ASSUMPTION", "DERIVATION", "CONDITIONAL_CONSTRUCTION", "NUMERICAL_OBSERVATION",
         "HYPOTHESIS", "OPEN_QUESTION"}
ID_RE = re.compile(r"(?<![A-Za-z0-9_-])([A-Z][A-Z0-9]{1,4}-[0-9]{2,3})(?![0-9A-Za-z])")  # t1231-5a12d9 pattern
TAG_RE = re.compile(r"\[reg: ([^;\]]+); ([A-Z_]+); ([A-Z-]+)\]")
SUPERSEDED_FIXED = ["five cells only", "three MODERATE uncertified cells"]
KEEP = ["TR40", "TR92", "TR743", "TR1125", "S11-N5-U019", "S11-N5-U020", "S11-N5-U031", "S11-N5-U032", "S11-N5-U035",
        "S11-N5-U044", "S11-N5-U047", "S11-N5-U048", "S11-N5-U051"]
SPEC_COLS = ["unit_id", "group", "source_path", "source_anchor", "line", "old_string", "new_string", "old_sha256",
             "new_sha256", "count_on_line", "count_in_file", "pin_check", "status", "changed_span", "new_line_sha256",
             "note"]


def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def rd(root, rel):
    return open(os.path.join(root, rel), encoding="utf-8", newline="").read()


def rows(root, rel):
    return list(csv.DictReader(io.StringIO(rd(root, rel))))


def diff_span(o, n):
    """Rule M: minimal changed span of a whole-line edit; insertion slide range if zero-width."""
    i = 0
    while i < min(len(o), len(n)) and o[i] == n[i]:
        i += 1
    j = 0
    while j < min(len(o), len(n)) - i and o[-1 - j] == n[-1 - j]:
        j += 1
    a, b = i, len(o) - j
    if a == b:  # pure insertion: compute the slide range (left-aligned .. right-aligned)
        ins = n[a:len(n) - j]
        lo = a
        while lo > 0 and o[lo - 1] == ins[-1]:
            ins = ins[-1] + ins[:-1]
            lo -= 1
        return lo, b
    return a, b


def disjoint(s1, s2):
    """True iff the half-open spans neither overlap nor touch (PREREG §3)."""
    return s1[1] < s2[0] or s2[1] < s1[0]


def load_units(root, scratch):
    L = rd(root, TR).split("\n")
    d = json.load(open(os.path.join(root, R33P), encoding="utf-8"))
    U = []
    for p in d["proposals"]:
        u = dict(unit_id="R33P-" + p["target_id"].replace("T-R31-", "L").replace("T-", ""), group="r33p",
                 source_path=R33P, source_anchor="target_id=%s" % p["target_id"], line=p["line"], file=p["file"],
                 subs=p["substitutions"], pin=p["pre_line_sha256"], new_line_rec=p["new_line"],
                 new_line_sha_rec=p["new_line_sha256"], note=p.get("note", ""))
        U.append(u)
    # re-parse the 13 kept units with the unchanged t1231-5a12d9 parser and compare with its committed output
    out = os.path.join(scratch, "prev_edit_spec_rerun.csv")
    subprocess.run([sys.executable, "-I", os.path.join(root, PREV_PARSER), "--root", root, "--out", out], check=True,
                   capture_output=True)
    same = open(out, "rb").read() == open(os.path.join(root, PREV_SPEC), "rb").read()
    prev = {r["unit_id"]: r for r in rows(root, PREV_SPEC)}
    s11 = {"S11-" + r["unit_id"]: r for r in rows(root, S11P)}
    for k in KEEP:
        r = prev[k]
        hc = json.loads(r["source_hash_checks"])
        u = dict(unit_id=k, group=r["group"], source_path=r["source_path"], source_anchor=r["source_anchor"],
                 line=int(r["recorded_line"]), file=TR, old=r["old_string"] if r["status"] != "NO-PROPOSAL" else None,
                 new=r["new_string"] if r["status"] != "NO-PROPOSAL" else None, hc=hc, note=r["note"],
                 prev_status=r["status"])
        if k in s11:
            u["whole_line"] = True
        U.append(u)
    return U, L, same


def classify(U, L):
    for u in U:
        u["count_file"] = ""
        if u["group"] == "r33p":
            if u["file"] != TR:
                u.update(status="OUT-OF-TARGET", count_line="", pin_check="n/a", old="", new="", span="", newline="")
                continue
            cur = L[u["line"] - 1]
            pin_ok = sha(cur) == u["pin"]
            s, spans, counts = cur, [], []
            for sub in u["subs"]:
                if "append" in sub:
                    spans.append((len(cur), len(cur)))
                    counts.append(1)
                    s = s + sub["append"]
                else:
                    counts.append(cur.count(sub["old"]))
                    a = cur.find(sub["old"])
                    spans.append((a, a + len(sub["old"])))
                    s = s.replace(sub["old"], sub["new"], 1)
            nl_ok = s == u["new_line_rec"] and sha(s) == u["new_line_sha_rec"]
            u["spans"] = spans
            u["old"] = " ‖ ".join(x.get("old", "<append>") for x in u["subs"])
            u["new"] = " ‖ ".join(x.get("new", x.get("append", "")) for x in u["subs"])
            u["new_texts"] = [x.get("new", x.get("append", "")) for x in u["subs"]]
            u["count_line"] = ";".join(map(str, counts))
            u["count_file"] = ";".join(str("\n".join(L).count(x["old"])) if "old" in x else "-" for x in u["subs"])
            u["pin_check"] = "pre_line_sha256=%s new_line=%s" % ("match" if pin_ok else "MISMATCH", "match" if nl_ok else "MISMATCH")
            u["newline"] = s
            u["status"] = "LIVE" if pin_ok and nl_ok and all(c == 1 for c in counts) else (
                "AMBIGUOUS" if any(c > 1 for c in counts) else "STALE")
        else:
            if u["old"] is None:
                u.update(status="NO-PROPOSAL", count_line="", pin_check="n/a", span="", newline="", new_texts=[])
                continue
            cur = L[u["line"] - 1]
            c = cur.count(u["old"])
            u["count_line"] = str(c)
            u["count_file"] = str("\n".join(L).count(u["old"]))
            hc = u["hc"]
            if "old_sha256" in hc:
                pin = sha(u["old"]) == hc["old_sha256"] == sha(cur)
                pname = "old_sha256(old)=old_sha256(line)"
            elif "text_sha256" in hc:
                pin = sha(u["old"]) == hc["text_sha256"] and sha(u["new"]) == hc["proposed_wording_sha256"]
                pname = "text_sha256,proposed_wording_sha256"
            elif "correction_old_sha256" in hc:
                pin = sha(u["old"]) == hc["correction_old_sha256"] and sha(u["new"]) == hc["correction_sha256"]
                pname = "correction_old_sha256,correction_sha256"
            else:
                pin = sha(cur + "\n") == hc["line_sha256_incl_LF"]
                pname = "line_sha256_incl_LF"
            u["pin_check"] = "%s=%s" % (pname, "match" if pin else "MISMATCH")
            a = cur.find(u["old"])
            if u.get("whole_line"):
                u["spans"] = [diff_span(u["old"], u["new"])]
            else:
                u["spans"] = [(a, a + len(u["old"]))]
            u["newline"] = cur.replace(u["old"], u["new"], 1) if c == 1 else ""
            u["new_texts"] = [u["new"]]
            u["status"] = "LIVE" if c == 1 and pin else ("AMBIGUOUS" if c > 1 else "STALE")
        u["span"] = ";".join("%d-%d" % s for s in u["spans"])
    return U


def register(reg):
    R = {}
    for i, s in enumerate(reg.split("\n"), 1):
        c = [x.strip() for x in s.split(" | ")]
        if len(c) == 7 and c[0].startswith("| ") and c[2] in KINDS:
            R.setdefault(c[0][2:].strip(), []).append((i, c[2], c[5]))
    return R


def superseded_fragments(reg):
    out = []
    for i, s in enumerate(reg.split("\n"), 1):
        k = s.find("superseded by")
        if k < 0:
            continue
        for q in re.findall(r'"([^"]*)"', s[:k]):
            for frag in re.split(r"\.\.\.|…", q):
                f = frag.strip().replace("`", "")
                if len(f) >= 20:
                    out.append((i, f))
    return out


# ---------------- seven-cell clause trace (PREREG §6) ----------------
def trace(root):
    T = []
    rec = {r["cell"]: r for r in rows(root, REC)}
    cov = {(r["source"], r["line"]): r for r in rows(root, COV)}
    b5a = {r["cell"]: r for r in rows(root, S5A + "bounds.csv")}
    b5b = {r["cell"]: r for r in rows(root, S5B + "bounds.csv")}
    rep = rows(root, S5B + "repro.csv")
    reg = rd(root, REG)
    r5a, r5b, r4b, r1, rsyn = rd(root, R5A), rd(root, R5B), rd(root, R4B), rd(root, R1), rd(root, RSYN)
    want = {"P1": ("G_ref", "24", "two", "X3"), "S1": ("G_h16", "24", "two", "X3"), "S2": ("G_h32", "36", "origin", "X2"),
            "S3": ("G_h32", "36", "origin", "X3"), "S4": ("G_r52", "36", "origin", "X1"),
            "C1": ("G_ref", "36", "origin", "X2"), "C2": ("G_r80", "24", "two", "X3")}
    ratio = []
    for c, (g, r0, bc, q) in want.items():
        src = rec[c]["verdict_source"] if c in rec else b5a[c]["committed_source"]
        f, ln = src.rsplit(":", 1)
        cv = cov.get((f, ln))
        bfile = rec[c]["bounds_file"] if c in rec else S5A + "bounds.csv"
        # ADDENDUM_1 item 1 + ADDENDUM_2: quantity (and grid) from the cell's own bounds row
        brow = [r for r in rows(root, bfile) if r["cell"] == c or r["cell"].startswith(c + " ")]
        lab_ok = True
        if len(brow) == 1 and "grid" not in brow[0]:
            tok = brow[0]["cell"].split(" ")
            brow[0] = dict(brow[0], grid=tok[1])
            lab_ok = ("R0=" + r0) in tok and any(t.startswith("bc=" + bc) for t in tok)
        got = (cv["grid"], cv["R0"], cv["bc"], brow[0]["quantity"], brow[0]["grid"]) if cv and len(brow) == 1 else None
        ok = got is not None and lab_ok and got[0] == g == got[4] and got[1] == r0 and got[2].startswith(bc) and q in got[3]
        T.append(("K1", c, "grid,R0,centre,quantity = %s" % ",".join(want[c]),
                  "%s row %s (grid,R0,bc); %s row %s (quantity,grid) -> %s" % (COV, src, bfile, c, got), ok))
        if c in rec:
            B, m = Fraction(rec[c]["B_tot_pp"]), Fraction(rec[c]["margin_cert_pp"])
            vd = rec[c]["coverage_status"].startswith("CERTIFIED-BELOW-MARGIN")
            bf = rec[c]["bounds_file"]
            # ADDENDUM_3 item 3: bounds rows filtered to the cell (addendum-2 matching rule), exactly one row
            bv = [r for r in rows(root, bf) if r.get("cell", "") == c or r.get("cell", "").startswith(c + " ")]
            vd = vd and len(bv) == 1 and bv[0].get("verdict", "").startswith("BOUND-BELOW-MARGIN")
            loc = "%s cell=%s; %s verdict" % (REC, c, bf)
        else:
            B, m = Fraction(b5a[c]["B_tot_pp_rounded_up"]), Fraction(b5a[c]["margin_pp_rounded_down"])
            vd = b5a[c]["verdict"] == "BOUND-BELOW-MARGIN"
            loc = "%sbounds.csv cell=%s" % (S5A, c)
        ratio.append((c, loc, str(B), str(m), "%.6g" % float(B / m), B < m, vd))
        T.append(("K2", c, "BOUND-BELOW-MARGIN and B_tot/margin<1", loc, vd and B < m))
    T.append(("K3", "S1", "A3-A6; A4 = uncertified 1e-10 F allowance; A5 = inferred G_h16 tool equivalence",
              R4B + " premise table rows A4, A5; 'A3–A6'",
              "| A4 | Uncertified F evaluation-rounding allowance of $10^{-10}$" in r4b and "| A5 | Equivalence of `algb_ckpt` and the stage-1 tool on G_h16, inferred" in r4b and "A3–A6" in r4b))
    T.append(("K3b", "P1,S2-S4", "stage-1 §3 Lemma 1 .. Proposition 4, premises", R1 + " Lemma 1, Corollary 2, Proposition 3, Proposition 4",
              all(x in r1 for x in ("**Lemma 1", "**Corollary 2.", "**Proposition 3", "**Proposition 4",
                                    "(P1)", "(P2)", "(P3)", "(P4)"))))  # ADDENDUM_3 item 3: premise labels
    pc = rows(root, S5A + "premise_checks.csv")
    pc = [r for r in pc if not r["check"].startswith("info")]  # ADDENDUM_1 item 2: info rows carry no ok flag
    cells = {r["cell"] for r in pc}
    T.append(("K4", "C1,C2", "Lemma 1, Corollary 2, Proposition 3 re-checked per matrix in stage 5a",
              S5A + "premise_checks.csv (%d non-info rows, all ok=1, cells C1 and C2); " % len(pc) + R5A + " §2 item D",
              {"C1", "C2"} <= cells and all(r["ok"] == "1" for r in pc) and "Lemma 1" in r5a and "Corollary 2" in r5a and "Proposition 3" in r5a))
    T.append(("K5", "C2", "inherited uncertified 1e-10 F allowance; proxy check (iv) NOT AVAILABLE",
              S5A + "bounds.csv C2 proxy_iv; " + R5A + " §3 item 4 and 'F_EVAL_UNCERT'",
              b5a["C2"]["proxy_iv"].startswith("(iv) NOT AVAILABLE") and "`NOT AVAILABLE`" in r5a and "F_EVAL_UNCERT" in r5a and "1e-10" in r5a))
    mism = [r for r in rep if r["match"] == "0"]
    T.append(("K6", "C3", "NOT-CERTIFIED; one E_tot string mismatch; no bound; G_h16 R0=36 origin X2",
              S5B + "bounds.csv C3; " + S5B + "repro.csv (match=0 rows); " + COV + " stage2/verdict.csv:113",
              b5b["C3"]["verdict"] == "NOT-CERTIFIED" and b5b["C3"]["B_tot_pp_rounded_up"] == "" and len(mism) == 1
              and mism[0]["field"] == "E_tot" and cov[(B6 + "stage2/verdict.csv", "113")]["grid"] == "G_h16"
              and cov[(B6 + "stage2/verdict.csv", "113")]["R0"] == "36"
              and cov[(B6 + "stage2/verdict.csv", "113")]["bc"].startswith("origin")  # ADDENDUM_3 item 3
              and cov[(B6 + "stage2/verdict.csv", "113")]["quantity"] == "X2"))
    v117 = rd(root, B6 + "stage2/verdict.csv").split("\n")[116]
    T.append(("K7", "aggregate", "origin X2 aggregate stage2/verdict.csv:117 not covered, 2/12",
              B6 + "stage2/verdict.csv:117; " + R5B + " §7 row",
              v117.startswith("bound,ALL,ALL,X2,") and "'HOLDS': 12" in v117 and "**still not covered**: 2/12" in r5b))
    T.append(("K8", "scope", "no bound on discretisation, box, continuum or joint-limit error; joint limit UNDECIDED (B6D-31)",
              R5A + " §10 'Not claimed'; " + R5B + " scope sentence; " + REG + " B6D-31 row",
              "Nothing here bears on discretisation, box or continuum error, on the joint-limit verdicts" in r5a
              and "**Scope sentence (N3).**" in r5b and any(s.startswith("| B6D-31 |") and "UNDECIDED" in s for s in reg.split("\n"))))
    T.append(("K9", "P1,S1", "excesses 0.0015 pp (G_ref) and 0.0263 pp (G_h16) at R0=24 exceed the certified bound",
              REC + " P1,S1 margin_indep_pp and B_tot_pp; " + B6 + "stage2b/verdict.csv:28, :34",
              rec["P1"]["margin_indep_pp"] == "0.0015000000" and rec["S1"]["margin_indep_pp"] == "0.0263000000"
              and rec["P1"]["verdict_source"].endswith(":28") and rec["S1"]["verdict_source"].endswith(":34")
              and Fraction(rec["P1"]["B_tot_pp"]) < Fraction("0.0015") and Fraction(rec["S1"]["B_tot_pp"]) < Fraction("0.0263")))
    lo, hi = rec["S4"]["enc_lo"].split("/"), rec["S4"]["enc_hi"].split("/")
    e_lo, e_hi = Fraction(int(lo[0]), int(lo[1])), Fraction(int(hi[0]), int(hi[1]))
    T.append(("K10", "S4 (line 814)", "converged X1-1 in [2.0060619631, 2.0069394562]% above 2% (synthesis L7)",
              REC + " S4 enc_lo/enc_hi; " + RSYN + " L7",
              e_lo == Fraction("2.0060619631") and e_hi == Fraction("2.0069394562") and e_lo > 2 and "| L7 |" in rsyn))
    return T, ratio


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--scratch", required=True)
    a = ap.parse_args()
    root = a.root
    os.makedirs(a.scratch, exist_ok=True)
    trtext = rd(root, TR)
    assert sha(trtext) == HEAD, "report is not the recorded head"
    U, L, prev_same = load_units(root, a.scratch)
    assert len(U) == 27  # 26 units + T-S2-53 (out of target file)
    U = classify(U, L)
    reg = rd(root, REG)
    R = register(reg)
    frags = [f for _, f in superseded_fragments(reg)] + SUPERSEDED_FIXED
    ODdocs = rd(root, "docs/research/OWNER_DECISIONS.md")
    T, ratio = trace(root)
    trace_ok = all(t[4] for t in T)
    std7 = json.load(open(os.path.join(root, R33P), encoding="utf-8"))["std7_block"]
    # rule M on shared lines
    byline = {}
    for u in U:
        if u["status"] in ("LIVE",) and u["file"] == TR:
            byline.setdefault(u["line"], []).append(u)
    for ln, us in byline.items():
        for x in us:
            x.setdefault("partners", [])
        for i in range(len(us)):
            for j in range(i + 1, len(us)):
                x, y = us[i], us[j]
                clash = any(not disjoint(s1, s2) for s1 in x["spans"] for s2 in y["spans"])
                x["partners"].append((y["unit_id"], clash))
                y["partners"].append((x["unit_id"], clash))
    C = []
    for u in U:
        reasons, verdict = [], None
        if u["status"] == "OUT-OF-TARGET":
            verdict = "NOT-ASSESSED"
            reasons.append("target file %s is outside the technical-report set" % u["file"])
        elif u["status"] == "NO-PROPOSAL":
            verdict = "NOT-ASSESSED"
            reasons.append("no recorded proposal")
        elif u["status"] != "LIVE":
            verdict = "CONFLICT-WITH-OTHER-UNIT" if u["status"] == "AMBIGUOUS" else "CONFLICT-WITH-REGISTER"
            reasons.append("status " + u["status"])
        sup = [f for f in frags for t in u.get("new_texts", []) if f in t.replace("`", "")]
        ids_old, ids_new = set(), set()
        for t in u.get("new_texts", []):
            for m in ID_RE.findall(t):
                if m not in R or len(R[m]) != 1:
                    ids_old.add(m)
                    if not (m.startswith("OD-") and m in ODdocs):
                        ids_new.add(m)
        tagbad = []
        for m in TAG_RE.finditer(u.get("newline", "")):
            e = R.get(m.group(1))
            if not e or len(e) != 1 or e[0][1] != m.group(2) or e[0][2] != m.group(3):
                tagbad.append(m.group(0))
        clash = [p for p, c in u.get("partners", []) if c]
        okpart = [p for p, c in u.get("partners", []) if not c]
        block = u["group"] == "r33p" and any(std7 in t or std7[0].lower() + std7[1:-1] in t for t in u.get("new_texts", []))
        if verdict is None:
            if sup or tagbad or ids_new:
                verdict = "CONFLICT-WITH-REGISTER"
            elif clash:
                verdict = "NEEDS-REVIEWER-CHOICE"
            elif u["group"] == "r33p" and not trace_ok:
                verdict = "CONFLICT-WITH-REGISTER"
                reasons.append("clause trace FAIL")
            else:
                verdict = "VERIFIED-AGAINST-SOURCE"
        if sup:
            reasons.append("superseded clause(s): " + "; ".join(sorted(set(sup))))
        if tagbad:
            reasons.append("tag mismatch: " + "; ".join(tagbad))
        if ids_old:
            reasons.append("unresolved claim IDs (t1231-5a12d9 rule): " + ",".join(sorted(ids_old)) +
                           ("; resolved under the PREREG §5 OD rule" if not ids_new else "; still unresolved under the PREREG §5 rule: " + ",".join(sorted(ids_new))))
        if clash:
            reasons.append("rule M overlap/touch on line %d with %s" % (u["line"], ",".join(clash)))
        if okpart:
            reasons.append("shares line %d with %s, spans disjoint" % (u["line"], ",".join(okpart)))
        u["verdict"], u["reasons"], u["block"] = verdict, reasons, block
        u["ids_rule_old"] = "CONFLICT" if ids_old else "ok"
    # header-note dependency (PREREG §5)
    appr_lines = {u["line"] for u in U if u["verdict"] == "VERIFIED-AGAINST-SOURCE" and u["file"] == TR}
    for u in U:
        if u["unit_id"] == "R33P-HDR" and u["verdict"] == "VERIFIED-AGAINST-SOURCE":
            m = re.search(r"Lines ([0-9, and]+) are qualified", u["new"])
            listed = [int(x) for x in re.findall(r"[0-9]+", m.group(1))] if m else []
            miss = [x for x in listed if x != 378 and x not in appr_lines]
            if miss or not listed:
                u["verdict"] = "CONFLICT-WITH-OTHER-UNIT"
                u["reasons"].append("header note lists lines not in the approved set: " + ",".join(map(str, miss)))
    A = [u for u in U if u["verdict"] == "VERIFIED-AGAINST-SOURCE"]
    lines = sorted(u["line"] for u in A)
    assert len(lines) == len(set(lines)), "two approved units on one line"
    P = list(L)
    for u in A:
        P[u["line"] - 1] = u["newline"]
    post = "\n".join(P)
    os.makedirs(a.outdir, exist_ok=True)
    dr = os.path.join(a.scratch, "TECHNICAL_REPORT.dryrun.md")
    open(dr, "w", encoding="utf-8", newline="").write(post)
    changed = [i + 1 for i in range(len(L)) if L[i] != P[i]]
    assert changed == lines

    def w(name, header, data):
        b = io.StringIO()
        cw = csv.writer(b, lineterminator="\n")
        cw.writerow(header)
        cw.writerows(data)
        open(os.path.join(a.outdir, name), "w", encoding="utf-8", newline="").write(b.getvalue())

    U.sort(key=lambda u: (u["file"] != TR, u["line"], u["unit_id"]))
    w("edit_spec.csv", SPEC_COLS, [[u["unit_id"], u["group"], u["source_path"], u["source_anchor"], u["line"],
                                    u.get("old") or "", u.get("new") or "", sha(u["old"]) if u.get("old") else "",
                                    sha(u["new"]) if u.get("new") else "", u.get("count_line", ""), u.get("count_file", ""),
                                    u.get("pin_check", ""), u["status"], u.get("span", ""),
                                    sha(u["newline"]) if u.get("newline") else "", u.get("note", "")] for u in U])
    w("consistency.csv", ["unit_id", "line", "status", "verdict", "applicable", "seven_cell_block", "claim_id_rule_t1231_5a12d9",
                          "prev_package_status", "reasons"],
      [[u["unit_id"], u["line"], u["status"], u["verdict"], "yes" if u["verdict"] == "VERIFIED-AGAINST-SOURCE" else "no",
        "yes" if u.get("block") else "no", u["ids_rule_old"], u.get("prev_status", "r31 string replaced"),
        " | ".join(u["reasons"])] for u in U])
    w("clause_trace.csv", ["clause", "cells", "statement_in_block", "primary_record", "result"],
      [[t[0], t[1], t[2], t[3], "PASS" if t[4] else "FAIL"] for t in T])
    w("ratio_recheck.csv", ["cell", "source", "B_tot_pp", "margin_pp", "B_over_margin", "B_lt_margin", "recorded_verdict_ok"],
      [[r[0], r[1], r[2], r[3], r[4], r[5], r[6]] for r in ratio])
    rec = {"task": "t1231-ac7673", "status": "PREPARED-NOT-APPLIED", "file": TR, "pre_sha256": HEAD, "post_sha256": sha(post),
           "line_count": len(P) - 1 if P and P[-1] == "" else len(P),  # ADDENDUM_3 item 1: LF-terminated lines
           "approved_lines": lines,
           "lines": [{"line": u["line"], "unit_id": u["unit_id"], "old_line_sha256": sha(L[u["line"] - 1]),
                      "new_line_sha256": sha(u["newline"])} for u in sorted(A, key=lambda u: u["line"])],
           "requires": ["OD-016 RESOLVED", "OD-019 RESOLVED"]}
    open(os.path.join(a.outdir, "approved.json"), "w", encoding="utf-8", newline="").write(json.dumps(rec, indent=1, sort_keys=True) + "\n")
    open(os.path.join(a.outdir, "dryrun_sha256.txt"), "w", encoding="utf-8", newline="").write(
        "pre %s\npost %s\nchanged_lines %s\n" % (HEAD, sha(post), ",".join(map(str, changed))))
    cnt = {}
    for u in U:
        cnt[u["verdict"]] = cnt.get(u["verdict"], 0) + 1
    print("build: units=%d prev_parser_rerun_identical=%s trace=%s verdicts %s approved=%d post=%s" % (
        len(U), prev_same, "PASS" if trace_ok else "FAIL", " ".join("%s=%d" % kv for kv in sorted(cnt.items())), len(A), sha(post)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
