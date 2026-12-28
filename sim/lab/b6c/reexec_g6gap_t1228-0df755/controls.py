"""Discriminating controls (PREREG P6) for task t1228-0df755. Run from the repository root:

  python3 -I sim/lab/b6c/reexec_g6gap_t1228-0df755/controls.py

Uses the comparator functions of compare.py on altered copies in $LAB_SCRATCH/g6gap/controls.
Writes data/lab/b6c/reexec_g6gap-t1228-0df755/controls.log. Exit 1 if any control misbehaves.
"""
import os
import shutil
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # no __pycache__ in the tree
sys.path.insert(0, str(Path(__file__).resolve().parent))
import compare as C  # noqa: E402

ROOT = Path.cwd()
SCR = Path(os.environ["LAB_SCRATCH"]) / "g6gap"
CTL = SCR / "controls"
OUT = ROOT / "data/lab/b6c/reexec_g6gap-t1228-0df755"
REF_RAW = ROOT / "data/lab/b6c/raw/G_r52.txt"
REG_RAW = SCR / "raw/G_r52.txt"


def alter_row(src, dst, field, fn):
    """Apply fn to one field of the ROW,two line with R=36.0000; return (old, new)."""
    ls = src.read_text().split("\n")
    hdr = next(l.split(",") for l in ls if l.startswith("HEADER,"))
    j, jr = hdr.index(field), hdr.index("R")
    for i, l in enumerate(ls):
        f = l.split(",")
        if l.startswith("ROW,two,") and f[jr] == "36.0000":
            old = f[j]
            f[j] = fn(old)
            ls[i] = ",".join(f)
            dst.write_text("\n".join(ls))
            return old, f[j]
    raise SystemExit("target row not found")


def bump_16th(s):
    """Change the 16th significant digit (last mantissa digit of a %.15e number)."""
    mant, exp = s.split("e")
    digits = [c for c in mant if c.isdigit()]
    assert len(digits) == 16, s
    k = len(mant) - 1
    new = str((int(mant[k]) + 1) % 10)
    return mant[:k] + new + "e" + exp


def main():
    if CTL.exists():
        shutil.rmtree(CTL)
    CTL.mkdir(parents=True)
    log, bad = [], 0

    def check(n, desc, got, exp):
        nonlocal bad
        ok = got in exp
        bad += not ok
        log.append(f"control {n}: {desc} -> {got}; expected {' or '.join(exp)}; {'OK' if ok else 'MISBEHAVED'}")

    # 1 unaltered copy of the regenerated G_r52 raw
    c1 = CTL / "G_r52_unaltered.txt"
    shutil.copy2(REG_RAW, c1)
    v1, _, _ = C.compare_raw(REF_RAW, c1)
    vi, _, _ = C.compare_raw(REF_RAW, REG_RAW)
    check(1, "unaltered copy of regenerated G_r52 raw vs committed", v1, [vi] if vi.startswith("REPRODUCED") else [C.BYTE, C.TOL])
    # 2 one binding digit (16th significant digit of F_raw at R=36)
    c2 = CTL / "G_r52_Fraw_digit.txt"
    o, n = alter_row(REF_RAW, c2, "F_raw", bump_16th)
    v2, l2, _ = C.compare_raw(REF_RAW, c2)
    check(2, f"F_raw at G_r52 R=36 altered {o} -> {n}", v2, [C.NOT])
    log.append("  " + " | ".join(l2[:2]))
    # 3 timing-only change
    c3 = CTL / "G_r52_wall.txt"
    o, n = alter_row(REF_RAW, c3, "wall_s", lambda s: f"{float(s) + 1.0:.4f}")
    v3, l3, _ = C.compare_raw(REF_RAW, c3)
    check(3, f"wall_s at G_r52 R=36 altered {o} -> {n}", v3, [C.TOL])
    log.append("  " + l3[0])
    # 4 committed vs itself
    v4, _, _ = C.compare_raw(REF_RAW, REF_RAW)
    check(4, "committed G_r52 raw vs itself", v4, [C.BYTE])
    # 5 FT comparator: one digit in verdict.csv c,G_r52,36 value
    d5 = CTL / "ft_altered"
    shutil.copytree(SCR / "wc_FT/data/lab/b6c", d5, ignore=shutil.ignore_patterns("raw"))
    p = d5 / "verdict.csv"
    t = p.read_text()
    assert t.count("c,G_r52,36,D1/Fcorr-1,-0.0371643,") == 1
    p.write_text(t.replace("c,G_r52,36,D1/Fcorr-1,-0.0371643,", "c,G_r52,36,D1/Fcorr-1,-0.0371644,"))
    v5, l5 = C.compare_tables(C.REF, d5)
    check(5, "verdict.csv c,G_r52,36 value -0.0371643 -> -0.0371644", v5, [C.NOT])
    log.append("  " + " | ".join(x for x in l5 if "binding_mismatches=1" in x or "field value" in x))
    # 6 FT committed vs itself
    v6, _ = C.compare_tables(C.REF, C.REF)
    check(6, "committed force_table/verdict/convergence_h vs themselves", v6, [C.BYTE])
    log.append(f"RESULT: {6 - bad}/6 controls behaved as pre-registered; "
               + ("comparator discriminating" if not bad else "COMPARATOR NON-DISCRIMINATING: all verdicts NOT-DETERMINED"))
    (OUT / "controls.log").write_text("\n".join(log) + "\n")
    print("\n".join(log))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
