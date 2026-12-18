"""Negative controls for check_r18.py: each mutates a scratch copy and must be REJECTED (exit 1).
Usage: python3 -I run_r18_controls.py SCRATCH_DIR   (exit 0 iff all controls are rejected and the unmutated copy passes)
"""
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
import edits_r18 as E  # noqa: E402

FILES = [E.REPORT, E.REGISTER, "data/lab/b4k/step3/bracket.csv", "sim/lab/d1_register/r10_status_baseline.json",
         "data/lab/d2_report/r18_s3b4k/pinned_line_sha256.json"]


def sub(path, old, new, count=1):
    def f(root):
        p = os.path.join(root, path)
        t = open(p, encoding="utf-8").read()
        assert t.count(old) >= 1, (path, old)
        open(p, "w", encoding="utf-8").write(t.replace(old, new, count))
    return f


def drop_line(path, needle):
    def f(root):
        p = os.path.join(root, path)
        ls = open(p, encoding="utf-8").read().split("\n")
        k = [i for i, l in enumerate(ls) if needle in l]
        assert len(k) == 1, needle
        del ls[k[0]]
        open(p, "w", encoding="utf-8").write("\n".join(ls))
    return f


def dup_row(path, entry, old_status, new_status, new_id=None):
    """Insert a copy of ENTRY's claim row right after it (status changed and/or ID renamed)."""
    def f(root):
        p = os.path.join(root, path)
        ls = open(p, encoding="utf-8").read().split("\n")
        k = [i for i, l in enumerate(ls) if l.startswith(f"| {entry} |") and len(l.split("|")) >= 9]
        assert len(k) == 1, entry
        row = ls[k[0]]
        if old_status:
            assert row.count(f"| {old_status} |") == 1, (entry, old_status)
            row = row.replace(f"| {old_status} |", f"| {new_status} |")
        if new_id:
            row = row.replace(f"| {entry} |", f"| {new_id} |", 1)
        ls.insert(k[0] + 1, row)
        open(p, "w", encoding="utf-8").write("\n".join(ls))
    return f


