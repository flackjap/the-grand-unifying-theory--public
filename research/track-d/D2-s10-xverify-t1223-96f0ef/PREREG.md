# Pre-Registration: Cross-Provider Faithfulness and Primary-Record Audit of Technical Report Section 10

- **Task ID:** `t1223-96f0ef` (Track D)
- **Author provider:** Antigravity (independent cross-provider review)
- **Date (UTC):** 2026-12-23
- **Scope:** Review only. No edits to `publication/2026-12/**`, no edits to any primary record, review record, checker, value map, frozen/historical file, or acceptance threshold. No solvers, re-execution pipelines, or runners are executed.

---

## 1. Exact Pre-Sealing Read Order

Before writing and sealing this file (`PREREG.md` and `PREREG.sha256.txt`), ONLY the following workspace files and minimal metadata commands were accessed, in exact chronological order:

1. `AGENTS.md` (lines 1–35)
2. `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md` (lines 1–216)
3. `.lab/TASK.json` (lines 1–54)
4. `.lab/LIMITS.json` (lines 1–7)
5. `ls -la .lab/`
6. `.lab/result.schema.json` (line 1)
7. `shasum -a 256 publication/2026-12/TECHNICAL_REPORT.md publication/2026-12/CLAIMS_REGISTER.md`
8. `grep -nE 'D2-SECTION|^#{1,4} ' publication/2026-12/TECHNICAL_REPORT.md` (heading lines and `D2-SECTION` marker lines only)
9. `python3 --version` and environment variables (`LAB_SCRATCH`, `TMPDIR`, UTC clock)

**Pre-sealing blindness declaration:** Zero in-scope body lines of Section 10 of `publication/2026-12/TECHNICAL_REPORT.md`, zero lines of `publication/2026-12/CLAIMS_REGISTER.md`, zero committed primary records (`PREREG`, `REPORT`, `verdicts.csv`, `cmp_*.txt`, `runs.json`, `coverage.csv`, `SHA256SUMS`), zero prior audit reports, and zero lines of `sim/lab/d2_report/check_section10.py` were opened or inspected prior to sealing `PREREG.md` in `PREREG.sha256.txt`.

---

## 2. Pinned Snapshot Verification

Both pinned snapshot SHA-256 digests were checked before sealing and matched `.lab/TASK.json` bit-for-bit:

| File | Pinned SHA-256 (`.lab/TASK.json`) | Observed SHA-256 (pre-seal) | Match |
|---|---|---|---|
| `publication/2026-12/TECHNICAL_REPORT.md` | `2ae9776b175d888a8aad0279d9250eee42a881a6885601b9606dea6f11abd6a2` | `2ae9776b175d888a8aad0279d9250eee42a881a6885601b9606dea6f11abd6a2` | MATCH |
| `publication/2026-12/CLAIMS_REGISTER.md` | `0a78c128459d6f3e08d380a4897856be2de072deece8f982ba1a7c3c82592beb` | `0a78c128459d6f3e08d380a4897856be2de072deece8f982ba1a7c3c82592beb` | MATCH |

Section 10 boundary and heading lines observed from the marker grep:
- Line 953: `<!-- D2-SECTION-10-BEGIN -->`
- Line 954: `## 10. Reproducibility instructions (commands, toolchains, and a pre-registered re-execution audit)`
- Line 959: `### 10.1 Scope and method`
- Line 969: `### 10.2 Audit verdicts (re-run 2026-12-13)`
- Line 987: `### 10.3 How to reproduce each covered family`
- Line 996: `### 10.4 Reproduction gaps and later re-execution records (scoped per gap; restricted per audit t1221-9da2ce)`
- Line 1013: `### 10.5 Unregistered statements of this section`
- Line 1040: `<!-- D2-SECTION-10-END -->`

---

## 3. Audit Question, Null Hypothesis ($H_0$), and Decision Rule

**Audit question:** Does every classified statement in Section 10 of `publication/2026-12/TECHNICAL_REPORT.md` (§§10.1–10.5, strictly between lines 953 and 1040) say no more and no less than its cited entries in `publication/2026-12/CLAIMS_REGISTER.md` (including dated per-entry notes) and the committed re-execution primary records (`PREREG`, `REPORT`, `verdicts.csv`, `cmp_*.txt`, `runs.json`, `coverage.csv`, `SHA256SUMS`), with particular verification of the r25 G3 per-item composition (`U10-23`, "no original item remains NOT-DETERMINED") and every quoted SHA-256 digest, verdict word, item tally, and wall time?

