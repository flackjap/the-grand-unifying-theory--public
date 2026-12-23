#!/usr/bin/env python3
"""Deterministic, stdlib-only sentence extractor for POPULAR_SCIENCE_ARTICLE.md.

Implements PREREG.md §4 independently without importing sim/lab/d3_article/*
or any t1217/t1222 scripts. Verifies tag-span conservation for [reg: ...] and
[reg-unrev: ...] against a raw regex scan of the input file.
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from dataclasses import dataclass
from pathlib import Path

TAG_SPAN_RE = re.compile(r"\[reg(?:-unrev)?:\s*[^\]]+\]")
REG_TAG_RE = re.compile(r"\[reg:\s*([^\]]+)\]")
UNREV_TAG_RE = re.compile(r"\[reg-unrev:\s*([^\]]+)\]")

HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
HR_RE = re.compile(r"^\s*(?:---+|\*\*\*+|___+)\s*$")
HTML_COMMENT_LINE_RE = re.compile(r"^\s*<!--.*-->\s*$")
IMAGE_LINE_RE = re.compile(r"^\s*!\[[^\]]*\]\([^)]*\)\s*$")
FENCE_RE = re.compile(r"^\s*(```|~~~)")
TABLE_DELIM_RE = re.compile(r"^\s*\|[\s:|-]+\|\s*$")
TABLE_ROW_RE = re.compile(r"^\s*\|.*\|\s*$")
LIST_ITEM_RE = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+(.*)$")

ABBREVIATIONS = {
    "e.g.", "i.e.", "cf.", "vs.", "etc.", "al.", "fig.", "figs.",
    "eq.", "eqs.", "sec.", "secs.", "ref.", "refs.", "no.", "nos.",
    "vol.", "pp.", "dr.", "prof.", "mr.", "mrs.", "ms.", "st.",
    "approx.", "ca.", "resp.",
}

CLOSERS = set("\"'”’)]*_`")
TRAIL_TAG_RE = re.compile(r"^(?:\s*\[reg(?:-unrev)?:\s*[^\]]+\])+\.?")


@dataclass
class Block:
    block_type: str
    section: str
    lines: list[tuple[int, str]]  # (1-indexed line_no, cleaned text)


@dataclass
class Sentence:
    sentence_id: str
    line_start: int
    line_end: int
    section: str
    block_type: str
    tag_span_count: int
    tag_spans: str
    reg_ids: str
    unrev_ids: str
    word_count: int
    text: str


def parse_blocks(raw_text: str) -> list[Block]:
    raw_lines = raw_text.splitlines()
    blocks: list[Block] = []
    section = "(Preamble / Headline)"

    i = 0
    n = len(raw_lines)

    # Optional YAML frontmatter at line 1
    if n > 0 and raw_lines[0].strip() == "---":
        j = 1
        while j < n and raw_lines[j].strip() != "---":
            j += 1
        if j < n:
            i = j + 1

    in_fence = False
    fence_marker = ""
    in_html_comment = False

    para_lines: list[tuple[int, str]] = []
    para_type: str | None = None
    in_table = False
    table_seen_header = False

    def flush_para() -> None:
        nonlocal para_lines, para_type
        if para_lines and para_type is not None:
            blocks.append(Block(block_type=para_type, section=section, lines=para_lines))
        para_lines = []
        para_type = None

    while i < n:
        line_no = i + 1
        line = raw_lines[i]
        stripped = line.strip()

        if in_html_comment:
            if "-->" in line:
                in_html_comment = False
            i += 1
            continue

        if in_fence:
            if stripped.startswith(fence_marker):
                in_fence = False
                fence_marker = ""
            i += 1
            continue

        m_fence = FENCE_RE.match(line)
        if m_fence:
            flush_para()
            in_table = False
            table_seen_header = False
            in_fence = True
            fence_marker = m_fence.group(1)
            i += 1
            continue

        if not stripped:
            flush_para()
            in_table = False
            table_seen_header = False
            i += 1
            continue

        if HTML_COMMENT_LINE_RE.match(line):
            flush_para()
            i += 1
            continue

        if stripped.startswith("<!--") and "-->" not in line:
            flush_para()
            in_html_comment = True
            i += 1
            continue

        if HR_RE.match(line):
            flush_para()
            in_table = False
            table_seen_header = False
            i += 1
            continue

        m_head = HEADING_RE.match(line)
        if m_head:
            flush_para()
            in_table = False
            table_seen_header = False
            section = m_head.group(2).strip()
            if TAG_SPAN_RE.search(section):
                blocks.append(Block(block_type="heading_tagged", section=section, lines=[(line_no, section)]))
            i += 1
            continue

        if IMAGE_LINE_RE.match(line):
            flush_para()
            if TAG_SPAN_RE.search(line):
                blocks.append(Block(block_type="image_tagged", section=section, lines=[(line_no, stripped)]))
            i += 1
            continue

        if TABLE_ROW_RE.match(line):
            flush_para()
            if TABLE_DELIM_RE.match(line):
                in_table = True
                i += 1
                continue
            cells = [c.strip() for c in stripped.strip("|").split("|")]
            joined = " — ".join(c for c in cells if c)
            if not in_table and not table_seen_header:
                table_seen_header = True
                if TAG_SPAN_RE.search(joined):
                    blocks.append(Block(block_type="table_header_tagged", section=section, lines=[(line_no, joined)]))
            else:
                blocks.append(Block(block_type="table_row", section=section, lines=[(line_no, joined)]))
            i += 1
            continue
        else:
            in_table = False
            table_seen_header = False

        if line.lstrip().startswith(">"):
            cleaned = re.sub(r"^\s*>\s?", "", line).strip()
            if not cleaned:
                flush_para()
            else:
                if para_type != "blockquote":
                    flush_para()
                    para_type = "blockquote"
                para_lines.append((line_no, cleaned))
            i += 1
            continue

        m_list = LIST_ITEM_RE.match(line)
        if m_list:
            flush_para()
            para_type = "list_item"
            para_lines.append((line_no, m_list.group(1).strip()))
            i += 1
            continue

        # Regular paragraph line (or continuation of list item)
        if para_type == "blockquote":
            flush_para()
        if para_type is None:
            para_type = "paragraph"
        para_lines.append((line_no, stripped))
        i += 1

    flush_para()
    return blocks


def compute_protected_mask(text: str) -> list[bool]:
    """Return boolean mask of character indices where punctuation must not split."""
    n = len(text)
    prot = [False] * n

    # 1. Bracketed spans [...]
    depth = 0
    for idx, ch in enumerate(text):
        if ch == "[":
            depth += 1
            prot[idx] = True
        elif ch == "]" and depth > 0:
            prot[idx] = True
            depth -= 1
        elif depth > 0:
            prot[idx] = True

    # 2. Inline code spans `...`
    for m in re.finditer(r"`[^`]+`", text):
        for idx in range(m.start(), m.end()):
            prot[idx] = True

    # 3. Inline HTML comments <!-- ... -->
    for m in re.finditer(r"<!--.*?-->", text):
        for idx in range(m.start(), m.end()):
            prot[idx] = True

    # 4. Markdown link destinations ](...)
    for m in re.finditer(r"\]\([^)]+\)", text):
        for idx in range(m.start(), m.end()):
            prot[idx] = True

    # 5. URLs and common filenames/extensions
    for m in re.finditer(r"https?://\S+|\b[\w./-]+\.(?:md|py|csv|cpp|json|txt|log|pdf|png|svg)\b", text):
        for idx in range(m.start(), m.end()):
            prot[idx] = True

    # 6. Decimal numbers, section/version numbers (e.g. 1.3, v0.2, §1.3)
    for m in re.finditer(r"(?:v|§)?\d+(?:\.\d+)+", text):
        for idx in range(m.start(), m.end()):
            prot[idx] = True

    # 7. Ellipses
    for m in re.finditer(r"\.{2,}", text):
        for idx in range(m.start(), m.end()):
            prot[idx] = True

    return prot


def is_protected_abbrev(text: str, dot_idx: int) -> bool:
    """Check if the period at dot_idx terminates a known abbreviation or paired initial."""
    # Extract the token ending at dot_idx
    start = dot_idx
    while start > 0 and (text[start - 1].isalpha() or text[start - 1] == "."):
        start -= 1
    token = text[start : dot_idx + 1].lower()
    if token in ABBREVIATIONS:
        return True
    # Paired single-letter initials like "J. A."
    if len(token) == 2 and token[0].isalpha() and token[1] == ".":
        rest = text[dot_idx + 1 :]
        if re.match(r"^\s+[A-Z]\.", rest):
            return True
    return False


def segment_block(block: Block) -> list[tuple[int, int, str]]:
    """Split a block into (line_start, line_end, sentence_text) tuples."""
    if block.block_type in {"table_row", "table_header_tagged", "heading_tagged", "image_tagged"}:
        line_no, txt = block.lines[0]
        return [(line_no, line_no, txt)]

    # Join lines with single spaces while building char->line map
    parts: list[str] = []
    char_lines: list[int] = []
    for idx, (line_no, txt) in enumerate(block.lines):
        if idx > 0:
            parts.append(" ")
            char_lines.append(line_no)
        parts.append(txt)
        char_lines.extend([line_no] * len(txt))

    full = "".join(parts)
    n = len(full)
    if n == 0:
        return []

    prot = compute_protected_mask(full)
    results: list[tuple[int, int, str]] = []
    seg_start = 0
    i = 0

    while i < n:
        ch = full[i]
        if ch in ".?!" and not prot[i]:
            if ch == "." and is_protected_abbrev(full, i):
                i += 1
                continue

            # Consume any immediate closing punctuation/quotes/emphasis
            end = i + 1
            while end < n and full[end] in CLOSERS:
                end += 1

            # Attach trailing [reg: ...] / [reg-unrev: ...] spans immediately following terminal punctuation
            m_trail = TRAIL_TAG_RE.match(full[end:])
            if m_trail:
                end += m_trail.end()

            # Check if end of block or followed by whitespace + non-empty continuation
            if end >= n:
                raw_seg = full[seg_start:end].strip()
                if raw_seg:
                    # Find first and last non-whitespace indices
                    s_idx = seg_start
                    while s_idx < end and full[s_idx].isspace():
                        s_idx += 1
                    e_idx = end - 1
                    while e_idx >= s_idx and full[e_idx].isspace():
                        e_idx -= 1
                    results.append((char_lines[s_idx], char_lines[e_idx], raw_seg))
                seg_start = end
                i = end
                continue
            elif full[end].isspace():
                raw_seg = full[seg_start:end].strip()
                if raw_seg:
                    s_idx = seg_start
                    while s_idx < end and full[s_idx].isspace():
                        s_idx += 1
                    e_idx = end - 1
                    while e_idx >= s_idx and full[e_idx].isspace():
                        e_idx -= 1
                    results.append((char_lines[s_idx], char_lines[e_idx], raw_seg))
                # Advance past whitespace
                while end < n and full[end].isspace():
                    end += 1
                seg_start = end
                i = end
                continue

        i += 1

    if seg_start < n:
        raw_seg = full[seg_start:n].strip()
        if raw_seg:
            s_idx = seg_start
            while s_idx < n and full[s_idx].isspace():
                s_idx += 1
            e_idx = n - 1
            while e_idx >= s_idx and full[e_idx].isspace():
                e_idx -= 1
            results.append((char_lines[s_idx], char_lines[e_idx], raw_seg))

    return results


def parse_ids_from_matches(matches: list[str]) -> list[str]:
    ids: list[str] = []
    for inner in matches:
        for tok in re.split(r"[,;]+", inner):
            tok = tok.strip()
            if tok:
                ids.append(tok)
    return ids


def extract_sentences(raw_text: str) -> tuple[list[Sentence], int]:
    blocks = parse_blocks(raw_text)
    sentences: list[Sentence] = []
    seq = 0
    for block in blocks:
        for line_start, line_end, txt in segment_block(block):
            seq += 1
            spans = TAG_SPAN_RE.findall(txt)
            reg_ids = parse_ids_from_matches(REG_TAG_RE.findall(txt))
            unrev_ids = parse_ids_from_matches(UNREV_TAG_RE.findall(txt))
            sentences.append(
                Sentence(
                    sentence_id=f"S{seq:03d}",
                    line_start=line_start,
                    line_end=line_end,
                    section=block.section,
                    block_type=block.block_type,
                    tag_span_count=len(spans),
                    tag_spans="; ".join(spans),
                    reg_ids="; ".join(reg_ids),
                    unrev_ids="; ".join(unrev_ids),
                    word_count=len(txt.split()),
                    text=txt,
                )
            )
    raw_span_count = len(TAG_SPAN_RE.findall(raw_text))
    extracted_span_count = sum(s.tag_span_count for s in sentences)
    if raw_span_count != extracted_span_count:
        raise ValueError(
            f"TAG_SPAN_CONSERVATION_FAILURE: raw_regex={raw_span_count} != extracted={extracted_span_count}"
        )
    return sentences, raw_span_count


def write_csv(sentences: list[Sentence], out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "sentence_id",
        "line_start",
        "line_end",
        "section",
        "block_type",
        "tag_span_count",
        "tag_spans",
        "reg_ids",
        "unrev_ids",
        "word_count",
        "text",
    ]
    with out_path.open("w", encoding="utf-8", newline="\n") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        for s in sentences:
            writer.writerow(
                {
                    "sentence_id": s.sentence_id,
                    "line_start": s.line_start,
                    "line_end": s.line_end,
                    "section": s.section,
                    "block_type": s.block_type,
                    "tag_span_count": s.tag_span_count,
                    "tag_spans": s.tag_spans,
                    "reg_ids": s.reg_ids,
                    "unrev_ids": s.unrev_ids,
                    "word_count": s.word_count,
                    "text": s.text,
                }
            )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Deterministic body-sentence extractor (PREREG §4).")
    parser.add_argument(
        "--article",
        type=Path,
        default=Path("publication/2026-12/POPULAR_SCIENCE_ARTICLE.md"),
        help="Path to POPULAR_SCIENCE_ARTICLE.md",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=Path("data/lab/d3_article_n3audit-t1223-e46c1c/sentences.csv"),
        help="Output CSV path",
    )
    args = parser.parse_args(argv)
    raw_text = args.article.read_text(encoding="utf-8")
    sentences, raw_span_count = extract_sentences(raw_text)
    write_csv(sentences, args.out)
    tagged_sents = sum(1 for s in sentences if s.tag_span_count > 0)
    print(
        f"extract_sentences: OK sentences={len(sentences)} tagged_sentences={tagged_sents} "
        f"tag_spans_conserved={raw_span_count}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
