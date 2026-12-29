#!/usr/bin/env python3
"""Deterministic builder for data/lab/persistence_xverify-t1229-1943fd/verdicts.csv.

Reads verbatim target quotes directly from the read-only publication files,
computes UTF-8 SHA-256 digests, and writes verdicts.csv with pure LF ('\\n')
line endings so hashes remain identical across git patches and platforms.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
from pathlib import Path
from typing import Dict, List

COLUMNS = [
    "target_id",
    "group",
    "target_file",
    "current_locator",
    "quoted_text",
    "quoted_text_sha256",
    "prior_finding_ref",
    "persistence_verdict",
    "faithfulness_verdict",
    "primary_evidence_locator",
    "undeterminable_reason",
    "implied_readiness_impact",
    "proposed_wording",
    "blocker",
    "rationale",
]


def sha256_str(s: str) -> str:
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def extract_quote(
    repo_root: Path,
    rel_path: str,
    line_num: int,
    start_marker: str | None = None,
    end_marker: str | None = None,
) -> str:
    lines = (repo_root / rel_path).read_text(encoding="utf-8").splitlines()
    line = lines[line_num - 1]
    if start_marker is None and end_marker is None:
        return line
    assert start_marker is not None and end_marker is not None
    i0 = line.index(start_marker)
    i1 = line.index(end_marker, i0) + len(end_marker)
    return line[i0:i1]


def build_rows(repo_root: Path) -> List[Dict[str, str]]:
    specs = [
        # --- Group A (12 foundation-audit units in TECHNICAL_REPORT.md) ---
        {
            "target_id": "N4-U023",
            "group": "A",
            "target_file": "publication/2026-12/TECHNICAL_REPORT.md",
            "line": 79,
            "prior_finding_ref": "data/lab/d2_foundation_xverify-t1224-7274e3/units.csv:24",
            "persistence_verdict": "DEFECT-ADDRESSED",
            "faithfulness_verdict": "FAITHFUL",
            "primary_evidence_locator": (
                "research/track-b/B4k-krein-index/B4S_CONSISTENCY_AUDIT.md:143,166; "
                "research/track-b/B4k-krein-index/REPORT_STEP3B.md:16-17; "
                "data/lab/b4k/step3b/dual_tolerance.csv:1-4; "
                "research/track-b/B4k-krein-index/REPORT_STEP5.md:92-106; "
                "publication/2026-12/CLAIMS_REGISTER.md:602,651,687"
            ),
            "undeterminable_reason": "",
            "implied_readiness_impact": (
                "Removes N4-U023 unresolved defect from TR:71:3.3; "
                "row stays BLOCKED-BY-LIVE-ERROR due to unrelated L2V-CR:446"
            ),
            "proposed_wording": "",
            "blocker": "",
            "rationale": (
                "Current TR:79 qualifies archived dsyev output on unstored matrices "
                "(exact for 13 re-exports, wrong near-kernel sign at (0.474,0.1,60)), "
                "marks the B4s non-symmetric-eigensolver clause superseded by B4k "
                "(15/16 INDEX-ZERO-PROVEN, 1 UNCERTIFIED, 4/15 step-1 vs 15/15 prospective, "
                "OD-005 open), and states non-transfer to continuum (B4K-39). "
                "All four register tags match CLAIMS_REGISTER.md."
            ),
        },
        {
            "target_id": "N4-U042",
            "group": "A",
            "target_file": "publication/2026-12/TECHNICAL_REPORT.md",
            "line": 166,
            "prior_finding_ref": "data/lab/d2_foundation_xverify-t1224-7274e3/units.csv:43",
            "persistence_verdict": "DEFECT-ADDRESSED",
            "faithfulness_verdict": "FAITHFUL",
            "primary_evidence_locator": (
                "research/track-b/B4k-krein-index/B4S_CONSISTENCY_AUDIT.md:167; "
                "research/track-b/B4k-krein-index/REPORT_STEP3B.md:16-17; "
                "research/track-b/B4k-krein-index/REPORT_STEP4.md:185-193; "
                "research/track-b/B4k-krein-index/REPORT_STEP5.md:92-106; "
                "publication/2026-12/CLAIMS_REGISTER.md:620,640,651,674,676,687"
            ),
            "undeterminable_reason": "",
            "implied_readiness_impact": (
                "Removes N4-U042 unresolved defect from TR:164:3.8; "
                "row stays BLOCKED-BY-LIVE-ERROR due to unrelated PC-08/DIV-4 and OD-010/OD-017"
            ),
            "proposed_wording": "",
            "blocker": "",
            "rationale": (
                "Current TR:166 incorporates the D1 r3/r4 qualifications on B4S-23 "
                "(Theorem T, 15/16 INDEX-ZERO-PROVEN + 1 UNCERTIFIED with 4/15 vs 15/15 dual "
                "readings and OD-005 open, no continuum transfer B4K-39, conditional count in X "
                "under (A1)-(A3)/(A4) B4K-25, L^2 compactness failure B4K-23). Its (A4) clause "
                "states 'no l=0 eigenvalue off iR' only, avoiding the PC-08 defect. All six "
                "register tags match CLAIMS_REGISTER.md."
            ),
        },
        {
            "target_id": "N4-U043",
            "group": "A",
            "target_file": "publication/2026-12/TECHNICAL_REPORT.md",
            "line": 167,
            "prior_finding_ref": "data/lab/d2_foundation_xverify-t1224-7274e3/units.csv:44",
            "persistence_verdict": "DEFECT-ADDRESSED",
            "faithfulness_verdict": "FAITHFUL",
            "primary_evidence_locator": (
                "research/track-b/B4k-krein-index/REPORT_STEP4.md:169-177,270-274; "
                "publication/2026-12/CLAIMS_REGISTER.md:621,676,679,1021"
            ),
            "undeterminable_reason": "",
            "implied_readiness_impact": (
                "Removes N4-U043 unresolved defect from TR:164:3.8; "
                "row stays BLOCKED-BY-LIVE-ERROR due to unrelated PC-08/DIV-4 and OD-010/OD-017"
            ),
            "proposed_wording": "",
            "blocker": "",
            "rationale": (
                "Current TR:167 includes the D1 r4 qualification on B4S-24: conditionally in "
                "energy space X under assumed (A2)-(A3), the generalized kernel is "
                "span{(Phi,0),(X_1,Phi)} (B4K-25), while in other spaces it can differ "
                "(OQ-6, B4K-28) and the question stays open unconditionally. Verified against "
                "REPORT_STEP4.md:169-177."
            ),
        },
        {
            "target_id": "N4-U055",
            "group": "A",
            "target_file": "publication/2026-12/TECHNICAL_REPORT.md",
            "line": 195,
            "prior_finding_ref": "data/lab/d2_foundation_xverify-t1224-7274e3/units.csv:56",
            "persistence_verdict": "DEFECT-ADDRESSED",
            "faithfulness_verdict": "FAITHFUL",
            "primary_evidence_locator": (
                "publication/2026-12/CLAIMS_REGISTER.md:420,639; "
                "research/track-b/B4s-linear-spectral/REPORT.md:77-79; "
                "research/track-b/B1-e7-reproduction/REPORT.md:63-64"
            ),
            "undeterminable_reason": "",
            "implied_readiness_impact": (
                "Clears sole unresolved defect on TR:191:3.11 -> implies "
                "READY-WITH-DISCLOSED-LIMITATION (from NOT-DETERMINED)"
            ),
            "proposed_wording": "",
            "blocker": "",
            "rationale": (
                "Current TR:195 marks U-1 as registered since D1 r6 as "
                "[reg: B4S-42; MODEL_ASSUMPTION; UNREVIEWED] (CLAIMS_REGISTER.md:639; PN-R6-MA) "
                "and fixes the drifted N3 locator from :106 to CLAIMS_REGISTER.md:420. "
                "All four cited file:line locators are verified exact."
            ),
        },
        {
            "target_id": "N4-U081",
            "group": "A",
            "target_file": "publication/2026-12/TECHNICAL_REPORT.md",
            "line": 375,
            "prior_finding_ref": "data/lab/d2_foundation_xverify-t1224-7274e3/units.csv:82",
            "persistence_verdict": "DEFECT-ADDRESSED",
            "faithfulness_verdict": "FAITHFUL",
            "primary_evidence_locator": (
                "research/track-b/B6c-two-body-force-convergence/REPORT.md:49; "
                "research/track-b/B6d-two-body-solver-control/REPORT.md:67; "
                "research/track-b/B6d-two-body-solver-control/REPORT_STAGE2.md:305; "
                "research/track-b/B6d-two-body-solver-control/REPORT_STAGE2B.md:265; "
                "research/track-b/B6d-two-body-solver-control/REPORT_STAGE2D.md:9"
            ),
            "undeterminable_reason": "",
            "implied_readiness_impact": (
                "Removes N4-U081 unresolved defect from TR:367:4.2; "
                "row stays BLOCKED-BY-OWNER-DECISION (OD-006/OD-007/OD-010)"
            ),
            "proposed_wording": "",
            "blocker": "",
            "rationale": (
                "Current TR:375 lists h in {0.32,0.25,0.16} for B6c and B6d stages 2a/2b "
                "(h=0.25 only in stage 1) and explicitly adds h in {0.25,0.20,0.16} for the "
                "B6d stage-2c/2d (L,h) ladder, matching all primary stage registers."
            ),
        },
        {
            "target_id": "N4-U082",
            "group": "A",
            "target_file": "publication/2026-12/TECHNICAL_REPORT.md",
            "line": 376,
            "prior_finding_ref": "data/lab/d2_foundation_xverify-t1224-7274e3/units.csv:83",
            "persistence_verdict": "DEFECT-ADDRESSED",
            "faithfulness_verdict": "FAITHFUL",
            "primary_evidence_locator": (
                "research/track-b/B6c-two-body-force-convergence/REPORT.md:50; "
                "research/track-b/B6d-two-body-solver-control/REPORT.md:68; "
                "research/track-b/B6d-two-body-solver-control/REPORT_STAGE2B.md:266; "
                "research/track-b/B6d-two-body-solver-control/REPORT_STAGE2D.md:9; "
                "research/track-b/B6-derived-vs-assumed/AUDIT.md:171; "
                "publication/2026-12/CLAIMS_REGISTER.md:542"
            ),
            "undeterminable_reason": "",
            "implied_readiness_impact": (
                "Removes N4-U082 unresolved defect from TR:367:4.2; "
                "row stays BLOCKED-BY-OWNER-DECISION (OD-006/OD-007/OD-010)"
            ),
            "proposed_wording": "",
            "blocker": "",
            "rationale": (
                "Current TR:376 restores B6c L_rho=40, specifies stage 1 (64,80), stages 2a/2b "
                "L_rho in {52,64,80}, L_z in {60,80}, and stage-2c/2d ladder s(64,80) with "
                "s in {1,1.25,1.5} up to (96,120), notes the imposed two-monopole tail premise, "
                "and replaces B6-19 with [reg: B6-05; NUMERICAL_OBSERVATION; REVIEWED-SAME-PROVIDER]."
            ),
        },
        {
            "target_id": "N4-U083",
            "group": "A",
            "target_file": "publication/2026-12/TECHNICAL_REPORT.md",
            "line": 377,
            "prior_finding_ref": "data/lab/d2_foundation_xverify-t1224-7274e3/units.csv:84",
            "persistence_verdict": "DEFECT-ADDRESSED",
            "faithfulness_verdict": "FAITHFUL",
            "primary_evidence_locator": (
                "research/track-b/B6c-two-body-force-convergence/REPORT.md:51; "
                "research/track-b/B6d-two-body-solver-control/REPORT_STAGE2B.md:7,267; "
                "research/track-b/B6d-two-body-solver-control/REPORT_STAGE2C.md:5; "
                "research/track-b/B6d-two-body-solver-control/REPORT_STAGE2D.md:9; "
                "publication/2026-12/CLAIMS_REGISTER.md:702"
            ),
            "undeterminable_reason": "",
            "implied_readiness_impact": (
                "Removes N4-U083 unresolved defect from TR:367:4.2; "
                "row stays BLOCKED-BY-OWNER-DECISION (OD-006/OD-007/OD-010)"
            ),
            "proposed_wording": "",
            "blocker": "",
            "rationale": (
                "Current TR:377 covers origin-centred (B6c, B6d stages 1 and 2a), two-centre "
                "(stage 2b), and both conditions run and compared in stages 2c and 2d, states "
                "neither computational choice is designated correct, and cites "
                "[reg: B6D-19; MODEL_ASSUMPTION; UNREVIEWED]."
            ),
        },
        {
            "target_id": "N4-U084",
            "group": "A",
            "target_file": "publication/2026-12/TECHNICAL_REPORT.md",
            "line": 378,
            "prior_finding_ref": "data/lab/d2_foundation_xverify-t1224-7274e3/units.csv:85",
            "persistence_verdict": "DEFECT-ADDRESSED",
            "faithfulness_verdict": "FAITHFUL",
            "primary_evidence_locator": (
                "research/track-b/B6c-two-body-force-convergence/REPORT.md:52; "
                "research/track-b/B6d-two-body-solver-control/REPORT_STAGE2C.md:18; "
                "data/lab/b6d/alg_bound_synthesis-t1225-35a8c1/recheck.csv:1-6; "
                "data/lab/b6d/alg_bound_s5a-t1226-4862d7/bounds.csv:1-4; "
                "data/lab/b6d/alg_bound_s5b-t1226-994c1b/bounds.csv:1-2; "
                "data/lab/b6d/alg_bound_s5b-t1226-994c1b/repro.csv:1-14; "
                "data/lab/b6d/stage2/verdict.csv:117; "
                "publication/2026-12/CLAIMS_REGISTER.md:565,669,710"
            ),
            "undeterminable_reason": "",
            "implied_readiness_impact": (
                "Resolves unresolved blocker U1 (TR:378) -> no live missing premise; "
                "OD-007 remains an open review-status dependency on B6D-09 only; "
                "TR:367:4.2 stays BLOCKED-BY-OWNER-DECISION"
            ),
            "proposed_wording": "",
            "blocker": "",
            "rationale": (
                "Current TR:378 states B6c max_iter=5000 hit in all 140 solves, B6d 1e-11 "
                "stopping rule, stage-2c 1e-11 vs 1e-13 tolerance proxy (not a bound), and "
                "the verified Q23 seven-cell algebraic-error certificate state (P1, S1-S4, "
                "C1, C2 BOUND-BELOW-MARGIN under per-cell premises; C3 NOT-CERTIFIED on E_tot "
                "mismatch; origin X2 aggregate 2/12 not covered; joint limit R0=24 UNDECIDED). "
                "Tags B6C-05, B6D-09, B6D-27 match CLAIMS_REGISTER.md. OD-007 affects B6D-09 "
                "review status, not text faithfulness."
            ),
        },
        {
            "target_id": "N4-U085",
            "group": "A",
            "target_file": "publication/2026-12/TECHNICAL_REPORT.md",
            "line": 379,
            "prior_finding_ref": "data/lab/d2_foundation_xverify-t1224-7274e3/units.csv:86",
            "persistence_verdict": "DEFECT-ADDRESSED",
            "faithfulness_verdict": "FAITHFUL",
            "primary_evidence_locator": (
                "research/track-b/B6c-two-body-force-convergence/REPORT.md:53; "
                "research/track-b/B6d-two-body-solver-control/REPORT_STAGE2B.md:269; "
                "publication/2026-12/CLAIMS_REGISTER.md:574"
            ),
            "undeterminable_reason": "",
            "implied_readiness_impact": (
                "Resolves unresolved blocker U2 (TR:379) -> cleared with no live defect; "
                "TR:367:4.2 stays BLOCKED-BY-OWNER-DECISION (OD-006/OD-007/OD-010)"
            ),
            "proposed_wording": "",
            "blocker": "",
            "rationale": (
                "Current TR:379 explicitly restores ladder level X1 ('existence of the single "
                "S1 soliton under the radial ansatz (numerical, at sampled points; §3.3), "
                "while no static two-body solution exists'), retains X0/X2/X3-X5 accurately, "
                "avoids overclaiming analytic existence, and cites "
                "[reg: B6C-14; MODEL_ASSUMPTION; REVIEWED-SAME-PROVIDER]."
            ),
        },
        {
            "target_id": "N4-U090",
            "group": "A",
            "target_file": "publication/2026-12/TECHNICAL_REPORT.md",
            "line": 461,
            "prior_finding_ref": "data/lab/d2_foundation_xverify-t1224-7274e3/units.csv:91",
            "persistence_verdict": "DEFECT-ADDRESSED",
            "faithfulness_verdict": "FAITHFUL",
            "primary_evidence_locator": (
                "research/track-b/B6c-two-body-force-convergence/REPORT.md:46-56; "
                "research/track-b/B6d-two-body-solver-control/REPORT.md:67-70; "
                "research/track-b/B6d-two-body-solver-control/REPORT_STAGE2.md:305-308; "
                "research/track-b/B6d-two-body-solver-control/REPORT_STAGE2B.md:259-271; "
                "research/track-b/B6d-two-body-solver-control/REPORT_STAGE2C.md:5; "
                "research/track-b/B6d-two-body-solver-control/REPORT_STAGE2D.md:9"
            ),
            "undeterminable_reason": "",
            "implied_readiness_impact": (
                "Removes N4-U090 unresolved defect from TR:456:4.8 "
                "(with U091 and U092 -> implies READY-WITH-DISCLOSED-LIMITATION)"
            ),
            "proposed_wording": "",
            "blocker": "",
            "rationale": (
                "Current TR:461 cites all six primary register/scope locators covering B6c "
                "and B6d stages 1, 2a, 2b, 2c and 2d. Every one of the six line ranges was "
                "checked directly and matches the stated register/scope content exactly."
            ),
        },
        {
            "target_id": "N4-U091",
            "group": "A",
            "target_file": "publication/2026-12/TECHNICAL_REPORT.md",
            "line": 462,
            "prior_finding_ref": "data/lab/d2_foundation_xverify-t1224-7274e3/units.csv:92",
            "persistence_verdict": "DEFECT-ADDRESSED",
            "faithfulness_verdict": "FAITHFUL",
            "primary_evidence_locator": (
                "publication/2026-12/TECHNICAL_REPORT.md:453,460; "
                "research/track-b/B6c-two-body-force-convergence/REPORT.md:56; "
                "research/track-b/B6d-two-body-solver-control/REPORT_STAGE2B.md:10,272; "
                "research/track-b/B6d-two-body-solver-control/REPORT_STAGE2C.md:5; "
                "research/track-b/B6d-two-body-solver-control/REPORT_STAGE2D.md:9"
            ),
            "undeterminable_reason": "",
            "implied_readiness_impact": (
                "Removes N4-U091 unresolved defect from TR:456:4.8 "
                "(with U090 and U092 -> implies READY-WITH-DISCLOSED-LIMITATION)"
            ),
            "proposed_wording": "",
            "blocker": "",
            "rationale": (
                "Current TR:462 adds B6c/REPORT.md:56, REPORT_STAGE2C.md:5, and "
                "REPORT_STAGE2D.md:9 alongside STAGE2B.md:10,272. All five locators verify "
                "exact. §4.7 [unreg: U4-3] at TR:453 scopes the B6c/B6d constrained two-body "
                "superposition only (while B6-derived-vs-assumed/AUDIT.md:274 is already cited "
                "on U4-1 at TR:460 for §4.1), so omitting AUDIT.md from U4-3 is faithful."
            ),
        },
        {
            "target_id": "N4-U092",
            "group": "A",
            "target_file": "publication/2026-12/TECHNICAL_REPORT.md",
            "line": 463,
            "prior_finding_ref": "data/lab/d2_foundation_xverify-t1224-7274e3/units.csv:93",
            "persistence_verdict": "DEFECT-ADDRESSED",
            "faithfulness_verdict": "FAITHFUL",
            "primary_evidence_locator": (
                "data/lab/b6d/stage2b/summary.txt:17,19; "
                "research/track-b/B6d-two-body-solver-control/REPORT_STAGE2B.md:202-203; "
                "publication/2026-12/CLAIMS_REGISTER.md:705-706"
            ),
            "undeterminable_reason": "",
            "implied_readiness_impact": (
                "Removes N4-U092 unresolved defect from TR:456:4.8 -> clears sole remaining "
                "unresolved defects on TR:456:4.8, implying READY-WITH-DISCLOSED-LIMITATION "
                "(from NOT-DETERMINED)"
            ),
            "proposed_wording": "",
            "blocker": "",
            "rationale": (
                "Current TR:463 narrows U4-11 to the four unregistered G_r52 components "
                "(X1-1, X2-1 at R0=24; X2-1, X3-1 at R0=36), explicitly notes B6D-22 "
                "(X3-1 at R0=24) and B6D-23 (X1-1 at R0=36) are registered, and replaces "
                "summary.txt:17-19 with exact lines :17, :19 (excluding R0=30 on :18)."
            ),
        },
        # --- Group B (1 unverdicted article replacement) ---
        {
            "target_id": "ART-L71-S2",
            "group": "B",
            "target_file": "publication/2026-12/POPULAR_SCIENCE_ARTICLE.md",
            "line": 71,
            "start_marker": "In that cubic lattice of tensor links,",
            "end_marker": "[UNREVIEWED – not eligible for release text].",
            "prior_finding_ref": (
                "research/track-d/D3-r6-c1n04fix-t1228-9fb17b/REPORT.md:102; "
                "data/lab/c1n04_xverify-t1228-9656a5/verdicts.csv:4"
            ),
            "persistence_verdict": "DEFECT-ADDRESSED",
            "faithfulness_verdict": "FAITHFUL",
            "primary_evidence_locator": (
                "sim/c3_emergent_spin2.cpp:188-235; "
                "data/lab/c1n04_xverify-t1228-9656a5/verdicts.csv:2,4; "
                "research/track-d/D3-r6-c1n04fix-t1228-9fb17b/REPORT.md:45-64,102; "
                "publication/2026-12/CLAIMS_REGISTER.md:724,1532"
            ),
            "undeterminable_reason": "",
            "implied_readiness_impact": (
                "Gives standalone FAITHFUL verdict on ART:71 S2 (resolving OQ-2); "
                "ART:59:5 stays BLOCKED-BY-OWNER-DECISION (OD-006/OD-007/OD-010) "
                "with C1N-04-CELL unchanged at REG:724 (qualified by additive note REG:1532)"
            ),
            "proposed_wording": "",
            "blocker": "",
            "rationale": (
                "Independently verified against sim/c3_emergent_spin2.cpp:188-235: "
                "(1) the penalised update rule does not preserve Delta_i E_ij = 0 for every "
                "initial state on the surface (existential counterexample h=diag(f,f,0), E=0 "
                "excites E_zz via -lam_tr*tr), avoiding any false universal claim; "
                "(2) TEST C3-2 initializes inside the exact invariant TT subspace V_TT "
                "(tr=0, v2=v4=v5=0), so the executed simulation stayed identically on the "
                "surface. Scoped to one construction (N3) and carries UNREVIEWED marker."
            ),
        },
        # --- Group C (6 C1A-08 wording propagation targets) ---
        {
            "target_id": "C1A08-REG",
            "group": "C",
            "target_file": "publication/2026-12/CLAIMS_REGISTER.md",
            "line": 511,
            "start_marker": "Bare-mass scaling.",
            "end_marker": "factor $1/(1-\\alpha_b)$ in the correction term.",
            "prior_finding_ref": (
                "research/track-c/C1A-B1-B4K15-xverify-t1229-41a940/REPORT.md:54; "
                "research/track-d/readiness-matrix-t1229-1678d3/REPORT.md:174"
            ),
            "persistence_verdict": "DEFECT-PERSISTS",
            "faithfulness_verdict": "NEEDS-REWORDING",
            "primary_evidence_locator": (
                "REPORT.md#c1a08-step-3; REPORT.md#c1a08-step-4; "
                "sim/lab/persistence_xverify-t1229-1943fd/verify_c1a08_scaling.py; "
                "research/track-c/C1-virial-identity/AUDIT.md:409-431; "
                "sim/e7_radial.cpp:455-464"
            ),
            "undeterminable_reason": "",
            "implied_readiness_impact": (
                "Confirms live NEEDS-REWORDING solely on CLAIMS_REGISTER.md:511 and identifies "
                "its actual blocker (OD-017 + check_register.py row snapshots); under the "
                "governing citation-attached readiness rubric moves TR §§4.14, 4.20, 7.5 from "
                "NOT-DETERMINED to BLOCKED-BY-OWNER-DECISION (OD-017)"
            ),
            "proposed_wording": (
                "Bare-mass scaling. Premise: the deformation "
                "$\\sigma^2\\lvert\\psi\\rvert^2\\to[(1-\\alpha_b)\\sigma^2+\\alpha_b]\\lvert\\psi\\rvert^2$ "
                "($0\\le\\alpha_b<1$, $\\kappa=1-\\alpha_b$, $s=\\sqrt{1-\\alpha_b}$). "
                "The exact map $f(\\mathbf x)=\\hat f(s\\mathbf x)$, $\\sigma(\\mathbf x)=\\hat\\sigma(s\\mathbf x)$ "
                "at $\\omega^2=\\alpha_b+(1-\\alpha_b)\\hat\\omega^2$ scales the raw volume integrals "
                "$I_{f^2}=\\int f^2\\,d^3x$, $J=\\int\\sigma^2 f^2\\,d^3x$ and "
                "$J_1=\\int\\sigma f^2\\,d^3x$ by $s^{-3}=(1-\\alpha_b)^{-3/2}$, while the gradient "
                "integrals $I_{\\nabla f}$, $I_{\\nabla\\sigma}$ and the $\\kappa$-coupled terms "
                "$(1-\\alpha_b)J$ and $4\\pi C=2(1-\\alpha_b)J_1$ scale by $s^{-1}=(1-\\alpha_b)^{-1/2}$. "
                "It gives $M_g/M_i=1/(1+2\\alpha_b\\hat I_{f^2}/((1-\\alpha_b)\\hat E))$. "
                "The historical code comment and printed formula "
                "$1/(1+2\\alpha_b\\hat I_{f^2}/\\hat E)$ miss a factor $1/(1-\\alpha_b)$ "
                "in the correction term."
            ),
            "blocker": (
                "OD-017 (OPEN) + sim/lab/d1_register/check_register.py "
                "(R14/R17/R19/R23/R32 row-snapshot checks pinning C1A-08 in "
                "r4/r5/r6/r7_rows_sha256.json and r10_status_baseline.json)"
            ),
            "rationale": (
                "By our independent derivation (REPORT.md#c1a08-step-3, verified by "
                "verify_c1a08_scaling.py), under y=s*x with s=sqrt(1-alpha_b), the raw "
                "interaction integral J=int sigma^2 f^2 d^3x (and J_1=int sigma f^2 d^3x) "
                "scales as s^{-3}=(1-alpha_b)^{-3/2}, NOT (1-alpha_b)^{-1/2}; only the "
                "coupled term kappa*J=(1-alpha_b)*J (and 4*pi*C=2*kappa*J_1) scales as "
                "s^{-1}=(1-alpha_b)^{-1/2}. Because AUDIT.md:409 defines the uncoupled "
                "integral I_int separately from (1-alpha_b), 'interaction integrals by "
                "(1-alpha_b)^{-1/2}' is ambiguous/inaccurate without specifying the coupling "
                "convention. The resulting M_g/M_i formula and historical-error diagnosis are exact."
            ),
        },
        {
            "target_id": "C1A08-TR-S414",
            "group": "C",
            "target_file": "publication/2026-12/TECHNICAL_REPORT.md",
            "line": 518,
            "prior_finding_ref": "research/track-d/readiness-matrix-t1229-1678d3/REPORT.md:107",
            "persistence_verdict": "TEXT-ABSENT",
            "faithfulness_verdict": "FAITHFUL",
            "primary_evidence_locator": (
                "REPORT.md#c1a08-step-4; "
                "sim/lab/persistence_xverify-t1229-1943fd/verify_c1a08_scaling.py; "
                "sim/e7_radial.cpp:455-464; "
                "docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md:214"
            ),
            "undeterminable_reason": "",
            "implied_readiness_impact": (
                "Governing class for TR:516:4.14: BLOCKED-BY-OWNER-DECISION (OD-017) via "
                "cited REG:511 cell (non-governing prose-only note: TR:518 itself carries "
                "no propagated defect)"
            ),
            "proposed_wording": "",
            "blocker": "",
            "rationale": (
                "Defective 'interaction integrals by (1-alpha_b)^{-1/2}' wording is absent "
                "from TR:518 (never propagated; Group C TEXT-ABSENT per PREREG_ADDENDUM_1.md). "
                "TR:518 states only the premise, the exact corrected M_g/M_i formula, and the "
                "missing 1/(1-alpha_b) factor in the historical code comment and printed "
                "formula — all confirmed exact by our independent derivation and primary sources."
            ),
        },
        {
            "target_id": "C1A08-TR-U4C24",
            "group": "C",
            "target_file": "publication/2026-12/TECHNICAL_REPORT.md",
            "line": 583,
            "prior_finding_ref": "research/track-d/readiness-matrix-t1229-1678d3/REPORT.md:107",
            "persistence_verdict": "TEXT-ABSENT",
            "faithfulness_verdict": "FAITHFUL",
            "primary_evidence_locator": (
                "REPORT.md#c1a08-step-4; "
                "data/lab/c1_virial/alpha_b_control.csv:1-16; "
                "research/track-c/C1-virial-identity/AUDIT.md:425,446-454; "
                "docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md:214"
            ),
            "undeterminable_reason": "",
            "implied_readiness_impact": (
                "Governing class for TR:574:4.20: BLOCKED-BY-OWNER-DECISION (OD-017) via "
                "cited REG:511 cell (non-governing prose-only note: TR:583 itself carries "
                "no propagated defect)"
            ),
            "proposed_wording": "",
            "blocker": "",
            "rationale": (
                "Defective scaling-integral wording is absent from TR:583 (Group C TEXT-ABSENT "
                "per PREREG_ADDENDUM_1.md). Row U4C-24 audits §4.14's corrected bare-mass "
                "formula and alpha_b_control.csv h=0.010 values; every cited file, column, "
                "and line locator (AUDIT.md:425, :446-454; Faza_A_B:214; alpha_b_control.csv) "
                "is verified exact."
            ),
        },
        {
            "target_id": "C1A08-TR-S75",
            "group": "C",
            "target_file": "publication/2026-12/TECHNICAL_REPORT.md",
            "line": 715,
            "prior_finding_ref": "research/track-d/readiness-matrix-t1229-1678d3/REPORT.md:107",
            "persistence_verdict": "TEXT-ABSENT",
            "faithfulness_verdict": "FAITHFUL",
            "primary_evidence_locator": (
                "REPORT.md#c1a08-step-4; "
                "sim/lab/persistence_xverify-t1229-1943fd/verify_c1a08_scaling.py; "
                "sim/e7_radial.cpp:455-464; "
                "docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md:214"
            ),
            "undeterminable_reason": "",
            "implied_readiness_impact": (
                "Governing class for TR:711:7.5: BLOCKED-BY-OWNER-DECISION (OD-017) via "
                "cited REG:511 cell (non-governing prose-only note: TR:715 itself carries "
                "no propagated defect)"
            ),
            "proposed_wording": "",
            "blocker": "",
            "rationale": (
                "Defective scaling-integral wording is absent from TR:715 (Group C TEXT-ABSENT "
                "per PREREG_ADDENDUM_1.md). TR:715 states only the historical formula's missing "
                "1/(1-alpha_b) factor and the exact corrected denominator "
                "1+2*alpha_b*I_{f^2}/((1-alpha_b)*E), confirmed exact by our independent "
                "derivation and primary sources."
            ),
        },
        {
            "target_id": "C1A08-TR-U728",
            "group": "C",
            "target_file": "publication/2026-12/TECHNICAL_REPORT.md",
            "line": 801,
            "prior_finding_ref": "research/track-d/readiness-matrix-t1229-1678d3/REPORT.md:107",
            "persistence_verdict": "TEXT-ABSENT",
            "faithfulness_verdict": "FAITHFUL",
            "primary_evidence_locator": (
                "REPORT.md#c1a08-step-4; "
                "data/lab/c1_virial/alpha_b_control.csv:1-16; "
                "sim/lab/persistence_xverify-t1229-1943fd/verify_c1a08_scaling.py"
            ),
            "undeterminable_reason": "",
            "implied_readiness_impact": (
                "Prose of TR §7.12 U7-28 carries no propagated defect; "
                "TR:787:7.12 stays BLOCKED-BY-LIVE-ERROR due to unrelated L2V-CR:446/OD-016"
            ),
            "proposed_wording": "",
            "blocker": "",
            "rationale": (
                "Defective scaling-integral wording is absent from TR:801 (Group C TEXT-ABSENT "
                "per PREREG_ADDENDUM_1.md). Row U7-28 records only that the historical bare-mass "
                "formula is deficient and that the exact scaling map matches the direct solve "
                "to within 3.3e-12 (verified: max |direct_minus_corrected| at h=0.010 in "
                "alpha_b_control.csv is 3.270e-12 < 3.3e-12)."
            ),
        },
        {
            "target_id": "C1A08-ART-L91S4",
            "group": "C",
            "target_file": "publication/2026-12/POPULAR_SCIENCE_ARTICLE.md",
            "line": 91,
            "start_marker": "A historical formula for the ratio of gravitational to inertial mass,",
            "end_marker": "[UNREVIEWED – not eligible for release text].",
            "prior_finding_ref": "research/track-d/readiness-matrix-t1229-1678d3/REPORT.md:107",
            "persistence_verdict": "TEXT-ABSENT",
            "faithfulness_verdict": "FAITHFUL",
            "primary_evidence_locator": (
                "REPORT.md#c1a08-step-4; "
                "sim/e7_radial.cpp:455-464; "
                "docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md:214"
            ),
            "undeterminable_reason": "",
            "implied_readiness_impact": (
                "Prose of ART:91 S4 carries no propagated defect; "
                "ART:85:7 stays BLOCKED-BY-OWNER-DECISION due to unrelated OD-006/OD-010 and L2V-ART:91"
            ),
            "proposed_wording": "",
            "blocker": "",
            "rationale": (
                "Defective scaling-integral wording is absent from ART:91 sentence 4 "
                "(Group C TEXT-ABSENT per PREREG_ADDENDUM_1.md). The sentence states only "
                "that a historical formula for M_g/M_i in a modified version of the model was "
                "missing a factor, accurately tagged [reg-unrev: C1A-08] "
                "[UNREVIEWED – not eligible for release text]."
            ),
        },
    ]

    rows: List[Dict[str, str]] = []
    for sp in specs:
        qtext = extract_quote(
            repo_root,
            sp["target_file"],
            sp["line"],
            sp.get("start_marker"),
            sp.get("end_marker"),
        )
        rows.append(
            {
                "target_id": sp["target_id"],
                "group": sp["group"],
                "target_file": sp["target_file"],
                "current_locator": f"L{sp['line']}",
                "quoted_text": qtext,
                "quoted_text_sha256": sha256_str(qtext),
                "prior_finding_ref": sp["prior_finding_ref"],
                "persistence_verdict": sp["persistence_verdict"],
                "faithfulness_verdict": sp["faithfulness_verdict"],
                "primary_evidence_locator": sp["primary_evidence_locator"],
                "undeterminable_reason": sp["undeterminable_reason"],
                "implied_readiness_impact": sp["implied_readiness_impact"],
                "proposed_wording": sp["proposed_wording"],
                "blocker": sp["blocker"],
                "rationale": sp["rationale"],
            }
        )
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description="Build verdicts.csv deterministically with LF line endings.")
    parser.add_argument("--repo-root", default=".")
    parser.add_argument("--out", default="data/lab/persistence_xverify-t1229-1943fd/verdicts.csv")
    args = parser.parse_args()

    repo_root = Path(args.repo_root).resolve()
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    rows = build_rows(repo_root)

    with out_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    raw = out_path.read_bytes()
    if b"\r" in raw:
        raise RuntimeError(f"CR byte detected in {out_path}")
    print(f"Wrote {len(rows)} rows to {out_path} ({len(raw)} bytes, LF-only, sha256={hashlib.sha256(raw).hexdigest()})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
