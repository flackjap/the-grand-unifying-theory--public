#!/usr/bin/env python3
"""Task t1231-8241d4 Part B controls (PREREG §7) on scratch copies of sim/lab/d1_register only.

    python3 -I sim/lab/register_corrections_prep-t1231-8241d4/run_partb_controls.py --root . --scratch DIR

P0 unmutated copy: check_register.py exit 0. B1 one task removed from r14: exit 1 and the FAIL-line set is exactly
{that task's 'not accounted for' line}. B2 an artifact added to r14: the guard line 'review_mapping_r14.json must add no
artifact and no entry mapping'. B3 an entry mapping added to r14: same guard line. B4 an r14 key redefining an earlier
other_record (t1222-d40302 of r12): the 'redefines' guard line. Exit 0 iff all behave as required.
"""
import argparse, json, os, shutil, subprocess, sys


def run(root):
    p = subprocess.run([sys.executable, "-I", "-B", "sim/lab/d1_register/check_register.py", "--brief"], cwd=root,
                       capture_output=True, text=True, env={"PATH": "/usr/bin:/bin", "PYTHONDONTWRITEBYTECODE": "1"})
    fails = [l for l in p.stdout.splitlines() if l.startswith("FAIL")]
    return p.returncode, fails, (p.stdout.strip().splitlines() or [""])[-1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--scratch", required=True)
    a = ap.parse_args()
    src = os.path.abspath(a.root)
    ws = os.path.join(os.path.abspath(a.scratch), "ws")
    if os.path.exists(ws):
        shutil.rmtree(ws)
    # minimal copy: everything the checker reads lives in the repository; copy the tree without scratch and .lab
    shutil.copytree(src, ws, ignore=shutil.ignore_patterns("scratch", ".lab", "__pycache__", ".git"))
    r14p = os.path.join(ws, "sim/lab/d1_register/review_mapping_r14.json")
    orig = open(r14p, encoding="utf-8").read()
    base = json.loads(orig)
    results, ok_all = [], True

    def case(name, mutate, check):
        nonlocal ok_all
        m = json.loads(orig)
        if mutate:
            mutate(m)
        with open(r14p, "w", encoding="utf-8") as fh:
            json.dump(m, fh, indent=1, ensure_ascii=False)
        rc, fails, last = run(ws)
        ok = check(rc, fails)
        ok_all &= ok
        results.append("%s: exit %d; %s; FAIL lines %d %s -> %s" % (name, rc, last, len(fails), fails[:2], "AS REQUIRED" if ok else "NOT AS REQUIRED"))

    drop = sorted(base["other_records"])[5]
    case("P0 unmutated r14", None, lambda rc, f: rc == 0 and not f)
    case("B1 remove %s from r14" % drop, lambda m: m["other_records"].pop(drop),
         lambda rc, f: rc == 1 and f == ["FAIL: review records of task %s are not accounted for in the mapping file" % drop])
    guard = "review_mapping_r14.json must add no artifact and no entry mapping"
    case("B2 add an artifact to r14", lambda m: m["artifacts"].update({"X-r26": {"task_id": drop, "ids": []}}),
         lambda rc, f: rc == 1 and any(guard in x for x in f))
    case("B3 add an entry mapping to r14", lambda m: m["entries"].update({"B4K-25": {"maps": [], "coverage": "full", "why": "x"}}),
         lambda rc, f: rc == 1 and any(guard in x for x in f))
    case("B4 r14 redefines r12 other_record t1222-d40302", lambda m: m["other_records"].update({"t1222-d40302": "x. r26 applies no promotion."}),
         lambda rc, f: rc == 1 and any("review_mapping_r14.json redefines other_records t1222-d40302" in x for x in f))
    with open(r14p, "w", encoding="utf-8") as fh:
        fh.write(orig)
    for r in results:
        print(r)
    print("PARTB_CONTROLS: %s (%d cases)" % ("ALL AS REQUIRED" if ok_all else "FAILURE", len(results)))
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())
