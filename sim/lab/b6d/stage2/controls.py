#!/usr/bin/env python3
"""B6d stage 2a, revisions r1/r2: failure-path controls for run_stage2.py (review findings R1 and R5).

Run from the repository root:  python3 -I sim/lab/b6d/stage2/controls.py
It never runs the solver. Analyzer controls feed perturbed copies of the committed ladder.csv / gate.csv
to `run_stage2.py analyze` via B6D2_OUT in $LAB_SCRATCH/b6d2_controls. Launch-guard controls run `pilot` and
`ladder` with B6D2_BIN pointing to trivial stand-in executables. The committed data are only read.
Writes data/lab/b6d/stage2/controls.txt (PASS/FAIL per control) and exits 1 if any control fails.
"""
import csv
import json
import os
import re
import shutil
import stat
import subprocess
import sys

ROOT = os.getcwd()
DATA = "data/lab/b6d/stage2"
DRV = "sim/lab/b6d/stage2/run_stage2.py"
BASE = os.path.join(os.environ.get("LAB_SCRATCH", os.path.join(ROOT, "data/lab/scratch")), "b6d2_controls")
NOGO = "NO-GO (pilot failed)"
VERDICT_TOKENS = re.compile(r"\b(PASS|HOLDS|no-flip|FLIP|CONFIRMED|REFUTED|SUPPORTED|EXCEEDED)\b")
results = []
os.environ.pop("B6D2_INVOCATION_LEFT_MIN", None)  # r2: secondary controls set it explicitly


def check(name, ok, detail):
    results.append((name, bool(ok), detail))


