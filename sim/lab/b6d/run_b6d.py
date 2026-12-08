#!/usr/bin/env python3
"""B6d: sigma-SOR iteration-cap control for the M-FLS two-body force on G_ref (B6c OQ1).

Standard library only. Run from the repository root with `python3 -I`.
Rules, thresholds and formulas: research/track-b/B6d-two-body-solver-control/PREREG.md (frozen).

Phases
  build                        compile sim/lab/b6d/e7_two_body_b6d.cpp into $LAB_SCRATCH/b6d/bin
  reguard                      cap 5000, G_ref, single0 + R in {28..32, 34..38}; compare with B6c
  pilot                        one pair solve, R=30, cap 20000; GO/NO-GO rule and N_ref (PREREG sec. 4)
  ladder --nref N [--r0 30,36] the whole ladder as ONE bounded command (<= 4 workers, hard wall cap)
  collect                      raw logs (scratch) -> data/lab/b6d/{ladder,reguard,timing}.csv
  analyze                      data/lab/b6d/ladder.csv -> data/lab/b6d/verdict.csv + report tables (stdout)
  derived                      post-hoc numbers quoted in REPORT.md (no verdict use)
Raw per-solve logs stay in $LAB_SCRATCH/b6d/raw (never committed).
"""
import csv
import datetime
import json
import math
import os
import subprocess
import sys
import time

ROOT = os.getcwd()
SCR = os.path.join(os.environ.get("LAB_SCRATCH", os.path.join(ROOT, "data/lab/scratch")), "b6d")
RAW = os.path.join(SCR, "raw")
BIN = os.path.join(SCR, "bin", "e7_two_body_b6d")
SRC = "sim/lab/b6d/e7_two_body_b6d.cpp"
OUT = "data/lab/b6d"
B6C_RAW = "data/lab/b6c/raw/G_ref.txt"
B6C_CFG = "data/lab/b6c/configs.csv"
GRID = ("G_ref", 64.0, 80.0, 0.25)
TOL = 1e-11
WORKERS = 4
# --- PREREG sec. 4 (pilot gate) constants ---
GATE_BUDGET_S = 1200.0     # projected makespan allowed for the ladder solves
GATE_KAPPA = 1.5           # contention factor for 4 concurrent processes
GATE_NMAX = 1_000_000
GATE_NMIN = 60_000
HARD_CAP_S = 1440.0        # hard wall cap of the single ladder command (< 25 min)
LADDER_CKPTS = [500, 5000, 20000]
# --- PREREG sec. 2/3 (verdict) constants ---
NEG_PP, MAT_PP = 0.1, 0.5
CTRL_FACTOR, CTRL_PP = 5.0, 0.1
TEST_THR = 0.02            # (a3), (b), (c) at G_ref; T(R0)=2% as in B6c verdict.csv for R0=30,36

CK_FIELDS = ["cap", "kind", "id", "Lrho", "Lz_req", "h", "Nr", "Nz", "Lz_eff", "Lr", "z_mid", "R", "zA", "zB",
             "E_tot", "Q_tot", "Omega_tot", "F_ext", "C_tot", "F_raw", "F_tail", "E_psi_kin", "E_psi_grad",
             "E_int_pot", "E_sig_exact", "sbgA", "sbgB", "w_ref", "solver_iters", "solver_res", "solver_conv",
             "wall_s", "n", "max_update", "converged", "rho1", "rho2", "M", "res_max", "res_l2", "res_jac_max",
             "sigma_err_est", "w_sor"]
N_B6C_PAYLOAD = 31  # fields 'kind'..'wall_s' in B6c print_row order (wall_s excluded from comparison)


def utc():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def log_timing(rec):
    os.makedirs(SCR, exist_ok=True)
    with open(os.path.join(SCR, "timing.jsonl"), "a") as f:
        f.write(json.dumps(rec) + "\n")


def job_args(kind, R, maxit, ckpts):
    gid, Lrho, Lz, h = GRID
    return [BIN, "one", gid, "%g" % Lrho, "%g" % Lz, "%g" % h, kind, "%g" % R, str(maxit), "%g" % TOL,
            ",".join(str(c) for c in ckpts)]


