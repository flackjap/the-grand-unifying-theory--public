# D3 r2 report: staleness audit and correction of the popular-science article's two-body and finite-matrix passages (2026-12-14)

Author: Claude (research-author role). Status: UNREVIEWED. The planned review is a fresh-session same-provider review only. The article's cross-provider read stays deferred under the open OD-008/OD-009. This task adds no computation, derivation or literature claim. It only aligns existing draft text with register entries that already exist.

## 1. Pre-registration (written before any article edit)

**Inputs at the start of the task (2026-12-14, 08:00 CET).**

| File | SHA-256 |
|---|---|
| `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md` (D3 r1, unedited) | `bea96daf221628161d2cf51b424dff8f1a2b2b88c6bf817862ad28ecc7b8d54b` |
| `publication/2026-12/CLAIMS_REGISTER.md` (live, read only) | `da60321bada86fd23452d219f189af3a2eabb14aecc8a323de10866ffe3069ec` |
| `sim/lab/d3_article/run_controls.py` (before) | `e0539e18fe701eda42f6180c03b025327a56f1ad5ae92d7dc2b023e9dfcc9bec` |
| `sim/lab/d3_article/untagged_allowlist.txt` (before) | `6a2ce5a05c4d269c799d5f3cec52537c67b10b5b0a7eac70d3f01abd81eb814c` |

The unedited article passes the checker against the live register (exit 0, 4,566 body words, 52 controls in `controls.txt`).

**Question.** Which article sentences are contradicted, or made misleadingly incomplete, by B6D-21 … B6D-37 and B4K-29 … B4K-44? Once those sentences are corrected, does the article state the current register faithfully, with correct status tags and N3 scope?

**Selection rule (in-scope sentences).** Sentences are the checker's own sentences: `split_sentences` of `sim/lab/d3_article/check_article.py`, applied line by line to the body. The title, headings, editorial lines and HTML comments are excluded. A sentence is in scope if
- (R1) one of its `reg`, `reg-unrev` or `withdrawn` tags cites any B6C-, B6D-, B4K- or B4S- entry; or
- (R2) it cites none of these but describes two-body bounds, exterior or boundary conditions, or the finite-matrix count. R2 candidates are found by a keyword screen (two-body, two lumps, two-centre, origin-centred, bound(s), exterior, boundary, finite matrix, count, Newton, force, box). Each candidate is then judged by hand. The ones that only share a keyword are listed with the reason they are out of scope.

The enumeration is mechanical: `python3 -I data/lab/d3_article/enumerate_in_scope.py`. Its output on the unedited article is committed as `data/lab/d3_article/in_scope_pre.txt`.

**Classification rubric.** Each in-scope sentence is judged against the register as it stands. Every entry is read with its kind, scope cell, status and per-entry notes, including the r6 notes on B6C-12, B6D-16, B6D-17, B4K-12, B4K-26, B4K-27 and B4S-03. Particular attention goes to B6D-21 … B6D-37 and B4K-29 … B4K-44.
- **CURRENT**: true as stated, and no registered later result changes how a reader would read it.
- **STALE-INCOMPLETE**: true, but it omits a registered later result that changes how a reader would read it. Examples: a finite-grid verdict worded as if it were the outcome, or a failure whose cause the register now attributes to a floating-point routine.
- **STALE-CONTRADICTED**: a registered entry contradicts it.
- **SCOPE-OVERREACH**: broader than the scope cell of the entry it cites, or attributing to an entry content that the entry does not contain.

**Action rule.** CURRENT gets *keep*. Each of the other three gets *rewrite* or *delete*. A rewrite may extend a sentence into two or more sentences when the added register content is needed to remove the staleness, and every resulting sentence must cite the entry that justifies it. Sentences classified CURRENT are not touched. Tag rules: `[reg: …]` only for REVIEWED entries. `[reg-unrev: …]` followed by the visible marker for UNREVIEWED entries. No reg-unrev tag in a headline zone. No new number unless it appears in a cited entry. Every sentence citing B6C-12 keeps "origin-centred Robin".

**Controls rule.** `run_controls.py` changes only where a control's anchor string lies inside a rewritten sentence. The control is then re-anchored to the rewritten sentence, which must have the same property, and it must still be REJECTED with the same expected-failure string. No control is removed or weakened.

