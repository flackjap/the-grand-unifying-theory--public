#!/usr/bin/env python3
"""D2 r8 re-execution audit driver (rules: data/lab/d2_repro/PREREG.md, frozen; sha in PREREG.sha256.txt).

Standard library only. Run from the repository root:
  python3 -I data/lab/d2_repro/run_audit.py run R6     # one item, foreground, hard cap 540 s
  python3 -I data/lab/d2_repro/run_audit.py compare    # all items -> data/lab/d2_repro/{verdicts.csv,cmp_*.txt}
Working copies, outputs and run records live in $LAB_SCRATCH/d2r8 (never committed). Committed files are only read.

Revision r1 (review F3, F1): with D2R8_REV=rev1 set, the same frozen items and rules are re-executed as a timestamped
confirmation run in $LAB_SCRATCH/d2r8_rev1; each run record carries UTC start/end and the PREREG sha256 checked at start
(the run refuses if it differs from the frozen value); `compare` then writes cmp_*.txt, verdicts.csv, toolchain.txt and
a redacted runs.json to data/lab/d2_repro/rev1/. The wall-clock cap is cumulative with the first run (489.0 s).
  D2R8_REV=rev1 python3 -I data/lab/d2_repro/run_audit.py diag_dgeev   # post-hoc, information only (F1)
No item, command or comparison rule changed.
"""
import csv, hashlib, json, os, re, shutil, subprocess, sys, time
sys.dont_write_bytecode = True

ROOT = os.getcwd()
REV = os.environ.get("D2R8_REV", "")
SCR = os.path.join(os.environ.get("LAB_SCRATCH", os.path.join(ROOT, "data/lab/scratch")), "d2r8" + ("_" + REV if REV else ""))
OUT = "data/lab/d2_repro" + ("/" + REV if REV else "")
PRIOR_USED_S = 489.0 if REV else 0.0  # first run's total item wall time (data/lab/d2_repro/toolchain.txt)
PREREG_SHA = "4b2656976449298e061ac7c5ddde11bb264cc832ceff942c1fa3120d4ce45770"
CAP_S, TOTAL_CAP_S = 540.0, 1800.0
PROJ = {"R6": 3, "R4": 40, "R1": 10, "R3": 10, "R2": 280, "R5": 390}  # committed runtimes (s), rounded up
REG = {"R1": "C1A-03;C1A-04;C1A-09;C1A-33", "R2": "B2-01;B2-02;B2-03;B2-04;B2-05;B2-13;B2-15",
       "R3": "B1-01", "R4": "B4K-02;B4K-03", "R5": "B4K-04", "R6": "B6D-16;B6D-17"}
RULE = {"R1": "byte identity (12 outputs of c1_virial SHA256SUMS)",
        "R2": "byte identity (12 B2 data files)",
        "R3": "byte identity else HPU (original.txt)",
        "R4": "3 files byte else HPU; summary.txt lines except RUNTIME string-identical",
        "R5": "results.csv verdict cells string-identical (byte identity for BYTE-IDENTICAL)",
        "R6": "CK fields except wall_s + S1 fields string-identical"}
B2_FILES = ["b2_selftest.txt", "b2_mfls_branch.csv", "b2_branch_thr1e-7.csv", "b2_refine.csv", "b2_source_match.csv",
            "b2_convergence.csv", "b2_lowp.csv", "b2_subnormal.csv", "b2_sn_limit.txt", "b2_prec.csv", "b2_scan.csv",
            "b2_diag.txt"]
R5_BIND = ["status", "verdict", "P_certified", "rule_a", "rule_a_prime", "rule_b", "rule_c_stored_vs_expected",
           "rule_c_stored_vs_this_dgeev", "AT_vs_A", "failed_binding_checks"]
R6_ARGS = ["one", "G_h32", "64", "80", "0.32", "two", "37", "1000000", "1e-11", "5000,1000000", "bc=two"]


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def wc(item):
    return os.path.join(SCR, "wc_" + item)


def make_wc(item):
    d = wc(item)
    if os.path.exists(d):
        shutil.rmtree(d)
    os.makedirs(os.path.join(d, "data/lab"))
    os.makedirs(os.path.join(d, "docs"))
    os.makedirs(os.path.join(d, "tmp"))
    shutil.copytree("sim", os.path.join(d, "sim"), ignore=shutil.ignore_patterns("build", "__pycache__"))
    shutil.copytree("data/lab/b4s", os.path.join(d, "data/lab/b4s"))
    shutil.copy("docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md", os.path.join(d, "docs"))
    return d


