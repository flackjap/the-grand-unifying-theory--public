#!/usr/bin/env python3
"""Run the three historical checkers, unmodified, on the hash-verified pre-edit snapshot and on the edited drafts.

    python3 -I sim/lab/s1s2_apply_od021-t0101-e4bb21/run_historical.py SCRATCH_DIR [--out P]

For each side (PRE = reconstruct_pre.py output, SHA-256 verified; POST = in-tree drafts) a scratch root is built with
copies of publication/2026-12/, the Section 9 draft, the r33-prep data directory and the two drafts of that side.
check_r33p.py (Q10 reads the drafts relative to the working directory) runs with cwd = that root and --pre . --root .;
check_r31.py runs with --root; line_diff.py runs from the repository with --s1/--s2. Recorded per run: exit code,
RESULT line, every line naming SECTION1_DRAFT / SECTION2_DRAFT or a Section 1/2 line, and the number of other
problem lines (pre-existing failures on other files are counted, not attributed to this task).
"""
import argparse, shutil, subprocess, sys
from pathlib import Path

sys.dont_write_bytecode = True  # no __pycache__ in the patch
sys.path.insert(0, str(Path(__file__).resolve().parent))
import spec  # noqa: E402
from common import DATA, fsha  # noqa: E402

REPO = Path.cwd()
CHK = {"line_diff": "sim/lab/d2_report/s1s2fix-t1224-14e4f8/line_diff.py",
       "check_r33p": "sim/lab/d2_r33p_b6d7cell-t1226-c7633b/check_r33p.py",
       "check_r31": "sim/lab/d2_r31_b6dalg-t1226-cf809a/check_r31.py"}
KEEP = ("SECTION1_DRAFT", "SECTION2_DRAFT", "S1:", "S2:", "S1 ", "S2 ")


def build_root(root, s1, s2):
    if root.exists():
        shutil.rmtree(root)
    shutil.copytree("publication/2026-12", root / "publication/2026-12")
    shutil.copytree("data/lab/d2_r33p_b6d7cell-t1226-c7633b", root / "data/lab/d2_r33p_b6d7cell-t1226-c7633b")
    for d, p in ((spec.S1, s1), (spec.S2, s2), ("research/track-d/D2-section9-t1218-fb2b1d/SECTION9_DRAFT.md", None)):
        (root / d).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(p or d, root / d)


def run(cmd, cwd):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=600)
    return r.returncode, (r.stdout + r.stderr).splitlines()


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("scratch"); ap.add_argument("--out", default=str(DATA / "historical_checkers.txt"))
    a = ap.parse_args()
    sc = Path(a.scratch).resolve()
    pre = sc / "pre_snapshot"
    rc, o = run([sys.executable, "-I", "sim/lab/s1s2_apply_od021-t0101-e4bb21/reconstruct_pre.py", str(pre)], REPO)
    if rc:
        print("\n".join(o)); return 1
    sides = {"PRE": (pre / "SECTION1_DRAFT.md", pre / "SECTION2_DRAFT.md"), "POST": (Path(spec.S1), Path(spec.S2))}
    out = ["historical checkers, unmodified (task t0101-e4bb21); files byte-identical: see SHA256SUMS.txt"]
    for side, (s1, s2) in sides.items():
        out.append("== %s drafts: S1 %s S2 %s" % (side, fsha(s1), fsha(s2)))
        root = sc / ("root_" + side.lower())
        build_root(root, s1, s2)
        runs = [("line_diff", [sys.executable, "-I", CHK["line_diff"], "--s1", str(s1.resolve()), "--s2", str(s2.resolve())], REPO),
                ("check_r33p", [sys.executable, "-I", str(REPO / CHK["check_r33p"]), "--pre", ".", "--root", ".",
                                "--log", str(sc / ("r33p_%s.log" % side))], root),
                ("check_r31", [sys.executable, "-I", CHK["check_r31"], "--root", str(root), "--log", str(sc / ("r31_%s.log" % side))], REPO)]
        for name, cmd, cwd in runs:
            rc, lines = run(cmd, cwd)
            logf = sc / ("r33p_%s.log" % side) if name == "check_r33p" else None
            body = logf.read_text(encoding="utf-8").splitlines() if logf and logf.exists() else lines
            res = [x for x in lines if "RESULT" in x] or ["(no RESULT line)"]
            keep = [x for x in body if any(k in x for k in KEEP) and ("FAIL" in x or "PROBLEM" in x)]
            if name == "check_r33p":
                keep = [x for x in keep if " Q10 " in x]
                other = [x for x in body if x.startswith("PROBLEM") and x not in keep]
                q10 = [x for x in body if x.startswith("PROBLEM Q10")]
                out.append("%s %s exit=%d %s | Q10 problems total %d, on S1/S2 drafts %d; other-rule problems %d (invocation with --pre . --root . is not that task's protocol; not interpreted)" % (
                    side, name, rc, res[-1].strip(), len(q10), len(keep), len(other) - (len(q10) - len(keep))))
            else:
                other = [x for x in body if ("FAIL" in x) and "RESULT" not in x and x not in keep]
                out.append("%s %s exit=%d %s | S1/S2 fail lines %d; other fail lines %d" % (side, name, rc, res[-1].strip(), len(keep), len(other)))
                if name == "check_r31":
                    out += ["    other: " + x.strip() for x in other]
            out += ["    " + x.strip() for x in keep]
    text = "\n".join(out) + "\n"
    Path(a.out).write_text(text, encoding="utf-8")
    sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