def run_jobs(phase, jobs, hard_cap=None):
    """jobs: list of (tag, argv). At most WORKERS concurrent processes. Returns per-job records."""
    os.makedirs(RAW, exist_ok=True)
    t0 = time.time()
    queue = list(jobs)
    running = {}
    recs = []
    killed = False
    while queue or running:
        while queue and len(running) < WORKERS:
            tag, argv = queue.pop(0)
            out = open(os.path.join(RAW, "%s_%s.txt" % (phase, tag)), "w")
            running[tag] = (subprocess.Popen(argv, stdout=out, stderr=subprocess.STDOUT), out, time.time(), utc())
        time.sleep(0.2)
        for tag in list(running):
            p, out, ts, st = running[tag]
            if p.poll() is not None:
                out.close()
                recs.append(dict(phase=phase, job=tag, start_utc=st, wall_s=round(time.time() - ts, 3),
                                 exit=p.returncode, killed=False))
                del running[tag]
        if hard_cap is not None and time.time() - t0 > hard_cap and running:
            killed = True
            for tag in list(running):
                p, out, ts, st = running[tag]
                p.kill(); p.wait(); out.close()
                recs.append(dict(phase=phase, job=tag, start_utc=st, wall_s=round(time.time() - ts, 3),
                                 exit=p.returncode, killed=True))
                del running[tag]
            for tag, _ in queue:
                recs.append(dict(phase=phase, job=tag, start_utc="NA", wall_s=0.0, exit=None, killed=True))
            queue = []
    return recs, time.time() - t0, killed


def parse_raw(path):
    S1, rows = None, []
    done = False
    maxit = None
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


# ------------------------------------------------------------------ phases
def cmd_build():
    os.makedirs(os.path.dirname(BIN), exist_ok=True)
    t = time.time()
    r = subprocess.run(["g++", "-O3", "-std=c++17", "-Wall", SRC, "-o", BIN])
    log_timing(dict(phase="build", job="g++", start_utc=utc(), wall_s=round(time.time() - t, 3), exit=r.returncode,
                    killed=False))
    print("build exit", r.returncode)
    return r.returncode


def reguard_set():
    return [("single0", 0.0)] + [("two", float(R)) for R in (28, 29, 30, 31, 32, 34, 35, 36, 37, 38)]


def cmd_reguard():
    jobs = [("%s_%g" % (k, R), job_args(k, R, 5000, [5000])) for k, R in reguard_set()]
    st = utc()
    recs, wall, killed = run_jobs("reguard", jobs)
    for r in recs:
        log_timing(r)
    log_timing(dict(phase="reguard", job="ALL(command)", start_utc=st, wall_s=round(wall, 3),
                    exit=max((r["exit"] or 0) for r in recs), killed=killed))
    print("reguard wall %.1f s; exits %s" % (wall, sorted(set(r["exit"] for r in recs))))
    return 0


