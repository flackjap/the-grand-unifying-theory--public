#!/usr/bin/env python3
"""B6d stage 2a: converged sigma-solves on the B6C-12 grid set (G_ref, G_h32, G_h16, G_r80), R0 in {24,30,36}.

Standard library only. Run from the repository root with `python3 -I`.
Rules, thresholds, formulas: research/track-b/B6d-two-body-solver-control/PREREG_STAGE2.md (frozen).
The solver is the UNCHANGED stage-1 source sim/lab/b6d/e7_two_body_b6d.cpp ('one' mode).

Phases (each one bounded foreground command)
  build                      compile the stage-1 source into $LAB_SCRATCH/b6d2/bin
  gate                       G1 (G_ref R0=30 converged rows vs data/lab/b6d/ladder.csv) + G2 (G_h16 R=30 cap 5000 vs B6c raw)
  pilot                      G_h16 single0, ladder arguments, timed; projection + GO rule (PREREG sec. 4)
  ladder CMD                 CMD in {h32, h16_24, h16_30, h16_36, r80, ref_24, r52, z60}; hard wall cap 520 s
  collect                    raw logs -> data/lab/b6d/stage2/{gate,ladder,timing}.csv
  analyze                    -> verdict.csv, horder.csv, summary.txt (stdout = summary)
  diag                       -> diagnostics.csv (per-grid residual/contraction diagnostics; no verdict use)

Revision r1 (review findings R1, R5): the analyzer enforces the PREREG sec. 3/7 eligibility rules before scoring
(UNCERTIFIED on gate failure, NOT-RUN / NOT-DETERMINED propagation to cells and aggregates, qualified no-flip on a
non-discriminating control). Pilot GO requires a successful pilot: exit 0, DONE marker, not killed, final checkpoint
converged. Every ladder command is checked against the remaining compute budget, and its hard deadline is
min(520 s, remaining budget). Skips and failures are recorded in timing.jsonl.

Revision r2 (review findings R1, R2 of revision 2):
  * gate receipt: `gate` exits non-zero unless all five gate processes exit 0 unkilled; `collect` fails a comparison
    row whose process failed, was killed or printed no DONE marker, and passes the gate only if exactly the nine
    expected comparisons are present and identical. `analyze` re-validates the receipt (gate.csv detail rows,
    summary row, and the gate process records in timing.csv) BEFORE any scoring; on failure it writes UNCERTIFIED
    and computes nothing.
  * budget: deadlines use time.monotonic(); every solver phase (gate, pilot, ladder) gets the deadline
    min(520 s, remaining compute - KILL_RESERVE_S), so that kill and cleanup fit inside the 1800 s cap; a phase whose
    deadline would be <= 0 is skipped. The poll sleep never extends past the deadline.
  * job status: `analyze` reads the per-job process records in timing.csv. A solve whose process was killed before
    its final checkpoint is NOT-DETERMINED (operational: timed out); a killed solve whose final checkpoint was
    printed is scored (PREREG sec. 5 exception); a non-zero exit, a missing DONE marker or a missing process record
    makes it NOT-DETERMINED (operational: job failed).
  * secondary commands additionally require B6D2_INVOCATION_LEFT_MIN >= 15 (operator-supplied minutes left in the
    agent invocation, PREREG sec. 5); without it they are skipped.

Revision r3 (review findings R2-01..R2-03 of revision 3):
  * gate attempt binding (R2-01): every `gate` invocation first creates a fresh attempt id, deletes all earlier
    gate raw logs and the earlier gate.csv, and records the attempt (status started / skipped-budget / ran-ok /
    ran-failed) in $LAB_SCRATCH/b6d2/gate_attempt.json and timing.jsonl. Each gate raw log begins with an
    `ATTEMPT,<id>` line and each gate process record carries the id. `collect` certifies only the current attempt,
    and only if its status is ran-ok, every raw log carries its id and every process record of that id is clean.
    gate.csv carries the id. `analyze` requires the receipt's id to equal the latest gate attempt in timing.csv and
    uses only the process records of that id. A receipt without ids is accepted only if it is byte-identical to
    the pinned r0 receipt (LEGACY_GATE_SHA256) and timing.csv records no id-carrying gate attempt.
  * pilot (R2-02): only a successful pilot (pilot_ok=1) yields GO or PARTIAL-GO. A failed or skipped pilot yields
    the non-authorizing decision NO-GO (pilot failed) and exit 4. `ladder` launches nothing unless pilot.csv
    has pilot_ok=1 and decision GO or PARTIAL-GO. `pilot` deletes the earlier pilot.csv before it starts.
  * (a2) (R2-03): the spread is max|F|/min|F| - 1 over the magnitudes (PREREG sec. 6), with min|F| = 0 scored as
    an infinite spread (fail). (a1) stays the separate attraction test.
Optional environment overrides, used only by the failure-path controls and by scratch re-runs:
  B6D2_OUT  directory of the CSVs that are read and written (default data/lab/b6d/stage2)
  B6D2_BIN  solver executable (default $LAB_SCRATCH/b6d2/bin/e7_two_body_b6d)
  B6D2_INVOCATION_LEFT_MIN  minutes left in the agent invocation (required for secondary commands)
"""
import csv
import datetime
import hashlib
import json
import math
import os
import subprocess
import sys
import time

ROOT = os.getcwd()
SCR = os.path.join(os.environ.get("LAB_SCRATCH", os.path.join(ROOT, "data/lab/scratch")), "b6d2")
RAW = os.path.join(SCR, "raw")
BIN = os.environ.get("B6D2_BIN", os.path.join(SCR, "bin", "e7_two_body_b6d"))
SRC = "sim/lab/b6d/e7_two_body_b6d.cpp"
OUT = os.environ.get("B6D2_OUT", "data/lab/b6d/stage2")
S1_LADDER = "data/lab/b6d/ladder.csv"
B6C_RAW = "data/lab/b6c/raw/%s.txt"
TOL = 1e-11
NREF = 1_000_000
CKPTS = [5000, NREF]
WORKERS = 4
HARD_CAP_S = 520.0
# PREREG sec. 4/5
S_SAFE, KAPPA, GO_BUDGET, COMPUTE_CAP, SECONDARY_RESERVE = 1.5, 1.5, 1500.0, 1800.0, 600.0
KILL_RESERVE_S = 2.0   # r2: compute time reserved for kill + wait + bookkeeping after a deadline
POLL_S = 0.05          # r2: poll interval; never sleeps past the deadline
INVOCATION_MIN_LEFT = 15.0  # PREREG sec. 5 operational condition for secondary grids (minutes)
GRIDS = {  # id: (Lrho, Lz, h, Nr, Nz, role)
    "G_ref": (64.0, 80.0, 0.25, 256, 641, "binding"),
    "G_h32": (64.0, 80.0, 0.32, 200, 501, "binding"),
    "G_h16": (64.0, 80.0, 0.16, 400, 1001, "binding"),
    "G_r80": (80.0, 80.0, 0.25, 320, 641, "binding"),
    "G_r52": (52.0, 80.0, 0.25, 208, 641, "secondary"),
    "G_z60": (64.0, 60.0, 0.25, 256, 481, "secondary"),
}
BINDING = ["G_ref", "G_h32", "G_h16", "G_r80"]
R0S = [24, 30, 36]
N_H16 = 400 * 1001


def full_set():
    return [("single0", 0.0)] + [("two", float(R)) for R0 in R0S for R in (R0 - 1, R0, R0 + 1)]


COMMANDS = {
    "h32": ("G_h32", full_set()),
    "h16_24": ("G_h16", [("two", 23.0), ("two", 24.0), ("two", 25.0)]),
    "h16_30": ("G_h16", [("two", 29.0), ("two", 30.0), ("two", 31.0)]),
    "h16_36": ("G_h16", [("two", 35.0), ("two", 36.0), ("two", 37.0)]),
    "r80": ("G_r80", full_set()),
    "ref_24": ("G_ref", [("two", 23.0), ("two", 24.0), ("two", 25.0)]),
    "r52": ("G_r52", full_set()),
    "z60": ("G_z60", full_set()),
}
BINDING_ORDER = ["h32", "h16_24", "h16_30", "h16_36", "r80", "ref_24"]
NOGO = "NO-GO (pilot failed)"

CK_FIELDS = ["cap", "kind", "id", "Lrho", "Lz_req", "h", "Nr", "Nz", "Lz_eff", "Lr", "z_mid", "R", "zA", "zB",
             "E_tot", "Q_tot", "Omega_tot", "F_ext", "C_tot", "F_raw", "F_tail", "E_psi_kin", "E_psi_grad",
             "E_int_pot", "E_sig_exact", "sbgA", "sbgB", "w_ref", "solver_iters", "solver_res", "solver_conv",
             "wall_s", "n", "max_update", "converged", "rho1", "rho2", "M", "res_max", "res_l2", "res_jac_max",
             "sigma_err_est", "w_sor"]
