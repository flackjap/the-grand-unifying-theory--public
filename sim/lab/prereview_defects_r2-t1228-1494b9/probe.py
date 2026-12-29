#!/usr/bin/env python3
"""Tested-blocker probe (PREREG Q6) for the pre-review defects ledger r2 (task t1228-1494b9).

For every NEEDS-REWORDING / ERROR-FOUND row of verdicts.csv: on a SCRATCH COPY of the tree (--tree, must lie under a
'scratch' directory) run each existing check at baseline, apply the row's minimal correction (old -> new substring,
once, on the recorded line), rerun every check, restore the original bytes and verify SHA-256 equality.
Outcome per (location, check): LIVE-BLOCK (baseline exit 0, after nonzero), ADDS-FAILURE (baseline nonzero, new
failure lines after), NOT-TRIGGERED. Governing OD: OPEN entries of docs/research/owner-decisions.json whose JSON text
contains one of the check's mechanism keys (listed below); otherwise 'none (no governing open OD)'.

Usage: python3 -I probe.py --tree $LAB_SCRATCH/probe/tree --verdicts <verdicts.csv> --out <dir>
"""
import argparse, csv, hashlib, json, re, subprocess, sys
from pathlib import Path

PY = [sys.executable, "-I"]
B2B1_PIN = "b2b1_pin_stage"
D3R6_PIN = "d3r6_prehash_pin_stage"
CHECKS = [  # name, argv (run from tree root), mechanism keys searched in OPEN OD text
    ("check_register", PY + ["sim/lab/d1_register/check_register.py"], ["check_register.py", "row-snapshot"]),
    ("check_applied_d1r25", PY + ["sim/lab/d1_r25-t1227-9152cc/check_applied.py", "--root", "."], ["check_applied", "D1 r25"]),
    ("line_diff_foundfix", PY + ["sim/lab/d2_report/foundfix-t1224-90a972/line_diff.py"], ["foundfix-t1224-90a972/line_diff.py"]),
    ("line_diff_s1s2fix", PY + ["sim/lab/d2_report/s1s2fix-t1224-14e4f8/line_diff.py"], ["s1s2fix-t1224-14e4f8"]),
    ("check_foundation_current", PY + ["sim/lab/d2_report/foundfix-t1224-90a972/check_foundation_current.py"], ["check_foundation_current"]),
    ("check_section1", PY + ["sim/lab/d2_report/section1-t1222-d40302/check_section1.py"], ["check_section1"]),
    ("check_section2", PY + ["sim/lab/d2_report/section2-t1222-d60bf4/check_section2.py"], ["check_section2"]),
    ("check_section9", PY + ["sim/lab/d2_report/section9-t1218-fb2b1d/check_section9.py"], ["check_section9"]),
    ("check_r31", PY + ["sim/lab/d2_r31_b6dalg-t1226-cf809a/check_r31.py"], ["check_r31"]),
    ("check_r32", PY + ["sim/lab/d2_r32_b6ds5-t1226-dac83d/check_r32.py"], ["check_r32"]),
    ("check_article", PY + ["sim/lab/d3_article/check_article.py"], ["check_article", "popular-article checker"]),
    ("article_run_controls", PY + ["sim/lab/d3_article/run_controls.py"], ["run_controls", "popular-article checker"]),
    (B2B1_PIN, None, ["b2b1_xverify", "t1228-a581a6"]),
    (D3R6_PIN, None, ["d3_r6_c1n04fix", "t1228-9fb17b"]),  # r1, PREREG_ADDENDUM_R1 A1 (review R0-F1)
]
FAILISH = re.compile(r"FAIL|differ|changed|does not|mismatch|not match|PROBLEM|error", re.I)


def pin_stage_script(tree):
    """Lines of the committed b2b1 reproduce.sh up to and including the input-hash cmp, verbatim."""
    src = (tree / "sim/lab/b2b1_xverify-t1228-a581a6/reproduce.sh").read_text(encoding="utf-8").split("\n")
    end = [i for i, L in enumerate(src) if L.startswith('cmp "$tmp/start" "$d/input_hashes_start.txt"')][0]
    return "\n".join(src[:end + 1]) + "\necho PIN-STAGE-OK\n"


