#!/usr/bin/env python3
"""B6d stage 2b driver: two-centre exterior boundary condition for sigma.

Implements research/track-b/B6d-two-body-solver-control/PREREG_STAGE2B.md (that file governs).
Standard library only. Run from the repository root as:  python3 -I sim/lab/b6d/stage2b/run_stage2b.py <phase>
Phases: build | gate | control | pilot | ladder <grid> | collect | analyze | sums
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
SCR = os.path.join(os.environ.get("LAB_SCRATCH", os.path.join(ROOT, "data/lab/scratch")), "b6d2b")
RAW = os.path.join(SCR, "raw")
BIN = os.path.join(SCR, "bin", "e7bc2")
SRC = "sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp"
ORIG_SRC = "sim/lab/b6d/e7_two_body_b6d.cpp"
ORIG_SHA = "2f876b865049b993cee92ae9d850b0e8b1166885ff6dd5d979a71a28b558b4a4"
OUT = os.environ.get("B6D2B_OUT", "data/lab/b6d/stage2b")
REF = "data/lab/b6d/stage2/ladder.csv"  # origin-centred stage-2a reference (read only)
TOL, NREF, CKPTS, WORKERS, HARD_CAP_S, BUDGET_S = 1e-11, 1_000_000, [5000, 1_000_000], 4, 520.0, 1800.0
GRIDS = {  # id: (Lrho, Lz, h, Nr, Nz)
    "G_ref": (64.0, 80.0, 0.25, 256, 641),
    "G_h32": (64.0, 80.0, 0.32, 200, 501),
    "G_h16": (64.0, 80.0, 0.16, 400, 1001),
    "G_r80": (80.0, 80.0, 0.25, 320, 641),
    "G_r52": (52.0, 80.0, 0.25, 208, 641),
    "G_z60": (64.0, 60.0, 0.25, 256, 481),
}
BINDING = ["G_ref", "G_h32", "G_h16", "G_r80"]
R0S = [24, 30, 36]
ORDER = ["G_ref", "G_h32", "G_r80", "G_r52", "G_z60", "G_h16"]
N_H16 = 400 * 1001
PILOT = ("G_h16", "two", 37.0)
CK_FIELDS = ["cap", "kind", "id", "Lrho", "Lz_req", "h", "Nr", "Nz", "Lz_eff", "Lr", "z_mid", "R", "zA", "zB",
             "E_tot", "Q_tot", "Omega_tot", "F_ext", "C_tot", "F_raw", "F_tail", "E_psi_kin", "E_psi_grad",
             "E_int_pot", "E_sig_exact", "sbgA", "sbgB", "w_ref", "solver_iters", "solver_res", "solver_conv",
             "wall_s", "n", "max_update", "converged", "rho1", "rho2", "M", "res_max", "res_l2", "res_jac_max",
             "sigma_err_est", "w_sor"]
B = {"X1": 1.0, "X2": 1.1, "X3": 1.9}                 # B6C-12 bounds (%)
MARGIN = {"X1": 0.0654, "X2": 0.0108, "X3": 0.0082}   # stage-2a margins (pp), PREREG_STAGE2B sec. 7
TIMING = os.path.join(OUT, "timing.csv")


def utc():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def log_timing(phase, job, start, wall, ex, killed):
    new = not os.path.exists(TIMING)
    with open(TIMING, "a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["phase", "job", "start_utc", "wall_s", "exit", "killed"])
        w.writerow([phase, job, start, "%.3f" % wall, ex, killed])


def compute_used():
    if not os.path.exists(TIMING):
        return 0.0
    rows = list(csv.DictReader(open(TIMING)))
    tot = 0.0
    for ph in sorted({r["phase"] for r in rows if r["job"] == "__command__"}):
        tot += sum(float(r["wall_s"]) for r in rows if r["phase"] == ph and r["job"] == "__command__")
    return tot


def args(gid, kind, R, bc):
    Lrho, Lz, h = GRIDS[gid][:3]
    a = [BIN, "one", gid, "%g" % Lrho, "%g" % Lz, "%g" % h, kind, "%g" % R, str(NREF), "%g" % TOL,
         ",".join(str(c) for c in CKPTS)]
    return a + (["bc=two"] if bc == "two" else [])


def jobname(gid, kind, R, bc):
    return "%s__%s_%g__%s" % (gid, kind, R, bc)


def run_jobs(phase, jobs, cap=HARD_CAP_S):
    """jobs: list of (name, argv). At most WORKERS concurrent, monotonic deadline 'cap' for the whole command."""
    os.makedirs(RAW, exist_ok=True)
    t0, start = time.monotonic(), utc()
    pending, running, res = list(jobs), {}, {}
    while pending or running:
        while pending and len(running) < WORKERS:
            name, argv = pending.pop(0)
            fh = open(os.path.join(RAW, name + ".txt"), "w")
            running[name] = (subprocess.Popen(argv, stdout=fh, stderr=subprocess.STDOUT), fh, time.monotonic(), utc())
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
            pending_names = [n for n, _ in pending]
            for n in pending_names:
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


def solve_set():
    return [("single0", 0.0)] + [("two", float(R)) for R0 in R0S for R in (R0 - 1, R0, R0 + 1)]


# ------------------------------------------------------------------ phases
def cmd_build():
    assert sha(ORIG_SRC) == ORIG_SHA, "original source changed"
    os.makedirs(os.path.dirname(BIN), exist_ok=True)
    t = time.monotonic()
    r = subprocess.run(["g++", "-O3", "-std=c++17", "-Wall", "-o", BIN, SRC])
    print("build exit", r.returncode, "%.1fs" % (time.monotonic() - t), "src sha", sha(SRC))
    return r.returncode


def cmd_gate():
    jobs = [(jobname("G_ref", k, R, "origin"), args("G_ref", k, R, "origin"))
            for k, R in (("single0", 0.0), ("two", 29.0), ("two", 30.0), ("two", 31.0))]
    jobs.append((jobname("G_ref", "single0", 0.0, "two"), args("G_ref", "single0", 0.0, "two")))
    res, wall = run_jobs("gate", jobs)
    ref = {(r["id"], r["kind"], float(r["R"]), int(r["cap"])): r for r in csv.DictReader(open(REF))}
    out = []
    for name, _ in jobs:
        S1, rows, done = parse_raw(os.path.join(RAW, name + ".txt"))
        for r in rows:
            key = (r["id"], r["kind"], float(r["R"]), int(r["cap"]))
            if name.endswith("__origin"):
                g, tgt = "GA", ref.get(key)
                tgt_name = "stage2a ladder.csv"
            else:
                g = "GB"
                _, orows, _ = parse_raw(os.path.join(RAW, jobname("G_ref", "single0", 0.0, "origin") + ".txt"))
                tgt = next((o for o in orows if o["cap"] == r["cap"]), None)
                tgt_name = "GA single0 bc=origin output"
            if tgt is None:
                out.append([g, r["kind"], r["R"], r["cap"], tgt_name, "MISSING", ""])
                continue
            diff = [f for f in CK_FIELDS if f not in ("wall_s", "cap") and r[f] != tgt[f]]
            out.append([g, r["kind"], r["R"], r["cap"], tgt_name, "IDENTICAL" if not diff else "DIFF",
                        ";".join(diff)])
        if not rows or not done or res[name][2] != 0:
            out.append(["GA" if name.endswith("__origin") else "GB", name, "", "", "", "JOB-FAILED", ""])
    ok = len(out) == 10 and all(o[5] == "IDENTICAL" for o in out)
    with open(os.path.join(OUT, "gate.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["gate", "kind", "R", "cap", "compared_with", "result", "differing_fields"])
        w.writerows(out)
        w.writerow(["SUMMARY", "", "", "", "orig_src_sha_ok=%d" % (sha(ORIG_SRC) == ORIG_SHA),
                    "PASS" if ok else "FAIL", "%d comparisons" % len(out)])
    print("GATE", "PASS" if ok else "FAIL", "(%d comparisons, %.1fs)" % (len(out), wall))
    return 0 if ok else 8


def cmd_control():
    cases = [("G_ref", 64, 80, 0.25), ("G_c125", 64, 80, 0.125)]
    rows = []
    t = time.monotonic(); st = utc()
    for gid, Lr, Lz, h in cases:
        o = subprocess.run([BIN, "bccheck", gid, "%g" % Lr, "%g" % Lz, "%g" % h, "36"], capture_output=True,
                           text=True).stdout
        for line in o.splitlines():
            if line.startswith("BCCHECK,"):
                rows.append(line.split(",")[1:])
    log_timing("control", "__command__", st, time.monotonic() - t, 0, False)
    M = {(r[0], r[8]): float(r[12]) for r in rows}
    p_tc = math.log2(M[("G_ref", "two")] / M[("G_c125", "two")])
    p_or = math.log2(M[("G_ref", "origin")] / M[("G_c125", "origin")])
    ratio = M[("G_ref", "origin")] / M[("G_ref", "two")]
    k1, k2 = 1.6 <= p_tc <= 2.4, ratio >= 10.0
    with open(os.path.join(OUT, "control.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "Lrho", "Lz", "h", "Nr", "Nz", "R", "C", "operator", "max_lateral", "max_bottom",
                    "max_top", "max_all"])
        w.writerows(rows)
        w.writerow(["K1", "p_tc=%.4f" % p_tc, "p_or=%.4f" % p_or, "range[1.6,2.4]", "", "", "", "", "",
                    "", "", "", "PASS" if k1 else "FAIL"])
        w.writerow(["K2", "ratio_or_over_tc=%.3f" % ratio, "", "threshold>=10", "", "", "", "", "", "", "", "",
                    "PASS" if k2 else "FAIL"])
    print("CONTROL K1 p_tc=%.4f (p_or=%.4f) %s | K2 ratio=%.3f %s" % (p_tc, p_or, "PASS" if k1 else "FAIL",
                                                                       ratio, "PASS" if k2 else "FAIL"))
    return 0 if (k1 and k2) else 9


def certified():
    g = list(csv.reader(open(os.path.join(OUT, "gate.csv")))) if os.path.exists(os.path.join(OUT, "gate.csv")) else []
    c = list(csv.reader(open(os.path.join(OUT, "control.csv")))) if os.path.exists(
        os.path.join(OUT, "control.csv")) else []
    gok = any(r[0] == "SUMMARY" and r[5] == "PASS" for r in g)
    cok = sum(1 for r in c if r[0] in ("K1", "K2") and r[-1] == "PASS") == 2
    return gok and cok, "gate=%s control=%s" % ("PASS" if gok else "FAIL/MISSING", "PASS" if cok else "FAIL/MISSING")


def proj(t_p, gid, n):
    Nr, Nz = GRIDS[gid][3:5]
    return 1.5 * 1.5 * t_p * math.ceil(n / 4) * (Nr * Nz) / N_H16


def remaining(gid):
    s = solve_set()
    return [x for x in s if not (gid, x[0], x[1]) == PILOT]


def cmd_pilot():
    ok, why = certified()
    if not ok:
        print("UNCERTIFIED, pilot not run:", why); return 4
    gid, kind, R = PILOT
    res, wall = run_jobs("pilot", [(jobname(gid, kind, R, "two"), args(gid, kind, R, "two"))])
    _, rows, done = parse_raw(os.path.join(RAW, jobname(gid, kind, R, "two") + ".txt"))
    t_p = list(res.values())[0][1]
    pok = done and len(rows) == 2 and list(res.values())[0][2] == 0
    T = sum(proj(t_p, g, len(remaining(g))) for g in ORDER)
    dec = "GO" if (pok and T <= 1500) else ("PARTIAL-GO" if pok else "NO-GO (pilot failed)")
    with open(os.path.join(OUT, "pilot.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["utc", "pilot", "t_p_s", "pilot_ok", "converged", "iters", "T_proj_s", "decision"])
        w.writerow([utc(), jobname(gid, kind, R, "two"), "%.3f" % t_p, int(pok),
                    rows[-1]["converged"] if rows else "", rows[-1]["n"] if rows else "", "%.1f" % T, dec])
    print("PILOT t_p=%.2fs ok=%d T_proj=%.1fs decision=%s" % (t_p, pok, T, dec))
    return 0 if pok else 4


def cmd_ladder(gid):
    ok, why = certified()
    if not ok:
        print("UNCERTIFIED, ladder not run:", why); return 4
    p = list(csv.DictReader(open(os.path.join(OUT, "pilot.csv"))))[-1]
    if p["pilot_ok"] != "1":
        print("no pilot"); return 4
    left = float(os.environ.get("B6D2B_INVOCATION_LEFT_MIN", "0"))
    used, jobs = compute_used(), remaining(gid)
    pr = proj(float(p["t_p_s"]), gid, len(jobs))
    if left < 10 or used + pr > BUDGET_S:
        print("SKIP %s: invocation left %.1f min, used %.1f s, projection %.1f s" % (gid, left, used, pr))
        log_timing("ladder_" + gid, "__skipped__", utc(), 0.0, "skipped", False)
        return 0
    cap = min(HARD_CAP_S, BUDGET_S - used - 2.0)
    res, wall = run_jobs("ladder_" + gid, [(jobname(gid, k, R, "two"), args(gid, k, R, "two")) for k, R in jobs],
                         cap=cap)
    bad = [n for n, v in res.items() if v[2] != 0 or v[3]]
    print("LADDER %s: %d solves, %.1fs, failed/killed: %s, compute used %.1fs" % (gid, len(jobs), wall, bad,
                                                                                 compute_used()))
    return 0


def cmd_collect():
    out, S1s = [], set()
    tim = list(csv.DictReader(open(TIMING)))
    for gid in GRIDS:
        for k, R in solve_set():
            name = jobname(gid, k, R, "two")
            S1, rows, done = parse_raw(os.path.join(RAW, name + ".txt"))
            rec = [t for t in tim if t["job"] == name]
            for r in rows:
                if int(r["cap"]) in CKPTS:
                    d = {"bc": "two", "phase": rec[-1]["phase"] if rec else "", "job_done": int(done)}
                    d.update(r)
                    d["S1_omega"], d["S1_C_1d"] = S1[0], S1[3]
                    S1s.add((S1[0], S1[3]))
                    out.append(d)
    with open(os.path.join(OUT, "ladder.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["bc", "phase", "job_done"] + CK_FIELDS + ["S1_omega", "S1_C_1d"])
        w.writeheader()
        w.writerows(out)
    print("collected %d rows, S1 set %s" % (len(out), S1s))


# ------------------------------------------------------------------ analysis (no solver needed)
def tail(R, Lr, C):  # verbatim from sim/lab/b6c/analyze.py
    a = 0.25 * R * R
    w0 = Lr * Lr + a
    return 0.5 * math.pi * ((2 * C * C) * a / (w0 * w0) - (2 * C) ** 2 / w0)


def load(path, bc_filter=None):
    rows = list(csv.DictReader(open(path)))
    sols = {(r["S1_omega"], r["S1_C_1d"]) for r in rows}
    assert len(sols) == 1, path
    om, C = (float(x) for x in next(iter(sols)))
    idx = {(r["id"], r["kind"], float(r["R"]), int(r["cap"])): r for r in rows}
    return idx, om, C


def X(idx, om, C, gid, R0, cap=NREF):
    """Estimators exactly as run_stage2.py Q() (PREREG_STAGE2 sec. 6)."""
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
    return dict(X1=Fc / FN, X2=Fr / Fm, X3=D1 / Fc, Fcorr=Fc, Fraw=Fr, D1=D1, FN=FN, Fmono=Fm,
                conv=all(int(s["converged"]) == 1 for s in sol), iters=max(int(s["n"]) for s in sol))


def cmd_analyze():
    ok, why = certified()
    L = []
    if not ok:
        L.append("UNCERTIFIED (%s): no verdict is interpreted." % why)
        open(os.path.join(OUT, "summary.txt"), "w").write("\n".join(L) + "\n")
        with open(os.path.join(OUT, "verdict.csv"), "w", newline="") as f:
            csv.writer(f).writerows([["item", "verdict"], ["ALL", "UNCERTIFIED"]])
        print("\n".join(L)); return 9
    tc_idx, om, C = load(os.path.join(OUT, "ladder.csv"))
    or_idx, om2, C2 = load(REF)
    assert (om, C) == (om2, C2), "S1 differs between stage 2a and 2b"
    tim = list(csv.DictReader(open(TIMING)))
    killed = {t["job"] for t in tim if t["killed"] == "True"}
    V = {}
    for g in GRIDS:
        for R0 in R0S:
            t, o = X(tc_idx, om, C, g, R0), X(or_idx, om, C, g, R0)
            names = [jobname(g, "single0", 0.0, "two")] + [jobname(g, "two", float(R), "two")
                                                           for R in (R0 - 1, R0, R0 + 1)]
            if t is not None and any(n in killed for n in names):
                t["conv"] = t["conv"] and all(
                    (g, k, R, NREF) in tc_idx for k, R in [("single0", 0.0)] + [("two", float(R)) for R in
                                                                                 (R0 - 1, R0, R0 + 1)])
            V[(g, R0)] = (t, o)
    vrows = [["section", "item", "grid", "R0", "value", "threshold", "status"]]
    L.append("B6d stage 2b: two-centre (tc) vs origin-centred (or, stage 2a) exterior condition for sigma")
    L.append("Certification: %s" % why)
    L.append("")
    L.append("Per cell, converged values, (X-1) in %:  or -> tc   [Delta = |tc-or| pp]")
    for g in GRIDS:
        for R0 in R0S:
            t, o = V[(g, R0)]
            if t is None or o is None:
                L.append("  %-6s R0=%d  NOT-RUN" % (g, R0)); continue
            s = "  %-6s R0=%d conv_tc=%d iters_max=%6d" % (g, R0, t["conv"], t["iters"])
            for k in ("X1", "X2", "X3"):
                s += " | %s-1: %+.4f -> %+.4f [%.4f]" % (k, 100 * (o[k] - 1), 100 * (t[k] - 1), 100 * abs(t[k] - o[k]))
            L.append(s)
    # Q1
    L.append("")
    L.append("Q1  B6C-12 bounds under the two-centre condition (binding grids)")
    for k in ("X1", "X2", "X3"):
        cells, vmax = {}, (-1, None)
        for g in BINDING:
            for R0 in R0S:
                t = V[(g, R0)][0]
                if t is None or not t["conv"]:
                    st = "NOT-DETERMINED"; v = None
                else:
                    v = 100 * abs(t[k] - 1)
                    st = "HOLDS" if v <= B[k] else "EXCEEDED"
                    if v > vmax[0]:
                        vmax = (v, (g, R0))
                cells[(g, R0)] = st
                vrows.append(["Q1-cell", k, g, R0, "" if v is None else "%.4f" % v, B[k], st])
        sts = list(cells.values())
        verdict = "BOUND-FAILS" if "EXCEEDED" in sts else ("BOUND-HOLDS" if all(s == "HOLDS" for s in sts)
                                                         else "NOT-DETERMINED")
        L.append("  %s bound %.1f%%: %s | max %.4f%% at %s R0=%s | margin %.4f pp | cells %s" % (
            k, B[k], verdict, vmax[0], vmax[1][0] if vmax[1] else "-", vmax[1][1] if vmax[1] else "-",
            B[k] - vmax[0], {s: sts.count(s) for s in sorted(set(sts))}))  # sorted: hash-order independent
        vrows.append(["Q1", k, "binding", "all", "%.4f" % vmax[0], B[k], verdict])
    # Q3
    L.append("")
    L.append("Q3  boundary sensitivity per binding cell: Delta_k = 100|X_k^tc - X_k^or| vs stage-2a margin m_k")
    for k in ("X1", "X2", "X3"):
        sts, dmax = [], (-1, None)
        for g in BINDING:
            for R0 in R0S:
                t, o = V[(g, R0)]
                if t is None or o is None or not t["conv"] or not o["conv"]:
                    st, d = "NOT-DETERMINED", None
                else:
                    d = 100 * abs(t[k] - o[k])
                    st = "SENSITIVE" if d > MARGIN[k] else "INSENSITIVE"
                    if d > dmax[0]:
                        dmax = (d, (g, R0))
                    cm = B[k] - 100 * abs(o[k] - 1)
                    L.append("    %s %-6s R0=%d Delta=%.4f pp  m=%.4f  %s  | per-cell margin %.4f pp, Delta/that=%.2f"
                             % (k, g, R0, d, MARGIN[k], st, cm, d / cm if cm > 0 else float("inf")))
                sts.append(st)
                vrows.append(["Q3-cell", k, g, R0, "" if d is None else "%.4f" % d, MARGIN[k], st])
        verdict = ("BOUNDARY-SENSITIVE" if "SENSITIVE" in sts else
                   ("BOUNDARY-ROBUST" if all(s == "INSENSITIVE" for s in sts) else "NOT-DETERMINED"))
        L.append("  %s: %s | max Delta %.4f pp at %s | m=%.4f pp | %d of %d cells SENSITIVE" % (
            k, verdict, dmax[0], dmax[1], MARGIN[k], sts.count("SENSITIVE"), len(sts)))
        vrows.append(["Q3", k, "binding", "all", "%.4f" % dmax[0], MARGIN[k], verdict])
    # Q2
    L.append("")
    L.append("Q2  box drift: S_rho = span of 100X over {G_r52,G_ref,G_r80}; S_z = 100|X(G_ref)-X(G_z60)| (pp)")
    drows = [["quantity", "direction", "R0", "S_origin_pp", "S_twocentre_pp", "ratio", "class", "in_verdict"]]
    cls_all = []
    for k in ("X1", "X2", "X3"):
        for dirn, gs in (("rho", ["G_r52", "G_ref", "G_r80"]), ("z", ["G_ref", "G_z60"])):
            for R0 in R0S:
                cells = [V[(g, R0)] for g in gs]
                if any(t is None or o is None or not t["conv"] or not o["conv"] for t, o in cells):
                    c, So, St, r = "NOT-DETERMINED", float("nan"), float("nan"), float("nan")
                else:
                    vo = [100 * o[k] for _, o in cells]
                    vt = [100 * t[k] for t, _ in cells]
                    So, St = max(vo) - min(vo), max(vt) - min(vt)
                    r = St / So if So > 0 else float("inf")
                    if r <= 0.5 and So - St >= 0.02:
                        c = "REDUCED"
                    elif r >= 1.5 and St - So >= 0.02:
                        c = "INCREASED"
                    else:
                        c = "UNCHANGED"
                inv = k in ("X2", "X3")
                if inv:
                    cls_all.append(c)
                drows.append([k, dirn, R0, "%.4f" % So, "%.4f" % St, "%.3f" % r, c, int(inv)])
                L.append("  %s %-3s R0=%d  S_or=%.4f  S_tc=%.4f  ratio=%.3f  %s%s" % (
                    k, dirn, R0, So, St, r, c, "" if inv else "  (descriptive, not in verdict)"))
    det = [c for c in cls_all if c != "NOT-DETERMINED"]
    nred, ninc = det.count("REDUCED"), det.count("INCREASED")
    if len(det) < 6:
        b3 = "NOT-DETERMINED"
    elif nred >= 0.75 * len(det) and ninc == 0:
        b3 = "B3 SUPPORTED"
    elif nred <= 0.25 * len(det) or ninc >= 0.25 * len(det):
        b3 = "B3 NOT-SUPPORTED"
    else:
        b3 = "B3 PARTIAL"
    L.append("  Q2 verdict: %s (determined %d of 12: REDUCED %d, UNCHANGED %d, INCREASED %d)" % (
        b3, len(det), nred, det.count("UNCHANGED"), ninc))
    vrows.append(["Q2", "B3/OQ2", "box-ladder", "all", "REDUCED %d/%d INCREASED %d" % (nred, len(det), ninc),
                  ">=75% REDUCED & 0 INCREASED", b3])
    L.append("")
    L.append("Per-grid shift X^tc - X^or (pp), descriptive")
    for g in GRIDS:
        L.append("  %-6s " % g + " ".join(
            "R0=%d:[%s]" % (R0, ",".join("%+.4f" % (100 * (V[(g, R0)][0][k] - V[(g, R0)][1][k]))
                                         for k in ("X1", "X2", "X3"))) for R0 in R0S if V[(g, R0)][0]))
    with open(os.path.join(OUT, "verdict.csv"), "w", newline="") as f:
        csv.writer(f).writerows(vrows)
    with open(os.path.join(OUT, "drift.csv"), "w", newline="") as f:
        csv.writer(f).writerows(drows)
    open(os.path.join(OUT, "summary.txt"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))
    return 0


def cmd_sums():
    files = ["gate.csv", "control.csv", "pilot.csv", "ladder.csv", "verdict.csv", "drift.csv", "timing.csv",
             "summary.txt", "posthoc.txt"]
    with open(os.path.join(OUT, "SHA256SUMS.txt"), "w") as f:
        for fn in files:
            f.write("%s  %s\n" % (sha(os.path.join(OUT, fn)), fn))
        for p in (SRC, "sim/lab/b6d/stage2b/run_stage2b.py", "sim/lab/b6d/stage2b/posthoc.py", ORIG_SRC,
                  "research/track-b/B6d-two-body-solver-control/PREREG_STAGE2B.md"):
            f.write("%s  %s\n" % (sha(p), p))
    print(open(os.path.join(OUT, "SHA256SUMS.txt")).read())


def main(argv):
    os.makedirs(OUT, exist_ok=True)
    ph = argv[1] if len(argv) > 1 else ""
    if ph == "ladder":
        return cmd_ladder(argv[2])
    f = {"build": cmd_build, "gate": cmd_gate, "control": cmd_control, "pilot": cmd_pilot,
         "collect": cmd_collect, "analyze": cmd_analyze, "sums": cmd_sums}.get(ph)
    if f is None:
        print(__doc__); return 2
    return f()


if __name__ == "__main__":
    sys.exit(main(sys.argv))
