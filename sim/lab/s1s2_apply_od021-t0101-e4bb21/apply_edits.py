#!/usr/bin/env python3
"""Apply the sealed correction-only edits of task t0101-e4bb21 (PREREG section 3).

    python3 -I sim/lab/s1s2_apply_od021-t0101-e4bb21/apply_edits.py --out-dir DIR     # dry run: write edited copies
    python3 -I sim/lab/s1s2_apply_od021-t0101-e4bb21/apply_edits.py --in-place --record  # edit the drafts, write records

Refuses to run unless: PREREG.md matches PREREG.sha256.txt; every NEW line and NOTE line occurs verbatim in PREREG.md;
each input draft has the planning-snapshot SHA-256; each target line has its pinned OLD SHA-256.
--record writes data/lab/s1s2_apply_od021-t0101-e4bb21/{pre_lines_manifest.json, edited_lines.json, line_sha_table.csv}.
"""
import argparse, csv, json, sys
from pathlib import Path

sys.dont_write_bytecode = True  # no __pycache__ in the patch
sys.path.insert(0, str(Path(__file__).resolve().parent))
import spec  # noqa: E402
from common import DATA, MANIFEST, RES, fsha, h, lines_of  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir"); ap.add_argument("--in-place", action="store_true"); ap.add_argument("--record", action="store_true")
    ap.add_argument("--s1", default=spec.S1); ap.add_argument("--s2", default=spec.S2)
    a = ap.parse_args()
    pre = (RES / "PREREG.md")
    sealed = (RES / "PREREG.sha256.txt").read_text(encoding="utf-8").split()[0]
    if fsha(pre) != sealed:
        print("ABORT: PREREG.md SHA-256 %s != sealed %s" % (fsha(pre), sealed)); return 1
    ptxt = pre.read_text(encoding="utf-8")
    for k, (_, new) in spec.EDITS.items():
        if new not in ptxt:
            print("ABORT: NEW line %s:%d not verbatim in PREREG.md" % (k[0], k[1])); return 1
    for d, note in spec.NOTES.items():
        if note not in ptxt:
            print("ABORT: NOTE line of %s not verbatim in PREREG.md" % d); return 1
    src = {spec.S1: a.s1, spec.S2: a.s2}
    man, rec, table, outs = {}, [], [], {}
    for d in (spec.S1, spec.S2):
        if fsha(src[d]) != spec.PRE_FILE_SHA[d]:
            print("ABORT: %s SHA-256 %s != planning snapshot %s" % (d, fsha(src[d]), spec.PRE_FILE_SHA[d])); return 1
        L = lines_of(src[d])
        man[d] = {"file_sha256": spec.PRE_FILE_SHA[d], "line_count": len(L), "line_sha256": [h(x) for x in L]}
        new = list(L)
        for (dd, n), (old_sha, nl) in sorted(spec.EDITS.items()):
            if dd != d:
                continue
            if h(L[n - 1]) != old_sha:
                print("ABORT: %s:%d OLD SHA-256 mismatch" % (d, n)); return 1
            new[n - 1] = nl
            rec.append({"draft": d, "line": n, "old_sha256": old_sha, "new_sha256": h(nl), "old_text": L[n - 1], "new_text": nl})
            table.append([d, n, "edit", old_sha, h(nl)])
        new.append(spec.NOTES[d])
        table.append([d, len(L) + 1, "appended-note", "-", h(spec.NOTES[d])])
        outs[d] = "\n".join(new) + "\n"
    for d in (spec.S1, spec.S2):
        if a.in_place:
            Path(d).write_text(outs[d], encoding="utf-8")
            print("written %s sha256 %s" % (d, h(outs[d])))
        elif a.out_dir:
            p = Path(a.out_dir) / Path(d).name
            p.write_text(outs[d], encoding="utf-8")
            print("dry-run %s sha256 %s" % (p.name, h(outs[d])))
    if a.record:
        DATA.mkdir(parents=True, exist_ok=True)
        MANIFEST.write_text(json.dumps(man, indent=0, sort_keys=True) + "\n", encoding="utf-8")
        (DATA / "edited_lines.json").write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        with open(DATA / "line_sha_table.csv", "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["draft", "line", "kind", "old_line_sha256", "new_line_sha256"])
            w.writerows(table)
            w.writerow(["FILE " + spec.S1, "", "file", spec.PRE_FILE_SHA[spec.S1], h(outs[spec.S1])])
            w.writerow(["FILE " + spec.S2, "", "file", spec.PRE_FILE_SHA[spec.S2], h(outs[spec.S2])])
        print("records written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
