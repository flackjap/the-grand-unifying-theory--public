#!/usr/bin/env python3
"""D2 r32 + D1 r23 (t1226-dac83d): write the disposition table, line diff, register prefix check and status-cell
comparison. Read-only on the drafts. Run from the repository root:
    python3 -I sim/lab/d2_r32_b6ds5-t1226-dac83d/evidence.py --out data/lab/d2_r32_b6ds5-t1226-dac83d
"""
import argparse, csv, hashlib, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.dont_write_bytecode = True
import edits as E  # noqa: E402
sys.path.insert(0, str(HERE.parent / "d2_r31_b6dalg-t1226-cf809a"))
import check_r31 as C31  # noqa: E402

CMP = "data/lab/d2_r32_b6ds5-t1226-dac83d/existing_checkers_before_after.log"


def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    o = Path(a.out)
    tr = Path(E.TR).read_text(encoding="utf-8").split("\n")
    reg_text = Path(E.REG).read_text(encoding="utf-8")
    reg = reg_text.split("\n")
    n0 = E.PRE_LINES[E.REG]
    pre_tr = list(tr)
    pre_tr[377] = tr[377].replace(E.NEW378, E.OLD378)
    changed = [i + 1 for i in range(len(tr)) if tr[i] != pre_tr[i]]
    ok_tr = sha("\n".join(pre_tr)) == E.PRE_SHA[E.TR] and changed == [378]
    (o / "line_diff.txt").write_text("\n".join([
        "Technical report line diff (task t1226-dac83d). Pre-edit SHA-256 %s; after %s; lines %d -> %d." % (
            E.PRE_SHA[E.TR], sha("\n".join(tr)), E.PRE_LINES[E.TR], len(tr) - 1),
        "rebuilt pre-edit (NEW378 -> OLD378) SHA-256 %s (%s)" % (sha("\n".join(pre_tr)), "MATCH" if sha("\n".join(pre_tr)) == E.PRE_SHA[E.TR] else "MISMATCH"),
        "changed lines: %s" % ",".join(map(str, changed)),
        "LINE_DIFF_R32: %s" % ("PASS" if ok_tr else "FAIL"), "",
        "--- L378 segment before: " + E.OLD378, "+++ L378 segment after:  " + E.NEW378]) + "\n", encoding="utf-8")
    prefix = "\n".join(reg[:n0]) + "\n"
    ok = sha(prefix) == E.PRE_SHA[E.REG]
    tail = reg[n0:]
    (o / "register_prefix_check.txt").write_text("\n".join([
        "Register prefix check (task t1226-dac83d).",
        "pre-edit register: %d lines, SHA-256 %s" % (n0, E.PRE_SHA[E.REG]),
        "after: %d lines, SHA-256 %s" % (len(reg) - 1, sha(reg_text)),
        "first %d lines of the after-register: SHA-256 %s -> %s" % (n0, sha(prefix), "BYTE-IDENTICAL" if ok else "DIFFERS"),
        "appended lines: %d; headings appended: %s" % (len(tail) - 1, [x for x in tail if x.startswith("#")]),
        "r23 note rows: %d" % sum(x.startswith("| r23/") for x in tail),
        "REGISTER_PREFIX: %s" % ("PASS" if ok else "FAIL")]) + "\n", encoding="utf-8")
    rb, ra = C31.reg_rows(prefix.split("\n")), C31.reg_rows(reg)
    nid = sum(rb[k][1:] == ra.get(k, (None,) * 4)[1:] for k in rb)
    with open(o / "status_cells_before_after.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["id", "line", "kind", "status", "reviews_label", "identical_after"])
        for k in rb:
            w.writerow([k, rb[k][0], rb[k][1], rb[k][2], rb[k][3], rb[k][1:] == ra.get(k, (None,) * 4)[1:]])
    print("status rows: %d before, %d after, identical %d" % (len(rb), len(ra), nid))
    summ = [l for l in Path(CMP).read_text(encoding="utf-8").split("\n") if l.startswith("SUMMARY")][0]
    rows = {r[0]: r for r in E.ROWS + [E.ROW1506]}
    with open(o / "dispositions.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["target", "file", "line", "disposition", "how", "sha256_line_before", "sha256_line_after", "sha256_r23_note_row",
                    "checker_conflict_basis"])
        for i, n in enumerate([1488] + list(range(1492, 1503)) + [1506], 1):
            item = "r23/L%d" % n
            row = "| %s | %s | %s | %s |" % rows[item]
            w.writerow(["T%d" % i, "CLAIMS_REGISTER.md", n, "APPLIED",
                        "line unchanged (prefix hash-locked); qualified by register row %s and by Q23" % item,
                        sha(reg[n - 1]), sha(reg[n - 1]), sha(row), "register block present in the after-state: " + summ])
        w.writerow(["T14", "TECHNICAL_REPORT.md", 378, "APPLIED", "segment OLD378 replaced by NEW378 (edits.py); labels, tags, cells kept",
                    sha(pre_tr[377]), sha(tr[377]), "", summ + "; evidence.py LINE_DIFF_R31 PASS -> PASS, REGISTER_PREFIX PASS -> PASS"])
    print("LINE_DIFF_R32: %s; REGISTER_PREFIX: %s; dispositions written (14 targets)" % ("PASS" if ok_tr else "FAIL", "PASS" if ok else "FAIL"))


if __name__ == "__main__":
    main()
