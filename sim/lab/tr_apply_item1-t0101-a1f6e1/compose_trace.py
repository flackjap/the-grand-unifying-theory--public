#!/usr/bin/env python3
"""Task t0101-a1f6e1, Part B (PREREG_ADDENDUM_1): compose lines 1107 and 1117 mechanically, add the r33p header note
to line 20, and check the composition by script (T1-T7). Reads only, except the three output files.

REVISION 1 (PREREG_ADDENDUM_2 §1): the output is a PREPARED, NOT APPLIED proposal. T1-T7 are text-identity and
inherited-trace checks: T1 accepts the t1231-ac7673 clause_trace.csv PASS column as given and does not re-derive
the seven-cell figures, premises, exclusions, aggregate coverage or header claims from the stage-5a/5b bounds,
recheck and coverage records. The cross-provider review showed that they still pass when those records are absent
and the inherited table is truncated. They are therefore NOT the primary-record trace the task requires for
application. run_all.sh writes the composed file only to scratch.

    python3 -I compose_trace.py --post-a POST_A --out-post OUT --outdir DIR

POST_A must hash to the Part A pin. Writes DIR/composed_units.csv and DIR/clause_trace.csv, and the composed report
to OUT. Exits 0 only if every trace row is PASS.
"""
import argparse, csv, difflib, hashlib, json, re, sys

AC = "data/lab/tr_corrections_consolidated-t1231-ac7673/"
S11 = "data/lab/s11_premise_fixes-t1230-d7fa2e/"
R33P = "data/lab/d2_r33p_b6d7cell-t1226-c7633b/proposals.json"
REG = "publication/2026-12/CLAIMS_REGISTER.md"
POST_A = "4f8262c8e64d8fe1d587d94e35dd9cd3b569ec10230a8a9946d94588e801db2c"
PAIRS = [("R33P-L1107", "S11-N5-U044"), ("R33P-L1117", "S11-N5-U051")]
CARRIER = {  # PREREG_ADDENDUM_1 rule 5 (fixed before composition)
    "the capped solves still carry no algebraic-error certificate": "The capped solves carry no algebraic-error certificate",
    "for the converged solves B6D-11 stays partly answered": "For the converged solves B6D-11 is partly answered",
    "B6D-20 stays partly answered for its first item": "partly answered: P1 at `G_ref`, S1 at `G_h16` and C2 at `G_r80`, all at `R0=24`",
    "the other two-centre solves outside the seven cells stay open": "open for the other two-centre solves",
}
CARRIER_KEYS = {"the capped solves still carry no algebraic-error certificate": ["capped solves", "no algebraic-error certificate"],
                "for the converged solves B6D-11 stays partly answered": ["converged solves", "partly answered"],
                "B6D-20 stays partly answered for its first item": ["partly answered"],
                "the other two-centre solves outside the seven cells stay open": ["two-centre solves", "stay open"]}
SUPERSEDED_FIXED = ["five cells only", "three MODERATE uncertified cells"]
R33P_LINES = [440, 445, 477, 682, 683, 793, 814, 843, 1107, 1115, 1117, 1118]


def h(s):
    return hashlib.sha256(s.encode("utf-8") if isinstance(s, str) else s).hexdigest()


def norm(s):
    return s.lower().replace("`", "").replace("$", "")


