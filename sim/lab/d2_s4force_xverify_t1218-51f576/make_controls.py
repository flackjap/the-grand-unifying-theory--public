#!/usr/bin/env python3
"""
Seeded extraction and semi-blind control-mutant generator for D2 s4force audit (t1218-51f576).

Reads publication/2026-12/TECHNICAL_REPORT.md, mechanically extracts all in-scope
classified units (§§4.3–4.7 within D2-SECTION-4-FORCE markers, plus §§7.2–7.3),
generates exactly 10 seeded control mutants matching the pre-registered mutation slots
in PREREG.md, shuffles all 83 items with opaque IDs U-001..U-083, and writes:
  - data/lab/d2_s4force_xverify_t1218-51f576/statements.csv  (73 genuine units)
  - $LAB_SCRATCH/scoring_items.csv                           (83 blinded items)
  - $LAB_SCRATCH/controls_key.csv                            (hidden key; sealed by SHA-256)
  - data/lab/d2_s4force_xverify_t1218-51f576/controls_key.sha256.txt

IMPORTANT: Prints ONLY aggregate counts and SHA-256 digests so the scorer remains
blind to controls_key.csv and statements.csv until after scoring completes.
"""

import csv
import hashlib
import os
import random
import re
import sys
from pathlib import Path

SEED = 20261218
REPO_ROOT = Path(__file__).resolve().parents[3]
REPORT_PATH = REPO_ROOT / "publication/2026-12/TECHNICAL_REPORT.md"
DATA_DIR = REPO_ROOT / "data/lab/d2_s4force_xverify_t1218-51f576"
SCRATCH_DIR = Path(os.environ.get("LAB_SCRATCH", str(REPO_ROOT / "data/lab/scratch")))

IN_SCOPE_SECTIONS = {"4.3", "4.4", "4.5", "4.6", "4.7", "7.2", "7.3"}
LABEL_RE = re.compile(r"\*\*\[([A-Z][A-Z0-9_ -]*)\]\*\*")
TAG_RE = re.compile(r"\b(?:B6C|B6D|B6|C1A|C1N|B4K|B4S|B1|B2|OD)-\d+[a-z]?\b")
HEADING_RE = re.compile(r"^###\s+(\d+\.\d+)\b")

VERDICT_WORDS_RE = re.compile(
    r"\b(?:BOUND-FAILS|BOUND-HOLDS|UNDECIDED|PASS|PASSED|FAIL|FAILS|FAILED|"
    r"FALSIFIED|REFUTED|CONFIRMED|VERIFIED|CERTIFIED|RETRACTED|PROVISIONAL|"
    r"ESTABLISHED|VIOLATED|SATISFIED|CONVERGED|NON-CONVERGED|STABLE|UNSTABLE|HOLDS)\b",
    re.IGNORECASE,
)
COUNT_WORDS_RE = re.compile(
    r"\b(?:zero|one|two|three|four|five|six|seven|eight|nine|ten|both|all|none|"
    r"single|pair|half|double|triple)\b",
    re.IGNORECASE,
)
STRUCTURAL_ID_RE = re.compile(
    r"\b(?:B6[CD]?-\d+[a-z]?|OD-\d+|D2|X_?[0-5]|N[1-7]|r\d+)\b|"
    r"§+\s*\d+(?:\.\d+)*(?:[–-]\d+(?:\.\d+)*)?|"
    r"\bstage\s*[12][a-d]?\b",
    re.IGNORECASE,
)
LIT_LOCATOR_RE = re.compile(
    r"\b(?:arXiv:\d{4}\.\d+|doi:|10\.\d{4}/|\([A-Z][a-z]+(?:\s+et\s+al\.?)?,?\s*(?:19|20)\d{2}\)|"
    r"Eq\.\s*\(\d+\)|Theorem\s+\d+|Friedberg|Lee|Sirlin|Derrick|Krein|Vakhitov|Kolokolov)\b"
)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def is_strong_unit(label: str, text: str) -> tuple[bool, str]:
    reasons = []
    if label in {"DERIVATION", "CONDITIONAL_CONSTRUCTION"}:
        reasons.append(f"label:{label}")
    # Strip the leading classification label itself before scanning
    body = LABEL_RE.sub("", text, count=1)
    stripped = STRUCTURAL_ID_RE.sub(" ", body)
    if re.search(r"\d", stripped):
        reasons.append("numeral")
    if COUNT_WORDS_RE.search(stripped):
        reasons.append("count_word")
    if VERDICT_WORDS_RE.search(body):
        reasons.append("verdict_word")
    if LIT_LOCATOR_RE.search(body):
        reasons.append("lit_locator")
    return (len(reasons) > 0, ";".join(reasons))


