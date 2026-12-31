#!/usr/bin/env python3
"""Task t1231-5a12d9: consistency verdicts (PREREG §6) and dry run of the applicable set (PREREG §5).

    python3 -I sim/lab/tr_corrections_prep-t1231-5a12d9/dry_run.py --root ROOT --spec EDIT_SPEC_CSV --outdir DATA_DIR --scratch SCRATCH_DIR

Never writes to ROOT/publication. The post-edit report is written only to SCRATCH_DIR/TECHNICAL_REPORT.dryrun.md.
Writes DATA_DIR/consistency.csv, dryrun.diff, dryrun_sha256.txt, approved.json.
"""
import argparse, csv, difflib, hashlib, io, json, os, re, sys

TR = "publication/2026-12/TECHNICAL_REPORT.md"
REG = "publication/2026-12/CLAIMS_REGISTER.md"
HEAD = "2ae5bb61cb4373e117b9a3b21bbf1cb996e5230bd0e01bd553d12044edc1d6e1"
SUP = []
KINDS = {"ESTABLISHED", "MODEL_ASSUMPTION", "DERIVATION", "CONDITIONAL_CONSTRUCTION", "NUMERICAL_OBSERVATION", "HYPOTHESIS", "OPEN_QUESTION"}
ID_RE = re.compile(r"(?<![A-Za-z0-9_-])([A-Z][A-Z0-9]{1,4}-[0-9]{2,3})(?![0-9A-Za-z])")
TAG_RE = re.compile(r"\[reg: ([^;\]]+); ([A-Z_]+); ([A-Z-]+)\]")
SUMS = {"data/lab/known_defects_annex-t1230-774401/items.csv": "data/lab/known_defects_annex-t1230-774401/SHA256SUMS.txt",
        "data/lab/s11_premise_fixes-t1230-d7fa2e/proposals.csv": "data/lab/s11_premise_fixes-t1230-d7fa2e/SHA256SUMS.txt",
        "data/lab/s11_premise_fixes-t1230-d7fa2e/verdicts.csv": "data/lab/s11_premise_fixes-t1230-d7fa2e/SHA256SUMS.txt",
        "data/lab/c1n01_priorart-t1228-20156b/sentence_verdicts.csv": "data/lab/c1n01_priorart-t1228-20156b/SHA256SUMS.txt"}


def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def register(reg_text):
    R = {}
    for i, s in enumerate(reg_text.split("\n"), 1):
        c = [x.strip() for x in s.split(" | ")]
        if len(c) == 7 and c[0].startswith("| ") and c[2] in KINDS:
            R.setdefault(c[0][2:].strip(), []).append((i, c[2], c[5]))
    return R


def superseded_fragments(reg_text):
    """PREREG_ADDENDUM_1 rule S, steps 1-3: (register line, normalised fragment) pairs."""
    out = []
    for i, s in enumerate(reg_text.split("\n"), 1):
        k = s.find("superseded by")
        if k < 0:
            continue
        for q in re.findall(r'"([^"]*)"', s[:k]):
            for frag in re.split(r"\.\.\.|…", q):
                f = frag.strip().replace("`", "")
                if len(f) >= 20:
                    out.append((i, f))
    return out


def sums_check(root, src):
    f = SUMS.get(src)
    if not f or not os.path.exists(os.path.join(root, f)):
        return "no-sums-file"
    want = {}
    for ln in open(os.path.join(root, f), encoding="utf-8"):
        p = ln.split()
        if len(p) == 2:
            want[os.path.basename(p[1])] = p[0]
    got = hashlib.sha256(open(os.path.join(root, src), "rb").read()).hexdigest()
    w = want.get(os.path.basename(src))
    return "not-listed" if w is None else ("match" if w == got else "MISMATCH")