CONTROLS = [
    ("C1 revert B4K-08 upper end 5.631->5.630 (report)", sub(E.REPORT, "[5.518,5.631]", "[5.518,5.630]")),
    ("C2 inward 3.739->3.738 in the r12 register note", sub(E.REGISTER, "[3.664,3.739]\"", "[3.664,3.738]\"")),
    ("C3 drop Theorem T premise prefix in 7.4", sub(E.REPORT, "Negative result, under the finite real pencil premises of Theorem T (§3.13): the generalized kernel", "Negative result: the generalized kernel")),
    ("C4 promote B4K-15 status UNREVIEWED->REVIEWED-SAME-PROVIDER", sub(E.REGISTER, "`research/track-b/B4k-krein-index/REPORT.md:112` | UNREVIEWED | PN-B4K-R3 · r3 map |", "`research/track-b/B4k-krein-index/REPORT.md:112` | REVIEWED-SAME-PROVIDER | PN-B4K-R3 · r3 map |")),
    ("C5 delete r12/B4K-22 note row", drop_line(E.REGISTER, "| r12/B4K-22 |")),
    ("C6 revert BJK locator (3.9)->(3.8)", sub(E.REPORT, "BJK (3.9) counts the reduced problem (3.7)", "BJK (3.8) counts the reduced problem (3.7)")),
    ("C7 reintroduce L694 attribution", sub(E.REPORT, "the rule (a) FAILs remain counted. [reg: B4K-08", "the rule (a) FAILs remain counted, and the three N=399 FAILs are attributed to the `dgeev` split type, not to the exact pair. [reg: B4K-08")),
    ("C8 drop P1 in 7.4", sub(E.REPORT, "the background premise P1 and the unverified function-space premise P2", "the unverified function-space premise P2")),
    ("C9 edit a line outside the allowed sections (section 7.5 heading)", sub(E.REPORT, "### 7.5 (d) C1a:", "### 7.5 (d) C1a (edited):")),
    ("C10 remove the header record line", drop_line(E.REPORT, "> **D2 r18 with D1 r12 corrections")),
    ("C11 edit a pinned register line (B4K-08 claim cell 5.630->5.631)", sub(E.REGISTER, "[5.518,5.630], [3.664,3.738] and [5.291,5.399]. The rule (a) FAILs remain counted. | NUMERICAL_OBSERVATION", "[5.518,5.631], [3.664,3.739] and [5.291,5.399]. The rule (a) FAILs remain counted. | NUMERICAL_OBSERVATION")),
    # revision 1 (R18-REV-02 adversarial controls A1-A3 of the review, and controls for R18-REV-01, -03, -04)
    ("C12 (review A2) duplicate promoted B4K-15 claim row inserted after the real row", dup_row(E.REGISTER, "B4K-15", "UNREVIEWED", "REVIEWED-CROSS-PROVIDER")),
    ("C13 (review A3) r12/B4K-22 replacement locator reverted (3.9)->(3.8)", sub(E.REGISTER, 'Replacement: "BJK (3.9) counts', 'Replacement: "BJK (3.8) counts')),
    ("C14 (review A1) inward lower end 5.627->5.628 in the report", sub(E.REPORT, "[5.627,5.741]", "[5.628,5.741]")),
    ("C15 r12 pointer removed from the B4K-08 Reviews / PRs cell", sub(E.REGISTER, E.POINTERS[0][2], E.POINTERS[0][1])),
    ("C16 r12 pointer altered in the B4K-22 Reviews / PRs cell", sub(E.REGISTER, "(3.9) not (3.8), see r12/B4K-22", "(3.8) not (3.9), see r12/B4K-22")),
    ("C17 unbound r7 B4K-22 note text edited (pinned line)", sub(E.REGISTER, "Second V1 finding: BJK (3.8) counts", "Second V1 finding: BJK (3.9) counts")),
    ("C18 B4K-10 tag dropped from the 7.4 DERIVATION bullet", sub(E.REPORT, "B4K-32 only. [reg: B4K-10; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [reg: B4K-29;", "B4K-32 only. [reg: B4K-29;")),
    ("C19 Section 4 begin marker (pinned L333) edited", sub(E.REPORT, "<!-- D2-SECTION-4-FORCE-BEGIN -->", "<!-- D2-SECTION-4-FORCE-BEGIN (edited) -->")),
    ("C20 withdrawn R23/R32 sentence reintroduced in the r12 note", sub(E.REGISTER, "It is left unedited only by the convention", "Because checks R23 and R32 bind them, it is left unedited by the convention")),
    ("C21 undeclared extra claim row B4K-99 inserted", dup_row(E.REGISTER, "B4K-15", None, None, new_id="B4K-99")),
]


def copy(root, dst):
    if os.path.exists(dst):
        shutil.rmtree(dst)
    for f in FILES + [os.path.relpath(os.path.join(HERE, n), root) for n in ("check_r18.py", "edits_r18.py")]:
        os.makedirs(os.path.dirname(os.path.join(dst, f)), exist_ok=True)
        shutil.copy(os.path.join(root, f), os.path.join(dst, f))


def run(dst, *extra):
    chk = os.path.join(dst, os.path.relpath(os.path.join(HERE, "check_r18.py"), ROOT))
    return subprocess.run([sys.executable, "-I", chk, dst, *extra], capture_output=True, text=True)


if __name__ == "__main__":
    ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
    scratch = sys.argv[1]
    ok = True
    d = os.path.join(scratch, "ctl_base")
    copy(ROOT, d)
    r = run(d)
    print(f"BASE unmutated copy: exit {r.returncode} ({'PASS' if r.returncode == 0 else 'FAIL'})")
    ok &= r.returncode == 0
    for name, mut in CONTROLS:
        d = os.path.join(scratch, "ctl_" + name.split()[0])
        copy(ROOT, d)
        mut(d)
        r = run(d)
        first = [l for l in r.stdout.split("\n") if l.startswith("FAIL")][:1]
        rd = run(d, "--diagnostics-only")
        print(f"{name}: exit {r.returncode} -> {'REJECTED' if r.returncode == 1 else 'ACCEPTED'} "
              f"[diagnostics alone: {'reject' if rd.returncode == 1 else 'accept'}] {first[0][:100] if first else ''}")
        ok &= r.returncode == 1
    print("CONTROLS", "ALL REJECTED" if ok else "SOME ACCEPTED OR BASE FAILED", f"({len(CONTROLS)} controls)")
    sys.exit(0 if ok else 1)
