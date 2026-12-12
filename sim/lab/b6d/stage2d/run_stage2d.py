#!/usr/bin/env python3
"""B6d stage 2d driver: completes the joint (L,h) ladder of X3 at R0=24 (S125_H16, S150_H20, S150_H16, both
exterior conditions), scores it with the frozen stage-2c section-7 rule, and evaluates the pre-registered
finite-box error-order derivation.

Implements research/track-b/B6d-two-body-solver-control/PREREG_STAGE2D.md (that file governs).
Standard library only. Run from the repository root:  python3 -I sim/lab/b6d/stage2d/run_stage2d.py <phase>
Phases: derive | build | gate | pilot | ladder <grid> | ckrows | analyze [--archive] | correct | flux | sums
  analyze            fresh-run mode: the stage-2d inputs (gate, ck_rows, timing, derivation CSVs) are read only from
                     B6D2D_OUT and must exist there; missing cells are NOT-RUN (operational); exit 1 if UNCERTIFIED
  analyze --archive  archive-reproduction mode: the stage-2d inputs are read from the committed data/lab/b6d/stage2d
  correct            revision-r1 dated correction of the sec.-8 derivation (post-review, NOT pre-registered);
                     needs extrapolation.csv in B6D2D_OUT (run analyze first)
  flux               revision-r2 quadrature check of the weighted Robin flux identity (post-review, NOT
                     pre-registered; no solve) -> flux_check.csv
  sums               SHA256SUMS.txt with repository-root-relative paths (verify from the root: shasum -a 256 -c)
(Revision r1, 2026-12-12: the analyze fallback to committed rows was removed; review finding F3.)
(Revision r2, 2026-12-12: an unconverged ladder cell is OPERATIONAL (exit 4), not a bare NOT-EXTRAPOLABLE; the gate
 is certified only if all 8 expected comparison rows are IDENTICAL and the SUMMARY is PASS, and `gate` exits 1 on
 FAIL; the summary labels the order comparison as the historical pre-registered prediction (review findings F2, F4,
 F5 of t1212-65899e). The imported stage-2c scoring functions are unchanged and called identically.)

The stage-2c estimators, extrapolation/uncertainty rule, verdict rule and synthetic control are IMPORTED from
sim/lab/b6d/stage2c/run_stage2c.py (not edited, not copied). Nothing here writes to data/lab/b6d/stage2c.
"""
import csv
import datetime
import hashlib
import importlib.util
import math
import os
import subprocess
import sys
import time

ROOT = os.getcwd()
SCRATCH = os.environ.get("LAB_SCRATCH", os.path.join(ROOT, "data/lab/scratch"))
SCR = os.path.join(SCRATCH, "b6d2d")
RAW = os.path.join(SCR, "raw")
BIN = os.path.join(SCR, "bin", "e7bc2")
OUT = os.environ.get("B6D2D_OUT", "data/lab/b6d/stage2d")
COMMITTED = "data/lab/b6d/stage2d"          # committed stage-2d CSVs (inputs of the clean-tree analysis)
C2 = "data/lab/b6d/stage2c"                 # committed stage-2c outputs (read only)
PREREG = "research/track-b/B6d-two-body-solver-control/PREREG_STAGE2D.md"
PREREG_SHA = "research/track-b/B6d-two-body-solver-control/PREREG_STAGE2D.sha256.txt"
C2_DRIVER = "sim/lab/b6d/stage2c/run_stage2c.py"
C2_DRIVER_SHA = None  # recorded in timing.csv at build time; the file is read only

# Import the frozen stage-2c module. Its module-level OUT is redirected to scratch so that no stage-2c path can be
# written even by accident (no stage-2c writer function is called here).
os.environ["B6D2C_OUT"] = os.path.join(SCR, "c2_module_out_unused")
sys.dont_write_bytecode = True  # do not create sim/lab/b6d/stage2c/__pycache__ (out of scope; added after the run)
_spec = importlib.util.spec_from_file_location("run_stage2c", C2_DRIVER)
S2C = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(S2C)

SRC, SRC_SHA, ORIG_SRC, ORIG_SHA = S2C.SRC, S2C.SRC_SHA, S2C.ORIG_SRC, S2C.ORIG_SHA
CK_FIELDS = S2C.CK_FIELDS
TOL, NREF, CKPTS = 1e-11, 1_000_000, [5000, 1_000_000]
WORKERS, HARD_CAP_S, BUDGET_S, KAPPA, MIN_LEFT = 4, 720.0, 1800.0, 1.5, 15.0
SS, HS = S2C.SS, S2C.HS
LADDER = S2C.LADDER                       # S<s>_H<h> -> (Lrho, Lz, h)
CELL = S2C.CELL
NEW = ["S125_H16", "S150_H20", "S150_H16"]  # pre-registered order
GATE = "S125_H25"
PILOT = ("S150_H16", "two", 25.0, "two")
R0L = 24
TIMING = os.path.join(OUT, "timing.csv")