**Null hypothesis ($H_0$):** Every in-scope genuine unit in Section 10 is `FAITHFUL` to its cited register entries (with no factual mismatch, overclaim, register drift, primary mismatch, or unverified gap) and every strong unit matches its committed primary record(s) at the reported precision.

**$H_0$ Decision Rule (sealed in advance):**
- **$H_0$ is `REFUTED`** if and only if **at least one** in-scope genuine unit receives a defect verdict (`FACTUAL-MISMATCH`, `OVERCLAIM`, `REGISTER-DRIFT`, `PRIMARY-MISMATCH`, or `UNVERIFIED-GAP`).
- **$H_0$ is `NOT REFUTED`** if and only if **100%** of in-scope genuine units receive the verdict `FAITHFUL`.
- Operational failures (tool failures, timeouts) are reported as operational and never counted as evidence for or against $H_0$.

---

## 4. Unit and Strong-Unit Definitions

### 4.1 In-scope genuine unit
An **in-scope genuine unit** is one physical line (prose paragraph line, bullet item, or Markdown table row) strictly between `<!-- D2-SECTION-10-BEGIN -->` (line 953) and `<!-- D2-SECTION-10-END -->` (line 1040) in `publication/2026-12/TECHNICAL_REPORT.md` that contains **exactly one** bold bracketed classification label matching the regex:
```regex
\*\*\[(ESTABLISHED|MODEL_ASSUMPTION|DERIVATION|CONDITIONAL_CONSTRUCTION|NUMERICAL_OBSERVATION|HYPOTHESIS|OPEN_QUESTION)\]\*\*
```
- The planning-time count stated in `.lab/TASK.json` is 59 (§10.1: 7, §10.2: 12, §10.3: 6, §10.4: 11, §10.5: 23).
- `sim/lab/d2_s10_xverify_t1223-96f0ef/make_controls.py` extracts and recounts all in-scope units mechanically. If any line inside lines 954–1039 carries 2 or more bold classification labels, carries a non-bold bracketed classification label, or differs from the planning-time count of 59 (overall or per subsection), the script logs the exact count and discrepancy as a deviation; multi-label lines, if any exist, are recorded and audited individually.

### 4.2 Strong unit
An in-scope unit is classified as **strong** if its text contains at least one of:
1. A number (scalar measurement, count, tally, ratio, wall time, tolerance, or date-indexed numeric parameter);
2. A SHA-256 hash (full 64-hex-character digest or truncated hex prefix of length $\ge 7$ representing a hash);
3. An item count or tally (e.g., `12 + 4 + 2`, `18/18`, `4 gaps`);
4. A verdict word (e.g., `MATCH`, `MISMATCH`, `PASS`, `FAIL`, `REPRODUCED`, `NOT-REPRODUCED`, `NOT-DETERMINED`, `PARTIAL`, `BLOCKED`, `EXACT`, `BIT-EXACT`, `AGREE`, `DISAGREE`, `WITHIN-TOL`, `DEGRADED`, `REFUTED`, `CONFIRMED`, `INCONSISTENT`);
5. A file path, directory path, or executable command path.

Every strong unit MUST have at least one row in `data/lab/d2_s10_xverify_t1223-96f0ef/primary_trace.csv` naming the primary record file path, line/row/field, quoted value, primary value, and outcome (`MATCH`, `MISMATCH`, `ABSENT`, `UNVERIFIABLE`).

---

## 5. Verdict Taxonomy (Strict Precedence Order)

Every unit (genuine or control mutant) receives **exactly one** verdict from the ordered taxonomy below. When a unit exhibits multiple defects, the **highest-precedence** (lowest-numbered) verdict applies:

