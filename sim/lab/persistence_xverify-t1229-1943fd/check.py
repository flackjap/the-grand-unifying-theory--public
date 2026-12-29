#!/usr/bin/env python3
"""Mechanical verification checker for persistence & faithfulness cross-verification (t1229-1943fd).

Checks:
  1. PREREG.md and PREREG_ADDENDUM_1.md SHA-256 digests match their sealed .sha256.txt files.
  2. inputs_sha256_start.txt and inputs_sha256_end.txt are byte-identical and match on-disk bytes
     for all read-only input and cited primary-evidence files.
  3. verdicts.csv has pure LF line endings (no CR bytes), exact schema, exactly the 19 pre-registered
     targets (no duplicates/missing/extras), valid sealed persistence and faithfulness vocabulary
     tokens, non-empty primary-evidence locators (with every cited file hashed in the input manifest
     and every cited line range in bounds), and undeterminable_reason populated iff
     persistence_verdict == UNDETERMINABLE.
  4. Every quoted_text appears verbatim inside the claimed 1-indexed line range of target_file and
     matches quoted_text_sha256 (UTF-8 SHA-256).
  5. Every non-FAITHFUL row supplies proposed_wording.
  6. REPORT.md §4 verdict table matches verdicts.csv for all 19 targets across group, file:line
     locator, 8-char quote SHA-256 prefix, persistence_verdict, and faithfulness_verdict.
  7. Optional --run-controls executes 9 negative controls in $LAB_SCRATCH and requires every one to fail.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Set, Tuple

EXPECTED_COLUMNS = [
    "target_id",
    "group",
    "target_file",
    "current_locator",
    "quoted_text",
    "quoted_text_sha256",
    "prior_finding_ref",
    "persistence_verdict",
    "faithfulness_verdict",
    "primary_evidence_locator",
    "undeterminable_reason",
    "implied_readiness_impact",
    "proposed_wording",
    "blocker",
    "rationale",
]

EXPECTED_TARGETS: Dict[str, Tuple[str, str]] = {
    "N4-U023": ("A", "publication/2026-12/TECHNICAL_REPORT.md"),
    "N4-U042": ("A", "publication/2026-12/TECHNICAL_REPORT.md"),
    "N4-U043": ("A", "publication/2026-12/TECHNICAL_REPORT.md"),
    "N4-U055": ("A", "publication/2026-12/TECHNICAL_REPORT.md"),
    "N4-U081": ("A", "publication/2026-12/TECHNICAL_REPORT.md"),
    "N4-U082": ("A", "publication/2026-12/TECHNICAL_REPORT.md"),
    "N4-U083": ("A", "publication/2026-12/TECHNICAL_REPORT.md"),
    "N4-U084": ("A", "publication/2026-12/TECHNICAL_REPORT.md"),
    "N4-U085": ("A", "publication/2026-12/TECHNICAL_REPORT.md"),
    "N4-U090": ("A", "publication/2026-12/TECHNICAL_REPORT.md"),
    "N4-U091": ("A", "publication/2026-12/TECHNICAL_REPORT.md"),
    "N4-U092": ("A", "publication/2026-12/TECHNICAL_REPORT.md"),
    "ART-L71-S2": ("B", "publication/2026-12/POPULAR_SCIENCE_ARTICLE.md"),
    "C1A08-REG": ("C", "publication/2026-12/CLAIMS_REGISTER.md"),
    "C1A08-TR-S414": ("C", "publication/2026-12/TECHNICAL_REPORT.md"),
    "C1A08-TR-U4C24": ("C", "publication/2026-12/TECHNICAL_REPORT.md"),
    "C1A08-TR-S75": ("C", "publication/2026-12/TECHNICAL_REPORT.md"),
    "C1A08-TR-U728": ("C", "publication/2026-12/TECHNICAL_REPORT.md"),
    "C1A08-ART-L91S4": ("C", "publication/2026-12/POPULAR_SCIENCE_ARTICLE.md"),
}

PERSISTENCE_VOCAB = {
    "DEFECT-PERSISTS",
    "DEFECT-ADDRESSED",
    "TEXT-ABSENT",
    "UNDETERMINABLE",
}

FAITHFULNESS_VOCAB = {
    "FAITHFUL",
    "NEEDS-REWORDING",
    "MISSING-PREMISE",
    "ERROR-FOUND",
    "STALE-OR-SUPERSEDED",
}

LOCATOR_RE = re.compile(r"^L(\d+)(?:-L(\d+))?$")
LINE_SPEC_RE = re.compile(r"^(\d+)(?:-(\d+))?$")
OWN_SCOPE_PREFIX = "sim/lab/persistence_xverify-t1229-1943fd/"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def strip_md_token(cell: str) -> str:
    s = cell.strip()
    while (s.startswith("**") and s.endswith("**")) or (s.startswith("`") and s.endswith("`")):
        if s.startswith("**") and s.endswith("**"):
            s = s[2:-2].strip()
        elif s.startswith("`") and s.endswith("`"):
            s = s[1:-1].strip()
    return s


def parse_sha_manifest(path: Path) -> List[Tuple[str, str]]:
    entries: List[Tuple[str, str]] = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line:
            continue
        parts = line.split(None, 1)
        if len(parts) != 2:
            raise ValueError(f"Malformed manifest line in {path}: {raw!r}")
        digest, rel = parts[0].strip(), parts[1].strip()
        if not re.fullmatch(r"[0-9a-f]{64}", digest):
            raise ValueError(f"Invalid SHA-256 digest in {path}: {digest!r}")
        entries.append((digest, rel))
    return entries


def verify_seal(doc_path: Path, sha_path: Path, errors: List[str], label: str) -> None:
    if not doc_path.is_file():
        errors.append(f"{label}: missing document {doc_path}")
        return
    if not sha_path.is_file():
        errors.append(f"{label}: missing digest file {sha_path}")
        return
    try:
        entries = parse_sha_manifest(sha_path)
    except ValueError as exc:
        errors.append(f"{label}: {exc}")
        return
    if len(entries) != 1:
        errors.append(f"{label}: expected 1 entry in {sha_path}, found {len(entries)}")
        return
    expected_digest, _ = entries[0]
    actual_digest = sha256_file(doc_path)
    if actual_digest != expected_digest:
        errors.append(
            f"{label}: SHA-256 mismatch (recorded {expected_digest}, actual {actual_digest})"
        )


def verify_inputs(
    start_path: Path, end_path: Path, repo_root: Path, errors: List[str]
) -> Tuple[int, Set[str]]:
    hashed_files: Set[str] = set()
    if not start_path.is_file():
        errors.append(f"inputs: missing {start_path}")
        return 0, hashed_files
    if not end_path.is_file():
        errors.append(f"inputs: missing {end_path}")
        return 0, hashed_files
    start_bytes = start_path.read_bytes()
    end_bytes = end_path.read_bytes()
    if start_bytes != end_bytes:
        errors.append("inputs: inputs_sha256_start.txt and inputs_sha256_end.txt differ")
    try:
        entries = parse_sha_manifest(start_path)
    except ValueError as exc:
        errors.append(f"inputs: {exc}")
        return 0, hashed_files
    if not entries:
        errors.append("inputs: empty start manifest")
        return 0, hashed_files
    for digest, rel in entries:
        hashed_files.add(rel)
        fpath = repo_root / rel
        if not fpath.is_file():
            errors.append(f"inputs: missing hashed file {rel}")
            continue
        actual = sha256_file(fpath)
        if actual != digest:
            errors.append(f"inputs: on-disk SHA-256 changed for {rel} ({digest} != {actual})")
    return len(entries), hashed_files


def verify_report_table(
    report_path: Path,
    csv_rows: Dict[str, Dict[str, str]],
    errors: List[str],
) -> int:
    if not report_path.is_file():
        errors.append(f"report: missing {report_path}")
        return 0

    report_rows: Dict[str, Tuple[str, str, str, str, str]] = {}
    for line in report_path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s.startswith("| `"):
            continue
        parts = [p.strip() for p in s.split("|")[1:-1]]
        if len(parts) < 6:
            continue
        tid = strip_md_token(parts[0])
        if tid not in EXPECTED_TARGETS:
            continue
        grp = strip_md_token(parts[1])
        file_loc = strip_md_token(parts[2])
        qpref = strip_md_token(parts[3])
        pv = strip_md_token(parts[4])
        fv = strip_md_token(parts[5])
        if tid in report_rows:
            errors.append(f"report: duplicate §4 table row for {tid}")
        report_rows[tid] = (grp, file_loc, qpref, pv, fv)

    matched = 0
    for tid, row in csv_rows.items():
        if tid not in report_rows:
            errors.append(f"{tid}: missing row in REPORT.md §4 verdict table")
            continue
        grp, file_loc, qpref, pv, fv = report_rows[tid]
        exp_file_loc = f"{Path(row['target_file']).name}:{row['current_locator']}"
        exp_qpref = row["quoted_text_sha256"].strip()[:8]
        row_ok = True
        if grp != row["group"]:
            errors.append(f"{tid}: REPORT.md group {grp!r} != verdicts.csv {row['group']!r}")
            row_ok = False
        if file_loc != exp_file_loc:
            errors.append(f"{tid}: REPORT.md file:line {file_loc!r} != expected {exp_file_loc!r}")
            row_ok = False
        if qpref != exp_qpref:
            errors.append(f"{tid}: REPORT.md quote SHA-256 prefix {qpref!r} != verdicts.csv {exp_qpref!r}")
            row_ok = False
        if pv != row["persistence_verdict"]:
            errors.append(
                f"{tid}: REPORT.md persistence_verdict {pv!r} != verdicts.csv {row['persistence_verdict']!r}"
            )
            row_ok = False
        if fv != row["faithfulness_verdict"]:
            errors.append(
                f"{tid}: REPORT.md faithfulness_verdict {fv!r} != verdicts.csv {row['faithfulness_verdict']!r}"
            )
            row_ok = False
        if row_ok:
            matched += 1
    return matched


def verify_verdicts(
    verdicts_path: Path,
    repo_root: Path,
    hashed_inputs: Set[str],
    errors: List[str],
) -> Dict[str, int]:
    counts: Dict[str, int] = {
        "rows": 0,
        "quotes_verified": 0,
        "report_rows_matched": 0,
        "DEFECT-PERSISTS": 0,
        "DEFECT-ADDRESSED": 0,
        "TEXT-ABSENT": 0,
        "UNDETERMINABLE": 0,
        "FAITHFUL": 0,
        "NEEDS-REWORDING": 0,
        "MISSING-PREMISE": 0,
        "ERROR-FOUND": 0,
        "STALE-OR-SUPERSEDED": 0,
    }
    if not verdicts_path.is_file():
        errors.append(f"verdicts: missing {verdicts_path}")
        return counts

    raw_bytes = verdicts_path.read_bytes()
    if b"\r" in raw_bytes:
        errors.append("verdicts: CR (\\r) byte found in verdicts.csv; pure LF line endings are required")

    file_lines_cache: Dict[str, List[str]] = {}

    def get_lines(rel: str) -> List[str]:
        if rel not in file_lines_cache:
            full = repo_root / rel
            if not full.is_file():
                errors.append(f"verdicts: file does not exist: {rel}")
                file_lines_cache[rel] = []
            else:
                file_lines_cache[rel] = full.read_text(encoding="utf-8").splitlines()
        return file_lines_cache[rel]

    report_path = repo_root / "research/track-d/persistence-xverify-t1229-1943fd/REPORT.md"
    report_txt = report_path.read_text(encoding="utf-8") if report_path.is_file() else ""

    seen_ids: List[str] = []
    csv_rows: Dict[str, Dict[str, str]] = {}
    with verdicts_path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != EXPECTED_COLUMNS:
            errors.append(
                f"verdicts: header mismatch (got {reader.fieldnames}, expected {EXPECTED_COLUMNS})"
            )
            return counts

        for row_idx, row in enumerate(reader, start=2):
            counts["rows"] += 1
            tid = row["target_id"].strip()
            seen_ids.append(tid)
            if tid not in EXPECTED_TARGETS:
                errors.append(f"row {row_idx}: unexpected target_id {tid!r}")
                continue
            csv_rows[tid] = row

            exp_group, exp_file = EXPECTED_TARGETS[tid]
            if row["group"] != exp_group:
                errors.append(f"{tid}: group {row['group']!r} != expected {exp_group!r}")
            if row["target_file"] != exp_file:
                errors.append(f"{tid}: target_file {row['target_file']!r} != expected {exp_file!r}")

            pv = row["persistence_verdict"]
            fv = row["faithfulness_verdict"]
            if pv not in PERSISTENCE_VOCAB:
                errors.append(f"{tid}: invalid persistence_verdict {pv!r}")
            else:
                counts[pv] += 1
            if fv not in FAITHFULNESS_VOCAB:
                errors.append(f"{tid}: invalid faithfulness_verdict {fv!r}")
            else:
                counts[fv] += 1

            # UNDETERMINABLE reason rule
            reason = row["undeterminable_reason"].strip()
            if pv == "UNDETERMINABLE" and not reason:
                errors.append(f"{tid}: UNDETERMINABLE requires non-empty undeterminable_reason")
            if pv != "UNDETERMINABLE" and reason:
                errors.append(f"{tid}: non-UNDETERMINABLE row has non-empty undeterminable_reason")

            # Primary evidence locator rule (file exists, hashed in input manifest, line ranges valid)
            pel = row["primary_evidence_locator"].strip()
            if not pel:
                errors.append(f"{tid}: empty primary_evidence_locator")
            else:
                for tok in [t.strip() for t in pel.split(";") if t.strip()]:
                    if tok.startswith("REPORT.md#"):
                        anchor = tok.split("#", 1)[1]
                        if f'id="{anchor}"' not in report_txt:
                            errors.append(f"{tid}: missing REPORT.md anchor #{anchor}")
                        continue
                    if ":" in tok:
                        path_part, line_part = tok.split(":", 1)
                        path_part = path_part.strip()
                        line_part = line_part.strip()
                    else:
                        path_part, line_part = tok.strip(), ""
                    full_p = repo_root / path_part
                    if not full_p.is_file():
                        errors.append(f"{tid}: primary_evidence_locator file missing: {path_part}")
                        continue
                    if not path_part.startswith(OWN_SCOPE_PREFIX) and path_part not in hashed_inputs:
                        errors.append(
                            f"{tid}: primary_evidence_locator file not hashed in inputs manifest: {path_part}"
                        )
                    if line_part:
                        plines = get_lines(path_part)
                        for seg in [s.strip() for s in line_part.split(",") if s.strip()]:
                            m_seg = LINE_SPEC_RE.match(seg)
                            if not m_seg:
                                errors.append(f"{tid}: malformed line spec {seg!r} in {tok!r}")
                                continue
                            a = int(m_seg.group(1))
                            b = int(m_seg.group(2)) if m_seg.group(2) else a
                            if a < 1 or b < a or b > len(plines):
                                errors.append(
                                    f"{tid}: primary_evidence_locator {tok} out of range (1..{len(plines)})"
                                )

            # Proposed wording rule for live defects
            if fv != "FAITHFUL" and not (exp_group in {"A", "B"} and pv == "TEXT-ABSENT"):
                if not row["proposed_wording"].strip():
                    errors.append(f"{tid}: non-FAITHFUL row ({fv}) requires proposed_wording")

            # Quote + locator + SHA-256 verification
            loc = row["current_locator"].strip()
            qtext = row["quoted_text"]
            qhash = row["quoted_text_sha256"].strip()

            if exp_group in {"A", "B"} and pv == "TEXT-ABSENT":
                if loc != "ABSENT" or qtext != "":
                    errors.append(f"{tid}: Group A/B TEXT-ABSENT must have locator=ABSENT and empty quote")
                continue

            if not qtext:
                errors.append(f"{tid}: empty quoted_text")
                continue
            m = LOCATOR_RE.match(loc)
            if not m:
                errors.append(f"{tid}: invalid current_locator {loc!r}")
                continue
            l_start = int(m.group(1))
            l_end = int(m.group(2)) if m.group(2) else l_start
            lines = get_lines(row["target_file"])
            if l_start < 1 or l_end > len(lines) or l_end < l_start:
                errors.append(f"{tid}: locator {loc} out of range (1..{len(lines)})")
                continue
            slice_text = "\n".join(lines[l_start - 1 : l_end])
            if qtext not in slice_text:
                errors.append(
                    f"{tid}: quoted_text does not match verbatim bytes at {row['target_file']}:{loc}"
                )
            actual_qhash = sha256_bytes(qtext.encode("utf-8"))
            if actual_qhash != qhash:
                errors.append(
                    f"{tid}: quoted_text_sha256 mismatch (csv {qhash} != actual {actual_qhash})"
                )
            elif qtext in slice_text:
                counts["quotes_verified"] += 1

    # Target coverage checks
    if len(seen_ids) != len(set(seen_ids)):
        dups = sorted({x for x in seen_ids if seen_ids.count(x) > 1})
        errors.append(f"verdicts: duplicate target_ids: {dups}")
    missing = sorted(set(EXPECTED_TARGETS) - set(seen_ids))
    if missing:
        errors.append(f"verdicts: missing target_ids: {missing}")

    # Full REPORT.md §4 verdict-table cross-check (group, file:line, quote prefix, persistence, faithfulness)
    counts["report_rows_matched"] = verify_report_table(report_path, csv_rows, errors)
    return counts


def run_negative_controls(args: argparse.Namespace, repo_root: Path) -> int:
    scratch = Path(os.environ.get("LAB_SCRATCH", "data/lab/scratch")) / "persistence_xverify_controls"
    scratch.mkdir(parents=True, exist_ok=True)

    verdicts_src = Path(args.verdicts)
    inputs_end_src = Path(args.inputs_end)
    prereg_sha_src = Path(args.prereg_sha)

    with verdicts_src.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
        fieldnames = list(rows[0].keys())

    def write_csv(path: Path, data_rows: List[Dict[str, str]], lineterminator: str = "\n") -> None:
        with path.open("w", encoding="utf-8", newline="") as out:
            w = csv.DictWriter(out, fieldnames=fieldnames, lineterminator=lineterminator)
            w.writeheader()
            w.writerows(data_rows)

    controls: List[Tuple[str, str, List[str]]] = []

    # NC1: Corrupted quote (1-char mutation in quoted_text)
    nc1_csv = scratch / "nc1_corrupted_quote.csv"
    r1 = [dict(r) for r in rows]
    r1[0]["quoted_text"] = r1[0]["quoted_text"] + "X"
    write_csv(nc1_csv, r1)
    controls.append(("NC1_corrupted_quote", "Mutate quoted_text by +X", ["--verdicts", str(nc1_csv)]))

    # NC2: Corrupted quote SHA-256
    nc2_csv = scratch / "nc2_corrupted_qhash.csv"
    r2 = [dict(r) for r in rows]
    h0 = r2[0]["quoted_text_sha256"]
    r2[0]["quoted_text_sha256"] = ("0" if h0[0] != "0" else "1") + h0[1:]
    write_csv(nc2_csv, r2)
    controls.append(("NC2_corrupted_qhash", "Flip 1 hex char in quoted_text_sha256", ["--verdicts", str(nc2_csv)]))

    # NC3: Missing target (drop 1 of 19 rows)
    nc3_csv = scratch / "nc3_missing_target.csv"
    write_csv(nc3_csv, [dict(r) for r in rows[1:]])
    controls.append(("NC3_missing_target", "Drop N4-U023 (18/19 rows)", ["--verdicts", str(nc3_csv)]))

    # NC4: Changed input hash (mutate inputs_sha256_end.txt)
    nc4_end = scratch / "nc4_inputs_end.txt"
    end_txt = inputs_end_src.read_text(encoding="utf-8")
    nc4_end.write_text(("0" if end_txt[0] != "0" else "1") + end_txt[1:], encoding="utf-8")
    controls.append(("NC4_changed_input_hash", "Flip 1 hex char in inputs_sha256_end.txt", ["--inputs-end", str(nc4_end)]))

    # NC5: UNDETERMINABLE without reason
    nc5_csv = scratch / "nc5_undeterminable_no_reason.csv"
    r5 = [dict(r) for r in rows]
    for r in r5:
        if r["target_id"] == "N4-U084":
            r["persistence_verdict"] = "UNDETERMINABLE"
            r["undeterminable_reason"] = ""
    write_csv(nc5_csv, r5)
    controls.append(
        ("NC5_undeterminable_no_reason", "Set N4-U084 UNDETERMINABLE with empty reason", ["--verdicts", str(nc5_csv)])
    )

    # NC6: Invalid faithfulness verdict token
    nc6_csv = scratch / "nc6_invalid_verdict.csv"
    r6 = [dict(r) for r in rows]
    for r in r6:
        if r["target_id"] == "ART-L71-S2":
            r["faithfulness_verdict"] = "CONFIRMED"
    write_csv(nc6_csv, r6)
    controls.append(
        ("NC6_invalid_verdict_vocab", "Use non-sealed token CONFIRMED on ART-L71-S2", ["--verdicts", str(nc6_csv)])
    )

    # NC7: Corrupted PREREG seal
    nc7_sha = scratch / "nc7_prereg.sha256.txt"
    psha = prereg_sha_src.read_text(encoding="utf-8")
    nc7_sha.write_text(("0" if psha[0] != "0" else "1") + psha[1:], encoding="utf-8")
    controls.append(("NC7_corrupted_prereg_sha", "Flip 1 hex char in PREREG.sha256.txt", ["--prereg-sha", str(nc7_sha)]))

    # NC8: Flipped verdict token vs REPORT.md §4 (addresses review finding F6)
    nc8_csv = scratch / "nc8_flipped_verdict_vs_report.csv"
    r8 = [dict(r) for r in rows]
    for r in r8:
        if r["target_id"] == "C1A08-REG":
            r["faithfulness_verdict"] = "FAITHFUL"
            r["proposed_wording"] = ""
    write_csv(nc8_csv, r8)
    controls.append(
        (
            "NC8_flipped_verdict_vs_report",
            "Flip C1A08-REG faithfulness to FAITHFUL (disagrees with REPORT.md §4)",
            ["--verdicts", str(nc8_csv)],
        )
    )

    # NC9: CRLF line endings in verdicts.csv (guards against review finding F1)
    nc9_csv = scratch / "nc9_crlf_verdicts.csv"
    write_csv(nc9_csv, [dict(r) for r in rows], lineterminator="\r\n")
    controls.append(
        ("NC9_crlf_verdicts_csv", "Write verdicts.csv with CRLF line endings", ["--verdicts", str(nc9_csv)])
    )

    all_rejected = True
    print("NEGATIVE CONTROLS (expected: every control rejected with exit_code != 0)")
    for name, desc, extra_args in controls:
        cmd = [
            sys.executable,
            "-I",
            "-B",
            str(Path(__file__).resolve()),
            "--repo-root",
            str(repo_root),
            "--verdicts",
            str(args.verdicts),
            "--inputs-start",
            str(args.inputs_start),
            "--inputs-end",
            str(args.inputs_end),
            "--prereg",
            str(args.prereg),
            "--prereg-sha",
            str(args.prereg_sha),
            "--addendum",
            str(args.addendum),
            "--addendum-sha",
            str(args.addendum_sha),
        ] + extra_args
        proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
        rejected = proc.returncode != 0
        if not rejected:
            all_rejected = False
        first_err = ""
        for line in (proc.stdout + "\n" + proc.stderr).splitlines():
            if line.startswith("ERROR:"):
                first_err = line
                break
        status = "REJECTED-AS-REQUIRED" if rejected else "MISSED-FAIL"
        print(f"  {name}: {status} (exit={proc.returncode}) | {desc} | {first_err}")
    print(f"CONTROLS SUMMARY: {len(controls)}/{len(controls) if all_rejected else 'FAIL'} rejected")
    return 0 if all_rejected else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify persistence-xverify-t1229-1943fd artifacts.")
    parser.add_argument("--repo-root", default=".")
    parser.add_argument("--verdicts", default="data/lab/persistence_xverify-t1229-1943fd/verdicts.csv")
    parser.add_argument("--inputs-start", default="data/lab/persistence_xverify-t1229-1943fd/inputs_sha256_start.txt")
    parser.add_argument("--inputs-end", default="data/lab/persistence_xverify-t1229-1943fd/inputs_sha256_end.txt")
    parser.add_argument("--prereg", default="research/track-d/persistence-xverify-t1229-1943fd/PREREG.md")
    parser.add_argument("--prereg-sha", default="research/track-d/persistence-xverify-t1229-1943fd/PREREG.sha256.txt")
    parser.add_argument("--addendum", default="research/track-d/persistence-xverify-t1229-1943fd/PREREG_ADDENDUM_1.md")
    parser.add_argument(
        "--addendum-sha", default="research/track-d/persistence-xverify-t1229-1943fd/PREREG_ADDENDUM_1.sha256.txt"
    )
    parser.add_argument("--run-controls", action="store_true")
    args = parser.parse_args()

    repo_root = Path(args.repo_root).resolve()

    if args.run_controls:
        return run_negative_controls(args, repo_root)

    errors: List[str] = []
    verify_seal(Path(args.prereg), Path(args.prereg_sha), errors, "PREREG")
    verify_seal(Path(args.addendum), Path(args.addendum_sha), errors, "PREREG_ADDENDUM_1")
    n_inputs, hashed_inputs = verify_inputs(Path(args.inputs_start), Path(args.inputs_end), repo_root, errors)
    counts = verify_verdicts(Path(args.verdicts), repo_root, hashed_inputs, errors)

    print("PERSISTENCE XVERIFY CHECKER (t1229-1943fd)")
    print(f"Inputs & primary evidence hashed & unchanged: {n_inputs}")
    print(
        f"Targets checked: {counts['rows']}/19 | Quotes byte-verified: {counts['quotes_verified']}/19 | "
        f"REPORT.md §4 table matched: {counts['report_rows_matched']}/19"
    )
    print(
        "Persistence counts: "
        f"DEFECT-PERSISTS={counts['DEFECT-PERSISTS']} "
        f"DEFECT-ADDRESSED={counts['DEFECT-ADDRESSED']} "
        f"TEXT-ABSENT={counts['TEXT-ABSENT']} "
        f"UNDETERMINABLE={counts['UNDETERMINABLE']}"
    )
    print(
        "Faithfulness counts: "
        f"FAITHFUL={counts['FAITHFUL']} "
        f"NEEDS-REWORDING={counts['NEEDS-REWORDING']} "
        f"MISSING-PREMISE={counts['MISSING-PREMISE']} "
        f"ERROR-FOUND={counts['ERROR-FOUND']} "
        f"STALE-OR-SUPERSEDED={counts['STALE-OR-SUPERSEDED']}"
    )
    if errors:
        for e in errors:
            print(f"ERROR: {e}")
        print(f"RESULT: FAIL ({len(errors)} error(s))")
        return 1
    print("RESULT: PASS (0 errors)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