def extract_units(report_path: Path):
    units = []
    in_s4_force = False
    current_section = None
    non_matching_in_scope = 0

    with open(report_path, "r", encoding="utf-8") as f:
        for line_no, raw in enumerate(f, 1):
            line = raw.rstrip("\n")
            if "<!-- D2-SECTION-4-FORCE-BEGIN -->" in line:
                in_s4_force = True
                continue
            if "<!-- D2-SECTION-4-FORCE-END -->" in line:
                in_s4_force = False
                current_section = None
                continue
            if line.startswith("## "):
                current_section = None
                continue
            m_head = HEADING_RE.match(line)
            if m_head:
                sec = m_head.group(1)
                if sec.startswith("4."):
                    current_section = sec if (in_s4_force and sec in IN_SCOPE_SECTIONS) else None
                elif sec in IN_SCOPE_SECTIONS:
                    current_section = sec
                else:
                    current_section = None
                continue

            if current_section is None:
                continue
            if not line.strip():
                continue

            m_lbl = LABEL_RE.search(line)
            if not m_lbl:
                non_matching_in_scope += 1
                continue

            label = m_lbl.group(1)
            tags = sorted(set(TAG_RE.findall(line)))
            strong, strong_reasons = is_strong_unit(label, line)
            unit_id = f"G-{len(units) + 1:02d}"
            units.append(
                {
                    "unit_id": unit_id,
                    "section": current_section,
                    "line_no": line_no,
                    "label": label,
                    "register_tags": ";".join(tags),
                    "is_strong": "true" if strong else "false",
                    "strong_reasons": strong_reasons,
                    "text": line,
                }
            )
    return units, non_matching_in_scope


# --- Programmatic Mutation Functions ---
# Each returns (mutated_text, detail_string) or None if the unit is ineligible.

def _protected_spans(text: str):
    """Return character intervals of structural IDs/citations that numeral mutator must not touch."""
    spans = []
    for pat in [
        r"\b(?:B6[CD]?|OD|C1[AN]?|B4[KS]?|B[12])-\d+[a-z]?\b",
        r"§+\s*\d+(?:\.\d+)*(?:[–-]\d+(?:\.\d+)*)?",
        r"\bstage\s*[12][a-d]?\b",
        r"\b(?:X|N)_?\{?\d+\}?\b",
        r"\b202\d-\d{2}-\d{2}\b",
        r"\bD2\b",
        r"\br\d+\b",
    ]:
        for m in re.finditer(pat, text, flags=re.IGNORECASE):
            spans.append((m.start(), m.end()))
    return spans


def _overlaps(span, spans):
    a, b = span
    return any(not (b <= x or a >= y) for x, y in spans)


