#!/usr/bin/env python3
"""Seeded negative controls for check_r26.py (PREREG.md §6). Each control mutates a copy of the corrected
report or register in $LAB_SCRATCH and runs the checker on it; a control passes only if the checker rejects
it (exit != 0). Output is deterministic (no timestamps, no scratch paths).

Usage (repository root): python3 -I -B sim/lab/d2_report/r26_s10fix-t1223-e49518/run_controls_r26.py
"""
import os, random, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CHECK = os.path.join(HERE, "check_r26.py")
TR = "publication/2026-12/TECHNICAL_REPORT.md"
REG = "publication/2026-12/CLAIMS_REGISTER.md"
SEED = 20261223


def line_sub(n, old, new):
    def f(txt):
        L = txt.split("\n")
        assert old in L[n - 1], (n, old)
        L[n - 1] = L[n - 1].replace(old, new, 1)
        return "\n".join(L)
    return f


def text_sub(old, new):
    def f(txt):
        assert old in txt, old
        return txt.replace(old, new, 1)
    return f


def status_cell(txt):
    L = txt.split("\n")
    i = [k for k, l in enumerate(L) if l.startswith("| E2S-01 |")][0]
    c = L[i].split("|")
    assert c[6].strip() == "UNREVIEWED", c[6]
    c[6] = " REVIEWED-SAME-PROVIDER "
    L[i] = "|".join(c)
    return "\n".join(L)


def kind_cell(txt):
    L = txt.split("\n")
    i = [k for k, l in enumerate(L) if l.startswith("| E2S-01 |")][0]
    c = L[i].split("|")
    assert c[3].strip() == "NUMERICAL_OBSERVATION", c[3]
    c[3] = " DERIVATION "
    L[i] = "|".join(c)
    return "\n".join(L)


CONTROLS = [
    ("C01", "revert F1 count to 12", TR, line_sub(982, "10 stage-2b solves (20 checkpoint rows)", "12 stage-2b solves")),
    ("C02", "drop 'owner disposition requested' (F3)", TR, line_sub(1003, "owner disposition requested; ", "")),
    ("C03", "reintroduce undated absence phrase on 1038", TR,
     line_sub(1038, "replication partial; review record not in the r24 authoring snapshot of 2026-12-22, now in "
                    "`docs/research/review-records/t1222-755f26/` (provenance only; no status change)",
              "replication partial; no review record in this snapshot")),
    ("C04", "change E2S-01 Status cell", REG, status_cell),
    ("C05", "edit unlisted report line 983", TR, line_sub(983, "which was not re-run (§10.4)", "which was re-run (§10.4)")),
    ("C06", "restore wrong README path on 1004", TR,
     line_sub(1004, "replay of `sim/lab/d2_section6/README.md` (steps 0–5)",
              "replay of `sim/lab/e2_xverify_t1222-755f26/README.md` (steps 0–5)")),
    ("C07", "delete the D1 r19 header", REG, text_sub("## D1 r19 revision note", "## D1 r19 note")),
    ("C08", "alter original r17 text", REG, text_sub("an audit of the historical E2 computations and of the drafts",
                                                     "an audit of the historical E2 computations")),
    ("C09", "cite a nonexistent file on 1004", TR,
     line_sub(1004, "`sim/lab/e2_xverify_t1222-755f26/run.py`", "`sim/lab/e2_xverify_t1222-755f26/driver.py`")),
    ("C10", "state the 6e-R1 owner question resolved", TR,
     line_sub(1003, "6e-R1 owner question remains OPEN", "6e-R1 owner question resolved")),
    ("C11", "drop the §10.4 G6 pointer on 991", TR,
     line_sub(991, "; their later re-execution by record t1220-930aba, on log evidence only, is reported in §10.4 row G6", "")),
    ("C12", "revert F5 wording", TR,
     line_sub(1022, "R5 `dgeev` scratch hashes differ; on", "R5 `dgeev` scratch hashes differ only through the wall-time lines; on")),
    ("C13", "change E2S-01 Kind cell", REG, kind_cell),
    ("C14", "undated 'this snapshot' about t1222-755f26 on 1004", TR,
     line_sub(1004, "not in the r24 authoring snapshot of 2026-12-22", "not in this snapshot")),
    ("C15", "drop the r17 erratum pointer", REG,
     text_sub(" [erratum 2026-12-23, D1 r19: this phrase is dated to the r17 authoring snapshot of 2026-12-22; "
              "see the D1 r19 revision note]", "")),
]


def run_check(report, register):
    p = subprocess.run([sys.executable, "-I", "-B", CHECK, "--report", report, "--register", register],
                       capture_output=True, text=True, timeout=60)
    fl = [l for l in p.stdout.splitlines() if l.startswith("FAIL ")]
    return p.returncode, fl, p.stdout.strip().splitlines()[-1] if p.stdout.strip() else "(no output)"


def main():
    scratch = os.path.join(os.environ.get("LAB_SCRATCH", "data/lab/scratch"), "r26_controls")
    os.makedirs(scratch, exist_ok=True)
    order = list(CONTROLS)
    random.Random(SEED).shuffle(order)
    src = {TR: open(TR, encoding="utf-8", newline="").read(), REG: open(REG, encoding="utf-8", newline="").read()}
    rc0, fl0, last0 = run_check(TR, REG)
    print("# r26 negative controls (seed %d, order shuffled); baseline on corrected files: exit=%d %s" % (SEED, rc0, last0))
    ok = 0
    for cid, desc, target, mut in order:
        files = {TR: os.path.join(scratch, "TR.md"), REG: os.path.join(scratch, "REG.md")}
        for k in (TR, REG):
            with open(files[k], "w", encoding="utf-8", newline="") as f:
                f.write(mut(src[k]) if k == target else src[k])
        rc, fl, last = run_check(files[TR], files[REG])
        rej = rc != 0
        ok += rej
        print("%s\t%s\t%s\texit=%d\t%s\t%s" % (cid, "REJECTED" if rej else "NOT-DETECTED", desc, rc,
                                             fl[0][5:] if fl else "-", "+%d more" % (len(fl) - 1) if len(fl) > 1 else ""))
    print("controls: %d/%d rejected -> %s" % (ok, len(order), "PASS" if ok == len(order) and rc0 == 0 else "FAIL"))
    return 0 if ok == len(order) and rc0 == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
