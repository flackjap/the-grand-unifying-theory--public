"""Discriminating controls for compare.py (PREREG P6). Run from repo root after compare.py:

  python3 -I sim/lab/repro_g6_t1220-930aba/controls.py

Works on copies of the regenerated outputs in $LAB_SCRATCH/g6/controls; writes controls.log.
"""
import os
import shutil
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # no binary __pycache__ in the committed tree
sys.path.insert(0,str(Path(__file__).resolve().parent))
import compare as C  # noqa: E402

ROOT = Path.cwd()
SCR = Path(os.environ["LAB_SCRATCH"]) / "g6"
CTL = SCR / "controls"
OUT = ROOT / "data/lab/repro_g6_t1220-930aba"


def bump_last_digit(s):
    i = max(k for k, ch in enumerate(s) if ch.isdigit())
    return s[:i] + str((int(s[i]) + 1) % 10) + s[i + 1:]


def alter_field(path, line_pred, col_of):
    rl = path.read_bytes().decode().split("\n")
    for i, ln in enumerate(rl):
        if line_pred(ln):
            f = ln.rstrip("\r").split(",")
            j = col_of(f)
            old = f[j]
            f[j] = bump_last_digit(old)
            rl[i] = ",".join(f) + ("\r" if ln.endswith("\r") else "")
            path.write_bytes("\n".join(rl).encode())
            return f"line {i + 1} field {j}: {old!r} -> {f[j]!r}"
    raise RuntimeError("no line matched")


def main():
    if CTL.exists():
        shutil.rmtree(CTL)
    CTL.mkdir(parents=True)
    log, ok = [], True

    def expect(name, got, want, note=""):
        nonlocal ok
        good = got in want
        ok &= good
        log.append(f"{name}: verdict {got}; expected {' or '.join(want)}; {'PASS' if good else 'FAIL'} {note}")

    ref_b1 = ROOT / "data/lab/b1"
    reproduced = (C.BYTE, C.TOL)
    # 1. unaltered B1 copy
    d = CTL / "b1_unaltered"
    shutil.copytree(SCR / "wc_B1/data/lab/b1", d)
    expect("C1 B1 unaltered copy", C.compare_b1(ref_b1, d)[0], reproduced)
    # 2. one binding digit in summary.csv (q160, baseline row)
    d = CTL / "b1_digit"
    shutil.copytree(SCR / "wc_B1/data/lab/b1", d)
    note = alter_field(d / "summary.csv", lambda ln: ln.startswith("baseline,"), lambda f: 7)
    v, lg = C.compare_b1(ref_b1, d)
    expect("C2 B1 summary.csv q160 last digit altered", v, (C.NOT,), note + " | " + "; ".join(lg[-1:]))
    # 3-5 on G_ref raw
    ref_raw = ROOT / "data/lab/b6c/raw/G_ref.txt"
    src = SCR / "raw/G_ref.txt"
    p = CTL / "G_ref_unaltered.txt"
    shutil.copy2(src, p)
    expect("C3 G_ref raw unaltered copy", C.compare_raw(ref_raw, p)[0], reproduced)
    hdr = [ln.split(",") for ln in src.read_text().splitlines() if ln.startswith("HEADER,")][0]
    p = CTL / "G_ref_digit.txt"
    shutil.copy2(src, p)
    note = alter_field(p, lambda ln: ln.startswith("ROW,two,") and ",24.0000," in ln,
                       lambda f: hdr.index("F_raw"))
    v, lg = C.compare_raw(ref_raw, p)
    expect("C4 G_ref raw F_raw(R=24) last digit altered", v, (C.NOT,), note + " | " + "; ".join(lg[-1:]))
    # 4b. last mantissa digit (ulp-scale change, stricter than an exponent digit)
    p = CTL / "G_ref_mantissa.txt"
    shutil.copy2(src, p)
    rl = p.read_text().split("\n")
    i = next(k for k, ln in enumerate(rl) if ln.startswith("ROW,two,") and ",24.0000," in ln)
    f = rl[i].split(",")
    j = hdr.index("F_raw")
    old = f[j]
    mant, exp = old.split("e")
    f[j] = bump_last_digit(mant) + "e" + exp
    rl[i] = ",".join(f)
    p.write_text("\n".join(rl))
    v, lg = C.compare_raw(ref_raw, p)
    expect("C4b G_ref raw F_raw(R=24) last mantissa digit altered", v, (C.NOT,),
           f"line {i + 1} field {j}: {old!r} -> {f[j]!r}")
    p = CTL / "G_ref_timing.txt"
    shutil.copy2(src, p)
    note = alter_field(p, lambda ln: ln.startswith("ROW,two,") and ",24.0000," in ln,
                       lambda f: hdr.index("wall_s"))
    expect("C5 G_ref raw wall_s(R=24) altered (timing only)", C.compare_raw(ref_raw, p)[0], (C.TOL,), note)
    # 6 extra: committed reference compared with itself (byte-identical path)
    expect("C6 committed G_ref raw vs itself", C.compare_raw(ref_raw, ref_raw)[0], (C.BYTE,))
    log.append(f"ALL CONTROLS {'PASS' if ok else 'FAIL'}")
    (OUT / "controls.log").write_text("\n".join(log) + "\n")
    print("\n".join(log))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
