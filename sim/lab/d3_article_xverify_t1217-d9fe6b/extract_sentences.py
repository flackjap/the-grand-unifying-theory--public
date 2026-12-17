#!/usr/bin/env python3
"""Independent, deterministic body-sentence extractor for POPULAR_SCIENCE_ARTICLE.md.

Implements the sentence-splitting and tag-parsing rules documented in
sim/lab/d3_article/README.md (revision 2) independently, without importing
or modifying sim/lab/d3_article/*.

Verifies the pinned SHA-256 of publication/2026-12/POPULAR_SCIENCE_ARTICLE.md
and writes data/lab/d3_article_xverify_t1217-d9fe6b/sentences.csv.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import re
import sys
from pathlib import Path

EXPECTED_ARTICLE_SHA256 = (
    "48e50dfd3f42e9486b15fa9afbe8765e377f72852a25ea3c3038bb3e6603fd58"
)
DEFAULT_ARTICLE = Path("publication/2026-12/POPULAR_SCIENCE_ARTICLE.md")
DEFAULT_OUT = Path("data/lab/d3_article_xverify_t1217-d9fe6b/sentences.csv")

PROTECTED_ABBREVS = (
    "e.g.",
    "i.e.",
    "et al.",
    "cf.",
    "vs.",
    "Eq.",
    "Eqs.",
    "Fig.",
    "No.",
    "approx.",
)

# Tag patterns per sim/lab/d3_article/README.md
TAG_RE = re.compile(
    r"\[(?:"
    r"(?P<reg>reg):\s*(?P<reg_body>[^\[\]]+)"
    r"|(?P<reg_unrev>reg-unrev):\s*(?P<reg_unrev_body>[^\[\]]+)"
    r"|(?P<withdrawn>withdrawn):\s*(?P<withdrawn_body>[^\[\]]+)"
    r"|(?P<established>ESTABLISHED):\s*(?P<established_body>[^\[\]]+)"
    r"|(?P<provenance>PROVENANCE):\s*(?P<provenance_body>[^\[\]]+)"
    r"|(?P<placeholder>PLACEHOLDER):\s*(?P<placeholder_body>[^\[\]]+)"
    r"|(?P<hypothesis>HYPOTHESIS)"
    r"|(?P<open_question>OPEN_QUESTION)"
    r")\]"
)

# Strongest-claims tier verdict words in §§4–7 (case-insensitive word-boundary per PREREG)
VERDICT_WORD_RE = re.compile(
    r"\b(?:UNDECIDED|INCONCLUSIVE|CERTIFIED|INDEX-ZERO-PROVEN|UNCERTIFIED|fail(?:s|ed|ing|ure|ures)?|hold(?:s|ing)?|held)\b",
    re.IGNORECASE,
)
DIGIT_RE = re.compile(r"\d")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def split_sentences(paragraph: str) -> list[str]:
    """Split a paragraph into sentences per README.md rev. 2 rule.

    Splits after '.', '!' or '?' (optionally followed by closing quotes,
    brackets or '*') and whitespace, whatever the next character's case.
    Protects listed abbreviations and bracketed tags / inline comments.
    """
    sentinel_dot = "\uE001"
    sentinel_ws = "\uE002"

    work = paragraph.strip()

    # Protect bracketed tags [...] and inline HTML comments <!-- ... -->
    def _mask_span(m: re.Match[str]) -> str:
        return m.group(0).replace(".", sentinel_dot).replace(" ", sentinel_ws)

    work = re.sub(r"<!--.*?-->", _mask_span, work)
    work = re.sub(r"\[[^\[\]]+\]", _mask_span, work)

    # Protect listed abbreviations
    for abbr in PROTECTED_ABBREVS:
        pattern = r"(?<![A-Za-z])" + re.escape(abbr)
        masked = abbr.replace(".", sentinel_dot).replace(" ", sentinel_ws)
        work = re.sub(pattern, masked, work)

    # Split after sentence-ending punctuation (+ optional closing punctuation) + whitespace
    result: list[str] = []
    boundaries = [
        m.span()
        for m in re.finditer(r'(?<=[.!?])["\'\u201d\u2019\)\]\*]*\s+', work)
    ]
    start = 0
    for b_start, b_end in boundaries:
        # Keep closing punctuation (non-whitespace) with the sentence before whitespace
        seg = work[start:b_end]
        seg_stripped = seg.rstrip()
        if seg_stripped:
            result.append(
                seg_stripped.replace(sentinel_dot, ".").replace(sentinel_ws, " ")
            )
        start = b_end
    tail = work[start:].strip()
    if tail:
        result.append(tail.replace(sentinel_dot, ".").replace(sentinel_ws, " "))
    return result


def parse_tags(sentence: str) -> tuple[list[str], list[str], list[str], list[str]]:
    """Return (tag_types, reg_ids, reg_unrev_ids, withdrawn_ids) in appearance order."""
    tag_types: list[str] = []
    reg_ids: list[str] = []
    reg_unrev_ids: list[str] = []
    withdrawn_ids: list[str] = []

    for m in TAG_RE.finditer(sentence):
        if m.group("reg"):
            tag_types.append("reg")
            ids = [x.strip() for x in m.group("reg_body").split(",") if x.strip()]
            reg_ids.extend(ids)
        elif m.group("reg_unrev"):
            tag_types.append("reg-unrev")
            ids = [x.strip() for x in m.group("reg_unrev_body").split(",") if x.strip()]
            reg_unrev_ids.extend(ids)
        elif m.group("withdrawn"):
            tag_types.append("withdrawn")
            ids = [x.strip() for x in m.group("withdrawn_body").split(",") if x.strip()]
            withdrawn_ids.extend(ids)
        elif m.group("established"):
            tag_types.append("ESTABLISHED")
        elif m.group("provenance"):
            tag_types.append("PROVENANCE")
        elif m.group("placeholder"):
            tag_types.append("PLACEHOLDER")
        elif m.group("hypothesis"):
            tag_types.append("HYPOTHESIS")
        elif m.group("open_question"):
            tag_types.append("OPEN_QUESTION")

    # Deduplicate tag_types preserving first-seen order
    seen: set[str] = set()
    uniq_types: list[str] = []
    for t in tag_types:
        if t not in seen:
            seen.add(t)
            uniq_types.append(t)
    return uniq_types, reg_ids, reg_unrev_ids, withdrawn_ids


def strip_tags_and_comments(sentence: str) -> str:
    """Return visible prose text with tags, UNREVIEWED marker, and HTML comments removed."""
    s = re.sub(r"<!--.*?-->", "", sentence)
    s = TAG_RE.sub("", s)
    s = s.replace("[UNREVIEWED \u2013 not eligible for release text]", "")
    s = re.sub(r"\s+", " ", s).strip()
    return s


def in_strongest_tier(
    section: str,
    in_headline: bool,
    is_register_tagged: bool,
    sentence_text: str,
) -> tuple[bool, str]:
    """Determine strongest-claims tier membership per pre-registered definition."""
    if not is_register_tagged:
        return False, ""
    reasons: list[str] = []
    if in_headline:
        reasons.append("headline_zone")
    if section == "What this draft does not yet support":
        reasons.append("not_yet_supported")
    if re.match(r"^[4567]\.", section):
        prose = strip_tags_and_comments(sentence_text)
        if DIGIT_RE.search(prose):
            reasons.append("sec4_7_digit")
        if VERDICT_WORD_RE.search(prose):
            reasons.append("sec4_7_verdict_word")
    return bool(reasons), ";".join(reasons)


def extract(article_path: Path, expected_sha256: str | None = EXPECTED_ARTICLE_SHA256) -> list[dict[str, str]]:
    actual_sha = sha256_file(article_path)
    if expected_sha256 is not None and actual_sha != expected_sha256:
        raise ValueError(
            f"Article SHA-256 mismatch: expected {expected_sha256}, got {actual_sha}"
        )

    raw_text = article_path.read_text(encoding="utf-8")
    lines = raw_text.splitlines()

    # Count raw [reg: ...] and [reg-unrev: ...] occurrences across entire file for sanity check
    raw_reg_tags = re.findall(r"\[reg(?:-unrev)?:\s*[^\[\]]+\]", raw_text)

    rows: list[dict[str, str]] = []
    section = "Title block"
    seen_first_h2 = False
    in_headline_marker = False
    sent_num = 0
    captured_reg_tag_count = 0

    for lineno, raw_line in enumerate(lines, start=1):
        line = raw_line.strip()
        if not line:
            continue
        if line == "<!-- HEADLINE-BEGIN -->":
            in_headline_marker = True
            continue
        if line == "<!-- HEADLINE-END -->":
            in_headline_marker = False
            continue
        if line.startswith("<!--") and line.endswith("-->"):
            continue
        if line.startswith("*Editorial:*"):
            continue
        if line.startswith("#"):
            # Track section headings
            if line.startswith("## "):
                seen_first_h2 = True
                section = line[3:].strip()
            continue

        # Structural headline zone: before first ## heading OR inside ## Conclusions
        in_headline = in_headline_marker or (not seen_first_h2) or (section == "Conclusions")

        sentences = split_sentences(line)
        for idx_in_line, sent in enumerate(sentences, start=1):
            sent_num += 1
            tag_types, reg_ids, reg_unrev_ids, withdrawn_ids = parse_tags(sent)
            all_cited = reg_ids + reg_unrev_ids
            is_reg_tagged = bool(all_cited)
            captured_reg_tag_count += len(re.findall(r"\[reg(?:-unrev)?:\s*[^\[\]]+\]", sent))
            strongest, strongest_reason = in_strongest_tier(
                section, in_headline, is_reg_tagged, sent
            )
            rows.append(
                {
                    "sentence_id": f"S{sent_num:03d}",
                    "line": str(lineno),
                    "sent_in_line": str(idx_in_line),
                    "section": section,
                    "headline_zone": "yes" if in_headline else "no",
                    "register_tagged": "yes" if is_reg_tagged else "no",
                    "strongest_tier": "yes" if strongest else "no",
                    "strongest_reason": strongest_reason,
                    "tag_types": ";".join(tag_types),
                    "reg_ids": ";".join(reg_ids),
                    "reg_unrev_ids": ";".join(reg_unrev_ids),
                    "withdrawn_ids": ";".join(withdrawn_ids),
                    "all_cited_ids": ";".join(all_cited),
                    "text": sent,
                }
            )

    if captured_reg_tag_count != len(raw_reg_tags):
        raise RuntimeError(
            f"Tag capture mismatch: raw file has {len(raw_reg_tags)} reg/reg-unrev tags, "
            f"extracted {captured_reg_tag_count}"
        )

    return rows


def write_csv(rows: list[dict[str, str]], out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "sentence_id",
        "line",
        "sent_in_line",
        "section",
        "headline_zone",
        "register_tagged",
        "strongest_tier",
        "strongest_reason",
        "tag_types",
        "reg_ids",
        "reg_unrev_ids",
        "withdrawn_ids",
        "all_cited_ids",
        "text",
    ]
    with out_path.open("w", encoding="utf-8", newline="\n") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--article", type=Path, default=DEFAULT_ARTICLE)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    parser.add_argument(
        "--skip-hash-check",
        action="store_true",
        help="Skip pinned SHA-256 check (for testing mutated scratch copies only).",
    )
    args = parser.parse_args(argv)

    expected = None if args.skip_hash_check else EXPECTED_ARTICLE_SHA256
    rows = extract(args.article, expected_sha256=expected)
    write_csv(rows, args.out)

    total = len(rows)
    reg_tagged = sum(1 for r in rows if r["register_tagged"] == "yes")
    strongest = sum(1 for r in rows if r["strongest_tier"] == "yes")
    other_tagged = sum(
        1 for r in rows if r["register_tagged"] == "no" and r["tag_types"] != ""
    )
    untagged = sum(1 for r in rows if r["tag_types"] == "")
    print(
        f"EXTRACTED OK: total={total}, register_tagged={reg_tagged}, "
        f"strongest_tier={strongest}, non_reg_tagged={other_tagged}, untagged={untagged}, "
        f"out={args.out}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
