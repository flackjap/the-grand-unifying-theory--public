#!/usr/bin/env python3
"""Pre-registered re-execution of the committed B6d stage-2c driver in a scratch working copy (task t1220-a8a32f).

Standard library only. Run from the repository root with python3 -I.
  reexec.py setup            create the scratch working copy (copies of sim/, data/lab/b6d/ with stage2c/ emptied,
                             research/track-b/B6d-two-body-solver-control/) and record the toolchain
  reexec.py seal             record the PREREG.sha256.txt hash time (must precede the first phase)
  reexec.py phase <P> [arg]  run ONE driver phase unchanged in the working copy under the pre-registered wall cap;
                             append one record to runs.json
  reexec.py stage-r1         harness step (PREREG D1): copy the raw logs of the four r1-re-executed job groups into
                             the driver's raw_r1 directory (no solve, no driver change)
  reexec.py chain            chain item: stage-2d `analyze --archive` (no solves) in the working copy, whose
                             data/lab/b6d/stage2c now holds the regenerated stage-2c outputs
  reexec.py collect          copy the regenerated text outputs into the data directory
Governing preregistration: research/track-b/B6d-two-body-solver-control/reexec-stage2c-t1220-a8a32f/PREREG.md
Nothing here edits the driver, the solver, the stage-2d code or any committed output.
"""
import csv
import datetime
import json
import math
import os
import platform
import shutil
import subprocess
import sys
import time

ROOT = os.getcwd()
SCRATCH = os.environ.get("LAB_SCRATCH", os.path.join(ROOT, "data/lab/scratch"))
BASE = os.path.join(SCRATCH, "reexec2c_t1220")
WC = os.path.join(BASE, "wc")                                # the scratch working copy
OUTREL = "data/lab/b6d/stage2c"                              # driver OUT (and COMMITTED) inside the copy, emptied
DATA = "data/lab/b6d/reexec_stage2c-t1220-a8a32f"
PREREG_SHA = "research/track-b/B6d-two-body-solver-control/reexec-stage2c-t1220-a8a32f/PREREG.sha256.txt"
RUNS = os.path.join(DATA, "runs.json")
DRIVER = "sim/lab/b6d/stage2c/run_stage2c.py"
CAP_S = 900                                                  # pre-registered hard wall cap per phase
LEFT_MIN = {"tol": "46", "ladder S100_H20": "40", "ladder S125_H25": "39", "ladder S125_H20": "38",
            "ladder S150_H25": "35", "ladder S125_H16": "11", "ladder S150_H20": "11", "ladder S150_H16": "11"}
ORDER = ["build", "manifest", "repro", "pilot", "tol", "ladder S100_H20", "ladder S125_H25", "ladder S125_H20",
         "ladder S150_H25", "ladder S125_H16", "ladder S150_H20", "ladder S150_H16", "repro-summary", "stage-r1",
         "ckrows", "analyze", "rerun-check", "analyze#2", "chain"]
OUTPUTS = ["tolerance.csv", "ladder.csv", "extrapolation.csv", "control.csv", "rescore.csv", "repro.csv",
           "pilot.csv", "ck_rows.csv", "summary.txt", "timing.csv", "rerun_check.csv", "manifest_check.csv"]
R1_GROUPS = [("G_ref", "1e-13"), ("S150_H25", "1e-11"), ("S100_H20", "1e-11"), ("S125_H25", "1e-11")]
# copies of the driver constants, used only for the information-only budget-branch evaluation of gated calls
KAPPA, BUDGET_S = 1.5, 1500.0


def utc():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def env():
    e = dict(os.environ)
    e["LAB_SCRATCH"] = os.path.join(WC, "data/lab/scratch")
    e["TMPDIR"] = os.path.join(WC, "data/lab/scratch/tmp")
    e["B6D2C_OUT"] = os.path.join(WC, OUTREL)
    e["B6D2D_OUT"] = os.path.join(BASE, "chain_out")
    for k in ("B6D2C_LEFT_MIN", "B6D2D_LEFT_MIN"):
        e.pop(k, None)
    return e


def load_runs():
    return json.load(open(RUNS)) if os.path.exists(RUNS) else []


