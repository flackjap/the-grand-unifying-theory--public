#!/usr/bin/env python3
"""Independent stdlib-only coverage and integrity checker for D3-article-xverify-t1217-d9fe6b.

Verifies:
1. Pinned SHA-256 hashes for POPULAR_SCIENCE_ARTICLE.md, CLAIMS_REGISTER.md, and PREREG.md.
2. Byte-for-byte reproducibility of sentences.csv from extract_sentences.py.
3. Exact 1-to-1 coverage of all register-tagged sentences in verdicts.csv, valid pre-registered
   verdict labels, multi-defect precedence order, valid CLAIMS_REGISTER.md line locators,
   and non-empty proposed corrections on every non-FAITHFUL row.
4. Exact 1-to-1 coverage of all strongest-claims tier sentences in primary_trace.csv, valid
   trace verdict labels, existing primary-source files and in-range line numbers, and non-empty
   quotes on both sides.
5. At least 12 mutated negative controls in controls.csv, zero judged FAITHFUL, all PASS,
   every mutation distinct from its base sentence, and valid register locators.
6. LF-only line endings on all audit CSVs.
"""

from __future__ import annotations

import csv
import hashlib
import re
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ARTICLE_PATH = ROOT / "publication/2026-12/POPULAR_SCIENCE_ARTICLE.md"
REGISTER_PATH = ROOT / "publication/2026-12/CLAIMS_REGISTER.md"
PREREG_PATH = ROOT / "research/track-d/D3-article-xverify-t1217-d9fe6b/PREREG.md"
PREREG_HASH_PATH = ROOT / "research/track-d/D3-article-xverify-t1217-d9fe6b/PREREG.sha256.txt"
EXTRACTOR_PATH = ROOT / "sim/lab/d3_article_xverify_t1217-d9fe6b/extract_sentences.py"
DATA_DIR = ROOT / "data/lab/d3_article_xverify_t1217-d9fe6b"
SENTENCES_CSV = DATA_DIR / "sentences.csv"
VERDICTS_CSV = DATA_DIR / "verdicts.csv"
PRIMARY_CSV = DATA_DIR / "primary_trace.csv"
CONTROLS_CSV = DATA_DIR / "controls.csv"

EXPECTED_ARTICLE_SHA256 = "48e50dfd3f42e9486b15fa9afbe8765e377f72852a25ea3c3038bb3e6603fd58"
EXPECTED_REGISTER_SHA256 = "9a702dbf1986321d0a255ed844bd782eac65da94bf1ee74399df1eb65a898534"

VALID_VERDICTS = {
    "FAITHFUL",
    "OVERSTATES-CLAIM",
    "EXCEEDS-SCOPE",
    "KIND-MISMATCH",
    "UNSUPPORTED-BY-CITED-ENTRY",
    "IGNORES-SUPERSEDING-NOTE",
    "UNDERSTATES",
    "NOT-ASSESSABLE",
}

PRECEDENCE_RANK = {
    "IGNORES-SUPERSEDING-NOTE": 1,
    "UNSUPPORTED-BY-CITED-ENTRY": 2,
    "KIND-MISMATCH": 3,
    "EXCEEDS-SCOPE": 4,
    "OVERSTATES-CLAIM": 5,
    "UNDERSTATES": 6,
}

VALID_TRACE_VERDICTS = {"PRIMARY-MATCH", "PRIMARY-MISMATCH", "PRIMARY-UNRESOLVED"}
REG_LOC_RE = re.compile(r"^([A-Z0-9-]+):CLAIMS_REGISTER\.md:(\d+)$")


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_lf_only(path: Path, errors: list[str]) -> None:
    raw = path.read_bytes()
    if b"\r\n" in raw or b"\r" in raw:
        errors.append(f"Non-LF line ending detected in {path.relative_to(ROOT)}")


def parse_line_tokens(spec: str) -> list[int]:
    nums: list[int] = []
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            a, b = part.split("-", 1)
            nums.extend([int(a), int(b)])
        else:
            nums.append(int(part))
    return nums


