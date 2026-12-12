#!/usr/bin/env python3
"""B6d stage 2c driver: joint (L,h) ladder of X3 at R0=24 under two exterior conditions, tolerance proxy,
reproduction check and re-scoring of the B6c tests under the two-centre condition.

Implements research/track-b/B6d-two-body-solver-control/PREREG_STAGE2C.md (that file governs).
Standard library only. Run from the repository root:  python3 -I sim/lab/b6d/stage2c/run_stage2c.py <phase>
Phases: build | manifest | repro | pilot | tol | ladder <grid> | analyze | sums
        revision r1: rerun <tol_G_ref|S150_H25> | ckrows | rerun-check
"""
import csv
import datetime
import hashlib
import math
import os
import subprocess
import sys
import time

ROOT = os.getcwd()
SCR = os.path.join(os.environ.get("LAB_SCRATCH", os.path.join(ROOT, "data/lab/scratch")), "b6d2c")
RAW = os.path.join(SCR, "raw")
BIN = os.path.join(SCR, "bin", "e7bc2")
SRC = "sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp"
SRC_SHA = "6e55f910612c57df760b8f38812a2cd655e3d535ba852d752f883a68392f72f5"
ORIG_SRC = "sim/lab/b6d/e7_two_body_b6d.cpp"
ORIG_SHA = "2f876b865049b993cee92ae9d850b0e8b1166885ff6dd5d979a71a28b558b4a4"
OUT = os.environ.get("B6D2C_OUT", "data/lab/b6d/stage2c")
REF_OR = "data/lab/b6d/stage2/ladder.csv"
REF_TC = "data/lab/b6d/stage2b/ladder.csv"
MANIFEST = "data/lab/b6d/stage2b/SHA256SUMS.txt"
TOL, NREF, CKPTS = 1e-11, 1_000_000, [5000, 1_000_000]
TOL2, NTOL2, CKPTS2 = 1e-13, 400_000, [5000, 400_000]
WORKERS, HARD_CAP_S, BUDGET_S, KAPPA = 4, 540.0, 1500.0, 1.5
CK_FIELDS = ["cap", "kind", "id", "Lrho", "Lz_req", "h", "Nr", "Nz", "Lz_eff", "Lr", "z_mid", "R", "zA", "zB",
             "E_tot", "Q_tot", "Omega_tot", "F_ext", "C_tot", "F_raw", "F_tail", "E_psi_kin", "E_psi_grad",
             "E_int_pot", "E_sig_exact", "sbgA", "sbgB", "w_ref", "solver_iters", "solver_res", "solver_conv",
             "wall_s", "n", "max_update", "converged", "rho1", "rho2", "M", "res_max", "res_l2", "res_jac_max",
             "sigma_err_est", "w_sor"]
OLD = {  # stage-2a/2b grid ids: (Lrho, Lz, h)
    "G_ref": (64.0, 80.0, 0.25), "G_h32": (64.0, 80.0, 0.32), "G_h16": (64.0, 80.0, 0.16),
    "G_r80": (80.0, 80.0, 0.25), "G_r52": (52.0, 80.0, 0.25), "G_z60": (64.0, 60.0, 0.25)}
SS, HS = [1.0, 1.25, 1.5], [0.25, 0.20, 0.16]


def gname(s, h):
    return "S%d_H%d" % (round(100 * s), round(100 * h))


LADDER = {}
for _s in SS:
    for _h in HS:
        LADDER[gname(_s, _h)] = (64.0 * _s, 80.0 * _s, _h)
ALIAS = {"S100_H25": "G_ref", "S100_H16": "G_h16"}  # s=1 ladder points come from the reproduction runs
ALLG = dict(OLD)
ALLG.update(LADDER)
R0L = 24
CELL = [("single0", 0.0), ("two", 23.0), ("two", 24.0), ("two", 25.0)]
ORDER = ["S100_H20", "S125_H25", "S125_H20", "S150_H25", "S125_H16", "S150_H20", "S150_H16"]
PILOT = ("S150_H16", "two", 25.0, "two")
REPRO_TC = [("G_ref", 24), ("G_h16", 24), ("G_r80", 24), ("G_r52", 36)]
REPRO_OR = [("G_ref", 24), ("G_h16", 24)]
TIMING = os.path.join(OUT, "timing.csv")
BOUND3 = 1.9


def utc():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def NN(gid):
    Lr, Lz, h = ALLG[gid]
    return round(Lr / h) * (round(2 * Lz / h) + 1)


