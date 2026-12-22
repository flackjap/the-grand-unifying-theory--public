#!/usr/bin/env python3
"""Pre-registered negative controls NC01-NC20 (NC16-NC20 added in revision r1) for check_section2.py (PREREG §7).
Each control writes mutated copies to $LAB_SCRATCH/s2nc/ and must make the checker
exit 1 reporting the expected rule; the unmodified inputs must exit 0.
Run from the repository root:  python3 -I sim/lab/d2_report/section2-t1222-d60bf4/run_negative_controls.py
"""
import hashlib, os, shutil, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHK = str(HERE / "check_section2.py")
D = "research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md"
DATA = "data/lab/d2_report/section2-t1222-d60bf4"
TR = "publication/2026-12/TECHNICAL_REPORT.md"
S = Path(os.environ.get("LAB_SCRATCH", "data/lab/scratch")) / "s2nc"


def run(args):
    p = subprocess.run([sys.executable, "-I", CHK] + args, capture_output=True, text=True)
    return p.returncode, p.stdout.strip().split("\n")[-1]


def mut_draft(name, old, new, count=1):
    t = Path(D).read_text()
    assert old in t, (name, old)
    p = S / (name + ".md")
    p.write_text(t.replace(old, new, count))
    return ["--draft", str(p)]


def mut_data(name, fn, old, new, keep_sha=False):
    """Mutate a data file. Unless keep_sha is True, SHA256SUMS.txt is recomputed so that
    the control isolates its own rule from rule S (revision r1, review finding F3)."""
    d = S / (name + "_data")
    shutil.copytree(DATA, d)
    t = (d / fn).read_text()
    assert old in t, (name, old)
    (d / fn).write_text(t.replace(old, new, 1))
    if not keep_sha:
        with open(d / "SHA256SUMS.txt", "w") as f:
            for n in ("assumption_attribution.csv", "pairwise_comparison.csv"):
                f.write("%s  %s\n" % (hashlib.sha256((d / n).read_bytes()).hexdigest(), n))
    return ["--data", str(d)]


def row_of(fn, prefix):
    for l in (Path(DATA) / fn).read_text().split("\n"):
        if l.startswith(prefix):
            return l + "\n"
    raise AssertionError(prefix)


def main():
    if S.exists():
        shutil.rmtree(S)
    S.mkdir(parents=True)
    controls = [
        ("NC01", "R", lambda: mut_draft("NC01", "[reg: B6-02; MODEL_ASSUMPTION; REVIEWED-SAME-PROVIDER]", "[reg: B6-02; MODEL_ASSUMPTION; REVIEWED-CROSS-PROVIDER]")),
        ("NC02", "R", lambda: mut_draft("NC02", "[reg: C1A-34; MODEL_ASSUMPTION; UNREVIEWED]", "[reg: C1A-34; DERIVATION; UNREVIEWED]")),
        ("NC03", "P", lambda: mut_draft("NC03", "**[DERIVATION]** Premises: $m_\\sigma\\ne0$ with the C1A-01 premises otherwise; conclusion:", "**[DERIVATION]** For $m_\\sigma\\ne0$:")),
        ("NC04", "C", lambda: mut_draft("NC04", "CONFLICT P153", "Observation")),
        ("NC05", "A", lambda: mut_data("NC05", "assumption_attribution.csv", "E2S-09,MODEL_ASSUMPTION,UNREVIEWED,CL5", "E2S-09,MODEL_ASSUMPTION,UNREVIEWED,CL1")),
        ("NC06", "N", lambda: mut_draft("NC06", "model-specific results and failures say nothing about", "model-specific results and failures say little about")),
        ("NC07", "K", lambda: mut_draft("NC07", "(key `Deser1970` in", "(key `Fierz1939` in")),
        ("NC08", "L", lambda: mut_draft("NC08", "- **[MODEL_ASSUMPTION]** CL4 is a computational", "- CL4 is a computational")),
        ("NC09", "L", lambda: mut_draft("NC09", "- **[MODEL_ASSUMPTION]** CL4 is a computational", "- **[MODEL_ASSUMPTION]** **[DERIVATION]** CL4 is a computational")),
        ("NC10", "U", lambda: mut_draft("NC10", "[unreg: U2-3]", "[unreg: U2-99]")),
        ("NC11", "A", lambda: mut_data("NC11", "assumption_attribution.csv", row_of("assumption_attribution.csv", "B6D-19,"), "")),
        ("NC12", "H", None),
        ("NC13", "S", lambda: mut_data("NC13", "pairwise_comparison.csv", ",CONFLICT,R3,", ",AGREE,R3,", keep_sha=True)),
        ("NC14", "A", lambda: mut_draft("NC14", "[reg: B6D-19; MODEL_ASSUMPTION; UNREVIEWED] |", "[unreg: U2-7] |")),
        ("NC15", "G", lambda: mut_draft("NC15", "the stage-2d results cited in §4.5", "this refutes the Dynamic-Space Hypothesis, and the stage-2d results cited in §4.5")),
        # added in revision r1 (deviation D6), from review findings F1 and F3
        ("NC16", "R", lambda: mut_draft("NC16", "[reg: B6-02; MODEL_ASSUMPTION; REVIEWED-SAME-PROVIDER]", "[reg: B6-02; MODEL_ASSUMPTION; UNREVIEWED · CONTESTED]")),
        ("NC17", "A", lambda: mut_data("NC17", "assumption_attribution.csv", "E2S-09,", "C1A-01,DERIVATION,REVIEWED-CROSS-PROVIDER,CL1,extra non-MA row,1,0\nE2S-09,")),
        ("NC18", "Q", lambda: mut_data("NC18", "pairwise_comparison.csv", "CLAIMS_REGISTER.md:634", "CLAIMS_REGISTER.md:527")),
        ("NC19", "Q", lambda: mut_data("NC19", "pairwise_comparison.csv", "TECHNICAL_REPORT.md:762", "TECHNICAL_REPORT.md:561")),
        ("NC20", "A", lambda: mut_data("NC20", "assumption_attribution.csv", "B6-02,MODEL_ASSUMPTION,REVIEWED-SAME-PROVIDER", "B6-02,MODEL_ASSUMPTION,REVIEWED-CROSS-PROVIDER")),
    ]
    out = []
    rc0, last0 = run([])
    out.append("PC00 unmodified: exit %d %s" % (rc0, last0))
    bad = rc0 != 0
    for name, rule, make in controls:
        if name == "NC12":
            t = Path(TR).read_bytes()
            p = S / "NC12_TR.md"
            p.write_bytes(t.replace(b"Section 3 drafted", b"Section 3 Drafted", 1))
            args = ["--report", str(p)]
        else:
            args = make()
        rc, last = run(args)
        got = last.split("rules ")[-1].strip(")").split(",") if "rules" in last else []
        ok = rc == 1 and rule in got
        only = got == [rule]
        bad |= not ok
        out.append("%s expect %s: exit %d %s -> %s" % (name, rule, rc, last, ("REJECTED-AS-EXPECTED" + ("" if only else " (also other rules)")) if ok else "CONTROL-BROKEN"))
    out.append("RESULT: %s" % ("PASS (all %d controls rejected, unmodified accepted)" % len(controls) if not bad else "FAIL"))
    print("\n".join(out))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
