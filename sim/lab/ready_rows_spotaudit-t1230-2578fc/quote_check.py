#!/usr/bin/env python3
"""Machine-check all verbatim quotes and line locators in verdicts.csv.

Checks:
1. sample.csv and verdicts.csv have identical 25 SELECTED units (unit_id, doc,
   row_id, draft_locator, and draft_quote SHA-256 == sentence_sha256).
2. Every verdict is in the pre-registered taxonomy.
3. Every unit has >= 1 draft locator, >= 1 register locator (pointing to
   publication/2026-12/CLAIMS_REGISTER.md), and >= 1 primary locator.
4. For every (path:line, quote) pair across draft, register, and primary
   columns, quote occurs verbatim on the exact 1-indexed line of path.
5. Every DEFECTIVE (ERROR-FOUND or MISSING-PREMISE) or NEEDS-REWORDING unit
   has old_text matching draft_quote verbatim and non-empty proposed_wording
   that is strictly insertion-only relative to old_text (difflib opcodes in
   {'equal', 'insert'}).
6. Every previously_audited == 'yes' unit has a valid existing path:line locator.
7. Every full path:line locator cited in verdicts.csv rationale resolves to an
   existing file and valid line number; optional --report files have every
   inline quoted prose locator (`path:line`: `"quote"`) machine-verified
   verbatim and every full path:line locator checked for file & line-range
   validity.
8. --self-test runs discriminating negative controls (mutated quote and
   non-insertion proposed_wording must both be rejected).
"""

from __future__ import annotations

import argparse
import csv
import difflib
import hashlib
import re
import sys
from pathlib import Path
from typing import Dict, List, Tuple

VALID_VERDICTS = {
    "CONSISTENT",
    "NEEDS-REWORDING",
    "MISSING-PREMISE",
    "ERROR-FOUND",
    "NOT-DETERMINED",
}
DEFECTIVE_OR_REWORD = {"ERROR-FOUND", "MISSING-PREMISE", "NEEDS-REWORDING"}
SEP = " || "
RE_FULL_LOC = re.compile(
    r"(?<![A-Za-z0-9_./-])((?:publication|research|data|sim|docs|benchmarks)/"
    r"[A-Za-z0-9_./-]+\.(?:md|csv|txt|json|py|cpp|sh)):(\d+)"
)
RE_REPORT_QUOTED_LOC = re.compile(
    r"`((?:publication|research|data|sim|docs|benchmarks)/"
    r"[A-Za-z0-9_./-]+\.(?:md|csv|txt|json|py|cpp|sh)):(\d+)`:\s*`{1,2}\"([^\"]+)\"`{1,2}"
)


def is_insertion_only(old_text: str, new_text: str) -> bool:
    sm = difflib.SequenceMatcher(None, old_text, new_text, autojunk=False)
    return all(tag in {"equal", "insert"} for tag, *_ in sm.get_opcodes())


def load_lines_cache() -> Dict[Path, List[str]]:
    return {}


def get_line(cache: Dict[Path, List[str]], path_str: str, line_no: int) -> str:
    p = Path(path_str)
    if not p.is_file():
        raise FileNotFoundError(f"File not found: {path_str}")
    if p not in cache:
        cache[p] = [ln.rstrip("\r\n") for ln in p.read_text(encoding="utf-8").splitlines()]
    lines = cache[p]
    if line_no < 1 or line_no > len(lines):
        raise IndexError(f"Line {line_no} out of range (1..{len(lines)}) for {path_str}")
    return lines[line_no - 1]


def parse_locator(loc: str) -> Tuple[str, int]:
    loc = loc.strip()
    if ":" not in loc:
        raise ValueError(f"Locator missing ':line': {loc!r}")
    path_str, line_str = loc.rsplit(":", 1)
    line_no = int(line_str)
    return path_str.strip(), line_no


