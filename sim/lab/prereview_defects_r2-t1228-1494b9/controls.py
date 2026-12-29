#!/usr/bin/env python3
"""Negative and positive controls (PREREG Q8) for the pre-review defects ledger r2 (task t1228-1494b9).

NC-B1  : mutated t=20 sample (69.5861 -> 69.5821) in a scratch copy of original.txt; the t>0 strict-bound count must
         drop by one, and the F-B1 exclusivity rule (ERROR-FOUND iff >= 2 sampled times t>0 below the bound) must flip.
NC-LOC : planted defective sentence appended to a scratch copy of S1; the locator must report it under F-B1 and F-EXPL.
NC-LR  : (r1) rederive.py with corrupted or missing --lr-tex must exit nonzero and write no lr_check.txt; genuine TeX
         must pass; run_all.sh without LR_TEX must exit nonzero and leave lr_check.txt unchanged.
NC-HASH: one-character edit of a scratch copy of the article must change its SHA-256.
PC     : the locator run twice on the unmodified targets gives identical location lists.
Usage: python3 -I controls.py --root . --scratch $LAB_SCRATCH/controls --out <dir>   (exit 0 iff all pass)
"""
import argparse, hashlib, os, shutil, subprocess, sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import rederive  # noqa: E402
import locate  # noqa: E402

PLANT = "The historical bound holds only at the final time, as the explicit relation shows."


def exclusivity_verdict(samples):
    n = sum(1 for r in samples if r["below_0.003pct"] and float(r["t"]) > 0)
    return n, ("ERROR-FOUND" if n >= 2 else "HOLDS-AS-WORDED")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--scratch", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--lr-tex", default=None)  # r1: genuine LR TeX for the NC-LR fail-closed control
    a = ap.parse_args()
    root, sc = Path(a.root), Path(a.scratch)
    if "scratch" not in sc.resolve().parts:
        sys.exit("refusing: --scratch must lie under a scratch directory")
    sc.mkdir(parents=True, exist_ok=True)
    log, ok = [], True

    real = rederive.b1_samples(root / "data/lab/b1/original.txt")
    n0, v0 = exclusivity_verdict(real)
    mut = sc / "original_mutated.txt"
    txt = (root / "data/lab/b1/original.txt").read_text(encoding="utf-8")
    old = "t =   20.0 | |psi(0)| = 0.48051 | sigma(0) = 0.12390 | Q(r<20) = 69.5861"
    assert txt.count(old) == 1
    mut.write_text(txt.replace(old, old[:-7] + "69.5821"), encoding="utf-8")
    n1, v1 = exclusivity_verdict(rederive.b1_samples(mut))
    p = (n1 == n0 - 1) and (v0 != v1)
    ok &= p
    log.append("NC-B1 %s: real t>0 count %d -> %s; mutated count %d -> %s" % ("PASS" if p else "FAIL", n0, v0, n1, v1))

    s1 = locate.TARGETS["S1"]
    cp = sc / "SECTION1_planted.md"
    shutil.copyfile(root / s1, cp)
    with open(cp, "a", encoding="utf-8") as fh:
        fh.write("\n" + PLANT + "\n")
    hits = [r for r in locate.locate(root, {s1: str(cp)}) if r["target"] == "S1"]
    fams = sorted({r["family"] for r in hits if PLANT[:40] in r["line_text_head"]})
    p = fams == ["F-B1", "F-EXPL"]
    ok &= p
    log.append("NC-LOC %s: planted line found under %s" % ("PASS" if p else "FAIL", ",".join(fams) or "nothing"))

    art = root / locate.TARGETS["ART"]
    ca = sc / "article_copy.md"
    shutil.copyfile(art, ca)
    h0 = hashlib.sha256(ca.read_bytes()).hexdigest()
    b = ca.read_bytes()
    ca.write_bytes(b.replace(b"holds only at", b"holds  only at", 1))
    h1 = hashlib.sha256(ca.read_bytes()).hexdigest()
    p = h0 != h1 and h0 == hashlib.sha256(art.read_bytes()).hexdigest()
    ok &= p
    log.append("NC-HASH %s: copy sha256 %s.. -> %s.." % ("PASS" if p else "FAIL", h0[:12], h1[:12]))

    r1, r2 = locate.locate(root), locate.locate(root)
    p = r1 == r2 and len(r1) > 0
    ok &= p
    log.append("PC %s: two locator runs identical (%d locations)" % ("PASS" if p else "FAIL", len(r1)))

    # r1 (PREREG_ADDENDUM_R1 A4, review R0-F5): R-EXPL must fail closed and write nothing.
    if a.lr_tex:
        rd = Path(__file__).resolve().parent / "rederive.py"
        good = Path(a.lr_tex).read_bytes()
        bad = sc / "lr_corrupted.tex"
        bad.write_bytes(good.replace(b"are exact in the large-$Q$ limit", b"are approximate", 1))
        res = []
        for tag, tex in (("corrupted", bad), ("missing", sc / "no_such_file.tex"), ("genuine", Path(a.lr_tex))):
            od = sc / ("lrout_" + tag)
            shutil.rmtree(od, ignore_errors=True)
            pr = subprocess.run([sys.executable, "-I", str(rd), "--root", str(root), "--out", str(od),
                                 "--lr-tex", str(tex)], capture_output=True, text=True, timeout=300)
            res.append((tag, pr.returncode, (od / "lr_check.txt").exists()))
        env = {k: v for k, v in os.environ.items() if k != "LR_TEX"}
        lr_out = root / "data/lab/prereview_defects_r2-t1228-1494b9/lr_check.txt"
        h_before = hashlib.sha256(lr_out.read_bytes()).hexdigest() if lr_out.exists() else ""
        pr = subprocess.run(["sh", str(rd.parent / "run_all.sh")], cwd=root, env=env, capture_output=True,
                            text=True, timeout=60)
        h_after = hashlib.sha256(lr_out.read_bytes()).hexdigest() if lr_out.exists() else ""
        res.append(("run_all-without-LR_TEX", pr.returncode, h_before != h_after))
        p = (bad.read_bytes() != good and res[0][1] != 0 and not res[0][2] and res[1][1] != 0 and not res[1][2]
             and res[2][1] == 0 and res[2][2] and res[3][1] != 0 and not res[3][2])
        ok &= p
        log.append("NC-LR %s: rederive.py exit/lr_check written: %s" % (
            "PASS" if p else "FAIL", "; ".join("%s %d/%s" % r for r in res)))
    else:
        ok = False
        log.append("NC-LR FAIL: --lr-tex not given")
    log.append("ALL CONTROLS %s" % ("PASS" if ok else "FAIL"))
    (Path(a.out) / "controls.log").write_text("\n".join(log) + "\n", encoding="utf-8")
    print("\n".join(log))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
