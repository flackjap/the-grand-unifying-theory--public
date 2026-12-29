#!/usr/bin/env python3
"""Build verdicts.csv for the 23 unresolved N6 Section 1/2 draft units (task t1229-7a8fb1).

Read-only on all committed inputs. Extracts exact verbatim line text from the current
SECTION1_DRAFT.md and SECTION2_DRAFT.md at each recorded current_line, computes its
SHA-256, and writes a deterministic 23-row LF-terminated CSV.
"""
import argparse
import csv
import hashlib
from pathlib import Path

S1 = "research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md"
S2 = "research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md"
TR = "publication/2026-12/TECHNICAL_REPORT.md"
REG = "publication/2026-12/CLAIMS_REGISTER.md"
STD = "docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md"
V1 = "docs/Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md"
OV_TOT = "data/lab/d2_report/s1s2fix-t1224-14e4f8/overreach_totals.csv"
OV_HIT = "data/lab/d2_report/s1s2fix-t1224-14e4f8/overreach_hits.csv"

GATING_S1_PIN = (
    "check_r33p.py Q10 historical re-run check (sim/lab/d2_r33p_b6d7cell-t1226-c7633b/check_r33p.py:192-202, "
    "comparing DRAFTS entry at :21 against data/lab/d2_r33p_b6d7cell-t1226-c7633b/drafts_sha256_before_after.txt:5; "
    "would fail on re-run after an edit, no owner decision makes Q10 binding); "
    "check_r31.py C4 FROZEN S1 pin (sim/lab/d2_r31_b6dalg-t1226-cf809a/check_r31.py:26); "
    "s1s2fix line_diff.py D2 historical re-run check if a new editorial line is appended "
    "(sim/lab/d2_report/s1s2fix-t1224-14e4f8/line_diff.py:85); no OPEN OD covers S1 edits"
)

GATING_S2_PIN = (
    "check_r33p.py Q10 historical re-run check (sim/lab/d2_r33p_b6d7cell-t1226-c7633b/check_r33p.py:192-202, "
    "comparing DRAFTS entry at :22 against data/lab/d2_r33p_b6d7cell-t1226-c7633b/drafts_sha256_before_after.txt:6; "
    "would fail on re-run after an edit, no owner decision makes Q10 binding); "
    "check_r31.py C4 FROZEN S2 pin (sim/lab/d2_r31_b6dalg-t1226-cf809a/check_r31.py:27); "
    "s1s2fix line_diff.py D2 historical re-run check if a new editorial line is appended "
    "(sim/lab/d2_report/s1s2fix-t1224-14e4f8/line_diff.py:85); "
    "no OPEN OD covers these S2 lines directly (OD-006/007/010/017 are ID-level ODs on S2 cited register entries)"
)

FIELDNAMES = [
    "unit_id",
    "section",
    "prior_verdict",
    "target_file",
    "current_line",
    "quoted_text",
    "quoted_text_sha256",
    "cited_locators_checked",
    "persistence_verdict",
    "faithfulness_verdict",
    "primary_evidence_locator",
    "undeterminable_reason",
    "proposed_wording",
    "gating_pin_or_od",
    "rationale",
]

