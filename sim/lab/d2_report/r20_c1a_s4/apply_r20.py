"""Apply the D2 r20 + D1 r14 edits to the pinned report and register (refuses if the inputs are not pinned).
Writes data/lab/d2_report/r20_c1a_s4/pinned_line_sha256.json (per-line SHA-256 of both pinned inputs), used by
check_r20.py for the exact reconstruction. Files are read and written as bytes (no newline translation).
Usage: python3 -I -B sim/lab/d2_report/r20_c1a_s4/apply_r20.py [ROOT]
"""
import hashlib
import json
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import edits_r20 as E  # noqa: E402

PINS = "data/lab/d2_report/r20_c1a_s4/pinned_line_sha256.json"


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def lh(t):
    return [hashlib.sha256(x.encode()).hexdigest() for x in t.split("\n")]


def main(root="."):
    rp, gp = os.path.join(root, E.REPORT), os.path.join(root, E.REGISTER)
    if sha(rp) != E.PIN_REPORT or sha(gp) != E.PIN_REGISTER:
        sys.exit("inputs not at the pinned hashes; refusing")
    rep0 = open(rp, "rb").read().decode("utf-8")
    reg0 = open(gp, "rb").read().decode("utf-8")
    with open(os.path.join(root, PINS), "w", encoding="utf-8", newline="\n") as f:
        json.dump({"report_sha256": E.PIN_REPORT, "register_sha256": E.PIN_REGISTER,
                   "report": lh(rep0), "register": lh(reg0)}, f, indent=0)
        f.write("\n")
    rep1, reg1 = E.apply_report(rep0), E.apply_register(reg0)
    with open(rp, "wb") as f:
        f.write(rep1.encode("utf-8"))
    with open(gp, "wb") as f:
        f.write(reg1.encode("utf-8"))
    print("applied", len(E.EDITS), "report fragment edits on", len(set(e[1] for e in E.EDITS)),
          "pinned lines, 1 report header line, 1 register revision note")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
