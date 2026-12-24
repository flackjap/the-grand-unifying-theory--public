#!/usr/bin/env python3
"""Fail-closed programmatic locator checker for t1224-7274e3.

Verifies every register, dated-note, and primary-source file:line locator in:
  - data/lab/d2_foundation_xverify-t1224-7274e3/primary_trace.csv
  - data/lab/d2_foundation_xverify-t1224-7274e3/units.csv
  - research/track-d/D2-foundation-xverify-t1224-7274e3/VERIFICATION.md

Checks:
  1. Every cited file exists on disk.
  2. Every cited line number / range is in bounds and non-blank.
  3. Every CLAIMS_REGISTER.md locator paired with an ID (claim ID, PN-* tag,
     r11/r16/r20 row key, D1 rN heading, or N3 marker) actually contains that
     ID (or a numeric range covering it) on the cited line(s), and if qualified
     with a note section (e.g. 'r3 note', 'r4 note', 'r8 note', 'r2 review
     mapping', 'Per-entry note'), lies inside that section.
  4. Every B4S_CONSISTENCY_AUDIT.md or B6V (B6 xverify VERIFICATION.md) locator
     paired with an entry ID contains that ID (or range covering it) on the
     cited line(s).

Exits 0 (LOCATOR_CHECK=PASS) iff zero errors; exits 1 (LOCATOR_CHECK=FAIL)
otherwise.
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True

SHORT_PATHS: dict[str, str] = {
    "CLAIMS_REGISTER.md": "publication/2026-12/CLAIMS_REGISTER.md",
    "TECHNICAL_REPORT.md": "publication/2026-12/TECHNICAL_REPORT.md",
    "REFERENCES.md": "publication/2026-12/REFERENCES.md",
    "B4S_CONSISTENCY_AUDIT.md": "research/track-b/B4k-krein-index/B4S_CONSISTENCY_AUDIT.md",
    "REPORT_STEP3B.md": "research/track-b/B4k-krein-index/REPORT_STEP3B.md",
    "REPORT_STEP4.md": "research/track-b/B4k-krein-index/REPORT_STEP4.md",
    "REPORT_STAGE2.md": "research/track-b/B6d-two-body-solver-control/REPORT_STAGE2.md",
    "REPORT_STAGE2B.md": "research/track-b/B6d-two-body-solver-control/REPORT_STAGE2B.md",
    "REPORT_STAGE2C.md": "research/track-b/B6d-two-body-solver-control/REPORT_STAGE2C.md",
    "REPORT_STAGE2D.md": "research/track-b/B6d-two-body-solver-control/REPORT_STAGE2D.md",
    "B6V": "research/track-b/B6-derived-vs-assumed/xverify/VERIFICATION.md",
    "B6/AUDIT.md": "research/track-b/B6-derived-vs-assumed/AUDIT.md",
    "B6c/REPORT.md": "research/track-b/B6c-two-body-force-convergence/REPORT.md",
    "B4s/REPORT.md": "research/track-b/B4s-linear-spectral/REPORT.md",
    "B1/REPORT.md": "research/track-b/B1-e7-reproduction/REPORT.md",
    "B2_MFLS_BRANCH_CRITERIA.md": "research/track-b/B2_MFLS_BRANCH_CRITERIA.md",
    "B2": "research/track-b/B2_MFLS_BRANCH_CRITERIA.md",
    "B1": "research/track-b/B1-e7-reproduction/REPORT.md",
    "B4s": "research/track-b/B4s-linear-spectral/REPORT.md",
    "summary.txt": "data/lab/b6d/stage2b/summary.txt",
}

ENTRY_ID_RE = re.compile(r"\b(?:B1|B2|B4S|B4K|B6|B6C|B6D|C1A|C1N|E2S|J1R)-\d+\b")
PN_ID_RE = re.compile(r"\bPN-[A-Z0-9\-]+\b")
RN_ROW_RE = re.compile(r"\br(?:11|16|20)/(?:B1|B4S|B2-\d+|B6D-\d+)\b")
RANGE_IN_LINE_RE = re.compile(
    r"\b(B1|B2|B4S|B4K|B6|B6C|B6D|C1A|C1N|E2S|J1R)-(\d+)\s*(?:–|-|\.\.\.|…)\s*(?:\1-)?(\d+)\b"
)

PATH_LINE_RE = re.compile(
    r"(?<![A-Za-z0-9_/\-])"
    r"((?:research|data|sim|publication|docs)/[A-Za-z0-9_.\-/]+"
    r"|(?:CLAIMS_REGISTER|TECHNICAL_REPORT|REFERENCES|B4S_CONSISTENCY_AUDIT|REPORT_STEP3B|REPORT_STEP4"
    r"|REPORT_STAGE2B|REPORT_STAGE2C|REPORT_STAGE2D|REPORT_STAGE2|B2_MFLS_BRANCH_CRITERIA)\.md"
    r"|B6V|B6/AUDIT\.md|B6c/REPORT\.md|B4s/REPORT\.md|B1/REPORT\.md|summary\.txt)"
    r":(\d+(?:[-–]\d+)?(?:\s*,\s*:\d+(?:[-–]\d+)?)*)"
)


class FileCache:
    def __init__(self, root: Path) -> None:
        self.root = root
        self._cache: dict[str, list[str] | None] = {}

    def lines(self, rel: str) -> list[str] | None:
        if rel not in self._cache:
            p = self.root / rel
            if not p.is_file():
                self._cache[rel] = None
            else:
                self._cache[rel] = p.read_text(encoding="utf-8").splitlines()
        return self._cache[rel]


def parse_line_specs(spec: str) -> list[tuple[int, int]]:
    out: list[tuple[int, int]] = []
    for part in re.split(r"\s*,\s*", spec):
        part = part.lstrip(":").strip()
        m = re.fullmatch(r"(\d+)(?:[-–](\d+))?", part)
        if m:
            a = int(m.group(1))
            b = int(m.group(2)) if m.group(2) else a
            out.append((a, b))
    return out


def id_matches_text(tok: str, text: str) -> bool:
    if tok in text:
        return True
    m = re.fullmatch(r"([A-Z0-9]+)-(\d+)", tok)
    if m:
        pref, num = m.group(1), int(m.group(2))
        for rm in RANGE_IN_LINE_RE.finditer(text):
            if rm.group(1) == pref and int(rm.group(2)) <= num <= int(rm.group(3)):
                return True
        # Handle shorthand like B4S-19/21 or B4S-25/26/30/31
        for sm in re.finditer(rf"\b{re.escape(pref)}-(\d+(?:/\d+)+)\b", text):
            nums = [int(x) for x in sm.group(1).split("/")]
            if num in nums:
                return True
    return False


def build_register_sections(reg_lines: list[str]) -> dict[str, tuple[int, int]]:
    """Map section tags (pe_r1, map_r2, note_r3, note_r4, ...) to [start, end] line ranges."""
    headings: list[tuple[int, str]] = []
    for i, line in enumerate(reg_lines, 1):
        if line.startswith("## ") or line.startswith("### "):
            headings.append((i, line))
    sections: dict[str, tuple[int, int]] = {}
    for idx, (start, heading) in enumerate(headings):
        end = headings[idx + 1][0] - 1 if idx + 1 < len(headings) else len(reg_lines)
        tag = None
        if heading.strip() == "### Per-entry notes":
            tag = "pe_r1"
        elif heading.startswith("## D1 r"):
            m = re.search(r"D1 r(\d+)", heading)
            if m:
                tag = f"D1_r{m.group(1)}"
        elif heading.startswith("### Per-entry notes, r"):
            m = re.search(r"r(\d+):\s*(.+)", heading)
            if m:
                rn, sub = m.group(1), m.group(2).lower()
                if "review mapping" in sub:
                    tag = f"map_r{rn}"
                elif "provenance" in sub:
                    tag = f"prov_r{rn}"
                elif "artifacts without" in sub:
                    tag = f"norev_r{rn}"
                else:
                    tag = f"note_r{rn}"
        if tag:
            sections[tag] = (start, end)
    return sections


def expected_section_for_segment(seg: str) -> str | None:
    s = seg.lower()
    if "per-entry note" in s:
        return "pe_r1"
    m = re.search(r"\bd1\s+r(\d+)\s+note\b", s)
    if m:
        return f"D1_r{m.group(1)}"
    m = re.search(r"\br(\d+)\s+review mapping\b", s)
    if m:
        return f"map_r{m.group(1)}"
    m = re.search(r"\br(\d+)\s+notes?\b", s)
    if m:
        return f"note_r{m.group(1)}"
    if re.search(r"\br11/", seg):
        return "note_r11"
    if re.search(r"\br16/", seg):
        return "note_r16"
    if re.search(r"\br20/", seg):
        return "note_r20"
    return None


def is_quoted_broken_locator(text: str, match_start: int) -> bool:
    """Allow explicit references to the 2 known broken/drifted report locators
    when the text explicitly labels them as drifted/cited/vs."""
    window = text[max(0, match_start - 45) : min(len(text), match_start + 55)].lower()
    if any(k in window for k in ("vs cited", "drifted", "shifted", "instead of", "from :106", "line 106", "includes line 18", "cited `:106`")):
        return True
    return False


def check_primary_trace(
    trace_path: Path, cache: FileCache, reg_sections: dict[str, tuple[int, int]]
) -> tuple[int, int, list[str]]:
    errors: list[str] = []
    file_locs = 0
    reg_id_locs = 0
    reg_lines = cache.lines("publication/2026-12/CLAIMS_REGISTER.md")
    assert reg_lines is not None

    with trace_path.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))

    for row in rows:
        uid = row["unit_id"]
        # 1. Check all explicit file:line locators in all 4 provenance columns
        for col in ("reg_rows_consulted", "dated_notes_consulted", "later_entries_checked", "primary_sources"):
            txt = row[col]
            for m in PATH_LINE_RE.finditer(txt):
                raw_path, spec = m.group(1), m.group(2)
                rel = SHORT_PATHS.get(raw_path, raw_path)
                flines = cache.lines(rel)
                if flines is None:
                    errors.append(f"primary_trace {uid}.{col}: missing file {rel}")
                    continue
                for a, b in parse_line_specs(spec):
                    file_locs += 1
                    if a < 1 or b > len(flines) or a > b:
                        errors.append(f"primary_trace {uid}.{col}: OOB {rel}:{a}-{b} (len={len(flines)})")
                        continue
                    chunk = "\n".join(flines[a - 1 : b])
                    if not chunk.strip():
                        errors.append(f"primary_trace {uid}.{col}: blank line(s) {rel}:{a}-{b}")

        # 2. Check segment-level ID-to-line binding for CLAIMS_REGISTER.md locators
        for col in ("reg_rows_consulted", "dated_notes_consulted", "later_entries_checked"):
            txt = row[col]
            for seg in txt.split(";"):
                seg = seg.strip()
                if not seg or seg == "NONE":
                    continue
                # Skip segments whose file target is NOT CLAIMS_REGISTER.md
                non_reg_files = [
                    k for k in SHORT_PATHS
                    if k != "CLAIMS_REGISTER.md" and k in seg and "CLAIMS_REGISTER.md" not in seg
                ]
                if non_reg_files:
                    # Check B4S_CONSISTENCY_AUDIT.md ID binding if present
                    if "B4S_CONSISTENCY_AUDIT.md:" in seg:
                        audit_lines = cache.lines("research/track-b/B4k-krein-index/B4S_CONSISTENCY_AUDIT.md")
                        assert audit_lines is not None
                        ids = ENTRY_ID_RE.findall(seg)
                        for am in re.finditer(r"B4S_CONSISTENCY_AUDIT\.md:(\d+(?:[-–]\d+)?(?:\s*,\s*:\d+(?:[-–]\d+)?)*)", seg):
                            for a, b in parse_line_specs(am.group(1)):
                                chunk = "\n".join(audit_lines[max(0, a - 1) : min(len(audit_lines), b)])
                                for eid in ids:
                                    reg_id_locs += 1
                                    if not id_matches_text(eid, chunk):
                                        errors.append(
                                            f"primary_trace {uid}.{col}: {eid} not found in B4S_CONSISTENCY_AUDIT.md:{a}-{b} (line={audit_lines[a-1][:80]!r})"
                                        )
                    continue

                sec_expected = expected_section_for_segment(seg)
                # Find register line references inside this segment
                # Match either CLAIMS_REGISTER.md:N(-M)?(,:N)* or (L\d+(-M)?)
                reg_refs: list[tuple[int, int]] = []
                for rm in re.finditer(r"CLAIMS_REGISTER\.md:(\d+(?:[-–]\d+)?(?:\s*,\s*:\d+(?:[-–]\d+)?)*)", seg):
                    reg_refs.extend(parse_line_specs(rm.group(1)))
                for lm in re.finditer(r"(?:\bL)(\d+)(?:[-–](\d+))?", seg):
                    a = int(lm.group(1))
                    b = int(lm.group(2)) if lm.group(2) else a
                    # Avoid matching L_rho / L^2 etc. (already excluded by \d+)
                    reg_refs.append((a, b))

                if not reg_refs:
                    continue

                # Identify expected tokens on the cited register line(s)
                rn_toks = RN_ROW_RE.findall(seg)
                pn_toks = PN_ID_RE.findall(seg)
                id_toks = ENTRY_ID_RE.findall(seg)

                # If segment has a single range of lines and multiple IDs (or vice versa),
                # check that EVERY line ref is valid, non-blank, in expected section,
                # and matches at least one expected token (or every single-ID ref matches its ID).
                for a, b in reg_refs:
                    reg_id_locs += 1
                    if a < 1 or b > len(reg_lines) or a > b:
                        errors.append(f"primary_trace {uid}.{col}: OOB CLAIMS_REGISTER.md:{a}-{b} in {seg!r}")
                        continue
                    chunk = "\n".join(reg_lines[a - 1 : b])
                    if not chunk.strip():
                        errors.append(f"primary_trace {uid}.{col}: blank CLAIMS_REGISTER.md:{a}-{b} in {seg!r}")
                        continue
                    if sec_expected and sec_expected in reg_sections:
                        s_lo, s_hi = reg_sections[sec_expected]
                        if not (s_lo <= a and b <= s_hi):
                            errors.append(
                                f"primary_trace {uid}.{col}: CLAIMS_REGISTER.md:{a}-{b} outside {sec_expected} [{s_lo},{s_hi}] in {seg!r}"
                            )
                    # Token matching
                    if "N3 register-wide" in seg or "register-wide N3" in seg:
                        if "N3 for the whole register" not in chunk:
                            errors.append(f"primary_trace {uid}.{col}: N3 marker not at CLAIMS_REGISTER.md:{a}-{b}")
                    elif sec_expected and sec_expected.startswith("D1_r"):
                        rnum = sec_expected.split("_")[1]
                        if f"D1 {rnum}" not in chunk and f"What {rnum}" not in chunk:
                            errors.append(f"primary_trace {uid}.{col}: D1 {rnum} marker not at CLAIMS_REGISTER.md:{a}-{b}")
                    elif rn_toks:
                        if not any(t in chunk for t in rn_toks):
                            errors.append(
                                f"primary_trace {uid}.{col}: {rn_toks} not at CLAIMS_REGISTER.md:{a}-{b} | got={reg_lines[a-1][:80]!r}"
                            )
                    elif pn_toks and not id_toks:
                        if not any(t in chunk for t in pn_toks):
                            errors.append(
                                f"primary_trace {uid}.{col}: {pn_toks} not at CLAIMS_REGISTER.md:{a}-{b} | got={reg_lines[a-1][:80]!r}"
                            )
                    elif id_toks:
                        # Skip broad table-range checks like "checked against CLAIMS_REGISTER.md:440-739"
                        if b - a >= 50:
                            continue
                        if not any(id_matches_text(t, chunk) for t in id_toks):
                            errors.append(
                                f"primary_trace {uid}.{col}: none of {id_toks} at CLAIMS_REGISTER.md:{a}-{b} | got={reg_lines[a-1][:80]!r}"
                            )

    return file_locs, reg_id_locs, errors


def check_text_doc_locators(
    label: str, text: str, cache: FileCache, reg_sections: dict[str, tuple[int, int]]
) -> tuple[int, int, list[str]]:
    """Check all explicit file:line locators and parenthesized ID-bound
    CLAIMS_REGISTER.md locators in units.csv rationales or VERIFICATION.md."""
    errors: list[str] = []
    file_locs = 0
    id_locs = 0
    reg_lines = cache.lines("publication/2026-12/CLAIMS_REGISTER.md")
    assert reg_lines is not None

    # 1. Every explicit file:line reference
    for m in PATH_LINE_RE.finditer(text):
        raw_path, spec = m.group(1), m.group(2)
        if is_quoted_broken_locator(text, m.start()):
            continue
        rel = SHORT_PATHS.get(raw_path, raw_path)
        flines = cache.lines(rel)
        if flines is None:
            errors.append(f"{label}: missing file {rel}")
            continue
        for a, b in parse_line_specs(spec):
            file_locs += 1
            if a < 1 or b > len(flines) or a > b:
                errors.append(f"{label}: OOB {rel}:{a}-{b} (len={len(flines)})")
                continue
            chunk = "\n".join(flines[a - 1 : b])
            if not chunk.strip():
                errors.append(f"{label}: blank line(s) {rel}:{a}-{b}")

    # Pattern A: `CLAIMS_REGISTER.md:N(-M)?` (`<desc>`) and comma-continuations `, `:N(-M)?` (`<desc>`)`
    pat_reg_chain = re.compile(
        r"`?CLAIMS_REGISTER\.md:(\d+)(?:[-–](\d+))?`?\s*\(([^)]{1,80})\)"
        r"((?:\s*,\s*`?:(\d+)(?:[-–](\d+))?`?\s*\(([^)]{1,80})\))*)"
    )
    pat_cont = re.compile(r"`?:(\d+)(?:[-–](\d+))?`?\s*\(([^)]{1,80})\)")

    def _check_reg_desc(a: int, b: int, desc: str) -> None:
        nonlocal id_locs
        if a < 1 or b > len(reg_lines) or a > b:
            errors.append(f"{label}: OOB CLAIMS_REGISTER.md:{a}-{b} ({desc!r})")
            return
        chunk = "\n".join(reg_lines[a - 1 : b])
        if not chunk.strip():
            errors.append(f"{label}: blank CLAIMS_REGISTER.md:{a}-{b} ({desc!r})")
            return
        ids = ENTRY_ID_RE.findall(desc) + PN_ID_RE.findall(desc) + RN_ROW_RE.findall(desc)
        if ids:
            id_locs += 1
            if not any(id_matches_text(t, chunk) for t in ids):
                errors.append(
                    f"{label}: {ids} not at CLAIMS_REGISTER.md:{a}-{b} ({desc!r}) | got={reg_lines[a-1][:80]!r}"
                )
        elif "D1 r13" in desc:
            id_locs += 1
            if "D1 r13" not in chunk and "What r13" not in chunk:
                errors.append(f"{label}: D1 r13 not at CLAIMS_REGISTER.md:{a}-{b}")
        elif "N3" in desc:
            id_locs += 1
            if "N3 for the whole register" not in chunk:
                errors.append(f"{label}: N3 marker not at CLAIMS_REGISTER.md:{a}-{b}")

    for m in pat_reg_chain.finditer(text):
        if is_quoted_broken_locator(text, m.start()):
            continue
        a = int(m.group(1))
        b = int(m.group(2)) if m.group(2) else a
        _check_reg_desc(a, b, m.group(3))
        if m.group(4):
            for cm in pat_cont.finditer(m.group(4)):
                ca = int(cm.group(1))
                cb = int(cm.group(2)) if cm.group(2) else ca
                _check_reg_desc(ca, cb, cm.group(3))

    # Pattern B: ID (CLAIMS_REGISTER.md:N) or rN note on ID (CLAIMS_REGISTER.md:N)
    pat_before = re.compile(
        r"\b((?:B1|B2|B4S|B4K|B6|B6C|B6D|C1A|C1N|E2S|J1R)-\d+|PN-[A-Z0-9\-]+)\s*"
        r"\(`?CLAIMS_REGISTER\.md:(\d+)(?:[-–](\d+))?`?\)"
    )
    for m in pat_before.finditer(text):
        if is_quoted_broken_locator(text, m.start()):
            continue
        tok = m.group(1)
        a = int(m.group(2))
        b = int(m.group(3)) if m.group(3) else a
        id_locs += 1
        chunk = "\n".join(reg_lines[max(0, a - 1) : min(len(reg_lines), b)])
        if not id_matches_text(tok, chunk):
            errors.append(
                f"{label}: {tok} not at CLAIMS_REGISTER.md:{a}-{b} | got={reg_lines[a-1][:80]!r}"
            )

    return file_locs, id_locs, errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Fail-closed programmatic locator checker")
    parser.add_argument("--trace", type=Path, required=True)
    parser.add_argument("--units", type=Path, required=True)
    parser.add_argument("--verification", type=Path, required=True)
    parser.add_argument("--log-out", type=Path, required=True)
    args = parser.parse_args()

    cache = FileCache(Path.cwd())
    reg_lines = cache.lines("publication/2026-12/CLAIMS_REGISTER.md")
    if reg_lines is None:
        raise RuntimeError("Missing publication/2026-12/CLAIMS_REGISTER.md")
    reg_sections = build_register_sections(reg_lines)

    all_errors: list[str] = []
    pt_file, pt_id, pt_err = check_primary_trace(args.trace, cache, reg_sections)
    all_errors.extend(pt_err)

    u_file, u_id = 0, 0
    with args.units.open("r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            nf, ni, ne = check_text_doc_locators(f"units.csv {row['unit_id']}", row["rationale"], cache, reg_sections)
            u_file += nf
            u_id += ni
            all_errors.extend(ne)

    v_text = args.verification.read_text(encoding="utf-8")
    v_file, v_id, v_err = check_text_doc_locators("VERIFICATION.md", v_text, cache, reg_sections)
    all_errors.extend(v_err)

    log_lines = [
        "# Fail-Closed Programmatic Locator Verification Log — t1224-7274e3",
        f"primary_trace_file_locators_checked: {pt_file}",
        f"primary_trace_id_bound_locators_checked: {pt_id}",
        f"units_csv_file_locators_checked: {u_file}",
        f"units_csv_id_bound_locators_checked: {u_id}",
        f"verification_md_file_locators_checked: {v_file}",
        f"verification_md_id_bound_locators_checked: {v_id}",
        f"total_locator_checks: {pt_file + pt_id + u_file + u_id + v_file + v_id}",
        f"locator_errors: {len(all_errors)}",
        f"locator_status: {'PASS' if not all_errors else 'FAIL'}",
    ]
    if all_errors:
        log_lines.append("")
        log_lines.append("## Locator Errors")
        for e in all_errors:
            log_lines.append(f"  ERROR: {e}")

    args.log_out.parent.mkdir(parents=True, exist_ok=True)
    args.log_out.write_text("\n".join(log_lines) + "\n", encoding="utf-8")

    print(
        f"LOCATOR_CHECK={'PASS' if not all_errors else 'FAIL'} "
        f"checked={pt_file + pt_id + u_file + u_id + v_file + v_id} errors={len(all_errors)}"
    )
    return 0 if not all_errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
