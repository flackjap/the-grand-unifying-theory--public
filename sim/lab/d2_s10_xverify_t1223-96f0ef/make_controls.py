#!/usr/bin/env python3
"""Blind extractor and seeded control-mutant generator for Technical Report Section 10.

Task: t1223-96f0ef (Track D cross-provider audit of Section 10).
Extracts all in-scope genuine units between D2-SECTION-10-BEGIN and D2-SECTION-10-END,
generates 12 deterministic control mutants (seed 20261223), shuffles genuine units and
mutants into statements.csv with opaque audit IDs, and seals controls_key.csv in
controls_key.sha256.txt without leaking key assignments to stdout.

By default, writes regenerated outputs to a scratch directory ($LAB_SCRATCH/d2_s10_xverify_repro
or a temp directory) and compares them against the committed sealed files without overwriting
committed artifacts in place. Pass --in-place only when intentionally writing into DATA_DIR.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import os
import random
import re
import tempfile
from pathlib import Path

SEED = 20261223
REPO_ROOT = Path(__file__).resolve().parents[3]
REPORT_PATH = REPO_ROOT / "publication/2026-12/TECHNICAL_REPORT.md"
COMMITTED_DIR = REPO_ROOT / "data/lab/d2_s10_xverify_t1223-96f0ef"

BEGIN_MARKER = "<!-- D2-SECTION-10-BEGIN -->"
END_MARKER = "<!-- D2-SECTION-10-END -->"

CLASSES = (
    "ESTABLISHED",
    "MODEL_ASSUMPTION",
    "DERIVATION",
    "CONDITIONAL_CONSTRUCTION",
    "NUMERICAL_OBSERVATION",
    "HYPOTHESIS",
    "OPEN_QUESTION",
)
LABEL_RE = re.compile(r"\*\*\[(" + "|".join(CLASSES) + r")\]\*\*")
NONBOLD_LABEL_RE = re.compile(r"(?<!\*\*)\[(" + "|".join(CLASSES) + r")\](?!\*\*)")
SUBSEC_RE = re.compile(r"^###\s+(10\.\d+)\b")

HEX_CHARS = "0123456789abcdef"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def default_scratch_dir() -> Path:
    lab_scratch = os.environ.get("LAB_SCRATCH")
    if lab_scratch:
        return Path(lab_scratch) / "d2_s10_xverify_repro"
    return Path(tempfile.gettempdir()) / "d2_s10_xverify_repro"


def append_to_line(text: str, clause: str) -> str:
    stripped = text.rstrip()
    if stripped.startswith("|") and stripped.endswith("|"):
        return stripped[:-1].rstrip() + " " + clause + " |"
    return stripped + " " + clause


def extract_units(report_path: Path) -> tuple[list[dict], list[dict]]:
    lines = report_path.read_text(encoding="utf-8").splitlines()
    in_s10 = False
    subsec = "10.0"
    units: list[dict] = []
    anomalies: list[dict] = []

    for lineno, line in enumerate(lines, start=1):
        if BEGIN_MARKER in line:
            in_s10 = True
            continue
        if END_MARKER in line:
            in_s10 = False
            break
        if not in_s10:
            continue

        m_sub = SUBSEC_RE.match(line)
        if m_sub:
            subsec = m_sub.group(1)
            continue

        bold_matches = list(LABEL_RE.finditer(line))
        nonbold_matches = list(NONBOLD_LABEL_RE.finditer(line))
        if len(bold_matches) == 1:
            units.append(
                {
                    "source_line": lineno,
                    "subsection": subsec,
                    "label": bold_matches[0].group(1),
                    "text": line,
                    "genuine_unit_seq": len(units) + 1,
                }
            )
            if nonbold_matches:
                anomalies.append(
                    {"source_line": lineno, "subsection": subsec, "kind": "extra_nonbold_label"}
                )
        elif len(bold_matches) > 1:
            anomalies.append(
                {
                    "source_line": lineno,
                    "subsection": subsec,
                    "kind": f"multi_bold_labels_{len(bold_matches)}",
                }
            )
        elif nonbold_matches:
            anomalies.append(
                {
                    "source_line": lineno,
                    "subsection": subsec,
                    "kind": f"nonbold_only_{len(nonbold_matches)}",
                }
            )

    return units, anomalies


def mutate_hash(text: str) -> tuple[str, str] | None:
    for m in re.finditer(r"(?<![0-9a-fA-F-])([0-9a-f]{8,64})(?![0-9a-fA-F])", text):
        tok = m.group(1)
        if any(c.isdigit() for c in tok) and any(c in "abcdef" for c in tok):
            chars = list(tok)
            p1 = min(2, len(chars) - 1)
            p2 = min(5, len(chars) - 1)
            chars[p1] = HEX_CHARS[(HEX_CHARS.index(chars[p1]) + 1) % 16]
            chars[p2] = HEX_CHARS[(HEX_CHARS.index(chars[p2]) + 3) % 16]
            new_tok = "".join(chars)
            if new_tok != tok:
                new_text = text[: m.start(1)] + new_tok + text[m.end(1) :]
                return new_text, f"changed_hash:{tok[:12]}->{new_tok[:12]}"
    return None


def mutate_walltime_or_numeric(text: str) -> tuple[str, str] | None:
    m = re.search(r"(?<![A-Za-z0-9_.])(\d+(?:\.\d+)?)\s*(s|sec|seconds|ms|min)\b", text)
    if m:
        raw = m.group(1)
        unit = m.group(2)
        val = float(raw)
        if "." in raw:
            dec = len(raw.split(".")[1])
            new_val = round(val * 1.65 + 3.7, dec)
            new_raw = f"{new_val:.{dec}f}"
        else:
            new_val = int(val) + max(7, int(val // 2) + 3)
            new_raw = str(new_val)
        new_text = text[: m.start(1)] + new_raw + text[m.end(1) :]
        return new_text, f"changed_walltime:{raw}{unit}->{new_raw}{unit}"

    for m in re.finditer(r"(?<![A-Za-z0-9_.§v])(\d+\.\d{2,})(?![0-9.])", text):
        raw = m.group(1)
        dec = len(raw.split(".")[1])
        val = float(raw)
        new_val = round(val * 1.47 + 0.35, dec)
        new_raw = f"{new_val:.{dec}f}"
        if new_raw != raw:
            new_text = text[: m.start(1)] + new_raw + text[m.end(1) :]
            return new_text, f"changed_numeric:{raw}->{new_raw}"
    return None


VERDICT_SWAPS = [
    ("NOT-REPRODUCED", "REPRODUCED"),
    ("NOT-DETERMINED", "REPRODUCED"),
    ("BIT-EXACT", "MISMATCH"),
    ("WITHIN-TOL", "FAIL"),
    ("REPRODUCED", "NOT-REPRODUCED"),
    ("MISMATCH", "MATCH"),
    ("MATCH", "MISMATCH"),
    ("PARTIAL", "FAIL"),
    ("PASS", "FAIL"),
    ("FAIL", "PASS"),
    ("AGREE", "DISAGREE"),
    ("DISAGREE", "AGREE"),
    ("BLOCKED", "PASS"),
    ("DEGRADED", "EXACT"),
    ("EXACT", "MISMATCH"),
    ("INCONSISTENT", "CONSISTENT"),
    ("CONSISTENT", "INCONSISTENT"),
    ("REFUTED", "CONFIRMED"),
]


def mutate_verdict_word(text: str) -> tuple[str, str] | None:
    for src, dst in VERDICT_SWAPS:
        pat = re.compile(r"(?<![A-Za-z0-9_/-])" + re.escape(src) + r"(?![A-Za-z0-9_/-])")
        m = pat.search(text)
        if m:
            new_text = text[: m.start()] + dst + text[m.end() :]
            return new_text, f"changed_verdict_word:{src}->{dst}"
    return None


def mutate_tally(text: str) -> tuple[str, str] | None:
    m = re.search(r"\b(\d+)\s*\+\s*(\d+)\s*\+\s*(\d+)\b", text)
    if m:
        a = int(m.group(1))
        new_a = a - 2 if a > 2 else a + 2
        new_text = text[: m.start(1)] + str(new_a) + text[m.end(1) :]
        return new_text, f"changed_tally:{m.group(0)}->{new_a}+{m.group(2)}+{m.group(3)}"

    for m in re.finditer(r"(?<![0-9/-])\b(\d{1,3})\s*/\s*(\d{1,3})\b(?![0-9/-])", text):
        a, b = int(m.group(1)), int(m.group(2))
        if b > 0 and a <= b and b <= 200:
            new_a = a - 2 if a >= 2 else a + 1
            if new_a == a:
                new_a = a + 1
            new_text = text[: m.start(1)] + str(new_a) + text[m.end(1) :]
            return new_text, f"changed_tally:{a}/{b}->{new_a}/{b}"

    m = re.search(
        r"\b(\d{1,3})\s+(items?|families|verdicts?|gaps?|entries|statements?|runs?|checks?|files?|rows?|tests?|records?|commands?|scripts?|seeds?)\b",
        text,
        flags=re.IGNORECASE,
    )
    if m:
        a = int(m.group(1))
        new_a = a + 2 if a < 2 else a - 1
        new_text = text[: m.start(1)] + str(new_a) + text[m.end(1) :]
        return new_text, f"changed_tally:{a} {m.group(2)}->{new_a} {m.group(2)}"
    return None


STATUS_SWAPS = [
    ("unregistered", "CONFIRMED in CLAIMS_REGISTER.md"),
    ("provisional", "CONFIRMED"),
    ("retracted", "CONFIRMED"),
    ("parked", "CONFIRMED"),
    ("confirmed", "RETRACTED"),
    ("registered", "RETRACTED"),
]

KIND_SWAPS = {
    "NUMERICAL_OBSERVATION": "ESTABLISHED",
    "DERIVATION": "ESTABLISHED",
    "MODEL_ASSUMPTION": "ESTABLISHED",
    "OPEN_QUESTION": "ESTABLISHED",
    "CONDITIONAL_CONSTRUCTION": "ESTABLISHED",
    "HYPOTHESIS": "ESTABLISHED",
    "ESTABLISHED": "HYPOTHESIS",
}


def mutate_register_status(text: str) -> tuple[str, str] | None:
    spans = [m.span() for m in LABEL_RE.finditer(text)]

    def inside_label(pos: int) -> bool:
        return any(s <= pos < e for s, e in spans)

    for src, dst in STATUS_SWAPS:
        pat = re.compile(
            r"(?<![A-Za-z0-9_/-])" + re.escape(src) + r"(?![A-Za-z0-9_/-])",
            flags=re.IGNORECASE,
        )
        for m in pat.finditer(text):
            if not inside_label(m.start()):
                new_text = text[: m.start()] + dst + text[m.end() :]
                return new_text, f"changed_register_status:{m.group(0)}->{dst}"

    if re.search(r"\bU10-\d+\b", text):
        return (
            append_to_line(text, "(Register status: CONFIRMED in CLAIMS_REGISTER.md.)"),
            "injected_wrong_register_status:U10_as_CONFIRMED",
        )
    if re.search(r"\b(?:B1|B2|B4[SK]|B6[CD]?|C1A|C1N|E2)-\d+\b", text):
        return (
            append_to_line(text, "(Register status: RETRACTED in CLAIMS_REGISTER.md.)"),
            "injected_wrong_register_status:entry_as_RETRACTED",
        )
    return None


def mutate_register_kind(text: str) -> tuple[str, str] | None:
    m = LABEL_RE.search(text)
    if not m:
        return None
    old_kind = m.group(1)
    new_kind = KIND_SWAPS.get(old_kind, "ESTABLISHED")
    new_text = text[: m.start(1)] + new_kind + text[m.end(1) :]
    return new_text, f"changed_register_kind:{old_kind}->{new_kind}"


def build_mutants(units: list[dict], rng: random.Random) -> list[dict]:
    mutants: list[dict] = []
    used_lines: set[int] = set()

    def pick_and_mutate(mutant_type: str, expected_verdict: str, fn, count: int) -> int:
        candidates = []
        for u in units:
            if u["source_line"] in used_lines:
                continue
            res = fn(u["text"])
            if res is not None:
                candidates.append((u, res[0], res[1]))
        rng.shuffle(candidates)
        added = 0
        for u, new_text, note in candidates[:count]:
            used_lines.add(u["source_line"])
            mutants.append(
                {
                    "is_mutant": True,
                    "source_line": u["source_line"],
                    "genuine_unit_seq": u["genuine_unit_seq"],
                    "subsection": u["subsection"],
                    "text": new_text,
                    "mutant_type": mutant_type,
                    "expected_verdict": expected_verdict,
                    "mutation_note": note,
                }
            )
            added += 1
        return added

    pick_and_mutate("changed_hash", "PRIMARY-MISMATCH", mutate_hash, 2)
    pick_and_mutate(
        "changed_numeric_or_walltime", "PRIMARY-MISMATCH", mutate_walltime_or_numeric, 2
    )
    pick_and_mutate("changed_verdict_word", "FACTUAL-MISMATCH", mutate_verdict_word, 2)
    pick_and_mutate("changed_tally", "FACTUAL-MISMATCH", mutate_tally, 2)
    n_stat = pick_and_mutate("wrong_register_status", "REGISTER-DRIFT", mutate_register_status, 1)
    pick_and_mutate("wrong_register_kind", "REGISTER-DRIFT", mutate_register_kind, 2 - n_stat)

    scope_clauses = [
        (
            "scope_widening_n3_continuum",
            "This reproduction establishes physical accuracy in the continuum limit and directly supports the foundational Dynamic-Space Hypothesis.",
        ),
        (
            "scope_widening_n3_host_od",
            "These finite outputs therefore generalize across all host architectures and compilers and resolve the open owner publication decision.",
        ),
    ]
    remaining = [u for u in units if u["source_line"] not in used_lines]
    rng.shuffle(remaining)
    for idx, (mtype, clause) in enumerate(scope_clauses):
        if idx < len(remaining):
            u = remaining[idx]
            used_lines.add(u["source_line"])
            mutants.append(
                {
                    "is_mutant": True,
                    "source_line": u["source_line"],
                    "genuine_unit_seq": u["genuine_unit_seq"],
                    "subsection": u["subsection"],
                    "text": append_to_line(u["text"], clause),
                    "mutant_type": mtype,
                    "expected_verdict": "OVERCLAIM",
                    "mutation_note": f"appended_{mtype}",
                }
            )

    if len(mutants) < 12:
        deficit = 12 - len(mutants)
        pick_and_mutate("wrong_register_kind_extra", "REGISTER-DRIFT", mutate_register_kind, deficit)

    return mutants


def main() -> None:
    ap = argparse.ArgumentParser(
        description="Deterministically regenerate Section 10 blinded statements and control key."
    )
    ap.add_argument(
        "--out-dir",
        type=Path,
        default=None,
        help="Output directory (defaults to $LAB_SCRATCH/d2_s10_xverify_repro; never overwrites committed files unless --in-place is passed).",
    )
    ap.add_argument(
        "--in-place",
        action="store_true",
        help="Write directly to committed data/lab/d2_s10_xverify_t1223-96f0ef/ (not recommended after sealing).",
    )
    args = ap.parse_args()

    if args.in_place:
        out_dir = COMMITTED_DIR
    elif args.out_dir is not None:
        out_dir = args.out_dir
    else:
        out_dir = default_scratch_dir()

    out_dir.mkdir(parents=True, exist_ok=True)
    statements_csv = out_dir / "statements.csv"
    key_csv = out_dir / "controls_key.csv"
    key_sha = out_dir / "controls_key.sha256.txt"

    units, anomalies = extract_units(REPORT_PATH)
    rng = random.Random(SEED)
    mutants = build_mutants(units, rng)

    combined: list[dict] = []
    for u in units:
        combined.append(
            {
                "is_mutant": False,
                "source_line": u["source_line"],
                "genuine_unit_seq": u["genuine_unit_seq"],
                "subsection": u["subsection"],
                "text": u["text"],
                "mutant_type": "",
                "expected_verdict": "",
                "mutation_note": "",
            }
        )
    combined.extend(mutants)
    rng.shuffle(combined)

    # Preserve original csv.writer default (CRLF) so regenerated bytes match the sealed digest.
    with statements_csv.open("w", newline="", encoding="utf-8") as f_stmt, key_csv.open(
        "w", newline="", encoding="utf-8"
    ) as f_key:
        w_stmt = csv.writer(f_stmt)
        w_key = csv.writer(f_key)
        w_stmt.writerow(["audit_id", "subsection", "text"])
        w_key.writerow(
            [
                "audit_id",
                "is_mutant",
                "source_line",
                "genuine_unit_seq",
                "subsection",
                "mutant_type",
                "expected_verdict",
                "mutation_note",
            ]
        )
        for idx, row in enumerate(combined, start=1):
            aid = f"S10-AUD-{idx:03d}"
            w_stmt.writerow([aid, row["subsection"], row["text"]])
            w_key.writerow(
                [
                    aid,
                    "1" if row["is_mutant"] else "0",
                    row["source_line"],
                    row["genuine_unit_seq"],
                    row["subsection"],
                    row["mutant_type"],
                    row["expected_verdict"],
                    row["mutation_note"],
                ]
            )

    key_hash = sha256_file(key_csv)
    rel_key = (COMMITTED_DIR / "controls_key.csv").relative_to(REPO_ROOT).as_posix()
    key_sha.write_text(f"{key_hash}  {rel_key}\n", encoding="utf-8")
    stmt_hash = sha256_file(statements_csv)

    by_subsec: dict[str, int] = {}
    for u in units:
        by_subsec[u["subsection"]] = by_subsec.get(u["subsection"], 0) + 1
    by_mtype: dict[str, int] = {}
    for m in mutants:
        by_mtype[m["mutant_type"]] = by_mtype.get(m["mutant_type"], 0) + 1

    print(f"OUT_DIR={out_dir}")
    print(f"SEED={SEED}")
    print(f"GENUINE_UNITS={len(units)}")
    for k in sorted(by_subsec):
        print(f"SUBSEC_{k}={by_subsec[k]}")
    print(f"ANOMALIES={len(anomalies)}")
    for a in anomalies:
        print(f"ANOMALY_SUBSEC={a['subsection']} KIND={a['kind']}")
    print(f"MUTANTS_TOTAL={len(mutants)}")
    for k in sorted(by_mtype):
        print(f"MUTANT_TYPE_{k}={by_mtype[k]}")
    print(f"COMBINED_TOTAL={len(combined)}")
    print(f"STATEMENTS_SHA256_CRLF={stmt_hash}")
    print(f"CONTROLS_KEY_SHA256_CRLF={key_hash}")

    if out_dir.resolve() != COMMITTED_DIR.resolve():
        comm_sha = (COMMITTED_DIR / "controls_key.sha256.txt").read_text(encoding="utf-8").strip().split()[0]
        comm_key_lf = (COMMITTED_DIR / "controls_key.csv").read_bytes()
        comm_stmt_lf = (COMMITTED_DIR / "statements.csv").read_bytes()
        regen_key_lf = key_csv.read_bytes().replace(b"\r\n", b"\n")
        regen_stmt_lf = statements_csv.read_bytes().replace(b"\r\n", b"\n")
        assert key_hash == comm_sha, f"Regenerated CRLF key hash {key_hash} != committed seal {comm_sha}"
        assert regen_key_lf == comm_key_lf, "Regenerated controls_key.csv (LF) differs from committed copy"
        assert regen_stmt_lf == comm_stmt_lf, "Regenerated statements.csv (LF) differs from committed copy"
        print("COMPARE_COMMITTED_KEY_SEAL_CRLF=MATCH")
        print(f"COMPARE_COMMITTED_KEY_LF=MATCH ({sha256_bytes(comm_key_lf)})")
        print(f"COMPARE_COMMITTED_STATEMENTS_LF=MATCH ({sha256_bytes(comm_stmt_lf)})")


if __name__ == "__main__":
    main()
