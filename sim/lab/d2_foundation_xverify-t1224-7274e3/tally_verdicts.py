#!/usr/bin/env python3
"""Independent verdict tally script reading ONLY units.csv for t1224-7274e3."""

from __future__ import annotations

import argparse
import csv
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.dont_write_bytecode = True

VERDICT_ORDER = [
    "FAITHFUL",
    "TAG-MISMATCH",
    "OVERREACH-N3",
    "UNSUPPORTED",
    "MISSING-PREMISE",
    "STALE-OR-SUPERSEDED",
    "LOCATOR-OR-QUOTE-DEFECT",
    "AMBIGUOUS",
]


def main() -> int:
    parser = argparse.ArgumentParser(description="Independent verdict tally from units.csv")
    parser.add_argument("--units", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()

    with args.units.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))

    total = len(rows)
    by_verdict = Counter(r["verdict"] for r in rows)
    by_sub: dict[str, Counter[str]] = defaultdict(Counter)
    sub_order: list[str] = []
    sec_flags = Counter()
    od_units = 0

    for r in rows:
        sub = r["subsection"]
        if sub not in by_sub:
            sub_order.append(sub)
        by_sub[sub][r["verdict"]] += 1
        if r["secondary_flags"] and r["secondary_flags"] != "NONE":
            for fl in r["secondary_flags"].split(";"):
                fl = fl.strip()
                if fl:
                    sec_flags[fl] += 1
        if r["od_dependencies"] and r["od_dependencies"] != "NONE":
            od_units += 1

    non_faithful = total - by_verdict["FAITHFUL"]

    lines = [
        "# Independent Verdict Tally — t1224-7274e3",
        f"total_units: {total}",
        f"faithful_units: {by_verdict['FAITHFUL']}",
        f"non_faithful_units: {non_faithful}",
        f"units_with_od_dependencies: {od_units}",
        "",
        "## Primary Verdict Counts",
    ]
    for v in VERDICT_ORDER:
        lines.append(f"  {v}: {by_verdict[v]}")

    lines.append("")
    lines.append("## Secondary Flag Counts (Co-occurring Defects)")
    if sec_flags:
        for k in sorted(sec_flags):
            lines.append(f"  {k}: {sec_flags[k]}")
    else:
        lines.append("  NONE: 0")

    lines.append("")
    lines.append("## Per-Subsection Tally")
    for sub in sub_order:
        sub_tot = sum(by_sub[sub].values())
        sub_f = by_sub[sub]["FAITHFUL"]
        sub_nf = sub_tot - sub_f
        breakdown = ", ".join(f"{v}={by_sub[sub][v]}" for v in VERDICT_ORDER if by_sub[sub][v] > 0)
        lines.append(f"  §{sub}: total={sub_tot}, faithful={sub_f}, non_faithful={sub_nf} ({breakdown})")

    lines.append("")
    lines.append("## Non-FAITHFUL Unit IDs")
    for r in rows:
        if r["verdict"] != "FAITHFUL":
            lines.append(
                f"  {r['unit_id']} (§{r['subsection']} L{r['report_line']}): {r['verdict']} "
                f"[secondary={r['secondary_flags']}]"
            )

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"TALLY_OK total={total} faithful={by_verdict['FAITHFUL']} non_faithful={non_faithful}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
