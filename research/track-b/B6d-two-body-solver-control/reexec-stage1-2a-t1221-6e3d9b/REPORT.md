# B6d stage 1 + stage 2a — pre-registered same-host re-execution: report r5 (tasks t1221-6e3d9b → t1221-2888a9 → t1221-ce8775)

Revision history of this record:
* **r0**: t1221-6e3d9b, the re-execution itself.
* **r1**: t1221-2888a9 r0. It closed the review findings of t1221-6e3d9b and introduced comparator r1 and
  ADDENDUM-A1 r1.
* **r2**: t1221-2888a9 r1. It closed review findings R1–R5 of t1221-2888a9 r0, and introduced comparator r2 and
  ADDENDUM-A1 r2.
* **r3**: t1221-2888a9 r2. It closed review findings R1–R4 of t1221-2888a9 r1 (§2d). It introduced comparator r3
  and ADDENDUM-A2, which adds rules 9–11. The superseded comparator r2 is committed in `superseded/compare_r2.py`.
* **r4**: t1221-2888a9 r3. It closes review findings R1–R3 of t1221-2888a9 r2 (§2e). It introduces
  comparator r4 and ADDENDUM-A3, which adds rules 12–13 and a dated correction withdrawing the A2 "safety
  property". PREREG, ADDENDUM-A1 r2 and ADDENDUM-A2 are unchanged. The superseded comparator r3 is committed in
  `superseded/compare_r3.py`.
* **r5**: t1221-ce8775, this report. It closes review findings R1–R2 of t1221-2888a9 r3 (§2f). It introduces
  comparator r5 and ADDENDUM-A4, which adds rules 14–15 and a dated correction to the A3 acceptance statement.
  PREREG and ADDENDUM-A1…A3 are unchanged. The superseded comparator r4 is committed in
  `superseded/compare_r4.py`. No solver phase was run.

## 0. Governing verdict (PREREG §6, with ADDENDUM-A1 r2 and ADDENDUM-A2…A4)

| family | binding items | governing verdict |
|---|---|---|
| stage 1 (iteration-cap control on G_ref) | S1-reguard, S1-ladder, S1-verdict | **REPRODUCED-BYTE-IDENTICAL** |
| stage 2a (converged solves G_h16, G_h32, G_r80, R0=24) | S2-gate, S2-pilot, S2-ladder, S2-verdict, S2-horder, S2-diagnostics, S2-summary, S2-Xbounds, S2-noflip, S2-secondary | **REPRODUCED-BYTE-IDENTICAL** |

**[DERIVATION]** Premises: the 13 item verdicts in §3, produced by comparator r5, and step 4 of the PREREG §6
rule. "Byte-identical" has a precise meaning for each item:
* For the CSV items it means every cell is identical after the pre-declared normalisation N0, which drops the
  timing columns `wall_s` (ladder, reguard), `wall_s_max` (diagnostics) and the gate `attempt` id. Since r3, every
  row of both files must also have its header's width (A2 rule 9). Since r4 this includes every row of both
  complete `pilot.csv` files (A3 rule 13).
* For S2-summary it means raw-byte equality (ADDENDUM-A1 rule 8).
* For S2-noflip it means the lines are identical.
* For S2-Xbounds it means the recomputed margins are bit-identical.
* **S2-pilot compares only the two preregistered solver fields `pilot_final_n` and `pilot_final_converged`.** Under
  rule 6 their rows must occur once each, in the same order. Every other `pilot.csv` field is outside the binding
  comparison. That includes non-timing fields such as `formula`, `budget_s`, `pilot_killed`, `pilot_exit`,
  `pilot_done_marker` and `pilot_ok`, as well as the timing and decision fields (PREREG §4–§5).

Comparators r1→r4 were revised to implement the sealed rules more faithfully (§2a, §2d, §2e). The earlier claim
that each revision is uniformly "stricter" than the previous one is **withdrawn for r2→r3** (ADDENDUM-A3 §1; §2e
R3): relative to the r2 floating-point implementation, the exact unit rule also accepts some inputs r2 rejected.
On this complete run no revision changes an item verdict or a governing verdict. Under r5 every `verdicts.csv`
and `cmp_*.txt` file is byte-identical to its r4 version (checked with `cmp` against a scratch snapshot, and by
control W0). Under r4 every `verdicts.csv` and
`cmp_*.txt` file is byte-identical to its r3 version, and those were byte-identical to r2
**[NUMERICAL_OBSERVATION]**, checked with `cmp` against scratch copies taken before each edit.

**Scope (N3).** This record shows only one thing. The committed solver and drivers, re-run unchanged on one host
and toolchain (Apple clang 21.0.0 arm64; Python 3.14.8 in the author run), regenerate the committed stage-1 and
stage-2a **binding fields**. It says nothing about:
* SOR algebraic error (B6D-11 stays open);
* discretisation or box error, or continuum and joint (L, h) limits;
* boundary-condition dependence (stage 2b/2c);
* other R0, hosts, compilers or optimisation levels;
* physical force laws or the Dynamic-Space Hypothesis.

A model-specific outcome here cannot be generalised to the foundational hypothesis. Register status and Kind
fields, and the technical-report and article text, are not edited. Promotion stays blocked by OD-007 and OD-010.

## 1. Question and pre-registered conditions

**Question.** With the review findings resolved, do the committed records support a governing reproduction
verdict for stage 1 and stage 2a under the sealed rules? Which register entries (B6D-01…B6D-12) do the binding
fields cover?

**Success and failure conditions** (`.lab/TASK.json`; fixed before this revision ran anything):
* `PREREG.md` is unchanged: `shasum -a 256 -c PREREG.sha256.txt` → `OK` (SHA-256 `d0201398fc80b44d…`).
* ADDENDUM-A1 r2 only adds rules or narrows the additions of A1 r1. It carries its own hash, verified by
  `ADDENDUM-A1.sha256.txt`: `bcb027b5…` (r1 was `d5145e9d…`). It is unchanged in r3.
* (r3) ADDENDUM-A2 only adds rules (9–11). It carries its own hash, verified by `ADDENDUM-A2.sha256.txt`
  (`4c02a463…`), and is unchanged in r4. Its "safety property" paragraph is withdrawn by ADDENDUM-A3 §1.
* (r4) ADDENDUM-A3 only adds rules (12–13) and a dated correction of a non-rule statement. It carries its own
  hash, verified by `ADDENDUM-A3.sha256.txt` (`ae5020d1…`).
* `checker.py` exits 0. All negative controls are rejected with a named diagnostic. The gap controls and
  review-finding controls behave as stated.
* No tolerance, binding item, verdict category or preregistered control is changed.
* There is no new solver run, because no finding needed one.
* The three repository checks pass, and the patch stays within 60 files and 2 MB.

Failure would be any of these:
* a changed threshold, item or category;
* weakened verification code;
* a finding without a disposition;
* a CONTESTED finding without primary evidence;
* a generalised scope;
* writes out of scope;
* a failing check.

## 2. Review findings and dispositions

### 2f. (newest) Review of t1221-2888a9 r3 (cross-provider; findings R1–R2), addressed in revision r5

Source: the review carried in `.lab/CONTINUATION.json` of task t1221-ce8775, which is not a committed file. Its
verdict was "revise". It reproduced all 13 binding comparisons, both governing verdicts, the four hash checks, the
controls, the checker (64 PASS), the r3/r2 discrimination and the three repository checks. Its two findings are
both accepted. Status vocabulary of the task: RESOLVED, DISCLOSED-OPEN or CONTESTED. Both counterexamples were
first reproduced on the pinned r4 comparator before r5 was written **[NUMERICAL_OBSERVATION]**
(`discriminate_r4.py`: W3 is the R1 case and W15 the R2 case).

