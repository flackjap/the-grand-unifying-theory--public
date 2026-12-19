# D2 r20 + D1 r14 — primary-source re-check and correction of the 20 non-FAITHFUL findings of audit t1219-0062fc

Author: Claude (research-author role), 2026-12-19. Correction only, no new computation, no status change. UNREVIEWED.
Revision 1 (same day) answers cross-provider review findings R1–R7; see "Revision 1" below. Revision 2 (same day)
answers the second review's R1–R3 (verification tooling and one count only; no draft, register or disposition
change); see "Revision 2" below.
Preregistration: `data/lab/d2_report/r20_c1a_s4/PREREG_R20.md`, SHA-256 `56631739…de44`
(`PREREG_R20.sha256`). The digest establishes the content of the preregistration. That it was sealed before the first
draft edit is **author-attested**: no independent timestamp exists (review R7).

## Question and conditions

Do the 20 non-FAITHFUL unit verdicts of the cross-provider text audit t1219-0062fc hold up under an independent
primary-source re-check? Once they are corrected, does the C1a part of Section 4, together with §§7.5–7.7, state
the identity, its normalization derivative, the convergence floor, the diagnostics and the imposed $M_g=M_i$
reading no more strongly than the register and the cited artifacts allow? Success and failure conditions are fixed
in the preregistration (§10). Scope (N3): wording of a technical report about the classical M-FLS model; nothing
here bears on the Dynamic-Space Hypothesis as such.

Pinned inputs: report `f04f799c…`, register `4ffb4b11…`, equal to the audit's sealed hashes. In this revision,
reversing the declared edits reproduces both hashes byte for byte (`check_r20.py`, and the isolated wrapper's
reconstruction step).

## Method

Each finding was re-checked against `research/track-c/C1-virial-identity/AUDIT.md`, the register cells and dated
notes, `NOVELTY_MATRIX.md`, `REFERENCES.md`, the B6 xverify `VERIFICATION.md`, review record t1129-f80d09 r2
(`r2-antigravity-inv62.json`), the audit's own derivation record
`research/track-d/D2-s4c1a-xverify-t1219-0062fc/VERIFICATION.md`, and the read-only data file
`data/lab/c1_virial/nonsolution_controls.csv`. The audit's replacement texts were treated as proposals. Every edit
is a fragment replacement on its pinned line, declared in `sim/lab/d2_report/r20_c1a_s4/edits_r20.py`, which also
gives each line's primary-source locators. Register locators below are pinned (pre-edit) line numbers.

## Disposition table

All 20 findings are upheld in substance. One is applied as the audit proposed (ACCEPTED-APPLIED). Nineteen are
applied with source-grounded wording (ACCEPTED-MODIFIED). None is CHALLENGED and none is STALE-NOT-FOUND. Every
verbatim old fragment matched its pinned line exactly once (asserted by `edits_r20.apply_report`).

