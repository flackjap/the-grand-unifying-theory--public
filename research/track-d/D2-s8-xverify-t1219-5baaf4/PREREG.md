# Advance Protocol — Cross-Provider Audit of TECHNICAL_REPORT.md Section 8

- **Task ID:** `t1219-5baaf4` (Track D)
- **Self-attested seal time (UTC):** `2026-12-19T09:49:00Z` (exact file seal time recorded in `PREREG.sha256.txt` immediately upon creation)
- **Author role:** Independent cross-provider auditor (non-Claude)
- **Status of pre-seal reads (self-attested):** Before writing and sealing this protocol, the auditor read only `AGENTS.md`, `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md`, `.lab/TASK.json`, `.lab/LIMITS.json`, `.lab/result.schema.json`, the format reference `research/track-d/D2-s4c1a-xverify-t1219-0062fc/{PREREG.md,VERIFICATION.md}`, directory listings of `data/lab/d2_report/section8/`, SHA-256 digests of the pinned target files, and the mechanical heading sample `grep -n '^##\?#' publication/2026-12/TECHNICAL_REPORT.md` showing Section 8 headings at lines 819 (`## 8.`), 823 (`### 8.1`), 841 (`### 8.2`), 847 (`### 8.3`), 887 (`### 8.3a`), 914 (`### 8.4`), 928 (`### 8.5`), 932 (`### 8.6`), followed by line 946 (`## 10.`). No body line of `TECHNICAL_REPORT.md` Section 8, `CLAIMS_REGISTER.md`, any file under `data/lab/d2_report/section8/`, or `sim/lab/d2_report/section8_margins.py` was read prior to sealing this protocol.

## 1. Research Question

**OPEN_QUESTION (audit target):** Do the statement units of `publication/2026-12/TECHNICAL_REPORT.md` Section 8 (§§8.1–8.6, lines 819–945, including the 29-row error-budget table of §8.3 and the post-hoc side readings of §8.3a) faithfully reproduce the values, cutoffs, budget figures, locators, labels, and register kinds/statuses of their primary sources? Are the frozen rule of `data/lab/d2_report/section8/PREREG.md` and the disclosed post-hoc rules of `data/lab/d2_report/section8/POSTHOC.md` applied correctly? Is any threshold verdict read in §8.4 (or elsewhere in Section 8) as more robust than its margin and its stated figures support?

## 2. Pinned Target SHA-256 Hashes (Recorded Prior to Target Body Reads)

```
3b21f551260dfbef7025965e52bcc57191a27f88e1682e34942cd67a4be6bd79  publication/2026-12/TECHNICAL_REPORT.md
191a7d1b159aabc0177d6530430ed392378a62942c0d76e830c900707432a59f  publication/2026-12/CLAIMS_REGISTER.md
5721c22e5ae43cb6a21bc83236ff63b9a664acd9f44cb6587e38d712e09ef51a  data/lab/d2_report/section8/POSTHOC.md
108fb1763352729b8af732b7ef1187ee84640b000ab2df8c53c7ed106f10193a  data/lab/d2_report/section8/PREREG.md
ebff5a96d8696ff982ebe30b8ca863e706b89a88507c297634a4841d9b981310  data/lab/d2_report/section8/PREREG.sha256.txt
0be8bdce82ac5bdfe07dcabaf4f6379b0db257414c1c4f18350b92c27c09bda2  data/lab/d2_report/section8/check_pass.log
acb9dd6848d4b3329f65b8a1818a27b04ef55cbabeee9b36244a0b45feb7d2a3  data/lab/d2_report/section8/negative_controls.log
ad82f61c57e261220f515fac0786aa37d979f9c1640b2bf73f29c6863b2dacd4  data/lab/d2_report/section8/posthoc.csv
267a972e7ab70c09939dfe5b88c34ceb036a4e050118229d28c548c899fb21eb  data/lab/d2_report/section8/table.csv
78313ac17079dd5600a44863c11520ba17277dee0b32cf00607aa947c3fecb12  sim/lab/d2_report/section8_margins.py
```

`sim/lab/d2_report/section8_margins.py` is pinned above for integrity tracking only; it will NOT be read, imported, called, or copied until after our own independent recomputation script `sim/lab/d2_s8_xverify_t1219-5baaf4/recompute.py` has been written, executed, and its output `data/lab/d2_s8_xverify_t1219-5baaf4/recompute.csv` has been SHA-256-sealed.

## 3. Procedural Model Assumptions