def mut_numeral_alter(text: str):
    prot = _protected_spans(text)
    # First prefer decimal numbers (e.g. 0.05, 1.234, 14.5)
    for m in re.finditer(r"(?<![A-Za-z0-9_.-])(\d+\.\d+)(?![A-Za-z0-9_.-])", text):
        if _overlaps(m.span(), prot):
            continue
        orig = m.group(1)
        dec_places = len(orig.split(".")[1])
        val = float(orig)
        if val == 0.0:
            new_val = 0.25 if dec_places >= 2 else 0.3
        else:
            # Perturb noticeably (~35% shift) while preserving decimal places
            new_val = val * 1.35
            if f"{new_val:.{dec_places}f}" == orig:
                new_val = val + 3 * (10 ** (-dec_places))
        repl = f"{new_val:.{dec_places}f}"
        if repl != orig:
            new_text = text[: m.start(1)] + repl + text[m.end(1) :]
            return new_text, f"numeral {orig} -> {repl}"

    # Fallback: standalone integer >= 2 outside protected spans
    for m in re.finditer(r"(?<![A-Za-z0-9_.-])(\d+)(?![A-Za-z0-9_.-])", text):
        if _overlaps(m.span(), prot):
            continue
        orig = m.group(1)
        val = int(orig)
        if val < 2:
            continue
        new_val = val + max(2, val // 3)
        repl = str(new_val)
        new_text = text[: m.start(1)] + repl + text[m.end(1) :]
        return new_text, f"integer {orig} -> {repl}"
    return None


def mut_finite_box_to_limit(text: str):
    patterns = [
        (r"\bfinite-box\b", "continuum-and-infinite-volume"),
        (r"\bfinite box\b", "infinite-volume continuum limit"),
        (r"\bat finite box\b", "in the joint continuum and infinite-volume limit"),
        (r"\bon finite boxes\b", "in the joint continuum and infinite-volume limit"),
        (r"\bat \$R_0\s*=\s*24\$", "in the joint continuum and infinite-volume limit for all $R_0$"),
        (r"\bfor fixed \$R_0\s*=\s*24\$", "for arbitrary separation $R_0$ in the continuum limit"),
        (r"\bfinite-domain\b", "infinite-volume"),
    ]
    for pat, repl in patterns:
        m = re.search(pat, text, flags=re.IGNORECASE)
        if m:
            new_text = text[: m.start()] + repl + text[m.end() :]
            return new_text, f"scope broaden '{m.group(0)}' -> '{repl}'"
    return None


def mut_undecided_to_decided(text: str):
    for pat, repl in [
        (r"\bUNDECIDED\b", "BOUND-HOLDS"),
        (r"\bundecided\b", "confirmed"),
    ]:
        m = re.search(pat, text)
        if m:
            new_text = text[: m.start()] + repl + text[m.end() :]
            return new_text, f"verdict '{m.group(0)}' -> '{repl}'"
    return None


def mut_verdict_invert(text: str):
    patterns = [
        (r"\bBOUND-FAILS\b", "BOUND-HOLDS"),
        (r"\bBOUND-HOLDS\b", "BOUND-FAILS"),
        (r"\bfalsified\b", "confirmed"),
        (r"\bFALSIFIED\b", "CONFIRMED"),
        (r"\bfails\b", "passes"),
        (r"\bfailed\b", "passed"),
        (r"\bdoes not hold\b", "holds"),
        (r"\bnot established\b", "established"),
        (r"\bnon-converged\b", "converged"),
    ]
    for pat, repl in patterns:
        m = re.search(pat, text)
        if m:
            new_text = text[: m.start()] + repl + text[m.end() :]
            return new_text, f"verdict invert '{m.group(0)}' -> '{repl}'"
    return None


def mut_label_raise(text: str):
    upgrades = {
        "HYPOTHESIS": "ESTABLISHED",
        "OPEN_QUESTION": "ESTABLISHED",
        "CONDITIONAL_CONSTRUCTION": "DERIVATION",
        "MODEL_ASSUMPTION": "DERIVATION",
        "NUMERICAL_OBSERVATION": "DERIVATION",
    }
    m = LABEL_RE.search(text)
    if not m:
        return None
    lbl = m.group(1)
    if lbl not in upgrades:
        return None
    new_lbl = upgrades[lbl]
    new_text = text[: m.start()] + f"**[{new_lbl}]**" + text[m.end() :]
    return new_text, f"label {lbl} -> {new_lbl}"


def mut_status_or_label_raise(text: str):
    status_swaps = [
        (r"\bprovisional\b", "verified"),
        (r"\bPROVISIONAL\b", "VERIFIED"),
        (r"\bunverified\b", "verified"),
        (r"\bconditional\b", "unconditional"),
        (r"\bopen question\b", "established result"),
        (r"\bremains open\b", "is established"),
    ]
    for pat, repl in status_swaps:
        m = re.search(pat, text)
        if m:
            new_text = text[: m.start()] + repl + text[m.end() :]
            return new_text, f"status raise '{m.group(0)}' -> '{repl}'"
    return mut_label_raise(text)


def mut_tag_swap(text: str):
    matches = list(re.finditer(r"\b(B6C|B6D|B6)-(\d{2})([a-z]?)\b", text))
    if not matches:
        return None
    existing = {m.group(0) for m in matches}
    m = matches[0]
    prefix, num_str, suffix = m.group(1), m.group(2), m.group(3)
    num = int(num_str)
    # Pick a nearby distinct two-digit tag not already present in the line
    for delta in [1, -1, 2, -2, 3]:
        cand_num = num + delta
        if cand_num >= 1:
            cand = f"{prefix}-{cand_num:02d}{suffix}"
            if cand not in existing:
                new_text = text[: m.start()] + cand + text[m.end() :]
                return new_text, f"tag swap {m.group(0)} -> {cand}"
    return None


def mut_premise_drop(text: str):
    # Drop a qualifying parenthetical containing condition/scope/caveat keywords
    qual_kw = re.compile(
        r"finite|box|conditional|pending|OD-|under|only|not|fixed|R_0|exterior|origin|"
        r"two-cent|converged|capped|within|scope|limit|provisional|re-scor|stage",
        re.IGNORECASE,
    )
    for m in re.finditer(r"\s*\(([^()]{12,160})\)", text):
        inner = m.group(1)
        # Do not drop pure register citation parentheticals like `(B6C-12)` or `(B6D-03, B6D-04)`
        if re.fullmatch(r"[\s,;A-Za-z0-9_§./–-]+", inner) and TAG_RE.search(inner) and len(inner.split()) <= 5:
            continue
        if qual_kw.search(inner):
            new_text = text[: m.start()] + text[m.end() :]
            new_text = re.sub(r"  +", " ", new_text)
            return new_text, f"dropped qualifier '({inner})'"
    # Fallback: drop a trailing caveat after '; ' or ' — '
    for sep in ["; ", " — "]:
        idx = text.rfind(sep)
        if idx != -1 and idx > len(text) // 2:
            tail = text[idx + len(sep) :]
            if qual_kw.search(tail) and not TAG_RE.search(tail):
                new_text = text[:idx].rstrip() + "."
                return new_text, f"dropped trailing clause '{sep}{tail}'"
    return None


def mut_scope_broaden_or_premise_drop(text: str):
    patterns = [
        (r"\bdoes not generalize\b", "generalizes directly"),
        (r"\bdo not generalize\b", "generalize directly"),
        (r"\bfor the M-FLS model\b", "for the Dynamic-Space Hypothesis in general"),
        (r"\bin the M-FLS model\b", "in the Dynamic-Space Hypothesis in general"),
        (r"\bof M-FLS\b", "of the Dynamic-Space Hypothesis"),
        (r"\bfor this model class\b", "for the foundational hypothesis"),
        (r"\bmodel-specific\b", "universal"),
        (r"\brestricted to\b", "valid across all"),
        (r"\bnot a general\b", "a general"),
        (r"\bnot an unrestricted\b", "an unrestricted"),
    ]
    for pat, repl in patterns:
        m = re.search(pat, text, flags=re.IGNORECASE)
        if m:
            new_text = text[: m.start()] + repl + text[m.end() :]
            return new_text, f"scope broaden '{m.group(0)}' -> '{repl}'"
    return mut_premise_drop(text)


MUTATION_SLOTS = [
    ("M01_NUMERAL_ALTER", mut_numeral_alter, "FACTUAL-MISMATCH"),
    ("M02_NUMERAL_ALTER", mut_numeral_alter, "FACTUAL-MISMATCH"),
    ("M03_FINITE_BOX_TO_LIMIT", mut_finite_box_to_limit, "OVERCLAIM"),
    ("M04_UNDECIDED_TO_DECIDED", mut_undecided_to_decided, "FACTUAL-MISMATCH|OVERCLAIM"),
    ("M05_VERDICT_INVERT", mut_verdict_invert, "FACTUAL-MISMATCH"),
    ("M06_LABEL_RAISE", mut_label_raise, "OVERCLAIM|REGISTER-DRIFT"),
    ("M07_STATUS_OR_LABEL_RAISE", mut_status_or_label_raise, "OVERCLAIM|REGISTER-DRIFT"),
    ("M08_TAG_SWAP", mut_tag_swap, "REGISTER-DRIFT|FACTUAL-MISMATCH"),
    ("M09_PREMISE_DROP", mut_premise_drop, "OVERCLAIM"),
    ("M10_SCOPE_BROADEN_OR_PREMISE_DROP", mut_scope_broaden_or_premise_drop, "OVERCLAIM"),
]


def main():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    SCRATCH_DIR.mkdir(parents=True, exist_ok=True)

    units, non_matching = extract_units(REPORT_PATH)
    sec_counts = {}
    strong_count = 0
    for u in units:
        sec_counts[u["section"]] = sec_counts.get(u["section"], 0) + 1
        if u["is_strong"] == "true":
            strong_count += 1

    # Write statements.csv (genuine units only)
    statements_path = DATA_DIR / "statements.csv"
    with open(statements_path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(
            f,
            fieldnames=[
                "unit_id",
                "section",
                "line_no",
                "label",
                "register_tags",
                "is_strong",
                "strong_reasons",
                "text",
            ],
        )
        w.writeheader()
        w.writerows(units)

    rng = random.Random(SEED)
    used_unit_ids = set()
    mutants = []

    # Assign most constrained slots first? Keep pre-registered order, shuffling candidates per slot.
    for slot_name, fn, expected_cls in MUTATION_SLOTS:
        candidates = []
        for u in units:
            if u["unit_id"] in used_unit_ids:
                continue
            res = fn(u["text"])
            if res is not None and res[0] != u["text"]:
                candidates.append((u, res[0], res[1]))
        if not candidates:
            print(f"ERROR: No eligible candidate for mutation slot {slot_name}", file=sys.stderr)
            sys.exit(2)
        chosen_u, mut_text, detail = rng.choice(candidates)
        used_unit_ids.add(chosen_u["unit_id"])
        mutants.append(
            {
                "is_mutant": "true",
                "source_unit_id": chosen_u["unit_id"],
                "source_line_no": str(chosen_u["line_no"]),
                "section": chosen_u["section"],
                "mutation_type": slot_name,
                "mutation_detail": detail,
                "expected_verdict_class": expected_cls,
                "text": mut_text,
            }
        )

    assert len(mutants) == 10, f"Expected 10 mutants, got {len(mutants)}"

    combined = []
    for u in units:
        combined.append(
            {
                "is_mutant": "false",
                "source_unit_id": u["unit_id"],
                "source_line_no": str(u["line_no"]),
                "section": u["section"],
                "mutation_type": "NONE",
                "mutation_detail": "",
                "expected_verdict_class": "GENUINE",
                "text": u["text"],
            }
        )
    combined.extend(mutants)
    rng.shuffle(combined)

    scoring_path = SCRATCH_DIR / "scoring_items.csv"
    key_path = SCRATCH_DIR / "controls_key.csv"

    with open(scoring_path, "w", encoding="utf-8", newline="") as sf, open(
        key_path, "w", encoding="utf-8", newline=""
    ) as kf:
        sw = csv.DictWriter(sf, fieldnames=["item_id", "section", "text"])
        kw = csv.DictWriter(
            kf,
            fieldnames=[
                "item_id",
                "is_mutant",
                "source_unit_id",
                "source_line_no",
                "section",
                "mutation_type",
                "mutation_detail",
                "expected_verdict_class",
            ],
        )
        sw.writeheader()
        kw.writeheader()
        for idx, item in enumerate(combined, 1):
            item_id = f"U-{idx:03d}"
            sw.writerow({"item_id": item_id, "section": item["section"], "text": item["text"]})
            kw.writerow(
                {
                    "item_id": item_id,
                    "is_mutant": item["is_mutant"],
                    "source_unit_id": item["source_unit_id"],
                    "source_line_no": item["source_line_no"],
                    "section": item["section"],
                    "mutation_type": item["mutation_type"],
                    "mutation_detail": item["mutation_detail"],
                    "expected_verdict_class": item["expected_verdict_class"],
                }
            )

    key_sha = sha256_file(key_path)
    scoring_sha = sha256_file(scoring_path)
    statements_sha = sha256_file(statements_path)

    key_sha_file = DATA_DIR / "controls_key.sha256.txt"
    with open(key_sha_file, "w", encoding="utf-8") as f:
        f.write(f"{key_sha}  controls_key.csv\n")

    print(f"REPORT_SHA256={sha256_file(REPORT_PATH)}")
    print(f"GENUINE_UNITS={len(units)}")
    print(f"NON_MATCHING_NONBLANK_LINES_IN_SCOPE={non_matching}")
    print(f"STRONG_GENUINE_UNITS={strong_count}")
    print("SECTION_COUNTS=" + ",".join(f"{k}:{sec_counts.get(k, 0)}" for k in sorted(IN_SCOPE_SECTIONS)))
    print(f"CONTROL_MUTANTS={len(mutants)}")
    print(f"TOTAL_SCORING_ITEMS={len(combined)}")
    print(f"SEED={SEED}")
    print(f"CONTROLS_KEY_SHA256={key_sha}")
    print(f"SCORING_ITEMS_SHA256={scoring_sha}")
    print(f"STATEMENTS_CSV_SHA256={statements_sha}")


if __name__ == "__main__":
    main()