| Precedence | Verdict | Definition |
|---|---|---|
| 1 (highest) | `FACTUAL-MISMATCH` | Contradicts a substantive fact, verdict word, item tally/count, attribution, or logical/arithmetic derivation in its cited register entry or committed primary record (e.g., wrong verdict word, wrong tally, inverted outcome, false composition). |
| 2 | `OVERCLAIM` | Claims more than its cited register entry or primary record supports, including any N3 scope widening (generalizing finite-box, single-host, classical M-FLS, or historical E2 outputs to physical accuracy, other hosts, continuum limits, nonlinear stability, or the foundational Dynamic-Space Hypothesis), omitting a binding restriction/caveat from the register or primary record, or treating an open owner decision as resolved. |
| 3 | `REGISTER-DRIFT` | Misrepresents a cited register entry's status (e.g., `CONFIRMED`, `PROVISIONAL`, `RETRACTED`, `OPEN`, `UNREGISTERED`), `Kind`/classification label, entry ID, or dated per-entry register note, without falsifying a primary substantive verdict/tally or widening scope. |
| 4 | `PRIMARY-MISMATCH` | A specific quoted SHA-256 hash, wall time, numeric datum, file path, or granular primary-file field disagrees with the committed primary record (or recomputed file SHA-256) at the reported precision, where the substantive claim/verdict/tally is not otherwise contradicted. |
| 5 | `UNVERIFIED-GAP` | Relies on an absent primary record, missing file, or uncheckable claim such that faithfulness cannot be established or refuted from committed workspace artifacts (no positive contradiction). |
| 6 (lowest) | `FAITHFUL` | Accurate to every cited register entry (including dated notes, Kind, and status), consistent with every checked primary record at reported precision, properly scoped under N3, and supported by verified evidence. |

**Precision and hash matching rules:**
- **Numeric values and wall times:** A quoted number matches the primary record at reported precision if rounding the primary value to the number of decimal places (or significant digits) shown in Section 10 yields the quoted number (allowing either round-half-to-even or round-half-up on exact midpoint ties). Explicit inequality or approximation qualifiers (e.g., `< 1 s`, `~2 min`) are checked against the primary value as stated.
- **SHA-256 hashes:** Every SHA-256 hash quoted in Section 10 for a committed file present in the workspace is recomputed independently (`hashlib.sha256` / `shasum -a 256`) and recorded in `data/lab/d2_s10_xverify_t1223-96f0ef/hash_checks.csv`. Full 64-character hashes must match all 64 lowercase hex characters; truncated prefixes of length $k$ must match the first $k$ lowercase hex characters of the recomputed digest. If a referenced file is absent from the workspace, record `present_in_workspace=false` and trace the quoted hash against committed manifests (`SHA256SUMS`, `runs.json`, `REPORT.md`).

---

## 6. Blinded Control-Mutant Design and Sealing Protocol

1. **Seed and count:** `sim/lab/d2_s10_xverify_t1223-96f0ef/make_controls.py` uses a fixed deterministic RNG seed `20261223` to generate **12 seeded control mutants** (exceeding the minimum of 10) from extracted genuine Section 10 units and shuffles all genuine units and mutants together into `data/lab/d2_s10_xverify_t1223-96f0ef/statements.csv`.
2. **Required defect coverage (12 mutants across 5 defect classes):**
   - **Changed SHA-256 hash** (2 mutants) — expected verdict: `PRIMARY-MISMATCH`
   - **Changed wall time / numeric datum** (2 mutants) — expected verdict: `PRIMARY-MISMATCH`
   - **Changed verdict word** (2 mutants) — expected verdict: `FACTUAL-MISMATCH`
   - **Changed item tally / count** (2 mutants) — expected verdict: `FACTUAL-MISMATCH`
   - **Scope widening / N3 overclaim** (2 mutants) — expected verdict: `OVERCLAIM`
   - **Wrong register status or classification Kind** (2 mutants) — expected verdict: `REGISTER-DRIFT`
   (If a specific pattern has fewer than 2 distinct eligible genuine units in Section 10, the script logs the exact fallback and still generates at least 12 total mutants covering all five required categories: changed hash, changed verdict word, changed tally, scope widening, wrong register status/Kind.)
