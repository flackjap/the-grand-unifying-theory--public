"""D2 r19 + D1 r13 check (PREREG_R19.md §7).

1 exact reconstruction (reverse edits -> pinned per-line hashes and pinned whole-file SHA-256; re-apply -> current
  bytes; drafts are read as bytes without newline translation and must contain no CR byte; revision 1, R19-02);
2 declared edits only on allowed pinned lines, which must lie in the task's six audited units, and the deferred
  §3.3 X3 line unchanged (revision 3, R19-R2-02); 3 applied text present, old text absent, header and r13 note once;
4 required qualifiers on each corrected line; 5 lines citing only B6D-19 carry **[MODEL_ASSUMPTION]**;
6 every numeral of each corrected line occurs in its declared primary-source lines; 7 297-row census and statuses.
Usage: python3 -I check_r19.py [ROOT] [--diagnostics-only]   (exit 0 = PASS; --diagnostics-only skips check 1 and
is used only by run_r19_controls.py to show which controls the diagnostics alone reject)
"""
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
import edits_r19 as E  # noqa: E402

ID_RE = re.compile(r"^(B1|B2|B4K|B4S|B6|B6C|B6D|C1A|C1N|E2S|J1R)-\d+$")
TAG_RE = re.compile(r"\[(?:reg|unreg): [^\]]*\]")
REGID_RE = re.compile(r"\b(?:B1|B2|B4K|B4S|B6|B6C|B6D|C1A|C1N|E2S|J1R|U|U3K|U7|OD)-[A-Z]?\d+\b")
SEC_RE = re.compile(r"§\d+(?:\.\d+)*")
TASK_UNITS = frozenset({123, 124, 126, 129, 208, 387})  # .lab/TASK.json: §3.6 x4, §3.12 U-A5, §4.3 (pinned lines)
X3_LINE = 74  # §3.3 X3 row, pinned; deferred follow-up (revision 3)
NUM_RE = re.compile(r"(?<![A-Za-z_\\\d.])\d+(?:\.\d+)?(?:e[-−+]?\d+)?")


def hashes(text):
    return [hashlib.sha256(ln.encode()).hexdigest() for ln in text.split("\n")]


def numerals(text, strip_ids=True):
    t = TAG_RE.sub(" ", text)
    if strip_ids:
        t = REGID_RE.sub(" ", t)
        t = SEC_RE.sub(" ", t)
    return {float(m.replace("−", "-")) for m in NUM_RE.findall(t)}


def read_exact(path):
    """Read a file as UTF-8 without newline translation (revision 1, review finding R19-02)."""
    with open(path, "rb") as f:
        raw = f.read()
    return raw, raw.decode("utf-8")


