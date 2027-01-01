#!/usr/bin/env python3
"""Task t0101-a1f6e1, Part A: apply the 20 VERIFIED units of t1231-ac7673 byte-exactly (PREREG §2).

    python3 -I apply.py --report TR --pre-out PRE --post-out POST --approved-out JSON [--write-report]

Reads the report TR. If sha256(TR) is the pre-edit pin it is PRE; if it is the post-edit pin, PRE is rebuilt by
reverse substitution (each unit's new_string -> old_string, unique on its line). Any other hash: exit 1.
POST is built from PRE with only edit_spec.csv old_string -> new_string (no author wording), each old_string
unique on its line, each resulting line hash == edit_spec new_line_sha256 == ac7673 approved.json new hash.
With --write-report, POST is written to TR only if sha256(POST) equals the pinned dry-run hash.
"""
import argparse, csv, hashlib, json, sys

AC = "data/lab/tr_corrections_consolidated-t1231-ac7673/"
PRE_PIN = "2ae5bb61cb4373e117b9a3b21bbf1cb996e5230bd0e01bd553d12044edc1d6e1"
POST_PIN = "4f8262c8e64d8fe1d587d94e35dd9cd3b569ec10230a8a9946d94588e801db2c"


def h(b):
    return hashlib.sha256(b).hexdigest()


def units():
    ap = json.load(open(AC + "approved.json", encoding="utf-8"))
    rec = {x["line"]: x for x in ap["lines"]}
    rows = [r for r in csv.DictReader(open(AC + "edit_spec.csv", encoding="utf-8", newline=""))
            if int(r["line"]) in ap["approved_lines"]]
    assert sorted(int(r["line"]) for r in rows) == sorted(ap["approved_lines"]) and len(rows) == 20, "unit set"
    assert ap["pre_sha256"] == PRE_PIN and ap["post_sha256"] == POST_PIN, "ac7673 pins"
    for r in rows:
        x = rec[int(r["line"])]
        assert x["unit_id"] == r["unit_id"] and x["new_line_sha256"] == r["new_line_sha256"], r["unit_id"]
        assert h(r["old_string"].encode()) == r["old_sha256"] and h(r["new_string"].encode()) == r["new_sha256"]
    return sorted(rows, key=lambda r: int(r["line"])), rec, ap


def sub_line(line, a, b, what):
    if line.count(a) != 1:
        raise SystemExit("FAIL %s: string occurs %d times on its line" % (what, line.count(a)))
    return line.replace(a, b)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--report", required=True)
    p.add_argument("--pre-out", required=True)
    p.add_argument("--post-out", required=True)
    p.add_argument("--approved-out", required=True)
    p.add_argument("--write-report", action="store_true")
    a = p.parse_args()
    rows, rec, ap = units()
    src = open(a.report, "rb").read()
    L = src.decode("utf-8").split("\n")
    if h(src) == PRE_PIN:
        origin = "report is pre-edit"
    elif h(src) == POST_PIN:
        for r in rows:
            n = int(r["line"])
            L[n - 1] = sub_line(L[n - 1], r["new_string"], r["old_string"], "reverse " + r["unit_id"])
        origin = "report is post-edit; pre rebuilt by reverse substitution"
    else:
        raise SystemExit("FAIL report sha256 %s is neither pin" % h(src))
    pre = "\n".join(L).encode("utf-8")
    if h(pre) != PRE_PIN:
        raise SystemExit("FAIL reconstructed pre sha256 %s != %s" % (h(pre), PRE_PIN))
    out, lines = list(L), []
    for r in rows:
        n = int(r["line"])
        old = L[n - 1]
        if h(old.encode()) != rec[n]["old_line_sha256"]:
            raise SystemExit("FAIL line %d old hash" % n)
        new = sub_line(old, r["old_string"], r["new_string"], r["unit_id"])
        if h(new.encode()) != r["new_line_sha256"]:
            raise SystemExit("FAIL line %d new hash" % n)
        out[n - 1] = new
        lines.append({"line": n, "unit_id": r["unit_id"], "source_path": r["source_path"],
                      "old_line_sha256": h(old.encode()), "new_line_sha256": h(new.encode()),
                      "old_string": r["old_string"], "new_string": r["new_string"],
                      "old_string_sha256": r["old_sha256"], "new_string_sha256": r["new_sha256"]})
    post = "\n".join(out).encode("utf-8")
    nl = pre.count(b"\n")
    rec_out = {"task": "t0101-a1f6e1", "file": "publication/2026-12/TECHNICAL_REPORT.md",
               "source_package": "t1231-ac7673 (edit_spec.csv, approved.json)",
               "pre_sha256": h(pre), "post_sha256": h(post), "line_count": nl,
               "approved_lines": [x["line"] for x in lines], "lines": lines}
    open(a.pre_out, "wb").write(pre)
    open(a.post_out, "wb").write(post)
    with open(a.approved_out, "w", encoding="utf-8", newline="\n") as f:
        json.dump(rec_out, f, indent=1, sort_keys=True, ensure_ascii=False)
        f.write("\n")
    print("apply: %s; pre %s; post %s; units %d" % (origin, h(pre), h(post), len(lines)))
    if h(post) != POST_PIN:
        raise SystemExit("FAIL post sha256 %s != pinned dry-run %s" % (h(post), POST_PIN))
    if a.write_report:
        open(a.report, "wb").write(post)
        print("apply: report written; sha256 %s" % h(open(a.report, "rb").read()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