def verdicts(root, tr, spec, R):
    L = tr.split("\n")
    by = {u["unit_id"]: u for u in spec}
    out = []
    for u in spec:
        hc = json.loads(u["source_hash_checks"])
        old, new, st = u["old_string"], u["new_string"], u["status"]
        cur = [int(x) for x in u["current_line"].split(";") if x]
        line = L[cur[0] - 1] if len(cur) == 1 else None
        mism = []
        if u["group"] == "OD-016" and line is not None:
            if u["unit_id"] == "OD016-HDR":
                if line != old:
                    mism.append("line20!=recorded pre-edit line")
            else:
                if sha(line) != hc["r31_line_before"]:
                    mism.append("current line sha != dispositions sha256_line_before")
                if sha(line) != hc["r31_pretask_line_sha"]:
                    mism.append("current line sha != pretask_lines.json line")
        if u["unit_id"] == "TR40":
            if sha(old) != hc["text_sha256"]:
                mism.append("old sha != text_sha256")
            if sha(new) != hc["proposed_wording_sha256"]:
                mism.append("new sha != proposed_wording_sha256")
        if u["unit_id"] in ("TR92", "TR743"):
            if sha(old) != hc["correction_old_sha256"]:
                mism.append("old sha != correction_old_sha256")
            if sha(new) != hc["correction_sha256"]:
                mism.append("new sha != correction_sha256")
        if u["unit_id"] == "TR1125" and hc["hash_matched_lines"] != [1125]:
            mism.append("recorded line hash matched lines %s" % hc["hash_matched_lines"])
        if u["group"] == "S11" and old and line is not None:
            if sha(old) != hc["old_sha256"]:
                mism.append("old sha != proposals old_sha256")
            if line != old:
                mism.append("old_text is not the whole current line")
        ids = sorted(set(ID_RE.findall(new or "")))
        reg_cells, rconf = [], []
        for i in ids:
            e = R.get(i, [])
            if len(e) != 1:
                rconf.append("%s: %d register entry rows" % (i, len(e)))
                reg_cells.append("%s=absent" % i if not e else "%s=multiple" % i)
            else:
                reg_cells.append("%s=%s/%s(reg:%d)" % (i, e[0][1], e[0][2], e[0][0]))
        for tid, k, s in TAG_RE.findall(new or ""):
            e = R.get(tid.strip(), [])
            if len(e) == 1 and (e[0][1] != k or e[0][2] != s):
                rconf.append("tag %s; %s; %s vs register %s/%s" % (tid, k, s, e[0][1], e[0][2]))
        nn, no = (new or "").replace("`", ""), (old or "").replace("`", "")
        sup = {}
        for ln, f in SUP:  # PREREG_ADDENDUM_1 rule S, steps 4-5
            if nn.count(f) > no.count(f):
                sup.setdefault(f, []).append(ln)
        sup_txt = ["superseded clause \"%s\" (reg:%s)" % (f, ",".join(map(str, sorted(set(l))))) for f, l in sorted(sup.items())]
        rconf += sup_txt
        new_ids = sorted(set(ids) - set(ID_RE.findall(old or "")))  # informational only; not a verdict input (REPORT D1)
        rconf_new = [x for x in rconf if x.split(":")[0] in new_ids]
        hdr_conf = []
        if u["unit_id"] == "OD016-HDR":
            m = re.search(r"lines ([0-9, and]+) are qualified", new)
            listed = [int(x) for x in re.findall(r"[0-9]+", m.group(1))] if m else []
            for n in listed:
                if n == 378:
                    continue
                v = by.get("OD016-L%d" % n)
                if v is None or v["status"] != "LIVE" or v["current_line"] != str(n):
                    hdr_conf.append("listed line %d: unit %s status %s" % (n, "OD016-L%d" % n, v["status"] if v else "absent"))
        partner_names = u["overlap_with"]
        if st == "STALE":
            verdict, why = "STALE", "old string occurs 0 times"
        elif st == "OVERLAP" or (st == "AMBIGUOUS" and partner_names) or hdr_conf:
            verdict = "CONFLICT-WITH-OTHER-UNIT"
            why = "; ".join(filter(None, ["status %s with %s" % (st, partner_names) if partner_names else "", "; ".join(hdr_conf)]))
            if rconf:
                why += "; also (register): " + "; ".join(rconf)
        elif st in ("NO-PROPOSAL", "AMBIGUOUS"):
            verdict, why = "NOT-ASSESSED", "status %s" % st
        elif rconf:
            verdict, why = "CONFLICT-WITH-REGISTER", "; ".join(rconf)
        elif mism:
            verdict, why = "SOURCE-MISMATCH", "; ".join(mism)
        else:
            verdict, why = "VERIFIED-AGAINST-SOURCE", "all recorded source hashes match; register IDs resolve"
        out.append(dict(unit_id=u["unit_id"], status=st, verdict=verdict, reason=why,
                        source_hash_mismatches="; ".join(mism) or "none",
                        source_file_vs_task_sha256sums=sums_check(root, u["source_path"]),
                        claim_ids_in_new=";".join(ids), register_kind_status=";".join(reg_cells),
                        register_conflicts="; ".join(rconf) or "none",
                        addendum1_superseded_clauses=len(sup_txt),
                        info_ids_introduced_by_edit=";".join(new_ids),
                        info_register_conflicts_introduced_ids_only="; ".join(rconf_new) or "none",
                        applicable="yes" if (st == "LIVE" and verdict == "VERIFIED-AGAINST-SOURCE") else "no"))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--spec", required=True)
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--scratch", required=True)
    ap.add_argument("--no-rule-s", action="store_true", help="first-run (sealed PREREG only) behaviour; use a scratch --outdir")
    a = ap.parse_args()
    tr = open(os.path.join(a.root, TR), encoding="utf-8", newline="").read()
    assert sha(tr) == HEAD, "pre-file is not the recorded head"
    reg_text = open(os.path.join(a.root, REG), encoding="utf-8", newline="").read()
    R = register(reg_text)
    global SUP
    SUP = [] if a.no_rule_s else superseded_fragments(reg_text)
    print("addendum-1 rule S: %d superseded fragments on %d register lines" % (len(SUP), len({l for l, _ in SUP})))
    spec = list(csv.DictReader(open(a.spec, encoding="utf-8", newline="")))
    V = verdicts(a.root, tr, spec, R)
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=list(V[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(V)
    open(os.path.join(a.outdir, "consistency.csv"), "w", encoding="utf-8", newline="").write(buf.getvalue())
    app = [u for u, v in zip(spec, V) if v["applicable"] == "yes"]
    post, lines = tr, set()
    for u in app:
        assert post.count(u["old_string"]) == 1, u["unit_id"]
        i = post.find(u["old_string"])
        lines.add(post.count("\n", 0, i) + 1)
        post = post.replace(u["old_string"], u["new_string"], 1)
    for u in app:
        assert post.count(u["new_string"]) == 1, u["unit_id"] + " new string not unique after application"
    P, Q = tr.split("\n"), post.split("\n")
    assert len(P) == len(Q)
    changed = sorted(i + 1 for i in range(len(P)) if P[i] != Q[i])
    assert changed == sorted(lines), (changed, sorted(lines))
    os.makedirs(a.scratch, exist_ok=True)
    pp = os.path.join(a.scratch, "TECHNICAL_REPORT.dryrun.md")
    open(pp, "w", encoding="utf-8", newline="").write(post)
    diff = "".join(difflib.unified_diff(tr.splitlines(True), post.splitlines(True), "a/" + TR, "b/" + TR + " (dry run, NOT APPLIED)", n=0))
    open(os.path.join(a.outdir, "dryrun.diff"), "w", encoding="utf-8", newline="").write(diff)
    ap_rec = {"pre_sha256": HEAD, "post_sha256": sha(post), "line_count": len(P) - 1,
              "approved": [{"line": n, "units": [u["unit_id"] for u in app if u["old_string"] in P[n - 1]],
                            "old_line_sha256": sha(P[n - 1]), "new_line_sha256": sha(Q[n - 1])} for n in changed]}
    open(os.path.join(a.outdir, "approved.json"), "w", encoding="utf-8", newline="").write(json.dumps(ap_rec, indent=1, sort_keys=True) + "\n")
    open(os.path.join(a.outdir, "dryrun_sha256.txt"), "w", encoding="utf-8", newline="").write(
        "pre  %s  publication/2026-12/TECHNICAL_REPORT.md (current head)\npost %s  scratch dry-run copy (NOT APPLIED)\nchanged_lines %s\n"
        % (HEAD, sha(post), ",".join(map(str, changed))))
    cnt = {}
    for v in V:
        cnt[v["verdict"]] = cnt.get(v["verdict"], 0) + 1
    print("consistency: %s" % " ".join("%s=%d" % kv for kv in sorted(cnt.items())))
    print("dry run: applicable=%d changed_lines=%d post_sha256=%s (scratch only, not applied)" % (len(app), len(changed), sha(post)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