def cmd_setup():
    if os.path.exists(WC):
        sys.exit("working copy exists already: %s (refusing to reuse)" % WC)
    os.makedirs(WC)
    ign = shutil.ignore_patterns("__pycache__")
    shutil.copytree("sim", os.path.join(WC, "sim"), ignore=ign)
    shutil.copytree("data/lab/b6d", os.path.join(WC, "data/lab/b6d"), ignore=ign)
    shutil.rmtree(os.path.join(WC, OUTREL))
    os.makedirs(os.path.join(WC, OUTREL))
    rb = "research/track-b/B6d-two-body-solver-control"
    shutil.copytree(rb, os.path.join(WC, rb), ignore=ign)
    os.makedirs(os.path.join(WC, "data/lab/scratch/tmp"))
    os.makedirs(os.path.join(BASE, "chain_out"))
    tc = ["recorded_utc: " + utc(), "os: " + platform.platform(), "machine: " + platform.machine(),
          "logical cpus: %s" % os.cpu_count(),
          "python3 (driver interpreter): " + sys.version.replace("\n", " "), "python3 path: " + sys.executable]
    r = subprocess.run(["g++", "--version"], capture_output=True, text=True, env=env())
    tc += ["g++ --version: " + l for l in r.stdout.strip().splitlines()]
    tc += ["build flags (driver): g++ -O3 -std=c++17 -Wall",
           "committed outputs produced: 2026-12-12 (r0 07:26:50Z start; r1 later that day); compiler version of the "
           "original run not recorded in the committed outputs"]
    open(os.path.join(DATA, "toolchain.txt"), "w").write("\n".join(tc) + "\n")
    print("working copy:", WC)
    print("\n".join(tc))


def cmd_seal():
    runs = load_runs()
    assert not runs, "seal must precede every phase"
    h = open(PREREG_SHA).read().split()[0]
    json.dump([{"phase": "seal", "prereg_sha256": h, "hash_recorded_utc": utc()}], open(RUNS, "w"), indent=1)
    print("sealed", h)


def budget_branch_info():
    """Information only: what the driver's budget branch (used + projection > 1500 s) would decide for the next
    gated call, computed from the working-copy timing.csv and pilot.csv with the driver's formula."""
    out = os.path.join(WC, OUTREL)
    try:
        used = sum(float(r["wall_s"]) for r in csv.DictReader(open(os.path.join(out, "timing.csv")))
                   if r["job"] == "__command__")
        t_p = float(list(csv.DictReader(open(os.path.join(out, "pilot.csv"))))[-1]["t_p_s"])
        return used, t_p
    except (OSError, KeyError, IndexError, ValueError):
        return None, None


def NN(Lr, Lz, h):
    return round(Lr / h) * (round(2 * Lz / h) + 1)


def proj(gid, t_p):
    s, h = int(gid[1:4]) / 100.0, int(gid.split("_H")[1]) / 100.0
    return KAPPA * t_p * math.ceil(7 / 4 if gid == "S150_H16" else 8 / 4) * (
        NN(64 * s, 80 * s, h) / NN(96.0, 120.0, 0.16)) ** 1.5


def cmd_phase(args):
    label = " ".join(args)
    assert label in ORDER and label not in ("stage-r1", "chain"), label
    runs = load_runs()
    assert runs and runs[0]["phase"] == "seal", "preregistration not sealed"
    done = [r["phase"] for r in runs[1:]]
    assert label not in done, "phase already run: %s" % label
    assert done == ORDER[:len(done)] and ORDER[len(done)] == label, "out of pre-registered order"
    e = env()
    info = {}
    if label in LEFT_MIN:
        e["B6D2C_LEFT_MIN"] = LEFT_MIN[label]
        if label.startswith("ladder"):
            used, t_p = budget_branch_info()
            if used is not None:
                g = args[1]
                info = {"info_used_s": round(used, 1), "info_projection_s": round(proj(g, t_p), 1),
                        "info_budget_branch_would_skip": used + proj(g, t_p) > BUDGET_S}
    drv_args = ["analyze"] if label == "analyze#2" else args
    cmd = [sys.executable, "-I", DRIVER] + drv_args
    logp = os.path.join(BASE, "phase_%02d.log" % len(done))
    st, t0 = utc(), time.monotonic()
    timed_out = False
    with open(logp, "w") as fh:
        p = subprocess.Popen(cmd, cwd=WC, env=e, stdout=fh, stderr=subprocess.STDOUT)
        try:
            ex = p.wait(timeout=CAP_S)
        except subprocess.TimeoutExpired:
            p.kill(); p.wait(); ex = "killed-at-cap"; timed_out = True
    wall = time.monotonic() - t0
    out = open(logp).read()
    rec = {"phase": label, "cmd": "python3 -I %s %s" % (DRIVER, " ".join(drv_args)),
           "left_min": e.get("B6D2C_LEFT_MIN", ""), "start_utc": st, "end_utc": utc(), "wall_s": round(wall, 1),
           "exit": ex, "killed_at_cap": timed_out, "cap_s": CAP_S,
           "stdout_tail": [l for l in out.strip().splitlines() if "xcrun" not in l][-6:]}
    rec.update(info)
    runs.append(rec)
    json.dump(runs, open(RUNS, "w"), indent=1)
    print(json.dumps(rec, indent=1))


