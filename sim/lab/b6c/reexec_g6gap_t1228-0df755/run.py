"""Driver for the B6c G6-gap re-execution (task t1228-0df755). Run from the repository root:

  python3 -I sim/lab/b6c/reexec_g6gap_t1228-0df755/run.py check     # P1 input hashes
  python3 -I sim/lab/b6c/reexec_g6gap_t1228-0df755/run.py build
  python3 -I sim/lab/b6c/reexec_g6gap_t1228-0df755/run.py grid <ID>  # applies P5 drop rule first
  python3 -I sim/lab/b6c/reexec_g6gap_t1228-0df755/run.py ft         # analyze.py on all-regenerated copy

Everything executes under $LAB_SCRATCH/g6gap (PREREG P2). Run records go to
data/lab/b6c/reexec_g6gap-t1228-0df755/runs.json. Committed files are only read.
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
SCR = Path(os.environ["LAB_SCRATCH"]) / "g6gap"
OUT = ROOT / "data/lab/b6c/reexec_g6gap-t1228-0df755"
PREREG = ROOT / "research/track-b/B6c-two-body-force-convergence/reexec-g6gap-t1228-0df755/PREREG.md"
PREREG_SHA = "72b34fdaf5fb8b002b12cfdf8ef5339352e5574de77f2e24ed20c5f56e0f6c85"
INPUT_SHA = {"sim/lab/b6c/e7_two_body_param.cpp": "cc94f4578372706b1a5c175c1dc47dba076a242f6ac0bc3d4dbed08d3a30a868",
             "sim/lab/b6c/analyze.py": "aa2e95b9e10cebbca2443c62124b3b37d9cdbb2dda9d2663ef55190e40a478fc"}
CAP, TOTAL_CAP = 540.0, 1500.0
H16_LATEST_START = "2026-12-28T13:55:00Z"
RLIST = "18,19,20,21,22,23,24,25,26,28,29,30,31,32,34,35,36,37,38"
GRIDS = {  # PREREG P3, in run order
    "G_r40": ("40", "80", "0.25", RLIST, "0"),
    "G_r52": ("52", "80", "0.25", RLIST, "0"),
    "G_z60": ("64", "60", "0.25", RLIST, "0"),
    "G_h32": ("64", "80", "0.32", RLIST, "1"),
    "G_r80": ("80", "80", "0.25", "22,23,24,25,26,28,29,30,31,32,34,35,36,37,38,18,19,20,21", "0"),
    "G_ref": ("64", "80", "0.25", RLIST, "1"),
    "G_h16": ("64", "80", "0.16", RLIST, "1"),
}
ARCHIVED = {"G_r40": 113.9, "G_r52": 163.5, "G_z60": 142.9, "G_h32": 230.0, "G_r80": 212.0,
            "G_ref": 351.6, "G_h16": 823.0}
BIN = SCR / "build" / "e7_two_body_param"
OUTPUTS = ("configs.csv", "force_table.csv", "convergence_h.csv", "verdict.csv", "timing.csv",
           "posthoc_box_extrapolation.csv")


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def check_prereg():
    h = sha(PREREG)
    if h != PREREG_SHA:
        sys.exit(f"PREREG hash mismatch: {h}")


def runs():
    p = OUT / "runs.json"
    return json.loads(p.read_text()) if p.exists() else []


def record(entry):
    rs = runs()
    rs.append(entry)
    (OUT / "runs.json").write_text(json.dumps(rs, indent=1) + "\n")


def utc(t=None):
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(t))


def rel(s):
    return str(s).replace(str(SCR), "$LAB_SCRATCH/g6gap").replace(str(ROOT) + "/", "")


def timed(cmd, cwd, stdout=None, env=None):
    t0 = time.time()
    try:
        p = subprocess.run([str(c) for c in cmd], cwd=cwd, stdout=stdout, stderr=subprocess.PIPE, env=env,
                           timeout=CAP)
        rc, to, err = p.returncode, False, p.stderr.decode(errors="replace")[-2000:]
    except subprocess.TimeoutExpired:
        rc, to, err = None, True, "TIMEOUT"
    return dict(cmd=" ".join(rel(c) for c in cmd), start_utc=utc(t0), wall_s=round(time.time() - t0, 2),
                exit=rc, timeout=to, stderr_tail=rel(err))


def main():
    check_prereg()
    OUT.mkdir(parents=True, exist_ok=True)
    SCR.mkdir(parents=True, exist_ok=True)
    what = sys.argv[1]
    if what == "check":
        res = {k: (sha(ROOT / k), v, sha(ROOT / k) == v) for k, v in INPUT_SHA.items()}
        ok = all(x[2] for x in res.values())
        record(dict(item="inputs", step="sha256_check", sim=False, wall_s=0.0, exit=0 if ok else 1, timeout=False,
                    start_utc=utc(), result={k: dict(observed=a, expected=b, match=c) for k, (a, b, c) in res.items()}))
        print(json.dumps(res, indent=1))
        sys.exit(0 if ok else 1)
    if not any(r["item"] == "inputs" and r["exit"] == 0 for r in runs()):
        sys.exit("input hash check not passed")
    if what == "build":
        BIN.parent.mkdir(parents=True, exist_ok=True)
        env = dict(os.environ, TMPDIR=str(BIN.parent))
        r = timed(["g++", "-O3", "-std=c++17", "-Wall", "sim/lab/b6c/e7_two_body_param.cpp", "-o", BIN], ROOT,
                  env=env)
        r.update(item="B6c", step="build", sim=False, binary_sha256=sha(BIN) if BIN.exists() else None)
        record(r)
        print(r)
    elif what == "grid":
        g = sys.argv[2]
        lr, lz, h, rl, pm = GRIDS[g]
        rs = runs()
        done = sum(r["wall_s"] for r in rs if r.get("sim"))
        m40 = [r["wall_s"] for r in rs if r["item"] == "G_r40" and r["step"] == "sweep" and r["exit"] == 0]
        proj = m40[0] * ARCHIVED[g] / ARCHIVED["G_r40"] if m40 else None
        reason = None
        if g != "G_r40" and proj is None:
            reason = "no measured G_r40 for projection"
        elif proj is not None and proj > CAP:
            reason = f"projected {proj:.1f} s > {CAP} s"
        elif proj is not None and done + proj > TOTAL_CAP:
            reason = f"sum {done:.1f} + projected {proj:.1f} s > {TOTAL_CAP} s"
        elif g == "G_h16" and utc() > H16_LATEST_START:
            reason = f"start after {H16_LATEST_START}"
        if reason:
            record(dict(item=g, step="dropped", sim=False, wall_s=0.0, exit=None, timeout=False,
                        start_utc=utc(), reason=reason))
            print("DROPPED", g, reason)
            return
        (SCR / "raw").mkdir(exist_ok=True)
        out = SCR / "raw" / f"{g}.txt"
        if out.exists():
            out.unlink()
        with open(out, "wb") as fh:
            r = timed([BIN, "sweep", g, lr, lz, h, rl, pm], SCR, stdout=fh)
        r.update(item=g, step="sweep", sim=True, archived_real_s=ARCHIVED[g],
                 projected_s=None if proj is None else round(proj, 2), sim_sum_before_s=round(done, 2),
                 out_sha256=sha(out))
        record(r)
        print(r, "sim_total", round(done + r["wall_s"], 2))
    elif what == "ft":
        wc = SCR / "wc_FT"
        if wc.exists():
            shutil.rmtree(wc)
        ign = shutil.ignore_patterns("reexec_g6gap*")
        for d in ("sim/lab/b6c", "data/lab/b6c"):
            shutil.copytree(ROOT / d, wc / d, ignore=ign)
        for f in OUTPUTS:
            (wc / "data/lab/b6c" / f).unlink()
        used = {}
        rs = runs()
        for g in GRIDS:
            (wc / "data/lab/b6c/raw" / f"{g}.txt").unlink()  # never use committed raw stdout
            reg = SCR / "raw" / f"{g}.txt"
            ok = any(x["item"] == g and x["step"] == "sweep" and x["exit"] == 0 and not x["timeout"] for x in rs)
            if ok and reg.exists():
                shutil.copy2(reg, wc / "data/lab/b6c/raw" / f"{g}.txt")
                used[g] = "regenerated"
            else:
                used[g] = "absent"
        with open(SCR / "FT_analyze_stdout.txt", "wb") as fh:
            r = timed(["python3", "-I", "sim/lab/b6c/analyze.py"], wc, stdout=fh)
        r.update(item="FT-ALL", step="analyze.py", sim=False, raw_sources=used,
                 analyze_sha256_in_copy=sha(wc / "sim/lab/b6c/analyze.py"))
        record(r)
        print(r)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
