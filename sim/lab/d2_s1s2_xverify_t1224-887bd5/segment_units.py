#!/usr/bin/env python3
"""Deterministic fail-closed statement-unit segmenter for TR Section 1 and Section 2 drafts.

Implements the sealed segmentation rule in:
  research/track-d/D2-s1s2-xverify-t1224-887bd5/PREREG.md (§2).
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[3]

DRAFTS = {
    "S1": REPO_ROOT / "research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md",
    "S2": REPO_ROOT / "research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md",
}

RE_HTML_COMMENT = re.compile(r"^<!--.*-->$")
RE_HEADING = re.compile(r"^(#{1,6})\s+(.*)$")
RE_EDITORIAL = re.compile(r"^\*Editorial\b")
RE_TABLE_HEADER = re.compile(r"^\|\s*(Layer|Row)\s*\|")
RE_TABLE_SEP = re.compile(r"^\|[-:\s|]+\|$")
RE_SUBSECTION_NUM = re.compile(r"^(\d+\.\d+)\b")


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def segment_file(path: Path, section: str) -> dict[str, Any]:
    lines = path.read_text(encoding="utf-8").splitlines()
    units: list[dict[str, Any]] = []
    excluded: list[dict[str, Any]] = []
    current_subsection = section

    for lineno, line in enumerate(lines, start=1):
        if line.strip() == "":
            excluded.append({"line": lineno, "reason": "blank"})
            continue
        if RE_HTML_COMMENT.match(line):
            excluded.append({"line": lineno, "reason": "html_comment"})
            continue
        m_head = RE_HEADING.match(line)
        if m_head:
            heading_text = m_head.group(2).strip()
            m_sub = RE_SUBSECTION_NUM.match(heading_text)
            if m_sub:
                current_subsection = f"§{m_sub.group(1)}"
            excluded.append({"line": lineno, "reason": "heading", "text": heading_text})
            continue
        if RE_EDITORIAL.match(line):
            excluded.append({"line": lineno, "reason": "editorial_header"})
            continue
        if RE_TABLE_HEADER.match(line):
            excluded.append({"line": lineno, "reason": "table_header"})
            continue
        if RE_TABLE_SEP.match(line):
            excluded.append({"line": lineno, "reason": "table_separator"})
            continue

        if line.startswith("- "):
            unit_type = "bullet"
        elif line.startswith("|") and line.endswith("|"):
            if current_subsection in ("§1.7", "§2.8"):
                unit_type = "unreg_row"
            else:
                unit_type = "register_row"
        else:
            raise ValueError(
                f"Fail-closed segmentation error: {path}:{lineno} matches neither excluded nor included rules: {line!r}"
            )

        units.append(
            {
                "unit_id": f"{section}-L{lineno:02d}",
                "section": section,
                "subsection": current_subsection,
                "draft_line": lineno,
                "unit_type": unit_type,
                "unit_text_sha256": sha256_text(line),
                "text": line,
            }
        )

    return {
        "section": section,
        "path": str(path.relative_to(REPO_ROOT)),
        "total_lines": len(lines),
        "excluded_count": len(excluded),
        "unit_count": len(units),
        "units": units,
        "excluded": excluded,
    }


def main() -> int:
    as_json = "--json" in sys.argv
    results = {}
    total_units = 0
    for sec, path in DRAFTS.items():
        res = segment_file(path, sec)
        results[sec] = res
        total_units += res["unit_count"]

    if as_json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        for sec, res in results.items():
            by_type: dict[str, int] = {}
            by_sub: dict[str, int] = {}
            for u in res["units"]:
                by_type[u["unit_type"]] = by_type.get(u["unit_type"], 0) + 1
                by_sub[u["subsection"]] = by_sub.get(u["subsection"], 0) + 1
            print(
                f"{sec} ({res['path']}): total_lines={res['total_lines']} "
                f"excluded={res['excluded_count']} units={res['unit_count']} "
                f"by_type={by_type} by_sub={by_sub}"
            )
        print(f"TOTAL_UNITS={total_units}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
