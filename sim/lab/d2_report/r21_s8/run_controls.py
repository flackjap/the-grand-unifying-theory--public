#!/usr/bin/env python3
"""D2 r21: negative controls for reproduce_by_claim_id.py (PREREG_R21.md §5). All mutations act on scratch copies
under $LAB_SCRATCH (default data/lab/scratch); committed files are never modified.

Usage (from the repository root): python3 -I sim/lab/d2_report/r21_s8/run_controls.py [--log data/lab/d2_report/r21_s8/controls.log]
Exit 0 only if the positive control passes and every negative control exits non-zero with its named diagnostic.
"""
import json, os, re, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
SCRIPT = os.path.join(HERE, "reproduce_by_claim_id.py")
REG = "publication/2026-12/CLAIMS_REGISTER.md"
S8 = "data/lab/d2_report/section8"


def needed_files():
    fs = {REG, S8 + "/PREREG.md", S8 + "/PREREG.sha256.txt", S8 + "/POSTHOC.md", S8 + "/table.csv", S8 + "/posthoc.csv"}
    def walk(o):
        if isinstance(o, dict):
            if isinstance(o.get("f"), str):
                fs.add(o["f"])
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    for p in (S8 + "/PREREG.md", S8 + "/POSTHOC.md"):
        for blk in re.findall(r"```json\n(.*?)```", open(os.path.join(REPO, p), encoding="utf-8").read(), re.S):
            walk(json.loads(blk))
    return sorted(fs)


def make_copy(base, name):
    root = os.path.join(base, name)
    if os.path.exists(root):
        shutil.rmtree(root)
    for f in needed_files():
        os.makedirs(os.path.dirname(os.path.join(root, f)), exist_ok=True)
        shutil.copyfile(os.path.join(REPO, f), os.path.join(root, f))
    return root


def edit(root, rel, fn):
    p = os.path.join(root, rel)
    txt = open(p, encoding="utf-8").read()
    new = fn(txt)
    if new == txt:
        raise SystemExit("control set-up failed: mutation of %s had no effect" % rel)
    open(p, "w", encoding="utf-8").write(new)


def claim_line(txt, cid):
    ls = txt.split("\n")
    k = [i for i, l in enumerate(ls) if re.match(r"^\| %s \| .+? \| [A-Z_]+ \| " % re.escape(cid), l)]
    assert len(k) == 1, (cid, k)
    return ls, k[0]


def dup(cid):
    def f(txt):
        ls, k = claim_line(txt, cid)
        return "\n".join(ls[:k + 1] + [ls[k]] + ls[k + 1:])
    return f


def delete(cid):
    def f(txt):
        ls, k = claim_line(txt, cid)
        return "\n".join(ls[:k] + ls[k + 1:])
    return f


def swap(a, b):
    def f(txt):
        ls, i = claim_line(txt, a)
        _, j = claim_line(txt, b)
        ls[i], ls[j] = ls[j], ls[i]
        return "\n".join(ls)
    return f


CONTROLS = [
    ("PC", "unmodified scratch copy", None, None, None),
    ("NC1", "register value mutated (B1-04 0.00273% -> 0.00274%)", REG,
     lambda t: t.replace("change, relative to the perturbed initial value: 0.00273%", "change, relative to the perturbed initial value: 0.00274%", 1),
     ("VALUE-MISMATCH", "REPRODUCTION-MISMATCH")),
    ("NC2", "claim ID duplicated (second B6D-16 claim row)", REG, dup("B6D-16"), ("AMBIGUOUS-CLAIM-ID",)),
    ("NC3", "claim row deleted (B4S-03)", REG, delete("B4S-03"), ("MISSING-CLAIM-ID",)),
    ("NC4", "register threshold changed (B4K-03 pre-registered 1e-8 -> 2e-8, I11 cutoff)", REG,
     lambda t: t.replace("against the pre-registered 1e-8, a tolerance", "against the pre-registered 2e-8, a tolerance", 1),
     ("VALUE-MISMATCH", "REPRODUCTION-MISMATCH")),
    ("NC5", "frozen rule changed (PREREG.md I01 cutoff regex)", S8 + "/PREREG.md",
     lambda t: t.replace('"re":"historical ([0-9.]+)% bound"', '"re":"historical ([0-9.]+)% limit"', 1), ("PREREG-HASH",)),
    ("NC6", "regex target reworded (B2-01 'maximum relative deviation of')", REG,
     lambda t: t.replace("with a maximum relative deviation of 4.005e-4", "with a largest relative deviation of 4.005e-4", 1),
     ("REGEX-NO-MATCH",)),
    ("NC7", "sealed table.csv corrupted (I23 label flipped)", S8 + "/table.csv",
     lambda t: re.sub(r"^(I23,.*?)MARGIN-EXCEEDS-STATED-BUDGET", r"\1MARGIN-WITHIN-STATED-BUDGET", t, count=1, flags=re.M),
     ("REPRODUCTION-MISMATCH",)),
    ("NC8", "claim rows reordered (B1-04 and B1-05 swapped)", REG, swap("B1-04", "B1-05"), ("ORDER-INCONSISTENT",)),
]


def main():
    log = sys.argv[sys.argv.index("--log") + 1] if "--log" in sys.argv else None
    base = os.path.join(os.environ.get("LAB_SCRATCH") or os.path.join(REPO, "data/lab/scratch"), "r21_controls")
    out, ok_all, pc_ok = [], True, False
    for cid, desc, rel, fn, want in CONTROLS:
        root = make_copy(base, cid)
        if fn:
            edit(root, rel, fn)
        r = subprocess.run([sys.executable, "-I", SCRIPT, "--root", root, "--outdir", os.path.join(root, "out")],
                           capture_output=True, text=True, timeout=120)
        msg = (r.stderr.strip() or r.stdout.strip()).splitlines()
        first = msg[0] if msg else ""
        if want is None:
            ok = pc_ok = r.returncode == 0
            verdict = "PASS (exit 0)" if ok else "UNEXPECTED exit %d" % r.returncode
        else:
            hit = [w for w in want if w in r.stderr]
            ok = r.returncode != 0 and bool(hit)
            verdict = ("REJECTED exit %d [%s]" % (r.returncode, hit[0])) if ok else "NOT REJECTED exit %d" % r.returncode
        ok_all &= ok
        out.append("%-4s %-80s %s\n       %s" % (cid, desc, verdict, first[:240]))
    out.append("r21 controls: %s (%d negative controls, positive control %s)" % (
        "ALL REJECTED, POSITIVE PASS" if ok_all else "FAIL", len(CONTROLS) - 1, "pass" if pc_ok else "FAIL"))
    text = "\n".join(out) + "\n"
    sys.stdout.write(text)
    if log:
        open(os.path.join(REPO, log), "w", encoding="utf-8").write(text)
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())