| Pinned line | Audit id / verdict | Disposition | Primary-source locator(s) | Change |
|---|---|---|---|---|
| 488 | Q050 NEEDS-QUAL | ACCEPTED-MODIFIED | `CLAIMS_REGISTER.md:455` (C1A-01); `AUDIT.md:92–114` | P5a gives the full bound $\lvert\hat\psi\rvert+\lvert\nabla\hat\psi\rvert=O(e^{-\kappa' r})$; P3 states $V(\sigma)\equiv0$ |
| 489 | Q006 MISSING-PREMISE | ACCEPTED-MODIFIED | `CLAIMS_REGISTER.md:469` (C1A-15); `AUDIT.md:356–378` | General identity first, no derivative. The derivative form states fixed $Q$, a branch differentiable in $(\omega,\sigma_0)$ with finite energy, and $E\ne0$, flagged as the audit's premises, not in the C1A-15 cell |
| 490 | Q070 SOURCE-MISMATCH | ACCEPTED-MODIFIED | `CLAIMS_REGISTER.md:488` (C1A-34), `:1097` | Stale "no entry of C1A-01 … C1A-33" and `[unreg: U4C-1]` now point to C1A-34 (MODEL_ASSUMPTION, UNREVIEWED) |
| 497 | Q069 NEEDS-QUAL | ACCEPTED-MODIFIED (rev1) | `AUDIT.md:572–590` (`:581`); audit `VERIFICATION.md:19`, `:55`; `CLAIMS_REGISTER.md:470` | The divergence makes the cutoff-free moment form ill-defined and does not by itself show failure. The audit's separate initial-data argument is stated and carries the conclusion. The finite-radius identity and the open time-averaged case (C1A-20) are kept |
| 502 | Q002 NEEDS-QUAL | ACCEPTED-MODIFIED (rev1) | `AUDIT.md:678–693`; `CLAIMS_REGISTER.md:458`, `:844`; `r2-antigravity-inv62.json:90–100` | "does not consistently show a factor 16", with a locator to the per-frequency ratios instead of unmapped numerals. "Undiagnosed" is scoped to the audit artifact, and the F-R2-4 attribution is added |
| 508 | Q004 NEEDS-QUAL | ACCEPTED-MODIFIED | `AUDIT.md:505–570` (`:568`); `nonsolution_controls.csv` rows 2–31 (col `V1`) | Residuals read jointly; $V_1$ alone is at rounding level ($\le1.2\times10^{-16}$) for b1 and b3 |
| 509 | Q033 NEEDS-QUAL | ACCEPTED-MODIFIED (rev1) | `CLAIMS_REGISTER.md:460` (C1A-06); `AUDIT.md:706–748` | The C1A-06 "up to discretisation error, residual $f$-surface terms and coding errors", plus: it prints `1.000000` only while the absolute combined deviation lies strictly inside the six-decimal rounding margin |
| 529 | Q016 NEEDS-QUAL | ACCEPTED-MODIFIED | `REFERENCES.md:13`; `NOVELTY_MATRIX.md:377`, `:439` | Adds the C2 r1 content check of Eqs. (1)–(12) (numbers inferred from the TeX) |
| 538 | Q058 SOURCE-MISMATCH | ACCEPTED-MODIFIED | `CLAIMS_REGISTER.md:488` | `[unreg: U4C-1]` → `[reg: C1A-34; MODEL_ASSUMPTION; UNREVIEWED]` |
| 543 | Q036 NEEDS-QUAL | ACCEPTED-MODIFIED | `AUDIT.md:785`; `CLAIMS_REGISTER.md:458`, `:844` | Floor "not diagnosed in the audit artifact", plus the F-R2-4 attribution |
| 545 | Q043 SOURCE-MISMATCH | ACCEPTED-MODIFIED | `CLAIMS_REGISTER.md:488` | Same tag change as 538 |
| 557 | Q079 OVERCLAIM | ACCEPTED-MODIFIED (rev1) | `AUDIT.md:505–530`, `:686–693`; `CLAIMS_REGISTER.md:458–459`, `:844` | Separates solved-branch statements from the b1–b5 off-shell trial profiles. The $h=0.01$ deviations are "consistent with a floor" (not "reaches a floor"), not diagnosed by the audit artifact, with the F-R2-4 attribution |
| 564 | Q032 SOURCE-MISMATCH | ACCEPTED-MODIFIED | `CLAIMS_REGISTER.md:488`, `:1083` | "Proposed for a later D1 task" → "Since registered (D1 r6) as C1A-34 …" |
| 565 | Q065 SOURCE-MISMATCH | ACCEPTED-MODIFIED | `AUDIT.md:505–570`, `:686–702`, `:780–789`; `r2-antigravity-inv62.json:90–100` | The source column adds the trial families, the solver/register layers and the floor attribution |
| 567 | Q026 SOURCE-MISMATCH | ACCEPTED-APPLIED | `NOVELTY_MATRIX.md:439` (R1 positioning); `:441` is R3c | `:441` → `:439` |
| 576 | Q057 NEEDS-QUAL | ACCEPTED-MODIFIED | `CLAIMS_REGISTER.md:488`, `:1083`, `:1097` | Historical outcome kept; adds the later registration as C1A-34 |
| 578 | Q062 NEEDS-QUAL | ACCEPTED-MODIFIED | `AUDIT.md:505–570`; `nonsolution_controls.csv` rows 2–31 | Both residuals nonzero on b5; the general statement needs the joint reading |
| 709 | Q029 NEEDS-QUAL | ACCEPTED-MODIFIED (rev1) | `CLAIMS_REGISTER.md:457–459` (C1A-03, C1A-05); `AUDIT.md:532–543` | "far from zero" now has a comparator: the b5 $V_1$ values (from below one percent to over a fifth in magnitude, tabulated at `AUDIT.md:532–543`) against separate residuals below 4e-12 on the solved branch. The audit's proposed explicit range is replaced by the locator (review R6) |
| 710 | Q023 NEEDS-QUAL | ACCEPTED-MODIFIED (rev1) | `CLAIMS_REGISTER.md:460`; `AUDIT.md:706–748` | Proviso: the absolute combined deviation from discretisation error and residual $f$-surface terms lies strictly inside the six-decimal rounding margin |
| 727 | Q012 NEEDS-QUAL | ACCEPTED-MODIFIED | `CLAIMS_REGISTER.md:489–495`, `:1326–1332`; B6 `VERIFICATION.md:13–19` | Adds the B6-05/B6-06 scalar-sector support and restricts the claim to the results B6 examined |

**Complete before/after text.** All twenty verbatim before/after fragment pairs, with their source locators, are in
`data/lab/d2_report/r20_c1a_s4/sweep_before_after.md` §B. That file is generated from the edit table by
`sim/lab/d2_report/r20_c1a_s4/sweep_r20.py`, and `check_r20.py` reverses the same pairs byte for byte to the pinned
drafts. The headline units:

- **489 before:** "the historical relation $4\pi K_\sigma C_\sigma=\sigma_0\,\partial E/\partial\sigma_0=E$ holds only for $\sigma_0=1$; in general the identity reads $4\pi K_\sigma C_\sigma\sigma_0=E$."
  **After:** "in general (premises of C1A-01, no derivative needed) the identity reads $4\pi K_\sigma C_\sigma\sigma_0=E$. The historical relation … additionally needs, for its derivative, a branch of solutions differentiable in $(\omega,\sigma_0)$ on which $\sigma_0$ varies with finite energy, with $\partial E/\partial\sigma_0$ taken at fixed charge $Q$ (the audit's premises at `AUDIT.md:356` and `:370`, not stated in the C1A-15 cell; the massive-$\sigma$ control supplies no such branch); on such a branch $\partial E/\partial\sigma_0|_Q=4\pi K_\sigma C_\sigma$, so its first equality holds only for $\sigma_0=1$, provided $E\ne0$."
- **497 before:** "… diverges for $C\ne0$, so the instantaneous identity does not hold for arbitrary non-stationary data."
  **After (rev1):** "… so the cutoff-free moment form of the identity is ill-defined (`AUDIT.md:581`) and the stationary proof does not extend to non-stationary data, although that divergence alone does not show the identity fails. Separately, the audit t1219-0062fc gives an initial-data argument (`…/VERIFICATION.md:55`): keeping the instantaneous fields of stationary data and adding a smooth, nonzero, compactly supported velocity to the initially static $\sigma$ raises the canonical kinetic energy while $\sigma_\infty$ and $C$ are unchanged, so the instantaneous identity cannot hold for both data sets and does not hold for arbitrary non-stationary data; for a fixed ball a finite-radius tensor virial identity holds without stationarity, and whether a time-averaged identity holds is open (C1A-20)."
- **557 before:** "every numerical statement above is on the spherical branch (one frequency for the massive-$\sigma$ control), in double precision, with an undiagnosed residual floor;"
  **After (rev1):** "every numerical statement above is spherical and in double precision; the solved statements are on the spherical branch (…), while the trial-family statements (b1–b5) use spherical off-shell trial profiles that are not solutions; the solved-branch deviations at $h=0.01$ are consistent with a floor of a few 1e-12 that the audit artifact did not diagnose (the cross-provider review record t1129-f80d09 r2 (finding F-R2-4, a suggestion) attributes it to one-sided boundary-derivative round-off …);"

C1A-34's status is given exactly as the register has it: UNREVIEWED.

### Check of the 497 initial-data argument (DERIVATION, premises stated)

Premises: the M-FLS canonical energy contains $+\tfrac12 K_\sigma\int\dot\sigma^2\,d^3x$ (with $K_\sigma>0$) and no other
term in $\dot\sigma$; stationary data have static $\sigma$ and satisfy $4\pi K_\sigma C\sigma_\infty=E$ (C1A-01);
$C$ and $\sigma_\infty$ are read from the instantaneous $\sigma$ tail. Step: replace $\dot\sigma=0$ by a smooth
compactly supported $v\not\equiv0$ while keeping $\sigma,\psi,\dot\psi$. The tail, and so $C$ and $\sigma_\infty$,
are unchanged, but $E$ increases by $\tfrac12K_\sigma\int v^2>0$. So the instantaneous equality fails on the new
data, which are admissible initial data. Scalar fields carry no constraint equation, so no constraint is violated.
This agrees with the audit's `VERIFICATION.md:55`. Scope: instantaneous initial data in classical M-FLS. It says
nothing about time-averaged or periodic states (C1A-20, open). Revision 0 of this report wrote "No non-stationary
counterexample … is constructed". That sentence was wrong: it reflected only the original memo's divergence
argument (`AUDIT.md:581`), which is insufficient on its own. It is withdrawn (review R1).

## D1 r14 register note

A single "D1 r14 revision note" section is inserted above the r13 note. It records the following:
- The audit is a text audit of report sections. It is not an exact-revision review of register entries, and it promotes nothing.
- The audit's per-entry derivation decisions, as dated and attributed notes: C1A-01/02/14/16 PREMISES-SUFFICIENT; C1A-15 and C1A-26 MISSING-PREMISE; C1A-27 UNDECIDED.
- On C1A-16 (rev1, corrected; review R1): the cell's conclusion is not established by the divergence argument of its cited source. The audit's PREMISES-SUFFICIENT decision rests on the separate initial-data argument (`VERIFICATION.md:55`), which the cell's Source column does not cite. Adding that source is a deferred register-level follow-up.

No claim, Kind, Scope, Source, Status or Reviews cell changed. The checker shows 297 of 297 statuses equal to the r10 baseline.

## Same-class sweep (PREREG §6; record only, nothing edited)

Generated by `sweep_r20.py` into `sweep_before_after.md` §A. Literal, case-sensitive counts are taken over the
edited report outside the 20 declared units and the r20 header, and over the whole (unchanged) popular article:

| Phrase | Report (outside units) | Article |
|---|---:|---:|
| `[unreg: U4C-1]` | 0 | 0 |
| `C1A-01 … C1A-33` | 0 | 0 |
| `undiagnosed` | 0 | 1 (line 41) |
| `not diagnosed` | 0 | 0 |
| `Proposed for a later D1 task` | 0 | 0 |
| ``NOVELTY_MATRIX.md:377`, `:441`` | 0 | 0 |
| `not retrieved by D1` | 0 | 0 |
| `far from zero` | 0 | 0 |
| `does not hold for arbitrary non-stationary data` | 0 | 0 |
| `exponential fall-off` | 0 | 0 |
| `independent confirmation of $M_g=M_i$` | 0 | 0 |
| `M_g=M_i` | 0 | 0 |

There is one deferred follow-up: "undiagnosed" at `POPULAR_SCIENCE_ARTICLE.md:41` (the article is not edited, as the
task requires). The revision-0 statement that the phrases "may remain" in §11.7/§8 was speculation and is
withdrawn: no literal hit exists there. The counts are literal only. Paraphrases such as differently spaced
"$M_g = M_i$" were not searched for.

## Verification (summary lines only)

- `check_r20.py`: exact reconstruction ok; 297 claim rows, 297 distinct IDs; 297 of 297 statuses equal to baseline; RESULT PASS (`check_pass.log`).
- `run_r20_controls.py`: 15 of 15 controls REJECTED, CONTROLS PASS (`controls.log`). In rev1, N10 mutates the Q029 replacement on pinned line 709 in a scratch copy of the edit table **and** in the draft, so exact reconstruction succeeds. The control passes only if the first failure is the Q029 numeral diagnostic naming `999.998` (observed: `FAIL Q029: numerals not in the pinned line or declared primary sources: [999.998]`). Rev2 adds two coordinated controls of the same construction. N14 is the second review's bypass: "over a fifth in magnitude" becomes "over \`999.998\` in magnitude". It is rejected by the same Q029 numeral diagnostic. N15 changes the Q065 bare locator \`:806\` to \`:999806\`, and it is rejected by the locator rule (`locator ... outside research/track-c/C1-virial-identity/AUDIT.md (lines 1..917)`).
- `isolated_verify.sh` (rev2, fail-closed; `isolated_verify.log`). Every step writes to a file and its own exit status is captured, with no pipeline. The task checker and controls must exit 0. Existing checkers, **including `check_register.py --brief` since rev2**, may report FAIL summaries. Execution errors are rejected: a missing script, an exit status other than 0 or 1, a Traceback, or a last line that is not a recognizable completed summary. For `check_register.py` the last line must match `^RESULT: (PASS|FAIL \([0-9]+ problems?\))$`. Two kinds of wrapper-level failure control run, and each must see exactly one failure counted. The first runs the required-step runner on a mutated copy (trailing space on pinned line 491). The second (rev2) runs the register step on the mutated copy with `check_register.py` (a) absent, (b) replaced by a script that exits 0 silently, and (c) replaced by a script that prints `RESULT: PASS` and then exits 2. python3 ≥ 3.10 is required (Homebrew 3.14.8 selected) because stage0 fixtures need it. Review R2's observation of the rev0 wrapper's default 3.9.6 failure is addressed by this selection.
- Existing checkers, pinned vs edited, in the isolated copy (`existing_checkers_before_after.txt`):
  - `check_section4_c1a.py` 2→3. The one new finding is U1 "U4C-1: U4C row not cited by any statement unit". It cannot be avoided without either re-citing a superseded pointer, which would undo findings Q070/Q058/Q043, or retiring the row, which needs an owner decision and changes a table row beyond its declared unit. The row (pinned 564) is kept as the D2 r4 historical record and now names C1A-34.
  - `check_section7.py` 14→14 and `check_section4_force_r6.py` 25→25: identical. The rev0 numeral findings are removed by replacing the unmapped numerals at 502/709 with locators (review R6).
  - All other section checkers and `audit_strongest_section4_c1a.py`: identical.
  - `check_register.py --brief`: same exit status and the same 9 pre-existing problems. The only differences are the line count 2207→2208 (the header) and the two draft hashes.
- Isolated copy, mandatory targets (`isolated_verify.log`): make verify: exit 0, SUMMARY 30 passed, 0 failed; make replay-check: exit 0, with the required self-test corruption failure (1/82) observed; stage0-verify: VERIFIED OK, both optimization levels. Wrapper: FAILS=0, exit 0. All four wrapper fail-closed controls OK (mutated draft; register checker absent, silent, exit 2).
- Workspace manifest (`manifest_r20.py`; `manifest_summary.txt`). Every file under the workspace except `.git/`, `.lab/` and the sanctioned `data/lab/scratch/` is SHA-256-hashed before and after the isolated verification run. Result (rev2 final run, reproduced verbatim from `manifest_summary.txt`): `manifest diff: 1235 -> 1235 files, 0 differences, 0 out of scope`, so verification wrote nothing to the workspace outside scratch. Separately, the files with an mtime newer than `.lab/TASK.json` (written when the snapshot was prepared) are all in scope. That is an mtime observation, not proof of chronology. The pre-task (rev0) workspace manifest is not reproducible from the supplied evidence (review R7).

## Revision 1: response to review findings

| Review finding | Response |
|---|---|
| R1 (major) 497 / r14 note contradict the audit's initial-data argument | Accepted. The 497 unit restores the argument and distinguishes it from the insufficient divergence argument. The r14 note is corrected. No register cell or status changes. Checked above. |
| R2 (major) wrapper not fail-closed | Accepted. The wrapper was rewritten without status-hiding pipelines, with required exits, an execution-error check and a wrapper-level failure control. |
| R3 (major) N10 missed its target | Accepted. N10 now targets pinned 709 explicitly and mutates both the edit table and the draft, and the control asserts the numeral diagnostic. |
| R4 (major) sweep and before/after incomplete | Accepted. The full per-phrase counts (zeros included) and all 20 before/after pairs are generated into `sweep_before_after.md`. |
| R5 (major) 557 floor and 710 margin | Accepted. 557 now says "consistent with a floor". 710, and 509 for alignment, require the absolute combined deviation to lie strictly inside the six-decimal rounding margin. |
| R6 (minor) avoidable checker findings | Accepted. The numerals at 502/709 are replaced by locators, and 8 new findings drop to 1 (U1, documented as unavoidable). |
| R7 (minor) manifest and chronology | Partly addressed. A reproducible manifest tool and the in-invocation before/after diff were added, and the integrity vs chronology distinction is now explicit. The rev0 chronology remains author-attested. |

## Revision 2: response to the second review

None of the three findings touches the drafts. `TECHNICAL_REPORT.md` (`3b21f551…`) and `CLAIMS_REGISTER.md` (`191a7d1b…`) are byte-identical to rev1. So are the edit table `edits_r20.py`, `apply_r20.py`, the 20 dispositions and the sealed preregistration.

| Review finding | Response |
|---|---|
| R1 (major) register-checker step fails open | Accepted, and the failure is confirmed as stated: rev1's lines 81–84 tested only for a Traceback. In rev2, `run_reg` rejects a missing script, any exit status outside {0, 1}, a Traceback, and a last line that is not the completed `RESULT:` summary. The same completion rule (exit 0/1, no Traceback, recognizable summary line) now also applies to the section checkers. Three wrapper controls (absent / silent exit 0 / exit 2 after printing `RESULT: PASS`) are each counted as one failure. The verification evidence was regenerated (`isolated_verify.log`). |
| R2 (major) inline-code numeral bypass | Accepted, and the failure is confirmed. rev1's `LOC_RE` blanked every backtick span before numeral extraction, so the implementation was weaker than PREREG §7.5 ("every numeral of each corrected line occurs in its declared primary-source lines"). In rev2 an inline-code span is exempt only if it is a source locator that resolves. That means a repository path containing `/` that exists, or the basename of exactly one declared source path, or a bare `:a[–b]` continuing the previous locator's file, and in every case a line range inside that file. Every other span keeps its numerals, and a locator-shaped span that does not resolve is reported as a failure. The one numeric literal in inline code among the corrections, `1.000000` (509, 710), is checked against the pinned line and sources and passes. N10 is retained, and N14 (the reviewer's exact mutation) and N15 (out-of-range locator) are added. The preregistration is not edited: rev2 brings the checker into line with its sealed §7.5 and adds no new acceptance criterion. N14 and N15 are additional controls, not preregistered ones. |
| R3 (minor) manifest count | Accepted. The report now reproduces the final `manifest_summary.txt` line verbatim. The rev1 "1234" was a transcription error. The rev2 final run gives 1235 → 1235, 0 differences, 0 out of scope. `SHA256SUMS.txt` is refreshed. |

## Negative results

- None of the 20 findings was rejected. The prior D2 r4 text overstated C1A-15 (missing derivative premises), the §4.18 limitation (off-shell trials, floor), the floor diagnosis and the print guarantee. It also understated the basis of C1A-16 by giving only the divergence argument.
- Revision 0 of this task introduced its own overstatement ("No non-stationary counterexample … is constructed"), its own imprecision ("reaches a floor", the margin proviso), a wrapper that was not fail-closed, and a non-discriminating N10. All are corrected here. They are recorded as failures of rev0.
- One existing-checker finding (U1 on the historical U4C-1 row) remains and is attributable to the declared edits.
- Revision 1 shipped two verification defects found by the second review: a register-checker step that failed open, and a numeral rule that inline code could bypass. It also misquoted the manifest count (1234 for 1235). All three are corrected in rev2 and recorded here as failures of rev1. The rev1 claim that the wrapper was fail-closed was not true for the register step.