- **MODEL_ASSUMPTION (standard of record):** The frozen item list, budget kinds, and labelling rule of `data/lab/d2_report/section8/PREREG.md` (and disclosed post-hoc rules of `POSTHOC.md` for §8.3a) are the standard of record. This audit tests whether they were faithfully applied; any disagreement with the rule's design is reported as a finding rather than used to relabel items.
- **MODEL_ASSUMPTION (register precedence):** Dated notes in `CLAIMS_REGISTER.md` govern older claim cells.
- **MODEL_ASSUMPTION (read-only / no new physics):** Recomputation uses committed primary files only. No physics solver or ladder is re-executed. No draft, register entry, or Section 8 artifact is edited; no claim is promoted, no status is changed, no frozen label is relabelled, and no owner decision (OD-005 to OD-012) is pre-empted.

## 4. Unit Enumeration and Coverage Rule

1. Every classified bullet, classified paragraph/prose statement, and data table row in `publication/2026-12/TECHNICAL_REPORT.md` Section 8 (§§8.1–8.6, lines 819–945) is mechanically enumerated in `data/lab/d2_s8_xverify_t1219-5baaf4/statements.csv` with exact line numbers, subsection ID, unit type, and epistemic/register metadata. Pure structural lines (section headings, markdown table headers/separators, blank lines, HTML comments, and purely navigational transition sentences carrying no factual/classified claim) are logged as excluded structural lines in `coverage.log` so that every line in 819–945 is accounted for.
2. Every enumerated statement unit is graded **exactly once** in `data/lab/d2_s8_xverify_t1219-5baaf4/verdicts.csv` and linked to its primary source line(s) in `data/lab/d2_s8_xverify_t1219-5baaf4/primary_trace.csv`.

## 5. Grading Rubric and Verdict Categories (One Dominant Verdict per Unit)

Each unit receives **exactly one** dominant verdict from the eight categories below. When multiple defects occur in one unit, assign the highest-precedence (most severe/specific) defect using the priority order listed below, and document all secondary issues in the rationale column:

1. `UNVERIFIABLE` — The primary source, locator, or cited calculation is missing, inaccessible, or insufficient to verify the statement or number.
2. `SOURCE-MISMATCH` — A numeric value, sign, cutoff, margin, budget figure, count, rule-derived label, locator, attribution, or quoted formula disagrees with the cited primary source or frozen/post-hoc rule applied to that source (beyond stated rounding).
3. `STATUS-MISMATCH` — The register disposition / review status (e.g., `VERIFIED`, `UNREVIEWED`, `CONTESTED`, `RETRACTED`, or a governing dated register note) is misquoted, omitted where material, or contradicted.
4. `KIND-MISMATCH` — The epistemic classification tag (`ESTABLISHED`, `MODEL_ASSUMPTION`, `DERIVATION`, `CONDITIONAL_CONSTRUCTION`, `NUMERICAL_OBSERVATION`, `HYPOTHESIS`, `OPEN_QUESTION`) disagrees with `CLAIMS_REGISTER.md` (as governed by dated notes) or misclassifies the unit's actual evidentiary basis.
5. `OVERCLAIM` — The statement strengthens a verdict, robustness reading, stability/convergence claim, or scope beyond what the margin, stated budget figures, controls, or governing sources support (including generalizing beyond the tested M-FLS discretisations or calling a tiny-margin / below-budget verdict "robust" without qualification).
6. `MISSING-PREMISE` — A necessary condition, assumption, budget kind, stopping rule, exterior boundary condition, or caveat from the primary source or governing note is absent in a way that makes the statement misleading or incomplete.
7. `NEEDS-QUALIFICATION` — The statement is broadly supported by its source but has a material ambiguity, imprecision, stale attribution, rounding ambiguity, or unstated nuance that should be qualified.
8. `FAITHFUL` — All numbers, signs, cutoffs, margins, budget figures, labels, locators, register kinds/statuses, premises, and robustness/scope qualifiers are accurately supported by the primary sources and governing register notes.

Findings (all non-`FAITHFUL` verdicts, plus any design/robustness concerns) will be ranked **High / Medium / Lower**, each with pinned line number(s), primary source trace, and proposed replacement language explicitly marked as a proposal only.

## 6. Independent Recomputation Protocol (§8.3 and §8.3a)

1. Read `data/lab/d2_report/section8/PREREG.md` and `POSTHOC.md` to extract the frozen/disclosed rules, budget kinds, and item definitions, and read only the locator/identifier metadata from `table.csv` and `posthoc.csv` (never copying computed `v`, `c`, `m`, `B`, or `label` from `table.csv`, `posthoc.csv`, or `section8_margins.py`).
2. Write `sim/lab/d2_s8_xverify_t1219-5baaf4/recompute.py` (standard-library Python 3, executable with `python3 -I`) that parses every primary data file, report table, log, or register line named in the locator columns directly, computes `v`, `c`, `m = |v - c|`, stated budget figure(s) `B`, and the rule-determined `label` for all 29 primary items (`I01`–`I29`) and every §8.3a post-hoc row.
3. Compare each independently recomputed tuple against the printed row in `TECHNICAL_REPORT.md` (and `table.csv` / `posthoc.csv`), assigning `MATCH` or `MISMATCH`. Every `MISMATCH` is attributed to one or more of: `value`, `cutoff`, `budget_figure`, `rounding`, `locator`, `rule_application`.
4. Write `data/lab/d2_s8_xverify_t1219-5baaf4/recompute.csv` and record its SHA-256 hash BEFORE inspecting or running `sim/lab/d2_report/section8_margins.py`. Only afterwards may `sim/lab/d2_report/section8_margins.py` be run as a comparison check, with the exact order disclosed in `VERIFICATION.md`.