**Success.** All task success criteria hold. In particular, after the edit no sentence presents the two-centre FAIL or the boundary sensitivity as a limit result, or presents $|X_3-1|\le1.9\%$ as failing or holding in the joint limit. The article states the UNDECIDED joint-limit verdict at $R_0=24$ (B6D-31, reg-unrev) and the condition dependence of the origin-centred failures (B6D-24, reg). The checker passes with 3,000–5,000 body words, and all controls are rejected.
**Failure.** Any task failure criterion, or a check that does not pass.

*(Everything below §1 was written after the article edit.)*

## 2. Enumeration (procedure and count)

`python3 -I data/lab/d3_article/enumerate_in_scope.py` on the unedited article (sha256 `bea96daf…8d54b`) gives **70 R1 sentences and 6 R2 keyword candidates** (`data/lab/d3_article/in_scope_pre.txt`). Two of the R2 candidates describe the topics and are in scope (rows 15 and 19). The other four only share a keyword and are out of scope:
- L61 "If matter is a disturbance of a shared structure, two lumps should feel each other through it": owner intuition (`PROVENANCE`). It states no bound, condition or count.
- L63 "How close to Newton's inverse-square law is that force?": a question with no proposition (allowlisted).
- L75 "The most mathematical part of the work concerns a counting rule.": a transition that states no count result (allowlisted).
- L101, the J1 lattice-review sentence: about lattice classes, matched only on "bound".

**In-scope total: 72 sentences.** The same command on the edited article gives 77 R1 sentences and the same 6 R2 candidates (`data/lab/d3_article/in_scope_post.txt`). The 7 additional sentences are the extensions of the rewrites in §4 (rows 29: +3, 43: +1, 58: +2, 72: +1).

## 3. Audit table (unedited article; line numbers are unchanged by the edit)

Statuses are those of the live register: CROSS = REVIEWED-CROSS-PROVIDER, SAME = REVIEWED-SAME-PROVIDER, UNREV = UNREVIEWED. "r6 note" means the register's per-entry note added by D1 r6. Sentences are identified by their opening words. Rows sharing a classification and justification are grouped (for example 4–8), with every sentence named.

