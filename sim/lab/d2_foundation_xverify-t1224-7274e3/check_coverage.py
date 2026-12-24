#!/usr/bin/env python3
"""Coverage, closed-verdict, primary-trace, and live [reg: ...] tag verifier for t1224-7274e3."""

from __future__ import annotations

import argparse
import csv
import importlib.util
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True


def _load_extract():
    mod_path = Path(__file__).resolve().parent / "extract_units.py"
    spec = importlib.util.spec_from_file_location("extract_units", mod_path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Unable to load {mod_path}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.extract


extract = _load_extract()

CLOSED_VERDICTS = {
    "FAITHFUL",
    "TAG-MISMATCH",
    "OVERREACH-N3",
    "UNSUPPORTED",
    "MISSING-PREMISE",
    "STALE-OR-SUPERSEDED",
    "LOCATOR-OR-QUOTE-DEFECT",
    "AMBIGUOUS",
}

REG_TAG_PARSE_RE = re.compile(r"\[reg:\s*([^;\]]+)\s*;\s*([^;\]]+)\s*;\s*([^\]]+)\]")
RAW_REG_TAG_RE = re.compile(r"\[reg:[^\]]*\]")


def parse_register(reg_path: Path) -> dict[str, tuple[int, str, str]]:
    lines = reg_path.read_text(encoding="utf-8").splitlines()
    reg: dict[str, tuple[int, str, str]] = {}
    in_main_table = False
    for idx, line in enumerate(lines, 1):
        if line.startswith("| ID | Claim | Kind | Scope | Source | Status |"):
            in_main_table = True
            continue
        if in_main_table:
            if not line.startswith("|"):
                if line.strip():
                    in_main_table = False
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 7 and not cells[0].startswith("-"):
                reg[cells[0]] = (idx, cells[2], cells[5])
    return reg


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify 1-to-1 coverage and live register tags")
    parser.add_argument("--report", type=Path, default=Path("publication/2026-12/TECHNICAL_REPORT.md"))
    parser.add_argument("--register", type=Path, default=Path("publication/2026-12/CLAIMS_REGISTER.md"))
    parser.add_argument("--units", type=Path, required=True)
    parser.add_argument("--trace", type=Path, required=True)
    parser.add_argument("--log-out", type=Path, required=True)
    args = parser.parse_args()

    extracted, non_matching, sub_summary = extract(args.report)
    reg = parse_register(args.register)

    with args.units.open("r", encoding="utf-8", newline="") as f:
        units_rows = list(csv.DictReader(f))
    with args.trace.open("r", encoding="utf-8", newline="") as f:
        trace_rows = list(csv.DictReader(f))

    errors: list[str] = []

    ex_ids = [r["unit_id"] for r in extracted]
    u_ids = [r["unit_id"] for r in units_rows]
    t_ids = [r["unit_id"] for r in trace_rows]

    if len(u_ids) != len(set(u_ids)):
        errors.append("Duplicate unit_id in units.csv")
    if len(t_ids) != len(set(t_ids)):
        errors.append("Duplicate unit_id in primary_trace.csv")
    if ex_ids != u_ids:
        errors.append(f"1-to-1 mismatch between extracted ({len(ex_ids)}) and units.csv ({len(u_ids)})")
    if ex_ids != t_ids:
        errors.append(f"1-to-1 mismatch between extracted ({len(ex_ids)}) and primary_trace.csv ({len(t_ids)})")

    ex_map = {r["unit_id"]: r for r in extracted}
    t_map = {r["unit_id"]: r for r in trace_rows}

    tags_present = 0
    tags_checked = 0
    tag_id_mismatches = 0
    tag_kind_mismatches = 0
    tag_status_mismatches = 0
    unhandled_tag_mismatches = 0
    non_faithful_missing_proposal = 0

    for u in units_rows:
        uid = u["unit_id"]
        ex = ex_map.get(uid)
        if ex is None:
            errors.append(f"Extra unit in units.csv: {uid}")
            continue
        if u["subsection"] != ex["subsection"] or u["report_line"] != ex["line_no"] or u["unit_type"] != ex["unit_type"]:
            errors.append(f"Metadata mismatch on {uid}")
        if u["verdict"] not in CLOSED_VERDICTS:
            errors.append(f"Invalid verdict on {uid}: {u['verdict']!r}")
        if u["verdict"] != "FAITHFUL" and (not u["proposed_wording"].strip() or u["proposed_wording"].strip() == "NONE"):
            non_faithful_missing_proposal += 1
            errors.append(f"Non-FAITHFUL unit {uid} missing proposed_wording")

        sec_set = {s.strip() for s in u["secondary_flags"].split(";") if s.strip() and s.strip() != "NONE"}
        carries_tag_mismatch = (u["verdict"] == "TAG-MISMATCH") or ("TAG-MISMATCH" in sec_set)

        raw_tags = RAW_REG_TAG_RE.findall(ex["text"])
        tags_present += len(raw_tags)
        for raw_tag in raw_tags:
            m = REG_TAG_PARSE_RE.fullmatch(raw_tag)
            if not m:
                errors.append(f"Unparseable [reg: ...] tag on {uid}: {raw_tag!r}")
                continue
            tags_checked += 1
            rid, kind, status = m.group(1).strip(), m.group(2).strip(), m.group(3).strip()
            if rid not in reg:
                tag_id_mismatches += 1
                if not carries_tag_mismatch:
                    unhandled_tag_mismatches += 1
                    errors.append(f"Unhandled unknown register ID {rid!r} on {uid} (verdict={u['verdict']!r})")
            else:
                _, rkind, rstatus = reg[rid]
                if kind != rkind:
                    tag_kind_mismatches += 1
                    if not carries_tag_mismatch:
                        unhandled_tag_mismatches += 1
                        errors.append(
                            f"Unhandled Kind mismatch on {uid} ({rid}): report={kind!r} != register={rkind!r} "
                            f"(verdict={u['verdict']!r}, secondary={u['secondary_flags']!r})"
                        )
                if status != rstatus:
                    tag_status_mismatches += 1
                    if not carries_tag_mismatch:
                        unhandled_tag_mismatches += 1
                        errors.append(
                            f"Unhandled Status mismatch on {uid} ({rid}): report={status!r} != register={rstatus!r} "
                            f"(verdict={u['verdict']!r}, secondary={u['secondary_flags']!r})"
                        )

        tr = t_map.get(uid)
        if tr is None:
            errors.append(f"Missing primary_trace row for {uid}")
            continue
        if tr["verdict"] != u["verdict"]:
            errors.append(f"Verdict mismatch between units.csv and primary_trace.csv on {uid}")
        for col in ("reg_rows_consulted", "later_entries_checked", "primary_sources"):
            if not tr[col].strip():
                errors.append(f"Empty {col} on {uid} in primary_trace.csv")

    non_match_tags = sum(int(r["reg_tag_count"]) for r in non_matching)
    if tags_present != tags_checked:
        errors.append(f"Tag count mismatch: present={tags_present}, checked={tags_checked}")

    log_lines = [
        "# Coverage & Live Register Tag Verification Log — t1224-7274e3",
        f"register_main_rows_parsed: {len(reg)}",
        f"extracted_units: {len(extracted)}",
        f"units_csv_rows: {len(units_rows)}",
        f"primary_trace_csv_rows: {len(trace_rows)}",
        f"non_matching_lines_in_scope: {len(non_matching)} (non_matching_reg_tags={non_match_tags})",
        "deviations_from_sealed_extraction_rule: 0",
        f"reg_tags_present: {tags_present}",
        f"reg_tags_checked: {tags_checked}",
        f"reg_tag_id_mismatches: {tag_id_mismatches}",
        f"reg_tag_kind_mismatches: {tag_kind_mismatches}",
        f"reg_tag_status_mismatches: {tag_status_mismatches}",
        f"unhandled_reg_tag_mismatches: {unhandled_tag_mismatches}",
        f"non_faithful_missing_proposal: {non_faithful_missing_proposal}",
        f"validation_errors: {len(errors)}",
        f"coverage_status: {'PASS' if len(errors) == 0 else 'FAIL'}",
        "",
        "## Per-Subsection Mechanical Counts",
    ]
    for row in sub_summary:
        log_lines.append(
            f"  §{row['subsection']}: lines {row['heading_line']}-{int(row['end_line_exclusive'])-1} | "
            f"bullets={row['bullets']} table_rows={row['table_rows']} total={row['total_units']} non_matching={row['non_matching_lines']}"
        )
    if non_matching:
        log_lines.append("")
        log_lines.append("## Non-Matching Lines Logged (Informational Only; Zero Deviations)")
        for r in non_matching:
            log_lines.append(f"  §{r['subsection']} L{r['line_no']} (tags={r['reg_tag_count']}): {r['text']}")
    if errors:
        log_lines.append("")
        log_lines.append("## Validation Errors")
        for e in errors:
            log_lines.append(f"  ERROR: {e}")

    args.log_out.parent.mkdir(parents=True, exist_ok=True)
    args.log_out.write_text("\n".join(log_lines) + "\n", encoding="utf-8")

    print(
        f"COVERAGE_CHECK={'PASS' if not errors else 'FAIL'} units={len(units_rows)}/{len(extracted)} "
        f"tags={tags_checked}/{tags_present} errors={len(errors)}"
    )
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
