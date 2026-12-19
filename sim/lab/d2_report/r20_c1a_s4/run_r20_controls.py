"""D2 r20 negative controls (PREREG_R20.md §8). Each control mutates a temporary copy of the edited drafts and runs
check_r20.py on it. Base must PASS; every control must be REJECTED. Usage: python3 -I -B run_r20_controls.py [ROOT]
"""
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
import edits_r20 as E  # noqa: E402

CHECK = os.path.join(HERE, "check_r20.py")
NEEDED = [E.REPORT, E.REGISTER, "data/lab/d2_report/r20_c1a_s4/pinned_line_sha256.json",
          "sim/lab/d1_register/r10_status_baseline.json"] + sorted({s[0] for e in E.EDITS for s in e[5]})
L491_OLD = "[reg: C1A-27; DERIVATION; RETRACTED] [reg: C1A-26; DERIVATION; RETRACTED]"


def ed(fid):
    return [e for e in E.EDITS if e[0] == fid][0]


def revert(fid):
    def f(rep, reg):
        e = ed(fid)
        return rep.replace(e[3], e[2], 1), reg
    return f


def sub(which, old, new):
    def f(rep, reg):
        if which == "rep":
            assert rep.count(old) >= 1, old
            return rep.replace(old, new, 1), reg
        assert reg.count(old) >= 1, old
        return rep, reg.replace(old, new, 1)
    return f


def row(reg, rid):
    lines = reg.split("\n")
    k = [i for i, ln in enumerate(lines) if ln.startswith(f"| {rid} |") and "| DERIVATION |" in ln]
    assert len(k) == 1
    return lines, k[0]


def status_change(rep, reg):
    lines, k = row(reg, "C1A-15")
    assert "| UNREVIEWED |" in lines[k]
    lines[k] = lines[k].replace("| UNREVIEWED |", "| REVIEWED-CROSS-PROVIDER |", 1)
    return rep, "\n".join(lines)


def claim_change(rep, reg):
    lines, k = row(reg, "C1A-15")
    lines[k] = lines[k].replace("holds only in the normalization", "holds in the normalization", 1)
    return rep, "\n".join(lines)


def crlf(which, n):
    def f(rep, reg):
        t = rep if which == "rep" else reg
        lines = t.split("\n")
        lines[n - 1] += "\r"
        t = "\n".join(lines)
        return (t, reg) if which == "rep" else (rep, t)
    return f


CONTROLS = [
    ("N01 edit undeclared report line (pinned 491)", sub("rep", L491_OLD, L491_OLD + " ")),
    ("N02 status change C1A-15", status_change),
    ("N03 claim-cell change C1A-15", claim_change),
    ("N04 CRLF on unlisted report line 5", crlf("rep", 5)),
    ("N05 CRLF on unlisted register line 5", crlf("reg", 5)),
    ("N06 revert fix at pinned 489 (C1A-15)", revert("Q006")),
    ("N07 revert fix at pinned 557 (overclaim)", revert("Q079")),
    ("N08 revert fix at pinned 490 (stale U4C-1)", revert("Q070")),
    ("N09 delete qualifier 'at fixed charge $Q$' (489)", sub("rep", "taken at fixed charge $Q$", "taken")),
    ("N12 delete header line", sub("rep", E.HEADER_LINE + "\n", "")),
    ("N13 alter r14 note", sub("reg", "They change no claim cell and no status.", "They change no claim cell.")),
]


def run(root, check=CHECK):
    p = subprocess.run([sys.executable, "-I", "-B", check, root], capture_output=True, text=True)
    res = [ln for ln in p.stdout.splitlines() if ln.startswith("RESULT")]
    rec = [ln for ln in p.stdout.splitlines() if ln.startswith("exact reconstruction")]
    ff = [ln for ln in p.stdout.splitlines() if ln.startswith("FAIL")][:1]
    return p.returncode, (res[0] if res else "no RESULT"), (rec[0] if rec else ""), (ff[0][:120] if ff else "")


def n11(tmp, rep0, reg0):
    """Edit-table widening: a copy of the edit table declares an extra edit on pinned line 491 and the draft carries
    it, so exact reconstruction succeeds; only the fixed 20-unit set in check_r20.py can reject it."""
    d = os.path.join(tmp, "ctl11")
    os.makedirs(d, exist_ok=True)
    shutil.copyfile(CHECK, os.path.join(d, "check_r20.py"))
    src = open(os.path.join(HERE, "edits_r20.py"), encoding="utf-8").read()
    extra = ("\nEDITS.append(('X491', 491, " + repr(L491_OLD) + ", " + repr(L491_OLD + " (widened)") +
             ", (), (), 'X'))\n")
    with open(os.path.join(d, "edits_r20.py"), "w", encoding="utf-8") as f:
        f.write(src + extra)
    rep = rep0.replace(L491_OLD, L491_OLD + " (widened)", 1)
    open(os.path.join(tmp, E.REPORT), "w", encoding="utf-8", newline="").write(rep)
    open(os.path.join(tmp, E.REGISTER), "w", encoding="utf-8", newline="").write(reg0)
    out = run(tmp, check=os.path.join(d, "check_r20.py"))
    shutil.rmtree(d)
    return out


N10_OLD, N10_NEW = "residuals are below 4e-12 (C1A-03)", "residuals are below 4e-12 and 999.998 (C1A-03)"
# rev2 (review R2): the reviewer's bypass, an unsourced numeral formatted as inline code
N14_OLD, N14_NEW = "over a fifth in magnitude", "over `999.998` in magnitude"
# rev2: a locator-shaped inline-code span whose line range lies outside the file is not exempt
N15_OLD, N15_NEW = "`:806`;", "`:999806`;"  # Q065, pinned 565; not a required qualifier