| # | Line | Sentence (opening) | Cited | Class | Justifying entry: quote | Action |
|---|---|---|---|---|---|---|
| 1 | 6 | "In the one model studied most closely, a pre-registered test…" | B4S-01 | CURRENT | No entry in B6D-21…37 or B4K-29…44 changes a B4S verdict. B4K-33: "The B4S-03 verdict is not affected" | keep |
| 2 | 6 | "Even a clean result from that kind of test…" | B4S-13 | CURRENT | as row 1 | keep |
| 3 | 6 | "Its main mathematical statement was a counting theorem…" | B4K-01 | CURRENT | B4K-29…44 make no statement on Theorem T's scope or novelty | keep |
| 4–8 | 53 | "The project therefore ran…"; "Four frequencies…"; "Under the decision rule…"; "A strict reading…"; "No cell met…" | B4S-01, B4S-02 | CURRENT | as row 1 | keep |
| 9 | 53 | "Over the 48 settings used for the verdicts, the largest computed growth rate … about 1.3 × 10⁻⁷…" | B4S-03 (CROSS) | STALE-INCOMPLETE | B4K-33 (SAME): "is a `dgeev` value … a factor 2.43–2.48 above the unique positive real eigenvalue certified there (B4K-30), so it is not the size of that eigenvalue … The B4S-03 verdict is not affected"; B4S-03 r6 note: "Magnitude caveat" | rewrite |
| 10–13 | 55 | "Even a clean result there…"; "The absence of growing modes…"; "A time-domain run…"; "A companion control…" | B4S-13, B4S-10, B4S-11 | CURRENT | as row 1 | keep |
| 14 | 61 | "In this model's two-body computations they attract each other…" | B6C-02 | CURRENT | B6D-15: $F_{\rm corr}/F_N$ within 1% under the two-centre condition too; no later entry changes the sign | keep |
| 15 | 61 | (R2) "The interaction energy and the force … boundary treatment are constructed by hand" | B6-05 | CURRENT | B6D-19: "both COMPUTATIONAL exterior boundary conditions", consistent with "constructed by hand" | keep |
| 16–17 | 63 | "A carefully specified test computed the force…"; "No true static two-body solution exists…" | B6C-14 | CURRENT | no later entry touches the premise | keep |
| 18 | 63 | "Under further conditions (…) … three bounds held at every sampled point…" | B6C-12 (SAME) | STALE-INCOMPLETE | B6C-12 r6 note: "Cite B6C-12 as a finite-grid statement with the origin-centred condition, plus 'undecided in the joint limit at $R_0=24$'"; B6D-31 (UNREV): "neither shown to hold nor shown to fail, under either exterior condition" | rewrite |
| 19 | 63 | (R2) "The register records this three-bound result as a conditional construction" | PROVENANCE | CURRENT | B6C-12 r6 note: "Kind and status unchanged" | keep |
| 20 | 63 | "With the origin-centred Robin condition, the historical statement … fails its 2% test for some smaller boxes" | B6C-12 | STALE-INCOMPLETE | B6D-24 (CROSS): "the six-grid (b)/(c) failures (B6D-06) **depend on the computational exterior condition**. They are present under the origin-centred and absent under the two-centre condition, on the same grids and solver" | rewrite |
| 21 | 65 | "Every one of the 140 σ computations…" | B6C-05 | CURRENT | unchanged | keep |
| 22 | 65 | "Re-running with converged σ fields at the reference grid…" | B6D-03 | CURRENT | unchanged | keep |
| 23 | 65 | "Most importantly, the results depend on the exterior boundary condition…" | B6D-19 (UNREV) | STALE-INCOMPLETE (also SCOPE-OVERREACH) | B6D-17 r6 note: "BOUNDARY-SENSITIVE is a **finite-box result at the tested grids**"; B6D-33. The cited B6D-19 is a MODEL_ASSUMPTION that does not itself state a dependence | rewrite |
| 24 | 65 | "With the original, origin-centred choice … all three bounds hold in all twelve binding cells…" | B6D-04 | CURRENT | already cell-scoped. B6C-12 r6 note: "On the tested finite grids the bound holds on every grid with the origin-centred condition" | keep |
| 25 | 65 | "With a second, equally admissible two-centre choice, the picture splits…" | B6D-15, B6D-19 | CURRENT | already cell-scoped. B6D-15 is unchanged | keep |
| 26 | 65 | "The third bound, on the energy-slope comparison, fails…" | B6D-16 (UNREV) | STALE-INCOMPLETE | B6D-16 r6 note: "a **finite-box result at the tested grids** … must not be cited as a failure of the bound in the limit" | rewrite |
| 27 | 65 | "All three tested quantities change by more than the comparison margin…" | B6D-17 (UNREV) | STALE-INCOMPLETE | B6D-33 (UNREV): "The difference shrinks with the box … BOUNDARY-SENSITIVE (B6D-17) … finite-box results at the tested grids" | rewrite |
| 28 | 65 | "Neither condition is selected as the correct one" | B6D-19 | CURRENT | B6D-32: "selects neither condition" | keep |
| 29 | 65 | "So, of the two exterior conditions tested, the combined three-bound result of B6C-12 held … and failed with the two-centre condition…" | B6C-12, B6D-16 | STALE-INCOMPLETE | B6C-12 r6 note: "The r4 qualifier 'only with the origin-centred condition' is superseded … finite-box results … agree within uncertainty (BC-CONSISTENT-LIMIT, B6D-32) … UNDECIDED (B6D-31)" | rewrite |
| 30 | 65 | "The force-to-Newton bound on its own has so far held under both tested conditions…" | B6D-15 | STALE-INCOMPLETE | B6D-36 (UNREV): "$X_1$ and $X_2$ have **no admissible extrapolation** under the frozen rule for either condition". The sentence was not scoped to the binding grids | rewrite |
| 31–33 | 75 | "When the project linearized…"; "The project stated and checked a rule…"; "It applies to finite real matrices…" | B4S-07, B4K-12, B4K-01 | CURRENT | unchanged | keep |
| 34–36 | 77 | "Theorem T is not new as a theorem"; "A pre-registered literature check…"; "The counting rule itself passed…" | B4K-22, B4K-02 | CURRENT | unchanged | keep |
| 37 | 79 | "Applied to the project's actual finite matrices…" | B4K-12 | CURRENT | B4K-12 r6 note: "not continuum evidence in either direction (B4K-39)". The sentence makes no continuum claim | keep |
| 38 | 79 | "At one setting, the pre-registered verdict is UNCERTIFIED…" | B4K-03 | CURRENT | unchanged | keep |
| 39 | 79 | "Across 16 settings … prospective … step-1 … OD-005 … still open" | B4K-12 | CURRENT | OD-005 wording kept, as required | keep |
| 40–42 | 79 | "Either way, that verdict name means only…"; "It is not a statement about boundedness…"; "A count of zero still allows…" | B4K-12, B4K-15 | CURRENT | consistent with B4K-39 | keep |
| 43 | 79 | "On the unprepared, 'floating' versions … failed at 5 of the 8 finer-grid settings" | B4K-10 (CROSS) | STALE-INCOMPLETE | B4K-32 (SAME): "the step-3b rule (a) FAIL at (0.90,0.1,60) (B4K-10) is attributable to a `dgeev` split-type error on this exact exported matrix … **The FAIL stays counted as a FAIL**"; B4K-29: "not a stability, continuum or nonlinear statement" | rewrite |
| 44 | 79 | "At one coarse setting the floating matrix has a nonzero count of two" | B4K-16 | CURRENT | unchanged | keep |
| 45–48 | 81 | "The continuum work concerns only…"; "In the obvious function space…"; "In a better-adapted energy space…"; "A count of the radial eigenvalues…" | B4K-23, B4K-24, B4K-25 | CURRENT | B4K-36…41 have the same scope cell ($0<\omega<1$, $\mathbf X_{\rm pos,rad}$) | keep |
| 49–50 | 81 | "In plain words … (A1) … (A2) … (A3)"; "A fourth assumption (A4)…" | B4K-26 | CURRENT | B4K-26 r6 note: "Both remain ASSUMED" | keep |
| 51–52 | 81 | "Under all four, the count excludes…"; "It does not remove the zero eigenvalue…" | B4K-25 | CURRENT | unchanged | keep |
| 53 | 81 | "Assumption (A1) is a background model assumption, (A2) to (A4) are assumed, not derived…" | B4K-25, B4K-26 | CURRENT (borderline) | B4K-26 r6 note: "B4K-26's statement that (A2) and the (A4) count are ASSUMED therefore stands, and neither is proven". The derived lower half ($n^-\ge1$, B4K-37) is reported in the rewrite of row 58, in the same paragraph | keep |
| 54 | 81 | "The finite-box numbers computed earlier are consistent with (A3) and (A4) … no argument given so far transfers them…" | B4K-26 | CURRENT | B4K-39 confirms it: "transfer … in **no direction** by a derived argument" | keep |
| 55–57 | 81 | "Even if the assumptions held…"; "It would imply nothing about nonspherical…"; "Absence of growing eigenvalues also does not…" | B4K-25, B4K-12, B4K-15 | CURRENT | unchanged | keep |
| 58 | 81 | "Whether the box approximations converge to the continuum, and whether the assumptions are true, are open questions" | B4K-27, B4K-17 | STALE-INCOMPLETE | B4K-27 r6 note: "**Partly answered by step 5** … The certified finite-difference box counts transfer in no direction by a derived argument (B4K-39) … OQ-2 ((A2)) is reduced to a stated condition, not answered (B4K-38)"; B4K-37: "$n^-\ge1$ is derived unconditionally … The upper bound $n^-\le1$ is not derived"; B4K-41: "$(C_{\rm Rob})$ is not evaluated" | rewrite |
| 59–60 | 89 | "An earlier version of the linear-stability report … withdrawn"; "The continuum structure of that mode…" | B4S-33 (withdrawn), B4S-24 | CURRENT | unchanged | keep |
| 61 | 91 | "The capped solver and the box dependence of the two-body runs with the origin-centred Robin condition…" | B6C-05, B6C-12 | CURRENT | scoped to the origin-centred runs. The condition dependence of their failures is now stated "above" (row 20) | keep |
| 62 | 91 | "So does the finding that, of the two exterior conditions tested, … failed narrowly with the two-centre condition" | B6C-12, B6D-16, B6D-17 | STALE-INCOMPLETE | as row 29 | rewrite |
| 63–64 | 99 | "First, decision rules were written down…"; "Second, controls were built to fail on purpose…" | B4S-01, B4K-02, B4S-06 | CURRENT | unchanged | keep |
| 65 | 107 | "Whether the linearized count holds in the continuum without extra assumptions is open" | B4K-17, B4K-27 | CURRENT | B4K-27 r6 note: "B4K-27 stays an open question; its text and status … are unchanged" | keep |
| 66 | 107 | "Nonlinear stability is not established for any lump…" | B4K-25, B4S-13 | CURRENT | unchanged | keep |
| 67–71 | 116 (Conclusions) | "In the one model studied most deeply…"; "The absence of growing modes…"; "The counting rule … novelty is not claimed"; "Its continuum counterpart remains an open question"; "These results are scoped…" | B4S-01, B4S-13, B4K-01, B4K-17, B4K-03 (all CROSS) | CURRENT | B4K-17 is still open (B4K-27 r6 note). Headline eligibility is unchanged | keep |
| 72 | 121 | "The gravity caveats of Section 5, … the boundary dependence of the two-body bounds rest on entries that are not yet cross-provider reviewed…" | B6-03, B4K-22, B6D-16, B6D-17 | STALE-INCOMPLETE | r6 status table: "B6D-23 and B6D-24: `UNREVIEWED` → `REVIEWED-CROSS-PROVIDER`"; B6D-17 r6 note: finite-box result | rewrite |

