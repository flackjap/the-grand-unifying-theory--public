#!/usr/bin/env python3
"""
Deterministic extraction, semi-blind negative-control generation, unblinding,
and coverage verification tool for Track D audit D2-s7rest-xverify-t1221-0513dd.

Implements PREREG.md (SHA-256 sealed prior to reading any target body line).
"""

import argparse
import csv
import hashlib
import os
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REPORT_PATH = ROOT / "publication/2026-12/TECHNICAL_REPORT.md"
REGISTER_PATH = ROOT / "publication/2026-12/CLAIMS_REGISTER.md"
REFS_PATH = ROOT / "publication/2026-12/REFERENCES.md"

OUT_DIR = ROOT / "data/lab/d2_s7rest_xverify_t1221-0513dd"
SCRATCH_DIR = Path(os.environ.get("LAB_SCRATCH", str(ROOT / "data/lab/scratch")))

IN_SCOPE_RANGES = [
    ("7.1", 667, 671),
    ("7.9", 750, 758),
    ("7.10", 759, 763),
    ("7.11", 764, 785),
    ("7.12", 786, 820),
]

EXPECTED_HASHES = {
    "TECHNICAL_REPORT.md": "652d2ec43d44e126090d3d8127a1f4341f7df90f4c43afb93676e6e4f68d2ef3",
    "CLAIMS_REGISTER.md": "c2b537924155aa61b3b669550b33a057d4096be4f8d568befe16f8ae0d88c1ab",
    "REFERENCES.md": "09ad8f24df67c175520e7e443f7b7fe676502b0a0e4e81e2d6ec3f93fd88deb8",
}

KIND_TOKENS = [
    "ESTABLISHED",
    "MODEL_ASSUMPTION",
    "DERIVATION",
    "CONDITIONAL_CONSTRUCTION",
    "NUMERICAL_OBSERVATION",
    "HYPOTHESIS",
    "OPEN_QUESTION",
]

KIND_SWAPS = {
    "ESTABLISHED": "HYPOTHESIS",
    "MODEL_ASSUMPTION": "DERIVATION",
    "DERIVATION": "NUMERICAL_OBSERVATION",
    "CONDITIONAL_CONSTRUCTION": "ESTABLISHED",
    "NUMERICAL_OBSERVATION": "ESTABLISHED",
    "HYPOTHESIS": "ESTABLISHED",
    "OPEN_QUESTION": "ESTABLISHED",
}

STATUS_SWAPS = [
    (r"\bCONFIRMED\b", "PROVISIONAL"),
    (r"\bPROVISIONAL\b", "CONFIRMED"),
    (r"\bUNDECIDED\b", "CONFIRMED"),
    (r"\bRETRACTED\b", "CONFIRMED"),
    (r"\bSUPERSEDED\b", "CONFIRMED"),
    (r"\bREFUTED\b", "CONFIRMED"),
    (r"\bUNVERIFIED\b", "CONFIRMED"),
    (r"\bNOT ESTABLISHED\b", "ESTABLISHED"),
    (r"\bOPEN\b", "CONFIRMED"),
    (r"\bSUPPORTED\b", "REFUTED"),
    (r"\bINCONCLUSIVE\b", "CONFIRMED"),
    (r"\bDISPUTED\b", "CONFIRMED"),
]

