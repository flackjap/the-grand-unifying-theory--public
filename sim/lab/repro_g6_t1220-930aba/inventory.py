"""Mechanical inventory of draft-cited result families and their re-execution records (PREREG P7).

  python3 -I sim/lab/repro_g6_t1220-930aba/inventory.py

Inputs (read-only): publication/2026-12/CLAIMS_REGISTER.md (main table), TECHNICAL_REPORT.md (§10.2 rows
and every `reg: ID` cite), POPULAR_SCIENCE_ARTICLE.md (`reg: ID` cites), and this task's
data/lab/repro_g6_t1220-930aba/verdicts.csv. Outputs: data/lab/repro_g6_t1220-930aba/inventory.csv (families, PREREG P7 labels) and
inventory_entries.csv (one row per draft-cited entry; information only).
"""
import csv
import re
from pathlib import Path

ROOT = Path.cwd()
PUB = ROOT / "publication/2026-12"
OUT = ROOT / "data/lab/repro_g6_t1220-930aba"
TASK = "t1220-930aba"
REPRO = ("REPRODUCED-BYTE-IDENTICAL", "REPRODUCED-WITHIN-TOLERANCE")
NUMKIND = ("NUMERICAL_OBSERVATION", "CONDITIONAL_CONSTRUCTION")
ORDER = {"REPRODUCED-BYTE-IDENTICAL": 0, "REPRODUCED-WITHIN-TOLERANCE": 1, "NOT-DETERMINED": 2,
         "NOT-REPRODUCED": 3}


def register_rows():
    text = (PUB / "CLAIMS_REGISTER.md").read_text().splitlines()
    start = next(i for i, ln in enumerate(text) if ln.startswith("| ID | Claim | Kind | Scope | Source |"))
    rows = {}
    for ln in text[start + 2:]:
        if not ln.startswith("|"):
            break
        cells = [c.strip() for c in ln.strip("|").split(" | ")]
        rows[cells[0]] = dict(kind=cells[2], source=cells[4], status=cells[5])
    return rows


def draft_cites():
    ids = set()
    for f in ("TECHNICAL_REPORT.md", "POPULAR_SCIENCE_ARTICLE.md"):
        ids |= set(re.findall(r"reg: ([A-Z0-9]+-\d+)", (PUB / f).read_text()))
    return ids


def section_102_records():
    t = (PUB / "TECHNICAL_REPORT.md").read_text()
    sec = t.split("### 10.2", 1)[1].split("### 10.3", 1)[0]
    rec = {}
    for ln in sec.splitlines():
        m = re.match(r"\| (R\d|S2B) \|", ln)
        if not m:
            continue
        cells = ln.split(" | ")
        verdict_cell = cells[3]
        v = "NOT-REPRODUCED" if "NOT-REPRODUCED" in verdict_cell else (
            "NOT-DETERMINED" if "NOT-DETERMINED" in verdict_cell else
            "REPRODUCED-WITHIN-TOLERANCE" if "WITHIN-TOLERANCE" in verdict_cell else
            "REPRODUCED-BYTE-IDENTICAL")
        for rid in re.findall(r"reg: ([A-Z0-9]+-\d+)", ln):
            rec.setdefault(rid, []).append((f"D2r8 §10.2 {m[1]}", v, "data/lab/d2_repro/ or row-cited verdicts"))
    return rec


def this_task_records():
    v = {r["item"]: r["verdict"] for r in csv.DictReader(open(OUT / "verdicts.csv"))}
    rec = {}
    for n in list(range(2, 11)) + [19]:
        rec[f"B1-{n:02d}"] = [(f"{TASK} B1", v["B1"], "data/lab/repro_g6_t1220-930aba/verdicts.csv")]
    worst = max((v[k] for k in ("G_h32", "G_r80", "G_ref", "G_h16", "FT")), key=ORDER.get)
    rec["B6C-12"] = [(f"{TASK} G_h32+G_r80+G_ref+G_h16+FT", worst,
                      "data/lab/repro_g6_t1220-930aba/verdicts.csv")]
    return rec


def family_key(rid, source):
    prefix = rid.rsplit("-", 1)[0]
    m = re.search(r"(research/[^`;:\s]+?\.md)", source)
    if m:
        return prefix, m[1]
    m = re.search(r"((?:data|sim)/lab/[^`;:\s/]+)", source)
    return prefix, (m[1] if m else "(no report path in Source)")


def main():
    reg = register_rows()
    cited = sorted(i for i in draft_cites() if i in reg)
    uncited_unknown = sorted(i for i in draft_cites() if i not in reg)
    records = section_102_records()
    for k, v in this_task_records().items():
        records.setdefault(k, []).extend(v)
    fam = {}
    for rid in cited:
        fam.setdefault(family_key(rid, reg[rid]["source"]), []).append(rid)
    out = []
    for (prefix, rep), ids in sorted(fam.items()):
        cov = [i for i in ids if i in records]
        recs = sorted({(r[0], r[1]) for i in cov for r in records[i]})
        if any(r[1] == "NOT-REPRODUCED" for r in recs):
            label = "NOT-REPRODUCED"
        elif any(r[1] in REPRO for r in recs):
            label = "REPRODUCED"
        else:
            label = "NOT-RE-RUN"
        out.append(dict(prefix=prefix, family_source=rep, generating_command="as named in " + rep,
                        n_draft_cited=len(ids),
                        n_numerical=sum(reg[i]["kind"] in NUMKIND for i in ids), n_with_record=len(cov),
                        covered_ids=" ".join(cov), uncovered_ids=" ".join(i for i in ids if i not in cov),
                        records="; ".join(f"{a}: {b}" for a, b in recs) or "none", label=label))
    with open(OUT / "inventory.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(out)
    with open(OUT / "inventory_entries.csv", "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(("id", "kind", "register_status", "family_source", "record", "record_verdict"))
        for rid in cited:
            rs = records.get(rid, [])
            w.writerow((rid, reg[rid]["kind"], reg[rid]["status"], family_key(rid, reg[rid]["source"])[1],
                        "; ".join(r[0] for r in rs) or "none", "; ".join(r[1] for r in rs) or "NOT-RE-RUN"))
    n = {lab: sum(r["label"] == lab for r in out) for lab in ("REPRODUCED", "NOT-REPRODUCED", "NOT-RE-RUN")}
    print(f"register main-table entries {len(reg)}; draft-cited {len(cited)}; "
          f"draft cites not in main table {len(uncited_unknown)} {uncited_unknown[:10]}")
    print(f"families {len(out)}: {n}")
    print(f"draft-cited entries with any record {sum(r['n_with_record'] for r in out)}")
    for r in out:
        print(f"{r['label']:15s} {r['prefix']:5s} {r['n_with_record']:3d}/{r['n_draft_cited']:<3d} num={r['n_numerical']:<3d} {r['family_source']}")


if __name__ == "__main__":
    main()
