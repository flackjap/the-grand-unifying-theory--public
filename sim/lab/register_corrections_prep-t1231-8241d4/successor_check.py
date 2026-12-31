#!/usr/bin/env python3
"""Task t1231-8241d4: hashed successor cell-diff check for the prepared (NOT APPLIED) item-2 register edits, PREREG §5.

    python3 -I sim/lab/register_corrections_prep-t1231-8241d4/successor_check.py PRE POST [--approved approved.json] [--no-file-hash]

(a) SHA-256(PRE) == hard-coded register head HEAD and == approved pre_sha256; (b) SHA-256(POST) == approved post_sha256;
(c) equal line counts, LF endings; (d) changed-line set == approved set; (e) per approved line: old/new line SHA-256 and
old/new Claim-cell SHA-256 match; (f) the six non-Claim cells are byte-identical; (g) value-map tokens present in the new cell;
(h) SHA-256(approved.json) == the 'approved' line of dryrun_sha256.txt, and its post == the 'post' line (fail-closed).
--no-file-hash disables (a), (b), (h) only (control runs that exercise (c)-(g) independently). Exit 0 iff all pass. Reads only.
"""
import argparse, hashlib, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DDIR = os.path.join(HERE, "..", "..", "..", "data", "lab", "register_corrections_prep-t1231-8241d4")
APPROVED = os.path.join(DDIR, "approved.json")
DRYRUN_SHA = os.path.join(DDIR, "dryrun_sha256.txt")
HEAD = "602c821b49537f62d34b6d32cff70240246e8f9a378ba46c081ae1b16a88ac68"  # CLAIMS_REGISTER.md at task start


def sha(b):
    return hashlib.sha256(b).hexdigest()


def cells(line):
    p = line.split(" | ")
    return p if len(p) == 7 else None


def check(pre_b, post_b, rec, rec_bytes, file_hash=True):
    fails = []
    if file_hash:
        if sha(pre_b) != HEAD or rec["pre_sha256"] != HEAD:
            fails.append("(a) pre sha256 %s / record %s != head" % (sha(pre_b)[:16], rec["pre_sha256"][:16]))
        if sha(post_b) != rec["post_sha256"]:
            fails.append("(b) post sha256 %s != recorded dry-run" % sha(post_b)[:16])
        try:
            kv = dict(l.split()[:2] for l in open(DRYRUN_SHA, encoding="utf-8") if l.strip())
        except OSError:
            kv = {}
        if kv.get("approved") != sha(rec_bytes):
            fails.append("(h) approved.json sha256 != dryrun_sha256.txt")
        if kv.get("post") != rec["post_sha256"]:
            fails.append("(h) approved post_sha256 != dryrun_sha256.txt")
    try:
        pre, post = pre_b.decode("utf-8"), post_b.decode("utf-8")
    except UnicodeDecodeError:
        return fails + ["(c) not UTF-8"]
    if not pre.endswith("\n") or not post.endswith("\n"):
        fails.append("(c) file does not end in LF")
    P, Q = pre.split("\n"), post.split("\n")
    if len(P) != len(Q):
        fails.append("(c) line count %d != %d" % (len(P) - 1, len(Q) - 1))
    n = min(len(P), len(Q))
    changed = {i + 1 for i in range(n) if P[i] != Q[i]}
    appr = {x["line"]: x for x in rec["approved"]}
    if changed != set(appr):
        fails.append("(d) changed-line set differs: unapproved %s, approved-but-unchanged %s"
                     % (sorted(changed - set(appr))[:10], sorted(set(appr) - changed)[:10]))
    for ln, x in sorted(appr.items()):
        if ln > n:
            fails.append("(e) L%d missing" % ln)
            continue
        o, q = P[ln - 1], Q[ln - 1]
        if sha(o.encode()) != x["old_line_sha256"]:
            fails.append("(e) L%d old line sha256 mismatch" % ln)
        if sha(q.encode()) != x["new_line_sha256"]:
            fails.append("(e) L%d new line sha256 mismatch" % ln)
        co, cq = cells(o), cells(q)
        if co is None or cq is None:
            fails.append("(f) L%d is not a 7-cell row" % ln)
            continue
        if sha(co[1].encode()) != x["old_cell_sha256"] or sha(cq[1].encode()) != x["new_cell_sha256"]:
            fails.append("(e) L%d Claim-cell sha256 mismatch" % ln)
        if any(co[k] != cq[k] for k in (0, 2, 3, 4, 5, 6)):
            fails.append("(f) L%d a non-Claim cell changed" % ln)
        for tok in x.get("value_map", []):
            if tok not in cq[1] or tok in co[1]:
                fails.append("(g) L%d value-map token %r not newly present" % (ln, tok))
    return fails


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pre")
    ap.add_argument("post")
    ap.add_argument("--approved", default=APPROVED)
    ap.add_argument("--no-file-hash", action="store_true")
    a = ap.parse_args()
    rb = open(a.approved, "rb").read()
    rec = json.loads(rb.decode("utf-8"))
    fails = check(open(a.pre, "rb").read(), open(a.post, "rb").read(), rec, rb, not a.no_file_hash)
    for f in fails:
        print("FAIL " + f)
    print("SUCCESSOR_CHECK: %s (approved lines %d%s)" % ("PASS" if not fails else "FAIL", len(rec["approved"]),
                                                       ", file-hash checks disabled" if a.no_file_hash else ""))
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
