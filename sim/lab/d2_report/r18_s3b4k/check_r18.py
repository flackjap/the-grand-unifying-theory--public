"""D2 r18 + D1 r12 check (revision 1).

Exact check: reversing the declared edits must give, line by line, the pinned pre-edit report and register
(pinned_line_sha256.json), and re-applying them must reproduce the current files byte for byte. So any change
beyond the declared edits fails, wherever it is. Independent diagnostics: applied text present, reverted text absent,
bracket containment against data/lab/b4k/step3/bracket.csv, corrected BJK locator in the r12/B4K-22 note, r12
pointers in the Reviews / PRs cells, declared edits inside the allowed sections, and a census of the claim-table rows:
each of the 297 baseline IDs exactly once, no extra or duplicate claim row, every status equal to the r10 baseline.
Usage: python3 -I check_r18.py [ROOT] [--diagnostics-only]   (exit 0 = PASS; --diagnostics-only skips the exact
reconstruction and is used only by run_r18_controls.py to show which controls the diagnostics alone also reject)
"""
import csv
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
import edits_r18 as E  # noqa: E402

ID_RE = re.compile(r"^(B1|B2|B4K|B4S|B6|B6C|B6D|C1A|C1N|E2S|J1R)-\d+$")


def hashes(text):
    return [hashlib.sha256(ln.encode()).hexdigest() for ln in text.split("\n")]