def superseded_fragments(reg):  # same extraction as t1231-ac7673 build.py superseded_fragments (not imported)
    out = []
    for s in reg.split("\n"):
        k = s.find("superseded by")
        if k < 0:
            continue
        for q in re.findall(r'"([^"]*)"', s[:k]):
            for frag in re.split(r"\.\.\.|…", q):
                f = frag.strip().replace("`", "")
                if len(f) >= 20:
                    out.append(f)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--post-a", required=True)
    ap.add_argument("--out-post", required=True)
    ap.add_argument("--outdir", required=True)
    a = ap.parse_args()
    src = open(a.post_a, "rb").read()
    assert h(src) == POST_A, "POST_A is not the Part A result"
    spec = {r["unit_id"]: r for r in csv.DictReader(open(AC + "edit_spec.csv", encoding="utf-8", newline=""))}
    props = {r["unit_id"]: r for r in csv.DictReader(open(S11 + "proposals.csv", encoding="utf-8", newline=""))}
    verd = {r["unit_id"]: r for r in csv.DictReader(open(S11 + "verdicts.csv", encoding="utf-8", newline=""))}
    r33 = json.load(open(R33P, encoding="utf-8"))
    reg = open(REG, encoding="utf-8").read()
    RL = reg.split("\n")
    ct = list(csv.DictReader(open(AC + "clause_trace.csv", encoding="utf-8", newline="")))
    L = src.decode("utf-8").split("\n")
    T, units = [], []

    def t(cid, line, what, rec, ok):
        T.append([cid, line, what, rec, "PASS" if ok else "FAIL"])

    t("T1", "all", "ac7673 seven-cell clause trace rows all PASS (%d rows)" % len(ct), AC + "clause_trace.csv",
      len(ct) > 0 and all(r["result"] == "PASS" for r in ct))
    t("T1", "all", "std7_block sha256 equals recorded std7_sha256", R33P, h(r33["std7_block"]) == r33["std7_sha256"])
    frags = superseded_fragments(reg) + SUPERSEDED_FIXED
    for ru, su in PAIRS:
        R, S = spec[ru], spec[su]
        n = int(R["line"])
        pre = L[n - 1]  # lines 1107/1117 are untouched by Part A
        oseg, nseg = R["old_string"].split(" ‖ "), R["new_string"].split(" ‖ ")
        rng = []
        for o in oseg:
            assert pre.count(o) == 1, (ru, o)
            s0 = pre.find(o)
            rng.append((s0, s0 + len(o)))
        s11_new = pre.replace(S["old_string"], S["new_string"])
        assert pre.count(S["old_string"]) == 1
        ops = [op for op in difflib.SequenceMatcher(None, pre, s11_new, autojunk=False).get_opcodes() if op[0] != "equal"]
        keep, drop = [], []
        for op in ops:
            tag, i1, i2 = op[:3]
            if tag == "insert":
                ov = any(s < i1 < e for s, e in rng)
            else:
                ov = any(i1 < e and i2 > s for s, e in rng)
            (drop if ov else keep).append(op)
        edits = [(s, e, nseg[k], 1) for k, (s, e) in enumerate(rng)] + \
                [(op[1], op[2], s11_new[op[3]:op[4]], 0) for op in keep]
        # descending position; at a tie the r33p replacement (flag 1) is applied first so the insertion lands before it
        edits.sort(key=lambda x: (x[0], x[3]), reverse=True)
        new = pre
        for s, e, txt, _ in edits:
            new = new[:s] + txt + new[e:]
        units.append({"unit_id": "COMPOSED-L%d" % n, "line": n, "sources": ru + "+" + su,
                      "kept_s11_ops": ";".join("%s@%d:%s" % (o[0], o[1], s11_new[o[3]:o[4]]) for o in keep),
                      "dropped_s11_ops": ";".join("%s@%d:%s" % (o[0], o[1], s11_new[o[3]:o[4]]) for o in drop),
                      "old_line_sha256": h(pre), "new_line_sha256": h(new), "old_line": pre, "new_line": new})
        L[n - 1] = new
        # T1 r33p verbatim
        for k, ns in enumerate(nseg):
            t("T1", n, "r33p new segment %d verbatim" % (k + 1), AC + "edit_spec.csv " + ru, new.count(ns) == 1)
        t("T1", n, "seven-cell block == std7_block", R33P, r33["std7_block"] in new)
        t("T1", n, "r33p pre_line hash matches", R33P + " / edit_spec pin_check", R["pin_check"].endswith("match") and "pre_line_sha256=match" in R["pin_check"])
        # T2 kept S11 insertions verbatim; S11 source equality and verdict
        for op in keep:
            t("T2", n, "kept S11 op %s@%d verbatim in composed line" % (op[0], op[1]), S11 + "proposals.csv " + su[4:],
              new.count(s11_new[op[3]:op[4]]) == 1)
        p = props[su[4:]]
        t("T2", n, "edit_spec S11 new_string == proposals.csv new_text (and old)", S11 + "proposals.csv " + su[4:],
          p["new_text"] == S["new_string"] and p["old_text"] == S["old_string"])
        t("T2", n, "s11 verdict MISSING-PREMISE-CONFIRMED", S11 + "verdicts.csv " + su[4:],
          verd[su[4:]]["verdict"] == "MISSING-PREMISE-CONFIRMED")
        # T3 qualifiers on register lines; kept verbatim or carried by r33p
        dropped_txt = " ".join(s11_new[o[3]:o[4]] for o in drop)
        for q in json.loads(p["qualifiers_json"]):
            rl = RL[q["src_line"] - 1]
            onreg = (q["text"] in rl) if q["mode"] == "verbatim" else (norm(q["text"]) in norm(rl))
            t("T3", n, "qualifier on register line (%s): %s" % (q["mode"], q["text"]), "%s:%d" % (REG, q["src_line"]), onreg)
            if q["text"] in dropped_txt:
                c = CARRIER.get(q["text"])
                t("T3", n, "dropped qualifier carried by r33p phrase: %s" % c, "PREREG_ADDENDUM_1 rule 5",
                  c is not None and c in new)
                t("T3", n, "carrier key words on the same register line", "%s:%d" % (REG, q["src_line"]),
                  all(k in rl for k in CARRIER_KEYS.get(q["text"], ["<none>"])))
            else:
                t("T3", n, "kept qualifier verbatim in composed line", S11 + "proposals.csv " + su[4:], q["text"] in new)
        for f in frags:
            if f in new:
                t("T4", n, "superseded fragment present: %s" % f, REG, False)
        t("T4", n, "no superseded fragment (%d checked)" % len(frags), REG + " 'superseded by' notes", not any(f in new for f in frags))
    # header note
    H = spec["R33P-HDR"]
    assert H["old_string"] == "<append>"
    hdr_pre = L[19]
    L[19] = hdr_pre + H["new_string"]
    t("T5", 20, "header line new hash == edit_spec new_line_sha256", AC + "edit_spec.csv R33P-HDR", h(L[19]) == H["new_line_sha256"])
    m = re.search(r"Lines ([0-9, and]+?) are qualified", H["new_string"])
    listed = sorted(int(x) for x in re.findall(r"\d+", m.group(1))) if m else []
    t("T5", 20, "header line list %s == applied r33p lines" % listed, AC + "edit_spec.csv R33P-*", listed == R33P_LINES)
    for ln in R33P_LINES:
        u = spec["R33P-L%d" % ln]
        ok = all(L[ln - 1].count(ns) == 1 for ns in u["new_string"].split(" ‖ "))
        t("T5", ln, "r33p qualification present on listed line", AC + "edit_spec.csv R33P-L%d" % ln, ok)
    t("T4", 20, "no superseded fragment in header note", REG, not any(f in H["new_string"] for f in frags))
    units.append({"unit_id": "R33P-HDR", "line": 20, "sources": "R33P-HDR (verbatim append)", "kept_s11_ops": "",
                  "dropped_s11_ops": "", "old_line_sha256": h(hdr_pre), "new_line_sha256": h(L[19]),
                  "old_line": hdr_pre, "new_line": L[19]})
    A0 = src.decode("utf-8").split("\n")
    ch = [i + 1 for i in range(len(L)) if L[i] != A0[i]]
    t("T7", "all", "lines changed from Part A file == {20,1107,1117}; 1114 unchanged", "composed file", ch == [20, 1107, 1117])
    out = "\n".join(L).encode("utf-8")
    open(a.out_post, "wb").write(out)
    with open(a.outdir + "/clause_trace.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["check", "line", "statement", "primary_record", "result"])
        w.writerows(T)
    with open(a.outdir + "/composed_units.csv", "w", encoding="utf-8", newline="") as f:
        k = ["unit_id", "line", "sources", "kept_s11_ops", "dropped_s11_ops", "old_line_sha256", "new_line_sha256", "old_line", "new_line"]
        w = csv.DictWriter(f, fieldnames=k, lineterminator="\n")
        w.writeheader()
        w.writerows(sorted(units, key=lambda u: u["line"]))
    nf = sum(1 for r in T if r[4] != "PASS")
    print("compose_trace: %d checks, %d FAIL; composed post sha256 %s" % (len(T), nf, h(out)))
    return 0 if nf == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
