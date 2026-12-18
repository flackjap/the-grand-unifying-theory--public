"""Run at snapshot root. No project imports."""
import csv
import re
from pathlib import Path

out = Path("data/lab") / Path(__file__).parent.name
report = Path("publication/2026-12/TECHNICAL_REPORT.md")
lines = report.read_text().splitlines()


def boundary(token):
    i, = [n for n, line in enumerate(lines, 1) if token in line]
    return i


def units():
    for start, end in [("D2-SECTION-3-B4K-BEGIN", "D2-SECTION-3-B4K-END"),
                       ("### 7.4 ", "### 7.5 ")]:
        for i in range(boundary(start)+1, boundary(end)):
            line = lines[i-1].strip()
            label = re.search(r"\*\*\[([A-Z_]+)\]\*\*", line)
            if line.startswith(("- ", "|")) and (label or re.search(r"\[(?:un)?reg:", line)):
                kind = label[1] if label else ""
                strong = (kind in {"DERIVATION", "CONDITIONAL_CONSTRUCTION"}
                          or (kind == "NUMERICAL_OBSERVATION" and
                              re.search(r"\d|PASS|FAIL|MATCH|QUALIFICATION|PROVEN|CONFIRMED", line))
                          or re.search(r"arXiv|BJK|Lin[– &]+Zeng", line))
                yield f"L{i}", kind, int(bool(strong)), line


if __name__ == "__main__":
    with (out/"statements.csv").open("w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["id", "kind", "strong", "statement"])
        writer.writerows(units())
