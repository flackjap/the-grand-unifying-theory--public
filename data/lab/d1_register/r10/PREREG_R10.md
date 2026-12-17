# D1 r10 / D2 r16 preregistration: mapping rules, checker additions, negative controls

Task: D1 r10 + D2 r16 (correction only), 2026-12-17. Author: Claude (research-author role).
**Timing (self-attested).** This file was written, and its SHA-256 recorded in `PREREG_R10.sha256`, after `sim/lab/d1_register/r9_status_baseline.json` was generated from the unedited r9 register (register SHA-256 `d4ed711a520ff58be49d258cd836010294d344c9c422e6433dd98462c502c0a1`, technical report SHA-256 `74c8bb1da7463509b70734f7c8ae3270451068e49b15609a11594badf6b9f361`) and before any edit of `CLAIMS_REGISTER.md` or `TECHNICAL_REPORT.md`. No independent timestamp exists in this snapshot; the order is an author statement.

## 1. Question, success and failure conditions

Question: do the claims register and the technical report still state anything that the two merged cross-provider verifications found unsupported, missing a premise, or needing correction?
- Step 3c: `research/track-b/B4k-krein-index/xp-verify-step3c/REPORT.md` (cited XP3C) with score table `data/lab/b4k/xp_verify_step3c/verdicts.csv` (cited V3C; lines 2–9).
- Step 5 remaining entries: `research/track-b/B4k-krein-index/xp-verify-step5/REPORT.md` (cited XP5; verdict table lines 19–23, repair table lines 303–306).

Success: the task's success criteria as written in `.lab/TASK.json` (not restated or altered here). Failure: any of the task's failure criteria; in particular any status change, a paraphrased verdict word, a MISSING-PREMISE finding reported as a refutation, the rule (a) FAIL no longer counted, or any checker weakening.

## 2. Mapping rules (fixed before editing)