RECORDS = [
    {
        "unit_id": "S1-L41",
        "section": "S1",
        "prior_verdict": "FAITHFUL",
        "target_file": S1,
        "current_line": 41,
        "cited_locators_checked": f"{S2}:9",
        "persistence_verdict": "DEFECT-ADDRESSED",
        "faithfulness_verdict": "FAITHFUL",
        "primary_evidence_locator": f"{S2}:4;{S2}:9;{S2}:11;{STD}:14",
        "undeterminable_reason": "",
        "proposed_wording": "",
        "gating_pin_or_od": "none",
        "rationale": (
            "Prior-FAITHFUL unit edited in lockstep by r29 (t1224-14e4f8) to match revised SECTION2_DRAFT.md:9; "
            "verbatim quote matches SECTION2_DRAFT.md:9 byte-for-byte, UNREVIEWED status matches SECTION2_DRAFT.md:4, "
            "and N2 computational-representation scope matches SECTION2_DRAFT.md:11 and neutrality standard N2."
        ),
    },
    {
        "unit_id": "S1-L42",
        "section": "S1",
        "prior_verdict": "LOCATOR-OR-QUOTE-DEFECT",
        "target_file": S1,
        "current_line": 42,
        "cited_locators_checked": f"{TR}:45",
        "persistence_verdict": "DEFECT-ADDRESSED",
        "faithfulness_verdict": "FAITHFUL",
        "primary_evidence_locator": f"{TR}:45;{REG}:639",
        "undeterminable_reason": "",
        "proposed_wording": "",
        "gating_pin_or_od": "none",
        "rationale": (
            "Locator updated from TR:44 to TR:45; quoted string matches live TR:45 verbatim despite D2 r30's "
            "in-place tag update on TR:45; register tag [reg: B4S-42; MODEL_ASSUMPTION; UNREVIEWED] matches REG:639."
        ),
    },
    {
        "unit_id": "S1-L43",
        "section": "S1",
        "prior_verdict": "LOCATOR-OR-QUOTE-DEFECT",
        "target_file": S1,
        "current_line": 43,
        "cited_locators_checked": f"{TR}:75",
        "persistence_verdict": "DEFECT-ADDRESSED",
        "faithfulness_verdict": "FAITHFUL",
        "primary_evidence_locator": f"{TR}:75;{REG}:455",
        "undeterminable_reason": "",
        "proposed_wording": "",
        "gating_pin_or_od": "none",
        "rationale": (
            "Locator updated from TR:74 to TR:75; quoted X0 string matches live TR:75 verbatim; "
            "register tag [reg: B1-14; MODEL_ASSUMPTION; UNREVIEWED] matches REG:455."
        ),
    },
    {
        "unit_id": "S1-L44",
        "section": "S1",
        "prior_verdict": "LOCATOR-OR-QUOTE-DEFECT",
        "target_file": S1,
        "current_line": 44,
        "cited_locators_checked": f"{TR}:76",
        "persistence_verdict": "DEFECT-ADDRESSED",
        "faithfulness_verdict": "FAITHFUL",
        "primary_evidence_locator": f"{TR}:76;{REG}:442;{REG}:461",
        "undeterminable_reason": "",
        "proposed_wording": "",
        "gating_pin_or_od": "none",
        "rationale": (
            "Locator updated from TR:75 to TR:76; quoted X1 string and 'no existence proof' clause match live TR:76; "
            "register tags B1-01 (REG:442) and B2-01 (REG:461) match live CLAIMS_REGISTER.md."
        ),
    },
    {
        "unit_id": "S1-L45",
        "section": "S1",
        "prior_verdict": "LOCATOR-OR-QUOTE-DEFECT",
        "target_file": S1,
        "current_line": 45,
        "cited_locators_checked": f"{TR}:77",
        "persistence_verdict": "DEFECT-ADDRESSED",
        "faithfulness_verdict": "FAITHFUL",
        "primary_evidence_locator": f"{TR}:77;{REG}:624",
        "undeterminable_reason": "",
        "proposed_wording": "",
        "gating_pin_or_od": "none",
        "rationale": (
            "Locator updated from TR:76 to TR:77; quoted X2 string matches live TR:77 verbatim; "
            "register tag [reg: B4S-27; OPEN_QUESTION; UNREVIEWED] matches REG:624."
        ),
    },
    {
        "unit_id": "S1-L46",
        "section": "S1",
        "prior_verdict": "LOCATOR-OR-QUOTE-DEFECT",
        "target_file": S1,
        "current_line": 46,
        "cited_locators_checked": f"{TR}:78;{TR}:79;{TR}:80",
        "persistence_verdict": "DEFECT-PERSISTS",
        "faithfulness_verdict": "NEEDS-REWORDING",
        "primary_evidence_locator": f"{TR}:78;{TR}:79;{TR}:80;{REG}:462;{REG}:598;{REG}:445",
        "undeterminable_reason": "",
        "proposed_wording": (
            "PROPOSED, NOT APPLIED: Replace the second verbatim quote on SECTION1_DRAFT.md:46 with "
            "⟦Binding pre-registered B4s verdict INCONCLUSIVE at all four sampled $\\omega$⟧"
            "[loc: publication/2026-12/TECHNICAL_REPORT.md:79] and include the live TR:79 B4k finite-matrix "
            "qualification in prose (preserving existing tags if line_diff.py D3 is kept, or updating the scope "
            "tag to 'B2, B4s, B4k and B1' and adding B4K-12 in a pre-splice pass): '(for B4k certified exact "
            "target matrices, 15 of 16 settings are INDEX-ZERO-PROVEN (finite-matrix count for exact-kernel, "
            "symmetry-restored target pairs only; not boundedness and not a continuum statement), 1, "
            "(0.474,0.2,40), is UNCERTIFIED; of the 15, 4 hold under the step-1 minK rule and 15 under the "
            "prospective rule, OD-005 open; no transfer to the continuum in either direction)'."
        ),
        "gating_pin_or_od": GATING_S1_PIN,
        "rationale": (
            "Although r29 fixed the +1 line shifts (:77-79 -> :78-80) and Quotes 1 (:78) and 3 (:80) match verbatim, "
            "D2 r30 (t1224-90a972) subsequently rewrote TR:79 in place to 'Binding pre-registered B4s verdict "
            "INCONCLUSIVE at all four sampled $\\omega$ (unchanged)...'. Quote 2 no longer occurs verbatim at TR:79 "
            "or anywhere in TECHNICAL_REPORT.md (confirmed by check_s1s2_current.py FAIL [Q1]), so persistence is "
            "DEFECT-PERSISTS. Under the restored unchanged t1229-1943fd faithfulness vocabulary (PREREG_ADDENDUM_1.md "
            "§1), dropping 'B4s' from a substantively correct quote whose scope tag already names B4s is phrasing/quote "
            "drift rather than a factual contradiction, and omitting B4k is conservative within the declared [scope: "
            "... B2, B4s and B1] (B4k finite-matrix counts transfer to continuum in no direction), so faithfulness is "
            "NEEDS-REWORDING (conditional ERROR-FOUND reading under original PREREG.md §§3.2-3.3 reported in REPORT §5)."
        ),
    },
    {
        "unit_id": "S1-L47",
        "section": "S1",
        "prior_verdict": "LOCATOR-OR-QUOTE-DEFECT",
        "target_file": S1,
        "current_line": 47,
        "cited_locators_checked": f"{TR}:81",
        "persistence_verdict": "DEFECT-ADDRESSED",
        "faithfulness_verdict": "FAITHFUL",
        "primary_evidence_locator": f"{TR}:81;{REG}:458;{REG}:486",
        "undeterminable_reason": "",
        "proposed_wording": "",
        "gating_pin_or_od": "none",
        "rationale": (
            "Locator updated from TR:80 to TR:81; quoted X4 string matches live TR:81 verbatim; "
            "register tags B1-17 (REG:458) and B2-26 (REG:486) match live CLAIMS_REGISTER.md."
        ),
    },
    {
        "unit_id": "S1-L48",
        "section": "S1",
        "prior_verdict": "LOCATOR-OR-QUOTE-DEFECT",
        "target_file": S1,
        "current_line": 48,
        "cited_locators_checked": f"{TR}:82",
        "persistence_verdict": "DEFECT-ADDRESSED",
        "faithfulness_verdict": "FAITHFUL",
        "primary_evidence_locator": f"{TR}:82",
        "undeterminable_reason": "",
        "proposed_wording": "",
        "gating_pin_or_od": "none",
        "rationale": (
            "Locator updated from TR:81 to TR:82; quoted X5 string matches live TR:82 verbatim."
        ),
    },
    {
        "unit_id": "S1-L49",
        "section": "S1",
        "prior_verdict": "LOCATOR-OR-QUOTE-DEFECT",
        "target_file": S1,
        "current_line": 49,
        "cited_locators_checked": f"{TR}:84",
        "persistence_verdict": "DEFECT-ADDRESSED",
        "faithfulness_verdict": "FAITHFUL",
        "primary_evidence_locator": f"{TR}:84;{REG}:610",
        "undeterminable_reason": "",
        "proposed_wording": "",
        "gating_pin_or_od": "none",
        "rationale": (
            "Locator updated from TR:83 to TR:84; quoted Result type string matches live TR:84 verbatim; "
            "register tag [reg: B4S-13; DERIVATION; REVIEWED-CROSS-PROVIDER] matches REG:610."
        ),
    },
    {
        "unit_id": "S1-L52",
        "section": "S1",
        "prior_verdict": "AMBIGUOUS",
        "target_file": S1,
        "current_line": 52,
        "cited_locators_checked": "NONE",
        "persistence_verdict": "DEFECT-ADDRESSED",
        "faithfulness_verdict": "FAITHFUL",
        "primary_evidence_locator": f"{STD}:167-174;{TR}:22-33;{TR}:1138;{V1}:530-533",
        "undeterminable_reason": "",
        "proposed_wording": "",
        "gating_pin_or_od": "none",
        "rationale": (
            "Revised text now explicitly scopes to 'The drafted sections of this report (§§3, 4, 6, 7, 8, 10 and 11; "
            "Section 5 on Track A / J1.1 is undrafted)' matching live TR headings and TR:27,1138, and explicitly lists "
            "all unstudied neutrality-standard §5 families (STD:167-174; four family rows at STD:171-174) including "
            "regular discrete microscopic structures & local Hamiltonians (STD:172), stochastic & relational discrete "
            "structures beyond E2 (STD:173; discrete dynamical network at v1.0:532), and collective quantum structures "
            "without pre-existing spatial geometry (STD:174; collective quantum state at v1.0:533), with N7 non-exclusion scope."
        ),
    },
    {
        "unit_id": "S1-L63",
        "section": "S1",
        "prior_verdict": "AMBIGUOUS",
        "target_file": S1,
        "current_line": 63,
        "cited_locators_checked": "NONE",
        "persistence_verdict": "DEFECT-ADDRESSED",
        "faithfulness_verdict": "FAITHFUL",
        "primary_evidence_locator": f"{OV_TOT}:2-3;{OV_HIT}:2-10",
        "undeterminable_reason": "",
        "proposed_wording": "",
        "gating_pin_or_od": "none",
        "rationale": (
            "Removed ambiguous 'current'; prose now explicitly dates and hash-pins the 2026-12-24 TR (679336d0…) "
            "and article (13eb381e…) snapshots, matching the current draft's cited s1s2fix-t1224-14e4f8 CSVs "
            "(overreach_totals.csv:2-3, 6+3=9 hits, 9 OK; overreach_hits.csv:2-10; primary-source substitution from "
            "pre-r29 section1-t1222-d40302 disclosed in PREREG_ADDENDUM_1.md §4). Note (not a faithfulness defect of "
            "this hash-pinned observation): live 2026-12-29 publication files have newer hashes (2ae5bb61…, 409aa61a…), "
            "so a pre-splice re-run is advised."
        ),
    },
    {
        "unit_id": "S1-L82",
        "section": "S1",
        "prior_verdict": "LOCATOR-OR-QUOTE-DEFECT",
        "target_file": S1,
        "current_line": 82,
        "cited_locators_checked": f"{S2}:9;{TR}:45",
        "persistence_verdict": "DEFECT-ADDRESSED",
        "faithfulness_verdict": "FAITHFUL",
        "primary_evidence_locator": f"{S2}:9;{TR}:45",
        "undeterminable_reason": "",
        "proposed_wording": "",
        "gating_pin_or_od": "none",
        "rationale": (
            "Basis cell updated from 'TR line 44' to 'TR line 45'; Section 2 draft line 9 fixes CL1-CL5 "
            "and live TR:45 states CL1 is one candidate model class, not the foundational hypothesis."
        ),
    },
    {
        "unit_id": "S1-L83",
        "section": "S1",
        "prior_verdict": "LOCATOR-OR-QUOTE-DEFECT",
        "target_file": S1,
        "current_line": 83,
        "cited_locators_checked": f"{TR}:75-84",
        "persistence_verdict": "DEFECT-ADDRESSED",
        "faithfulness_verdict": "FAITHFUL",
        "primary_evidence_locator": f"{TR}:75-84",
        "undeterminable_reason": "",
        "proposed_wording": "",
        "gating_pin_or_od": "none",
        "rationale": (
            "Basis cell updated from 'TR §3.3, lines 74–83' to 'TR §3.3, lines 75–84'; live TR:75-82 are "
            "the X0-X5 rows of §3.3 and TR:84 is the Result type line."
        ),
    },
    {
        "unit_id": "S1-L87",
        "section": "S1",
        "prior_verdict": "FAITHFUL",
        "target_file": S1,
        "current_line": 87,
        "cited_locators_checked": "NONE",
        "persistence_verdict": "DEFECT-ADDRESSED",
        "faithfulness_verdict": "FAITHFUL",
        "primary_evidence_locator": f"{OV_HIT}:1-10;{OV_TOT}:2-3",
        "undeterminable_reason": "",
        "proposed_wording": "",
        "gating_pin_or_od": "none",
        "rationale": (
            "Prior-FAITHFUL unit updated in lockstep by r29 (t1224-14e4f8) to cite the re-run data file "
            "data/lab/d2_report/s1s2fix-t1224-14e4f8/overreach_hits.csv, which contains 9 hits (lines 2-10), "
            "all adjudicated OK, matching S1-L63."
        ),
    },
    {
        "unit_id": "S2-L09",
        "section": "S2",
        "prior_verdict": "AMBIGUOUS",
        "target_file": S2,
        "current_line": 9,
        "cited_locators_checked": "NONE",
        "persistence_verdict": "DEFECT-ADDRESSED",
        "faithfulness_verdict": "FAITHFUL",
        "primary_evidence_locator": f"{S2}:55;{TR}:62;{TR}:544-547;{REG}:633;{REG}:635;{REG}:640;{REG}:641;{REG}:673;{REG}:596",
        "undeterminable_reason": "",
        "proposed_wording": "",
        "gating_pin_or_od": "none",
        "rationale": (
            "Revised CL4 definition now reads 'finite-difference, shooting and finite-box computational models of "
            "B1, B2, B4s, B4k, B6c, B6d and C1a', resolving both the omitted C1a (matching SECTION2_DRAFT.md:55 "
            "and TR:544-547) and the B1/B2 shooting solvers (matching TR:62)."
        ),
    },
    {
        "unit_id": "S2-L54",
        "section": "S2",
        "prior_verdict": "AMBIGUOUS",
        "target_file": S2,
        "current_line": 54,
        "cited_locators_checked": "NONE",
        "persistence_verdict": "DEFECT-ADDRESSED",
        "faithfulness_verdict": "FAITHFUL",
        "primary_evidence_locator": f"{REG}:702;{TR}:377",
        "undeterminable_reason": "",
        "proposed_wording": "",
        "gating_pin_or_od": "none",
        "rationale": (
            "Revised Content cell now reads 'neither is designated as the correct one, and neither is selected', "
            "faithfully matching B6D-19 (REG:702: 'Neither condition is presented as the correct one, and none is "
            "selected') and TR:377 ('neither is designated the correct one'); tag B6D-19 matches REG:702."
        ),
    },
    {
        "unit_id": "S2-L62",
        "section": "S2",
        "prior_verdict": "ROLE-MISCLASSIFIED",
        "target_file": S2,
        "current_line": 62,
        "cited_locators_checked": "NONE",
        "persistence_verdict": "DEFECT-ADDRESSED",
        "faithfulness_verdict": "FAITHFUL",
        "primary_evidence_locator": f"{TR}:601;{TR}:603;{REG}:737;{STD}:14;{STD}:36-44",
        "undeterminable_reason": "",
        "proposed_wording": "",
        "gating_pin_or_od": "none",
        "rationale": (
            "Revised Role(s) cell now reads '`IMPOSED` + `INHERITED` + `COMPUTATIONAL` (finite windows, fixed point "
            "counts)', aligning with TR:601 ('IMPOSED / COMPUTATIONAL'), TR:603 ('COMPUTATIONAL'), E2S-09 (REG:737), "
            "and neutrality standard N2 and §2.1 multiple qualified roles."
        ),
    },
    {
        "unit_id": "S2-L69",
        "section": "S2",
        "prior_verdict": "LOCATOR-OR-QUOTE-DEFECT",
        "target_file": S2,
        "current_line": 69,
        "cited_locators_checked": f"{TR}:377;{REG}:713",
        "persistence_verdict": "DEFECT-ADDRESSED",
        "faithfulness_verdict": "STALE-OR-SUPERSEDED",
        "primary_evidence_locator": f"{TR}:377;{TR}:1154;{REG}:713",
        "undeterminable_reason": "",
        "proposed_wording": (
            "PROPOSED, NOT APPLIED: Qualify S2-L69 as a historical pre-r30 audit conflict resolved in TR §4.2 by "
            "D2 r30 (t1224-90a972): 'Historical pre-r30 CONFLICT P103 (boundary/exterior, rule R3; resolved in live "
            "§4.2 by D2 r30): the pre-r30 §4.2 text named only B6c and B6d stages 1, 2a and 2b, whereas live §4.2 "
            "(`publication/2026-12/TECHNICAL_REPORT.md:377`) now reads \"Exterior Robin condition for $\\sigma$: "
            "origin-centred (B6c, B6d stages 1 and 2a) or two-centre (B6d stage 2b); B6d stages 2c and 2d run and "
            "compare both\", matching `publication/2026-12/CLAIMS_REGISTER.md:713` (B6D-30).' (Preserve existing "
            "bold label and [reg: B6D-30; ...] [unreg: U2-11] tags.)"
        ),
        "gating_pin_or_od": GATING_S2_PIN,
        "rationale": (
            "Prior +1/+35 line-shift defect is addressed (both quoted substrings match verbatim at TR:377 and REG:713, "
            "and tag B6D-30 matches REG:713). Unlike S2-L70, S2-L71, and S2-L73, S2-L69 contains no explicit "
            "present-tense set-exclusion assertion contradicted by live TR:377; however, it still asserts present-tense "
            "'CONFLICT P103' and its TR:377 quote stops just before the resolving clause appended by D2 r30 "
            "('; B6d stages 2c and 2d run and compare both.'). Under PREREG_ADDENDUM_1.md §2 this is DEFECT-ADDRESSED "
            "+ STALE-OR-SUPERSEDED; the STALE-OR-SUPERSEDED vs ERROR-FOUND boundary on this truncated quote is a "
            "reviewer-sensitive judgment call with no effect on the S2 implied readiness class (already Class 1 on "
            "S2-L70/L71/L73, or Class 2 under the alternative uniform superseded-conflict rule)."
        ),
    },
    {
        "unit_id": "S2-L70",
        "section": "S2",
        "prior_verdict": "LOCATOR-OR-QUOTE-DEFECT",
        "target_file": S2,
        "current_line": 70,
        "cited_locators_checked": f"{TR}:375;{REG}:712",
        "persistence_verdict": "DEFECT-ADDRESSED",
        "faithfulness_verdict": "ERROR-FOUND",
        "primary_evidence_locator": f"{TR}:375;{TR}:1154;{REG}:712",
        "undeterminable_reason": "",
        "proposed_wording": (
            "PROPOSED, NOT APPLIED: Qualify S2-L70 as a historical pre-r30 audit conflict resolved in TR §4.2 by "
            "D2 r30 (t1224-90a972): 'Historical pre-r30 CONFLICT P153 (discretisation, rule R3; resolved in live §4.2 "
            "by D2 r30): the pre-r30 §4.2 text listed only \"$h\\in\\{0.32,0.25,0.16\\}$\", whereas live §4.2 "
            "(`publication/2026-12/TECHNICAL_REPORT.md:375`) now adds \"$h\\in\\{0.25,0.20,0.16\\}$ on the B6d "
            "stage-2c/2d $(L,h)$ ladder\", covering the $h=0.20$ spacing in `publication/2026-12/CLAIMS_REGISTER.md:712` "
            "(B6D-29).' (Preserve existing bold label and [reg: B6D-29; ...] [unreg: U2-11] tags.)"
        ),
        "gating_pin_or_od": GATING_S2_PIN,
        "rationale": (
            "Prior +1/+35 line-shift defect is addressed (both quoted substrings match verbatim at TR:375 and REG:712, "
            "and tag B6D-29 matches REG:712). However, D2 r30 (t1224-90a972) appended '; $h\\in\\{0.25,0.20,0.16\\}$ "
            "on the B6d stage-2c/2d $(L,h)$ ladder.' to TR:375, directly contradicting the present-tense factual clause "
            "'$h=0.20$ is outside the §4.2 set'. Under the unchanged t1229-1943fd faithfulness vocabulary and the "
            "consistent contradicted-clause rule (PREREG_ADDENDUM_1.md §2), this is DEFECT-ADDRESSED + ERROR-FOUND."
        ),
    },
    {
        "unit_id": "S2-L71",
        "section": "S2",
        "prior_verdict": "LOCATOR-OR-QUOTE-DEFECT",
        "target_file": S2,
        "current_line": 71,
        "cited_locators_checked": f"{TR}:376;{REG}:712",
        "persistence_verdict": "DEFECT-PERSISTS",
        "faithfulness_verdict": "ERROR-FOUND",
        "primary_evidence_locator": f"{TR}:376;{TR}:1154;{REG}:712",
        "undeterminable_reason": "",
        "proposed_wording": (
            "PROPOSED, NOT APPLIED: Replace the broken quote and superseded present-tense conflict claim on "
            "SECTION2_DRAFT.md:71 with: 'Historical pre-r30 CONFLICT P161 (box, rule R3; resolved in live §4.2 by "
            "D2 r30): the pre-r30 §4.2 text listed only $L_\\rho\\in\\{52,64,80\\}$, $L_z\\in\\{60,80\\}$, whereas "
            "live §4.2 (`publication/2026-12/TECHNICAL_REPORT.md:376`) now lists \"stage-2c/2d ladder "
            "$(L_\\rho,L_z)=s(64,80)$ with $s\\in\\{1,1.25,1.5\\}$, up to $(96,120)$\", covering the B6D-29 scope "
            "cell (`publication/2026-12/CLAIMS_REGISTER.md:712`, \"on the nine grids $(L_\\rho,L_z)=s(64,80)$, "
            "$s\\in\\{1,1.25,1.5\\}$\").' (Preserve existing bold label and [reg: B6D-29; ...] [unreg: U2-11] tags.)"
        ),
        "gating_pin_or_od": GATING_S2_PIN,
        "rationale": (
            "Although r29 fixed the +1/+35 line shifts (TR:375->376, REG:677->712) and the REG:712 quote matches, "
            "D2 r30 (t1224-90a972) rewrote TR:376 in place: (1) the quoted string 'Finite box "
            "$L_\\rho\\in\\{52,64,80\\}$, $L_z\\in\\{60,80\\}$' no longer exists at TR:376 or anywhere in "
            "TECHNICAL_REPORT.md (confirmed by check_s1s2_current.py FAIL [Q2]); and (2) live TR:376 now includes "
            "'stage-2c/2d ladder $(L_\\rho,L_z)=s(64,80)$ with $s\\in\\{1,1.25,1.5\\}$, up to $(96,120)$', directly "
            "contradicting 'both outside the §4.2 sets'. Under the unchanged t1229-1943fd vocabulary and "
            "PREREG_ADDENDUM_1.md §2, this is DEFECT-PERSISTS + ERROR-FOUND."
        ),
    },
    {
        "unit_id": "S2-L73",
        "section": "S2",
        "prior_verdict": "LOCATOR-OR-QUOTE-DEFECT",
        "target_file": S2,
        "current_line": 73,
        "cited_locators_checked": f"{TR}:369;{TR}:377;{REG}:705;{REG}:708;{REG}:710;{REG}:563",
        "persistence_verdict": "DEFECT-ADDRESSED",
        "faithfulness_verdict": "ERROR-FOUND",
        "primary_evidence_locator": f"{TR}:369;{TR}:375-377;{TR}:1154;{REG}:705;{REG}:708;{REG}:710;{REG}:563",
        "undeterminable_reason": "",
        "proposed_wording": (
            "PROPOSED, NOT APPLIED: Revise SECTION2_DRAFT.md:73 to distinguish the still-unupdated caption at TR:369 "
            "from the D2 r30 updates to TR:375-377: state that the §4.2 caption (`publication/2026-12/TECHNICAL_REPORT.md:369`) "
            "still names only `sim/lab/b6d/` and `sim/lab/b6d/stage2b/` (open follow-up R30-L369), whereas live §4.2 "
            "table rows (`:375`, `:376`, `:377`) were updated by D2 r30 to cover B6c $L_\\rho=40$, the stage-2c/2d "
            "$(L,h)$ ladder including `S125_H20` ($s=1.25, h=0.20$), and both exterior conditions in stages 2c and 2d; "
            "keep the verified REG:705 (B6D-22), REG:708 (B6D-25), REG:710 (B6D-27), REG:563 (B6C-03) citations and "
            "existing tags unchanged."
        ),
        "gating_pin_or_od": GATING_S2_PIN,
        "rationale": (
            "Prior +1/+35 line shifts are addressed (all 4 register quotes at REG:705,708,710,563 match verbatim, "
            "and tags B6D-22, B6D-25 match). However, while the TR:369 caption still stops at stage2b/, D2 r30 "
            "updated TR:375-377 so that three present-tense factual claims (':377 stops at stage 2b', 'S125_H20 ... "
            "outside the §4.2 sets', and '40, outside {52,64,80}' where live TR:376 lists B6c {40,52,64,80}) are "
            "directly contradicted by live TR:375-377. Under the unchanged t1229-1943fd faithfulness vocabulary and "
            "the consistent contradicted-clause rule (PREREG_ADDENDUM_1.md §2), this is DEFECT-ADDRESSED + ERROR-FOUND."
        ),
    },
    {
        "unit_id": "S2-L74",
        "section": "S2",
        "prior_verdict": "LOCATOR-OR-QUOTE-DEFECT",
        "target_file": S2,
        "current_line": 74,
        "cited_locators_checked": f"{STD}:100;{TR}:66",
        "persistence_verdict": "DEFECT-ADDRESSED",
        "faithfulness_verdict": "FAITHFUL",
        "primary_evidence_locator": f"{STD}:100;{TR}:66",
        "undeterminable_reason": "",
        "proposed_wording": "",
        "gating_pin_or_od": "none",
        "rationale": (
            "TR locator updated from :65 to :66; both quotes ('**X1** existence ESTABLISHED under the ansatz for "
            "$\\tilde\\omega\\in[0.22,0.95]$' at STD:100 and 'X1 numerical at sampled points' at TR:66) match verbatim "
            "and the secondary conflict P064 remains accurate."
        ),
    },
    {
        "unit_id": "S2-L75",
        "section": "S2",
        "prior_verdict": "LOCATOR-OR-QUOTE-DEFECT",
        "target_file": S2,
        "current_line": 75,
        "cited_locators_checked": f"{STD}:132;{TR}:601;{REG}:737",
        "persistence_verdict": "DEFECT-ADDRESSED",
        "faithfulness_verdict": "FAITHFUL",
        "primary_evidence_locator": f"{STD}:132;{TR}:601;{REG}:737",
        "undeterminable_reason": "",
        "proposed_wording": "",
        "gating_pin_or_od": "none",
        "rationale": (
            "TR and register locators updated (:600->:601, :702->:737); all three quotes match verbatim at STD:132, "
            "TR:601, and REG:737; tag [reg: E2S-09; MODEL_ASSUMPTION; UNREVIEWED] matches REG:737; secondary "
            "conflicts P195 and P196 remain accurate."
        ),
    },
]


def load_lines(root: Path, rel: str) -> list[str]:
    return (root / rel).read_text(encoding="utf-8").splitlines()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--root",
        default=".",
        help="Repository root (default: .)",
    )
    ap.add_argument(
        "--out",
        default="data/lab/s1s2_persistence_xverify-t1229-7a8fb1/verdicts.csv",
        help="Output CSV path",
    )
    args = ap.parse_args()
    root = Path(args.root)
    cache = {S1: load_lines(root, S1), S2: load_lines(root, S2)}

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8", newline="\n") as fh:
        writer = csv.DictWriter(fh, fieldnames=FIELDNAMES, lineterminator="\n")
        writer.writeheader()
        for rec in RECORDS:
            lines = cache[rec["target_file"]]
            ln = rec["current_line"]
            quoted = lines[ln - 1]
            row = dict(rec)
            row["current_line"] = str(ln)
            row["quoted_text"] = quoted
            row["quoted_text_sha256"] = hashlib.sha256(quoted.encode("utf-8")).hexdigest()
            writer.writerow(row)
    print(f"WROTE {len(RECORDS)} rows to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
