#!/usr/bin/env python3
"""B6d stage-2b fresh re-execution audit (governed by
research/track-b/B6d-two-body-solver-control/reexec-stage2b/PREREG.md).

Standard library only. Runs the COMMITTED stage-2b driver unchanged, with B6D2B_OUT and LAB_SCRATCH in scratch,
then compares regenerated files with the committed ones. Contains no solver code. Run from the repository root:

    python3 -I sim/lab/b6d/reexec_stage2b/reexec.py run <phase>   # build gate control pilot ladder_<grid> collect analyze
    python3 -I sim/lab/b6d/reexec_stage2b/reexec.py compare

Environment: REEXEC_INVOCATION_START_UTC (ISO, Z) for B6D2B_INVOCATION_LEFT_MIN; LAB_SCRATCH base (default
data/lab/scratch). Writes durable receipts only to data/lab/b6d/reexec_stage2b/.
"""
import csv
import datetime
import hashlib
import io
import json
import os
import platform
import subprocess
import sys
import time

ROOT = os.getcwd()
PREREG = "research/track-b/B6d-two-body-solver-control/reexec-stage2b/PREREG.md"
PREREG_SHA_FILE = "research/track-b/B6d-two-body-solver-control/reexec-stage2b/PREREG.sha256.txt"
DRIVER = "sim/lab/b6d/stage2b/run_stage2b.py"
COMMITTED = "data/lab/b6d/stage2b"
MANIFEST = os.path.join(COMMITTED, "SHA256SUMS.txt")
REC = "data/lab/b6d/reexec_stage2b"
BASE = os.path.abspath(os.environ.get("LAB_SCRATCH", os.path.join(ROOT, "data/lab/scratch")))
WS = os.path.join(BASE, "b6d2b_reexec")
OUT = os.path.join(WS, "out")
RUNS = os.path.join(REC, "runs.json")
GRIDS = ["G_ref", "G_h32", "G_r80", "G_r52", "G_z60", "G_h16"]
PHASES = ["build", "gate", "control", "pilot"] + ["ladder_" + g for g in GRIDS] + ["collect", "analyze"]
PHASE_CAP, TOTAL_CAP, INVOCATION_MIN = 540.0, 1200.0, 60.0
DEPENDS = {  # item -> phases whose operational success it needs
    "I1": ["build", "gate"], "I2": ["build", "gate", "control"], "I3": ["build", "gate", "control", "pilot"],
}
DEPENDS["I4"] = DEPENDS["I3"] + ["ladder_" + g for g in GRIDS] + ["collect"]
DEPENDS["I5"] = DEPENDS["I4"] + ["analyze"]
DEPENDS["I6"] = DEPENDS["I5"]
DEPENDS["I7"] = DEPENDS["I5"]
DEPENDS["I8"] = DEPENDS["I5"]
FILES = {"I1": "gate.csv", "I2": "control.csv", "I3": "pilot.csv", "I4": "ladder.csv", "I5": "verdict.csv",
         "I6": "drift.csv", "I7": "summary.txt"}
EXCL = {"I3": {"utc", "t_p_s", "T_proj_s"}, "I4": {"wall_s"}}


def utc():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha(p):
    return sha_bytes(open(p, "rb").read())


def load_runs():
    if os.path.exists(RUNS):
        return json.load(open(RUNS))
    return {"prereg": PREREG, "prereg_sha_frozen": open(PREREG_SHA_FILE).read().split()[0], "phases": []}


def save_runs(r):
    os.makedirs(REC, exist_ok=True)
    with open(RUNS, "w") as f:
        json.dump(r, f, indent=1)
        f.write("\n")


def ok_phase(runs, ph):
    recs = [p for p in runs["phases"] if p["phase"] == ph]
    return bool(recs) and recs[-1]["operational_ok"]


