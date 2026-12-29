# Preregistration: Persistence and Faithfulness Cross-Verification (`t1229-1943fd`)

- **Task ID:** `t1229-1943fd`
- **Track:** D (Read-only cross-provider verification)
- **Author:** Antigravity (independent of Claude-authored draft manuscripts)
- **Sealed (UTC):** `2026-12-29T09:17Z` (before reading any target manuscript text or prior-finding prose)
- **Scope:** Read-only audit of 19 pre-registered target units across `publication/2026-12/TECHNICAL_REPORT.md`, `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md`, and `publication/2026-12/CLAIMS_REGISTER.md`. No manuscript, register, committed checker, or frozen/historical file is edited.
- **Out of scope (deferred):** Standalone S1 and S2 draft units (`N6-*`).

---

## 1. Research Questions

1. **Persistence (Groups A, B, C):** For each listed draft unit whose earlier non-FAITHFUL finding lacked a recorded text hash (Group A), whose replacement sentence has never received a standalone verdict (Group B), or which carries the C1A-08 scaling statement (Group C), does the earlier defect still persist in the current text, has it been addressed, is the text absent, or is persistence undeterminable?
2. **Faithfulness (Groups A, B, C):** Independently of the earlier audit rationale, is the current wording faithful to its primary evidence (primary-source files, simulation code/outputs, or an independent first-principles derivation)?
3. **C1A-08 Independent Scaling Derivation (Group C):** Under the bare-mass deformation $\sigma^2|\psi|^2 \to [(1-\alpha_b)\sigma^2 + \alpha_b]|\psi|^2$ of the M-FLS model (with explicit coupling convention), how do $I_{f^2}$, the gradient integrals, the raw interaction integral $J$, the coupled term $\kappa J$, and the gravitational-to-inertial mass ratio $M_g/M_i$ scale under the exact rescaling map, and which of the 6 target sentences propagate an inaccurate wording?
4. **Implied Readiness Classification:** What readiness classes do the resulting verdicts imply for the `NOT-DETERMINED` technical-report rows ($\S\S 3.11, 4.8, 4.14, 4.20, 7.5$) and the two unresolved `TR:378/379` items, and what live defects (with proposed replacement wording and blocking owner decisions/checkers) remain?

---

## 2. Pre-Registered Target Set (19 Units)

Targets are located in current files by quoted text and structural context (section heading, claim/unit ID, table row, or sentence slot), because line numbers may have drifted since prior audits.

### Group A — Foundation-Audit Unhashed Findings (12 units)
Source list: `data/lab/d2_foundation_xverify-t1224-7274e3/units.csv`. Evaluated against current `publication/2026-12/TECHNICAL_REPORT.md` and primary sources:
1. `N4-U023`
2. `N4-U042`
3. `N4-U043`
4. `N4-U055`
5. `N4-U081`
6. `N4-U082`
7. `N4-U083`
8. `N4-U084`
9. `N4-U085`
10. `N4-U090`
11. `N4-U091`
12. `N4-U092`

### Group B — Unverdicted Article Replacement (1 unit)
13. `ART-L71-S2`: Applied replacement of sentence 2 near line 71 of `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md` (quoted at `research/track-d/D3-r6-c1n04fix-t1228-9fb17b/REPORT.md:102`), evaluated against primary `C1N-04` sources and the `research/track-c/C1N04-xverify-t1228-9656a5` verification evidence.

