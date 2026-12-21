# ADDENDUM-A1 to PREREG.md — operational-coverage and comparison rules (additive, **non-blind**), revision r2

Date: 2026-12-21. Task: t1221-2888a9 (continuation of t1221-6e3d9b).
Trigger, r1: cross-provider review finding R2 of t1221-6e3d9b (the comparator mishandles operational gaps).
Trigger, r2: cross-provider review findings R1–R4 of t1221-2888a9 r0. These are `.lab/REVIEW.json` of this
revision, which is not a committed file.

**Revision history.** r1 of this addendum had SHA-256
`d5145e9da5573372dc90b9ee92de29699aa3f39d4d8518fcaaa5865c3dc53cd7`. r1 was never integrated. The cross-provider
reviewer showed that r1's rule 4 overrode the explicit S2-secondary rule of PREREG §5. That override was not
additive. r2 is listed below. The hash of r2 is in `ADDENDUM-A1.sha256.txt`. r2 makes these changes:
* it narrows rule 4 by adding rule 4a;
* it adds rules 6–8;
* it leaves rules 1–3 and 5 unchanged.

**Non-blind disclosure.** r1 and r2 were both written **after** every regenerated output, item verdict and governing
verdict of t1221-6e3d9b had been seen. Neither can be blind.

What the addendum does not change:
* `PREREG.md` (SHA-256 `d0201398fc80b44d1579dda6eefea4d41f687404a48a4752c9f2932635984f18`, still verified by
  `PREREG.sha256.txt`);
* any binding item, tolerance value, normalisation, verdict category, governing-rule order or preregistered
  control (C1–C4).

It does two things. It makes precise *when* an item counts as executed (PREREG §5, last paragraph). And it fixes
how sealed rules apply where the sealed text was implemented loosely (rules 6–8).

**Safety property.** Every rule below meets one of three conditions. It selects exactly the sealed comparison on a
complete run. Or it can only move a verdict between NOT-EXECUTED and NOT-REPRODUCED. Or it makes a comparison
stricter. No rule can turn a NOT-REPRODUCED or NOT-EXECUTED item into a REPRODUCED-* item.

**Effect on the complete run.** All 21 receipts of t1221-6e3d9b are clean. On that run every item verdict and both
governing verdicts are unchanged: all 13 items and both governing rows are REPRODUCED-BYTE-IDENTICAL, as in r0 and
r1. Only two detail strings changed.

## Rules (added)

1. **Producing phases are transitive.** "Producing phase" in PREREG §5 means every phase whose output the item's
   file depends on, through the driver's data flow. The dependency sets are those in `compare.py` `DEPS`:
   * S1-reguard: {build, reguard, collect};
   * S1-ladder: {build, reguard, pilot, ladder, collect}, because `ladder.csv` holds reguard, pilot and ladder rows;
   * S1-verdict: all six stage-1 phases;
   * S2-gate: {build, gate, collect};
   * S2-pilot: {build, gate, collect, pilot};
   * S2-ladder: the up-front phases, all eight ladder phases and `collect#2`;
   * S2-Xbounds: the up-front phases, the six binding ladders and `collect#2`. This is the dependency of the 12
     binding cells (PREREG §5, S2-Xbounds row);
   * S2-secondary: the up-front phases, `ladder r52`, `ladder z60` and `collect#2`;
   * S2-verdict, S2-horder, S2-summary, S2-noflip: every phase up to and including `analyze`, which reads all
     ladder rows, including the secondary rows;
   * S2-diagnostics: every phase, including `diag`.
2. **Clean receipt.** A phase counts as run iff `runs.json` holds exactly one receipt for it that meets all of
   these conditions:
   * exit 0;
   * not killed at the cap;
   * no `SKIP` token in its stdout tail;
   * `prereg_sha256` equal to the sealed digest.

   One exception follows PREREG §3. A stage-1 `pilot` receipt with exit 7 counts as run, because 7 is the driver's
   NO-GO code (`sim/lab/b6d/run_b6d.py`, `cmd_pilot`, final `return`) and §3 says it "does not stop the plan".
