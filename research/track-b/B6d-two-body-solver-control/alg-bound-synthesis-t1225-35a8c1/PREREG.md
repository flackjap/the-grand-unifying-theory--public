# B6d algebraic-error closure — synthesis coverage audit (t1225-35a8c1): PREREGISTRATION

Sealed before any coverage table or wording inventory is built. SHA-256 in `PREREG.sha256.txt`. No solver, certificate tool or bound computation is run. No draft, register or earlier B6d record is edited.

## 0. Question, success and failure conditions

**Question.** Which draft-cited B6d threshold verdicts are covered by the five BOUND-BELOW-MARGIN certificates (P1: stage 1 `alg_bound-t1224-4a0c60`; S2, S4: stage 2 `alg_bound_s2-t1225-03ddfb`; S3: stage 3 `alg_bound_s3-t1225-91c627`; S1: stage 4b `alg_bound_s4b-t1225-a6a97b`), which are not, and which draft/register sentences about an unbounded algebraic error are superseded, still correct, or need qualification?

**Success.** (a) every row selected by §1 appears in `coverage.csv` with a status from §3; (b) the re-check of §4 confirms `B_tot < margin` and the enclosure-side condition for all five cells, or reports each mismatch as a finding; (c) every line selected by §5 appears in `inventory.csv` with a §5 class and a replacement satisfying §5.3; (d) the checker baseline passes and all five negative controls of §6 are rejected; (e) drafts and earlier records byte-identical (SHA-256 before/after).

**Failure.** Any of (a)–(e) not met; any edit outside scope; any solver run. A thin uncertified cell is **not** a failure of this task: it is reported verbatim as a finding.

## 1. Cell-extraction rule (i)

1. **Cited files.** Collect every data locator matching the regex `data/lab/b6d/[A-Za-z0-9_./-]*` or `(stage2[a-d]?)/[A-Za-z0-9_]+\.csv` in `publication/2026-12/TECHNICAL_REPORT.md` and `publication/2026-12/CLAIMS_REGISTER.md` at the authoring snapshot. Relative `stage2x/` locators resolve to `data/lab/b6d/stage2x/`. A locator naming a directory (`.../stage2c/`, `.../stage2d/`) selects every CSV directly in that directory.
2. **Verdict-bearing files.** A selected CSV under `data/lab/b6d/` (root or `stage2`, `stage2b`, `stage2c`, `stage2d`) is verdict-bearing iff its header has a column named exactly `threshold`, or it is an `extrapolation.csv` (joint-limit verdict file). Files elsewhere (re-execution / cross-verification `verdicts.csv`, which verdict claims not thresholds) and CSVs without a `threshold` column (e.g. `stage2c/tolerance.csv`, `gate.csv`, `ladder.csv`, root `verdict.csv`) are listed in the log as *excluded by rule* with the reason.
3. **Rows.** In a verdict-bearing threshold file a row is a *threshold cell* iff its `threshold` field parses as a number and its value field parses as a number, where the value field is: `stage2/verdict.csv` → `converged` (the verdict-bearing converged solve; `capped` is recorded but not scored); `stage2b/verdict.csv` → `value`; `stage2c/rescore.csv` → `value`, and additionally `pass ∈ {0,1}`.
   Rows whose grid field is `ALL`, `binding` (aggregates) are recorded as AGGREGATE rows (status derived in §3.4). Rows whose grid field is `set`, `full-set` or starts with `h-Rich` (multi-grid or Richardson-extrapolated quantities) are NOT-APPLICABLE. In `extrapolation.csv` every `RESULT` row with `admissible=1` and every `VERDICT` row is a NOT-APPLICABLE row.
4. **Citing entry.** For each cell the `citing` column lists every `[reg: B6D-..]` tag or `B6D-..` register id appearing on the same draft line as a locator of its file (union over lines), plus the locator line numbers.
5. **Units.** `stage2/verdict.csv` sections `bound`, `F1` and all of `stage2b/verdict.csv` are in percent; `stage2/verdict.csv` sections `test`, `secondary` and `stage2c/rescore.csv` are fractions and are multiplied by 100 to give percent. pp = percentage points.

## 2. Margin formula (ii)

With value $v$ and threshold $t$ in percent (exact decimal arithmetic on the committed strings):
$$m = \min(|v-t|,\,|v+t|)\ \text{if } t>0,\qquad m=|v|\ \text{if } t=0 .$$
This is the distance to the nearest decision boundary under either one-sided or two-sided reading of the test, so it is never larger than the true margin (conservative for a thinness screen). It is rounded **down** to $10^{-10}$ pp. For the five certified cells the certificate's own `margin_pp` is also recorded.

## 3. Status vocabulary (iii)