**Tally (72 sentences):** CURRENT 60. STALE-INCOMPLETE 12 (rows 9, 18, 20, 23, 26, 27, 29, 30, 43, 58, 62, 72; row 23 is also SCOPE-OVERREACH). STALE-CONTRADICTED 0. No deletions.

Borderline call, recorded for the reviewer: row 53 is kept as CURRENT because the register's own r6 note says the statement "stands". A stricter reader could call it STALE-INCOMPLETE because B4K-37 derives half of the (A4) count. The narrowing is stated in the rewrite of row 58, in the same paragraph.

The task named these candidates: §5 near line 65 (rows 21–30), §7 near line 91 (rows 61–62), the "does not yet support" paragraph (row 72), and the B4k passages near lines 79, 81 and 107 (rows 37–58, 65–66). All are assessed above. Row 65 (§9, line 107) is CURRENT.

## 4. Changed sentences (old → new)

Tags are reproduced exactly. `MARK` stands for ` [UNREVIEWED – not eligible for release text]`.

- **Editorial line (L9), not a sentence of the audit:** "PROVISIONAL DRAFT (task D3 r1, 2026-12-11; …)" → "PROVISIONAL DRAFT (task D3 r2, 2026-12-14, a correction of the D3 r1 draft of 2026-12-11 to the current register; …)".
- **Row 9 (L53).** Old: "…was about 1.3 × 10⁻⁷, far below the pre-registered threshold of 10⁻³ [reg: B4S-03]." New: "…was about 1.3 × 10⁻⁷, far below the pre-registered threshold of 10⁻³, although that archived value comes from a standard floating-point routine and is 2.43 to 2.48 times the eigenvalue later located exactly on the same finite matrix, which leaves the verdict unaffected [reg: B4S-03, B4K-33]."
- **Row 18 (L63).** Old: "…three bounds held at every sampled point: … and the slope of the energy is within 1.9% of the corrected force [reg: B6C-12]." New: "…three bounds held at every sampled point of those finite grids: … and the slope of the energy is within 1.9% of the corrected force, while in the joint limit of larger boxes and finer grids, examined only at separation 24, the third bound is undecided [reg: B6C-12] [reg-unrev: B6D-31]MARK." (The parenthesis of conditions is unchanged.)
- **Row 20 (L63).** Old: "…and the energy-slope comparison fails its 2% test for some smaller boxes [reg: B6C-12]." New: "…and the energy-slope comparison fails its 2% test for some smaller boxes; these failures depend on the exterior condition, being absent on the same grids under the two-centre condition described below, and they cannot be stated as condition-independent [reg: B6C-12, B6D-24]."
- **Row 23 (L65).** Old: "Most importantly, the results depend on the exterior boundary condition, which is a computational choice rather than physics [reg-unrev: B6D-19]MARK." New: "Most importantly, on the tested finite grids the results depend on the exterior boundary condition, which is a computational choice rather than physics [reg-unrev: B6D-17, B6D-19]MARK."
- **Row 26 (L65).** Old: "The third bound, on the energy-slope comparison, fails: …" New: "On those finite grids the third bound, on the energy-slope comparison, fails: …" (rest unchanged, [reg-unrev: B6D-16]MARK).
- **Row 27 (L65).** Old: "All three tested quantities change by more than the comparison margin when the boundary condition is swapped [reg-unrev: B6D-17]MARK." New: "On those grids all three tested quantities change by more than the comparison margin when the boundary condition is swapped; at separation 24 the energy-slope gap between the conditions shrinks from 0.3830 to 0.0773 percentage points as the box grows 1.5-fold, so this is a finite-box result [reg-unrev: B6D-17, B6D-33]MARK." (0.3830 and 0.0773 pp at $s=1$ and $s=1.5$ are the B6D-33 values.)
- **Row 29 (L65), one sentence → four.** Old: "So, of the two exterior conditions tested, the combined three-bound result of B6C-12 held with the origin-centred Robin condition and failed with the two-centre condition, and it should never be quoted without the origin-centred Robin condition attached [reg: B6C-12] [reg-unrev: B6D-16]MARK." New: "So, on the tested finite grids and of the two exterior conditions tested, [… unchanged …] attached [reg: B6C-12] [reg-unrev: B6D-16, B6D-33]MARK. In the joint limit of larger boxes and finer grids, computed only at separation 24, the energy-slope bound is neither shown to hold nor shown to fail under either condition: the verdict is UNDECIDED, and point estimates above 1.9% are not a failure verdict [reg-unrev: B6D-30, B6D-31]MARK. There the two conditions agree within the stated uncertainty, which selects neither condition and does not show that the value on an unbounded domain is independent of the condition [reg-unrev: B6D-32]MARK. Nothing is stated about that limit at the separations 30 and 36 [reg-unrev: B6D-31]MARK."
- **Row 30 (L65).** Old: "The force-to-Newton bound on its own has so far held under both tested conditions, but the two-centre evidence for it is not yet reviewed [reg-unrev: B6D-15]MARK." New: "On the four binding grids the force-to-Newton bound on its own has so far held under both tested conditions, but the two-centre evidence for it is not yet reviewed, and this quantity has no admissible extrapolation to the joint limit under the pre-registered rule [reg-unrev: B6D-15, B6D-36]MARK."
- **Row 43 (L79), one sentence → two.** Old: "On the unprepared, "floating" versions of the same matrices, a separate pre-registered rule failed at 5 of the 8 finer-grid settings [reg: B4K-10]." New: "On the unprepared, "floating" versions of the same matrices, a separate pre-registered rule, read from one standard floating-point eigenvalue routine, failed at 5 of the 8 finer-grid settings [reg: B4K-10]. At one of those settings exact arithmetic later found the positive real eigenvalue the rule looks for, which the routine had reported as another type; that failure is attributable to the routine on that one matrix and still counts, and locating the eigenvalue is not a stability statement [reg: B4K-29, B4K-32]."
- **Row 58 (L81), one sentence → three.** Old: "Whether the box approximations converge to the continuum, and whether the assumptions are true, are open questions [reg: B4K-27, B4K-17]." New: "Later work narrowed these premises without settling them: at least one negative direction of the energy operator is now derived, while (A2) and the claim of at most one such direction would both follow from a single sufficient condition on a finite ball, which has not been evaluated, so neither is established [reg: B4K-37, B4K-38, B4K-41]. The certified finite-matrix counts transfer to the continuum in no direction by any derived argument, so they are not continuum evidence either way [reg: B4K-39]. Whether the box approximations converge to the continuum, and whether the assumptions are true, remain open questions [reg: B4K-27, B4K-17]."
- **Row 62 (L91).** Old: "So does the finding that, of the two exterior conditions tested, the combined three-bound result held with the origin-centred Robin condition and failed narrowly with the two-centre condition [reg: B6C-12] [reg-unrev: B6D-16, B6D-17]MARK." New: "So does the finding that, on the tested finite grids and of the two exterior conditions tested, the combined three-bound result held with the origin-centred Robin condition and failed narrowly with the two-centre condition, while in the joint limit at separation 24 its energy-slope bound is undecided under both [reg: B6C-12] [reg-unrev: B6D-16, B6D-17, B6D-31]MARK."
- **Row 72 (L121), one sentence → two.** Old: "The gravity caveats of Section 5, the Theorem T literature identification of Section 6 and the boundary dependence of the two-body bounds rest on entries that are not yet cross-provider reviewed, so they stay in the body [reg: B6-03, B4K-22] [reg-unrev: B6D-16, B6D-17]MARK." New: "The gravity caveats of Section 5, the Theorem T literature identification of Section 6, the finite-grid boundary dependence of the two-body bounds and their undecided joint-limit verdict rest on entries that are not yet cross-provider reviewed, so they stay in the body [reg: B6-03, B4K-22] [reg-unrev: B6D-16, B6D-17, B6D-31]MARK. The condition dependence of the registered origin-centred two-body failures is cross-provider reviewed, but this draft states it in the body only [reg: B6D-24]."

