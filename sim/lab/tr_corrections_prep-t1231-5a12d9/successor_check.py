#!/usr/bin/env python3
"""Task t1231-5a12d9: successor line-diff check for the prepared (NOT APPLIED) technical-report corrections, PREREG §5.

    python3 -I sim/lab/tr_corrections_prep-t1231-5a12d9/successor_check.py PRE POST [--approved approved.json] [--no-file-hash]

(a) SHA-256(PRE) == recorded head; (b) SHA-256(POST) == recorded dry-run result; (c) equal line counts, both end in LF;
(d) changed-line set == approved set; (e) per approved line, old and new line SHA-256 match;
(f) revision 1 (review F5): the approved record's own pins are cross-checked against values recorded outside it,
    pre_sha256 == the hard-coded task head HEAD, post_sha256 == the 'post' line of dryrun_sha256.txt (fail-closed).
--no-file-hash disables (a), (b) and (f) only, for the control runs that test (c)-(e) independently.
Exit 0 iff every enabled sub-check passes. Reads only.
"""
import argparse, hashlib, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DDIR = os.path.join(HERE, "..", "..", "..", "data", "lab", "tr_corrections_prep-t1231-5a12d9")
APPROVED = os.path.join(DDIR, "approved.json")
DRYRUN_SHA = os.path.join(DDIR, "dryrun_sha256.txt")
HEAD = "2ae5bb61cb4373e117b9a3b21bbf1cb996e5230bd0e01bd553d12044edc1d6e1"  # TASK.json question: current head


def sha(b):
    return hashlib.sha256(b).hexdigest()


def check(pre_b, post_b, rec, file_hash=True):
    fails = []
    if file_hash:
        if sha(pre_b) != rec["pre_sha256"]:
            fails.append("(a) pre sha256 %s != recorded head" % sha(pre_b)[:16])
        if sha(post_b) != rec["post_sha256"]:
            fails.append("(b) post sha256 %s != recorded dry-run" % sha(post_b)[:16])
        if rec["pre_sha256"] != HEAD:
            fails.append("(f) approved record pre_sha256 != hard-coded head")
        try:
            rec_post = [l.split()[1] for l in open(DRYRUN_SHA, encoding="utf-8") if l.startswith("post ")]
        except OSError:
            rec_post = []
        if rec_post != [rec["post_sha256"]]:
            fails.append("(f) approved record post_sha256 != dryrun_sha256.txt")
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
    appr = {a["line"]: a for a in rec["approved"]}
    if changed != set(appr):
        extra, miss = sorted(changed - set(appr)), sorted(set(appr) - changed)
        fails.append("(d) changed-line set differs: unapproved %s, approved-but-unchanged %s" % (extra[:10], miss[:10]))
    for ln, a in sorted(appr.items()):
        if ln > n:
            fails.append("(e) L%d missing" % ln)
            continue
        if sha(P[ln - 1].encode("utf-8")) != a["old_line_sha256"]:
            fails.append("(e) L%d old line sha256 mismatch" % ln)
        if sha(Q[ln - 1].encode("utf-8")) != a["new_line_sha256"]:
            fails.append("(e) L%d new line sha256 mismatch" % ln)
    return fails


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pre")
    ap.add_argument("post")
    ap.add_argument("--approved", default=APPROVED)
    ap.add_argument("--no-file-hash", action="store_true")
    a = ap.parse_args()
    rec = json.load(open(a.approved, encoding="utf-8"))
    fails = check(open(a.pre, "rb").read(), open(a.post, "rb").read(), rec, not a.no_file_hash)
    for f in fails:
        print("FAIL " + f)
    print("SUCCESSOR_CHECK: %s (approved lines %d%s)" % ("PASS" if not fails else "FAIL", len(rec["approved"]),
                                                       ", file-hash checks disabled" if a.no_file_hash else ""))
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
