#!/usr/bin/env python3
"""Compute pre-registered filter outcomes and exact finite-population
(hypergeometric) one-sided 95% upper bound for Task t1230-2578fc.

Implements PREREG.md §§7–8 using exact integer binomial coefficients (math.comb).
"""

from __future__ import annotations

import argparse
import csv
import math
import sys
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Tuple

ALPHA = Fraction(1, 20)  # exact 0.05
TR_POP_N = 36
ART_POP_N = 5


def hypergeom_cdf_exact(k: int, N: int, K: int, n: int) -> Fraction:
    """Exact P(X <= k | Hypergeom(N, K, n)) as a Fraction."""
    denom = math.comb(N, n)
    lo = max(0, n - (N - K))
    hi = min(k, K)
    num = sum(math.comb(K, x) * math.comb(N - K, n - x) for x in range(lo, hi + 1))
    return Fraction(num, denom)


def exact_upper_bound(k: int, N: int, n: int, alpha: Fraction = ALPHA) -> Tuple[int, Fraction, Fraction]:
    """Return (K_upper, p_at_K_upper, p_at_K_upper_plus_1).

    K_upper is the largest integer K in [k, N] with P(X <= k | N, K, n) > alpha.
    Every K > K_upper has P(X <= k | N, K, n) <= alpha, giving uniform coverage >= 1 - alpha.
    """
    k_upper = k
    p_at = hypergeom_cdf_exact(k, N, k, n)
    for K in range(k, N + 1):
        p = hypergeom_cdf_exact(k, N, K, n)
        if p > alpha:
            k_upper = K
            p_at = p
        else:
            return k_upper, p_at, p
    return k_upper, p_at, Fraction(0, 1)


def filter_outcome(doc: str, counts: Dict[str, int]) -> str:
    n_err = counts.get("ERROR-FOUND", 0)
    n_mp = counts.get("MISSING-PREMISE", 0)
    n_def = n_err + n_mp
    n_nd = counts.get("NOT-DETERMINED", 0)
    nd_thresh = 3 if doc == "TR" else 1
    if n_nd > nd_thresh:
        return "INCONCLUSIVE"
    if n_err >= 1 or n_def >= 2:
        return "FILTER-UNDERMINED"
    if n_mp == 1 and n_err == 0:
        return "FILTER-QUESTIONED"
    return "FILTER-SUPPORTED"


def run_self_test() -> None:
    # Verify known exact analytic case: k=0, N=36, n=20 -> K=3 gives 3360/42840 = 0.07843 > 0.05;
    # K=4 gives 43680/1413720 = 0.03090 <= 0.05, so K_upper == 3.
    ku0, p3, p4 = exact_upper_bound(0, 36, 20)
    assert ku0 == 3, f"Expected K_upper=3 for k=0, got {ku0}"
    assert p3 == Fraction(3360, 42840) and p4 == Fraction(43680, 1413720)

    # Verify uniform coverage >= 0.95 for all K in 0..36 when N=36, n=20.
    upper_table = {x: exact_upper_bound(x, 36, 20)[0] for x in range(21)}
    denom = math.comb(36, 20)
    for K in range(37):
        cov = Fraction(0, 1)
        for x in range(max(0, 20 - (36 - K)), min(20, K) + 1):
            if K <= upper_table[x]:
                cov += Fraction(math.comb(K, x) * math.comb(36 - K, 20 - x), denom)
        assert cov >= Fraction(19, 20), f"Coverage violated at K={K}: {float(cov)}"

    # Verify outcome partition edge cases
    assert filter_outcome("TR", {"CONSISTENT": 20}) == "FILTER-SUPPORTED"
    assert filter_outcome("TR", {"CONSISTENT": 19, "MISSING-PREMISE": 1}) == "FILTER-QUESTIONED"
    assert filter_outcome("TR", {"CONSISTENT": 19, "ERROR-FOUND": 1}) == "FILTER-UNDERMINED"
    assert filter_outcome("TR", {"CONSISTENT": 18, "MISSING-PREMISE": 2}) == "FILTER-UNDERMINED"
    assert filter_outcome("TR", {"CONSISTENT": 16, "NOT-DETERMINED": 4}) == "INCONCLUSIVE"
    assert filter_outcome("ART", {"CONSISTENT": 3, "NOT-DETERMINED": 2}) == "INCONCLUSIVE"
    assert filter_outcome("ART", {"CONSISTENT": 4, "MISSING-PREMISE": 1}) == "FILTER-QUESTIONED"
    assert filter_outcome("ART", {"CONSISTENT": 4, "ERROR-FOUND": 1}) == "FILTER-UNDERMINED"


