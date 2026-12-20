"""G6 re-execution wrapper (task t1220-930aba). Run from the repository root.

  python3 -I sim/lab/repro_g6_t1220-930aba/run.py b1
  python3 -I sim/lab/repro_g6_t1220-930aba/run.py build
  python3 -I sim/lab/repro_g6_t1220-930aba/run.py grid <G_h32|G_r80|G_ref|G_h16>
  python3 -I sim/lab/repro_g6_t1220-930aba/run.py drop <grid> <reason>
  python3 -I sim/lab/repro_g6_t1220-930aba/run.py ft

All runs happen in fresh scratch working copies under $LAB_SCRATCH/g6 (PREREG P2). Run records are
appended to data/lab/repro_g6_t1220-930aba/runs.json. Committed files are never written.
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path.cwd()
SCR = Path(os.environ["LAB_SCRATCH"]) / "g6"
OUT = ROOT / "data/lab/repro_g6_t1220-930aba"
PREREG = ROOT / "research/track-b/repro-g6-t1220-930aba/PREREG.md"
PREREG_SHA = "456ce765a59d1f2e0c33534a266285f6d7d8eca6b18442187179dc0dd0b6371b"
CAP = 540.0
TOTAL_CAP = 1500.0
RLIST = "18,19,20,21,22,23,24,25,26,28,29,30,31,32,34,35,36,37,38"
GRIDS = {
    "G_h32": ("64", "80", "0.32", RLIST, "1"),
    "G_r80": ("80", "80", "0.25", "22,23,24,25,26,28,29,30,31,32,34,35,36,37,38,18,19,20,21", "0"),
    "G_ref": ("64", "80", "0.25", RLIST, "1"),
    "G_h16": ("64", "80", "0.16", RLIST, "1"),
}
ARCHIVED = {"G_ref": 351.62, "G_h32": 230.01, "G_h16": 823.00, "G_r80": 212.01}
COPY = ["sim/e7_radial.cpp", "sim/lab/b1", "data/lab/b1", "sim/lab/b6c", "data/lab/b6c"]
BIN = SCR / "build" / "e7_two_body_param"


def check_prereg():
    h = hashlib.sha256(PREREG.read_bytes()).hexdigest()
    if h != PREREG_SHA:
        sys.exit(f"PREREG hash mismatch: {h}")


def fresh_copy(name):
    wc = SCR / f"wc_{name}"
    if wc.exists():
        shutil.rmtree(wc)
    for rel in COPY:
        src, dst = ROOT / rel, wc / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        (shutil.copytree if src.is_dir() else shutil.copy2)(src, dst)
    return wc


def record(entry):
    path = OUT / "runs.json"
    runs = json.loads(path.read_text()) if path.exists() else []
    runs.append(entry)
    path.write_text(json.dumps(runs, indent=1) + "\n")


def timed(cmd, cwd, stdout=None, env=None):
    t0 = time.time()
    start = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(t0))
    try:
        p = subprocess.run(cmd, cwd=cwd, stdout=stdout, stderr=subprocess.PIPE, env=env, timeout=CAP)
        rc, timeout = p.returncode, False
        err = p.stderr.decode(errors="replace")[-2000:]
    except subprocess.TimeoutExpired:
        rc, timeout, err = None, True, "TIMEOUT"
    return dict(cmd=" ".join(map(str, cmd)), start_utc=start, wall_s=round(time.time() - t0, 2),
                exit=rc, timeout=timeout, stderr_tail=err)


def sim_total():
    path = OUT / "runs.json"
    runs = json.loads(path.read_text()) if path.exists() else []
    return sum(r["wall_s"] for r in runs if r.get("sim"))


def main():
    check_prereg()
    OUT.mkdir(parents=True, exist_ok=True)
    SCR.mkdir(parents=True, exist_ok=True)
    what = sys.argv[1]
    if what == "b1":
        wc = fresh_copy("B1")
        for f in ("summary.csv", "timeseries.csv", "comparison.csv"):
            (wc / "data/lab/b1" / f).unlink()
        (wc / "sim/lab/b1/e7_control.cpp").unlink()
        env = dict(os.environ, TMPDIR=str(wc / "sim/lab/b1"))
        r1 = timed(["python3", "sim/lab/b1/run.py"], wc, env=env)
        r1.update(item="B1", step="run.py", sim=True)
        record(r1)
        with open(SCR / "B1_compare_stdout.txt", "wb") as fh:
            r2 = timed(["python3", "sim/lab/b1/compare.py"], wc, stdout=fh, env=env)
        r2.update(item="B1", step="compare.py", sim=True)
        record(r2)
        print(r1, r2, sep="\n")
    elif what == "build":
        BIN.parent.mkdir(parents=True, exist_ok=True)
        env = dict(os.environ, TMPDIR=str(BIN.parent))
        r = timed(["g++", "-O3", "-std=c++17", "-Wall", str(ROOT / "sim/lab/b6c/e7_two_body_param.cpp"),
                   "-o", str(BIN)], ROOT, env=env)
        r.update(item="B6c", step="build", sim=False)
        record(r)
        print(r)
    elif what == "grid":
        g = sys.argv[2]
        lr, lz, h, rl, pm = GRIDS[g]
        (SCR / "raw").mkdir(exist_ok=True)
        out = SCR / "raw" / f"{g}.txt"
        if out.exists():
            out.unlink()
        with open(out, "wb") as fh:
            r = timed([str(BIN), "sweep", g, lr, lz, h, rl, pm], SCR, stdout=fh)
        r.update(item=g, step="sweep", sim=True, archived_real_s=ARCHIVED[g])
        record(r)
        print(r, "sim_total", sim_total())
    elif what == "drop":
        g, reason = sys.argv[2], " ".join(sys.argv[3:])
        record(dict(item=g, step="dropped", sim=False, wall_s=0.0, exit=None, timeout=False,
                    start_utc=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), reason=reason))
    elif what == "ft":
        wc = fresh_copy("FT")
        for f in ("force_table.csv", "verdict.csv", "configs.csv", "convergence_h.csv",
                  "timing.csv", "posthoc_box_extrapolation.csv"):
            (wc / "data/lab/b6c" / f).unlink()
        used = {}
        for g in GRIDS:
            reg = SCR / "raw" / f"{g}.txt"
            runs = json.loads((OUT / "runs.json").read_text())
            ok = any(x["item"] == g and x["step"] == "sweep" and x["exit"] == 0 for x in runs)
            if ok and reg.exists():
                shutil.copy2(reg, wc / "data/lab/b6c/raw" / f"{g}.txt")
                used[g] = "regenerated"
            else:
                used[g] = "committed"
        with open(SCR / "FT_analyze_stdout.txt", "wb") as fh:
            r = timed(["python3", "-I", "sim/lab/b6c/analyze.py"], wc, stdout=fh)
        r.update(item="FT", step="analyze.py", sim=False, raw_sources=used)
        record(r)
        print(r)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
