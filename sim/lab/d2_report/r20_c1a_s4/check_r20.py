"""D2 r20 + D1 r14 check (PREREG_R20.md §7).

1 byte-level read, no CR byte; 2 exact reconstruction of both pinned drafts (per-line and whole-file SHA-256) and
byte-exact re-application; 3 declared edits only on the 20 task units (fixed here, independent of the edit table);
4 applied text present, old text absent from each corrected line, header and r14 note exactly once;
5 required qualifiers and sourced numerals per corrected line; 6 claim-row statuses equal the r10 baseline.
rev2 (review R2): an inline-code span is exempt from the numeral rule only if it is a source locator that resolves
(existing file, line range inside the file); every other inline-code span, e.g. `1.000000`, is numeral-checked.
Usage: python3 -I -B check_r20.py [ROOT]   (exit 0 = PASS)
"""
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
import edits_r20 as E  # noqa: E402

TASK_UNITS = frozenset({488, 489, 490, 497, 502, 508, 509, 529, 538, 543, 545, 557, 564, 565, 567, 576, 578,
                        709, 710, 727})  # .lab/TASK.json, pinned report lines
ID_RE = re.compile(r"^(B1|B2|B4K|B4S|B6|B6C|B6D|C1A|C1N|E2S|J1R)-\d+$")
TAG_RE = re.compile(r"\[(?:reg|unreg): [^\]]*\]")
REGID_RE = re.compile(r"\b(?:B1|B2|B4K|B4S|B6|B6C|B6D|C1A|C1N|E2S|J1R|U|U4C|U7|OD|F-R2)-[A-Z]?\d+\b")
SEC_RE = re.compile(r"§+\d+(?:\.\d+)*(?:–\d+(?:\.\d+)*)?")
CODE_RE = re.compile(r"`([^`]*)`")
# a source locator: `path/or/basename.ext[:a[–b]]` or a bare `:a[–b]` continuing the previous locator's file
LOCATOR_RE = re.compile(r"^(?P<path>[A-Za-z0-9_./-]*[A-Za-z][A-Za-z0-9_./-]*\.(?:md|json|csv|py|txt))?"
                        r"(?::(?P<a>\d+)(?:[–-](?P<b>\d+))?)?$")
DATE_RE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b|\bt\d{4}-[0-9a-f]{6}\b|\b[rP]\d+\b|\bD[12] r\d+\b|\bC2 r1\b")
NUM_RE = re.compile(r"(?<![A-Za-z_\\\d.])\d+(?:\.\d+)?(?:e[-−+]?\d+)?")


def strip_locators(text, root, declared, problems):
    """Blank inline-code spans that are resolvable source locators; keep every other span's content (backticks
    removed) so that its numerals are checked. A locator path is a repository path (containing '/') that exists, or
    the basename of exactly one declared source path or earlier full-path locator in the same text; a bare
    `:a[–b]` continues the previous locator's file. Every line number must lie inside the resolved file; a span
    that looks like a locator but does not resolve is reported and its numerals are checked."""
    last = None
    known = {}
    for p in declared:
        known.setdefault(os.path.basename(p), set()).add(p)

    def nlines(path):
        with open(os.path.join(root, path), "rb") as f:
            return f.read().count(b"\n") + 1

    def repl(m):
        nonlocal last
        body = m.group(1)
        lm = LOCATOR_RE.match(body)
        if not lm or not (lm.group("path") or lm.group("a")):
            return " " + body + " "  # not a locator: its numerals stay subject to the rule
        path = lm.group("path")
        if path:
            if "/" in path and os.path.isfile(os.path.join(root, path)):
                known.setdefault(os.path.basename(path), set()).add(path)
                res = path
            elif "/" not in path and len(known.get(path, ())) == 1:
                res = next(iter(known[path]))
            else:
                problems.append(f"unresolvable locator `{body}`")
                return " " + body + " "
        elif last is None:
            problems.append(f"bare line locator `{body}` without a preceding file locator")
            return " " + body + " "
        else:
            res = last
        last = res
        if lm.group("a"):
            n = nlines(res)
            a, b = int(lm.group("a")), int(lm.group("b") or lm.group("a"))
            if not 1 <= a <= b <= n:
                problems.append(f"locator `{body}` outside {res} (lines 1..{n})")
                return " " + body + " "
        return " "

    return CODE_RE.sub(repl, text)


def numerals(text, strip=True, root=".", declared=(), problems=None):
    t = TAG_RE.sub(" ", text)
    if strip:
        t = strip_locators(t, root, declared, problems if problems is not None else [])
        for rx in (REGID_RE, SEC_RE, DATE_RE):
            t = rx.sub(" ", t)
    return {float(m.replace("−", "-")) for m in NUM_RE.findall(t)}


def hashes(text):
    return [hashlib.sha256(ln.encode()).hexdigest() for ln in text.split("\n")]