def verify_rows(
    sample_rows: List[Dict[str, str]],
    verdict_rows: List[Dict[str, str]],
) -> List[str]:
    errors: List[str] = []
    cache = load_lines_cache()

    selected_sample = [r for r in sample_rows if r["status"] == "SELECTED"]
    if len(selected_sample) != 25:
        errors.append(f"Expected 25 SELECTED rows in sample.csv, got {len(selected_sample)}")
    if len(verdict_rows) != 25:
        errors.append(f"Expected 25 rows in verdicts.csv, got {len(verdict_rows)}")

    sample_by_id = {r["unit_id"]: r for r in selected_sample}
    seen_ids = set()

    for idx, vr in enumerate(verdict_rows, start=2):
        uid = vr["unit_id"].strip()
        seen_ids.add(uid)
        if uid not in sample_by_id:
            errors.append(f"Row {idx}: unknown unit_id {uid!r}")
            continue
        sr = sample_by_id[uid]

        if vr["doc"].strip() != sr["doc"].strip():
            errors.append(f"{uid}: doc mismatch ({vr['doc']} vs {sr['doc']})")
        if vr["row_id"].strip() != sr["row_id"].strip():
            errors.append(f"{uid}: row_id mismatch ({vr['row_id']} vs {sr['row_id']})")

        expected_doc_path = (
            "publication/2026-12/TECHNICAL_REPORT.md"
            if sr["doc"] == "TR"
            else "publication/2026-12/POPULAR_SCIENCE_ARTICLE.md"
        )
        expected_draft_loc = f"{expected_doc_path}:{sr['line']}"
        if vr["draft_locator"].strip() != expected_draft_loc:
            errors.append(
                f"{uid}: draft_locator {vr['draft_locator']!r} != expected {expected_draft_loc!r}"
            )

        draft_quote = vr["draft_quote"]
        dq_sha = hashlib.sha256(draft_quote.encode("utf-8")).hexdigest()
        if dq_sha != sr["sentence_sha256"]:
            errors.append(
                f"{uid}: draft_quote SHA-256 {dq_sha} != sample sentence_sha256 {sr['sentence_sha256']}"
            )

        # Verify draft quote on exact draft line
        try:
            p_str, lno = parse_locator(vr["draft_locator"])
            line_text = get_line(cache, p_str, lno)
            if draft_quote not in line_text:
                errors.append(f"{uid}: draft_quote not found verbatim on {vr['draft_locator']}")
        except Exception as exc:
            errors.append(f"{uid}: draft locator error: {exc}")

        verdict = vr["verdict"].strip()
        if verdict not in VALID_VERDICTS:
            errors.append(f"{uid}: invalid verdict {verdict!r}")

        # Verify register locators & quotes
        reg_locs = [x.strip() for x in vr["register_locators"].split(SEP) if x.strip()]
        reg_quotes = [x for x in vr["register_quotes"].split(SEP) if x != ""]
        if not reg_locs:
            errors.append(f"{uid}: missing register_locators")
        elif len(reg_locs) != len(reg_quotes):
            errors.append(
                f"{uid}: register_locators count ({len(reg_locs)}) != register_quotes count ({len(reg_quotes)})"
            )
        else:
            for rloc, rq in zip(reg_locs, reg_quotes):
                try:
                    p_str, lno = parse_locator(rloc)
                    if p_str != "publication/2026-12/CLAIMS_REGISTER.md":
                        errors.append(f"{uid}: register locator not CLAIMS_REGISTER.md: {rloc}")
                    line_text = get_line(cache, p_str, lno)
                    if rq not in line_text:
                        errors.append(f"{uid}: register quote {rq!r} not verbatim on {rloc}")
                except Exception as exc:
                    errors.append(f"{uid}: register locator error ({rloc}): {exc}")

        # Verify primary locators & quotes
        prim_locs = [x.strip() for x in vr["primary_locators"].split(SEP) if x.strip()]
        prim_quotes = [x for x in vr["primary_quotes"].split(SEP) if x != ""]
        if not prim_locs:
            errors.append(f"{uid}: missing primary_locators")
        elif len(prim_locs) != len(prim_quotes):
            errors.append(
                f"{uid}: primary_locators count ({len(prim_locs)}) != primary_quotes count ({len(prim_quotes)})"
            )
        else:
            for ploc, pq in zip(prim_locs, prim_quotes):
                try:
                    p_str, lno = parse_locator(ploc)
                    line_text = get_line(cache, p_str, lno)
                    if pq not in line_text:
                        errors.append(f"{uid}: primary quote {pq!r} not verbatim on {ploc}")
                except Exception as exc:
                    errors.append(f"{uid}: primary locator error ({ploc}): {exc}")

        # Check previously_audited flag
        pa = vr["previously_audited"].strip()
        if pa not in {"yes", "no", "unknown"}:
            errors.append(f"{uid}: invalid previously_audited {pa!r}")
        if pa == "yes":
            pa_loc = vr["previously_audited_locator"].strip()
            if not pa_loc:
                errors.append(f"{uid}: previously_audited=yes requires locator")
            else:
                try:
                    p_str, lno = parse_locator(pa_loc)
                    _ = get_line(cache, p_str, lno)
                except Exception as exc:
                    errors.append(f"{uid}: previously_audited_locator error ({pa_loc}): {exc}")

        # Check old_text & proposed_wording for DEFECTIVE or NEEDS-REWORDING
        if verdict in DEFECTIVE_OR_REWORD:
            if vr["old_text"] != draft_quote:
                errors.append(f"{uid}: old_text must match draft_quote verbatim for {verdict}")
            if not vr["proposed_wording"].strip():
                errors.append(f"{uid}: proposed_wording required for {verdict}")
            elif not is_insertion_only(vr["old_text"], vr["proposed_wording"]):
                errors.append(f"{uid}: proposed_wording is NOT strictly insertion-only relative to old_text")

        # Check full path:line locators mentioned in rationale exist and are in range
        for m in RE_FULL_LOC.finditer(vr.get("rationale", "")):
            p_str, lno = m.group(1), int(m.group(2))
            try:
                _ = get_line(cache, p_str, lno)
            except Exception as exc:
                errors.append(f"{uid}: rationale locator error ({p_str}:{lno}): {exc}")

    missing = set(sample_by_id) - seen_ids
    if missing:
        errors.append(f"Missing unit_ids in verdicts.csv: {sorted(missing)}")

    return errors


