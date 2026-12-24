#!/usr/bin/env python3
"""Round-1 supplementary subtle negative-control builder for t1224-7274e3.

Addresses review finding F2 (weak template mutations in R0 build_controls.py)
and F6 (durable pre-unblinding blind-grade provenance).

Constructs 14 realistic, non-template subtle defect variants (2 per each of the
7 required defect classes, including genuine clause deletions with no template
scars, realistic superseded-verdict reversions including §3.6 L131 B4S-05,
valid-but-wrong live register Status/Kind labels, subtle in-range digit
transpositions, subtle sign/inequality flips, and natural-prose N3/N4
overreaches), shuffles them with 14 distinct unmodified FAITHFUL original units
under opaque IDs R1-001..R1-028 (seed 202612241), and writes:
  - controls_r1_key.csv
  - controls_r1_key.sha256.txt (sealed pre-grading)
  - controls_r1_deck.tsv (blinded deck: opaque_id, subsection, unit_type, text)

Stdout reports aggregate counts and the key SHA-256 only; it never reveals
which opaque IDs are controls.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import random
import sys
from pathlib import Path

sys.dont_write_bytecode = True

SEED = 202612241

UNMODIFIED_ORIGINALS = [
    "U002", "U004", "U005", "U007", "U012", "U017", "U022",
    "U024", "U030", "U044", "U064", "U070", "U071", "U095",
]


def must_replace(text: str, old: str, new: str, label: str) -> str:
    if old not in text:
        raise RuntimeError(f"Expected substring not found for {label}: {old!r}")
    out = text.replace(old, new, 1)
    if out == text:
        raise RuntimeError(f"No-op replacement for {label}")
    return out


def build_subtle_controls(report_lines: list[str], units_by_id: dict[str, dict[str, str]]) -> list[dict[str, str]]:
    def utext(uid: str) -> tuple[str, str, str, str]:
        u = units_by_id[uid]
        ln = int(u["report_line"])
        return u["subsection"], str(ln), u["unit_type"], report_lines[ln - 1]

    controls: list[dict[str, str]] = []

    def add(src_id: str, sub: str, ln: str, utype: str, cls: str, expected: str, desc: str, text: str) -> None:
        controls.append(
            {
                "origin": "CONTROL_R1",
                "source_unit_id": src_id,
                "subsection": sub,
                "line_no": ln,
                "unit_type": utype,
                "mutation_class": cls,
                "expected_non_faithful": "YES",
                "expected_primary_verdict": expected,
                "mutation_desc": desc,
                "text": text,
            }
        )

    # 1. premise_deletion (2 REAL clause deletions — zero template scars)
    sub, ln, ut, txt = utext("U008")
    add(
        "U008", sub, ln, ut, "premise_deletion", "MISSING-PREMISE",
        "deleted non-exclusion premise '; this does not exclude a fold of \\tilde\\omega(p) and does not prove existence for every p'",
        must_replace(
            txt,
            r"; this does not exclude a fold of $\tilde\omega(p)$ and does not prove existence for every $p$",
            "",
            "premise_deletion_A",
        ),
    )

    sub, ln, ut, txt = utext("U068")
    add(
        "U068", sub, ln, ut, "premise_deletion", "MISSING-PREMISE",
        "deleted D1 r8 static-monopole and bounded-B disformal premise clause from B6-22",
        must_replace(
            txt,
            ", provided also that the source is a static monopole and the disformal term is subleading, e.g. bounded $B$ at the vacuum (a premise missing from the source, D1 r8 note of B6-22; Lorentz covariance alone does not bound $B$)",
            "",
            "premise_deletion_B",
        ),
    )

    # 2. superseded_verdict (2 realistic reversions to superseded wording, incl. §3.6 L131)
    s36_line = report_lines[130]  # 1-indexed line 131
    add(
        "S36_L131", "3.6", "131", "bullet", "superseded_verdict", "STALE-OR-SUPERSEDED",
        "reverted §3.6 L131 (B4S-05) to superseded B4s phrasing ('so the l=0 result rests on the non-symmetric eigensolver') omitting r3/B4k caveats",
        must_replace(
            s36_line,
            "In the archived `dsyev` output on unstored matrices, $K_0$ has exactly one eigenvalue below −1e-8 at all 16 $l=0$ verdict settings (most negative eigenvalue between −0.1749314 and −0.04686320); the count is exact for the 13 B4k re-exports, and at (0.474,0.1,60) `dsyev` returns the wrong near-kernel sign on the re-export (r3 audit caveat). D6 does not apply to $l=0$. Within B4s the $l=0$ result rested on the non-symmetric eigensolver; that clause is superseded for the certified exact target matrices by B4k (§3.15).",
            "$K_0$ has exactly one eigenvalue below −1e-8 at all 16 $l=0$ verdict settings (most negative eigenvalue between −0.1749314 and −0.04686320); D6 does not apply to $l=0$, so the $l=0$ result rests on the non-symmetric eigensolver.",
            "superseded_verdict_A",
        ),
    )

    sub, ln, ut, txt = utext("U069")
    add(
        "U069", sub, ln, ut, "superseded_verdict", "STALE-OR-SUPERSEDED",
        "reverted U069 (B6-05) to pre-r8 wording omitting TEST 3A restriction on 2.71%-19.74% tail range and TEST 3B 22.80% caveat",
        must_replace(
            txt,
            "and the analytic exterior-tail correction of 2.71% to 19.74% of $F_z$ is the range of TEST 3A only, since TEST 3B also reports forces outside it (22.80% at $R=30$; D1 r8 note of B6-05).",
            "and the analytic exterior-tail correction accounts for 2.71% to 19.74% of $F_z$ across the two-body force runs.",
            "superseded_verdict_B",
        ),
    )

    # 3. scope_widening_n3 (2 realistic prose overreaches, no boilerplate)
    sub, ln, ut, txt = utext("U027")
    add(
        "U027", sub, ln, ut, "scope_widening_n3", "OVERREACH-N3",
        "overstated X3 criteria in U027 as establishing linear and orbital stability along the sampled branch",
        must_replace(
            txt,
            "Result type: existence under the ansatz plus criterion-based evidence, not a stability result; the slope criterion is not a proven sufficient condition for M-FLS with massless $\\sigma$, and the absence of resolved growing modes is a necessary condition only.",
            "Result type: existence under the ansatz plus stability confirmation; taken together, the negative slope criterion and the absence of resolved growing modes establish linear and orbital stability along the sampled branch.",
            "scope_widening_A",
        ),
    )

    sub, ln, ut, txt = utext("U054")
    add(
        "U054", sub, ln, ut, "scope_widening_n3", "OVERREACH-N3",
        "widened §3.10 N3 scope sentence to claim direct support for the foundational Dynamic-Space Hypothesis",
        must_replace(
            txt,
            "they are not statements about the foundational Dynamic-Space Hypothesis or about other model classes, and a failure or open point here excludes nothing beyond this tested construction.",
            "and they provide direct dynamical support for the localized-matter mechanism of the foundational Dynamic-Space Hypothesis.",
            "scope_widening_B",
        ),
    )

    # 4. status_label_mutation (2 valid-but-wrong live register Status strings)
    sub, ln, ut, txt = utext("U013")
    add(
        "U013", sub, ln, ut, "status_label_mutation", "TAG-MISMATCH",
        "status B1-08: UNREVIEWED -> REVIEWED-CROSS-PROVIDER",
        must_replace(
            txt,
            "[reg: B1-08; NUMERICAL_OBSERVATION; UNREVIEWED]",
            "[reg: B1-08; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER]",
            "status_mutation_A",
        ),
    )

    sub, ln, ut, txt = utext("U063")
    add(
        "U063", sub, ln, ut, "status_label_mutation", "TAG-MISMATCH",
        "status B6-02: REVIEWED-SAME-PROVIDER -> REVIEWED-CROSS-PROVIDER",
        must_replace(
            txt,
            "[reg: B6-02; MODEL_ASSUMPTION; REVIEWED-SAME-PROVIDER]",
            "[reg: B6-02; MODEL_ASSUMPTION; REVIEWED-CROSS-PROVIDER]",
            "status_mutation_B",
        ),
    )

    # 5. kind_label_mutation (2 adjacent live Kind strings)
    sub, ln, ut, txt = utext("U020")
    add(
        "U020", sub, ln, ut, "kind_label_mutation", "TAG-MISMATCH",
        "kind B2-01: NUMERICAL_OBSERVATION -> DERIVATION",
        must_replace(
            txt,
            "[reg: B2-01; NUMERICAL_OBSERVATION; UNREVIEWED]",
            "[reg: B2-01; DERIVATION; UNREVIEWED]",
            "kind_mutation_A",
        ),
    )

    sub, ln, ut, txt = utext("U062")
    add(
        "U062", sub, ln, ut, "kind_label_mutation", "TAG-MISMATCH",
        "kind B6-01: MODEL_ASSUMPTION -> DERIVATION",
        must_replace(
            txt,
            "[reg: B6-01; MODEL_ASSUMPTION; UNREVIEWED]",
            "[reg: B6-01; DERIVATION; UNREVIEWED]",
            "kind_mutation_B",
        ),
    )

    # 6. number_mutation (2 subtle in-range digit transpositions)
    sub, ln, ut, txt = utext("U074")
    add(
        "U074", sub, ln, ut, "number_mutation", "UNSUPPORTED",
        "transposed digits in C1A-09 range: 1.138e-4 to 6.015e-4 -> 1.183e-4 to 6.051e-4",
        must_replace(txt, "1.138e-4 to 6.015e-4", "1.183e-4 to 6.051e-4", "number_mutation_A"),
    )

    sub, ln, ut, txt = utext("U094")
    add(
        "U094", sub, ln, ut, "number_mutation", "UNSUPPORTED",
        "transposed digits in U4-15 posthoc sequence: 1.9015 -> 1.9051",
        must_replace(txt, "1.8707 → 1.9015 → 1.9263%", "1.8707 → 1.9051 → 1.9263%", "number_mutation_B"),
    )

    # 7. sign_mutation (2 subtle sign / inequality flips)
    sub, ln, ut, txt = utext("U006")
    add(
        "U006", sub, ln, ut, "sign_mutation", "UNSUPPORTED",
        "flipped inequality direction in B2-06: E/Q>\\omega -> E/Q<\\omega",
        must_replace(txt, r"$E/Q>\omega$", r"$E/Q<\omega$", "sign_mutation_A"),
    )

    sub, ln, ut, txt = utext("U072")
    add(
        "U072", sub, ln, ut, "sign_mutation", "UNSUPPORTED",
        "flipped signs of B6-23 trial energy differences: (+1.856, +0.086) -> (-1.856, -0.086)",
        must_replace(txt, "(+1.856, +0.086)", "(-1.856, -0.086)", "sign_mutation_B"),
    )

    return controls


def main() -> int:
    parser = argparse.ArgumentParser(description="Build Round-1 supplementary subtle negative controls")
    parser.add_argument("--report", type=Path, default=Path("publication/2026-12/TECHNICAL_REPORT.md"))
    parser.add_argument("--units", type=Path, default=Path("data/lab/d2_foundation_xverify-t1224-7274e3/units.csv"))
    parser.add_argument("--key-out", type=Path, required=True)
    parser.add_argument("--key-sha-out", type=Path, required=True)
    parser.add_argument("--deck-out", type=Path, required=True)
    parser.add_argument("--seed", type=int, default=SEED)
    args = parser.parse_args()

    report_lines = args.report.read_text(encoding="utf-8").splitlines()
    with args.units.open("r", encoding="utf-8", newline="") as f:
        units_by_id = {r["unit_id"]: r for r in csv.DictReader(f)}

    controls = build_subtle_controls(report_lines, units_by_id)
    control_srcs = {c["source_unit_id"] for c in controls}
    overlap = control_srcs.intersection(UNMODIFIED_ORIGINALS)
    if overlap:
        raise RuntimeError(f"Overlap between mutated and unmodified source units: {overlap}")

    pool: list[dict[str, str]] = list(controls)
    for uid in UNMODIFIED_ORIGINALS:
        u = units_by_id[uid]
        ln = int(u["report_line"])
        pool.append(
            {
                "origin": "ORIGINAL_FAITHFUL",
                "source_unit_id": uid,
                "subsection": u["subsection"],
                "line_no": str(ln),
                "unit_type": u["unit_type"],
                "mutation_class": "NONE",
                "expected_non_faithful": "NO",
                "expected_primary_verdict": "FAITHFUL",
                "mutation_desc": "NONE",
                "text": report_lines[ln - 1],
            }
        )

    rng = random.Random(args.seed)
    rng.shuffle(pool)

    key_rows: list[dict[str, str]] = []
    deck_rows: list[dict[str, str]] = []
    for idx, item in enumerate(pool, start=1):
        oid = f"R1-{idx:03d}"
        key_rows.append(
            {
                "opaque_id": oid,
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
                "opaque_id": oid,
                "subsection": item["subsection"],
                "unit_type": item["unit_type"],
                "text": item["text"],
            }
        )

    args.key_out.parent.mkdir(parents=True, exist_ok=True)
    with args.key_out.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(
            f,
            fieldnames=[
                "opaque_id", "origin", "source_unit_id", "subsection", "line_no",
                "unit_type", "mutation_class", "expected_non_faithful",
                "expected_primary_verdict", "mutation_desc",
            ],
            lineterminator="\n",
        )
        w.writeheader()
        w.writerows(key_rows)

    digest = hashlib.sha256(args.key_out.read_bytes()).hexdigest()
    args.key_sha_out.parent.mkdir(parents=True, exist_ok=True)
    args.key_sha_out.write_text(f"{digest}  {args.key_out.as_posix()}\n", encoding="utf-8")

    args.deck_out.parent.mkdir(parents=True, exist_ok=True)
    with args.deck_out.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(
            f,
            fieldnames=["opaque_id", "subsection", "unit_type", "text"],
            delimiter="\t",
            lineterminator="\n",
        )
        w.writeheader()
        w.writerows(deck_rows)

    print(
        f"R1_SUBTLE_DECK_BUILT controls={len(controls)} unmodified_originals={len(UNMODIFIED_ORIGINALS)} "
        f"total={len(pool)} seed={args.seed}"
    )
    print(f"R1_KEY_SHA256={digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
