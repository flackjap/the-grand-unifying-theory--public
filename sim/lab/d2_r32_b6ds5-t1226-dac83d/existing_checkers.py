#!/usr/bin/env python3
"""D2 r32 (t1226-dac83d): run every committed draft/register checker, unmodified, in a workspace copy.

Copied from sim/lab/d2_r31_b6dalg-t1226-cf809a/existing_checkers.py (same logic and normalisation); the list adds
the r31 task checker (default and --pretask modes) and the r31 evidence script (its --out points into the copy).

Usage (repository root): python3 -I sim/lab/d2_r32_b6ds5-t1226-dac83d/existing_checkers.py WS [--log P]
WS is a full copy of the workspace (before-copy or after-copy, made in $LAB_SCRATCH), so checkers that write
logs write them inside the copy and never into the working tree. For each checker it records exit code, the
last summary line, the number of problem lines and the SHA-256 of the sorted problem list, so a before/after
comparison can test 'identical problem list'. The checker list extends the D1 r21 list
(sim/lab/d1_r21_records-t1223-f3de27/checkers_before_after.sh) with the D2 r29/r30 current-text checkers.
"""
import hashlib, re, subprocess, sys
from pathlib import Path

CHECKERS = [
 "sim/lab/d1_register/check_register.py",
 "sim/lab/d2_report/check_section10.py", "sim/lab/d2_report/check_section11.py",
 "sim/lab/d2_report/check_section3.py", "sim/lab/d2_report/check_section3_b4k.py",
 "sim/lab/d2_report/check_section4_c1a.py", "sim/lab/d2_report/check_section4_force.py",
 "sim/lab/d2_report/check_section4_force_r6.py", "sim/lab/d2_report/check_section7.py",
 "sim/lab/d2_report/check_section8.py", "sim/lab/d2_report/r18_s3b4k/check_r18.py",
 "sim/lab/d2_report/r19_b4s_s4/check_r19.py", "sim/lab/d2_report/r20_c1a_s4/check_r20.py",
 "sim/lab/d2_report/r21_s8/check_r21.py", "sim/lab/d2_report/r22_s10/check_r22.py",
 "sim/lab/d2_report/r23_s7/check_r23.py", "sim/lab/d2_report/r24_s6_s10-t1222-d23a88/check_r24.py",
 "sim/lab/d2_report/r25_s10-t1222-1f7457/check_r25.py", "sim/lab/d2_report/r26_s10fix-t1223-e49518/check_r26.py",
 "sim/lab/d2_report/section1-t1222-d40302/check_section1.py", "sim/lab/d2_report/section2-t1222-d60bf4/check_section2.py",
 "sim/lab/d2_report/section9-t1218-fb2b1d/check_section9.py", "sim/lab/d3_article/check_article.py",
 "sim/lab/d2_report/s1s2fix-t1224-14e4f8/check_s1s2_current.py", "sim/lab/d2_report/s1s2fix-t1224-14e4f8/line_diff.py",
 "sim/lab/d2_report/foundfix-t1224-90a972/check_foundation_current.py", "sim/lab/d2_report/foundfix-t1224-90a972/line_diff.py",
 # r32 additions: the r31 task checker and evidence script, run unmodified inside the copy
 "sim/lab/d2_r31_b6dalg-t1226-cf809a/check_r31.py", "sim/lab/d2_r31_b6dalg-t1226-cf809a/check_r31.py --pretask",
 "sim/lab/d2_r31_b6dalg-t1226-cf809a/evidence.py --out data/lab/scratch/r32_evidence_out",
]
PROB = re.compile(r"^\s*(FAIL\b|\[FAIL\]|MISMATCH|ERROR|Traceback)|\bFAIL\b[:\s\[]")
SUMM = re.compile(r"RESULT|SUMMARY|VERIFIED|PASS|FAIL")
# Normalisation for the 'identical problem list' comparison: embedded digests, line totals, the NT6 list of
# register IDs named in a unit, and derived failure-count summary lines are masked; rule, location and the
# offending token are kept. Both raw and normalised hashes are logged.
NORM = [(re.compile(r"\b[0-9a-f]{16,64}\b"), "<HEX>"), (re.compile(r"\d+ vs \d+ lines"), "<N> vs <M> lines"),
        (re.compile(r"named in the unit \([^)]*\)"), "named in the unit (<IDS>)")]
COUNTLINE = re.compile(r"RESULT|\d+ failures|failing checks")


def norm(lines):
    out = set()
    for l in lines:
        if COUNTLINE.search(l):
            continue
        for rx, rep in NORM:
            l = rx.sub(rep, l)
        out.add(l)
    return sorted(out)


def main():
    ws = Path(sys.argv[1]).resolve()
    log = sys.argv[sys.argv.index("--log") + 1] if "--log" in sys.argv else None
    out = ["existing_checkers.py (t1226-dac83d) ws=%s" % ws.name]  # t1226-dac83d
    for c in CHECKERS:
        cargs = c.split()
        if "--out" in cargs:
            (ws / cargs[cargs.index("--out") + 1]).mkdir(parents=True, exist_ok=True)
        if not (ws / cargs[0]).exists():
            out.append("%s | ABSENT" % c)
            continue
        sha = hashlib.sha256((ws / cargs[0]).read_bytes()).hexdigest()[:16]
        try:
            p = subprocess.run([sys.executable, "-I"] + cargs, cwd=ws, capture_output=True, text=True, timeout=900)
            rc, txt = p.returncode, (p.stdout + "\n" + p.stderr)
        except subprocess.TimeoutExpired:
            rc, txt = -9, "TIMEOUT"
        lines = [l.rstrip() for l in txt.split("\n") if l.strip()]
        probs = sorted(set(re.sub(r"\s+", " ", l) for l in lines if PROB.search(l) and not re.search(r"\bPASS\b", l)))
        summ = [l for l in lines if SUMM.search(l)]
        last = (summ[-1] if summ else (lines[-1] if lines else ""))[:150]
        ph = hashlib.sha256("\n".join(probs).encode()).hexdigest()[:16]
        np_ = norm(probs)
        nh = hashlib.sha256("\n".join(np_).encode()).hexdigest()[:16]
        out.append("%s | script %s | exit %d | problems %d sha %s | normalised %d sha %s | %s" % (c, sha, rc, len(probs), ph, len(np_), nh, last))
        if "--dump" in sys.argv:
            d = Path(sys.argv[sys.argv.index("--dump") + 1]); d.mkdir(parents=True, exist_ok=True)
            (d / (c.replace("/", "_").replace(" ", "_") + ".txt")).write_text("\n".join(np_) + "\n", encoding="utf-8")
            # revision 1 (review F3): raw problem lines kept next to the normalised list
            (d / (c.replace("/", "_").replace(" ", "_") + ".raw.txt")).write_text("\n".join(probs) + "\n", encoding="utf-8")
        if "--show" in sys.argv:
            for l in probs[:6]:
                out.append("    " + l[:200])
    text = "\n".join(out) + "\n"
    sys.stdout.write(text)
    if log:
        Path(log).write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