3. **Blinding and seal sequence:**
   - `make_controls.py` writes `statements.csv` containing ONLY `(audit_id, subsection, text)` with opaque shuffled IDs (`S10-AUD-001` .. `S10-AUD-NNN`), stripping line numbers and genuine/mutant flags.
   - `make_controls.py` writes `controls_key.csv` (mapping `audit_id` to `is_mutant`, `source_line`, `unit_index`, `mutant_type`, `expected_verdict`, `mutation_note`) and immediately seals its SHA-256 digest in `controls_key.sha256.txt` without printing key rows to stdout.
   - During scoring, the auditor inspects ONLY `statements.csv`, `publication/2026-12/CLAIMS_REGISTER.md`, and committed primary records. Neither `controls_key.csv` nor the raw Section 10 body in `TECHNICAL_REPORT.md` is opened until scoring is complete.
   - All verdicts are written to `data/lab/d2_s10_xverify_t1223-96f0ef/verdicts.csv` (100% coverage, exactly one verdict and one-line reason per `audit_id`) and sealed in `data/lab/d2_s10_xverify_t1223-96f0ef/verdicts.sha256.txt` **before** unblinding.
   - **No verdict in `verdicts.csv` may be changed after unblinding.**
4. **Unblinding and scoring:**
   - `sim/lab/d2_s10_xverify_t1223-96f0ef/coverage.py` verifies the SHA-256 seals of `PREREG.md`, `controls_key.csv`, and `verdicts.csv`, joins `verdicts.csv` with `controls_key.csv`, computes mutant detection rate (fraction of mutants given any defect verdict) and exact-class match rate (fraction matching `expected_verdict`), maps genuine verdicts back to exact `TECHNICAL_REPORT.md` line numbers, evaluates $H_0$, and writes `data/lab/d2_s10_xverify_t1223-96f0ef/coverage.log`.
5. **Explicit limitation on controls:** Detection on these seeded mutant types tests sensitivity of the audit pipeline to targeted syntactic, numerical, hash, status, and scope perturbations; **it does not establish semantic completeness** against arbitrary subtle or unanticipated errors.

---

## 7. Independent G3 Per-Item Composition Rule

To audit the r25 G3 per-item composition claim (`U10-23`, "no original item remains NOT-DETERMINED" and the stated `12 + 4 + 2` composition):
1. **Permitted inputs:** ONLY the committed `verdicts.csv` files and `REPORT.md` §3 tables of the two committed re-execution records `t1221-0eef92` and `t1222-5d975e`. The r25 `coverage.csv` is **NOT** used as input to the recomputation.
2. **Procedure:**
   - Parse every item row from `t1221-0eef92`'s `verdicts.csv` and verify consistency with its `REPORT.md` §3 table.
   - Parse every item row from `t1222-5d975e`'s `verdicts.csv` and verify consistency with its `REPORT.md` §3 table.
   - Identify the complete set of original G3 items, their verdict in `t1221-0eef92` (record 1), their verdict in `t1222-5d975e` (record 2, if re-run/targeted), and their composed final verdict under the stated resolution rule (items determined in record 1 retain their record-1 verdict unless superseded or contradicted in record 2 — any contradiction is flagged explicitly as a conflict; items that were `NOT-DETERMINED` in record 1 take their record-2 verdict).
   - Verify whether: (a) the total original item set size is $12 + 4 + 2 = 18$, (b) the composed tallies match `12 + 4 + 2` across the exact categories named in Section 10, (c) zero original items remain `NOT-DETERMINED`, and (d) there are no unacknowledged contradictions, missing items, or duplicate double-counts between the two records.
   - Write the full item-by-item table to `data/lab/d2_s10_xverify_t1223-96f0ef/g3_composition.csv` and output an explicit **`AGREE`** or **`DISAGREE`** verdict.

---

## 8. Post-Unblinding Informational Checks

Strictly **after** `verdicts.csv` is sealed and unblinded:
1. Run `python3 -I sim/lab/d2_report/check_section10.py` unchanged and record its summary line as **information only** (not used to alter any audit verdict).
2. Run `make verify` and record its summary line (must exit 0 with 0 failed).

---

## 9. Neutrality Scope Statement (N3)

Every statement in this pre-registration and the subsequent audit report concerns only committed finite textual, tabular, and cryptographic artifacts of classical M-FLS implementations (and, where referenced in Section 10, historical finite E2 causal-set computations) on the recorded host. Nothing in this audit bears on physical accuracy, continuum limits, other hosts/architectures, nonlinear stability, or the foundational Dynamic-Space Hypothesis (N3).
