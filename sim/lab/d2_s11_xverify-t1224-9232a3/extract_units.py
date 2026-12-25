#!/usr/bin/env python3
"""
Deterministic, heading-delimited mechanical extractor for Technical Report Section 11
(§§11.1–11.9) per sealed PREREG.md §3–§4 (task t1224-9232a3).

Never uses hard-coded line numbers. Fails closed if any non-structural line in
§§11.1–11.9 is unassigned or double-assigned.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

SUBSECTION_RE = re.compile(r"^### (11\.[1-9])\b.*$")
BOUNDARY_RE = re.compile(r"^(?:#{1,3}\s+|<!--\s*D2-SECTION-.*-END\s*-->)")
SECTION11_START_RE = re.compile(r"^## 11\.\s+")
COMMENT_RE = re.compile(r"^<!--.*-->$")
HEADING_RE = re.compile(r"^#{1,6}\s+")
TABLE_SEP_RE = re.compile(r"^\|(?:\s*:?-+:?\s*\|)+\s*$")
BULLET_RE = re.compile(r"^\s*[-*]\s+")
BLOCKQUOTE_RE = re.compile(r"^>\s?")


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def locate_subsections(lines: List[str]) -> Tuple[List[Tuple[str, str, int, int]], List[Tuple[int, str]]]:
    """Locate §§11.1–11.9 dynamically by heading line. Returns (subsections, preamble_lines)."""
    subsections: List[Tuple[str, str, int, int]] = []
    preamble_lines: List[Tuple[int, str]] = []

    sec11_idx: Optional[int] = None
    for i, line in enumerate(lines):
        if SECTION11_START_RE.match(line):
            sec11_idx = i
            break

    i = 0
    while i < len(lines):
        m = SUBSECTION_RE.match(lines[i])
        if m:
            sub_id = m.group(1)
            heading = lines[i]
            start_body = i + 1
            j = start_body
            while j < len(lines) and not BOUNDARY_RE.match(lines[j]):
                j += 1
            subsections.append((sub_id, heading, start_body, j))
            i = j
        else:
            i += 1

    if sec11_idx is not None and subsections:
        first_sub_heading_idx = subsections[0][2] - 1
        for k in range(sec11_idx + 1, first_sub_heading_idx):
            if lines[k].strip() and not COMMENT_RE.match(lines[k].strip()):
                preamble_lines.append((k + 1, lines[k]))

    return subsections, preamble_lines


def extract_units_from_lines(lines: List[str]) -> Tuple[List[Dict[str, object]], List[str], List[Tuple[int, str]]]:
    subsections, preamble_lines = locate_subsections(lines)
    expected_ids = [f"11.{k}" for k in range(1, 10)]
    found_ids = [s[0] for s in subsections]
    if found_ids != expected_ids:
        raise ValueError(f"Expected subsections {expected_ids}, found {found_ids}")

    units: List[Dict[str, object]] = []
    coverage_notes: List[str] = []
    unit_counter = 0

    for sub_id, heading, start_idx, end_idx in subsections:
        line_status: Dict[int, str] = {}
        # Identify markdown tables: contiguous blocks of '|'-starting lines containing a TABLE_SEP_RE
        table_header_idxs = set()
        table_sep_idxs = set()
        table_data_idxs = set()

        idx = start_idx
        while idx < end_idx:
            if lines[idx].startswith("|"):
                blk_start = idx
                while idx < end_idx and lines[idx].startswith("|"):
                    idx += 1
                blk_end = idx
                sep_positions = [k for k in range(blk_start, blk_end) if TABLE_SEP_RE.match(lines[k])]
                if sep_positions:
                    first_sep = sep_positions[0]
                    if first_sep > blk_start:
                        table_header_idxs.add(first_sep - 1)
                    for sp in sep_positions:
                        table_sep_idxs.add(sp)
                    for k in range(first_sep + 1, blk_end):
                        if k not in table_sep_idxs:
                            table_data_idxs.add(k)
            else:
                idx += 1

        idx = start_idx
        sub_unit_count = 0
        while idx < end_idx:
            raw = lines[idx]
            stripped = raw.strip()
            lineno = idx + 1

            if not stripped:
                line_status[lineno] = "excluded:blank"
                idx += 1
                continue
            if COMMENT_RE.match(stripped):
                line_status[lineno] = "excluded:comment"
                idx += 1
                continue
            if HEADING_RE.match(raw):
                line_status[lineno] = "excluded:heading"
                idx += 1
                continue
            if idx in table_header_idxs:
                line_status[lineno] = "excluded:table_header"
                idx += 1
                continue
            if idx in table_sep_idxs:
                line_status[lineno] = "excluded:table_sep"
                idx += 1
                continue

            if idx in table_data_idxs:
                unit_counter += 1
                sub_unit_count += 1
                uid = f"U{unit_counter:03d}"
                text = raw
                units.append(
                    {
                        "unit_id": uid,
                        "subsection": sub_id,
                        "unit_type": "table_row",
                        "start_line": lineno,
                        "end_line": lineno,
                        "unit_text_sha256": sha256_text(text),
                        "text": text,
                    }
                )
                line_status[lineno] = f"unit:{uid}"
                idx += 1
                continue

            if BULLET_RE.match(raw):
                unit_counter += 1
                sub_unit_count += 1
                uid = f"U{unit_counter:03d}"
                start_l = lineno
                parts = [raw]
                line_status[lineno] = f"unit:{uid}"
                idx += 1
                # Attach indented non-bullet continuation lines
                while (
                    idx < end_idx
                    and lines[idx].strip()
                    and lines[idx].startswith("  ")
                    and not BULLET_RE.match(lines[idx])
                    and not HEADING_RE.match(lines[idx])
                    and not COMMENT_RE.match(lines[idx].strip())
                    and idx not in table_header_idxs
                    and idx not in table_sep_idxs
                    and idx not in table_data_idxs
                    and not BLOCKQUOTE_RE.match(lines[idx])
                ):
                    parts.append(lines[idx].strip())
                    line_status[idx + 1] = f"unit:{uid}"
                    idx += 1
                text = " ".join(parts)
                units.append(
                    {
                        "unit_id": uid,
                        "subsection": sub_id,
                        "unit_type": "bullet",
                        "start_line": start_l,
                        "end_line": idx,
                        "unit_text_sha256": sha256_text(text),
                        "text": text,
                    }
                )
                continue

            if BLOCKQUOTE_RE.match(raw):
                unit_counter += 1
                sub_unit_count += 1
                uid = f"U{unit_counter:03d}"
                start_l = lineno
                parts = [raw]
                line_status[lineno] = f"unit:{uid}"
                idx += 1
                while idx < end_idx and BLOCKQUOTE_RE.match(lines[idx]) and lines[idx].strip():
                    parts.append(lines[idx])
                    line_status[idx + 1] = f"unit:{uid}"
                    idx += 1
                text = " ".join(parts)
                units.append(
                    {
                        "unit_id": uid,
                        "subsection": sub_id,
                        "unit_type": "blockquote",
                        "start_line": start_l,
                        "end_line": idx,
                        "unit_text_sha256": sha256_text(text),
                        "text": text,
                    }
                )
                continue

            # Otherwise: standalone prose paragraph (contiguous non-structural lines)
            unit_counter += 1
            sub_unit_count += 1
            uid = f"U{unit_counter:03d}"
            start_l = lineno
            parts = [raw]
            line_status[lineno] = f"unit:{uid}"
            idx += 1
            while (
                idx < end_idx
                and lines[idx].strip()
                and not BULLET_RE.match(lines[idx])
                and not HEADING_RE.match(lines[idx])
                and not COMMENT_RE.match(lines[idx].strip())
                and not BLOCKQUOTE_RE.match(lines[idx])
                and idx not in table_header_idxs
                and idx not in table_sep_idxs
                and idx not in table_data_idxs
            ):
                parts.append(lines[idx].strip())
                line_status[idx + 1] = f"unit:{uid}"
                idx += 1
            text = " ".join(parts)
            units.append(
                {
                    "unit_id": uid,
                    "subsection": sub_id,
                    "unit_type": "prose",
                    "start_line": start_l,
                    "end_line": idx,
                    "unit_text_sha256": sha256_text(text),
                    "text": text,
                }
            )

        # Fail-closed check: every line in [start_idx+1, end_idx] must be accounted for exactly once
        expected_lines = set(range(start_idx + 1, end_idx + 1))
        assigned_lines = set(line_status.keys())
        if expected_lines != assigned_lines:
            missing = sorted(expected_lines - assigned_lines)
            extra = sorted(assigned_lines - expected_lines)
            raise RuntimeError(f"Line coverage failure in {sub_id}: missing={missing}, extra={extra}")

        coverage_notes.append(
            f"{sub_id} ({heading}): body_lines={start_idx+1}-{end_idx}, units={sub_unit_count}, "
            f"excluded_nonblank={sum(1 for v in line_status.values() if v.startswith('excluded:') and v != 'excluded:blank')}"
        )

    return units, coverage_notes, preamble_lines


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract Section 11 units deterministically.")
    parser.add_argument(
        "--report",
        default="publication/2026-12/TECHNICAL_REPORT.md",
        help="Path to TECHNICAL_REPORT.md",
    )
    parser.add_argument(
        "--out-tsv",
        required=True,
        help="Output TSV path for extracted units",
    )
    parser.add_argument(
        "--coverage-log",
        default=None,
        help="Optional coverage log output path",
    )
    args = parser.parse_args()

    report_path = Path(args.report)
    raw_lines = [ln.rstrip("\r\n") for ln in report_path.read_text(encoding="utf-8").splitlines()]
    units, coverage_notes, preamble_lines = extract_units_from_lines(raw_lines)

    out_path = Path(args.out_tsv)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = ["unit_id", "subsection", "unit_type", "start_line", "end_line", "unit_text_sha256", "text"]
    with out_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        for u in units:
            writer.writerow(u)

    if args.coverage_log:
        cov_path = Path(args.coverage_log)
        cov_path.parent.mkdir(parents=True, exist_ok=True)
        with cov_path.open("w", encoding="utf-8", newline="\n") as f:
            f.write(f"report={args.report}\n")
            f.write(f"total_units={len(units)}\n")
            f.write("subsection_breakdown:\n")
            for note in coverage_notes:
                f.write(f"  {note}\n")
            f.write(f"section11_preamble_nonblank_lines={len(preamble_lines)}\n")
            for plno, ptxt in preamble_lines:
                f.write(f"  L{plno}: {ptxt}\n")
            f.write("extraction_invariant=PASS (0 unassigned, 0 double-assigned)\n")

    print(f"EXTRACTED_UNITS={len(units)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