def log_timing(phase, job, start, wall, ex, killed):
    new = not os.path.exists(TIMING)
    with open(TIMING, "a", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        if new:
            w.writerow(["phase", "job", "start_utc", "wall_s", "exit", "killed"])
        w.writerow([phase, job, start, "%.3f" % wall, ex, killed])


def compute_used(prefix=None):
    path = TIMING if os.path.exists(TIMING) else os.path.join("data/lab/b6d/stage2c", "timing.csv")
    if not os.path.exists(path):
        return 0.0
    return sum(float(r["wall_s"]) for r in csv.DictReader(open(path)) if r["job"] == "__command__" and
               (prefix is None or r["phase"].startswith(prefix)))


def jobname(gid, kind, R, bc, tol=TOL):
    return "%s__%s_%g__%s__tol%g" % (gid, kind, R, bc, tol)


def argv(gid, kind, R, bc, tol=TOL):
    Lr, Lz, h = ALLG[gid]
    n, ck = (NREF, CKPTS) if tol == TOL else (NTOL2, CKPTS2)
    return [BIN, "one", gid, "%g" % Lr, "%g" % Lz, "%g" % h, kind, "%g" % R, str(n), "%g" % tol,
            ",".join(str(c) for c in ck), "bc=" + bc]


def run_jobs(phase, jobs, cap=HARD_CAP_S, rawdir=None):
    rawdir = rawdir or RAW
    os.makedirs(rawdir, exist_ok=True)
    t0, start = time.monotonic(), utc()
    pending, running, res = list(jobs), {}, {}
    while pending or running:
        while pending and len(running) < WORKERS:
            name, a = pending.pop(0)
            fh = open(os.path.join(rawdir, name + ".txt"), "w")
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


def parse_raw(path):
    S1, rows, done = None, [], False
    if not os.path.exists(path):
        return S1, rows, done
    for line in open(path):
        line = line.rstrip("\n")
        if line.startswith("S1,"):
            S1 = line.split(",")[1:]
        elif line.startswith("CK,"):
            vals = line.split(",")[1:]
            assert len(vals) == len(CK_FIELDS), path
            rows.append(dict(zip(CK_FIELDS, vals)))
        elif line.startswith("DONE,"):
            done = True
    return S1, rows, done


def wcsv(name, rows):
    with open(os.path.join(OUT, name), "w", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows(rows)


# ------------------------------------------------------------------ phases with solves
def cmd_build():
    assert sha(SRC) == SRC_SHA, "solver copy changed"
    assert sha(ORIG_SRC) == ORIG_SHA, "original source changed"
    os.makedirs(os.path.dirname(BIN), exist_ok=True)
    r = subprocess.run(["g++", "-O3", "-std=c++17", "-Wall", "-o", BIN, SRC])
    print("build exit", r.returncode, "src sha ok")
    return r.returncode


def cmd_manifest():
    """Read-only digest check (PREREG_STAGE2C sec. 5). Revision r1 (review finding B6D2C-R0-F1): the LF->CRLF
    transform is also tested. The r0 version tested only CRLF->LF, which is the identity on these LF-only files."""
    out = [["file", "manifest_sha256", "raw_sha256", "lf_normalised_sha256", "crlf_normalised_sha256", "crlf_count",
            "raw_match", "lf_match", "crlf_match"]]
    for line in open(MANIFEST, "rb").read().decode().splitlines()[:9]:
        h, fn = line.split("  ", 1)
        b = open(os.path.join(os.path.dirname(MANIFEST), fn), "rb").read()
        lfb = b.replace(b"\r\n", b"\n")
        raw, lf = hashlib.sha256(b).hexdigest(), hashlib.sha256(lfb).hexdigest()
        crlf = hashlib.sha256(lfb.replace(b"\n", b"\r\n")).hexdigest()
        out.append([fn, h, raw, lf, crlf, b.count(b"\r\n"), int(raw == h), int(lf == h), int(crlf == h)])
    wcsv("manifest_check.csv", out)
    for r in out:
        print(",".join(str(x) for x in r))


def cmd_repro():
    jobs = []
    for bc, cells in (("two", REPRO_TC), ("origin", REPRO_OR)):
        for g, R0 in cells:
            for k, R in [("single0", 0.0)] + [("two", float(R0 + d)) for d in (-1, 0, 1)]:
                n = jobname(g, k, R, bc)
                if n not in [j[0] for j in jobs]:
                    jobs.append((n, argv(g, k, R, bc)))
    res, wall = run_jobs("repro", jobs)
    refs = {}
    for bc, p in (("two", REF_TC), ("origin", REF_OR)):
        refs[bc] = {(r["id"], r["kind"], float(r["R"]), int(r["cap"])): r for r in csv.DictReader(open(p))}
    out = [["bc", "job", "cap", "reference_file", "result", "n_fields_compared", "differing_fields"]]
    for name, _ in jobs:
        bc = name.split("__")[2]
        S1, rows, done = parse_raw(os.path.join(RAW, name + ".txt"))
        if not rows or not done or res[name][2] != 0:
            out.append([bc, name, "", "", "JOB-FAILED", 0, ""])
            continue
        for r in rows:
            tgt = refs[bc].get((r["id"], r["kind"], float(r["R"]), int(r["cap"])))
            if tgt is None:
                out.append([bc, name, r["cap"], "", "MISSING", 0, ""]); continue
            fs = [f for f in CK_FIELDS if f != "wall_s"]
            diff = [f for f in fs if r[f] != tgt[f]]
            out.append([bc, name, r["cap"], REF_TC if bc == "two" else REF_OR, "IDENTICAL" if not diff else "DIFF",
                        len(fs), ";".join(diff)])
    wcsv("repro.csv", out + [["SUMMARY", "pending", "", "", "", "", "wall %.1fs" % wall]])
    return cmd_repro_summary()


def cmd_repro_summary():
    """Recompute the SUMMARY row of repro.csv from its comparison rows (no solve).
    Deviation D1: the first version expected 26/14 rows; the correct counts are 16 tc solves x 2 checkpoints = 32
    and 8 origin solves x 2 = 16."""
    rows = list(csv.reader(open(os.path.join(OUT, "repro.csv"))))
    wall = next((r[6] for r in rows if r[0] == "SUMMARY"), "")
    out = [r for r in rows if r[0] != "SUMMARY"]
    ok_tc = all(o[4] == "IDENTICAL" for o in out[1:] if o[0] == "two") and sum(o[0] == "two" for o in out) == 32
    ok_or = all(o[4] == "IDENTICAL" for o in out[1:] if o[0] == "origin") and sum(o[0] == "origin" for o in out) == 16
    out.append(["SUMMARY", "tc=%s" % ("PASS" if ok_tc else "FAIL"), "or=%s" % ("PASS" if ok_or else "FAIL"),
                "", "%d rows" % (len(out) - 1), "", wall])
    wcsv("repro.csv", out)
    print("REPRO tc=%s or=%s (%d comparison rows, %s)" % (ok_tc, ok_or, len(out) - 2, wall))


def proj_cmd(t_p, gid, nsolves):
    return KAPPA * t_p * math.ceil(nsolves / 4) * (NN(gid) / NN(PILOT[0])) ** 1.5


def cmd_pilot():
    g, k, R, bc = PILOT
    n = jobname(g, k, R, bc)
    res, wall = run_jobs("pilot", [(n, argv(g, k, R, bc))])
    _, rows, done = parse_raw(os.path.join(RAW, n + ".txt"))
    t_p = res[n][1]
    ok = done and res[n][2] == 0 and rows and rows[-1]["converged"] == "1"
    tau_tol = 4 * KAPPA * t_p * (NN("G_h16") / NN(PILOT[0])) ** 1.5
    T = tau_tol + sum(proj_cmd(t_p, g2, 7 if g2 == PILOT[0] else 8) for g2 in ORDER)
    used = compute_used()
    dec = "GO" if (ok and T + used <= BUDGET_S) else ("PARTIAL-GO" if ok else "NO-GO (pilot failed)")
    wcsv("pilot.csv", [["utc", "pilot", "t_p_s", "pilot_ok", "iters", "T_proj_s", "used_s", "decision"],
                       [utc(), n, "%.3f" % t_p, int(bool(ok)), rows[-1]["n"] if rows else "", "%.1f" % T,
                        "%.1f" % used, dec]])
    print("PILOT t_p=%.2fs ok=%s T_proj=%.1fs used=%.1fs -> %s" % (t_p, ok, T, used, dec))


def pilot_tp():
    p = list(csv.DictReader(open(os.path.join(OUT, "pilot.csv"))))[-1]
    assert p["pilot_ok"] == "1", "no pilot"
    return float(p["t_p_s"])


def gate(proj, label):
    left = float(os.environ.get("B6D2C_LEFT_MIN", "0"))
    used = compute_used()
    if left < 12 or used + proj > BUDGET_S:
        print("SKIP %s: left %.1f min, used %.1f s, projection %.1f s" % (label, left, used, proj))
        log_timing(label, "__skipped__", utc(), 0.0, "skipped", False)
        return None
    return min(HARD_CAP_S, BUDGET_S - used)


def cmd_tol():
    t_p = pilot_tp()
    cap = gate(4 * KAPPA * t_p * (NN("G_h16") / NN(PILOT[0])) ** 1.5, "tol")
    if cap is None:
        return
    jobs = [(jobname(g, k, R, bc, TOL2), argv(g, k, R, bc, TOL2)) for g in ("G_ref", "G_h16")
            for bc in ("two", "origin") for k, R in CELL]
    res, wall = run_jobs("tol", jobs, cap)
    print("TOL %.1fs failed/killed: %s" % (wall, [n for n, v in res.items() if v[2] != 0 or v[3]]))


def cmd_ladder(gid):
    t_p = pilot_tp()
    jobs = [(jobname(gid, k, R, bc), argv(gid, k, R, bc)) for bc in ("two", "origin") for k, R in CELL
            if (gid, k, R, bc) != PILOT]
    cap = gate(proj_cmd(t_p, gid, len(jobs)), "ladder_" + gid)
    if cap is None:
        return
    res, wall = run_jobs("ladder_" + gid, jobs, cap)
    print("LADDER %s %.1fs failed/killed: %s used %.1fs" % (gid, wall, [n for n, v in res.items() if v[2] != 0
                                                                       or v[3]], compute_used()))


# ------------------------------------------------------------------ revision r1: budget-bounded re-execution
# Review finding B6D2C-R0-F2: PREREG_STAGE2C sec. 10 asked for per-solve final-checkpoint rows in ladder.csv; r0
# committed only grid-level aggregates and the raw logs were lost with the scratch area. r1 re-executes, unchanged,
# a subset of r0 solves inside the *remaining* pre-registered budget (1500 s minus r0 use), writes their
# final-checkpoint CK rows to ck_rows.csv, and compares the recomputed aggregates with the committed r0 strings.
RAW_R1 = os.path.join(SCR, "raw_r1")
RERUN = {  # name -> (grid, tol); order = execution order (smallest first)
    "tol_G_ref": ("G_ref", TOL2),
    "S150_H25": ("S150_H25", TOL),
    "S100_H20": ("S100_H20", TOL),
    "S125_H25": ("S125_H25", TOL),
    "S125_H20": ("S125_H20", TOL),
    "tol_G_h16": ("G_h16", TOL2),
}
RERUN_MARGIN = 1.3


def r0_proj(gid, tol):
    """Projection of a re-execution from the r0 per-solve wall times of the same jobs (timing.csv):
    RERUN_MARGIN x ceil(n/4) x max job wall."""
    want = {jobname(gid, k, R, bc, tol) for bc in ("two", "origin") for k, R in CELL}
    ws = [float(r["wall_s"]) for r in csv.DictReader(open(TIMING)) if r["job"] in want and
          not r["phase"].startswith("rerun")]
    if gid == PILOT[0] or len(ws) != 8:
        return None
    return RERUN_MARGIN * math.ceil(len(ws) / 4) * max(ws)


def cmd_rerun(name):
    gid, tol = RERUN[name]
    proj = r0_proj(gid, tol)
    assert proj is not None, "no r0 timing for %s" % name
    cap = gate(proj, "rerun_" + name)
    if cap is None:
        return
    jobs = [(jobname(gid, k, R, bc, tol), argv(gid, k, R, bc, tol)) for bc in ("two", "origin") for k, R in CELL]
    res, wall = run_jobs("rerun_" + name, jobs, cap, RAW_R1)
    print("RERUN %s %.1fs (proj %.1fs) failed/killed: %s used %.1fs" % (
        name, wall, proj, [n for n, v in res.items() if v[2] != 0 or v[3]], compute_used()))


def cmd_ckrows():
    """Write ck_rows.csv: the final-checkpoint CK row of every solve re-executed in r1 (all 43 fields + S1 data)."""
    rows = [["job", "bc", "tol", "done"] + CK_FIELDS + ["S1_omega", "S1_C_1d"]]
    for f in sorted(os.listdir(RAW_R1)):
        S1, ck, done = parse_raw(os.path.join(RAW_R1, f))
        job = f[:-4]
        _, _, bc, t = job.split("__")
        if not ck:
            rows.append([job, bc, t[3:], int(done)] + [""] * (len(CK_FIELDS) + 2)); continue
        rows.append([job, bc, t[3:], int(done)] + [ck[-1][k] for k in CK_FIELDS] + [S1[0], S1[3]])
    wcsv("ck_rows.csv", rows)
    print("ck_rows.csv: %d rows" % (len(rows) - 1))


# ------------------------------------------------------------------ analysis
COMMITTED = "data/lab/b6d/stage2c"  # committed stage-2c outputs (inputs of the clean-tree analysis)


def ck_get(bc, tol=TOL):
    """Lookup into the committed ck_rows.csv (r1 re-executions)."""
    p = os.path.join(COMMITTED, "ck_rows.csv")
    idx = {}
    if os.path.exists(p):
        for r in csv.DictReader(open(p)):
            if r["done"] == "1":
                idx[(r["id"], r["kind"], float(r["R"]), r["bc"], float(r["tol"]))] = r
    return lambda gid, kind, R: idx.get((gid, kind, float(R), bc, float(tol)))


def ref_get(bc):
    """Committed stage-2a (origin) / stage-2b (two) final-checkpoint rows at tol 1e-11."""
    return csv_get(REF_TC if bc == "two" else REF_OR)[0]


def cmd_rerun_check():
    """Compare aggregates recomputed from committed per-solve rows (ck_rows.csv; stage-2a/2b ladder.csv for the
    tol 1e-11 G_ref references) with the committed r0 strings of ladder.csv and tolerance.csv. No solve."""
    _, om, C = csv_get(REF_TC)
    out = [["table", "grid", "bc", "field", "r0_committed", "r1_recomputed", "result"]]
    lad = {(r["grid"], r["bc"]): r for r in csv.DictReader(open(os.path.join(COMMITTED, "ladder.csv")))}
    tol = {(r["grid"], r["bc"]): r for r in csv.DictReader(open(os.path.join(COMMITTED, "tolerance.csv")))}
    for name, (gid, t) in RERUN.items():
        for bc in ("two", "origin"):
            if t == TOL:
                q = Xcell(ck_get(bc), om, C, gid, R0L)
                ref = lad.get((gid, bc))
                if q is None or ref is None:
                    out.append(["ladder", gid, bc, "all", "", "", "NOT-RUN (operational: r1 budget gate)"]); continue
                new = {"conv": str(int(q["conv"])), "iters_max": str(q["iters"])}
                new.update({k: "%.10f" % q[k] for k in ("X1", "X2", "X3")})
                new.update({k: "%.10e" % q[k] for k in ("Fcorr", "D1", "FN")})
                for k, v in new.items():
                    out.append(["ladder", gid, bc, k, ref[k], v, "IDENTICAL" if ref[k] == v else "DIFF"])
            else:
                a, b = Xcell(ref_get(bc), om, C, gid, 24), Xcell(ck_get(bc, t), om, C, gid, 24)
                ref = tol.get((gid, bc))
                if a is None or b is None or ref is None:
                    out.append(["tolerance", gid, bc, "all", "", "", "NOT-RUN (operational: r1 budget gate)"]); continue
                d = {k: 100 * (b[k] - a[k]) for k in ("X1", "X2", "X3")}
                new = {"conv_1e-11": str(int(a["conv"])), "conv_1e-13": str(int(b["conv"])),
                       "iters_1e-13": str(b["iters"]), "X3_1e-11": "%.10f" % a["X3"], "X3_1e-13": "%.10f" % b["X3"]}
                new.update({"d%s_pp" % k: "%.3e" % d[k] for k in ("X1", "X2", "X3")})
                for k, v in new.items():
                    out.append(["tolerance", gid, bc, k, ref[k], v, "IDENTICAL" if ref[k] == v else "DIFF"])
    cmp_rows = [r for r in out[1:] if not r[6].startswith("NOT-RUN")]
    n = len(cmp_rows)
    ok = all(r[6] == "IDENTICAL" for r in cmp_rows) and n > 0
    out.append(["SUMMARY", "", "", "", "", "%d fields" % n, "PASS" if ok else "FAIL"])
    wcsv("rerun_check.csv", out)
    print("RERUN-CHECK %s (%d fields)" % ("PASS" if ok else "FAIL", n))


def tail(R, Lr, C):  # verbatim from sim/lab/b6c/analyze.py
    a = 0.25 * R * R
    w0 = Lr * Lr + a
    return 0.5 * math.pi * ((2 * C * C) * a / (w0 * w0) - (2 * C) ** 2 / w0)


def Xcell(get, om, C, gid, R0):
    """Estimators exactly as run_stage2b.py X() (PREREG_STAGE2 sec. 6). get(gid, kind, R) -> row or None."""
    s0 = get(gid, "single0", 0.0)
    rs = {R: get(gid, "two", float(R)) for R in (R0 - 1, R0, R0 + 1)}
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
    return dict(X1=Fc / FN, X2=Fr / Fm, X3=D1 / Fc, Fcorr=Fc, Fraw=Fr, D1=D1, FN=FN, Fmono=Fm,
                conv=all(int(s["converged"]) == 1 for s in sol), iters=max(int(s["n"]) for s in sol))


def raw_get(bc, tol=TOL):
    S1s = set()

    def get(gid, kind, R):
        _, rows, done = parse_raw(os.path.join(RAW, jobname(gid, kind, R, bc, tol) + ".txt"))
        if not done or not rows:
            return None
        return rows[-1]
    return get


def S1_of_raw():
    for f in sorted(os.listdir(RAW)):
        S1, _, _ = parse_raw(os.path.join(RAW, f))
        if S1:
            return float(S1[0]), float(S1[3])


def order_p(x1, x2, x3, h1, h2, h3):
    """Three-point observed order for unequally spaced h1>h2>h3 (bisection as in sim/lab/b6c/analyze.py)."""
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


def step(xs, hs, prange):
    """PREREG_STAGE2C sec. 7 single step. xs, hs ordered coarse -> fine. Returns (ok, xinf, u, p, note)."""
    d1, d2 = xs[0] - xs[1], xs[1] - xs[2]
    if abs(d1) < 1e-5 and abs(d2) < 1e-5:
        return True, xs[2], max(abs(d1), abs(d2)), None, "flat"
    if d1 * d2 <= 0:
        return False, None, None, None, "non-monotone"
    p = order_p(xs[0], xs[1], xs[2], *hs)
    if p is None or not (prange[0] <= p <= prange[1]):
        return False, None, None, p, "order outside %s" % (prange,)
    xi = xs[2] + (xs[2] - xs[1]) / ((hs[1] / hs[2]) ** p - 1.0)
    return True, xi, abs(xi - xs[2]), p, "power-law"


def extrapolate(table, u_alg):
    """table[(s,h)] -> x or None. Returns dict with xinf, U, ok, notes."""
    rec = {"notes": []}
    if any(table.get((s, h)) is None for s in SS for h in HS):
        rec.update(ok=False, xinf=None, U=None)
        rec["notes"].append("missing/unconverged cell")
        return rec
    xh, uh = {}, []
    ok = True
    for s in SS:
        o, xi, u, p, note = step([table[(s, h)] for h in HS], HS, (0.5, 4.0))
        rec["h_s%g" % s] = (o, xi, u, p, note)
        if not o:
            ok = False
        else:
            xh[s], _ = xi, uh.append(u)
    if ok:
        o, xi, u, q, note = step([xh[s] for s in SS], [1.0 / s for s in SS], (0.5, 6.0))
        rec["L"] = (o, xi, u, q, note)
        if o:
            rec.update(ok=True, xinf=xi, U=max(uh) + u + u_alg, uh=max(uh), uL=u)
            return rec
    vals = [table[(s, h)] for s in SS for h in HS]
    rec.update(ok=False, xinf=None, U=None, fallback=(table[(1.5, 0.16)], max(vals) - min(vals)))
    return rec


def verdict_one(r):
    if not r["ok"]:
        return "NOT-EXTRAPOLABLE"
    v, U = 100 * abs(r["xinf"] - 1), 100 * r["U"]
    return "BOUND-HOLDS-IN-LIMIT" if v + U <= BOUND3 else ("BOUND-FAILS-IN-LIMIT" if v - U > BOUND3 else "UNDECIDED")


def verdicts(rtc, ror):
    a, b = verdict_one(rtc), verdict_one(ror)
    if "NOT-EXTRAPOLABLE" in (a, b):
        lim, bcv, ratio = "NOT-EXTRAPOLABLE", "BC-NOT-DETERMINED", None
    else:
        lim = a if a == b and a != "UNDECIDED" else "UNDECIDED"
        d, us = abs(rtc["xinf"] - ror["xinf"]), rtc["U"] + ror["U"]
        ratio = d / us if us > 0 else float("inf")
        bcv = "BC-CONSISTENT-LIMIT" if d <= us else "BC-INCONSISTENT-LIMIT"
    return lim, bcv, a, b, ratio


def synthetic(xinf, a=0.005, b=0.001, bump=0.0):
    return {(s, h): xinf + a * h * h + b * s ** -2 + (bump if s == 1.25 else 0.0) for s in SS for h in HS}


def control():
    # Revision r1 (finding B6D2C-R0-F5): the true x_inf of both conditions is recorded explicitly. C4's true values
    # are those of C3 before the non-monotone bump (the expected verdict is NOT-EXTRAPOLABLE, so no estimate exists).
    cases = [("C1", 1.0200, 1.0170, 0.0, "UNDECIDED", "BC-INCONSISTENT-LIMIT"),
             ("C2", 1.0230, 1.0230, 0.0, "BOUND-FAILS-IN-LIMIT", "BC-CONSISTENT-LIMIT"),
             ("C3", 1.0150, 1.0150, 0.0, "BOUND-HOLDS-IN-LIMIT", "BC-CONSISTENT-LIMIT"),
             ("C4", 1.0150, 1.0150, 5e-4, "NOT-EXTRAPOLABLE", None)]
    rows = [["case", "xinf_tc_true", "xinf_or_true", "xinf_tc_est", "xinf_or_est", "U_tc_pp", "U_or_pp",
             "limit_verdict", "expected_limit", "bc_verdict", "expected_bc", "result"]]
    allok = True
    for name, xt, xo, bump, el, eb in cases:
        tc, orr = synthetic(xt, bump=bump), synthetic(xo, bump=bump)
        rt, ro = extrapolate(tc, 0.0), extrapolate(orr, 0.0)
        lim, bcv, _, _, _ = verdicts(rt, ro)
        ok = lim == el and (eb is None or bcv == eb)
        allok &= ok
        f = lambda r, k: "%.6f" % r[k] if r.get(k) is not None else ""
        rows.append([name, "%.4f" % xt, "%.4f" % xo, f(rt, "xinf"), f(ro, "xinf"),
                     "%.4f" % (100 * rt["U"]) if rt["U"] is not None else "",
                     "%.4f" % (100 * ro["U"]) if ro["U"] is not None else "", lim, el, bcv, eb or "any",
                     "PASS" if ok else "FAIL"])
    rows.append(["SUMMARY", "", "", "", "", "", "", "", "", "", "", "PASS" if allok else "FAIL"])
    return rows, allok


# --- B6c tests, verbatim logic from sim/lab/b6d/stage2/run_stage2.py tests() (R2-03 magnitude form of a2)
HSET = ["G_h32", "G_ref", "G_h16"]
SIX = ["G_ref", "G_h32", "G_h16", "G_r80", "G_r52", "G_z60"]
R0S = [24, 30, 36]


def order_p_b6c(x1, x2, x3):
    return order_p(x1, x2, x3, 0.32, 0.25, 0.16)


def richardson(x2, x3, p, h2=0.25, h3=0.16):
    return x3 + (x3 - x2) / ((h2 / h3) ** p - 1.0)


def tests(Qd, grids):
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
                res[("c2", g, R0)] = (abs(q["X3"] - 1) <= 0.02, q["X3"] - 1, 0.02)
    for R0 in R0S:
        if len(grids) >= 2 and all(Qd[(g, R0)] for g in grids):
            ms = [abs(Qd[(g, R0)]["Fcorr"]) for g in grids]
            x = (max(ms) / min(ms) - 1) if min(ms) > 0 else float("inf")
            res[("a2r", "set", R0)] = (x <= 0.02, x, 0.02)
        if all(Qd[(g, R0)] for g in HSET):
            xs = [Qd[(g, R0)]["X1"] for g in HSET]
            p = order_p_b6c(*xs)
            up = p if (p is not None and 0 < p < 8) else 2.0
            x = richardson(xs[1], xs[2], up) - 1
            res[("a3R", "h-Rich", R0)] = (abs(x) <= 0.02, x, 0.02, up)
    return res, T


def csv_get(path):
    rows = list(csv.DictReader(open(path)))
    sols = {(r["S1_omega"], r["S1_C_1d"]) for r in rows}
    assert len(sols) == 1
    om, C = (float(x) for x in next(iter(sols)))
    idx = {(r["id"], r["kind"], float(r["R"]), int(r["cap"])): r for r in rows}
    return (lambda g, k, R: idx.get((g, k, float(R), NREF))), om, C


def rescore(get, om, C):
    Qd = {}
    for g in SIX:
        for R0 in R0S:
            q = Xcell(get, om, C, g, R0)
            Qd[(g, R0)] = q if (q is not None and q["conv"]) else None
    res, T = tests(Qd, SIX)
    agg = {}
    for t in ("a1", "a3", "b", "c", "c2"):
        ks = [(t, g, R0) for g in SIX for R0 in R0S]
        if t in ("a3",):
            ks += [("a3R", "h-Rich", R0) for R0 in R0S]
        if any(k not in res and not (k[0] in ("a3",) and False) for k in ks if k[0] != "a3R") or \
                any(k not in res for k in ks):
            agg[t] = "NOT-DETERMINED"
        else:
            agg[t] = "PASS" if all(res[k][0] for k in ks) else "FAIL"
    ks = [("a2r", "set", R0) for R0 in R0S]
    agg["a2"] = "NOT-DETERMINED" if any(k not in res for k in ks) else ("PASS" if all(res[k][0] for k in ks) else "FAIL")
    sub = [agg["a1"], agg["a2"], agg["a3"]]
    agg["a"] = "NOT-DETERMINED" if "NOT-DETERMINED" in sub else ("PASS" if all(x == "PASS" for x in sub) else "FAIL")
    k = ("a3", "G_r52", 36)
    agg["F1"] = "NOT-DETERMINED" if k not in res else ("PASS" if res[k][0] else "FAIL")
    return res, T, agg


def cmd_analyze():
    L = ["B6d stage 2c summary (PREREG_STAGE2C.md governs). Fractions unless 'pp' (= 100 x fraction)."]
    # Revision r1 (finding B6D2C-R0-F2): without the r0 raw logs (clean tree), tolerance.csv and ladder.csv are
    # read from the committed copies instead of being recomputed; everything downstream is recomputed from them.
    have_raw = os.path.isdir(RAW) and any(f.endswith(".txt") for f in os.listdir(RAW))
    if have_raw:
        om, C = S1_of_raw()
    else:
        _, om, C = csv_get(REF_TC)
        L.append("Mode: clean tree (no raw logs in %s): tolerance.csv and ladder.csv taken from %s; "
                 "extrapolation, control, rescore and this summary recomputed" % ("$LAB_SCRATCH/b6d2c/raw", COMMITTED))
    # tolerance proxy
    trow = [["grid", "bc", "R0", "conv_1e-11", "conv_1e-13", "iters_1e-13", "dX1_pp", "dX2_pp", "dX3_pp",
             "X3_1e-11", "X3_1e-13", "below_0.0015pp"]]
    ualg = 0.0
    tol_ok = True
    if not have_raw:
        trow = list(csv.reader(open(os.path.join(COMMITTED, "tolerance.csv"))))
        ualg = float(next(r[8] for r in trow if r[0] == "SUMMARY"))
        tol_ok = not any("NOT-RUN" in r[-1] for r in trow)
    for g in (("G_ref", "G_h16") if have_raw else ()):
        for bc in ("two", "origin"):
            a, b = Xcell(raw_get(bc), om, C, g, 24), Xcell(raw_get(bc, TOL2), om, C, g, 24)
            if a is None or b is None:
                trow.append([g, bc, 24, "", "", "", "", "", "", "", "", "NOT-RUN (operational)"]); tol_ok = False
                continue
            d = {k: 100 * (b[k] - a[k]) for k in ("X1", "X2", "X3")}
            ualg = max(ualg, abs(d["X3"]) / 100)
            trow.append([g, bc, 24, int(a["conv"]), int(b["conv"]), b["iters"], "%.3e" % d["X1"], "%.3e" % d["X2"],
                         "%.3e" % d["X3"], "%.10f" % a["X3"], "%.10f" % b["X3"], int(abs(d["X3"]) < 0.0015)])
    if have_raw:
        trow.append(["SUMMARY", "u_alg(max|dX3|, fraction)", "", "", "", "", "", "", "%.3e" % ualg, "", "", ""])
    wcsv("tolerance.csv", trow)
    L.append("Tolerance proxy (1e-11 -> 1e-13), R0=24: u_alg = %.3e (%.2e pp); complete=%s" % (ualg, 100 * ualg, tol_ok))
    # ladder
    lrows = [["grid", "s", "h", "bc", "source_grid_id", "conv", "iters_max", "X1", "X2", "X3", "Fcorr", "D1", "FN"]]
    tabs = {"two": {}, "origin": {}}
    tabsX = {k: {"two": {}, "origin": {}} for k in ("X1", "X2")}
    if not have_raw:
        lrows = list(csv.reader(open(os.path.join(COMMITTED, "ladder.csv"))))
        for r in csv.DictReader(open(os.path.join(COMMITTED, "ladder.csv"))):
            key, ok = (float(r["s"]), float(r["h"])), r["conv"] == "1"
            tabs[r["bc"]][key] = float(r["X3"]) if ok else None
            for k in tabsX:
                tabsX[k][r["bc"]][key] = float(r[k]) if ok else None
    for s in (SS if have_raw else ()):
        for h in HS:
            gid = gname(s, h)
            src = ALIAS.get(gid, gid)
            for bc in ("two", "origin"):
                q = Xcell(raw_get(bc), om, C, src, R0L)
                if q is None:
                    lrows.append([gid, s, h, bc, src, "", "", "", "", "", "", "", ""]); tabs[bc][(s, h)] = None
                    for k in tabsX:
                        tabsX[k][bc][(s, h)] = None
                    continue
                tabs[bc][(s, h)] = q["X3"] if q["conv"] else None
                for k in tabsX:
                    tabsX[k][bc][(s, h)] = q[k] if q["conv"] else None
                lrows.append([gid, s, h, bc, src, int(q["conv"]), q["iters"]] +
                             ["%.10f" % q[k] for k in ("X1", "X2", "X3")] + ["%.10e" % q[k] for k in ("Fcorr", "D1", "FN")])
    wcsv("ladder.csv", lrows)
    crow, cok = control()
    wcsv("control.csv", crow)
    L.append("Discriminating control (synthetic ladders C1-C4): %s" % ("PASS" if cok else "FAIL"))
    rt, ro = extrapolate(tabs["two"], ualg), extrapolate(tabs["origin"], ualg)
    lim, bcv, vt, vo, ratio = verdicts(rt, ro)
    if not cok or not tol_ok:
        lim, bcv = "UNCERTIFIED (" + lim + ")", "UNCERTIFIED (" + bcv + ")"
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
    for k in ("X1", "X2"):
        dump(k + "(descriptive)", "two", extrapolate(tabsX[k]["two"], 0.0))
        dump(k + "(descriptive)", "origin", extrapolate(tabsX[k]["origin"], 0.0))
    erows.append(["VERDICT", "limit", lim, "", "", "", "", "tc:%s or:%s" % (vt, vo)])
    erows.append(["VERDICT", "bc", bcv, "", "", "", "", "" if ratio is None else "|d|/(U_tc+U_or)=%.3f" % ratio])
    wcsv("extrapolation.csv", erows)
    for bc, r, v in (("tc", rt, vt), ("or", ro, vo)):
        if r["ok"]:
            L.append("X3 limit %s: x_inf-1 = %+.4f pp, U = %.4f pp -> %s" % (bc, 100 * (r["xinf"] - 1), 100 * r["U"], v))
        else:
            fb = r.get("fallback")
            L.append("X3 limit %s: NOT-EXTRAPOLABLE %s%s" % (bc, r["notes"], "" if not fb else
                     " | fallback S150_H16 X3-1 = %+.4f pp, span %.4f pp (descriptive)" % (100 * (fb[0] - 1), 100 * fb[1])))
    L.append("VERDICT X3 limit: %s" % lim)
    L.append("VERDICT BC comparison: %s%s" % (bcv, "" if ratio is None else " (|d|/(U_tc+U_or) = %.3f)" % ratio))
    L.append("Per-grid 100(X3^tc - X3^or) pp (descriptive):")
    for h in HS:
        L.append("  h=%.2f: " % h + "  ".join(
            "s=%g:%s" % (s, "%+.4f" % (100 * (tabs["two"][(s, h)] - tabs["origin"][(s, h)]))
                         if tabs["two"].get((s, h)) is not None and tabs["origin"].get((s, h)) is not None else "n/a")
            for s in SS))
    L.append("Per-grid 100(X3-1) pp:  tc | or")
    for s in SS:
        L.append("  s=%g: " % s + "  ".join("h=%.2f: %s | %s" % (h, *[("%+.4f" % (100 * (tabs[bc][(s, h)] - 1)))
                 if tabs[bc].get((s, h)) is not None else "n/a" for bc in ("two", "origin")]) for h in HS))
    # repro gate for reuse
    rpp = os.path.join(OUT, "repro.csv")
    rp = list(csv.reader(open(rpp if os.path.exists(rpp) else os.path.join(COMMITTED, "repro.csv"))))
    reuse = any(r[0] == "SUMMARY" and r[1] == "tc=PASS" for r in rp)
    orok = any(r[0] == "SUMMARY" and r[2] == "or=PASS" for r in rp)
    L.append("Reproduction: tc %s, or %s -> stage-2b reuse %s" % ("PASS" if reuse else "FAIL",
                                                                   "PASS" if orok else "FAIL", "YES" if reuse else "NO"))
    # rescoring
    rrows = [["bc", "test", "label", "R0", "pass", "value", "threshold"]]
    aggs = {}
    for bc, path in (("two", REF_TC), ("origin", REF_OR)):
        if bc == "two" and not reuse:
            aggs[bc] = None; continue
        get, om2, C2 = csv_get(path)
        assert (om2, C2) == (om, C)
        res, T, agg = rescore(get, om, C)
        aggs[bc] = (res, agg)
        for k in sorted(res, key=lambda k: (k[0], str(k[1]), k[2])):
            v = res[k]
            rrows.append([bc, k[0], k[1], k[2], int(v[0]), "%.6e" % v[1], "%.6g" % v[2]])
        for R0 in R0S:
            if R0 in T:
                rrows.append([bc, "T(R0)", "s=%.6e" % T[R0][1], R0, "", "%.6e" % T[R0][0], ""])
    f1_or = aggs["origin"][0].get(("a3", "G_r52", 36)) if aggs["origin"] else None
    ctrl = f1_or is not None and "%.4f" % (100 * abs(f1_or[1])) == "2.0065"
    L.append("Re-scoring control: origin F1 |X1-1| = %s%% (registered 2.0065%%) -> %s" % (
        "%.4f" % (100 * abs(f1_or[1])) if f1_or else "n/a", "PASS" if ctrl else "FAIL"))
    L.append("B6c tests on the six-grid set, R0 in {24,30,36}:  origin (stage 2a) -> two-centre (stage 2b)")
    for t in ("a1", "a2", "a3", "a", "b", "c", "c2", "F1"):
        o = aggs["origin"][1][t] if aggs["origin"] else "NOT-RUN"
        w = aggs["two"][1][t] if aggs["two"] else "NOT-RUN (operational: reproduction failed)"
        if not ctrl:
            w = "UNCERTIFIED (" + w + ")"
        rrows.append(["VERDICT", t, "origin=%s" % o, "", "two=%s" % w, "changed=%d" % (o != w), ""])
        L.append("  %-3s %s -> %s%s" % (t if t != "c2" else "c@2%", o, w, "   [CHANGED]" if o != w else ""))
    if aggs["two"]:
        r = aggs["two"][0]
        for key in (("a3", "G_r52", 36),):
            L.append("  F1 cell tc: X1-1 = %+.4f%%" % (100 * r[key][1]))
        for t in ("a3", "b", "c"):
            w = max(((k, v) for k, v in r.items() if k[0] == t), key=lambda kv: abs(kv[1][1]) - kv[1][2])
            L.append("  worst %s (tc): %s R0=%d value %+.4f%% threshold %.4f%%" % (t, w[0][1], w[0][2],
                                                                              100 * w[1][1], 100 * w[1][2]))
        for R0 in R0S:
            v = r[("a2r", "set", R0)]
            L.append("  a2 spread (tc) R0=%d: %.4f%%" % (R0, 100 * v[1]))
        for R0 in R0S:
            v = r[("a3R", "h-Rich", R0)]
            L.append("  a3 h-Richardson (tc) R0=%d: %+.4f%% (p=%.3f)" % (R0, 100 * v[1], v[3]))
    wcsv("rescore.csv", rrows)
    L.append("Compute used (solver command wall time): %.1f s of %.0f s (r0 %.1f s, r1 re-execution %.1f s)" % (
        compute_used(), BUDGET_S, compute_used() - compute_used("rerun"), compute_used("rerun")))
    rc = os.path.join(COMMITTED, "rerun_check.csv")
    if os.path.exists(rc):
        sm = [r for r in csv.reader(open(rc)) if r[0] == "SUMMARY"][0]
        nr = sum(1 for r in csv.reader(open(rc)) if r[6].startswith("NOT-RUN"))
        L.append("r1 re-execution vs committed r0 strings (ck_rows.csv -> rerun_check.csv): %s, %s compared, "
                 "%d grid/condition groups NOT-RUN (operational: r1 budget gate)" % (sm[6], sm[5], nr))
    open(os.path.join(OUT, "summary.txt"), "w", newline="\n").write("\n".join(L) + "\n")
    print("\n".join(L))


def cmd_sums():
    files = ["repro.csv", "manifest_check.csv", "pilot.csv", "tolerance.csv", "ladder.csv", "extrapolation.csv",
             "rescore.csv", "control.csv", "timing.csv", "summary.txt", "ck_rows.csv", "rerun_check.csv"]
    files = [f for f in files if os.path.exists(os.path.join(OUT, f))]
    with open(os.path.join(OUT, "SHA256SUMS.txt"), "w", newline="\n") as f:
        for fn in files:
            f.write("%s  %s\n" % (sha(os.path.join(OUT, fn)), fn))
    print(open(os.path.join(OUT, "SHA256SUMS.txt")).read())


def main(a):
    os.makedirs(OUT, exist_ok=True)
    ph = a[1] if len(a) > 1 else ""
    if ph == "ladder":
        return cmd_ladder(a[2])
    if ph == "rerun":
        return cmd_rerun(a[2])
    f = {"build": cmd_build, "manifest": cmd_manifest, "repro": cmd_repro, "pilot": cmd_pilot, "tol": cmd_tol,
         "analyze": cmd_analyze, "sums": cmd_sums, "repro-summary": cmd_repro_summary,
         "ckrows": cmd_ckrows, "rerun-check": cmd_rerun_check}.get(ph)
    if f is None:
        print(__doc__); return 2
    return f()


if __name__ == "__main__":
    sys.exit(main(sys.argv) or 0)
