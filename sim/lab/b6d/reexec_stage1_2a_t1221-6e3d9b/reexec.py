#!/usr/bin/env python3
"""Pre-registered same-host re-execution of B6d stage 1 and stage 2a in scratch working copies (task t1221-6e3d9b).

Standard library only. Run from the repository root with python3 -I.
  reexec.py setup                  create scratch working copies wc1 (stage 1) and wc2 (stage 2a), record toolchain
  reexec.py phase s1|s2 <args...>  run ONE unchanged driver phase in its working copy (pre-registered order, 600 s cap)
  reexec.py collect                copy regenerated text outputs into the data directory (regen/stage1, regen/stage2)
Governing preregistration: research/track-b/B6d-two-body-solver-control/reexec-stage1-2a-t1221-6e3d9b/PREREG.md.
Its SHA-256 is checked against PREREG.sha256.txt before every phase. Nothing here edits a driver, the solver or any
committed output; the drivers are copied byte-for-byte (hash-checked) into the working copies.
"""
import datetime
import hashlib
import json
import os
import platform
import shutil
import subprocess
import sys
import time

ROOT = os.getcwd()
SCRATCH = os.environ.get("LAB_SCRATCH", os.path.join(ROOT, "data/lab/scratch"))
BASE = os.path.join(SCRATCH, "reexec12a_t1221")
WC = {"s1": os.path.join(BASE, "wc1"), "s2": os.path.join(BASE, "wc2")}
RES = "research/track-b/B6d-two-body-solver-control/reexec-stage1-2a-t1221-6e3d9b"
DATA = "data/lab/b6d/reexec_stage1_2a-t1221-6e3d9b"
RUNS = os.path.join(DATA, "runs.json")
DRIVER = {"s1": "sim/lab/b6d/run_b6d.py", "s2": "sim/lab/b6d/stage2/run_stage2.py"}
SOLVER = "sim/lab/b6d/e7_two_body_b6d.cpp"
CAP_S = 600
INVOCATION_END_UTC = datetime.datetime(2026, 12, 21, 9, 26, 26, tzinfo=datetime.timezone.utc)  # start + 60 min
ORDER = {
    "s1": ["build", "reguard", "pilot", "ladder --nref 1000000 --r0 30,36", "collect", "analyze"],
    "s2": ["build", "gate", "collect", "pilot", "ladder h32", "ladder h16_24", "ladder h16_30", "ladder h16_36",
           "ladder r80", "ladder ref_24", "ladder r52", "ladder z60", "collect#2", "analyze", "diag"],
}
SECONDARY = ("ladder r52", "ladder z60")
OUT = {"s1": ["reguard.csv", "ladder.csv", "verdict.csv", "timing.csv"],
       "s2": ["gate.csv", "pilot.csv", "ladder.csv", "verdict.csv", "horder.csv", "diagnostics.csv", "summary.txt",
              "timing.csv"]}
OUTDIR = {"s1": "data/lab/b6d", "s2": "out/stage2"}


def utc():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def check_prereg():
    want = open(os.path.join(RES, "PREREG.sha256.txt")).read().split()[0]
    got = sha(os.path.join(RES, "PREREG.md"))
    if got != want:
        sys.exit("PREREG.md hash %s != sealed %s: refusing to run" % (got, want))
    return got


def env(fam):
    e = dict(os.environ)
    e["LAB_SCRATCH"] = os.path.join(WC[fam], "data/lab/scratch")
    e["TMPDIR"] = os.path.join(WC[fam], "data/lab/scratch/tmp")
    for k in ("B6D2_OUT", "B6D2_BIN", "B6D2_INVOCATION_LEFT_MIN"):
        e.pop(k, None)
    if fam == "s2":
        e["B6D2_OUT"] = os.path.join(WC["s2"], OUTDIR["s2"])
    return e