def cmd_run(ph):
    assert ph in PHASES, ph
    runs = load_runs()
    frozen = runs["prereg_sha_frozen"]
    now_sha = sha(PREREG)
    rec = {"phase": ph, "start_utc": utc(), "prereg_sha_at_start": now_sha, "prereg_sha_ok": now_sha == frozen}
    if not rec["prereg_sha_ok"]:
        rec.update(operational_ok=False, reason="PREREG hash mismatch; phase not run", exit=None, wall_s=0.0)
        runs["phases"].append(rec); save_runs(runs); print(rec); return 3
    used = sum(p["wall_s"] for p in runs["phases"])
    st = os.environ.get("REEXEC_INVOCATION_START_UTC")
    left = None
    if st:
        t0 = datetime.datetime.strptime(st, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc)
        left = INVOCATION_MIN - (datetime.datetime.now(datetime.timezone.utc) - t0).total_seconds() / 60.0
    cap = min(PHASE_CAP, TOTAL_CAP - used)
    rec.update(used_before_s=round(used, 3), timeout_s=round(cap, 3),
               invocation_left_min=None if left is None else round(left, 2))
    if cap < 5 or left is None or left < 10:
        rec.update(operational_ok=False, reason="cap or invocation time exhausted; not started", exit=None, wall_s=0.0)
        runs["phases"].append(rec); save_runs(runs); print(rec); return 3
    if ph == "build":
        if os.path.isdir(os.path.join(WS, "b6d2b", "raw")) or (os.path.isdir(OUT) and os.listdir(OUT)):
            rec.update(operational_ok=False, reason="scratch not fresh", exit=None, wall_s=0.0)
            runs["phases"].append(rec); save_runs(runs); print(rec); return 3
        # P2: last 5 manifest lines (repo-root relative) must match before the build
        bad = []
        for line in open(MANIFEST).read().splitlines()[-5:]:
            h, p = line.split("  ", 1)
            if sha(p) != h:
                bad.append(p)
        rec["manifest_source_check"] = "OK (5/5)" if not bad else "MISMATCH %s" % bad
        if bad:
            rec.update(operational_ok=False, reason="source hash mismatch", exit=None, wall_s=0.0)
            runs["phases"].append(rec); save_runs(runs); print(rec); return 3
    os.makedirs(OUT, exist_ok=True)
    env = dict(os.environ)
    env["LAB_SCRATCH"] = WS
    env["B6D2B_OUT"] = OUT
    argv = ["python3", "-I", DRIVER]
    if ph.startswith("ladder_"):
        argv += ["ladder", ph[len("ladder_"):]]
        env["B6D2B_INVOCATION_LEFT_MIN"] = "%d" % int(left)
        rec["B6D2B_INVOCATION_LEFT_MIN"] = env["B6D2B_INVOCATION_LEFT_MIN"]
    else:
        argv.append(ph)
    rec["argv"] = " ".join(argv[1:])
    t = time.monotonic()
    log = open(os.path.join(WS, "phase_%s.log" % ph), "w")
    try:
        p = subprocess.run(argv, env=env, stdout=log, stderr=subprocess.STDOUT, timeout=cap)
        ex, killed = p.returncode, False
    except subprocess.TimeoutExpired:
        ex, killed = None, True
    log.close()
    wall = time.monotonic() - t
    tail = open(os.path.join(WS, "phase_%s.log" % ph)).read().strip().splitlines()
    rec.update(end_utc=utc(), wall_s=round(wall, 3), exit=ex, killed=killed,
               stdout_last=tail[-1][:300] if tail else "")
    # non-operational result exits: gate FAIL (8), control FAIL (9) are results, not operational failures
    result_exit = (ph == "gate" and ex == 8) or (ph == "control" and ex == 9)
    op = (not killed) and (ex == 0 or result_exit)
    if ph.startswith("ladder_") and tail and tail[-1].startswith("SKIP"):
        op, rec["reason"] = False, "driver skipped grid"
    if ph.startswith("ladder_") and tail and "failed/killed: []" not in tail[-1]:
        op, rec["reason"] = False, rec.get("reason", "solves failed or killed")
    rec["operational_ok"] = op
    rec["prereg_sha_at_end"] = sha(PREREG)
    runs["phases"].append(rec)
    save_runs(runs)
    print(json.dumps(rec))
    return 0 if op else 3


# ---------------------------------------------------------------- comparison
def norm(b):
    return b.replace(b"\r\n", b"\n")


def rows(b):
    return list(csv.reader(io.StringIO(b.decode())))


def numdiff(a, b):
    try:
        x, y = float(a), float(b)
    except ValueError:
        return None
    if x == y:
        return 0.0
    return abs(x - y) / max(abs(x), abs(y))


