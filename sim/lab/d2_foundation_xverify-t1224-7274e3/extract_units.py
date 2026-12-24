#!/usr/bin/env python3
"""Deterministic mechanical unit extractor for t1224-7274e3.

Implements the preregistered rule in
research/track-d/D2-foundation-xverify-t1224-7274e3/PREREG.md §3-§4:
- Locate the 11 in-scope subsections dynamically by exact '### ' heading line.
- Delimit each subsection from its heading line (exclusive) to the next line
  matching '^#{1,3} ' or '^<!-- D2-SECTION-.*-END -->' (exclusive).
- Extract every line beginning with literal '- ' (bullet) and every Markdown
  table data row (excluding header and separator rows).
- Also log all non-empty non-heading, non-table-header/separator lines inside
  the 11 subsections that do not match the mechanical rule.
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True

IN_SCOPE_HEADINGS: list[tuple[str, str]] = [
    ("3.1", "### 3.1 Model and premises"),
    ("3.2", "### 3.2 Model-assumptions register (neutrality standard §3)"),
    ("3.3", "### 3.3 Excitation ladder X0–X5 (each level assessed independently)"),
    ("3.7", "### 3.7 Retracted register entries (listed so that they are not reused; none is asserted)"),
    ("3.8", "### 3.8 Open questions"),
    ("3.10", "### 3.10 N3 scope sentence"),
    ("3.11", "### 3.11 Unregistered statements (not yet eligible for the article)"),
    ("4.1", "### 4.1 Derived versus imposed"),
    ("4.2", "### 4.2 Model-assumptions register (neutrality standard §3)"),
    ("4.8", "### 4.8 Unregistered statements (not yet eligible for the article)"),
    ("7.7", "### 7.7 (f) Excitation-ladder levels that are not established"),
]

BOUNDARY_RE = re.compile(r"^(?:#{1,3} |<!-- D2-SECTION-.*-END -->)")
TABLE_SEP_RE = re.compile(r"^\|(?:\s*:?-+:?\s*\|)+\s*$")
REG_TAG_RE = re.compile(r"\[reg:[^\]]*\]")


def extract(report_path: Path) -> tuple[list[dict[str, str]], list[dict[str, str]], list[dict[str, str]]]:
    lines = report_path.read_text(encoding="utf-8").splitlines()

    heading_to_code = {h: code for code, h in IN_SCOPE_HEADINGS}
    found_headings: dict[str, tuple[int, int]] = {}

    for idx, line in enumerate(lines):
        if line in heading_to_code:
            code = heading_to_code[line]
            if code in found_headings:
                raise ValueError(f"Duplicate heading found for {code}: {line!r} at line {idx + 1}")
            end_idx = len(lines)
            for j in range(idx + 1, len(lines)):
                if BOUNDARY_RE.match(lines[j]):
                    end_idx = j
                    break
            found_headings[code] = (idx, end_idx)

    missing = [code for code, _ in IN_SCOPE_HEADINGS if code not in found_headings]
    if missing:
        raise ValueError(f"Missing required in-scope headings: {missing}")

    units: list[dict[str, str]] = []
    non_matching: list[dict[str, str]] = []
    subsection_summary: list[dict[str, str]] = []

    unit_counter = 0

    for code, heading in IN_SCOPE_HEADINGS:
        start_idx, end_idx = found_headings[code]
        body_indices = list(range(start_idx + 1, end_idx))

        # Identify Markdown table blocks among body_indices
        table_row_roles: dict[int, str] = {}
        i = 0
        while i < len(body_indices):
            ln = body_indices[i]
            if lines[ln].startswith("|"):
                block_start = i
                while i < len(body_indices) and lines[body_indices[i]].startswith("|"):
                    i += 1
                block = body_indices[block_start:i]
                sep_pos = None
                for k, b_ln in enumerate(block):
                    if TABLE_SEP_RE.match(lines[b_ln]):
                        sep_pos = k
                        break
                if sep_pos is not None:
                    for k, b_ln in enumerate(block):
                        if k < sep_pos:
                            table_row_roles[b_ln] = "table_header"
                        elif k == sep_pos:
                            table_row_roles[b_ln] = "table_separator"
                        else:
                            table_row_roles[b_ln] = "table_row"
            else:
                i += 1

        sub_bullets = 0
        sub_table_rows = 0
        sub_non_matching = 0

        for ln in body_indices:
            text = lines[ln]
            line_no = ln + 1
            if not text.strip():
                continue

            role = table_row_roles.get(ln)
            if role in ("table_header", "table_separator"):
                continue

            if role == "table_row":
                unit_counter += 1
                sub_table_rows += 1
                tags = REG_TAG_RE.findall(text)
                units.append(
                    {
                        "unit_id": f"U{unit_counter:03d}",
                        "subsection": code,
                        "heading": heading,
                        "line_no": str(line_no),
                        "unit_type": "table_row",
                        "reg_tag_count": str(len(tags)),
                        "reg_tags": " ; ".join(tags) if tags else "NONE",
                        "text": text,
                    }
                )
            elif text.startswith("- "):
                unit_counter += 1
                sub_bullets += 1
                tags = REG_TAG_RE.findall(text)
                units.append(
                    {
                        "unit_id": f"U{unit_counter:03d}",
                        "subsection": code,
                        "heading": heading,
                        "line_no": str(line_no),
                        "unit_type": "bullet",
                        "reg_tag_count": str(len(tags)),
                        "reg_tags": " ; ".join(tags) if tags else "NONE",
                        "text": text,
                    }
                )
            else:
                sub_non_matching += 1
                tags = REG_TAG_RE.findall(text)
                non_matching.append(
                    {
                        "subsection": code,
                        "line_no": str(line_no),
                        "reg_tag_count": str(len(tags)),
                        "reg_tags": " ; ".join(tags) if tags else "NONE",
                        "text": text,
                    }
                )

        subsection_summary.append(
            {
                "subsection": code,
                "heading_line": str(start_idx + 1),
                "end_line_exclusive": str(end_idx + 1),
                "bullets": str(sub_bullets),
                "table_rows": str(sub_table_rows),
                "total_units": str(sub_bullets + sub_table_rows),
                "non_matching_lines": str(sub_non_matching),
            }
        )

    return units, non_matching, subsection_summary


def write_tsv(path: Path, fieldnames: list[str], rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract mechanical audit units from TECHNICAL_REPORT.md")
    parser.add_argument(
        "--report",
        type=Path,
        default=Path("publication/2026-12/TECHNICAL_REPORT.md"),
        help="Path to TECHNICAL_REPORT.md",
    )
    parser.add_argument("--out-dir", type=Path, required=True, help="Output directory for extracted TSVs")
    args = parser.parse_args()

    units, non_matching, summary = extract(args.report)

    write_tsv(
        args.out_dir / "extracted_units.tsv",
        ["unit_id", "subsection", "heading", "line_no", "unit_type", "reg_tag_count", "reg_tags", "text"],
        units,
    )
    write_tsv(
        args.out_dir / "non_matching_lines.tsv",
        ["subsection", "line_no", "reg_tag_count", "reg_tags", "text"],
        non_matching,
    )
    write_tsv(
        args.out_dir / "subsection_summary.tsv",
        ["subsection", "heading_line", "end_line_exclusive", "bullets", "table_rows", "total_units", "non_matching_lines"],
        summary,
    )

    total_tags = sum(int(u["reg_tag_count"]) for u in units)
    non_match_tags = sum(int(r["reg_tag_count"]) for r in non_matching)
    print(f"EXTRACTED_UNITS={len(units)} NON_MATCHING_LINES={len(non_matching)} UNIT_REG_TAGS={total_tags} NON_MATCH_REG_TAGS={non_match_tags}")
    for row in summary:
        print(
            f"  §{row['subsection']}: lines {row['heading_line']}-{int(row['end_line_exclusive'])-1} | "
            f"bullets={row['bullets']} table_rows={row['table_rows']} total={row['total_units']} non_matching={row['non_matching_lines']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