def read_exact(path):
    with open(path, "rb") as f:
        raw = f.read()
    return raw, raw.decode("utf-8")


def main(root):
    fails = []
    rep_raw, rep = read_exact(os.path.join(root, E.REPORT))
    reg_raw, reg = read_exact(os.path.join(root, E.REGISTER))
    pins = json.load(open(os.path.join(root, "data/lab/d2_report/r20_c1a_s4/pinned_line_sha256.json")))

    # 1. CR bytes
    for label, raw in (("report", rep_raw), ("register", reg_raw)):
        if b"\r" in raw:
            fails.append(f"{label}: contains {raw.count(bytes([13]))} CR byte(s); the pinned draft has none")

    # 2. exact reconstruction
    pre = {}
    for label, raw, text, rev, fwd, pin, pin_sha in (
            ("report", rep_raw, rep, E.reverse_report, E.apply_report, pins["report"], pins["report_sha256"]),
            ("register", reg_raw, reg, E.reverse_register, E.apply_register, pins["register"],
             pins["register_sha256"])):
        try:
            p = rev(text)
        except AssertionError as e:
            fails.append(f"{label}: declared edits cannot be reversed: {e}")
            continue
        h = hashes(p)
        if h != pin:
            bad = [i + 1 for i in range(min(len(h), len(pin))) if h[i] != pin[i]][:5]
            fails.append(f"{label}: reversed text differs from the pinned lines {bad}: an undeclared change")
            continue
        if hashlib.sha256(p.encode("utf-8")).hexdigest() != pin_sha:
            fails.append(f"{label}: reversed bytes do not have the pinned SHA-256")
            continue
        if fwd(p).encode("utf-8") != raw:
            fails.append(f"{label}: re-applying the declared edits does not reproduce the file byte for byte")
            continue
        pre[label] = p
    print("exact reconstruction:", "ok" if len(pre) == 2 else "FAIL")

    # 3. units
    for fid, n, *_ in E.EDITS:
        if n not in TASK_UNITS:
            fails.append(f"{fid}: declared edit on pinned line {n} is outside the 20 task units")
    if set(e[1] for e in E.EDITS) != TASK_UNITS:
        fails.append("edit table does not cover exactly the 20 task units")

    # 4. applied present, old absent per corrected line, header, note
    lines = rep.split("\n")
    for fid, n, old, new, *_ in E.EDITS:
        cur = lines[n] if len(lines) > n else ""  # pinned line n sits one lower after the header insertion
        if new not in cur:
            fails.append(f"{fid}: applied text missing on pinned line {n}")
        elif old not in new and old in cur:
            fails.append(f"{fid}: reverted (old) text present on pinned line {n}")
    for old in E.FORBIDDEN:
        if old in rep:
            fails.append(f"forbidden text present: {old[:60]!r}")
    if lines.count(E.HEADER_LINE) != 1:
        fails.append("report header line missing or duplicated")
    if reg.count(E.R14_NOTE) != 1:
        fails.append("register r14 revision note missing, altered or duplicated")

    # 5. qualifiers and numerals
    pinned_rep = pre.get("report", rep).split("\n")
    pinned_reg = pre.get("register", reg).split("\n")
    cache = {}

    def src(path, a, b):
        if path == E.REGISTER:
            return pinned_reg[a - 1:b]
        if path == E.REPORT:  # report locators are pinned line numbers
            return pinned_rep[a - 1:b]
        if path not in cache:
            cache[path] = read_exact(os.path.join(root, path))[1].split("\n")
        return cache[path][a - 1:b]

    for fid, n, _old, new, quals, sources, _disp in E.EDITS:
        cur = lines[n] if len(lines) > n else ""
        for q in quals:
            if q not in cur:
                fails.append(f"{fid}: required qualifier missing: {q!r}")
        allowed = numerals(pinned_rep[n - 1], strip=False)
        for path, a, b in sources:
            for s in src(path, a, b):
                allowed |= numerals(s, strip=False)
        probs = []
        extra = sorted(numerals(new, root=root, declared=[x[0] for x in sources], problems=probs) - allowed)
        for pr in probs:
            fails.append(f"{fid}: {pr}")
        if extra:
            fails.append(f"{fid}: numerals not in the pinned line or declared primary sources: {extra}")

    # 6. statuses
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
    for k, v in base.items():
        if k not in seen:
            fails.append(f"claim row {k} of the baseline is missing")
        elif seen[k][0] != v:
            fails.append(f"status {k}: {seen[k][0]!r} != baseline {v!r}")
    same = sum(1 for k, v in base.items() if seen.get(k) == [v])
    print(f"claim rows: {sum(len(v) for v in seen.values())} rows, {len(seen)} distinct IDs")
    print(f"statuses equal to baseline: {same} of {len(base)}")
    for f in fails:
        print("FAIL", f)
    print("RESULT", "PASS" if not fails else f"FAIL ({len(fails)})")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
