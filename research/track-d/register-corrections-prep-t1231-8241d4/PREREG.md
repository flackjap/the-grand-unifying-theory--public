# PREREG — t1231-8241d4: register-cell correction package (prepared, NOT applied) + additive r14 record accounting

Sealed before any parser, dry run, derivation script, pin sweep or mapping file of this task is run. Only reading of committed
records (to fix the unit list) and one read-only run of the committed `check_register.py` at head (to read the 21 task ids it reports)
preceded the seal; both are disclosed here.

## 1. Unit list (fixed)

| Unit | Register line at head | Entry | Recorded-source anchor(s) to be parsed |
|---|---|---|---|
| PC-01a | 673 | B4K-22 | `research/track-c/C2-reference-verification/r3-t1227-31ebee/PROPOSED_CORRECTIONS.md` bullet `PC-01a` (old/new) |
| PC-04a | 675 | B4K-24 | same file, bullet `PC-04a` |
| PC-05a | 679 | B4K-28 | same file, bullet `PC-05a` (shared with PC-05b) |
| PC-08 | 676 | B4K-25 | same file, bullet `PC-08`; cross-check `data/lab/known_defects_annex-t1230-774401/items.csv` row `PC-08` |
| L2V-CR:446 | 446 | B1-05 | `data/lab/prereview_defects_r2-t1228-1494b9/verdicts.csv` row with line 446 (`correction_old`/`correction_new`); cross-check items.csv `L2V-CR:446` |
| C1N-04 | 724 | C1N-04 | items.csv `C1N-04-CELL` (and the record it points to) |
| R24-L1424 | 1424 | r11/B6D-28 | items.csv `R24-L1424`; `docs/lab/D1_R24_REPORT.md` |
| C1A-08 | 511 | C1A-08 | items.csv `C1A08-REG` → its `correction_locator` record; `data/lab/c1a_b1_xverify-t1229-41a940/` |

## 2. Status categories (exactly one per unit)

- **LIVE**: the recorded old string occurs exactly once in the register, on the recorded line, and nowhere else in the file; a recorded exact new string exists; old != new. Applicable.
- **STALE**: the recorded old string no longer occurs on the recorded line (or anywhere), or the new string is already present. Not applicable.
- **OVERLAP**: two applicable units' old spans intersect on the same line (character ranges overlap). Both are marked OVERLAP and not applied unless the spans compose exactly (then applied sequentially, recorded).
- **AMBIGUOUS**: a recorded wording exists but the exact old span is not recorded (e.g. an instruction "replace the X sentence with"), or the old string occurs more than once, or the record is an insertion of new rows rather than a replacement on the target line. Not applicable.
- **NO-PROPOSAL**: no recorded replacement wording for the target line exists (e.g. `NO-RECORDED-CORRECTION`). Not applicable.
- C1A-08 only: if a recorded wording exists it is used verbatim and labelled **PROPOSED-UNREVIEWED**; its old span is the whole current Claim cell text of line 511 (the recorded wording is a full Claim-cell wording). It is applicable in the dry run only if the §4 derivation is CONFIRMED or PARTIAL in a way that supports the recorded wording; it is never presented as reviewed. The author types no wording for any unit.

## 3. Consistency rules (consistency.csv)

