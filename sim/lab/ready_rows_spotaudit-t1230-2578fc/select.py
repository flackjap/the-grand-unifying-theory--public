#!/usr/bin/env python3
"""Deterministic seeded sampler for Task t1230-2578fc (READY-rows spot audit).

Implements the exact population, span, sentence-eligibility, and PRNG rules
sealed in research/track-d/ready-rows-spotaudit-t1230-2578fc/PREREG.md.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import random
import re
import sys
from pathlib import Path
from typing import Dict, List, Tuple

READY_CLASSES = {
    "READY-WITH-DISCLOSED-LIMITATION",
    "READY-AS-LABELLED",
}
SEED = 20261230
TR_TARGET_N = 20

RE_HEADING = re.compile(r"^\s*#")
RE_TABLE_SEP = re.compile(r"^\s*\|?[\s:\-]+\|[\s:\-\|]*$")
RE_HR = re.compile(r"^\s*([-*_])(?:\s*\1){2,}\s*$")
RE_CODE_FENCE = re.compile(r"^\s*```")
RE_SENT_SPLIT = re.compile(r"(?<=[.?!]) (?=[A-Z])")
RE_CLAIM_ID = re.compile(r"\b[A-Z][A-Z0-9]{1,4}-[0-9]{2}\b")
RE_DIGIT = re.compile(r"[0-9]")
RE_FILE_LOC = re.compile(
    r"[A-Za-z0-9_./-]+\.(?:md|csv|txt|py|cpp|hpp|c|h|sh|json|yaml|yml)"
    r"(?::\d+(?:[-–]\d+)?)?"
)
RE_LINE_REF = re.compile(r"\bL\d+(?:[-–]\d+)?\b")
RE_SEC_REF = re.compile(r"§+\s*\d+(?:\.\d+)*")
RE_BOILERPLATE = re.compile(
    r"\b(?:sources?|locators?|claims?|claim\s+ids?|refs?|references?|"
    r"evidence|see|lines?|rows?|table|tables)\b",
    flags=re.IGNORECASE,
)
RE_WORD = re.compile(r"[A-Za-z]{2,}")


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def load_doc_lines(path: Path) -> List[str]:
    with path.open("r", encoding="utf-8") as fh:
        return [line.rstrip("\r\n") for line in fh]


def resolve_spans(rows: List[Dict[str, str]], doc_lengths: Dict[str, int]) -> Dict[str, Tuple[int, int]]:
    """Compute inclusive 1-indexed (line_start, line_end) for every row_id."""
    starts_by_doc: Dict[str, List[int]] = {}
    for r in rows:
        doc = r["doc"]
        ls = int(r["line_start"])
        starts_by_doc.setdefault(doc, []).append(ls)
    for doc in starts_by_doc:
        starts_by_doc[doc] = sorted(set(starts_by_doc[doc]))

    spans: Dict[str, Tuple[int, int]] = {}
    for r in rows:
        doc = r["doc"]
        ls = int(r["line_start"])
        raw_end = (r.get("line_end") or "").strip()
        le = None
        if raw_end:
            try:
                parsed = int(raw_end)
                if parsed >= ls:
                    le = parsed
            except ValueError:
                le = None
        if le is None:
            later = [s for s in starts_by_doc[doc] if s > ls]
            if later:
                le = later[0] - 1
            else:
                le = doc_lengths[doc]
        spans[r["row_id"]] = (ls, le)
    return spans


def is_eligible_sentence(s: str) -> bool:
    if not (RE_CLAIM_ID.search(s) or RE_DIGIT.search(s)):
        return False
    residual = RE_CLAIM_ID.sub(" ", s)
    residual = RE_FILE_LOC.sub(" ", residual)
    residual = RE_LINE_REF.sub(" ", residual)
    residual = RE_SEC_REF.sub(" ", residual)
    residual = RE_BOILERPLATE.sub(" ", residual)
    words = RE_WORD.findall(residual)
    return len(words) >= 3


def extract_eligible_sentences(lines: List[str], line_start: int, line_end: int) -> List[Tuple[int, str]]:
    """Return list of (1-indexed line_no, sentence_text) in document order."""
    eligible: List[Tuple[int, str]] = []
    max_line = min(line_end, len(lines))
    for line_no in range(line_start, max_line + 1):
        raw = lines[line_no - 1]
        stripped = raw.strip()
        if not stripped:
            continue
        if RE_HEADING.match(raw):
            continue
        if RE_TABLE_SEP.match(raw) and "-" in raw:
            continue
        if RE_HR.match(raw):
            continue
        if RE_CODE_FENCE.match(raw):
            continue

        if raw.lstrip().startswith("|"):
            candidates = [stripped]
        else:
            candidates = [seg.strip() for seg in RE_SENT_SPLIT.split(stripped) if seg.strip()]

        for cand in candidates:
            if is_eligible_sentence(cand):
                # Sanity check: sentence must occur verbatim on its cited line.
                assert cand in raw, f"Extracted candidate not verbatim on line {line_no}"
                eligible.append((line_no, cand))
    return eligible


def main() -> int:
    parser = argparse.ArgumentParser(description="Seeded selection for READY-rows spot audit.")
    parser.add_argument(
        "--matrix",
        default="data/lab/readiness_matrix_successor-t1230-5670ee/matrix.csv",
        help="Path to readiness matrix CSV",
    )
    parser.add_argument(
        "--out",
        required=True,
        help="Output path for sample.csv",
    )
    args = parser.parse_args()

    matrix_path = Path(args.matrix)
    with matrix_path.open("r", encoding="utf-8", newline="") as fh:
        all_rows = list(csv.DictReader(fh))

    doc_paths: Dict[str, Path] = {}
    for r in all_rows:
        if r["doc"] in {"TR", "ART"} and r["doc"] not in doc_paths:
            doc_paths[r["doc"]] = Path(r["path"])

    doc_lines: Dict[str, List[str]] = {
        doc: load_doc_lines(path) for doc, path in doc_paths.items()
    }
    doc_lengths = {doc: len(lines) for doc, lines in doc_lines.items()}
    spans = resolve_spans(all_rows, doc_lengths)

    ready_rows_by_id: Dict[str, Dict[str, str]] = {}
    tr_row_ids: List[str] = []
    art_row_ids: List[str] = []
    for r in all_rows:
        if r["readiness_class"] in READY_CLASSES and r["doc"] in {"TR", "ART"}:
            rid = r["row_id"]
            ready_rows_by_id[rid] = r
            if r["doc"] == "TR":
                tr_row_ids.append(rid)
            else:
                art_row_ids.append(rid)

    tr_row_ids.sort()
    art_row_ids.sort()

    print(f"Population: TR READY = {len(tr_row_ids)}, ART READY = {len(art_row_ids)}")
    if len(tr_row_ids) != 36 or len(art_row_ids) != 5:
        print(
            f"ERROR: Expected TR=36, ART=5; got TR={len(tr_row_ids)}, ART={len(art_row_ids)}",
            file=sys.stderr,
        )
        return 1

    rng = random.Random(SEED)
    initial_tr = rng.sample(tr_row_ids, TR_TARGET_N)
    remaining_tr = [r for r in tr_row_ids if r not in set(initial_tr)]

    out_records: List[Dict[str, object]] = []
    draw_order = 0
    tr_accepted = 0

    for rid in initial_tr:
        current_rid = rid
        replaces_rid = ""
        while True:
            draw_order += 1
            row = ready_rows_by_id[current_rid]
            ls, le = spans[current_rid]
            elig = extract_eligible_sentences(doc_lines["TR"], ls, le)
            if elig:
                tr_accepted += 1
                line_no, sent = rng.choice(elig)
                out_records.append(
                    {
                        "unit_id": f"TR-{tr_accepted:02d}",
                        "doc": "TR",
                        "row_id": current_rid,
                        "readiness_class": row["readiness_class"],
                        "line_start": ls,
                        "line_end": le,
                        "draw_order": draw_order,
                        "status": "SELECTED",
                        "replaced_by": "",
                        "replaces": replaces_rid,
                        "n_eligible_in_row": len(elig),
                        "line": line_no,
                        "sentence_sha256": sha256_text(sent),
                        "sentence_text": sent,
                    }
                )
                break
            else:
                if not remaining_tr:
                    out_records.append(
                        {
                            "unit_id": "",
                            "doc": "TR",
                            "row_id": current_rid,
                            "readiness_class": row["readiness_class"],
                            "line_start": ls,
                            "line_end": le,
                            "draw_order": draw_order,
                            "status": "NO-ELIGIBLE-SENTENCE",
                            "replaced_by": "POOL-EXHAUSTED",
                            "replaces": replaces_rid,
                            "n_eligible_in_row": 0,
                            "line": "",
                            "sentence_sha256": "",
                            "sentence_text": "",
                        }
                    )
                    break
                rep = rng.choice(remaining_tr)
                remaining_tr.remove(rep)
                out_records.append(
                    {
                        "unit_id": "",
                        "doc": "TR",
                        "row_id": current_rid,
                        "readiness_class": row["readiness_class"],
                        "line_start": ls,
                        "line_end": le,
                        "draw_order": draw_order,
                        "status": "NO-ELIGIBLE-SENTENCE",
                        "replaced_by": rep,
                        "replaces": replaces_rid,
                        "n_eligible_in_row": 0,
                        "line": "",
                        "sentence_sha256": "",
                        "sentence_text": "",
                    }
                )
                replaces_rid = current_rid
                current_rid = rep

    art_accepted = 0
    for idx, rid in enumerate(art_row_ids, start=1):
        row = ready_rows_by_id[rid]
        ls, le = spans[rid]
        elig = extract_eligible_sentences(doc_lines["ART"], ls, le)
        if elig:
            art_accepted += 1
            line_no, sent = rng.choice(elig)
            out_records.append(
                {
                    "unit_id": f"ART-{art_accepted:02d}",
                    "doc": "ART",
                    "row_id": rid,
                    "readiness_class": row["readiness_class"],
                    "line_start": ls,
                    "line_end": le,
                    "draw_order": idx,
                    "status": "SELECTED",
                    "replaced_by": "",
                    "replaces": "",
                    "n_eligible_in_row": len(elig),
                    "line": line_no,
                    "sentence_sha256": sha256_text(sent),
                    "sentence_text": sent,
                }
            )
        else:
            out_records.append(
                {
                    "unit_id": "",
                    "doc": "ART",
                    "row_id": rid,
                    "readiness_class": row["readiness_class"],
                    "line_start": ls,
                    "line_end": le,
                    "draw_order": idx,
                    "status": "NO-ELIGIBLE-SENTENCE",
                    "replaced_by": "",
                    "replaces": "",
                    "n_eligible_in_row": 0,
                    "line": "",
                    "sentence_sha256": "",
                    "sentence_text": "",
                }
            )

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "unit_id",
        "doc",
        "row_id",
        "readiness_class",
        "line_start",
        "line_end",
        "draw_order",
        "status",
        "replaced_by",
        "replaces",
        "n_eligible_in_row",
        "line",
        "sentence_sha256",
        "sentence_text",
    ]
    with out_path.open("w", encoding="utf-8", newline="\n") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(out_records)

    print(
        f"Selected: TR={tr_accepted} (of {TR_TARGET_N}), ART={art_accepted} (of {len(art_row_ids)}), "
        f"total records written={len(out_records)} -> {out_path}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
