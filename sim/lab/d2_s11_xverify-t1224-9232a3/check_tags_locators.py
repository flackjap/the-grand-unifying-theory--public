#!/usr/bin/env python3
"""
Deterministic tag, register-row, cross-reference, file-path, and OD-dependency checker
for Technical Report Section 11 (§§11.1–11.9), task t1224-9232a3.
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path
from typing import Dict, List, Set, Tuple

# Import extract_units from same directory
sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_units import extract_units_from_lines  # noqa: E402

REG_TAG_RE = re.compile(r"\[reg:\s*([^\]]+)\]")
UNREG_TAG_RE = re.compile(r"\[unreg:\s*([^\]]+)\]")
BOLD_KIND_RE = re.compile(r"\*\*\[([A-Z_]+)\]\*\*")
INLINE_ID_RE = re.compile(r"\b((?:B1|B2|B4S|B4K|B6|B6C|B6D|C1A|C1N|E2S|J1R)-\d{2})\b")
SEC_XREF_RE = re.compile(r"§(\d+(?:\.\d+)?[a-z]?)")
OD_RE = re.compile(r"\b(OD-\d{3})\b")
TASK_RE = re.compile(r"\b(t\d{4}-[0-9a-f]{6})\b")
PATH_RE = re.compile(r"`((?:research|data|sim|docs|publication|benchmarks)/[^`\s]+)`")

TARGET_FAMILIES = ("B1", "B2", "B4S", "B4K", "B6", "B6C", "B6D", "C1A", "C1N")


def parse_claims_register(reg_path: Path) -> Dict[str, Dict[str, object]]:
    """Parse main claim table rows ONLY from CLAIMS_REGISTER.md (space-delimited ' | ' cells)."""
    rows: Dict[str, Dict[str, object]] = {}
    lines = reg_path.read_text(encoding="utf-8").splitlines()
    in_main_table = False
    for lineno, line in enumerate(lines, 1):
        if line.startswith("| ID | Claim | Kind | Scope | Source | Status | Reviews / PRs |"):
            in_main_table = True
            continue
        if in_main_table:
            if line.startswith("## ") or (line.strip() == "" and len(rows) > 0):
                break
            if not line.startswith("| ") or line.startswith("|---"):
                continue
            inner = line[2:-2] if line.endswith(" |") else line[2:].rstrip("|").rstrip()
            parts = [p.strip() for p in inner.split(" | ")]
            if len(parts) < 7:
                raise ValueError(f"CLAIMS_REGISTER.md:{lineno} has {len(parts)} columns: {line[:80]}")
            cid = parts[0]
            if not re.match(r"^(?:B1|B2|B4S|B4K|B6|B6C|B6D|C1A|C1N|E2S|J1R)-\d{2}$", cid):
                continue
            rows[cid] = {
                "id": cid,
                "line": lineno,
                "claim": parts[1],
                "kind": parts[2],
                "scope": parts[3],
                "source": parts[4],
                "status": parts[5],
                "reviews": parts[6],
            }
    return rows


def collect_report_sections(report_path: Path) -> Set[str]:
    """Collect all section/subsection numbers present as Markdown headings in TECHNICAL_REPORT.md."""
    secs: Set[str] = set()
    for line in report_path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^#{2,4}\s+(\d+(?:\.\d+)?[a-z]?)\b", line)
        if m:
            secs.add(m.group(1))
    return secs


def main() -> int:
    parser = argparse.ArgumentParser(description="Check Section 11 tags and locators.")
    parser.add_argument("--report", default="publication/2026-12/TECHNICAL_REPORT.md")
    parser.add_argument("--register", default="publication/2026-12/CLAIMS_REGISTER.md")
    parser.add_argument("--out-log", required=True)
    args = parser.parse_args()

    repo_root = Path.cwd()
    report_path = Path(args.report)
    reg_path = Path(args.register)

    reg_rows = parse_claims_register(reg_path)
    report_secs = collect_report_sections(report_path)

    raw_lines = [ln.rstrip("\r\n") for ln in report_path.read_text(encoding="utf-8").splitlines()]
    units, _, preamble_lines = extract_units_from_lines(raw_lines)

    out_lines: List[str] = []
    out_lines.append(f"register_rows_parsed={len(reg_rows)}")
    out_lines.append(f"units_scanned={len(units)}")

    # Check 61 OPEN_QUESTION entries coverage
    expected_oq = sorted(
        cid for cid, r in reg_rows.items()
        if r["kind"] == "OPEN_QUESTION" and cid.split("-")[0] in TARGET_FAMILIES
    )
    out_lines.append(f"register_open_questions_in_target_families={len(expected_oq)}")

    seen_reg_tags = 0
    tag_mismatches: List[str] = []
    cited_oq_ids: Set[str] = set()
    unreg_tags_in_prose: List[Tuple[str, str]] = []
    unreg_rows_in_119: Set[str] = set()
    path_checks: List[str] = []
    xref_checks: List[str] = []
    od_mentions: List[str] = []
    task_mentions: List[str] = []
    inline_untagged_notes: List[str] = []

    for u in units:
        uid = str(u["unit_id"])
        sub = str(u["subsection"])
        lno = int(u["start_line"])
        text = str(u["text"])

        if sub == "11.9" and u["unit_type"] == "table_row":
            cells = [c.strip() for c in text.split("|")[1:-1]]
            if cells:
                unreg_rows_in_119.add(cells[0])

        # Check [reg: ...] tags
        tagged_ids_in_unit: Set[str] = set()
        for m in REG_TAG_RE.finditer(text):
            seen_reg_tags += 1
            raw_tag = m.group(1).strip()
            parts = [p.strip() for p in raw_tag.split(";")]
            if len(parts) != 3:
                tag_mismatches.append(f"{uid} L{lno}: MALFORMED_TAG [{raw_tag}]")
                continue
            cid, kind, status = parts
            tagged_ids_in_unit.add(cid)
            if cid not in reg_rows:
                tag_mismatches.append(f"{uid} L{lno}: MISSING_ID {cid}")
                continue
            r = reg_rows[cid]
            if r["kind"] == "OPEN_QUESTION":
                cited_oq_ids.add(cid)
            diffs = []
            if kind != r["kind"]:
                diffs.append(f"kind report={kind} vs reg={r['kind']}")
            if status != r["status"]:
                diffs.append(f"status report={status} vs reg={r['status']}")
            if diffs:
                tag_mismatches.append(f"{uid} L{lno} ({cid}, reg L{r['line']}): " + "; ".join(diffs))

        # Check inline register IDs not covered by a [reg: ...] tag in same unit
        for m in INLINE_ID_RE.finditer(text):
            iid = m.group(1)
            if iid not in tagged_ids_in_unit and sub != "11.9":
                status_info = f"exists(reg L{reg_rows[iid]['line']}, {reg_rows[iid]['kind']}, {reg_rows[iid]['status']})" if iid in reg_rows else "MISSING"
                inline_untagged_notes.append(f"{uid} L{lno} (§{sub}): inline {iid} without [reg:] tag -> {status_info}")

        # Check [unreg: ...] tags
        for m in UNREG_TAG_RE.finditer(text):
            unreg_tags_in_prose.append((uid, m.group(1).strip()))

        # Check file paths with optional :line
        for m in PATH_RE.finditer(text):
            raw_p = m.group(1)
            # Split optional :line or :line-line
            pm = re.match(r"^([^:]+)(?::(\d+)(?:[–-](\d+))?)?$", raw_p)
            if pm:
                fpath = pm.group(1)
                l1 = int(pm.group(2)) if pm.group(2) else None
                l2 = int(pm.group(3)) if pm.group(3) else None
                full = repo_root / fpath
                if not full.exists():
                    path_checks.append(f"FAIL {uid} L{lno}: path missing `{raw_p}`")
                else:
                    if l1 is not None:
                        nlines = len(full.read_text(encoding="utf-8", errors="replace").splitlines())
                        if l1 < 1 or l1 > nlines or (l2 is not None and l2 > nlines):
                            path_checks.append(f"FAIL {uid} L{lno}: line out of range `{raw_p}` (file has {nlines} lines)")
                        else:
                            path_checks.append(f"OK   {uid} L{lno}: `{raw_p}` (lines={nlines})")
                    else:
                        path_checks.append(f"OK   {uid} L{lno}: `{raw_p}`")

        # Check §x.y cross-references
        for m in SEC_XREF_RE.finditer(text):
            sec = m.group(1)
            if sec in report_secs or sec in {"3", "11"}:
                xref_checks.append(f"OK   {uid} L{lno}: §{sec}")
            else:
                xref_checks.append(f"CHECK {uid} L{lno}: §{sec} (not a TR heading; check if external doc section)")

        for m in OD_RE.finditer(text):
            od_mentions.append(f"{uid} L{lno} (§{sub}): {m.group(1)}")

        for m in TASK_RE.finditer(text):
            task_mentions.append(f"{uid} L{lno} (§{sub}): {m.group(1)}")

    # Also check preamble paths
    for plno, ptxt in preamble_lines:
        for m in PATH_RE.finditer(ptxt):
            raw_p = m.group(1)
            full = repo_root / raw_p.split(":")[0]
            status = "OK  " if full.exists() else "FAIL"
            path_checks.append(f"{status} PREAMBLE L{plno}: `{raw_p}`")

    missing_oq = sorted(set(expected_oq) - cited_oq_ids)
    extra_oq = sorted(cited_oq_ids - set(expected_oq))

    out_lines.append(f"reg_tags_checked={seen_reg_tags}")
    out_lines.append(f"reg_tag_mismatches={len(tag_mismatches)}")
    for tm in tag_mismatches:
        out_lines.append(f"  MISMATCH: {tm}")

    out_lines.append(f"open_questions_covered={len(cited_oq_ids)}/{len(expected_oq)}")
    out_lines.append(f"open_questions_missing={missing_oq}")
    out_lines.append(f"open_questions_extra={extra_oq}")

    prose_unreg_ids = {x[1] for x in unreg_tags_in_prose}
    out_lines.append(f"unreg_tags_in_prose={sorted(prose_unreg_ids)}")
    out_lines.append(f"unreg_rows_in_11_9={sorted(unreg_rows_in_119)}")
    out_lines.append(f"unreg_match={prose_unreg_ids == unreg_rows_in_119}")

    out_lines.append(f"inline_ids_without_reg_tag={len(inline_untagged_notes)}")
    for note in inline_untagged_notes:
        out_lines.append(f"  {note}")

    out_lines.append(f"path_checks={len(path_checks)}")
    for pc in path_checks:
        out_lines.append(f"  {pc}")

    out_lines.append(f"xref_checks={len(xref_checks)}")
    for xc in xref_checks:
        out_lines.append(f"  {xc}")

    out_lines.append(f"od_mentions={len(od_mentions)}")
    for om in od_mentions:
        out_lines.append(f"  {om}")

    out_lines.append(f"task_mentions={len(task_mentions)}")
    for tm in task_mentions:
        out_lines.append(f"  {tm}")

    path_failures = [pc for pc in path_checks if pc.startswith("FAIL")]
    unreg_ok = prose_unreg_ids == unreg_rows_in_119
    all_ok = (
        len(tag_mismatches) == 0
        and len(missing_oq) == 0
        and unreg_ok
        and len(path_failures) == 0
    )
    out_lines.append(f"path_failures={len(path_failures)}")
    out_lines.append(f"CHECK_RESULT={'PASS' if all_ok else 'FAIL'}")

    out_path = Path(args.out_log)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(out_lines) + "\n", encoding="utf-8")
    print("\n".join(out_lines))
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