def _simple_step(label, fn):
    runs = load_runs()
    done = [r["phase"] for r in runs[1:]]
    assert done == ORDER[:len(done)] and ORDER[len(done)] == label, "out of pre-registered order"
    st, t0 = utc(), time.monotonic()
    ex, tail = fn()
    rec = {"phase": label, "cmd": "reexec.py " + label, "left_min": "", "start_utc": st, "end_utc": utc(),
           "wall_s": round(time.monotonic() - t0, 1), "exit": ex, "killed_at_cap": False, "cap_s": CAP_S,
           "stdout_tail": tail[-8:]}
    runs.append(rec)
    json.dump(runs, open(RUNS, "w"), indent=1)
    print(json.dumps(rec, indent=1))


def cmd_stage_r1():
    def fn():
        raw = os.path.join(WC, "data/lab/scratch/b6d2c/raw")
        r1 = os.path.join(WC, "data/lab/scratch/b6d2c/raw_r1")
        if os.path.exists(r1):
            return 1, ["raw_r1 exists already"]
        os.makedirs(r1)
        n = 0
        for f in sorted(os.listdir(raw)):
            gid, _, _, tol = f[:-4].split("__")
            if (gid, tol[3:]) in R1_GROUPS:
                shutil.copyfile(os.path.join(raw, f), os.path.join(r1, f)); n += 1
        return (0 if n == 32 else 1), ["copied %d raw logs into raw_r1 (expected 32)" % n]
    _simple_step("stage-r1", fn)


def cmd_chain():
    def fn():
        e = env()
        logp = os.path.join(BASE, "chain.log")
        with open(logp, "w") as fh:
            p = subprocess.Popen([sys.executable, "-I", "sim/lab/b6d/stage2d/run_stage2d.py", "analyze", "--archive"],
                                 cwd=WC, env=e, stdout=fh, stderr=subprocess.STDOUT)
            try:
                ex = p.wait(timeout=CAP_S)
            except subprocess.TimeoutExpired:
                p.kill(); p.wait(); ex = "killed-at-cap"
        return ex, [l for l in open(logp).read().strip().splitlines() if "xcrun" not in l]
    _simple_step("chain", fn)


def cmd_collect():
    for f in OUTPUTS:
        p = os.path.join(WC, OUTREL, f)
        if os.path.exists(p):
            shutil.copyfile(p, os.path.join(DATA, f))
        else:
            print("MISSING regenerated output:", f)
    extra = sorted(set(os.listdir(os.path.join(WC, OUTREL))) - set(OUTPUTS))
    print("other files in the regenerated output directory:", extra)
    s = os.path.join(BASE, "chain_out", "summary.txt")
    if os.path.exists(s):
        shutil.copyfile(s, os.path.join(DATA, "chain_stage2d_summary.txt"))
    else:
        print("MISSING chain summary")


if __name__ == "__main__":
    a = sys.argv[1:]
    {"setup": cmd_setup, "seal": cmd_seal, "phase": lambda: cmd_phase(a[1:]), "stage-r1": cmd_stage_r1,
     "chain": cmd_chain, "collect": cmd_collect}[a[0]]()
