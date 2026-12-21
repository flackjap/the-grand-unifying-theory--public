# ADDENDUM-A2 to PREREG.md — comparison-strictness rules 9–11 (additive, **non-blind**)

Date: 2026-12-21. Task: t1221-2888a9, revision r2 (continuation of t1221-6e3d9b).
Trigger: cross-provider review findings R1–R3 of the t1221-2888a9 r1 submission (`.lab/REVIEW.json` of this
revision; not a committed file). The reviewer showed three inputs that the r2 comparator accepted although
PREREG §5 rejects them:
* a CSV row with an extra cell;
* a missing numeric token in `summary.txt`;
* a numeric difference just beyond one unit of the last printed decimal.

**Relation to earlier rules.** This addendum leaves `PREREG.md` (SHA-256
`d0201398fc80b44d1579dda6eefea4d41f687404a48a4752c9f2932635984f18`) and `ADDENDUM-A1.md` r2 (SHA-256
`bcb027b5…`, as recorded in `ADDENDUM-A1.sha256.txt`) unchanged. Neither file is edited. Rules 9–11 continue A1's
numbering. They change no binding item, tolerance value, normalisation, verdict category, governing-rule order or
preregistered control (C1–C4). Each rule restates a requirement that the sealed text already contains, and fixes how
the comparator implements it.

**Non-blind disclosure.** These rules were written **after** every regenerated output, item verdict and governing
verdict of t1221-6e3d9b had been seen, and after the reviewer's mutation results. They cannot be blind.

**Safety property.** Each rule only makes a comparison stricter. On any input it can turn a REPRODUCED-* verdict
into NOT-REPRODUCED, and nothing else. It cannot turn a NOT-REPRODUCED or NOT-EXECUTED item into a REPRODUCED-*
item.

**Effect on the complete run.** On the t1221-6e3d9b outputs every item verdict, both governing verdicts and every
`cmp_*.txt` detail file is byte-identical before and after these rules. All 13 items and both governing rows stay
REPRODUCED-BYTE-IDENTICAL. Every row has its header's width in the following files:
* all 11 regenerated CSV files under `regen/`;
* the 9 committed CSV files that the binding items compare against: stage 1 `reguard`, `ladder` and `verdict`;
  stage 2a `gate`, `pilot`, `ladder`, `verdict`, `horder` and `diagnostics`.

## Rules (added)

9. **Row width (PREREG §5 N0: "compare header, row count, row order and every remaining cell").** In every CSV
   item, every data row of both the regenerated and the committed file must have exactly as many cells as that
   file's header. This is checked before columns are dropped and before rows are filtered. A row with extra or
   missing cells is never truncated or padded: the item is NOT-REPRODUCED, with the diagnostic `malformed row`. The
   same check applies to both ladder files that S2-Xbounds reads. (S2-pilot already checks the width of its two
   binding rows under A1 rule 6.)
10. **Exact non-numeric skeleton (PREREG §5 S2-summary and S2-noflip rows).** In a line-by-line comparison, each
    differing line is split by the numeric-token pattern of `compare.py` (`NUM`). Two conditions must hold before
    any tokens are paired:
    * the two lines have the same number of numeric tokens (if not, diagnostic `numeric token count differs`);
    * the ordered lists of non-numeric segments are identical (if not, diagnostic `skeleton differs`).

    No placeholder character is substituted, so a literal `#` in the text cannot stand in for a number. No numeric
    token is dropped by pairing lists of unequal length.
11. **Exact decimal tolerance (PREREG §5: "within one unit of its last printed decimal").** Numeric tokens are
    compared as exact decimals (Python `decimal.Decimal`) built from the printed strings. A pair passes iff
    $|t_\text{regen} - t_\text{committed}| \le 10^{-d}$, where $d$ is the number of digits after the decimal point in
    the committed token ($d = 0$ for an integer token). Equality at the boundary is accepted. No floating-point
    allowance is added. The unit is taken from the committed token, as in r0–r2 of `compare.py`.

Disclosed limitation of the sealed rule (unchanged, not tightened here): for an integer token, $d = 0$, so one unit
is 1. An integer printed in a text item, such as `R0=24`, may therefore differ by 1 and still pass the S2-summary or
S2-noflip line comparison. On the complete run this does not arise, because all 93 S2-noflip lines and the whole
`summary.txt` are identical. The CSV items compare `R0` exactly (A1 rule 7 and the sealed class-E list).

Rules 9–11 are checked by the review-finding controls Y1–Y12 in
`sim/lab/b6d/reexec_stage1_2a_t1221-6e3d9b/checker.py`. The results are in
`data/lab/b6d/reexec_stage1_2a-t1221-6e3d9b/checker_log.txt`. The discrimination of Y1–Y12 against the superseded
comparator r2 is reproducible from committed files: `superseded/compare_r2.py` (SHA-256 pinned in
`discriminate_r2.py`) and `data/lab/b6d/reexec_stage1_2a-t1221-6e3d9b/y_controls_on_r2.txt`.