def compare_csv(item, cb, nb, log):
    cr, nr = rows(cb), rows(nb)
    excl = EXCL.get(item, set())
    hdr = cr[0] if cr else []
    exidx = {i for i, h in enumerate(hdr) if h in excl}
    ndiff, maxrel, struct = 0, 0.0, True
    if len(cr) != len(nr):
        struct = False
        log.append("ROWCOUNT committed=%d regenerated=%d" % (len(cr), len(nr)))
    for i, (a, b) in enumerate(zip(cr, nr)):
        if len(a) != len(b):
            struct = False
            log.append("ROW %d cellcount %d vs %d" % (i, len(a), len(b)))
            continue
        for j, (x, y) in enumerate(zip(a, b)):
            if x != y:
                col = hdr[j] if j < len(hdr) else str(j)
                if j in exidx and i > 0:
                    continue
                ndiff += 1
                r = numdiff(x, y)
                if r is not None:
                    maxrel = max(maxrel, r)
                if ndiff <= 50:
                    log.append("DIFF row %d col %s: committed=%r regenerated=%r" % (i, col, x, y))
    nexcl = sum(1 for a, b in zip(cr[1:], nr[1:]) if len(a) == len(b)
                for j in exidx if j < len(a) and a[j] != b[j])
    log.append("rows committed=%d regenerated=%d; compared-field differences=%d; excluded fields %s differing in %d cells"
               % (len(cr), len(nr), ndiff, sorted(excl), nexcl))
    log.append("max relative difference of differing numeric compared fields (information only): %.3e" % maxrel)
    return struct and ndiff == 0


def binding(vb, db, sb):
    v, d = rows(vb), rows(db)
    out = [("verdict Q1 " + r[1],) + tuple(r) for r in v if r and r[0] == "Q1"]
    out += [("verdict Q1-cell X3 EXCEEDED",) + tuple(r) for r in v if r and r[0] == "Q1-cell" and r[6] == "EXCEEDED"]
    out += [("verdict Q3-cell",) + tuple(r) for r in v if r and r[0] == "Q3-cell"]
    out += [("verdict Q3 " + r[1],) + tuple(r) for r in v if r and r[0] == "Q3"]
    out += [("verdict Q2",) + tuple(r) for r in v if r and r[0] == "Q2"]
    out += [("drift binding",) + tuple(r) for r in d[1:] if r and r[7] == "1"]
    out += [("summary Q1 line", l) for l in sb.decode().splitlines() if l.startswith("  X") and " bound " in l]
    return out


