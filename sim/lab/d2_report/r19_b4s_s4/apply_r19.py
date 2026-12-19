"""Apply the D2 r19 + D1 r13 edits to the pinned report and register (refuses if the inputs are not pinned).
Also writes data/lab/d2_report/r19_b4s_s4/pinned_line_sha256.json (per-line SHA-256 of both pinned inputs),
which check_r19.py uses for the exact reconstruction.

Revision 1 (review findings R19-01/R19-02): inputs are read as bytes without newline translation, and
`--revise-r0` upgrades a revision-0 edited report in place (only the G-35 parenthetical changes, R0_G35 -> R1_G35;
the register is not touched). check_r19.py then verifies the result against the pinned hashes.
Usage: python3 -I apply_r19.py [ROOT]            (from the pinned drafts)
       python3 -I apply_r19.py [ROOT] --revise-r0 (from the revision-0 edited drafts)
"""
import hashlib
import json
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import edits_r19 as E  # noqa: E402

PINS = "data/lab/d2_report/r19_b4s_s4/pinned_line_sha256.json"
R0_REPORT = "bd86b98b1c2befb242fb8bf2893730df11c447575bb651add87fb71a041293af"
R0_REGISTER = "26a09400f6fb50a61b4a03a5c412bda8fe061ae0111385c30efffcc97472d2a0"


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def read_exact(p):
    return open(p, "rb").read().decode("utf-8")


def write_exact(p, text):
    with open(p, "wb") as f:
        f.write(text.encode("utf-8"))


def line_hashes(text):
    return [hashlib.sha256(ln.encode()).hexdigest() for ln in text.split("\n")]


def revise_r0(root):
    rp, gp = os.path.join(root, E.REPORT), os.path.join(root, E.REGISTER)
    if sha(rp) != R0_REPORT or sha(gp) != R0_REGISTER:
        sys.exit("inputs not at the revision-0 hashes; refusing")
    rep = read_exact(rp)
    assert rep.count(E.R0_G35) == 1, "revision-0 G-35 parenthetical not found exactly once"
    write_exact(rp, rep.replace(E.R0_G35, E.R1_G35))
    print("revised G-35 parenthetical (revision 0 -> revision 1); register untouched")


def main(root="."):
    rp, gp = os.path.join(root, E.REPORT), os.path.join(root, E.REGISTER)
    if sha(rp) != E.PIN_REPORT or sha(gp) != E.PIN_REGISTER:
        sys.exit("inputs not at the pinned hashes; refusing")
    rep0 = read_exact(rp)
    reg0 = read_exact(gp)
    with open(os.path.join(root, PINS), "w", encoding="utf-8", newline="\n") as f:
        json.dump({"report_sha256": E.PIN_REPORT, "register_sha256": E.PIN_REGISTER,
                   "report": line_hashes(rep0), "register": line_hashes(reg0)}, f, indent=0)
        f.write("\n")
    write_exact(rp, E.apply_report(rep0))
    write_exact(gp, E.apply_register(reg0))
    print("applied", len(E.EDITS), "report fragment edits on", len(set(e[1] for e in E.EDITS)),
          "pinned lines, 1 report header line, 1 register revision note")


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if x != "--revise-r0"]
    (revise_r0 if "--revise-r0" in sys.argv[1:] else main)(a[0] if a else ".")
