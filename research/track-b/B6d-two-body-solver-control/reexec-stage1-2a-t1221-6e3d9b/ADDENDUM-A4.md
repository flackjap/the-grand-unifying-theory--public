# ADDENDUM-A4 to PREREG.md — affirmative receipt evidence and the unit-rule evaluation domain, rules 14–15, and a dated correction (additive, **non-blind**)

Date: 2026-12-21. Task: t1221-ce8775 (continuation of t1221-2888a9, itself a continuation of t1221-6e3d9b).
Comparator revision r5. Trigger: cross-provider review findings R1–R2 of the t1221-2888a9 r3 submission (carried in
`.lab/CONTINUATION.json` of this task; not a committed file). The reviewer showed:
* R1: a receipt with `stdout_tail` and `killed_at_cap` deleted was counted as clean, because `phase_status` read
  both through `r.get()` defaults. Both governing verdicts stayed REPRODUCED-BYTE-IDENTICAL, and `checker.py` exited 0.
* R2: on the recorded interpreter (Python 3.14.8, `sys.get_int_max_str_digits() == 4300`) the r4 `unit_ok`, which
  builds `fractions.Fraction` from the printed token, raised `ValueError` for a token with 4304 integer digits
  after scaling. A3 §1 and A3 rule 12 claimed that r4 accepts every in-set token, and that claim is false.

**Relation to earlier rules.** This addendum leaves `PREREG.md` (SHA-256
`d0201398fc80b44d1579dda6eefea4d41f687404a48a4752c9f2932635984f18`), `ADDENDUM-A1.md` r2 (`bcb027b5…`),
`ADDENDUM-A2.md` (`4c02a463…`) and `ADDENDUM-A3.md` (`ae5020d1…`) unchanged. None of them is edited. Rules 14–15
continue A3's numbering. They change no binding item, tolerance value, normalisation, verdict category,
governing-rule order or preregistered control (C1–C4).
* Rule 14 states what the existing A1 rule 2 already requires: affirmative evidence of a clean execution.
* Rule 15 replaces only the *implementation note* of A3 rule 12, which named `fractions.Fraction`. The evaluated
  set is the sealed one of PREREG §5 and is unchanged.

**Non-blind disclosure.** These rules were written **after** every regenerated output, item verdict and governing
verdict of t1221-6e3d9b had been seen, and after the reviewer's mutation results. They cannot be blind.

## 1. Dated correction (2026-12-21) to ADDENDUM-A3 §1 and rule 12

ADDENDUM-A3 §1 states that "every in-set input is accepted by both" r3 and r4, and that the r4 acceptance set is the
sealed set. **For r4 this is withdrawn as a universal statement.** It holds only for tokens whose conversion
succeeds. `Fraction(str)` converts through `int(str)`, which raises `ValueError` when a digit string exceeds
`sys.get_int_max_str_digits()`. Under ADDENDUM-A1 rule 5 that exception made the item NOT-EXECUTED, a failing
verdict, even for a token inside the sealed set. The R2 counterexample is `'0.0083' + '0'*4300` against `0.0082`,
which is exactly one unit apart. The A3 rounding argument for r3 (a rounded `Decimal` difference is monotone in the
exact difference) remains valid wherever the arithmetic succeeds.

**Corrected statement [DERIVATION].** Premises: PREREG §5 (the tolerance is the set
$|t_\text{regen} - t_\text{committed}| \le 10^{-d}$), A1 rule 5, A3 rule 12 and rule 15 below.
* r4 evaluated the sealed set exactly for every pair whose `Fraction` conversions succeeded. Pairs outside that
  domain gave NOT-EXECUTED. That is a failing verdict, never a pass, but it is not the verdict the sealed rule
  gives.
* r5 (rule 15) evaluates the sealed set exactly for every pair of `NUM` tokens that the process can hold in memory
  as `Decimal` values. The residual operational domain limit is memory (`MemoryError`), plus the implementation
  bound `decimal.MAX_PREC` (999999999999999999 on 64-bit builds) on the context precision. Under A1 rule 5, a
  failure in that residual domain makes the item NOT-EXECUTED. It is never a pass. No claim is made beyond the
  tested lengths (controls W15–W18, up to 100006 characters).
* Other integer conversions of file content are still subject to the interpreter's int-string limit. These are
  `int(r["cap"])` and `int(s["converged"])` in the X-bound recomputation. A cell longer than the limit raises,
  and under A1 rule 5 the item is NOT-EXECUTED, a failing verdict. This is disclosed and not changed, because the
  sealed comparison of those class-E cells is exact string equality in S2-ladder in any case.

## 2. Rules (added)

14. **Affirmative receipt evidence (A1 rule 2 made explicit).** A receipt is clean only if all of these hold:
    * the field `killed_at_cap` is present and is the Boolean `false`. `true` means "killed at cap". Any other
      value, including `null`, `0` or the string `"false"`, is malformed;
    * the field `stdout_tail` is present and is a list of strings containing no `SKIP` token;
    * the field `exit` is present and is an integer, not a Boolean. It is 0, or 7 for the stage-1 pilot
      (A1 rule 2);
    * the field `prereg_sha256` is present and equals the sealed digest read from `PREREG.sha256.txt`. If the
      sealed digest cannot be read, no receipt is clean.

    A missing or malformed field makes the phase not clean. Its diagnostic names the field (`receipt field <name>
    missing` or `receipt field <name> malformed`). Under A1 rule 3 every item that depends on the phase is then
    NOT-EXECUTED. This rule can only move an item from REPRODUCED-* to NOT-EXECUTED. Through A1 rule 4 it can also
    move an item from REPRODUCED-* to NOT-REPRODUCED, when a genuine mismatch lies in rows of other, cleanly
    executed phases. It cannot produce a REPRODUCED-* verdict. Applied to the r4 behaviour, it turns a raised
    `TypeError` (a non-string `stdout_tail` element) into a named NOT-EXECUTED without an exception.
15. **Unit-rule evaluation without the int-string limit.** The sealed unit rule (PREREG §5; A2 rule 11; A3 rule 12)
    is evaluated with `decimal.Decimal` values built from the printed tokens. Construction from a string is exact.
    The subtraction runs in a local context with precision `len(t_regen) + len(t_committed) + 3`, which exceeds the
    digit count of any exact difference of two `NUM` tokens. The exponent range is maximal, and the signals
    `Inexact` and `Rounded` are trapped, so any rounding step would raise (A1 rule 5) rather than pass. The
    comparison with $10^{-d}$ is exact. The tolerance, the boundary-equality rule, the committed-token unit and the
    `NUM` pattern are unchanged. Equivalence with exact rational evaluation inside `Fraction`'s domain is
    cross-checked by control W19, which uses 20000 seeded pairs including 5000 exact-boundary pairs.

The disclosed integer-token property of the sealed text rule (for $d = 0$ one unit is 1; ADDENDUM-A2) is unchanged
and not tightened.

Rules 14–15 and the correction are checked by controls W0–W19 in
`sim/lab/b6d/reexec_stage1_2a_t1221-6e3d9b/checker.py` (`data/lab/b6d/reexec_stage1_2a-t1221-6e3d9b/checker_log.txt`).
Their discrimination against the superseded comparator r4 can be reproduced from committed files with
`discriminate_r4.py` (`superseded/compare_r4.py`, SHA-256 pinned). The script checks expected patterns that were
written before its first run, and exits 0 only if they match. Its full log stays in the task scratch area.