def main(root, exact=True):
    fails = []
    rep = open(os.path.join(root, E.REPORT), encoding="utf-8").read()
    reg = open(os.path.join(root, E.REGISTER), encoding="utf-8").read()
    pins = json.load(open(os.path.join(root, "data/lab/d2_report/r18_s3b4k/pinned_line_sha256.json")))

    # 1. exact reconstruction (report, register)
    for label, text, rev, fwd, pin in [] if not exact else (("report", rep, E.reverse_report, E.apply_report, pins["report"]),
                                       ("register", reg, E.reverse_register, E.apply_register, pins["register"])):
        try:
            pre = rev(text)
        except AssertionError as e:
            fails.append(f"{label}: declared edits cannot be reversed: {e}")
            continue
        h = hashes(pre)
        if h != pin:
            bad = [i + 1 for i in range(min(len(h), len(pin))) if h[i] != pin[i]][:5]
            fails.append(f"{label}: reversed text differs from the pinned lines (first differing pinned lines {bad}, "
                         f"{len(h)} vs {len(pin)} lines): an undeclared change")
            continue
        try:
            again = fwd(pre)
        except AssertionError as e:
            fails.append(f"{label}: re-application failed: {e}")
            continue
        if again != text:
            fails.append(f"{label}: re-applying the declared edits does not reproduce the file byte for byte")
    print("exact reconstruction:", "skipped" if not exact else "ok" if not any(f.startswith(("report:", "register:")) for f in fails) else "FAIL")

    # 2. declared report edits lie inside the allowed pinned sections
    for fid, n, _old, _new in E.EDITS:
        if not any(a <= n <= b for a, b in E.ALLOWED):
            fails.append(f"{fid}: declared edit on pinned line {n} outside the allowed sections {E.ALLOWED}")

    # 3. applied fragments present, reverted fragments absent, header line present
    for fid, _n, _old, new in E.EDITS:
        if new not in rep:
            fails.append(f"{fid}: applied text missing: {new[:60]!r}")
    for fid, _n, old, _new in E.EDITS:
        if old in E.SUBSTRING_OLD:
            continue
        if old in rep:
            fails.append(f"{fid}: reverted text present: {old[:60]!r}")
    if E.HEADER_LINE not in rep.split("\n"):
        fails.append("header record line missing")
    der = [ln for ln in rep.split("\n") if ln.startswith("- **[DERIVATION]** D2 r7 update, corrected in D1 r10")]
    if len(der) != 1 or E.T10 not in der[0]:
        fails.append("§7.4 DERIVATION bullet (count discrepancy) missing or without the B4K-10 tag")

    # 4. bracket containment (B4K-08) in the report and in the r12 note
    rows = list(csv.DictReader(open(os.path.join(root, "data/lab/b4k/step3/bracket.csv"))))
    certified = [(float(r["lam_lo"]) * 1e8, float(r["lam_hi"]) * 1e8) for r in rows]
    line = [ln for ln in rep.split("\n") if "at the four N = 399 settings, exact sign changes" in ln]
    m = re.findall(r"Replacement, rounded outward[^\"]*\"\[([\d.]+),([\d.]+)\], \[([\d.]+),([\d.]+)\]\"", reg)
    checks = []
    if len(line) != 1:
        fails.append("report B4K-08 line not unique")
    else:
        checks.append(("report", [(float(a), float(b)) for a, b in re.findall(r"\[(\d\.\d+),(\d\.\d+)\]", line[0])],
                       certified))
    if len(m) != 1:
        fails.append(f"r12/B4K-08 replacement brackets found {len(m)} times")
    else:
        g = [float(x) for x in m[0]]
        checks.append(("register r12 note", [(g[0], g[1]), (g[2], g[3])], certified[1:3]))
    for label, ivs, want in checks:
        if len(ivs) != len(want):
            fails.append(f"{label}: expected {len(want)} brackets, found {len(ivs)}")
        for (plo, phi), (clo, chi) in zip(ivs, want):
            if not (plo <= clo and phi >= chi):
                fails.append(f"{label}: printed [{plo},{phi}] does not contain certified [{clo:.6f},{chi:.6f}]")

    # 5. register notes: r12 items once each, corrected BJK locator, Reviews / PRs pointers
    for item in ("| r12/B4K-08 |", "| r12/B4K-22 |", "| r12/drafts |", "## D1 r12 revision note"):
        if reg.count(item) != 1:
            fails.append(f"register r12 item {item!r} found {reg.count(item)} times")
    n22 = [ln for ln in reg.split("\n") if ln.startswith("| r12/B4K-22 |")]
    if len(n22) != 1 or 'Replacement: "BJK (3.9) counts the reduced problem (3.7)' not in n22[0] \
            or re.search(r'Replacement: "BJK \(3\.8\) counts', n22[0]):
        fails.append("r12/B4K-22 note does not carry the corrected locator 'Replacement: \"BJK (3.9) counts ...'")
    if "because checks R23 and R32 bind them" in reg:
        fails.append("the withdrawn r0 statement that R23/R32 bind the r7 note is present")
    for entry, _old, new in E.POINTERS:
        k = [ln for ln in reg.split("\n") if ln.startswith(f"| {entry} |") and ln.endswith(new)]
        if len(k) != 1:
            fails.append(f"{entry}: claim row with the r12 Reviews / PRs pointer found {len(k)} times")

    # 6. claim-row census and statuses (r10 baseline)
    base = json.load(open(os.path.join(root, "sim/lab/d1_register/r10_status_baseline.json")))["status"]
    statuses = set(base.values())
    seen = {}
    for ln in reg.split("\n"):
        c = [x.strip() for x in ln.split("|")]
        if len(c) >= 9 and ID_RE.match(c[1]) and c[-3] in statuses:
            seen.setdefault(c[1], []).append(c[-3])
    for k, v in seen.items():
        if len(v) != 1:
            fails.append(f"claim row {k} occurs {len(v)} times")
        if k not in base:
            fails.append(f"claim row {k} is not in the r10 baseline")
    same = sum(1 for k, v in base.items() if seen.get(k) == [v])
    for k, v in base.items():
        if k not in seen:
            fails.append(f"claim row {k} of the baseline is missing")
        elif seen[k][0] != v:
            fails.append(f"status {k}: {seen[k][0]!r} != baseline {v!r}")
    print(f"claim rows: {sum(len(v) for v in seen.values())} rows, {len(seen)} distinct IDs")
    print(f"statuses equal to baseline: {same} of {len(base)}")
    for f in fails:
        print("FAIL", f)
    print("RESULT", "PASS" if not fails else f"FAIL ({len(fails)})")
    return 0 if not fails else 1


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--diagnostics-only"]
    sys.exit(main(args[0] if args else ".", exact="--diagnostics-only" not in sys.argv[1:]))