def cmd_compare():
    runs = load_runs()
    os.makedirs(REC, exist_ok=True)
    man = {}
    for line in open(MANIFEST).read().splitlines()[:9]:
        h, p = line.split("  ", 1)
        man[p] = h
    verdicts = [["item", "file", "verdict", "raw_bytes_identical", "lf_normalized_bytes_identical",
                 "compared_fields_identical", "note"]]
    minfo = [["file", "committed_sha256", "manifest_sha256", "regenerated_raw_sha256", "regenerated_lf_sha256",
              "regen_raw_eq_manifest", "regen_lf_eq_manifest", "committed_eq_manifest"]]
    for item in ["I1", "I2", "I3", "I4", "I5", "I6", "I7"]:
        fn = FILES[item]
        cp, np_ = os.path.join(COMMITTED, fn), os.path.join(OUT, fn)
        log = ["item %s file %s" % (item, fn), "committed %s" % cp, "regenerated $LAB_SCRATCH/%s" % os.path.relpath(np_, BASE),
               "prereg sha256 at compare: %s (frozen %s)" % (sha(PREREG), runs["prereg_sha_frozen"])]
        dep_bad = [p for p in DEPENDS[item] if not ok_phase(runs, p)]
        if dep_bad or not os.path.exists(np_):
            v = "NOT-DETERMINED (operational)"
            log.append("phases not operationally OK: %s; file exists: %s" % (dep_bad, os.path.exists(np_)))
            verdicts.append([item, fn, v, "", "", "", "phases " + ";".join(dep_bad)])
        else:
            cb, nb = open(cp, "rb").read(), open(np_, "rb").read()
            raw_eq, lf_eq = cb == nb, norm(cb) == norm(nb)
            log.append("raw bytes identical: %s; LF-normalized bytes identical: %s" % (raw_eq, lf_eq))
            log.append("sha256 committed %s regenerated raw %s regenerated LF %s" % (sha_bytes(cb), sha_bytes(nb),
                                                                                    sha_bytes(norm(nb))))
            if fn.endswith(".csv"):
                fields_ok = compare_csv(item, norm(cb), norm(nb), log)
            else:
                cl, nl = norm(cb).decode().splitlines(), norm(nb).decode().splitlines()
                diffl = [i for i in range(max(len(cl), len(nl))) if i >= len(cl) or i >= len(nl) or cl[i] != nl[i]]
                fields_ok = not diffl
                log.append("lines committed=%d regenerated=%d differing=%d" % (len(cl), len(nl), len(diffl)))
                for i in diffl[:50]:
                    log.append("DIFF line %d: committed=%r regenerated=%r" % (
                        i + 1, cl[i] if i < len(cl) else None, nl[i] if i < len(nl) else None))
            extra = ""
            if item == "I1":
                g = rows(norm(nb))
                gpass = any(r and r[0] == "SUMMARY" and r[5] == "PASS" for r in g)
                nid = sum(1 for r in g if r and r[0] in ("GA", "GB") and r[5] == "IDENTICAL")
                log.append("regenerated gate SUMMARY PASS: %s; IDENTICAL rows: %d" % (gpass, nid))
                extra = "gate PASS=%s IDENTICAL=%d" % (gpass, nid)
                fields_ok = fields_ok and gpass
            v = ("REPRODUCED-BYTE-IDENTICAL" if (lf_eq and fields_ok) else
                 "REPRODUCED-WITHIN-TOLERANCE" if fields_ok else "NOT-REPRODUCED")
            verdicts.append([item, fn, v, int(raw_eq), int(lf_eq), int(fields_ok), extra])
            minfo.append([fn, sha(cp), man.get(fn, ""), sha_bytes(nb), sha_bytes(norm(nb)), int(sha_bytes(nb) == man.get(fn)),
                          int(sha_bytes(norm(nb)) == man.get(fn)), int(sha(cp) == man.get(fn))])
        log.append("VERDICT %s %s" % (item, verdicts[-1][2]))
        open(os.path.join(REC, "cmp_%s.txt" % fn.replace(".", "_")), "w").write("\n".join(log) + "\n")
    # I8 binding draft-cited results
    log = ["item I8 binding draft-cited results (PREREG P5)"]
    dep_bad = [p for p in DEPENDS["I8"] if not ok_phase(runs, p)]
    if dep_bad or not all(os.path.exists(os.path.join(OUT, f)) for f in ("verdict.csv", "drift.csv", "summary.txt")):
        v8 = "NOT-DETERMINED (operational)"
        log.append("phases not operationally OK: %s" % dep_bad)
        verdicts.append(["I8", "binding", v8, "", "", "", ""])
    else:
        rd = lambda base, f: norm(open(os.path.join(base, f), "rb").read())
        bc = binding(rd(COMMITTED, "verdict.csv"), rd(COMMITTED, "drift.csv"), rd(COMMITTED, "summary.txt"))
        bn = binding(rd(OUT, "verdict.csv"), rd(OUT, "drift.csv"), rd(OUT, "summary.txt"))
        n = {}
        for t in bc:
            n[t[0]] = n.get(t[0], 0) + 1
        log.append("binding strings committed=%d regenerated=%d; groups %s" % (len(bc), len(bn), n))
        same = bc == bn
        for a, b in zip(bc, bn):
            log.append(("SAME " if a == b else "DIFF ") + " | ".join(str(x) for x in a) +
                       ("" if a == b else "  <-> " + " | ".join(str(x) for x in b)))
        v8 = "REPRODUCED-BYTE-IDENTICAL" if same and len(bc) == len(bn) else "NOT-REPRODUCED"
        verdicts.append(["I8", "binding", v8, "", "", int(same), "%d binding strings" % len(bc)])
    log.append("VERDICT I8 %s" % verdicts[-1][2])
    open(os.path.join(REC, "cmp_binding.txt"), "w").write("\n".join(log) + "\n")
    # I9 timing information only
    tp = os.path.join(OUT, "timing.csv")
    if os.path.exists(tp):
        t = list(csv.DictReader(open(tp)))
        c = list(csv.DictReader(open(os.path.join(COMMITTED, "timing.csv"))))
        tot = lambda rr: sum(float(r["wall_s"]) for r in rr if r["job"] == "__command__")
        jn, jc = sorted((r["phase"], r["job"]) for r in t), sorted((r["phase"], r["job"]) for r in c)
        info = ["timing.csv (information only)",
                "committed __command__ sum %.3f s; regenerated __command__ sum %.3f s" % (tot(c), tot(t)),
                "job set identical: %s; regenerated jobs %d, committed %d" % (jn == jc, len(jn), len(jc)),
                "regenerated exits non-zero or killed: %s" % [r["job"] for r in t if r["exit"] != "0" or r["killed"] != "False"]]
        open(os.path.join(REC, "cmp_timing_csv.txt"), "w").write("\n".join(info) + "\n")
        verdicts.append(["I9", "timing.csv", "INFORMATION-ONLY", "", "", "", "job set identical=%s" % (jn == jc)])
    with open(os.path.join(REC, "verdicts.csv"), "w", newline="\n") as f:
        csv.writer(f, lineterminator="\n").writerows(verdicts)
    with open(os.path.join(REC, "manifest_info.csv"), "w", newline="\n") as f:
        csv.writer(f, lineterminator="\n").writerows(minfo)
    tc = [("cxx", subprocess.run(["g++", "--version"], capture_output=True, text=True).stdout.splitlines()[:2]),
          ("python", sys.version.split()[0]), ("platform", platform.platform()), ("machine", platform.machine()),
          ("build_flags", "g++ -O3 -std=c++17 -Wall (committed driver)")]
    open(os.path.join(REC, "toolchain.txt"), "w").write("\n".join("%s: %s" % kv for kv in tc) + "\n")
    for r in verdicts:
        print(",".join(str(x) for x in r))
    return 0