N_B6C_PAYLOAD = 31  # 'kind'..'wall_s'


def utc():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def log_timing(rec):
    os.makedirs(SCR, exist_ok=True)
    with open(os.path.join(SCR, "timing.jsonl"), "a") as f:
        f.write(json.dumps(rec) + "\n")


def compute_used():
    p = os.path.join(SCR, "timing.jsonl")
    if not os.path.exists(p):
        return 0.0
    return sum(r["wall_s"] for r in map(json.loads, open(p)) if r["job"].startswith("ALL(command)"))


def read_timing_jsonl():
    p = os.path.join(SCR, "timing.jsonl")
    return [json.loads(l) for l in open(p)] if os.path.exists(p) else []


def last_job_records_all(trs):
    """{phase: {job: last record}} for per-job records (not ALL(command)/SKIP). The raw log of a job is overwritten
    by a re-run, so the last record is the one that belongs to the log."""
    d = {}
    for r in trs:
        if r.get("job", "").startswith(("ALL(", "SKIP(", "ATTEMPT(")) or r.get("phase") in ("TOTAL", "CHECK", "build"):
            continue
        d.setdefault(r["phase"], {})[r["job"]] = r
    return d


def last_job_records(trs, phase):
    return last_job_records_all(trs).get(phase, {})


GATE_JOBS = ["G1_single0_0", "G1_two_29", "G1_two_30", "G1_two_31", "G2_two_30"]
GATE_KEYS = [("G1", k, R, c) for k, R in (("single0", "0.0"), ("two", "29.0"), ("two", "30.0"), ("two", "31.0"))
             for c in ("5000", "1000000")] + [("G2", "two", "30.0", "5000")]
GATE_NFIELDS = {"G1": "43", "G2": "30"}
ATT_FILE = os.path.join(SCR, "gate_attempt.json")
# r3 (R2-01): the r0 receipt was written before attempt ids existed; it is accepted only byte-identical.
LEGACY_GATE_SHA256 = "cb04f52caf1f5474731c3f2dd91414e148cd655ef6fa38c7b18db085f3a029b0"


def write_attempt(att, status):
    os.makedirs(SCR, exist_ok=True)
    with open(ATT_FILE, "w") as f:
        json.dump(dict(attempt=att, status=status, utc=utc()), f)


def read_attempt():
    if not os.path.exists(ATT_FILE):
        return None
    try:
        return json.load(open(ATT_FILE))
    except ValueError:
        return None


def raw_attempt(path):
    """r3 (R2-01): attempt id written by the driver as the first line of a gate raw log, or None."""
    if not os.path.exists(path):
        return None
    with open(path) as f:
        first = f.readline().rstrip("\n")
    return first.split(",", 1)[1] if first.startswith("ATTEMPT,") else None


def gate_receipt(out_dir):
    """r2 (R1): validate the gate receipt before any scoring. Returns (ok, [reasons]). Reasons avoid verdict words.
    r3 (R2-01): the receipt, the process records and the latest gate attempt must carry one and the same id."""
    why = []
    gp, tp = os.path.join(out_dir, "gate.csv"), os.path.join(out_dir, "timing.csv")
    if not os.path.exists(gp):
        return False, ["gate.csv missing"]
    rows = list(csv.DictReader(open(gp)))
    hdr = csv.DictReader(open(gp)).fieldnames or []
    trows = list(csv.DictReader(open(tp))) if os.path.exists(tp) else []
    t_atts = [r.get("attempt", "") for r in trows if r.get("phase") == "gate" and r.get("job") == "ATTEMPT(gate)"]
    A = None
    if "attempt" in hdr:
        ids = {r.get("attempt", "") for r in rows}
        if len(ids) != 1 or "" in ids:
            why.append("receipt rows carry %d distinct attempt ids %s (expected exactly one)" % (len(ids), sorted(ids)))
        else:
            A = next(iter(ids))
            if not t_atts:
                why.append("timing.csv records no gate attempt")
            elif t_atts[-1] != A:
                why.append("receipt attempt %s is not the latest gate attempt %s" % (A, t_atts[-1]))
    else:
        h = hashlib.sha256(open(gp, "rb").read()).hexdigest()
        if h != LEGACY_GATE_SHA256:
            why.append("receipt without attempt id is not the pinned r0 receipt (sha256 %s)" % h[:16])
        if t_atts:
            why.append("receipt without attempt id but timing.csv records %d later gate attempt(s)" % len(t_atts))
    det = [r for r in rows if r.get("check") != "GATE"]
    summ = [r for r in rows if r.get("check") == "GATE"]
    keys = [(r["check"], r["kind"], r["R"], r["cap"]) for r in det]
    if sorted(keys) != sorted(GATE_KEYS):
        why.append("comparison set differs from the 9 expected (missing %s, unexpected %s)" % (
            sorted(set(GATE_KEYS) - set(keys)), sorted(k for k in keys if k not in GATE_KEYS or keys.count(k) > 1)))
    for r in det:
        if not (r["identical"] == "1" and r["mismatch"] == "" and r["n_fields"] == GATE_NFIELDS.get(r["check"])):
            why.append("comparison %s %s R=%s cap=%s: identical=%s n_fields=%s mismatch=%s" % (
                r["check"], r["kind"], r["R"], r["cap"], r["identical"], r["n_fields"], r["mismatch"] or "-"))
    if len(summ) != 1:
        why.append("%d summary rows (expected 1)" % len(summ))
    else:
        s_ok = summ[0]["identical"] == "1" and summ[0]["mismatch"] == "PASS"
        if not s_ok:
            why.append("summary row reports a failed gate")
        elif why:
            why.append("summary row inconsistent with its comparison rows")
    if not os.path.exists(tp):
        why.append("timing.csv missing: gate process records unavailable")
    else:
        recs = {}
        for r in trows:
            # r3: with an attempt id only that attempt's records count; a legacy receipt has none
            if r.get("phase") == "gate" and r.get("job") in GATE_JOBS and (A is None or r.get("attempt") == A):
                recs[r["job"]] = r  # last record wins
        for j in GATE_JOBS:
            r = recs.get(j)
            if r is None:
                why.append("gate process %s: no record" % j)
            elif r.get("exit") != "0" or r.get("killed") != "False":
                why.append("gate process %s: exit=%s killed=%s" % (j, r.get("exit"), r.get("killed")))
    return not why, why


def job_status_map(out_dir):
    """r2 (R2): {(phase, job): (exit, killed)} from timing.csv (last record per job); None if timing.csv missing."""
    tp = os.path.join(out_dir, "timing.csv")
    if not os.path.exists(tp):
        return None
    m = {}
    for r in csv.DictReader(open(tp)):
        if r.get("job", "").startswith(("ALL(", "SKIP(")) or r.get("phase") in ("TOTAL", "CHECK", "build", "gate"):
            continue
        m[(r["phase"], r["job"])] = (r.get("exit"), r.get("killed") == "True")
    return m


def args(gid, kind, R, maxit, ck):
    Lrho, Lz, h = GRIDS[gid][:3]
    return [BIN, "one", gid, "%g" % Lrho, "%g" % Lz, "%g" % h, kind, "%g" % R, str(maxit), "%g" % TOL,
            ",".join(str(c) for c in ck)]


def run_jobs(phase, jobs, hard_cap=HARD_CAP_S, attempt=None):
    """Run jobs (<= WORKERS concurrent) as one foreground command; kill everything still running at `hard_cap`
    seconds of monotonic wall time. Callers pass hard_cap = min(520, remaining compute - KILL_RESERVE_S).
    r3: with `attempt`, every raw log starts with 'ATTEMPT,<id>' and every process record carries the id."""
    xa = {} if attempt is None else dict(attempt=attempt)
    os.makedirs(RAW, exist_ok=True)
    t0 = time.monotonic()
    st0 = utc()
    queue, running, recs, killed = list(jobs), {}, [], False

    def finish(tag, was_killed):
        p, out, ts, st = running.pop(tag)
        if was_killed:
            p.kill()
        p.wait()
        out.close()
        recs.append(dict(phase=phase, job=tag, start_utc=st, wall_s=round(time.monotonic() - ts, 3),
                         exit=p.returncode, killed=was_killed, **xa))

    while queue or running:
        if time.monotonic() - t0 >= hard_cap:
            killed = True
            for tag in list(running):
                finish(tag, True)
            for tag, _ in queue:
                recs.append(dict(phase=phase, job=tag, start_utc="NA", wall_s=0.0, exit=None, killed=True,
                                 note="not launched before deadline", **xa))
            queue = []
            break
        while queue and len(running) < WORKERS:
            tag, argv = queue.pop(0)
            out = open(os.path.join(RAW, "%s__%s.txt" % (phase, tag)), "w")
            if attempt is not None:
                out.write("ATTEMPT,%s\n" % attempt)
                out.flush()
            try:
                running[tag] = (subprocess.Popen(argv, stdout=out, stderr=subprocess.STDOUT), out, time.monotonic(),
                                utc())
            except OSError as e:
                out.close()
                recs.append(dict(phase=phase, job=tag, start_utc=utc(), wall_s=0.0, exit=127, killed=False,
                                 note="launch failed: %s" % e, **xa))
        for tag in list(running):
            if running[tag][0].poll() is not None:
                finish(tag, False)
        if running or queue:
            time.sleep(max(0.0, min(POLL_S, hard_cap - (time.monotonic() - t0))))
    wall = time.monotonic() - t0
    ok = (not killed) and bool(recs) and all(r["exit"] == 0 and not r["killed"] for r in recs)
    for r in recs:
        log_timing(r)
    log_timing(dict(phase=phase, job="ALL(command)", start_utc=st0, wall_s=round(wall, 3),
                    exit=0 if ok else 1, killed=killed, note="deadline %.3f s" % hard_cap, **xa))
    print("%s: wall %.3f s (deadline %.3f s) killed=%s exits=%s | compute used so far %.3f s" % (
        phase, wall, hard_cap, killed, [(r["job"], r["exit"]) for r in recs], compute_used()))
    return recs, wall, killed


