#!/usr/bin/env python3
"""Task t0101-a1f6e1: dated (2027-01-01) hashed successor check for the 20 applied report lines (PREREG §3). Reads only.
Revision 1 (PREREG_ADDENDUM_2 §1): Part B is not applied, so the revision-0 Part B layer is removed; any change to
lines 20, 1107 or 1117 (including the prepared Part B composition) is rejected by (R2)/(R4).

    python3 -I successor_check.py POST [--approved F] [--pre F] [--ac-dir D]

(R1) PRE is rebuilt from POST by reversing, on each approved line, the unique new_string -> old_string;
     sha256(PRE) == hard-coded PRE_PIN == approved pre_sha256.
(R2) sha256(POST) == hard-coded POST_PIN == approved post_sha256.
(R3) per approved line: sha256(PRE line) == old_line_sha256, sha256(POST line) == new_line_sha256; recorded strings
     hash to old/new_string_sha256; new_line_sha256 and old_line_sha256 equal the t1231-ac7673 approved.json
     values and new_line_sha256 equals its edit_spec.csv value.
(R4) equal line counts == recorded line_count, same final LF; set of lines differing PRE vs POST == approved set.
(R5) --pre FILE: must be byte-identical to the reconstruction.
"""
import argparse, csv, hashlib, json, sys

D = "data/lab/tr_apply_item1-t0101-a1f6e1/"
AC = "data/lab/tr_corrections_consolidated-t1231-ac7673/"
PRE_PIN = "2ae5bb61cb4373e117b9a3b21bbf1cb996e5230bd0e01bd553d12044edc1d6e1"
POST_PIN = "4f8262c8e64d8fe1d587d94e35dd9cd3b569ec10230a8a9946d94588e801db2c"
LINES = [40, 92, 440, 445, 477, 682, 683, 743, 793, 814, 843, 1076, 1077, 1091, 1092, 1095, 1110, 1115, 1118, 1125]


def h(b):
    return hashlib.sha256(b).hexdigest()


def check(post, rec, ac_rec, ac_spec, pre_file=None):
    E = []
    if sorted(rec["approved_lines"]) != LINES or sorted(x["line"] for x in rec["lines"]) != LINES:
        E.append("(R4) recorded approved set differs from the hard-coded 20 lines")
    if rec["pre_sha256"] != PRE_PIN:
        E.append("(R1) recorded pre_sha256 != hard-coded pin")
    if rec["post_sha256"] != POST_PIN:
        E.append("(R2) recorded post_sha256 != hard-coded pin")
    if h(post) != POST_PIN:
        E.append("(R2) post sha256 %s != pin" % h(post))
    B = post.decode("utf-8").split("\n")
    A = list(B)
    for x in rec["lines"]:
        n = x["line"]
        if h(x["old_string"].encode()) != x["old_string_sha256"] or h(x["new_string"].encode()) != x["new_string_sha256"]:
            E.append("(R3) line %d recorded strings do not hash to recorded string hashes" % n)
        if not 1 <= n <= len(B):
            E.append("(R1) line %d out of range" % n)
            continue
        c = B[n - 1].count(x["new_string"])
        if c != 1:
            E.append("(R1) line %d: new string occurs %d times (unapplied or altered)" % (n, c))
            continue
        A[n - 1] = B[n - 1].replace(x["new_string"], x["old_string"])
    pre = "\n".join(A).encode("utf-8")
    if h(pre) != PRE_PIN:
        E.append("(R1) reconstructed pre sha256 %s != pin" % h(pre))
    if pre_file is not None and pre_file != pre:
        E.append("(R5) supplied pre file differs from the reconstruction")
    nl = post.count(b"\n")
    if rec.get("line_count") != nl or pre.count(b"\n") != nl:
        E.append("(R4) line count: recorded %r, post %d, pre %d" % (rec.get("line_count"), nl, pre.count(b"\n")))
    if pre.endswith(b"\n") != post.endswith(b"\n"):
        E.append("(R4) final LF differs")
    ch = [i + 1 for i in range(len(A)) if A[i] != B[i]]
    if ch != LINES:
        E.append("(R4) changed lines %s != approved" % ch)
    acl = {x["line"]: x for x in ac_rec["lines"]}
    sp = {r["unit_id"]: r["new_line_sha256"] for r in ac_spec}
    for x in rec["lines"]:
        n = x["line"]
        if n <= len(B):
            if h(A[n - 1].encode()) != x["old_line_sha256"]:
                E.append("(R3) line %d old hash mismatch" % n)
            if h(B[n - 1].encode()) != x["new_line_sha256"]:
                E.append("(R3) line %d new hash mismatch" % n)
        y = acl.get(n, {})
        if y.get("old_line_sha256") != x["old_line_sha256"] or y.get("new_line_sha256") != x["new_line_sha256"]:
            E.append("(R3) line %d hashes disagree with t1231-ac7673 approved.json" % n)
        if sp.get(x["unit_id"]) != x["new_line_sha256"]:
            E.append("(R3) line %d new hash disagrees with t1231-ac7673 edit_spec.csv" % n)
    return E


def main():
    p = argparse.ArgumentParser()
    p.add_argument("post")
    p.add_argument("--approved", default=D + "approved.json")
    p.add_argument("--pre")
    p.add_argument("--ac-dir", default=AC)
    a = p.parse_args()
    rec = json.load(open(a.approved, encoding="utf-8"))
    ac_rec = json.load(open(a.ac_dir + "approved.json", encoding="utf-8"))
    ac_spec = list(csv.DictReader(open(a.ac_dir + "edit_spec.csv", encoding="utf-8", newline="")))
    post = open(a.post, "rb").read()
    E = check(post, rec, ac_rec, ac_spec, open(a.pre, "rb").read() if a.pre else None)
    for e in E:
        print("FAIL " + e)
    n = len(LINES)
    print("SUCCESSOR_CHECK t0101-a1f6e1 (2027-01-01): %s (approved lines %d)" % ("PASS" if not E else "REJECT", n))
    return 0 if not E else 1


if __name__ == "__main__":
    sys.exit(main())