def cmd_setup():
    check_prereg()
    if os.path.exists(BASE):
        sys.exit("working copies exist already: %s (refusing to reuse)" % BASE)
    for fam, files in (("s1", [SOLVER, DRIVER["s1"]]), ("s2", [SOLVER, DRIVER["s2"]])):
        w = WC[fam]
        for f in files:
            os.makedirs(os.path.dirname(os.path.join(w, f)), exist_ok=True)
            shutil.copyfile(f, os.path.join(w, f))
            assert sha(f) == sha(os.path.join(w, f))
        shutil.copytree("data/lab/b6c", os.path.join(w, "data/lab/b6c"))
        os.makedirs(os.path.join(w, "data/lab/b6d"), exist_ok=True)
        os.makedirs(os.path.join(w, "data/lab/scratch/tmp"))
    # stage 2a reads the COMMITTED stage-1 ladder (PREREG sec. 3)
    shutil.copyfile("data/lab/b6d/ladder.csv", os.path.join(WC["s2"], "data/lab/b6d/ladder.csv"))
    os.makedirs(os.path.join(WC["s2"], OUTDIR["s2"]))
    os.makedirs(DATA, exist_ok=True)
    tc = ["recorded_utc: " + utc(), "os: " + platform.platform(), "machine: " + platform.machine(),
          "python3 (driver interpreter): " + sys.version.replace("\n", " ")]
    r = subprocess.run(["g++", "--version"], capture_output=True, text=True, env=env("s1"))
    tc += ["g++ --version: " + l for l in r.stdout.strip().splitlines()]
    tc += ["sha256 %s %s" % (sha(f), f) for f in (SOLVER, DRIVER["s1"], DRIVER["s2"], "data/lab/b6d/ladder.csv")]
    tc += ["committed outputs produced: stage 1 2026-12-08, stage 2a 2026-12-10 (dates from committed timing.csv); "
           "the compiler version of the original runs is not recorded in the committed outputs"]
    open(os.path.join(DATA, "toolchain.txt"), "w").write("\n".join(tc) + "\n")
    print("\n".join(tc))


def cmd_phase(fam, args):
    h = check_prereg()
    label = " ".join(args)
    runs = json.load(open(RUNS)) if os.path.exists(RUNS) else []
    done = [r["phase"] for r in runs if r["family"] == fam]
    if label == "collect" and "collect" in done:
        label = "collect#2"
    assert label in ORDER[fam], label
    assert label not in done, "phase already run: %s" % label
    assert done == ORDER[fam][:len(done)] and ORDER[fam][len(done)] == label, "out of pre-registered order"
    e = env(fam)
    if fam == "s2" and label in SECONDARY:
        left = int((INVOCATION_END_UTC - datetime.datetime.now(datetime.timezone.utc)).total_seconds() // 60)
        e["B6D2_INVOCATION_LEFT_MIN"] = str(left)
    argv = label.split("#")[0].split()
    cmd = [sys.executable, "-I", DRIVER[fam]] + argv
    st, t0 = utc(), time.monotonic()
    timed_out = False
    logp = os.path.join(e["LAB_SCRATCH"], "phase_%s_%02d.log" % (fam, len(done)))
    with open(logp, "w") as fh:
        p = subprocess.Popen(cmd, cwd=WC[fam], env=e, stdout=fh, stderr=subprocess.STDOUT)
        try:
            ex = p.wait(timeout=CAP_S)
        except subprocess.TimeoutExpired:
            p.kill(); p.wait(); ex = "killed-at-cap"; timed_out = True
    wall = time.monotonic() - t0
    out = open(logp).read()
    rec = {"family": fam, "phase": label, "cmd": "python3 -I %s %s" % (DRIVER[fam], " ".join(argv)),
           "invocation_left_min": e.get("B6D2_INVOCATION_LEFT_MIN", ""), "start_utc": st, "end_utc": utc(),
           "wall_s": round(wall, 1), "exit": ex, "killed_at_cap": timed_out, "cap_s": CAP_S, "prereg_sha256": h,
           "log_sha256": sha(logp), "stdout_tail": out.strip().splitlines()[-4:]}
    runs.append(rec)
    json.dump(runs, open(RUNS, "w"), indent=1)
    print(json.dumps(rec, indent=1))


def cmd_collect():
    for fam, sub in (("s1", "stage1"), ("s2", "stage2")):
        dst = os.path.join(DATA, "regen", sub)
        os.makedirs(dst, exist_ok=True)
        for f in OUT[fam]:
            p = os.path.join(WC[fam], OUTDIR[fam], f)
            if os.path.exists(p):
                shutil.copyfile(p, os.path.join(dst, f))
            else:
                print("MISSING regenerated output:", fam, f)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "setup":
        cmd_setup()
    elif a[0] == "phase":
        cmd_phase(a[1], a[2:])
    elif a[0] == "collect":
        cmd_collect()
    else:
        sys.exit(__doc__)
