# Preregistration — D2 Section 2: model classes and a cross-section audit of model assumptions (task t1222-d60bf4)

Author: Claude (research-author role), 2026-12-22. Sealed by `PREREG.sha256.txt` before the first audit run. Drafting and consistency check only: no new computation, no register entry, no status, Kind or claim cell changes.

## 0. Disclosure about what was read before sealing

To choose the comparison keys and the statements to compare, the author read §3.1–§3.2, §3.20, §4.1–§4.2, §4.10, §4.14, §4.17, §6.1 and §7.10 of `publication/2026-12/TECHNICAL_REPORT.md`, the 13 rows of `publication/2026-12/CLAIMS_REGISTER.md` with Kind `MODEL_ASSUMPTION`, the stage-2d rows B6D-29 … B6D-37, and §4.1, §4.2, §4.4 of `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md`. So the statement inventory was **not** chosen blind. What this preregistration fixes before the audit runs is the verdict rules. The audit script applies them mechanically to the frozen inventory `sim/lab/d2_report/section2-t1222-d60bf4/statements.json`, whose SHA-256 is also sealed. The author expected, before the run, that the inventory would produce at least the B6d box/grid and exterior-condition coverage conflicts and the E2 Poisson/fixed-count conflict with the neutrality standard. That expectation is recorded here so that it cannot be presented later as a surprise.

## 1. Question

Which model classes do the technical report's results concern? Do the model assumptions stated in §3.2, §4.2, §4.17, §6.1, §7.10 and the claims register agree with each other on fixed keys? Is every `MODEL_ASSUMPTION` register entry attributed to exactly one model class?

## 2. Model classes (fixed)

| ID | Class |
|---|---|
| CL1 | Classical two-field M-FLS model (fields, normalisation $\sigma(\infty)=1$, flat background, imposed ansätze and premises on it) |
| CL2 | M-FLS plus the postulated linear tensor sector of the historical effective-metric and rotation reports (B6hist: `sim/c1_light_metric.cpp`, `sim/c2_rotation_fd.cpp`) |
| CL3 | Bare-mass ($\alpha_b\ne0$) and massive-$\sigma$ ($m_\sigma\ne0$) deformations |
| CL4 | Finite-difference and finite-box computational models (B1, B2, B4s, B4k, B6c, B6d): discretisation, box, boundary condition, solver and stopping rule (N2 layers iii–vi) |
| CL5 | Historical E2 causal-set constructions |

**Attribution rule.** A `MODEL_ASSUMPTION` entry goes to CL4 if its content is a discretisation, box, boundary condition, regulator, solver or stopping-rule choice. Otherwise it goes to the physical/mathematical class whose premise it states (CL1, CL2, CL3 or CL5), using the entry's scope cell. An entry that states no premise of any of the five classes is `UNATTRIBUTED` with a reason. Each entry receives exactly one value.

## 3. Sources and comparison keys (fixed)

Primary sources: TR §3.2, §3.20 (the B4k register, added because §7.10 names it as one of the four applicable registers), §4.2, §4.17, §6.1, §7.10 and the claims register (`REG:<ID>`). Secondary source, reported separately: neutrality standard §4 (`NS:4.x`). A conflict that involves a secondary source is reported, labelled secondary, and does not count toward the primary tally.

Keys: `field_content`, `sigma_normalisation`, `omega_range`, `boundary_exterior`, `imposed_sectors_couplings`, `mass_identification`, `discretisation_box`, `background_geometry`.

Each statement in the inventory has: a verbatim quote (must be found in its file, else the audit fails), a source, a key, a physical class (`MFLS`, `MFLS+T`, `DEF`, `E2`), a scope (set of sub-models: B1, B2, B4s, B4k, B6c, B6d-1, B6d-2a, B6d-2b, B6d-2c, B6d-2d, C1a, C1a-def, B6hist, E2), value tokens `family:value`, and a list of families for which it enumerates values exhaustively over its scope.

