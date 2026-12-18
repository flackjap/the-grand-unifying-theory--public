# D2 r18 + D1 r12 — primary-source re-check and correction of technical report §§3.13–3.23 and §7.4

Task t1218-b8f3c4. Author: Claude (research-author role), 2026-12-18. **UNREVIEWED.** Correction only. No new computation, no status change. **Revision 1** (same day) answers the cross-provider review of r0 (Antigravity, verdict revise; findings R18-REV-01 to -05); see "Revision 1: response to the review" below. All files were regenerated from the pinned inputs with the revised edit table.

## Question and pre-set conditions

**Question.** Which findings of the cross-provider text audit `research/track-d/D2-s3b4k-xverify-t1218-b9a6ae/VERIFICATION.md` (task t1218-b9a6ae) does an independent reading of the cited primary sources confirm? For each confirmed finding, what is the smallest correction to the draft and register?

**Success.** Every finding selected in the PREREG gets one disposition backed by a primary locator, and the applied edits stay inside §§3.13–3.23, §7.4, the header block and the register notes. All 297 statuses are unchanged, every negative control is rejected, and the three mandatory checks pass. **Failure.** An edit made before the PREREG hash, a status change, an edit out of scope, a literature locator changed without retrieval, an accepted control, or a failing mandatory check.

**Pre-registration.** `data/lab/d2_report/r18_s3b4k/PREREG_R18.md`, SHA-256 `e8fff4726ec31ef8b5f16a28d975aa20ebf943f82652ec04098f8e8f9ae73bdf` (`PREREG_R18.sha256`). It was written before any draft or register edit, and its timing is self-attested. A first here-document attempt failed with a temporary-file permission error and produced an empty file with the empty digest. That file was deleted before the real one was written. The pre-edit input hashes equal the audit's pins (report `f12637c1…`, register `9a702dbf…`, VERIFICATION.md `df401bb0…`, verdicts.csv `17f207e9…`). The audit's line IDs are therefore physical lines of the pinned report, and each finding is also located by a quoted fragment in the PREREG.

**Independence caveat (MODEL_ASSUMPTION).** I read the audit's findings before checking the sources, so this re-check is not blind. It does compensate in one respect: every disposition below rests on my own reading of the primary file, CSV row or retrieved paper, not on the audit's verdict.

## Disposition table (21 findings)

Line numbers: "L…" are lines of the pinned pre-edit report (`f12637c1…`), and "CR L…" or bare "L5xx/L6xx" register locators are lines of the pinned pre-edit register (`9a702dbf…`). In the edited register they shift by the length of the inserted r12 revision note.