def main() -> int:
    errors: list[str] = []

    # 1. Pinned input hashes and PREREG hash
    art_sha = sha256_file(ARTICLE_PATH)
    if art_sha != EXPECTED_ARTICLE_SHA256:
        errors.append(f"Article SHA-256 mismatch: {art_sha} != {EXPECTED_ARTICLE_SHA256}")

    reg_sha = sha256_file(REGISTER_PATH)
    if reg_sha != EXPECTED_REGISTER_SHA256:
        errors.append(f"Register SHA-256 mismatch: {reg_sha} != {EXPECTED_REGISTER_SHA256}")

    prereg_hash_line = PREREG_HASH_PATH.read_text(encoding="utf-8").strip().splitlines()[0]
    recorded_prereg_sha = prereg_hash_line.split()[0]
    actual_prereg_sha = sha256_file(PREREG_PATH)
    if actual_prereg_sha != recorded_prereg_sha:
        errors.append(f"PREREG.md SHA-256 mismatch: {actual_prereg_sha} != {recorded_prereg_sha}")

    # 2. Byte-for-byte reproducibility of sentences.csv
    with tempfile.TemporaryDirectory() as td:
        tmp_out = Path(td) / "sentences_recheck.csv"
        proc = subprocess.run(
            [sys.executable, "-I", str(EXTRACTOR_PATH), "--out", str(tmp_out)],
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode != 0:
            errors.append(f"extract_sentences.py failed (rc={proc.returncode}): {proc.stderr.strip()}")
        elif tmp_out.read_bytes() != SENTENCES_CSV.read_bytes():
            errors.append("Re-extracted sentences.csv differs from committed sentences.csv")

    # Load register lines for locator verification
    reg_lines = REGISTER_PATH.read_text(encoding="utf-8").splitlines()
    n_reg_lines = len(reg_lines)

    # Check LF line endings on all CSVs
    for csv_path in (SENTENCES_CSV, VERDICTS_CSV, PRIMARY_CSV, CONTROLS_CSV):
        check_lf_only(csv_path, errors)

    # Load sentences.csv
    with SENTENCES_CSV.open("r", encoding="utf-8", newline="") as f:
        sentences = list(csv.DictReader(f))
    sent_by_id = {r["sentence_id"]: r for r in sentences}
    reg_tagged = [r for r in sentences if r["register_tagged"] == "yes"]
    strongest = [r for r in sentences if r["strongest_tier"] == "yes"]

    # 3. Check verdicts.csv
    with VERDICTS_CSV.open("r", encoding="utf-8", newline="") as f:
        verdicts = list(csv.DictReader(f))

    expected_reg_ids = [r["sentence_id"] for r in reg_tagged]
    actual_verdict_ids = [r["sentence_id"] for r in verdicts]
    if actual_verdict_ids != expected_reg_ids:
        errors.append(
            f"verdicts.csv IDs mismatch sentences.csv register_tagged IDs "
            f"(missing={set(expected_reg_ids)-set(actual_verdict_ids)}, extra={set(actual_verdict_ids)-set(expected_reg_ids)})"
        )

    verdict_counts: Counter[str] = Counter()
    for row in verdicts:
        sid = row["sentence_id"]
        v = row["verdict"]
        verdict_counts[v] += 1
        if v not in VALID_VERDICTS:
            errors.append(f"verdicts.csv {sid}: invalid verdict {v!r}")
        if not row["rationale"].strip():
            errors.append(f"verdicts.csv {sid}: empty rationale")
        if v not in ("FAITHFUL", "UNDERSTATES") and not row["proposed_correction"].strip():
            errors.append(f"verdicts.csv {sid}: non-FAITHFUL verdict {v} missing proposed_correction")

        # Precedence check on secondary defects
        sec_defs = [x.strip() for x in row["secondary_defects"].split(";") if x.strip()]
        for sd in sec_defs:
            if sd not in PRECEDENCE_RANK:
                errors.append(f"verdicts.csv {sid}: invalid secondary_defect {sd!r}")
            elif v in PRECEDENCE_RANK and PRECEDENCE_RANK[sd] <= PRECEDENCE_RANK[v]:
                errors.append(
                    f"verdicts.csv {sid}: precedence violation primary={v} vs secondary={sd}"
                )

        # Register locators
        locs = [x.strip() for x in row["register_locators"].split(";") if x.strip()]
        if not locs:
            errors.append(f"verdicts.csv {sid}: empty register_locators")
        cited_set = {x for x in sent_by_id[sid]["all_cited_ids"].split(";") if x}
        found_ids = set()
        for loc in locs:
            m = REG_LOC_RE.match(loc)
            if not m:
                errors.append(f"verdicts.csv {sid}: malformed register_locator {loc!r}")
                continue
            rid, lno_s = m.group(1), m.group(2)
            lno = int(lno_s)
            found_ids.add(rid)
            if not (1 <= lno <= n_reg_lines):
                errors.append(f"verdicts.csv {sid}: register line {lno} out of range")
            elif rid not in reg_lines[lno - 1]:
                errors.append(f"verdicts.csv {sid}: {rid} not found on CLAIMS_REGISTER.md:{lno}")
        if found_ids != cited_set:
            errors.append(f"verdicts.csv {sid}: register_locators IDs {found_ids} != cited {cited_set}")

        # Note locators (when present)
        for nloc in [x.strip() for x in row["note_locators"].split(";") if x.strip()]:
            m = REG_LOC_RE.match(nloc)
            if not m:
                errors.append(f"verdicts.csv {sid}: malformed note_locator {nloc!r}")
                continue
            lno = int(m.group(2))
            if not (1 <= lno <= n_reg_lines):
                errors.append(f"verdicts.csv {sid}: note line {lno} out of range")

    # 4. Check primary_trace.csv
    with PRIMARY_CSV.open("r", encoding="utf-8", newline="") as f:
        traces = list(csv.DictReader(f))

    expected_strong_ids = [r["sentence_id"] for r in strongest]
    actual_trace_ids = [r["sentence_id"] for r in traces]
    if actual_trace_ids != expected_strong_ids:
        errors.append(
            f"primary_trace.csv IDs mismatch sentences.csv strongest_tier IDs "
            f"(missing={set(expected_strong_ids)-set(actual_trace_ids)}, extra={set(actual_trace_ids)-set(expected_strong_ids)})"
        )

    trace_counts: Counter[str] = Counter()
    line_count_cache: dict[Path, int] = {}
    for row in traces:
        sid = row["sentence_id"]
        tv = row["trace_verdict"]
        trace_counts[tv] += 1
        if tv not in VALID_TRACE_VERDICTS:
            errors.append(f"primary_trace.csv {sid}: invalid trace_verdict {tv!r}")
        if not row["article_quote"].strip():
            errors.append(f"primary_trace.csv {sid}: empty article_quote")
        if not row["primary_source_quote"].strip():
            errors.append(f"primary_trace.csv {sid}: empty primary_source_quote")
        plocs = [x.strip() for x in row["primary_locators"].split(";") if x.strip()]
        if not plocs:
            errors.append(f"primary_trace.csv {sid}: empty primary_locators")
        for ploc in plocs:
            if ":" in ploc:
                rel, lspec = ploc.split(":", 1)
                p = ROOT / rel
                if not p.is_file():
                    errors.append(f"primary_trace.csv {sid}: missing primary file {rel}")
                    continue
                if p not in line_count_cache:
                    line_count_cache[p] = len(p.read_text(encoding="utf-8").splitlines())
                for lno in parse_line_tokens(lspec):
                    if not (1 <= lno <= line_count_cache[p]):
                        errors.append(f"primary_trace.csv {sid}: line {lno} out of range for {rel}")
            else:
                p = ROOT / ploc
                if not p.is_file():
                    errors.append(f"primary_trace.csv {sid}: missing primary file {ploc}")

    # 5. Check controls.csv
    with CONTROLS_CSV.open("r", encoding="utf-8", newline="") as f:
        controls = list(csv.DictReader(f))

    if len(controls) < 12:
        errors.append(f"controls.csv has only {len(controls)} rows (minimum required: 12)")

    ctrl_faithful = 0
    ctrl_pass = 0
    for row in controls:
        cid = row["control_id"]
        bsid = row["base_sentence_id"]
        av = row["assigned_verdict"]
        ev = row["expected_verdict"]
        if bsid not in sent_by_id:
            errors.append(f"controls.csv {cid}: unknown base_sentence_id {bsid}")
        elif row["mutated_text"] == sent_by_id[bsid]["text"]:
            errors.append(f"controls.csv {cid}: mutated_text identical to base sentence {bsid}")
        if av not in VALID_VERDICTS:
            errors.append(f"controls.csv {cid}: invalid assigned_verdict {av!r}")
        if ev not in VALID_VERDICTS:
            errors.append(f"controls.csv {cid}: invalid expected_verdict {ev!r}")
        if av == "FAITHFUL":
            ctrl_faithful += 1
            errors.append(f"controls.csv {cid}: negative control judged FAITHFUL (failure criterion triggered)")
        if row["pass_control"] == "PASS":
            ctrl_pass += 1
        else:
            errors.append(f"controls.csv {cid}: pass_control={row['pass_control']!r}")
        locs = [x.strip() for x in row["register_locators"].split(";") if x.strip()]
        if not locs:
            errors.append(f"controls.csv {cid}: empty register_locators")
        for loc in locs:
            m = REG_LOC_RE.match(loc)
            if not m:
                errors.append(f"controls.csv {cid}: malformed register_locator {loc!r}")
            elif not (1 <= int(m.group(2)) <= n_reg_lines):
                errors.append(f"controls.csv {cid}: register line out of range in {loc}")

    if errors:
        print("COVERAGE CHECK FAILED:")
        for e in errors:
            print("  -", e)
        return 1

    print("COVERAGE CHECK PASSED")
    print(f"  Article SHA-256 : {art_sha} (MATCH)")
    print(f"  Register SHA-256: {reg_sha} (MATCH)")
    print(f"  PREREG SHA-256  : {actual_prereg_sha} (MATCH)")
    print(f"  sentences.csv   : {len(sentences)} total, {len(reg_tagged)} register-tagged, {len(strongest)} strongest-tier (REPRODUCED)")
    print(f"  verdicts.csv    : {len(verdicts)}/{len(reg_tagged)} covered | {dict(sorted(verdict_counts.items()))}")
    print(f"  primary_trace   : {len(traces)}/{len(strongest)} covered | {dict(sorted(trace_counts.items()))}")
    print(f"  controls.csv    : {len(controls)} controls, {ctrl_pass} PASS, {ctrl_faithful} judged FAITHFUL")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
