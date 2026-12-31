#!/usr/bin/env python3
"""Task t1231-ac7673: hashed successor line-diff check for the consolidated set (PREREG §7). Reads only.

    python3 -I successor_check.py PRE POST [--approved F] [--dryrun-sha F] [--spec F] [--consistency F] [--no-file-hash]

(a) sha256(PRE) == approved pre_sha256; (b) sha256(POST) == approved post_sha256; (c) equal line counts, both end
in LF or neither; (d) changed-line set == approved_lines; (e) per approved line, old/new line SHA-256 match;
(f) pins cross-checked outside approved.json: pre_sha256 == hard-coded HEAD; post_sha256 == the unique 'post'
line of dryrun_sha256.txt; each line's new_line_sha256 == edit_spec.csv new_line_sha256 of its unit; the
approved line set == the lines of the 'applicable=yes' rows of consistency.csv; the unique 'pre' and 'changed_lines'
lines of dryrun_sha256.txt equal the head / approved_lines (addendum 3). (g) approved line_count equals the
LF-terminated line count of PRE and POST (addendum 3). --no-file-hash disables (a),(b),(f), not (c),(d),(e),(g).
"""
import argparse, csv, hashlib, json, sys

D = "data/lab/tr_corrections_consolidated-t1231-ac7673/"
HEAD = "2ae5bb61cb4373e117b9a3b21bbf1cb996e5230bd0e01bd553d12044edc1d6e1"


def h(b):
    return hashlib.sha256(b).hexdigest()


def check(pre, post, rec, dsha, spec, cons, file_hash=True):
    E = []
    if file_hash:
        if h(pre) != rec["pre_sha256"]:
            E.append("(a) pre sha256 %s != approved %s" % (h(pre), rec["pre_sha256"]))
        if h(post) != rec["post_sha256"]:
            E.append("(b) post sha256 %s != approved %s" % (h(post), rec["post_sha256"]))
        if rec["pre_sha256"] != HEAD:
            E.append("(f) approved pre_sha256 != hard-coded head")
        pl = [l.split()[1] for l in dsha.splitlines() if l.startswith("post ") and len(l.split()) == 2]
        if len(pl) != 1 or pl[0] != rec["post_sha256"]:
            E.append("(f) approved post_sha256 does not equal the unique post line of dryrun_sha256.txt")
        # ADDENDUM_3 item 2: the pre and changed_lines lines of dryrun_sha256.txt are cross-checked too
        pr = [l.split()[1] for l in dsha.splitlines() if l.startswith("pre ") and len(l.split()) == 2]
        if len(pr) != 1 or pr[0] != HEAD or pr[0] != rec["pre_sha256"]:
            E.append("(f) the unique pre line of dryrun_sha256.txt does not equal the head and approved pre_sha256")
        cg = [l.split()[1] for l in dsha.splitlines() if l.startswith("changed_lines ") and len(l.split()) == 2]
        if len(cg) != 1 or cg[0] != ",".join(map(str, sorted(rec["approved_lines"]))):
            E.append("(f) the unique changed_lines line of dryrun_sha256.txt does not equal approved_lines")
        sp = {r["unit_id"]: r["new_line_sha256"] for r in spec}
        for x in rec["lines"]:
            if sp.get(x["unit_id"]) != x["new_line_sha256"]:
                E.append("(f) line %d new hash disagrees with edit_spec.csv (%s)" % (x["line"], x["unit_id"]))
        cl = sorted(int(r["line"]) for r in cons if r["applicable"] == "yes")
        if cl != sorted(rec["approved_lines"]):
            E.append("(f) approved_lines != applicable rows of consistency.csv")
    A, B = pre.decode("utf-8").split("\n"), post.decode("utf-8").split("\n")
    if len(A) != len(B):
        E.append("(c) line count %d != %d" % (len(A) - 1, len(B) - 1))
        return E
    if pre.endswith(b"\n") != post.endswith(b"\n"):
        E.append("(c) final LF differs")
    # ADDENDUM_3 item 2, rule (g): recorded line_count == LF-terminated line count of PRE and of POST (line-level)
    nl = len(A) - 1 if A[-1] == "" else len(A)
    if not isinstance(rec.get("line_count"), int) or rec["line_count"] != nl:
        E.append("(g) approved line_count %r != line count %d of PRE and POST" % (rec.get("line_count"), nl))
    ch = [i + 1 for i in range(len(A)) if A[i] != B[i]]
    if ch != sorted(rec["approved_lines"]):
        E.append("(d) changed lines %s != approved %s" % (ch, sorted(rec["approved_lines"])))
    for x in rec["lines"]:
        n = x["line"]
        if h(A[n - 1].encode()) != x["old_line_sha256"]:
            E.append("(e) line %d old hash mismatch" % n)
        if h(B[n - 1].encode()) != x["new_line_sha256"]:
            E.append("(e) line %d new hash mismatch" % n)
    if sorted(x["line"] for x in rec["lines"]) != sorted(rec["approved_lines"]):
        E.append("(e) per-line records do not cover approved_lines")
    return E


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pre")
    ap.add_argument("post")
    ap.add_argument("--approved", default=D + "approved.json")
    ap.add_argument("--dryrun-sha", default=D + "dryrun_sha256.txt")
    ap.add_argument("--spec", default=D + "edit_spec.csv")
    ap.add_argument("--consistency", default=D + "consistency.csv")
    ap.add_argument("--no-file-hash", action="store_true")
    a = ap.parse_args()
    rec = json.load(open(a.approved, encoding="utf-8"))
    E = check(open(a.pre, "rb").read(), open(a.post, "rb").read(), rec, open(a.dryrun_sha, encoding="utf-8").read(),
              list(csv.DictReader(open(a.spec, encoding="utf-8", newline=""))),
              list(csv.DictReader(open(a.consistency, encoding="utf-8", newline=""))), not a.no_file_hash)
    for e in E:
        print("FAIL " + e)
    print("SUCCESSOR_CHECK: %s (approved lines %d)" % ("PASS" if not E else "REJECT", len(rec["approved_lines"])))
    return 0 if not E else 1


if __name__ == "__main__":
    sys.exit(main())