**Tag eligibility of the new citations.** `[reg]`: B4K-33, B4K-29, B4K-32, B4K-37, B4K-38, B4K-39, B4K-41 (SAME) and B6D-24 (CROSS). `[reg-unrev]` with the marker: B6D-17, B6D-30, B6D-31, B6D-32, B6D-33, B6D-36 (UNREV). All new citations are in body zones. The title block, standfirst and Conclusions are unchanged. The checker verifies every status (§6). No number was introduced that is absent from the cited entry. The new numbers are 2.43–2.48 (B4K-33) and 0.3830 / 0.0773 pp and 1.5-fold, $s=1\to1.5$ (B6D-33). "Separation 24" and "30 and 36" are the $R_0$ values named in B6D-31 and B6C-12. Every rewritten sentence keeps the in-phase S1+S1 constrained-configuration or radial finite-matrix scope of its paragraph. None generalizes beyond it (N3).

**Success-criterion check (by reading).** No remaining sentence presents the two-centre FAIL (rows 26, 29, 62) or the boundary sensitivity (rows 23, 27, 72) as a limit result. Each now names "finite grids" or "finite-box". No sentence says that $|X_3-1|\le1.9\%$ holds or fails in the joint limit. Rows 18, 29, 62 and 72 state UNDECIDED (B6D-31, reg-unrev with marker). Row 20 states the condition dependence of the origin-centred failures (B6D-24, reg). Every sentence citing B6C-12 (rows 18, 20, 29, 61, 62) contains "origin-centred Robin". The checker enforces this.

