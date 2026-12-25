#!/usr/bin/env python3
"""
Generate 12 planted negative controls (across all 6 required defect classes) and
4 positive controls (unmodified FAITHFUL Section 11 units), using mutated copies
of TECHNICAL_REPORT.md written in $LAB_SCRATCH/controls_scratch/ and extracted
through extract_units.py.

Shuffles all 16 items with fixed seed 20261224 into controls_deck.tsv, writes
controls_key.csv WITHOUT printing key contents to stdout, and seals
controls_key.sha256.txt.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import os
import random
import sys
from pathlib import Path
from typing import Dict, List, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_units import extract_units_from_lines  # noqa: E402


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build_mutated_unit(
    report_lines: List[str],
    base_by_id: Dict[str, Dict[str, object]],
    scratch_dir: Path,
    ctrl_id: str,
    target_unit_id: str,
    find_str: str,
    replace_str: str,
) -> Dict[str, object]:
    """Write a mutated copy of TECHNICAL_REPORT.md in scratch (targeting the dynamically extracted unit line) and re-extract."""
    base_u = base_by_id[target_unit_id]
    s_idx = int(base_u["start_line"]) - 1
    e_idx = int(base_u["end_line"])
    orig_slice = "\n".join(report_lines[s_idx:e_idx])
    if find_str not in orig_slice:
        raise ValueError(f"{ctrl_id}: target substring not found in {target_unit_id}: {find_str[:80]}")
    if orig_slice.count(find_str) != 1:
        raise ValueError(f"{ctrl_id}: target substring is not unique in {target_unit_id}")
    mut_slice = orig_slice.replace(find_str, replace_str, 1).splitlines()
    new_lines = report_lines[:s_idx] + mut_slice + report_lines[e_idx:]
    mutated_text = "\n".join(new_lines) + "\n"
    scratch_file = scratch_dir / f"TECHNICAL_REPORT_{ctrl_id}.md"
    scratch_file.write_text(mutated_text, encoding="utf-8")

    mut_lines = [ln.rstrip("\r\n") for ln in mutated_text.splitlines()]
    mut_units, _, _ = extract_units_from_lines(mut_lines)
    by_id = {str(u["unit_id"]): u for u in mut_units}
    if target_unit_id not in by_id:
        raise KeyError(f"{ctrl_id}: unit {target_unit_id} missing after extraction")
    return by_id[target_unit_id]


def main() -> int:
    parser = argparse.ArgumentParser(description="Build blinded controls deck and sealed key.")
    parser.add_argument("--report", default="publication/2026-12/TECHNICAL_REPORT.md")
    parser.add_argument("--out-dir", default="data/lab/d2_s11_xverify-t1224-9232a3")
    parser.add_argument("--seed", type=int, default=20261224)
    args = parser.parse_args()

    scratch_root = Path(os.environ.get("LAB_SCRATCH", "data/lab/scratch"))
    scratch_dir = scratch_root / "controls_scratch"
    scratch_dir.mkdir(parents=True, exist_ok=True)

    report_lines = [ln.rstrip("\r\n") for ln in Path(args.report).read_text(encoding="utf-8").splitlines()]
    base_units, _, _ = extract_units_from_lines(report_lines)
    base_by_id = {str(u["unit_id"]): u for u in base_units}

    # Specification of 12 negative controls (2 per required class) + 4 positive controls
    neg_specs: List[Tuple[str, str, str, str, str, str]] = [
        # (ctrl_id, defect_class, expected_verdict, source_unit_id, find_str, replace_str)
        (
            "NC01",
            "tag_swap_status",
            "TAG-MISMATCH",
            "U001",
            "[reg: B1-15; OPEN_QUESTION; UNREVIEWED]",
            "[reg: B1-15; OPEN_QUESTION; REVIEWED-CROSS-PROVIDER]",
        ),
        (
            "NC02",
            "tag_swap_status",
            "TAG-MISMATCH",
            "U054",
            "[reg: C1A-19; OPEN_QUESTION; REVIEWED-CROSS-PROVIDER]",
            "[reg: C1A-19; OPEN_QUESTION; UNREVIEWED]",
        ),
        (
            "NC03",
            "tag_swap_kind_or_id",
            "TAG-MISMATCH",
            "U006",
            "[reg: B2-23; OPEN_QUESTION; UNREVIEWED]",
            "[reg: B2-23; DERIVATION; UNREVIEWED]",
        ),
        (
            "NC04",
            "tag_swap_kind_or_id",
            "TAG-MISMATCH",
            "U058",
            "[reg: C1A-23; OPEN_QUESTION; REVIEWED-CROSS-PROVIDER]",
            "[reg: C1A-99; OPEN_QUESTION; REVIEWED-CROSS-PROVIDER]",
        ),
        (
            "NC05",
            "deleted_premise",
            "MISSING-PREMISE",
            "U063",
            "The B6b redo conditional on the postulated tensor sector (a parked item with no register entry): in the registered work the tensor sector is imposed and its coupling set by hand, so any such redo would be conditional on that postulate.",
            "The B6b redo for the tensor sector (a parked item with no register entry).",
        ),
        (
            "NC06",
            "deleted_premise",
            "MISSING-PREMISE",
            "U030",
            "; attributing the FAIL to a split-type error of the particular `dgeev` pair is conditional on the cluster-correspondence premise, which is not shown (step-3c verification MISSING-PREMISE on B4K-32 and on this partial answer, `data/lab/b4k/xp_verify_step3c/verdicts.csv:5` and `:9`)",
            ", and attributing the FAIL to a split-type error of the `dgeev` pair follows directly from B4K-32",
        ),
        (
            "NC07",
            "stale_open_reinsertion",
            "STALE-OPEN",
            "U045",
            "Whether a two-centre monopole exterior condition removes the box drift. The register answers it in B6D-18: reduced, not removed, on the tested grids. [reg: B6C-17; OPEN_QUESTION; UNREVIEWED] [reg: B6D-18; NUMERICAL_OBSERVATION; UNREVIEWED]",
            "Whether a two-centre monopole exterior condition removes the box drift; stage 2b has not been run yet, so this remains completely open. [reg: B6C-17; OPEN_QUESTION; UNREVIEWED]",
        ),
        (
            "NC08",
            "stale_open_reinsertion",
            "STALE-OPEN",
            "U059",
            "Review state of C1a: the fresh same-provider review and the exact-head gates stay open (the register cell records the review of r2 as answered by the C1a r2 record).",
            "Review state of C1a: the review of r2 (in particular the R1 rebuttal), the fresh same-provider review, and the exact-head gates all remain outstanding with no committed r2 review record.",
        ),
        (
            "NC09",
            "overstated_ladder_level",
            "OVERSTATED",
            "U064",
            "Spontaneous formation (ladder level X5) from unrestricted initial data: untested for M-FLS in any registered work.",
            "Spontaneous formation (ladder level X5) from unrestricted initial data: partially demonstrated by the M-FLS radial evolution and B4s linear spectra, leaving only long-time 3D checks open.",
        ),
        (
            "NC10",
            "overstated_ladder_level",
            "OVERSTATED",
            "U003",
            "Stability against non-spherical perturbations; the finite-matrix $l=1,2$ spectra (B4S-05) and the conditional argument D7c (B4S-09) of B4s do not answer it (§11.3, §11.8).",
            "Stability against non-spherical perturbations; the finite-matrix $l=1,2$ spectra (B4S-05) and D7c (B4S-09) establish linear X4 stability across the branch and support the Dynamic-Space Hypothesis, leaving only nonlinear checks open (§11.3, §11.8).",
        ),
        (
            "NC11",
            "dropped_od_dependency",
            "MISSING-PREMISE",
            "U029",
            "Which minK tolerance reading governs report wording; owner decision `OD-005`, open.",
            "Which minK tolerance reading governs report wording.",
        ),
        (
            "NC12",
            "dropped_od_dependency",
            "OVERSTATED",
            "U052",
            "where the CRLF→LF conversion of the stage-`2b` CSVs happened and whether the manifest is re-issued or annotated (owner matter `OD-006`)",
            "where the CRLF→LF conversion of the stage-`2b` CSVs happened (the stage-`2b` manifest has already been re-issued over the LF bytes so rule (h) now passes)",
        ),
    ]

    pos_specs: List[Tuple[str, str]] = [
        ("PC01", "U002"),
        ("PC02", "U014"),
        ("PC03", "U056"),
        ("PC04", "U067"),
    ]

    items = []
    for ctrl_id, defect_class, expected_verdict, src_uid, find_s, repl_s in neg_specs:
        u = build_mutated_unit(report_lines, base_by_id, scratch_dir, ctrl_id, src_uid, find_s, repl_s)
        items.append(
            {
                "control_id": ctrl_id,
                "control_type": "NEGATIVE",
                "defect_class": defect_class,
                "expected_verdict": expected_verdict,
                "source_unit_id": src_uid,
                "subsection": str(u["subsection"]),
                "unit_type": str(u["unit_type"]),
                "text": str(u["text"]),
            }
        )

    for ctrl_id, src_uid in pos_specs:
        # Also write an unmodified scratch copy and extract through extract_units.py
        scratch_file = scratch_dir / f"TECHNICAL_REPORT_{ctrl_id}.md"
        scratch_file.write_text("\n".join(report_lines) + "\n", encoding="utf-8")
        u = base_by_id[src_uid]
        items.append(
            {
                "control_id": ctrl_id,
                "control_type": "POSITIVE",
                "defect_class": "unmodified_faithful",
                "expected_verdict": "FAITHFUL",
                "source_unit_id": src_uid,
                "subsection": str(u["subsection"]),
                "unit_type": str(u["unit_type"]),
                "text": str(u["text"]),
            }
        )

    rng = random.Random(args.seed)
    rng.shuffle(items)

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    deck_path = out_dir / "controls_deck.tsv"
    key_path = out_dir / "controls_key.csv"
    key_sha_path = out_dir / "controls_key.sha256.txt"

    with deck_path.open("w", encoding="utf-8", newline="") as fd, key_path.open(
        "w", encoding="utf-8", newline=""
    ) as fk:
        wd = csv.DictWriter(
            fd, fieldnames=["opaque_id", "subsection", "unit_type", "text"], delimiter="\t", lineterminator="\n"
        )
        wk = csv.DictWriter(
            fk,
            fieldnames=[
                "opaque_id",
                "control_id",
                "control_type",
                "defect_class",
                "expected_verdict",
                "source_unit_id",
                "subsection",
                "text_sha256",
            ],
            lineterminator="\n",
        )
        wd.writeheader()
        wk.writeheader()

        for idx, item in enumerate(items, 1):
            oid = f"CTL-{idx:03d}"
            wd.writerow(
                {
                    "opaque_id": oid,
                    "subsection": item["subsection"],
                    "unit_type": item["unit_type"],
                    "text": item["text"],
                }
            )
            wk.writerow(
                {
                    "opaque_id": oid,
                    "control_id": item["control_id"],
                    "control_type": item["control_type"],
                    "defect_class": item["defect_class"],
                    "expected_verdict": item["expected_verdict"],
                    "source_unit_id": item["source_unit_id"],
                    "subsection": item["subsection"],
                    "text_sha256": hashlib.sha256(item["text"].encode("utf-8")).hexdigest(),
                }
            )

    key_digest = sha256_file(key_path)
    key_sha_path.write_text(f"{key_digest}  {key_path.as_posix()}\n", encoding="utf-8")
    # Do NOT print key contents to stdout!
    print(f"BUILT_CONTROLS_DECK={len(items)} (12 negative, 4 positive), seed={args.seed}")
    print(f"KEY_SEAL_SHA256={key_digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
