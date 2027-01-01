#!/usr/bin/env python3
"""Locator / clause verification for the adopted wording of task t0101-e4bb21 (PREREG section 4, rules E1-E5).

    python3 -I sim/lab/s1s2_apply_od021-t0101-e4bb21/verify_evidence.py [--log P]

Reads spec.py and the OLD lines (from --old-s1/--old-s2 snapshots, else from the committed edited_lines.json, whose
old-line SHA-256 must equal spec.py); it never reads the in-tree drafts, so it gives the same result before and after.
E1 every EVIDENCE clause occurs verbatim in its NEW line, and its source substring occurs verbatim in the live source
   line (TR / register) or in the committed pre-r30 line record;
E2 every quoted string of a NEW line (S1: the text inside the double brackets; S2: every "double-quoted" string) is
   itself an EVIDENCE clause whose source substring equals it (so every quotation is verbatim in its source);
E3 on every NEW line the bold labels and the [reg: ...], [unreg: ...] and [scope: ...] tags equal those of the OLD line;
E4 every all-caps token (status, verdict, ID) and every number in a NEW line occurs in the OLD line or in a cited
   source line of that NEW line (no new status, verdict, count or ID that its sources do not carry);
E5 the sources are the ones the task names: TR 78-80, 369, 375-377 (+762 for the section 7.10 premise the old S2:72
   already states), register 563, 705, 708, 710, 712, 713, and the pre-r30 record lines 375-377.
Exit 0 = PASS.
"""
import argparse, json, re, sys
from pathlib import Path

sys.dont_write_bytecode = True  # no __pycache__ in the patch
sys.path.insert(0, str(Path(__file__).resolve().parent))
import spec  # noqa: E402
from common import LABELS, TAGS, h, lines_of, source_line  # noqa: E402

ALLOWED = {spec.TR: {78, 79, 80, 369, 375, 376, 377, 762}, spec.REG: {563, 705, 708, 710, 712, 713},
           spec.PRE30: {375, 376, 377}}
TOK = re.compile(r"(?<![A-Za-z0-9_])(?:[A-Z][A-Z0-9]*(?:[-_][A-Z0-9]+)+|[A-Z]{4,}|\d+(?:\.\d+)?)(?![A-Za-z0-9_])")


def old_line(draft, n, snapshot):
    p = snapshot.get(draft)
    if p is None:  # committed record of the OLD lines, written by apply_edits.py from the hash-verified snapshot
        rec = Path("data/lab/s1s2_apply_od021-t0101-e4bb21/edited_lines.json")
        if not rec.exists():
            return None
        for r in json.loads(rec.read_text(encoding="utf-8")):
            if r["draft"] == draft and r["line"] == n:
                return r["old_text"]
        return None
    L = lines_of(p)
    return L[n - 1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--old-s1"); ap.add_argument("--old-s2"); ap.add_argument("--log")
    a = ap.parse_args()
    snap = {spec.S1: a.old_s1, spec.S2: a.old_s2}
    out, fails = ["verify_evidence.py (task t0101-e4bb21)"], []
    ev_by_line = {}
    for (d, n, clause, src, sl, q) in spec.EVIDENCE:
        ev_by_line.setdefault((d, n), []).append((clause, src, sl, q))
        new = spec.EDITS[(d, n)][1]
        if clause not in new:
            fails.append("E1 %s:%d clause not in NEW line: %.70s" % (d[-15:], n, clause))
        s = source_line(src, sl)
        if s is None or q not in s:
            fails.append("E1 %s:%d source substring not verbatim at %s:%d: %.70s" % (d[-15:], n, src, sl, q))
        if sl not in ALLOWED.get(src, set()):
            fails.append("E5 %s:%d cites %s:%d outside the task's source set" % (d[-15:], n, src, sl))
    for (d, n), (old_sha, new) in sorted(spec.EDITS.items()):
        evs = ev_by_line.get((d, n), [])
        quotes = re.findall(r"⟦([^⟦⟧]*)⟧", new) if d == spec.S1 else re.findall(r'"([^"]+)"', new)
        for qt in quotes:
            if not any(qt == c and qt in (source_line(src, sl) or "") for c, src, sl, _ in evs):
                fails.append("E2 %s:%d quotation has no verbatim evidence triple: %.70s" % (d[-15:], n, qt))
        old = old_line(d, n, snap)
        if old is not None:
            if h(old) != old_sha:
                fails.append("E3 %s:%d OLD snapshot line SHA-256 differs from spec" % (d[-15:], n))
            if LABELS.findall(old) != LABELS.findall(new) or TAGS.findall(old) != TAGS.findall(new):
                fails.append("E3 %s:%d labels or tags differ from the OLD line" % (d[-15:], n))
            pool = old + "\n" + "\n".join(source_line(src, sl) or "" for _, src, sl, _ in evs)
            body = TAGS.sub(" ", new)
            body = re.sub(r"`[A-Za-z0-9_./-]+\.md:\d+`", " ", body)  # locators are checked by E1/E2 and Q1/Q2
            body = re.sub(r"(?<![\w`$]):\d+\b", " ", body)
            missing = sorted({t for t in TOK.findall(body) if t not in pool})
            if missing:
                fails.append("E4 %s:%d tokens not in OLD line or cited sources: %s" % (d[-15:], n, missing))
        else:
            out.append("NOTE E3/E4 skipped for %s:%d (no OLD snapshot given)" % (d[-15:], n))
        out.append("%s:%d quotations=%d evidence=%d" % (d[-15:], n, len(quotes), len(evs)))
    out += ["FAIL " + f for f in fails]
    out.append("EVIDENCE: %s (%d triples, %d lines)" % ("PASS" if not fails else "FAIL (%d)" % len(fails),
                                                       len(spec.EVIDENCE), len(spec.EDITS)))
    text = "\n".join(out) + "\n"
    sys.stdout.write(text)
    if a.log:
        Path(a.log).write_text(text, encoding="utf-8")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
