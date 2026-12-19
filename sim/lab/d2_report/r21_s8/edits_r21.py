#!/usr/bin/env python3
"""D2 r21 edit record / apply / reverse for publication/2026-12/TECHNICAL_REPORT.md (line-level, exact).

  record PRE CUR   write data/lab/d2_report/r21_s8/edits_r21.json (before/after text of every changed line, and inserted
                   lines with their anchor) and pinned_line_sha256.json, from the pinned pre-task report PRE and the
                   edited report CUR.
  apply PRE OUT    apply edits_r21.json to PRE (must have SHA-256 3b21f551260d...) and write OUT.
  reverse CUR OUT  reverse edits_r21.json on CUR and write OUT (must have the pinned pre-task SHA-256).
Read-only on the repository except for the two JSON files written by `record`.
Usage: python3 -I sim/lab/d2_report/r21_s8/edits_r21.py MODE A B
"""
import difflib, hashlib, json, sys

PRE_SHA = "3b21f551260dfbef7025965e52bcc57191a27f88e1682e34942cd67a4be6bd79"
EJ = "data/lab/d2_report/r21_s8/edits_r21.json"
PJ = "data/lab/d2_report/r21_s8/pinned_line_sha256.json"
sha = lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()


def read(p):
    return open(p, "rb").read().decode("utf-8")


def record(pre, cur):
    a, b = read(pre), read(cur)
    if sha(a) != PRE_SHA:
        raise SystemExit("PRE is not the pinned pre-task report")
    A, B = a.split("\n"), b.split("\n")
    edits = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
        if op == "equal":
            continue
        if op == "replace" and j2 - j1 >= i2 - i1:  # m replaced lines, then n - m inserted lines after them
            m = i2 - i1
            for k in range(m):
                edits.append({"kind": "replace", "pre_line": i1 + k + 1, "post_line": j1 + k + 1,
                              "before": A[i1 + k], "after": B[j1 + k]})
            for k in range(m, j2 - j1):
                edits.append({"kind": "insert", "after_pre_line": i2, "post_line": j1 + k + 1,
                              "anchor": A[i2 - 1], "after": B[j1 + k]})
        elif op == "insert":
            for k in range(j2 - j1):
                edits.append({"kind": "insert", "after_pre_line": i1, "post_line": j1 + k + 1,
                              "anchor": A[i1 - 1], "after": B[j1 + k]})
        else:
            raise SystemExit("unsupported edit shape %s %d-%d / %d-%d" % (op, i1, i2, j1, j2))
    json.dump({"pre_sha256": PRE_SHA, "post_sha256": sha(b), "edits": edits}, open(EJ, "w", encoding="utf-8"),
              indent=1, ensure_ascii=False)
    open(EJ, "a").write("\n")
    pins = {"report_pre_sha256": PRE_SHA, "report_post_sha256": sha(b),
            "lines": [{"post_line": e["post_line"], "kind": e["kind"], "sha256_after": sha(e["after"]),
                       "sha256_before": sha(e["before"]) if "before" in e else None} for e in edits]}
    json.dump(pins, open(PJ, "w", encoding="utf-8"), indent=1)
    open(PJ, "a").write("\n")
    print("edits_r21 record: %d edits (%d replaced lines, %d inserted lines)" % (
        len(edits), sum(e["kind"] == "replace" for e in edits), sum(e["kind"] == "insert" for e in edits)))


def apply(pre, out):
    a = read(pre)
    if sha(a) != PRE_SHA:
        raise SystemExit("PRE is not the pinned pre-task report")
    E = json.load(open(EJ, encoding="utf-8"))
    A = a.split("\n")
    for e in E["edits"]:
        if e["kind"] == "replace" and A[e["pre_line"] - 1] != e["before"]:
            raise SystemExit("apply: line %d does not hold the recorded before-text" % e["pre_line"])
    res, ins = [], {}
    for e in E["edits"]:
        if e["kind"] == "insert":
            ins.setdefault(e["after_pre_line"], []).append(e["after"])
    rep = {e["pre_line"]: e["after"] for e in E["edits"] if e["kind"] == "replace"}
    for i in range(len(A) + 1):
        if i in ins:
            res.extend(ins[i])
        if i < len(A):
            res.append(rep.get(i + 1, A[i]))
    t = "\n".join(res)
    if sha(t) != E["post_sha256"]:
        raise SystemExit("apply: result SHA-256 differs from the recorded post SHA-256")
    open(out, "wb").write(t.encode("utf-8"))
    print("edits_r21 apply: OK, post SHA-256 %s" % sha(t))


def reverse(cur, out):
    b = read(cur)
    E = json.load(open(EJ, encoding="utf-8"))
    if sha(b) != E["post_sha256"]:
        raise SystemExit("reverse: CUR is not the recorded edited report")
    B = b.split("\n")
    drop = {e["post_line"] for e in E["edits"] if e["kind"] == "insert"}
    rep = {e["post_line"]: e["before"] for e in E["edits"] if e["kind"] == "replace"}
    t = "\n".join(rep.get(j + 1, B[j]) for j in range(len(B)) if j + 1 not in drop)
    if sha(t) != PRE_SHA:
        raise SystemExit("reverse: reconstructed report is not the pinned pre-task report")
    open(out, "wb").write(t.encode("utf-8"))
    print("edits_r21 reverse: OK, pinned pre-task SHA-256 reconstructed")


if __name__ == "__main__":
    {"record": record, "apply": apply, "reverse": reverse}[sys.argv[1]](sys.argv[2], sys.argv[3])
