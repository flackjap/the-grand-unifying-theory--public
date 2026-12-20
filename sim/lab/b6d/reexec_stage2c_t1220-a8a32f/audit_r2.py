#!/usr/bin/env python3
"""Revision r2 audit (AMENDMENT-A2.md A2.6): per-cell comparison classes and the PREREG_STAGE2C sec. 4 pilot/budget
gate evaluated from the recorded numbers. Reads committed files only; information only (enters no verdict).

  python3 -I audit_r2.py <outdir>       (from the repository root)
Writes <outdir>/cells.csv and <outdir>/pilot_gate.txt. Exit 0 iff every internal consistency check holds.
The frozen driver is imported read-only for its constants and formulas (NN, PILOT, ORDER, CELL, KAPPA, BUDGET_S,
jobname, verdicts); bytecode writing is disabled so nothing is written next to it.
"""
import csv
import importlib.util
import math
import os
import sys

sys.dont_write_bytecode = True
REF = "data/lab/b6d/stage2c"
CAND = "data/lab/b6d/reexec_stage2c-t1220-a8a32f"
DRV = "sim/lab/b6d/stage2c/run_stage2c.py"


def load_driver():
    spec = importlib.util.spec_from_file_location("run_stage2c_frozen", DRV)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)  # module body defines constants and functions only (no I/O at import)
    return m


def rows(p):
    return list(csv.DictReader(open(p, newline="")))


def status(timing):
    """job -> list of (phase, exit, killed) over all rows (r0 and r1 rerun rows)."""
    st = {}
    for r in timing:
        if r["job"] in ("__command__", "__skipped__"):
            continue
        st.setdefault(r["job"], []).append((r["phase"], r["exit"], r["killed"]))
    return st


def completed(lst):
    return any(e == "0" and k == "False" for _, e, k in lst)