def d3r6_pin_stage_script(tree):
    """Committed d3_r6 reproduce.sh, verbatim: top through the PRE_REG= line, then step 3 ('# 3. pre and post
    scratch copies') through the 'echo "mode:' line (pre-state reconstruction + hash comparisons, exit 4 on
    mismatch). Steps 1-2 (derivations, g++ compile, C3 run) and 4-5 are excluded (PREREG_ADDENDUM_R1 A1)."""
    src = (tree / "sim/lab/d3_r6_c1n04fix-t1228-9fb17b/reproduce.sh").read_text(encoding="utf-8").split("\n")
    a = [i for i, L in enumerate(src) if L.startswith("PRE_REG=")][0]
    b = [i for i, L in enumerate(src) if L.startswith("# 3. pre and post scratch copies")][0]
    c = [i for i, L in enumerate(src) if L.startswith('echo "mode: ')][0]
    return "\n".join(src[:a + 1] + src[b:c + 1]) + "\necho PIN-STAGE-OK\n"


def run(tree, name, argv, scratch_env):
    if name in (B2B1_PIN, D3R6_PIN):
        script = pin_stage_script(tree) if name == B2B1_PIN else d3r6_pin_stage_script(tree)
        p = subprocess.run(["sh", "-c", script], cwd=tree, capture_output=True, text=True,
                           timeout=300, env=scratch_env)
    else:
        p = subprocess.run(argv, cwd=tree, capture_output=True, text=True, timeout=600, env=scratch_env)
    lines = [L.rstrip() for L in (p.stdout + p.stderr).split("\n")]
    return p.returncode, set(L for L in lines if FAILISH.search(L))


def open_ods(tree):
    d = json.loads((tree / "docs/research/owner-decisions.json").read_text(encoding="utf-8"))
    items = d.get("decisions", d) if isinstance(d, dict) else d
    items = items.values() if isinstance(items, dict) else items
    return {x["id"]: json.dumps(x, ensure_ascii=False) for x in items
            if isinstance(x, dict) and str(x.get("status", "")).upper() == "OPEN"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tree", required=True)
    ap.add_argument("--verdicts", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    tree = Path(a.tree).resolve()
    if "scratch" not in tree.parts:
        sys.exit("refusing: --tree must be a scratch copy")
    import os
    env = dict(os.environ)
    env["LAB_SCRATCH"] = str(tree.parent / "lab_scratch")
    Path(env["LAB_SCRATCH"]).mkdir(exist_ok=True)
    ods = open_ods(tree)
    gov = {}
    for name, _, keys in CHECKS:
        hits = sorted(i for i, t in ods.items() if any(k in t for k in keys))
        gov[name] = ";".join(hits) if hits else "none (no governing open OD)"
    base = {n: run(tree, n, c, env) for n, c, _ in CHECKS}
    rows = [r for r in csv.DictReader(open(a.verdicts, encoding="utf-8"))
            if r["verdict"] in ("NEEDS-REWORDING", "ERROR-FOUND")]
    out = []
    for r in rows:
        fp = tree / r["path"]
        orig = fp.read_bytes()
        h0 = hashlib.sha256(orig).hexdigest()
        lines = orig.decode("utf-8").split("\n")
        ln = int(r["line"])
        assert lines[ln - 1].count(r["correction_old"]) == 1, (r["path"], ln)
        lines[ln - 1] = lines[ln - 1].replace(r["correction_old"], r["correction_new"], 1)
        fp.write_bytes("\n".join(lines).encode("utf-8"))
        try:
            for name, cmd, _ in CHECKS:
                be, bl = base[name]
                ae, al = run(tree, name, cmd, env)
                added = sorted(al - bl)
                if be == 0 and ae != 0:
                    v = "LIVE-BLOCK"
                elif be != 0 and added:
                    v = "ADDS-FAILURE"
                else:
                    v = "NOT-TRIGGERED"
                out.append({"path": r["path"], "line": ln, "family": r["family"], "verdict": r["verdict"],
                            "check": name, "baseline_exit": be, "after_exit": ae, "outcome": v,
                            "governing_od": gov[name] if v != "NOT-TRIGGERED" else "",
                            "first_added_line": (re.sub(r"\S*/xverify\.\w+/", "<mktemp>/", added[0])[:200]
                                                 if added else "")})
        finally:
            fp.write_bytes(orig)
        if hashlib.sha256(fp.read_bytes()).hexdigest() != h0:
            sys.exit("RESTORE FAILED for %s" % r["path"])
    outd = Path(a.out)
    with open(outd / "blockers.csv", "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(out)
    with open(outd / "probe_baseline.txt", "w", encoding="utf-8") as fh:
        for n, _, _ in CHECKS:
            fh.write("baseline %s exit %d | mechanism ODs: %s\n" % (n, base[n][0], gov[n]))
        fh.write("open owner decisions: %d (%s)\n" % (len(ods), ",".join(sorted(ods))))
        fh.write("locations probed: %d; all restored with SHA-256 equality\n" % len(rows))
    print("probed %d locations, %d rows" % (len(rows), len(out)))


if __name__ == "__main__":
    main()