## 5. Word counts

Body words (checker count): **4,566 before → 4,981 after** (range 3,000–5,000). The margin to the upper limit is now 19 words, which leaves little room for later additions.

## 6. Checker, controls and allowlist

- `python3 -I sim/lab/d3_article/check_article.py --log data/lab/d3_article/check_pass.log`: **exit 0, RESULT: PASS (0 failures)** against the live register (sha256 `da60321b…069ec`, 283 entries). Article sha256 `bd57064c9264722ca588e2e5cb56e1cd795cb271d7f8d3ec9eca787fff9ab8d9`, body word count 4,981, 79 distinct register IDs cited. The 39 untagged sentences are all allowlisted.
- `untagged_allowlist.txt`: **unchanged** (no new untagged sentence).
- `run_controls.py`: 52 controls, the same set as before. **Two anchor strings changed**, and nothing else (corruptions and expected-failure strings unchanged):
  - **C05** (reg-unrev marker removed): the anchor `'[reg-unrev: B6D-17]' + MARK` was the tag of row 27. After the rewrite no single-ID B6D-17 tag remains. Re-anchored to `'[reg-unrev: B6D-17, B6D-33]' + MARK`, the tag of the rewritten row 27. Same property: an UNREVIEWED tag whose marker is removed. Result: REJECTED ("not followed by the visible marker").
  - **C23** (B6C-12 without qualifier): the anchor was row 29's sentence. Re-anchored to the rewritten row 29 sentence ("So, on the tested finite grids and of the two exterior conditions tested, … attached [reg: B6C-12]"), which still cites B6C-12 with "origin-centred Robin". Result: REJECTED ("mandatory qualifier").
