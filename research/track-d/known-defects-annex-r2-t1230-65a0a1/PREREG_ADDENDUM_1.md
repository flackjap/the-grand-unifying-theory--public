# PREREG Addendum 1 (post-seal, task t1230-65a0a1)

**Written:** 2026-12-30. This is after the seal of `PREREG.md` (`cb4a8d1a…d767d9`, sealed 11:54:36Z) and after the five location verdicts were recorded in scratch (11:56:40Z). It is written **before** any output is built. Its SHA-256 is in `PREREG_ADDENDUM_1.sha256.txt`. It changes no category, no verdict and no threshold of `PREREG.md`, nor of any earlier task.

## A1. Locator for task labels without a hex id (clarifies PREREG §5)

The ART:9 banner names task labels such as `D3 r4`, not hex task ids. These labels have no directory match. The primary record of a label `D<n> r<k>` is the file `docs/lab/D<n>_R<k>_REPORT.md`, found by file-name match. The audit id `t1223-e46c1c` keeps the directory-name rule of PREREG §5 (`research/track-d/D3-article-n3audit-t1223-e46c1c/`). Reason: without this clarification, §5 would make ART:9 NOT-DETERMINED for a purely mechanical reason, although its records do exist.

## A2. Mechanically identified gating checker (fills PREREG §9)

PREREG §9 takes gating only "as recorded". The task also asks for gating "as mechanically identified". The rule is: the gating checker of a location is the checker that the **same draft** names for that section in an `*Editorial:*` line. For the TR §3 rows this is the `Machine check:` line. For the article it is the `Tag syntax and eligibility rules:` pointer of the preamble, resolved to the `Commands` block of the named README. The build script extracts both mechanically. A checker found this way is reported as `MECHANICAL`, which is distinct from `RECORDED`. This addendum does not identify any owner decision. If no `OD-\d+` token is recorded, the result is `NONE-RECORDED-IN-INPUTS`.

## A3. Both readings for source-borderline units (clarifies PREREG §5 Borderline)

For units that a source record marks borderline, the report gives three readings: the source's recorded verdict, the source's recorded adjacent reading (quoted with its locator), and this task's own verdict and adjacent reading. The class change is shown under each.

## A4. Disclosure: contamination before the scratch record

Before the scratch record was written, one scoped `Grep` (pattern `D3 r5|D3 r6|D3 r4` on `research/track-d`) returned lines 147–154 of the spot audit's `REPORT.md`, which are its discussion of ART-05. That text named the later revisions D3 r5 and D3 r6. Before the grep, the author had already seen the `D3-r6-c1n04fix-t1228-9fb17b` directory in a scoped listing. The ART:9 re-adjudication is therefore **not** independent of the spot audit's ART-05 reasoning about later revisions. It is still independent in one respect: the verdict comes from applying the sealed census-style target-based rule.
