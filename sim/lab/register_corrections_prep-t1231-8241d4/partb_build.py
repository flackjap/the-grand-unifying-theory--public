#!/usr/bin/env python3
"""Task t1231-8241d4 Part B: build review_mapping_r14.json and the r14 loader block (exact mirror of the r13 block).

    python3 -I sim/lab/register_corrections_prep-t1231-8241d4/partb_build.py --root ROOT --tasks TASKS.txt --mapping OUT.json \
        [--checker-in check_register.py --checker-out OUT.py]

TASKS.txt: task ids exactly as printed by the unchanged checker at head ("review records of task X are not accounted for").
Each value is built mechanically from the record files: task_title, per-revision verdict sequence, independence and
providers, integrated_revision flags; it ends 'r26 applies no promotion.'. No artifact and no entry mapping is added.
The loader block is the r13 block with 'r13'->'r14', 'mapping13'->'mapping14' and its comment line changed only.
"""
import argparse, json, os, sys

R2 = "sim/lab/d1_register/review_mapping_r2.json"
HEAD_CHECKER = "b2861fba341e48fa073b68e915fdee541810519f79570b0e317e693a4b5e7577"  # check_register.py at task start
R13_BLOCK_START = "    # r13 (D1 r25): other review records only (additive; may not redefine anything earlier)\n"
R13_BLOCK_END = "        mapping[k].update(mapping13[k])\n"


def entry(root, rdir, task):
    d = os.path.join(root, rdir, task)
    recs = [json.load(open(os.path.join(d, f), encoding="utf-8")) for f in sorted(os.listdir(d)) if f.endswith(".json")]
    recs.sort(key=lambda x: (x["revision"], x.get("reviewed_at", "")))
    titles = sorted({x.get("task_title") or "" for x in recs} - {""}) or ["(no task_title in the record files)"]
    seq = ", ".join("r%d %s" % (x["revision"], x["verdict"]) for x in recs)
    ind = "/".join(sorted({x["independence"] for x in recs}))
    prov = "/".join(sorted({"author %s, reviewer %s" % (x["task_author_provider"], x["reviewer_provider"]) for x in recs}))
    integ = ";".join(str(x["integrated_revision"]).lower() for x in recs)
    return ("%s: %s, %s (%s), integrated flags %s. r26 applies no promotion."
            % (" / ".join(titles), seq, ind, prov, integ)), len(recs)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--tasks", required=True)
    ap.add_argument("--mapping", required=True)
    ap.add_argument("--checker-in")
    ap.add_argument("--checker-out")
    ap.add_argument("--revert", action="store_true")
    a = ap.parse_args()
    r2 = json.load(open(os.path.join(a.root, R2), encoding="utf-8"))
    tasks = open(a.tasks, encoding="utf-8").read().split()
    assert len(tasks) == len(set(tasks)), "duplicate task ids"
    other, nrec = {}, 0
    for t in tasks:
        other[t], n = entry(a.root, r2["records_dir"], t)
        nrec += n
    m = {"_doc": ("D1 r26 review mapping (task t1231-8241d4). Loaded after review_mapping_r13.json; strictly additive, "
                  "following the r12/r13 precedent: it may not redefine any earlier artifact, record or entry, and it adds no "
                  "artifact and no entry mapping, so no status can change through it. It accounts for the %d review-record "
                  "tasks that check_register.py reported as unaccounted at the task head (%d record files); values are read "
                  "mechanically from the record files by sim/lab/register_corrections_prep-t1231-8241d4/partb_build.py. "
                  "r26 applies no promotion." % (len(tasks), nrec)),
         "status_rule_sha256": r2["status_rule_sha256"], "artifacts": {}, "other_records": other, "entries": {}}
    with open(a.mapping, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(m, fh, indent=1, ensure_ascii=False)
        fh.write("\n")
    print("r14 mapping: %d tasks, %d record files -> %s" % (len(tasks), nrec, a.mapping))
    if a.checker_in and a.revert:
        # exact inverse: remove the r14 block, assert the result is the head checker (SHA-256 recorded at task start)
        src = open(a.checker_in, encoding="utf-8", newline="").read()
        i = src.index("    # r14 (D1 r26, t1231-8241d4)")
        j = src.index("        mapping[k].update(mapping14[k])\n", i) + len("        mapping[k].update(mapping14[k])\n")
        out = src[:i] + src[j:]
        import hashlib
        h = hashlib.sha256(out.encode("utf-8")).hexdigest()
        assert h == HEAD_CHECKER, "reverted checker %s != head %s" % (h[:16], HEAD_CHECKER[:16])
        open(a.checker_out, "w", encoding="utf-8", newline="").write(out)
        print("reverted checker sha256 %s == head checker" % h[:16])
        return 0
    if a.checker_in:
        src = open(a.checker_in, encoding="utf-8", newline="").read()
        i = src.index(R13_BLOCK_START)
        j = src.index(R13_BLOCK_END, i) + len(R13_BLOCK_END)
        blk = src[i:j]
        assert src.count(R13_BLOCK_START) == 1 and "review_mapping_r14" not in src
        new = (blk.replace(R13_BLOCK_START, "    # r14 (D1 r26, t1231-8241d4): other review records only (additive; may not redefine anything earlier)\n")
                  .replace("review_mapping_r13.json", "review_mapping_r14.json").replace("mapping13", "mapping14"))
        out = src[:j] + new + src[j:]
        with open(a.checker_out, "w", encoding="utf-8", newline="") as fh:
            fh.write(out)
        print("loader block: %d lines inserted after the r13 block -> %s" % (new.count("\n"), a.checker_out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