def utc():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def wcsv(name, rows):
    with open(os.path.join(OUT, name), "w", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows(rows)


def NN(gid):
    Lr, Lz, h = LADDER[gid]
    return round(Lr / h) * (round(2 * Lz / h) + 1)


def jobname(gid, kind, R, bc):
    return S2C.jobname(gid, kind, R, bc, TOL)


def argv(gid, kind, R, bc):
    Lr, Lz, h = LADDER[gid]
    return [BIN, "one", gid, "%g" % Lr, "%g" % Lz, "%g" % h, kind, "%g" % R, str(NREF), "%g" % TOL,
            ",".join(str(c) for c in CKPTS), "bc=" + bc]


def log_timing(phase, job, start, wall, ex, killed, note=""):
    new = not os.path.exists(TIMING)
    with open(TIMING, "a", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        if new:
            w.writerow(["phase", "job", "start_utc", "wall_s", "exit", "killed", "note"])
        w.writerow([phase, job, start, "%.3f" % wall, ex, killed, note])


def compute_used():
    if not os.path.exists(TIMING):
        return 0.0
    return sum(float(r["wall_s"]) for r in csv.DictReader(open(TIMING)) if r["job"] == "__command__")


def check_prereg():
    want = open(PREREG_SHA).read().split()[0]
    got = sha(PREREG)
    assert got == want, "PREREG_STAGE2D.md does not match its recorded hash"
    return got


def run_jobs(phase, jobs, cap):
    os.makedirs(RAW, exist_ok=True)
    t0, start = time.monotonic(), utc()
    pending, running, res = list(jobs), {}, {}
    while pending or running:
        while pending and len(running) < WORKERS:
            name, a = pending.pop(0)
            fh = open(os.path.join(RAW, name + ".txt"), "w")
            running[name] = (subprocess.Popen(a, stdout=fh, stderr=subprocess.STDOUT), fh, time.monotonic(), utc())
        for name in list(running):
            p, fh, ts, st = running[name]
            if p.poll() is not None:
                fh.close()
                res[name] = (st, time.monotonic() - ts, p.returncode, False)
                del running[name]
        if time.monotonic() - t0 > cap:
            for name, (p, fh, ts, st) in running.items():
                p.kill(); p.wait(); fh.close()
                res[name] = (st, time.monotonic() - ts, p.returncode, True)
            running = {}
            for n, _ in pending:
                res[n] = (utc(), 0.0, "not-started", True)
            pending = []
        time.sleep(0.05)
    wall = time.monotonic() - t0
    for name, (st, w, ex, k) in res.items():
        log_timing(phase, name, st, w, ex, k)
    log_timing(phase, "__command__", start, wall, 0, False)
    return res, wall


def gate_time(proj, label):
    left = float(os.environ.get("B6D2D_LEFT_MIN", "0"))
    used = compute_used()
    if left < MIN_LEFT or used + proj > BUDGET_S:
        print("SKIP %s: left %.1f min, used %.1f s, projection %.1f s" % (label, left, used, proj))
        log_timing(label, "__skipped__", utc(), 0.0, "skipped", False, "left=%.1fmin used=%.1fs proj=%.1fs" %
                   (left, used, proj))
        return None
    return min(HARD_CAP_S, BUDGET_S - used)


# ------------------------------------------------------------------ phases with solves
def cmd_build():
    h = check_prereg()
    assert sha(SRC) == SRC_SHA, "solver copy changed"
    assert sha(ORIG_SRC) == ORIG_SHA, "original source changed"
    os.makedirs(os.path.dirname(BIN), exist_ok=True)
    st, t0 = utc(), time.monotonic()
    r = subprocess.run(["g++", "-O3", "-std=c++17", "-Wall", "-o", BIN, SRC])
    log_timing("build", "g++ -O3 -std=c++17 -Wall", st, time.monotonic() - t0, r.returncode, False,
               "prereg_sha256=%s solver_sha256=%s c2_driver_sha256=%s" % (h, SRC_SHA, sha(C2_DRIVER)))
    print("build exit", r.returncode, "prereg sha ok, solver sha ok")
    return r.returncode


def final_row(name):
    S1, rows, done = S2C.parse_raw(os.path.join(RAW, name + ".txt"))
    if not rows or not done:
        return None, S1
    return rows[-1], S1


def cmd_gate():
    check_prereg()
    left = float(os.environ.get("B6D2D_LEFT_MIN", "0"))
    if left < MIN_LEFT:
        print("SKIP gate: left %.1f min" % left); return 1
    jobs = [(jobname(GATE, k, R, bc), argv(GATE, k, R, bc)) for bc in ("two", "origin") for k, R in CELL]
    res, wall = run_jobs("gate", jobs, HARD_CAP_S)
    ref = {r["job"]: r for r in csv.DictReader(open(os.path.join(C2, "ck_rows.csv")))}
    out = [["job", "reference", "result", "n_fields_compared", "differing_fields"]]
    ok = True
    for name, _ in jobs:
        row, S1 = final_row(name)
        tgt = ref.get(name)
        if row is None or tgt is None or res[name][2] != 0:
            out.append([name, C2 + "/ck_rows.csv", "JOB-FAILED" if row is None else "MISSING", 0, ""]); ok = False
            continue
        fs = [f for f in CK_FIELDS if f != "wall_s"]
        diff = [f for f in fs if row[f] != tgt[f]]
        if S1[0] != tgt["S1_omega"] or S1[3] != tgt["S1_C_1d"]:
            diff.append("S1")
        ok &= not diff
        out.append([name, C2 + "/ck_rows.csv", "IDENTICAL" if not diff else "DIFF", len(fs) + 1, ";".join(diff)])
    out.append(["SUMMARY", "", "PASS" if ok and len(jobs) == 8 else "FAIL", "", "wall %.1fs" % wall])
    wcsv("gate.csv", out)
    print("GATE %s (wall %.1fs)" % ("PASS" if ok else "FAIL", wall))
    return 0 if gate_valid(os.path.join(OUT, "gate.csv"))[0] else 1  # r2 (F4): non-zero exit on FAIL


def gate_jobs():
    return [jobname(GATE, k, R, bc) for bc in ("two", "origin") for k, R in CELL]


def gate_valid(p):
    """r2 (review F4): the gate is certified only if gate.csv has the header, exactly the 8 expected comparison rows
    in order (each IDENTICAL against the stage-2c ck_rows.csv, 43 fields, no differing field) and exactly one
    SUMMARY row with PASS. Returns (ok, reason)."""
    if not os.path.exists(p):
        return False, "gate.csv missing"
    rows = list(csv.reader(open(p)))
    if not rows or rows[0] != ["job", "reference", "result", "n_fields_compared", "differing_fields"]:
        return False, "bad header"
    body = [r for r in rows[1:] if r and r[0] != "SUMMARY"]
    summ = [r for r in rows[1:] if r and r[0] == "SUMMARY"]
    if len(summ) != 1 or len(summ[0]) < 3 or summ[0][2] != "PASS":
        return False, "SUMMARY row absent, duplicated or not PASS"
    if [r[0] for r in body] != gate_jobs():
        return False, "comparison rows are not exactly the 8 expected jobs"
    bad = [r[0] for r in body if len(r) != 5 or r[1] != C2 + "/ck_rows.csv" or r[2] != "IDENTICAL" or
           r[3] != str(len(CK_FIELDS)) or r[4] != ""]
    if bad:
        return False, "comparison row(s) not IDENTICAL with %d fields: %s" % (len(CK_FIELDS), " ".join(bad))
    return True, "8/8 IDENTICAL, SUMMARY PASS"


def gate_passed():
    return gate_valid(os.path.join(OUT, "gate.csv"))[0]


def proj_cmd(t_p, gid, nsolves):
    return KAPPA * t_p * math.ceil(nsolves / 4) * (NN(gid) / NN(PILOT[0])) ** 1.5


def cmd_pilot():
    check_prereg()
    if not gate_passed():
        print("NO PILOT: reproduction gate not passed (stage UNCERTIFIED)"); return 1
    cap = gate_time(0.0, "pilot")
    if cap is None:
        return 1
    g, k, R, bc = PILOT
    n = jobname(g, k, R, bc)
    res, wall = run_jobs("pilot", [(n, argv(g, k, R, bc))], cap)
    row, _ = final_row(n)
    t_p = res[n][1]
    ok = row is not None and res[n][2] == 0 and row["converged"] == "1"
    T = sum(proj_cmd(t_p, g2, 7 if g2 == PILOT[0] else 8) for g2 in NEW)
    used = compute_used()
    dec = "GO" if (ok and T + used <= BUDGET_S) else ("PARTIAL-GO" if ok else "NO-GO (pilot failed)")
    wcsv("pilot.csv", [["utc", "pilot", "t_p_s", "pilot_ok", "iters", "T_proj_s", "used_s", "decision"],
                       [utc(), n, "%.3f" % t_p, int(bool(ok)), row["n"] if row else "", "%.1f" % T,
                        "%.1f" % used, dec]])
    print("PILOT t_p=%.2fs ok=%s T_proj=%.1fs used=%.1fs -> %s" % (t_p, ok, T, used, dec))


def cmd_ladder(gid):
    check_prereg()
    assert gid in NEW
    if not gate_passed():
        print("NO LADDER: reproduction gate not passed"); return 1
    p = list(csv.DictReader(open(os.path.join(OUT, "pilot.csv"))))[-1]
    if p["pilot_ok"] != "1":
        print("NO LADDER: pilot failed"); return 1
    t_p = float(p["t_p_s"])
    jobs = [(jobname(gid, k, R, bc), argv(gid, k, R, bc)) for bc in ("two", "origin") for k, R in CELL
            if (gid, k, R, bc) != PILOT]
    cap = gate_time(proj_cmd(t_p, gid, len(jobs)), "ladder_" + gid)
    if cap is None:
        return
    res, wall = run_jobs("ladder_" + gid, jobs, cap)
    print("LADDER %s %.1fs failed/killed: %s used %.1fs" % (gid, wall, [n for n, v in res.items() if v[2] != 0
                                                                       or v[3]], compute_used()))


def cmd_ckrows():
    rows = [["job", "bc", "tol", "done"] + CK_FIELDS + ["S1_omega", "S1_C_1d"]]
    for f in sorted(os.listdir(RAW)):
        S1, ck, done = S2C.parse_raw(os.path.join(RAW, f))
        job = f[:-4]
        _, _, bc, t = job.split("__")
        if not ck:
            rows.append([job, bc, t[3:], int(done)] + [""] * (len(CK_FIELDS) + 2)); continue
        rows.append([job, bc, t[3:], int(done)] + [ck[-1][k] for k in CK_FIELDS] + [S1[0], S1[3]])
    wcsv("ck_rows.csv", rows)
    print("ck_rows.csv: %d rows" % (len(rows) - 1))


# ------------------------------------------------------------------ derivation (no solve)
def _rb(th, Lr, Lz):
    s, c = math.sin(th), abs(math.cos(th))
    return min(Lr / s if s > 0 else 1e300, Lz / c if c > 0 else 1e300)


def _sphint(f, Lr, Lz, n=4000):
    """2 pi int_0^pi f(theta) dtheta, composite Simpson split at the box-corner angles."""
    thc = math.atan2(Lr, Lz)
    tot = 0.0
    for a, b in ((0.0, thc), (thc, math.pi - thc), (math.pi - thc, math.pi)):
        hh = (b - a) / n
        s = f(a) + f(b)
        for k in range(1, n):
            s += (4 if k % 2 else 2) * f(a + k * hh)
        tot += s * hh / 3.0
    return 2.0 * math.pi * tot


def a0_origin(R, Lr, Lz, C, n=4000):
    """Uniform-mode estimate a0 = I/K of the boundary-induced sigma shift under the origin-centred Robin condition,
    for the point-pair exterior field phi = C/r_A + C/r_B (PREREG_STAGE2D sec. 8, eq. D4)."""
    def fI(th):
        r = _rb(th, Lr, Lz); x, z = r * math.sin(th), r * math.cos(th)
        return r * (C / math.hypot(x, z + R / 2) + C / math.hypot(x, z - R / 2) - 2 * C / r) * math.sin(th)
    K = _sphint(lambda th: _rb(th, Lr, Lz) * math.sin(th), Lr, Lz, n)
    return _sphint(fI, Lr, Lz, n) / K


def derive_rows(C, dC, Fabs, n=4000):
    """Predicted X3 excess terms (pp) per s: tail-charge term T (both conditions) and origin-BC term B_or."""
    rows = []
    for s in SS + [2.0, 4.0]:
        Lr, Lz = 64.0 * s, 80.0 * s
        da = (a0_origin(R0L + 1, Lr, Lz, C, n) - a0_origin(R0L - 1, Lr, Lz, C, n)) / 2.0
        B = 100 * 4 * math.pi * C * da / Fabs
        T = 100 * 4 * math.pi * C * dC / (Lr * Lr * Fabs)
        rows.append((s, T, B))
    return rows


def derive_inputs():
    """C_1d, dC = C_tot(two,R0=24)/2 - C_1d and |F_corr| from the committed stage-2c S125_H25 rows (read only)."""
    out = {}
    for r in csv.DictReader(open(os.path.join(C2, "ck_rows.csv"))):
        if r["id"] == GATE and r["kind"] == "two" and float(r["R"]) == 24.0 and r["tol"] == "1e-11":
            C = float(r["S1_C_1d"])
            out[r["bc"]] = (C, float(r["C_tot"]) / 2 - C, abs(float(r["F_ext"])))
    return out


def cmd_derive():
    inp = derive_inputs()
    rows = [["bc", "s", "T_tail_pp", "B_bc_pp", "total_pp", "note"]]
    L = []
    for bc in ("two", "origin"):
        C, dC, Fabs = inp[bc]
        dr = derive_rows(C, dC, Fabs)
        for s, T, B in dr:
            b = B if bc == "origin" else 0.0
            rows.append([bc, "%g" % s, "%.6f" % T, "%.6f" % b, "%.6f" % (T + b),
                         "C=%.9f dC=%.6e |F|=%.6e" % (C, dC, Fabs)])
        tot = {s: T + (B if bc == "origin" else 0.0) for s, T, B in dr}
        q = S2C.order_p(tot[1.0], tot[1.25], tot[1.5], 1.0, 0.8, 1.0 / 1.5)
        L.append("%s: predicted effective three-point q on s=(1,1.25,1.5): %s" % (bc, "none" if q is None else "%.4f" % q))
        rows.append([bc, "q_eff", "", "", "" if q is None else "%.4f" % q, "three-point order of total_pp"])
    # Numerical-quadrature control: n doubled must not change B at s=1 by more than 1e-6 pp.
    C, dC, Fabs = inp["origin"]
    b1, b2 = derive_rows(C, dC, Fabs, 4000)[0][2], derive_rows(C, dC, Fabs, 8000)[0][2]
    rows.append(["origin", "quad_check", "", "%.3e" % abs(b1 - b2), "", "|B(n=4000)-B(n=8000)| at s=1, pp"])
    wcsv("derivation.csv", rows)
    for r in rows:
        print(",".join(str(x) for x in r))
    print("\n".join(L))


# ------------------------------------------------------------------ analysis
def new_get(bc, src):
    """Final-checkpoint rows of stage-2d solves, read from ONE explicit source directory (no fallback; review F3)."""
    idx = {}
    for r in csv.DictReader(open(os.path.join(src, "ck_rows.csv"))):
        if r["done"] == "1" and r["kind"]:
            idx[(r["id"], r["kind"], float(r["R"]), r["bc"])] = r
    return lambda gid, kind, R: idx.get((gid, kind, float(R), bc))


ANALYZE_INPUTS = ("gate.csv", "ck_rows.csv", "timing.csv", "derivation.csv")


def cmd_analyze(archive=False):
    """Fresh-run mode (default): every stage-2d input is read from B6D2D_OUT (the current run) and must exist there;
    missing stage-2d cells are labelled NOT-RUN (operational); a failed gate or control returns exit status 1.
    Archive mode (--archive): every stage-2d input is read from the committed data/lab/b6d/stage2d CSVs, to reproduce
    the committed outputs. The imported scoring functions are identical in both modes (revision r1, review F3)."""
    src = COMMITTED if archive else OUT
    miss = [f for f in ANALYZE_INPUTS if not os.path.exists(os.path.join(src, f))]
    if miss:
        print("ANALYZE ABORTED (%s mode): missing input(s) %s in %s -- nothing scored (operational)" %
              ("archive" if archive else "fresh-run", ",".join(miss), src))
        return 3
    print("analyze mode: %s; stage-2d inputs from %s" % ("ARCHIVE (committed CSVs)" if archive else "FRESH-RUN", src))
    notrun = []
    L = ["B6d stage 2d summary (PREREG_STAGE2D.md governs; section-7 rule imported from stage 2c unchanged). "
         "Fractions unless 'pp' (= 100 x fraction)."]
    _, om, C = S2C.csv_get(S2C.REF_TC)
    trow = list(csv.reader(open(os.path.join(C2, "tolerance.csv"))))
    ualg = float(next(r[8] for r in trow if r[0] == "SUMMARY"))
    L.append("u_alg (committed stage-2c tolerance proxy) = %.3e" % ualg)
    gp, gwhy = gate_valid(os.path.join(src, "gate.csv"))  # r2 (F4): all 8 rows + SUMMARY, not SUMMARY alone
    if not gp:
        print("gate not certified: %s" % gwhy)
    L.append("Reproduction gate (S125_H25, 8 solves, string identity vs stage-2c ck_rows.csv): %s" %
             ("PASS" if gp else "FAIL"))
    # ladder: six committed stage-2c rows + three new grids from stage-2d ck_rows
    lrows = [["grid", "s", "h", "bc", "source", "conv", "iters_max", "X1", "X2", "X3", "Fcorr", "D1", "FN"]]
    tabs = {k: {"two": {}, "origin": {}} for k in ("X1", "X2", "X3")}
    c2 = {(r["grid"], r["bc"]): r for r in csv.DictReader(open(os.path.join(C2, "ladder.csv")))}
    for s in SS:
        for h in HS:
            gid = S2C.gname(s, h)
            for bc in ("two", "origin"):
                if gid in NEW:
                    q = S2C.Xcell(new_get(bc, src), om, C, gid, R0L) if gp else None
                    if q is None:
                        notrun.append("%s/%s" % (gid, bc))
                        lrows.append([gid, s, h, bc, "stage2d", "", "", "", "", "", "", "", ""])
                        for k in tabs:
                            tabs[k][bc][(s, h)] = None
                        continue
                    for k in tabs:
                        tabs[k][bc][(s, h)] = q[k] if q["conv"] else None
                    if not q["conv"]:  # r2 (review F2): an unconverged solve is an operational shortfall
                        notrun.append("%s/%s:NOT-CONVERGED" % (gid, bc))
                    lrows.append([gid, s, h, bc, "stage2d", int(q["conv"]), q["iters"]] +
                                 ["%.10f" % q[k] for k in ("X1", "X2", "X3")] +
                                 ["%.10e" % q[k] for k in ("Fcorr", "D1", "FN")])
                else:
                    r = c2[(gid, bc)]
                    ok = r["conv"] == "1"
                    for k in tabs:
                        tabs[k][bc][(s, h)] = float(r[k]) if ok else None
                    if not ok:  # r2: same operational treatment for a reused stage-2c cell (none in the archive)
                        notrun.append("%s/%s:NOT-CONVERGED(stage2c)" % (gid, bc))
                    lrows.append([gid, s, h, bc, "stage2c"] + [r[k] for k in ("conv", "iters_max", "X1", "X2", "X3",
                                                                              "Fcorr", "D1", "FN")])
    wcsv("ladder.csv", lrows)
    crow, cok = S2C.control()
    wcsv("control.csv", crow)
    same = open(os.path.join(OUT, "control.csv"), "rb").read() == open(os.path.join(C2, "control.csv"), "rb").read()
    L.append("Discriminating control C1-C4 (imported stage-2c code): %s; byte-identical to committed stage-2c "
             "control.csv: %s" % ("PASS" if cok else "FAIL", "YES" if same else "NO"))
    rt, ro = S2C.extrapolate(tabs["X3"]["two"], ualg), S2C.extrapolate(tabs["X3"]["origin"], ualg)
    lim, bcv, vt, vo, ratio = S2C.verdicts(rt, ro)
    certified = cok and same and gp
    if not certified:
        lim, bcv = "UNCERTIFIED (" + lim + ")", "UNCERTIFIED (" + bcv + ")"
        vt, vo = "UNCERTIFIED (" + vt + ")", "UNCERTIFIED (" + vo + ")"
    erows = [["quantity", "bc", "step", "admissible", "x_inf", "u", "order", "note"]]

    def dump(q, bc, r):
        for s in SS:
            t = r.get("h_s%g" % s)
            if t:
                erows.append([q, bc, "h@s=%g" % s, int(t[0]), "" if t[1] is None else "%.10f" % t[1],
                              "" if t[2] is None else "%.3e" % t[2], "" if t[3] is None else "%.4f" % t[3], t[4]])
        t = r.get("L")
        if t:
            erows.append([q, bc, "L", int(t[0]), "" if t[1] is None else "%.10f" % t[1],
                          "" if t[2] is None else "%.3e" % t[2], "" if t[3] is None else "%.4f" % t[3], t[4]])
        erows.append([q, bc, "RESULT", int(r["ok"]), "" if r["xinf"] is None else "%.10f" % r["xinf"],
                      "" if r["U"] is None else "%.3e" % r["U"], "",
                      ";".join(r["notes"]) + ("" if r["ok"] or "fallback" not in r else
                                              "fallback S150_H16=%.10f span=%.3e" % r["fallback"])])
    dump("X3", "two", rt); dump("X3", "origin", ro)
    desc = {}
    for k in ("X1", "X2"):
        for bc in ("two", "origin"):
            desc[(k, bc)] = S2C.extrapolate(tabs[k][bc], 0.0)
            dump(k + "(descriptive)", bc, desc[(k, bc)])
    erows.append(["VERDICT", "limit", lim, "", "", "", "", "tc:%s or:%s" % (vt, vo)])
    erows.append(["VERDICT", "bc", bcv, "", "", "", "", "" if ratio is None else "|d|/(U_tc+U_or)=%.3f" % ratio])
    wcsv("extrapolation.csv", erows)
    for bc, r, v in (("tc", rt, vt), ("or", ro, vo)):
        ps = ["s=%g:%s" % (s, "flat" if r.get("h_s%g" % s, (0,) * 5)[4] == "flat" else
                           ("%.4f" % r["h_s%g" % s][3] if r.get("h_s%g" % s) and r["h_s%g" % s][3] is not None
                            else "n/a")) for s in SS]
        qq = r.get("L")
        qs = "n/a" if not qq else ("flat" if qq[4] == "flat" else ("%.4f" % qq[3] if qq[3] is not None else
                                                                    "none (%s)" % qq[4]))
        if r["ok"]:
            L.append("X3 limit %s: x_inf = %.10f, x_inf-1 = %+.4f pp, U = %.4f pp (max u_h %.4f, u_L %.4f, u_alg %.2e) "
                     "p: %s q: %s -> %s" % (bc, r["xinf"], 100 * (r["xinf"] - 1), 100 * r["U"], 100 * r["uh"],
                                            100 * r["uL"], 100 * ualg, " ".join(ps), qs, v))
        else:
            fb = r.get("fallback")
            L.append("X3 limit %s: NOT-EXTRAPOLABLE %s p: %s q: %s%s" % (bc, r["notes"], " ".join(ps), qs, "" if not fb
                     else " | fallback S150_H16 X3-1 = %+.4f pp, span %.4f pp (descriptive)" %
                     (100 * (fb[0] - 1), 100 * fb[1])))
    L.append("VERDICT X3 limit: %s" % lim)
    if notrun:  # printed only when a stage-2d cell is missing; absent from the committed (complete) summary
        L.append("OPERATIONAL: ladder cells NOT-RUN, missing or NOT-CONVERGED (%s)%s; any verdict above is operational "
                 "and is not evidence about the limit" % (" ".join(notrun), "" if gp else " because the gate FAILED"))
    L.append("VERDICT BC comparison: %s%s" % (bcv, "" if ratio is None else " (|d|/(U_tc+U_or) = %.3f)" % ratio))
    for (k, bc), r in sorted(desc.items()):
        L.append("descriptive %s %s: %s" % (k, bc, ("x_inf-1 = %+.4f pp, U = %.4f pp" % (100 * (r["xinf"] - 1),
                                                                                     100 * r["U"])) if r["ok"] else
                                             "not extrapolable by the section-7 rule (%s)" %
                                             ";".join(n for n in r["notes"]) if r["notes"] else
                                             "not extrapolable by the section-7 rule (inadmissible step)"))
    L.append("Per-grid 100(X3^tc - X3^or) pp (descriptive):")
    for h in HS:
        L.append("  h=%.2f: " % h + "  ".join(
            "s=%g:%s" % (s, "%+.4f" % (100 * (tabs["X3"]["two"][(s, h)] - tabs["X3"]["origin"][(s, h)]))
                         if tabs["X3"]["two"].get((s, h)) is not None and tabs["X3"]["origin"].get((s, h)) is not None
                         else "n/a") for s in SS))
    L.append("Per-grid 100(X3-1) pp:  tc | or")
    for s in SS:
        L.append("  s=%g: " % s + "  ".join("h=%.2f: %s | %s" % (h, *[("%+.4f" % (100 * (tabs["X3"][bc][(s, h)] - 1)))
                 if tabs["X3"][bc].get((s, h)) is not None else "n/a" for bc in ("two", "origin")]) for h in HS))
    # descriptive q comparison (PREREG_STAGE2D sec. 9), no verdict
    drow = list(csv.reader(open(os.path.join(src, "derivation.csv"))))
    qpred = {r[0]: r[4] for r in drow if len(r) > 1 and r[1] == "q_eff"}
    for bc, r in (("two", rt), ("origin", ro)):
        qq = r.get("L")
        qf = qq[3] if qq and qq[3] is not None else None
        qp = float(qpred[bc]) if qpred.get(bc) else None
        lab = "n/a" if qf is None or qp is None else ("within 0.5" if abs(qf - qp) <= 0.5 else "not within 0.5")
        L.append("q comparison (descriptive, non-binding) %s: fitted q = %s; historical pre-registered prediction "
                 "(PREREG_STAGE2D sec. 8, superseded in part by REPORT_STAGE2D sec. 6.3): effective q = %s, leading "
                 "order 2 only if the limiting charge mismatch C'_inf - C_1d is nonzero (premise N2, open), "
                 "BC-specific order %s -> %s" % (
                     bc, "n/a" if qf is None else "%.4f" % qf, "n/a" if qp is None else "%.4f" % qp,
                     "3 (superseded; r2: O(L^-4) under premise N4)" if bc == "origin" else
                     ">=3, amplitude not fixed (induced moments)", lab))
    # descriptive: predicted vs observed tc-or difference at the h-extrapolated level
    if rt.get("h_s1") and ro.get("h_s1"):
        pred = {float(r[1]): float(r[3]) for r in drow if len(r) > 3 and r[0] == "origin" and r[1] not in
                ("q_eff", "quad_check")}
        parts = []
        for s in SS:
            a, b = rt.get("h_s%g" % s), ro.get("h_s%g" % s)
            if a and b and a[0] and b[0]:
                parts.append("s=%g: observed %+.4f, predicted %+.4f" % (s, 100 * (b[1] - a[1]), pred[s]))
        L.append("h-extrapolated 100(X3^or - X3^tc) pp vs pre-registered origin-BC term B_or (diagnostic of the "
                 "superseded uniform-mode approximation, descriptive): " +
                 "; ".join(parts))
    used = sum(float(r["wall_s"]) for r in csv.DictReader(open(os.path.join(src, "timing.csv")))
               if r["job"] == "__command__")
    L.append("Solve wall time used (gate + pilot + ladder commands): %.1f s of %.0f s" % (used, BUDGET_S))
    open(os.path.join(OUT, "summary.txt"), "w", newline="\n").write("\n".join(L) + "\n")
    print("\n".join(L))
    if not certified:
        print("ANALYZE STATUS: FAIL (gate %s, control %s, control byte-identical %s) -> stage UNCERTIFIED" %
              ("PASS" if gp else "FAIL", "PASS" if cok else "FAIL", "YES" if same else "NO"))
        return 1
    if notrun:
        print("ANALYZE STATUS: INCOMPLETE (operational: %s)" % " ".join(notrun))
        return 4
    return 0


# ------------------------------------------------------------------ revision r1: dated correction (NOT pre-registered)
def _c2row(bc, R):
    for r in csv.DictReader(open(os.path.join(C2, "ck_rows.csv"))):
        if r["id"] == GATE and r["kind"] == "two" and float(r["R"]) == R and r["tol"] == "1e-11" and r["bc"] == bc:
            return r
    raise KeyError((bc, R))


def cmd_correct():
    """Review r1 (findings F1, F2). Post-review correction of PREREG_STAGE2D sec. 8; the frozen numbers in
    derivation.csv are kept as the historical pre-registered record. Inputs (all read only): committed stage-2c
    S125_H25 rows (C_tot, F_ext, F_raw at R=23,24,25), the frozen a0_origin quadrature, and the X3 limits and
    h-extrapolated values in B6D2D_OUT/extrapolation.csv (run analyze first). Writes derivation_correction.csv.
      origin BC term, first order in the uniform-mode response e = a0(R) sigma_inf near the sources:
        dD1 = -[4 pi C'(25) a0(25) - 4 pi C'(23) a0(23)]/2   (a0 evaluated with C'(R) = C_tot(R)/2)
        dF  = 2 a0(24) F_raw(24)                              (sigma-dependent midplane stress rescaled by (1+a0)^2)
        dX3 = dD1/F_corr - X3 dF/F_corr                       (numerator term + force-response term)
      tail term, full first-order coefficient: dX3 = X3inf * 2 pi (C'^2 - C^2) / (Lr^2 |F|), C = C_1d."""
    p = os.path.join(OUT, "extrapolation.csv")
    if not os.path.exists(p):
        print("CORRECT ABORTED: %s missing (run analyze first)" % p); return 3
    ex = {(r["quantity"], r["bc"], r["step"]): r for r in csv.DictReader(open(p))}
    rows = [["bc", "s", "term", "value_pp", "note"]]
    obs = {}
    for bc in ("two", "origin"):
        xinf = float(ex[("X3", bc, "RESULT")]["x_inf"])
        obs[bc] = {s: float(ex[("X3", bc, "h@s=%g" % s)]["x_inf"]) for s in SS}
        r23, r24, r25 = _c2row(bc, 23.0), _c2row(bc, 24.0), _c2row(bc, 25.0)
        C = float(r24["S1_C_1d"])
        Cp = {R: float(r["C_tot"]) / 2 for R, r in ((23.0, r23), (24.0, r24), (25.0, r25))}
        Fc, Fr = float(r24["F_ext"]), float(r24["F_raw"])
        X3c = None
        for s in SS + [2.0, 4.0]:
            Lr, Lz = 64.0 * s, 80.0 * s
            T_lin = 100 * 4 * math.pi * C * (Cp[24.0] - C) / (Lr * Lr * abs(Fc))
            T_full = 100 * xinf * 2 * math.pi * (Cp[24.0] ** 2 - C * C) / (Lr * Lr * abs(Fc))
            rows.append([bc, "%g" % s, "T_tail_linearized_prereg", "%.6f" % T_lin, "4 pi C dC/(Lr^2|F|), X3->1"])
            rows.append([bc, "%g" % s, "T_tail_full_first_order", "%.6f" % T_full,
                         "X3inf*2pi(C'^2-C^2)/(Lr^2|F|), X3inf=%.10f, C'=%.9f (S125_H25 R=24)" % (xinf, Cp[24.0])])
            if bc != "origin":
                continue
            a = {R: a0_origin(R, Lr, Lz, Cp[R]) for R in (23.0, 24.0, 25.0)}
            dD1 = -(4 * math.pi * Cp[25.0] * a[25.0] - 4 * math.pi * Cp[23.0] * a[23.0]) / 2.0
            num = 100 * dD1 / Fc
            frc = -100 * xinf * 2 * a[24.0] * Fr / Fc  # X3 -> X3inf at first order
            rows.append([bc, "%g" % s, "a0_uniform_mode_R24", "%.6e" % a[24.0], "fraction (not pp); a0_origin(24,C')"])
            rows.append([bc, "%g" % s, "B_numerator_term", "%.6f" % num, "dD1/F_corr with C'(R) a0(R) difference"])
            rows.append([bc, "%g" % s, "B_force_response_term", "%.6f" % frc, "-X3 2 a0 F_raw/F_corr"])
            rows.append([bc, "%g" % s, "B_corrected_total", "%.6f" % (num + frc), "numerator + force response"])
            if s in SS:
                gap = 100 * (obs["origin"][s] - obs["two"][s])
                rows.append([bc, "%g" % s, "observed_gap_or_minus_tc", "%.6f" % gap,
                             "h-extrapolated, from extrapolation.csv (descriptive)"])
    # tc magnitude comparison (descriptive): full tail term vs fitted tc excess x_h(s) - x_c
    xt = float(ex[("X3", "two", "RESULT")]["x_inf"])
    for s in SS:
        T_full = [float(r[3]) for r in rows[1:] if r[0] == "two" and r[1] == "%g" % s and
                  r[2] == "T_tail_full_first_order"][0]
        exc = 100 * (obs["two"][s] - xt)
        rows.append(["two", "%g" % s, "fitted_tc_excess", "%.6f" % exc, "x_h_inf(s) - x_c_inf, pp (fitted)"])
        rows.append(["two", "%g" % s, "magnitude_ratio_T_full_over_excess", "%.4f" % (T_full / exc),
                     "descriptive magnitude comparison, not an attribution"])
    # effective three-point orders of the corrected origin prediction (descriptive)
    tot = {}
    for s in SS:
        g = lambda name: [float(r[3]) for r in rows[1:] if r[0] == "origin" and r[1] == "%g" % s and r[2] == name][0]
        tot[s] = g("B_corrected_total") + g("T_tail_full_first_order")
    q = S2C.order_p(tot[1.0], tot[1.25], tot[1.5], 1.0, 0.8, 1.0 / 1.5)
    rows.append(["origin", "q_eff", "corrected_total_three_point_order", "" if q is None else "%.4f" % q,
                 "B_corrected_total + T_tail_full on s=(1,1.25,1.5)"])
    gap = {s: 100 * (obs["origin"][s] - obs["two"][s]) for s in SS}
    qg = S2C.order_p(gap[1.0], gap[1.25], gap[1.5], 1.0, 0.8, 1.0 / 1.5)
    rows.append(["origin-two", "q_obs", "observed_gap_three_point_order", "" if qg is None else "%.4f" % qg,
                 "order_p of h-extrapolated 100(X3^or-X3^tc) on s=(1,1.25,1.5) (descriptive)"])
    # premise P8 check (descriptive): point-pair midplane force 4 pi C'^2/R^2 vs |F_corr| at S125_H25, R=24
    for bc in ("two", "origin"):
        r = _c2row(bc, 24.0)
        Cp, Fc = float(r["C_tot"]) / 2, abs(float(r["F_ext"]))
        pp = 4 * math.pi * Cp * Cp / 24.0 ** 2
        rows.append([bc, "1", "point_pair_force_over_Fcorr", "%.6f" % (pp / Fc),
                     "4 pi C'^2/R^2 / |F_corr| at S125_H25 R=24 (fraction, not pp)"])
    wcsv("derivation_correction.csv", rows)
    for r in rows:
        print(",".join(str(x) for x in r))
    return 0


# ------------------------------------------------------------------ revision r2: weighted Robin flux identity check
def _robin_flux(Lr, Lz, f, gradf, Phi, gradPhi, n):
    """Composite-midpoint surface integrals over the closed cylinder |z|<=Lz, rho<=Lr of G = d_n f + kappa f with
    kappa = -d_n Phi / Phi (so that B Phi = 0). Returns (unweighted int G dS, weighted int Phi G dS)."""
    U = W = 0.0
    dz = 2 * Lz / n
    for k in range(n):  # lateral face, n = (1,0,0) at azimuth 0 (axisymmetric integrands)
        x, z = Lr, -Lz + (k + 0.5) * dz
        P, dP = Phi(x, z), gradPhi(x, z)[0]
        G = gradf(x, z)[0] - (dP / P) * f(x, z)
        U += G * 2 * math.pi * Lr * dz
        W += P * G * 2 * math.pi * Lr * dz
    dr = Lr / n
    for sgn in (1.0, -1.0):  # end caps, n = (0,0,sgn)
        for k in range(n):
            x, z = (k + 0.5) * dr, sgn * Lz
            P, dP = Phi(x, z), sgn * gradPhi(x, z)[1]
            G = sgn * gradf(x, z)[1] - (dP / P) * f(x, z)
            U += G * 2 * math.pi * x * dr
            W += P * G * 2 * math.pi * x * dr
    return U, W


def _pt(a):
    """1/|x - a e_z| and its (rho, z) gradient."""
    return (lambda x, z: 1.0 / math.hypot(x, z - a),
            lambda x, z: (-x / math.hypot(x, z - a) ** 3, -(z - a) / math.hypot(x, z - a) ** 3))


def _quad():
    """Axial quadrupole P2(cos th)/r^3 = (2 z^2 - x^2)/(2 r^5) and its (rho, z) gradient."""
    def f(x, z):
        r2 = x * x + z * z
        return (2 * z * z - x * x) / (2 * r2 ** 2.5)

    def g(x, z):
        r2 = x * x + z * z
        return ((-2 * x) / (2 * r2 ** 2.5) - 5 * x * (2 * z * z - x * x) / (2 * r2 ** 3.5),
                (4 * z) / (2 * r2 ** 2.5) - 5 * z * (2 * z * z - x * x) / (2 * r2 ** 3.5))
    return f, g


def cmd_flux():
    """Review r2 (finding F1 of t1212-65899e). Quadrature check, no solve: for both computational Robin conditions
    (kappa = -d_n Phi/Phi with Phi = 1/r or Phi = 1/r_A + 1/r_B), the Phi-WEIGHTED flux of the Robin residual of any
    exterior-harmonic field vanishes (Green's second identity on the exterior), while the UNWEIGHTED flux, which the
    r0/r1 uniform-mode estimate a0 = I/K was built on, does not. Box (Lr, Lz) = s (64, 80) at s = 1, R0 = 24."""
    Lr, Lz, a = 64.0, 80.0, R0L / 2.0
    o1, go1 = _pt(0.0)
    pA, gA = _pt(a)
    pB, gB = _pt(-a)
    Ptc = lambda x, z: pA(x, z) + pB(x, z)
    gtc = lambda x, z: tuple(u + v for u, v in zip(gA(x, z), gB(x, z)))
    q, gq = _quad()
    pair, gpair = Ptc, gtc  # point pair, unit charge per centre
    cases = [("origin", "quadrupole P2/r^3", q, gq, o1, go1),
             ("origin", "point pair 1/r_A+1/r_B (R=24)", pair, gpair, o1, go1),
             ("two", "monopole 1/r (origin)", o1, go1, Ptc, gtc),
             ("two", "quadrupole P2/r^3", q, gq, Ptc, gtc)]
    rows = [["bc", "test_field", "n_panels", "unweighted_int_G_dS", "weighted_int_Phi_G_dS", "weighted_over_unweighted"]]
    for bc, name, f, g, P, gP in cases:
        for n in (250, 1000, 4000):
            U, W = _robin_flux(Lr, Lz, f, g, P, gP, n)
            rows.append([bc, name, n, "%.6e" % U, "%.3e" % W, "%.3e" % (W / U)])
    wcsv("flux_check.csv", rows)
    for r in rows:
        print(",".join(str(x) for x in r))
    return 0


MANIFEST_EXTRA = ["research/track-b/B6d-two-body-solver-control/PREREG_STAGE2D.md",
                  "research/track-b/B6d-two-body-solver-control/PREREG_STAGE2D.sha256.txt",
                  "sim/lab/b6d/stage2d/run_stage2d.py", "sim/lab/b6d/stage2d/fresh_controls.py"]


def cmd_sums():
    """r2: paths are repository-root-relative, so `shasum -a 256 -c data/lab/b6d/stage2d/SHA256SUMS.txt` verifies
    from the repository root. Run with B6D2D_OUT at its default."""
    files = ["gate.csv", "pilot.csv", "ck_rows.csv", "ladder.csv", "extrapolation.csv", "control.csv",
             "derivation.csv", "derivation_correction.csv", "flux_check.csv", "fresh_controls.csv", "timing.csv",
             "summary.txt"]
    paths = [os.path.join(OUT, f) for f in files if os.path.exists(os.path.join(OUT, f))] + MANIFEST_EXTRA
    with open(os.path.join(OUT, "SHA256SUMS.txt"), "w", newline="\n") as f:
        for p in paths:
            f.write("%s  %s\n" % (sha(p), os.path.relpath(p, ROOT)))
    print(open(os.path.join(OUT, "SHA256SUMS.txt")).read())


def main(a):
    os.makedirs(OUT, exist_ok=True)
    ph = a[1] if len(a) > 1 else ""
    if ph == "ladder":
        return cmd_ladder(a[2])
    if ph == "analyze":
        if a[2:] not in ([], ["--archive"]):
            print(__doc__); return 2
        return cmd_analyze(archive=a[2:] == ["--archive"])
    f = {"build": cmd_build, "gate": cmd_gate, "pilot": cmd_pilot, "ckrows": cmd_ckrows, "derive": cmd_derive,
         "correct": cmd_correct, "flux": cmd_flux, "sums": cmd_sums}.get(ph)
    if f is None:
        print(__doc__); return 2
    return f()


if __name__ == "__main__":
    sys.exit(main(sys.argv) or 0)
