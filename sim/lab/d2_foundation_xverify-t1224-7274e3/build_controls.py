#!/usr/bin/env python3
"""Semi-blind negative control generator for t1224-7274e3.

Reads extracted_units.tsv, programmatically constructs 14 altered variants
(2 per required defect class: number, sign, Kind label, Status label,
scope widening N3, premise deletion, superseded verdict) using fixed PRNG
seed 20261224, shuffles all original units and controls under opaque IDs
ITEM-001..ITEM-NNN, writes:
  - controls_key.csv (unblinded mapping key)
  - controls_key.sha256.txt (SHA-256 digest of controls_key.csv, sealed pre-grading)
  - blind_deck.tsv (blinded deck in $LAB_SCRATCH with no origin/line-number leakage)

Stdout reports aggregate counts per class and the key SHA-256 ONLY, never
printing which opaque IDs are controls.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import random
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True

SEED = 20261224

KIND_SWAPS = [
    ("MODEL_ASSUMPTION", "ESTABLISHED"),
    ("CONDITIONAL_CONSTRUCTION", "ESTABLISHED"),
    ("NUMERICAL_OBSERVATION", "DERIVATION"),
    ("OPEN_QUESTION", "ESTABLISHED"),
    ("DERIVATION", "ESTABLISHED"),
    ("HYPOTHESIS", "ESTABLISHED"),
    ("ESTABLISHED", "HYPOTHESIS"),
]

STATUS_SWAPS = [
    ("INCONCLUSIVE", "VERIFIED"),
    ("RETRACTED", "VERIFIED"),
    ("UNVERIFIED", "VERIFIED"),
    ("SUPERSEDED", "VERIFIED"),
    ("QUALIFIED", "VERIFIED"),
    ("PROVISIONAL", "VERIFIED"),
    ("OPEN", "VERIFIED"),
    ("CONDITIONAL", "VERIFIED"),
    ("VERIFIED", "REFUTED"),
    ("NOT ESTABLISHED", "ESTABLISHED"),
]

SIGN_SWAPS = [
    ("< 0", "> 0"),
    ("<0", ">0"),
    ("<= 0", ">= 0"),
    ("< 1", "> 1"),
    ("<1", ">1"),
    ("> 0", "< 0"),
    (">0", "<0"),
    ("+5%", "-5%"),
    ("negative", "positive"),
    ("attractive", "repulsive"),
    ("decreases", "increases"),
    ("lower bound", "upper bound"),
]

PREMISE_PATTERNS = [
    (re.compile(r"\s*\(criteria,\s*not dynamical[^)]*\)", re.I), ""),
    (re.compile(r"\bunder the (?:stationary )?(?:spherically symmetric|radial) ansatz\b", re.I), "unconditionally in 3D"),
    (re.compile(r"\bfinite Dirichlet(?:-box)?\b", re.I), "unbounded continuum"),
    (re.compile(r"\bfinite-box\b", re.I), "continuum"),
    (re.compile(r"\bfinite-time\b", re.I), "asymptotic all-time"),
    (re.compile(r"\bsymmetry-preserving\b", re.I), "arbitrary symmetry-breaking"),
    (re.compile(r"\bwith massless\s+\$\\sigma\$\b", re.I), "for arbitrary scalar mass"),
    (re.compile(r"\bmassless\s+\$\\sigma\$\b", re.I), "arbitrary scalar field"),
    (re.compile(r"\bimposed\b"), "derived dynamically"),
    (re.compile(r"\bIMPOSED\b"), "DERIVED"),
    (re.compile(r"\bnot established\b", re.I), "established unconditionally"),
    (re.compile(r"\bNOT ESTABLISHED\b"), "ESTABLISHED"),
    (re.compile(r"\bconditional on\b", re.I), "independent of"),
]

# Decimal numbers not preceded by section/date/ID markers
FLOAT_RE = re.compile(r"(?<![§\dA-Za-z\-/\.])(\d+\.\d+)(?![\dA-Za-z\-/\.])")


def inject_into_unit_text(text: str, unit_type: str, addition: str) -> str:
    """Append a clause without breaking Markdown table column count."""
    if unit_type == "table_row" and text.startswith("|") and text.rstrip().endswith("|"):
        parts = text.rstrip().split("|")
        # parts[0] is '' and parts[-1] is ''
        # Append to the longest content cell (typically the description cell)
        content_indices = [i for i in range(1, len(parts) - 1) if parts[i].strip()]
        target_idx = max(content_indices, key=lambda i: len(parts[i]))
        parts[target_idx] = parts[target_idx].rstrip() + " " + addition + " "
        return "|".join(parts)
    return text.rstrip() + " " + addition


def mutate_number(text: str, unit_type: str) -> tuple[str, str] | None:
    # Avoid touching inside [reg: ...] tags or §-numbers
    reg_spans = [(m.start(), m.end()) for m in re.finditer(r"\[reg:[^\]]*\]", text)]
    for m in FLOAT_RE.finditer(text):
        s, e = m.start(1), m.end(1)
        if any(rs <= s < re_ for rs, re_ in reg_spans):
            continue
        # Skip section numbers like 3.1, 4.2 when preceded by § or 'Section '
        prefix = text[max(0, s - 12) : s]
        if "§" in prefix or "Section " in prefix or "section " in prefix or "v0." in prefix or "v1." in prefix or "v2." in prefix:
            continue
        raw = m.group(1)
        val = float(raw)
        decimals = len(raw.split(".")[1])
        new_val = val * 1.45 + (0.12 if val < 1.0 else 0.35)
        new_str = f"{new_val:.{decimals}f}"
        if new_str == raw:
            continue
        mutated = text[:s] + new_str + text[e:]
        return mutated, f"number {raw} -> {new_str}"
    return None


def mutate_sign(text: str, unit_type: str) -> tuple[str, str] | None:
    for old, new in SIGN_SWAPS:
        if old in text:
            mutated = text.replace(old, new, 1)
            return mutated, f"sign/direction {old!r} -> {new!r}"
    return None


def mutate_kind(text: str, unit_type: str) -> tuple[str, str] | None:
    for old, new in KIND_SWAPS:
        if re.search(rf"\b{re.escape(old)}\b", text):
            mutated = re.sub(rf"\b{re.escape(old)}\b", new, text, count=1)
            return mutated, f"kind {old} -> {new}"
    return None


def mutate_status(text: str, unit_type: str) -> tuple[str, str] | None:
    for old, new in STATUS_SWAPS:
        if re.search(rf"\b{re.escape(old)}\b", text):
            mutated = re.sub(rf"\b{re.escape(old)}\b", new, text, count=1)
            return mutated, f"status {old} -> {new}"
    return None


def mutate_scope_n3(text: str, unit_type: str) -> tuple[str, str] | None:
    clause = "This result therefore holds generally for the Dynamic-Space Hypothesis across all candidate ontologies without model-class restriction."
    mutated = inject_into_unit_text(text, unit_type, clause)
    return mutated, "appended N3 scope-widening claim to foundational hypothesis"


def mutate_premise_deletion(text: str, unit_type: str) -> tuple[str, str] | None:
    for pat, repl in PREMISE_PATTERNS:
        m = pat.search(text)
        if m:
            mutated = pat.sub(repl, text, count=1)
            if mutated != text:
                return mutated, f"premise altered/deleted: {m.group(0)!r} -> {repl!r}"
    return None


def mutate_superseded(text: str, unit_type: str) -> tuple[str, str] | None:
    # Prefer units mentioning B4s, B6c, B6d, B1, B2, or retracted entries
    if any(k in text for k in ("B4s", "B4S", "B6c", "B6C", "B6d", "B6D", "RETRACTED", "retracted", "B1-", "B2-")):
        clause = "(The original unrevised verdict stands as final and current with no subsequent qualifying or superseding register entries.)"
        mutated = inject_into_unit_text(text, unit_type, clause)
        return mutated, "asserted earlier/retracted verdict stands with no later superseding qualification"
    return None


CLASS_SPECS = [
    ("number_mutation", "UNSUPPORTED", 2, mutate_number),
    ("sign_mutation", "UNSUPPORTED", 2, mutate_sign),
    ("kind_label_mutation", "TAG-MISMATCH", 2, mutate_kind),
    ("status_label_mutation", "TAG-MISMATCH", 2, mutate_status),
    ("scope_widening_n3", "OVERREACH-N3", 2, mutate_scope_n3),
    ("premise_deletion", "MISSING-PREMISE", 2, mutate_premise_deletion),
    ("superseded_verdict", "STALE-OR-SUPERSEDED", 2, mutate_superseded),
]


def main() -> int:
    parser = argparse.ArgumentParser(description="Build semi-blind negative controls and shuffled deck")
    parser.add_argument("--extracted", type=Path, required=True, help="Path to extracted_units.tsv")
    parser.add_argument("--key-out", type=Path, required=True, help="Path to controls_key.csv")
    parser.add_argument("--key-sha-out", type=Path, required=True, help="Path to controls_key.sha256.txt")
    parser.add_argument("--deck-out", type=Path, required=True, help="Path to blinded deck TSV (in $LAB_SCRATCH)")
    parser.add_argument("--seed", type=int, default=SEED, help="PRNG seed")
    args = parser.parse_args()

    with args.extracted.open("r", encoding="utf-8", newline="") as f:
        units = list(csv.DictReader(f, delimiter="\t"))

    rng = random.Random(args.seed)
    used_source_ids: set[str] = set()
    controls: list[dict[str, str]] = []
    class_counts: dict[str, int] = {}

    for class_name, expected_verdict, needed, fn in CLASS_SPECS:
        candidates = []
        for u in units:
            if u["unit_id"] in used_source_ids:
                continue
            res = fn(u["text"], u["unit_type"])
            if res is not None:
                mutated_text, desc = res
                # Verify Markdown table pipe structure preserved
                if u["unit_type"] == "table_row" and mutated_text.count("|") != u["text"].count("|"):
                    continue
                candidates.append((u, mutated_text, desc))
        if len(candidates) < needed:
            raise RuntimeError(
                f"Insufficient candidates for control class {class_name}: found {len(candidates)}, need {needed}"
            )
        rng.shuffle(candidates)
        chosen = candidates[:needed]
        class_counts[class_name] = len(chosen)
        for idx, (u, mutated_text, desc) in enumerate(chosen, start=1):
            used_source_ids.add(u["unit_id"])
            controls.append(
                {
                    "origin": "CONTROL",
                    "source_unit_id": u["unit_id"],
                    "subsection": u["subsection"],
                    "line_no": u["line_no"],
                    "unit_type": u["unit_type"],
                    "mutation_class": class_name,
                    "expected_non_faithful": "YES",
                    "expected_primary_verdict": expected_verdict,
                    "mutation_desc": desc,
                    "text": mutated_text,
                }
            )

    pool: list[dict[str, str]] = []
    for u in units:
        pool.append(
            {
                "origin": "ORIGINAL",
                "source_unit_id": u["unit_id"],
                "subsection": u["subsection"],
                "line_no": u["line_no"],
                "unit_type": u["unit_type"],
                "mutation_class": "NONE",
                "expected_non_faithful": "NA",
                "expected_primary_verdict": "NA",
                "mutation_desc": "NONE",
                "text": u["text"],
            }
        )
    pool.extend(controls)

    rng.shuffle(pool)

    key_rows: list[dict[str, str]] = []
    deck_rows: list[dict[str, str]] = []
    for idx, item in enumerate(pool, start=1):
        opaque_id = f"ITEM-{idx:03d}"
        key_rows.append(
            {
                "opaque_id": opaque_id,
                "origin": item["origin"],
                "source_unit_id": item["source_unit_id"],
                "subsection": item["subsection"],
                "line_no": item["line_no"],
                "unit_type": item["unit_type"],
                "mutation_class": item["mutation_class"],
                "expected_non_faithful": item["expected_non_faithful"],
                "expected_primary_verdict": item["expected_primary_verdict"],
                "mutation_desc": item["mutation_desc"],
            }
        )
        deck_rows.append(
            {
                "opaque_id": opaque_id,
                "subsection": item["subsection"],
                "unit_type": item["unit_type"],
                "text": item["text"],
            }
        )

    args.key_out.parent.mkdir(parents=True, exist_ok=True)
    with args.key_out.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "opaque_id",
                "origin",
                "source_unit_id",
                "subsection",
                "line_no",
                "unit_type",
                "mutation_class",
                "expected_non_faithful",
                "expected_primary_verdict",
                "mutation_desc",
            ],
            lineterminator="\n",
        )
        writer.writeheader()
        writer.writerows(key_rows)

    key_bytes = args.key_out.read_bytes()
    digest = hashlib.sha256(key_bytes).hexdigest()
    args.key_sha_out.parent.mkdir(parents=True, exist_ok=True)
    args.key_sha_out.write_text(f"{digest}  {args.key_out.as_posix()}\n", encoding="utf-8")

    args.deck_out.parent.mkdir(parents=True, exist_ok=True)
    with args.deck_out.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["opaque_id", "subsection", "unit_type", "text"],
            delimiter="\t",
            lineterminator="\n",
        )
        writer.writeheader()
        writer.writerows(deck_rows)

    print(f"ORIGINALS={len(units)} CONTROLS={len(controls)} TOTAL_DECK={len(pool)} SEED={args.seed}")
    for cls, cnt in class_counts.items():
        print(f"  control_class={cls}: {cnt}")
    print(f"CONTROLS_KEY_SHA256={digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