def budget_deadline(phase):
    """r2 (R2): deadline for any solver phase = min(520 s, remaining compute - KILL_RESERVE_S); None = skip."""
    used = compute_used()
    dl = min(HARD_CAP_S, COMPUTE_CAP - used - KILL_RESERVE_S)
    if dl <= 0:
        print("SKIP %s: compute used %.3f s leaves no deadline > 0 (cap %.0f s, reserve %.1f s)" % (
            phase, used, COMPUTE_CAP, KILL_RESERVE_S))
        log_timing(dict(phase=phase, job="SKIP(command)", start_utc=utc(), wall_s=0.0, exit="SKIP", killed=False,
                        note="budget: used %.3f s" % used))
        return None
    return dl


def parse_raw(path):
    S1, rows, done, maxit = None, [], False, None
    if not os.path.exists(path):
        return S1, rows, done
    for line in open(path):
        line = line.rstrip("\n")
        if line.startswith("S1,"):
            S1 = line.split(",")[1:]
        elif line.startswith("RUN,"):
            maxit = int(line.split("max_iter=")[1].split(",")[0])
        elif line.startswith("CK,"):
            vals = line.split(",")[1:]
            assert len(vals) == len(CK_FIELDS), (path, len(vals))
            d = dict(zip(CK_FIELDS, vals))
            d["max_iter"] = maxit
            rows.append(d)
        elif line.startswith("DONE,"):
            done = True
    return S1, rows, done


def tag(kind, R):
    return "%s_%g" % (kind, R)


# ------------------------------------------------------------------ phases
def cmd_build():
    os.makedirs(os.path.dirname(BIN), exist_ok=True)
    t = time.time()
    r = subprocess.run(["g++", "-O3", "-std=c++17", "-Wall", SRC, "-o", BIN])
    log_timing(dict(phase="build", job="g++", start_utc=utc(), wall_s=round(time.time() - t, 3), exit=r.returncode,
                    killed=False))
    print("build exit", r.returncode)
    return r.returncode


def cmd_gate():
    jobs = [("G1_" + tag(k, R), args("G_ref", k, R, NREF, CKPTS))
            for k, R in [("single0", 0.0), ("two", 29.0), ("two", 30.0), ("two", 31.0)]]
    jobs.append(("G2_two_30", args("G_h16", "two", 30.0, 5000, [5000])))
    # r3 (R2-01): a new attempt invalidates every earlier receipt before anything else happens
    att = "gate-%s-%d-%d" % (datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%S%fZ"),
                             os.getpid(), time.monotonic_ns())
    os.makedirs(RAW, exist_ok=True)
    for fn in os.listdir(RAW):
        if fn.startswith("gate__"):
            os.remove(os.path.join(RAW, fn))
    if os.path.exists(os.path.join(OUT, "gate.csv")):
        os.remove(os.path.join(OUT, "gate.csv"))
    write_attempt(att, "started")
    log_timing(dict(phase="gate", job="ATTEMPT(gate)", start_utc=utc(), wall_s=0.0, exit="", killed=False,
                    attempt=att, note="new gate attempt; earlier gate logs and receipt invalidated"))
    print("gate attempt %s (earlier gate logs and gate.csv removed)" % att)
    dl = budget_deadline("gate")
    if dl is None:
        write_attempt(att, "skipped-budget")
        print("GATE NOT RUN (budget): the gate cannot pass")
        return 3
    recs, wall, killed = run_jobs("gate", jobs, hard_cap=dl, attempt=att)
    ok = not killed and len(recs) == len(jobs) and all(r["exit"] == 0 and not r["killed"] for r in recs)
    write_attempt(att, "ran-ok" if ok else "ran-failed")
    if not ok:
        print("GATE PROCESS FAILURE: %s -> the gate cannot pass" % [(r["job"], r["exit"], r["killed"]) for r in recs])
    return 0 if ok else 8


def cmd_pilot():
    st = utc()
    # r3 (R2-02): an earlier pilot receipt never survives a new pilot attempt
    if os.path.exists(os.path.join(OUT, "pilot.csv")):
        os.remove(os.path.join(OUT, "pilot.csv"))
    dl = budget_deadline("pilot")
    recs, wall, killed = run_jobs("pilot", [("G_h16__single0_0", args("G_h16", "single0", 0.0, NREF, CKPTS))],
                                  hard_cap=dl) if dl is not None else ([], 0.0, True)
    if not recs:
        recs = [dict(exit="SKIP", wall_s=float("nan"), killed=True)]
    tp = recs[0]["wall_s"]
    S1, rows, done = parse_raw(os.path.join(RAW, "pilot__G_h16__single0_0.txt")) if dl is not None else (
        None, [], False)
    fin = [r for r in rows if int(r["cap"]) == NREF]
    # r1 (R5): the pilot counts as successful only if the process exited 0, was not killed, printed DONE and its
    # final checkpoint is converged at the specified tolerance. r2: and it ran inside the compute budget.
    pilot_ok = (dl is not None and recs[0]["exit"] == 0 and not killed and not recs[0]["killed"] and done
                and bool(fin) and fin[0]["converged"] == "1" and fin[0]["max_iter"] == NREF)
    terms = []
    for c in BINDING_ORDER:
        gid, js = COMMANDS[c]
        Nr, Nz = GRIDS[gid][3:5]
        terms.append((c, len(js), math.ceil(len(js) / WORKERS), Nr * Nz / N_H16,
                      S_SAFE * KAPPA * tp * math.ceil(len(js) / WORKERS) * Nr * Nz / N_H16))
    T = sum(t[4] for t in terms)
    # r3 (R2-02): PREREG sec. 4 projects from the timed converged pilot; without a successful pilot there is no
    # projection and nothing is authorized.
    if not pilot_ok:
        decision = NOGO
    else:
        decision = "GO" if T <= GO_BUDGET else "PARTIAL-GO"
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "pilot.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["item", "value"])
        w.writerow(["pilot_start_utc", st])
        w.writerow(["pilot_wall_s_tp", tp])
        w.writerow(["pilot_killed", int(killed)])
        w.writerow(["pilot_exit", recs[0]["exit"]])
        w.writerow(["pilot_done_marker", int(done)])
        w.writerow(["pilot_ok", int(pilot_ok)])
        w.writerow(["pilot_final_n", fin[0]["n"] if fin else "NA"])
        w.writerow(["pilot_final_converged", fin[0]["converged"] if fin else "NA"])
        w.writerow(["formula", "T_proj = S*kappa*t_p*sum_c ceil(n_c/4)*N_c/N_h16; S=%g kappa=%g" % (S_SAFE, KAPPA)])
        for c, n, rd, ratio, tc in terms:
            w.writerow(["proj_%s" % c, "n=%d rounds=%d cell_ratio=%.6f t=%.1f s" % (n, rd, ratio, tc)])
        w.writerow(["T_proj_s", "%.1f" % T])
        w.writerow(["budget_s", GO_BUDGET])
        w.writerow(["decision", decision])
        w.writerow(["decision_utc", utc()])
        w.writerow(["compute_used_s_after_pilot", "%.1f" % compute_used()])
    print(open(os.path.join(OUT, "pilot.csv")).read())
    if not pilot_ok:
        print("PILOT FAILED: decision %s; no ladder command is authorized" % NOGO)
        return 4
    return 0


