"""D2 r19 negative controls (PREREG_R19.md §8). Each control mutates a temporary copy of the edited report or
register and runs check_r19.py on it (full, and with --diagnostics-only). Base must PASS; every control must be
REJECTED by the full check. Usage: python3 -I run_r19_controls.py [ROOT]
"""
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
import edits_r19 as E  # noqa: E402

CHECK = os.path.join(HERE, "check_r19.py")
NEEDED = [E.REPORT, E.REGISTER, "data/lab/d2_report/r19_b4s_s4/pinned_line_sha256.json",
          "sim/lab/d1_register/r10_status_baseline.json",
          "research/track-b/B4k-krein-index/B4S_CONSISTENCY_AUDIT.md",
          "research/track-b/B4s-linear-spectral/REPORT.md",
          "research/track-b/B4k-krein-index/REPORT_STEP3C.md"]


def edit(n):
    return [e for e in E.EDITS if e[0] == n]


def revert(name):
    def f(rep, reg):
        for _fid, _n, old, new, _q, _s in edit(name):
            rep = rep.replace(new, old, 1)
        return rep, reg
    return f


def sub(which, old, new):
    def f(rep, reg):
        if which == "rep":
            assert rep.count(old) >= 1, old
            return rep.replace(old, new, 1), reg
        assert reg.count(old) >= 1, old
        return rep, reg.replace(old, new, 1)
    return f


L125 = "At all 32 $l=1,2$ verdict settings the smallest eigenvalue of the discrete $K_l$ is positive"
B4S05_ROW = "| B4S-05 | **Discrete Hessians.** At all 32"
CONTROLS = [
    ("C01 revert G-35", revert("G-35")),
    ("C02 revert G-36", revert("G-36")),
    ("C03 revert G-38", revert("G-38")),
    ("C04 revert G-41", revert("G-41")),
    ("C05 revert G-62", revert("G-62")),
    ("C06 revert G-07", revert("G-07")),
    ("C07 apply the deferred X3 text to §3.3 line 74 (unauthorized seventh unit; rev. 3, R19-R2-02)",
     sub("rep", E.X3_DEFERRED[2], E.X3_DEFERRED[3])),
    ("C08 delete qualifier 'uncertified ' (G-35)", sub("rep", "is uncertified solver output", "is solver output")),
    ("C09 delete 'is a hypothesis, not an observation, and ' (G-36)",
     sub("rep", "is a hypothesis, not an observation, and ", "")),
    ("C10 status change B4S-05", None),  # defined below (c10)
    ("C11 numeral 7.57e3 -> 7.58e3 (G-35 line)", sub("rep", "factors of 7.57e3", "factors of 7.58e3")),
    ("C12 edit unlisted line 125", sub("rep", L125, L125 + " indeed")),
    ("C13 wrong bold label on G-07 line", sub("rep", "- **[MODEL_ASSUMPTION]** All B6c values",
                                              "- **[DERIVATION]** All B6c values")),
    ("C14 delete report header line", sub("rep", E.HEADER_LINE + "\n", "")),
    ("C15 alter r13 note", sub("reg", "They change no claim cell and no status.", "They change no claim cell.")),
    ("C16 edit B4S-05 claim cell", sub("reg", B4S05_ROW, "| B4S-05 | **Discrete Hessians.** At all 31")),
    ("C17 unsourced numeral in G-38 line", None),  # defined below (c17)
    ("C18 one-character edit on §3.3 line 74 (rev. 3, R19-R2-02)",
     sub("rep", "rests on the non-symmetric eigensolver.", "rests on the non-symmetric eigensolver;")),
]


def c10(rep, reg):
    lines = reg.split("\n")
    k = [i for i, ln in enumerate(lines) if ln.startswith("| B4S-05 |") and "| UNREVIEWED |" in ln]
    assert len(k) == 1
    lines[k[0]] = lines[k[0]].replace("| UNREVIEWED |", "| REVIEWED-SAME-PROVIDER |", 1)
    return rep, "\n".join(lines)


def c17(rep, reg):
    old = "(r3 audit caveat). D6 does not apply to $l=0$. Within B4s"
    assert rep.count(old) == 1
    return rep.replace(old, "(r3 audit caveat; magnitude 9.99e-13). D6 does not apply to $l=0$. Within B4s"), reg


CONTROLS = [(n, c10 if n.startswith("C10") else c17 if n.startswith("C17") else f) for n, f in CONTROLS]


# Revision 1: disclosed post-review regression controls (PREREG_R19_REV1.md C); C01-C18 above are unchanged.
def crlf_line(which, n):
    def f(rep, reg):
        t = rep if which == "rep" else reg
        lines = t.split("\n")
        assert not lines[n - 1].endswith("\r")
        lines[n - 1] += "\r"
        t = "\n".join(lines)
        return (t, reg) if which == "rep" else (rep, t)
    return f