3. **Coverage before comparison.** Coverage is classified before any comparison. If every phase in the item's set
   is clean, the sealed comparison runs unchanged. Otherwise the item is NOT-EXECUTED, except as rule 4 states.
4. **Genuine mismatches are preserved (row-partitionable items, subject to 4a).** Rule 4 applies only to S1-ladder
   (partitioned by `phase`) and S2-ladder (by `source`). It applies to S2-secondary only as rule 4a allows. It
   requires the file-writing phase (`collect` or `collect#2`) to be clean.
   * When coverage is incomplete, the sealed comparison is applied to the rows of cleanly run phases only, with
     both files filtered identically.
   * If that subset is NOT-REPRODUCED, the item is NOT-REPRODUCED. A mismatch in rows that actually ran is a
     genuine mismatch, and PREREG §1 says a NOT-REPRODUCED item is "reported as such, not reinterpreted".
   * Otherwise the item is NOT-EXECUTED.

   Disclosure: for S1-ladder and S2-ladder this rule settles how PREREG §1 interacts with the last paragraph of
   §5, and it settles it in favour of §1. It can only replace NOT-EXECUTED by NOT-REPRODUCED. Both are failing
   outcomes under PREREG §6.

   4a. **(r2) The explicit S2-secondary rule prevails.** PREREG §5 (S2-secondary row) says the item is
   "NOT-EXECUTED if either secondary ladder phase did not run". If `ladder r52` or `ladder z60` is not clean
   (rule 2), S2-secondary is NOT-EXECUTED, whatever the rows of the other secondary phase contain. A genuine
   mismatch in the rows of the phase that did run is still reported, through S2-ladder under rule 4. If both
   secondary ladders are clean but another dependency is not, rule 4 applies to the secondary rows.
5. **Exceptions are operational.** An exception raised while comparing an item makes the item NOT-EXECUTED, with
   the exception named in the detail. Descriptive timing reporting must tolerate missing files.
6. **(r2) S2-pilot row structure.** PREREG §5 N0 requires an identical row count and order. S2-pilot selects the
   rows `pilot_final_n` and `pilot_final_converged`. The full `pilot.csv` row sets differ between the r0 and r3
   driver formats, as PREREG §4 records. N0's row count and order therefore apply to the selected binding rows.
   Before any value is compared, three conditions must all hold, or the item is NOT-REPRODUCED and the diagnostic
   names the failure:
   * the `pilot.csv` headers are identical;
   * each binding key occurs exactly once in each file;
   * the two keys appear in the same relative order in both files.
7. **(r2) Exact columns in derived files.** The sealed class-E list of PREREG §5 (for example `cap` and `n_*`)
   applies in every file, including the derived `verdict.csv` (both stages) and `horder.csv`. Class V applies only
   to numeric columns outside that list.
   * In the stage-1 `verdict.csv`, PREREG §5 assigns class V only to the `value` column. The key columns `R0`,
     `item` and `cap` are exact.
   * In the stage-2a `verdict.csv` and `horder.csv`, the key column `R0` and the 0/1 flag `all_converged` (the
     analogue of the sealed class-E `converged`) are exact.

   This rule only tightens comparisons.
8. **(r2) Byte identity means raw bytes.** S2-summary is REPRODUCED-BYTE-IDENTICAL only if the raw bytes are
   equal (PREREG §5: "bytes; else line-by-line"). When raw bytes differ and the sealed line-by-line fallback
   succeeds, the item is REPRODUCED-WITHIN-TOLERANCE, even if every line's content is identical, as with a
   line-terminator change. The line-based items S2-noflip and the CSV items keep their sealed meaning: line or
   cell identity after N0.

Rules 1–5 are checked by the operational-gap controls G1–G11. Rules 4a and 6–8 are checked by the review-finding
controls X1–X10. Both sets are in `sim/lab/b6d/reexec_stage1_2a_t1221-6e3d9b/checker.py`, and their results are in
`data/lab/b6d/reexec_stage1_2a-t1221-6e3d9b/checker_log.txt`.