**Normalisation rule.** Tokens record values only at the level of detail common to the compared statements. A qualifier present in only one statement goes into the note, not into a token.

## 4. Pair set and verdict rules (fixed)

Pairs: every unordered pair of statements with the same key and **different** sources.

Applied in order:
- **R1 NOT-COMPARABLE** if the physical classes differ, or if the scopes are disjoint.
- **R2 CONFLICT (VALUE)** if one statement has token $a$ and the other token $b$ with $\{a,b\}$ in the fixed exclusive-pair list (in `statements.json`: fixed/Poisson counts; $\sigma(\infty)=1$/free; tensor sector postulated/derived; mass identification imposed/derived; X1 established on an interval/at sampled points only; $\sigma$ massless/massive).
- **R3 CONFLICT (COVERAGE)** if statement A is exhaustive for a family $F$, scope(B) ⊆ scope(A), and B has a token of family $F$ that A lacks (or the same with A and B exchanged). This covers an enumerated value set that a narrower-scope statement contradicts.
- **R4 AGREE** otherwise.

**Conflict definition.** A CONFLICT is a pair that R2 or R3 flags: two statements about the same physical class, with overlapping scopes, that cannot both be true as written over their stated scopes. A CONFLICT is reported verbatim with locators (`file:line`) in the task report and in Section 2. It is not resolved in other sections, which stay out of scope.

## 5. Outputs

- `data/lab/d2_report/section2-t1222-d60bf4/assumption_attribution.csv`: every register row with Kind `MODEL_ASSUMPTION` (found mechanically), with class, reason, and the number of citations in the TR and the article.
- `data/lab/d2_report/section2-t1222-d60bf4/pairwise_comparison.csv`: every pair with verdict, rule, locators, quotes.
- `SHA256SUMS.txt` over the data files.

## 6. Section 2 and the splice decision

Section 2 uses the existing statement-unit format: one bold label per unit; `[reg: ID; KIND; STATUS]` quoted exactly; `[unreg: U2-n]` rows in a §2 table marked not eligible for the article. It holds one register per class, an explicit N3 sentence, and every audit CONFLICT. If inserting it into the TR makes any currently passing committed checker fail, Section 2 is delivered as `research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md` and the TR is not edited at all.

## 7. Checker and negative controls (fixed)

`check_section2.py` rules: L (one bold label per unit, from the seven kinds); R (every `[reg: …]` Kind and Status equals the register); U (every `[unreg: U2-n]` has a table row, and every row is cited); A (every `MODEL_ASSUMPTION` row of the register appears in the attribution CSV with exactly one class or `UNATTRIBUTED` plus a reason, and each attributed entry is named in the class register of its class in the draft); C (every CONFLICT pair ID in `pairwise_comparison.csv` appears in the draft); N (the N3 sentence is present verbatim); K (every reference key named in the draft is a content-checked key of `REFERENCES.md`); P (a premise list is present for every DERIVATION unit: the unit contains "Premises" or "premises"); H (the TR and register SHA-256 equal the pre-task values, so no other section changed); S (the audit CSV hash equals `SHA256SUMS.txt`); G (no unit contains, case-insensitive, "refutes the Dynamic-Space Hypothesis", "falsifies the foundational", "rules out the foundational" or "excludes the foundational").

Negative controls (each must make the checker exit non-zero with the named rule; the unmodified draft must exit 0):
NC01 wrong status · NC02 wrong kind · NC03 dropped premise in a DERIVATION unit · NC04 dropped conflict · NC05 class misattribution in the CSV · NC06 missing N3 sentence · NC07 invented reference key · NC08 missing label · NC09 double label · NC10 unreg citation without a row · NC11 attribution row deleted · NC12 TR byte changed · NC13 CSV changed without SHA update · NC14 MA entry dropped from its class register · NC15 generalisation to the foundational hypothesis ("refutes the Dynamic-Space Hypothesis").
