#!/usr/bin/env python3
"""Quote and locator checker for the annex r2 outputs (task t1230-65a0a1).

Usage: python3 -I quote_check.py <repo_root> <out_dir>
Shares no code with build.py. It re-reads the raw files and checks:
  V1 every verdict / adjacent reading is one of the five pre-registered categories;
  V2 every quote [path, line, q] is a non-empty verbatim substring of that line of that file;
  V3 every location has >=1 quote of role 'cited', and every quote has a path and a line >= 1;
  V3b (Addendum 2 B3) every 'cited' quote's path is a cited target of the defective text itself, derived
     here from that text only: a repository path the text names (in backticks or a [PROVENANCE: ...] tag),
     a task label 'D<n> r<k>' -> docs/lab/D<n>_R<k>_REPORT.md (Addendum 1 A1), or an audit id
     t<4 digits>-<6 hex> -> a file under research/track-d/*-<id>/ (PREREG section 5); every 'sentence'
     quote's path is the location's draft;
  V4 every absence check [path, s, n] has exactly n case-insensitive occurrences of s;
  V4b (Addendum 2 B3) an ERROR-FOUND verdict has >=1 absence check, and each absence check of any
     location is on a cited target of that location (V3b sense);
  V5 defective_text occurs on the location's draft line, and its SHA-256 is correct;
  V6 (Addendum 2 B3) ANNEX_R2.md in <out_dir> contains, for every location, its defective text, its
     re-adjudication verdict line, and every quote line; and every unit's proposed wording;
  I1 every source locator (file#unit_id=U:column) resolves to an existing row and column;
  I2 text, recorded_verdict and proposed_wording equal the cells their locators name, byte for byte
     (a correction found in no record fails; a changed source verdict fails);
  I3 recorded_sha256, where given, equals the SHA-256 of the text;
  C1 every class in class_changes.csv is a class used by the 12-30 matrix;
  P1 persistence is one of PRESENT/MOVED/ABSENT/AMBIGUOUS.
Exit 0 only if all checks pass; otherwise exit 1 with one line per failure.
"""
import csv, hashlib, json, os, re, sys

root, out = sys.argv[1], sys.argv[2]
CATS = {"CONSISTENT", "NEEDS-REWORDING", "MISSING-PREMISE", "ERROR-FOUND", "NOT-DETERMINED"}
PERS = {"PRESENT", "MOVED", "ABSENT", "AMBIGUOUS"}
DRAFTS = {"TR": "publication/2026-12/TECHNICAL_REPORT.md", "ART": "publication/2026-12/POPULAR_SCIENCE_ARTICLE.md"}
fails = []
_cache = {}


def flines(p):
    if p not in _cache:
        fp = os.path.join(root, p)
        _cache[p] = open(fp, encoding="utf-8").read().split("\n") if os.path.isfile(fp) else None
    return _cache[p]


def cell(loc):
    """Resolve 'path#unit_id=U:col' -> cell text, or None."""
    if not loc or "#unit_id=" not in loc:
        return None
    path, rest = loc.split("#unit_id=", 1)
    if ":" not in rest:
        return None
    u, col = rest.split(":", 1)
    fp = os.path.join(root, path)
    if not os.path.isfile(fp):
        return None
    hits = [r for r in csv.DictReader(open(fp, encoding="utf-8")) if r.get("unit_id") == u]
    if len(hits) != 1 or col not in hits[0]:
        return None
    return hits[0][col]


