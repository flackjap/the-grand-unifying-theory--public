#!/usr/bin/env python3
"""Blocker probe for the pre-review defects ledger (task t1227-9a6c4f; PREREG_AMENDMENT_2, review findings F1/F2).

For every string-checkable, non-ABSENT ledger row whose target is a draft, apply a probe edit to the target file in a
SCRATCH COPY of the tree (--tree), run each candidate frozen check before and after the edit, restore the file and
verify its SHA-256. Writes checker_probe.csv. It never touches the real drafts. The --tree argument must not be the
repository root (enforced: the tree must lie under a directory named 'scratch').

Probe edit, per row:
  * recorded new string (PROPOSED_CORRECTIONS.md / edits.py)  -> replace the old string by the new string on the line;
  * role missing_new (the string is absent and should be added) -> insert it as a new line before the recorded line;
  * S9-OPEN8                                                    -> open=8 -> open=<live OPEN count in owner-decisions.json>;
  * otherwise                                                   -> marker edit: old string -> old string + ' (probe)'.
Checks are the frozen checks named by the corpus records as blockers, run as committed, with no arguments, plus a
re-implementation of check_r33p.py rule Q10 (that checker needs task-specific --pre/--root trees; Q10 itself is a
file-hash comparison against data/lab/d2_r33p_b6d7cell-t1226-c7633b/drafts_sha256_before_after.txt 'start' lines).
Outcome per (row, check): LIVE-BLOCK (passes at baseline, fails after edit), ADDS-FAILURE (already fails at baseline,
the edit adds new failure lines), NOT-TRIGGERED.

Usage: python3 -I sim/lab/prereview_defects-t1227-9a6c4f/probe_checkers.py --tree $LAB_SCRATCH/probe/tree \
           --ledger data/lab/prereview_defects-t1227-9a6c4f/ledger.csv --out data/lab/prereview_defects-t1227-9a6c4f
"""
import argparse, csv, hashlib, io, json, re, subprocess, sys
from pathlib import Path

CHECKS = [
    ("check_register", ["sim/lab/d1_register/check_register.py"]),
    ("line_diff_foundfix", ["sim/lab/d2_report/foundfix-t1224-90a972/line_diff.py"]),
    ("line_diff_s1s2fix", ["sim/lab/d2_report/s1s2fix-t1224-14e4f8/line_diff.py"]),
    ("check_r31", ["sim/lab/d2_r31_b6dalg-t1226-cf809a/check_r31.py"]),
    ("check_section1", ["sim/lab/d2_report/section1-t1222-d40302/check_section1.py"]),
    ("check_section2", ["sim/lab/d2_report/section2-t1222-d60bf4/check_section2.py"]),
    ("check_section9", ["sim/lab/d2_report/section9-t1218-fb2b1d/check_section9.py"]),
    ("check_foundation_current", ["sim/lab/d2_report/foundfix-t1224-90a972/check_foundation_current.py"]),
    ("check_r32", ["sim/lab/d2_r32_b6ds5-t1226-dac83d/check_r32.py"]),
    ("check_applied_d1r25", ["sim/lab/d1_r25-t1227-9152cc/check_applied.py", "--root", "."]),
]
Q10_START = "data/lab/d2_r33p_b6d7cell-t1226-c7633b/drafts_sha256_before_after.txt"
DRAFT_DIRS = ("publication/2026-12/", "research/track-d/D2-section")
R30_STRINGS = ["[unreg: U-1]", "CLAIMS_REGISTER.md:106", "non-symmetric eigensolver"]
FAILISH = re.compile(r"FAIL|differ|changed|does not|mismatch|not match|PROBLEM", re.I)


def sha_b(b):
    return hashlib.sha256(b).hexdigest()


def run_check(tree, cmd):
    p = subprocess.run([sys.executable, "-I"] + cmd, cwd=tree, capture_output=True, text=True, timeout=300)
    lines = [L.rstrip() for L in (p.stdout + p.stderr).split("\n")]
    return p.returncode, set(L for L in lines if FAILISH.search(L))


def q10(tree, rel):
    start = {}
    for ln in (tree / Q10_START).read_text(encoding="utf-8").splitlines():
        if ln.startswith("start "):
            _, h, f = ln.split(None, 2)
            start[f] = h
    if rel not in start:
        return None
    return hashlib.sha256((tree / rel).read_text(encoding="utf-8").encode("utf-8")).hexdigest() == start[rel]


def live_open(tree):
    d = json.loads((tree / "docs/research/owner-decisions.json").read_text(encoding="utf-8"))
    items = d.values() if isinstance(d, dict) else d
    return sum(1 for x in items if isinstance(x, dict) and str(x.get("status", "")).upper() == "OPEN")


