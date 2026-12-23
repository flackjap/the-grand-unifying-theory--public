#!/usr/bin/env python3
"""Reconstruct the pre-edit bases from the edited files (PREREG_REV1 A2).

Usage: python3 -I -B recon_bases_r25.py <edited_report> <edited_register> <out_base_report_masked> <out_base_register>

The register base is exact: U-RN and U-PE are removed, and the result must hash to PREREG P1 (65b1d02d...).
The report base is G3-masked: U-H is stripped from line 19, U-23 is deleted and the single `| G3 |` line is
replaced by `| G3 | <masked> |`, because the exact base G3 row is not held by any committed file. The masked
hash is printed. check_r25.py compares it with MASKED_BASE_REPORT_SHA.
"""
import hashlib, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import edits_r25 as E  # noqa: E402

MASK = "| G3 | <masked> |"


def mask_report(text):
    lines = text.split("\n")
    g = [k for k, l in enumerate(lines) if l.startswith("| G3 |")]
    if len(g) != 1:
        raise SystemExit("expected exactly one G3 line")
    lines[g[0]] = MASK
    return "\n".join(lines)


def main():
    rep_p, reg_p, out_rep, out_reg = sys.argv[1:5]
    reg = open(reg_p).read()
    if reg.count(E.RN_BLOCK) != 1 or not reg.endswith(E.PE_BLOCK):
        raise SystemExit("edited register does not contain the U-RN/U-PE units of edits_r25.py")
    bg = reg.replace(E.RN_BLOCK, "", 1)[: -len(E.PE_BLOCK)]
    ok = hashlib.sha256(bg.encode()).hexdigest() == E.BASE_REGISTER_SHA
    print("register base exact:", ok)
    rep = open(rep_p).read().split("\n")
    if not rep[18].endswith(E.HEADER_APPEND):
        raise SystemExit("line 19 does not end with U-H")
    rep[18] = rep[18][: -len(E.HEADER_APPEND)]
    i = [k for k, l in enumerate(rep) if l == E.U23_ROW]
    if len(i) != 1:
        raise SystemExit("U-23 row not found exactly once")
    del rep[i[0]]
    m = mask_report("\n".join(rep))
    print("masked report base sha256:", hashlib.sha256(m.encode()).hexdigest())
    open(out_rep, "w").write(m)
    open(out_reg, "w").write(bg)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
