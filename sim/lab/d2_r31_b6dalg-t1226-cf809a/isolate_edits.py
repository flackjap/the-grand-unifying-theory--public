#!/usr/bin/env python3
"""D2 r31 (t1226-cf809a): per-edit checker-conflict test.

    python3 -I sim/lab/d2_r31_b6dalg-t1226-cf809a/isolate_edits.py BEFORE_WS TRIAL_WS --log P [--only K,K]

BEFORE_WS is the full pre-edit workspace copy, TRIAL_WS a second full copy (both in $LAB_SCRATCH). For each
edit separately (13 report lines, the header note on line 20, the appended register block) the trial copy's
report and register are reset to the pre-edit files, only that edit is applied, every committed checker is
run unmodified (existing_checkers.py) and its normalised problem list is compared with the pre-edit one.
An edit 'conflicts' if any checker gains a problem or changes exit code. The working tree is never written.
"""
import argparse, shutil, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
import edits  # noqa: E402
import json  # noqa: E402

TR, REG = edits.TR, edits.REG


def one(rec, tr, reg, key):
    L = tr.split("\n")
    if key == "register":
        return tr, reg + "\n".join(edits.REG_BLOCK) + "\n"
    if key == "header":
        L[19] = L[19] + edits.HEADER_NOTE
        return "\n".join(L), reg
    n = int(key)
    old, new = edits.TR_EDITS[n]
    s = L[n - 1].replace(old, new)
    if n in edits.TR_EDITS_EXTRA:
        s = s.replace(*edits.TR_EDITS_EXTRA[n])
    L[n - 1] = s
    return "\n".join(L), reg


def run(ws, dump):
    if dump.exists():
        shutil.rmtree(dump)
    p = subprocess.run([sys.executable, "-I", str(HERE / "existing_checkers.py"), str(ws), "--dump", str(dump)],
                       capture_output=True, text=True)
    st = {}
    for l in p.stdout.split("\n"):
        if l.startswith("sim/"):
            st[l.split(" | ")[0]] = l.split(" | ")[2]
    # revision 1: existing_checkers.py now also writes *.raw.txt; the verdict uses the normalised lists only,
    # raw-only differences are printed separately
    rd = lambda raw: {f.name: set(f.read_text(encoding="utf-8").split("\n")) - {""} for f in dump.iterdir()
                      if f.name.endswith(".raw.txt") == raw}
    return st, rd(False), rd(True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("before"); ap.add_argument("trial"); ap.add_argument("--log", required=True)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    B, T = Path(a.before).resolve(), Path(a.trial).resolve()
    rec = json.loads(edits.PRE.read_text(encoding="utf-8"))
    tr0, reg0 = (B / TR).read_text(encoding="utf-8"), (B / REG).read_text(encoding="utf-8")
    st0, d0, r0 = run(B, T.parent / "iso_dump_before")
    keys = a.only.split(",") if a.only else [str(n) for n in sorted(edits.TR_EDITS)] + ["header", "register"]
    out = []
    for k in keys:
        tr, reg = one(rec, tr0, reg0, k)
        (T / TR).write_text(tr, encoding="utf-8"); (T / REG).write_text(reg, encoding="utf-8")
        st, d, r = run(T, T.parent / "iso_dump_trial")
        diffs = []
        for c in sorted(set(d0) | set(d)):
            new, gone = d.get(c, set()) - d0.get(c, set()), d0.get(c, set()) - d.get(c, set())
            if new or gone:
                diffs.append((c, sorted(new), sorted(gone)))
        exch = [c for c in st0 if st0[c] != st.get(c)]
        verdict = "CONFLICT" if (any(x[1] for x in diffs) or exch) else "NO-CONFLICT"
        out.append("EDIT %s: %s (exit-code changes: %s)" % (k, verdict, ", ".join(exch) or "none"))
        for c, new, gone in diffs:
            for x in new:
                out.append("    + %s: %s" % (c, x[:230]))
            for x in gone:
                out.append("    - %s: %s" % (c, x[:230]))
        for c in sorted(set(r0) | set(r)):
            if r.get(c, set()) != r0.get(c, set()):
                for x in sorted(r.get(c, set()) - r0.get(c, set())):
                    out.append("    raw-only + %s: %s" % (c, x[:230]))
                for x in sorted(r0.get(c, set()) - r.get(c, set())):
                    out.append("    raw-only - %s: %s" % (c, x[:230]))
    (T / TR).write_text(tr0, encoding="utf-8"); (T / REG).write_text(reg0, encoding="utf-8")
    text = "\n".join(out) + "\n"
    sys.stdout.write(text)
    Path(a.log).write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
