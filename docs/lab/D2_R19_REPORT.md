# D2 r19 + D1 r13 — primary-source re-check and application of six cross-provider text-audit findings (B4s §3.6/§3.12; §4.3 B6D-19 label)

Date: 2026-12-18. Author: Claude (research-author role). Status: **UNREVIEWED** until the cross-provider review of this task. Correction only, no new computation, no status change. Revision 2 (continue_from t1218-82f25d) changes no draft text. It repeats the verification in an isolated scratch copy and closes review finding R19-R1-01 (§11). Revision 3 answers review findings R19-R2-01 to R19-R2-04 (§12). It removes the §3.3 X3 edit, so the report again differs from its pin only in the six audited units and the header. It also makes the isolation wrapper fail closed and restricts its traversal. §12 governs where it conflicts with §§4 to 11. Revision 4 (2026-12-19) answers review findings R19-R3-01 to R19-R3-04 (§13). It changes verification tooling and records only, not the drafts, the edit table, the checker or the controls. §13 governs where it conflicts with §12.

## 1. Question, success and failure conditions (fixed before any edit)

**Question.** Do the five B4s findings of audit t1218-812684 (G-35, G-36, G-38 OVERCLAIM; G-41, G-62 REGISTER-DRIFT) and the one finding of audit t1218-51f576 (G-07 REGISTER-DRIFT) hold up under an independent primary-source re-check? Once corrected, does the technical report state the B4s spectral results no more strongly than the governing register notes allow (r3 notes on B4S-04/05/14, r4 note on B4S-08), with all 297 register statuses unchanged?

**Success and failure.** These are the conditions of `.lab/TASK.json`, and they are sealed in `data/lab/d2_report/r19_b4s_s4/PREREG_R19.md` (SHA-256 `502a8034eca35dfd8f748a119a40204cb6de079e842189b1a3dd9e4381974d86`, in `PREREG_R19.sha256`).

**Seal chronology (UTC).** The first seal was `7cbaee52…813d` at 10:46:29Z. Amendment A1 was made at 10:46:42Z, **before any draft edit**: the B4S-01 locator was changed from register :541 (which is J1R-17) to :543, and the file was resealed. The amendment is disclosed inside the prereg. The draft hashes were still the pinned values `81a2d0cf…a61e` / `6fc704c7…df7f` when it was resealed. Those values equal the audit's pinned snapshot, so the audit's line numbers apply. Every fragment was nevertheless matched verbatim (`apply_r19.py` asserts uniqueness on the pinned line).

**Sweep disclosure.** While locating the findings, before the seal, I ran the fixed phrase grep once. Its hit set is frozen in PREREG §4.

## 2. Method

- **[MODEL_ASSUMPTION]** For B4s wording, the authority is the governing register per-entry notes (r3: `CLAIMS_REGISTER.md`:933–935; r4: :964) together with `research/track-b/B4k-krein-index/B4S_CONSISTENCY_AUDIT.md`. The stale r2 claim cells of B4S-04/05/14 and the pre-r4 cell of B4S-08 are not rewritten (task assumption). The audit verdicts were treated as inputs to check.
- For each finding: (i) the quoted "current text" was confirmed verbatim in the pinned draft; (ii) the defect was re-checked against the register note and audit lines named in the table; (iii) a minimal correction was applied, which may be the audit's proposal or a source-grounded rewording.
- Tooling follows the D2 r18 pattern. `sim/lab/d2_report/r19_b4s_s4/edits_r19.py` is the single edit table. `apply_r19.py` refuses unpinned inputs. `check_r19.py` does an exact reconstruction plus diagnostics (PREREG §7). `run_r19_controls.py` runs the 18 pre-registered negative controls.

## 3. Disposition table (the six findings)

Line numbers are pinned (pre-edit) report lines. Register locators are pre-edit register lines: the r13 note inserts lines near the top of the register, so after the edit the entries sit 6 lines lower.

| Finding | Report locus | Verbatim match | Independent primary-source re-check | Disposition |
|---|---|---|---|---|
| G-35 (B4S-04) | §3.6, L123 | yes | `CLAIMS_REGISTER.md`:933 (r3): "Real" is `dgeev` output at (0.30,0.1,60) and (0.30,0.05,40) without exact certification; step 3b certified a unique positive real eigenvalue of the (0.30,0.1,60) re-export, while identity with the archived matrix and the magnitude stay open; split type is certified wrong at three bracketed exports. `B4S_CONSISTENCY_AUDIT.md`:141, :233 ("'Real' is solver output at an uncertified setting"), :275–276. Step 3c (`REPORT_STEP3C.md`:12–15; register B4K-30 :626) later bracketed the positive root of the matching re-export between 5.323091e-08 and 5.432230e-08; register B4K-33 (:629) and the S3C-5 note (:1346) keep the identity of the original archive matrix unknown (MISSING-PREMISE). The draft says "both maxima are real eigenvalues", which is an OVERCLAIM. **Confirmed.** | **ACCEPTED-MODIFIED** (revised in revision 1, review R19-01). I applied the audit's qualifier and now separate the certified re-export root (step 3c bracket, B4K-30) from the unestablished identity of the unstored original matrix and its eigenvalue magnitude (B4K-33, pointer to §3.16). I did not list the fourth split-type error at (0.474,0.1,60) or the bracketed settings. D2 r18 (F16) removed that unregistered attribution from §7.4, and the three-export statement is the one the r3 note and audit :141 carry directly. |
| G-36 (B4S-14) | §3.6, L124 | yes | `CLAIMS_REGISTER.md`:935 (r3): "May move" is a hypothesis, "rounding-level precision" is not an error bound; B4k corroborates non-bit-reproducibility. Audit :142, :232 (threshold comparisons, not a forward-error bound; a flip is a HYPOTHESIS), :279. B4s `REPORT.md`:348: in the r2 pinned rerun "all verdict flags were identical". **Confirmed.** | **ACCEPTED-MODIFIED.** The wording follows audit W4a. "May move" is kept only as an explicitly labelled hypothesis inside the bullet. No new HYPOTHESIS bullet was added, because no register entry of that kind exists (audit :280). |
| G-38 (B4S-05, $l=0$) | §3.6, L126 | yes | `CLAIMS_REGISTER.md`:934 (r3): the count is archived `dsyev` output on unstored matrices; it is exact for the re-exports; the "rests on the non-symmetric eigensolver" clause is superseded for the exact targets; at (0.474,0.1,60) `dsyev` returns the wrong near-kernel sign on the re-export. Audit :143 ("13 re-exports", "12 exact targets"), :271–272. **Confirmed.** | **ACCEPTED-MODIFIED.** I omitted the near-kernel magnitude printed in the audit proposal (it is not in the register note) and point to §3.15 for the certified targets. |
| G-41 (B4S-08) | §3.6, L129 | yes | `CLAIMS_REGISTER.md`:964 (r4): step 4 replaces the formal projection by an exact form value in $\mathbf X$, $S^\infty=dQ/d\omega\rvert_{\sigma(\infty)=1}$, **under (A1)–(A3)** (B4K-25); the withdrawn $L^2$ multiplicity statement stays withdrawn (B4S-33, :575). B4K-25 (:621) is a CONDITIONAL_CONSTRUCTION. The draft's unscoped "In the continuum … only a formal projection" is drift from the r4 note. **Confirmed.** | **ACCEPTED-MODIFIED.** The line is scoped to "B4s's $L^2$ (D5a) continuum calculation", with a pointer to the conditional step-4 value. The bold label stays DERIVATION, and no B4K-25 tag is added: B4K-25 is named in the text as a pointer, so the line does not carry a mixed-kind tag set. |
| G-62 (U-A5, B4S-05) | §3.12, L208 | yes | Same as G-38. Audit :178 (U-A5: "the stored-output qualifier is missing") and :234 (R5). **Confirmed.** | **ACCEPTED-MODIFIED.** Two fragments: the statement cell carries the archived-`dsyev`-on-unstored-matrices qualifier, and the verdict cell carries the r3 caveat. The near-kernel magnitude is again omitted. |
| G-07 (B6D-19) | §4.3, L387 | yes | `CLAIMS_REGISTER.md`:647: B6D-19 is Kind **MODEL_ASSUMPTION**, and it is the line's only tag. The line states a computational boundary-condition premise. **Confirmed.** | **ACCEPTED-APPLIED.** The bold label is changed to `**[MODEL_ASSUMPTION]**`. |