- **Controls result: FAILURE.** `python3 -I sim/lab/d3_article/run_controls.py` exits 1 with **"ALL CONTROLS REJECTED: NO"**: 51 REJECTED and 1 NOT DISCRIMINATING (`data/lab/d3_article/controls.txt`).
  - The failing control is **C33** ("ESTABLISHED key below the content-checked level"). It swaps `[ESTABLISHED: ref needed]` in §3 for `[ESTABLISHED: Giulini2018]` and expects a "Content checked" failure.
  - Cause: `publication/2026-12/REFERENCES.md` now marks Giulini2018, like all four of its keys (LPS2018, Giulini2018, LevinRubakov2011, Deser1970), as "**Content checked**, 2026-12-12 (C2 r1)". That is after D3 r1 (2026-12-11).
  - The corrupted copy is therefore a valid citation and the checker correctly accepts it. The control has gone stale because REFERENCES.md changed. The cause is not this edit: the C33 anchor sentence (§3, Laue) was not touched, and the outcome depends only on the REFERENCES.md row.
  - Repairing C33 needs a different corruption, for example a key that is not content-checked. None exists in REFERENCES.md, so the repair would need a synthetic reference file. Either way the task forbids it ("its corruption weakened … only an anchor string may change"), and REFERENCES.md is out of scope. **Not worked around.** Recorded as an open item for the owner.