M1. One r10 note row per verification verdict: the 8 V3C rows (B4K-29 … B4K-35, `B4K-19 (partial)`) and XP5 W1–W5 (W1 → B4K-39, W2 → B4K-40, W3 → B4K-41, W4 → B4K-43 and B4K-44, W5 → B4K-42). 13 rows, no others.
M2. The verdict cell is the verdict word copied byte-exactly: for V3C the second CSV field; for XP5 the third table cell with the surrounding `**` removed. Each row gives a `file:line` locator of the verdict line.
M3. CONFIRMED: the note records confirmation, adds no correction, and changes nothing else.
M4. CONFIRMED-WITH-CORRECTION: the note states the correction the verifier lists (XP3C W4 line 77 for B4K-35; XP5 lines 19, 21, 303–306 for B4K-39 and B4K-41) as superseding wording. It adds no new mathematics.
M5. MISSING-PREMISE (B4K-32, B4K-33, B4K-19 partial): the note says the conclusion is **not shown false**; it rests on an unstated premise, which is named. For B4K-32 and B4K-19 (partial) the attribution of the (0.90,0.1,60) rule (a) FAIL to a `dgeev` split-type error becomes **conditional on the cluster-correspondence premise** (the near-zero `dgeev` pair corresponds to $\pm\lambda^*$). The proved count mismatch (T0 forces one positive real eigenvalue; `dgeev` reports none) and the certified brackets stand, and **the FAIL stays counted**. For B4K-33 the archive-matrix identity is unknown (no bitwise witness) and the overestimate reading also needs the correspondence premise; the ratio and the B4S-03 verdict stand.
M6. B4K-35: backward error and pseudospectrum are distinguished; the cross-provider status of steps 3b/3c is dated from the mapping files: step 3b has a cross-provider accepting review record (t1210-a1312b r0, mapped since D1 r4); step 3c has a same-provider accepting record (t1212-b1a18a r0) and, since 2026-12-15, a merged cross-provider *verification* (t1215-a78a54, PR #99), which is not a review record under the D1 r2 rule. Nothing is promoted.
M7. B4K-39: $n^-\le1$ is the irreducible assumed content of the **index half** ($n^-=1$) of (A4), relative to any finite set of finite Dirichlet-ball counts; the **slope half** $dQ/d\omega|_{\sigma(\infty)=1}<0$ stays a separate assumption.
M8. B4K-41: $\theta\in(0,1]$; domain $H^1_{\rm rad}(B_R)^2$; the other W3 exposition items (retained $|\nabla u|^2$ and completed square; non-strict (E) suffices via the exterior Hardy identity; radial restriction bound and trace matching).
M9. Claim, Kind, Scope, Source and Status cells of every row stay byte-identical. Reviews/PRs cells of the 14 mapped entries gain an "r10 note: … (no status change)" flag, as in r7/r8. Notes supersede claim-cell wording; claim cells stay as the earlier record.
M10. Technical report: every sentence contradicted by a verdict is corrected (§3.16, §3.17, §3.19, U3K-A3, U3K-A4, §7.4, U7-37, §11.4), with a dated header line. `[reg: …]` tags are changed only to match the register exactly. No other TR sentence is edited. The step-3a N=399 attribution (B4K-08, §7.4) is outside both verifications and is listed as a follow-up only.
M11. The article is not edited; sentences relying on corrected wording are listed as follow-ups in `docs/lab/D1_R10_REPORT.md`.
M12. The unaccounted review-record directories t1215-092a33, t1215-19c1fb, t1215-1daa8e, t1215-769a7e and t1215-a78a54 are recorded in `review_mapping_r10.json` as `other_records` only (no artifact, no entry), so no status can change through them.

## 3. Checker additions (additive; no existing check, threshold or spec changes)

- R29: every register status equals `r9_status_baseline.json`; the set of register IDs equals the baseline set exactly (no row added or removed); no ID occurs twice.
- R30: the r10 notes table exists exactly once and has exactly the 13 declared rows (no duplicates, none missing, none extra); each verdict cell equals the declared word, and the declared source line, parsed (CSV field 2, or bold table cell), equals that word byte-exactly and names the declared entry; each note cites its locator token; required phrases are present and forbidden phrases absent per row (including: "not shown false" and "cluster-correspondence" and "stays counted" for B4K-32 and B4K-19 (partial); "index half" and "slope half" for B4K-39; "\theta\in(0,1]" and "H^1_{\rm rad}(B_R)^2" for B4K-41; "backward error" and "pseudospectrum" for B4K-35). Each mapped entry's Reviews cell names its r10 note.
- R31: in the technical report, no line asserts the unconditional attribution (regex over "attributable to a `dgeev` split-type error" / "attributed to … split" for the (0.90,0.1,60) FAIL and "the dependence on `dgeev` is certified") unless the same line contains the conditional premise phrase "cluster-correspondence premise"; the corrected sections contain the required phrases; "irreducible assumed content of (A4)" never occurs; "still pending" for the steps 3b/3c cross-provider review never occurs; the dated r10 header line exists; every `[reg: ID; KIND; STATUS]` tag in the edited sections equals the register.
- `review_mapping_r10.json` is loaded additively and may not redefine any earlier artifact, record or entry.

## 4. Negative controls (each must be rejected, exit code 1, by the named check)

N1 changed verdict word (B4K-32 r10 verdict → CONFIRMED; R30). N2 unconditional attribution restored in the TR (§3.16 conditional sentence replaced by the pre-r10 sentence; R31). N3 status raised (B4K-32 → REVIEWED-CROSS-PROVIDER; R29, plus earlier R11/R24/R27). N4 slope half of (A4) dropped from the B4K-39 note (R30). N5 row deleted: (a) the r10 note row of B4K-33 (R30) and (b) the register row B4K-35 (R29, plus earlier checks). Additional: N6 source-line mismatch (B4K-35 locator pointed at V3C line 8 → R30); N7 duplicate r10 note row (R30); N8 dropped header line (R31).
Logs go to `data/lab/d1_register/r10/`. All earlier negative controls of `run_r8_negcontrols.py` are re-run and must be rejected exactly as before.
