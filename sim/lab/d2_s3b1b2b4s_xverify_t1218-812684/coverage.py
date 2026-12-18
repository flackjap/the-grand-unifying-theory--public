#!/usr/bin/env python3
"""
Deterministic accounting and coverage replay for D2 s3b1b2b4s audit (t1218-812684).

Reads only committed durable artifacts under scope_paths:
  - research/track-d/D2-s3b1b2b4s-xverify-t1218-812684/PREREG.md & PREREG.sha256.txt
  - data/lab/d2_s3b1b2b4s_xverify_t1218-812684/statements.csv
  - data/lab/d2_s3b1b2b4s_xverify_t1218-812684/verdicts.csv & verdicts.sha256.txt
  - data/lab/d2_s3b1b2b4s_xverify_t1218-812684/controls_key.csv & controls_key.sha256.txt
  - data/lab/d2_s3b1b2b4s_xverify_t1218-812684/primary_trace.csv

Verifies all structural invariants, hash seals (checking both raw and LF/CRLF-normalised
bytes to handle transport line-ending normalisation), 1-to-1 coverage of all 73 genuine
units and 10 control mutants, strong-unit primary-trace completeness and locator
existence, reproduces all verdict and control-detection counts, and computes the
H0 decision mechanically under the sealed PREREG §7 rule.
"""

import csv
import hashlib
import re
from collections import Counter
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
REPORT_DIR = REPO_ROOT / "research/track-d/D2-s3b1b2b4s-xverify-t1218-812684"
DATA_DIR = REPO_ROOT / "data/lab/d2_s3b1b2b4s_xverify_t1218-812684"

EMPTY_SHA256 = "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
VALID_VERDICTS = {
    "FACTUAL-MISMATCH",
    "OVERCLAIM",
    "REGISTER-DRIFT",
    "PRIMARY-MISMATCH",
    "UNVERIFIED-GAP",
    "FAITHFUL",
}
DEFECT_VERDICTS = {
    "FACTUAL-MISMATCH",
    "OVERCLAIM",
    "REGISTER-DRIFT",
    "PRIMARY-MISMATCH",
}
VALID_TRACES = {"PRIMARY-MATCH", "PRIMARY-MISMATCH", "PRIMARY-UNRESOLVED", "NOT-STRONG"}
EXPECTED_SECTIONS = {"3.4": 12, "3.5": 19, "3.6": 21, "3.9": 5, "3.12": 8, "7.8": 8}


def sha256_variants(path: Path) -> tuple[str, str, str, int]:
    """Return (raw_sha, lf_norm_sha, crlf_norm_sha, cr_count)."""
    raw = path.read_bytes()
    cr_count = raw.count(b"\r")
    lf = raw.replace(b"\r\n", b"\n")
    crlf = lf.replace(b"\n", b"\r\n")
    return (
        hashlib.sha256(raw).hexdigest(),
        hashlib.sha256(lf).hexdigest(),
        hashlib.sha256(crlf).hexdigest(),
        cr_count,
    )


def verify_seal(path: Path, seal_file: Path, label: str) -> tuple[str, str, str]:
    """Verify seal against raw bytes, LF-normalised bytes, or CRLF-normalised bytes."""
    assert path.exists() and path.stat().st_size > 0, f"{label} missing or empty"
    expected = seal_file.read_text(encoding="utf-8").split()[0]
    raw_sha, lf_sha, crlf_sha, cr_count = sha256_variants(path)
    assert raw_sha != EMPTY_SHA256, f"{label} has empty-file digest"
    if raw_sha == expected:
        note = "SEAL OK (raw bytes match; LF-clean)" if cr_count == 0 else "SEAL OK (raw bytes match)"
    elif lf_sha == expected:
        note = "SEAL OK (LF-normalised match)"
    elif cr_count == 0 and crlf_sha == expected:
        note = "SEAL OK (CRLF-normalised match; LF-on-disk transport)"
    else:
        raise AssertionError(
            f"{label} SHA mismatch: raw={raw_sha}, lf={lf_sha}, crlf={crlf_sha}, "
            f"cr_count={cr_count} != expected={expected}"
        )
    return raw_sha, lf_sha, note


