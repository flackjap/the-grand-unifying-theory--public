#!/usr/bin/env python3
"""Pre-registered re-execution of the committed B6d stage-2d driver in a scratch working copy (task t1219-df340f).

Standard library only. Run from the repository root with python3 -I.
  reexec.py setup            create the scratch working copy (copies of sim/, data/lab/b6d/ without stage2d outputs,
                             research/track-b/B6d-two-body-solver-control/) and record the toolchain
  reexec.py phase <P> [arg]  run ONE driver phase unchanged in the working copy under the pre-registered wall cap;
                             append one record to runs.json
  reexec.py collect          copy the regenerated text outputs into the data directory
Governing preregistration: research/track-b/B6d-two-body-solver-control/reexec-stage2d-t1219-df340f/PREREG.md
Nothing here edits the driver, the solver, the stage-2c code or any committed output.
"""
import datetime
import json
import os
import platform
import shutil
import subprocess
import sys
import time

ROOT = os.getcwd()
SCRATCH = os.environ.get("LAB_SCRATCH", os.path.join(ROOT, "data/lab/scratch"))
WC = os.path.join(SCRATCH, "reexec2d_t1219", "wc")          # the scratch working copy
OUTREL = "data/lab/b6d/stage2d"                              # driver default B6D2D_OUT, emptied in the copy
DATA = "data/lab/b6d/reexec_stage2d-t1219-df340f"
RUNS = os.path.join(DATA, "runs.json")
DRIVER = "sim/lab/b6d/stage2d/run_stage2d.py"
CAP_S = 900                                                  # pre-registered hard wall cap per phase
LEFT_MIN = {"gate": "52", "pilot": "52", "ladder S125_H16": "51", "ladder S150_H20": "48", "ladder S150_H16": "44"}
ORDER = ["build", "derive", "gate", "pilot", "ladder S125_H16", "ladder S150_H20", "ladder S150_H16", "ckrows",
         "analyze"]
OUTPUTS = ["ck_rows.csv", "gate.csv", "ladder.csv", "extrapolation.csv", "control.csv", "derivation.csv",
           "pilot.csv", "summary.txt", "timing.csv"]


def utc():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def env():
    e = dict(os.environ)
    e["LAB_SCRATCH"] = os.path.join(WC, "data/lab/scratch")
    e["TMPDIR"] = os.path.join(WC, "data/lab/scratch/tmp")
    e["B6D2D_OUT"] = os.path.join(WC, OUTREL)
    e.pop("B6D2D_LEFT_MIN", None)
    e.pop("B6D2C_OUT", None)
    return e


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
    tc = ["recorded_utc: " + utc(), "os: " + platform.platform(), "machine: " + platform.machine(),
          "python3 (driver interpreter): " + sys.version.replace("\n", " "),
          "python3 path: " + sys.executable]
    r = subprocess.run(["g++", "--version"], capture_output=True, text=True, env=env())
    tc += ["g++ --version: " + l for l in r.stdout.strip().splitlines()]
    tc += ["committed outputs produced: 2026-12-12, Python 3.14.8, g++ -O3 -std=c++17 -Wall (compiler version of the "
           "original run not recorded in the committed outputs)"]
    open(os.path.join(DATA, "toolchain.txt"), "w").write("\n".join(tc) + "\n")
    print("working copy:", WC)
    print("\n".join(tc))


def cmd_phase(args):
    label = " ".join(args)
    assert label in ORDER, label
    runs = json.load(open(RUNS)) if os.path.exists(RUNS) else []
    done = [r["phase"] for r in runs]
    assert label not in done, "phase already run: %s" % label
    assert done == ORDER[:len(done)] and ORDER[len(done)] == label, "out of pre-registered order"
    e = env()
    if label in LEFT_MIN:
        e["B6D2D_LEFT_MIN"] = LEFT_MIN[label]
    cmd = [sys.executable, "-I", DRIVER] + args
    st, t0 = utc(), time.monotonic()
    timed_out = False
    with open(os.path.join(e["LAB_SCRATCH"], "phase_%02d.log" % len(done)), "w") as fh:
        p = subprocess.Popen(cmd, cwd=WC, env=e, stdout=fh, stderr=subprocess.STDOUT)
        try:
            ex = p.wait(timeout=CAP_S)
        except subprocess.TimeoutExpired:
            p.kill(); p.wait(); ex = "killed-at-cap"; timed_out = True
    wall = time.monotonic() - t0
    out = open(os.path.join(e["LAB_SCRATCH"], "phase_%02d.log" % len(done))).read()
    rec = {"phase": label, "cmd": "python3 -I %s %s" % (DRIVER, label), "left_min": e.get("B6D2D_LEFT_MIN", ""),
           "start_utc": st, "end_utc": utc(), "wall_s": round(wall, 1), "exit": ex, "killed_at_cap": timed_out,
           "cap_s": CAP_S, "stdout_tail": out.strip().splitlines()[-6:]}
    runs.append(rec)
    json.dump(runs, open(RUNS, "w"), indent=1)
    print(json.dumps(rec, indent=1))


def cmd_collect():
    for f in OUTPUTS:
        p = os.path.join(WC, OUTREL, f)
        if os.path.exists(p):
            shutil.copyfile(p, os.path.join(DATA, f))
        else:
            print("MISSING regenerated output:", f)
    extra = sorted(set(os.listdir(os.path.join(WC, OUTREL))) - set(OUTPUTS))
    print("other files in the regenerated output directory:", extra)


if __name__ == "__main__":
    a = sys.argv[1:]
    {"setup": lambda: cmd_setup(), "phase": lambda: cmd_phase(a[1:]), "collect": lambda: cmd_collect()}[a[0]]()
