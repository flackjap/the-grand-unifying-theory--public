#!/usr/bin/env python3
"""Independent G3 per-item composition recomputation and SHA-256 verification.

Task: t1223-96f0ef (Track D cross-provider audit of Section 10).
- Recomputes the G3 per-item composition strictly from the two committed verdicts.csv
  files and REPORT.md section-3 tables of t1221-0eef92 and t1222-5d975e, WITHOUT
  reading data/lab/d2_report/r25_s10-t1222-1f7457/coverage.csv.
- Recomputes SHA-256 digests of every committed file whose hash is quoted in Section 10
  (or in statements.csv when invoked with --blind).

By default, writes regenerated outputs to a scratch directory ($LAB_SCRATCH/d2_s10_xverify_repro
or a temp directory) and verifies byte-for-byte identity against the committed CSVs without
overwriting committed files in place. Pass --in-place to update committed CSVs intentionally.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import os
import re
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
COMMITTED_DIR = REPO_ROOT / "data/lab/d2_s10_xverify_t1223-96f0ef"

V_A = REPO_ROOT / "data/lab/b4k/reexec_step3c-t1221-0eef92/verdicts.csv"
V_B = REPO_ROOT / "data/lab/b4k/reexec_step3c_b-t1222-5d975e/verdicts.csv"
R_A = REPO_ROOT / "research/track-b/B4k-krein-index/reexec-step3c-t1221-0eef92/REPORT.md"
R_B = REPO_ROOT / "research/track-b/B4k-krein-index/reexec-step3c-b-t1222-5d975e/REPORT.md"
CMP_BR_A = REPO_ROOT / "data/lab/b4k/reexec_step3c-t1221-0eef92/cmp_bracket.txt"
CMP_SM_A = REPO_ROOT / "data/lab/b4k/reexec_step3c-t1221-0eef92/cmp_summary.txt"
CMP_BR_B = REPO_ROOT / "data/lab/b4k/reexec_step3c_b-t1222-5d975e/cmp_bracket.txt"
CMP_SM_B = REPO_ROOT / "data/lab/b4k/reexec_step3c_b-t1222-5d975e/cmp_summary.txt"

REPORT_PATH = REPO_ROOT / "publication/2026-12/TECHNICAL_REPORT.md"
STATEMENTS_CSV = COMMITTED_DIR / "statements.csv"
BEGIN_MARKER = "<!-- D2-SECTION-10-BEGIN -->"
END_MARKER = "<!-- D2-SECTION-10-END -->"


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


def item_code(item_str: str) -> str:
    return item_str.strip().split()[0]


def parse_report_sec3(path: Path) -> dict[str, str]:
    """Extract markdown table rows from Section 3 of a step-3c REPORT.md."""
    lines = path.read_text(encoding="utf-8").splitlines()
    in_s3 = False
    rows: dict[str, str] = {}
    for line in lines:
        if line.startswith("## 3."):
            in_s3 = True
            continue
        if in_s3 and line.startswith("## "):
            break
        if in_s3 and line.startswith("|"):
            cells = [c.strip() for c in line.split("|")[1:-1]]
            if cells and re.match(r"^(I[1-8]|C[1-3])\b", cells[0]):
                rows[item_code(cells[0])] = line
    return rows


def recompute_g3() -> tuple[list[dict], str]:
    with V_A.open(encoding="utf-8") as f:
        rows_a = list(csv.DictReader(f))
    with V_B.open(encoding="utf-8") as f:
        rows_b = list(csv.DictReader(f))

    s3_a = parse_report_sec3(R_A)
    s3_b = parse_report_sec3(R_B)

    cmp_br_a = CMP_BR_A.read_text(encoding="utf-8")
    cmp_sm_a = CMP_SM_A.read_text(encoding="utf-8")
    cmp_br_b = CMP_BR_B.read_text(encoding="utf-8")
    cmp_sm_b = CMP_SM_B.read_text(encoding="utf-8")

    b_by_key: dict[tuple[str, str], dict] = {}
    for rb in rows_b:
        if rb["item"].strip() == "OVERALL":
            continue
        b_by_key[(item_code(rb["item"]), rb["setting"].strip())] = rb

    out_rows: list[dict] = []
    n_by_a = 0
    n_by_b = 0
    n_by_comp = 0
    n_remaining_nd = 0
    n_conflicts = 0

    for ra in rows_a:
        if ra["item"].strip() == "OVERALL":
            continue
        code = item_code(ra["item"])
        setting = ra["setting"].strip()
        res_a = ra["result"].strip()
        rb = b_by_key.get((code, setting))
        res_b = rb["result"].strip() if rb else ""

        if rb and res_a == "IDENTICAL" and res_b != "IDENTICAL":
            n_conflicts += 1

        if res_a == "IDENTICAL":
            s3_ok = code in s3_a and "IDENTICAL" in s3_a[code]
            ref_eq = (
                "MATCH"
                if (rb and ra["reference"] == rb["reference"])
                else ("N/A" if not rb else "DIFFERS")
            )
            n_by_a += 1
            out_rows.append(
                {
                    "item_code": code,
                    "item_label": ra["item"].strip(),
                    "setting": setting,
                    "t1221_0eef92_result": res_a,
                    "t1222_5d975e_result": res_b or "NOT-APPLICABLE",
                    "reference_byte_equal": ref_eq,
                    "report_s3_consistent": "YES" if s3_ok else "NO",
                    "composed_status": "COVERED-SINGLE",
                    "covering_record": "t1221-0eef92",
                    "part_breakdown": "whole item",
                }
            )
        elif code in ("C2", "C3") and setting == "all":
            rb_b = b_by_key.get((code, "B"))
            if code == "C2":
                a_parts = [p.strip() for p in ra["observed"].split("/")]
                a_rowA_ok = (
                    ra["reference"].strip() == "rows A,B"
                    and len(a_parts) == 2
                    and a_parts[0] == "IDENTICAL"
                    and "row A IDENTICAL" in s3_a.get("C2", "")
                    and "row A: IDENTICAL" in cmp_br_a
                )
                b_rowB_ok = (
                    rb_b is not None
                    and rb_b["result"].strip() == "IDENTICAL"
                    and "IDENTICAL" in s3_b.get("C2", "")
                    and "C2 row B: IDENTICAL" in cmp_br_b
                )
                if a_rowA_ok and b_rowB_ok:
                    n_by_comp += 1
                    status = "COVERED-BY-COMPOSITION"
                    cover = "t1221-0eef92+t1222-5d975e"
                else:
                    n_remaining_nd += 1
                    status = "NOT-DETERMINED"
                    cover = "INCOMPLETE"
                out_rows.append(
                    {
                        "item_code": code,
                        "item_label": ra["item"].strip(),
                        "setting": setting,
                        "t1221_0eef92_result": res_a,
                        "t1222_5d975e_result": (rb_b["result"].strip() + " (row B)") if rb_b else "ABSENT",
                        "reference_byte_equal": "PART-LEVEL-CHECKED",
                        "report_s3_consistent": "YES" if (a_rowA_ok and b_rowB_ok) else "NO",
                        "composed_status": status,
                        "covering_record": cover,
                        "part_breakdown": "row A: t1221-0eef92 IDENTICAL; row B: t1222-5d975e IDENTICAL",
                    }
                )
            else:  # C3
                a_parts = [p.strip() for p in ra["observed"].split("/")]
                a_l15_ok = (
                    ra["reference"].strip() == "6 lines"
                    and len(a_parts) == 6
                    and all(x == "IDENTICAL" for x in a_parts[:5])
                    and "lines 1–5 IDENTICAL" in s3_a.get("C3", "")
                    and all(f"line {k} [" in cmp_sm_a and "IDENTICAL" in cmp_sm_a for k in range(1, 6))
                )
                m_ref_a = re.search(r"^\s+ref:\s+(BRACKET #B .+)$", cmp_sm_a, flags=re.M)
                m_ref_b = re.search(r"^\s+ref:\s+(BRACKET #B .+)$", cmp_sm_b, flags=re.M)
                l6_ref_eq = bool(m_ref_a and m_ref_b and m_ref_a.group(1) == m_ref_b.group(1))
                b_l6_ok = (
                    rb_b is not None
                    and rb_b["result"].strip() == "IDENTICAL"
                    and "IDENTICAL" in s3_b.get("C3", "")
                    and "C3 line 6: IDENTICAL" in cmp_sm_b
                    and l6_ref_eq
                )
                if a_l15_ok and b_l6_ok:
                    n_by_comp += 1
                    status = "COVERED-BY-COMPOSITION"
                    cover = "t1221-0eef92+t1222-5d975e"
                else:
                    n_remaining_nd += 1
                    status = "NOT-DETERMINED"
                    cover = "INCOMPLETE"
                out_rows.append(
                    {
                        "item_code": code,
                        "item_label": ra["item"].strip(),
                        "setting": setting,
                        "t1221_0eef92_result": res_a,
                        "t1222_5d975e_result": (rb_b["result"].strip() + " (line 6)") if rb_b else "ABSENT",
                        "reference_byte_equal": "MATCH" if l6_ref_eq else "DIFFERS",
                        "report_s3_consistent": "YES" if (a_l15_ok and b_l6_ok) else "NO",
                        "composed_status": status,
                        "covering_record": cover,
                        "part_breakdown": "lines 1-5: t1221-0eef92 IDENTICAL; line 6: t1222-5d975e IDENTICAL",
                    }
                )
        else:
            ref_eq_bool = rb is not None and ra["reference"] == rb["reference"]
            s3_ok = code in s3_b and "IDENTICAL" in s3_b[code]
            if rb is not None and res_b == "IDENTICAL" and ref_eq_bool and s3_ok:
                n_by_b += 1
                status = "COVERED-SINGLE"
                cover = "t1222-5d975e"
            else:
                n_remaining_nd += 1
                status = "NOT-DETERMINED"
                cover = "NONE"
            out_rows.append(
                {
                    "item_code": code,
                    "item_label": ra["item"].strip(),
                    "setting": setting,
                    "t1221_0eef92_result": res_a,
                    "t1222_5d975e_result": res_b or "ABSENT",
                    "reference_byte_equal": "MATCH" if ref_eq_bool else "DIFFERS",
                    "report_s3_consistent": "YES" if s3_ok else "NO",
                    "composed_status": status,
                    "covering_record": cover,
                    "part_breakdown": "whole item",
                }
            )

    verdict = (
        "AGREE"
        if (
            len(out_rows) == 18
            and n_by_a == 12
            and n_by_b == 4
            and n_by_comp == 2
            and n_remaining_nd == 0
            and n_conflicts == 0
            and all(r["report_s3_consistent"] == "YES" for r in out_rows)
        )
        else "DISAGREE"
    )
    return out_rows, verdict


HASH_TARGETS = [
    ("data/lab/d2_repro/PREREG.md", "data/lab/d2_repro/PREREG.md"),
    ("data/lab/c1_virial/SHA256SUMS.txt", "data/lab/c1_virial/SHA256SUMS.txt"),
    ("b2_mfls_branch.csv", "data/lab/b2_mfls_branch.csv"),
    ("b2_prec.csv", "data/lab/b2_prec.csv"),
    ("data/lab/b1/original.txt", "data/lab/b1/original.txt"),
    ("data/lab/b4k/SHA256SUMS.txt", "data/lab/b4k/SHA256SUMS.txt"),
    ("results.csv", "data/lab/b4k/step2/results.csv"),
    ("the file is not byte-identical to", "data/lab/b4k/step2/results.csv"),
    ("data/lab/b6d/stage2b/ladder.csv", "data/lab/b6d/stage2b/ladder.csv"),
    ("Record t1221-0eef92 (PREREG SHA-256", "research/track-b/B4k-krein-index/reexec-step3c-t1221-0eef92/PREREG.md"),
    ("Record t1222-5d975e (bracket #B only; PREREG SHA-256", "research/track-b/B4k-krein-index/reexec-step3c-b-t1222-5d975e/PREREG.md"),
]


def resolve_target_file(text: str, start: int) -> str:
    prefix = text[max(0, start - 220) : start]
    best_pos = -1
    best_path = "UNKNOWN"
    for cue, rel in HASH_TARGETS:
        pos = prefix.rfind(cue)
        if pos > best_pos:
            best_pos = pos
            best_path = rel
    return best_path


def check_hashes(blind: bool) -> list[dict]:
    records: list[tuple[str, str]] = []
    if blind:
        with STATEMENTS_CSV.open(encoding="utf-8") as f:
            for r in csv.DictReader(f):
                records.append((r["audit_id"], r["text"]))
    else:
        lines = REPORT_PATH.read_text(encoding="utf-8").splitlines()
        in_s10 = False
        for lineno, line in enumerate(lines, start=1):
            if BEGIN_MARKER in line:
                in_s10 = True
                continue
            if END_MARKER in line:
                break
            if in_s10:
                records.append((f"L{lineno}", line))

    results: list[dict] = []
    for loc, text in records:
        for m in re.finditer(r"(?<![0-9a-fA-F-])([0-9a-f]{8,64})(?![0-9a-fA-F])", text):
            tok = m.group(1)
            if not (any(c.isdigit() for c in tok) and any(c in "abcdef" for c in tok)):
                continue
            rel = resolve_target_file(text, m.start(1))
            full = REPO_ROOT / rel if rel != "UNKNOWN" else None
            present = bool(full and full.is_file())
            recomp = sha256_file(full) if present else ""
            if not present:
                status = "ABSENT_FROM_WORKSPACE"
            elif len(tok) == 64:
                status = "MATCH" if recomp == tok else "MISMATCH"
            else:
                status = "MATCH_PREFIX" if recomp.startswith(tok) else "MISMATCH"
            results.append(
                {
                    "locator": loc,
                    "file_path": rel,
                    "present_in_workspace": "yes" if present else "no",
                    "quoted_hash": tok,
                    "quoted_length": len(tok),
                    "recomputed_sha256": recomp,
                    "status": status,
                }
            )
    return results


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--blind", action="store_true", help="Check hashes in statements.csv instead of TECHNICAL_REPORT.md")
    ap.add_argument(
        "--out-dir",
        type=Path,
        default=None,
        help="Output directory (defaults to $LAB_SCRATCH/d2_s10_xverify_repro; never overwrites committed files unless --in-place is passed).",
    )
    ap.add_argument(
        "--in-place",
        action="store_true",
        help="Write directly to committed data/lab/d2_s10_xverify_t1223-96f0ef/.",
    )
    args = ap.parse_args()

    if args.in_place:
        out_dir = COMMITTED_DIR
    elif args.out_dir is not None:
        out_dir = args.out_dir
    else:
        out_dir = default_scratch_dir()

    out_dir.mkdir(parents=True, exist_ok=True)
    g3_rows, g3_verdict = recompute_g3()
    g3_path = out_dir / "g3_composition.csv"
    with g3_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(g3_rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(g3_rows)

    print(f"OUT_DIR={out_dir}")
    print(f"G3_ITEMS={len(g3_rows)}")
    print(f"G3_BY_T1221={sum(1 for r in g3_rows if r['covering_record']=='t1221-0eef92')}")
    print(f"G3_BY_T1222={sum(1 for r in g3_rows if r['covering_record']=='t1222-5d975e')}")
    print(f"G3_BY_COMP={sum(1 for r in g3_rows if r['covering_record']=='t1221-0eef92+t1222-5d975e')}")
    print(f"G3_REMAINING_ND={sum(1 for r in g3_rows if r['composed_status']=='NOT-DETERMINED')}")
    print(f"G3_COMPOSITION_VERDICT={g3_verdict}")

    h_rows = check_hashes(blind=args.blind)
    if args.blind:
        print(f"BLIND_HASH_CHECKS={len(h_rows)}")
        for r in h_rows:
            print(f"  {r['locator']}: {r['file_path']} [{r['status']}] quoted={r['quoted_hash'][:16]} recomp={r['recomputed_sha256'][:16]}")
    else:
        h_path = out_dir / "hash_checks.csv"
        with h_path.open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(h_rows[0].keys()), lineterminator="\n")
            w.writeheader()
            w.writerows(h_rows)
        print(f"GENUINE_HASH_CHECKS={len(h_rows)}")
        print(f"GENUINE_HASH_MISMATCHES={sum(1 for r in h_rows if r['status']=='MISMATCH')}")

        if out_dir.resolve() != COMMITTED_DIR.resolve():
            assert g3_path.read_bytes() == (COMMITTED_DIR / "g3_composition.csv").read_bytes(), (
                "Regenerated g3_composition.csv differs from committed copy"
            )
            assert h_path.read_bytes() == (COMMITTED_DIR / "hash_checks.csv").read_bytes(), (
                "Regenerated hash_checks.csv differs from committed copy"
            )
            print("COMPARE_COMMITTED_G3_CSV=BYTE-IDENTICAL")
            print("COMPARE_COMMITTED_HASH_CHECKS_CSV=BYTE-IDENTICAL")


if __name__ == "__main__":
    main()
