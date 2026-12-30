# Article PROVENANCE-tag census (task `t1230-f68ff6`, Track D, read-only)

> **Classification legend.** Every substantive statement carries one of `[ESTABLISHED]`, `[MODEL_ASSUMPTION]`, `[DERIVATION]`, `[CONDITIONAL_CONSTRUCTION]`, `[NUMERICAL_OBSERVATION]`, `[HYPOTHESIS]`, `[OPEN_QUESTION]`, with N3 scope.
> **Author:** Claude (research-author role), revision 0. **Pre-registration:** [`PREREG.md`](PREREG.md), SHA-256 `99dae79a2ae821452cd4c2d15888738ec5b7440c2cffbd8ce53dc90c59b5295e` ([`PREREG.sha256.txt`](PREREG.sha256.txt)). It was sealed after mechanical inputs were hashed and before any cited target was read for adjudication. There are no addenda.
> **Scope (N3), applies to the whole report.** `[MODEL_ASSUMPTION]` The outcome concerns only whether the 33 PROVENANCE-tagged sentences of `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md` (SHA-256 `409aa61a…250e`) are faithful to their cited targets at the pinned hashes. It says nothing about physics, the M-FLS model or any other model, any model class, or the foundational Dynamic-Space Hypothesis. A provenance-wording defect is a defect in how the draft article describes its sources. Nothing more.

## 1. Independence disclosure