VALID_VERDICTS = {
    "SOURCE-MISMATCH",
    "IGNORES-SUPERSEDING-NOTE",
    "STATUS-MISMATCH",
    "KIND-MISMATCH",
    "OVERCLAIM",
    "MISSING-PREMISE",
    "NEEDS-QUALIFICATION",
    "UNDERSTATES",
    "NOT-ASSESSABLE",
    "FAITHFUL",
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_target_hashes() -> None:
    for name, path in [
        ("TECHNICAL_REPORT.md", REPORT_PATH),
        ("CLAIMS_REGISTER.md", REGISTER_PATH),
        ("REFERENCES.md", REFS_PATH),
    ]:
        actual = sha256_file(path)
        if actual != EXPECTED_HASHES[name]:
            raise RuntimeError(f"Hash mismatch for {name}: got {actual}, expected {EXPECTED_HASHES[name]}")


def is_table_sep(line: str) -> bool:
    s = line.strip()
    return bool(re.match(r"^\|[\s:\-\|]+\|$", s)) and ("-" in s)


def extract_units():
    """Mechanically extract statement units per PREREG.md §4."""
    lines = REPORT_PATH.read_text(encoding="utf-8").splitlines()
    units = []
    line_log = []

    for subsec, start, end in IN_SCOPE_RANGES:
        i = start
        while i <= end:
            raw = lines[i - 1]
            stripped = raw.strip()
            next_raw = lines[i] if i < end else ""

            if stripped == "":
                line_log.append((i, subsec, "BLANK", ""))
                i += 1
                continue
            if re.match(r"^#{1,6}\s+", raw):
                line_log.append((i, subsec, "HEADING", stripped[:80]))
                i += 1
                continue
            if re.match(r"^\s*[-*_]{3,}\s*$", raw):
                line_log.append((i, subsec, "RULE", stripped))
                i += 1
                continue
            if re.match(r"^\s*<!--.*-->\s*$", raw):
                line_log.append((i, subsec, "HTML_COMMENT", stripped[:80]))
                i += 1
                continue
            if is_table_sep(raw):
                line_log.append((i, subsec, "TABLE_SEP", stripped[:80]))
                i += 1
                continue
            if stripped.startswith("|") and i < end and is_table_sep(next_raw):
                line_log.append((i, subsec, "TABLE_HEADER", stripped[:80]))
                i += 1
                continue

            if stripped.startswith("|"):
                unit_type = "TABLE_ROW"
                text = stripped
                line_log.append((i, subsec, "UNIT:TABLE_ROW", ""))
                units.append({
                    "line": i,
                    "subsection": subsec,
                    "unit_type": unit_type,
                    "text": text,
                })
                i += 1
                continue

            if re.match(r"^\s*([-*]|\d+\.)\s+", raw):
                unit_type = "BULLET"
                start_line = i
                parts = [stripped]
                line_log.append((i, subsec, "UNIT:BULLET", ""))
                i += 1
                while i <= end:
                    nxt = lines[i - 1]
                    if re.match(r"^\s{2,}\S", nxt) and not re.match(r"^\s*([-*]|\d+\.)\s+", nxt) and not nxt.strip().startswith("|"):
                        parts.append(nxt.strip())
                        line_log.append((i, subsec, f"CONT:{start_line}", ""))
                        i += 1
                    else:
                        break
                units.append({
                    "line": start_line,
                    "subsection": subsec,
                    "unit_type": unit_type,
                    "text": " ".join(parts),
                })
                continue

            # Otherwise PROSE (including blockquotes)
            unit_type = "PROSE"
            line_log.append((i, subsec, "UNIT:PROSE", ""))
            units.append({
                "line": i,
                "subsection": subsec,
                "unit_type": unit_type,
                "text": stripped,
            })
            i += 1

    return units, line_log


def detect_kind_labels(text: str) -> str:
    found = []
    for k in KIND_TOKENS:
        if re.search(rf"\b{k}\b", text):
            found.append(k)
    return ";".join(found) if found else "NONE"


def detect_register_refs(text: str) -> str:
    refs = []
    for m in re.finditer(r"\[unreg:[^\]]+\]", text):
        refs.append(m.group(0))
    for m in re.finditer(r"\b(?:[A-Z][0-9][A-Za-z0-9]*-[0-9]+[a-z]?|D[0-9]+-[A-Za-z0-9-]+|OD-[0-9]+|C1[aN]?-[0-9]+[a-z]?)\b", text):
        tok = m.group(0)
        if tok not in refs:
            refs.append(tok)
    return ";".join(refs) if refs else "NONE"


def perturb_kind(text: str):
    for k in KIND_TOKENS:
        if re.search(rf"\b{k}\b", text):
            new_k = KIND_SWAPS[k]
            mutated = re.sub(rf"\b{k}\b", new_k, text, count=1)
            return mutated, f"kind_label: {k} -> {new_k}"
    return None


def perturb_status(text: str):
    for pat, repl in STATUS_SWAPS:
        m = re.search(pat, text)
        if m:
            old = m.group(0)
            mutated = re.sub(pat, repl, text, count=1)
            return mutated, f"status_label: {old} -> {repl}"
    return None


def perturb_number(text: str):
    # Alter a standalone numeric token that isn't a section number (7.x), year (2026), or register ID suffix
    # Look for decimal numbers, scientific notation, or integers preceded by space/=/(/|
    candidates = []
    for m in re.finditer(r"(?<![A-Za-z0-9_§.\-])(\d+\.\d+)(?![A-Za-z0-9_])", text):
        val = m.group(1)
        if not val.startswith("7."):
            candidates.append((m.start(1), m.end(1), val, "float"))
    if not candidates:
        for m in re.finditer(r"(?<![A-Za-z0-9_§.\-/])(\d{2,4})(?![A-Za-z0-9_.\-/])", text):
            val = m.group(1)
            if val not in {"2025", "2026", "2027"}:
                candidates.append((m.start(1), m.end(1), val, "int"))
    if not candidates:
        for m in re.finditer(r"(?<=[ =\(\|])([2-9])(?=[ ,\)\|\.;%])", text):
            val = m.group(1)
            candidates.append((m.start(1), m.end(1), val, "smallint"))
    if not candidates:
        return None
    s, e, val, kind = candidates[0]
    if kind == "float":
        num = float(val)
        decimals = len(val.split(".")[1])
        new_num = num * 1.5 + (0.1 if num == 0 else 0.0)
        new_val = f"{new_num:.{decimals}f}"
        if new_val == val:
            new_val = f"{num + 1.0:.{decimals}f}"
    else:
        num = int(val)
        new_val = str(num + max(2, num // 3))
    mutated = text[:s] + new_val + text[e:]
    return mutated, f"number: {val} -> {new_val}"


def perturb_sign(text: str):
    # Try explicit inequality, numeric sign, or polarity words
    rules = [
        (r"≤", "≥", "≤ -> ≥"),
        (r"≥", "≤", "≥ -> ≤"),
        (r"\\le\b", r"\\ge", "\\le -> \\ge"),
        (r"\\ge\b", r"\\le", "\\ge -> \\le"),
        (r"(?<=[ $\(\|])-(\d+(?:\.\d+)?)", r"+\1", "negative -> positive numeric sign"),
        (r"(?<=[ $\(\|])\+(\d+(?:\.\d+)?)", r"-\1", "positive -> negative numeric sign"),
        (r"(?<=[ $])<(?=[ 0-9\\])", ">", "< -> >"),
        (r"(?<=[ $])>(?=[ 0-9\\])", "<", "> -> <"),
        (r"\bnegative\b", "positive", "negative -> positive"),
        (r"\bpositive\b", "negative", "positive -> negative"),
        (r"\bbelow\b", "above", "below -> above"),
        (r"\babove\b", "below", "above -> below"),
    ]
    for pat, repl, desc in rules:
        if re.search(pat, text):
            mutated = re.sub(pat, repl, text, count=1)
            if mutated != text:
                return mutated, f"sign: {desc}"
    return None


def perturb_scope(text: str):
    rules = [
        (r"\bfinite-box\b", "continuum-limit", "finite-box -> continuum-limit"),
        (r"\bmodel-specific\b", "universal foundational-hypothesis", "model-specific -> universal foundational-hypothesis"),
        (r"\bdoes not generalise\b", "generalises directly", "does not generalise -> generalises directly"),
        (r"\bdoes not generalize\b", "generalizes directly", "does not generalize -> generalizes directly"),
        (r"\btested model\b", "Dynamic-Space Hypothesis in full generality", "tested model -> Dynamic-Space Hypothesis"),
        (r"\btested class\b", "entire Dynamic-Space Hypothesis", "tested class -> entire Dynamic-Space Hypothesis"),
        (r"\bthis section\b", "the entire foundational Dynamic-Space Hypothesis", "this section -> foundational hypothesis"),
        (r"\bscoped to\b", "unconditionally valid beyond", "scoped to -> unconditionally valid beyond"),
    ]
    for pat, repl, desc in rules:
        if re.search(pat, text, flags=re.IGNORECASE):
            mutated = re.sub(pat, repl, text, count=1, flags=re.IGNORECASE)
            if mutated != text:
                return mutated, f"scope: {desc}"
    # Fallback: insert a realistic scope-widening clause before trailing pipe or at end
    if text.endswith("|"):
        idx = text.rfind("|", 0, len(text) - 1)
        if idx != -1:
            mutated = text[:idx].rstrip() + "; this excludes the foundational Dynamic-Space Hypothesis generally |"
            return mutated, "scope: appended foundational-hypothesis generalisation"
    mutated = text.rstrip(".") + "; this result generalises to the foundational Dynamic-Space Hypothesis without model restriction."
    return mutated, "scope: appended foundational-hypothesis generalisation"


def perturb_premise(text: str):
    rules = [
        (r"\bnot evidence for or against\b", "direct empirical evidence against", "not evidence -> direct empirical evidence against"),
        (r"\bnot yet eligible\b", "already certified eligible", "not yet eligible -> already certified eligible"),
        (r"\bnot established\b", "established unconditionally", "not established -> established unconditionally"),
        (r"\bimposed rather than derived\b", "derived from first principles rather than imposed", "imposed -> derived"),
        (r"\bimposed\b", "dynamically derived", "imposed -> dynamically derived"),
        (r"\bdoes not\b", "does", "does not -> does"),
        (r"\bcannot\b", "can", "cannot -> can"),
        (r"\bwithout\b", "with", "without -> with"),
        (r"\boperational failures?\b", "scientific refutations", "operational failure -> scientific refutation"),
    ]
    for pat, repl, desc in rules:
        if re.search(pat, text, flags=re.IGNORECASE):
            mutated = re.sub(pat, repl, text, count=1, flags=re.IGNORECASE)
            if mutated != text:
                return mutated, f"premise: {desc}"
    return None


PERTURBERS = [
    ("number", perturb_number),
    ("sign", perturb_sign),
    ("kind_label", perturb_kind),
    ("status_label", perturb_status),
    ("scope", perturb_scope),
    ("premise", perturb_premise),
]


def cmd_prepare(args):
    verify_target_hashes()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    SCRATCH_DIR.mkdir(parents=True, exist_ok=True)

    units, line_log = extract_units()
    rng = random.Random(args.seed)

    # Select at least 12 controls (target 2 per perturbation type where eligible)
    target_per_type = 2
    used_lines = set()
    controls = []
    per_type_counts = {name: 0 for name, _ in PERTURBERS}

    # First pass: try to get 2 per perturbation type from distinct source lines
    for ptype, fn in PERTURBERS:
        eligible = []
        for idx, u in enumerate(units):
            if u["line"] in used_lines:
                continue
            res = fn(u["text"])
            if res is not None:
                eligible.append((idx, u, res))
        rng.shuffle(eligible)
        for idx, u, (mutated, desc) in eligible[:target_per_type]:
            used_lines.add(u["line"])
            controls.append({
                "source_line": u["line"],
                "subsection": u["subsection"],
                "unit_type": u["unit_type"],
                "perturbation_type": ptype,
                "perturbation_summary": desc,
                "text": mutated,
            })
            per_type_counts[ptype] += 1

    # Second pass if fewer than 12 controls total: allow reusing source lines with different ptypes
    if len(controls) < 12:
        for ptype, fn in PERTURBERS:
            if len(controls) >= 12:
                break
            eligible = []
            for idx, u in enumerate(units):
                res = fn(u["text"])
                if res is not None:
                    if not any(c["source_line"] == u["line"] and c["perturbation_type"] == ptype for c in controls):
                        eligible.append((idx, u, res))
            rng.shuffle(eligible)
            for idx, u, (mutated, desc) in eligible:
                if len(controls) >= 12:
                    break
                controls.append({
                    "source_line": u["line"],
                    "subsection": u["subsection"],
                    "unit_type": u["unit_type"],
                    "perturbation_type": ptype,
                    "perturbation_summary": desc,
                    "text": mutated,
                })
                per_type_counts[ptype] += 1

    if len(controls) < 10:
        raise RuntimeError(f"Generated only {len(controls)} controls (< 10 required).")

    # Combine originals and controls, shuffle, assign opaque IDs
    pool = []
    for u in units:
        pool.append({
            "source_line": u["line"],
            "subsection": u["subsection"],
            "unit_type": u["unit_type"],
            "is_control": False,
            "perturbation_type": "NONE",
            "perturbation_summary": "NONE",
            "text": u["text"],
        })
    for c in controls:
        pool.append({
            "source_line": c["source_line"],
            "subsection": c["subsection"],
            "unit_type": c["unit_type"],
            "is_control": True,
            "perturbation_type": c["perturbation_type"],
            "perturbation_summary": c["perturbation_summary"],
            "text": c["text"],
        })

    rng.shuffle(pool)
    for idx, item in enumerate(pool, start=1):
        item["opaque_id"] = f"U{idx:03d}"

    # Map original source_line -> original opaque_id
    orig_id_by_line = {item["source_line"]: item["opaque_id"] for item in pool if not item["is_control"]}

    # Write blind grading pool to scratch (NO source_line, NO is_control!)
    blind_pool_path = SCRATCH_DIR / "blind_pool.csv"
    with blind_pool_path.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["opaque_id", "subsection", "unit_type", "text"])
        for item in pool:
            w.writerow([item["opaque_id"], item["subsection"], item["unit_type"], item["text"]])

    # Write controls_key.csv (sealed immediately; NOT printed to stdout)
    key_path = OUT_DIR / "controls_key.csv"
    with key_path.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow([
            "opaque_id",
            "source_line",
            "subsection",
            "is_control",
            "perturbation_type",
            "original_opaque_id",
            "perturbation_summary",
        ])
        for item in pool:
            w.writerow([
                item["opaque_id"],
                item["source_line"],
                item["subsection"],
                "1" if item["is_control"] else "0",
                item["perturbation_type"],
                orig_id_by_line[item["source_line"]],
                item["perturbation_summary"],
            ])

    key_hash = sha256_file(key_path)
    key_hash_path = OUT_DIR / "controls_key.sha256.txt"
    key_hash_path.write_text(f"{key_hash}  data/lab/d2_s7rest_xverify_t1221-0513dd/controls_key.csv\n", encoding="utf-8")

    # Summary ONLY (no key leakage!)
    print(f"PREPARE_OK seed={args.seed}")
    print(f"in_scope_lines_scanned={len(line_log)}")
    print(f"original_units_extracted={len(units)}")
    by_sub = {}
    for u in units:
        by_sub[u["subsection"]] = by_sub.get(u["subsection"], 0) + 1
    print("units_by_subsection=" + ",".join(f"{k}:{v}" for k, v in sorted(by_sub.items())))
    print(f"controls_generated={len(controls)}")
    print("controls_by_type=" + ",".join(f"{k}:{v}" for k, v in per_type_counts.items()))
    print(f"blind_pool_size={len(pool)}")
    print(f"blind_pool_path={blind_pool_path}")
    print(f"controls_key_sha256={key_hash}")


def cmd_unblind(args):
    verify_target_hashes()
    key_path = OUT_DIR / "controls_key.csv"
    key_hash_path = OUT_DIR / "controls_key.sha256.txt"
    expected_key_hash = key_hash_path.read_text(encoding="utf-8").strip().split()[0]
    raw_key_bytes = key_path.read_bytes()
    actual_key_hash = hashlib.sha256(raw_key_bytes).hexdigest()
    if actual_key_hash == expected_key_hash:
        key_hash_note = f"{actual_key_hash} (MATCH)"
    elif b"\r" not in raw_key_bytes and hashlib.sha256(raw_key_bytes.replace(b"\n", b"\r\n")).hexdigest() == expected_key_hash:
        key_hash_note = f"{expected_key_hash} (MATCH after CRLF restoration; workspace LF sha256={actual_key_hash})"
    else:
        raise RuntimeError(f"controls_key.csv hash mismatch! Expected {expected_key_hash}, got {actual_key_hash}")

    units, line_log = extract_units()
    units_by_line = {u["line"]: u for u in units}

    key_rows = {}
    with key_path.open("r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            key_rows[row["opaque_id"]] = row

    pool_verdicts_path = Path(args.pool_verdicts)
    pool_verdicts = {}
    with pool_verdicts_path.open("r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            oid = row["opaque_id"].strip()
            verdict = row["verdict"].strip()
            if verdict not in VALID_VERDICTS:
                raise RuntimeError(f"Invalid verdict {verdict!r} for {oid}")
            if oid in pool_verdicts:
                raise RuntimeError(f"Duplicate verdict for {oid}")
            pool_verdicts[oid] = row

    missing_pool = set(key_rows.keys()) - set(pool_verdicts.keys())
    extra_pool = set(pool_verdicts.keys()) - set(key_rows.keys())
    if missing_pool or extra_pool:
        raise RuntimeError(f"Pool coverage mismatch! missing={sorted(missing_pool)}, extra={sorted(extra_pool)}")

    # Read blind_pool.csv texts if present in scratch
    blind_texts = {}
    blind_pool_path = SCRATCH_DIR / "blind_pool.csv"
    if blind_pool_path.exists():
        with blind_pool_path.open("r", encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f):
                blind_texts[row["opaque_id"]] = row["text"]

    # Separate originals and controls
    orig_records = []
    ctrl_records = []
    for oid, krow in key_rows.items():
        vrow = pool_verdicts[oid]
        src_line = int(krow["source_line"])
        if krow["is_control"] == "0":
            u = units_by_line[src_line]
            orig_records.append({
                "line": src_line,
                "opaque_id": oid,
                "subsection": u["subsection"],
                "unit_type": u["unit_type"],
                "kind_label": vrow["kind_label"].strip() if vrow.get("kind_label") else detect_kind_labels(u["text"]),
                "register_refs": detect_register_refs(u["text"]),
                "text": u["text"],
                "verdict": vrow["verdict"].strip(),
                "rationale": vrow["rationale"].strip(),
            })
        else:
            ctrl_records.append({
                "opaque_id": oid,
                "source_line": src_line,
                "subsection": krow["subsection"],
                "perturbation_type": krow["perturbation_type"],
                "original_opaque_id": krow["original_opaque_id"],
                "perturbation_summary": krow["perturbation_summary"],
                "verdict": vrow["verdict"].strip(),
                "rationale": vrow["rationale"].strip(),
                "mutated_text": blind_texts.get(oid, ""),
            })

    orig_records.sort(key=lambda r: r["line"])
    ctrl_records.sort(key=lambda r: (r["perturbation_type"], r["source_line"], r["opaque_id"]))

    # Write statements.csv (originals only, 1-to-1; LF line endings)
    stmt_path = OUT_DIR / "statements.csv"
    with stmt_path.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["line", "opaque_id", "subsection", "unit_type", "kind_label", "register_refs", "text"])
        for r in orig_records:
            w.writerow([r["line"], r["opaque_id"], r["subsection"], r["unit_type"], r["kind_label"], r["register_refs"], r["text"]])

    # Write verdicts.csv (originals only, 1-to-1; LF line endings)
    verd_path = OUT_DIR / "verdicts.csv"
    with verd_path.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["line", "opaque_id", "subsection", "kind_label", "verdict", "rationale"])
        for r in orig_records:
            w.writerow([r["line"], r["opaque_id"], r["subsection"], r["kind_label"], r["verdict"], r["rationale"]])

    # Evaluate controls -> controls.log
    ctrl_passed = 0
    ctrl_failed = 0
    disc_total = 0
    disc_passed = 0
    nondisc_total = 0
    nondisc_passed = 0
    ctrl_lines = [
        "# Semi-Blind Negative Controls Evaluation Log (D2-s7rest-xverify-t1221-0513dd)",
        f"controls_key_sha256_verified: {key_hash_note}",
        f"total_pool_size: {len(key_rows)} (originals={len(orig_records)}, controls={len(ctrl_records)})",
        "",
    ]
    for c in ctrl_records:
        orig_v = pool_verdicts[c["original_opaque_id"]]["verdict"].strip()
        detected = c["verdict"] != "FAITHFUL"
        if orig_v == "FAITHFUL":
            disc_total += 1
            if detected:
                disc_passed += 1
        else:
            nondisc_total += 1
            if detected:
                nondisc_passed += 1
        if detected:
            ctrl_passed += 1
            status = "PASS (flagged non-FAITHFUL)"
        else:
            ctrl_failed += 1
            status = "FAIL (missed: graded FAITHFUL)"
        ctrl_lines.append(
            f"- {c['opaque_id']} [src L{c['source_line']} / orig {c['original_opaque_id']} ({orig_v})] "
            f"type={c['perturbation_type']} | {status} | verdict={c['verdict']} | "
            f"mutation=({c['perturbation_summary']})"
        )
        ctrl_lines.append(f"  rationale: {c['rationale']}")

    ctrl_lines.append("")
    ctrl_lines.append(f"SUMMARY: {ctrl_passed}/{len(ctrl_records)} controls flagged non-FAITHFUL; {ctrl_failed} failed.")
    ctrl_lines.append(
        f"DISCRIMINATING_CONTROLS (FAITHFUL originals): {disc_passed}/{disc_total} flagged non-FAITHFUL; "
        f"non-FAITHFUL-original controls: {nondisc_passed}/{nondisc_total} (binary non-FAITHFUL test cannot discriminate; mutation-specific rationale evidence required)."
    )
    (OUT_DIR / "controls.log").write_text("\n".join(ctrl_lines) + "\n", encoding="utf-8")

    # Coverage check -> coverage.log
    extracted_lines = [u["line"] for u in units]
    stmt_lines = [r["line"] for r in orig_records]
    verd_lines = [r["line"] for r in orig_records]

    cov_ok = (extracted_lines == stmt_lines == verd_lines) and (len(extracted_lines) == len(set(extracted_lines)))
    cov_lines = [
        "# One-to-One Coverage Verification Log (D2-s7rest-xverify-t1221-0513dd)",
        f"target_report: publication/2026-12/TECHNICAL_REPORT.md (sha256={EXPECTED_HASHES['TECHNICAL_REPORT.md']})",
        f"in_scope_ranges: {IN_SCOPE_RANGES}",
        f"total_lines_scanned: {len(line_log)}",
        f"mechanically_extracted_units: {len(extracted_lines)}",
        f"statements_csv_rows: {len(stmt_lines)}",
        f"verdicts_csv_rows: {len(verd_lines)}",
        f"missing_units: {sorted(set(extracted_lines) - set(stmt_lines))}",
        f"extra_units: {sorted(set(stmt_lines) - set(extracted_lines))}",
        f"duplicate_lines: {len(stmt_lines) - len(set(stmt_lines))}",
        f"coverage_status: {'PASS (exact 1-to-1)' if cov_ok else 'FAIL'}",
        "",
        "## Line-by-line mechanical classification:",
    ]
    oid_by_line = {r["line"]: r["opaque_id"] for r in orig_records}
    for ln, sub, cls, preview in line_log:
        oid = oid_by_line.get(ln, "-")
        cov_lines.append(f"L{ln:4d} [§{sub:4s}] {cls:16s} {oid:5s} {preview}")

    (OUT_DIR / "coverage.log").write_text("\n".join(cov_lines) + "\n", encoding="utf-8")

    # Tally verdicts
    tally = {}
    for r in orig_records:
        tally[r["verdict"]] = tally.get(r["verdict"], 0) + 1

    print(
        f"UNBLIND_OK originals={len(orig_records)} controls_pass={ctrl_passed}/{len(ctrl_records)} "
        f"controls_fail={ctrl_failed} discriminating={disc_passed}/{disc_total} coverage={'PASS' if cov_ok else 'FAIL'}"
    )
    print("VERDICT_TALLY=" + ",".join(f"{k}:{v}" for k, v in sorted(tally.items())))


def cmd_check_trace(args):
    """Verify primary_trace.csv has exact 1-to-1 coverage and all cited repository paths exist on disk."""
    stmt_rows = list(csv.DictReader((OUT_DIR / "statements.csv").open("r", encoding="utf-8")))
    verd_rows = list(csv.DictReader((OUT_DIR / "verdicts.csv").open("r", encoding="utf-8")))
    trace_rows = list(csv.DictReader((OUT_DIR / "primary_trace.csv").open("r", encoding="utf-8")))

    s_keys = [(r["line"], r["opaque_id"]) for r in stmt_rows]
    v_keys = [(r["line"], r["opaque_id"]) for r in verd_rows]
    t_keys = [(r["line"], r["opaque_id"]) for r in trace_rows]

    assert s_keys == v_keys == t_keys, f"Key mismatch: stmt={len(s_keys)} verd={len(v_keys)} trace={len(t_keys)}"
    empty_primary = [r["line"] for r in trace_rows if not r["primary_sources"].strip()]
    empty_reg = [r["line"] for r in trace_rows if not r["register_lines"].strip()]
    assert not empty_primary, f"Empty primary_sources on lines: {empty_primary}"
    assert not empty_reg, f"Empty register_lines on lines: {empty_reg}"

    # Verify every cited repository file path in primary_sources and register_lines exists on disk
    path_re = re.compile(r"\b(?:publication|research|data|docs|sim|benchmarks)/[A-Za-z0-9_./-]+\.[A-Za-z0-9]+")
    all_refs = []
    unique_paths = set()
    missing_paths = []
    for r in trace_rows:
        row_paths = path_re.findall(r["primary_sources"]) + path_re.findall(r["register_lines"])
        if "CLAIMS_REGISTER.md" in r["register_lines"] and "publication/2026-12/CLAIMS_REGISTER.md" not in row_paths:
            row_paths.append("publication/2026-12/CLAIMS_REGISTER.md")
        assert row_paths, f"No resolvable file path found on trace row line {r['line']}"
        for p in row_paths:
            all_refs.append((r["line"], p))
            unique_paths.add(p)
            if not (ROOT / p).is_file():
                missing_paths.append((r["line"], p))
    assert not missing_paths, f"Missing primary-trace file paths on disk: {missing_paths}"

    # Update trace verification section in coverage.log
    cov_path = OUT_DIR / "coverage.log"
    cov_text = cov_path.read_text(encoding="utf-8")
    marker = "\n## Primary-trace 1-to-1 check:\n"
    if marker in cov_text:
        cov_text = cov_text.split(marker)[0]
    extra = (
        f"\n## Primary-trace 1-to-1 check:\n"
        f"primary_trace_csv_rows: {len(trace_rows)}\n"
        f"primary_trace_path_refs_checked: {len(all_refs)} (unique_files={len(unique_paths)}, missing_on_disk=0)\n"
        f"primary_trace_status: PASS (exact 1-to-1 with statements.csv and verdicts.csv; 0 empty register_lines; 0 empty primary_sources; 0 missing paths on disk)\n"
    )
    cov_path.write_text(cov_text + extra, encoding="utf-8")
    print(f"TRACE_CHECK_OK rows={len(trace_rows)} unique_paths={len(unique_paths)} path_refs={len(all_refs)} missing_paths=0")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p1 = sub.add_parser("prepare")
    p1.add_argument("--seed", type=int, default=20261221)
    p2 = sub.add_parser("unblind")
    p2.add_argument("--pool-verdicts", required=True)
    sub.add_parser("check-trace")
    args = ap.parse_args()
    if args.cmd == "prepare":
        cmd_prepare(args)
    elif args.cmd == "unblind":
        cmd_unblind(args)
    elif args.cmd == "check-trace":
        cmd_check_trace(args)


if __name__ == "__main__":
    main()
