#!/usr/bin/env python3
"""D2 r32 (t1226-dac83d; copied from the r31 script): compare two existing_checkers.py logs (before/after) and their --dump directories.

    python3 -I sim/lab/d2_r32_b6ds5-t1226-dac83d/compare_checkers.py BEFORE_LOG AFTER_LOG BEFORE_DUMP AFTER_DUMP --out P
A checker is SAME if its exit code and its normalised problem list (byte-identical dump file) are unchanged.
"""
import argparse
from pathlib import Path


def rows(p):
    return [l.rstrip("\n").split(" | ") for l in open(p, encoding="utf-8") if l.startswith("sim/")]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("bl"); ap.add_argument("al"); ap.add_argument("bd"); ap.add_argument("ad"); ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = ["existing checkers before/after (task t1226-dac83d). Each committed checker was run unmodified (script SHA-256 prefix",
           "identical before and after) on a full pre-edit and a full post-edit copy of the workspace in LAB_SCRATCH.",
           "Format: checker | script | exit before -> after | normalised problems before -> after | SAME/CHANGED | last summary line after", ""]
    nsame = nexec = nraw = 0
    raw_out = []
    for X, Y in zip(rows(a.bl), rows(a.al)):
        assert X[0] == Y[0]
        name = X[0].replace("/", "_").replace(" ", "_") + ".txt"
        db, da = (Path(a.bd) / name).read_bytes(), (Path(a.ad) / name).read_bytes()
        # revision 1 (review F3): an exit code of 2 with an argparse 'required' message is an invocation that never
        # validated anything; it is reported as NOT-EXECUTED and not counted among the executed validations
        rb, ra = Path(a.bd) / name.replace(".txt", ".raw.txt"), Path(a.ad) / name.replace(".txt", ".raw.txt")
        rawb = rb.read_text(encoding="utf-8").split("\n") if rb.exists() else []
        rawa = ra.read_text(encoding="utf-8").split("\n") if ra.exists() else []
        notexec = X[2] == Y[2] == "exit 2" and "required" in Y[5]
        same = X[1] == Y[1] and X[2] == Y[2] and db == da
        nexec += not notexec
        nsame += same and not notexec
        rsame = rawb == rawa
        nraw += rsame and not notexec
        tag = "NOT-EXECUTED (argument error, no validation performed)" if notexec else ("SAME" if same else "CHANGED")
        out.append("%s | %s%s | %s -> %s | %s -> %s | %s | raw %s | %s" % (X[0], X[1], "" if X[1] == Y[1] else " (SCRIPT CHANGED: %s)" % Y[1],
                   X[2], Y[2], X[4], Y[4], tag, "IDENTICAL" if rsame else "DIFFERS", Y[5][:120]))
        if not rsame:
            raw_out.append("RAW DIFF %s:" % X[0])
            raw_out += ["  - " + l[:300] for l in rawb if l and l not in rawa]
            raw_out += ["  + " + l[:300] for l in rawa if l and l not in rawb]
    out.append("")
    out += raw_out
    out.append("")
    out.append("SUMMARY: %d of %d executed checkers SAME (normalised); %d of %d with byte-identical raw problem lists; "
               "%d invocations NOT-EXECUTED" % (nsame, nexec, nraw, nexec, len(rows(a.bl)) - nexec))
    Path(a.out).write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(l for l in out if "CHANGED" in l or l.startswith("SUMMARY")))


if __name__ == "__main__":
    main()