## 7. Repository checks (summary lines only)

- `make verify`: SUMMARY: 30 passed, 0 failed (exit 0).
- `make replay-check`: REPLAY REGRESSION CHECKS: 82 passed, 0 failed. All discriminating controls PASS (exit 0).
- `make stage0-verify`: VERIFIED OK, both optimization levels (exit 0).
- Toolchain: Python 3.14.8. `g++ --version` could not be printed in the sandbox (xcrun cache error). The checks themselves ran. The runs were on the working tree of this task, not a clean checkout.

## 8. Model-assumptions register (neutrality standard §3)

This task introduces no model. The rewritten sentences restate the existing register scope cells:

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | classical two-field M-FLS model on flat spacetime | model assumption (as registered) | register scope cells of B6D-21…37, B4K-36…41 |
| Configuration (two-body) | in-phase S1+S1 constrained adiabatic superposition, only σ relaxed; not a stationary solution, not a continuum force law, not gravity | imposed ansatz | B6D-21 scope |
| Exterior condition | origin-centred and two-centre Robin conditions, both computational, neither selected | computational choice | B6D-19 |
| Limit regime | joint $(L,h)$ ladder at $R_0=24$ only, nine grids, frozen extrapolation rule | numerical regime | B6D-30…33 scope |
| Finite-matrix problem | radial $l=0$ finite-difference matrices of the B4s code; exact-rational sign evaluations at two settings | discretization | B4K-29…33 scope |
| Continuum problem | $l=0$ quadratic form in $\mathbf X_{\rm pos,rad}$, nodeless background, $0<\omega<1$; linear spectral statements only | model class | B4K-36…41 scope |
| Scope sentence (N3) | "These corrections hold for the in-phase S1+S1 constrained configuration of the classical M-FLS model under the two tested computational exterior conditions (two-body), and for the radial $l=0$ finite-matrix and continuum linearizations (B4k). They say nothing about other configurations, model classes or the foundational hypothesis." | scope | this report |

## 9. Claims of this report

- DERIVATION (premises: the register as read, the rubric of §1): the classifications of §3. These are editorial judgements, open to review. Row 53 is borderline.
- NUMERICAL_OBSERVATION: the counts in §2, §5 and §6 come from the commands named there.
- No ESTABLISHED, HYPOTHESIS or new physics claim is made. No reference is added.

## 10. Open items

1. C33 is NOT DISCRIMINATING because REFERENCES.md changed (§6). Repairing it needs an owner-authorized change to the corruption, for example a synthetic not-content-checked key in a scratch REFERENCES copy, which the checker would have to accept as an option. This is outside this task's scope.
2. The §3 Laue sentence still carries `[ESTABLISHED: ref needed]` although Giulini2018 is now content-checked. Replacing it is outside this task's selection rule.
3. The joint-limit sentences cite UNREVIEWED entries (B6D-30…33, B6D-36) and stay draft-only until those entries are promoted.
