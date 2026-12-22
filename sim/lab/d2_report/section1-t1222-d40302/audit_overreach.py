#!/usr/bin/env python3
"""Pre-registered N3 overreach candidate detector (task t1222-d40302, PREREG §3).

Scans TECHNICAL_REPORT.md and POPULAR_SCIENCE_ARTICLE.md line by line, splits each line into
sentences by the fixed rule, and records every sentence that contains a hypothesis-referring token
together with an evidential token. Every hit must have a hand adjudication in adjudications.json.

Run from the repository root:
    python3 -I sim/lab/d2_report/section1-t1222-d40302/audit_overreach.py [--out DIR] [--scan-only]
Exit 0 = all hits adjudicated and outputs written; 1 = missing/extra adjudications.
"""
import argparse, csv, hashlib, io, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILES = [("TR", "publication/2026-12/TECHNICAL_REPORT.md"),
         ("ART", "publication/2026-12/POPULAR_SCIENCE_ARTICLE.md")]
REGISTER = "publication/2026-12/CLAIMS_REGISTER.md"
ABBREV = {"e.g.", "i.e.", "cf.", "eq.", "eqs.", "ref.", "refs.", "sec.", "vs.", "al.", "fig.", "no.",
          "approx.", "resp.", "st.", "dr.", "prof.", "etc."}
H = [r"hypothes(?:is|es)", r"dynamic[- ]space", r"space itself", r"matter is", r"foundational",
     r"excitation of space", r"motion of space", r"motions of space"]
V = [r"support(?:s|ed|ing)?", r"confirm(?:s|ed|ing|ation)?", r"show(?:s|ed|n|ing)?",
     r"demonstrat(?:e|es|ed|ing)", r"refut(?:e|es|ed|ing)", r"rul(?:e|es|ed|ing) out",
     r"exclud(?:e|es|ed|ing)", r"falsif(?:y|ies|ied|ying)", r"validat(?:e|es|ed|ing)",
     r"consistent with", r"prov(?:e|es|ed|en|ing)", r"disprov(?:e|es|ed|en|ing)", r"evidence"]
H_RE = [re.compile(r"\b" + p + r"\b", re.I) for p in H]
V_RE = [re.compile(r"\b" + p + r"\b", re.I) for p in V]
SPLIT = re.compile(r"(?<=[.!?])\s+")
ID_RE = re.compile(r"\b[A-Z][A-Z0-9]*-[0-9]+[a-z]?\b")


def split_sentences(line):
    """PREREG §3 rule: split at (?<=[.!?])\\s+ unless the token before the split is an abbreviation."""
    out, start = [], 0
    for m in SPLIT.finditer(line):
        before = line[start:m.start()]
        tok = before.split()[-1] if before.split() else ""
        if tok.lstrip("(*").lower() in ABBREV:
            continue
        out.append(line[start:m.start()])
        start = m.end()
    out.append(line[start:])
    return [s for s in out if s.strip()]


def matches(regs, s):
    found = []
    for r in regs:
        for m in r.finditer(s):
            found.append(m.group(0))
    return found


def register_ids(path):
    ids = set()
    for line in Path(path).read_text(encoding="utf-8").split("\n"):
        if line.startswith("| "):
            c = line.strip().strip("|").split("|")[0].strip()
            if re.fullmatch(r"[A-Z][A-Z0-9]*-[0-9]+[a-z]?", c):
                ids.add(c)
    return ids


def scan():
    reg = register_ids(REGISTER)
    hits, totals = [], []
    for tag, path in FILES:
        lines = Path(path).read_text(encoding="utf-8").split("\n")
        nsent = 0
        for ln, line in enumerate(lines, 1):
            sents = split_sentences(line)
            nsent += len(sents)
            for si, s in enumerate(sents, 1):
                h, v = matches(H_RE, s), matches(V_RE, s)
                if h and v:
                    ids = []
                    for t in ID_RE.findall(line):
                        if t in reg and t not in ids:
                            ids.append(t)
                    hits.append({"hit_id": "%s:%d:%d" % (tag, ln, si), "file": path, "line": ln,
                                 "sentence_index": si, "sentence": s.strip(), "h_tokens": ";".join(h),
                                 "v_tokens": ";".join(v), "register_ids_on_line": ";".join(ids)})
        totals.append({"file": path, "lines": len(lines), "sentences": nsent})
    return hits, totals


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="data/lab/d2_report/section1-t1222-d40302")
    ap.add_argument("--adjudications", default=str(HERE / "adjudications.json"))
    ap.add_argument("--scan-only", action="store_true", help="print hits without adjudication (used once, to see the hits)")
    a = ap.parse_args()
    hits, totals = scan()
    if a.scan_only:
        for h in hits:
            print("%s\t%s\t%s\t%s" % (h["hit_id"], h["h_tokens"], h["v_tokens"], h["sentence"]))
        print("hits: %d" % len(hits))
        return 0
    adj = json.loads(Path(a.adjudications).read_text(encoding="utf-8"))
    ids = {h["hit_id"] for h in hits}
    missing = sorted(ids - set(adj), key=str)
    extra = sorted(set(adj) - ids, key=str)
    bad = [k for k, v in adj.items() if v.get("adjudication") not in ("OK", "OVERREACH", "AMBIGUOUS") or not v.get("reason", "").strip()]
    if missing or extra or bad:
        print("FAIL: missing=%s extra=%s bad=%s" % (missing, extra, bad))
        return 1
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    cols = ["hit_id", "file", "line", "sentence_index", "sentence", "h_tokens", "v_tokens", "adjudication", "reason", "register_ids_on_line"]
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=cols, lineterminator="\n")
    w.writeheader()
    for h in hits:
        row = dict(h)
        row["adjudication"] = adj[h["hit_id"]]["adjudication"]
        row["reason"] = adj[h["hit_id"]]["reason"]
        w.writerow(row)
    (out / "overreach_hits.csv").write_text(buf.getvalue(), encoding="utf-8")
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["file", "sha256", "lines", "sentences", "hits", "OK", "OVERREACH", "AMBIGUOUS"])
    for t in totals:
        fh = [h for h in hits if h["file"] == t["file"]]
        cnt = {c: sum(1 for h in fh if adj[h["hit_id"]]["adjudication"] == c) for c in ("OK", "OVERREACH", "AMBIGUOUS")}
        sha = hashlib.sha256(Path(t["file"]).read_bytes()).hexdigest()
        w.writerow([t["file"], sha, t["lines"], t["sentences"], len(fh), cnt["OK"], cnt["OVERREACH"], cnt["AMBIGUOUS"]])
    (out / "overreach_totals.csv").write_text(buf.getvalue(), encoding="utf-8")
    print("hits: %d (written to %s)" % (len(hits), out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
