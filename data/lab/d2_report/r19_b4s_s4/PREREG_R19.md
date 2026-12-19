# PREREG — D2 r19 + D1 r13 (correction only; no new computation)

Date: 2026-12-18. Author: Claude (research-author role). Sealed by SHA-256 in `PREREG_R19.sha256` before the first draft edit. Amendment A1 (before any draft edit, disclosed): the first seal (`7cbaee52…813d`, 2026-12-18T10:46:29Z) cited register :541 for B4S-01; that line is J1R-17. Corrected to :543 and resealed.

## 1. Question

Do the five B4s findings of audit t1218-812684 (G-35, G-36, G-38 OVERCLAIM; G-41, G-62 REGISTER-DRIFT) and the one finding of audit t1218-51f576 (G-07 REGISTER-DRIFT, B6D-19 label) hold up under an independent primary-source re-check, and once corrected does the technical report state the B4s spectral results no more strongly than the governing register notes allow, with all 297 register statuses unchanged?

## 2. Pinned inputs

- `publication/2026-12/TECHNICAL_REPORT.md` SHA-256 `81a2d0cf3c8747f4eb0abd231871c17c667718b834b2f20809d1204ce55da61e` (equal to the snapshot pinned by audit t1218-812684, so the audit's line numbers apply; text is still matched verbatim).
- `publication/2026-12/CLAIMS_REGISTER.md` SHA-256 `6fc704c79cd4b6de85b94e80841e40461bad432ccb04592bfa1e1a489c69df7f`.

## 3. The six findings (units to re-check; located by verbatim text)

| ID | Audit | Pinned line | Verbatim anchor (must occur exactly once) | Governing primary sources |
|---|---|---|---|---|
| G-35 | t1218-812684 | 123 | `both maxima are real eigenvalues in the $l=0$ phase-mode zero cluster` | register :546 (B4S-04), :933 (r3 note); `B4S_CONSISTENCY_AUDIT.md`:141, :192, :233, :275 |
| G-36 | t1218-812684 | 124 | `on a rerun individual verdicts may move between INCONCLUSIVE and NO RESOLVED GROWING MODE` | register :556 (B4S-14), :935 (r3 note); audit :142, :200, :232, :279–280; B4s `REPORT.md`:348 |
| G-38 | t1218-812684 | 126 | `D6 does not apply to $l=0$, so the $l=0$ result rests on the non-symmetric eigensolver` | register :547 (B4S-05), :934 (r3 note); audit :143, :193, :270–272 |
| G-41 | t1218-812684 | 129 | `In the continuum, $\langle\Phi,\Phi+GX_1^\infty\rangle` … `is only a formal projection` | register :550 (B4S-08), :964 (r4 note), :621 (B4K-25) |
| G-62 | t1218-812684 | 208 | `$K_0$ exactly one eigenvalue below −1e-8 at 16 settings` (row U-A5) | register :547, :934; audit :143, :178, :234 |
| G-07 | t1218-51f576 | 387 | `- **[NUMERICAL_OBSERVATION]** All B6c values behind B6C-12 were computed with the origin-centred Robin` | register :647 (B6D-19, Kind MODEL_ASSUMPTION) |

## 4. Same-class sweep (fixed phrase list)

Phrases (literal, case-sensitive) searched in the pinned technical report: `real eigenvalues`; `rests on the non-symmetric eigensolver`; `may move between`; `rounding-level precision`; `only a formal projection`; `exactly one eigenvalue below`; and every line carrying a `[reg: B6D-19;` tag (its bold label is checked against the Kind of its primary cited entry). Also checked by task instruction: the §3.3 X3 row (pinned line 74) and the §8.1 B4s reproducibility bullet (pinned line 828).

Disclosure: while locating the six findings (before this seal) I ran this grep once and read the hit lines; the hit set is listed here so that it is fixed: lines 74, 123, 124, 126, 129, 208, 255 (`real eigenvalues` inside "zero reported positive real eigenvalues", a `dgeev` output statement of B4K-10), 387, 421, 436, 449, 676, 835, 922, 1088, plus 828. A hit outside the six findings is corrected only if a governing register note supports the correction; such a correction is labelled **post-hoc** in the report.

Expected (prior, to be re-checked): line 74 needs the same B4S-05 qualification as G-38 (audit row l.63, `B4S_CONSISTENCY_AUDIT.md`:166, NEEDS-QUALIFICATION); the other hits need no change.

## 5. Disposition vocabulary

Findings: `ACCEPTED-APPLIED` (audit proposal applied verbatim), `ACCEPTED-MODIFIED` (defect confirmed, more accurate source-grounded wording applied), `CHALLENGED` (defect not confirmed by primary sources; no edit), `STALE-NOT-FOUND` (quoted current text not present verbatim; no edit).
Sweep hits: `CORRECTED-POST-HOC` (same-class defect, corrected under a governing register note), `NO-CHANGE-CONSISTENT` (already within the governing note; no edit).

## 6. Edit rules

- Edits only on the pinned lines of §3 and the sweep hits disposed `CORRECTED-POST-HOC`, plus one dated header line in the report (after the D2 r18 header line) and one dated D1 r13 revision note in the register (before the D1 r12 note). No register claim row, status or per-entry note changes.
- No new numerals: every numeral in a corrected line must appear in the primary-source lines declared for it (table in §3; for line 74: register :543 (B4S-01), :547, :934 and audit :143, :166).
- Register Kind labels and `[reg: …]` tags unchanged except where the finding is the label itself (G-07).

## 7. Checker (`sim/lab/d2_report/r19_b4s_s4/check_r19.py`)

Single edit table `edits_r19.py` (pinned line, old fragment, new fragment, primary sources). The checker passes only if all of:
1. Exact reconstruction: reversing the declared edits yields the pinned pre-edit report and register line by line (per-line SHA-256 list stored in `pinned_line_sha256.json`), and re-applying them reproduces the current files byte for byte.
2. Every declared edit lies on an allowed pinned line {74, 123, 124, 126, 129, 208, 387}.
3. Applied fragments present; old fragments absent; header line and r13 note present once.
4. Required qualifier phrases present in each corrected line (G-35 `uncertified`; G-36 `is a hypothesis` and `not an error bound`; G-38 and line 74 `archived \`dsyev\` output` and `superseded`; G-41 `B4s's $L^2$` and `(A1)–(A3)`; G-62 `archived \`dsyev\` output`; G-07 label `**[MODEL_ASSUMPTION]**`).
5. Bold-label check: every report line whose `[reg: …]` tags are all B6D-19 carries `**[MODEL_ASSUMPTION]**`.
6. Numeral check: numerals in each corrected line (after removing `[reg:…]` tags, register IDs and `§` references; signs ignored; tokens directly after a letter, `_` or `\` ignored) all occur, as equal floats, among the numerals of its declared primary-source lines.
7. Claim-row census: each of the 297 IDs of `sim/lab/d1_register/r10_status_baseline.json` occurs exactly once and every status equals the baseline (297 of 297).
Output ends with `RESULT PASS` or `RESULT FAIL (n)`.

## 8. Negative controls (`run_r19_controls.py`, in a temporary copy; the base must PASS, every control must be REJECTED)

C01–C07 revert each of the seven corrections (G-35, G-36, G-38, G-41, G-62, G-07, line 74) in the edited report; C08 delete the qualifier `uncertified ` (G-35); C09 delete `is a hypothesis, not an observation, and ` (G-36); C10 change the status of B4S-05 to REVIEWED-SAME-PROVIDER; C11 change numeral 7.57e3 to 7.58e3 on the G-35 line; C12 edit an unlisted line (append a word to pinned line 125); C13 wrong bold label on the G-07 line (`**[DERIVATION]**`); C14 delete the report header line; C15 alter one word of the r13 register note; C16 edit a register claim cell (B4S-05 Claim); C17 insert an unsourced numeral (`9.99e-13`) into the G-38 line; C18 delete `archived \`dsyev\` output` qualifier from line 74.
Each control is also run with exact reconstruction disabled (`--diagnostics-only`) and the report states which controls the diagnostics alone reject.

## 9. Success / failure

Success: every finding disposed with a primary locator and before/after text; base PASS; all 18 controls REJECTED; 297 of 297 statuses equal; existing section checkers unmodified with before/after summary lines recorded; `make verify`, `make replay-check`, `make stage0-verify` pass. Failure: any status or claim-cell change; any unsourced numeral; any edit outside the declared lines; any control accepted or base failing; any mandatory check failing or skipped without report.