def cmd_selftest():
    """Discriminating control (not pre-registered; no verdict use). Copies the regenerated files to a scratch
    directory, applies single-field mutations and checks that the comparison classifies them as expected.
    Writes only to $LAB_SCRATCH/b6d2b_reexec/selftest/; prints the outcome."""
    global OUT, REC, RUNS
    import shutil
    src = OUT
    st = os.path.join(WS, "selftest")
    shutil.rmtree(st, ignore_errors=True)
    os.makedirs(st)
    runs_real = load_runs()
    cases = {
        "none": [],
        "ladder E_tot last digit": [("ladder.csv", "E_tot", 5)],
        "pilot t_p_s (excluded timing field)": [("pilot.csv", "t_p_s", 1)],
        "ladder wall_s (excluded timing field)": [("ladder.csv", "wall_s", 7)],
        "verdict 1.9263 -> 1.9264": [("verdict.csv", None, None)],
    }
    expect = {
        "none": {"I3": "REPRODUCED-WITHIN-TOLERANCE", "I4": "REPRODUCED-WITHIN-TOLERANCE", "I5": "REPRODUCED-BYTE-IDENTICAL",
                 "I8": "REPRODUCED-BYTE-IDENTICAL"},
        "ladder E_tot last digit": {"I4": "NOT-REPRODUCED"},
        "pilot t_p_s (excluded timing field)": {"I3": "REPRODUCED-WITHIN-TOLERANCE"},
        "ladder wall_s (excluded timing field)": {"I4": "REPRODUCED-WITHIN-TOLERANCE"},
        "verdict 1.9263 -> 1.9264": {"I5": "NOT-REPRODUCED", "I8": "NOT-REPRODUCED"},
    }
    allok = True
    for name, muts in cases.items():
        d = os.path.join(st, "case_%d" % len(os.listdir(st)))
        shutil.copytree(src, os.path.join(d, "out"))
        for fn, col, row in muts:
            p = os.path.join(d, "out", fn)
            b = open(p, "rb").read()
            if col is None:
                b = b.replace(b"1.9263", b"1.9264", 1)
            else:
                rr = list(csv.reader(io.StringIO(b.decode())))
                j = rr[0].index(col)
                v = rr[row][j]
                rr[row][j] = v[:-1] + ("1" if v[-1] != "1" else "2")
                s = io.StringIO()
                csv.writer(s).writerows(rr)
                b = s.getvalue().encode()
            open(p, "wb").write(b)
        OUT, REC = os.path.join(d, "out"), os.path.join(d, "rec")
        RUNS = os.path.join(REC, "runs.json")
        os.makedirs(REC)
        save_runs(runs_real)
        import contextlib
        with contextlib.redirect_stdout(io.StringIO()):
            cmd_compare()
        got = {r["item"]: r["verdict"] for r in csv.DictReader(open(os.path.join(REC, "verdicts.csv")))}
        ok = all(got.get(k) == v for k, v in expect[name].items())
        allok &= ok
        print("SELFTEST %-40s %s  %s" % (name, "PASS" if ok else "FAIL", {k: got.get(k) for k in expect[name]}))
    print("SELFTEST SUMMARY: %s" % ("PASS" if allok else "FAIL"))
    return 0 if allok else 1


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["selftest"]:
        sys.exit(cmd_selftest())
    if a[:1] == ["run"] and len(a) == 2:
        sys.exit(cmd_run(a[1]))
    if a[:1] == ["compare"]:
        sys.exit(cmd_compare())
    print(__doc__)
    sys.exit(2)