1. **CERTIFIED-BELOW-MARGIN (id)** — the row *is* the committed source of a certificate whose sealed verdict is BOUND-BELOW-MARGIN: P1 = `stage2b/verdict.csv` row `Q1-cell,X3,G_ref,24`; S1 = `stage2b/verdict.csv:34` (`Q1-cell,X3,G_h16,24`); S2 = `stage2/verdict.csv:110`; S3 = `stage2/verdict.csv:123`; S4 = `stage2/verdict.csv:195`. Line numbers are 1-based file lines. Record id = certificate directory + `bounds.csv` cell.
2. **UNCERTIFIED** — every other threshold cell. It gets a heuristic band relative to $B^\star = 8.464364\times10^{-3}$ pp (largest certified B_tot, S1): THIN if $m\le B^\star$, MODERATE if $B^\star<m\le10B^\star$, WIDE if $m>10B^\star$. The band is a screen, not a certificate; bound sizes do not transfer between cells. A separate informational column `same_key_as` names a certified cell with the same (grid, R0, exterior condition, quantity) key, if any; it does **not** change the status.
3. **NOT-APPLICABLE** — joint-limit, extrapolated or multi-grid verdicts (§1.3). The algebraic error of their inputs is not propagated here (OPEN_QUESTION).
4. **AGGREGATE** rows get status `AGGREGATE` and a note listing the statuses of their constituent cells; an aggregate verdict is covered only if its constituents that decide it are certified (a FAILS aggregate needs one certified exceeding cell; a HOLDS aggregate needs all cells certified).
5. **Thin-margin question.** The table reports whether any UNCERTIFIED cell has $m \le m^\star$, where $m^\star$ is the largest certificate `margin_pp` among P1, S1–S4 (S1: 2.630142414e-02 pp). This is reported verbatim whatever it is, together with the count of UNCERTIFIED cells with $m\le B^\star$ (THIN).

## 4. Re-check rule

An independent script (no import of any stage combiner) reads the four committed `bounds.csv` files and, per certified cell, with `fractions.Fraction` on the committed decimal strings, checks: (R1) `B_tot < margin` (P1: columns `B_pp`, `margin_pp`; others: `B_tot_pp_rounded_up`, `margin_pp_rounded_down`); (R2) the enclosure `[lo,hi]` lies strictly on the verdict side of the threshold (EXCEEDED/FAIL/CONFIRMED verdict → `lo > t`; HOLDS verdict → `hi < t`), with enclosures in percent; (R3) the certificate's committed value equals the value in the cited verdict row (string-to-Fraction equality after unit conversion, tolerance half a printed unit of the shorter string); (R4) the sealed verdict string is BOUND-BELOW-MARGIN. For P1 the quantity is $100|X_3-1|$ with enclosure columns `enclosure_X3m1_pct_lo/hi`. Mismatches are findings, not fixed.

## 5. Wording inventory (iv)

### 5.1 Sealed patterns (Python `re`, case-insensitive), applied to every line of `TECHNICAL_REPORT.md`, `CLAIMS_REGISTER.md`, `POPULAR_SCIENCE_ARTICLE.md` in `publication/2026-12/`

- W1 `\bnot bounded\b|\bunbounded\b`
- W2 `\bno (rigorous )?(algebraic[- ]error |algebraic |error )?bound\b`
- W3 `\bbound on the algebraic\b|\balgebraic[- ]error bound\b|\balgebraic error bound\b`
- W4 `supplies no (algebraic )?(error )?bound|not an error bound|is not such a bound|not such a bound`
- W5 `\balgebraic (σ |sigma |solver )?error\b|\balgebraic-error\b`

**Context filter:** a matched line is in scope iff it also matches `B6[Dd]|σ|\bsigma\b|\bSOR\b|G_ref|G_h16|two-centre|stopping`. Matched lines failing the context filter are listed in `controls.log` as *pattern-matched, out of B6d context* with file and line (not silently dropped).

### 5.2 Classes

- **SUPERSEDED-FOR-CERTIFIED-CELLS** — the line asserts that no bound exists / the algebraic error is unbounded / the bound is open, about one or more of the cells now certified (P1, S1–S4) and those cells are named or are the line's subject.
- **STILL-CORRECT** — the line is true as written after the certificates (e.g. "converged is a stopping rule, not an error bound"; open points about uncertified cells, the joint limit, or historical review records that quote the state at their date).
- **NEEDS-QUALIFICATION** — the line makes a general statement ("the algebraic error is not bounded") that is now false for the five certified cells but still true for the others; it needs a cell-scoped qualification.

### 5.3 Replacement requirements (checked by the checker)

Every row's `proposed_text` (for STILL-CORRECT: "Keep verbatim; optional addendum: …") must contain: the token `UNDECIDED` (joint limit at $R_0=24$); the word `finite-grid`; the string `A3–A6` or `A3-A6` (conditional premises of the stage-4b report and their stage-1/2/3 analogues); it must not contain the phrases `all B6d verdicts`, `all cited verdicts`, `does not change the B6d verdicts`, `every verdict`; and every certified-cell id it names must be in {P1,S1,S2,S3,S4}.

## 6. Checker and negative controls

`check.py` re-runs the §2/§3 classification from the source files and compares it to `coverage.csv`, re-runs the §4 re-check, re-runs the §5.1 extraction and compares it to `inventory.csv`, and checks §5.3. Baseline must PASS. Negative controls, each must be REJECTED: N1 inject an UNCERTIFIED cell with margin $\le B^\star$ labelled WIDE; N2 mutate S1's B_tot to $\ge$ its margin; N3 delete one inventory row of a matched line; N4 remove `UNDECIDED` from one replacement; N5 label an UNCERTIFIED cell CERTIFIED-BELOW-MARGIN. Results go to `controls.log`.

## 7. Byte-identity

SHA-256 of every file under `publication/2026-12/`, `research/track-b/B6d-two-body-solver-control/`, `data/lab/b6d/`, `sim/lab/b6d/` (excluding this task's three directories) was taken at 2026-12-25T13:41:59Z (before this PREREG) and is compared at the end; result in `drafts_unchanged.txt`.

## 8. Deviations

Any change after sealing is disclosed, dated, in REPORT.md §Deviations.