## 7. Robustness-Reading Audit Protocol (§8.4)

In `VERIFICATION.md`, include an explicit subsection auditing §8.4. For every threshold verdict whose recomputed margin $m = |v - c|$ is smaller than **any** committed budget figure of the frozen rule's own kinds (whether or not that figure is the headline budget column), record:
- Item ID, recomputed $m$, and every committed figure of the rule's own kinds exceeding $m$;
- The exact wording used in §8.4 (and §8.3/§8.3a where cross-referenced): whether the draft calls the verdict *robust*, *conditional*, *within budget*, *marginally above/below*, or omits/softens the comparison;
- Whether that wording is supported by the numbers and rules, with proposed replacement wording if not.

## 8. Semi-Blind Control Protocol

1. After enumerating the genuine units of Section 8, construct **at least 8 control variants** covering all 8 required mutation classes (at least one per class):
   - `C-NUM`: mutate a numeric value, cutoff, margin, or budget figure;
   - `C-SIGN`: mutate a sign or inequality direction (`<` vs `>`, `+` vs `-`);
   - `C-LABEL`: mutate a frozen/post-hoc audit label;
   - `C-BKIND`: mutate a budget kind or budget-kind attribution;
   - `C-LOC`: mutate a primary file path, line number, or claim locator;
   - `C-STATUS`: mutate a register disposition / review status;
   - `C-KIND`: mutate an epistemic classification kind;
   - `C-SCOPE`: mutate or strip an N3 scope qualifier (e.g., broadening M-FLS grid results to the foundational hypothesis or unrestricted 3D dynamics).
2. Shuffle genuine units and control variants together under opaque IDs (`U001`, `U002`, ...) in `$LAB_SCRATCH`, write the mapping to `data/lab/d2_s8_xverify_t1219-5baaf4/controls_key.csv`, and seal its SHA-256 digest in `data/lab/d2_s8_xverify_t1219-5baaf4/controls_key.sha256.txt` before grading.
3. Grade every item by opaque ID (writing grades to `$LAB_SCRATCH`), then unblind against `controls_key.csv` and record detection rates and change-specific reasons in `data/lab/d2_s8_xverify_t1219-5baaf4/controls.log`.
4. **Disclosure of limits:** Because the same author constructs the control mutations and grades the interleaved batch, this design is semi-blind only (the auditor knows the mutation classes and can recognize twin units). Self-attested seal timings and hashes enable replay verification but do not constitute an independent cryptographic timestamp authority or a calibrated false-negative rate.

## 9. Success and Failure Criteria

- **Success:** Advance protocol sealed prior to target body reads; 100% once-only coverage of classified units in §§8.1–8.6; independent recomputation of all 29 §8.3 items and all §8.3a rows from primary files prior to any run/read of `section8_margins.py`; all ≥8 control variants detected with change-specific reasons (any miss reported explicitly as a failure); ranked findings with pinned lines, primary traces, and proposal-only replacements; explicit §8.4 robustness-reading subsection; `make verify`, `make replay-check`, and `make stage0-verify` pass and are recorded by summary lines only; all substantive statements classified and N3-scoped; all durable writes strictly inside `scope_paths`.
- **Failure:** Any edit to draft/register/Section 8/frozen files; importing/copying from `section8_margins.py`, `table.csv`, or `posthoc.csv` for independent values; protocol sealed after reading target body text; claim promotion / status change / frozen relabelling / OD pre-emption; duplicate or missing unit coverage; unreported control miss; generalization beyond Section 8 and the classical M-FLS model implementations on their stated discretisations; out-of-scope write, binary file, or limit overrun; unreported command failure.

## 10. N3 Scope Commitment

**MODEL_ASSUMPTION (N3 scope):** Every audit conclusion produced under this protocol holds solely for `publication/2026-12/TECHNICAL_REPORT.md` Section 8 (§§8.1–8.6), its companion artifacts in `data/lab/d2_report/section8/`, and the classical M-FLS model implementations on the stated grids, boxes, exterior boundary conditions, and tolerances referenced therein. Nothing in this audit evaluates, supports, or excludes the foundational Dynamic-Space Hypothesis or other model classes.
