#!/usr/bin/env python3
"""Task t1222-d60bf4: pre-registered cross-section audit of model assumptions.

Applies the rules R1-R4 of research/track-d/D2-section2-t1222-d60bf4/PREREG.md
to the frozen inventory statements.json. Writes assumption_attribution.csv,
pairwise_comparison.csv and SHA256SUMS.txt. Fails (exit 1) if any quote is not
found verbatim, or if any register MODEL_ASSUMPTION row lacks an attribution.

Run from the repository root:  python3 -I sim/lab/d2_report/section2-t1222-d60bf4/audit_section2.py
"""
import csv, hashlib, itertools, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path("data/lab/d2_report/section2-t1222-d60bf4")
TR = "publication/2026-12/TECHNICAL_REPORT.md"
REG = "publication/2026-12/CLAIMS_REGISTER.md"
ART = "publication/2026-12/POPULAR_SCIENCE_ARTICLE.md"


KINDS = {"ESTABLISHED", "MODEL_ASSUMPTION", "DERIVATION", "CONDITIONAL_CONSTRUCTION", "NUMERICAL_OBSERVATION", "HYPOTHESIS", "OPEN_QUESTION"}
STATUSES = {"UNREVIEWED", "REVIEWED-SAME-PROVIDER", "REVIEWED-CROSS-PROVIDER", "RETRACTED"}


def entries(reg_text):
    """First table row per ID with a Kind cell followed by a Status cell (a '|' inside
    LaTeX may split the claim cell, so the Kind is searched, not indexed)."""
    out = {}
    for line in reg_text.split("\n"):
        if not line.startswith("| "):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 6 or cells[0] in out or not re.fullmatch(r"[A-Z0-9]+-[0-9]+", cells[0]):
            continue
        k = next((i for i in range(2, len(cells)) if cells[i] in KINDS), None)
        if k is None:
            continue
        s = next((i for i in range(k + 1, len(cells)) if cells[i] in STATUSES), None)
        if s is None:
            continue
        out[cells[0]] = (cells[k], cells[s])
    return out


def ma_rows(reg_text):
    return {i: ks[1] for i, ks in entries(reg_text).items() if ks[0] == "MODEL_ASSUMPTION"}


def block(text, src):
    """Character span [start, end) of the declared source of a statement (deviation D5,
    revision r1, 2026-12-22): REG:<RID> -> the first register table row '| <RID> |';
    S<sec> / NS:<sec> -> the block from the heading '### <sec> ' to the next '#' heading."""
    if src.startswith("REG:"):
        m = re.search(r"^\| %s \|.*$" % re.escape(src[4:]), text, re.M)
    else:
        sec = src[3:] if src.startswith("NS:") else src[1:]
        m = re.search(r"^### %s .*?(?=^#{2,3} |\Z)" % re.escape(sec), text, re.M | re.S)
    return (m.start(), m.end()) if m else None


def locate(text, quote, src):
    """Line number of the quote inside its declared source block, or None if absent there.
    The previous version searched the whole file (text.find) and returned the first
    match, which could lie in another section or row (review finding F1)."""
    span = block(text, src)
    if span is None:
        return None
    i = text.find(quote, span[0], span[1])
    if i < 0:
        return None
    return text.count("\n", 0, i) + 1


def verdict(a, b, excl):
    if a["cls"] != b["cls"]:
        return "NOT-COMPARABLE", "R1", "different physical classes"
    if not set(a["scope"]) & set(b["scope"]):
        return "NOT-COMPARABLE", "R1", "disjoint scopes"
    for x, y in excl:
        if (x in a["tokens"] and y in b["tokens"]) or (y in a["tokens"] and x in b["tokens"]):
            return "CONFLICT", "R2", "exclusive tokens %s / %s" % (x, y)
    for A, B in ((a, b), (b, a)):
        if set(B["scope"]) <= set(A["scope"]):
            for fam in A["exh"]:
                extra = sorted(t for t in B["tokens"] if t.split(":")[0] == fam and t not in A["tokens"])
                if extra:
                    return "CONFLICT", "R3", "%s enumerates %s exhaustively over a scope containing %s's; %s lacks %s" % (A["id"], fam, B["id"], A["id"], ",".join(extra))
    return "AGREE", "R4", "no exclusive or coverage contradiction"


def main():
    inv = json.loads((HERE / "statements.json").read_text())
    files = {k: Path(v).read_text() for k, v in inv["files"].items()}
    errors = []
    for s in inv["statements"]:
        ln = locate(files[s["file"]], s["quote"], s["src"])
        if ln is None:
            errors.append("quote not found in its declared source %s: %s" % (s["src"], s["id"]))
        s["loc"] = "%s:%s" % (inv["files"][s["file"]], ln)
    reg_text = files["REG"]
    rows = ma_rows(reg_text)
    tr, art = files["TR"], Path(ART).read_text()
    for rid in rows:
        if rid not in inv["attribution"]:
            errors.append("MODEL_ASSUMPTION row without attribution: %s" % rid)
    for rid in inv["attribution"]:
        if rid not in rows:
            errors.append("attribution for a non-MODEL_ASSUMPTION id: %s" % rid)
    if errors:
        print("\n".join("ERROR " + e for e in errors))
        print("RESULT: FAIL")
        return 1
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / "assumption_attribution.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["register_id", "kind", "status", "class", "reason", "tr_citations", "article_mentions"])
        for rid, st in rows.items():
            cls, why = inv["attribution"][rid]
            w.writerow([rid, "MODEL_ASSUMPTION", st, cls, why, tr.count("reg: %s;" % rid), len(re.findall(r"\b%s\b" % re.escape(rid), art))])
    excl = [tuple(p) for p in inv["exclusive_pairs"]]
    st = inv["statements"]
    tally = {}
    n = 0
    with open(OUT / "pairwise_comparison.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["pair_id", "key", "a_id", "a_source", "a_locator", "b_id", "b_source", "b_locator", "verdict", "rule", "secondary", "reason", "a_quote", "b_quote"])
        for a, b in itertools.combinations(st, 2):
            if a["key"] != b["key"] or a["src"] == b["src"]:
                continue
            v, r, why = verdict(a, b, excl)
            sec = "yes" if (a["src"].startswith("NS") or b["src"].startswith("NS")) else "no"
            n += 1
            pid = "P%03d" % n
            tally[(v, sec)] = tally.get((v, sec), 0) + 1
            w.writerow([pid, a["key"], a["id"], a["src"], a["loc"], b["id"], b["src"], b["loc"], v, r, sec, why, a["quote"], b["quote"]])
            if v == "CONFLICT":
                print("CONFLICT %s %s: %s (%s) vs %s (%s) [%s; secondary=%s] %s" % (pid, a["key"], a["id"], a["loc"], b["id"], b["loc"], r, sec, why))
    with open(OUT / "SHA256SUMS.txt", "w") as f:
        for name in ("assumption_attribution.csv", "pairwise_comparison.csv"):
            f.write("%s  %s\n" % (hashlib.sha256((OUT / name).read_bytes()).hexdigest(), name))
    print("pairs=%d attribution_rows=%d tally=%s" % (n, len(rows), sorted(tally.items())))
    print("RESULT: PASS (audit complete)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
