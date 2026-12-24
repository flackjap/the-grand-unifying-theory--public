#!/usr/bin/env python3
"""Negative controls K1-K12 for task t1224-90a972 (PREREG §8). Each control mutates a scratch copy of
the revised report and runs check_foundation_current.py on it; every control must give RESULT: FAIL.

    python3 -I sim/lab/d2_report/foundfix-t1224-90a972/run_controls.py --scratch DIR [--log PATH]
"""
import argparse, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPORT = "publication/2026-12/TECHNICAL_REPORT.md"


def rep(n, old, new):
    def f(L):
        assert old in L[n - 1], (n, old)
        L[n - 1] = L[n - 1].replace(old, new, 1)
    return f


def insert_mid(L):
    L.insert(500, "inserted line")


CONTROLS = [
    ("K1", "reinsert stale [unreg: U-1] tag on L45", rep(45, "[reg: B4S-42; MODEL_ASSUMPTION; UNREVIEWED]", "[unreg: U-1]")),
    ("K2", "reinsert drifted :106 locator on L200", rep(200, "CLAIMS_REGISTER.md:420", "CLAIMS_REGISTER.md:106")),
    ("K3", "single-rule B4K-12 count on L79 (OD-005 violation)",
     rep(79, "under the step-1 minK rule (1e-8) 4 of the 15 hold; under the prospective rule 15 of 15", "15 of 15 hold")),
    ("K4", "upgrade B4K-25 review status on L167",
     rep(167, "[reg: B4K-25; CONDITIONAL_CONSTRUCTION; REVIEWED-SAME-PROVIDER]", "[reg: B4K-25; CONDITIONAL_CONSTRUCTION; REVIEWED-CROSS-PROVIDER]")),
    ("K5", "restore superseded eigensolver clause on L79",
     rep(79, "Within B4s the $l=0$ result rested on", "so the $l=0$ result rests on the non-symmetric eigensolver. Within B4s the $l=0$ result rested on")),
    ("K6", "relabel L166 as DERIVATION", rep(166, "- **[OPEN_QUESTION]**", "- **[DERIVATION]**")),
    ("K7", "drop h=0.20 from L375", rep(375, "\\{0.25,0.20,0.16\\}", "\\{0.25,0.16\\}")),
    ("K8", "restore B6-19 tag on L376",
     rep(376, "[reg: B6-05; NUMERICAL_OBSERVATION; REVIEWED-SAME-PROVIDER]", "[reg: B6-19; DERIVATION; UNREVIEWED]")),
    ("K9", "restore summary.txt:17–19 on L463", rep(463, "summary.txt:17`, `:19`", "summary.txt:17–19`")),
    ("K10", "insert a line mid-file", insert_mid),
    ("K11", "delete X1 clause on L379",
     rep(379, "X1 existence of the single S1 soliton under the radial ansatz (numerical, at sampled points; §3.3), while no static two-body solution exists; ", "")),
    ("K12", "downgrade B4S-42 Kind on L60",
     rep(60, "[reg: B4S-42; MODEL_ASSUMPTION; UNREVIEWED]", "[reg: B4S-42; DERIVATION; UNREVIEWED]")),
    ("K13", "cross-provider prose for a step-5 entry on L79",
     rep(79, "By a derived argument", "By a cross-provider reviewed derived argument")),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scratch", required=True)
    ap.add_argument("--log", default=None)
    a = ap.parse_args()
    sd = Path(a.scratch)
    sd.mkdir(parents=True, exist_ok=True)
    base = Path(REPORT).read_text(encoding="utf-8").split("\n")
    out, rejected = [], 0
    for cid, desc, f in CONTROLS:
        L = list(base)
        f(L)
        p = sd / ("%s.md" % cid)
        p.write_text("\n".join(L), encoding="utf-8")
        r = subprocess.run([sys.executable, "-I", str(HERE / "check_foundation_current.py"), "--report", str(p)],
                           capture_output=True, text=True)
        verdict = r.stdout.strip().splitlines()[-1] if r.stdout.strip() else "NO OUTPUT"
        ok = r.returncode != 0 and verdict == "RESULT: FAIL"
        rejected += ok
        out.append("%s %-4s %s -> %s (exit %d)" % ("REJECTED" if ok else "ACCEPTED!", cid, desc, verdict, r.returncode))
    out.append("CONTROLS: %d/%d rejected -> %s" % (rejected, len(CONTROLS), "PASS" if rejected == len(CONTROLS) else "FAIL"))
    text = "\n".join(out) + "\n"
    if a.log:
        Path(a.log).write_text(text, encoding="utf-8")
    print(text, end="")
    return 0 if rejected == len(CONTROLS) else 1


if __name__ == "__main__":
    sys.exit(main())
