"""Check evidence accounting. Semantic judgments are manual."""
import csv
import hashlib
import os
import re
import runpy
from collections import Counter
from pathlib import Path

extract = runpy.run_path(str(Path(__file__).with_name("extract_statements.py")))
d = extract["out"]


def rows(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def check(test, reason):
    if not test:
        raise SystemExit(reason)


units = list(extract["units"]())
check(units and [list(row.values()) for row in rows(d/"statements.csv")] ==
      [[i, k, str(s), line] for i, k, s, line in units], "extraction drift")
expected = {i: line for i, _, _, line in units}
strong = {i for i, _, flag, _ in units if flag}
reg = Path("publication/2026-12/CLAIMS_REGISTER.md").read_text().splitlines()
entries = {}
for n, line in enumerate(reg, 1):
    cells = line.strip("| ").split(" | ")
    if len(cells) == 7 and re.fullmatch("B4[KS]-[0-9]+", cells[0]):
        entries[cells[0]] = (n, cells[2], cells[5])
bad = set()
tags = 0
for i, line in expected.items():
    found = re.findall(r"\[reg: ([^;]+); ([^;]+); ([^\]]+)\]", line)
    check(len(found) == line.count("[reg:"), i)
    for key, kind, status in found:
        tags += 1
        if entries[key][1:] != (kind, status):
            bad.add(i)
classes = set(("FAITHFUL OVERSTATES-CLAIM EXCEEDS-SCOPE KIND-MISMATCH "
               "IGNORES-SUPERSEDING-NOTE UNSUPPORTED-BY-CITED-ENTRY "
               "UNDERSTATES NOT-ASSESSABLE TAG-MISMATCH").split())
for file, ids, allowed in [
        ("verdicts", set(expected), classes),
        ("primary_trace", strong, {"PRIMARY-MATCH", "PRIMARY-MISMATCH", "PRIMARY-UNRESOLVED"})]:
    table = rows(d/(file+".csv"))
    check(len(table) == len(ids) and {r["id"] for r in table} == ids, file)
    for row in table:
        check(row["verdict"] in allowed and all(row.values()), row)
        if file == "verdicts":
            check((row["id"] in bad) == (row["verdict"] == "TAG-MISMATCH"), row)
            for key in re.findall(r"\[reg: ([^;]+);", expected[row["id"]]):
                check(str(entries[key][0]) in row["register_lines"].split(), row)
    print(file, len(table), Counter(r["verdict"] for r in table))

scratch = Path(os.environ["LAB_SCRATCH"])/"b9a6ae_controls"
scratch.mkdir(exist_ok=True)
controls = rows(d/"controls.csv")
seen = set()
for row in controls:
    source = expected[row["id"]]
    old, new = row["old"], row["new"]
    check(old in source and old != new and row["verdict"] in classes-{"FAITHFUL"}, row)
    mutant = source.replace(old, new, 1)
    digest = hashlib.sha256(mutant.encode()).hexdigest()
    check(digest == row["sha256"], row)
    seen.add(digest)
    (scratch/digest).write_text(mutant)
check(len(seen) == len(controls) >= 12, "control count")
print("tags", tags, "mismatches", sorted(bad), "manual negative controls", len(seen))

base = Path("data/lab/b4k")
dual = rows(base/"audit/dual_tolerance.csv")+rows(base/"step3b/dual_tolerance.csv")
print("dual", Counter((r["verdict"], r["holds_step1_rule"], r["holds_prospective_rule"]) for r in dual),
      "audit max", max(float(r["minK_delta"]) for r in dual[:12]))
for step in ("step2", "step3", "step3b"):
    print(step, Counter((r["verdict"], r["rule_a"]) for r in rows(base/step/"results.csv")))
print("synthetic", Counter((r["outcome"], r["ambiguous"], r["W1_match"])
                           for r in rows(base/"synthetic_control.csv") if r["batch"] == "A"))
q4 = rows(base/"step5/results.csv")
print("Q4", max(float(r["residual_2norm"]) for r in q4),
      [(r["r_max"], r["lambda"]) for r in q4 if r["k"] in {"1","2","3"}])
print("B4s", Counter(r["verdict_preregistered"] for r in rows(base.parent/"b4s/verdicts.csv")))
for step in ("step3", "step3b", "step3c"):
    for r in rows(base/step/"bracket.csv"):
        print(step, r["setting"], r["lam_lo"], r["lam_hi"], r["dgeev_mag"],
              "modulus/prediction", round(float(r["dgeev_mag"])/float(r["pred_mag"]), 3))
print("controls", Counter(r["verdict"] for r in controls))
print("coverage OK")