def setup(name, ladder_rows, gate=True, gate_fail=False, gate_txt=None, timing_edit=None, timing=True):
    d = os.path.join(BASE, name)
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(d)
    hdr = list(csv.DictReader(open(os.path.join(DATA, "ladder.csv"))).fieldnames)
    with open(os.path.join(d, "ladder.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=hdr, lineterminator="\n")
        w.writeheader()
        for r in ladder_rows:
            w.writerow(r)
    if gate:
        txt = open(os.path.join(DATA, "gate.csv")).read() if gate_txt is None else gate_txt
        if gate_fail:
            txt = txt.replace("GATE,ALL,,,,1,PASS,,", "GATE,ALL,,,,0,FAIL,,")
            assert "GATE,ALL,,,,0,FAIL" in txt
        open(os.path.join(d, "gate.csv"), "w").write(txt)
    if timing:  # r2: the analyzer reads per-job process records from timing.csv
        T = list(csv.DictReader(open(os.path.join(DATA, "timing.csv"))))
        th = list(T[0].keys())
        if timing_edit:
            T = timing_edit(T)
        with open(os.path.join(d, "timing.csv"), "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=th, lineterminator="\n")
            w.writeheader()
            for r in T:
                w.writerow(r)
    return d


def edit_job(phase, job, **kv):
    def f(T):
        n = 0
        for r in T:
            if r["phase"] == phase and r["job"] == job:
                r.update(kv); n += 1
        assert n == 1, (phase, job, n)
        return T
    return f


def analyze(d):
    env = dict(os.environ, B6D2_OUT=d, LAB_SCRATCH=os.path.join(d, "scr"))
    p = subprocess.run([sys.executable, "-I", DRV, "analyze"], env=env, capture_output=True, text=True)
    V = list(csv.DictReader(open(os.path.join(d, "verdict.csv")))) if os.path.exists(
        os.path.join(d, "verdict.csv")) else []
    return p, V


def vals(V, section=None, item=None, R0=None, grid=None):
    return [r for r in V if (section is None or r["section"] == section) and (item is None or r["item"] == item)
            and (R0 is None or r["R0"] == str(R0)) and (grid is None or r["grid"] == grid)]


def agg(V, sec="test"):
    return {r["item"]: r["value"] for r in V if r["section"] == sec and r["item"].endswith("_aggregate")}


rows = list(csv.DictReader(open(os.path.join(DATA, "ladder.csv"))))

# C0 baseline: unmodified copies reproduce the committed verdict.csv and summary.txt byte for byte
d = setup("C0_baseline", rows)
p, V = analyze(d)
same = all(open(os.path.join(d, f)).read() == open(os.path.join(DATA, f)).read()
           for f in ("verdict.csv", "summary.txt", "horder.csv"))
check("C0 baseline reproduces committed verdict/summary/horder", p.returncode == 0 and same,
      "exit=%d identical=%s" % (p.returncode, same))

# C1 single-soliton-only ladder (reviewer: TypeError at worst[0])
def drop_jobs(pred):  # r2: a NOT-RUN solve has neither checkpoint rows nor a process record
    return lambda T: [r for r in T if not (r["job"].count("__") == 1 and pred(r["job"].split("__")[1]))]


d = setup("C1_single_only", [r for r in rows if r["kind"] == "single0"],
          timing_edit=drop_jobs(lambda t: t.startswith("two_")))
p, V = analyze(d)
nc = [r["value"] for r in V if r["section"] in ("bound", "test", "F1")]
ok = (p.returncode == 0 and not p.stderr.strip()
      and all(r["value"] == "NOT-DETERMINED" for r in vals(V, "bound", grid="ALL"))
      and all(v.startswith("NOT-RUN") for v in agg(V).values())
      and vals(V, "F1")[0]["value"].startswith("NOT-DETERMINED")
      and vals(V, "B6C-07")[0]["value"].startswith("PARTIAL")
      and not any(VERDICT_TOKENS.search(v) for v in nc))
check("C1 single-only ladder: no exception, everything NOT-RUN / NOT-DETERMINED", ok,
      "exit=%d stderr=%r aggregates=%s F1=%s B6C-07=%s" % (p.returncode, p.stderr.strip()[-200:], agg(V),
                                                          vals(V, "F1")[0]["value"] if V else "NA",
                                                          vals(V, "B6C-07")[0]["value"] if V else "NA"))

# C2 all R0=36 stencils removed (reviewer: empty all() gave PASS at R0=36)
d = setup("C2_no_R0_36", [r for r in rows if not (r["kind"] == "two" and float(r["R"]) in (35.0, 36.0, 37.0))],
          timing_edit=drop_jobs(lambda t: t in ("two_35", "two_36", "two_37")))
p, V = analyze(d)
t36 = [r["value"] for r in V if r["section"] == "test" and r["R0"] == "36"]
ok = (p.returncode == 0
      and all(v.startswith("NOT-RUN") or v.startswith("NOT-DETERMINED") for v in t36) and len(t36) >= 14
      and all(r["value"].startswith("NOT-DETERMINED") for r in vals(V, "bound", R0=36))
      and all(r["value"] == "NOT-DETERMINED" for r in vals(V, "bound", grid="ALL"))
      and all(v.startswith("NOT-DETERMINED") for v in agg(V).values())
      and vals(V, "F1")[0]["value"].startswith("NOT-DETERMINED"))
check("C2 no R0=36 stencils: R0=36 cells NOT-RUN, a_R0_36 / aggregates / bounds / F1 NOT-DETERMINED", ok,
      "exit=%d R0=36 test values=%s aggregates=%s" % (p.returncode, sorted(set(t36)), agg(V)))

# C3 one required final row unconverged (G_h16 two R=30, final checkpoint)
mod = []
for r in rows:
    r = dict(r)
    if r["id"] == "G_h16" and r["kind"] == "two" and float(r["R"]) == 30.0 and r["cap"] == "1000000":
        r["converged"] = "0"
    mod.append(r)
d = setup("C3_unconverged", mod)
p, V = analyze(d)
cellv = [r["value"] for r in V if r["section"] == "test" and r["R0"] == "30"
         and (r["grid"] == "G_h16" or r["item"] in ("c", "a3R", "a2r"))]
bh16 = [r["value"] for r in vals(V, "bound", R0=30, grid="G_h16")]
bagg = [r["value"] for r in vals(V, "bound", grid="ALL")]
ok = (p.returncode == 0
      and all(v.startswith("NOT-DETERMINED (unconverged)") for v in cellv) and len(cellv) >= 9
      and all(v.startswith("NOT-DETERMINED") for v in agg(V).values())
      and all(("conditional" in v) or v.startswith("NOT-DETERMINED") for v in bh16)
      and all(("conditional" in v) or v.startswith("NOT-DETERMINED") for v in bagg))
check("C3 unconverged final row: dependent cells NOT-DETERMINED, aggregates NOT-DETERMINED, tail-based bound "
      "verdicts labelled conditional", ok,
      "exit=%d dependent cells=%s bound G_h16 R0=30=%s bound aggregates=%s aggregates=%s" % (
          p.returncode, sorted(set(cellv)), bh16, bagg, agg(V)))

# C4 identical checkpoints: cap-5000 rows replaced by the final rows (reviewer: unqualified no-flip)
fin = {(r["id"], r["kind"], r["R"]): r for r in rows if r["cap"] == "1000000"}
mod = []
for r in rows:
    if r["cap"] == "5000":
        r = dict(fin[(r["id"], r["kind"], r["R"])], cap="5000")
    mod.append(r)
d = setup("C4_identical_checkpoints", mod)
p, V = analyze(d)
nf = [r["value"] for r in V if "no-flip" in r["value"]]
ctl = vals(V, "control")[0]["value"] if V else "NA"
ok = (p.returncode == 0 and ctl == "non-discriminating" and len(nf) > 0
      and all("[non-discriminating ladder]" in v for v in nf) and not any("FLIP" == v[:4] for v in nf))
check("C4 identical checkpoints: control non-discriminating, every no-flip qualified", ok,
      "exit=%d control=%s no-flip values=%d qualified=%d" % (p.returncode, ctl, len(nf),
                                                            sum("[non-discriminating ladder]" in v for v in nf)))

# C5 forced gate failure (reviewer: PASS lines on stdout, exit 0)
d = setup("C5_gate_fail", rows, gate_fail=True)
p, V = analyze(d)
nonc = [r for r in V if r["section"] != "cell"]
ok = (p.returncode == 9 and not VERDICT_TOKENS.search(p.stdout)
      and not VERDICT_TOKENS.search(open(os.path.join(d, "summary.txt")).read())
      and nonc and all(r["value"] == "UNCERTIFIED" for r in nonc) and "UNCERTIFIED" in p.stdout)
check("C5 forced gate FAIL: exit 9, every verdict UNCERTIFIED, no verdict token in stdout/summary", ok,
      "exit=%d tokens in stdout=%s non-cell rows=%d all UNCERTIFIED=%s" % (
          p.returncode, sorted(set(VERDICT_TOKENS.findall(p.stdout))), len(nonc),
          all(r["value"] == "UNCERTIFIED" for r in nonc)))

# C6 gate.csv missing
d = setup("C6_gate_missing", rows, gate=False)
p, V = analyze(d)
ok = p.returncode == 9 and not VERDICT_TOKENS.search(p.stdout) and all(
    r["value"] == "UNCERTIFIED" for r in V if r["section"] != "cell")
check("C6 gate.csv missing: UNCERTIFIED, exit 9", ok, "exit=%d" % p.returncode)


# ---------- r2 (R1): receipt validation before scoring ----------
def uncert(p, V, d):
    nonc = [r for r in V if r["section"] != "cell"]
    return (p.returncode == 9 and not VERDICT_TOKENS.search(p.stdout)
            and not VERDICT_TOKENS.search(open(os.path.join(d, "summary.txt")).read())
            and nonc and all(r["value"] == "UNCERTIFIED" for r in nonc) and "UNCERTIFIED" in p.stdout
            and not [r for r in V if r["section"] == "cell"]
            and "UNCERTIFIED" in open(os.path.join(d, "horder.csv")).read())


gtxt = open(os.path.join(DATA, "gate.csv")).read()
first_g1 = gtxt.splitlines()[1]
assert first_g1.startswith("G1,single0,0.0,5000,43,1,,")
d = setup("C7_contradictory_receipt", rows, gate_txt=gtxt.replace(
    first_g1, first_g1.replace("G1,single0,0.0,5000,43,1,,", "G1,single0,0.0,5000,43,0,F_ext,")))
p, V = analyze(d)
check("C7 contradictory receipt (detail identical=0 mismatch=F_ext, summary PASS): UNCERTIFIED before scoring, "
      "exit 9", uncert(p, V, d), "exit=%d reasons=%r" % (p.returncode, [r["note"] for r in V if r["item"] == "receipt"]))
g2 = [l for l in gtxt.splitlines() if l.startswith("G2,")][0]
d = setup("C8_incomplete_receipt", rows, gate_txt=gtxt.replace(g2 + "\n", ""))
p, V = analyze(d)
check("C8 incomplete receipt (G2 comparison row removed, summary PASS): UNCERTIFIED, exit 9", uncert(p, V, d),
      "exit=%d reasons=%r" % (p.returncode, [r["note"] for r in V if r["item"] == "receipt"]))
d = setup("C9_gate_process_failed", rows, timing_edit=edit_job("gate", "G1_two_30", exit="1"))
p, V = analyze(d)
check("C9 gate process G1_two_30 exit 1 in timing.csv (comparisons identical): UNCERTIFIED, exit 9",
      uncert(p, V, d), "exit=%d reasons=%r" % (p.returncode, [r["note"] for r in V if r["item"] == "receipt"]))
d = setup("C10_timing_missing", rows, timing=False)
p, V = analyze(d)
check("C10 timing.csv missing (no gate process records): UNCERTIFIED, exit 9", uncert(p, V, d),
      "exit=%d" % p.returncode)

# ---------- r2 (R2): process status enters eligibility ----------
no_final = [r for r in rows if not (r["id"] == "G_h16" and r["kind"] == "two" and float(r["R"]) == 30.0
                                    and r["cap"] == "1000000")]
d = setup("C11_timeout_before_final", no_final,
          timing_edit=edit_job("ladder_h16_30", "G_h16__two_30", exit="-9", killed="True"))
p, V = analyze(d)
cell = vals(V, "cell", item="status", R0=30, grid="G_h16")
bnd = [r["value"] for r in vals(V, "bound", R0=30, grid="G_h16")]
dep = [r["value"] for r in V if r["section"] == "test" and r["R0"] == "30"
       and (r["grid"] == "G_h16" or r["item"] in ("c", "a3R", "a2r"))]
ok = (p.returncode == 0 and cell and cell[0]["value"] == "NOT-DETERMINED (operational: timed out)"
      and all(v == "NOT-DETERMINED (operational: timed out)" for v in bnd) and len(bnd) == 3
      and all(v == "NOT-DETERMINED (operational: timed out)" for v in dep) and len(dep) >= 9
      and all(r["value"] == "NOT-DETERMINED" for r in vals(V, "bound", grid="ALL"))
      and all(v.startswith("NOT-DETERMINED") for v in agg(V).values())
      and not any(v.startswith("NOT-RUN") for v in bnd + dep))
check("C11 killed before final checkpoint: cell/bounds/tests 'timed out' (not NOT-RUN), aggregates NOT-DETERMINED",
      ok, "exit=%d cell=%s bounds=%s dependent=%s" % (p.returncode, cell[0]["value"] if cell else "NA", bnd,
                                                     sorted(set(dep))))
d = setup("C12_killed_after_final", rows,
          timing_edit=edit_job("ladder_h16_30", "G_h16__two_30", exit="-9", killed="True"))
p, V = analyze(d)
same = all(open(os.path.join(d, f)).read() == open(os.path.join(DATA, f)).read()
           for f in ("verdict.csv", "summary.txt", "horder.csv"))
check("C12 killed after its final checkpoint was printed (PREREG sec. 5 exception): scored, outputs identical to "
      "committed", p.returncode == 0 and same, "exit=%d identical=%s" % (p.returncode, same))
d = setup("C13_job_crashed", rows, timing_edit=edit_job("ladder_r80", "G_r80__two_36", exit="1"))
p, V = analyze(d)
bnd = [r["value"] for r in vals(V, "bound", R0=36, grid="G_r80")]
ok = (p.returncode == 0 and len(bnd) == 3 and all(v == "NOT-DETERMINED (operational: job failed)" for v in bnd)
      and all(r["value"] == "NOT-DETERMINED" for r in vals(V, "bound", grid="ALL"))
      and all(v.startswith("NOT-DETERMINED") for v in agg(V).values()))
check("C13 job exit 1 with checkpoint rows present: cells 'job failed', bound and test aggregates NOT-DETERMINED",
      ok, "exit=%d bounds G_r80 R0=36=%s" % (p.returncode, bnd))

# ---------- r2 (R3): unconverged input; flip eligibility vs conditional bound estimate ----------
mod = []
for r in rows:
    r = dict(r)
    if r["id"] == "G_h16" and r["kind"] == "two" and float(r["R"]) == 30.0 and r["cap"] == "1000000":
        r["converged"] = "0"
    mod.append(r)
d = setup("C14_unconverged_horder", mod)
p, V = analyze(d)
H = list(csv.DictReader(open(os.path.join(d, "horder.csv"))))
h30 = [r for r in H if r["R0"] == "30"]
diag = vals(V, "B6C-07-diagnostic", R0=30)
ok = (p.returncode == 0 and len(h30) == 4 and all(r["converged_p"] == "NA" and r["converged_h016"] == "NA"
                                                   for r in h30)
      and len(diag) == 4 and all(r["value"].startswith("diagnostic only") for r in diag))
check("C14 unconverged final checkpoint in the h-set: no converged_* fit; final-checkpoint fit labelled diagnostic",
      ok, "exit=%d converged_p(R0=30)=%s diagnostic rows=%d" % (p.returncode, [r["converged_p"] for r in h30],
                                                               len(diag)))


# ---------- launch guards (R5), stand-in executables, no solver ----------
def stand_in(d, name, body):
    path = os.path.join(d, name)
    open(path, "w").write("#!/bin/sh\n" + body + "\n")
    os.chmod(path, os.stat(path).st_mode | stat.S_IXUSR)
    return path


def drv(d, binpath, *a):
    env = dict(os.environ, B6D2_OUT=d, LAB_SCRATCH=os.path.join(d, "scr"), B6D2_BIN=binpath)
    return subprocess.run([sys.executable, "-I", DRV] + list(a), env=env, capture_output=True, text=True)


def pilot_items(d):
    return {r[0]: r[1] for r in csv.reader(open(os.path.join(d, "pilot.csv")))}


for nm, body in (("P1_pilot_exit0_no_output", "exit 0"), ("P2_pilot_exit1", "exit 1"),
                 ("P3_pilot_unconverged_final",
                  None)):
    d = os.path.join(BASE, nm)
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(d)
    if body is None:
        # print one real G_h16 single0 final CK line from the committed ladder with converged=0, plus DONE
        r = [x for x in rows if x["id"] == "G_h16" and x["kind"] == "single0" and x["cap"] == "1000000"][0]
        CKF = list(r.keys())[3:3 + 43]  # ladder.csv = source, job_done, max_iter, then the 43 CK fields
        line = ",".join(("0" if k == "converged" else r[k]) for k in CKF)
        body = "echo 'RUN,max_iter=1000000,'\necho 'CK,%s'\necho 'DONE,'" % line
    b = stand_in(d, "fake_bin.sh", body)
    p = drv(d, b, "pilot")
    it = pilot_items(d) if os.path.exists(os.path.join(d, "pilot.csv")) else {}
    # r3 (R2-02): a failed pilot is non-authorizing: exit 4, decision NO-GO (pilot failed)
    check("%s: decision is NO-GO (pilot failed), exit 4" % nm, p.returncode == 4 and it.get("decision") == NOGO
          and it.get("pilot_ok") == "0",
          "exit=%d decision=%s pilot_ok=%s pilot_exit=%s done=%s final_converged=%s" % (
              p.returncode, it.get("decision"), it.get("pilot_ok"), it.get("pilot_exit"),
              it.get("pilot_done_marker"), it.get("pilot_final_converged")))


def ladder_ctl(nm, used, tp, body, cmd):
    d = os.path.join(BASE, nm)
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(os.path.join(d, "scr", "b6d2"))
    with open(os.path.join(d, "pilot.csv"), "w") as f:
        f.write("item,value\npilot_wall_s_tp,%g\npilot_ok,1\ndecision,GO\n" % tp)
    with open(os.path.join(d, "scr", "b6d2", "timing.jsonl"), "w") as f:
        f.write(json.dumps(dict(phase="prior", job="ALL(command)", start_utc="NA", wall_s=used, exit=0,
                                killed=False)) + "\n")
    b = stand_in(d, "fake_bin.sh", body)
    p = drv(d, b, "ladder", cmd)
    T = [json.loads(x) for x in open(os.path.join(d, "scr", "b6d2", "timing.jsonl"))]
    return p, T


p, T = ladder_ctl("L1_budget_exhausted_GO", 1790.0, 16.753, "exit 0", "h32")
check("L1 GO decision but projection exceeds remaining budget: binding command skipped and logged",
      p.returncode == 3 and any(t["job"] == "SKIP(command)" for t in T) and not any(
          t["phase"] == "ladder_h32" and t["job"] == "ALL(command)" for t in T),
      "exit=%d stdout=%r" % (p.returncode, p.stdout.strip()[-160:]))
p, T = ladder_ctl("L2_deadline_is_remaining_budget", 1797.0, 0.1, "sleep 30", "ref_24")
w = [t for t in T if t["phase"] == "ladder_ref_24" and t["job"] == "ALL(command)"]
# r2 (R2): the killed command's wall time, including kill and cleanup, must fit inside the 1800 s total
check("L2 remaining budget 3 s: command killed before the cap (used + wall incl. cleanup <= 1800 s), failure",
      p.returncode == 8 and w and w[0]["killed"] and 1797.0 + w[0]["wall_s"] <= 1800.0,
      "exit=%d wall=%s total=%.3f killed=%s" % (p.returncode, w[0]["wall_s"] if w else "NA",
                                               1797.0 + (w[0]["wall_s"] if w else 0), w[0]["killed"] if w else "NA"))
p, T = ladder_ctl("L3_remaining_below_reserve", 1798.5, 0.001, "sleep 30", "ref_24")
check("L3 remaining budget 1.5 s < kill reserve: command skipped, nothing launched",
      p.returncode == 3 and any(t["job"] == "SKIP(command)" for t in T)
      and not any(t["phase"] == "ladder_ref_24" and t["job"] == "ALL(command)" for t in T),
      "exit=%d stdout=%r" % (p.returncode, p.stdout.strip()[-160:]))
p, T = ladder_ctl("S1_secondary_without_invocation_time", 100.0, 0.001, "exit 0", "r52")
check("S1 secondary command without B6D2_INVOCATION_LEFT_MIN: skipped (PREREG sec. 5 operational condition)",
      p.returncode == 3 and any(t["job"] == "SKIP(command)" for t in T),
      "exit=%d stdout=%r" % (p.returncode, p.stdout.strip()[-160:]))
os.environ["B6D2_INVOCATION_LEFT_MIN"] = "10"
p, T = ladder_ctl("S2_secondary_invocation_time_short", 100.0, 0.001, "exit 0", "r52")
check("S2 secondary command with 10 min of invocation left (< 15): skipped",
      p.returncode == 3 and any(t["job"] == "SKIP(command)" for t in T), "exit=%d" % p.returncode)
os.environ["B6D2_INVOCATION_LEFT_MIN"] = "20"
p, T = ladder_ctl("S3_secondary_invocation_time_ok", 100.0, 0.001, "exit 0", "r52")
check("S3 secondary command with 20 min left and budget available: launched (positive control)",
      p.returncode == 0 and any(t["phase"] == "ladder_r52" and t["job"] == "ALL(command)" for t in T),
      "exit=%d" % p.returncode)
del os.environ["B6D2_INVOCATION_LEFT_MIN"]

# P4: pilot with the compute budget exhausted is not run and gives no GO
d = os.path.join(BASE, "P4_pilot_budget_exhausted")
shutil.rmtree(d, ignore_errors=True)
os.makedirs(os.path.join(d, "scr", "b6d2"))
with open(os.path.join(d, "scr", "b6d2", "timing.jsonl"), "w") as f:
    f.write(json.dumps(dict(phase="prior", job="ALL(command)", start_utc="NA", wall_s=1799.0, exit=0,
                            killed=False)) + "\n")
p = drv(d, stand_in(d, "fake_bin.sh", "sleep 30"), "pilot")
it = pilot_items(d) if os.path.exists(os.path.join(d, "pilot.csv")) else {}
check("P4 pilot with 1 s of compute left: not launched, decision NO-GO (pilot failed), exit 4", p.returncode == 4
      and it.get("decision") == NOGO and it.get("pilot_ok") == "0" and "SKIP pilot" in p.stdout,
      "exit=%d decision=%s pilot_ok=%s" % (p.returncode, it.get("decision"), it.get("pilot_ok")))


# ---------- r2 (R1): gate + collect with a stand-in that replays the expected checkpoint lines ----------
def gate_replay(nm, exit_code, done=True, used=None):
    d = os.path.join(BASE, nm)
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(os.path.join(d, "scr", "b6d2"))
    rep = os.path.join(d, "replay")
    os.makedirs(rep)
    s1 = list(csv.DictReader(open("data/lab/b6d/ladder.csv")))
    ckf = list(s1[0].keys())[3:3 + 43]
    for k, R in (("single0", "0"), ("two", "29"), ("two", "30"), ("two", "31")):
        L = ["RUN,max_iter=1000000,"]
        for capv in ("5000", "1000000"):
            r = [x for x in s1 if x["phase"] == "ladder" and x["kind"] == k and float(x["R"]) == float(R)
                 and x["cap"] == capv][0]
            L.append("CK," + ",".join(r[f] for f in ckf))
        open(os.path.join(rep, "G_ref_%s_%s.txt" % (k, R)), "w").write("\n".join(L + (["DONE,"] if done else []))
                                                                         + "\n")
    row = [l.rstrip("\n").split(",")[1:] for l in open("data/lab/b6c/raw/G_h16.txt") if l.startswith("ROW,two,")]
    row = [v for v in row if float(v[10]) == 30.0][0]
    L = ["RUN,max_iter=5000,", "CK," + ",".join(["5000"] + row[:31] + ["0"] * 11)]
    open(os.path.join(rep, "G_h16_two_30.txt"), "w").write("\n".join(L + (["DONE,"] if done else [])) + "\n")
    if used is not None:
        with open(os.path.join(d, "scr", "b6d2", "timing.jsonl"), "w") as f:
            f.write(json.dumps(dict(phase="prior", job="ALL(command)", start_utc="NA", wall_s=used, exit=0,
                                    killed=False)) + "\n")
    b = stand_in(d, "replay_bin.sh", 'cat "%s/$2_$6_$7.txt"\nexit %d' % (rep, exit_code))
    pg = drv(d, b, "gate")
    pc = drv(d, b, "collect")
    pa = drv(d, b, "analyze")
    G = list(csv.DictReader(open(os.path.join(d, "gate.csv")))) if os.path.exists(os.path.join(d, "gate.csv")) else []
    summ = [g for g in G if g["check"] == "GATE"]
    return pg, pc, pa, G, (summ[0]["mismatch"] if summ else "NA")


pg, pc, pa, G, s = gate_replay("G0_replay_exit0", 0)
check("G0 gate replay, matching checkpoints, exit 0, DONE (positive control): gate exit 0, GATE PASS",
      pg.returncode == 0 and pc.returncode == 0 and s == "PASS" and "GATE PASS" in pc.stdout,
      "gate exit=%d collect exit=%d summary=%s" % (pg.returncode, pc.returncode, s))
pg, pc, pa, G, s = gate_replay("G1_replay_exit1", 1)
check("G1 gate replay, matching checkpoints but every process exits 1: gate exit 8, GATE FAIL, collect exit 9, "
      "analyze UNCERTIFIED exit 9",
      pg.returncode == 8 and pc.returncode == 9 and s == "FAIL" and pa.returncode == 9
      and "UNCERTIFIED" in pa.stdout and not VERDICT_TOKENS.search(pa.stdout)
      and all("proc:exit=1" in g["mismatch"] for g in G if g["check"] != "GATE"),
      "gate exit=%d collect exit=%d summary=%s analyze exit=%d" % (pg.returncode, pc.returncode, s, pa.returncode))
pg, pc, pa, G, s = gate_replay("G2_replay_no_DONE", 0, done=False)
check("G2 gate replay, matching checkpoints, exit 0 but no DONE marker: GATE FAIL, analyze UNCERTIFIED",
      pc.returncode == 9 and s == "FAIL" and pa.returncode == 9
      and all("proc:no-DONE" in g["mismatch"] for g in G if g["check"] != "GATE"),
      "gate exit=%d collect exit=%d summary=%s analyze exit=%d" % (pg.returncode, pc.returncode, s, pa.returncode))
pg, pc, pa, G, s = gate_replay("G3_gate_budget_exhausted", 0, used=1799.0)
check("G3 gate with 1 s of compute left: not launched (exit 3), GATE FAIL (missing), analyze UNCERTIFIED",
      pg.returncode == 3 and pc.returncode == 9 and s == "FAIL" and pa.returncode == 9,
      "gate exit=%d collect exit=%d summary=%s analyze exit=%d" % (pg.returncode, pc.returncode, s, pa.returncode))

# ---------- r3 (R2-01): retry controls, a previous PASS followed by a new gate attempt ----------
def seed_used(d, used):
    with open(os.path.join(d, "scr", "b6d2", "timing.jsonl"), "a") as f:
        f.write(json.dumps(dict(phase="prior", job="ALL(command)", start_utc="NA", wall_s=used, exit=0,
                                killed=False)) + "\n")


def receipt_rows(V):
    return [r for r in V if r["section"] == "gate" and r["item"] == "receipt"]


pg, pc, pa, G, s = gate_replay("G4_pass_then_budget_skip", 0)
d = os.path.join(BASE, "G4_pass_then_budget_skip")
b = os.path.join(d, "replay_bin.sh")
V0 = list(csv.DictReader(open(os.path.join(d, "verdict.csv"))))
first_ok = (pg.returncode == 0 and pc.returncode == 0 and s == "PASS" and pa.returncode == 0
            and not receipt_rows(V0))
old_gate = open(os.path.join(d, "gate.csv")).read()
seed_used(d, 1799.0)
pg2 = drv(d, b, "gate")
gate_gone = not os.path.exists(os.path.join(d, "gate.csv"))
pa_nc = drv(d, b, "analyze")  # analyze straight after the skipped attempt, no collect
pc2 = drv(d, b, "collect")
pa2 = drv(d, b, "analyze")
G2r = list(csv.DictReader(open(os.path.join(d, "gate.csv"))))
s2 = [g for g in G2r if g["check"] == "GATE"][0]["mismatch"]
check("G4 previous PASS (positive: analyze accepts the receipt) then a budget-skipped gate attempt: gate exit 3 removes "
      "gate.csv; analyze without collect UNCERTIFIED exit 9; collect exit 9 GATE FAIL (attempt:skipped-budget); "
      "analyze UNCERTIFIED exit 9",
      first_ok and pg2.returncode == 3 and gate_gone and pa_nc.returncode == 9 and "UNCERTIFIED" in pa_nc.stdout
      and pc2.returncode == 9 and s2 == "FAIL" and "GATE FAIL" in pc2.stdout
      and all("attempt:skipped-budget" in g["mismatch"] for g in G2r if g["check"] != "GATE")
      and pa2.returncode == 9 and "UNCERTIFIED" in pa2.stdout and not VERDICT_TOKENS.search(pa2.stdout),
      "first: gate=%d collect=%d summary=%s analyze=%d receipt-accepted=%s | retry: gate=%d gate.csv removed=%s "
      "analyze(no collect)=%d collect=%d summary=%s analyze=%d" % (
          pg.returncode, pc.returncode, s, pa.returncode, not receipt_rows(V0), pg2.returncode, gate_gone,
          pa_nc.returncode, pc2.returncode, s2, pa2.returncode))
# G5: the stale PASS receipt is put back after the skipped attempt was collected
open(os.path.join(d, "gate.csv"), "w").write(old_gate)
pa3 = drv(d, b, "analyze")
check("G5 stale PASS receipt restored after a later (skipped) attempt: analyze UNCERTIFIED exit 9 (receipt attempt "
      "is not the latest gate attempt)",
      pa3.returncode == 9 and "is not the latest gate attempt" in pa3.stdout,
      "analyze exit=%d" % pa3.returncode)
# G6: previous PASS, then a new attempt whose processes exit 1 (stale raw logs and records must not be reused)
pg, pc, pa, G, s = gate_replay("G6_pass_then_failed_attempt", 0)
d = os.path.join(BASE, "G6_pass_then_failed_attempt")
first_ok = pg.returncode == 0 and pc.returncode == 0 and s == "PASS"
bad = stand_in(d, "fail_bin.sh", "exit 1")
pg2 = drv(d, bad, "gate")
pc2 = drv(d, bad, "collect")
pa2 = drv(d, bad, "analyze")
G2r = list(csv.DictReader(open(os.path.join(d, "gate.csv"))))
s2 = [g for g in G2r if g["check"] == "GATE"][0]["mismatch"]
check("G6 previous PASS then a new attempt whose processes exit 1 and print nothing: gate exit 8, collect exit 9 "
      "GATE FAIL (missing, attempt:ran-failed), analyze UNCERTIFIED exit 9",
      first_ok and pg2.returncode == 8 and pc2.returncode == 9 and s2 == "FAIL" and pa2.returncode == 9
      and all("attempt:ran-failed" in g["mismatch"] and "missing" in g["mismatch"] for g in G2r
              if g["check"] != "GATE"),
      "first PASS=%s retry: gate=%d collect=%d summary=%s analyze=%d" % (
          first_ok, pg2.returncode, pc2.returncode, s2, pa2.returncode))
# C16: the pinned legacy receipt next to a timing.csv that records a later gate attempt
d = setup("C16_legacy_receipt_with_later_attempt", rows, timing_edit=lambda T: T + [dict(
    phase="gate", job="ATTEMPT(gate)", start_utc="NA", wall_s="0.0", exit="", killed="False")])
p, V = analyze(d)
check("C16 legacy (pinned r0) receipt but timing.csv records a later gate attempt: UNCERTIFIED, exit 9",
      uncert(p, V, d), "exit=%d" % p.returncode)
# C17: legacy receipt with one byte changed (trailing newline) and otherwise consistent
d = setup("C17_legacy_receipt_modified", rows, gate_txt=open(os.path.join(DATA, "gate.csv")).read() + "\n")
p, V = analyze(d)
check("C17 receipt without attempt id that is not byte-identical to the pinned r0 receipt: UNCERTIFIED, exit 9",
      uncert(p, V, d), "exit=%d" % p.returncode)


# ---------- r3 (R2-02): a failed pilot cannot authorize ladder work ----------
def pilot_then_ladder(nm, body):
    d = os.path.join(BASE, nm)
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(d)
    b = stand_in(d, "fake_bin.sh", body)
    pp = drv(d, b, "pilot")
    it = pilot_items(d) if os.path.exists(os.path.join(d, "pilot.csv")) else {}
    pl = drv(d, b, "ladder", "h32")
    T = [json.loads(x) for x in open(os.path.join(d, "scr", "b6d2", "timing.jsonl"))]
    raws = [f for f in os.listdir(os.path.join(d, "scr", "b6d2", "raw")) if f.startswith("ladder_")] if os.path.isdir(
        os.path.join(d, "scr", "b6d2", "raw")) else []
    launched = any(t["phase"] == "ladder_h32" and t["job"] != "SKIP(command)" for t in T)
    return pp, it, pl, raws, launched


pp, it, pl, raws, launched = pilot_then_ladder("P5_failed_pilot_then_ladder", "exit 1")
check("P5 pilot stand-in exits 1 with no output, then `ladder h32`: pilot exit 4, NO-GO; ladder exit 3, no process "
      "launched, no raw log",
      pp.returncode == 4 and it.get("decision") == NOGO and pl.returncode == 3 and not raws and not launched
      and "pilot receipt not authorizing" in pl.stdout,
      "pilot exit=%d decision=%s pilot_ok=%s | ladder exit=%d raw logs=%d launched=%s" % (
          pp.returncode, it.get("decision"), it.get("pilot_ok"), pl.returncode, len(raws), launched))
r = [x for x in rows if x["id"] == "G_h16" and x["kind"] == "single0" and x["cap"] == "1000000"][0]
CKF = list(r.keys())[3:3 + 43]
okbody = "echo 'RUN,max_iter=1000000,'\necho 'CK,%s'\necho 'DONE,'" % ",".join(r[k] for k in CKF)
pp, it, pl, raws, launched = pilot_then_ladder("P6_successful_pilot_then_ladder", okbody)
check("P6 positive control: stand-in prints a converged final checkpoint and DONE: pilot exit 0, pilot_ok=1, GO; "
      "`ladder h32` launches",
      pp.returncode == 0 and it.get("pilot_ok") == "1" and it.get("decision") == "GO" and pl.returncode == 0
      and launched and len(raws) == 10,
      "pilot exit=%d decision=%s pilot_ok=%s | ladder exit=%d raw logs=%d" % (
          pp.returncode, it.get("decision"), it.get("pilot_ok"), pl.returncode, len(raws)))

# ---------- r3 (R2-03): (a2) magnitude spread with mixed signs ----------
FMOD = {"G_ref": "-2", "G_h32": "-1", "G_h16": "2", "G_r80": "-2"}
mod = []
for r in rows:
    r = dict(r)
    if r["kind"] == "two" and float(r["R"]) == 24.0 and r["cap"] == "1000000" and r["id"] in FMOD:
        r["F_ext"] = FMOD[r["id"]]
    mod.append(r)
d = setup("C15_a2_mixed_signs", mod)
p, V = analyze(d)
a2 = vals(V, "test", "a2r", 24)
a1h16 = vals(V, "test", "a1", 24, "G_h16")
ok = (p.returncode == 0 and len(a2) == 1 and a2[0]["value"] == "FLIP" and abs(float(a2[0]["converged"]) - 1.0) < 1e-12
      and a2[0]["note"] == "capped=P converged=F" and a1h16 and a1h16[0]["value"] == "FLIP")
check("C15 (a2) with converged R0=24 forces -2,-1,+2,-2 on G_ref,G_h32,G_h16,G_r80: spread max|F|/min|F|-1 = 1 "
      "(100%), capped pass -> converged fail (FLIP); (a1) flips separately on G_h16",
      ok, "exit=%d a2=%s a1(G_h16)=%s" % (p.returncode, [(x["converged"], x["value"], x["note"]) for x in a2],
                                        [(x["value"], x["note"]) for x in a1h16]))

lines = ["B6d stage 2a r3 failure-path controls (sim/lab/b6d/stage2/controls.py); solver not run", ""]
for n, ok, det in results:
    lines.append("%s  %s" % ("PASS" if ok else "FAIL", n))
    lines.append("      %s" % det)
lines.append("")
lines.append("SUMMARY: %d/%d controls passed" % (sum(ok for _, ok, _ in results), len(results)))
open(os.path.join(DATA, "controls.txt"), "w").write("\n".join(lines) + "\n")
print("\n".join(lines))
sys.exit(0 if all(ok for _, ok, _ in results) else 1)