def h(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def rcsv(n):
    return list(csv.DictReader(open(os.path.join(out, n), encoding="utf-8")))


def cited_targets(text):
    """V3b: (set of exact repo paths, set of audit ids) that the defective text itself cites."""
    paths = set()
    for m in re.findall(r"`([^`\s]+)`", text) + re.findall(r"\[PROVENANCE:\s*([^\]\s]+)\s*\]", text):
        if os.path.isfile(os.path.join(root, m)):
            paths.add(m)
    for n, k in re.findall(r"\bD(\d+) r(\d+)\b", text):
        p = "docs/lab/D%s_R%s_REPORT.md" % (n, k)
        if os.path.isfile(os.path.join(root, p)):
            paths.add(p)
    ids = set(re.findall(r"\b(t\d{4}-[0-9a-f]{6})\b", text))
    return paths, ids


def is_cited(path, targets):
    paths, ids = targets
    if path in paths:
        return True
    parts = path.split("/")
    return (len(parts) >= 4 and parts[0] == "research" and parts[1] == "track-d"
            and any(parts[2].endswith("-" + i) for i in ids))


annex_path = os.path.join(out, "ANNEX_R2.md")
annex = open(annex_path, encoding="utf-8").read() if os.path.isfile(annex_path) else None
if annex is None:
    fails.append("V6 ANNEX_R2.md missing from %s" % out)

def section(loc):
    if annex is None:
        return ""
    m = re.search(r"^### E\d+ — `%s` .*?(?=^### |^## )" % re.escape(loc), annex, re.S | re.M)
    return m.group(0) if m else ""


for r in rcsv("verdicts.csv"):
    loc = r["location"]
    if r["reradj_verdict"] not in CATS:
        fails.append("V1 %s verdict %r not pre-registered" % (loc, r["reradj_verdict"]))
    if r["adjacent_reading"] and r["adjacent_reading"] not in CATS:
        fails.append("V1 %s adjacent %r not pre-registered" % (loc, r["adjacent_reading"]))
    if r["persistence"] not in PERS:
        fails.append("P1 %s persistence %r" % (loc, r["persistence"]))
    try:
        qs = json.loads(r["quotes_json"])
        ab = json.loads(r["absence_json"])
    except Exception as e:
        fails.append("V2 %s unparsable quotes: %s" % (loc, e))
        continue
    if not any(len(q) == 4 and q[3] == "cited" for q in qs):
        fails.append("V3 %s has no cited-target quote" % loc)
    doc, ln = loc.split(":")
    tg = cited_targets(r["defective_text"])
    for q in qs:
        if len(q) == 4 and q[3] == "cited" and not is_cited(q[0], tg):
            fails.append("V3b %s quote role 'cited' but %s is not cited by the sentence" % (loc, q[0]))
        if len(q) == 4 and q[3] == "sentence" and q[0] != DRAFTS[doc]:
            fails.append("V3b %s 'sentence' quote not on the draft: %s" % (loc, q[0]))
        if len(q) == 4 and q[3] not in ("sentence", "cited", "context"):
            fails.append("V3b %s unknown quote role %r" % (loc, q[3]))
    if r["reradj_verdict"] == "ERROR-FOUND" and not ab:
        fails.append("V4b %s ERROR-FOUND without an absence check" % loc)
    for a in ab:
        if not is_cited(a[0], tg):
            fails.append("V4b %s absence check on uncited file %s" % (loc, a[0]))
    if annex is not None:
        # V6 is checked inside this location's own entry ("### E<n> — `<loc>`" up to the next "### "/"## "),
        # because identical verdict lines occur in several entries.
        sec = section(loc)
        if not sec:
            fails.append("V6 %s has no entry in ANNEX_R2.md" % loc)
        if r["defective_text"] not in sec:
            fails.append("V6 %s defective text not in ANNEX_R2.md" % loc)
        vline = "- **Re-adjudication (this task):** **%s**; borderline: %s; adjacent reading: %s." % (
            r["reradj_verdict"], r["borderline"], r["adjacent_reading"] or "-")
        if vline not in sec:
            fails.append("V6 %s verdict line not in ANNEX_R2.md" % loc)
        for q in qs:
            if len(q) == 4 and isinstance(q[1], int):
                if ("  - `%s:%d` (%s): \"%s\"" % (q[0], q[1], q[3], q[2])) not in sec:
                    fails.append("V6 %s quote line %s:%s not in ANNEX_R2.md" % (loc, q[0], q[1]))
    for q in qs:
        if len(q) != 4 or not q[0] or not isinstance(q[1], int) or q[1] < 1 or not q[2]:
            fails.append("V3 %s malformed or missing locator: %r" % (loc, q))
            continue
        ls = flines(q[0])
        if ls is None:
            fails.append("V2 %s path missing: %s" % (loc, q[0]))
        elif q[1] > len(ls) or q[2] not in ls[q[1] - 1]:
            fails.append("V2 %s quote not at %s:%d: %r" % (loc, q[0], q[1], q[2][:60]))
    for a in ab:
        ls = flines(a[0])
        n = -1 if ls is None else "\n".join(ls).lower().count(a[1].lower())
        if n != a[2]:
            fails.append("V4 %s absence %s|%s expected %d got %d" % (loc, a[0], a[1], a[2], n))
    ls = flines(DRAFTS[doc])
    if r["defective_text"] not in ls[int(ln) - 1]:
        fails.append("V5 %s defective text not on draft line" % loc)
    if h(r["defective_text"]) != r["defective_text_sha256"]:
        fails.append("V5 %s defective text hash wrong" % loc)

for r in rcsv("items.csv"):
    u = r["unit_id"]
    for col, loccol in (("text", "text_locator"), ("recorded_verdict", "verdict_locator"),
                        ("proposed_wording", "proposed_wording_locator")):
        c = cell(r[loccol])
        if c is None:
            fails.append("I1 %s locator %s=%r does not resolve" % (u, loccol, r[loccol]))
        elif c != r[col]:
            fails.append("I2 %s %s differs from its record cell" % (u, col))
    if annex is not None and r["proposed_wording"] and r["proposed_wording"] not in section(r["location"]):
        fails.append("V6 %s proposed wording not in ANNEX_R2.md" % u)
    if not r["proposed_wording"]:
        fails.append("I2 %s proposed wording empty" % u)
    elif h(r["proposed_wording"]) != r["proposed_wording_sha256"]:
        fails.append("I2 %s proposed wording hash wrong" % u)
    if r["recorded_sha256"] and r["recorded_sha256"] != h(r["text"]):
        fails.append("I3 %s recorded sha differs" % u)
    if r["persistence"] not in PERS:
        fails.append("P1 %s persistence %r" % (u, r["persistence"]))
    if r["borderline_locator"] and "#unit_id=" not in r["borderline_locator"]:
        p, ln = r["borderline_locator"].rsplit(":", 1)
        ls = flines(p)
        if ls is None or not ln.isdigit() or r["borderline_quote"] not in ls[int(ln) - 1]:
            fails.append("I1 %s borderline locator/quote does not resolve" % u)
    elif r["borderline_locator"]:
        if cell(r["borderline_locator"]) != r["borderline_quote"]:
            fails.append("I1 %s borderline cell differs" % u)

classes = {m["readiness_class"] for m in csv.DictReader(open(os.path.join(
    root, "data/lab/readiness_matrix_successor-t1230-5670ee/matrix.csv"), encoding="utf-8"))}
for r in rcsv("class_changes.csv"):
    for c in ("old_class", "proposed_class", "class_reradj", "class_reradj_adjacent", "class_source",
              "class_source_adjacent", "class_lenient"):
        if r[c] not in classes:
            fails.append("C1 %s %s=%r not a matrix class" % (r["row_id"], c, r[c]))

for r in rcsv("nonblocking.csv"):
    if r["persistence"] not in PERS:
        fails.append("P1 %s persistence" % r["unit_id"])
    if cell(r["text_locator"]) is None:
        fails.append("I1 %s locator does not resolve" % r["unit_id"])

for f in fails:
    print("FAIL", f)
print("quote_check: %s (%d failures)" % ("PASS" if not fails else "FAIL", len(fails)))
sys.exit(1 if fails else 0)
