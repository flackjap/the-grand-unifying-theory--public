#!/usr/bin/env python3
"""Task t1231-ac7673, PREREG_ADDENDUM_3 item 4: supplementary checker sweep (section C of checker_sweep.txt).

    python3 -I sweep_supp.py --root . --post DRYRUN_REPORT --scratch DIR --out FILE [--timeout 60] [--jobs 8]

Discovery: every *.py / *.sh under sim/lab/ whose text contains 'TECHNICAL_REPORT.md' or '2ae5bb61', excluding this
task's own directory. Each candidate runs UNCHANGED with zero arguments (python3 -I / sh) from the root of a fresh
APFS clone (cp -cR) of (i) the current tree and (ii) the current tree with the dry-run report in place. Writes only
under --scratch and --out. A lower bound: argument-requiring scripts, timeouts and checkers that do not name the
report are not assessed.
"""
import argparse, concurrent.futures as cf, hashlib, os, re, shutil, signal, subprocess, sys

SELF = "sim/lab/tr_corrections_consolidated-t1231-ac7673"
TR = "publication/2026-12/TECHNICAL_REPORT.md"
KEY = re.compile(r"TECHNICAL_REPORT\.md|2ae5bb61")
FAILPAT = re.compile(r"FAIL|ERROR|Error|error|assert|mismatch|differs|!=|not found|does not", re.I)


def discover(root):
    out = []
    for d, ds, fs in os.walk(os.path.join(root, "sim/lab")):
        ds.sort()
        rel = os.path.relpath(d, root)
        if rel == SELF or rel.startswith(SELF + "/"):
            ds[:] = []
            continue
        for f in fs:
            if f.endswith((".py", ".sh")):
                p = os.path.join(rel, f)
                try:
                    t = open(os.path.join(root, p), encoding="utf-8", errors="replace").read()
                except OSError:
                    continue
                if KEY.search(t):
                    out.append(p)
    return sorted(out)


def run_one(base, script, jobdir, timeout):
    if os.path.exists(jobdir):
        shutil.rmtree(jobdir)
    subprocess.run(["cp", "-cR", base, jobdir], check=True)
    sc = os.path.join(jobdir, "data/lab/scratch")
    os.makedirs(os.path.join(sc, "tmp"), exist_ok=True)
    env = dict(os.environ, LAB_SCRATCH=sc, TMPDIR=os.path.join(sc, "tmp"))
    argv = ([sys.executable, "-I", script] if script.endswith(".py") else ["sh", script])
    p = subprocess.Popen(argv, cwd=jobdir, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                         stderr=subprocess.STDOUT, start_new_session=True)
    try:
        out, _ = p.communicate(timeout=timeout)
        code = p.returncode
    except subprocess.TimeoutExpired:
        try:
            os.killpg(p.pid, signal.SIGKILL)
        except OSError:
            pass
        out, _ = p.communicate()
        code = "TIMEOUT"
    txt = out.decode("utf-8", "replace").replace(jobdir, "<clone>")
    shutil.rmtree(jobdir, ignore_errors=True)
    lines = [l.strip() for l in txt.splitlines() if l.strip()]
    last = lines[-1][:220] if lines else ""
    fails = [l[:240] for l in lines if FAILPAT.search(l)][:3]
    usage = any(l.lower().startswith("usage:") for l in lines)
    return code, last, fails, usage


def classify(c, d):
    (cc, cl, _, cu), (dc, dl, _, du) = c, d
    if cc == "TIMEOUT" or dc == "TIMEOUT":
        return "TIMEOUT (NOT-ASSESSED)"
    if cc == 2 and dc == 2 and cu and du:
        return "NEEDS-ARGS (NOT-ASSESSED)"
    if cc == 0 and dc == 0:
        return "PASS-BOTH"
    if cc == 0:
        return "BREAKS-ON-APPLICATION"
    if dc == 0:
        return "PASSES-ONLY-ON-DRYRUN"
    return "FAILS-BOTH-SAME" if (cc == dc and cl == dl) else "FAILS-BOTH-CHANGED"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--post", required=True)
    ap.add_argument("--scratch", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--timeout", type=int, default=60)
    ap.add_argument("--jobs", type=int, default=8)
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    X = os.path.abspath(a.scratch)
    if os.path.exists(X):
        shutil.rmtree(X)
    os.makedirs(X)
    cand = discover(root)
    bc, bd = os.path.join(X, "base_cur"), os.path.join(X, "base_dry")
    subprocess.run(["rsync", "-a", "--exclude", "data/lab/scratch", "--exclude", ".lab", root + "/", bc + "/"], check=True)
    subprocess.run(["cp", "-cR", bc, bd], check=True)
    shutil.copyfile(a.post, os.path.join(bd, TR))
    hc = hashlib.sha256(open(os.path.join(bc, TR), "rb").read()).hexdigest()
    hd = hashlib.sha256(open(os.path.join(bd, TR), "rb").read()).hexdigest()
    jobs = {}
    with cf.ThreadPoolExecutor(a.jobs) as ex:
        for i, s in enumerate(cand):
            jobs[(s, "cur")] = ex.submit(run_one, bc, s, os.path.join(X, "j%03dc" % i), a.timeout)
            jobs[(s, "dry")] = ex.submit(run_one, bd, s, os.path.join(X, "j%03dd" % i), a.timeout)
        res = {k: f.result() for k, f in jobs.items()}
    out = ["## C. supplementary sweep (PREREG_ADDENDUM_3 item 4): %d candidates, zero arguments, timeout %d s" % (len(cand), a.timeout),
           "# current report sha256 %s; dry-run report sha256 %s" % (hc, hd),
           "# format: class | script | exit current/dry-run | last line current || last line dry-run"]
    cnt = {}
    for s in cand:
        c, d = res[(s, "cur")], res[(s, "dry")]
        k = classify(c, d)
        cnt[k] = cnt.get(k, 0) + 1
        out.append("%s | %s | %s/%s | %s || %s" % (k, s, c[0], d[0], c[1], d[1]))
        if k in ("BREAKS-ON-APPLICATION", "FAILS-BOTH-CHANGED", "PASSES-ONLY-ON-DRYRUN"):
            for l in d[2]:
                out.append("    dry-run reason: " + l)
    out.append("# C summary: " + "; ".join("%s=%d" % kv for kv in sorted(cnt.items())))
    open(a.out, "w", encoding="utf-8").write("\n".join(out) + "\n")
    shutil.rmtree(bc, ignore_errors=True)
    shutil.rmtree(bd, ignore_errors=True)
    print(out[-1])


if __name__ == "__main__":
    main()