`[MODEL_ASSUMPTION]` *(scope: this audit's evidential weight)*. The author is a fresh Claude session, from the same provider as the article's author, so this audit is **not independent**. Independence comes only from the pending Antigravity cross-provider review. The author is also **not blind**:

- `AGENTS.md` and `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md` are mandatory session reading and were read in full before sealing. Both are cited targets.
- The 12-30 spot audit's verdicts on article lines 99 and 125 (its units ART-04 and ART-02) were read before sealing.

See `PREREG.md` §0.

## 2. Question, success and failure conditions (as pre-registered)

**Question.** Do the article's PROVENANCE-tagged sentences state what their cited targets support, as worded?

**Outcome rule** (`PREREG.md` §5):
- `PROVENANCE-SUPPORTED` if no unit is `ERROR-FOUND` or `MISSING-PREMISE`, otherwise `PROVENANCE-UNDERMINED`.
- The spot audit's hypothesis counts as confirmed for this population if at least one defective unit is `NEW` relative to the 12-30 known-defects annex and the 12-30 release-blocking list.

## 3. Extraction and reconciliation

`[NUMERICAL_OBSERVATION]` *(command: `sh sim/lab/article_provenance_census-t1230-f68ff6/run_all.sh`; scope: the pinned article)*. The pre-registered split rule (`PREREG.md` §3) gives:
- 33 PROVENANCE tags, all 33 assigned, in 33 units. There are 0 multi-tag sentences and 0 nonexistent target paths.
- The units sit on 17 article lines. Line 6 is in the headline block. Some lines carry several single-tag sentences: 13, 15, 17, 97, 99, 103, 109 and 111.
- No tag was dropped or merged.

Extraction output: [`units.csv`](../../../data/lab/article_provenance_census-t1230-f68ff6/units.csv).

## 4. Per-unit verdicts

`[DERIVATION]` *(premises: PREREG §4 taxonomy and locator/multi-target rules; verbatim quotes in [`verdicts.csv`](../../../data/lab/article_provenance_census-t1230-f68ff6/verdicts.csv), all verified by `quote_check.py`; scope: provenance fidelity only)*.

`quote_check.py` verifies all 33 article quotes, all 62 target quotes (`path:line`), the 9 insertion-only advisory wordings and every cross-reference. "BL" means a borderline unit that gets a sensitivity reading.

| Unit | Art. line | Cited target | Verdict | BL | Key target locator(s) |
|---|---|---|---|---|---|
| P01 | 6 (headline) | CLAIMS_REGISTER.md | CONSISTENT | vs NR | `CLAIMS_REGISTER.md:3`, `:8` |
| P02 | 13 | dossier §1.3 | **NEEDS-REWORDING** (locator) | vs C | `dosije.md:48`, `:34`, `:32` |
| P03 | 13 | dossier §1.3, §2.1 | CONSISTENT | vs NR | `dosije.md:90`, `:48` |
| P04 | 13 | dossier §1.5 | CONSISTENT | — | `dosije.md:60` |
| P05 | 15 | standard N6 | CONSISTENT | — | `MODEL_ASSUMPTIONS…:24` |
| P06 | 15 | standard N6 | CONSISTENT | vs NR | `:24` |
| P07 | 15 | standard N6 | CONSISTENT | — | `:24` |
| P08 | 17 | dossier §2 | **NEEDS-REWORDING** (Axiom 2 paraphrase) | vs C | `dosije.md:76`, `:78`, `:80`, `:82` |
| P09 | 17 | dossier §2 | CONSISTENT | — | `dosije.md:84` |
| P10 | 17 | dossier §2 | CONSISTENT | vs NR | `dosije.md:86` |
| P11 | 25 | dossier §1.3 | CONSISTENT | — | `dosije.md:50` |
| P12 | 27 | standard N1 | CONSISTENT | vs NR | `MODEL_ASSUMPTIONS…:12` |
| P13 | 27 | standard N3 | **NEEDS-REWORDING** | vs C | `:16` |
| P14 | 39 | REFERENCES.md | CONSISTENT | — | `REFERENCES.md:12`; article `:39` |
| P15 | 45 | standard N4 | CONSISTENT | — | `MODEL_ASSUMPTIONS…:19` |
| P16 | 45 | standard N4 | **NEEDS-REWORDING** | vs MP, vs C | `:20` |
| P17 | 61 | dossier §2 | CONSISTENT | vs NR | `dosije.md:84`, `:82` |
| P18 | 63 | CLAIMS_REGISTER.md | CONSISTENT | — | `CLAIMS_REGISTER.md:572` (B6C-12 kind) |
| P19 | 83 | standard N3 | CONSISTENT | — | `MODEL_ASSUMPTIONS…:16` |
| P20 | 87 | CLAIMS_REGISTER.md | CONSISTENT | vs NR | `CLAIMS_REGISTER.md:6`, `:8` |
| P21 | 97 | AGENTS.md | CONSISTENT | vs NR | `AGENTS.md:3`, `:35` |
| P22 | 97 | AGENTS.md | CONSISTENT | — | `AGENTS.md:8`, `:10` |
| P23 | 99 | CLAIMS_REGISTER.md | CONSISTENT | — | `CLAIMS_REGISTER.md:3` |
| **P24** | 99 | publication README | **ERROR-FOUND** (source attribution) | vs MP | `README.md:13`; `CLAIMS_REGISTER.md:7` |
| **P25** | 103 | checker README | **MISSING-PREMISE** | vs EF | `d3_article/README.md:33`, `:31`, `:54` |
| P26 | 103 | checker README | CONSISTENT | vs NR | `d3_article/README.md:49` |
| P27 | 103 | checker README | CONSISTENT | — | `d3_article/README.md:29` |
| P28 | 109 | standard §5 | CONSISTENT | — | `MODEL_ASSUMPTIONS…:172–174` |
| P29 | 109 | CLAIMS_REGISTER.md | **NEEDS-REWORDING** | vs C | `CLAIMS_REGISTER.md:580` (J1R-01 scope), `:582`, `:724` |
| P30 | 109 | CLAIMS_REGISTER.md | CONSISTENT | — | `CLAIMS_REGISTER.md:580`; absence check below |
| P31 | 111 | standard N3 | CONSISTENT | vs NR | `MODEL_ASSUMPTIONS…:16` |
| P32 | 111 | standard §7 | **NEEDS-REWORDING** (locator) | vs C | `:193`, `:16` |
| **P33** | 125 | CLAIMS_REGISTER.md | **MISSING-PREMISE** | vs EF | `CLAIMS_REGISTER.md:26`; article `:39`; `d3_article/README.md:33` |

Rationales are in the `rationale` column of `verdicts.csv`. Four units rest on judgements about the Serbian dossier text and are flagged there: P02, P03, P08 and P10.

**Absence check for P30** `[NUMERICAL_OBSERVATION]` *(command: `awk 'NR>=391 && NR<740 && /^\| [A-Z0-9]+-[0-9]+[a-z]? \|/ && tolower($0) ~ /famil/' publication/2026-12/CLAIMS_REGISTER.md`; scope: the register's main table, lines 391–739)*:
- 13 main-table rows contain "famil".
- None of them concerns discrete or relational model families as a whole. They concern soliton or perturbation families of the continuum model.

**Status tally for P20** `[NUMERICAL_OBSERVATION]` *(command: the status-column `awk … | sort | uniq -c` listed in `commands_run`; same scope)*. There are 297 main-table entries:
- 190 UNREVIEWED
- 45 REVIEWED-CROSS-PROVIDER
- 37 REVIEWED-SAME-PROVIDER
- 23 RETRACTED
- 2 UNREVIEWED · CONTESTED

## 5. Defective units: findings, advisory wordings and cross-reference

Advisory wordings are insertion-only and are **not applied**. The drafts are pinned by frozen checkers under open owner decisions.

### P24: `POPULAR_SCIENCE_ARTICLE.md:99`, sentence 4, ERROR-FOUND

`[DERIVATION]` *(premises: PREREG §4 source-attribution rule; quotes `README.md:13`, `CLAIMS_REGISTER.md:7`)*.
- **Defect.** The sentence's only proposition is a two-tier rule: a claim reviewed by a same-provider agent may appear in the article body, while a headline claim needs a cross-provider reviewer. Its only cited target, `publication/2026-12/README.md`, states only "at least `REVIEWED`" (`:13`). The split is in `CLAIMS_REGISTER.md:7` and `sim/lab/d3_article/README.md:28`.
- **Adjacent reading.** The README is compatible with the rule, so the adjacent reading is MISSING-PREMISE. That reading is still defective.
- **Advisory wording.** Append `[PROVENANCE: publication/2026-12/CLAIMS_REGISTER.md]` after the README tag. This is the same fix the spot audit proposed.
- **Cross-reference.** NEW relative to the annex and the release-blocking list. Neither lists any item at article line 99: the only article locator in either file is `POPULAR_SCIENCE_ARTICLE.md:57`, at `ANNEX.md:73` and `blockers.csv` rows 4–5. The unit is already identified by the 12-30 spot audit as ART-04 (`research/track-d/ready-rows-spotaudit-t1230-2578fc/REPORT.md:99`).

### P25: `POPULAR_SCIENCE_ARTICLE.md:103`, sentence 2, MISSING-PREMISE (new to all three records)

`[DERIVATION]` *(premises: PREREG §4; quotes `sim/lab/d3_article/README.md:31`, `:33`, `:54`)*.
- **Defect.** "a script checks every tag against the register and its eligibility rules" leaves out the restriction that the cited checker README states:
  - only `reg`, `reg-unrev` and `withdrawn` tags are checked against the register;
  - `ESTABLISHED` tags are checked against `REFERENCES.md`;
  - `PROVENANCE` tags are checked only for "the path exists in the repository" (`:33`);
  - `[HYPOTHESIS]` and `[OPEN_QUESTION]` labels are not checked at all (`:31`, "—").
- **Why it matters.** The omission widens what the reader is told was machine-checked, and that includes the PROVENANCE population audited here.
- **Adjacent reading.** ERROR-FOUND, if "every tag" is read as a universal claim that the README's table contradicts.
- **Advisory wording.** "…a script checks every **register** tag against the register and its eligibility rules **(provenance tags only for the existence of the cited path, and classification labels not at all)**; …"
- **Cross-reference.** NEW. It is not in the annex, the release-blocking list or the spot audit (cross-reference greps in `commands_run`).

### P33: `POPULAR_SCIENCE_ARTICLE.md:125`, sentence 2, MISSING-PREMISE

`[DERIVATION]` *(premises: PREREG §4; quotes `CLAIMS_REGISTER.md:26`, article `:39`, `d3_article/README.md:33`)*.
- **Defect.** "the claims register behind every tagged sentence in this article" leaves out three things:
  - the register's own record that some accepting review texts are withheld (rule (e), `:26`);
  - that PROVENANCE-tagged sentences (33 tags) rest on project files, not on register entries;
  - that `[ESTABLISHED: ref needed]` and `[PLACEHOLDER]` tags have no register or reference support yet (e.g. article `:39`).
- **Adjacent reading.** ERROR-FOUND.
- **Advisory wording.** Insert "(provenance-tagged sentences point to project files instead, some review texts are withheld, and remaining reference placeholders are marked)" after "in this article".
- **Cross-reference.** NEW relative to the annex and the release-blocking list. It is already identified by the spot audit as ART-02 (`…/REPORT.md:97`). This census adds the PROVENANCE-tag omission to the spot audit's finding.

### NEEDS-REWORDING units (not defective, reported separately)

Minimal insertion-only wordings are in `verdicts.csv`:
- **P02:** add the §1.1 locator.
- **P08:** "stable, self-sustaining dynamical configuration" (Axiom 2).
- **P13:** add the N3 assumptions and explicit-argument clause.
- **P16:** "says nothing conclusive about"; N4 says "does not demonstrate" and allows "a meaningful conditional existence result".
- **P29:** J1R entries are scoped to "the submitted classes" of one submission.
- **P32:** the second clause is N3's wording, not §7's; add the N3 locator.

## 6. Census outcome and sensitivity

`[NUMERICAL_OBSERVATION]` *(command: `run_all.sh`; output [`outcome.txt`](../../../data/lab/article_provenance_census-t1230-f68ff6/outcome.txt))*.

| Verdict | Count |
|---|---|
| CONSISTENT | 24 |
| NEEDS-REWORDING | 6 |
| MISSING-PREMISE | 2 |
| ERROR-FOUND | 1 |
| NOT-DETERMINED | 0 |

**Pre-registered outcome: `PROVENANCE-UNDERMINED`** (3 defective units: P24, P25 and P33). All 3 are NEW relative to the annex and the release-blocking list, so the spot audit's hypothesis is **CONFIRMED-FOR-THIS-POPULATION** under the PREREG §5 rule.

`[DERIVATION]` *(sensitivity; premises: per-unit adjacent readings recorded in `verdicts.csv`, `borderline` column; scope: this population)*:

| Reading | Defective | Outcome | Hypothesis |
|---|---|---|---|
| Base | 3 | UNDERMINED | confirmed (3 NEW; 1 new to every record) |
| P24→MP, P25→EF, P33→EF (adjacent defective readings) | 3 | UNDERMINED | confirmed |
| P16→MP (adjacent stricter reading) | 4 | UNDERMINED | confirmed |
| Any 0–6 NR units read as CONSISTENT, or any of the 10 C/NR-borderline CONSISTENT units read as NR | 3 | UNDERMINED | confirmed |
| P25 alone read non-defective (charitable "each tag per its type" reading; *not* an adjacent class under PREREG) | 2 | UNDERMINED | confirmed by rule, but every remaining defect was already known from the spot audit |
| P24, P25 and P33 all read non-defective (e.g. a TR-03-style "incomplete attribution = NEEDS-REWORDING" reading; *not* pre-registered) | 0 | SUPPORTED | not confirmed |

`[DERIVATION]` *(scope: the PREREG §4 rules)*. Under every pre-registered adjacent reading the outcome stays UNDERMINED. It flips only if all three defective units are downgraded at once, using readings that the PREREG's source-attribution and material-omission rules do not admit.

## 7. Interpretation (scoped)

- `[NUMERICAL_OBSERVATION]` *(scope: this population)*. 3 of 33 PROVENANCE units (9%) are defective and 6 need rewording. The defects cluster in the project-process sentences of §§9–10 (lines 99, 103 and 125), which describe the project's own review and checking machinery. All 8 units citing the dossier and all 11 units citing the neutrality standard are non-defective (5 of these 19 need rewording). The owner-intuition (N6) sentences are faithful to the dossier.
- `[HYPOTHESIS]` *(untested; scope: the D3 article workflow)*. Self-descriptions of process may be paraphrased from memory of the rules rather than from the cited file. The checker's path-only test for PROVENANCE tags (`d3_article/README.md:33`) cannot catch this. P25 is an instance of the article misdescribing that very limitation. This is a hypothesis about the drafting workflow, not about any model.
- `[MODEL_ASSUMPTION]` Nothing here bears on physics, any model, any model class or the foundational hypothesis.

## 8. Out-of-population observation (not adjudicated)

`[OPEN_QUESTION]` *(scope: one reg-tagged sentence outside this census)*. Article line 109 says "The register does hold a few entries on particular discrete constructions: … [reg: J1R-03, J1R-14] … [reg-unrev: C1N-04]". The register also holds E2S entries on the Poisson causal-network ensembles, for example `CLAIMS_REGISTER.md:732` (E2S-04). Whether that sentence should list them is outside this PROVENANCE census and was not adjudicated.

## 9. Integrity checks

- `[NUMERICAL_OBSERVATION]` *(command: `sh sim/lab/article_provenance_census-t1230-f68ff6/hash_inputs.sh data/lab/article_provenance_census-t1230-f68ff6/inputs_sha256_end.txt` then `cmp` against the start file)*. The 12 input hashes at the end are byte-identical to those at the start ([`inputs_sha256_start.txt`](../../../data/lab/article_provenance_census-t1230-f68ff6/inputs_sha256_start.txt), [`inputs_sha256_end.txt`](../../../data/lab/article_provenance_census-t1230-f68ff6/inputs_sha256_end.txt)). No draft, register, checker, readiness matrix or earlier record was modified.
- `[NUMERICAL_OBSERVATION]` *(command: `quote_check.py --self-test`, inside `run_all.sh`)*. The self-test passes:
  - a mutated target quote (P01, one character) is rejected;
  - a mutated advisory wording (P02, first character deleted) is rejected as non-insertion.
- `[NUMERICAL_OBSERVATION]` *(commands: `make verify`, `make replay-check`, run in this workspace snapshot, not a clean git checkout; the workspace is not a git repository)*:
  - `make verify`: `SUMMARY: 30 passed, 0 failed`.
  - `make replay-check`: `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`; `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`; `[PASS] --self-test-fail exited with status 1 on single-field boundary corruption (1/82 failed) as required.`
  - Toolchain: Python 3.14.8. `g++ --version` could not be run in this sandbox: xcrun cache write was not permitted.
- The third mandatory check was not run. This change adds only new files and touches no frozen data. The runner executes it at integration.

## 10. Model-assumptions register (neutrality standard §3)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | None. This is a provenance audit of draft text and introduces no physical model or axiom. | `NOT APPLICABLE` | PREREG §9 |
| Mathematical model | None (string matching, subsequence test, counts) | `NOT APPLICABLE` | `quote_check.py` |
| Discretization / regulator / boundary conditions | None | `NOT APPLICABLE` | — |
| Other numerical choices | Sentence-split regex `(?<=[.?!])\s+(?=[A-Z*])`; exact substring quote matching; insertion-only = character subsequence | `COMPUTATIONAL` (audit protocol) | PREREG §§3, 6 |
| Excitation ladder X0–X5 | NOT APPLICABLE | — | — |
| Geometric facets | NOT APPLICABLE | — | — |
| Result type | Census of provenance fidelity (bookkeeping) | — | — |
| Scope sentence (N3) | "This result holds only for the 33 PROVENANCE-tagged sentences of the article at SHA-256 `409aa61a…250e`, judged against their cited targets at the pinned hashes under the PREREG taxonomy, by a same-provider author." | | |

## 11. Reproduction

```sh
sh sim/lab/article_provenance_census-t1230-f68ff6/run_all.sh
```

Requires Python ≥ 3.8, stdlib only, and `shasum`. The verdicts are fixed in `build_verdicts.py` (the `SPEC` table). `quote_check.py` re-verifies them independently against the files.