def main(root, exact=True):
    fails = []
    rep_raw, rep = read_exact(os.path.join(root, E.REPORT))
    reg_raw, reg = read_exact(os.path.join(root, E.REGISTER))
    pins = json.load(open(os.path.join(root, "data/lab/d2_report/r19_b4s_s4/pinned_line_sha256.json")))

    # 1c (diagnostic). the pinned drafts are pure LF; a CR byte anywhere is an undeclared change
    for label, raw in (("report", rep_raw), ("register", reg_raw)):
        if b"\r" in raw:
            fails.append(f"{label}: contains {raw.count(bytes([13]))} CR byte(s); the pinned draft has none")

    # 1. exact reconstruction (1a: reversed text has the pinned whole-file SHA-256 and per-line hashes;
    #    1b: re-applying the declared edits reproduces the current file bytes exactly)
    if exact:
        for label, raw, text, rev, fwd, pin, pin_sha in (
                ("report", rep_raw, rep, E.reverse_report, E.apply_report, pins["report"], pins["report_sha256"]),
                ("register", reg_raw, reg, E.reverse_register, E.apply_register, pins["register"],
                 pins["register_sha256"])):
            try:
                pre = rev(text)
            except AssertionError as e:
                fails.append(f"{label}: declared edits cannot be reversed: {e}")
                continue
            h = hashes(pre)
            if h != pin:
                bad = [i + 1 for i in range(min(len(h), len(pin))) if h[i] != pin[i]][:5]
                fails.append(f"{label}: reversed text differs from the pinned lines (first differing pinned lines "
                             f"{bad}, {len(h)} vs {len(pin)} lines): an undeclared change")
                continue
            if hashlib.sha256(pre.encode("utf-8")).hexdigest() != pin_sha:
                fails.append(f"{label}: reversed bytes do not have the pinned SHA-256 {pin_sha[:8]}...")
                continue
            if fwd(pre).encode("utf-8") != raw:
                fails.append(f"{label}: re-applying the declared edits does not reproduce the file byte for byte")
    print("exact reconstruction:", "skipped" if not exact else
          "ok" if not any(f.startswith(("report:", "register:")) for f in fails) else "FAIL")

    # 2. allowed lines (2a: the edit table's own list; 2b, revision 3, review R19-R2-02: the task's fixed six audited
    #    units, defined here independently of edits_r19 so that widening the edit table is itself rejected;
    #    2c: the deferred §3.3 X3 line must keep its pinned bytes, checked even with --diagnostics-only)
    for fid, n, *_ in E.EDITS:
        if n not in E.ALLOWED_LINES:
            fails.append(f"{fid}: declared edit on pinned line {n} not in {E.ALLOWED_LINES}")
        if n not in TASK_UNITS:
            fails.append(f"{fid}: declared edit on pinned line {n} is outside the task's six audited units "
                         f"{sorted(TASK_UNITS)}")
    cur_x3 = rep.split("\n")[X3_LINE]  # pinned line 74 sits one line lower after the header insertion
    if hashlib.sha256(cur_x3.encode()).hexdigest() != pins["report"][X3_LINE - 1]:
        fails.append(f"§3.3 X3 row (pinned line {X3_LINE}) differs from its pinned bytes: unauthorized seventh unit")

    # 3. applied present, old absent, header and r13 note
    for fid, _n, _old, new, _q, _s in E.EDITS:
        if new not in rep:
            fails.append(f"{fid}: applied text missing: {new[:60]!r}")
    for old in E.FORBIDDEN:
        if old in rep:
            fails.append(f"reverted text present: {old[:60]!r}")
    if rep.split("\n").count(E.HEADER_LINE) != 1:
        fails.append("report header line missing or duplicated")
    if reg.count(E.R13_NOTE) != 1:
        fails.append("register r13 revision note missing, altered or duplicated")

    # 4 + 6. qualifiers and numerals, per corrected line
    lines = rep.split("\n")
    src_cache = {}

    def src_lines(path, a, b):
        if path not in src_cache:
            if path == E.REGISTER:  # register locators are pinned (pre-edit) line numbers
                try:
                    src_cache[path] = E.reverse_register(reg).split("\n")
                except AssertionError:
                    src_cache[path] = reg.split("\n")
            else:
                src_cache[path] = read_exact(os.path.join(root, path))[1].split("\n")
        return src_cache[path][a - 1:b]

    for fid, _n, _old, new, quals, sources in E.EDITS:
        hit = [ln for ln in lines if new in ln]
        if len(hit) != 1:
            fails.append(f"{fid}: corrected line found {len(hit)} times")
            continue
        for q in quals:
            if q not in hit[0]:
                fails.append(f"{fid}: required qualifier missing: {q!r}")
        allowed = set()
        for path, a, b in sources:
            for s in src_lines(path, a, b):
                allowed |= numerals(s, strip_ids=False)
        extra = sorted(numerals(hit[0]) - allowed)
        if extra:
            fails.append(f"{fid}: numerals not in the declared primary sources: {extra}")

    # 5. bold labels of lines citing only B6D-19
    n19 = 0
    for i, ln in enumerate(lines, 1):
        tags = re.findall(r"\[reg: ([A-Z0-9]+-\d+);", ln)
        if tags and set(tags) == {"B6D-19"}:
            n19 += 1
            if "**[MODEL_ASSUMPTION]**" not in ln.split("[reg:")[0]:
                fails.append(f"line {i}: cites only B6D-19 (MODEL_ASSUMPTION) but carries another bold label")
    print(f"lines citing only B6D-19: {n19}")

    # 7. claim-row census and statuses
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