| F | ID | Disposition | Primary evidence (my reading) and reason |
|---|---|---|---|
| F01 | L224 | APPLIED (report). Register: r12 superseding note on the r7 B4K-22 note (CR L1289), and an r12 pointer in the B4K-22 Reviews / PRs cell | **ESTABLISHED, retrieved this session.** BJK arXiv:1207.3764v1 TeX source `QuadraticPencil13.tex` uses `\numberwithin{equation}{section}`. The numbered equations of §3 are, in order, `e:h1`…`e:h5a` (3.1–3.6), `e:h6` (3.7, reduced problem $\Pi\mathcal J\Pi\cdot\Pi\mathcal L\Pi\cdot\Pi w=\lambda\Pi w$), `e:kindex` (3.8, definition $k_i^-(\lambda)=n(-\lambda\mathcal P_2'(\lambda)|_{E_\lambda})$), `e:h9` (3.9, $k_r+k_c+k_i^-=n(\Pi\mathcal L\Pi)$ for (3.7)), `e:h7` (3.10) and `e:h8` (3.11). So (3.9) is the count, not (3.8). "BJK's printed pencil form (3.8)" later in L224 remains correct. The Lin–Zeng locators are unchanged because Lin–Zeng was not retrieved here. |
| F02 | L249 | APPLIED (report). Register: r12 superseding note for B4K-08 (Claim cell CR L586 left as the bound earlier record), and an r12 pointer in the B4K-08 Reviews / PRs cell | **NUMERICAL_OBSERVATION (CSV read).** `data/lab/b4k/step3/bracket.csv`, col `lam_hi`: row setting=2 has 5.630136e-08 and row setting=3 has 3.738387e-08. The printed 5.630 and 3.738 lie inside the certified intervals. Outward rounding gives 5.631 and 3.739. Rows 1 and 4 (5.627226/5.740731, 5.291076/5.398761) are contained by [5.627,5.741] and [5.291,5.399], and all four lower ends are ≤ `lam_lo`. `REPORT_STEP3.md:19–20` prints the same inward values, and it is a frozen source, not edited. |
| F03 | L277 | APPLIED-MODIFIED | `REPORT_STEP5.md:191–192,197` (C1, C2, C7: DER properties of continuum Dirichlet-ball forms; register B4K-36 L626, B4K-40 L630) contradict "Nothing about the continuum is proven". `REPORT_STEP4.md:18–20` and B4K-25 (L615) show that the identity needs (A1)–(A3) and that (A4) enters only for the zero conclusion. I made a smaller edit than the audit proposed: "No continuum count is proven", "count identity … (A1)–(A3), its zero-count corollary also on (A4)". The tags are unchanged. |
| F04 | L278 | APPLIED-MODIFIED | B4K-01 (Theorem T, report L222) concerns any finite real gyroscopic pencil, not the $l=0$ sector, so "every B4k entry concerns the $l=0$ sector" is literally too broad. I inserted "about the M-FLS model" and did not restructure the sentence. |
| F05 | L296 | DECLINED | The audit proposes keeping the row editorial. I found no primary mismatch, so no edit is needed. |
| F06 | L301 | APPLIED-MODIFIED | `dgeev` is also the source of the frozen moduli compared with certified brackets: B4K-31 (CR L621) and `bracket.csv` col `dgeev_mag`. "only" was therefore inaccurate. Instead of deleting it, I named the second use and added the tags B4K-07 and B4K-31. |
| F07 | L303 | DECLINED | Editorial pointer row. No primary mismatch, and the proposal keeps it editorial. |
| F08 | L304 | APPLIED | B4K-29 (L619), B4K-30 (L620) and B4K-08 give certified brackets, not point values. "exact eigenvalue locations" was changed to "certified eigenvalue brackets", with the tags B4K-29 and B4K-30 added. |
| F09 | L305 | DECLINED | Internal pointer. No primary mismatch. |
| F10 | L309 | APPLIED-MODIFIED | The sentence cites the scope cell of B4K-25 (L615), which reads "under (A1)–(A3), and (A4) for the zero count". The draft's "(A1)–(A4)" misstated it. I rewrote only that clause. Splitting the step-5 reductions clause by clause, as the audit proposed, was not needed for faithfulness. |
| F11 | L315 | DECLINED | Eligibility inventory. No primary claim is involved. |
| F12 | L316 | DECLINED | Eligibility inventory. Its content ("The N3 scope sentence of §3.21") is still accurate after F10. |
| F13 | L317 | APPLIED-MODIFIED | Same defect as F04 in the inventory wording. I inserted "M-FLS entries". |
| F14 | L318 | DECLINED | PRIMARY-UNRESOLVED: no register source exists for the drafting history. Adding a provenance link would create new editorial content, and the row asserts nothing scientific. |
| F15 | L694 | APPLIED | The Claim cell of B4K-08 (CR L586), the only cited tag, contains no attribution. `REPORT_STEP3.md:174` does attribute, but the register did not carry that attribution over. I deleted the attribution clause. The draft does not adjudicate the attribution. |
| F16 | L695 | APPLIED | The Claim cell of B4K-11 (CR L589) stops at the retained FAIL. The attribution in `REPORT_STEP3B.md:15` is not registered, so I deleted the clause. The factor 1.978 matches the Claim cell verbatim and is kept. It is `dgeev_mag`/`pred_mag` (1.223930e-07/6.187740e-08) in `data/lab/b4k/step3b/bracket.csv` row 1, as that row's `statement` column prints; it is not the ratio to the bracket end points. |
| F17 | L696 | APPLIED-MODIFIED | The single [NUMERICAL_OBSERVATION] label covered the tally (B4K-10, L588) and the proved count discrepancy, which S3C-4/S3C-8 (L1339, L1343) classify as a DERIVATION. I split the bullet: the tally keeps NUMERICAL_OBSERVATION with B4K-10, and the discrepancy becomes **[DERIVATION]** with the S3C-4 premises and the tags B4K-10, B4K-29, B4K-32 and B4K-19 (revision 1 keeps B4K-10 on this bullet too, R18-REV-04: its premise "`dgeev` reports none" and the unchanged tally are B4K-10's, as in §3.16 L255). The conditional attribution wording and the counted FAIL are unchanged. |
| F18 | L697 | APPLIED | B4K-15 (L593) begins "Premises: those of Theorem T". `REPORT.md:81` (Lemma 5) requires (F), (S), (Ker) and (C). `REPORT.md:23` describes the nonsingular floating matrix, to which the lemma does not apply. I added the premise prefix. |
| F19 | L699 | APPLIED | B4K-12 (L590) says INDEX-ZERO-PROVEN "means only that the finite-matrix count … is zero for the exact-kernel, symmetry-restored target pairs". That restriction is now inserted in place. Both minK readings stay visible. |
| F20 | L700 | APPLIED-MODIFIED | In `B4s REPORT.md:347–348` the rounding-level columns differed between runs while "all verdict flags were identical". Register B4S-14 (L550) speaks of the rounding-level values, and note L929 calls "may move" a hypothesis. I used the register's wording: "the rounding-level values that drive their strict reading are not bit-reproducible across execution contexts". `B4s REPORT.md:351` uses the stronger wording, and it is a frozen source. |
| F21 | L701 | APPLIED | `B4s REPORT.md:229–230,247,532` and B4S-09 (L545, "Under premises P1–P2") show that D7c needs both P1 and P2. I added "the background premise P1 and". |

Totals: APPLIED 8 (F01, F02, F08, F15, F16, F18, F19, F21), APPLIED-MODIFIED 7 (F03, F04, F06, F10, F13, F17, F20) and DECLINED 6 (F05, F07, F09, F11, F12, F14), for 21 findings. The report receives 18 fragment edits plus 1 header line (r0 had 19; the edit that moved the B4K-10 tag off the DERIVATION bullet is withdrawn). The register receives 2 dated r12 notes (F01, F02), 1 draft-alignment note and 2 r12 pointers appended to the Reviews / PRs cells of B4K-08 and B4K-22. Two items were observed but not selected, and neither was edited. One is VERIFICATION.md's note on L252, where the inner sign from xp-verify-step3c closes the inward lower end. The other is its F4: pin Lin–Zeng to v4. That would need a retrieval I did not make, so the F4 status is DECLINED-PENDING-RETRIEVAL if it is ever selected.

**Register-cell convention (revision 1, corrected; NUMERICAL_OBSERVATION from discriminating checker runs, `section3_b4k_checker_before_after.txt`).** The r0 text said that R23 and R32 bind both the B4K-08 Claim cell and the r7 note on B4K-22. That was wrong for the r7 note (R18-REV-01), and I withdraw it. What the runs show: `sim/lab/d1_register/check_register.py` R23 and R32 hash the Claim, Kind, Scope and Source cells of the claim-table rows only. Replacing the two B4K-08 upper end points in its Claim cell in memory (`--r11-reg-replace`) raises the problem count from 5 to 14 (+9: 2 unmapped numeric tokens, 2 stale value specs, and R14, R17, R19, R23, R32). Replacing "BJK (3.8) counts" by "(3.9)" in the r7 note adds no problem (5 → 5), and neither does appending an r12 pointer to the B4K-08 Reviews / PRs cell (5 → 5). So the B4K-08 Claim cell is checker-bound, and I may not remove those failures by editing checkers, which is why its correction is a dated r12 superseding note. The r7 note is not bound by any check. I leave it unedited by choice, under the register's convention that dated per-entry notes are superseded, not rewritten, so that the r7 record still shows what r7 said. The reviewer offered this option. Following the r7, r8 and r10 pointer convention, both rows now carry an r12 pointer in their unbound Reviews / PRs cell, so the main claim table no longer leaves the uncertified inward B4K-08 end points unflagged. After the edits, R23 reports 283/283 and R32 reports 297/297.

## Before/after (every changed line; line numbers are pinned pre-edit lines)

| Pinned line | Before (fragment) | After (fragment) |
|---|---|---|
| header (new line after 14) | — | "> **D2 r18 with D1 r12 corrections (…2026-12-18; author: Claude…), correction only, no status change, UNREVIEWED.** …" |
| 224 | "BJK (3.8) counts the reduced problem (3.7)" | "BJK (3.9) counts the reduced problem (3.7)" |
| 249 | "[5.518,5.630], [3.664,3.738]" | "[5.518,5.631], [3.664,3.739]" |
| 277 | "Nothing about the continuum is proven: …" / "count stays conditional on (A1)–(A4) (B4K-25, B4K-26)." | "No continuum count is proven: …" / "count identity stays conditional on (A1)–(A3), its zero-count corollary also on (A4) (B4K-25, B4K-26)." |
| 278 | "every B4k entry concerns the $l=0$ sector" | "every B4k entry about the M-FLS model concerns the $l=0$ sector" |
| 301 | "`dgeev` only for the floating-pair rule (a). \| … [unreg: U3K-1]" | "`dgeev` for the floating-pair rule (a) and for the frozen moduli compared with the certified brackets. \| … [reg: B4K-07 …] [reg: B4K-31 …] [unreg: U3K-1]" |
| 304 | "exact eigenvalue locations" (tags B4K-12, 22, 25) | "certified eigenvalue brackets" (+ [reg: B4K-29 …] [reg: B4K-30 …]) |
| 309 | "the continuum statements hold only under (A1)–(A4) in the energy space $\mathbf X$ and are linear spectral statements" | "the continuum count holds only under (A1)–(A3), its zero-count corollary also under (A4), in the energy space $\mathbf X$, and both are linear spectral statements" |
| 317 | "B4k concerns the $l=0$ sector only" | "B4k's M-FLS entries concern the $l=0$ sector only" |
| 694 | "…remain counted, and the three N=399 FAILs are attributed to the `dgeev` split type, not to the exact pair." | "…remain counted." |
| 695 | "…by pre-registration, and at (0.474,0.1,60) the FAIL is attributed to the `dgeev` split type, not to the exact pair." | "…by pre-registration." |
| 696 | one [NUMERICAL_OBSERVATION] bullet: "…5 FAIL, 3 PASS. D2 r7 update, corrected in D1 r10: …" with tags B4K-10, 29, 32, 19 | two bullets: "…5 FAIL, 3 PASS. [reg: B4K-10 …]" and "- **[DERIVATION]** D2 r7 update, corrected in D1 r10 (premises those of the step-3c correction S3C-4): …" with tags B4K-10, 29, 32, 19 (revision 1: B4K-10 kept, R18-REV-04) |
| 697 | "Negative result: the generalized kernel" | "Negative result, under the finite real pencil premises of Theorem T (§3.13): the generalized kernel" |
| 699 | "15 are INDEX-ZERO-PROVEN, 1 is UNCERTIFIED" | "15 are INDEX-ZERO-PROVEN (a zero finite-matrix count for the exact-kernel, symmetry-restored target pairs only), 1 is UNCERTIFIED" |
| 700 | "and the binding verdicts are not bit-reproducible." | "and the rounding-level values that drive their strict reading are not bit-reproducible across execution contexts." |
| 701 | "which rests on the unverified function-space premise P2" | "which rests on the background premise P1 and the unverified function-space premise P2" |
| Register (inserted before "## D1 r11 revision note") | — | "## D1 r12 revision note (…2026-12-18…; UNREVIEWED)", 2 paragraphs |
| Register (appended at end) | — | "### Per-entry notes, r12: …" with rows r12/B4K-08, r12/B4K-22, r12/drafts |
| Register, claim row B4K-08 (pinned CR L586), Reviews / PRs cell only | "PN-B4K-R3 · r3 map" | "PN-B4K-R3 · r3 map · r12 note: printed bracket upper end points superseded by outward-rounded ones, see r12/B4K-08 (no status change)" |
| Register, claim row B4K-22 (pinned CR L612), Reviews / PRs cell only | "PN-B4K-R4 · r4 map · r7 note: … $\mathbf D=S/\lVert\Phi\rVert^2$" | "… $\mathbf D=S/\lVert\Phi\rVert^2$ · r12 note: BJK count locator in the r7 note superseded, (3.9) not (3.8), see r12/B4K-22 (no status change)" |

Apart from the two Reviews / PRs pointers, no pinned register line is changed or deleted. Since revision 1, `check_r18.py` verifies this exactly. It reverses the declared edits, requires the result to equal the pinned line hashes line for line, and requires re-application to reproduce both files byte for byte. The exact edit table is `sim/lab/d2_report/r18_s3b4k/edits_r18.py`, applied by `apply_r18.py`, which refuses to run unless the inputs are at the pinned hashes.

## Checks and controls

- **NUMERICAL_OBSERVATION.** `python3 -I sim/lab/d2_report/r18_s3b4k/check_r18.py` gives `exact reconstruction: ok`, `claim rows: 297 rows, 297 distinct IDs`, `statuses equal to baseline: 297 of 297` and `RESULT PASS` (`data/lab/d2_report/r18_s3b4k/check_pass.log`). The baseline is `sim/lab/d1_register/r10_status_baseline.json`, and the pinned pre-edit register also matches it at 297/297.
- **NUMERICAL_OBSERVATION.** `python3 -I sim/lab/d2_report/r18_s3b4k/run_r18_controls.py "$LAB_SCRATCH/r1/ctl"` gives an unmutated base PASS and all 21 controls REJECTED. C1 to C11 are the r0 controls: report end point reverted, inward end point in the r12 note, Theorem T prefix dropped, status promotion, r12 note row deleted, BJK locator reverted, attribution reintroduced, P1 dropped, edit in §7.5, header record removed, pinned Claim cell edited. Revision 1 adds C12 to C21:
  - C12 to C14 are the review's A2, A3 and A1: a duplicate promoted B4K-15 row, the r12/B4K-22 locator reverted to (3.8), and an inward lower end 5.627→5.628.
  - C15 and C16 remove or alter an r12 Reviews / PRs pointer.
  - C17 edits the unbound r7 B4K-22 note.
  - C18 drops the B4K-10 tag from the §7.4 DERIVATION bullet.
  - C19 edits the Section 4 begin marker (pinned L333).
  - C20 reintroduces the withdrawn R23/R32 sentence.
  - C21 inserts an undeclared claim row B4K-99.

  For each control the log also records whether the diagnostics alone, with the exact reconstruction skipped, would reject it. They reject 16 of 21, including A2 and A3, through the claim-row census and the r12/B4K-22 locator assertion. C9, C11, C17, C19 and C20 are caught only by the exact reconstruction. Log: `controls.log`. These controls are known substitutions, so they test the checker's accounting, not blind detection.
- **NUMERICAL_OBSERVATION.** The existing section checker `check_section3_b4k.py` and its value map were left unchanged. It gave `RESULT FAIL (17 failing checks; rules: N,S)` before and `RESULT FAIL (19 failing checks; rules: N,S)` after. The new N failures are the corrected numerals 5.631, 3.739 and 3.9, which its frozen value map does not trace. `check_register.py` reports `RESULT: FAIL (5 problems)` both before and after: the same 5 pre-existing review-mapping problems. See `section3_b4k_checker_before_after.txt`.
- **NUMERICAL_OBSERVATION, mandatory checks** (re-run for revision 1 with the same results). The binaries were built from copies of `Makefile` and the sources in the scratch area and run from the snapshot root. Results: `SUMMARY: 30 passed, 0 failed` (verify); `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`, `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`, `--self-test-fail` exit 1 as required (replay-check); stage0-verify: VERIFIED OK, both optimization levels.

## N3 scope sentence

**DERIVATION (scope).** These corrections concern the wording of two report blocks and two register notes. They cover the named finite B4s/B4k matrices, synthetic pencils, and the stated conditional continuum settings in the energy space $\mathbf X$. No B4k finite-matrix or conditional-continuum wording is extended here to continuum stability, nonlinear stability, other model classes or the foundational Dynamic-Space Hypothesis. A corrected wording defect is a fault of the text, not a result about the hypothesis.

## Model-assumptions register

No model is introduced or assessed. The audited text's own register (§3.20) is unchanged except that the "Other numerical choices" and "Result type" rows (F06, F08) now match their tags. The layer entries in VERIFICATION.md's model-assumptions table still apply as recorded there.

## Follow-ups (article not edited)

`publication/2026-12/POPULAR_SCIENCE_ARTICLE.md` was searched for the corrected wordings (5.630, 3.738, "(3.8)", "Nothing about the continuum", "bit-reproducible", "exact eigenvalue locations", split-type attribution, P2) and none was found. None of those strings was found. Revision 1 adds two paraphrases that the reviewer found by a full read (R18-REV-05). I confirmed both by reading the lines, and both are listed here as optional follow-ups for the article's own task. The article is not edited.

- `POPULAR_SCIENCE_ARTICLE.md:53`: "the eigenvalue located exactly on a rebuilt matrix not shown to be identical". This is close to the "exact eigenvalue locations" wording corrected by F08 (certified brackets, not point values). It is qualified in the same sentence by the ratio 2.43–2.48, and `sim/lab/d1_register/check_register.py:1996` requires it verbatim. Changing it therefore needs an article and register-tooling task.
- `POPULAR_SCIENCE_ARTICLE.md:79`: "A count of zero still allows a disturbance that grows linearly in time [reg-unrev: B4K-15]". This is the article counterpart of F18. It does not state the Theorem T premises, although the preceding sentences scope it to the project's finite matrices. A premise qualifier would match the corrected §7.4 bullet.

No other article sentence repeating a corrected wording was found. The full read was the reviewer's, and my check covered only these two lines.

Other follow-ups:

1. The frozen value map of `check_section3_b4k.py` still holds 5.630, 3.738 and the (3.8) locator. Updating it is an owner or D2 tooling decision and was not done here.
2. `REPORT_STEP3.md:19–20`, `REPORT_STEP3.md:174`, `REPORT_STEP3B.md:15` and `B4s REPORT.md:351` are frozen sources that keep the inward endpoints or the stronger wording.
3. The Lin–Zeng version pin (audit F4) is pending retrieval.
4. The header line 4 phrase "exact eigenvalue brackets" is accurate and was not changed.

## Revision 1: response to the review

| Review finding | Response | Where |
|---|---|---|
| R18-REV-01 (major): the false claim that R23/R32 bind the r7 B4K-22 note, and no r12 pointers in the Reviews / PRs cells | **Fixed.** I reproduced the reviewer's discriminating runs: B4K-08 Claim cell 5 → 14 problems, r7 note 5 → 5, Reviews / PRs pointer 5 → 5. The statement is withdrawn and corrected in the r12 revision note and above. The r7 note stays unedited as an archival record by stated convention, not because a check requires it. r12 pointers are added to the Reviews / PRs cells of B4K-08 and B4K-22. | `edits_r18.py` (`R12_NOTE`, `POINTERS`); register r12 note and rows B4K-08, B4K-22 |
| R18-REV-02 (major): `check_r18.py` accepted A2 (a duplicate promoted row) and A3 (the r12 locator reverted) | **Fixed.** I added an exact reverse-and-reapply check against the pinned line hashes for both files, a claim-row census (each of the 297 baseline IDs exactly once, no extra row), an assertion on the r12/B4K-22 Replacement locator, and pointer checks. A2, A3 and A1 are now controls C12–C14, all rejected, and A2 and A3 are rejected by the diagnostics alone as well. | `check_r18.py`, `run_r18_controls.py`, `controls.log` |
| R18-REV-03 (minor): ALLOWED reached L333 | **Fixed.** ALLOWED is now (220, 331), the §3.23 end marker. No edit had touched L332–333. Control C19 shows that an edit to L333 is rejected. | `edits_r18.py:14` |
| R18-REV-04 (minor): B4K-10 tag dropped from the split DERIVATION bullet | **Fixed (APPLIED).** I confirmed against report §3.16 L255, which lists B4K-10 as a premise ("zero reported positive real eigenvalues"), and against VERIFICATION.md:59 ("citing B4K-10, 29 and 32"). The r0 edit that removed the tag is withdrawn, so the tag stays on both bullets. Control C18 is rejected. | report §7.4; `edits_r18.py` F17 |
| R18-REV-05 (suggestion) | **Applied.** I noted that the disposition table cites pre-edit line numbers, added the F16 note on the 1.978 ratio and recorded the two article paraphrases as follow-ups. | this file |

## Open questions

- OPEN_QUESTION: does the owner want a blind re-audit (audit F1)? This task does not settle it.
- OPEN_QUESTION: should corrected Claim cells, B4K-08 in particular, eventually replace the superseding note? That would require a baseline-update decision for R23/R32.
- `OD-005` (minK wording) and `OD-010` stay open. Both minK readings (4/15, 15/15) remain visible.