def gate(tau, jobs_n):
    rounds = math.ceil(jobs_n / WORKERS)
    n = GATE_BUDGET_S / (rounds * GATE_KAPPA * tau)
    n = int(n // 10000) * 10000
    return min(GATE_NMAX, n), rounds


def cmd_pilot():
    st = utc()
    recs, wall, killed = run_jobs("pilot", [("two_30", job_args("two", 30.0, 20000, LADDER_CKPTS))])
    for r in recs:
        log_timing(r)
    S1, rows, done = parse_raw(os.path.join(RAW, "pilot_two_30.txt"))
    tau = recs[0]["wall_s"] / 20000.0
    res = dict(start_utc=st, wall_s=recs[0]["wall_s"], exit=recs[0]["exit"], tau_s_per_iter=tau)
    n7, r7 = gate(tau, 7)
    res.update(N_ref_7jobs=n7, rounds_7=r7, projected_makespan_7=r7 * GATE_KAPPA * tau * n7)
    if n7 >= GATE_NMIN:
        res.update(decision="GO", r0=[30, 36], N_ref=n7)
    else:
        n4, r4 = gate(tau, 4)
        res.update(N_ref_4jobs=n4, projected_makespan_4=r4 * GATE_KAPPA * tau * n4)
        if n4 >= GATE_NMIN:
            res.update(decision="GO-DROP-R0-36", r0=[30], N_ref=n4)
        else:
            res.update(decision="NO-GO", r0=[], N_ref=None)
    last = [r for r in rows if int(r["cap"]) == 20000]
    if last:
        u, rho = float(last[0]["max_update"]), float(last[0]["rho1"])
        res["u_20000"] = u
        res["rho1_20000"] = rho
        res["n_tol_estimate"] = (20000 + math.log(u / TOL) / (-math.log(rho))) if (0 < rho < 1 and u > TOL) else None
    with open(os.path.join(SCR, "pilot.json"), "w") as f:
        json.dump(res, f, indent=1)
    print(json.dumps(res, indent=1))
    return 0 if res["decision"] != "NO-GO" else 7


def cmd_ladder(nref, r0s):
    ck = sorted(set(LADDER_CKPTS + [nref]))
    jobs = [("single0_0", job_args("single0", 0.0, nref, ck))]
    for R0 in r0s:
        for R in (R0 - 1, R0, R0 + 1):
            jobs.append(("two_%g" % R, job_args("two", float(R), nref, ck)))
    st = utc()
    recs, wall, killed = run_jobs("ladder", jobs, hard_cap=HARD_CAP_S)
    for r in recs:
        log_timing(r)
    log_timing(dict(phase="ladder", job="ALL(command) nref=%d r0=%s" % (nref, r0s), start_utc=st,
                    wall_s=round(wall, 3), exit=max((r["exit"] if r["exit"] is not None else 99) for r in recs),
                    killed=killed))
    with open(os.path.join(SCR, "ladder_meta.json"), "w") as f:
        json.dump(dict(nref=nref, r0=r0s, start_utc=st, wall_s=wall, killed=killed), f)
    print("ladder wall %.1f s; killed=%s; exits %s" % (wall, killed, [(r["job"], r["exit"]) for r in recs]))
    return 0 if not killed and all(r["exit"] == 0 for r in recs) else 8


# ------------------------------------------------------------------ collect
def b6c_rows():
    """B6c G_ref raw ROW payloads keyed by (kind, R) and configs.csv rows keyed by R."""
    rows = {}
    header = None
    for line in open(B6C_RAW):
        line = line.rstrip("\n")
        if line.startswith("HEADER,"):
            header = line.split(",")[1:]
        if line.startswith("ROW,"):
            v = line.split(",")[1:]
            rows[(v[0], float(v[header.index("R")]))] = v
    cfg = {}
    for r in csv.DictReader(open(B6C_CFG)):
        if r["grid"] == "G_ref":
            cfg[float(r["R"])] = r
    return header, rows, cfg


def fmt12(x):
    return "%.12g" % x


def tail(R, Lr, C):
    a = 0.25 * R * R
    w0 = Lr * Lr + a
    return 0.5 * math.pi * ((2 * C * C) * a / (w0 * w0) - (2 * C) ** 2 / w0)


def cmd_collect():
    os.makedirs(OUT, exist_ok=True)
    allrows = []
    S1ref = None
    for phase in ("reguard", "pilot", "ladder"):
        for fn in sorted(os.listdir(RAW)) if os.path.isdir(RAW) else []:
            if not fn.startswith(phase + "_"):
                continue
            S1, rows, done = parse_raw(os.path.join(RAW, fn))
            if S1 is not None:
                if S1ref is None:
                    S1ref = S1
                assert S1 == S1ref, "soliton differs between runs"
            for r in rows:
                r = dict(r)
                r["phase"] = phase
                r["job_done"] = int(done)
                r["S1_omega"], r["S1_C_1d"] = S1[0], S1[3]
                allrows.append(r)
    keys = ["phase", "job_done", "max_iter"] + CK_FIELDS + ["S1_omega", "S1_C_1d"]
    with open(os.path.join(OUT, "ladder.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys, lineterminator="\n")
        w.writeheader()
        for r in sorted(allrows, key=lambda r: (["reguard", "pilot", "ladder"].index(r["phase"]), r["kind"],
                                                 float(r["R"]), int(r["cap"]))):
            w.writerow({k: r[k] for k in keys})

    # ---- re-guard comparison (PREREG sec. 5) ----
    header, b6c, cfg = b6c_rows()
    C, om = float(S1ref[3]), float(S1ref[0])
    rg = {(r["kind"], float(r["R"])): r for r in allrows if r["phase"] == "reguard" and int(r["cap"]) == 5000}
    out = []
    s0 = rg.get(("single0", 0.0))
    for kind, R in reguard_set():
        r = rg.get((kind, R))
        ref = b6c.get((kind, R))
        rec = dict(kind=kind, R=R, present=int(r is not None))
        if r is None or ref is None:
            rec.update(raw_identical=0, raw_mismatch="missing", cfg_identical=0, cfg_mismatch="missing")
            out.append(rec)
            continue
        mine = [r[k] for k in CK_FIELDS[1:1 + N_B6C_PAYLOAD]]
        # B6c payload: kind,id,...,solver_conv,wall_s -> compare everything except wall_s
        mm = [header[i] for i in range(N_B6C_PAYLOAD - 1) if mine[i] != ref[i]]
        rec.update(raw_identical=int(not mm), raw_mismatch=";".join(mm) if mm else "",
                   n_raw_fields=N_B6C_PAYLOAD - 1, solver_iters=r["solver_iters"], solver_res=r["solver_res"],
                   b6c_solver_iters=ref[header.index("solver_iters")], b6c_solver_res=ref[header.index("solver_res")],
                   res_max=r["res_max"], res_l2=r["res_l2"], wall_s=r["wall_s"])
        if kind == "two" and s0 is not None:
            E1, Q1 = float(s0["E_tot"]), float(s0["Q_tot"])
            Et, Qt = float(r["E_tot"]), float(r["Q_tot"])
            w_ad = (1.0 - C / R) * om
            dE, dQ = Et - 2 * E1, Qt - 2 * Q1
            Lr = float(r["Lr"])
            mine_cfg = dict(Nr=r["Nr"], Nz=r["Nz"], Lr=fmt12(Lr), E_tot=fmt12(Et), Q_tot=fmt12(Qt), E1=fmt12(E1),
                            Q1=fmt12(Q1), E_psi_kin=fmt12(float(r["E_psi_kin"])),
                            E_psi_grad=fmt12(float(r["E_psi_grad"])), E_int_pot=fmt12(float(r["E_int_pot"])),
                            E_sig_exact=fmt12(float(r["E_sig_exact"])), C_tot=fmt12(float(r["C_tot"])),
                            dQ=fmt12(dQ), w_ad=fmt12(w_ad), E_int_Q=fmt12(dE - w_ad * dQ), E_int_raw=fmt12(dE),
                            F_raw=fmt12(float(r["F_raw"])), F_tail=fmt12(float(r["F_tail"])),
                            F_corr=fmt12(float(r["F_ext"])), F_mono_trunc=fmt12(tail(R, 0.0, C) - tail(R, Lr, C)),
                            F_N=fmt12(-(E1 * E1) / (4 * math.pi * R * R)), solver_iters=str(int(r["solver_iters"])),
                            solver_res="%.6e" % float(r["solver_res"]), solver_conv=str(int(r["solver_conv"])))
            c = cfg[R]
            # B6c configs.csv stores solver_res via %.12g of the parsed float; compare numerically-identical strings
            cmp = dict(mine_cfg)
            cmp["solver_res"] = fmt12(float(r["solver_res"]))
            cm = [k for k, v in cmp.items() if c[k] != v]
            rec.update(cfg_identical=int(not cm), cfg_mismatch=";".join(cm), n_cfg_fields=len(cmp))
        else:
            rec.update(cfg_identical="NA(single0 has no configs.csv row; covered via E1,Q1 columns)",
                       cfg_mismatch="", n_cfg_fields=0)
        out.append(rec)
    keys = ["kind", "R", "present", "raw_identical", "n_raw_fields", "raw_mismatch", "cfg_identical", "n_cfg_fields",
            "cfg_mismatch", "solver_iters", "b6c_solver_iters", "solver_res", "b6c_solver_res", "res_max", "res_l2",
            "wall_s"]
    with open(os.path.join(OUT, "reguard.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys, lineterminator="\n", restval="")
        w.writeheader()
        for r in out:
            w.writerow(r)
    ok = all(r["present"] and r["raw_identical"] and r["cfg_identical"] in (1, "NA(single0 has no configs.csv row; "
                                                                               "covered via E1,Q1 columns)")
             for r in out)
    print("REGUARD", "PASS" if ok else "FAIL", "(%d configurations)" % len(out))

    # ---- timing ----
    trs = []
    p = os.path.join(SCR, "timing.jsonl")
    if os.path.exists(p):
        trs = [json.loads(l) for l in open(p)]
    pj = os.path.join(SCR, "pilot.json")
    with open(os.path.join(OUT, "timing.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["phase", "job", "start_utc", "wall_s", "exit", "killed"],
                           lineterminator="\n")
        w.writeheader()
        for r in trs:
            w.writerow(r)
        if os.path.exists(pj):
            pr = json.load(open(pj))
            for k in sorted(pr):
                w.writerow(dict(phase="pilot_gate", job=k, start_utc="", wall_s=json.dumps(pr[k]), exit="",
                                killed=""))
    return 0 if ok else 9


# ------------------------------------------------------------------ analyze
def load_ladder():
    rows = list(csv.DictReader(open(os.path.join(OUT, "ladder.csv"))))
    assert len({(r["S1_omega"], r["S1_C_1d"]) for r in rows}) == 1
    return rows, float(rows[0]["S1_omega"]), float(rows[0]["S1_C_1d"])


def quantities(get, R0, om, C):
    """get(kind, R) -> row or None. Returns dict of PREREG sec. 2 quantities or None if incomplete."""
    s0 = get("single0", 0.0)
    rs = {R: get("two", float(R)) for R in (R0 - 1, R0, R0 + 1)}
    if s0 is None or any(v is None for v in rs.values()):
        return None
    E1, Q1 = float(s0["E_tot"]), float(s0["Q_tot"])

    def EQ(R):
        r = rs[R]
        w_ad = (1.0 - C / R) * om
        return (float(r["E_tot"]) - 2 * E1) - w_ad * (float(r["Q_tot"]) - 2 * Q1)
    c = rs[R0]
    Lr = float(c["Lr"])
    Fcorr, Fraw = float(c["F_ext"]), float(c["F_raw"])
    FN = -(E1 * E1) / (4 * math.pi * R0 * R0)
    Fmono = tail(R0, 0.0, C) - tail(R0, Lr, C)
    D1 = -(EQ(R0 + 1) - EQ(R0 - 1)) / 2.0
    solves = [s0] + [rs[R] for R in (R0 - 1, R0, R0 + 1)]
    return dict(X1=Fcorr / FN, X2=Fraw / Fmono, X3=D1 / Fcorr, EQ=EQ(R0), D1=D1, Fcorr=Fcorr, Fraw=Fraw, FN=FN,
                Fmono=Fmono, E1=E1, solves=solves)


def tests(q):
    return dict(a1=(q["Fcorr"] < 0 and q["D1"] < 0), a3=abs(q["X1"] - 1) <= TEST_THR,
                b=abs(q["X2"] - 1) <= TEST_THR, c=abs(q["X3"] - 1) <= TEST_THR)


SEV = ["CAP-NEGLIGIBLE", "CAP-SMALL", "REFERENCE-UNCONVERGED", "CAP-MATERIAL",
       "CAP-MATERIAL (REFERENCE-UNCONVERGED)", "NOT-DETERMINED (operational failure)", "UNCERTIFIED"]


def cmd_analyze():
    rows, om, C = load_ladder()
    rg_ok = all(r["raw_identical"] == "1" and r["cfg_identical"] in ("1", "NA(single0 has no configs.csv row; "
                                                                      "covered via E1,Q1 columns)")
                for r in csv.DictReader(open(os.path.join(OUT, "reguard.csv"))))
    lad = [r for r in rows if r["phase"] == "ladder"]
    nref = max(int(r["max_iter"]) for r in lad) if lad else None
    r0_run = sorted({int(float(r["R"])) for r in lad if r["kind"] == "two" and int(float(r["R"])) in (30, 36)})

    def getter(cap):
        idx = {(r["kind"], float(r["R"])): r for r in lad if int(r["cap"]) == cap}
        return lambda k, R: idx.get((k, R))

    caps = [500, 5000, 20000, nref]
    capname = {500: "500", 5000: "5000", 20000: "20000", nref: "ref"}
    V = []
    tables = []
    verdicts = {}
    for R0 in (30, 36):
        if R0 not in r0_run:
            verdicts[R0] = "NOT-RUN (dropped by pilot gate, PREREG sec. 4)"
            V.append(dict(R0=R0, item="verdict", cap="", value=verdicts[R0], note=""))
            continue
        Q = {c: quantities(getter(c), R0, om, C) for c in caps}
        if Q[nref] is None:
            verdicts[R0] = "NOT-DETERMINED (operational failure)"
            V.append(dict(R0=R0, item="verdict", cap="", value=verdicts[R0], note="reference solve(s) missing"))
            continue
        ref = Q[nref]
        T = {c: tests(Q[c]) for c in caps}
        for c in caps:
            q = Q[c]
            row = dict(R0=R0, cap=capname[c], iters_max=max(int(s["n"]) for s in q["solves"]),
                       all_converged=int(all(int(s["converged"]) for s in q["solves"])),
                       max_update_max=max(float(s["max_update"]) for s in q["solves"]),
                       res_max_max=max(float(s["res_max"]) for s in q["solves"]),
                       res_l2_max=max(float(s["res_l2"]) for s in q["solves"]),
                       X1=q["X1"], X2=q["X2"], X3=q["X3"], EQ=q["EQ"],
                       dX1_pp=100 * (q["X1"] - ref["X1"]), dX2_pp=100 * (q["X2"] - ref["X2"]),
                       dX3_pp=100 * (q["X3"] - ref["X3"]), dEQ_rel_pct=100 * (q["EQ"] / ref["EQ"] - 1),
                       a1=T[c]["a1"], a3=T[c]["a3"], b=T[c]["b"], c=T[c]["c"])
            tables.append(row)
            for k in ("X1", "X2", "X3"):
                V.append(dict(R0=R0, item="d%s_pp" % k, cap=capname[c], value=100 * (q[k] - ref[k]), note=""))
        d5 = {k: abs(100 * (Q[5000][k] - ref[k])) for k in ("X1", "X2", "X3")}
        flips = [t for t in ("a1", "a3", "b", "c") if T[5000][t] != T[nref][t]]
        material = max(d5.values()) >= MAT_PP or bool(flips)
        negl = max(d5.values()) <= NEG_PP and not flips
        # reference convergence (PREREG sec. 3)
        unconv = [s for s in ref["solves"] if int(s["converged"]) == 0]
        RU = False
        rem = {}
        if unconv:
            rho = max(float(s["rho1"]) for s in unconv)
            n_ref = min(int(s["n"]) for s in unconv)
            if not (0 < rho < 1):
                RU = True
                rem = {k: float("inf") for k in ("X1", "X2", "X3")}
            else:
                qf = rho ** (n_ref - 20000)
                for k in ("X1", "X2", "X3"):
                    rem[k] = abs(100 * (ref[k] - Q[20000][k])) * qf / (1 - qf) if qf < 1 else float("inf")
                RU = max(rem.values()) >= NEG_PP
            V.append(dict(R0=R0, item="ref_geometric_remaining_pp_max", cap="ref", value=max(rem.values()),
                          note="rho=%.10f n_ref=%d" % (rho, n_ref)))
        V.append(dict(R0=R0, item="ref_all_converged", cap="ref", value=int(not unconv), note=""))
        # discriminating control (PREREG sec. 6), evaluated at R0=30 only
        if R0 == 30:
            q5, q05 = Q[5000], Q[500]
            resid_ok = all(float(a["res_max"]) > float(b["res_max"]) for a, b in zip(q05["solves"], q5["solves"]))
            qty_ok = False
            for k in ("X1", "X3"):
                a500 = abs(100 * (q05[k] - ref[k]))
                a5k = abs(100 * (q5[k] - ref[k]))
                if a500 >= CTRL_FACTOR * a5k or a500 >= CTRL_PP:
                    qty_ok = True
            ctrl = resid_ok and qty_ok
            V.append(dict(R0=30, item="control_discriminating", cap="500", value=int(ctrl),
                          note="residual_condition=%d quantity_condition=%d" % (resid_ok, qty_ok)))
            verdicts["control"] = ctrl
        ctrl = verdicts.get("control", False)
        if material and RU:
            v = "CAP-MATERIAL (REFERENCE-UNCONVERGED)"
        elif material:
            v = "CAP-MATERIAL"
        elif RU:
            v = "REFERENCE-UNCONVERGED"
        elif negl and ctrl:
            v = "CAP-NEGLIGIBLE"
        else:
            v = "CAP-SMALL"
        note = "max|d|@5000=%.4fpp flips=%s" % (max(d5.values()), ",".join(flips) or "none")
        if negl and not ctrl and not material and not RU:
            note += "; CAP-NEGLIGIBLE blocked: control non-discriminating"
        if not rg_ok:
            note += "; would-be verdict " + v
            v = "UNCERTIFIED"
        verdicts[R0] = v
        V.append(dict(R0=R0, item="verdict", cap="", value=v, note=note))
    # checkpoint == separate-run equivalence (PREREG sec. 4 (i), (ii)); added after freeze, see REPORT sec. 2
    cmpf = [k for k in CK_FIELDS if k != "wall_s"]

    def equiv(pa, pb, caps_):
        A = {(r["kind"], float(r["R"]), int(r["cap"])): r for r in rows if r["phase"] == pa}
        Bm = {(r["kind"], float(r["R"]), int(r["cap"])): r for r in rows if r["phase"] == pb}
        keys_ = [k for k in A if k[2] in caps_ and k in Bm]
        bad = [k for k in keys_ if any(A[k][f] != Bm[k][f] for f in cmpf)]
        return len(keys_), bad
    n1, bad1 = equiv("reguard", "ladder", (5000,))
    n2, bad2 = equiv("pilot", "ladder", (500, 5000, 20000))
    V.append(dict(R0="all", item="equiv_reguard_vs_ladder_cap5000", cap="5000", value=int(n1 == 7 and not bad1),
                  note="%d rows compared, %d fields each (all but wall_s); mismatches=%s" % (n1, len(cmpf), bad1)))
    V.append(dict(R0=30, item="equiv_pilot_vs_ladder_R30", cap="500,5000,20000", value=int(n2 == 3 and not bad2),
                  note="%d rows compared, %d fields each (all but wall_s); mismatches=%s" % (n2, len(cmpf), bad2)))
    run_v = [verdicts[R0] for R0 in (30, 36) if verdicts[R0] in SEV]
    overall = max(run_v, key=SEV.index) if run_v else "NOT-DETERMINED (operational failure)"
    V.append(dict(R0="overall", item="verdict", cap="", value=overall,
                  note="R0 covered: %s; reguard=%s" % ([R0 for R0 in (30, 36) if verdicts[R0] in SEV],
                                                       "PASS" if rg_ok else "FAIL")))
    with open(os.path.join(OUT, "verdict.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["R0", "item", "cap", "value", "note"], lineterminator="\n")
        w.writeheader()
        for r in V:
            w.writerow({k: ("%.6g" % v if isinstance(v, float) else v) for k, v in r.items()})
    # ---- report tables (markdown) ----
    print("re-guard:", "PASS" if rg_ok else "FAIL", "| N_ref =", nref, "| R0 run:", r0_run)
    print("\n| R0 | cap | max iters | all conv | max update (max) | res_max (max) | res_L2 (max) | F_corr/F_N | "
          "F_raw/F_mono | D1/F_corr | E_int^Q | Δ1 pp | Δ2 pp | Δ3 pp | ΔE^Q % | a1 | a3 | b | c |")
    print("|" + "---|" * 19)
    for t in tables:
        print("| %d | %s | %d | %d | %.3e | %.3e | %.3e | %.6f | %.6f | %.6f | %.7f | %+.4f | %+.4f | %+.4f | %+.4f |"
              " %s | %s | %s | %s |" % (t["R0"], t["cap"], t["iters_max"], t["all_converged"], t["max_update_max"],
                                       t["res_max_max"], t["res_l2_max"], t["X1"], t["X2"], t["X3"], t["EQ"],
                                       t["dX1_pp"], t["dX2_pp"], t["dX3_pp"], t["dEQ_rel_pct"],
                                       *("P" if t[k] else "F" for k in ("a1", "a3", "b", "c"))))
    print("\n| kind | R | cap | n | conv | max update | rho1 | rho2 | res_max | res_L2 | res_jac_max | "
          "sigma_err_est | wall_s |")
    print("|" + "---|" * 13)
    for r in sorted(lad, key=lambda r: (r["kind"], float(r["R"]), int(r["cap"]))):
        print("| %s | %g | %s | %s | %s | %.3e | %s | %s | %.3e | %.3e | %.3e | %s | %s |" % (
            r["kind"], float(r["R"]), r["cap"], r["n"], r["converged"], float(r["max_update"]), r["rho1"], r["rho2"],
            float(r["res_max"]), float(r["res_l2"]), float(r["res_jac_max"]), r["sigma_err_est"], r["wall_s"]))
    print("\nVERDICTS")
    for r in V:
        print("  ", r)
    return 0


def cmd_derived():
    """Post-hoc derived numbers quoted in REPORT.md (not used by any verdict). Reads ladder.csv + timing.csv."""
    rows, om, C = load_ladder()
    lad = [r for r in rows if r["phase"] == "ladder"]
    nref = max(int(r["max_iter"]) for r in lad)
    g = {(r["kind"], float(r["R"]), int(r["cap"])): r for r in lad}
    keys = lambda R0: [("single0", 0.0)] + [("two", float(R)) for R in (R0 - 1, R0, R0 + 1)]
    for R0 in (30, 36):
        Q = {c: quantities(lambda k, R, c=c: g.get((k, R, c)), R0, om, C) for c in (500, 5000, nref)}
        a, b, z = Q[5000], Q[nref], Q[500]
        print("R0 %d" % R0)
        print("  B6c test metrics (X-1)%%: cap5000 a3=%.4f b=%.4f c=%.4f | ref a3=%.4f b=%.4f c=%.4f" % (
            100 * (a["X1"] - 1), 100 * (a["X2"] - 1), 100 * (a["X3"] - 1), 100 * (b["X1"] - 1),
            100 * (b["X2"] - 1), 100 * (b["X3"] - 1)))
        print("  margin to 2%% at ref (pp): a3=%.4f b=%.4f c=%.4f" % tuple(
            2 - abs(100 * (b[k] - 1)) for k in ("X1", "X2", "X3")))
        print("  E_int^Q cap5000=%.7f ref=%.7f diff=%.3e | E1 diff=%.3e | D1 rel change %.4f%% | F_corr rel change "
              "%.5f%%" % (a["EQ"], b["EQ"], a["EQ"] - b["EQ"], a["E1"] - b["E1"], 100 * (a["D1"] / b["D1"] - 1),
                          100 * (a["Fcorr"] / b["Fcorr"] - 1)))
        n_ref = min(int(g[(k, R, nref)]["n"]) for k, R in keys(R0))
        rho = max(float(g[(k, R, nref)]["rho1"]) for k, R in keys(R0))
        q = rho ** (n_ref - 5000)
        for k in ("X1", "X2", "X3"):
            d5, d05 = 100 * (a[k] - b[k]), 100 * (z[k] - b[k])
            print("  %s: d5000=%+.5f pp d500=%+.5f pp ratio=%.2f | geometric tail beyond ref (5000->ref, rho=%.10f,"
                  " n_ref_min=%d): %.2e pp" % (k, d5, d05, d05 / d5, rho, n_ref, abs(d5) * q / (1 - q)))
        print("  asymptotic-geometric prediction of d500/d5000 = rho^-4500 = %.2f" % (rho ** -4500))
    T = {(r["phase"], r["job"]): r for r in csv.DictReader(open(os.path.join(OUT, "timing.csv")))}
    tp = float(T[("pilot", "two_30")]["wall_s"])
    npil = int(g[("two", 30.0, nref)]["n"])
    tl = float(T[("ladder", "two_30")]["wall_s"])
    tau = tp / npil
    print("pilot per-iteration (actual %d iterations): %.4e s | PREREG formula t_p/20000 = %.4e s" % (
        npil, tau, tp / 20000))
    print("ladder R=30 per-iteration with 4 concurrent processes: %.4e s | kappa_obs = %.3f" % (tl / npil, tl / tp))
    for name, Nr, Nz in [("G_ref", 256, 641), ("G_h32", 200, 501), ("G_h16", 400, 1001), ("G_r40", 160, 641),
                         ("G_r52", 208, 641), ("G_r80", 320, 641), ("G_z60", 256, 481), ("G_z100", 256, 801),
                         ("Lrho96_Lz120", 384, 961), ("Lrho128_Lz120", 512, 961)]:
        print("  %-14s cells=%6d ratio=%.3f tau_single~%.3e s/iter (cell-linear scaling assumption)" % (
            name, Nr * Nz, Nr * Nz / (256 * 641), tau * Nr * Nz / (256 * 641)))
    return 0


def main(argv):
    if not argv:
        print(__doc__); return 2
    c = argv[0]
    if c == "build":
        return cmd_build()
    if c == "reguard":
        return cmd_reguard()
    if c == "pilot":
        return cmd_pilot()
    if c == "ladder":
        nref = int(argv[argv.index("--nref") + 1])
        r0s = [int(x) for x in argv[argv.index("--r0") + 1].split(",")] if "--r0" in argv else [30, 36]
        return cmd_ladder(nref, r0s)
    if c == "collect":
        return cmd_collect()
    if c == "analyze":
        return cmd_analyze()
    if c == "derived":
        return cmd_derived()
    print(__doc__); return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
