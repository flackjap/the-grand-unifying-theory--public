"""Apply the D2 r18 + D1 r12 edits to the pinned report and register (refuses if the inputs are not pinned).
Usage: python3 -I apply_r18.py [ROOT]
"""
import hashlib
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import edits_r18 as E  # noqa: E402


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def main(root="."):
    rp, gp = os.path.join(root, E.REPORT), os.path.join(root, E.REGISTER)
    if sha(rp) != E.PIN_REPORT or sha(gp) != E.PIN_REGISTER:
        sys.exit("inputs not at the pinned hashes; refusing")
    rep = E.apply_report(open(rp, encoding="utf-8").read())
    reg = E.apply_register(open(gp, encoding="utf-8").read())
    open(rp, "w", encoding="utf-8").write(rep)
    open(gp, "w", encoding="utf-8").write(reg)
    print("applied", len(E.EDITS), "report edits, 1 header line, r12 revision note, per-entry notes and",
          len(E.POINTERS), "Reviews / PRs pointers")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