def coordinated(tmp, rep0, reg0, tag, fid, old, new):
    """Coordinated mutation: the replacement text of edit `fid` is changed in a copy of the edit table AND on the
    corresponding draft line (pinned n is draft index n after the header line), so exact reconstruction succeeds
    and only check step 5 (numeral / locator rule) can reject it."""
    d = os.path.join(tmp, "ctl" + tag)
    os.makedirs(d, exist_ok=True)
    shutil.copyfile(CHECK, os.path.join(d, "check_r20.py"))
    src = open(os.path.join(HERE, "edits_r20.py"), encoding="utf-8").read()
    q = ed(fid)
    assert q[3].count(old) == 1, (fid, old)
    extra = ("\nEDITS[[e[0] for e in EDITS].index(" + repr(fid) + ")] = (lambda e: e[:3] + (e[3].replace(" +
             repr(old) + ", " + repr(new) + "),) + e[4:])(EDITS[[e[0] for e in EDITS].index(" + repr(fid) + ")])\n")
    with open(os.path.join(d, "edits_r20.py"), "w", encoding="utf-8") as f:
        f.write(src + extra)
    lines = rep0.split("\n")
    assert lines[q[1]].count(old) == 1, f"draft line {q[1] + 1} does not carry the {fid} text"
    lines[q[1]] = lines[q[1]].replace(old, new)
    open(os.path.join(tmp, E.REPORT), "w", encoding="utf-8", newline="").write("\n".join(lines))
    open(os.path.join(tmp, E.REGISTER), "w", encoding="utf-8", newline="").write(reg0)
    out = run(tmp, check=os.path.join(d, "check_r20.py"))
    shutil.rmtree(d)
    return out


def n10(tmp, rep0, reg0):
    """Unsourced numeral (rev1, review R3) in the Q029 replacement on pinned line 709. The control passes only if
    reconstruction is ok and the first failure is the Q029 numeral diagnostic naming 999.998."""
    assert ed("Q029")[1] == 709
    return coordinated(tmp, rep0, reg0, "10", "Q029", N10_OLD, N10_NEW)


def main(root="."):
    ok = True
    with tempfile.TemporaryDirectory() as tmp:
        for rel in NEEDED:
            os.makedirs(os.path.dirname(os.path.join(tmp, rel)), exist_ok=True)
            shutil.copyfile(os.path.join(root, rel), os.path.join(tmp, rel))
        rep0 = open(os.path.join(tmp, E.REPORT), encoding="utf-8", newline="").read()
        reg0 = open(os.path.join(tmp, E.REGISTER), encoding="utf-8", newline="").read()
        rc, res, _, _ = run(tmp)
        print(f"BASE (unmutated): {res}")
        ok &= rc == 0
        rejected = 0
        for name, f in CONTROLS:
            rep, reg = f(rep0, reg0)
            assert (rep, reg) != (rep0, reg0), f"{name}: mutation did not change anything"
            open(os.path.join(tmp, E.REPORT), "w", encoding="utf-8", newline="").write(rep)
            open(os.path.join(tmp, E.REGISTER), "w", encoding="utf-8", newline="").write(reg)
            rc, res, _, why = run(tmp)
            rejected += rc != 0
            ok &= rc != 0
            print(f"{name}: {'REJECTED' if rc else 'ACCEPTED'} [{res}] {why}")
        rc, res, rec, why = n10(tmp, rep0, reg0)
        good = rc != 0 and rec.endswith("ok") and "Q029: numerals not in" in why and "999.998" in why
        rejected += good
        ok &= good
        print(f"N10 unsourced numeral on pinned 709 (edit table and draft both mutated): "
              f"{'REJECTED by the numeral rule' if good else 'NOT REJECTED AS INTENDED'} [{rec}; {res}] {why}")
        rc, res, rec, why = n11(tmp, rep0, reg0)
        rejected += rc != 0
        ok &= rc != 0 and rec.endswith("ok")
        print(f"N11 edit-table widening to pinned 491: {'REJECTED' if rc else 'ACCEPTED'} [{rec}; {res}] {why}")
        rc, res, rec, why = coordinated(tmp, rep0, reg0, "14", "Q029", N14_OLD, N14_NEW)
        good = rc != 0 and rec.endswith("ok") and "Q029: numerals not in" in why and "999.998" in why
        rejected += good
        ok &= good
        print(f"N14 unsourced numeral as inline code on pinned 709 (edit table and draft both mutated): "
              f"{'REJECTED by the numeral rule' if good else 'NOT REJECTED AS INTENDED'} [{rec}; {res}] {why}")
        rc, res, rec, why = coordinated(tmp, rep0, reg0, "15", "Q065", N15_OLD, N15_NEW)
        good = rc != 0 and rec.endswith("ok") and "Q065: locator" in why and "outside" in why
        rejected += good
        ok &= good
        print(f"N15 out-of-range locator on pinned 565 (edit table and draft both mutated): "
              f"{'REJECTED by the locator rule' if good else 'NOT REJECTED AS INTENDED'} [{rec}; {res}] {why}")
        open(os.path.join(tmp, E.REPORT), "w", encoding="utf-8", newline="").write(rep0)
        open(os.path.join(tmp, E.REGISTER), "w", encoding="utf-8", newline="").write(reg0)
        rc, res, _, _ = run(tmp)
        print(f"BASE (restored): {res}")
        ok &= rc == 0
    print(f"controls rejected: {rejected} of {len(CONTROLS) + 4}")
    print("CONTROLS", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