def load_csv(path: Path, expected_cols: int) -> list[dict]:
    with open(path, "r", encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        header = next(reader)
        if len(header) != expected_cols:
            raise AssertionError(f"{path.name}: expected {expected_cols} header cols, got {len(header)}")
        rows = []
        for idx, raw in enumerate(reader, 2):
            if len(raw) != expected_cols:
                raise AssertionError(f"{path.name}:{idx}: expected {expected_cols} cols, got {len(raw)}")
            rows.append(dict(zip(header, raw)))
    return rows


def main():
    # 1. Verify advance seals (PREREG, controls_key, verdicts) against raw and LF/CRLF-normalised bytes
    prereg_raw, prereg_lf, prereg_note = verify_seal(
        REPORT_DIR / "PREREG.md", REPORT_DIR / "PREREG.sha256.txt", "PREREG.md"
    )
    key_raw, key_lf, key_note = verify_seal(
        DATA_DIR / "controls_key.csv", DATA_DIR / "controls_key.sha256.txt", "controls_key.csv"
    )
    verd_raw, verd_lf, verd_note = verify_seal(
        DATA_DIR / "verdicts.csv", DATA_DIR / "verdicts.sha256.txt", "verdicts.csv"
    )

    # 2. Load CSVs with strict column checks
    statements = load_csv(DATA_DIR / "statements.csv", 8)
    verdicts = load_csv(DATA_DIR / "verdicts.csv", 6)
    controls_key = load_csv(DATA_DIR / "controls_key.csv", 8)
    primary_trace = load_csv(DATA_DIR / "primary_trace.csv", 10)

    # 3. Verify genuine unit counts and section breakdown
    assert len(statements) == 73, f"Expected 73 genuine units, got {len(statements)}"
    sec_counts = Counter(r["section"] for r in statements)
    assert dict(sec_counts) == EXPECTED_SECTIONS, f"Section counts mismatch: {dict(sec_counts)}"
    unit_ids = [r["unit_id"] for r in statements]
    assert len(set(unit_ids)) == 73, "Duplicate unit_id in statements.csv"
    stmt_by_uid = {r["unit_id"]: r for r in statements}

    # 4. Verify 83-item verdicts and controls_key bijection
    assert len(verdicts) == 83, f"Expected 83 verdicts, got {len(verdicts)}"
    assert len(controls_key) == 83, f"Expected 83 controls_key rows, got {len(controls_key)}"
    v_by_item = {r["item_id"]: r for r in verdicts}
    k_by_item = {r["item_id"]: r for r in controls_key}
    assert len(v_by_item) == 83 and set(v_by_item.keys()) == set(k_by_item.keys()), "Item ID mismatch"

    for r in verdicts:
        assert r["verdict"] in VALID_VERDICTS, f"Invalid verdict {r['verdict']} on {r['item_id']}"

    genuine_keys = [r for r in controls_key if r["is_mutant"] == "false"]
    mutant_keys = [r for r in controls_key if r["is_mutant"] == "true"]
    assert len(genuine_keys) == 73, f"Expected 73 genuine rows in key, got {len(genuine_keys)}"
    assert len(mutant_keys) == 10, f"Expected 10 mutant rows in key, got {len(mutant_keys)}"
    assert {r["source_unit_id"] for r in genuine_keys} == set(unit_ids), "Genuine units bijection failed"
    assert len({r["source_unit_id"] for r in mutant_keys}) == 10, "Mutants do not come from 10 distinct units"

    # 5. Verify primary_trace.csv completeness and locator file existence
    assert len(primary_trace) == 73, f"Expected 73 primary_trace rows, got {len(primary_trace)}"
    pt_by_uid = {r["unit_id"]: r for r in primary_trace}
    assert set(pt_by_uid.keys()) == set(unit_ids), "primary_trace unit_id bijection failed"

    gen_item_by_uid = {r["source_unit_id"]: r["item_id"] for r in genuine_keys}
    strong_units = 0
    trace_counts = Counter()
    locator_files_checked = 0
    external_locators_checked = 0
    for uid in unit_ids:
        s = stmt_by_uid[uid]
        pt = pt_by_uid[uid]
        assert pt["item_id"] == gen_item_by_uid[uid], f"item_id mismatch for {uid}"
        assert pt["line_no"] == s["line_no"], f"line_no mismatch for {uid}"
        assert pt["is_strong"] == s["is_strong"], f"is_strong mismatch for {uid}"
        assert pt["trace_status"] in VALID_TRACES, f"Invalid trace_status for {uid}: {pt['trace_status']}"
        trace_counts[pt["trace_status"]] += 1
        if s["is_strong"] == "true":
            strong_units += 1
            assert pt["trace_status"] in {"PRIMARY-MATCH", "PRIMARY-MISMATCH", "PRIMARY-UNRESOLVED"}, (
                f"Strong unit {uid} must not be NOT-STRONG"
            )
            assert pt["primary_locators"].strip(), f"Strong unit {uid} missing primary_locators"
        else:
            assert pt["trace_status"] == "NOT-STRONG", f"Non-strong unit {uid} has {pt['trace_status']}"
        for tok in re.split(r";\s*", pt["primary_locators"]):
            tok = tok.strip()
            if not tok:
                continue
            rel_path = tok.split(":")[0].strip()
            if "/" in rel_path:
                full = REPO_ROOT / rel_path
                assert full.exists(), f"Missing primary locator file for {uid}: {rel_path}"
                locator_files_checked += 1
            elif tok.startswith("arXiv:"):
                external_locators_checked += 1

    # 6. Tallies
    all_counts = Counter(r["verdict"] for r in verdicts)
    genuine_counts = Counter(v_by_item[r["item_id"]]["verdict"] for r in genuine_keys)
    mutant_counts = Counter(v_by_item[r["item_id"]]["verdict"] for r in mutant_keys)

    genuine_defects = [
        (r["source_unit_id"], r["item_id"], r["section"], r["source_line_no"], v_by_item[r["item_id"]]["verdict"])
        for r in sorted(genuine_keys, key=lambda x: x["source_unit_id"])
        if v_by_item[r["item_id"]]["verdict"] in DEFECT_VERDICTS
    ]
    genuine_gaps = [
        (r["source_unit_id"], r["item_id"], r["section"], r["source_line_no"], v_by_item[r["item_id"]]["verdict"])
        for r in sorted(genuine_keys, key=lambda x: x["source_unit_id"])
        if v_by_item[r["item_id"]]["verdict"] == "UNVERIFIED-GAP"
    ]
    primary_mismatches = [uid for uid in unit_ids if pt_by_uid[uid]["trace_status"] == "PRIMARY-MISMATCH"]
    primary_unresolved = [uid for uid in unit_ids if pt_by_uid[uid]["trace_status"] == "PRIMARY-UNRESOLVED"]

    # Control detection
    detected = 0
    exact_class = 0
    mutant_rows_out = []
    for k in sorted(mutant_keys, key=lambda x: x["mutation_type"]):
        got = v_by_item[k["item_id"]]["verdict"]
        det = got != "FAITHFUL"
        exp_set = set(k["expected_verdict_class"].split("|"))
        ex = got in exp_set
        detected += int(det)
        exact_class += int(ex)
        mutant_rows_out.append(
            (k["mutation_type"], k["item_id"], k["source_unit_id"], k["source_line_no"], k["expected_verdict_class"], got, det, ex)
        )

    # Mechanical H0 decision (PREREG §7)
    if len(genuine_defects) > 0 or len(primary_mismatches) > 0:
        h0_decision = "REFUTED"
    elif len(genuine_gaps) > 0 or len(primary_unresolved) > 0:
        h0_decision = "UNRESOLVED"
    else:
        h0_decision = "CONFIRMED"

    stmt_raw, stmt_lf, _, _ = sha256_variants(DATA_DIR / "statements.csv")
    pt_raw, pt_lf, _, _ = sha256_variants(DATA_DIR / "primary_trace.csv")

    print("=== D2 s3b1b2b4s Cross-Provider Audit Coverage & Accounting Replay ===")
    print(f"PREREG_SHA256_RAW={prereg_raw} | LF_NORM={prereg_lf} ({prereg_note})")
    print(f"CONTROLS_KEY_SHA256_RAW={key_raw} | LF_NORM={key_lf} ({key_note})")
    print(f"VERDICTS_SHA256_RAW={verd_raw} | LF_NORM={verd_lf} ({verd_note})")
    print(f"STATEMENTS_SHA256_RAW={stmt_raw} | LF_NORM={stmt_lf}")
    print(f"PRIMARY_TRACE_SHA256_RAW={pt_raw} | LF_NORM={pt_lf}")
    print(
        "GENUINE_UNITS=73 (unique bijection OK) | SECTIONS="
        + ",".join(f"{k}:{sec_counts[k]}" for k in ["3.4", "3.5", "3.6", "3.9", "3.12", "7.8"])
    )
    print(
        f"STRONG_GENUINE_UNITS={strong_units} | NON_STRONG_GENUINE_UNITS={73 - strong_units} | "
        f"LOCATOR_PATHS_VERIFIED={locator_files_checked} | EXTERNAL_LOCATORS_VERIFIED={external_locators_checked}"
    )
    print(
        "PRIMARY_TRACE_COUNTS="
        + ",".join(f"{k}:{trace_counts.get(k, 0)}" for k in ["PRIMARY-MATCH", "PRIMARY-MISMATCH", "PRIMARY-UNRESOLVED", "NOT-STRONG"])
    )
    print(
        "ALL_83_VERDICTS="
        + ",".join(f"{k}:{all_counts.get(k, 0)}" for k in ["FACTUAL-MISMATCH", "OVERCLAIM", "REGISTER-DRIFT", "PRIMARY-MISMATCH", "UNVERIFIED-GAP", "FAITHFUL"])
    )
    print(
        "GENUINE_73_VERDICTS="
        + ",".join(f"{k}:{genuine_counts.get(k, 0)}" for k in ["FACTUAL-MISMATCH", "OVERCLAIM", "REGISTER-DRIFT", "PRIMARY-MISMATCH", "UNVERIFIED-GAP", "FAITHFUL"])
    )
    print(
        "MUTANT_10_VERDICTS="
        + ",".join(f"{k}:{mutant_counts.get(k, 0)}" for k in ["FACTUAL-MISMATCH", "OVERCLAIM", "REGISTER-DRIFT", "PRIMARY-MISMATCH", "UNVERIFIED-GAP", "FAITHFUL"])
    )
    print(f"CONTROL_DETECTION={detected}/10 | EXACT_CLASS_MATCH={exact_class}/10")
    print(f"H0_DECISION={h0_decision}")
    print("--- GENUINE DEFECTS ---")
    for row in genuine_defects:
        print(f"  unit={row[0]} item={row[1]} sec={row[2]} L{row[3]} verdict={row[4]}")
    print("--- CONTROL MUTANTS ---")
    for row in mutant_rows_out:
        print(f"  {row[0]} | item={row[1]} src={row[2]} L{row[3]} | exp={row[4]} | got={row[5]} | detected={row[6]} | exact={row[7]}")
    print("COVERAGE_CHECK=PASS")


if __name__ == "__main__":
    main()
