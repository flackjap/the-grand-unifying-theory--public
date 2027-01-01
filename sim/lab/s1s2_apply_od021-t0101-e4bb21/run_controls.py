#!/usr/bin/env python3
"""Negative and positive controls for the successor check and the evidence verifier (PREREG section 5).

    python3 -I sim/lab/s1s2_apply_od021-t0101-e4bb21/run_controls.py SCRATCH_DIR [--log P]

Every mutation is made on scratch copies; the in-tree drafts, register and spec.py are only read.
"""
import argparse, shutil, subprocess, sys
from pathlib import Path

sys.dont_write_bytecode = True  # no __pycache__ in the patch
sys.path.insert(0, str(Path(__file__).resolve().parent))
import spec  # noqa: E402
from common import DATA  # noqa: E402

HERE = "sim/lab/s1s2_apply_od021-t0101-e4bb21"
SUCC = HERE + "/successor_check.py"
CUR = "sim/lab/d2_report/s1s2fix-t1224-14e4f8/check_s1s2_current.py"


def run(cmd):
    r = subprocess.run([sys.executable, "-I"] + cmd, capture_output=True, text=True, timeout=300)
    last = [x for x in r.stdout.splitlines() if "RESULT" in x or "SUCCESSOR_CHECK" in x or "EVIDENCE:" in x]
    return r.returncode, (last[-1] if last else (r.stdout + r.stderr).strip().splitlines()[-1:])


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("scratch"); ap.add_argument("--log", default=str(DATA / "controls.log"))
    a = ap.parse_args()
    sc = Path(a.scratch).resolve()
    if sc.exists():
        shutil.rmtree(sc)
    sc.mkdir(parents=True)
    rows, ok = [], True

    def case(name, s1txt, s2txt, expect_fail, reg=None, checker=SUCC):
        nonlocal ok
        d = sc / name; d.mkdir()
        p1, p2 = d / "S1.md", d / "S2.md"
        p1.write_bytes(s1txt.encode("utf-8")); p2.write_bytes(s2txt.encode("utf-8"))
        cmd = [checker, "--s1", str(p1), "--s2", str(p2)]
        if reg:
            cmd += ["--register", str(reg)]
        rc, last = run(cmd)
        good = (rc != 0) if expect_fail else (rc == 0)
        ok &= good
        rows.append("%-4s %-62s expect %-4s got exit=%d %s  [%s]" % (
            "OK" if good else "BAD", name, "FAIL" if expect_fail else "PASS", rc, "REJECTED" if rc else "ACCEPTED", last))

    s1 = Path(spec.S1).read_text(encoding="utf-8"); s2 = Path(spec.S2).read_text(encoding="utf-8")
    L1, L2 = s1.split("\n"), s2.split("\n")
    case("P0 positive: edited drafts unchanged", s1, s2, False)
    m = list(L1); m[46] = m[46].replace("X4 for CL1", "X4  for CL1", 1); assert m[46] != L1[46]
    case("N1 unlisted line changed (S1:47)", "\n".join(m), s2, True)
    import json
    old71 = next(r["old_text"] for r in json.loads((DATA / "edited_lines.json").read_text(encoding="utf-8")) if r["line"] == 71)
    m = list(L2); m[70] = old71
    case("N2 listed line reverted (S2:71 to its old text)", s1, "\n".join(m), True)
    case("N3 extra appended line after the note (S2)", s1, s2 + "*Editorial (extra):* not listed.\n", True)
    m = list(L2); m[69] = m[69].replace("[reg: B6D-29; NUMERICAL_OBSERVATION; UNREVIEWED]",
                                        "[reg: B6D-29; NUMERICAL_OBSERVATION; REVIEWED-SAME-PROVIDER]"); assert m[69] != L2[69]
    case("N4a register status label changed in a draft tag (S2:70 B6D-29)", s1, "\n".join(m), True)
    reg = sc / "register_mut.md"
    R = Path(spec.REG).read_text(encoding="utf-8").split("\n")
    i = next(k for k, x in enumerate(R) if x.startswith("| B6D-30 |"))
    R[i] = R[i].replace("| UNREVIEWED |", "| REVIEWED-SAME-PROVIDER |", 1); reg.write_text("\n".join(R), encoding="utf-8")
    case("N4b register status label changed in the register (B6D-30)", s1, s2, True, reg=reg)
    case("N5 CRLF line endings (S1)", s1.replace("\n", "\r\n"), s2, True)
    pre = sc / "pre"; rc = subprocess.run([sys.executable, "-I", HERE + "/reconstruct_pre.py", str(pre)], capture_output=True).returncode
    case("N6 pre-edit snapshot (reconstructed, hash-verified; rc %d)" % rc,
         (pre / "SECTION1_DRAFT.md").read_text(encoding="utf-8"), (pre / "SECTION2_DRAFT.md").read_text(encoding="utf-8"), True)
    m = list(L2); m[70] = old71
    case("NE2 current-state checker on the N2 mutation", s1, "\n".join(m), True, checker=CUR)
    case("PE current-state checker on the edited drafts", s1, s2, False, checker=CUR)
    # NE1: altered quotation in a scratch copy of spec.py -> verify_evidence.py must fail
    sd = sc / "specmut"; sd.mkdir()
    for f in ("spec.py", "common.py", "verify_evidence.py"):
        shutil.copyfile(Path(HERE) / f, sd / f)
    t = (sd / "spec.py").read_text(encoding="utf-8")
    t2 = t.replace('now adds "$h\\in\\{0.25,0.20,0.16\\}$ on the B6d', 'now adds "$h\\in\\{0.25,0.21,0.16\\}$ on the B6d', 1)
    assert t2 != t
    (sd / "spec.py").write_text(t2, encoding="utf-8")
    rc, last = run([str(sd / "verify_evidence.py")])
    good = rc != 0; ok &= good
    rows.append("%-4s %-62s expect FAIL got exit=%d %s  [%s]" % ("OK" if good else "BAD", "NE1 altered S2:70 quotation in a spec.py copy",
                                                                 rc, "REJECTED" if rc else "ACCEPTED", last))
    neg = sum(1 for r in rows if "expect FAIL" in r); negok = sum(1 for r in rows if "expect FAIL" in r and r.startswith("OK"))
    pos = sum(1 for r in rows if "expect PASS" in r); posok = sum(1 for r in rows if "expect PASS" in r and r.startswith("OK"))
    rows.append("CONTROLS: %s (negative rejected %d/%d; positive accepted %d/%d)" % ("OK" if ok else "NOT OK", negok, neg, posok, pos))
    text = "\n".join(rows) + "\n"
    Path(a.log).write_text(text, encoding="utf-8")
    sys.stdout.write(text)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