CONTROLS += [
    ("C19 CRLF terminator on unlisted report line 5 (R19-02)", crlf_line("rep", 5)),
    ("C20 CRLF terminator on unlisted register line 5 (R19-02)", crlf_line("reg", 5)),
    ("C21 reinstate the revision-0 G-35 parenthetical (R19-01)", sub("rep", E.R1_G35, E.R0_G35)),
]


def run(root, diag=False, check=CHECK, full=False):
    cmd = [sys.executable, "-I", "-B", check, root] + (["--diagnostics-only"] if diag else [])
    p = subprocess.run(cmd, capture_output=True, text=True)
    last = [ln for ln in p.stdout.splitlines() if ln.startswith("RESULT")]
    first_fail = [ln for ln in p.stdout.splitlines() if ln.startswith("FAIL")][:1]
    if full:
        return p.returncode, p.stdout
    return p.returncode, (last[0] if last else "no RESULT"), (first_fail[0][:110] if first_fail else "")


def c22(tmp, rep0, reg0):
    """Revision 3 (R19-R2-02): a copy of the checker runs against an edit table that re-declares the deferred X3 edit
    (and widens ALLOWED_LINES), on a draft carrying the X3 text. Exact reconstruction then succeeds, so only the fixed
    TASK_UNITS set and the pinned-X3-line diagnostic can reject it. Returns (rc, reconstruction line, first FAIL)."""
    d = os.path.join(tmp, "ctl22")
    os.makedirs(d, exist_ok=True)
    shutil.copyfile(CHECK, os.path.join(d, "check_r19.py"))
    src = open(os.path.join(HERE, "edits_r19.py"), encoding="utf-8").read()
    with open(os.path.join(d, "edits_r19.py"), "w", encoding="utf-8") as f:
        f.write(src + "\nEDITS.append(X3_DEFERRED)\nALLOWED_LINES = ALLOWED_LINES + (X3_PINNED_LINE,)\n")
    assert rep0.count(E.X3_DEFERRED[2]) == 1
    rep = rep0.replace(E.X3_DEFERRED[2], E.X3_DEFERRED[3])
    open(os.path.join(tmp, E.REPORT), "w", encoding="utf-8", newline="").write(rep)
    open(os.path.join(tmp, E.REGISTER), "w", encoding="utf-8", newline="").write(reg0)
    rc, out = run(tmp, check=os.path.join(d, "check_r19.py"), full=True)
    rec = [ln for ln in out.splitlines() if ln.startswith("exact reconstruction")]
    fl = [ln for ln in out.splitlines() if ln.startswith("FAIL")]
    shutil.rmtree(d)
    return rc, (rec[0] if rec else "no reconstruction line"), [ln[:120] for ln in fl]


def main(root="."):
    ok = True
    with tempfile.TemporaryDirectory() as tmp:
        for rel in NEEDED:
            os.makedirs(os.path.dirname(os.path.join(tmp, rel)), exist_ok=True)
            shutil.copyfile(os.path.join(root, rel), os.path.join(tmp, rel))
        rep0 = open(os.path.join(tmp, E.REPORT), encoding="utf-8", newline="").read()  # no newline translation
        reg0 = open(os.path.join(tmp, E.REGISTER), encoding="utf-8", newline="").read()
        rc, res, _ = run(tmp)
        print(f"BASE (unmutated): {res}")
        ok &= rc == 0
        rejected = 0
        diag_rej = []
        for name, f in CONTROLS:
            rep, reg = f(rep0, reg0)
            assert (rep, reg) != (rep0, reg0), f"{name}: mutation did not change anything"
            open(os.path.join(tmp, E.REPORT), "w", encoding="utf-8", newline="").write(rep)
            open(os.path.join(tmp, E.REGISTER), "w", encoding="utf-8", newline="").write(reg)
            rc, res, why = run(tmp)
            rcd, resd, _ = run(tmp, diag=True)
            verdict = "REJECTED" if rc != 0 else "ACCEPTED"
            rejected += rc != 0
            if rcd != 0:
                diag_rej.append(name.split()[0])
            print(f"{name}: {verdict} [{res}] [diagnostics-only: {'rejected' if rcd else 'accepted'}] {why}")
            ok &= rc != 0
        rc, rec, fl = c22(tmp, rep0, reg0)
        print(f"C22 edit table re-declares X3-74 + X3 text in draft (rev. 3, R19-R2-02): "
              f"{'REJECTED' if rc != 0 else 'ACCEPTED'} [{rec}; {len(fl)} FAIL lines]")
        for ln in fl:
            print("    " + ln)
        rejected += rc != 0
        ok &= rc != 0 and rec.endswith("ok")  # discriminating only if reconstruction itself succeeded
        open(os.path.join(tmp, E.REPORT), "w", encoding="utf-8", newline="").write(rep0)
        open(os.path.join(tmp, E.REGISTER), "w", encoding="utf-8", newline="").write(reg0)
        rc, res, _ = run(tmp)
        print(f"BASE (restored): {res}")
        ok &= rc == 0
    print(f"controls rejected: {rejected} of {len(CONTROLS) + 1}; diagnostics alone reject {len(diag_rej)}: "
          f"{' '.join(diag_rej)}")
    print("CONTROLS", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
