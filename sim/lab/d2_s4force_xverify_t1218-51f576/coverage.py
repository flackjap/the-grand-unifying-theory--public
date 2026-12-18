#!/usr/bin/env python3
"""
Deterministic accounting and coverage replay for D2 s4force audit (t1218-51f576).

Reads only committed durable artifacts under scope_paths:
  - research/track-d/D2-s4force-xverify-t1218-51f576/PREREG.md & PREREG.sha256.txt
  - data/lab/d2_s4force_xverify_t1218-51f576/statements.csv
  - data/lab/d2_s4force_xverify_t1218-51f576/verdicts.csv
  - data/lab/d2_s4force_xverify_t1218-51f576/controls_key.csv & controls_key.sha256.txt
  - data/lab/d2_s4force_xverify_t1218-51f576/primary_trace.csv

Verifies all structural invariants, hash seals, 1-to-1 coverage of all 73 genuine
units and 10 control mutants, strong-unit primary-trace completeness and locator
existence, reproduces all verdict and control-detection counts, and computes the
H0 decision mechanically under the sealed PREREG §7 rule.
"""

import csv
import hashlib
import re
import sys
from collections import Counter
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
REPORT_DIR = REPO_ROOT / "research/track-d/D2-s4force-xverify-t1218-51f576"
DATA_DIR = REPO_ROOT / "data/lab/d2_s4force_xverify_t1218-51f576"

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
EXPECTED_SECTIONS = {"4.3": 12, "4.4": 8, "4.5": 21, "4.6": 4, "4.7": 10, "7.2": 10, "7.3": 8}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_crlf_norm(path: Path) -> tuple[str, int]:
    """Return (SHA-256 of CRLF-normalized bytes, count of CR bytes on disk)."""
    raw = path.read_bytes()
    cr_count = raw.count(b"\r")
    crlf = raw.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")
    return hashlib.sha256(crlf).hexdigest(), cr_count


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
    # 1. Verify PREREG seal
    prereg_path = REPORT_DIR / "PREREG.md"
    prereg_sha_expected = (REPORT_DIR / "PREREG.sha256.txt").read_text(encoding="utf-8").split()[0]
    prereg_sha_actual = sha256_file(prereg_path)
    assert prereg_path.stat().st_size > 0, "PREREG.md is empty"
    assert prereg_sha_actual != EMPTY_SHA256, "PREREG.md has empty-file digest"
    assert prereg_sha_actual == prereg_sha_expected, (
        f"PREREG SHA mismatch: {prereg_sha_actual} != {prereg_sha_expected}"
    )

    # 2. Verify controls_key seal (accepting exact raw CRLF or pure-LF transport normalization)
    key_path = DATA_DIR / "controls_key.csv"
    key_sha_expected = (DATA_DIR / "controls_key.sha256.txt").read_text(encoding="utf-8").split()[0]
    key_sha_raw = sha256_file(key_path)
    key_sha_crlf, key_cr_count = sha256_crlf_norm(key_path)
    if key_sha_raw == key_sha_expected:
        key_seal_note = "SEAL OK (raw bytes match)"
    elif key_cr_count == 0 and key_sha_crlf == key_sha_expected:
        key_seal_note = "SEAL OK (CRLF-normalized match; LF-on-disk transport)"
    else:
        raise AssertionError(
            f"controls_key SHA mismatch: raw={key_sha_raw}, crlf_norm={key_sha_crlf}, "
            f"cr_count={key_cr_count} != expected={key_sha_expected}"
        )

    # 3. Load CSVs with strict column checks
    statements = load_csv(DATA_DIR / "statements.csv", 8)
    verdicts = load_csv(DATA_DIR / "verdicts.csv", 6)
    controls_key = load_csv(key_path, 8)
    primary_trace = load_csv(DATA_DIR / "primary_trace.csv", 10)

    # 4. Verify unit counts and section breakdown
    assert len(statements) == 73, f"Expected 73 genuine units, got {len(statements)}"
    sec_counts = Counter(r["section"] for r in statements)
    assert dict(sec_counts) == EXPECTED_SECTIONS, f"Section counts mismatch: {dict(sec_counts)}"
    unit_ids = [r["unit_id"] for r in statements]
    assert len(set(unit_ids)) == 73, "Duplicate unit_id in statements.csv"
    stmt_by_uid = {r["unit_id"]: r for r in statements}

    # 5. Verify 83-item verdicts and controls_key bijection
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

    # 6. Verify primary_trace.csv completeness and locator file existence
    assert len(primary_trace) == 73, f"Expected 73 primary_trace rows, got {len(primary_trace)}"
    pt_by_uid = {r["unit_id"]: r for r in primary_trace}
    assert set(pt_by_uid.keys()) == set(unit_ids), "primary_trace unit_id bijection failed"

    gen_item_by_uid = {r["source_unit_id"]: r["item_id"] for r in genuine_keys}
    strong_units = 0
    trace_counts = Counter()
    locator_files_checked = 0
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
        # Verify every referenced repo path exists
        for tok in re.split(r";\s*", pt["primary_locators"]):
            tok = tok.strip()
            if not tok:
                continue
            rel_path = tok.split(":")[0].strip()
            if "/" in rel_path:
                full = REPO_ROOT / rel_path
                assert full.exists(), f"Missing primary locator file for {uid}: {rel_path}"
                locator_files_checked += 1

    # 7. Tallies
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
        mutant_rows_out.append((k["mutation_type"], k["item_id"], k["source_unit_id"], k["source_line_no"], k["expected_verdict_class"], got, det, ex))

    # Mechanical H0 decision (PREREG §7)
    if len(genuine_defects) > 0 or len(primary_mismatches) > 0:
        h0_decision = "REFUTED"
    elif len(genuine_gaps) > 0 or len(primary_unresolved) > 0:
        h0_decision = "UNRESOLVED"
    else:
        h0_decision = "CONFIRMED"

    stmt_sha_raw = sha256_file(DATA_DIR / "statements.csv")
    stmt_sha_crlf, _ = sha256_crlf_norm(DATA_DIR / "statements.csv")

    # Print summary
    print("=== D2 s4force Cross-Provider Audit Coverage & Accounting Replay ===")
    print(f"PREREG_SHA256={prereg_sha_actual} (SEAL OK)")
    print(f"CONTROLS_KEY_SHA256_RAW={key_sha_raw}")
    print(f"CONTROLS_KEY_SHA256_CRLF_NORM={key_sha_crlf} ({key_seal_note})")
    print(f"VERDICTS_SHA256={sha256_file(DATA_DIR / 'verdicts.csv')}")
    print(f"STATEMENTS_SHA256_RAW={stmt_sha_raw}")
    print(f"STATEMENTS_SHA256_CRLF_NORM={stmt_sha_crlf}")
    print(f"PRIMARY_TRACE_SHA256={sha256_file(DATA_DIR / 'primary_trace.csv')}")
    print(f"GENUINE_UNITS=73 (unique bijection OK) | SECTIONS=" + ",".join(f"{k}:{sec_counts[k]}" for k in sorted(EXPECTED_SECTIONS)))
    print(f"STRONG_GENUINE_UNITS={strong_units} | NON_STRONG_GENUINE_UNITS={73 - strong_units} | LOCATOR_PATHS_VERIFIED={locator_files_checked}")
    print(f"PRIMARY_TRACE_COUNTS=" + ",".join(f"{k}:{trace_counts.get(k, 0)}" for k in ["PRIMARY-MATCH", "PRIMARY-MISMATCH", "PRIMARY-UNRESOLVED", "NOT-STRONG"]))
    print("ALL_83_VERDICTS=" + ",".join(f"{k}:{all_counts.get(k, 0)}" for k in ["FACTUAL-MISMATCH", "OVERCLAIM", "REGISTER-DRIFT", "PRIMARY-MISMATCH", "UNVERIFIED-GAP", "FAITHFUL"]))
    print("GENUINE_73_VERDICTS=" + ",".join(f"{k}:{genuine_counts.get(k, 0)}" for k in ["FACTUAL-MISMATCH", "OVERCLAIM", "REGISTER-DRIFT", "PRIMARY-MISMATCH", "UNVERIFIED-GAP", "FAITHFUL"]))
    print("MUTANT_10_VERDICTS=" + ",".join(f"{k}:{mutant_counts.get(k, 0)}" for k in ["FACTUAL-MISMATCH", "OVERCLAIM", "REGISTER-DRIFT", "PRIMARY-MISMATCH", "UNVERIFIED-GAP", "FAITHFUL"]))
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