def main() -> int:
    parser = argparse.ArgumentParser(description="Compute filter outcomes and hypergeometric 95% upper bound.")
    parser.add_argument(
        "--verdicts",
        default="data/lab/ready_rows_spotaudit-t1230-2578fc/verdicts.csv",
    )
    parser.add_argument(
        "--out-bound",
        default="data/lab/ready_rows_spotaudit-t1230-2578fc/bound.txt",
    )
    parser.add_argument(
        "--out-outcome",
        default="data/lab/ready_rows_spotaudit-t1230-2578fc/outcome.txt",
    )
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="Verify exact coverage >= 0.95 for all K=0..36 and outcome partition",
    )
    args = parser.parse_args()

    if args.self_test:
        run_self_test()
        print("BOUND SELF-TEST PASSED: exact coverage >= 0.95 verified for all K=0..36; outcome partition OK.")

    with Path(args.verdicts).open("r", encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))

    by_doc: Dict[str, List[Dict[str, str]]] = {"TR": [], "ART": []}
    for r in rows:
        by_doc[r["doc"].strip()].append(r)

    counts_by_doc: Dict[str, Dict[str, int]] = {}
    outcomes: Dict[str, str] = {}
    for doc in ("TR", "ART"):
        c: Dict[str, int] = {
            "CONSISTENT": 0,
            "NEEDS-REWORDING": 0,
            "MISSING-PREMISE": 0,
            "ERROR-FOUND": 0,
            "NOT-DETERMINED": 0,
        }
        for r in by_doc[doc]:
            v = r["verdict"].strip()
            c[v] = c.get(v, 0) + 1
        counts_by_doc[doc] = c
        outcomes[doc] = filter_outcome(doc, c)

    # TR hypergeometric bound
    tr_c = counts_by_doc["TR"]
    tr_n = len(by_doc["TR"])
    tr_nd = tr_c["NOT-DETERMINED"]
    tr_eval = tr_n - tr_nd
    tr_def = tr_c["ERROR-FOUND"] + tr_c["MISSING-PREMISE"]
    k_upper, p_at_ku, p_at_next = exact_upper_bound(tr_def, TR_POP_N, tr_eval)

    # ART census summary
    art_c = counts_by_doc["ART"]
    art_n = len(by_doc["ART"])
    art_def = art_c["ERROR-FOUND"] + art_c["MISSING-PREMISE"]

    # Sensitivity for TR when k == 1 (single borderline unit TR-03 reclassified to NEEDS-REWORDING)
    k_upper_k0, p0_ku, p0_next = exact_upper_bound(0, TR_POP_N, tr_eval)
    tr_sens_counts = dict(tr_c)
    if tr_def == 1 and tr_c["ERROR-FOUND"] == 1:
        tr_sens_counts["ERROR-FOUND"] -= 1
        tr_sens_counts["NEEDS-REWORDING"] += 1
        tr_sens_outcome = filter_outcome("TR", tr_sens_counts)
    else:
        tr_sens_outcome = None

    outcome_lines = [
        "Pre-registered filter outcomes (PREREG.md §7; bookkeeping reliability only, N3)",
        "===============================================================================",
        "",
        f"TR (n={tr_n} sampled without replacement from N={TR_POP_N} TR READY rows:",
        "    32 READY-WITH-DISCLOSED-LIMITATION + 4 READY-AS-LABELLED; 0 READY-AS-LABELLED drawn):",
        f"  CONSISTENT:      {tr_c['CONSISTENT']}",
        f"  NEEDS-REWORDING: {tr_c['NEEDS-REWORDING']}",
        f"  MISSING-PREMISE: {tr_c['MISSING-PREMISE']}",
        f"  ERROR-FOUND:     {tr_c['ERROR-FOUND']}",
        f"  NOT-DETERMINED:  {tr_c['NOT-DETERMINED']}",
        f"  DEFECTIVE total: {tr_def} (ERROR-FOUND + MISSING-PREMISE)",
        f"  OUTCOME (TR):    {outcomes['TR']}",
    ]
    if tr_sens_outcome is not None:
        outcome_lines.extend(
            [
                "",
                "  Sensitivity (TR-03 borderline; see PREREG_ADDENDUM_R1.md):",
                "    The TR outcome rests on a single borderline unit (TR-03). Under the",
                f"    alternative NEEDS-REWORDING reading (k=0 defective), TR becomes",
                f"    {tr_sens_outcome} with exact 95% upper bound K_upper = {k_upper_k0}/{TR_POP_N} ({100.0 * k_upper_k0 / TR_POP_N:.2f}%).",
            ]
        )

    outcome_lines.extend(
        [
            "",
            f"ART (n={art_n} census of all N={ART_POP_N} ART READY-AS-LABELLED rows; 1 eligible sentence per row):",
            f"  CONSISTENT:      {art_c['CONSISTENT']}",
            f"  NEEDS-REWORDING: {art_c['NEEDS-REWORDING']}",
            f"  MISSING-PREMISE: {art_c['MISSING-PREMISE']}",
            f"  ERROR-FOUND:     {art_c['ERROR-FOUND']}",
            f"  NOT-DETERMINED:  {art_c['NOT-DETERMINED']}",
            f"  DEFECTIVE total: {art_def} (ERROR-FOUND + MISSING-PREMISE)",
            f"  OUTCOME (ART):   {outcomes['ART']}",
            f"  Note (ART):      Even excluding MISSING-PREMISE (ART-02), {art_c['ERROR-FOUND']}/{art_n} ERROR-FOUND",
            "                   (ART-04, ART-05) still triggers FILTER-UNDERMINED.",
            "",
            "N3 Scope: These outcomes evaluate bookkeeping reliability of the 2026-12-30",
            "readiness matrix READY classes only. They say nothing about physics, M-FLS,",
            "any model class, or the foundational Dynamic-Space Hypothesis.",
        ]
    )

    bound_lines = [
        "Exact finite-population (hypergeometric) one-sided 95% upper bound (PREREG.md §8)",
        "==================================================================================",
        "",
        "Estimand (TR): K (and proportion p = K / 36) = the number (proportion) of TR READY",
        "rows among the N = 36 eligible TR READY rows (32 READY-WITH-DISCLOSED-LIMITATION +",
        "4 READY-AS-LABELLED) whose randomly chosen eligible sentence (under the pre-registered",
        "uniform-within-row sentence draw) is DEFECTIVE (ERROR-FOUND or MISSING-PREMISE).",
        "",
        f"Population size N_pop:  {TR_POP_N} (32 READY-WITH-DISCLOSED-LIMITATION + 4 READY-AS-LABELLED; all >= 1 eligible)",
        f"Evaluated sample n:     {tr_eval} (NOT-DETERMINED = {tr_nd}; 0 of 4 TR READY-AS-LABELLED drawn, p = 52/1683 = 3.09%)",
        f"Observed defective k:   {tr_def} ({tr_c['ERROR-FOUND']} ERROR-FOUND, {tr_c['MISSING-PREMISE']} MISSING-PREMISE)",
        f"Observed sample rate:   {tr_def}/{tr_eval} = {tr_def / tr_eval:.6f} ({100.0 * tr_def / tr_eval:.2f}%)",
        "Confidence level:       95% one-sided (exact alpha = 0.05 = 1/20)",
        "",
        f"Exact 95% upper bound K_upper: {k_upper} / {TR_POP_N} ({k_upper / TR_POP_N:.6f} = {100.0 * k_upper / TR_POP_N:.2f}%)",
        f"  P(X <= {tr_def} | N={TR_POP_N}, K={k_upper}, n={tr_eval}) = {float(p_at_ku):.8f} (> 0.05; exact {p_at_ku})",
        f"  P(X <= {tr_def} | N={TR_POP_N}, K={k_upper + 1}, n={tr_eval}) = {float(p_at_next):.8f} (<= 0.05; exact {p_at_next})",
        "",
        "Exact lower-tail table P(X <= k | N=36, K, n=20):",
    ]
    for K in range(tr_def, min(TR_POP_N, k_upper + 4) + 1):
        p = hypergeom_cdf_exact(tr_def, TR_POP_N, K, tr_eval)
        mark = " <-- K_upper (95% UCB)" if K == k_upper else (" <-- first rejected (<= 0.05)" if K == k_upper + 1 else "")
        bound_lines.append(f"  K={K:2d} ({100.0 * K / TR_POP_N:5.2f}%): P(X <= {tr_def}) = {float(p):.8f}{mark}")

    if tr_sens_outcome is not None:
        bound_lines.extend(
            [
                "",
                "Sensitivity (TR-03 reclassified to NEEDS-REWORDING -> k = 0; PREREG_ADDENDUM_R1.md):",
                f"  Exact 95% upper bound K_upper(k=0): {k_upper_k0} / {TR_POP_N} ({k_upper_k0 / TR_POP_N:.6f} = {100.0 * k_upper_k0 / TR_POP_N:.2f}%)",
                f"  P(X = 0 | N={TR_POP_N}, K={k_upper_k0}, n={tr_eval}) = {float(p0_ku):.8f} (> 0.05; exact {p0_ku})",
                f"  P(X = 0 | N={TR_POP_N}, K={k_upper_k0 + 1}, n={tr_eval}) = {float(p0_next):.8f} (<= 0.05; exact {p0_next})",
                f"  Filter outcome under k=0: {tr_sens_outcome}",
            ]
        )

    bound_lines.extend(
        [
            "",
            f"ART (census of all N={ART_POP_N} ART READY-AS-LABELLED rows; 1 eligible sentence sampled per row):",
            f"  Observed defective rows: {art_def} / {ART_POP_N} ({100.0 * art_def / ART_POP_N:.2f}%: {art_c['ERROR-FOUND']} ERROR-FOUND, {art_c['MISSING-PREMISE']} MISSING-PREMISE)",
            f"  Excluding MISSING-PREMISE (ART-02): {art_c['ERROR-FOUND']} / {ART_POP_N} ({100.0 * art_c['ERROR-FOUND'] / ART_POP_N:.2f}% ERROR-FOUND; still FILTER-UNDERMINED)",
            "  Note: all 5 ART READY rows were audited (no between-row sampling uncertainty;",
            "  within-row sentence sampling remains for multi-sentence rows).",
        ]
    )

    Path(args.out_outcome).write_text("\n".join(outcome_lines) + "\n", encoding="utf-8")
    Path(args.out_bound).write_text("\n".join(bound_lines) + "\n", encoding="utf-8")
    print(f"Wrote {args.out_outcome} (TR={outcomes['TR']}, ART={outcomes['ART']})")
    print(f"Wrote {args.out_bound} (TR K_upper={k_upper}/{TR_POP_N} = {100.0 * k_upper / TR_POP_N:.2f}%)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
