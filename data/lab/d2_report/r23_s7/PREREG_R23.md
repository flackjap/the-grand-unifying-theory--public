# PREREG — D2 r23: correction-only closure of the 16 non-FAITHFUL findings of audit t1221-0513dd (§§7.9–7.12)

Written and hashed (`PREREG_R23.sha256`) before the first edit of `publication/2026-12/TECHNICAL_REPORT.md`. Seal timing is self-attested (single workspace, no external timestamp).

## 1. Question

After correcting §§7.9–7.12 of the technical report, does every one of the 16 units that audit t1221-0513dd graded non-FAITHFUL (`data/lab/d2_s7rest_xverify_t1221-0513dd/verdicts.csv`, report lines 754, 761, 762, 771, 772, 773, 774, 775, 777, 780, 795, 801, 802, 807, 808, 809 of the audit snapshot) match its cited primary sources, without strengthening any statement and without changing any register Kind, Status or Reviews cell?

## 2. Pre-edit state (recorded before editing)

| File | SHA-256 | Lines |
|---|---|---|
| `publication/2026-12/TECHNICAL_REPORT.md` | `652d2ec43d44e126090d3d8127a1f4341f7df90f4c43afb93676e6e4f68d2ef3` | 1138 |
| `publication/2026-12/CLAIMS_REGISTER.md` | `c2b537924155aa61b3b669550b33a057d4096be4f8d568befe16f8ae0d88c1ab` | 1418 |
| `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md` | `e16d654b87a6990fbffe4775be5929512b41422ca10a8d928074afaa886a5172` | — |
| report lines 1–749 (everything before `### 7.9`) | `d9a975735bba140f5caa4c65efc06075a3027a060e255dd4ca6cde6018539335` | 749 |
| report lines from `<!-- D2-SECTION-7-END -->` (line 818) to EOF | `ce0421d80ff505b1fe388a797f26b545b9a2c943ce0cf09d16c6e47b1ada3aca` | 321 |

Observation: the current report hash equals the audit snapshot hash `652d2ec4…2ef3`, so the audit's line numbers apply to the current file unchanged. Edits are nevertheless located by content (U-ID and verbatim text), not by number.

Decision fixed here: **no D2 r23 header line is added** at the top of the report. Inserting one would shift every later line by one and make register locators into the report (for example `TECHNICAL_REPORT.md:32`, `:182`, `:351`, `:425` in `CLAIMS_REGISTER.md`) stale, and the register may not be edited. The D2 r23 provenance note goes instead into one `*Editorial:*` line at the end of §7.12, inside the editable range. Lines 1–749 therefore stay byte-identical *and* keep their line numbers.

## 3. Disposition categories (fixed)

- **ACCEPTED**: the audit's proposed wording is applied verbatim, or with formatting-only changes (backticks, tag order). Applied text recorded.
- **MODIFIED**: the finding is accepted as a defect, but the applied wording differs from the proposal in substance. The reason and a primary-source locator (file:line) are recorded.
- **REJECTED**: a primary-source re-check shows that the draft line was already faithful. The re-check locator is recorded and the line is left unchanged.

Every one of the 16 findings receives exactly one disposition, each after a primary-source re-check (file:line recorded in `docs/lab/D2_R23_REPORT.md`).

## 4. No-strengthening rule (fixed)

1. No edited statement may assert more than its cited primary source (register Claim cell or note, or the cited file line). Where the audit proposal would add an inference that is not in the cited source (for example a combined "count discrepancy" in a NUMERICAL_OBSERVATION row), the inference is left out and the disposition is MODIFIED.
2. No §7.12 audit verdict label (ROBUST / NEEDS-QUALIFICATION / POSSIBLE-ARTEFACT) is changed. When a row is split, both parts keep the parent row's verdict label.
3. Split rows keep the original U-ID on the part whose classification label equals the original row label. The split-off part receives a new U-ID (U7-45, U7-46, U7-47), so no existing U-ID changes its label.
4. No register Kind, Status or Reviews cell, register text, article text, checker, frozen or historical file is edited.
5. The two §7.12 overclaim rows (U7-23, U7-36) must state no more than the Claim cells of B4K-07, B4K-08 and B4K-11 and the D1 r12 note `r12/drafts`. They must not attribute a `dgeev` split-type error to the particular pair, and must not call any dependence on `dgeev` "certified" or "not open". Wherever a split-type attribution appears in §§7.9–7.12, the cluster-correspondence premise and the step-3c MISSING-PREMISE verdict are named.

## 5. Checks (fixed; implemented in `sim/lab/d2_report/r23_s7/check_r23.py`)

- **C1** File hashes: the register and the article are byte-identical to §2.
- **C2** Outside range: report lines 1–749 hash to the §2 value, and the suffix from `<!-- D2-SECTION-7-END -->` to EOF hashes to the §2 value.
- **C3** Labels: every statement unit in §§7.9–7.12 (bullet `- ` lines, and data rows of the §7.11 and §7.12 tables) opens with exactly one bold classification label from the seven-Kind set, and carries no second bold label.
- **C4** Tags: every `[reg: ID; KIND; STATUS]` tag in §§7.9–7.12 matches the register's current Kind and Status for that ID byte-for-byte.
- **C5** Statement column: in every §7.12 row, every register tag in the statement column (column 2) has the same Kind as the row's opening label.
- **C6** Overclaim phrases are absent from §§7.9–7.12: "attributed to the `dgeev` split type", "certified, not open", "certify the dependence on `dgeev`", "so it is not open".
- **C7** Premise: every §§7.9–7.12 line that contains "split-type" also contains "cluster-correspondence premise" or "cluster correspondence".
- **C8** Units: U-IDs in §7.11 are exactly U7-1 … U7-17 minus none of the original set, and §7.12 contains the original U7-20 … U7-44 plus exactly U7-45, U7-46, U7-47; no U-ID repeats inside a table.
- **C9** Locators: every `publication/2026-12/TECHNICAL_REPORT.md:N` locator in §7.11/§7.12 points to a non-blank line, and a fixed map of expected content tokens is found at each locator named in the dispositions.

Negative controls (`sim/lab/d2_report/r23_s7/run_controls.py`): at least 8 mutated copies of the post-edit report or register, written to `$LAB_SCRATCH`, each of which the checker must reject with the named diagnostic of the rule it targets. Logs: `data/lab/d2_report/r23_s7/check.log`, `controls.log`.

## 6. Success and failure

Success: all 16 dispositions recorded with before/after text and locators; `check_r23.py` exits 0 on the edited report; every control is rejected with its named diagnostic; `make verify`, `make replay-check` and `make stage0-verify` run and recorded by summary line only; the pre-existing stale section checkers are run before and after and reported, not edited.

Failure: any of the failure criteria of `.lab/TASK.json`, in particular an edited statement stronger than its source, a change outside §§7.9–7.12, or a finding without a disposition.

## 7. Scope (N3)

Text faithfulness of 16 report units only. Nothing here bears for or against the Dynamic-Space Hypothesis; no register entry is promoted; no open owner decision is resolved. The corrected text has at most a same-provider (fresh Claude) review, pending OD-009.