def verify_report_files(report_paths: List[str]) -> Tuple[int, int, List[str]]:
    """Verify inline quoted locators (`path:line`: `\"quote\"`) and full path:line
    line-range validity across prose markdown reports.
    """
    cache = load_lines_cache()
    errors: List[str] = []
    n_quoted = 0
    n_locs = 0
    for rp in report_paths:
        text = Path(rp).read_text(encoding="utf-8")
        for m in RE_REPORT_QUOTED_LOC.finditer(text):
            p_str, lno, quote = m.group(1), int(m.group(2)), m.group(3)
            n_quoted += 1
            try:
                line_text = get_line(cache, p_str, lno)
                if quote not in line_text:
                    errors.append(f"{rp}: quoted locator {p_str}:{lno} missing verbatim quote {quote!r}")
            except Exception as exc:
                errors.append(f"{rp}: quoted locator error ({p_str}:{lno}): {exc}")
        for m in RE_FULL_LOC.finditer(text):
            p_str, lno = m.group(1), int(m.group(2))
            n_locs += 1
            try:
                _ = get_line(cache, p_str, lno)
            except Exception as exc:
                errors.append(f"{rp}: locator error ({p_str}:{lno}): {exc}")
    return n_quoted, n_locs, errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify verbatim quotes and locators in verdicts.csv")
    parser.add_argument(
        "--sample",
        default="data/lab/ready_rows_spotaudit-t1230-2578fc/sample.csv",
    )
    parser.add_argument(
        "--verdicts",
        default="data/lab/ready_rows_spotaudit-t1230-2578fc/verdicts.csv",
    )
    parser.add_argument(
        "--report",
        nargs="*",
        default=[],
        help="Optional markdown report/addendum files to check inline quoted locators and path:line bounds",
    )
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="Run discriminating negative controls (mutated quote and non-insertion wording must be rejected)",
    )
    args = parser.parse_args()

    with Path(args.sample).open("r", encoding="utf-8", newline="") as fh:
        sample_rows = list(csv.DictReader(fh))
    with Path(args.verdicts).open("r", encoding="utf-8", newline="") as fh:
        verdict_rows = list(csv.DictReader(fh))

    errors = verify_rows(sample_rows, verdict_rows)
    n_rep_quoted, n_rep_locs, rep_errors = verify_report_files(args.report)
    errors.extend(rep_errors)
    if errors:
        print(f"QUOTE CHECK FAILED ({len(errors)} error(s)):", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    n_quotes = 0
    for vr in verdict_rows:
        n_quotes += 1  # draft
        n_quotes += len([x for x in vr["register_locators"].split(SEP) if x.strip()])
        n_quotes += len([x for x in vr["primary_locators"].split(SEP) if x.strip()])

    n_wordings = sum(1 for vr in verdict_rows if vr["verdict"].strip() in DEFECTIVE_OR_REWORD)
    print(
        f"QUOTE CHECK PASSED: 25/25 units, {n_quotes}/{n_quotes} structured verbatim line-checked quotes OK; "
        f"{n_wordings}/{n_wordings} proposed wordings strictly insertion-only."
    )
    if args.report:
        print(
            f"REPORT LOCATOR CHECK PASSED: {n_rep_quoted}/{n_rep_quoted} inline quoted prose locators verbatim OK; "
            f"{n_rep_locs}/{n_rep_locs} full path:line references in range."
        )

    if args.self_test:
        mutated = [dict(r) for r in verdict_rows]
        mutated[0]["primary_quotes"] = mutated[0]["primary_quotes"] + " [TAMPERED]"
        neg_errors = verify_rows(sample_rows, mutated)
        if not neg_errors:
            print("SELF-TEST FAILED: mutated quote was NOT rejected!", file=sys.stderr)
            return 1
        mutated_w = [dict(r) for r in verdict_rows]
        for r in mutated_w:
            if r["verdict"].strip() in DEFECTIVE_OR_REWORD:
                r["proposed_wording"] = r["old_text"][1:]  # delete first char
                break
        neg_w_errors = verify_rows(sample_rows, mutated_w)
        if not neg_w_errors:
            print("SELF-TEST FAILED: non-insertion proposed_wording was NOT rejected!", file=sys.stderr)
            return 1
        print(
            f"SELF-TEST PASSED: mutated primary quote rejected ({len(neg_errors)} error) "
            f"and non-insertion wording rejected ({len(neg_w_errors)} error)."
        )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