def command(item, d):
    if item == "R1":
        return ["sh", "sim/lab/c1_virial/run_all.sh"], {}
    if item == "R2":
        return ["sh", "sim/lab/b2_run_all.sh"], {}
    if item == "R3":
        return ["sh", "-c", "c++ -std=c++17 -O3 sim/e7_radial.cpp -o %s/original && %s/original > %s/original.txt"
                % (d, d, d)], {}
    if item == "R4":
        return ["sh", "sim/lab/b4k/run_step1.sh"], {"B4K_OUT": d + "/out", "B4K_BUILD": d + "/build"}
    if item == "R5":
        return ["sh", "sim/lab/b4k/run_step2.sh"], {"B4K2_OUT": d + "/out", "B4K2_SCRATCH": d + "/scr"}
    if item == "R6":
        return ["sh", "-c", "g++ -O3 -std=c++17 -Wall -o %s/e7bc2 sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp && "
                "%s/e7bc2 %s > %s/raw.txt" % (d, d, " ".join(R6_ARGS), d)], {}
    raise SystemExit("unknown item")


def records():
    p = os.path.join(SCR, "runs.json")
    return json.load(open(p)) if os.path.exists(p) else {}


def cmd_run(item):
    rec = records()
    if item in rec:
        raise SystemExit("item %s already run; the preregistration allows one run per item" % item)
    used = PRIOR_USED_S + sum(r["wall_s"] for r in rec.values())
    ps = sha("data/lab/d2_repro/PREREG.md")
    if ps != PREREG_SHA or open("data/lab/d2_repro/PREREG.sha256.txt").read().split()[0] != PREREG_SHA:
        raise SystemExit("PREREG.md sha256 %s differs from the frozen value; refusing to run" % ps)
    os.makedirs(SCR, exist_ok=True)
    d = make_wc(item)
    argv, extra = command(item, d)
    env = dict(os.environ, TMPDIR=os.path.join(d, "tmp"), **extra)
    r = {"argv": argv, "env_overrides": extra, "used_before_s": round(used, 1), "prereg_sha256_at_start": ps,
         "utc_start": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    if used + PROJ[item] > TOTAL_CAP_S:
        r.update(wall_s=0.0, exit=None, timeout=False, opfail="total compute cap 1800 s would be exceeded")
    else:
        t = time.monotonic()
        with open(os.path.join(SCR, "log_%s.txt" % item), "w") as fh:
            try:
                p = subprocess.run(argv, cwd=d, env=env, stdout=fh, stderr=subprocess.STDOUT, timeout=CAP_S)
                r.update(exit=p.returncode, timeout=False)
            except subprocess.TimeoutExpired:
                r.update(exit=None, timeout=True)
        r["wall_s"] = round(time.monotonic() - t, 1)
        r["utc_end"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        r["opfail"] = "" if (r["exit"] == 0 and not r["timeout"]) else (
            "timeout at 540 s" if r["timeout"] else "exit code %s" % r["exit"])
    rec[item] = r
    json.dump(rec, open(os.path.join(SCR, "runs.json"), "w"), indent=1)
    print(item, json.dumps(r))


# ---------------------------------------------------------------- comparison helpers
NUM = re.compile(r"^[+-]?(\d+\.?\d*|\.\d+)([eE][+-]?\d+)?$")
SPLIT = re.compile(r"[\s,]+")


def hpu(ref, new):
    """Half-printed-unit rule. Returns (ok, n_numeric_diff, worst_line_or_reason)."""
    a, b = open(ref).read().splitlines(), open(new).read().splitlines()
    if len(a) != len(b):
        return False, None, "line count %d vs %d" % (len(a), len(b))
    nd, worst = 0, ""
    for i, (x, y) in enumerate(zip(a, b), 1):
        if x == y:
            continue
        tx, ty = SPLIT.split(x.strip()), SPLIT.split(y.strip())
        if len(tx) != len(ty):
            return False, nd, "line %d token count differs" % i
        for u, v in zip(tx, ty):
            if u == v:
                continue
            if not (NUM.match(u) and NUM.match(v)):
                return False, nd, "line %d non-numeric token %r vs %r" % (i, u, v)
            mant = u.lower().split("e")[0]
            ex = int(u.lower().split("e")[1]) if "e" in u.lower() else 0
            dec = len(mant.split(".")[1]) if "." in mant else 0
            half = 0.5 * 10.0 ** (ex - dec)
            nd += 1
            if abs(float(u) - float(v)) > half * (1 + 1e-12):
                return False, nd, "line %d %s vs %s exceeds %.3g" % (i, u, v, half)
            worst = worst or "line %d %s vs %s" % (i, u, v)
    return True, nd, worst


def file_cmp(name, ref, new, log):
    if not os.path.exists(new):
        log.append("MISSING %s" % name)
        return "missing"
    hr, hn = sha(ref), sha(new)
    if hr == hn:
        log.append("BYTE-IDENTICAL %s %s" % (name, hn))
        return "byte"
    ok, nd, why = hpu(ref, new)
    log.append("DIFFERS %s committed=%s rerun=%s HPU=%s numeric_diffs=%s first=%s" % (name, hr, hn, ok, nd, why))
    return "hpu" if ok else "fail"


def parse_sums(path, section=None):
    out, cur = {}, None
    for line in open(path):
        if line.startswith("## "):
            cur = line[3:].strip()
            continue
        m = re.match(r"^([0-9a-f]{64})\s+(\S+)$", line.strip())
        if m and (section is None or cur == section):
            out[m.group(2)] = m.group(1)
    return out


def verdict_from(states, byte_rule):
    if "missing" in states:
        return "NOT-DETERMINED (operational)"
    if all(s == "byte" for s in states):
        return "REPRODUCED-BYTE-IDENTICAL"
    if byte_rule or "fail" in states:
        return "NOT-REPRODUCED"
    return "REPRODUCED-WITHIN-TOLERANCE"


def cmp_R1(d, log):
    states = []
    for path, h in parse_sums("data/lab/c1_virial/SHA256SUMS.txt", "outputs").items():
        new = os.path.join(d, path)
        if not os.path.exists(new):
            states.append("missing"); log.append("MISSING " + path); continue
        hn = sha(new)
        if hn == h:
            states.append("byte"); log.append("BYTE-IDENTICAL %s %s" % (path, hn))
        else:
            ok, nd, why = hpu(path, new)
            states.append("fail")
            log.append("DIFFERS %s committed=%s rerun=%s (info only: HPU=%s numeric_diffs=%s first=%s)"
                       % (path, h, hn, ok, nd, why))
    for path, h in parse_sums("data/lab/c1_virial/SHA256SUMS.txt", "inputs").items():
        log.append("INFO input %s %s" % (path, "same" if sha(path) == h else "CHANGED"))
    return verdict_from(states, True), len(states)


def cmp_R2(d, log):
    states = []
    for f in B2_FILES:
        ref, new = "data/lab/" + f, os.path.join(d, "data/lab", f)
        s = file_cmp(f, ref, new, log)
        states.append("fail" if s == "hpu" else s)
    info = []
    file_cmp("b2_summary.txt", "data/lab/b2_summary.txt", os.path.join(d, "data/lab/b2_summary.txt"), info)
    log += ["INFO " + x for x in info]
    return verdict_from(states, True), len(states)


def cmp_R3(d, log):
    s = file_cmp("original.txt", "data/lab/b1/original.txt", os.path.join(d, "original.txt"), log)
    info = []
    file_cmp("original.txt vs data/lab/c1_virial/e7_radial_reference_output.txt",
             "data/lab/c1_virial/e7_radial_reference_output.txt", os.path.join(d, "original.txt"), info)
    log += ["INFO " + x for x in info]
    return verdict_from([s], False), 1


def lines_except(path, prefixes):
    return [l for l in open(path).read().splitlines() if not any(l.startswith(p) for p in prefixes)]


def cmp_R4(d, log):
    states = []
    for f in ["synthetic_control.csv", "k0_export_w0474_h02_r40.txt", "inertia_w0474_h02_r40.txt"]:
        states.append(file_cmp(f, "data/lab/b4k/" + f, os.path.join(d, "out", f), log))
    new = os.path.join(d, "out/summary.txt")
    if not os.path.exists(new):
        states.append("missing"); log.append("MISSING summary.txt")
    elif sha(new) == sha("data/lab/b4k/summary.txt"):
        states.append("byte"); log.append("BYTE-IDENTICAL summary.txt")
    else:
        a, b = lines_except("data/lab/b4k/summary.txt", ["RUNTIME "]), lines_except(new, ["RUNTIME "])
        same = a == b
        states.append("hpu" if same else "fail")
        rt = [l for l in open(new).read().splitlines() if l.startswith("RUNTIME ")]
        log.append("summary.txt all lines except RUNTIME string-identical: %s (%d lines); rerun %s"
                   % (same, len(a), rt))
        if not same:
            for i, (x, y) in enumerate(zip(a, b)):
                if x != y:
                    log.append("  line %d committed: %s\n  line %d rerun:     %s" % (i, x, i, y))
    for l in lines_except(new, []) if os.path.exists(new) else []:
        if l.startswith(("VERDICT", "SYNTHETIC batch A", "PREDICTION", "FAILED CHECKS")):
            log.append("INFO rerun line: " + l)
    return verdict_from(states, False), len(states)


def cmp_R5(d, log):
    ref, new = "data/lab/b4k/step2/results.csv", os.path.join(d, "out/results.csv")
    if not os.path.exists(new):
        log.append("MISSING results.csv"); return "NOT-DETERMINED (operational)", 1
    A, B = list(csv.DictReader(open(ref))), list(csv.DictReader(open(new)))
    if len(A) != len(B):
        log.append("row count %d vs %d" % (len(A), len(B))); return "NOT-REPRODUCED", 1
    bind_ok, info_diff = True, []
    for ra, rb in zip(A, B):
        key = "omega=%s r_max=%s" % (ra["omega"], ra["r_max"])
        for c in R5_BIND:
            if ra.get(c) != rb.get(c):
                bind_ok = False
                log.append("BINDING DIFF %s %s: committed %r rerun %r" % (key, c, ra.get(c), rb.get(c)))
        log.append("VERDICT CELLS %s: %s" % (key, " ".join("%s=%s" % (c, rb.get(c)) for c in R5_BIND)))
        for c in ra:
            if c in R5_BIND or c == "cert_seconds" or ra[c] == rb.get(c):
                continue
            info_diff.append("%s %s: %s vs %s" % (key, c, ra[c], rb.get(c)))
    byte = sha(ref) == sha(new)
    log.append("results.csv byte-identical: %s (committed %s rerun %s)" % (byte, sha(ref), sha(new)))
    log.append("INFO non-binding columns (excl. cert_seconds) differing: %d" % len(info_diff))
    log += ["INFO   " + x for x in info_diff[:40]]
    for f in ["checks.csv", "bracket.csv"]:
        info = []
        file_cmp(f, "data/lab/b4k/step2/" + f, os.path.join(d, "out", f), info)
        log += ["INFO " + x for x in info]
    BA = list(csv.DictReader(open("data/lab/b4k/step2/bracket.csv")))
    BB = list(csv.DictReader(open(os.path.join(d, "out/bracket.csv"))))
    cols = sorted({k for a, b in zip(BA, BB) for k in a if a[k] != b.get(k)})
    log.append("INFO bracket.csv rows %d vs %d; columns differing in any row: %s" % (len(BA), len(BB), cols))
    sa = lines_except("data/lab/b4k/step2/summary.txt", ["RUNTIME", "CERTIFY phase elapsed"])
    sb = lines_except(os.path.join(d, "out/summary.txt"), ["RUNTIME", "CERTIFY phase elapsed"])
    log.append("INFO summary.txt lines except RUNTIME/CERTIFY-elapsed identical: %s" % (sa == sb))
    sums = parse_sums("data/lab/b4k/step2/SHA256SUMS.txt")
    for f, h in sums.items():
        if f in ("results.csv", "checks.csv", "bracket.csv", "summary.txt"):
            continue
        p = os.path.join(d, "scr", f)
        log.append("INFO scratch %s %s" % (f, "missing" if not os.path.exists(p) else
                                         ("same" if sha(p) == h else "DIFFERS")))
    if not bind_ok:
        return "NOT-REPRODUCED", 1
    return ("REPRODUCED-BYTE-IDENTICAL" if byte else "REPRODUCED-WITHIN-TOLERANCE"), 1


def cmp_R6(d, log):
    sys.path.insert(0, "sim/lab/b6d/stage2b")
    import run_stage2b as rs  # read-only import of the committed field list and parser
    S1, rows, done = rs.parse_raw(os.path.join(d, "raw.txt"))
    ref = [r for r in csv.DictReader(open("data/lab/b6d/stage2b/ladder.csv"))
           if r["bc"] == "two" and r["id"] == "G_h32" and r["kind"] == "two" and r["R"] == "37.0000"]
    rows = [r for r in rows if int(r["cap"]) in (5000, 1000000)]
    if not done or not S1 or len(rows) != 2:
        log.append("raw output incomplete: done=%s S1=%s rows=%d" % (done, bool(S1), len(rows)))
        return "NOT-DETERMINED (operational)", 0
    nd, n = 0, 0
    for ra, rb in zip(ref, rows):
        for c in rs.CK_FIELDS:
            if c == "wall_s":
                log.append("INFO cap=%s wall_s committed %s rerun %s" % (ra["cap"], ra[c], rb[c]))
                continue
            n += 1
            if ra[c] != rb[c]:
                nd += 1
                log.append("DIFF cap=%s %s: committed %s rerun %s" % (ra["cap"], c, ra[c], rb[c]))
        for c, v in (("S1_omega", S1[0]), ("S1_C_1d", S1[3])):
            n += 1
            if ra[c] != v:
                nd += 1
                log.append("DIFF cap=%s %s: committed %s rerun %s" % (ra["cap"], c, ra[c], v))
    log.append("compared %d fields (2 rows x (%d CK fields - wall_s + 2 S1 fields)); differing: %d"
               % (n, len(rs.CK_FIELDS), nd))
    for rb in rows:
        log.append("INFO rerun cap=%s F_ext=%s converged=%s n=%s" % (rb["cap"], rb["F_ext"], rb["converged"], rb["n"]))
    return ("REPRODUCED-WITHIN-TOLERANCE" if nd == 0 else "NOT-REPRODUCED"), 2


def toolchain():
    def first(cmd):
        try:
            return subprocess.run(cmd, capture_output=True, text=True).stdout.splitlines()[0]
        except Exception as e:  # noqa
            return "unavailable (%s)" % e
    return ["c++ --version: " + first(["c++", "--version"]), "g++ --version: " + first(["g++", "--version"]),
            "clang++ --version: " + first(["clang++", "--version"]), "python3: " + sys.version.split()[0],
            "uname -srm: " + first(["uname", "-srm"]),
            "LAPACK/BLAS: Apple Accelerate framework (linked by sim/lab/b4k scripts with -framework Accelerate "
            "on Darwin; VECLIB_MAXIMUM_THREADS=1); C1a, B1, B2 and B6d binaries link no LAPACK",
            "sw_vers: " + " ".join(subprocess.run(["sw_vers"], capture_output=True, text=True).stdout.split())]


def cmd_compare():
    rec = records()
    rows = []
    for item in ["R1", "R2", "R3", "R4", "R5", "R6"]:
        log = ["# %s comparison log (rule: %s)" % (item, RULE[item])]
        r = rec.get(item)
        if r is None:
            v, nf = "NOT-DETERMINED (operational)", 0
            log.append("not run")
        else:
            log.append("command: %s  env overrides: %s" % (" ".join(r["argv"]), r["env_overrides"]))
            log.append("wall_s=%s exit=%s timeout=%s opfail=%r" % (r["wall_s"], r["exit"], r["timeout"], r["opfail"]))
            if r["opfail"]:
                v, nf = "NOT-DETERMINED (operational)", 0
            else:
                v, nf = globals()["cmp_" + item](wc(item), log)
        log.append("VERDICT %s: %s" % (item, v))
        fn = "cmp_%s.txt" % item
        open(os.path.join(OUT, fn), "w").write("\n".join(l.replace(SCR, "$LAB_SCRATCH/" + os.path.basename(SCR)) for l in log) + "\n")
        cmdline = " ".join(r["argv"]).replace(SCR, "$LAB_SCRATCH/" + os.path.basename(SCR)) if r else ""
        if r and r["env_overrides"]:
            cmdline = " ".join("%s=%s" % (k, v2.replace(SCR, "$LAB_SCRATCH/" + os.path.basename(SCR)))
                               for k, v2 in r["env_overrides"].items()) + " " + cmdline
        rows.append({"item": item, "command": cmdline, "register_entries": REG[item], "comparison_rule": RULE[item],
                     "n_compared": nf, "comparison_log": fn, "verdict": v, "wall_s": r["wall_s"] if r else "",
                     "exit": r["exit"] if r else ""})
    with open(os.path.join(OUT, "verdicts.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)
    tot = sum(r["wall_s"] for r in rec.values())
    if REV:
        red = json.loads(json.dumps(rec).replace(SCR, "$LAB_SCRATCH/d2r8_" + REV))
        json.dump(red, open(os.path.join(OUT, "runs.json"), "w"), indent=1, sort_keys=True)
    tc = toolchain() + ["snapshot: sanitized working-directory snapshot (not a git checkout; no commit id available); "
                        "PREREG sha256 " + sha("data/lab/d2_repro/PREREG.md"),
                        "total item wall time: %.1f s (cap 1800 s)" % tot] + (
        ["cumulative with first run: %.1f s (cap 1800 s, wall-clock)" % (tot + PRIOR_USED_S)] if REV else [])
    open(os.path.join(OUT, "toolchain.txt"), "w").write("\n".join(tc) + "\n")
    for r in rows:
        print(r["item"], r["verdict"], r["wall_s"])
    print("total wall %.1f s" % tot)


def cmd_diag_dgeev():
    """Post-hoc, information only (review F1): which lines of a dgeev_*.txt file change between executions?
    Rebuilds floating_split exactly as run_step2.sh does, runs it twice on the R5 export w300_r40, and diffs the two
    outputs and the R5 dgeev output line by line. Not a re-run item; no verdict depends on it."""
    d = wc("R5")
    exp, ref = os.path.join(d, "scr/k0_export_w300_r40.txt"), os.path.join(d, "scr/dgeev_w300_r40.txt")
    b = os.path.join(SCR, "diag_dgeev")
    os.makedirs(b, exist_ok=True)
    libs = ["-framework", "Accelerate"] if sys.platform == "darwin" else ["-llapack", "-lblas"]
    subprocess.run(["g++", "-O2", "-std=c++17", "sim/lab/b4k/floating_split.cpp", "-o", b + "/fs"] + libs, check=True)
    env = dict(os.environ, VECLIB_MAXIMUM_THREADS="1", OMP_NUM_THREADS="1")
    outs = []
    for k in (1, 2):
        o = os.path.join(b, "run%d.txt" % k)
        subprocess.run([b + "/fs", exp, o], env=env, check=True, stdout=subprocess.DEVNULL)
        outs.append(o)
    log = ["# post-hoc dgeev line diagnostic (review F1; information only, not a preregistered item)",
           "binary: g++ -O2 -std=c++17 sim/lab/b4k/floating_split.cpp -framework Accelerate; VECLIB_MAXIMUM_THREADS=1",
           "input: R5 confirmation-run export k0_export_w300_r40.txt sha256 " + sha(exp)]
    files = [("R5", ref), ("diag1", outs[0]), ("diag2", outs[1])]
    for i in range(3):
        for j in range(i + 1, 3):
            a, c = open(files[i][1]).read().splitlines(), open(files[j][1]).read().splitlines()
            dl = [n for n, (x, y) in enumerate(zip(a, c), 1) if x != y]
            keys = [a[n - 1].split()[0] if a[n - 1].split() else "" for n in dl]
            log.append("%s vs %s: lines %d vs %d; differing lines %s; first tokens of differing lines %s"
                       % (files[i][0], files[j][0], len(a), len(c), dl, keys))
    for name, p in files:
        L = [l for l in open(p).read().splitlines() if not re.match(r"^(A_dgeev_s|AT_dgeev_s)\b", l)]
        log.append("%s sha256 whole file %s; sha256 of lines without A_dgeev_s/AT_dgeev_s %s"
                   % (name, sha(p), hashlib.sha256(("\n".join(L) + "\n").encode()).hexdigest()))
    open(os.path.join(OUT, "diag_dgeev.txt"), "w").write("\n".join(l.replace(SCR, "$LAB_SCRATCH/d2r8_" + REV)
                                                             for l in log) + "\n")
    print("\n".join(log))


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "diag_dgeev":
        cmd_diag_dgeev()
    elif len(sys.argv) >= 3 and sys.argv[1] == "run":
        cmd_run(sys.argv[2])
    elif len(sys.argv) == 2 and sys.argv[1] == "compare":
        cmd_compare()
    else:
        raise SystemExit(__doc__)