def cmd_ladder(c):
    gid, js = COMMANDS[c]
    pp = os.path.join(OUT, "pilot.csv")
    pil = {r[0]: r[1] for r in csv.reader(open(pp))} if os.path.exists(pp) else {}
    # r3 (R2-02): only a successful pilot receipt authorizes ladder work
    if not (pil.get("pilot_ok") == "1" and pil.get("decision") in ("GO", "PARTIAL-GO")):
        print("SKIP (pilot receipt not authorizing: pilot_ok=%s decision=%s) -> cells NOT-RUN (operational)" % (
            pil.get("pilot_ok"), pil.get("decision")))
        log_timing(dict(phase="ladder_" + c, job="SKIP(command)", start_utc=utc(), wall_s=0.0, exit="SKIP",
                        killed=False, note="pilot receipt not authorizing"))
        return 3
    try:
        tp = float(pil["pilot_wall_s_tp"])
    except (KeyError, ValueError):
        tp = float("nan")
    Nr, Nz = GRIDS[gid][3:5]
    proj = S_SAFE * KAPPA * tp * math.ceil(len(js) / WORKERS) * Nr * Nz / N_H16
    used = compute_used()
    remaining = COMPUTE_CAP - used
    print("command %s: projection %.1f s, compute used %.1f s, remaining %.1f s, decision=%s" % (
        c, proj, used, remaining, pil["decision"]))

    def skip(reason):
        print("SKIP (%s) -> cells NOT-RUN (operational)" % reason)
        log_timing(dict(phase="ladder_" + c, job="SKIP(command)", start_utc=utc(), wall_s=0.0, exit="SKIP",
                        killed=False, note=reason))
        return 3
    # r1 (R5): the remaining-budget check applies to every command, binding or secondary, GO or PARTIAL-GO.
    if not (tp == tp):  # NaN: pilot did not run
        return skip("pilot did not run (no t_p)")
    if GRIDS[gid][5] == "secondary":
        if used > COMPUTE_CAP - SECONDARY_RESERVE:
            return skip("secondary rule: used %.1f > %.1f" % (used, COMPUTE_CAP - SECONDARY_RESERVE))
        # r2 (R2): PREREG sec. 5 operational condition, enforced rather than checked by hand.
        try:
            left = float(os.environ.get("B6D2_INVOCATION_LEFT_MIN", "nan"))
        except ValueError:
            left = float("nan")
        if not left >= INVOCATION_MIN_LEFT:
            return skip("secondary rule: B6D2_INVOCATION_LEFT_MIN=%r not >= %g min" % (
                os.environ.get("B6D2_INVOCATION_LEFT_MIN"), INVOCATION_MIN_LEFT))
    if used + proj > COMPUTE_CAP:
        return skip("projection %.1f s exceeds remaining compute %.1f s" % (proj, remaining))
    deadline = min(HARD_CAP_S, remaining - KILL_RESERVE_S)
    if deadline <= 0:
        return skip("remaining compute %.3f s does not exceed the kill reserve %.1f s" % (remaining, KILL_RESERVE_S))
    jobs = [(gid + "__" + tag(k, R), args(gid, k, R, NREF, CKPTS)) for k, R in js]
    recs, wall, killed = run_jobs("ladder_" + c, jobs, hard_cap=deadline)
    ok = not killed and all(r["exit"] == 0 for r in recs)
    if not ok:
        print("COMMAND FAILED or TIMED OUT (deadline %.1f s): affected cells are NOT-DETERMINED (operational)" % deadline)
    return 0 if ok else 8


# ------------------------------------------------------------------ collect
def b6c_row(gid, kind, R):
    header = None
    for line in open(B6C_RAW % gid):
        line = line.rstrip("\n")
        if line.startswith("HEADER,"):
            header = line.split(",")[1:]
        elif line.startswith("ROW,"):
            v = line.split(",")[1:]
            if v[0] == kind and float(v[header.index("R")]) == R:
                return header, v
    return header, None


