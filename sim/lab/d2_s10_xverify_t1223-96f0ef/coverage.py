#!/usr/bin/env python3
"""Unblind control mutants, verify seals, check 100% coverage, and evaluate H0.

Task: t1223-96f0ef (Track D cross-provider audit of Section 10).
Reads sealed PREREG.md, controls_key.csv, statements.csv, verdicts.csv, and
primary_trace.csv, verifies every SHA-256 seal (with explicit disclosed
CRLF-normalization check for controls_key.csv per Deviation D1), scores mutant
detection and exact-class match, maps genuine units back to exact
TECHNICAL_REPORT.md line numbers, evaluates H0 under PREREG §3, and writes
coverage.log (to $LAB_SCRATCH/d2_s10_xverify_repro by default, comparing byte-for-byte
with the committed coverage.log unless --in-place is passed).
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import os
import re
import tempfile
from collections import Counter
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
DATA_DIR = REPO_ROOT / "data/lab/d2_s10_xverify_t1223-96f0ef"
RES_DIR = REPO_ROOT / "research/track-d/D2-s10-xverify-t1223-96f0ef"

PREREG_MD = RES_DIR / "PREREG.md"
PREREG_SHA = RES_DIR / "PREREG.sha256.txt"
STATEMENTS_CSV = DATA_DIR / "statements.csv"
KEY_CSV = DATA_DIR / "controls_key.csv"
KEY_SHA = DATA_DIR / "controls_key.sha256.txt"
VERDICTS_CSV = DATA_DIR / "verdicts.csv"
VERDICTS_SHA = DATA_DIR / "verdicts.sha256.txt"
TRACE_CSV = DATA_DIR / "primary_trace.csv"
COMMITTED_COVERAGE_LOG = DATA_DIR / "coverage.log"

TECH_REPORT = REPO_ROOT / "publication/2026-12/TECHNICAL_REPORT.md"
REGISTER = REPO_ROOT / "publication/2026-12/CLAIMS_REGISTER.md"
PINNED_REPORT_SHA = "2ae9776b175d888a8aad0279d9250eee42a881a6885601b9606dea6f11abd6a2"
PINNED_REGISTER_SHA = "0a78c128459d6f3e08d380a4897856be2de072deece8f982ba1a7c3c82592beb"

VALID_VERDICTS = (
    "FACTUAL-MISMATCH",
    "OVERCLAIM",
    "REGISTER-DRIFT",
    "PRIMARY-MISMATCH",
    "UNVERIFIED-GAP",
    "FAITHFUL",
)

VALID_TRACE_OUTCOMES = ("MATCH", "MISMATCH", "ABSENT", "UNVERIFIABLE")
EXPECTED_TRACE_FIELDS = [
    "source_line",
    "audit_id",
    "subsection",
    "primary_file",
    "locator",
    "quoted_value",
    "primary_value",
    "outcome",
    "note",
]


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def default_scratch_dir() -> Path:
    lab_scratch = os.environ.get("LAB_SCRATCH")
    if lab_scratch:
        return Path(lab_scratch) / "d2_s10_xverify_repro"
    return Path(tempfile.gettempdir()) / "d2_s10_xverify_repro"


def verify_seal_strict(target: Path, sha_file: Path) -> tuple[bool, str, str]:
    recorded = sha_file.read_text(encoding="utf-8").strip().split()[0]
    actual = sha256_file(target)
    return actual == recorded, actual, recorded


def verify_seal_allow_lf_transport(target: Path, sha_file: Path) -> tuple[str, str, str, str]:
    """Verify seal; allow exact LF->CRLF reconstruction ONLY if target has 0 CR bytes."""
    recorded = sha_file.read_text(encoding="utf-8").strip().split()[0]
    raw = target.read_bytes()
    raw_sha = sha256_bytes(raw)
    if raw_sha == recorded:
        return "RAW_OK", raw_sha, raw_sha, recorded
    if b"\r" not in raw:
        crlf = raw.replace(b"\n", b"\r\n")
        crlf_sha = sha256_bytes(crlf)
        if crlf_sha == recorded:
            return "CRLF_RECONSTRUCTED_OK", raw_sha, crlf_sha, recorded
        return "MISMATCH", raw_sha, crlf_sha, recorded
    return "MISMATCH", raw_sha, raw_sha, recorded


def validate_primary_trace(genuine_lines: set[str]) -> tuple[int, int, Counter]:
    with TRACE_CSV.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        assert reader.fieldnames == EXPECTED_TRACE_FIELDS, (
            f"Unexpected primary_trace.csv header: {reader.fieldnames}"
        )
        rows = list(reader)
    outcomes = Counter()
    traced_lines: set[str] = set()
    for idx, r in enumerate(rows, start=2):
        assert None not in r, f"primary_trace.csv row {idx} has overflow columns: {r[None]}"
        for col in EXPECTED_TRACE_FIELDS[:-1]:
            assert r[col] is not None and r[col].strip() != "", (
                f"primary_trace.csv row {idx} missing value in column {col}"
            )
        assert r["outcome"] in VALID_TRACE_OUTCOMES, (
            f"primary_trace.csv row {idx} invalid outcome {r['outcome']!r}"
        )
        assert r["source_line"] in genuine_lines, (
            f"primary_trace.csv row {idx} source_line {r['source_line']!r} not a genuine unit"
        )
        outcomes[r["outcome"]] += 1
        traced_lines.add(r["source_line"])
    return len(rows), len(traced_lines), outcomes


def check_register_tags() -> tuple[int, int]:
    """Verify all [reg: ID; KIND; STATUS] tags inside Section 10 against CLAIMS_REGISTER.md."""
    rep_lines = TECH_REPORT.read_text(encoding="utf-8").splitlines()
    in_s10 = False
    s10_lines: list[str] = []
    for ln in rep_lines:
        if "<!-- D2-SECTION-10-BEGIN -->" in ln:
            in_s10 = True
            continue
        if "<!-- D2-SECTION-10-END -->" in ln:
            break
        if in_s10:
            s10_lines.append(ln)
    tags = sorted(set(re.findall(r"\[reg:\s*([^;\]]+);\s*([^;\]]+);\s*([^\]]+)\]", "\n".join(s10_lines))))
    reg_map: dict[str, tuple[str, str]] = {}
    for ln in REGISTER.read_text(encoding="utf-8").splitlines():
        if ln.startswith("|"):
            cells = [c.strip() for c in ln.split("|")[1:-1]]
            if len(cells) >= 6 and re.match(r"^[A-Z0-9]+-\d+$", cells[0]):
                reg_map[cells[0]] = (cells[2], cells[5])
    mismatches = [
        (cid, (kind, status), reg_map.get(cid))
        for cid, kind, status in tags
        if cid not in reg_map or reg_map[cid] != (kind, status)
    ]
    assert not mismatches, f"Register tag mismatches: {mismatches}"
    return len(tags), len(mismatches)


def main() -> None:
    ap = argparse.ArgumentParser(
        description="Verify seals, validate primary_trace.csv, unblind controls, and evaluate H0."
    )
    ap.add_argument(
        "--out-dir",
        type=Path,
        default=None,
        help="Output directory for coverage.log (defaults to $LAB_SCRATCH/d2_s10_xverify_repro).",
    )
    ap.add_argument(
        "--in-place",
        action="store_true",
        help="Write coverage.log directly to committed data/lab/d2_s10_xverify_t1223-96f0ef/coverage.log.",
    )
    args = ap.parse_args()

    if args.in_place:
        out_dir = DATA_DIR
    elif args.out_dir is not None:
        out_dir = args.out_dir
    else:
        out_dir = default_scratch_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    out_log = out_dir / "coverage.log"

    lines: list[str] = []

    def emit(s: str = "") -> None:
        lines.append(s)
        print(s)

    emit("=== D2 SECTION 10 CROSS-PROVIDER AUDIT COVERAGE & UNBLINDING LOG (t1223-96f0ef) ===")
    emit("")
    emit("## 1. Cryptographic Seal & Snapshot Verification")
    rep_sha = sha256_file(TECH_REPORT)
    reg_sha = sha256_file(REGISTER)
    assert rep_sha == PINNED_REPORT_SHA, f"TECHNICAL_REPORT.md hash mismatch: {rep_sha}"
    assert reg_sha == PINNED_REGISTER_SHA, f"CLAIMS_REGISTER.md hash mismatch: {reg_sha}"
    emit(f"TECHNICAL_REPORT.md: OK ({rep_sha})")
    emit(f"CLAIMS_REGISTER.md:  OK ({reg_sha})")

    for label, target, seal in [
        ("PREREG.md", PREREG_MD, PREREG_SHA),
        ("verdicts.csv", VERDICTS_CSV, VERDICTS_SHA),
    ]:
        ok, actual, rec = verify_seal_strict(target, seal)
        assert ok, f"Seal mismatch for {label}: actual={actual} recorded={rec}"
        emit(f"{label:18s}: SEAL OK ({actual})")

    k_mode, k_raw, k_crlf, k_rec = verify_seal_allow_lf_transport(KEY_CSV, KEY_SHA)
    assert k_mode in ("RAW_OK", "CRLF_RECONSTRUCTED_OK"), (
        f"Seal mismatch for controls_key.csv: raw={k_raw} crlf={k_crlf} recorded={k_rec}"
    )
    if k_mode == "RAW_OK":
        emit(f"{'controls_key.csv':18s}: SEAL OK ({k_raw})")
    else:
        emit(
            f"{'controls_key.csv':18s}: SEAL OK AFTER CRLF-NORMALIZATION "
            f"(Deviation D1 LF-transport; raw_lf={k_raw} crlf_reconstructed={k_crlf} == sealed={k_rec})"
        )

    with STATEMENTS_CSV.open(encoding="utf-8") as f:
        stmts = {r["audit_id"]: r for r in csv.DictReader(f)}
    with KEY_CSV.open(encoding="utf-8") as f:
        keys = {r["audit_id"]: r for r in csv.DictReader(f)}
    with VERDICTS_CSV.open(encoding="utf-8") as f:
        vrows = list(csv.DictReader(f))

    assert len(vrows) == len(stmts) == len(keys), (
        f"Row count mismatch: verdicts={len(vrows)} statements={len(stmts)} key={len(keys)}"
    )
    verdicts = {r["audit_id"]: r for r in vrows}
    assert set(verdicts.keys()) == set(stmts.keys()) == set(keys.keys()), "audit_id set mismatch"
    for aid, vr in verdicts.items():
        assert vr["verdict"] in VALID_VERDICTS, f"Invalid verdict for {aid}: {vr['verdict']}"
        assert vr["reason"].strip(), f"Empty reason for {aid}"

    mutants = []
    genuines = []
    for aid in sorted(keys):
        k = keys[aid]
        v = verdicts[aid]
        merged = {**k, **v}
        if k["is_mutant"] == "1":
            mutants.append(merged)
        else:
            genuines.append(merged)

    genuine_line_tags = {f"L{g['source_line']}" for g in genuines}
    n_trace_rows, n_traced_units, trace_outcomes = validate_primary_trace(genuine_line_tags)
    trace_breakdown = ", ".join(
        f"{k}={trace_outcomes[k]}" for k in VALID_TRACE_OUTCOMES if trace_outcomes[k]
    )
    n_reg_tags, n_reg_mism = check_register_tags()

    emit("")
    emit("## 2. Coverage Check")
    emit(f"Total shuffled items scored: {len(verdicts)}/{len(stmts)} (100.0%)")
    emit(f"Genuine units:  {len(genuines)}")
    emit(f"Control mutants:{len(mutants)}")
    emit(
        f"Primary trace rows validated: {n_trace_rows} rows covering {n_traced_units} unique genuine units "
        f"(0 malformed rows; outcomes: {trace_breakdown})"
    )
    emit(f"Register tags verified: {n_reg_tags} unique [reg: ID; KIND; STATUS] tags ({n_reg_mism} Kind/Status mismatches)")

    emit("")
    emit("## 3. Seeded Control-Mutant Performance (Unblinded)")
    n_det = 0
    n_exact = 0
    for m in sorted(mutants, key=lambda x: (x["mutant_type"], x["audit_id"])):
        det = m["verdict"] != "FAITHFUL"
        exact = m["verdict"] == m["expected_verdict"]
        n_det += int(det)
        n_exact += int(exact)
        emit(
            f"  {m['audit_id']} | L{m['source_line']} | type={m['mutant_type']:28s} | "
            f"expected={m['expected_verdict']:16s} | got={m['verdict']:16s} | "
            f"detected={'YES' if det else 'NO'} | exact={'YES' if exact else 'NO'} | {m['mutation_note']}"
        )
    emit(f"Mutant detection rate:   {n_det}/{len(mutants)} ({100.0*n_det/len(mutants):.1f}%)")
    emit(f"Exact-class match rate:  {n_exact}/{len(mutants)} ({100.0*n_exact/len(mutants):.1f}%)")
    emit(
        "Note: Detection on these seeded mutant types does not establish semantic completeness; "
        "co-presence of unmutated genuine twins and appended-clause style further limit mutant sensitivity."
    )

    emit("")
    emit("## 4. Genuine Section 10 Units Summary")
    subsec_counts: dict[str, Counter] = {}
    overall = Counter()
    defects = []
    for g in sorted(genuines, key=lambda x: int(x["source_line"])):
        ss = g["subsection"]
        subsec_counts.setdefault(ss, Counter())[g["verdict"]] += 1
        overall[g["verdict"]] += 1
        if g["verdict"] != "FAITHFUL":
            defects.append(g)

    for ss in sorted(subsec_counts):
        c = subsec_counts[ss]
        tot = sum(c.values())
        breakdown = ", ".join(f"{k}={c[k]}" for k in VALID_VERDICTS if c[k])
        emit(f"  Section {ss}: total={tot} ({breakdown})")
    emit(
        "  OVERALL GENUINE: "
        + f"total={len(genuines)} ("
        + ", ".join(f"{k}={overall[k]}" for k in VALID_VERDICTS if overall[k])
        + ")"
    )

    h0 = "REFUTED" if defects else "NOT REFUTED"
    emit("")
    emit(f"## 5. Pre-Registered H0 Decision: {h0}")
    emit(f"Defective genuine units: {len(defects)}/{len(genuines)}")
    for d in defects:
        emit(
            f"  L{d['source_line']} ({d['subsection']}, {d['audit_id']}, unit #{d['genuine_unit_seq']}): "
            f"{d['verdict']} — {d['reason']}"
        )

    out_text = "\n".join(lines) + "\n"
    out_log.write_text(out_text, encoding="utf-8")

    if out_dir.resolve() != DATA_DIR.resolve():
        assert out_log.read_bytes() == COMMITTED_COVERAGE_LOG.read_bytes(), (
            "Regenerated coverage.log differs from committed data/lab/d2_s10_xverify_t1223-96f0ef/coverage.log"
        )
        print("COMPARE_COMMITTED_COVERAGE_LOG=BYTE-IDENTICAL")


if __name__ == "__main__":
    main()
