#!/usr/bin/env python3
"""Automated primary-source and negative-control check harness for TR Section 1 and Section 2 drafts.

Implements the automated checks specified in:
  research/track-d/D2-s1s2-xverify-t1224-887bd5/PREREG.md (§3, §4, §6).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
from segment_units import REPO_ROOT, DRAFTS, segment_file

REGISTER_PATH = REPO_ROOT / "publication/2026-12/CLAIMS_REGISTER.md"
REFERENCES_PATH = REPO_ROOT / "publication/2026-12/REFERENCES.md"

VALID_KINDS = {
    "ESTABLISHED",
    "MODEL_ASSUMPTION",
    "DERIVATION",
    "CONDITIONAL_CONSTRUCTION",
    "NUMERICAL_OBSERVATION",
    "HYPOTHESIS",
    "OPEN_QUESTION",
}

VALID_ROLES = {
    "IMPOSED",
    "INHERITED",
    "COMPUTATIONAL",
    "DERIVED",
    "EMPIRICAL",
    "UNKNOWN / NOT ESTABLISHED",
    "NOT APPLICABLE",
}

VERDICT_PRIORITY = [
    "OVERREACH-N3",
    "ROLE-MISCLASSIFIED",
    "TAG-MISMATCH",
    "LOCATOR-OR-QUOTE-DEFECT",
    "UNSUPPORTED",
    "AMBIGUOUS",
    "FAITHFUL",
]

RE_WHITE_QUOTE = re.compile(r"⟦([^⟧]+)⟧\[loc:\s*([^:\]]+):(\d+)\]")
RE_REG_TAG = re.compile(r"\[reg:\s*([A-Z0-9]+-\d+);\s*([^;\]]+);\s*([^\]]+)\]")
RE_UNREG_TAG = re.compile(r"\[unreg:\s*(U[12]-\d+)\]")
RE_BOLD_KIND = re.compile(r"\*\*\[([A-Z_]+)\]\*\*")
RE_PATH_LINE = re.compile(
    r"`((?:docs|publication|research|sim|data)/[^`:\s]+):(\d+)(?:[–-](\d+))?`"
)
RE_INLINE_PATH_QUOTE = re.compile(
    r"`((?:docs|publication|research|sim|data)/[^`:\s]+):(\d+)`[^.\n]{0,80}?\"([^\"]{8,})\""
)
RE_REG_LINE_ID = re.compile(
    r"(?:`publication/2026-12/CLAIMS_REGISTER\.md:(\d+)`|(?<!\w):(\d+)),\s*((?:B1|B2|B4S|B4K|B6|B6C|B6D|C1A|C1N|E2S|J1R)-\d{2})\b"
)
RE_REF_KEY = re.compile(r"key `([A-Za-z0-9_]+)` in `REFERENCES\.md`")
RE_INLINE_REG_ID = re.compile(r"\b((?:B1|B2|B4S|B4K|B6|B6C|B6D|C1A|C1N|E2S|J1R)-\d{2})\b")
RE_BACKTICK_TOKEN = re.compile(r"`([^`]+)`")

# Un-negated N3 overreach patterns (for C5-N3-SCOPE automated screening + NC4)
RE_OVERREACH_HYP = re.compile(
    r"(foundational\s+(?:Dynamic-Space\s+)?[Hh]ypothesis|Dynamic-Space\s+Hypothesis|matter\s+(?:cannot|must)\s+be\s+a\s+localized\s+excitation\s+of\s+space)"
)
RE_OVERREACH_CLAIM = re.compile(
    r"\b(is\s+refuted|is\s+disproved|is\s+falsified|is\s+proved|is\s+confirmed|is\s+ruled\s+out|rules\s+out\s+the\s+foundational|refutes\s+the\s+foundational|disproves\s+the\s+foundational|proves\s+the\s+foundational|matter\s+cannot\s+be\s+a\s+localized\s+excitation)\b",
    re.IGNORECASE,
)
RE_NEGATED_GUARD = re.compile(
    r"\b(do\s+not\s+support|give\s+no\s+ground\s+to\s+reject|say\s+nothing\s+about|says\s+nothing\s+about|not\s+a\s+statement\s+about|not\s+shown\s+to\s+cover|cannot\s+be\s+drawn|neither\s+shown|do\s+not\s+make\s+the\s+foundational|does\s+not\s+exclude)\b",
    re.IGNORECASE,
)


def parse_claims_register(path: Path = REGISTER_PATH) -> dict[str, dict[str, Any]]:
    entries: dict[str, dict[str, Any]] = {}
    lines = path.read_text(encoding="utf-8").splitlines()
    in_main_table = False
    for lineno, line in enumerate(lines, start=1):
        if line.startswith("| ID | Claim | Kind | Scope | Source | Status | Reviews / PRs |"):
            in_main_table = True
            continue
        if in_main_table:
            if not line.startswith("|"):
                in_main_table = False
                continue
            if re.match(r"^\|[-:\s|]+\|$", line):
                continue
            inner = line[1:-1]
            parts = [p.strip() for p in inner.split(" | ")]
            if len(parts) != 7:
                raise ValueError(
                    f"Failed to parse main register row at line {lineno} ({len(parts)} cols): {line[:80]!r}"
                )
            cid = parts[0]
            entries[cid] = {
                "id": cid,
                "claim": parts[1],
                "kind": parts[2],
                "scope": parts[3],
                "source": parts[4],
                "status": parts[5],
                "reviews_prs": parts[6],
                "line": lineno,
            }
    return entries


def parse_reference_keys(path: Path = REFERENCES_PATH) -> set[str]:
    keys: set[str] = set()
    if not path.exists():
        return keys
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\|?\s*`?([A-Za-z][A-Za-z0-9_-]+)`?\s*\|", line)
        if m:
            keys.add(m.group(1))
        m2 = re.match(r"^###\s+`?([A-Za-z][A-Za-z0-9_-]+)`?", line)
        if m2:
            keys.add(m2.group(1))
        for m3 in re.finditer(r"\*\*`([A-Za-z][A-Za-z0-9_-]+)`\*\*", line):
            keys.add(m3.group(1))
    return keys


def collect_unreg_ids(units: list[dict[str, Any]]) -> set[str]:
    ids: set[str] = set()
    for u in units:
        if u["unit_type"] == "unreg_row":
            parts = [p.strip() for p in u["text"].split("|")[1:-1]]
            if parts:
                ids.add(parts[0])
    return ids


def _read_lines_cached(cache: dict[Path, list[str]], rel_path: str) -> list[str] | None:
    p = REPO_ROOT / rel_path
    if p not in cache:
        if not p.exists():
            return None
        cache[p] = p.read_text(encoding="utf-8").splitlines()
    return cache[p]


def run_automated_checks(
    s1_path: Path | None = None,
    s2_path: Path | None = None,
) -> dict[str, Any]:
    targets = {
        "S1": s1_path or DRAFTS["S1"],
        "S2": s2_path or DRAFTS["S2"],
    }
    register = parse_claims_register()
    ref_keys = parse_reference_keys()
    file_cache: dict[Path, list[str]] = {}

    summary = {
        "register_entries_loaded": len(register),
        "sections": {},
        "counts": {
            "units_total": 0,
            "quotes_present": 0,
            "quotes_checked": 0,
            "quotes_failed": 0,
            "reg_tags_present": 0,
            "reg_tags_checked": 0,
            "reg_tags_failed": 0,
            "unreg_tags_present": 0,
            "unreg_tags_checked": 0,
            "unreg_tags_failed": 0,
            "role_rows_present": 0,
            "role_rows_checked": 0,
            "role_rows_failed": 0,
            "overreach_flags": 0,
            "xref_failed": 0,
        },
        "findings": [],
    }

    for sec, path in targets.items():
        seg = segment_file(path, sec)
        unreg_defined = collect_unreg_ids(seg["units"])
        sec_units_out = []
        summary["counts"]["units_total"] += seg["unit_count"]

        for u in seg["units"]:
            text = u["text"]
            uid = u["unit_id"]
            unit_failures: list[dict[str, str]] = []
            applied = ["C5-N3-SCOPE", "C7-SUBSTANCE"]

            # C1-QUOTE-LOC: white-bracket verbatim quotes
            wquotes = list(RE_WHITE_QUOTE.finditer(text))
            path_locs = list(RE_PATH_LINE.finditer(text))
            if wquotes or path_locs:
                applied.append("C1-QUOTE-LOC")

            for m in wquotes:
                summary["counts"]["quotes_present"] += 1
                summary["counts"]["quotes_checked"] += 1
                qtext, rel_path, lineno_s = m.group(1), m.group(2), m.group(3)
                lineno = int(lineno_s)
                lines = _read_lines_cached(file_cache, rel_path)
                if lines is None:
                    summary["counts"]["quotes_failed"] += 1
                    unit_failures.append(
                        {
                            "check": "C1-QUOTE-LOC",
                            "verdict": "LOCATOR-OR-QUOTE-DEFECT",
                            "locator": f"{rel_path}:{lineno}",
                            "detail": f"File not found: {rel_path}",
                        }
                    )
                elif lineno < 1 or lineno > len(lines):
                    summary["counts"]["quotes_failed"] += 1
                    unit_failures.append(
                        {
                            "check": "C1-QUOTE-LOC",
                            "verdict": "LOCATOR-OR-QUOTE-DEFECT",
                            "locator": f"{rel_path}:{lineno}",
                            "detail": f"Line {lineno} out of range (1..{len(lines)})",
                        }
                    )
                elif qtext not in lines[lineno - 1]:
                    summary["counts"]["quotes_failed"] += 1
                    unit_failures.append(
                        {
                            "check": "C1-QUOTE-LOC",
                            "verdict": "LOCATOR-OR-QUOTE-DEFECT",
                            "locator": f"{rel_path}:{lineno}",
                            "detail": f"Quote not verbatim on line {lineno}: {qtext!r}",
                        }
                    )

            for m in path_locs:
                rel_path, l1_s, l2_s = m.group(1), m.group(2), m.group(3)
                l1 = int(l1_s)
                l2 = int(l2_s) if l2_s else l1
                lines = _read_lines_cached(file_cache, rel_path)
                if lines is None:
                    summary["counts"]["xref_failed"] += 1
                    unit_failures.append(
                        {
                            "check": "C1-QUOTE-LOC",
                            "verdict": "LOCATOR-OR-QUOTE-DEFECT",
                            "locator": f"{rel_path}:{l1}",
                            "detail": f"Referenced file not found: {rel_path}",
                        }
                    )
                elif l1 < 1 or l2 > len(lines) or l1 > l2:
                    summary["counts"]["xref_failed"] += 1
                    unit_failures.append(
                        {
                            "check": "C1-QUOTE-LOC",
                            "verdict": "LOCATOR-OR-QUOTE-DEFECT",
                            "locator": f"{rel_path}:{l1}",
                            "detail": f"Referenced line(s) {l1}..{l2} out of range (1..{len(lines)})",
                        }
                    )

            # Inline path:line paired with quoted excerpt (e.g., S2 §2.7)
            for m in RE_INLINE_PATH_QUOTE.finditer(text):
                rel_path, lineno_s, qtext = m.group(1), m.group(2), m.group(3)
                lineno = int(lineno_s)
                lines = _read_lines_cached(file_cache, rel_path)
                if lines is not None and 1 <= lineno <= len(lines):
                    if qtext not in lines[lineno - 1]:
                        unit_failures.append(
                            {
                                "check": "C1-QUOTE-LOC",
                                "verdict": "LOCATOR-OR-QUOTE-DEFECT",
                                "locator": f"{rel_path}:{lineno}",
                                "detail": f"Inline quoted excerpt not on line {lineno}: {qtext!r}",
                            }
                        )

            # Inline CLAIMS_REGISTER.md:line paired with entry ID
            if "CLAIMS_REGISTER.md:" in text:
                for m in RE_REG_LINE_ID.finditer(text):
                    lineno = int(m.group(1) or m.group(2))
                    cid = m.group(3)
                    entry = register.get(cid)
                    if entry is not None and entry["line"] != lineno:
                        unit_failures.append(
                            {
                                "check": "C1-QUOTE-LOC",
                                "verdict": "LOCATOR-OR-QUOTE-DEFECT",
                                "locator": f"publication/2026-12/CLAIMS_REGISTER.md:{entry['line']}",
                                "detail": (
                                    f"Locator cites CLAIMS_REGISTER.md:{lineno} for {cid}, "
                                    f"but {cid} is on line {entry['line']}"
                                ),
                            }
                        )

            # C2-TRANSLATION marker
            if "[author's translation:" in text:
                applied.append("C2-TRANSLATION")

            # C3-REG-TAG: [reg: ID; KIND; STATUS] and [unreg: ...] and inline IDs
            reg_tags = list(RE_REG_TAG.finditer(text))
            unreg_tags = list(RE_UNREG_TAG.finditer(text))
            inline_ids = set(RE_INLINE_REG_ID.findall(text))
            if reg_tags or unreg_tags or inline_ids:
                applied.append("C3-REG-TAG")

            cited_reg_entries = []
            for m in reg_tags:
                summary["counts"]["reg_tags_present"] += 1
                summary["counts"]["reg_tags_checked"] += 1
                cid, kind, status = m.group(1).strip(), m.group(2).strip(), m.group(3).strip()
                entry = register.get(cid)
                if entry is None:
                    summary["counts"]["reg_tags_failed"] += 1
                    unit_failures.append(
                        {
                            "check": "C3-REG-TAG",
                            "verdict": "TAG-MISMATCH",
                            "locator": f"publication/2026-12/CLAIMS_REGISTER.md ({cid} missing)",
                            "detail": f"Register ID {cid} does not exist in live CLAIMS_REGISTER.md",
                        }
                    )
                else:
                    cited_reg_entries.append(entry)
                    if kind != entry["kind"] or status != entry["status"]:
                        summary["counts"]["reg_tags_failed"] += 1
                        unit_failures.append(
                            {
                                "check": "C3-REG-TAG",
                                "verdict": "TAG-MISMATCH",
                                "locator": f"publication/2026-12/CLAIMS_REGISTER.md:{entry['line']}",
                                "detail": (
                                    f"Tag for {cid} says ({kind}; {status}), "
                                    f"live register says ({entry['kind']}; {entry['status']})"
                                ),
                            }
                        )

            for m in unreg_tags:
                summary["counts"]["unreg_tags_present"] += 1
                summary["counts"]["unreg_tags_checked"] += 1
                urid = m.group(1)
                if urid not in unreg_defined:
                    summary["counts"]["unreg_tags_failed"] += 1
                    unit_failures.append(
                        {
                            "check": "C3-REG-TAG",
                            "verdict": "TAG-MISMATCH",
                            "locator": f"{sec} unregistered table ({urid} missing)",
                            "detail": f"Unregistered tag {urid} not defined in section table",
                        }
                    )

            for cid in sorted(inline_ids):
                if cid not in register:
                    summary["counts"]["reg_tags_failed"] += 1
                    unit_failures.append(
                        {
                            "check": "C3-REG-TAG",
                            "verdict": "TAG-MISMATCH",
                            "locator": f"publication/2026-12/CLAIMS_REGISTER.md ({cid} missing)",
                            "detail": f"Inline register ID {cid} not found in live CLAIMS_REGISTER.md",
                        }
                    )

            # Bold kind check on bullets and register rows
            if u["unit_type"] in ("bullet", "register_row"):
                bk = RE_BOLD_KIND.findall(text)
                if len(bk) != 1 or bk[0] not in VALID_KINDS:
                    unit_failures.append(
                        {
                            "check": "C3-REG-TAG",
                            "verdict": "TAG-MISMATCH",
                            "locator": f"{sec}:{u['draft_line']}",
                            "detail": f"Invalid or missing single bold classification label: {bk}",
                        }
                    )

            # C4-ROLE: check Role(s) column of register rows in S2 §2.2–§2.6
            if u["unit_type"] == "register_row":
                applied.append("C4-ROLE")
                summary["counts"]["role_rows_present"] += 1
                summary["counts"]["role_rows_checked"] += 1
                cols = [c.strip() for c in text.split("|")[1:-1]]
                if len(cols) == 4:
                    layer, content, role_cell, source_cell = cols
                    role_tokens = RE_BACKTICK_TOKEN.findall(role_cell)
                    if role_cell != "—":
                        if not role_tokens:
                            summary["counts"]["role_rows_failed"] += 1
                            unit_failures.append(
                                {
                                    "check": "C4-ROLE",
                                    "verdict": "ROLE-MISCLASSIFIED",
                                    "locator": f"docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md:36-46",
                                    "detail": f"No valid backticked §2.1 role token in Role(s) cell: {role_cell!r}",
                                }
                            )
                        for rt in role_tokens:
                            if rt not in VALID_ROLES:
                                summary["counts"]["role_rows_failed"] += 1
                                unit_failures.append(
                                    {
                                        "check": "C4-ROLE",
                                        "verdict": "ROLE-MISCLASSIFIED",
                                        "locator": "docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md:36-46",
                                        "detail": f"Role token {rt!r} not in §2.1 vocabulary",
                                    }
                                )
                        # Cross-check against cited MODEL_ASSUMPTION entries
                        for entry in cited_reg_entries:
                            if entry["kind"] == "MODEL_ASSUMPTION" and "DERIVED" in role_tokens:
                                summary["counts"]["role_rows_failed"] += 1
                                unit_failures.append(
                                    {
                                        "check": "C4-ROLE",
                                        "verdict": "ROLE-MISCLASSIFIED",
                                        "locator": f"publication/2026-12/CLAIMS_REGISTER.md:{entry['line']}",
                                        "detail": (
                                            f"Row cites MODEL_ASSUMPTION {entry['id']} "
                                            f"but assigns role DERIVED ({role_cell!r})"
                                        ),
                                    }
                                )
                            if (
                                entry["kind"] == "MODEL_ASSUMPTION"
                                and u["subsection"] == "§2.5"
                                and "COMPUTATIONAL" not in role_tokens
                            ):
                                summary["counts"]["role_rows_failed"] += 1
                                unit_failures.append(
                                    {
                                        "check": "C4-ROLE",
                                        "verdict": "ROLE-MISCLASSIFIED",
                                        "locator": f"publication/2026-12/CLAIMS_REGISTER.md:{entry['line']}",
                                        "detail": f"CL4 computational row {entry['id']} missing COMPUTATIONAL role ({role_cell!r})",
                                    }
                                )

            # C5-N3-SCOPE: automated overreach check
            if RE_OVERREACH_HYP.search(text) and RE_OVERREACH_CLAIM.search(text):
                if not RE_NEGATED_GUARD.search(text):
                    summary["counts"]["overreach_flags"] += 1
                    unit_failures.append(
                        {
                            "check": "C5-N3-SCOPE",
                            "verdict": "OVERREACH-N3",
                            "locator": "docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md:16",
                            "detail": "Un-negated generalization of model result/failure to the foundational hypothesis",
                        }
                    )

            # C6-XREF: REFERENCES.md keys and backticked repo paths
            ref_matches = list(RE_REF_KEY.finditer(text))
            has_sec_ref = bool(re.search(r"§\d+(?:\.\d+)?", text))
            if ref_matches or has_sec_ref or unreg_tags or path_locs:
                applied.append("C6-XREF")
            for m in ref_matches:
                rk = m.group(1)
                if rk not in ref_keys:
                    summary["counts"]["xref_failed"] += 1
                    unit_failures.append(
                        {
                            "check": "C6-XREF",
                            "verdict": "LOCATOR-OR-QUOTE-DEFECT",
                            "locator": f"publication/2026-12/REFERENCES.md ({rk} missing)",
                            "detail": f"Citation key {rk} not found in publication/2026-12/REFERENCES.md",
                        }
                    )

            # Determine highest-priority automated verdict if any failures occurred
            auto_verdict = "FAITHFUL"
            if unit_failures:
                verdict_set = {f["verdict"] for f in unit_failures}
                for v in VERDICT_PRIORITY:
                    if v in verdict_set:
                        auto_verdict = v
                        break
                summary["findings"].append(
                    {
                        "unit_id": uid,
                        "section": sec,
                        "draft_line": u["draft_line"],
                        "auto_verdict": auto_verdict,
                        "failures": unit_failures,
                    }
                )

            sec_units_out.append(
                {
                    "unit_id": uid,
                    "draft_line": u["draft_line"],
                    "subsection": u["subsection"],
                    "unit_type": u["unit_type"],
                    "unit_text_sha256": u["unit_text_sha256"],
                    "checks_applied": sorted(set(applied)),
                    "auto_verdict": auto_verdict,
                    "failures": unit_failures,
                }
            )

        summary["sections"][sec] = {
            "path": str(path),
            "unit_count": seg["unit_count"],
            "units": sec_units_out,
        }

    return summary


def main() -> int:
    parser = argparse.ArgumentParser(description="Run automated checks on TR S1 and S2 drafts.")
    parser.add_argument("--s1", type=Path, default=None, help="Override path for SECTION1_DRAFT.md")
    parser.add_argument("--s2", type=Path, default=None, help="Override path for SECTION2_DRAFT.md")
    parser.add_argument("--json", action="store_true", help="Output full JSON report")
    args = parser.parse_args()

    res = run_automated_checks(args.s1, args.s2)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        c = res["counts"]
        print(f"REGISTER_ENTRIES={res['register_entries_loaded']}")
        print(
            f"UNITS={c['units_total']} QUOTES={c['quotes_checked']}/{c['quotes_present']}(fail={c['quotes_failed']}) "
            f"REG_TAGS={c['reg_tags_checked']}/{c['reg_tags_present']}(fail={c['reg_tags_failed']}) "
            f"UNREG_TAGS={c['unreg_tags_checked']}/{c['unreg_tags_present']}(fail={c['unreg_tags_failed']}) "
            f"ROLE_ROWS={c['role_rows_checked']}/{c['role_rows_present']}(fail={c['role_rows_failed']}) "
            f"OVERREACH_FLAGS={c['overreach_flags']} XREF_FAIL={c['xref_failed']}"
        )
        print(f"AUTOMATED_FINDINGS={len(res['findings'])}")
        for f in res["findings"]:
            print(f"  {f['unit_id']} (line {f['draft_line']}): {f['auto_verdict']} -> {f['failures']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
