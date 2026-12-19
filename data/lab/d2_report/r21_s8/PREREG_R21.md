# D2 r21 / D1 r15 pre-registration — Section 8 audit dispositions and claim-ID locator resolution

Written 2026-12-19 (CET ~12:12), **before** any edit to `publication/2026-12/TECHNICAL_REPORT.md` and before the reproduction script `sim/lab/d2_report/r21_s8/reproduce_by_claim_id.py` was written or run. SHA-256 in `PREREG_R21.sha256`. Author: Claude (research-author role).

**Disclosure (not blind).** Before writing this file the author had read: the task file; the audit verdicts `data/lab/d2_s8_xverify_t1219-5baaf4/verdicts.csv` (11 non-FAITHFUL rows); §8 of the report; the register rows and notes the audit cites; the frozen `PREREG.md` locators of D2 r9 together with which current register lines their regexes match; and the outcome of the existing `section8_margins.py --check` and `check_section8.py` (both exit 1 at the pinned head). The rules below are fixed now. The values and labels they reproduce were already known from `table.csv` and `posthoc.csv`.

Scope (N3): procedural. This concerns the text of Section 8 and the reproduction of two committed CSV files by arithmetic on committed numbers. It concerns only the classical M-FLS implementations on their stated grids, boxes, exterior conditions and tolerances. Nothing here concerns the foundational Dynamic-Space Hypothesis. No solver is run.

## 0. Pinned inputs (re-verified at the start)

| File | SHA-256 | Pinned prefix |
|---|---|---|
| `publication/2026-12/TECHNICAL_REPORT.md` | `3b21f551260dfbef7025965e52bcc57191a27f88e1682e34942cd67a4be6bd79` | `3b21f551260d` (match) |
| `publication/2026-12/CLAIMS_REGISTER.md` (D1 r14) | `191a7d1b159aabc0177d6530430ed392378a62942c0d76e830c900707432a59f` | `191a7d1b159a` (match) |

Because both prefixes match, the audit's line numbers are used as given. No re-mapping is needed.

## 1. Finding identifiers (author's mapping; the audit CSV carries no H/M/L ids)

Ordered by audit severity, then by report line:

| Id | Audit unit | Report line | Audit verdict / severity |
|---|---|---|---|
| H1 | S8-18 | 845 | SOURCE-MISMATCH / high |
| M1 | S8-14 | 838 | NEEDS-QUALIFICATION / medium |
| M2 | S8-23 | 855 (I05) | SOURCE-MISMATCH / medium |
| M3 | S8-50 | 885 (rounding note) | NEEDS-QUALIFICATION / medium |
| M4 | S8-76 | 921 | NEEDS-QUALIFICATION / medium |
| M5 | S8-79 | 924 | SOURCE-MISMATCH / medium |
| M6 | S8-84 | 937 (U8-2) | NEEDS-QUALIFICATION / medium |
| L1 | S8-09 | 833 | NEEDS-QUALIFICATION / lower |
| L2 | S8-27 | 859 (I09) | NEEDS-QUALIFICATION / lower |
| L3 | S8-28 | 860 (I10) | NEEDS-QUALIFICATION / lower |
| L4 | S8-73 | 918 | NEEDS-QUALIFICATION / lower |

## 2. Disposition rule (per finding)

For each finding the author re-reads the primary sources it names (register rows and notes by claim ID, committed CSV rows, audit artifacts of the source research tasks). Audit text is not evidence.

- **ACCEPTED**: every factual premise of the finding is reproduced from a primary source, and the report unit is corrected so that it no longer has the defect.
- **ACCEPTED-MODIFIED**: the defect is confirmed, but (a) part of the finding's premise or characterisation is wrong or imprecise on the primary source, or (b) the correction cannot take the proposed form without editing a sealed file or a value bound to a sealed file (for example a table cell that `check_section8.py` T2 binds to the sealed `table.csv`). The correction is then made by qualification or disclosure, and the reason is stated.
- **REJECTED**: a factual premise is false on the primary source, or the unit already carries the qualification.

Each disposition records the primary-source locator it relies on (file:line or file + row keys). Each accepted change gets a before/after row in `docs/lab/D2_R21_REPORT.md`. Constraints: no frozen-rule label (I01–I29) or post-hoc label changes, no register status, Kind or Reviews cell changes, and minK-dependent wording (OD-005) stays as it is. Table cells $v,c,m,B,$label, and $B'$ of §8.3 and §8.3a stay equal to the sealed CSVs.

## 3. Claim-ID locator-resolution rule (additive; sealed D2 r9 files untouched)

Applies only to frozen locators whose file is `publication/2026-12/CLAIMS_REGISTER.md`, in `PREREG.md` (D2 r9; its SHA-256 must still equal `PREREG.sha256.txt`) and `POSTHOC.md`. Locators into other files are used at their frozen line, unchanged.

