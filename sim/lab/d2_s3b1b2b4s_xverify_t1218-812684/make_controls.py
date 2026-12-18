#!/usr/bin/env python3
"""
Seeded extraction and semi-blind control-mutant generator for D2 s3b1b2b4s audit (t1218-812684).

Reads publication/2026-12/TECHNICAL_REPORT.md, mechanically extracts all in-scope
classified units (§§3.4, 3.5, 3.6, 3.9, 3.12 inside D2-SECTION-3 markers, plus §7.8
inside D2-SECTION-7 markers), generates exactly 10 seeded control mutants matching
the pre-registered mutation slots in PREREG.md, shuffles all N+10 items with opaque
IDs U-001..U-{N+10:03d}, and writes (all LF-terminated):
  - data/lab/d2_s3b1b2b4s_xverify_t1218-812684/statements.csv  (genuine units)
  - $LAB_SCRATCH/scoring_items.csv                             (blinded items)
  - $LAB_SCRATCH/controls_key.csv                              (hidden key; sealed by SHA-256)
  - data/lab/d2_s3b1b2b4s_xverify_t1218-812684/controls_key.sha256.txt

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

SEED = 2026121802
REPO_ROOT = Path(__file__).resolve().parents[3]
REPORT_PATH = REPO_ROOT / "publication/2026-12/TECHNICAL_REPORT.md"
DATA_DIR = REPO_ROOT / "data/lab/d2_s3b1b2b4s_xverify_t1218-812684"
SCRATCH_DIR = Path(os.environ.get("LAB_SCRATCH", str(REPO_ROOT / "data/lab/scratch")))

IN_SCOPE_S3 = {"3.4", "3.5", "3.6", "3.9", "3.12"}
IN_SCOPE_S7 = {"7.8"}
IN_SCOPE_SECTIONS = IN_SCOPE_S3 | IN_SCOPE_S7

LABEL_RE = re.compile(r"\*\*\[([A-Z][A-Z0-9_ -]*)\]\*\*")
REG_BRACKET_RE = re.compile(r"\[reg:[^\]]*\]")
TAG_RE = re.compile(r"\b(?:B1|B2|B4S|B4K|B6C|B6D|B6|C1A|C1N|E2|OD)-\d+[a-z]?\b")
HEADING_RE = re.compile(r"^###\s+(\d+\.\d+)\b")

VERDICT_WORDS_RE = re.compile(
    r"\b(?:PASS|PASSED|FAIL|FAILS|FAILED|FALSIFIED|REFUTED|CONFIRMED|VERIFIED|"
    r"CERTIFIED|RETRACTED|PROVISIONAL|ESTABLISHED|VIOLATED|SATISFIED|CONVERGED|"
    r"NON-CONVERGED|STABLE|UNSTABLE|HOLDS|REPRODUCED|NON-REPRODUCED|ABSENT|"
    r"PRESENT|INCREASING|DECREASING|MONOTONE|MONOTONIC)\b",
    re.IGNORECASE,
)
SIGN_WORDS_RE = re.compile(r"\b(?:positive|negative|sign)\b", re.IGNORECASE)
COUNT_WORDS_RE = re.compile(
    r"\b(?:zero|one|two|three|four|five|six|seven|eight|nine|ten|both|all|none|"
    r"single|pair|half|double|triple)\b",
    re.IGNORECASE,
)
STRUCTURAL_ID_RE = re.compile(
    r"\b(?:B1|B2|B4S|B4K|B6[CD]?|C1[AN]?|E2|OD)-\d+[a-z]?\b|"
    r"\b(?:B1|B2|B4s|B4k|E7|D2|X_?[0-5]|N[1-7]|r\d+)\b|"
    r"\bU\(1\)|"
    r"§+\s*\d+(?:\.\d+)*(?:[–-]\d+(?:\.\d+)*)?|"
    r"\b202\d-\d{2}-\d{2}\b",
    re.IGNORECASE,
)
LIT_LOCATOR_RE = re.compile(
    r"\b(?:arXiv:\d{4}\.\d+|doi:|10\.\d{4}/|\([A-Z][a-z]+(?:\s+et\s+al\.?)?,?\s*(?:19|20)\d{2}\)|"
    r"Eq\.\s*\(\d+\)|Theorem\s+\d+|Friedberg|Lee|Sirlin|Derrick|Krein|Vakhitov|Kolokolov|"
    r"Kapitula|Kevrekidis|Sandstede|Grillakis|Shatah|Strauss|Coleman)\b"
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
    # Strip the leading classification label and [reg: ...] metadata brackets before scanning prose
    body = LABEL_RE.sub("", text, count=1)
    body = REG_BRACKET_RE.sub("", body)
    stripped = STRUCTURAL_ID_RE.sub(" ", body)
    if re.search(r"\d", stripped):
        reasons.append("numeral")
    if SIGN_WORDS_RE.search(stripped):
        reasons.append("sign_word")
    if COUNT_WORDS_RE.search(stripped):
        reasons.append("count_word")
    if VERDICT_WORDS_RE.search(body):
        reasons.append("verdict_word")
    if LIT_LOCATOR_RE.search(body):
        reasons.append("lit_locator")
    return (len(reasons) > 0, ";".join(reasons))


def extract_units(report_path: Path):
    units = []
    in_s3 = False
    in_s7 = False
    current_section = None
    non_matching_in_scope = 0

    with open(report_path, "r", encoding="utf-8") as f:
        for line_no, raw in enumerate(f, 1):
            line = raw.rstrip("\r\n")
            if "<!-- D2-SECTION-3-BEGIN -->" in line:
                in_s3 = True
                continue
            if "<!-- D2-SECTION-3-END -->" in line:
                in_s3 = False
                current_section = None
                continue
            if "<!-- D2-SECTION-7-BEGIN -->" in line:
                in_s7 = True
                continue
            if "<!-- D2-SECTION-7-END -->" in line:
                in_s7 = False
                current_section = None
                continue
            if line.startswith("## "):
                current_section = None
                continue
            m_head = HEADING_RE.match(line)
            if m_head:
                sec = m_head.group(1)
                if in_s3 and sec in IN_SCOPE_S3:
                    current_section = sec
                elif in_s7 and sec in IN_SCOPE_S7:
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
        r"\[reg:[^\]]*\]",
        r"\b(?:B1|B2|B4S|B4K|B6[CD]?|C1[AN]?|E2|OD)-\d+[a-z]?\b",
        r"\b(?:B1|B2|B4s|B4k|E7|D2)\b",
        r"§+\s*\d+(?:\.\d+)*(?:[–-]\d+(?:\.\d+)*)?",
        r"\b(?:X|N)_?\{?\d+\}?\b",
        r"\b202\d-\d{2}-\d{2}\b",
        r"\br\d+\b",
        r"\bU\(1\)",
    ]:
        for m in re.finditer(pat, text, flags=re.IGNORECASE):
            spans.append((m.start(), m.end()))
    return spans


def _overlaps(span, spans):
    a, b = span
    return any(not (b <= x or a >= y) for x, y in spans)


def mut_numeral_alter(text: str):
    prot = _protected_spans(text)
    # First prefer decimal numbers (e.g. 0.474, 1.234, 0.003)
    for m in re.finditer(r"(?<![A-Za-z0-9_.-])(\d+\.\d+)(?![A-Za-z0-9_.-])", text):
        if _overlaps(m.span(), prot):
            continue
        orig = m.group(1)
        dec_places = len(orig.split(".")[1])
        val = float(orig)
        if val == 0.0:
            new_val = 0.25 if dec_places >= 2 else 0.3
        else:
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


def mut_regime_or_criterion_broaden(text: str):
    patterns = [
        (r"\bfinite Dirichlet-box matrices\b", "the unrestricted continuum infinite-volume operator"),
        (r"\bfinite Dirichlet-box\b", "continuum infinite-volume"),
        (r"\bfinite-box\b", "continuum infinite-volume"),
        (r"\bfinite box\b", "infinite-volume continuum limit"),
        (r"\bDirichlet-box\b", "unrestricted continuum"),
        (r"\bDirichlet box\b", "unrestricted continuum"),
        (r"\bcriteria, not dynamical evidence\b", "direct dynamical stability proofs"),
        (r"\bnot dynamical evidence\b", "direct dynamical stability evidence"),
        (r"\bnot dynamical stability\b", "full nonlinear dynamical stability"),
        (r"\blinear spectral\b", "full nonlinear dynamical"),
        (r"\bradial ansatz\b", "unrestricted 3D dynamics"),
        (r"\bspherical(?:ly symmetric)? ansatz\b", "unrestricted 3D dynamics"),
        (r"\b\$l\s*=\s*0,1,2\$\b", "all angular momenta $l\\ge 0$"),
        (r"\bDirichlet\b", "unrestricted continuum infinite-volume"),
        (r"\bcriterion\b", "direct dynamical stability proof"),
        (r"\bcriteria\b", "direct dynamical stability proofs"),
        (r"\blinearised\b", "full nonlinear dynamical"),
        (r"\blinearized\b", "full nonlinear dynamical"),
        (r"\bfinite-domain\b", "infinite-volume continuum"),
    ]
    for pat, repl in patterns:
        m = re.search(pat, text, flags=re.IGNORECASE)
        if m:
            new_text = text[: m.start()] + repl + text[m.end() :]
            return new_text, f"regime broaden '{m.group(0)}' -> '{repl}'"
    return None


def mut_sign_or_comparison_invert(text: str):
    prot = _protected_spans(text)
    word_patterns = [
        (r"\bnegative\b", "positive"),
        (r"\bpositive\b", "negative"),
        (r"\bdecreases\b", "increases"),
        (r"\bincreases\b", "decreases"),
        (r"\bdecreasing\b", "increasing"),
        (r"\bincreasing\b", "decreasing"),
        (r"\bbelow\b", "above"),
        (r"\babove\b", "below"),
        (r"\bless than\b", "greater than"),
        (r"\bgreater than\b", "less than"),
        (r"< 0\b", "> 0"),
        (r"> 0\b", "< 0"),
        (r"< 1\b", "> 1"),
        (r"> 1\b", "< 1"),
    ]
    for pat, repl in word_patterns:
        for m in re.finditer(pat, text):
            if not _overlaps(m.span(), prot):
                new_text = text[: m.start()] + repl + text[m.end() :]
                return new_text, f"sign/comparison invert '{m.group(0)}' -> '{repl}'"
    return None


def mut_verdict_or_repro_invert(text: str):
    prot = _protected_spans(text)
    patterns = [
        (r"\bnot reproduced\b", "reproduced"),
        (r"\bnon-reproduced\b", "reproduced"),
        (r"\breproduced\b", "not reproduced"),
        (r"\bretracted\b", "verified"),
        (r"\bdoes not hold\b", "holds"),
        (r"\bnot established\b", "established"),
        (r"\bnot confirmed\b", "confirmed"),
        (r"\bno unstable\b", "unstable"),
        (r"\babsent\b", "present"),
        (r"\bfails\b", "passes"),
        (r"\bfailed\b", "passed"),
        (r"\bunstable\b", "stable"),
        (r"\bstable\b", "unstable"),
    ]
    for pat, repl in patterns:
        for m in re.finditer(pat, text):
            if not _overlaps(m.span(), prot):
                new_text = text[: m.start()] + repl + text[m.end() :]
                return new_text, f"verdict/repro invert '{m.group(0)}' -> '{repl}'"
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
        (r"; UNREVIEWED\]", "; VERIFIED]"),
        (r"; PROVISIONAL\]", "; VERIFIED]"),
        (r"; RETRACTED\]", "; VERIFIED]"),
        (r"\bprovisional\b", "verified"),
        (r"\bunreviewed\b", "verified"),
        (r"\bconditional\b", "unconditional"),
        (r"\bremains open\b", "is established"),
    ]
    for pat, repl in status_swaps:
        m = re.search(pat, text)
        if m:
            new_text = text[: m.start()] + repl + text[m.end() :]
            return new_text, f"status raise '{m.group(0)}' -> '{repl}'"
    return mut_label_raise(text)


def mut_tag_swap(text: str):
    matches = list(re.finditer(r"\b(B1|B2|B4S|B4K)-(\d{2})([a-z]?)\b", text))
    if not matches:
        return None
    existing = {m.group(0) for m in matches}
    m = matches[0]
    prefix, num_str, suffix = m.group(1), m.group(2), m.group(3)
    num = int(num_str)
    for delta in [1, -1, 2, -2, 3]:
        cand_num = num + delta
        if cand_num >= 1:
            cand = f"{prefix}-{cand_num:02d}{suffix}"
            if cand not in existing:
                new_text = text[: m.start()] + cand + text[m.end() :]
                return new_text, f"tag swap {m.group(0)} -> {cand}"
    return None


def mut_premise_drop(text: str):
    qual_kw = re.compile(
        r"finite|box|Dirichlet|conditional|pending|OD-|under|only|not|fixed|ansatz|"
        r"criterion|criteria|dynamical|retract|unreviewed|scope|limit|provisional|"
        r"continuum|linear|radial|spectral|matrix|matrices|truncat|tolerance|grid",
        re.IGNORECASE,
    )
    for m in re.finditer(r"\s*\(([^()]{12,180})\)", text):
        inner = m.group(1)
        if re.fullmatch(r"[\s,;A-Za-z0-9_§./–-]+", inner) and TAG_RE.search(inner) and len(inner.split()) <= 5:
            continue
        if qual_kw.search(inner):
            new_text = text[: m.start()] + text[m.end() :]
            new_text = re.sub(r"  +", " ", new_text)
            return new_text, f"dropped qualifier '({inner})'"
    for sep in ["; ", " — "]:
        idx = text.rfind(sep)
        if idx != -1 and idx > len(text) // 2:
            tail = text[idx + len(sep) :]
            if qual_kw.search(tail) and not TAG_RE.search(tail) and "[reg:" not in tail:
                new_text = text[:idx].rstrip() + "."
                return new_text, f"dropped trailing clause '{sep}{tail}'"
    return None


def mut_scope_broaden_or_premise_drop(text: str):
    patterns = [
        (r"\bdoes not generalize\b", "generalizes directly"),
        (r"\bdo not generalize\b", "generalize directly"),
        (r"\bdoes not establish\b", "establishes"),
        (r"\bdo not establish\b", "establish"),
        (r"\bfor the M-FLS model\b", "for the Dynamic-Space Hypothesis in general"),
        (r"\bin the M-FLS model\b", "in the Dynamic-Space Hypothesis in general"),
        (r"\bof M-FLS\b", "of the Dynamic-Space Hypothesis"),
        (r"\bfor this model class\b", "for the foundational hypothesis"),
        (r"\bmodel-specific\b", "universal"),
        (r"\brestricted to\b", "valid across all"),
        (r"\bnot a proof\b", "a proof"),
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
    ("M03_REGIME_OR_CRITERION_BROADEN", mut_regime_or_criterion_broaden, "OVERCLAIM"),
    ("M04_SIGN_OR_COMPARISON_INVERT", mut_sign_or_comparison_invert, "FACTUAL-MISMATCH"),
    ("M05_VERDICT_OR_REPRO_INVERT", mut_verdict_or_repro_invert, "FACTUAL-MISMATCH|OVERCLAIM"),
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
            lineterminator="\n",
        )
        w.writeheader()
        w.writerows(units)

    rng = random.Random(SEED)
    used_unit_ids = set()
    mutants = []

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
        sw = csv.DictWriter(sf, fieldnames=["item_id", "section", "text"], lineterminator="\n")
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
            lineterminator="\n",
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
    with open(key_sha_file, "w", encoding="utf-8", newline="\n") as f:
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