No finding was CHALLENGED or STALE-NOT-FOUND.

## 4. Same-class sweep (disclosed post-hoc extension)

Phrase list as pre-registered: 'real eigenvalues', 'rests on the non-symmetric eigensolver', 'may move between', 'rounding-level precision', 'only a formal projection', 'exactly one eigenvalue below', and every line with a `[reg: B6D-19;` tag.

| Pinned line | Hit | Disposition | Ground |
|---|---|---|---|
| 74 (§3.3 X3 row) | 'exactly one eigenvalue below', 'rests on the non-symmetric eigensolver' | **DEFERRED (revision 3, R19-R2-02; was CORRECTED-POST-HOC in revisions 0 to 2)**: restored byte for byte to the pinned text; outside the task's six units | Governed by the r3 note on B4S-05 (`CLAIMS_REGISTER.md`:934). The B4k audit flags this same row as NEEDS-QUALIFICATION (`B4S_CONSISTENCY_AUDIT.md`:166, row l.63, "same overreach as l.115"). The INCONCLUSIVE verdict (B4S-01) is untouched. |
| 123, 124, 126, 129, 208, 387 | (the audited units) | see §3 | — |
| 255 (§3.16) | 'real eigenvalues' in "zero reported positive real eigenvalues" | NO-CHANGE-CONSISTENT | The line explicitly reports frozen `dgeev` output (B4K-10). It asserts no certified realness. |
| 828 (§8.1 B4s reproducibility) | (checked by task instruction) | NO-CHANGE-CONSISTENT | The line says only that the rounding-level values are not bit-reproducible across execution contexts. That is the part the r3 note (:935) keeps, and B4k corroborates it. It contains neither "may move" nor "rounding-level precision". |
| 421 | B6D-19 tag | NO-CHANGE-CONSISTENT | The label is DERIVATION. The primary cited entry is B6D-24 (DERIVATION), and B6D-19 is a premise. |
| 436, 449, 676, 835 | B6D-19 tag | NO-CHANGE-CONSISTENT | The label is already MODEL_ASSUMPTION. |
| 922 | B6D-19 tag | NO-CHANGE-CONSISTENT | The label is NUMERICAL_OBSERVATION. The primary cited entry is B6D-17 (NUMERICAL_OBSERVATION), and the B6D-19 rider is "selects neither condition". |
| 1088 | B6D-19 tag | NO-CHANGE-CONSISTENT | The label is OPEN_QUESTION. The primary cited entry is B6D-10 (OPEN_QUESTION). |

**B6D-19 commands (revision 1, review R19-03).** The pre-registered label check is defined by the tag-filtered command `grep -n '\[reg: B6D-19;' publication/2026-12/TECHNICAL_REPORT.md` on the pinned report: it returns pinned lines 387, 421, 436, 449, 676, 835, 922 and 1088, which are the rows above. The broader discovery grep `grep -n 'B6D-19' publication/2026-12/TECHNICAL_REPORT.md` additionally returns four mentions without a `[reg: B6D-19;` tag. I inspected them and left them unchanged:

| Pinned line | Mention | Disposition | Ground |
|---|---|---|---|
| 679 (§4 scope bullet) | "premises B6D-16, B6D-17, B6D-19, B6D-31 and B6D-33" | NO-CHANGE-CONSISTENT | The label is DERIVATION, the line is `[unreg: U7-2]`, and B6D-19 is cited as a premise, not as the asserted claim. |
| 765 (table row U7-2) | "rows B6D-16, B6D-17, B6D-19, B6D-31, B6D-33" in the source cell | NO-CHANGE-CONSISTENT | The label is DERIVATION (an unregistered scope derivation), and B6D-19 is listed only as a source row. |
| 789 (table row U7-21) | "does not identify a correct condition (B6D-19)" in the qualification cell | NO-CHANGE-CONSISTENT | The label is NUMERICAL_OBSERVATION and matches its tags B6D-17 and B6D-18 (both NUMERICAL_OBSERVATION). B6D-19 is cited in prose only. |
| 1014 (table row U10-13) | "a choice between the exterior conditions (B6D-19)" | NO-CHANGE-CONSISTENT | The label is OPEN_QUESTION. The line lists what is not established, and B6D-19 is cited in prose only. |

Lines 60 and 702 say "not bit-reproducible across execution contexts" (B4S-14). They contain none of the swept phrases and match the r3 note, so they were left unchanged. B4k audit row l.150 (B4S-23 open question, `B4S_CONSISTENCY_AUDIT.md`:167) is not in the phrase class and is recorded as a follow-up (§8).

## 5. Before/after text (generated from `edits_r19.py`, fragment level)

#### G-35 (pinned line 123)

Primary sources (pinned line numbers; register = `CLAIMS_REGISTER.md` before this edit): `CLAIMS_REGISTER.md`:546; `CLAIMS_REGISTER.md`:933; `CLAIMS_REGISTER.md`:626 (B4K-30); `CLAIMS_REGISTER.md`:629 (B4K-33); `CLAIMS_REGISTER.md`:1346 (S3C-5 note); `REPORT_STEP3C.md`:12–15; `B4S_CONSISTENCY_AUDIT.md`:141; `B4S_CONSISTENCY_AUDIT.md`:192; `B4S_CONSISTENCY_AUDIT.md`:233; `B4S_CONSISTENCY_AUDIT.md`:275–276