| id | sev. | status | what was done | changed file and section |
|---|---|---|---|---|
| R1 | major | **RESOLVED** | `phase_status()` now requires affirmative evidence (A4 rule 14). `killed_at_cap` must be present and the Boolean `false`. `stdout_tail` must be present and a list of strings. `exit` must be present and an `int`, not a `bool`. `prereg_sha256` must be present and equal the sealed digest. An unreadable sealed digest makes no receipt clean. This closes a further absence-as-clean path that the reviewer did not name: r4 skipped the hash test when `want_hash` was `None`. A missing or malformed field gives NOT-EXECUTED for every dependent item, with a diagnostic that names the field. Separate missing-field controls: W1 `killed_at_cap`, W2 `stdout_tail`, W3 both (the reviewer's case), W4 `exit`, W5 `prereg_sha256`. Malformed-field controls: W6–W8 (`killed_at_cap` = `None`, `0`, `"false"`), W9–W10 (`stdout_tail` = `"ok"`, `[None]`), W11–W12 (`exit` = `False`, `"0"`). Stage-2a case: W13. Unavailable digest: W14. The affected governing verdicts are checked in each control: stage 1 is NOT-EXECUTED and stage 2a unaffected in W1–W12, the reverse in W13, and both NOT-EXECUTED in W14. The complete records are unchanged: W0 re-renders all 15 `cmp_*.txt` files byte for byte, and `cmp` against the pre-r5 snapshot agrees. | `compare.py` `phase_status` and r5 docstring; `ADDENDUM-A4.md` rule 14; `checker.py` `section_w` (W0–W14); `checker_log.txt` §W; `discriminate_r4.py` output |
| R2 | minor | **RESOLVED** | Both requested actions were taken. (a) The A3 §1/rule 12 universal acceptance statement for r4 is withdrawn by a dated correction (ADDENDUM-A4 §1). The statement now holds only inside `Fraction`'s conversion domain, and outside it r4 gave NOT-EXECUTED. A3 is not edited. (b) `unit_ok()` now evaluates the sealed rule exactly without the int-string limit. It builds `decimal.Decimal` values from the printed strings, in a local context with precision `len(a)+len(b)+3` and with `Inexact`/`Rounded` trapped (A4 rule 15). The residual operational domain is memory, and a failure there is NOT-EXECUTED under A1 rule 5. The sealed tolerance is unchanged. Boundary controls beyond the runtime limit (4300 on this interpreter): W15, the reviewer's case `0.0083`+4300 zeros, exactly one unit, is WITHIN-TOLERANCE. W16, beyond by 10⁻⁴³⁰⁴, is NOT-REPRODUCED. W17, lower side with 4400 nines, is NOT-REPRODUCED. W18, 100006 characters at exactly one unit, is WITHIN-TOLERANCE. W19 cross-checks `unit_ok` against exact `Fraction` evaluation on 20000 seeded pairs, 5000 of them exact-boundary pairs, with 0 mismatches. The remaining int conversions of file content (`cap`, `converged` in the X-bound recomputation) are disclosed in A4 §1. They can only raise, giving NOT-EXECUTED, a failing verdict. | `compare.py` `unit_ok`; `ADDENDUM-A4.md` §1 and rule 15; `checker.py` `section_w` (W15–W19); `checker_log.txt` §W; `discriminate_r4.py` output |

**Discrimination evidence for r4→r5 [NUMERICAL_OBSERVATION]**, reproducible from committed files with
`python3 -I -B sim/lab/b6d/reexec_stage1_2a_t1221-6e3d9b/discriminate_r4.py` (exit 0, "DISCRIMINATION AS
EXPECTED"; the full log stays in scratch to keep the patch within the file limit). The expected patterns were written into the script before its first run. On the
superseded r4 comparator (`superseded/compare_r4.py`, SHA-256 `d6f7708f…`):
* W1–W3, W6, W7, W9, W11, W13 and W14 are false passes: both governing verdicts stay REPRODUCED-*.
* W10 raises `TypeError` outside the comparison try-block.
* W15–W18 give NOT-EXECUTED (`ValueError`) where the sealed rule gives a value verdict.
* W4, W5, W8 and W12 give the correct failing verdict without the r5 diagnostic.
* W0 and W19 pass.

Comparator r5 passes all of W0–W19 (`checker_log.txt`, 85 PASS, 0 FAIL).

**What r5 changes, relative to r4 [DERIVATION]** (premises: A1 rules 2–5, A4 rules 14–15):
* Rule 14 adds rejection paths before any comparison. It can move REPRODUCED-* to NOT-EXECUTED, or, through A1
  rule 4, to NOT-REPRODUCED. It can also replace a raised exception with a named NOT-EXECUTED. It cannot produce a
  REPRODUCED-* verdict.
* Rule 15 leaves the evaluated set unchanged and enlarges the domain where it is evaluated. Relative to r4 it can
  move NOT-EXECUTED (an operational exception) to REPRODUCED-WITHIN-TOLERANCE or to NOT-REPRODUCED, and only for
  tokens that r4 could not convert. This is disclosed as a non-monotone change in the operational category, in the
  same sense as A3 §1 item 2.

### 2e. Review of t1221-2888a9 r2 (cross-provider; findings R1–R3), addressed in revision r4

The reviewer reproduced all 13 binding comparisons, both governing verdicts, the hashes, the checker, the controls,
the r2 discrimination and the three repository checks. The reviewer also found two remaining comparator false
passes (R1, R2) and disproved the universal safety statement of ADDENDUM-A2 (R3). Every finding is accepted. None
is contested. The reviewer's three counterexamples were first reproduced in scratch before any edit
**[NUMERICAL_OBSERVATION]**: `Decimal` at the default 28-digit context accepts the R1 token, and
`abs(100000.1 - 100000.0)` in float is `0.10000000000582077`.

| id | sev. | disposition | what was done | primary-source locator |
|---|---|---|---|---|
| R1 | major | **ACCEPTED-AND-FIXED** | `unit_ok()` now builds `fractions.Fraction` values from the printed tokens and compares $\lvert\Delta\rvert \le 1/10^{d}$ exactly, with no rounding step (A3 rule 12). The sealed tolerance, the boundary-equality rule and the committed-token unit are unchanged. New controls: Z1 (the reviewer's case, `0.0083` + 32 zeros + `1`, rejected), Z2 (the exact-boundary companion, `0.0083` + 32 zeros, accepted as WITHIN-TOLERANCE), Z3 (lower side, `0.0080` + 40 nines, one unit + 10⁻⁴⁴ below, rejected). | `PREREG.md` line 126 ("within one unit of its last printed decimal"); `compare.py` `unit_ok`; `ADDENDUM-A3.md` rule 12; `checker_log.txt` Z1–Z3; `z_controls_on_r3_r2.txt` (r3 fails Z1, Z3) |
| R2 | minor | **ACCEPTED-AND-FIXED** | `pilot_item()` now applies `malformed_rows()` to both complete `pilot.csv` files after the header check and before the binding keys are selected (A3 rule 13). A failure gives NOT-REPRODUCED with diagnostic `malformed row`. The value comparison stays restricted to `pilot_final_n` and `pilot_final_converged`. New controls: Z4 (the reviewer's case, `pilot_start_utc,EXTRA,…`), Z5 (a short nonbinding row, `pilot_killed`). | `ADDENDUM-A2.md` rule 9 ("In every CSV item, every data row…"); `compare.py` `pilot_item`; `ADDENDUM-A3.md` rule 13; `checker_log.txt` Z4–Z5; `z_controls_on_r3_r2.txt` (r3 fails Z4, Z5) |
| R3 | minor | **ACCEPTED-AND-FIXED** (by dated correction) | The A2 "safety property" and the §2d safety paragraph below are withdrawn, without editing ADDENDUM-A2 (its hash is unchanged). ADDENDUM-A3 §1 (dated 2026-12-21) separates two claims. (a) **Preservation of the sealed mathematical rule**: r4 evaluates the PREREG §5 set exactly. (b) **Monotonicity relative to an earlier floating-point implementation**: this does not hold for r2→r3. r2 rejected the in-set case `100000.1` vs `100000.0`, and the row-width rule moves Y2 from NOT-EXECUTED to NOT-REPRODUCED. Rules 9, 10 and 13 only add rejection paths. The r3→r4 change of rule 12 shrinks the acceptance set to the sealed set. The observed equality of outcomes on these particular records is retained as a NUMERICAL_OBSERVATION. New controls: Z6 (the reviewer's case, accepted by r4 and r3, rejected by r2), Z7 (two units at 10⁵, rejected). | `ADDENDUM-A2.md` "Safety property" paragraph (withdrawn); `ADDENDUM-A3.md` §1; `compare.py` docstring correction; `checker_log.txt` Z6–Z7; `z_controls_on_r3_r2.txt` (r2 fails Z6); `y_controls_on_r2.txt` Y2 (NOT-EXECUTED on r2) |

**Discrimination evidence for r3→r4 [NUMERICAL_OBSERVATION]**, reproducible from committed files with
`python3 -I -B sim/lab/b6d/reexec_stage1_2a_t1221-6e3d9b/discriminate_r3.py` (exit 0, "DISCRIMINATION AS
EXPECTED", `z_controls_on_r3_r2.txt`). The expected patterns were written into the script before its first run.
* On the superseded r3 comparator (`superseded/compare_r3.py`, SHA-256 `459dbb5a…`, equal to the r3 hash in §2c):
  Z1, Z3 (credited as REPRODUCED-WITHIN-TOLERANCE) and Z4, Z5 (credited as REPRODUCED-BYTE-IDENTICAL) are false
  passes. Z2, Z6 and Z7 pass.
* On the superseded r2 comparator (`superseded/compare_r2.py`, `7749b2a0…`): Z1, Z3, Z4 and Z5 are false passes.
  Z6 is rejected although it lies inside the sealed set. Z2 and Z7 pass.
* Comparator r4 passes all of Z1–Z7 (`checker_log.txt`).

**Corrected safety statement [DERIVATION]** (premises: PREREG §5, A2 rules 9–11, A3 rules 12–13 and §1):
* Rules 9, 10 and 13 add rejection paths before any value comparison and remove no check. Relative to the previous
  implementation they can move REPRODUCED-* → NOT-REPRODUCED and NOT-EXECUTED (an exception) → NOT-REPRODUCED.
  They can never produce a REPRODUCED-* verdict.
* Rule 12 (r4) makes the acceptance set of the unit rule equal to the sealed set. Relative to r3 it is a subset:
  rounding a `Decimal` difference to 28 digits is monotone and leaves the one-digit unit fixed, so every in-set
  input was also accepted by r3. Relative to r2 the sets differ in both directions (Y8, Y12 versus Z6).
* No universal monotonicity claim relative to r2 is made.

### 2d. Review of t1221-2888a9 r1 (cross-provider; findings R1–R4), addressed in revision r3

The reviewer reproduced all 13 binding comparisons, both governing verdicts, the checker, the controls and the
three repository checks. The reviewer also found three comparator false positives (R1–R3) and a provenance gap
(R4). Every finding is accepted. None is contested.

| id | sev. | disposition | what was done | primary-source locator |
|---|---|---|---|---|
| R1 | major | **ACCEPTED-AND-FIXED** | `csv_item` built rows from header-indexed cells, so extra cells were silently discarded, and a short row raised IndexError, which made the item NOT-EXECUTED. r3 adds `malformed_rows()`: every data row of both files must have exactly the header's cell count. This is checked before dropping and filtering, and a failure gives NOT-REPRODUCED with the diagnostic `malformed row` (A2 rule 9). The same check is applied to both ladders that `xbounds_item` reads, because its `DictReader` would otherwise pad or absorb cells. New controls: Y1 (the reviewer's case, `,EXTRA` on the first S1 `verdict.csv` row), Y2 (a short S2 ladder row, which rejects both S2-ladder and S2-Xbounds), Y3 (an empty extra cell in `gate.csv`). | `PREREG.md` lines 93–94 (N0: "compare header, row count, row order and every remaining cell"); `compare.py` `malformed_rows`, `csv_item`, `xbounds_item`; `ADDENDUM-A2.md` rule 9; `checker_log.txt` Y1–Y3 |
| R2 | major | **ACCEPTED-AND-FIXED** | `text_lines_item` replaced numbers by a literal `#` and paired tokens with a truncating `zip`. A `#` in the text, or a missing token, therefore passed. r3 compares the numeric-token counts explicitly (diagnostic `numeric token count differs`). It then compares the ordered non-numeric segments from `NUM.split` exactly (diagnostic `skeleton differs`), and only then pairs the tokens (A2 rule 10). New controls: Y4 (the reviewer's case: the first `thr 0.02000` becomes `thr #`), Y5 (the last threshold token of section (ii) deleted), Y6 (the same token replaced by `#`), Y7 (`thr 0.02000` becomes `thr=0.02000`, same token count, segment check). In each control both S2-summary and S2-noflip must be NOT-REPRODUCED. | `PREREG.md` line 126 (S2-summary: "non-numeric skeleton exact, each numeric token within one unit…") and line 128 (S2-noflip); `compare.py` `text_lines_item`; `ADDENDUM-A2.md` rule 10; `checker_log.txt` Y4–Y7 |
| R3 | minor | **ACCEPTED-AND-FIXED** | The `+ 1e-12` float allowance is removed. `unit_ok()` compares the printed tokens as exact `decimal.Decimal` values, and accepts iff the difference is at most one unit of the committed token's last printed decimal, with equality allowed (A2 rule 11). New controls: Y8 (the reviewer's case, `0.0082`→`0.0083000000005`, rejected), Y9 (`0.0082`→`0.0083`, exactly at the boundary, accepted as WITHIN-TOLERANCE), Y10 (`0.0084`, rejected), Y11 (`-0.08947`→`-0.08948` on a no-flip line, at the boundary, accepted by both text items), Y12 (`-0.0894800000000005`, 5×10⁻¹⁶ beyond the boundary, rejected by both). | `PREREG.md` line 126 ("within one unit of its last printed decimal"); `compare.py` `unit_ok`; `ADDENDUM-A2.md` rule 11; `checker_log.txt` Y8–Y12 |
| R4 | minor | **ACCEPTED-AS-LIMITATION** (for r1), **ACCEPTED-AND-FIXED** (from r2 onward) | The r1 comparator was never committed, and no reversible delta to it exists. This revision cannot supply one: the r1 file is absent from the workspace and from scratch. The r1 discrimination claim and the r1→r2 file-difference claims are therefore relabelled **author-reported, independently unverified** (§2c). Run without an r1 copy, `discriminate_r1.py` now exits 3 and names the missing input, instead of raising FileNotFoundError. For the r2→r3 step, the superseded comparator is committed verbatim as `superseded/compare_r2.py` (SHA-256 `7749b2a0…`, equal to the r2 `compare.py` hash recorded in §2c). `discriminate_r2.py` runs section Y against it. | reviewer's reproduced command (exit 1, FileNotFoundError); `discriminate_r1.py` docstring and `main`; `superseded/compare_r2.py`; `discriminate_r2.py`; `y_controls_on_r2.txt` |

**Discrimination evidence for r2→r3 [NUMERICAL_OBSERVATION]**, reproducible from committed files with
`python3 -I -B sim/lab/b6d/reexec_stage1_2a_t1221-6e3d9b/discriminate_r2.py` (exit 0, "DISCRIMINATION AS
EXPECTED", `y_controls_on_r2.txt`). The superseded r2 comparator gives these results:
* **Verdict-level false positives** (an altered file credited as reproduced): Y1 and Y3 (S1-verdict and S2-gate
  REPRODUCED-BYTE-IDENTICAL); Y4, Y6, Y8 and Y12 (S2-summary, and where applicable S2-noflip,
  REPRODUCED-WITHIN-TOLERANCE).
* **Wrong failing category**: Y2. S2-ladder and S2-Xbounds become NOT-EXECUTED through an IndexError, instead of
  NOT-REPRODUCED. This is still a failing governing verdict, but it is misattributed to an operational gap.
* **Diagnostic only**: Y5. r2 already rejected a deleted trailing token, through its `#` skeleton, but without the
  token-count diagnostic.
* **Passes on r2 as well** (regression and boundary controls): Y7, Y9, Y10 and Y11.

Comparator r3 passes all of Y1–Y12 (`checker_log.txt`).

**Safety — WITHDRAWN 2026-12-21 (r4; §2e R3; ADDENDUM-A3 §1).** The r3 text read: "Rule 11 replaces the acceptance
set $\{|\Delta| \le 10^{-d} + 10^{-12}\}$ (evaluated in floating point) with the subset $\{|\Delta| \le 10^{-d}\}$
(evaluated exactly). None of these can turn a NOT-REPRODUCED or NOT-EXECUTED item into a REPRODUCED-* item." The
subset claim is false. The float-evaluated set is not $\{|\Delta| \le 10^{-d} + 10^{-12}\}$ for exact $\Delta$,
and it excludes in-set inputs such as `100000.1` vs `100000.0` (control Z6). Y2 is itself a NOT-EXECUTED →
NOT-REPRODUCED transition. The r3 "exact" evaluation also rounded at 28 digits (§2e R1). The corrected statement is
in §2e.

**Disclosed property of the sealed text rule (not changed).** For an integer token in `summary.txt`, one unit of the
last printed decimal is 1, so for example `R0=24` against `R0=25` would pass the line comparison. This is the
literal sealed rule (PREREG line 126). It is recorded in ADDENDUM-A2 and not tightened. It does not arise on this
run, because `summary.txt` is byte-identical. The CSV items compare `R0` exactly.

### 2a. Review of t1221-2888a9 r0 (cross-provider; findings R1–R5), addressed in this revision

| id | sev. | disposition | what was done | primary-source locator |
|---|---|---|---|---|
| R1 | major | **ACCEPTED-AND-FIXED** | A1 r1 rule 4 overrode the explicit S2-secondary rule; r2 adds rule 4a (sealed rule prevails); `classify()` returns NOT-EXECUTED for S2-secondary whenever `ladder r52` or `ladder z60` is not clean, while a genuine mismatch in the other secondary phase's rows is still reported through S2-ladder. New control X1 = reviewer's mixed-gap case. | `PREREG.md` line 129 (S2-secondary row); `ADDENDUM-A1.md` rule 4a and revision history; `compare.py` `classify` (r2 block); `checker_log.txt` X1 |
| R2 | major | **ACCEPTED-AND-FIXED** | `pilot_item` now checks the header, then that each binding key occurs exactly once in each file and in the same order, before comparing values (A1 rule 6). New controls X2 (reviewer's duplicate `pilot_final_n,0`) and X3 (rows reordered). | `PREREG.md` §5 lines 93–95 (N0 row count/order) and line 121 (S2-pilot row); `compare.py` `pilot_item`; `checker_log.txt` X2, X3 |
| R3 | major | **ACCEPTED-AND-FIXED** | `cls_derived` returned V for every column. r2 has `cls_s1_verdict` (only `value` is V) and an exact-column set for S2-verdict/S2-horder (sealed E list + `R0`, `all_converged`; A1 rule 7). All CSV items audited (table below). New controls X4 (reviewer's cap 5000→5000.001), X5–X7 (other exact fields inside the V tolerance), X8 (diagnostics `cap`, audit), X9 (V tolerance not tightened). | `PREREG.md` line 108 (class E list incl. `cap`), line 110 (class V scope), line 118 (S1-verdict row); `compare.py` `cls_s1_verdict`, `cls_derived`, `DERIVED_KEY_E`; `checker_log.txt` X4–X9 |
| R4 | minor | **ACCEPTED-AND-FIXED** | `summary_item` returns BYTE-IDENTICAL only on raw-byte equality; a successful fallback returns WITHIN-TOLERANCE with "raw bytes differ" (A1 rule 8). `text_lines_item` no longer says "byte-identical" for line equality. New control X10 (LF→CRLF). | `PREREG.md` line 95 ("For `summary.txt`: raw bytes") and line 126; `compare.py` `summary_item`, `text_lines_item`; `checker_log.txt` X10 |
| R5 | minor | **ACCEPTED-AS-LIMITATION** (historical claims re-qualified), with durable provenance added for r1→r2 | See §2c. | this §2b–§2c; `x_controls_on_r1.txt`; §6 items 4, 8 |

**Audit of the tolerance classes in every CSV item (R3)** **[DERIVATION]** from PREREG §5 and `compare.py` r2:

| item | file | exact (class E) | other classes |
|---|---|---|---|
| S1-reguard | `reguard.csv` | `kind`, `R`, `present`, `raw_identical`, `cfg_identical`, `n_*`, non-numeric cells | `solver_iters` I; `solver_res`, `b6c_solver_res`, `res_max`, `res_l2` R; other numeric P |
| S1-ladder, S2-ladder, S2-secondary | `ladder.csv` | sealed E list (`phase`, `source`, `job_done`, `max_iter`, `cap`, `kind`, `id`, grid geometry, `R`, `zA`, `zB`, `converged`, `solver_conv`, `n_*`) | R / I / P per PREREG §5 |
| S1-verdict | stage-1 `verdict.csv` | `R0`, `item`, `cap`, `note` (r2) | `value` V |
| S2-gate | `gate.csv` | `kind`, `R`, `cap`, `n_fields`, `converged`; non-numeric `check`, `mismatch` | `n` I; `identical` (0/1) P, so any change fails |
| S2-verdict | stage-2a `verdict.csv` | `section`, `grid`, `R0` (r2), `item`, `note`, words in `value` | `capped`, `converged`, `delta_pp`, `tail_pp`, `threshold`, `margin_pp` V |
| S2-horder | `horder.csv` | `quantity`, `R0` (r2), `all_converged` (r2), `NA` cells | all `*_h0xx`, `*_ratio_r`, `*_p`, `*_rich_p*` V |
| S2-diagnostics | `diagnostics.csv` | `grid`, `cap`, `n_solves`, `n_converged` | `iters_min`, `iters_max` I; others R (already exact for `cap` in r1; X8 confirms) |

`threshold` stays class V because PREREG §5 gives "numeric class V" for S2-verdict and does not list `threshold`
among the class-E columns. Its values (empty, 0, 0.02, 1, 1.1, 1.9, 2) are byte-identical on this run.

**Discrimination evidence for r1→r2 [NUMERICAL_OBSERVATION, author-reported, independently unverified; see §2d
R4]**: the r2 author ran `discriminate_r1.py` on a scratch copy of the superseded comparator r1 (SHA-256
`655562d6…`). The logged result is that r1 **fails** X1–X7 and X10, the four reviewer-reported defects, and passes
X8 and X9 (`x_controls_on_r1.txt`, "DISCRIMINATION AS EXPECTED"). The r1 source was never committed and is absent
from the reviewed snapshot, so the t1221-2888a9 r1 reviewer could not re-run this (exit 1, FileNotFoundError). It
stays author-reported. What *is* independently verified is that comparator r2, and now r3, passes all of X1–X10
(`checker_log.txt`).

**Safety [DERIVATION]** (premises: the code changes listed in the `compare.py` r2 docstring):
* Rule 4a can only turn a NOT-REPRODUCED into a NOT-EXECUTED for S2-secondary. S2-ladder still carries the
  mismatch, so the governing verdict stays failing.
* Rules 6–8 add rejection paths, or move BYTE-IDENTICAL to WITHIN-TOLERANCE.
* No change can produce a pass that r1 would have rejected.

### 2b. Review of t1221-6e3d9b (findings R1–R4), addressed in revision r1. Provenance is qualified under R5

The finding list and its wording below are **author-reported**. The t1221-6e3d9b review was supplied to the r1
author as `.lab/CONTINUATION.json`. That file is not committed, and it is absent both from the r1 reviewer's
snapshot and from this revision's workspace (`ls .lab/CONTINUATION.json` → no such file). Its completeness cannot
be independently verified from the repository.

| id | sev. (as reported) | disposition | what was done | locator |
|---|---|---|---|---|
| 6e-R1 | critical | **ACCEPTED-AS-LIMITATION**; owner disposition requested | In t1221-6e3d9b, `make verify` wrote `sim/verify_regressions` in-tree, outside scope. The record cannot reverse that governance failure. Since r1, every repository check runs from a scratch copy of the tree. The binary is absent from the workspace (`ls sim/verify_regressions` → no such file). The numerical evidence comes from the 21 scratch-run phases and does not depend on that build product. | `Makefile` lines 57–58; `runs.json` (21 receipts, `cwd` in scratch working copies) |
| 6e-R2 | major | **ACCEPTED-AND-FIXED** (r1), **corrected in r2** | Comparator r1 tracks producing phases transitively, requires clean receipts carrying the sealed hash, and classifies coverage before comparing (A1 rules 1–3, 5). Rule 4 is narrowed by rule 4a in r2 (2a-R1). Controls G1–G11. | `compare.py` `DEPS`, `phase_status`, `classify`; `ADDENDUM-A1.md`; `checker_log.txt` §G |
| 6e-R3 | minor | **ACCEPTED-AND-FIXED** | B6D-10's historical Kind, its r4 answer and r5 qualification, and the open B6D-11/B6D-12 are kept apart (§7). | `publication/2026-12/CLAIMS_REGISTER.md` lines 199, 635, 976 |
| 6e-R4 | minor | **ACCEPTED-AND-FIXED** | The S2-pilot field scope is stated explicitly (§0, §3). | `PREREG.md` §4–§5 |

**6e-R1 owner question (OPEN_QUESTION).** Does the owner accept the t1221-6e3d9b numerical evidence, whose phases
all ran in scratch, despite that attempt's out-of-scope `make verify` build product? Or does the owner require a
fresh full re-execution? This record cannot decide that.

### 2c. R5: provenance of historical claims

The following are **author-reported historical observations, unavailable for independent verification**.
**[NUMERICAL_OBSERVATION, author-reported, unverifiable from the snapshot]**
* (a) the r1 claim that the sealed comparison functions of r1 were byte-identical to r0;
* (b) the r1 claim that the r1 `verdicts.csv` was byte-identical to r0;
* (c) the completeness of the 6e-R1…R4 finding list.

The reason is that the r0 copies existed only in the scratch area of earlier invocations, which is gone. They are
not withdrawn, but **no conclusion of this report depends on them**. The governing verdicts come from comparator
r2 applied to the committed regenerated files.

**r1→r2 provenance (corrected in r3 after review R4 of t1221-2888a9 r1).** The r2 report called this step
"durable". That overstated it. The r1 file hashes below are recorded, but the r1 *files* are not committed, and the
reviewed snapshot contains no reversible delta to them. The column that would need them is therefore
**author-reported and independently unverified**. That covers the r1 hashes, the "change" column, the
`discriminate_r1.py` outcome and the `diff` statement below. The r2 column is verifiable: `superseded/compare_r2.py`
has SHA-256 `7749b2a0…`.

| file | r1 SHA-256 (author-reported) | r2 SHA-256 | r3 SHA-256 | change r2→r3 (verifiable: r2 committed in `superseded/`) |
|---|---|---|---|---|
| `compare.py` | `655562d6e05f463f…` | `7749b2a0492f0a1a…` | `459dbb5aef00f409…` | R1–R3 fixes (stricter only; §2d) |
| `checker.py` | `1671c4b55895609…` | `73d26d7760489fdd…` | `311281ff0912f130…` | section Y and the A2 hash check added; N, G, X, M unchanged |
| `verdicts.csv` | `7c847cebb7ffb0aa…` | `b97e8885d0843c16…` | identical | none |
| `coverage.csv` | `d871e9cadc7ce117…` | `d871e9cadc7ce117…` | identical | none |
| `ADDENDUM-A1.md` | `d5145e9da5573372…` | `bcb027b539b55c4b…` | identical | none; rules 9–11 are in the new `ADDENDUM-A2.md` |

**r4 hashes [NUMERICAL_OBSERVATION]** (`shasum -a 256`; r3 is verifiable via `superseded/compare_r3.py`):
`compare.py` r4 `d6f7708fd0a8799a…`; `checker.py` r4 `9a4801285ba6737e…` (section Z and the A3 hash check added;
H, N, G, X, Y, M unchanged); `verdicts.csv` and `coverage.csv` identical to r3 (`b97e8885…`, `d871e9ca…`). In
r3→r4 every `cmp_*.txt` file, `controls.txt` and `y_controls_on_r2.txt` is byte-identical (`cmp` against scratch
copies taken before the edit). `checker_log.txt` differs only by the r4 label line, the added A3 hash check and the
added Z1–Z7 records.

**[NUMERICAL_OBSERVATION, author-reported for r1→r2]** The r2 author reported that the `cmp_*.txt` files were
compared with `diff` against scratch copies of the r1 files, and that only `cmp_S2-noflip.txt` (detail wording)
and `cmp_S2-pilot.txt` (one added "binding rows" line) differed, together with the C4 detail line of
`controls.txt`.

**[NUMERICAL_OBSERVATION, r2→r3]** This revision compared the files with `cmp` against scratch copies of the r2
files, taken before any edit. `verdicts.csv`, all 15 `cmp_*.txt` files and `coverage.csv` are byte-identical. In
`controls.txt` exactly two detail lines changed, and no verdict changed:
* C4 gains "(exact decimal arithmetic)";
* C5 gains "(non-numeric segments)".

The r2 `controls.txt` is not committed. Both added strings are diagnostic texts of the r3 `text_lines_item`. This
can be checked with `diff sim/lab/b6d/reexec_stage1_2a_t1221-6e3d9b/superseded/compare_r2.py
sim/lab/b6d/reexec_stage1_2a_t1221-6e3d9b/compare.py`.

## 3. Per-item comparison table (all binding items)

Evidence files are in `data/lab/b6d/reexec_stage1_2a-t1221-6e3d9b/`. Classification: **[NUMERICAL_OBSERVATION]**,
commands `python3 -I -B sim/lab/b6d/reexec_stage1_2a_t1221-6e3d9b/compare.py` and `checker.py`.

| id | compared fields (sealed rule) | outside the binding comparison | coverage (A1) | verdict | evidence |
|---|---|---|---|---|---|
| S1-reguard | all `reguard.csv` cells (11 rows, 165 cells) | `wall_s` | 3/3 phases clean | REPRODUCED-BYTE-IDENTICAL | `cmp_S1-reguard.txt` |
| S1-ladder | all `ladder.csv` cells, 42 rows × 47 columns | `wall_s` | 5/5 | REPRODUCED-BYTE-IDENTICAL | `cmp_S1-ladder.txt` |
| S1-verdict | all `verdict.csv` cells (160) | — | 6/6 | REPRODUCED-BYTE-IDENTICAL | `cmp_S1-verdict.txt` |
| S2-gate | `gate.csv`, 10 rows × 9 columns | `attempt` | 3/3 | REPRODUCED-BYTE-IDENTICAL | `cmp_S2-gate.txt` |
| S2-pilot | **`pilot_final_n` (31424), `pilot_final_converged` (1) only**, each once, same order | every other `pilot.csv` row (see §0) | 4/4 | REPRODUCED-BYTE-IDENTICAL | `cmp_S2-pilot.txt` |
| S2-ladder | `ladder.csv`, 120 rows × 47 columns | `wall_s` | 13/13 | REPRODUCED-BYTE-IDENTICAL | `cmp_S2-ladder.txt` |
| S2-verdict | `verdict.csv` (2748 cells) | — | 14/14 | REPRODUCED-BYTE-IDENTICAL | `cmp_S2-verdict.txt` |
| S2-horder | `horder.csv` (204 cells) | — | 14/14 | REPRODUCED-BYTE-IDENTICAL | `cmp_S2-horder.txt` |
| S2-diagnostics | `diagnostics.csv` (156 cells) | `wall_s_max` | 15/15 | REPRODUCED-BYTE-IDENTICAL | `cmp_S2-diagnostics.txt` |
| S2-summary | `summary.txt` **raw bytes** (14677 bytes) | — | 14/14 | REPRODUCED-BYTE-IDENTICAL | `cmp_S2-summary.txt` |
| S2-Xbounds | X1/X2/X3 verdict, maximising cell, margin (recomputed) | — | 11/11 | REPRODUCED-BYTE-IDENTICAL | `cmp_S2-Xbounds.txt` |
| S2-noflip | 93 capped→converged lines (90 no-flip, 3 FLIP), line content | — | 14/14 | REPRODUCED-BYTE-IDENTICAL | `cmp_S2-noflip.txt` |
| S2-secondary | G_r52 and G_z60 rows of `ladder.csv` (40 rows) | `wall_s` | 7/7 | REPRODUCED-BYTE-IDENTICAL | `cmp_S2-secondary.txt` |
| S1-timing, S2-timing | descriptive only | entire files | — | DESCRIPTIVE | `cmp_S1-timing.txt`, `cmp_S2-timing.txt` |

The X bounds were recomputed from the regenerated ladder **[NUMERICAL_OBSERVATION]**. They are bit-identical to the
same recomputation on the committed ladder, and the t1221-2888a9 r0 reviewer recomputed them independently:

| bound | verdict | maximising cell | max \|X−1\| (%) | margin (pp) |
|---|---|---|---|---|
| X1 ≤ 1.0 % | BOUND-HOLDS | G_h16, R0=36 | 0.9346296747 | 0.0653703253 |
| X2 ≤ 1.1 % | BOUND-HOLDS | G_h32, R0=36 | 1.0891861432 | 0.0108138568 |
| X3 ≤ 1.9 % | BOUND-HOLDS | G_h32, R0=36 | 1.8918306681 | 0.0081693319 |

These hold only at these finite grids, under the stopping rule and with the origin-centred boundary. They are not
a limit statement.

**Controls [NUMERICAL_OBSERVATION].**
* `controls.py`: the preregistered C1–C4 and the non-preregistered C5 behave as stated ("ALL CONTROLS BEHAVED AS
  STATED").
* `checker.py` → `checker_log.txt`: "CHECKER ALL CHECKS BEHAVED AS STATED", **64 PASS, 0 FAIL** (r4):
  * **H** (7): the PREREG, ADDENDUM-A1, ADDENDUM-A2 and ADDENDUM-A3 hashes; all 21 receipts carry the sealed digest; on-disk
    verdicts equal a fresh evaluation; both governing verdicts are BYTE-IDENTICAL.
  * **N01–N15**: one mutated binding field for each of the 13 items, plus a deleted row and a renamed header. Each
    gives the item NOT-REPRODUCED and a governing NOT-REPRODUCED, with a named diagnostic.
  * **G1–G11**: the operational-gap controls.
  * **X1–X10** (new in r2): the review-finding controls of §2a. Each control that changes an exact field records
    that the change lies *inside* the class-V tolerance, so that it discriminates.
  * **Y1–Y12** (new in r3): the review-finding controls of §2d. They cover extra and short CSV cells, missing and
    placeholder numeric tokens, segment changes, and the exact decimal boundary on both sides.
  * **Z1–Z7** (new in r4): the review-finding controls of §2e. They cover tokens longer than the 28-digit
    `Decimal` context on both sides of the boundary and exactly at it, extra and missing cells in nonbinding
    `pilot.csv` rows, and the exact one-unit boundary at magnitude 10⁵ (and two units beyond it).
  * **M** (2): the coverage map.
* `discriminate_r3.py` → `z_controls_on_r3_r2.txt` (r4; reproducible from committed files): the superseded r3
  comparator fails Z1, Z3, Z4 and Z5; the superseded r2 comparator fails Z1, Z3, Z4, Z5 and Z6; both pass the
  rest, as expected (§2e).
* `discriminate_r2.py` → `y_controls_on_r2.txt` (r3; re-run in r4, byte-identical output): the superseded r2
  comparator fails Y1–Y6, Y8 and Y12, and passes Y7 and Y9–Y11, as expected (§2d).
* `discriminate_r1.py` → `x_controls_on_r1.txt`: r1 fails X1–X7 and X10, and passes X8 and X9. This is
  **author-reported and independently unverified**, because r1 is not committed (§2d R4). Without an r1 copy the
  script now exits 3.
* Earlier note, unchanged: the first drafts of N01 and N05 used mutations inside the sealed class-I tolerance, and
  the comparator correctly accepted them. The mutations were enlarged. No tolerance was touched.

### 3a. Committed and regenerated binding files: raw SHA-256 (`SHA256SUMS.txt` §A committed, §B regenerated; r5 table; descriptive provenance)

Raw hashes differ where a file carries the timing columns that N0 drops (PREREG §4): `wall_s`, `wall_s_max` and
the gate `attempt`. They also differ for `pilot.csv`, whose nonbinding timing and format rows differ (PREREG §4–§5).
The item verdicts above come from the sealed comparison, not from these hashes. Hashes are abbreviated to 12 hex
digits. The full values are in `SHA256SUMS.txt` §A (committed) and §B (regenerated).

| items | file | committed | regenerated | raw equal |
|---|---|---|---|---|
| S1-reguard | `data/lab/b6d/reguard.csv` | `0822ff3c36ae` | `71f2f4a74099` | no (`wall_s`) |
| S1-ladder | `data/lab/b6d/ladder.csv` | `0cc102d60754` | `30db58d3a328` | no (`wall_s`) |
| S1-verdict | `data/lab/b6d/verdict.csv` | `859787ed2f42` | `859787ed2f42` | yes |
| S2-gate | `stage2/gate.csv` | `cb04f52caf1f` | `45d7ec8559c9` | no (`attempt`) |
| S2-pilot | `stage2/pilot.csv` | `bc28a85ebe2b` | `b4b4585fcb9d` | no (nonbinding rows) |
| S2-ladder, S2-Xbounds, S2-secondary | `stage2/ladder.csv` | `8eaa7baf0eaf` | `426817365eb2` | no (`wall_s`) |
| S2-verdict | `stage2/verdict.csv` | `ebb87eb8175b` | `ebb87eb8175b` | yes |
| S2-horder | `stage2/horder.csv` | `480f998d8f95` | `480f998d8f95` | yes |
| S2-diagnostics | `stage2/diagnostics.csv` | `7a91f81613cd` | `7a8d420238eb` | no (`wall_s_max`) |
| S2-summary, S2-noflip, S2-Xbounds | `stage2/summary.txt` | `689dd43e4150` | `689dd43e4150` | yes |

## 4. Coverage map B6D-01…B6D-12 (`coverage.csv`, generated by `checker.py`; unchanged since r1)

Coverage classes:
* **FIELD**: the register token is a field of a reproduced binding item, or its stated rounding.
* **DERIVED**: stated arithmetic on reproduced fields. This is an **observed match outside the binding rules**: the
  inputs are reproduced, but the derivation step itself is not a preregistered item.
* **NONE**: no binding field.

Every FIELD and DERIVED token was checked on both the regenerated and the committed files, with identical results
(36 tokens; 9 NONE markers).

| entry | Kind (unchanged) | covered by binding fields (FIELD) | observed match outside binding rules (DERIVED) | not covered (NONE) |
|---|---|---|---|---|
| B6D-01 | NUMERICAL_OBSERVATION | **fully**: verdict words R0=30/36/overall, `flips=none`, `ref_all_converged` (S1-verdict) | — | — |
| B6D-02 | NUMERICAL_OBSERVATION | **fully**: six cap-5000 differences (S1-verdict) | — | — |
| B6D-03 | NUMERICAL_OBSERVATION | — | \|X3−1\| increases capped→converged at G_ref R0=30/36; G_ref inside 1/1.1/1.9 % (from S2-verdict cell rows built on the S1-ladder rows) | its cited source, the stage-1 `analyze` stdout table, is not a committed file and is not an item |
| B6D-04 | NUMERICAL_OBSERVATION | maxima, margins, R0=36, BOUND-HOLDS, 12 converged cells (S2-Xbounds, S2-summary) | — | "the bounds are not conservative" (interpretive) |
| B6D-05 | NUMERICAL_OBSERVATION | 1.9932/2.0065 %, (a3) FLIP, F1 CONFIRMED, test (a) full-set FLIP, binding test (a) P/P (S2-verdict, S2-summary, S2-noflip) | — | omission statement on B6c (a1) cells outside the retest set |
| B6D-06 | NUMERICAL_OBSERVATION | (b) +2.520 %, (c) −3.8895 % and −2.390 %, no binding flip (S2-verdict, S2-noflip) | — | "same points as in B6c" (B6c files are not an item) |
| B6D-07 | NUMERICAL_OBSERVATION | NOT-SUPPORTED, 9 of 12, 0/12 (S2-summary); F_corr order NA at all three R0 (S2-horder) | 0/6 capped, 6/6 converged for E_int and D1 (S2-horder) | "does not test dominated by" (interpretive) |
| B6D-08 | NUMERICAL_OBSERVATION | — | 60 converged reference solves; 2.18–8.22 × the cap 5000; max cap effect 0.0436 pp (X1, X2) and 0.5485 pp (X3), over all cell rows (S2-diagnostics, S2-verdict) | — |
| B6D-09 | MODEL_ASSUMPTION | — | — | not regenerable; the re-executed model matches it (§8) |
| B6D-10 | OPEN_QUESTION (historical r3 record) | — | — | not covered; see §7 |
| B6D-11 | OPEN_QUESTION | — | — | not covered; still open |
| B6D-12 | OPEN_QUESTION | — | — | not covered; still open |

**[DERIVATION]** from the table:
* **Covered by binding fields:** B6D-01 and B6D-02 fully. B6D-04, B6D-05, B6D-06 and B6D-07 for their numeric and
  label tokens, except the DERIVED counts in B6D-07.
* **Not covered by binding fields:** B6D-03 and B6D-08, which are supported only by observed matches outside the
  binding rules; the interpretive or comparative sentences of B6D-04 to B6D-07; B6D-09 to B6D-12, which contain no
  regenerable content.

A draft may say that "the stage-1/2a numbers reproduce" only for the FIELD tokens, with N3 scope. For the DERIVED
tokens it must say they are consistent with reproduced inputs. For the NONE rows it must list the gap.

## 5. What was run

Phases from t1221-6e3d9b were reused unchanged (`runs.json`, 21 receipts, all exit 0, none killed or skipped):
* stage 1: build, reguard, pilot, ladder `--nref 1000000 --r0 30,36`, collect, analyze;
* stage 2a: build, gate, collect, pilot, the ladders h32, h16_24, h16_30, h16_36, r80, ref_24, r52 and z60, then
  collect#2, analyze, diag.

They ran in scratch working copies, with the solver and drivers hash-checked against the committed manifests
(`toolchain.txt`, `SHA256SUMS.txt` §A). Revision r5, like r1–r4, ran **no solver phase**, because no finding
needed one. It ran only these commands, all from the repository root:
* `python3 -I -B sim/lab/b6d/reexec_stage1_2a_t1221-6e3d9b/compare.py` (r5);
* `python3 -I -B sim/lab/b6d/reexec_stage1_2a_t1221-6e3d9b/controls.py`;
* `python3 -I -B sim/lab/b6d/reexec_stage1_2a_t1221-6e3d9b/checker.py`;
* `python3 -I -B sim/lab/b6d/reexec_stage1_2a_t1221-6e3d9b/discriminate_r3.py` (new in r4);
* `python3 -I -B sim/lab/b6d/reexec_stage1_2a_t1221-6e3d9b/discriminate_r4.py` (new in r5);
* `python3 -I -B sim/lab/b6d/reexec_stage1_2a_t1221-6e3d9b/sums.py --record`, then `sums.py --record-check` (new
  in r5). This replaces only section (D) of `SHA256SUMS.txt`, which holds the SHA-256 of every record file except
  `SHA256SUMS.txt` itself. Sections (A)–(C) are kept byte for byte. The default mode of `sums.py` was not re-run;
* `python3 -I -B sim/lab/b6d/reexec_stage1_2a_t1221-6e3d9b/discriminate_r2.py`;
* `python3 -I -B sim/lab/b6d/reexec_stage1_2a_t1221-6e3d9b/discriminate_r1.py <absent r1 path>`, which exits 3
  as designed (R4);
* `shasum -a 256 -c PREREG.sha256.txt ADDENDUM-A1.sha256.txt ADDENDUM-A2.sha256.txt ADDENDUM-A3.sha256.txt
  ADDENDUM-A4.sha256.txt` (five OK), in
  the record directory;
* the three repository checks, in a scratch copy of the tree.

## 6. Deviations, limitations and disclosures

1. PREREG is unchanged.
   * ADDENDUM-A1 was written after the outputs were seen (non-blind).
   * Its r1 rule 4 was **not purely additive**. For S2-secondary it overrode the sealed rule (2a-R1). r2 corrects
     this with rule 4a.
   * For S1-ladder and S2-ladder, rule 4 resolves how PREREG §1 interacts with §5 (last paragraph). It can only
     change NOT-EXECUTED into NOT-REPRODUCED. The r0 reviewer asked for this behaviour to be retained.
   * The r1 text of the addendum is superseded, and its hash is recorded in the addendum's revision history.
2. `compare.py` was revised twice:
   * in r1, its gating code;
   * in r2, the comparison functions `pilot_item`, `summary_item` and `text_lines_item` (message only), and the
     class functions for the derived files.

   The r1 statement that "the sealed comparison functions are unchanged from r0" therefore no longer applies to r2.
   The r2 changes only make comparisons stricter (§2a, safety). `checker.py` gained section X. `discriminate_r1.py`
   is new.
   * In r3 (§2d), `csv_item`, `xbounds_item` and `text_lines_item` were revised under ADDENDUM-A2 rules 9–11.
     `checker.py` gained section Y. `discriminate_r2.py` and `superseded/compare_r2.py` are new.
   * In r4 (§2e), `unit_ok` (exact rationals) and `pilot_item` (complete-file width check) were revised under
     ADDENDUM-A3 rules 12–13. `checker.py` gained section Z and the A3 hash check. `discriminate_r3.py` and
     `superseded/compare_r3.py` are new. The `cmp_*.txt` diagnostic text "exact decimal arithmetic" was kept
     verbatim, to keep detail files comparable across revisions. Rational arithmetic on decimal strings is exact
     decimal arithmetic.
2a. (r3) ADDENDUM-A2 is non-blind. It was written after all outputs and the reviewer's mutation results were
   seen. It adds rules only. Rules 9 and 10 restate PREREG §5 text that the r0–r2 comparators implemented loosely.
   Rule 11 removes an allowance the sealed text never granted. **Its "each rule only tightens a comparison" /
   "safety property" statement is withdrawn (ADDENDUM-A3 §1, dated 2026-12-21; §2e R3).** The sealed
   integer-token property of the text rule (one unit = 1) is disclosed and was not tightened (§2d).
2b. (r3) The comparator defects R1–R3 meant that r0–r2 could have credited some malformed or altered regenerated
   files as reproduced. **[NUMERICAL_OBSERVATION]** On the actual t1221-6e3d9b outputs this did not happen: r3
   gives byte-identical verdicts and detail files.
2c. (r4) ADDENDUM-A3 is non-blind for the same reason as A2. The r3 defects (28-digit rounding; unchecked
   nonbinding pilot rows) meant that r3 could have credited some altered files as reproduced (Z1, Z3, Z4, Z5 on
   r3). **[NUMERICAL_OBSERVATION]** On the actual outputs this did not happen: r4 gives byte-identical verdicts
   and detail files. Every committed and regenerated `pilot.csv` row has the header's width, so S2-pilot passes
   the new check. This is the third successive revision in which a cross-provider reviewer found a comparator false
   pass. The control set is broader, but no claim is made that r4 is free of further defects (OPEN_QUESTION).
2d. (r5) ADDENDUM-A4 is non-blind for the same reason as A2 and A3. The r4 defects (absent receipt fields read as
   clean; the int-string limit of `Fraction`) meant that r4 could have credited an incomplete receipt as clean, and
   gave NOT-EXECUTED for in-set tokens beyond 4300 digits. **[NUMERICAL_OBSERVATION]** On the actual outputs
   neither happened. All 21 receipts carry `killed_at_cap: false` (Boolean), a list-of-strings `stdout_tail`, an
   integer `exit` 0 and the sealed digest, and r5 gives byte-identical verdicts and detail files. This is the
   fourth successive revision in which a cross-provider reviewer found a comparator defect. No claim is made that
   r5 is free of further defects (OPEN_QUESTION).
3. The 6e-R1 governance failure of t1221-6e3d9b is recorded, not cured (§2b).
4. Raw solver and phase logs from t1221-6e3d9b are not available. `SHA256SUMS.txt` §C records 104 of their hashes
   and was not regenerated. Historical r0 comparisons are author-reported (§2c).
5. Earlier disclosures stand:
   * the `collect#2` label;
   * the one-time cosmetic edit to `controls.py`;
   * C5 is not preregistered;
   * the working copies hold only the solver, the drivers and `data/lab/b6c/`;
   * the compiler of the original 2026-12-08/10 runs is not recorded (OPEN_QUESTION).
6. The preregistration seal time (08:28:59Z, before the first phase at 08:29:30Z) comes from the earlier
   attempt's record. The sanitised snapshot has no independent timestamp to authenticate it.
7. A single host and toolchain. Repeating the analysis under different Python interpreters is not solver
   portability.
8. Toolchain note on `make stage0-verify`. The r0 reviewer reported that the system Python 3.9.6 fails on the
   generator's type-union syntax, and that the check passes with Python 3.14.8. This revision ran the checks with
   `/opt/homebrew/bin` first on `PATH` (Python 3.14.8). No check was edited.

## 7. Claim classification

* **ESTABLISHED**: none. No external literature is used.
* **MODEL_ASSUMPTION**: the configuration and numerics of §8, taken unchanged from the committed code. This is
  register B6D-09.
* **DERIVATION**: each with its premises stated:
  * the governing verdicts (§0);
  * the coverage conclusions (§4);
  * the class audit and the safety arguments (§2a; the §2d argument is withdrawn and replaced by §2e).
* **NUMERICAL_OBSERVATION**: from the commands in §5:
  * the item verdicts;
  * the X-bound recomputation;
  * the controls C, N, G, X, Y, Z and W;
  * the r2→r3, r3→r4 and r4→r5 discrimination runs (`discriminate_r2.py`, `discriminate_r3.py`,
    `discriminate_r4.py`);
  * the binding-file hashes (§3a) and the record manifest;
  * the coverage tokens (§3–§4).

  The §2c historical items, the r1 discrimination run and the r1→r2 file differences are author-reported and
  cannot be verified from the snapshot (§2d R4).
* **OPEN_QUESTION**:
  * (i) whether the outputs are bit-reproducible on another compiler, optimisation level or architecture;
  * (ii) the owner's disposition of 6e-R1;
  * (ii-b) whether comparator r5 has further false-pass defects not yet exercised by a control (§6 items 2c, 2d);
  * (iii) **B6D-11** (a bound on the algebraic error) and **B6D-12** (why the F_corr h-order stays inadmissible).
    Both remain open, and this record does not address them.

  **B6D-10** keeps its historical Kind OPEN_QUESTION as the r3 record of the question. The register records it as
  answered at r4 by the stage-2b entries B6D-15…B6D-17. Under r5 those stage-2b verdicts are finite-box results at
  the tested grids (B6D-33). Its remaining points are tracked as B6D-20. This re-execution neither re-answers nor
  re-opens it.

## 8. Model-assumptions register (neutrality standard §3): re-executed model, unchanged

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Two coupled continuous fields (σ, ψ) of M-FLS on a flat background; no claim about microscopic structure | `IMPOSED` | neutrality standard §4.1 |
| Mathematical model | In-phase S1+S1 constrained adiabatic superposition; only σ relaxed; not a stationary two-body solution | `IMPOSED` | register B6D-09; `sim/lab/b6d/e7_two_body_b6d.cpp` |
| Discretization | Axisymmetric FD grids G_ref (h=0.25), G_h32, G_h16, G_r80, G_r52, G_z60 | `COMPUTATIONAL` | `run_stage2.py` `GRIDS` |
| Regulator / cutoff | Finite box Lρ ∈ {52, 64, 80}, Lz ∈ {60, 80} | `COMPUTATIONAL` | idem |
| Boundary conditions | Origin-centred Robin exterior condition | `COMPUTATIONAL` | register B6D-04 Scope cell |
| Other numerical choices | SOR, max-update tol 1e-11, cap 10^6, checkpoints; double precision; Apple clang 21.0.0 arm64 | `COMPUTATIONAL` | drivers; `toolchain.txt` |
| Excitation ladder X0–X5 | X0 imposed axisymmetric superposition ansatz; X1–X5 not assessed | — | — |
| Geometric facets | dimensionality, background metric, coordinates `IMPOSED` (flat 3D axisymmetric reduction); none derived here | `IMPOSED` | idem |
| Result type | Reproduction of committed finite numerical outputs (no existence, stability or formation result) | | |
| Scope sentence (N3) | "The committed B6d stage-1 and stage-2a binding fields regenerate byte-identically (after the declared normalisation; raw bytes for summary.txt) from the unchanged code on this host and toolchain; nothing about accuracy, limits, boundary-condition dependence, other hosts or the foundational hypothesis follows." | | |

## 9. Repository checks

**Revision r5 (t1221-ce8775).** Run in a scratch copy of the tree (`rsync`, excluding `.lab` and
`data/lab/scratch`), Python 3.14.8 first on `PATH`. The change touches only the record's own scripts and documents.
* `make verify`: SUMMARY: 30 passed, 0 failed (exit 0).
* `make replay-check` and `make stage0-verify` were not re-run in r5. The change touches no replay data, no
  benchmark file and no code those checks import. The runner runs all three at integration.
* Record scripts: `compare.py`, `controls.py`, `checker.py` (85 PASS, 0 FAIL), `discriminate_r2.py`,
  `discriminate_r3.py` and `discriminate_r4.py` all exit 0. `sums.py --record-check` gives RECORD MANIFEST OK.

**Revision r4** (run in a scratch copy of the tree, no in-tree build products):

Toolchain: Apple clang 21.0.0 (clang-2100.3.34.2); Python 3.14.8 (`/opt/homebrew/bin` first on `PATH`). The tree
was copied with `rsync`, excluding `.lab` and `data/lab/scratch`.
* `make verify`: SUMMARY: 30 passed, 0 failed (exit 0).
* `make replay-check`: exit 0. Baseline 82 passed, 0 failed. The boundary self-test gives 11/11 discriminating
  controls. The intentional single-field corruption failed as required (81 passed, 1 failed in the negative
  control).
* `make stage0-verify`: VERIFIED OK, both optimisation levels (exit 0); corruption controls passed.

`xcrun` printed cache-file permission warnings. They did not affect any exit status.
