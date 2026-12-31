#!/usr/bin/env python3
"""Task t1231-8241d4: dry run of the applicable item-2 units on a SCRATCH copy of CLAIMS_REGISTER.md (PREREG §2, §5).

    python3 -I sim/lab/register_corrections_prep-t1231-8241d4/dry_run.py --root . --spec edit_spec.csv --outdir DATA --scratch DIR

Never writes to publication/. Writes DIR/CLAIMS_REGISTER.dryrun.md, DATA/dryrun.diff, DATA/approved.json, DATA/dryrun_sha256.txt.
"""
import argparse, csv, difflib, hashlib, json, os, sys

REG = "publication/2026-12/CLAIMS_REGISTER.md"
VALUE_MAP = {"PC-05a": ["2.2"]}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--spec", required=True)
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--scratch", required=True)
    a = ap.parse_args()
    pre_b = open(os.path.join(a.root, REG), "rb").read()
    pre = pre_b.decode("utf-8")
    L = pre.split("\n")
    spec = list(csv.DictReader(open(a.spec, encoding="utf-8")))
    approved = []
    for r in spec:
        if r["applicable"] != "yes":
            continue
        ln = int(r["line"])
        line = L[ln - 1]
        assert line.count(r["old"]) == 1 and hashlib.sha256(line.encode()).hexdigest() == r["old_line_sha256"], r["unit"]
        new = line.replace(r["old"], r["new"], 1)
        assert hashlib.sha256(new.encode()).hexdigest() == r["new_line_sha256"], r["unit"]
        L[ln - 1] = new
        approved.append({"unit": r["unit"], "entry": r["entry"], "line": ln, "source_anchor": r["source_anchor"],
                         "old_line_sha256": r["old_line_sha256"], "new_line_sha256": r["new_line_sha256"],
                         "old_cell_sha256": r["old_cell_sha256"], "new_cell_sha256": r["new_cell_sha256"],
                         "old_string_sha256": sha(r["old"].encode()), "new_string_sha256": sha(r["new"].encode()),
                         "value_map": VALUE_MAP.get(r["unit"], [])})
    post = "\n".join(L)
    post_b = post.encode("utf-8")
    os.makedirs(a.scratch, exist_ok=True)
    out = os.path.join(a.scratch, "CLAIMS_REGISTER.dryrun.md")
    open(out, "wb").write(post_b)
    rec = {"_doc": "t1231-8241d4 approved register-cell edits (PREPARED, NOT APPLIED). Applying them needs OD-017/OD-020 and "
                   "cross-provider review; no Kind/Status/Reviews/Scope/Sources cell changes; no promotion.",
           "register": REG, "pre_sha256": sha(pre_b), "post_sha256": sha(post_b),
           "approved": sorted(approved, key=lambda x: x["line"])}
    ap_path = os.path.join(a.outdir, "approved.json")
    with open(ap_path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(rec, fh, indent=1, sort_keys=True)
        fh.write("\n")
    diff = difflib.unified_diff(pre.split("\n"), L, "a/" + REG, "b/" + REG + " (dry run, scratch copy)", lineterm="", n=0)
    with open(os.path.join(a.outdir, "dryrun.diff"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(diff) + "\n")
    changed = [i + 1 for i, (x, y) in enumerate(zip(pre.split("\n"), L)) if x != y]
    with open(os.path.join(a.outdir, "dryrun_sha256.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("pre %s %s\n" % (sha(pre_b), REG))
        fh.write("post %s scratch dry-run copy\n" % sha(post_b))
        fh.write("approved %s approved.json\n" % sha(open(ap_path, "rb").read()))
        fh.write("changed_lines %s\n" % ",".join(map(str, changed)))
        fh.write("applied_units %s\n" % ",".join(x["unit"] for x in rec["approved"]))
    print("dry run: %d units applied on lines %s; pre %s post %s" % (len(approved), changed, sha(pre_b)[:12], sha(post_b)[:12]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
