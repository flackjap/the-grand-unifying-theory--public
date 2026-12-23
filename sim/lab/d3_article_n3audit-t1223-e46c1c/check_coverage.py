#!/usr/bin/env python3
"""Coverage, schema, superseding-note, and integrity checker for t1223-e46c1c.

Enforces PREREG.md §§3–6:
- 1:1 sentence coverage between sentences.csv and verdicts.csv (no missing/orphan IDs)
- Closed 6-category verdict enum, precedence, one-sentence reason and word-count bound
- Tag-span conservation against the article file
- Exact (sentence_id, entry_id) coverage in superseding_check.csv and consistency with verdicts.csv
- Optional cryptographic verification of PREREG.sha256.txt, inputs_sha256.txt, and SHA256SUMS.txt
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import re
import sys
from pathlib import Path

VALID_VERDICTS = {
    "OK",
    "N3-OVERREACH",
    "KIND-OVERSTATEMENT",
    "SUPERSEDED-RELIANCE",
    "AMBIGUOUS",
    "NOT-ASSESSABLE",
}

VALID_SUPERSEDING_VERDICTS = {
    "NO-SUPERSEDING-NOTE",
    "CONSISTENT-WITH-NOTE",
    "SUPERSEDED-RELIANCE",
    "AMBIGUOUS-NOTE",
    "MISSING-ENTRY",
}

TAG_SPAN_RE = re.compile(r"\[reg(?:-unrev)?:\s*[^\]]+\]")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def parse_sha256_file(path: Path) -> list[tuple[str, str]]:
    entries: list[tuple[str, str]] = []
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line:
            continue
        parts = re.split(r"\s+", line, maxsplit=1)
        if len(parts) != 2:
            raise ValueError(f"Malformed SHA256 line in {path}: {raw_line}")
        entries.append((parts[0].lower(), parts[1].strip()))
    return entries


def split_ids(cell: str) -> list[str]:
    return [x.strip() for x in cell.split(";") if x.strip()]


def count_reason_sentences(reason: str) -> int:
    """Heuristic check that reason is strictly one sentence (no internal sentence breaks)."""
    s = reason.strip()
    if not s:
        return 0
    # Strip bracketed spans and decimal/version numbers so they don't count as breaks
    cleaned = re.sub(r"\[[^\]]*\]", "", s)
    cleaned = re.sub(r"\d+\.\d+", "NUM", cleaned)
    # Remove trailing sentence-ending punctuation
    cleaned = re.sub(r"[.?!]+\s*$", "", cleaned)
    # Count internal period/question/exclamation followed by space and uppercase letter
    internal_breaks = re.findall(r"[.?!]\s+[A-Z]", cleaned)
    return 1 + len(internal_breaks)


def verify_inputs_hashes(
    inputs_sha_path: Path,
    article_path: Path,
    register_path: Path,
    base_dir: Path,
) -> list[str]:
    errors: list[str] = []
    entries = parse_sha256_file(inputs_sha_path)
    expected_map = {rel: digest for digest, rel in entries}

    # Check article specifically
    art_key = "publication/2026-12/POPULAR_SCIENCE_ARTICLE.md"
    if art_key in expected_map:
        actual = sha256_file(article_path)
        if actual != expected_map[art_key]:
            errors.append(
                f"ARTICLE_HASH_MISMATCH: expected={expected_map[art_key]} actual={actual}"
            )
    else:
        errors.append(f"ARTICLE_HASH_MISMATCH: missing key {art_key} in {inputs_sha_path}")

    # Check register specifically
    reg_key = "publication/2026-12/CLAIMS_REGISTER.md"
    if reg_key in expected_map:
        actual = sha256_file(register_path)
        if actual != expected_map[reg_key]:
            errors.append(
                f"REGISTER_HASH_MISMATCH: expected={expected_map[reg_key]} actual={actual}"
            )
    else:
        errors.append(f"REGISTER_HASH_MISMATCH: missing key {reg_key} in {inputs_sha_path}")

    # Check any remaining listed inputs
    for digest, rel in entries:
        if rel in (art_key, reg_key):
            continue
        p = base_dir / rel
        if not p.exists():
            errors.append(f"INPUT_MISSING: {rel}")
        else:
            actual = sha256_file(p)
            if actual != digest:
                errors.append(f"INPUT_HASH_MISMATCH: {rel} expected={digest} actual={actual}")
    return errors


def verify_sha256sums(sums_path: Path, data_root: Path) -> list[str]:
    errors: list[str] = []
    for digest, rel in parse_sha256_file(sums_path):
        # Support either repo-relative path or basename inside data_root
        p = Path(rel)
        if not p.exists():
            p = data_root / Path(rel).name
        if not p.exists():
            errors.append(f"SHA256SUMS_MISMATCH: missing file {rel}")
            continue
        actual = sha256_file(p)
        if actual != digest:
            errors.append(
                f"SHA256SUMS_MISMATCH: {rel} expected={digest} actual={actual}"
            )
    return errors


def run_check(
    article_path: Path,
    register_path: Path,
    sentences_path: Path,
    verdicts_path: Path,
    superseding_path: Path,
    prereg_path: Path | None,
    prereg_sha_path: Path | None,
    inputs_sha_path: Path | None,
    sha256sums_path: Path | None,
    base_dir: Path,
    totals_out: Path | None,
) -> tuple[int, list[str], dict[str, int]]:
    errors: list[str] = []

    # 1. PREREG hash check
    if prereg_path and prereg_sha_path:
        entries = parse_sha256_file(prereg_sha_path)
        if not entries:
            errors.append("PREREG_HASH_MISMATCH: empty PREREG.sha256.txt")
        else:
            exp = entries[0][0]
            act = sha256_file(prereg_path)
            if act != exp:
                errors.append(f"PREREG_HASH_MISMATCH: expected={exp} actual={act}")

    # 2. Pinned inputs hash check
    if inputs_sha_path:
        errors.extend(verify_inputs_hashes(inputs_sha_path, article_path, register_path, base_dir))

    # 3. SHA256SUMS check
    if sha256sums_path:
        errors.extend(verify_sha256sums(sha256sums_path, verdicts_path.parent))

    # 4. Load sentences.csv and check tag-span conservation
    with sentences_path.open("r", encoding="utf-8", newline="") as fh:
        sent_rows = list(csv.DictReader(fh))
    sent_by_id = {}
    for row in sent_rows:
        sid = row["sentence_id"]
        if sid in sent_by_id:
            errors.append(f"DUPLICATE_SENTENCE_ID: {sid}")
        sent_by_id[sid] = row

    raw_article = article_path.read_text(encoding="utf-8")
    raw_span_count = len(TAG_SPAN_RE.findall(raw_article))
    extracted_span_count = sum(int(r["tag_span_count"]) for r in sent_rows)
    if raw_span_count != extracted_span_count:
        errors.append(
            f"TAG_SPAN_CONSERVATION_FAILURE: raw={raw_span_count} extracted={extracted_span_count}"
        )

    # 5. Load verdicts.csv and verify 1:1 coverage and rubric rules
    with verdicts_path.open("r", encoding="utf-8", newline="") as fh:
        verd_rows = list(csv.DictReader(fh))
    verd_by_id = {}
    counts = {v: 0 for v in sorted(VALID_VERDICTS)}

    for row in verd_rows:
        sid = row["sentence_id"]
        if sid in verd_by_id:
            errors.append(f"DUPLICATE_VERDICT_ID: {sid}")
        verd_by_id[sid] = row

        if sid not in sent_by_id:
            errors.append(f"ORPHAN_VERDICT: {sid}")
            continue

        verdict = row["verdict"].strip()
        if verdict not in VALID_VERDICTS:
            errors.append(f"INVALID_VERDICT: {sid} verdict={verdict!r}")
            continue
        counts[verdict] += 1

        sec_flags = split_ids(row.get("secondary_flags", ""))
        for sf in sec_flags:
            if sf not in VALID_VERDICTS or sf == "OK":
                errors.append(f"INVALID_SECONDARY_FLAG: {sid} flag={sf!r}")

        if verdict != "OK":
            reason = row.get("reason", "").strip()
            prop = row.get("proposed_rewording", "").strip()
            if not reason:
                errors.append(f"MISSING_REASON: {sid}")
            elif count_reason_sentences(reason) != 1:
                errors.append(f"MULTI_SENTENCE_REASON: {sid} reason={reason!r}")
            if verdict == "AMBIGUOUS" and ("Reading 1" not in reason or "Reading 2" not in reason):
                errors.append(f"AMBIGUOUS_MISSING_READINGS: {sid}")
            if not prop:
                errors.append(f"MISSING_PROPOSED_REWORDING: {sid}")
            else:
                orig_wc = int(sent_by_id[sid]["word_count"])
                prop_wc = len(prop.split())
                if abs(prop_wc - orig_wc) > orig_wc:
                    errors.append(
                        f"REWORDING_LENGTH_VIOLATION: {sid} orig_wc={orig_wc} prop_wc={prop_wc}"
                    )

    for sid in sent_by_id:
        if sid not in verd_by_id:
            errors.append(f"MISSING_VERDICT: {sid}")

    # 6. Check superseding_check.csv coverage and cross-consistency
    expected_pairs: list[tuple[str, str]] = []
    for row in sent_rows:
        sid = row["sentence_id"]
        seen: set[str] = set()
        for col in ("reg_ids", "unrev_ids"):
            for eid in split_ids(row[col]):
                if eid not in seen:
                    seen.add(eid)
                    expected_pairs.append((sid, eid))

    with superseding_path.open("r", encoding="utf-8", newline="") as fh:
        sup_rows = list(csv.DictReader(fh))

    sup_pairs: dict[tuple[str, str], dict[str, str]] = {}
    for row in sup_rows:
        pair = (row["sentence_id"].strip(), row["entry_id"].strip())
        if pair in sup_pairs:
            errors.append(f"DUPLICATE_SUPERSEDING_PAIR: {pair}")
        sup_pairs[pair] = row
        sv = row["verdict"].strip()
        if sv not in VALID_SUPERSEDING_VERDICTS:
            errors.append(f"INVALID_SUPERSEDING_VERDICT: {pair} verdict={sv!r}")
        if sv == "SUPERSEDED-RELIANCE" and pair[0] in verd_by_id:
            pv = verd_by_id[pair[0]]["verdict"].strip()
            sfs = split_ids(verd_by_id[pair[0]].get("secondary_flags", ""))
            if pv != "SUPERSEDED-RELIANCE" and "SUPERSEDED-RELIANCE" not in sfs:
                errors.append(f"SUPERSEDING_VERDICT_MISMATCH: {pair} primary={pv}")
        if sv == "AMBIGUOUS-NOTE" and pair[0] in verd_by_id:
            pv = verd_by_id[pair[0]]["verdict"].strip()
            if pv == "OK":
                errors.append(f"AMBIGUOUS_NOTE_WITH_OK_VERDICT: {pair}")
        if sv == "MISSING-ENTRY" and pair[0] in verd_by_id:
            pv = verd_by_id[pair[0]]["verdict"].strip()
            if pv == "OK":
                errors.append(f"MISSING_ENTRY_WITH_OK_VERDICT: {pair}")

    expected_set = set(expected_pairs)
    actual_set = set(sup_pairs.keys())
    for pair in sorted(expected_set - actual_set):
        errors.append(f"MISSING_SUPERSEDING_PAIR: {pair[0]}:{pair[1]}")
    for pair in sorted(actual_set - expected_set):
        errors.append(f"ORPHAN_SUPERSEDING_PAIR: {pair[0]}:{pair[1]}")

    stats = {
        "total_sentences": len(sent_rows),
        "tagged_sentences": sum(1 for r in sent_rows if int(r["tag_span_count"]) > 0),
        "untagged_sentences": sum(1 for r in sent_rows if int(r["tag_span_count"]) == 0),
        "tag_spans_conserved": raw_span_count,
        "superseding_pairs": len(sup_rows),
        "superseding_with_dated_note": sum(
            1 for r in sup_rows if r["governing_note_rev"].strip() != "none"
        ),
        "non_ok_total": sum(v for k, v in counts.items() if k != "OK"),
        **{f"verdict_{k}": v for k, v in counts.items()},
    }

    if totals_out and not errors:
        totals_out.parent.mkdir(parents=True, exist_ok=True)
        with totals_out.open("w", encoding="utf-8", newline="\n") as fh:
            w = csv.writer(fh, lineterminator="\n")
            w.writerow(["metric", "value"])
            for k, v in stats.items():
                w.writerow([k, v])

    return (0 if not errors else 1), errors, stats


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Coverage and integrity checker for t1223-e46c1c.")
    p.add_argument("--article", type=Path, default=Path("publication/2026-12/POPULAR_SCIENCE_ARTICLE.md"))
    p.add_argument("--register", type=Path, default=Path("publication/2026-12/CLAIMS_REGISTER.md"))
    p.add_argument("--sentences", type=Path, default=Path("data/lab/d3_article_n3audit-t1223-e46c1c/sentences.csv"))
    p.add_argument("--verdicts", type=Path, default=Path("data/lab/d3_article_n3audit-t1223-e46c1c/verdicts.csv"))
    p.add_argument("--superseding", type=Path, default=Path("data/lab/d3_article_n3audit-t1223-e46c1c/superseding_check.csv"))
    p.add_argument("--prereg", type=Path, default=Path("research/track-d/D3-article-n3audit-t1223-e46c1c/PREREG.md"))
    p.add_argument("--prereg-sha", type=Path, default=Path("research/track-d/D3-article-n3audit-t1223-e46c1c/PREREG.sha256.txt"))
    p.add_argument("--inputs-sha", type=Path, default=None)
    p.add_argument("--sha256sums", type=Path, default=None)
    p.add_argument("--base-dir", type=Path, default=Path("."))
    p.add_argument("--totals-out", type=Path, default=None)
    args = p.parse_args(argv)

    code, errors, stats = run_check(
        article_path=args.article,
        register_path=args.register,
        sentences_path=args.sentences,
        verdicts_path=args.verdicts,
        superseding_path=args.superseding,
        prereg_path=args.prereg,
        prereg_sha_path=args.prereg_sha,
        inputs_sha_path=args.inputs_sha,
        sha256sums_path=args.sha256sums,
        base_dir=args.base_dir,
        totals_out=args.totals_out,
    )
    if code == 0:
        print(
            f"check_coverage: PASS sentences={stats['total_sentences']} "
            f"non_ok={stats['non_ok_total']} tag_spans={stats['tag_spans_conserved']} "
            f"superseding_pairs={stats['superseding_pairs']}"
        )
    else:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        print(f"check_coverage: FAIL errors={len(errors)}", file=sys.stderr)
    return code


if __name__ == "__main__":
    sys.exit(main())