def main(out):
    d = load_driver()
    checks = []
    tR, tC = rows(os.path.join(REF, "timing.csv")), rows(os.path.join(CAND, "timing.csv"))
    sR, sC = status(tR), status(tC)
    # ---------------- binding output rows fed by each job (P4/A1 binding fields)
    lad = {k: {(r["grid"], r["bc"]): r for r in rows(os.path.join(k, "ladder.csv"))} for k in (REF, CAND)}
    tol = {k: {(r["grid"], r["bc"]): r for r in rows(os.path.join(k, "tolerance.csv"))} for k in (REF, CAND)}
    rep = {k: rows(os.path.join(k, "repro.csv")) for k in (REF, CAND)}
    ck = {k: {} for k in (REF, CAND)}
    for k in (REF, CAND):
        for r in rows(os.path.join(k, "ck_rows.csv")):
            r = {c: v for c, v in r.items() if c != "wall_s"}  # wall_s excluded (P4)
            ck[k].setdefault(r["job"], []).append(r)
    pil = {k: rows(os.path.join(k, "pilot.csv"))[-1] for k in (REF, CAND)}

    def blank(row):
        """aggregate row whose output fields (all columns after source_grid_id, else after bc) are empty"""
        ks = list(row)
        k0 = ks.index("source_grid_id") + 1 if "source_grid_id" in ks else ks.index("bc") + 1
        return all(row[c] == "" for c in ks[k0:])

    def fed(job):
        """Revision r3 (AMENDMENT-A3.md A3.1/A3.2; review F1, F3c). Returns (per_job, aggregate, blank_rows):
        per_job   = [(name, kind, agree)] own rows of this job (kind FULL: repro.csv / ck_rows.csv; PILOT: pilot.csv);
        aggregate = [(name, agree)] 4-solve grid aggregates computed by the frozen cmd_analyze() from this job;
        blank_rows = aggregate rows the job would feed that are empty in both files (not counted as binding)."""
        g, rest = job.split("__", 1)
        kindR, bc, tolv = rest.split("__")
        tolv = tolv.replace("tol", "")
        kind, R = kindR.rsplit("_", 1)
        cell = (kind, float(R)) in d.CELL
        per, agg, bl = [], [], []
        rr = [r for r in rep[REF] if r["job"] == job]
        if rr:
            per.append(("repro.csv[%s] (%d rows)" % (job, len(rr)), "FULL",
                        rr == [r for r in rep[CAND] if r["job"] == job]))
        if job in ck[REF] or job in ck[CAND]:
            per.append(("ck_rows.csv[%s] (%d rows, wall_s excl.)" % (job, len(ck[REF].get(job, []))), "FULL",
                        ck[REF].get(job) == ck[CAND].get(job)))
        if job == pil[REF]["pilot"]:
            kk = ("pilot", "pilot_ok", "iters")
            per.append(("pilot.csv[pilot,pilot_ok,iters]", "PILOT", all(pil[REF][c] == pil[CAND][c] for c in kk)))
        keys = []
        if cell and tolv == "1e-11":
            keys += [("ladder.csv", lad, lg, bc) for lg in [g] + [a for a, src in d.ALIAS.items() if src == g]
                     if (lg, bc) in lad[REF]]
        if cell and (g, bc) in tol[REF]:
            keys.append(("tolerance.csv", tol, g, bc))
        for fn, tab_, kg, kb in keys:
            a, b = tab_[REF][(kg, kb)], tab_[CAND].get((kg, kb))
            nm = "%s[%s,%s]" % (fn, kg, kb)
            if blank(a) and b is not None and blank(b):
                bl.append(nm + ":blank-in-both")
            else:
                agg.append((nm, a == b))
        return per, agg, bl

    # ---------------- per-cell table
    jobs = list(dict.fromkeys(list(sR) + list(sC)))
    # cells of commands skipped in both runs (never run): construct their names with the frozen driver formula
    for g in d.ORDER:
        for bc in ("two", "origin"):
            for kind, R in d.CELL:
                j = d.jobname(g, kind, R, bc)
                if j not in jobs and (g, kind, R, bc) != d.PILOT:
                    jobs.append(j)
    tab = [["job", "archived_rows", "archived_completed", "regenerated_rows", "regenerated_completed", "class",
            "per_job_coverage", "per_job_rows", "per_job_agreement", "aggregate_rows_fed", "aggregate_agreement",
            "blank_aggregate_rows", "binding_agreement"]]
    ncls = {"a": 0, "b": 0, "n": 0}
    cov = {"PER-JOB-FULL": [], "PER-JOB-PILOT": [], "AGGREGATE-ONLY": [], "NONE": []}
    disagree, disagree_agg = [], []
    for j in jobs:
        a, c = completed(sR.get(j, [])), completed(sC.get(j, []))
        cls = "a" if a and c else ("b" if a or c else "n")
        ncls[cls] += 1
        per, agg, bl = fed(j) if cls == "a" else ([], [], [])
        if cls == "a":
            kinds = {k for _, k, _ in per}
            cv = ("PER-JOB-FULL" if "FULL" in kinds else "PER-JOB-PILOT" if "PILOT" in kinds else
                  "AGGREGATE-ONLY" if agg else "NONE")
            cov[cv].append(j)
        else:
            cv = ""
        pa = "" if cls != "a" or not per else ("IDENTICAL" if all(x for _, _, x in per) else "DIFFERENT")
        aa = "" if cls != "a" or not agg else ("IDENTICAL" if all(x for _, x in agg) else "DIFFERENT")
        allb = [x for _, _, x in per] + [x for _, x in agg]
        agree = "" if cls != "a" else ("NO-BINDING-ROW" if not allb else
                                       "IDENTICAL" if all(allb) else "DIFFERENT")
        if pa == "DIFFERENT":
            disagree.append(j)
        if aa == "DIFFERENT":
            disagree_agg.append(j)
        fmt = lambda lst: ";".join("%s:exit=%s:killed=%s" % x for x in lst) or "-"
        tab.append([j, fmt(sR.get(j, [])), int(a), fmt(sC.get(j, [])), int(c), cls, cv,
                    ";".join(n for n, _, _ in per), pa, ";".join(n for n, _ in agg), aa, ";".join(bl), agree])
    with open(os.path.join(out, "cells.csv"), "w", newline="") as fh:
        csv.writer(fh, lineterminator="\n").writerows(tab)

    # ---------------- pilot GO rule (PREREG_STAGE2C sec. 4; driver cmd_pilot)
    P = d.PILOT[0]
    c_tol = 4 * d.KAPPA * (d.NN("G_h16") / d.NN(P)) ** 1.5
    c_g = {g: d.KAPPA * math.ceil((7 if g == P else 8) / 4) * (d.NN(g) / d.NN(P)) ** 1.5 for g in d.ORDER}
    cT = c_tol + sum(c_g.values())
    L = ["Pilot GO rule (PREREG_STAGE2C.md sec. 4; run_stage2c.py cmd_pilot): GO iff pilot_ok and "
         "T_proj + used <= BUDGET_S, T_proj = c * t_p with c from the frozen grid sizes and KAPPA only",
         "frozen constants: BUDGET_S = %.1f s, KAPPA = %.2f, pilot grid %s, NN(pilot) = %d" % (
             d.BUDGET_S, d.KAPPA, P, d.NN(P)),
         "c = 4*KAPPA*(NN(G_h16)/NN(P))^1.5 + sum_g KAPPA*ceil(n_g/4)*(NN(g)/NN(P))^1.5 = %.6f" % cT]
    res = {}
    for tag, k, tim in (("archived", REF, tR), ("regenerated", CAND, tC)):
        p = pil[k]
        tp, T, used = float(p["t_p_s"]), float(p["T_proj_s"]), float(p["used_s"])
        cmd = {r["phase"]: float(r["wall_s"]) for r in tim if r["job"] == "__command__" and r["phase"] in
               ("repro", "pilot")}
        go = p["pilot_ok"] == "1" and cT * tp + used <= d.BUDGET_S
        res[tag] = (tp, T, used, go)
        checks.append(("%s T_proj recomputed = c*t_p within print rounding" % tag, abs(cT * tp - T) <= 0.05 + 1e-9))
        checks.append(("%s used_s = repro + pilot __command__ walls within rounding" % tag,
                       abs(cmd["repro"] + cmd["pilot"] - used) <= 0.05 + 1e-9))
        checks.append(("%s recorded decision equals the rule" % tag,
                       p["decision"] == ("GO" if go else "PARTIAL-GO")))
        L.append("%s: pilot_ok=%s iters=%s t_p=%.3f s -> c*t_p=%.2f (recorded T_proj %.1f); used=%.1f "
                 "(repro %.3f + pilot %.3f); T_proj+used=%.1f %s 1500 -> rule gives %s, recorded %s" % (
                     tag, p["pilot_ok"], p["iters"], tp, cT * tp, T, used, cmd["repro"], cmd["pilot"], T + used,
                     "<=" if T + used <= d.BUDGET_S else ">", "GO" if go else "PARTIAL-GO", p["decision"]))
    same_solver = all(pil[REF][c] == pil[CAND][c] for c in ("pilot", "pilot_ok", "iters"))
    checks.append(("solver-derived pilot inputs (pilot, pilot_ok, iters) identical", same_solver))
    tpR, TR, uR, _ = res["archived"]
    tpC, TC, uC, _ = res["regenerated"]
    L += ["solver-derived inputs of the rule identical in both runs: %s (pilot_ok=%s, iters=%s)" % (
              same_solver, pil[REF]["pilot_ok"], pil[REF]["iters"]),
          "the only remaining inputs are t_p and used (wall-clock); ratios regenerated/archived: t_p %.4f, used %.4f, "
          "T_proj+used %.4f" % (tpC / tpR, uC / uR, (TC + uC) / (TR + uR)),
          "archived decision flips to GO iff T_proj+used <= 1500, i.e. under a uniform speed-up factor "
          "<= %.4f (1500/%.1f); observed factor %.4f" % (d.BUDGET_S / (TR + uR), TR + uR, (TC + uC) / (TR + uR)),
          "t_p threshold at the archived used_s: GO iff t_p <= (1500-%.1f)/c = %.3f s (archived t_p %.3f)" % (
              uR, (d.BUDGET_S - uR) / cT, tpR),
          "t_p threshold at the regenerated used_s: GO iff t_p <= (1500-%.1f)/c = %.3f s (regenerated t_p %.3f)" % (
              uC, (d.BUDGET_S - uC) / cT, tpC),
          "", "Per-command gate (run_stage2c.py gate): skip iff LEFT_MIN < 12 or used + projection > 1500; "
          "projection_g = c_g * t_p (tol: c_tol * t_p); used = sum of __command__ walls before the command"]
    seen = set()
    for tag, tim, tp in (("archived", tR, tpR), ("regenerated", tC, tpC)):
        used = 0.0
        for r in tim:
            if r["phase"].startswith("rerun_"):
                break  # archived r1 rows come after the r0 sequence
            ph = r["phase"]
            if ph in ("tol",) or ph.startswith("ladder_"):
                if r["job"] in ("__command__", "__skipped__") and (tag, ph) not in seen:
                    seen.add((tag, ph))
                    g = ph.replace("ladder_", "")
                    proj = (c_tol if ph == "tol" else c_g[g]) * tp
                    bskip = used + proj > d.BUDGET_S
                    L.append("  %s %-16s used %7.1f + projection %6.1f = %7.1f -> budget branch %s; recorded %s" % (
                        tag, ph, used, proj, used + proj, "SKIP" if bskip else "run",
                        "SKIPPED" if r["job"] == "__skipped__" else "run"))
                    if tag == "archived":
                        checks.append(("archived %s: recorded outcome equals budget branch" % ph,
                                       bskip == (r["job"] == "__skipped__")))
            if r["job"] == "__command__":
                used += float(r["wall_s"])
    # ---------------- counterfactual budget gate on this host without D0 (AMENDMENT-A3.md A3.3; review F2)
    def walls(tim):
        w = {}
        for r in tim:
            if r["phase"].startswith("rerun_"):
                break
            if r["job"] == "__command__":
                w[r["phase"]] = float(r["wall_s"])
        return w
    wC = walls(tC)
    sk = ["S125_H16", "S150_H20", "S150_H16"]
    U = sum(wC.values())  # used when the first skipped command was gated (D0-conditioned for the later two)
    pj = {g: c_g[g] * tpC for g in sk}
    ratios = {ph: wC[ph] / ((c_tol if ph == "tol" else c_g[ph.replace("ladder_", "")]) * tpC)
              for ph in wC if ph == "tol" or ph.startswith("ladder_")}
    rmax = max(ratios.values())
    cap1 = min(d.HARD_CAP_S, d.BUDGET_S - U)
    worst2 = U + cap1 + pj["S150_H20"]
    wstar = d.BUDGET_S - U - pj["S150_H16"]
    checks.append(("regenerated: S125_H16 passes the budget branch at the recorded used", U + pj["S125_H16"] <= d.BUDGET_S))
    checks.append(("regenerated: S150_H20 passes the budget branch even if S125_H16 runs to its cap",
                   worst2 <= d.BUDGET_S))
    L += ["", "Counterfactual budget gate on this host WITHOUT D0 (AMENDMENT-A3 A3.3; review F2). Premise: "
          "B6D2C_LEFT_MIN >= 12 at every command (an invocation property, not solver output). The three sums above "
          "for the skipped regenerated commands hold used = %.1f s fixed, which is true only because D0 skipped the "
          "preceding command(s); they are not the sequential counterfactual." % U,
          "  S125_H16: used %.1f + projection %.1f = %.1f <= 1500 -> passes (start guaranteed); its cap = "
          "min(HARD_CAP_S %.0f, 1500 - used) = %.1f s" % (U, pj["S125_H16"], U + pj["S125_H16"], d.HARD_CAP_S, cap1),
          "  S150_H20: worst case used <= %.1f + w(S125_H16) <= %.1f + %.1f (+ poll/kill slack); + projection %.1f = "
          "%.1f <= 1500 -> passes (start guaranteed provided the slack is < %.1f s)" % (
              U, U, cap1, pj["S150_H20"], worst2, d.BUDGET_S - worst2),
          "  S150_H16: passes iff w(S125_H16) + w(S150_H20) <= 1500 - %.1f - %.1f = %.1f s -> NOT DETERMINED "
          "(those command walls were never measured; no solve was re-run)" % (U, pj["S150_H16"], wstar),
          "  observed actual/projection ratios of the regenerated gated commands: %s; max %.3f" % (
              ", ".join("%s %.3f" % (k, v) for k, v in ratios.items()), rmax)]
    for lab_, r in (("ratio 1 (projection)", 1.0), ("ratio %.3f (max observed)" % rmax, rmax)):
        w1, w2, w3 = (r * pj[g] for g in sk)
        u2, u3 = U + w1, U + w1 + w2
        c2, c3 = min(d.HARD_CAP_S, d.BUDGET_S - u2), min(d.HARD_CAP_S, d.BUDGET_S - u3)
        g3 = u3 + pj["S150_H16"] <= d.BUDGET_S
        L.append("  ESTIMATE at %s: w(S125_H16)=%.1f (cap %.1f, %s), w(S150_H20)=%.1f (cap %.1f, %s), sum %.1f %s "
                 "%.1f -> S150_H16 gate %s; if started, w(S150_H16)=%.1f vs cap %.1f (%s)" % (
                     lab_, w1, cap1, "within" if w1 <= cap1 else "EXCEEDS", w2, c2, "within" if w2 <= c2 else
                     "EXCEEDS", w1 + w2, "<=" if w1 + w2 <= wstar else ">", wstar, "passes" if g3 else "SKIPS",
                     w3, c3, "within" if w3 <= c3 else "EXCEEDS"))
    L.append("  passing the gate means the command is started; completion of its jobs within the cap is not "
             "guaranteed and was not observed. These estimates are not results.")
    # ---------------- archived stage-2c summary verdicts from the set of run cells (frozen verdicts())
    sm = open(os.path.join(REF, "summary.txt")).read().splitlines()
    vx = [l for l in sm if l.startswith("VERDICT X3 limit:")][0]
    vb = [l for l in sm if l.startswith("VERDICT BC comparison:")][0]
    empty = sorted({g for (g, bc), r in lad[REF].items() if r["X3"] == ""})
    lim, bcv, _, _, _ = d.verdicts({"ok": False}, {"ok": False})
    L += ["", "Archived stage-2c summary verdicts: %r; %r" % (vx, vb),
          "ladder grids with empty X3 in the committed ladder.csv: %s (= the three commands skipped by the budget "
          "branch, plus none other)" % empty,
          "run_stage2c.py extrapolate(): any missing (s,h) cell -> ok=False ('missing/unconverged cell'); "
          "verdicts() with ok=False -> (%s, %s)" % (lim, bcv)]
    checks.append(("empty-X3 grids are exactly the budget-skipped grids",
                   empty == sorted(["S125_H16", "S150_H16", "S150_H20"])))
    checks.append(("frozen verdicts() on a missing-cell table reproduces the archived lines",
                   vx.endswith(lim) and vb.endswith(bcv)))
    L += ["", "Per-cell classes (cells.csv): (a) completed in both: %d; (b) completed in only one run: %d; "
          "(n) run in neither: %d" % (ncls["a"], ncls["b"], ncls["n"]),
          "class (a) per-job output coverage (AMENDMENT-A3 A3.1): PER-JOB-FULL %d (with a repro.csv row %d, with a "
          "ck_rows.csv row %d); PER-JOB-PILOT %d %s; AGGREGATE-ONLY %d; NONE %d" % (
              len(cov["PER-JOB-FULL"]), sum(1 for j in cov["PER-JOB-FULL"] if any(r["job"] == j for r in rep[REF])),
              sum(1 for j in cov["PER-JOB-FULL"] if j in ck[REF]), len(cov["PER-JOB-PILOT"]), cov["PER-JOB-PILOT"],
              len(cov["AGGREGATE-ONLY"]), len(cov["NONE"])),
          "AGGREGATE-ONLY jobs (no own row in any committed output; verified only through the 4-solve grid aggregates "
          "they feed): %s" % cov["AGGREGATE-ONLY"],
          "class (a) jobs with a binding-field disagreement in a per-job output row: %d %s" % (len(disagree), disagree),
          "class (a) jobs feeding a binding aggregate row that disagrees: %d %s" % (len(disagree_agg), disagree_agg),
          ""]
    L += ["CHECK %s: %s" % ("OK" if v else "FAILED", n) for n, v in checks]
    allok = all(v for _, v in checks)
    L.append("AUDIT CHECKS: %s" % ("ALL OK" if allok else "FAILED"))
    open(os.path.join(out, "pilot_gate.txt"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
