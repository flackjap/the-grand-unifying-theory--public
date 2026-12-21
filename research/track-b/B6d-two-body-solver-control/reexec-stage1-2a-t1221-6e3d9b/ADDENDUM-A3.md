# ADDENDUM-A3 to PREREG.md — exact-arithmetic and pilot-width rules 12–13, and a dated correction (additive, **non-blind**)

Date: 2026-12-21. Task: t1221-2888a9, revision r3 (continuation of t1221-6e3d9b). Comparator revision r4.
Trigger: cross-provider review findings R1–R3 of the t1221-2888a9 r2 submission (`.lab/REVIEW.json` of this
revision; not a committed file). The reviewer showed:
* R1: a `summary.txt` token longer than 28 significant digits, beyond one unit, accepted by the r3 `Decimal`
  comparison, because Python's default decimal context rounds the subtraction to 28 digits;
* R2: an extra cell in a nonbinding `pilot.csv` row accepted, because `pilot_item` filtered rows before checking
  their width;
* R3: a counterexample to the "safety property" paragraph of ADDENDUM-A2.

**Relation to earlier rules.** This addendum leaves `PREREG.md` (SHA-256
`d0201398fc80b44d1579dda6eefea4d41f687404a48a4752c9f2932635984f18`), `ADDENDUM-A1.md` r2 (`bcb027b5…`) and
`ADDENDUM-A2.md` (`4c02a463…`) unchanged. None of them is edited. Rules 12–13 continue A2's numbering. They change
no binding item, tolerance value, normalisation, verdict category, governing-rule order or preregistered control
(C1–C4). Rule 12 states how the sealed tolerance of PREREG §5 ("within one unit of its last printed decimal") is
evaluated. Rule 13 extends A2 rule 9, whose own text already requires the width check in "every CSV item", to the
two-column `pilot.csv`.

**Non-blind disclosure.** These rules and the correction were written **after** every regenerated output, item
verdict and governing verdict of t1221-6e3d9b had been seen, and after the reviewer's mutation results. They cannot
be blind.

## 1. Dated correction (2026-12-21) to the ADDENDUM-A2 "Safety property" paragraph

ADDENDUM-A2 states: "Each rule only makes a comparison stricter. On any input it can turn a REPRODUCED-* verdict
into NOT-REPRODUCED, and nothing else." **That universal statement is false and is withdrawn.** Two counterexamples
exist:

1. **Rule 11 against the r2 floating-point implementation.** r2 accepted iff
   `abs(float(a) - float(b)) <= 10**-d + 1e-12`. Floating-point subtraction can overestimate the exact difference
   by more than `1e-12`. For `a = 100000.1`, `b = 100000.0` ($d = 1$), the exact difference is $10^{-1}$, which the
   sealed rule accepts. The float difference is `0.10000000000582077`, which exceeds `0.1 + 1e-12`, so r2 rejected
   it. r3 and r4 accept it (WITHIN-TOLERANCE). Relative to the r2 *implementation*, rule 11 can therefore turn a
   NOT-REPRODUCED into a REPRODUCED-WITHIN-TOLERANCE.
2. **Rule 9 and the operational category.** A short CSV row made r2 raise `IndexError`, which ADDENDUM-A1 rule 5
   classifies as NOT-EXECUTED. Under rule 9 the same input is NOT-REPRODUCED (control Y2). Both are failing
   verdicts, but the transition is NOT-EXECUTED → NOT-REPRODUCED, not REPRODUCED-* → NOT-REPRODUCED.

**Corrected statement [DERIVATION].** Premises: PREREG §5 (the tolerance is the mathematical set
$|t_\text{regen} - t_\text{committed}| \le 10^{-d}$), A2 rules 9–11, and rules 12–13 below.
* Rules 9, 10 and 13 add rejection paths that run before any value comparison and remove no check. Relative to the
  previous implementation, they can turn REPRODUCED-* into NOT-REPRODUCED, and NOT-EXECUTED (raised exception) into
  NOT-REPRODUCED. They cannot produce a REPRODUCED-* verdict.
* Rules 11 and 12 do **not** claim monotonicity relative to any earlier implementation. Their claim is that the
  comparator now evaluates the sealed mathematical set exactly. Relative to r2 (float plus `1e-12`) the acceptance
  set differs in both directions: r2 accepted some out-of-set inputs (Y8, Y12) and rejected some in-set inputs
  (control Z6). Relative to r3 (28-digit `Decimal`), the r4 acceptance set is a subset: r3 accepted some out-of-set
  inputs with more than 28 significant digits (Z1, Z3), and every in-set input is accepted by both. (A rounded
  `Decimal` subtraction is monotone in the exact difference, so an exact difference at or below the unit cannot be
  rounded above it.)
* **What is observed on these records [NUMERICAL_OBSERVATION].** On the complete t1221-6e3d9b run, r2, r3 and r4
  give identical item verdicts, governing verdicts and `cmp_*.txt` detail files. The non-monotonicity above
  concerns other inputs, not these records.

## 2. Rules (added)

12. **Exact rational evaluation of the unit rule (PREREG §5: "within one unit of its last printed decimal").** A
    pair of numeric tokens (each matching the `NUM` pattern of `compare.py`, `[-+]?\d+\.\d+|[-+]?\d+`) is compared
    as exact rationals built from the printed strings (Python `fractions.Fraction`). A pair passes iff
    $|t_\text{regen} - t_\text{committed}| \le 10^{-d}$, where $d$ is the number of digits after the decimal point
    of the committed token, evaluated without any rounding step. This supersedes only the *implementation* note of
    A2 rule 11 (`decimal.Decimal` in the default context). The tolerance, the boundary-equality rule and the
    choice of unit are those of A2 rule 11, unchanged.
13. **Row width in S2-pilot (A2 rule 9 applied to the remaining CSV item).** Every data row of both the
    regenerated and the committed `pilot.csv` must have exactly as many cells as that file's header. This is checked
    on the complete files, after the header comparison and before the two binding keys are selected. A violation
    makes S2-pilot NOT-REPRODUCED with the diagnostic `malformed row`. The value comparison stays restricted to the
    two preregistered fields `pilot_final_n` and `pilot_final_converged` (PREREG §5; A1 rule 6).

The disclosed integer-token property of the sealed text rule (for $d = 0$ one unit is 1; ADDENDUM-A2) is unchanged
and not tightened.

Rules 12–13 and the correction are checked by controls Z1–Z7 in
`sim/lab/b6d/reexec_stage1_2a_t1221-6e3d9b/checker.py` (`data/lab/b6d/reexec_stage1_2a-t1221-6e3d9b/checker_log.txt`).
Their discrimination against the superseded comparators r3 and r2 is reproducible from committed files with
`discriminate_r3.py` (`superseded/compare_r3.py` and `superseded/compare_r2.py`, both SHA-256 pinned), and is logged
in `data/lab/b6d/reexec_stage1_2a-t1221-6e3d9b/z_controls_on_r3_r2.txt`.