1. **Expected claim ID of a frozen locator** (fixed from the frozen spec, not from the current register):
   (a) a budget locator whose description `d` begins with a claim ID (`[A-Z0-9]+-[0-9]+`) takes that ID;
   (b) otherwise, the item's `reg` field;
   (c) declared exceptions, where the frozen regex quotes a sentence of another row: I06 cutoff (old line 309: "$E/Q<1$ and $E/Q>\tilde\omega$ hold") → **B2-02**; I12 cutoff and I14 cutoff (old line 490: the step-1 1e-8 rule) → **B4K-04**. No other exception is allowed.
2. **Consistency of the map** (fail closed: `MAP-INCONSISTENT`): every frozen old line maps to exactly one claim ID across all locators.
3. **Claim row** of ID $X$ on the current register: a line of the form `| X | <statement> | <KIND> | ...` whose third cell is one of the seven labels (ESTABLISHED, MODEL_ASSUMPTION, DERIVATION, CONDITIONAL_CONSTRUCTION, NUMERICAL_OBSERVATION, HYPOTHESIS, OPEN_QUESTION). Review-map, note and status-history rows are therefore not claim rows.
4. **Resolution, fail closed**: exactly one claim row → resolved line. Zero → `MISSING-CLAIM-ID` (exit 2). More than one → `AMBIGUOUS-CLAIM-ID` (exit 2). A line is never chosen by a numerical offset, by proximity or by the first match.
5. **Order check** (`ORDER-INCONSISTENT`, exit 2): sorting the frozen old lines and the resolved new lines must give the same order. Rows are not assumed to have moved by any particular offset.
6. **Regex check** (`REGEX-NO-MATCH`, exit 2): the frozen regex must match at the resolved line.
7. **Value check** (`VALUE-MISMATCH`, exit 3): for every item, the extracted value, cutoff and margin, and every budget figure, formatted exactly as `section8_margins.py` formats them, must equal the sealed `table.csv` row, and the post-hoc values must equal the sealed `posthoc.csv` row.

## 4. Exact-match criterion

The script imports the unmodified `sim/lab/d2_report/section8_margins.py` and replaces only its line lookup by the resolution of §3. It produces two renderings:

- **Rendering A** (frozen locator strings): must equal `data/lab/d2_report/section8/table.csv` (29 rows) and `posthoc.csv` (20 rows) **byte for byte** (`REPRODUCTION-MISMATCH`, exit 3, otherwise).
- **Rendering B** (current locator strings): written to `data/lab/d2_report/r21_s8/table_r14.csv` and `posthoc_r14.csv`. Mapping every `CLAIMS_REGISTER.md:<new>` in B back to `<old>` must give rendering A byte for byte, and per row only the columns `value_locator`, `cutoff_locator`, `budget_figures`, `dropped_figures` and `added_figures` may differ. All differences must be `CLAIMS_REGISTER.md` line numbers (`LOCATOR-DIFF-NOT-CONFINED`, exit 3, otherwise).
- `locator_diff.csv` lists every distinct (old line → new line, claim ID, items using it).

Exit 0 only if all of §3 and §4 hold. Rows: 29 + 20 = 49.

## 5. Negative controls (all on scratch copies under `$LAB_SCRATCH`; each must exit non-zero with the named diagnostic)

| Id | Mutation of the scratch copy | Required diagnostic |
|---|---|---|
| NC1 | register value mutated: B1-04 row `0.00273%` → `0.00274%` | `VALUE-MISMATCH` or `REPRODUCTION-MISMATCH` |
| NC2 | claim ID duplicated: a second copy of the B6D-16 claim row inserted after the original | `AMBIGUOUS-CLAIM-ID` |
| NC3 | claim row deleted: the B4S-03 claim row removed | `MISSING-CLAIM-ID` |
| NC4 | threshold changed in the register: B4K-03 row "against the pre-registered 1e-8" → "against the pre-registered 2e-8" (cutoff of I11) | `VALUE-MISMATCH` or `REPRODUCTION-MISMATCH` |
| NC5 | threshold changed in the frozen rule: PREREG.md I01 cutoff regex altered | `PREREG-HASH` |
| NC6 | regex target reworded: B2-01 row "maximum relative deviation of" → "largest relative deviation of" | `REGEX-NO-MATCH` |
| NC7 | sealed output corrupted: `table.csv` label of I23 flipped | `REPRODUCTION-MISMATCH` |
| NC8 | rows reordered: B1-04 and B1-05 claim rows swapped | `ORDER-INCONSISTENT` |
| PC | unmodified scratch copy | exit 0 |

All controls must be rejected and the positive control must pass. Otherwise the reproduction claim is not made in the report.

## 6. Existing checker (not edited)

`check_section8.py` and `run_negative_controls_section8.py` are run before and after the edit. Baseline at the pinned head: the checker exits 1 with S0 (three pinned-SHA failures after later D1/D2 tasks) and T1 (stale locators). Every change between the before and after outputs must be explained by an edited line. No threshold or code of the checker is changed.

## 7. Failure handling

If the script cannot reproduce all 49 rows, the report narrows the §8.2 statement and U8-2 to the rows that do reproduce and lists those that do not. Timeouts or tool failures are reported as operational failures.