def cmd_collect():
    os.makedirs(OUT, exist_ok=True)
    cmpf = [k for k in CK_FIELDS if k != "wall_s"]
    # ---------- gate ----------
    s1 = {(r["kind"], float(r["R"]), int(r["cap"])): r for r in csv.DictReader(open(S1_LADDER))
          if r["phase"] == "ladder"}
    G = []
    S1ref = None
    # r2 (R1): a comparison counts only if its gate process exited 0, was not killed and printed DONE.
    # r3 (R2-01): ... and only if it belongs to the current gate attempt, whose status must be ran-ok.
    att = read_attempt()
    A = att.get("attempt") if att else None
    att_why = ["attempt:none"] if att is None else ([] if att.get("status") == "ran-ok" else
                                                    ["attempt:%s" % att.get("status")])
    grec = {}
    for r in read_timing_jsonl():
        if r.get("phase") == "gate" and r.get("job") in GATE_JOBS and A is not None and r.get("attempt") == A:
            grec[r["job"]] = r  # last record of the current attempt

    def proc_fail(job, done):
        r = grec.get(job)
        why = list(att_why)
        if raw_attempt(os.path.join(RAW, "gate__%s.txt" % job)) != A or A is None:
            why.append("raw:attempt-mismatch")
        if r is None:
            why.append("proc:no-record")
        else:
            if r.get("killed") in (True, "True"):
                why.append("proc:killed")
            if str(r.get("exit")) != "0":
                why.append("proc:exit=%s" % r.get("exit"))
        if not done:
            why.append("proc:no-DONE")
        return why

    for k, R in [("single0", 0.0), ("two", 29.0), ("two", 30.0), ("two", 31.0)]:
        S1, rows, done = parse_raw(os.path.join(RAW, "gate__G1_%s.txt" % tag(k, R)))
        S1ref = S1ref or S1
        pf = proc_fail("G1_" + tag(k, R), done)
        for cap in CKPTS:
            mine = [r for r in rows if int(r["cap"]) == cap]
            ref = s1.get((k, R, cap))
            if not mine or ref is None:
                G.append(dict(check="G1", kind=k, R=R, cap=cap, n_fields=len(cmpf), identical=0,
                              mismatch=";".join(["missing"] + pf)))
                continue
            mm = [f for f in cmpf if mine[0][f] != ref[f]]
            if str(mine[0]["max_iter"]) != ref["max_iter"]:
                mm.append("max_iter")
            mm += pf
            G.append(dict(check="G1", kind=k, R=R, cap=cap, n_fields=len(cmpf) + 1, identical=int(not mm),
                          mismatch=";".join(mm), n=mine[0]["n"], converged=mine[0]["converged"]))
    S1, rows, done = parse_raw(os.path.join(RAW, "gate__G2_two_30.txt"))
    pf = proc_fail("G2_two_30", done)
    header, ref = b6c_row("G_h16", "two", 30.0)
    mine = [r for r in rows if int(r["cap"]) == 5000]
    if mine and ref:
        pay = [mine[0][k] for k in CK_FIELDS[1:1 + N_B6C_PAYLOAD]]
        mm = [header[i] for i in range(N_B6C_PAYLOAD - 1) if pay[i] != ref[i]] + pf
        G.append(dict(check="G2", kind="two", R=30.0, cap=5000, n_fields=N_B6C_PAYLOAD - 1, identical=int(not mm),
                      mismatch=";".join(mm), n=mine[0]["n"], converged=mine[0]["converged"]))
    else:
        G.append(dict(check="G2", kind="two", R=30.0, cap=5000, n_fields=N_B6C_PAYLOAD - 1, identical=0,
                      mismatch=";".join(["missing"] + pf)))
    gate_ok = all(g["identical"] == 1 for g in G) and len(G) == 9 and not att_why
    with open(os.path.join(OUT, "gate.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["check", "kind", "R", "cap", "n_fields", "identical", "mismatch", "n",
                                          "converged", "attempt"], lineterminator="\n", restval="")
        w.writeheader()
        for g in G:
            w.writerow(dict(g, attempt=A or "none"))
        w.writerow(dict(check="GATE", kind="ALL", identical=int(gate_ok), mismatch="PASS" if gate_ok else "FAIL",
                        attempt=A or "none"))
    print("gate attempt: %s status: %s" % (A, att.get("status") if att else "none"))
    print("GATE", "PASS" if gate_ok else "FAIL")
    if not gate_ok:
        print("  failing comparisons: %s" % [(g["check"], g["kind"], g["R"], g["cap"], g["mismatch"]) for g in G
                                              if g["identical"] != 1])
    # ---------- ladder ----------
    allrows = []
    for fn in sorted(os.listdir(RAW) if os.path.isdir(RAW) else []):
        if not (fn.startswith("ladder_") or fn.startswith("pilot__")):
            continue
        S1, rows, done = parse_raw(os.path.join(RAW, fn))
        if S1 is not None:
            S1ref = S1ref or S1  # r3: no gate logs (failed/skipped gate) must not crash collect
            assert S1 == S1ref, "soliton differs between runs"
        src = "stage2_" + fn.split("__")[0]
        for r in rows:
            r = dict(r)
            r["source"] = src
            r["job_done"] = int(done)
            r["S1_omega"], r["S1_C_1d"] = S1[0], S1[3]
            allrows.append(r)
    # G_ref reuse of stage-1 converged rows (PREREG sec. 2)
    for (k, R, cap), r in sorted(s1.items()):
        if cap in CKPTS and (k == "single0" or R in (29.0, 30.0, 31.0, 35.0, 36.0, 37.0)):
            r = dict(r)
            r["source"] = "stage1_ladder"
            allrows.append(r)
    keys = ["source", "job_done", "max_iter"] + CK_FIELDS + ["S1_omega", "S1_C_1d"]
    with open(os.path.join(OUT, "ladder.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys, lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        for r in sorted(allrows, key=lambda r: (r["id"], r["kind"], float(r["R"]), int(r["cap"]))):
            w.writerow(r)
    # ---------- non-gating: every stage-2 cap-5000 checkpoint vs B6c raw ROW ----------
    nb, bad = 0, []
    for r in allrows:
        if int(r["cap"]) != 5000 or not r["source"].startswith("stage2"):
            continue
        header, ref = b6c_row(r["id"], r["kind"], float(r["R"]))
        if ref is None:
            bad.append((r["id"], r["kind"], r["R"], "no B6c row")); continue
        nb += 1
        pay = [r[k] for k in CK_FIELDS[1:1 + N_B6C_PAYLOAD]]
        mm = [header[i] for i in range(N_B6C_PAYLOAD - 1) if pay[i] != ref[i]]
        if mm:
            bad.append((r["id"], r["kind"], r["R"], ";".join(mm)))
    with open(os.path.join(SCR, "b6c_consistency.json"), "w") as f:
        json.dump(dict(n_compared=nb, mismatches=bad), f)
    print("cap-5000 vs B6c raw: %d rows compared, %d mismatches %s" % (nb, len(bad), bad[:5]))
    # r2 (R2): report every solver job whose process did not finish cleanly; analyze enforces this from timing.csv
    for ph, recs in sorted(last_job_records_all(read_timing_jsonl()).items()):
        if not (ph.startswith("ladder_") or ph == "pilot"):
            continue
        for jb, r in sorted(recs.items()):
            if str(r.get("exit")) != "0" or r.get("killed") in (True, "True"):
                print("JOB NOT CLEAN: %s %s exit=%s killed=%s -> analyze marks its cells operational" % (
                    ph, jb, r.get("exit"), r.get("killed")))
    # ---------- timing ----------
    trs = read_timing_jsonl()
    with open(os.path.join(OUT, "timing.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["phase", "job", "start_utc", "wall_s", "exit", "killed", "note",
                                          "attempt"], lineterminator="\n", restval="")
        w.writeheader()
        for r in trs:
            w.writerow(r)
        w.writerow(dict(phase="TOTAL", job="compute (sum of ALL(command) wall)", wall_s="%.3f" % compute_used()))
        w.writerow(dict(phase="CHECK", job="cap5000_vs_B6c_raw(non-gating)", wall_s="",
                        exit="compared=%d mismatches=%d" % (nb, len(bad))))
    return 0 if gate_ok else 9


# ------------------------------------------------------------------ analyze
def tail(R, Lr, C):
    a = 0.25 * R * R
    w0 = Lr * Lr + a
    return 0.5 * math.pi * ((2 * C * C) * a / (w0 * w0) - (2 * C) ** 2 / w0)


def order_p(x1, x2, x3, h1=0.32, h2=0.25, h3=0.16):
    """Verbatim from sim/lab/b6c/analyze.py."""
    if x2 == x3:
        return None
    r = (x1 - x2) / (x2 - x3)
    g = lambda p: (h1 ** p - h2 ** p) / (h2 ** p - h3 ** p)
    lo, hi = 1e-6, 8.0
    if not (g(lo) < r < g(hi)):
        return None
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if g(mid) < r:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def richardson(x2, x3, p, h2=0.25, h3=0.16):
    return x3 + (x3 - x2) / ((h2 / h3) ** p - 1.0)


NR = "NOT-RUN (operational)"
NDU = "NOT-DETERMINED (unconverged)"
COND = " [conditional: single-mode geometric-tail premise not established]"
HSET = ["G_h32", "G_ref", "G_h16"]


TO = "NOT-DETERMINED (operational: timed out)"
JF = "NOT-DETERMINED (operational: job failed)"
OPER = ("NR", "TO", "FAIL")
LAB = {"NR": NR, "TO": TO, "FAIL": JF, "UNCONV": NDU}
UNCERT_ITEMS = [("bound", "X1"), ("bound", "X2"), ("bound", "X3")] + [
    ("test", t + "_aggregate") for t in ("a1", "a2", "a3", "b", "c")] + [
    ("test", "a_aggregate(a1&a2&a3)"), ("test", "a_R0_36"), ("F1", "a3"), ("B6C-07", "verdict"),
    ("control", "discriminating")]


def write_uncertified(why):
    """PREREG sec. 3: UNCERTIFIED in place of every verdict; nothing is scored or fitted."""
    keys = ["section", "grid", "R0", "item", "value", "note"]
    with open(os.path.join(OUT, "verdict.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys, lineterminator="\n")
        w.writeheader()
        w.writerow(dict(section="gate", grid="ALL", R0="ALL", item="receipt", value="UNCERTIFIED",
                        note=" | ".join(why)))
        for s, it in UNCERT_ITEMS:
            w.writerow(dict(section=s, grid="ALL", R0="ALL", item=it, value="UNCERTIFIED", note=""))
    open(os.path.join(OUT, "horder.csv"), "w").write("status\nUNCERTIFIED (gate receipt invalid; nothing fitted)\n")
    lines = ["GATE RECEIPT INVALID: UNCERTIFIED. Nothing is scored or interpreted (PREREG sec. 3).", "Reasons:"]
    lines += ["  - " + x for x in why] + [""]
    lines += ["  %s %s: UNCERTIFIED" % (s, it) for s, it in UNCERT_ITEMS]
    txt = "\n".join(lines) + "\n"
    open(os.path.join(OUT, "summary.txt"), "w").write(txt)
    print(txt)
    return 9


def cmd_analyze():
    """PREREG sec. 6/7 verdicts. r1: eligibility (NOT-RUN, convergence, control) is enforced before scoring.
    r2: the gate receipt is validated first (no scoring at all if invalid), and per-job process status from
    timing.csv enters eligibility (timed out / job failed are operational, never scientific)."""
    receipt_ok, why = gate_receipt(OUT)
    if not receipt_ok:
        return write_uncertified(why)
    gate_ok = True
    lp = os.path.join(OUT, "ladder.csv")
    rows = list(csv.DictReader(open(lp))) if os.path.exists(lp) else []
    jstat = job_status_map(OUT)
    sols = {(r["S1_omega"], r["S1_C_1d"]) for r in rows}
    if len(sols) > 1:
        raise SystemExit("ladder.csv mixes different S1 solitons")
    om, C = (float(next(iter(sols))[0]), float(next(iter(sols))[1])) if sols else (None, None)
    idx = {(r["id"], r["kind"], float(r["R"]), int(r["cap"])): r for r in rows}
    out, L = [], []

    def P(s="", label=None):
        L.append((s, label))

    def Q(gid, R0, cap):
        if om is None:
            return None
        s0 = idx.get((gid, "single0", 0.0, cap))
        rs = {R: idx.get((gid, "two", float(R), cap)) for R in (R0 - 1, R0, R0 + 1)}
        if s0 is None or any(v is None for v in rs.values()):
            return None
        E1, Q1 = float(s0["E_tot"]), float(s0["Q_tot"])

        def EQ(R):
            r = rs[R]
            return (float(r["E_tot"]) - 2 * E1) - (1.0 - C / R) * om * (float(r["Q_tot"]) - 2 * Q1)
        c = rs[R0]
        Lr = float(c["Lr"])
        Fc, Fr = float(c["F_ext"]), float(c["F_raw"])
        FN = -(E1 * E1) / (4 * math.pi * R0 * R0)
        Fm = tail(R0, 0.0, C) - tail(R0, Lr, C)
        D1 = -(EQ(R0 + 1) - EQ(R0 - 1)) / 2.0
        sol = [s0] + [rs[R] for R in (R0 - 1, R0, R0 + 1)]
        return dict(X1=Fc / FN, X2=Fr / Fm, X3=D1 / Fc, EQ=EQ(R0), D1=D1, Fcorr=Fc, Fraw=Fr, FN=FN, Fmono=Fm,
                    sol=sol, conv=all(int(s["converged"]) == 1 for s in sol))

    def solve_status(g, kind, R):
        """r2 (R2): OK / TO / FAIL / NR for one solve, from its checkpoint rows and its process record."""
        rc, rf = idx.get((g, kind, float(R), 5000)), idx.get((g, kind, float(R), NREF))
        job = g + "__" + tag(kind, float(R))
        if rc is None and rf is None:
            recs = [v for (ph, jb), v in (jstat or {}).items() if jb == job]
            if not recs:
                return "NR"
            return "TO" if any(k for _, k in recs) else "FAIL"
        src = (rf or rc)["source"]
        if src == "stage1_ladder":
            return "OK" if (rc is not None and rf is not None) else "NR"
        if jstat is None or not src.startswith("stage2_"):
            return "FAIL"
        rec = jstat.get((src[len("stage2_"):], job))
        if rec is None:
            return "FAIL"
        ex, killed = rec
        if killed:
            # PREREG sec. 5: a killed solve is NOT-DETERMINED unless its final checkpoint was printed
            return "OK" if (rf is not None and rc is not None) else "TO"
        if ex != "0" or (rf or rc).get("job_done") != "1" or rc is None or rf is None:
            return "FAIL"
        return "OK"

    PRI = ["TO", "FAIL", "NR", "UNCONV", "CONV"]
    cap, ref, ST, SOLVE = {}, {}, {}, {}
    for g in GRIDS:
        for R0 in R0S:
            ss = [solve_status(g, "single0", 0.0)] + [solve_status(g, "two", R) for R in (R0 - 1, R0, R0 + 1)]
            SOLVE[(g, R0)] = ss
            oper = [s for s in ss if s != "OK"]
            if oper:
                ST[(g, R0)] = min(oper, key=PRI.index)
                cap[(g, R0)] = ref[(g, R0)] = None  # operational cells are never scored
                continue
            cap[(g, R0)], ref[(g, R0)] = Q(g, R0, 5000), Q(g, R0, NREF)
            if cap[(g, R0)] is None or ref[(g, R0)] is None:
                ST[(g, R0)] = "NR"
                cap[(g, R0)] = ref[(g, R0)] = None
            else:
                ST[(g, R0)] = "CONV" if ref[(g, R0)]["conv"] else "UNCONV"
    grids_run = [g for g in GRIDS if any(ST[(g, R0)] != "NR" for R0 in R0S)]
    bind_run = [g for g in BINDING if g in grids_run]

    def elig(cells):
        """Eligibility of a verdict cell from the grid x R0 cells it needs (worst status wins)."""
        if not cells:
            return "NR"
        return min((ST[c] for c in cells), key=PRI.index)

    def tailbound(g, R0, k):
        qr, qc = ref[(g, R0)], cap[(g, R0)]
        un = [s for s in qr["sol"] if int(s["converged"]) != 1]
        if not un:
            return 0.0
        rho = max(float(s["rho1"]) for s in un)
        n = min(int(s["n"]) for s in un)
        if not (0 < rho < 1):
            return float("inf")
        q = rho ** (n - 5000)
        return abs(100 * (qc[k] - qr[k])) * q / (1 - q) if q < 1 else float("inf")

    # ---------- per-cell table ----------
    P("Per-cell capped (cap 5000) vs converged; (X-1) in %, Delta in pp")
    for g in GRIDS:
        for R0 in R0S:
            qc, qr = cap[(g, R0)], ref[(g, R0)]
            if ST[(g, R0)] in OPER:
                out.append(dict(section="cell", grid=g, R0=R0, item="status", value=LAB[ST[(g, R0)]],
                                note="solves single0,R0-1,R0,R0+1: %s" % SOLVE[(g, R0)]))
                P("  %-6s R0=%d %s" % (g, R0, LAB[ST[(g, R0)]]))
                continue
            itmax = max(int(s["n"]) for s in qr["sol"])
            umax = max(float(s["max_update"]) for s in qr["sol"])
            rhomax = max(float(s["rho1"]) for s in qr["sol"])
            for k in ("X1", "X2", "X3"):
                out.append(dict(section="cell", grid=g, R0=R0, item=k + "-1_pct", capped=100 * (qc[k] - 1),
                                converged=100 * (qr[k] - 1), delta_pp=100 * (qc[k] - qr[k]),
                                tail_pp=tailbound(g, R0, k), value=GRIDS[g][5]))
            out.append(dict(section="cell", grid=g, R0=R0, item="EQ_int", capped=qc["EQ"], converged=qr["EQ"],
                            delta_pp=qc["EQ"] - qr["EQ"], value=GRIDS[g][5]))
            out.append(dict(section="cell", grid=g, R0=R0, item="solver", value="conv=%d iters_max=%d "
                            "max_update_max=%.3e rho1_max=%.10f res_max@5000=%s res_max@ref=%s" % (
                                qr["conv"], itmax, umax, rhomax,
                                "%.3e" % max(float(s["res_max"]) for s in qc["sol"]),
                                "%.3e" % max(float(s["res_max"]) for s in qr["sol"]))))
            P("  %-6s R0=%d conv=%d iters_max=%6d | X1-1: %+.4f -> %+.4f | X2-1: %+.4f -> %+.4f | X3-1: %+.4f -> "
              "%+.4f | EQ: %.7f -> %.7f" % (g, R0, qr["conv"], itmax, 100 * (qc["X1"] - 1), 100 * (qr["X1"] - 1),
                                            100 * (qc["X2"] - 1), 100 * (qr["X2"] - 1), 100 * (qc["X3"] - 1),
                                            100 * (qr["X3"] - 1), qc["EQ"], qr["EQ"]))
    # ---------- discriminating control (computed first: it qualifies every no-flip) ----------
    disc, n_eval = [], 0
    for g in BINDING:
        for R0 in R0S:
            if ST[(g, R0)] in OPER:
                continue
            n_eval += 1
            qc, qr = cap[(g, R0)], ref[(g, R0)]
            d = max(abs(100 * (qc[k] - qr[k])) for k in ("X1", "X2", "X3"))
            res_ok = all(float(a["res_max"]) > float(b["res_max"]) for a, b in zip(qc["sol"], qr["sol"]))
            if d >= 0.01 and res_ok:
                disc.append((g, R0, round(d, 4)))
    discriminating = bool(disc)
    NDQ = "" if discriminating else " [non-discriminating ladder]"
    # ---------- (i) B6C-12 bounds ----------
    P("")
    P("(i) B6C-12 bounds on binding grids (converged)")
    B = {"X1": 1.0, "X2": 1.1, "X3": 1.9}
    for k, Bk in B.items():
        cells, worst = [], None
        for g in BINDING:
            for R0 in R0S:
                st, qr = ST[(g, R0)], ref[(g, R0)]
                if st in OPER:
                    v = r = None
                    cs = {"NR": "NOT-DETERMINED (operational: NOT-RUN)", "TO": TO, "FAIL": JF}[st]
                else:
                    v = abs(100 * (qr[k] - 1))
                    r, cond = (0.0, "") if st == "CONV" else (tailbound(g, R0, k), COND)
                    if v + r <= Bk:
                        cs = "HOLDS" + cond
                    elif v - r > Bk:
                        cs = "EXCEEDED" + cond
                    else:
                        cs = "NOT-DETERMINED"
                    if st == "CONV" and (worst is None or v > worst[0]):
                        worst = (v, g, R0)
                cells.append(cs)
                out.append(dict(section="bound", grid=g, R0=R0, item=k, converged=v, tail_pp=r, threshold=Bk,
                                margin_pp=(Bk - v) if v is not None else None, value=cs))
        if any(c == "EXCEEDED" for c in cells):
            agg = "BOUND-EXCEEDED"
        elif any(c.startswith("EXCEEDED") for c in cells):
            agg = "BOUND-EXCEEDED" + COND
        elif all(c.startswith("HOLDS") for c in cells):
            agg = "BOUND-HOLDS" + ("" if all(c == "HOLDS" for c in cells) else COND)
        else:
            agg = "NOT-DETERMINED"
        cnt = {c: cells.count(c) for c in sorted(set(cells))}
        out.append(dict(section="bound", grid="ALL", R0="ALL", item=k, converged=worst[0] if worst else None,
                        threshold=Bk, margin_pp=(Bk - worst[0]) if worst else None, value=agg,
                        note="max at %s R0=%s; cells %s" % (worst[1] if worst else "NA", worst[2] if worst else "NA",
                                                            cnt)))
        P("  %s bound %.1f%%: %s | max over converged cells %s at %s R0=%s | margin %s pp | cells %s" % (
            k, Bk, agg, "%.4f%%" % worst[0] if worst else "NA", worst[1] if worst else "NA",
            worst[2] if worst else "NA", "%.4f" % (Bk - worst[0]) if worst else "NA", cnt), label="bound " + k)

    # ---------- (ii) tests ----------
    def tests(Qd, grids):
        """(test, label, R0) -> (pass, value, thr, required cells). Only cells with all inputs present."""
        res, T = {}, {}
        for R0 in R0S:
            if all(Qd[(g, R0)] for g in HSET):
                dl = lambda key: max(abs(Qd[(g, R0)][key] / Qd[("G_ref", R0)][key] - 1) for g in ("G_h32", "G_h16"))
                s = math.hypot(dl("Fcorr"), dl("D1"))
                T[R0] = (max(0.02, 2 * s), s)
        for g in grids:
            for R0 in R0S:
                q = Qd[(g, R0)]
                if q is None:
                    continue
                res[("a1", g, R0)] = (q["Fcorr"] < 0 and q["D1"] < 0, q["Fcorr"], 0)
                res[("a3", g, R0)] = (abs(q["X1"] - 1) <= 0.02, q["X1"] - 1, 0.02)
                res[("b", g, R0)] = (abs(q["X2"] - 1) <= 0.02, q["X2"] - 1, 0.02)
                if R0 in T:
                    res[("c", g, R0)] = (abs(q["X3"] - 1) <= T[R0][0], q["X3"] - 1, T[R0][0])
        for R0 in R0S:
            if len(grids) >= 2 and all(Qd[(g, R0)] for g in grids):
                # r3 (R2-03): PREREG sec. 6 spread over magnitudes, max|F|/min|F| - 1, whatever the signs;
                # min|F| = 0 is an infinite spread (fail). The sign is tested separately by (a1).
                ms = [abs(Qd[(g, R0)]["Fcorr"]) for g in grids]
                x = (max(ms) / min(ms) - 1) if min(ms) > 0 else float("inf")
                res[("a2r", "set", R0)] = (x <= 0.02, x, 0.02)
            if all(Qd[(g, R0)] for g in HSET):
                xs = [Qd[(g, R0)]["X1"] for g in HSET]
                p = order_p(*xs)
                up = p if (p is not None and 0 < p < 8) else 2.0
                x = richardson(xs[1], xs[2], up) - 1
                res[("a3R", "h-Rich", R0)] = (abs(x) <= 0.02, x, 0.02, up)
        return res, T

    def needs(t, g, R0, grids):
        if t == "a2r":
            return [(x, R0) for x in grids] if len(grids) >= 2 else []
        if t == "a3R":
            return [(x, R0) for x in HSET]
        if t == "c":
            return [(g, R0)] + [(x, R0) for x in HSET]
        return [(g, R0)]

    def expected(grids):
        ks = [(t, g, R0) for t in ("a1", "a3", "b", "c") for g in grids for R0 in R0S]
        return ks + [("a2r", "set", R0) for R0 in R0S] + [("a3R", "h-Rich", R0) for R0 in R0S]

    def score(grids, section, enum_grids=None):
        """Score every expected cell; returns {test_family: [cell statuses]} and per-cell records."""
        Rc, Tc = tests(cap, grids)
        Rr, Tr = tests(ref, grids)
        fam, recs = {}, []
        for key in expected(enum_grids if enum_grids is not None else grids):
            t, g, R0 = key
            e = elig(needs(t, g, R0, grids))
            if e == "CONV" and (key not in Rc or key not in Rr):
                e = "NR"
            c, r = Rc.get(key), Rr.get(key)
            if e in OPER or e == "UNCONV":
                v = LAB[e]
            else:
                v = "FLIP" if c[0] != r[0] else "no-flip" + NDQ
            cP = ("P" if c[0] else "F") if c else "NA"
            rP = (("P" if r[0] else "F") if e == "CONV" else "not-counted(%s)" % e) if r else "NA"
            T0 = {"a2r": "a2", "a3R": "a3"}.get(t, t)
            in_agg = (g in grids) or t in ("a2r", "a3R")
            if in_agg:
                fam.setdefault(T0, []).append((e, c[0] if c else None, r[0] if r else None))
            lab = g if t != "a3R" else ("h-Rich(p=%.4g)" % r[3] if (r and e == "CONV") else "h-Rich")
            recs.append(dict(section=section, grid=lab, R0=R0, item=t, capped=c[1] if c else None,
                             converged=r[1] if (r and e == "CONV") else None, threshold=(r or c or (0, 0, None))[2],
                             value=v, note="capped=%s converged=%s" % (cP, rP)))
        return fam, recs, Tc, Tr

    def aggregate(cells, grids):
        if not grids:
            return NR
        if any(e != "CONV" for e, _, _ in cells):
            return "NOT-DETERMINED (cells NOT-RUN or unconverged)"
        ac, ar = all(c for _, c, _ in cells), all(r for _, _, r in cells)
        st = ("FLIP" if ac != ar else "no-flip" + NDQ) + " (capped=%s converged=%s)" % (
            "PASS" if ac else "FAIL", "PASS" if ar else "FAIL")
        return st + ("" if set(grids) >= set(BINDING) else " [restricted to binding grids run: %s]" % grids)

    P("")
    P("(ii) B6c tests on the binding grids: capped -> converged")
    fam, recs, Tc, Tr = score(bind_run, "test", enum_grids=BINDING)
    for rr in recs:
        out.append(rr)
        P("  %-4s %-16s R0=%d %s | %s | value capped %s converged %s thr %s" % (
            rr["item"], rr["grid"], rr["R0"], rr["value"], rr["note"],
            "%+.5f" % rr["capped"] if rr["capped"] is not None else "NA",
            "%+.5f" % rr["converged"] if rr["converged"] is not None else "NA",
            "%.5f" % rr["threshold"] if rr["threshold"] is not None else "NA"),
          label="test %s %s R0=%d" % (rr["item"], rr["grid"], rr["R0"]))
    for T0 in ("a1", "a2", "a3", "b", "c"):
        st = aggregate(fam.get(T0, []), bind_run)
        out.append(dict(section="test", grid="binding-run", R0="ALL", item=T0 + "_aggregate", value=st,
                        note="grids run: %s" % bind_run))
        P("  aggregate %s: %s" % (T0, st), label="aggregate " + T0)
    st = aggregate(fam.get("a1", []) + fam.get("a2", []) + fam.get("a3", []), bind_run)
    out.append(dict(section="test", grid="binding-run", R0="ALL", item="a_aggregate(a1&a2&a3)", value=st))
    P("  aggregate a (a1&a2&a3): %s" % st, label="aggregate a")
    for R0 in R0S:
        if R0 in Tc and R0 in Tr:
            e = elig([(x, R0) for x in HSET])
            out.append(dict(section="test", grid="T(R0)", R0=R0, item="c_threshold", capped=Tc[R0][0],
                            converged=Tr[R0][0] if e == "CONV" else None,
                            note="s capped=%.6f converged=%s" % (Tc[R0][1], "%.6f" % Tr[R0][1] if e == "CONV"
                                                                 else "not-counted (%s)" % e)))
            P("  T(%d): capped %.5f (s=%.5f) converged %s" % (R0, Tc[R0][0], Tc[R0][1], "%.5f (s=%.5f)" % (
                Tr[R0][0], Tr[R0][1]) if e == "CONV" else "not-counted (%s)" % e))
    # test (a) at R0=36 over the binding grids run (informational)
    a36 = [rr for rr in recs if rr["R0"] == 36 and rr["item"] in ("a1", "a2r", "a3", "a3R")
           and (rr["grid"] in bind_run or rr["item"] in ("a2r", "a3R"))]
    if not bind_run or any(rr["value"] in LAB.values() for rr in a36):
        a36s = "NOT-DETERMINED (cells NOT-RUN or unconverged)" if bind_run else NR
    else:
        cc = all(rr["note"].split()[0] == "capped=P" for rr in a36)
        cr = all(rr["note"].split()[1] == "converged=P" for rr in a36)
        a36s = "capped=%s converged=%s%s" % ("PASS" if cc else "FAIL", "PASS" if cr else "FAIL",
                                             NDQ if cc == cr else "")
    out.append(dict(section="test", grid="binding-run", R0=36, item="a_R0_36", value=a36s))
    P("  test (a) at R0=36 on the binding grids run: %s" % a36s, label="test (a) R0=36")
    # ---------- F1 ----------
    st52, q52c, q52r = ST[("G_r52", 36)], cap[("G_r52", 36)], ref[("G_r52", 36)]
    f1v = 100 * (q52r["X1"] - 1) if (q52r is not None and st52 == "CONV") else None
    if st52 in OPER:
        f1 = "NOT-DETERMINED (G_r52 R0=36 %s)" % {"NR": "not run", "TO": "timed out", "FAIL": "job failed"}[st52]
    elif st52 == "UNCONV":
        f1 = "NOT-DETERMINED (G_r52 R0=36 not converged)"
    else:
        f1 = "CONFIRMED" if abs(f1v) > 2.0 else "REFUTED"
    out.append(dict(section="F1", grid="G_r52", R0=36, item="a3",
                    capped=100 * (q52c["X1"] - 1) if q52c else None, converged=f1v, threshold=2.0, value=f1))
    P("")
    P("F1 (G_r52, R0=36, converged |F_corr/F_N-1| > 2%%?): %s (converged value %s %%)" % (
        f1, "%.4f" % f1v if f1v is not None else "NA"), label="F1")
    # ---------- secondary: full scored set (informational, not binding) ----------
    sec = [g for g in grids_run if GRIDS[g][5] == "secondary"]
    if sec:
        full = bind_run + sec
        P("Secondary (not binding): full scored set %s" % full)
        fam2, recs2, _, _ = score(full, "secondary")
        for rr in recs2:
            if rr["grid"] in sec or rr["item"] == "a2r":
                rr = dict(rr, grid=rr["grid"] if rr["item"] != "a2r" else "full-set")
                out.append(rr)
                P("  %-4s %-8s R0=%d %s | %s | converged value %s thr %s" % (
                    rr["item"], rr["grid"], rr["R0"], rr["value"], rr["note"],
                    "%+.5f" % rr["converged"] if rr["converged"] is not None else "NA",
                    "%.4f" % rr["threshold"] if rr["threshold"] is not None else "NA"),
                  label="secondary %s %s R0=%d" % (rr["item"], rr["grid"], rr["R0"]))
        for T0 in ("a1", "a2", "a3", "b", "c"):
            st = aggregate(fam2.get(T0, []), full)
            out.append(dict(section="secondary", grid="full-set", R0="ALL", item=T0 + "_aggregate", value=st,
                            note="grids: %s" % full))
            P("  full-set aggregate %s: %s" % (T0, st), label="secondary aggregate " + T0)
        st = aggregate(fam2.get("a1", []) + fam2.get("a2", []) + fam2.get("a3", []), full)
        out.append(dict(section="secondary", grid="full-set", R0="ALL", item="a_aggregate(a1&a2&a3)", value=st))
        P("  full-set aggregate a (a1&a2&a3): %s" % st, label="secondary aggregate a")
    # ---------- (iii) h-order ----------
    P("")
    P("(iii) h-order p (h=0.32,0.25,0.16): capped | converged")
    H = []
    for R0 in R0S:
        e = elig([(g, R0) for g in HSET])
        for name, key in (("E_int_Q", "EQ"), ("D1_Q", "D1"), ("D1_Q_over_Fcorr", "X3"), ("F_corr", "Fcorr")):
            row = dict(quantity=name, R0=R0, all_converged=int(e == "CONV"))
            for lab, Qd in (("capped", cap), ("converged", ref)):
                if e not in OPER and (lab == "capped" or e == "CONV"):
                    xs = [Qd[(g, R0)][key] for g in HSET]
                    p = order_p(*xs)
                    row.update({lab + "_h032": xs[0], lab + "_h025": xs[1], lab + "_h016": xs[2], lab + "_p": p,
                                lab + "_ratio_r": (xs[0] - xs[1]) / (xs[1] - xs[2]) if xs[1] != xs[2] else None,
                                lab + "_rich_p": richardson(xs[1], xs[2], p) if p else None,
                                lab + "_rich_p2": richardson(xs[1], xs[2], 2.0)})
            row["_elig"] = e
            if e == "UNCONV":
                # r2 (R3): a fit to unconverged final checkpoints is a diagnostic, never a 'converged' order
                xs = [ref[(g, R0)][key] for g in HSET]
                pd = order_p(*xs)
                out.append(dict(section="B6C-07-diagnostic", grid="h-set", R0=R0, item=name,
                                value="diagnostic only (unconverged final checkpoint)",
                                note="p_final=%s r_final=%s" % ("%.6g" % pd if pd else "NA", "%.6g" % (
                                    (xs[0] - xs[1]) / (xs[1] - xs[2])) if xs[1] != xs[2] else "NA")))
            H.append(row)
            P("  %-16s R0=%d | p capped=%s | p converged=%s (r=%s) | h-cells %s" % (
                name, R0, "%.4g" % row["capped_p"] if row.get("capped_p") else "NA",
                "%.4g" % row["converged_p"] if row.get("converged_p") else "NA",
                "%.5g" % row["converged_ratio_r"] if row.get("converged_ratio_r") is not None else "NA",
                e if e != "UNCONV" else "UNCONV (final-checkpoint fit is a diagnostic: see verdict.csv)"))
    convH = [r for r in H if r["_elig"] == "CONV"]
    if any(r.get("converged_p") is None for r in convH):
        b607 = "NOT-SUPPORTED"
    elif len(convH) == len(H) and all(r.get("converged_p") is not None for r in H):
        b607 = "SUPPORTED"
    else:
        b607 = "PARTIAL" + ("" if convH else " (no converged h-set: nothing determined)")
    note = "defined converged p: %d of %d converged (quantity,R0) pairs; %d of %d pairs have a converged h-set" % (
        sum(r.get("converged_p") is not None for r in convH), len(convH), len(convH), len(H))
    out.append(dict(section="B6C-07", grid="h-set", R0="ALL", item="verdict", value=b607, note=note))
    P("  B6C-07: %s (%s; capped defined: %d/%d)" % (b607, note, sum(r.get("capped_p") is not None for r in H),
                                                     len(H)), label="B6C-07")
    hk = ["quantity", "R0", "all_converged"] + [l + s for l in ("capped", "converged") for s in
                                                ("_h032", "_h025", "_h016", "_ratio_r", "_p", "_rich_p", "_rich_p2")]
    with open(os.path.join(OUT, "horder.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=hk, lineterminator="\n", restval="NA", extrasaction="ignore")
        w.writeheader()
        for r in H:
            w.writerow({k: ("%.10g" % v if isinstance(v, float) else ("NA" if v is None else v))
                        for k, v in r.items()})
    # ---------- control ----------
    out.append(dict(section="control", grid="binding", R0="ALL", item="discriminating",
                    value="discriminating" if discriminating else "non-discriminating",
                    note="%s; evaluable binding cells %d" % (disc, n_eval)))
    P("")
    P("Control: %s; cells meeting it: %s (evaluable binding cells: %d)" % (
        "discriminating" if discriminating else "non-discriminating", disc, n_eval), label="control")
    P("Gate: %s" % ("PASS" if gate_ok else "FAIL (UNCERTIFIED)"))
    # r2 (R1): the gate receipt was validated before scoring (write_uncertified); nothing to override here.
    lines = [s for s, _ in L]
    keys = ["section", "grid", "R0", "item", "capped", "converged", "delta_pp", "tail_pp", "threshold", "margin_pp",
            "value", "note"]
    with open(os.path.join(OUT, "verdict.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys, lineterminator="\n", restval="")
        w.writeheader()
        for r in out:
            w.writerow({k: ("%.8g" % v if isinstance(v, float) else ("NA" if v is None else v)) for k, v in r.items()})
    txt = "\n".join(lines) + "\n"
    open(os.path.join(OUT, "summary.txt"), "w").write(txt)
    print(txt)
    return 0 if gate_ok else 9


def cmd_diag():
    """Per-grid solver diagnostics at cap 5000 and at the final checkpoint -> diagnostics.csv (no verdict use)."""
    rows = list(csv.DictReader(open(os.path.join(OUT, "ladder.csv"))))
    D = []
    for g in GRIDS:
        for cap in (5000, NREF):
            rs = [r for r in rows if r["id"] == g and int(r["cap"]) == cap]
            if not rs:
                continue
            f = lambda k: [float(r[k]) for r in rs]
            D.append(dict(grid=g, cap=cap, n_solves=len(rs), n_converged=sum(int(r["converged"]) for r in rs),
                          iters_min=min(int(r["n"]) for r in rs), iters_max=max(int(r["n"]) for r in rs),
                          max_update_max="%.3e" % max(f("max_update")), res_max_max="%.3e" % max(f("res_max")),
                          res_l2_max="%.3e" % max(f("res_l2")), res_jac_max_max="%.3e" % max(f("res_jac_max")),
                          rho1_min="%.10f" % min(f("rho1")), rho1_max="%.10f" % max(f("rho1")),
                          sigma_err_est_max="%.3e" % max(f("sigma_err_est")),
                          wall_s_max="%.2f" % max(f("wall_s"))))
    with open(os.path.join(OUT, "diagnostics.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(D[0].keys()), lineterminator="\n")
        w.writeheader()
        for d in D:
            w.writerow(d)
    for d in D:
        print(",".join(str(v) for v in d.values()))
    return 0


def main(argv):
    if not argv:
        print(__doc__); return 2
    c = argv[0]
    if c == "build":
        return cmd_build()
    if c == "gate":
        return cmd_gate()
    if c == "pilot":
        return cmd_pilot()
    if c == "ladder":
        return cmd_ladder(argv[1])
    if c == "collect":
        return cmd_collect()
    if c == "analyze":
        return cmd_analyze()
    if c == "diag":
        return cmd_diag()
    print(__doc__); return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
