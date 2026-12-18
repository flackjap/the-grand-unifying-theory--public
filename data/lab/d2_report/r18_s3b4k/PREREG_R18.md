# PREREG — D2 r18 + D1 r12 (task t1218-b8f3c4), written before any draft or register edit

Author: Claude (research-author role), 2026-12-18. Timing self-attested; the SHA-256 of this file is in `PREREG_R18.sha256`. A first shell here-document attempt failed (temporary-file permission error) and produced an empty file with the empty digest e3b0c442…b855; both were deleted and this file was written directly. No draft or register edit preceded it.

## Pinned inputs (SHA-256, computed before any edit)

| File | SHA-256 | Audit pin (`data/lab/d2_s3b4k_xverify_t1218-b9a6ae/SHA256SUMS.txt`) |
|---|---|---|
| publication/2026-12/TECHNICAL_REPORT.md | f12637c11240c4d6b22147a8369b76645d03b2b3e5683ebde352093fa19b5650 | equal |
| publication/2026-12/CLAIMS_REGISTER.md | 9a702dbf1986321d0a255ed844bd782eac65da94bf1ee74399df1eb65a898534 | equal |
| research/track-d/D2-s3b4k-xverify-t1218-b9a6ae/VERIFICATION.md | df401bb0bd88aec9f9487c61e5fcd490969bbdc9025592f72a24c77bd41e8b4d | equal |
| data/lab/d2_s3b4k_xverify_t1218-b9a6ae/verdicts.csv | 17f207e9683095b947065c8c012c883947d1621ab5447fc26e98c90ae258e043 | equal |

The hashes match, so the audit's line IDs (L224 …) are physical lines of the pinned report. Each finding is also located by a quoted fragment.

## Selection rule and finding list (21 findings)

Selected: every verdicts.csv row with verdict ≠ FAITHFUL; every primary_trace.csv row with PRIMARY-MISMATCH or PRIMARY-UNRESOLVED; every ID in the two "Minimal proposals" tables of VERIFICATION.md.

| F | ID | Selected by | Quoted locator in the pinned report |
|---|---|---|---|
| F01 | L224 | PRIMARY-MISMATCH; table | "BJK (3.8) counts the reduced problem (3.7)" (+ register L1289 "Second V1 finding: BJK (3.8) counts") |
| F02 | L249 | PRIMARY-MISMATCH; table | "[5.518,5.630], [3.664,3.738]" (+ register L586, B4K-08 Claim cell) |
| F03 | L277 | OVERSTATES-CLAIM; PRIMARY-MISMATCH; table | "Nothing about the continuum is proven" / "conditional on (A1)–(A4)" |
| F04 | L278 | NOT-ASSESSABLE; table | "every B4k entry concerns the $l=0$ sector" |
| F05 | L296 | NOT-ASSESSABLE; table | §3.20 physical-ontology row (U3K-1) |
| F06 | L301 | UNSUPPORTED-BY-CITED-ENTRY; table | "`dgeev` only for the floating-pair rule (a)" |
| F07 | L303 | NOT-ASSESSABLE; table | §3.20 geometric-facets row (U3K-1) |
| F08 | L304 | UNSUPPORTED-BY-CITED-ENTRY; table | "exact eigenvalue locations" |
| F09 | L305 | NOT-ASSESSABLE; table | §3.20 pointer row (U3K-2) |
| F10 | L309 | NOT-ASSESSABLE; table | "the continuum statements hold only under (A1)–(A4)" |
| F11 | L315 | NOT-ASSESSABLE; table | inventory row U3K-1 |
| F12 | L316 | NOT-ASSESSABLE; table | inventory row U3K-2 |
| F13 | L317 | NOT-ASSESSABLE; table | "B4k concerns the $l=0$ sector only" |
| F14 | L318 | NOT-ASSESSABLE; PRIMARY-UNRESOLVED; table | inventory row U3K-4 |
| F15 | L694 | UNSUPPORTED-BY-CITED-ENTRY; table | "the three N=399 FAILs are attributed to the `dgeev` split type" |
| F16 | L695 | UNSUPPORTED-BY-CITED-ENTRY; table | "the FAIL is attributed to the `dgeev` split type, not to the exact pair" |
| F17 | L696 | KIND-MISMATCH; table | one [NUMERICAL_OBSERVATION] label over "a proved positive-real count discrepancy" |
| F18 | L697 | EXCEEDS-SCOPE; PRIMARY-MISMATCH; table | "Negative result: the generalized kernel of the companion matrix is a single Jordan block" |
| F19 | L699 | EXCEEDS-SCOPE; table | "15 are INDEX-ZERO-PROVEN" |
| F20 | L700 | IGNORES-SUPERSEDING-NOTE; table | "the binding verdicts are not bit-reproducible" |
| F21 | L701 | EXCEEDS-SCOPE; PRIMARY-MISMATCH; table | "which rests on the unverified function-space premise P2" |

Observed but not selected (no edit): VERIFICATION.md prose on L252 (FAITHFUL; the inner sign closes the gap) and its F4 (pin the Lin–Zeng version; prose, not a table entry).

## Disposition rubric

- **APPLIED**: the cited primary source (file:line, CSV row/column, or a literature source retrieved this session) contradicts or does not support the draft wording, and the audit's proposal is the minimal faithful fix.
- **APPLIED-MODIFIED**: as APPLIED, but a smaller or differently worded fix is more faithful to the primary source or to repository conventions.
- **DECLINED**: no primary-evidence defect is found, the proposal only keeps editorial text as it is, or the fix would need a new register entry or an unretrieved source (DECLINED-PENDING-RETRIEVAL for literature).
- Bracket endpoints: printed lower ends ≤ CSV `lam_lo`, printed upper ends ≥ CSV `lam_hi` (read from `data/lab/b4k/step3/bracket.csv`; no solver re-run).
- Literature locators change only if the source is retrieved in this session.
- Register Claim cells are bound by `sim/lab/d1_register/check_register.py` R23/R32. A wrong Claim cell or earlier note is corrected by a dated D1 r12 superseding note (convention of r7, r8, r10, r11); the bound cell itself is left unchanged.
- No status changes. Edits confined to §§3.13–3.23, §7.4, the report header block and register notes.

## Controls (run on scratch copies; each must be rejected by `sim/lab/d2_report/r18_s3b4k/check_r18.py`)

C1 revert the B4K-08 upper endpoint 5.631 → 5.630 in the report; C2 reintroduce inward 3.739 → 3.738; C3 drop the Theorem T premise prefix in §7.4; C4 promote one register status; C5 delete one D1 r12 note row; C6 revert the BJK (3.9) locator to (3.8); C7 reintroduce the L694 attribution clause; C8 drop P1 from §7.4; C9 edit a line outside the allowed sections; C10 remove the header-line record.