- **Before:** both maxima are real eigenvalues in the $l=0$ phase-mode zero cluster, and the margins
- **After (revision 1):** both maxima were returned by `dgeev` with zero imaginary part and lie in the $l=0$ phase-mode zero cluster, but "real" is uncertified solver output on unstored matrices at (0.30,0.1,60) and (0.30,0.05,40) (r3 audit caveat: step 3b later certified a unique positive real eigenvalue of the (0.30,0.1,60) re-export, and step 3c brackets that root on the matching re-export between 5.323091e-08 and 5.432230e-08 (B4K-30), but the identity of the re-export with the unstored original matrix, and so the magnitude of the corresponding original eigenvalue, remain unestablished (B4K-33, §3.16); at three bracketed re-exports `dgeev`'s split type is certified wrong); the margins
- *Revision-0 wording, superseded (R19-01):* "… (r3 audit caveat: step 3b later certified a unique positive real eigenvalue of the (0.30,0.1,60) re-export, while its identity with the archived matrix and the magnitude stay open; …)". It did not distinguish the unknown original archive matrix from the re-export whose positive root step 3c certified, and it sat badly next to the preceding report bullet. The new wording follows the distinction already drawn in report §3.6 line 122 and §3.16 lines 253 and 257 (pinned), and in register B4K-33 and the S3C-5 note.

#### G-36 (pinned line 124)

Primary sources (pinned line numbers; register = `CLAIMS_REGISTER.md` before this edit): `CLAIMS_REGISTER.md`:556; `CLAIMS_REGISTER.md`:935; `B4S_CONSISTENCY_AUDIT.md`:142; `B4S_CONSISTENCY_AUDIT.md`:232; `B4S_CONSISTENCY_AUDIT.md`:279–280; `REPORT.md`:348

- **Before:** The binding verdicts are not bit-reproducible: on a rerun individual verdicts may move between INCONCLUSIVE and NO RESOLVED GROWING MODE, so they carry no information beyond "no resolved growth was found at rounding-level precision".
- **After:** The rounding-level values that drive the strict refinement reading of the binding verdicts are not bit-reproducible across execution contexts (B4k corroborates this), while the documented pinned rerun left every verdict flag identical. That a rerun could move an individual verdict between INCONCLUSIVE and NO RESOLVED GROWING MODE is a hypothesis, not an observation, and "no resolved growth was found at rounding-level precision" rests on threshold comparisons and is not an error bound (r3 audit caveat).

#### G-38 (pinned line 126)

Primary sources (pinned line numbers; register = `CLAIMS_REGISTER.md` before this edit): `CLAIMS_REGISTER.md`:547; `CLAIMS_REGISTER.md`:934; `B4S_CONSISTENCY_AUDIT.md`:143; `B4S_CONSISTENCY_AUDIT.md`:193; `B4S_CONSISTENCY_AUDIT.md`:270–272

- **Before:** $K_0$ has exactly one eigenvalue below −1e-8 at all 16 $l=0$ verdict settings (most negative eigenvalue between −0.1749314 and −0.04686320); D6 does not apply to $l=0$, so the $l=0$ result rests on the non-symmetric eigensolver.
- **After:** In the archived `dsyev` output on unstored matrices, $K_0$ has exactly one eigenvalue below −1e-8 at all 16 $l=0$ verdict settings (most negative eigenvalue between −0.1749314 and −0.04686320); the count is exact for the 13 B4k re-exports, and at (0.474,0.1,60) `dsyev` returns the wrong near-kernel sign on the re-export (r3 audit caveat). D6 does not apply to $l=0$. Within B4s the $l=0$ result rested on the non-symmetric eigensolver; that clause is superseded for the certified exact target matrices by B4k (§3.15).

#### G-41 (pinned line 129)

Primary sources (pinned line numbers; register = `CLAIMS_REGISTER.md` before this edit): `CLAIMS_REGISTER.md`:550; `CLAIMS_REGISTER.md`:964; `CLAIMS_REGISTER.md`:621; `CLAIMS_REGISTER.md`:575

- **Before:** In the continuum, $\langle\Phi,\Phi+GX_1^\infty\rangle=dQ/d\omega\rvert_{\sigma(\infty)=1}$ is only a formal projection, and no continuum Jordan-chain length or multiplicity statement follows.
- **After:** In B4s's $L^2$ (D5a) continuum calculation, $\langle\Phi,\Phi+GX_1^\infty\rangle=dQ/d\omega\rvert_{\sigma(\infty)=1}$ is only a formal projection, and no continuum Jordan-chain length or multiplicity statement follows from it. B4k step 4 replaces the formal projection by an exact form value $S^\infty=dQ/d\omega\rvert_{\sigma(\infty)=1}$ in $\mathbf X$, conditional on the assumed (A1)–(A3) (r4 note; B4K-25, §3.17); the withdrawn $L^2$ multiplicity statement stays withdrawn (B4S-33).

#### G-62 (pinned line 208)

Primary sources (pinned line numbers; register = `CLAIMS_REGISTER.md` before this edit): `CLAIMS_REGISTER.md`:547; `CLAIMS_REGISTER.md`:934; `B4S_CONSISTENCY_AUDIT.md`:143; `B4S_CONSISTENCY_AUDIT.md`:178; `B4S_CONSISTENCY_AUDIT.md`:234

- **Before:** $K_0$ exactly one eigenvalue below −1e-8 at 16 settings.
- **After:** archived `dsyev` output on unstored matrices gives $K_0$ exactly one eigenvalue below −1e-8 at 16 settings.

#### G-62 (pinned line 208)

Primary sources (pinned line numbers; register = `CLAIMS_REGISTER.md` before this edit): `CLAIMS_REGISTER.md`:547; `CLAIMS_REGISTER.md`:934; `B4S_CONSISTENCY_AUDIT.md`:143; `B4S_CONSISTENCY_AUDIT.md`:178; `B4S_CONSISTENCY_AUDIT.md`:234

- **Before:** | consistent; scope: a statement about computed smallest eigenvalues of finite matrices,
- **After:** | consistent on the archived solver output; scope: a statement about computed smallest eigenvalues of finite matrices; r3 audit caveat: the $K_0$ count is exact for the B4k re-exports, and at (0.474,0.1,60) `dsyev` returns the wrong near-kernel sign on the re-export;

#### G-07 (pinned line 387)

Primary sources (pinned line numbers; register = `CLAIMS_REGISTER.md` before this edit): `CLAIMS_REGISTER.md`:647

- **Before:** - **[NUMERICAL_OBSERVATION]** All B6c values behind B6C-12
- **After:** - **[MODEL_ASSUMPTION]** All B6c values behind B6C-12

#### X3-74 (pinned line 74): NOT APPLIED since revision 3 (deferred follow-up; text kept as `edits_r19.X3_DEFERRED`)

Primary sources (pinned line numbers; register = `CLAIMS_REGISTER.md` before this edit): `CLAIMS_REGISTER.md`:543; `CLAIMS_REGISTER.md`:547; `CLAIMS_REGISTER.md`:934; `B4S_CONSISTENCY_AUDIT.md`:143; `B4S_CONSISTENCY_AUDIT.md`:166

- **Before:** $K_0$ has exactly one eigenvalue below $-10^{-8}$, so the $l=0$ result rests on the non-symmetric eigensolver.
- **After:** in the archived `dsyev` output on unstored matrices $K_0$ has exactly one eigenvalue below $-10^{-8}$ (exact for the B4k re-exports); within B4s the $l=0$ result rested on the non-symmetric eigensolver, a clause superseded for the certified exact target matrices by B4k (§3.15).

**Header notes.** One dated D2 r19 header line is added to the technical report, after the D2 r18 line (`edits_r19.HEADER_LINE`). One dated "D1 r13 revision note" is added to the register, before the D1 r12 note (`edits_r19.R13_NOTE`). That note records that both audits are text audits of report sections and change no claim cell and no status. No other register text changes. In particular, no claim row, per-entry note or Reviews / PRs cell changes.

## 6. Checks (each reproducible by the listed command)

- **[NUMERICAL_OBSERVATION]** `python3 -I sim/lab/d2_report/r19_b4s_s4/check_r19.py .` (revision 1) gives: exact reconstruction ok (drafts read as bytes without newline translation; the reversed text has the pinned whole-file SHA-256 and per-line hashes; re-applying reproduces the current bytes; no CR byte); 2 lines cite only B6D-19, both labelled MODEL_ASSUMPTION; 297 claim rows, 297 distinct IDs; **297 of 297 statuses equal to the r10 baseline**; **RESULT PASS** (`data/lab/d2_report/r19_b4s_s4/check_pass.log`).
- **[NUMERICAL_OBSERVATION]** `python3 -I sim/lab/d2_report/r19_b4s_s4/run_r19_controls.py .` (revision 1) gives: base PASS (both before and after the controls), **21 of 21 controls REJECTED**. The pre-registered C01–C18 are unchanged: C01–C07 revert each correction; C08/C09/C18 delete a qualifier; C10 status change; C11 changed numeral; C12 unlisted-line edit; C13 wrong bold label; C14/C15 header/note tampering; C16 claim-cell edit; C17 unsourced numeral. C19–C21 are disclosed post-review regression controls (PREREG_R19_REV1.md §C): C19 is a CRLF terminator on unlisted report line 5 (the reviewer's mutation), C20 is a CRLF terminator on unlisted register line 5, and C21 reinstates the revision-0 G-35 parenthetical. With exact reconstruction disabled, the diagnostics alone reject 20 of 21. The exception is again C12, which only the exact reconstruction catches (`controls.log`).
- **[NUMERICAL_OBSERVATION]** The existing section checkers and `check_register.py --brief` are unmodified. Their summary lines are identical before the edit, after revision 0 and after revision 1: all FAIL summaries are pre-existing, and R32 reports 297 of 297 (`existing_checkers_before_after.txt`).
- **[NUMERICAL_OBSERVATION]** Mandatory checks on the revision-1 working tree are recorded in §10. This is not a clean checkout: the workspace is not a git repository, so these checks ran in the sandbox snapshot.
- **Limitation of the numeral check (disclosed).** Signs are ignored, and numerals are matched as floats against all numerals of the declared source lines. A small integer therefore passes whenever it occurs anywhere on a source line. The check is meaningful for decimal values such as 7.57e3, 3.621616e-7 and 0.474, which C11 and C17 exercise.

## 7. Model-assumptions register (scope of what this task asserts)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Not assessed. This is a text-correction task. | NOT APPLICABLE | — |
| Mathematical model | B4s: discrete Dirichlet-box $l=0,1,2$ M-FLS linearization; B4k: exact-kernel target pairs, and the continuum $l=0$ count under (A1)–(A3) | `IMPOSED` (as registered) | `CLAIMS_REGISTER.md` B4S-05, B4K-25 |
| Discretization / regulator | B4s finite matrices at the 48 verdict settings | `COMPUTATIONAL` | B4S-05 |
| Boundary conditions | Dirichlet box (B4s); origin-centred vs two-centre Robin, neither selected (B6D-19) | `COMPUTATIONAL` | B4S-05; B6D-19 |
| Other numerical choices | `dgeev`/`dsyev` floating output on unstored matrices vs exact rational certification on re-exports | `COMPUTATIONAL` | r3 notes :933–935 |
| Excitation ladder | X3 ($l=0$, spectral): binding verdict INCONCLUSIVE (unchanged); this task only narrows how the finite-matrix count is attributed | as registered | B4S-01, B4S-05 |
| Result type | Wording correction; no existence, stability or construction result is added | — | — |
| Scope sentence (N3) | "These corrections concern the wording of the technical report about archived B4s finite-matrix solver outputs and one label. They say nothing new about M-FLS stability, other model classes, or the Dynamic-Space Hypothesis." Sharpened in revision 2 (§11.4); the §11.4 sentence governs. | — | — |

## 8. Negative results, open points and follow-ups

- No finding was challenged. All six defects are present in the pinned draft and are supported by the governing notes.
- The audit proposals for G-35, G-38 and G-62 print a near-kernel magnitude (−2.581e-13) and list the fourth split-type error. I did not carry either over. The magnitude is not in the r3 note, and the attribution conflicts with the D2 r18 F16 disposition. Whether the register should carry the r3-note "fourth certified split-type error at (0.474,0.1,60)" while §7.4 omits it is an **OPEN_QUESTION** for the D1 track.
- **Follow-ups, not done here:**
  - The popular article (`publication/2026-12/POPULAR_SCIENCE_ARTICLE.md`, out of scope) should be checked for the same phrase class.
  - The B4S-23 open question in the report should say that the finite-matrix count is derived (T) and certified for 12 targets (`B4S_CONSISTENCY_AUDIT.md`:167, row l.150; not in the pre-registered phrase class).
  - The stale r2 claim cells of B4S-04/05/14 remain governed by their r3 notes, and a future D1 task may decide whether to supersede them.
- Corrections are **UNREVIEWED** until the cross-provider review of this task.

## 9. Artifacts

`data/lab/d2_report/r19_b4s_s4/`: `PREREG_R19.md`, `PREREG_R19.sha256`, `PREREG_R19_REV1.md`, `PREREG_R19_REV1.sha256`, `pinned_line_sha256.json`, `check_pass.log`, `controls.log`, `existing_checkers_before_after.txt`, `SHA256SUMS.txt`. `sim/lab/d2_report/r19_b4s_s4/`: `edits_r19.py`, `apply_r19.py`, `check_r19.py`, `run_r19_controls.py`. Added in revision 2: `PREREG_R19_REV2.md` and `PREREG_R19_REV2.sha256`, `isolated_verify.log` (data), and `isolated_verify.sh` (sim). The task file names the directory `r19_s3s4`. I kept the earlier attempt's directory name `r19_b4s_s4`: both match the `r19*` scope pattern, and renaming it would break every recorded locator and both seals.

## 10. Revision 1 (response to the cross-provider review of this task)

The addendum `data/lab/d2_report/r19_b4s_s4/PREREG_R19_REV1.md` (SHA-256 `7259edae…59a3`, in `PREREG_R19_REV1.sha256`) was written and sealed at 2026-12-18T11:08:02Z, before the revision-1 draft edit. `PREREG_R19.md` and its controls C01–C18 are unchanged. As the reviewer noted, a seal on its own cannot prove when it was made. The timestamp is my record, not independent evidence.

| Review finding | Assessment | Action |
|---|---|---|
| R19-01 (major): the G-35 wording "while its identity with the archived matrix and the magnitude stay open" does not separate the unknown original matrix from the re-export whose positive root step 3c certified | **Accepted.** `REPORT_STEP3C.md`:12–15 and B4K-30 certify the bracket on the re-export. B4K-33 and the S3C-5 note keep the original matrix identity unknown. The revision-0 wording blurred this distinction. | The G-35 parenthetical is rewritten (§5). Step-3c and register locators are added to the edit table, and new required qualifiers are added. The revision-0 parenthetical is now a forbidden fragment, and control C21 tests it. Its numerals 5.323091e-08 and 5.432230e-08 pass the numeral check against B4K-30 (:626) and `REPORT_STEP3C.md`:12–15. No other draft line changed, and the register is untouched in revision 1. |
| R19-02 (major): the checker accepted a CRLF change to an unlisted line | **Accepted.** Reading with Python's default universal newlines erased the difference. | `check_r19.py` and `apply_r19.py` now read the drafts as bytes without newline translation. The checker also requires the pinned whole-file SHA-256 of the reversed text and the absence of CR bytes. Controls C19 (report) and C20 (register) add CRLF regressions, and both are REJECTED. `apply_r19.py --revise-r0` applies the revision-1 G-35 change and refuses unless the inputs are at the revision-0 hashes. |
| R19-03 (minor): the broad grep returns four more B6D-19 mentions | **Accepted.** | §4 now reports the tag-filtered command and the broad discovery grep separately, and records pinned lines 679, 765, 789 and 1014 as inspected and unchanged, with reasons. Both greps were rerun on the reconstructed pinned report. |

**Mandatory checks on the revision-1 working tree (sandbox snapshot, not a clean git checkout). [NUMERICAL_OBSERVATION]**
- `make verify`: SUMMARY 30 passed, 0 failed (exit 0).
- `make replay-check`: exit 0. REPLAY REGRESSION CHECKS 82 passed, 0 failed; boundary self-test 11/11; the deliberate self-test-fail control was detected as required.
- `make stage0-verify`: VERIFIED OK at both optimization levels, with negative controls passing (exit 0).

The toolchain was Python 3.14.8 (`/opt/homebrew/bin/python3`, first on `PATH`) and Apple clang. The reviewer reports that `make stage0-verify` fails under the system Python 3.9.6 at a `Path | None` annotation in the generator. That is a toolchain requirement of frozen code. It is not touched here and is recorded as an environment note.

## 11. Revision 2 (continue_from t1218-82f25d): response to the rejecting review

The earlier attempt (t1218-82f25d, revision 1) was rejected on one governance finding. The review judged the scientific corrections and the revision-1 checker fixes supported and reproduced all three repository checks. Following the review's requested action, revision 2 leaves every draft text, the edit table, `check_r19.py`, `run_r19_controls.py`, `apply_r19.py`, both earlier PREREG files, all controls and all thresholds unchanged.

The revision-2 plan and its success and failure conditions were sealed before any revision-2 verification run, in `data/lab/d2_report/r19_b4s_s4/PREREG_R19_REV2.md` (SHA-256 `19127483a928fa8b025ecedbc70e254d632482a442b7a7d03a48c25e15da856a`, in `PREREG_R19_REV2.sha256`, 2026-12-18T11:25:04Z). The timestamp is my own record, not independent evidence. A SHA-256 manifest of the workspace was taken before the addendum was written.

### 11.1 Open review findings and their resolution

| Review finding | Assessment | Resolution and evidence |
|---|---|---|
| **R19-R1-01** (major; the sole finding and the cause of the rejection): verification commands wrote outside `scope_paths` and outside the sanctioned scratch area | **Accepted.** In revision 0/1, the unmodified section checkers created `sim/lab/d2_report/__pycache__/`, and `make verify` / `make replay-check` built `sim/verify_regressions` and `sim/replay_f1_h1_i1_fixed_tqli` (Makefile lines 57 and 66). None of these paths is in `scope_paths`. Being gitignored, or deleting the files afterwards, does not make the writes permitted. | (a) **Disclosure for owner disposition:** the original violation happened and cannot be undone retroactively. I record it here and in the structured result, and the owner decides how to dispose of it. (b) **Repeat in isolation:** every affected verification was rerun only inside a copy under `$LAB_SCRATCH`, using the committed script `sim/lab/d2_report/r19_b4s_s4/isolated_verify.sh`. That covers the existing checkers on the pinned and current drafts, the task checker and controls, and the three make targets. All Python ran as `python3 -I -B` with `PYTHONDONTWRITEBYTECODE=1`, and the task's own scripts already set `sys.dont_write_bytecode = True` before importing `edits_r19`. Binaries were built only in the scratch copy. (c) **Mechanical write-scope evidence:** the script takes a SHA-256 manifest of every workspace file outside `data/lab/scratch/` and `.lab/` before and after the run. Result: **0 workspace files changed, added or removed during the run**, 0 bytecode files in the workspace or the copies, and 0 build products in the workspace `sim/` (`isolated_verify.log`). (d) **Residual, disclosed:** during compilation, Apple's `xcrun` tried 4 times to create a cache file in the system per-user temp directory (outside the workspace). The sandbox denied every attempt ("Operation not permitted"), so nothing was written, and compilation succeeded. I had no workspace-side setting to stop the attempt. |

There is no other open finding. The review's seven claim dispositions are "supported" (six) and "supported_with_caveats" (one: a seal cannot prove chronology). The caveat is acknowledged in §1 and §10 and above, and it cannot be removed inside this workspace.

### 11.2 The six audit findings in the task's disposition vocabulary

`PREREG_R19.md` §3 fixed the labels ACCEPTED-APPLIED / ACCEPTED-MODIFIED / CHALLENGED / STALE-NOT-FOUND before any edit, and §3 above keeps them, because the seal binds them. The task's vocabulary maps one-to-one: ACCEPTED-APPLIED → **APPLIED**, ACCEPTED-MODIFIED → **APPLIED-MODIFIED**, CHALLENGED or STALE-NOT-FOUND → **DECLINED**. Each finding has exactly one disposition. In revision 2 I re-read each primary locator myself on the current register, where line numbers are 6 higher than the pinned ones in §3. These readings, not the audit verdicts, carry the dispositions.

| Finding | Disposition | Primary locator (author's own reading, revision 2) | Label of the corrected unit |
|---|---|---|---|
| G-35 (B4S-04, §3.6) | APPLIED-MODIFIED | `CLAIMS_REGISTER.md`:939 (r3 note on B4S-04: "Real" is `dgeev` output at two uncertified settings; step 3b certified a unique positive real eigenvalue of the re-export); :632 (B4K-30, bracket on the re-export); :635 (B4K-33) and :1352 (S3C-5 note: "the original archive matrix identity is unknown"); `REPORT_STEP3C.md`:12; `data/lab/b4k/xp_verify_step3c/verdicts.csv`:6 (B4K-33, MISSING-PREMISE) | NUMERICAL_OBSERVATION, unchanged |
| G-36 (B4S-14, §3.6) | APPLIED-MODIFIED | `CLAIMS_REGISTER.md`:941 (r3 note on B4S-14: "May move" is a hypothesis; "rounding-level precision" is not an error bound) | NUMERICAL_OBSERVATION, unchanged; the "may move" content is explicitly called a hypothesis inside the bullet |
| G-38 (B4S-05 $l=0$, §3.6) | APPLIED-MODIFIED | `CLAIMS_REGISTER.md`:940 (r3 note on B4S-05: archived `dsyev` output on unstored matrices; exact for the re-exports; clause superseded; wrong near-kernel sign at (0.474,0.1,60)) | NUMERICAL_OBSERVATION, unchanged |
| G-41 (B4S-08, §3.6) | APPLIED-MODIFIED | `CLAIMS_REGISTER.md`:970 (r4 note on B4S-08: exact form value in $\mathbf X$ under (A1)–(A3), B4K-25; the $L^2$ multiplicity statement stays withdrawn, B4S-33) | DERIVATION, unchanged (B4K-25 is a pointer, not a tag) |
| G-62 (U-A5, §3.12) | APPLIED-MODIFIED | `CLAIMS_REGISTER.md`:940 (as G-38) | NUMERICAL_OBSERVATION, unchanged (label as carried at `TECHNICAL_REPORT.md`:209 current, pinned :208; wording corrected in revision 4, R19-R3-03) |
| G-07 (B6D-19, §4.3) | APPLIED | `CLAIMS_REGISTER.md`:653: the Kind cell of B6D-19 is `MODEL_ASSUMPTION`, and B6D-19 is the unit's only tag | **[MODEL_ASSUMPTION]**, which now agrees with the Kind of its sole cited entry (`TECHNICAL_REPORT.md`:388 current, pinned :387) |

### 11.3 Checks of revision 2 (all inside the isolated scratch copy; command: `sh sim/lab/d2_report/r19_b4s_s4/isolated_verify.sh` from the repository root with `LAB_SCRATCH` set; log `data/lab/d2_report/r19_b4s_s4/isolated_verify.log`)

- **[NUMERICAL_OBSERVATION]** Reversing the declared edits reconstructs both drafts at their pinned SHA-256 (`81a2d0cf…a61e`, `6fc704c7…df7f`). `SHA256SUMS.txt` from revision 1: 15 of 15 OK.
- **[NUMERICAL_OBSERVATION]** `check_r19.py`: exit 0, **RESULT PASS**, 297 of 297 statuses equal to the baseline. The output is byte-identical to `check_pass.log`.
- **[NUMERICAL_OBSERVATION]** `run_r19_controls.py`: base PASS, **21 of 21 controls REJECTED** (20 by the diagnostics alone; C12 only by exact reconstruction). The output is byte-identical to `controls.log`. No control was added or changed.
- **[NUMERICAL_OBSERVATION]** Existing section checkers and `check_register.py --brief` (unmodified; `python3 -I -B`): the summary lines on the reconstructed pinned drafts are byte-identical to the recorded "before" block, and on the current drafts to the recorded "after revision 1" block, of `existing_checkers_before_after.txt`. The pre-existing FAIL summaries are unchanged, and R32 reports 297 of 297 statuses and cell hashes.
- **[NUMERICAL_OBSERVATION]** `make verify`: SUMMARY 30 passed, 0 failed. `make replay-check`: exit 0, REPLAY REGRESSION CHECKS 82 passed, 0 failed; boundary self-test 11/11; the deliberate single-field corruption is detected as required. `make stage0-verify`: VERIFIED OK at both optimization levels, with negative controls passing. Toolchain: Python 3.14.8 (`/opt/homebrew/bin/python3`), Apple clang. The workspace is a sandbox snapshot, not a git checkout.
- **[NUMERICAL_OBSERVATION]** Write-scope census: 0 workspace files changed during the verification run, 0 bytecode files, 0 build products in workspace `sim/`. Over the whole revision, the start manifest compared with the final state differs only in the files listed in §11.5.

### 11.4 N3 scope sentence (revision 2, governing)

These are wording corrections to technical-report text about finite-matrix (archived `dgeev`/`dsyev` output on unstored B4s matrices and B4k re-exports) and finite-box (Dirichlet-box, Robin exterior condition) M-FLS results, plus one bold label. They add no result and extend nothing to continuum stability, nonlinear stability, other model classes, or the foundational Dynamic-Space Hypothesis. The R19-R1-01 resolution is a process correction and carries no scientific content.

### 11.5 Revision-2 file changes and remaining items

- Changed or added in revision 2: `docs/lab/D2_R19_REPORT.md` (header sentence, §7 pointer, §9 artifact list, this §11); `data/lab/d2_report/r19_b4s_s4/PREREG_R19_REV2.md`, `PREREG_R19_REV2.sha256`, `isolated_verify.log`, `SHA256SUMS.txt` (four new entries: the addendum, its seal, the log and the script; plus a refreshed hash of this report); `sim/lab/d2_report/r19_b4s_s4/isolated_verify.sh`. `TECHNICAL_REPORT.md` and `CLAIMS_REGISTER.md` are byte-identical to the state at revision 1.
- **OPEN_QUESTION (owner):** how to dispose of the revision-0/1 write-scope violation (R19-R1-01). This revision cannot settle it.
- The follow-ups of §8 are unchanged: article counterparts, the B4S-23 open-question wording, and the stale r2 cells of B4S-04/05/14.

## 12. Revision 3 (2026-12-18): response to the revision-2 review (R19-R2-01 to R19-R2-04)

The plan was sealed before any revision-3 change, in `data/lab/d2_report/r19_b4s_s4/PREREG_R19_REV3.md` (SHA-256 `50d7965b25dbf9f8d94b63be59a0aaea3f2bdb2d7180b3fb1872e39b537df31e`, `PREREG_R19_REV3.sha256`, 11:47:32Z; the timestamp is my own record). **Seal disclosure:** at 11:47:10Z a first seal hashed an empty file (`e3b0c442…b855`). The here-document that should have written the addendum was refused by the sandbox. I wrote the file with its content and resealed it before any other revision-3 change. The six scientific corrections (§3, §5 G-35 … G-07), their wording and their primary locators are unchanged. No register status, claim cell or existing threshold changed.

### 12.1 Review findings and resolutions

| Finding | Assessment | Resolution and evidence |
|---|---|---|
| **R19-R2-02** (major): the patch changed a seventh report unit (§3.3 X3, pinned line 74), and the checker and C07 required it | **Accepted.** The task restricts report edits to the six audited units and the header block. The X3 edit was a post-hoc extension that the task does not authorize. It stays scientifically supported (the r3 note on B4S-05; `B4S_CONSISTENCY_AUDIT.md`:166), but needs separate authorization. | **Scope correction:** `X3-74` is removed from `edits_r19.EDITS` and kept verbatim as `edits_r19.X3_DEFERRED`. `ALLOWED_LINES` = (123, 124, 126, 129, 208, 387). The report was rebuilt from the reconstructed pinned drafts with `apply_r19.py`, in scratch, and the regenerated `pinned_line_sha256.json` is byte-identical to the committed one. Pinned line 74 is restored byte for byte. `diff` against the pinned report now shows only the header insertion and pinned lines 123, 124, 126, 129, 208 and 387. The report header line and the r13 register note no longer claim an X3 edit and name it as a deferred follow-up. **Checker change (it tightens the check):** `check_r19.py` gains a fixed `TASK_UNITS` set, defined independently of the edit table, that every declared edit line must belong to. It also gains a diagnostic requiring pinned line 74 to keep its pinned hash. **Controls:** C07 is redefined as "apply the deferred X3 text to line 74", and C18 as "one-character edit on line 74". Both are REJECTED, including by the diagnostics alone. The new C22 runs a copy of the checker against an edit table that re-declares X3-74, on an X3-edited draft. Exact reconstruction then **succeeds**, yet C22 is REJECTED, solely by the two new rules (`controls.log`). So the guard discriminates against widening the edit table itself. |
| **R19-R2-01** (major): the isolation wrapper failed open | **Accepted.** The reviewer's fault injection is correct, and I reproduced it (F3 below). | `isolated_verify.sh` is rewritten. It runs with `set -eu`. Scratch setup, copying, reconstruction or a pin mismatch, and every `cd` abort with exit 3 before any build command. Before each `make`, `pwd -P` must equal the scratch copy, must not equal the source root, and must lie under `$LAB_SCRATCH/r19_iso`. SHA256SUMS, task-check, control, existing-checker, mandatory-check and manifest failures are counted, and any failure gives exit 1. New scratch-only control `isolated_verify_faultcontrol.sh` (`faultcontrol.log`): **F1**, an `rsync` stub exiting 1: wrapper exit 3, 0 `make` calls. **F2**, a real copy with a recording `make` stub exiting 2: wrapper exit 1, 3 `make` calls, all 3 in `$LAB_SCRATCH/r19_iso/cur` and 0 in the source root, and exactly the 3 make failures reported. **F3**, the revision-2 wrapper (SHA-256 `f9c4cc5d…c42f`) under the F1 stubs: exit 0 with 3 `make` calls in the mock source root, so it fails open and F1 discriminates. |
| **R19-R2-03** (minor): the revision-2 execution deviated from its sealed plan without a record | **Accepted.** | Deviation record in §12.2. The revision-2 seal is preserved unchanged. |
| **R19-R2-04** (minor): unrestricted traversal and copy, and the census overstated | **Accepted.** | The copy (`rsync`) and both `find` traversals now prune `.git/`, `.lab/`, `data/lab/scratch/`, every directory named `submissions` and every path component starting with `stage1`. The wrapper refuses to run if any `benchmarks/*/submissions` exists in the source. Benchmark inputs other than submissions are still copied, because the register checker needs them (the reviewer's 39-problem observation). The census result is now stated as **zero net file differences between the two snapshots**. It does not show that no transient write occurred. |

### 12.2 Deviation record for revision 2 (R19-R2-03)

`PREREG_R19_REV2.md` §B.2–4 and §C (sealed `19127483…856a`, unchanged) planned a different scratch path, a `write_scope_audit.txt` artifact, refreshed existing logs and an exclusive list of durable changes. In fact, revision 2:

- used `$LAB_SCRATCH/r19_iso`;
- delivered `isolated_verify.sh` and `isolated_verify.log` instead of `write_scope_audit.txt`, with the census printed at the end of the log;
- did not refresh `check_pass.log`, `controls.log` or `existing_checkers_before_after.txt`, and compared the new outputs with them byte for byte instead.

These were substitutions made during execution and were not recorded as deviations. Revision 2 therefore did not adhere literally to its sealed plan. Revision 2 also stated that "all Python ran with `python3 -I -B`". That holds for the direct invocations in the wrapper and the task scripts (`check_r19.py` and `run_r19_controls.py` started their subprocess checker with `-I` only, and in revision 3 with `-I -B`). It does not hold for `make stage0-verify`, which runs `python3` and `python3 -O` (Makefile:77–78) with neither flag. There, only `PYTHONDONTWRITEBYTECODE=1`, exported by the wrapper, suppresses bytecode, and only inside the scratch copy.

Revision 3 deviations from `PREREG_R19_REV3.md` §C:

- `existing_checkers_before_after.txt` was **not** modified. The wrapper now compares the current-draft summaries with the recorded "before" block, and they are identical (`isolated_verify.log`), so no new block is needed.
- `SHA256SUMS.txt` excludes `isolated_verify.log`, `faultcontrol.log` and this report from the wrapper's in-run check, because they are written after the run. These entries are verified only by a final `shasum -c`.

### 12.3 Checks of revision 3 (NUMERICAL_OBSERVATION; commands from the repository root with `LAB_SCRATCH` set and `PATH=/opt/homebrew/bin:$PATH`)

- `python3 -I -B sim/lab/d2_report/r19_b4s_s4/check_r19.py .`: exact reconstruction ok, both pins; 297 of 297 statuses equal to the baseline; **RESULT PASS** (`check_pass.log`).
- `python3 -I -B sim/lab/d2_report/r19_b4s_s4/run_r19_controls.py .`: base PASS before and after the controls; **22 of 22 controls REJECTED**, 20 of C01–C21 by the diagnostics alone (C12 only by exact reconstruction; C22 is run separately) (`controls.log`).
- `sh sim/lab/d2_report/r19_b4s_s4/isolated_verify.sh` (5 min 22 s): both pins reconstructed; 20 of 20 SHA256SUMS entries OK; check and controls byte-identical to the logs; the existing-checker summaries on both the pinned and the current drafts are identical to the recorded "before" block, with R32 297 of 297; **make verify**: SUMMARY 30 passed, 0 failed; **make replay-check**: 82 passed, 0 failed, boundary self-test 11/11, single-field corruption detected; **make stage0-verify**: VERIFIED OK at both optimization levels, negative controls passing; 0 bytecode files, 0 build products in workspace `sim/`, 0 net file differences; **WRAPPER RESULT: PASS**, exit 0 (`isolated_verify.log`).
- `sh sim/lab/d2_report/r19_b4s_s4/isolated_verify_faultcontrol.sh <revision-2 wrapper>`: F1, F2 and F3 PASS; **FAULTCONTROL RESULT: PASS** (`faultcontrol.log`). To reproduce F3, use the revision-2 wrapper from the earlier patch (SHA-256 `f9c4cc5d…c42f`). Without it, F3 reports SKIPPED.

### 12.4 Disposition table (unchanged by revision 3) and N3 scope

The §11.2 table remains the disposition record. G-35, G-36, G-38, G-41 and G-62 are APPLIED-MODIFIED, and G-07 is APPLIED. G-07's bold label MODEL_ASSUMPTION equals the Kind of its sole cited entry, B6D-19. The §11.4 N3 sentence governs. These are wording corrections to finite-matrix and finite-box M-FLS text in the technical report. They do not extend to continuum or nonlinear stability, to other model classes, or to the foundational Dynamic-Space Hypothesis. The scope statement is a methodological scope description, not a physical MODEL_ASSUMPTION; this corrects the label used in the revision-2 structured result. The revision-3 changes are process and scope corrections and carry no scientific content.

### 12.5 Open items

- **OPEN_QUESTION (owner):** disposition of the revision-0/1 write-scope violation (R19-R1-01). It is unchanged.
- **Follow-up, needs separate authorization:** the §3.3 X3 qualification (`edits_r19.X3_DEFERRED`), together with the §8 follow-ups.

## 13. Revision 4 (2026-12-19): response to the revision-3 review (R19-R3-01 to R19-R3-04)

The plan was sealed before any revision-4 change to the wrapper, the runner, the logs or this report. It is in `data/lab/d2_report/r19_b4s_s4/PREREG_R19_REV4.md` (SHA-256 `c72d1c555a1864fc7c31c6d0013371ecf175e80edac70f0d2abf104261bd3874`, `PREREG_R19_REV4.sha256`, 07:13:20Z; the timestamp is my own record). The earlier addenda and their seals are unchanged.

Revision 4 does not change any of the following: `TECHNICAL_REPORT.md`, `CLAIMS_REGISTER.md`, `edits_r19.py`, `apply_r19.py`, `check_r19.py`, `run_r19_controls.py`, `pinned_line_sha256.json`, `check_pass.log`, `controls.log` and the historical `existing_checkers_before_after.txt`. No register status, claim cell, threshold or acceptance criterion changed. The six scientific dispositions are unchanged. The only change to them is the classification wording of the G-62 row in §11.2 (R19-R3-03).

### 13.1 Review findings and resolutions

| Finding | Assessment | Resolution and evidence |
|---|---|---|
| **R19-R3-01** (major): the wrapper compared the snapshot's checker summaries with a historical block recorded in another snapshot (5 vs 9 `check_register` problems) | **Accepted.** I reproduced the reviewer's observation. In this snapshot `check_register.py --brief` gives `RESULT: FAIL (9 problems)` on both the pinned and the current drafts. All nine are "review records of task … are not accounted for in the mapping file", for t1217-68c357, t1217-9d71bd, t1217-a9bb50, t1217-ccc35d, t1217-d9fe6b, t1218-51f576, t1218-812684, t1218-b8f3c4 and t1218-b9a6ae. | **Reconciliation (NUMERICAL_OBSERVATION):** I made a scratch copy holding the reconstructed pinned drafts and deleted exactly the four directories `docs/research/review-records/t1218-{51f576,812684,b8f3c4,b9a6ae}`. That copy reproduces the historical "before" block **byte for byte**, including `FAIL (5 problems)`. The discrepancy therefore comes entirely from review records added to the snapshot, not from the draft edits. **New record:** `existing_checkers_snapshot_r4.txt` holds the summary block for this snapshot, the nine FAIL lines and the list of the four directories. The historical file is preserved unchanged. **Wrapper:** `isolated_verify.sh` now requires five byte comparisons: (a) pinned and current drafts give identical summaries in this snapshot, which is the regression test of the edits; (b) both give the nine recorded FAIL lines; (c) the pinned summaries equal the snapshot block; (d) a third copy (pinned drafts without the four declared directories) equals the **historical** block; (e) that copy's FAIL lines equal the recorded nine minus the four that name the declared directories. No comparison was removed: the historical block is still matched byte for byte, by (d), and (a) is a strictly same-snapshot test. |
| **R19-R3-02** (major): the census failed open on a comparison error, and the manifest pipeline lost upstream errors | **Accepted.** The reviewer's derivation is correct: `diff … \| grep -c … \|\| true` discards diff's exit status 2. | **Manifest:** the file list is written to a file. `find`, `sort`, `tr` and `xargs -0 shasum -a 256` each have their exit status checked. The number of hash lines must equal the number of listed files, and the hashed paths must equal the listed paths, in order (`cmp`). Any failure aborts with exit 3. **Comparison:** `diff` and `cmp` both run, with exit statuses captured. Both 0 means identical; both 1 means differences, and at least one `<`/`>` line is required. Any other combination, including an error or a disagreement between the tools, aborts with exit 3. **Controls** (`isolated_verify_faultcontrol.sh`; F0, F4, F5a, F5b, F6 and F3 run on restricted scratch copies of the workspace): F4, a `diff` stub exiting 2, gives exit 3, `ABORT: manifest comparison failed (diff exit 2, cmp exit 0)`, with 0 other FAIL lines. F5a and F5b, a `shasum` stub that omits `./Makefile` and exits 1 or **0**, give exit 3, `ABORT: manifest (before) failed or is incomplete`, with 0 `make` calls. F6, a `make` stub that writes a stray file into the root under test, gives exit 1, 1 net difference and `WRAPPER RESULT: FAIL (1)`. F0, the positive control under the same `make` stub with no other stub, gives exit 0 and PASS, so the F4–F6 outcomes come from the injected fault. |
| **R19-R3-03** (minor): G-62 classification read "unchanged" | **Accepted.** | §11.2 G-62 row now reads "NUMERICAL_OBSERVATION, unchanged", the label carried at `TECHNICAL_REPORT.md`:209. |
| **R19-R3-04** (minor): F3 not reproducible; absence was treated as a skip | **Accepted.** The revision-2 wrapper (SHA-256 `f9c4cc5d…c42f`) is not in this workspace or in any durable input, and I cannot reconstruct it byte for byte. The F3 PASS recorded in revision 3 (quoted in §12.3) is therefore **historical and not reproducible**, and is withdrawn as evidence. The revision-3 `faultcontrol.log` has been overwritten by the revision-4 log. | **Redefined F3 with a durable fixture:** the revision-3 wrapper, saved byte for byte before any revision-4 edit, is committed as the non-production regression fixture `sim/lab/d2_report/r19_b4s_s4/fixtures/isolated_verify_rev3_FIXTURE_fails_open.sh` (SHA-256 `e31013ed…85b0`; the runner verifies the hash). Under the F4 stubs, on a copy without the four declared record directories (so that its historical comparison holds), it exits **0** with `WRAPPER RESULT: PASS` and "0 net differences". It fails open on exactly the comparison error that the new wrapper rejects in F4. **No skip path:** if the fixture is missing or altered, the runner prints `FAULTCONTROL RESULT: INCOMPLETE` and exits 4. I confirmed both cases in a scratch copy (exit 4, "fixture missing" and "fixture altered"). |

### 13.2 Checks of revision 4 (NUMERICAL_OBSERVATION; run from the repository root with `LAB_SCRATCH` set and `PATH=/opt/homebrew/bin:$PATH`)

- `sh sim/lab/d2_report/r19_b4s_s4/isolated_verify.sh` (about 5 min; `isolated_verify.log`):
  - both pins reconstructed; 24 of 24 in-run SHA256SUMS entries OK;
  - `check_r19.py` RESULT PASS, 297 of 297 statuses, byte-identical to `check_pass.log`;
  - controls 22 of 22 REJECTED, byte-identical to `controls.log`;
  - existing checkers (a)–(e) all pass;
  - **make verify**: SUMMARY 30 passed, 0 failed. **make replay-check**: 82 passed, 0 failed; boundary self-test 11/11. **make stage0-verify**: VERIFIED OK at both optimization levels, negative controls passing;
  - 0 bytecode files, 0 build products in workspace `sim/`, 0 net differences over 1185 hashed files;
  - **WRAPPER RESULT: PASS**, exit 0.
- `sh sim/lab/d2_report/r19_b4s_s4/isolated_verify_faultcontrol.sh` (about 1.5 min; `faultcontrol.log`): F0, F1, F2, F4, F5a, F5b, F6 and F3 PASS; **FAULTCONTROL RESULT: PASS**, exit 0. F2 now reports exactly 3 FAIL lines, all `make`, because the snapshot discrepancy behind the revision-3 F2 failure is resolved by (a)–(e).
- `shasum -a 256 -c data/lab/d2_report/r19_b4s_s4/SHA256SUMS.txt`: 27 of 27 OK (final check, after this report was written).
- Toolchain: Python 3.14.8 (`/opt/homebrew/bin/python3`), Apple clang 21.0.0. The workspace is a sandbox snapshot, not a git checkout.

### 13.3 Deviations and negative results of revision 4

- **NUMERICAL_OBSERVATION (negative):** the first full run of the revised wrapper exited 1 with `WRAPPER RESULT: FAIL (2)`, on checks (b) and (e). The cause was a defect in the wrapper, not in the drafts: the outer loop variable `c` was overwritten by the loop inside `run_all`, which shares variables in `sh`, so the FAIL-line files were written under the wrong name. The checks failed closed, as designed. I renamed the variable (`cp_`) and repeated the run; the result is in §13.2.
- `SHA256SUMS.txt` was regenerated with `shasum -a 256` over its previous 23 paths plus `PREREG_R19_REV4.md`, `PREREG_R19_REV4.sha256`, `existing_checkers_snapshot_r4.txt` and the fixture, in that order. As in revision 3, the wrapper's in-run check excludes `isolated_verify.log`, `faultcontrol.log` and this report, because they are written after the run.
- F2 still runs the wrapper on the real workspace, as in revision 3 and as `PREREG_R19_REV4.md` §B.2 implies. Under the `make` stub, its only writes are inside `$LAB_SCRATCH`.
- The INCOMPLETE demonstrations (fixture missing, fixture altered) are recorded here, not in `faultcontrol.log`. Command: delete or append one byte to the fixture in the scratch copy `$LAB_SCRATCH/r19_faultcontrol/R`, then run the runner there with `LAB_SCRATCH=$LAB_SCRATCH/r19_faultcontrol/R/data/lab/scratch`. Both gave exit 4.

### 13.4 Dispositions and N3 scope (unchanged)

The §11.2 table remains the disposition record. G-35, G-36, G-38, G-41 and G-62 are APPLIED-MODIFIED, and G-07 is APPLIED. G-07's bold label MODEL_ASSUMPTION equals the Kind of B6D-19, its sole cited entry. The §11.4 N3 sentence governs. These are wording corrections to finite-matrix and finite-box M-FLS text in the technical report. They do not extend to continuum or nonlinear stability, to other model classes, or to the foundational Dynamic-Space Hypothesis. The revision-4 changes are verification-tooling corrections and carry no scientific content.

### 13.5 Open items

- **OPEN_QUESTION (owner):** disposition of the revision-0/1 write-scope violation (R19-R1-01). Unchanged.
- **OPEN_QUESTION (D1 track):** the nine review-record directories that are unaccounted for in this snapshot (`existing_checkers_snapshot_r4.txt`) are a pre-existing `check_register.py` failure, independent of this task. Mapping them is D1 register work outside this task's scope.
- **Follow-up, needs separate authorization:** the §3.3 X3 qualification (`edits_r19.X3_DEFERRED`), the article counterparts, the B4S-23 open-question wording and the stale r2 cells of B4S-04/05/14.
- **Revision-4 file changes:** `docs/lab/D2_R19_REPORT.md` (header sentence, §11.2 G-62 row, this §13); `sim/lab/d2_report/r19_b4s_s4/isolated_verify.sh`, `isolated_verify_faultcontrol.sh`, `fixtures/isolated_verify_rev3_FIXTURE_fails_open.sh` (new); `data/lab/d2_report/r19_b4s_s4/PREREG_R19_REV4.md`, `PREREG_R19_REV4.sha256`, `existing_checkers_snapshot_r4.txt` (new), `isolated_verify.log`, `faultcontrol.log`, `SHA256SUMS.txt`.