### Group C — C1A-08 Scaling Wording Propagation (6 units)
Evaluated against the author's independent derivation of the exact scaling map for $\sigma^2|\psi|^2 \to [(1-\alpha_b)\sigma^2 + \alpha_b]|\psi|^2$ (not resting on any prior secondary report's statement):
14. `C1A08-REG`: `publication/2026-12/CLAIMS_REGISTER.md` — `C1A-08` cell
15. `C1A08-TR-S414`: `publication/2026-12/TECHNICAL_REPORT.md` — $\S 4.14$ (around line 518)
16. `C1A08-TR-U4C24`: `publication/2026-12/TECHNICAL_REPORT.md` — `U4C-24` row (around line 583)
17. `C1A08-TR-S75`: `publication/2026-12/TECHNICAL_REPORT.md` — $\S 7.5$ (around line 715)
18. `C1A08-TR-U728`: `publication/2026-12/TECHNICAL_REPORT.md` — `U7-28` row (around line 801)
19. `C1A08-ART-L91S4`: `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md` — around line 91, sentence 4

---

## 3. Sealed Verdict Vocabularies and Decision Rules

Every one of the 19 targets receives **exactly one** `persistence_verdict` and **exactly one** `faithfulness_verdict`.

### 3.1 Persistence Vocabulary
- `DEFECT-PERSISTS`: The earlier non-FAITHFUL defect (or, in Group C, the defective/ambiguous scaling phrasing) remains present in the current manuscript text, either verbatim or substantively unchanged.
- `DEFECT-ADDRESSED`: The current manuscript text has been substantively modified so that the earlier defect no longer occurs (for Group B, the applied replacement eliminates the earlier `C1N-04` defect; Group B's faithfulness is still judged independently).
- `TEXT-ABSENT`: Neither the earlier quoted sentence/row/cell nor a corresponding replacement exists in the current target file.
- `UNDETERMINABLE`: Persistence cannot be determined from the available current text and prior audit record. **Binding rule:** Any `UNDETERMINABLE` verdict MUST populate `undeterminable_reason` with a concrete explanation of what is missing and why no other label applies.

### 3.2 Faithfulness Vocabulary
Taken directly from the source audits:
- `FAITHFUL`: Accurately reflects its primary evidence (primary-source text/code/data or explicit derivation) without material distortion, omitted required qualification, or mathematical error.
- `NEEDS-REWORDING`: Core substance is largely supported, but phrasing is imprecise, ambiguous, overstates scope, or conflates distinct mathematical quantities/conventions (e.g., raw integral $J$ vs coupled term $\kappa J$).
- `MISSING-PREMISE`: Omits an essential model assumption, boundary condition, regime restriction, or Neutrality Standard (N2/N3/N4) qualification required by the primary evidence.
- `ERROR-FOUND`: Contains a factual, numerical, mathematical, or attribution error contradicted by primary evidence or explicit derivation.
- `STALE-OR-SUPERSEDED`: Relies on an outdated, retracted, or superseded source/result, or describes a claim that has been superseded in the primary record (also used if a deleted passage has no current claim to verify, paired with `TEXT-ABSENT` and an explicit note).

### 3.3 Evidence Standard and Non-Blind Disclosure
- **Primary-evidence requirement:** Every faithfulness verdict MUST cite at least one primary-evidence locator (`<repo-relative-path>:<line[-line]>` to a primary source, historical report, code/data artifact, or explicit step ID of the independent C1A-08 derivation in `REPORT.md`, e.g., `REPORT.md#c1a08-step-4`).
- **Independence of Group C:** Group C verdicts MUST be derived from the author's own algebraic derivation and scratch-area symbolic/numeric cross-check, not copied from `research/track-c/C1A-B1-B4K15-xverify-t1229-41a940`. Comparison with the prior record is permitted only after the independent derivation is complete and must be explicitly separated.
- **Non-blind disclosure:** Because judging persistence requires reading earlier audit findings (`units.csv`, `D3-r6-c1n04fix-t1228-9fb17b/REPORT.md`, `readiness-matrix-t1229-1678d3/REPORT.md`), this audit is **non-blind to prior findings**. Faithfulness verdicts are nevertheless formed independently from primary evidence.
- **Neutrality (N1–N7):** All model equations and the bare-mass deformation are `MODEL_ASSUMPTION` premises. No verdict on any model draft generalizes to the foundational Dynamic-Space Hypothesis (N3).

---

## 4. Data Schema and Mechanical Verification Criteria

### 4.1 `data/lab/persistence_xverify-t1229-1943fd/verdicts.csv` Columns
1. `target_id` — one of the 19 exact IDs in Section 2
2. `group` — `A`, `B`, or `C`
3. `target_file` — repo-relative path to the audited current file
4. `current_locator` — `L<start>` or `L<start>-L<end>` (1-indexed lines in `target_file`), or `ABSENT`
5. `quoted_text` — exact verbatim UTF-8 substring from `target_file` within `current_locator` (empty iff `TEXT-ABSENT`)
6. `quoted_text_sha256` — lowercase 64-hex SHA-256 of `quoted_text` UTF-8 bytes
7. `prior_finding_ref` — locator of the prior audit finding or readiness trigger
8. `persistence_verdict` — one of the 4 tokens in §3.1
9. `faithfulness_verdict` — one of the 5 tokens in §3.2
10. `primary_evidence_locator` — semicolon-separated primary-source `path:line` or derivation step locators
11. `undeterminable_reason` — non-empty iff `persistence_verdict == UNDETERMINABLE`
12. `implied_readiness_impact` — readiness row / blocker implication
13. `proposed_wording` — concrete replacement wording for any non-`FAITHFUL` unit (empty if `FAITHFUL`)
14. `blocker` — owner decision or checker blocking edits (empty if no edit needed)
15. `rationale` — concise evidence-based justification

### 4.2 Mechanical Checks (`sim/lab/persistence_xverify-t1229-1943fd/check.py` & `run_all.sh`)
- Verify `PREREG.md` SHA-256 matches `PREREG.sha256.txt`.
- Verify `inputs_sha256_start.txt` and `inputs_sha256_end.txt` are byte-identical and match current on-disk file bytes for all read-only input files.
- Verify `verdicts.csv` covers all 19 target IDs with no duplicates or extras, valid vocabulary values, non-empty primary-evidence locators, and `UNDETERMINABLE` reason rule compliance.
- Verify every non-`TEXT-ABSENT` `quoted_text` appears verbatim inside the specified `current_locator` line slice of `target_file` and matches `quoted_text_sha256`.
- Execute at least 3 negative controls (using temporary mutated copies in `$LAB_SCRATCH`, never mutating committed files):
  1. Corrupted quote (1-byte mutation in `quoted_text`) — MUST exit nonzero.
  2. Missing target (1 of 19 rows dropped) — MUST exit nonzero.
  3. Changed input hash (mutated `inputs_sha256_end.txt`) — MUST exit nonzero.
  4. `UNDETERMINABLE` with empty `undeterminable_reason` — MUST exit nonzero.
  5. Invalid verdict token — MUST exit nonzero.
- Execute two independent runs of `check.py` and confirm byte-identical stdout via `diff -u` (logged to `data/lab/persistence_xverify-t1229-1943fd/run_compare.log`).
- Cross-check the C1A-08 scaling derivation numerically/symbolically via a script run in `$LAB_SCRATCH` (<120 s).

---

## 5. Success and Failure Criteria

- **Success:** All 19 targets have sealed-vocabulary persistence and faithfulness verdicts, exact verbatim quotes with SHA-256, primary-evidence locators, independent C1A-08 derivation + scratch cross-check, mechanical checker passing with all negative controls rejected and two runs byte-identical, unchanged input hashes, and a scoped `REPORT.md` with implied readiness classes and model-assumptions register.
- **Failure:** Any missing target/verdict/hash/locator, unexplained `UNDETERMINABLE`, post-hoc rule change without dated addendum, modification of any file outside `scope_paths` (excluding `$LAB_SCRATCH`), C1A-08 verdicts resting on secondary summaries, unrejected negative control, non-deterministic check output, or N3 over-generalization.