def probe_edit(row, text, nopen):
    s, new, role = row["check_string"], row["new_string"], row["role"]
    lines = text.split("\n")
    if role == "append_eof":
        return text + "\n", "append one newline at end of file (proxy for appending D1 r24's prepared note rows)"
    if role == "missing_new":
        ln = int(row["target_line_recorded"])
        return "\n".join(lines[:ln - 1] + [s] + lines[ln - 1:]), "insert missing string before recorded line"
    ln = int(row["found_line"]) if row["found_line"].isdigit() else int(row["target_line_recorded"])
    if s not in lines[ln - 1]:
        return None, "check string not on edit line %d" % ln
    if row["item_id"] == "S9-OPEN8":
        rep, how = s.replace("open=8", "open=%d" % nopen), "open=8 -> open=%d (live OPEN count)" % nopen
    elif new:
        rep, how = new, "recorded old -> recorded new"
    else:
        rep, how = s + " (probe)", "marker edit (no recorded new string)"
    lines[ln - 1] = lines[ln - 1].replace(s, rep, 1)
    return "\n".join(lines), how + " at line %d" % ln


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tree", required=True)
    ap.add_argument("--ledger", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    tree = Path(a.tree).resolve()
    if "scratch" not in tree.parts:
        sys.exit("refusing: --tree must be a scratch copy (a path containing a 'scratch' directory)")
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    rows = list(csv.DictReader(open(a.ledger, encoding="utf-8")))
    nopen = live_open(tree)
    # R30-PROPAGATION search (D2 r30 REPORT:71 OPEN_QUESTION): string-searchable stale statements r30 corrected in TR.
    drafts = sorted({r["target_file"] for r in rows if r["target_file"].startswith(DRAFT_DIRS)})
    sbuf = io.StringIO()
    sw = csv.writer(sbuf, lineterminator="\n")
    sw.writerow(["search_string", "draft", "count", "lines"])
    for s in R30_STRINGS:
        for d in drafts:
            L = (tree / d).read_text(encoding="utf-8").split("\n")
            hits = [i + 1 for i, x in enumerate(L) if s in x]
            sw.writerow([s, d, sum(x.count(s) for x in L), ";".join(map(str, hits))])
            if d != "publication/2026-12/TECHNICAL_REPORT.md":
                for h in hits:
                    rows.append({"item_id": "CAND-R30-%s-L%d" % (Path(d).stem, h), "target_file": d, "persistence": "CANDIDATE",
                                 "check_string": s, "new_string": "", "role": "old_present", "found_line": str(h),
                                 "target_line_recorded": str(h)})
    (out / "r30_propagation_search.csv").write_text(sbuf.getvalue(), encoding="utf-8")
    reg = "publication/2026-12/CLAIMS_REGISTER.md"
    rows.append({"item_id": "R24-L1424-APPEND-PROXY", "target_file": reg, "persistence": "PROXY", "check_string": "",
                 "new_string": "", "role": "append_eof", "found_line": "", "target_line_recorded": ""})
    base = {name: run_check(tree, cmd) for name, cmd in CHECKS}
    res = []
    for r in rows:
        if r["persistence"] in ("NOT-STRING-CHECKABLE", "ABSENT") or not r["target_file"].startswith(DRAFT_DIRS):
            continue
        rel = r["target_file"]
        fp = tree / rel
        orig = fp.read_bytes()
        new_text, how = probe_edit(r, orig.decode("utf-8"), nopen)
        rec = {"item_id": r["item_id"], "target_file": rel, "probe_edit": how}
        if new_text is None:
            for name, _ in CHECKS:
                rec[name] = "NOT-PROBED"
            rec["Q10_logic"] = "NOT-PROBED"
            res.append(rec)
            continue
        qb = q10(tree, rel)
        fp.write_bytes(new_text.encode("utf-8"))
        try:
            qa = q10(tree, rel)
            for name, cmd in CHECKS:
                be, bl = base[name]
                ae, al = run_check(tree, cmd)
                added = sorted(al - bl)
                if be == 0 and ae != 0:
                    v = "LIVE-BLOCK"
                elif be != 0 and added:
                    v = "ADDS-FAILURE"
                elif be == 0 and ae == 0:
                    v = "NOT-TRIGGERED"
                else:
                    v = "NOT-TRIGGERED(already-failing)"
                rec[name] = v + ("" if not added else " | " + added[0][:110])
        finally:
            fp.write_bytes(orig)
        assert sha_b(fp.read_bytes()) == sha_b(orig), "restore failed for " + rel
        rec["Q10_logic"] = ("no-start-hash" if qb is None else
                            "LIVE-BLOCK" if qb and not qa else "ALREADY-FAILING(stale pin)" if not qb else "NOT-TRIGGERED")
        res.append(rec)
    cols = ["item_id", "target_file", "probe_edit"] + [n for n, _ in CHECKS] + ["Q10_logic"]
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=cols, lineterminator="\n")
    w.writeheader()
    for rec in res:
        w.writerow(rec)
    (out / "checker_probe.csv").write_text(buf.getvalue(), encoding="utf-8")
    bl = ["baseline %s exit %d" % (n, base[n][0]) for n, _ in CHECKS]
    bl += ["baseline Q10_logic %s %s" % (f, {True: "OK", False: "DIFFERS", None: "no-start"}[q10(tree, f)])
           for f in sorted({r["target_file"] for r in rows if r["target_file"].startswith(DRAFT_DIRS)}
                           | {"publication/2026-12/REFERENCES.md"})]
    bl.append("live OPEN owner decisions: %d" % nopen)
    bl.append("rows probed: %d" % len(res))
    (out / "checker_probe_baseline.txt").write_text("\n".join(bl) + "\n", encoding="utf-8")
    print("\n".join(bl))
    return 0


if __name__ == "__main__":
    sys.exit(main())