C1 old string count in register == 1 and on recorded line. C2 where two records give the same unit (C2 r3 and items.csv / verdicts.csv), old and new strings are byte-identical (else AMBIGUOUS). C3 the edit changes only the Claim cell (cell index 2 of the 7-cell row): Kind, Scope, Sources, Status, Reviews cells byte-identical, cell count unchanged. C4 no status word (REVIEWED-*, UNREVIEWED) and no Kind word added or removed. C5 new strings introduce no new numeric token unless recorded in the value map entry of this package (PC-05a's `2.2`; any other new numeric token is listed and flagged).

## 4. C1A-08 derivation (premises fixed now)

Premise: the radial energy functional of `research/track-c/C1-virial-identity/AUDIT.md` (bare-mass section, lines ~384–432) and `sim/e7_radial.cpp:455–464`, nothing else. Claim under test (backlog item 2 and t1229-41a940 claim_verdicts C1A-08): under $x\to s x$, $s=\sqrt{1-\alpha_b}$, exponents of $(1-\alpha_b)$: $I_{f^2}$: $-3/2$; gradient integrals: $-1/2$; raw interaction integral: $-3/2$; coupled interaction term $(1-\alpha_b)\times$integral: $-1/2$; $M_g/M_i=1/(1+2\alpha_b\hat I_{f^2}/((1-\alpha_b)\hat E))$. Check: sympy symbolic scaling of each integral with generic profiles, plus a numerical quadrature spot check on committed C1a data where profiles or integrals are available (`data/lab/c1a_b1_xverify-t1229-41a940/alpha_b_direct.csv`, `radial_family.csv`). Verdict rule: CONFIRMED if all five items match (numerical rel. error < 1e-6 for exact rescalings of a sampled profile, or agreement with committed numbers to their printed precision); REFUTED if any exponent or the ratio differs; PARTIAL if some cannot be checked. Disagreement with t1229-41a940 or the backlog is reported, not suppressed.

## 5. Successor check (successor_check.py) conditions

On (PRE, POST): (a) SHA-256(PRE) == register head hash recorded at task start; (b) SHA-256(POST) == recorded dry-run hash; (c) same line count, LF endings; (d) set of changed lines == approved set; (e) per approved line, old and new line SHA-256 match `approved.json`, and old/new Claim-cell SHA-256 match; (f) non-Claim cells identical; (g) value-map entries (PC-05a `2.2`) present in new cell; (h) approved.json's own SHA-256 matches the value recorded in `dryrun_sha256.txt`. Exit 0 iff all pass.

## 6. Controls (each must be REJECTED by the successor check)

N1 extra unapproved edit (one byte on a non-approved line); N2 dropped approved edit (one approved line reverted); N3 altered new string (one byte); N4 duplicated line; N5 modified pre-file; N6 swapped old/new (POST as PRE and PRE as POST); N7 tampered approved record (one new hash altered). Positive control P1: (head, dry-run) passes. Plus a sweep: every committed checker known to pin the register (check_register.py, check_r33p.py, and others found by the sweep) is run unchanged on a scratch root with the dry-run register; which pass at head and fail on the dry run is recorded.

## 7. Part B pin-sweep rule

Before editing anything under `sim/lab/d1_register`, list every committed script under `sim/`, `tools/`, `scripts/`, `lab/` and `Makefile` that references `check_register.py` or a `review_mapping_*`/d1_register file, and classify it as pinning the checker's hash, pinning a mapping file hash/list, pinning the checker's output, or reference-only. Run each pinning one that is runnable in under ~2 minutes at head and on a scratch root with the proposed r14 + loader edit. **Rule:** if any script that passes at head fails with the edit, nothing in `sim/lab/d1_register` is edited; both files are prepared under `sim/lab/register_corrections_prep-t1231-8241d4/partB_prepared/` and the blocking file and check are named. Otherwise the edit is applied. r14 accounts for exactly the 21 tasks that check_register.py reports at head (t1226-724016 … t1230-f68ff6); each value is built mechanically from the record files (task_title, per-revision verdict sequence, independence/provider, integrated_revision flags) and ends `r26 applies no promotion.` Controls: B1 remove one task from r14 → exactly that FAIL line returns; B2 add an artifact to r14 → guard message; B3 add an entry mapping → guard message. Output comparison: statuses and R-check lines identical before/after; diff recorded.

## 8. Failure conditions

Any byte change to the register, technical report, article, REFERENCES.md or article-release; any change to an existing mapping, baseline, value map, status rule or R-check; an author-typed wording; PREREG changed after a run without a sealed, disclosed addendum.
