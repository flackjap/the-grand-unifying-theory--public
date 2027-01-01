#!/usr/bin/env python3
"""Dated successor check (2027-01-01) of task t0101-e4bb21 under OD-020 rule (3). Supersedes, for the Section 1 and
Section 2 drafts only, the draft hash pins of line_diff.py (D1/D2), check_r33p.py Q10 and check_r31.py C4; those
checkers are left byte-identical and their results are recorded, not hidden.

    python3 -I sim/lab/s1s2_apply_od021-t0101-e4bb21/successor_check.py [--s1 P] [--s2 P] [--register P] [--log P]

Rules (PREREG section 5):
 S1 the committed pre-edit manifest records the planning-snapshot file SHA-256 of both drafts;
 S2 each draft has exactly one line more than its pre-edit snapshot;
 S3 every line not listed in line_sha_table.csv has its pre-edit SHA-256;
 S4 every listed edited line has its listed new SHA-256 (and equals spec.py);
 S5 the one appended line is the listed dated correction note;
 S6 every [reg: ID; KIND; STATUS] tag in either draft equals the Kind and Status of the live register row(s) of ID;
 S7 the whole file has the listed post-edit SHA-256 (catches any byte change, e.g. line endings).
Exit 0 = PASS.
"""
import argparse, csv, json, sys
from pathlib import Path

sys.dont_write_bytecode = True  # no __pycache__ in the patch
sys.path.insert(0, str(Path(__file__).resolve().parent))
import spec  # noqa: E402
from common import DATA, MANIFEST, REGTAG, fsha, h, register_status  # noqa: E402


def read_lines(p):
    raw = Path(p).read_bytes().decode("utf-8")
    L = raw.split("\n")
    return L[:-1] if L and L[-1] == "" else L


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--s1", default=spec.S1); ap.add_argument("--s2", default=spec.S2)
    ap.add_argument("--register", default=spec.REG); ap.add_argument("--log")
    a = ap.parse_args()
    paths = {spec.S1: a.s1, spec.S2: a.s2}
    man = json.loads(MANIFEST.read_text(encoding="utf-8"))
    edits, notes, post = {}, {}, {}
    for r in csv.DictReader(open(DATA / "line_sha_table.csv", encoding="utf-8")):
        if r["kind"] == "edit":
            edits[(r["draft"], int(r["line"]))] = (r["old_line_sha256"], r["new_line_sha256"])
        elif r["kind"] == "appended-note":
            notes[r["draft"]] = (int(r["line"]), r["new_line_sha256"])
        elif r["kind"] == "file":
            post[r["draft"][5:]] = r["new_line_sha256"]
    fails = []
    for k, (o, n) in spec.EDITS.items():
        if edits.get(k) != (o, h(n)):
            fails.append("S4 %s:%d table row disagrees with spec.py" % (k[0], k[1]))
    if set(edits) != set(spec.EDITS):
        fails.append("S4 table lists lines %s, spec.py %s" % (sorted(edits), sorted(spec.EDITS)))
    reg = register_status(a.register)
    out = ["SUCCESSOR_CHECK t0101-e4bb21 (2027-01-01)"]
    for d in (spec.S1, spec.S2):
        m = man[d]
        if m["file_sha256"] != spec.PRE_FILE_SHA[d]:
            fails.append("S1 %s manifest file SHA-256 is not the planning snapshot" % d)
        L = read_lines(paths[d])
        n0 = m["line_count"]
        if len(L) != n0 + 1:
            fails.append("S2 %s has %d lines, expected %d" % (d, len(L), n0 + 1))
        for i in range(min(n0, len(L))):
            ln = i + 1
            got = h(L[i])
            if (d, ln) in edits:
                if got != edits[(d, ln)][1]:
                    what = "reverted to its pre-edit text" if got == edits[(d, ln)][0] else "not the listed new text"
                    fails.append("S4 %s:%d listed line %s" % (d, ln, what))
            elif got != m["line_sha256"][i]:
                fails.append("S3 %s:%d unlisted line changed" % (d, ln))
        if len(L) > n0:
            nl, ns = notes[d]
            if nl != n0 + 1 or h(L[n0]) != ns or h(spec.NOTES[d]) != ns:
                fails.append("S5 %s:%d appended line is not the listed correction note" % (d, n0 + 1))
            for j in range(n0 + 1, len(L)):
                fails.append("S5 %s:%d extra appended line" % (d, j + 1))
        for ln, line in enumerate(L, 1):
            for t in REGTAG.finditer(line):
                rid, kind, st = t.groups()
                if reg.get(rid) != {(kind, st)}:
                    fails.append("S6 %s:%d tag %s %s;%s, register %s" % (d, ln, rid, kind, st, sorted(reg.get(rid, []))))
        if fsha(paths[d]) != post.get(d):
            fails.append("S7 %s file SHA-256 %s is not the listed post-edit %s" % (d, fsha(paths[d]), post.get(d)))
        out.append("%s: pre %s (%d lines) -> post listed %s; edited %s; note line %d" % (
            d, m["file_sha256"][:12], n0, (post.get(d) or "")[:12],
            ",".join(str(k[1]) for k in sorted(edits) if k[0] == d), notes[d][0]))
    out += ["FAIL [%s] %s" % (f[:2], f) for f in fails]
    out.append("SUCCESSOR_CHECK t0101-e4bb21 (2027-01-01): %s (edited lines %d, notes %d)" % (
        "PASS" if not fails else "FAIL (%d; rules %s)" % (len(fails), ",".join(sorted({f[:2] for f in fails}))),
        len(edits), len(notes)))
    text = "\n".join(out) + "\n"
    sys.stdout.write(text)
    if a.log:
        Path(a.log).write_text(text, encoding="utf-8")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
