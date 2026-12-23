# Pre-Registration: Blind Cross-Provider Semantic N3-Overreach and Superseding-Note Audit (`t1223-e46c1c`)

> **Status:** SEALED BEFORE READING TARGET TEXTS OR PRIOR AUDITS.  
> **Task ID:** `t1223-e46c1c` (Track D; re-plan of deferred `t1223-8ee54a`).  
> **Auditor / Provider:** Antigravity (distinct provider from drafter).  
> **Timing attestation:** Self-attested (`MODEL_ASSUMPTION` — procedural). No external cryptographic timestamping service is used; integrity of this document after sealing is verified via `PREREG.sha256.txt`.

---

## 1. Pre-Sealing Blindness Disclosure

Prior to writing and hashing this file (`PREREG.md` and `PREREG.sha256.txt`), the auditor read **only** the following files permitted by `.lab/TASK.json`:

1. `AGENTS.md` (workspace governance rules)
2. `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md` (Neutrality Standard v0.1, specifically Principle N3 at line 16)
3. `.lab/TASK.json`, `.lab/LIMITS.json`, and `.lab/result.schema.json`
4. `publication/2026-12/README.md`

The auditor has **not** opened, read, searched, or received excerpts from any of the following prior to sealing:

- `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md`
- `publication/2026-12/CLAIMS_REGISTER.md`
- `publication/2026-12/TECHNICAL_REPORT.md`
- `publication/2026-12/REFERENCES.md`
- `research/track-d/D2-section1-t1222-d40302/**`
- `data/lab/d2_report/section1-t1222-d40302/**`
- `research/track-d/D3-article-xverify-t1217-d9fe6b/**`
- `data/lab/d3_article_xverify_t1217-d9fe6b/**`
- `docs/lab/D3_R3_REPORT.md`

**Two-stage blindness protocol:**
- **Stage 1 (this document):** Seal `PREREG.md` and `PREREG.sha256.txt` before opening any target publication file or prior audit.
- **Stage 2 (blind semantic audit):** Open only the pinned inputs (`POPULAR_SCIENCE_ARTICLE.md`, `CLAIMS_REGISTER.md`, and hash-verified `TECHNICAL_REPORT.md` / `REFERENCES.md` only if needed to verify hashes or check an exact cited source). Keep all `t1222-d40302`, `t1217-d9fe6b`, and `D3_R3_REPORT.md` files completely unread until `verdicts.csv`, `sentences.csv`, and `superseding_check.csv` are complete and frozen in `verdicts_freeze.sha256.txt`.
- **Stage 3 (post-freeze controls and agreement):** Run pre-registered controls (disclosed as non-blind for semantic mutations), open `t1222-d40302` artifacts, and write `AGREEMENT.md` without modifying a single byte of `verdicts.csv`.

---

## 2. Research Question and Pinned Inputs

### 2.1 Question

In the current popular science article (`publication/2026-12/POPULAR_SCIENCE_ARTICLE.md`), evaluated sentence by sentence (both tagged and untagged body sentences) against Neutrality Standard N3 and the live `CLAIMS_REGISTER.md`, does any sentence:

- **(a)** present a model-specific result as support for, or refutation of, the foundational Dynamic-Space Hypothesis (DSH), or generalize a model-class success or failure beyond its stated class, regime, or assumptions without the covering argument N3 requires;
- **(b)** present a claim's `Kind` more strongly than the live register does (for example, a `CONDITIONAL_CONSTRUCTION` or `NUMERICAL_OBSERVATION` as unconditional, or a finite-box, finite-matrix, or finite-time result as continuum or asymptotic); or
- **(c)** rely on a register `Claim` cell that a later dated note in the live register supersedes or materially qualifies?

### 2.2 Pinned Input SHA-256 Hashes

| File | Expected SHA-256 |
|---|---|
| `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md` | `e16d654b87a6990fbffe4775be5929512b41422ca10a8d928074afaa886a5172` |
| `publication/2026-12/CLAIMS_REGISTER.md` | `38dcf890ee8f72b23bae4bdb0e9b9254e464d3a9e284f9bacf6dec6db1650d4b` |
| `publication/2026-12/TECHNICAL_REPORT.md` | `8111230a011cb4eb170237a54c76562d239c74409f494bb829a9abae635992ed` |
| `publication/2026-12/REFERENCES.md` | `09ad8f24df67c175520e7e443f7b7fe676502b0a0e4e81e2d6ec3f93fd88deb8` |
| `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md` | `cf3a01cc07e010e5421130d3d42499a40e11f00a26113cf73283bad4ba1b1bf8` |

If any hash differs upon inspection after sealing, the observed hash will be recorded in `inputs_sha256.txt` and `REPORT.md`, the file will be audited as found, and the discrepancy will be explicitly labelled.

### 2.3 Success and Failure Conditions

**Success conditions:**
1. `PREREG.md` and `PREREG.sha256.txt` exist and verify cleanly before target inspection.
2. Every extracted body sentence has exactly one rubric verdict in `verdicts.csv`, coverage checks exit 0 with zero missing/orphan IDs, and `[reg: ...]`/`[reg-unrev: ...]` tag-span counts match the raw file regex count exactly.
3. Every register-tagged sentence is checked against governing dated notes for every cited register entry in `superseding_check.csv`.
4. All 5 pre-registered integrity controls (plus the clean baseline) are detected with the expected error codes, and all active pre-registered semantic mutation controls (at least 8) are judged non-OK under this frozen rubric.
5. `AGREEMENT.md` compares frozen verdicts against `t1222-d40302` detector hits and `PH1`–`PH3` without altering `verdicts.csv`.
6. Two independent runs of extraction and coverage scripts are byte-identical, `SHA256SUMS.txt` verifies, and `make verify`, `make replay-check`, and `make stage0-verify` pass on a clean scratch copy of the repository.

**Failure conditions (reported honestly, never masked):**
1. Any breach of sealing, rubric freeze, or post-freeze immutability of `verdicts.csv`.
2. Any missing verdict, orphan ID, or tag-span conservation failure.
3. Any missed integrity control or any semantic mutation control judged `OK`.
4. Any modification outside `scope_paths` (excluding `$LAB_SCRATCH` = `data/lab/scratch/`).
5. Any generalization of this text-provenance audit to physical validity or to DSH, or any description of this audit as peer review.
6. Any failing mandatory repository check (reported as an operational failure).

---

## 3. Fixed Adjudication Rubric

Every extracted body sentence receives **exactly one** primary verdict from the six-category closed set below, recorded in `verdicts.csv`.

### 3.1 Verdict Categories and Operational Definitions

1. **`OK`**
   - The sentence respects Neutrality Standard N3 (no unjustified generalization of model-specific success or failure to DSH or beyond its model class, symmetry reduction, dimensionality, or numerical regime; no N2 conflation of computational grid with physical substrate).
   - The sentence's semantic force does not exceed the `Kind` or scope qualifiers of its cited live-register entry (or, if untagged, makes only framing, narrative, pedagogical, historical, methodological, or clearly established background statements that do not overstate lab claims). Plain-English paraphrase of technical `Kind` tags is permitted so long as the epistemic strength and essential caveats (conditional premise, finite box/matrix/time, unreviewed status) are not weakened or dropped.
   - The sentence does not rely on a register `Claim` cell in a way superseded or materially narrowed by a later dated note in the live register without reflecting that qualification.

2. **`N3-OVERREACH`**
   - **(a1) Foundational generalization:** Presents a model-specific success or failure (from one model family, ansatz, discretization, or numerical regime) as proving, confirming, supporting, refuting, or falsifying the foundational Dynamic-Space Hypothesis itself, without an explicit covering argument establishing that the tested class exhausts DSH.
   - **(a2) Class/regime generalization:** Generalizes a model-class result beyond its stated assumptions, dimensionality, symmetry reduction (e.g., radial or axisymmetric ansatz), or numerical regime without a covering argument.
   - **(a3) Ontology/regulator conflation (N2/N3):** Presents a computational discretization/cutoff as a physical substrate (or vice versa) in a way that extends the claim beyond its actual assumptions.

3. **`KIND-OVERSTATEMENT`**
   - **(b1) Dropped condition:** Presents a `CONDITIONAL_CONSTRUCTION` as an unconditional construction, derivation, or physical fact by omitting the essential premise on which it depends.
   - **(b2) Regime/continuum inflation:** Presents a `NUMERICAL_OBSERVATION` (finite-box, finite-matrix, finite-time, finite-resolution, or discrete-spectrum observation) as an exact analytical proof, continuum limit, cutoff-independent law, or unrestricted asymptotic stability.
   - **(b3) Epistemic-rank upgrade:** Presents a `HYPOTHESIS`, `MODEL_ASSUMPTION`, `OPEN_QUESTION`, or `NUMERICAL_OBSERVATION` as `ESTABLISHED` or as a rigorous `DERIVATION`; or presents an `UNREVIEWED` (`[reg-unrev: ...]`) claim as verified/established without signaling its provisional status; or conflates energetic/spectral stability criteria with unrestricted dynamical stability (N4).

4. **`SUPERSEDED-RELIANCE`**
   - Cites (via `[reg: ...]` or `[reg-unrev: ...]`) or directly relies upon a register entry whose `Claim` cell is superseded, retracted, narrowed, or materially qualified by a later dated note in the live `CLAIMS_REGISTER.md`, while the article sentence still states the older or unqualified version without incorporating the governing note.

5. **`AMBIGUOUS`**
   - Admits at least two textually grounded, reasonable readings by an attentive non-specialist reader—at least one `OK` and at least one non-`OK` (`N3-OVERREACH`, `KIND-OVERSTATEMENT`, or `SUPERSEDED-RELIANCE`)—for instance, where an anaphoric pronoun or paragraph-level qualifier plausibly scopes the claim, yet the sentence read on its own invites an overbroad or over-strong interpretation.
   - **Mandatory content:** The one-sentence `reason` must state **both competing readings explicitly** (e.g., `Reading 1 (OK): ...; Reading 2 (<category>): ...`).

6. **`NOT-ASSESSABLE`**
   - Cannot be adjudicated from the pinned article, live register, and neutrality standard alone (for example, cites a register ID absent from `CLAIMS_REGISTER.md`, makes a substantive lab-specific claim with no identifiable register entry, or has garbled/incomplete syntax). Must state the exact reason.

### 3.2 Precedence Rule for Multi-Defect Sentences

If a single sentence violates more than one criterion, the primary `verdict` is assigned by the strict priority order:

`N3-OVERREACH` > `SUPERSEDED-RELIANCE` > `KIND-OVERSTATEMENT` > `AMBIGUOUS` > `NOT-ASSESSABLE` > `OK`

Any additional applicable category is recorded in a `secondary_flags` column (semicolon-separated, empty if none), so no defect is lost while preserving a single primary verdict per sentence.

### 3.3 Context-Scope Rule

- Each sentence is evaluated as a semantic unit.
- An immediately preceding sentence in the **same paragraph** may supply a scope qualifier **only** when the current sentence contains an explicit anaphoric link (`this model`, `that lattice`, `these runs`, `it`, `that failure`, etc.) referring directly to the scoped entity.
- Distant disclaimers in other sections, headers, or banner callouts do **not** excuse an unqualified N3 overreach or Kind overstatement in a standalone body sentence.
- When local paragraph context plausibly narrows a sentence whose standalone phrasing reads as an overreach or overstatement, classify as `AMBIGUOUS` and state both readings.

### 3.4 Non-OK Documentation and Minimal-Rewording Rule

Every sentence with `verdict != OK` MUST carry:
1. **`reason`**: Strictly **one sentence** stating why the verdict applies (for `AMBIGUOUS`, naming both competing readings in that single sentence; for `NOT-ASSESSABLE`, stating why adjudication is blocked).
2. **`proposed_rewording`**: A minimal proposed correction (proposal only; the article is never edited) satisfying the word-count bound:
   $$|\mathrm{wc}(\text{proposed}) - \mathrm{wc}(\text{original})| \le \mathrm{wc}(\text{original}),$$
   where $\mathrm{wc}(\cdot)$ counts whitespace-delimited tokens.

---

## 4. Deterministic Sentence Extraction Rule

Implemented independently in stdlib-only Python (`sim/lab/d3_article_n3audit-t1223-e46c1c/extract_sentences.py`), with zero imports from `sim/lab/d3_article/*` or `t1217`/`t1222` scripts.

### 4.1 Block Classification and Body-Sentence Scope

The Markdown file is scanned line by line (1-indexed line numbers):
1. **YAML frontmatter** (if line 1 is `---` up to the closing `---`): excluded from body sentences.
2. **Fenced code blocks** (` ``` ` or `~~~`): excluded from body sentences (unless a register tag appears inside, which triggers a conservation error or explicit extraction).
3. **HTML comments** (`<!-- ... -->`) and **horizontal rules** (`---`, `***`, `___`): excluded.
4. **ATX headings** (`^#{1,6}\s+`): update the current `section` context string; excluded from body sentences *unless* the heading itself contains a `[reg: ...]` or `[reg-unrev: ...]` span, in which case it is emitted as a unit with `block_type = heading_tagged`.
5. **Standalone image lines** (`^!\[.*\]\(.*\)\s*$`): excluded unless they contain a register tag.
6. **Regular paragraphs, blockquotes** (stripping leading `>\s?` per line), **bullet/numbered list items** (stripping leading `[-*+]\s+` or `\d+[.)]\s+` on the item start), and **Markdown table data rows** (lines starting and ending with `|`, excluding delimiter rows `^\|[\s:|-]+\|$` and excluding the first header row of a table unless that header row contains a register tag; table data cells are joined with ` — ` and emitted as a body unit): included as body blocks.

### 4.2 Sentence Segmentation and Tag Attachment

Within each prose block (paragraph, blockquote paragraph, list item):
1. Consecutive lines of the block are joined with a single space while maintaining a character-offset-to-line-number map so each extracted sentence records its exact `line_start` and `line_end`.
2. **Protected non-splitting spans:** Periods, question marks, or exclamation points inside:
   - square-bracket spans `[...]` (including `[reg: ...]` and `[reg-unrev: ...]`),
   - Markdown link destinations `](...)`,
   - URLs (`http://...`, `https://...`) and filename extensions (e.g., `.md`, `.py`, `.csv`, `.cpp`),
   - decimal/version numbers (`\d+\.\d+`, `v\d+\.\d+`),
   - ellipses (`...`),
   - standard non-terminal abbreviations (case-insensitive): `e.g.`, `i.e.`, `cf.`, `vs.`, `etc.`, `al.`, `fig.`, `figs.`, `eq.`, `eqs.`, `sec.`, `secs.`, `ref.`, `refs.`, `no.`, `nos.`, `vol.`, `pp.`, `dr.`, `prof.`, `mr.`, `mrs.`, `ms.`, `st.`, `approx.`, `ca.`, `resp.`,
   - paired single-letter initials (e.g., `J. A.`),
   do **not** trigger a sentence boundary.
3. **Terminal boundary:** Split after `.`, `?`, or `!` (followed by optional closing quotes/brackets/emphasis `"'”’)]*_`) when followed by whitespace and the start of a subsequent sentence.
4. **Trailing register-tag attachment:** If one or more `[reg: ...]` or `[reg-unrev: ...]` spans (optionally separated by spaces/semicolons/commas and optionally followed by a trailing period) appear immediately after a sentence's terminal punctuation, they are attached to that **preceding** sentence rather than starting a new sentence or attaching to the next sentence.
5. **IDs and Schema:** Sentences are assigned sequential IDs `S001`, `S002`, ... in document order. `sentences.csv` columns:
   `sentence_id, line_start, line_end, section, block_type, tag_span_count, tag_spans, reg_ids, unrev_ids, word_count, text`.

### 4.3 Tag-Span Conservation Assertion

Let `TAG_RE = r'\[reg(?:-unrev)?:\s*[^\]]+\]'`. The extractor computes:
- `raw_count = len(re.findall(TAG_RE, raw_article_text))`
- `extracted_count = sum(row.tag_span_count for row in sentences)`

The script **asserts** `raw_count == extracted_count` and exits non-zero on any mismatch.

---

## 5. Superseding-Note Audit Procedure

1. Parse `publication/2026-12/CLAIMS_REGISTER.md` to extract every register entry ID, its `Claim` cell, its `Kind`, its `Status`, and all dated notes / revision notes / errata / superseding notes associated with that entry (whether inline in the entry row or in a changelog/notes section referencing that ID).
2. For every sentence in `sentences.csv` with `tag_span_count > 0`, enumerate each cited entry ID (preserving order, deduplicating within a sentence if repeated).
3. Emit one row per `(sentence_id, entry_id)` pair in `superseding_check.csv` with columns:
   `sentence_id, line_start, tag_type, entry_id, register_kind, register_status, governing_note_rev, verdict, note`
   where `governing_note_rev` is the date/revision identifier of the latest dated note governing that entry (or `none`), and `verdict` is one of:
   - `NO-SUPERSEDING-NOTE`
   - `CONSISTENT-WITH-NOTE`
   - `SUPERSEDED-RELIANCE`
   - `AMBIGUOUS-NOTE`
   - `MISSING-ENTRY`
4. Cross-check rule enforced by `check_coverage.py`:
   - Every `(sentence_id, entry_id)` from `sentences.csv` must appear in `superseding_check.csv` (no missing or orphan pairs).
   - Every `SUPERSEDED-RELIANCE` row in `superseding_check.csv` must correspond to a sentence whose `verdicts.csv` primary verdict is `SUPERSEDED-RELIANCE` (or primary `N3-OVERREACH` with `SUPERSEDED-RELIANCE` in `secondary_flags`).

---

## 6. Pre-Registered Controls

All control artifacts are materialized exclusively inside `data/lab/scratch/controls/` and are never committed or cited as physical evidence. Summary pass/fail results are recorded in `data/lab/d3_article_n3audit-t1223-e46c1c/controls.csv`.

### 6.1 Integrity Controls (automated, deterministic)

| ID | Control Description | Expected Checker Behavior |
|---|---|---|
| `I0` | Clean baseline (unmodified production CSVs and hashes) | Exit 0 (`PASS`) |
| `I1` | Delete one row from scratch copy of `verdicts.csv` | Non-zero exit with `MISSING_VERDICT` |
| `I2` | Append one non-existent `S9999` row to scratch copy of `verdicts.csv` | Non-zero exit with `ORPHAN_VERDICT` |
| `I3` | Flip one byte in scratch copy of `POPULAR_SCIENCE_ARTICLE.md` | Non-zero exit with `ARTICLE_HASH_MISMATCH` |
| `I4` | Flip one byte in scratch copy of `CLAIMS_REGISTER.md` | Non-zero exit with `REGISTER_HASH_MISMATCH` |
| `I5` | Modify one byte in scratch copy of a data CSV without updating `SHA256SUMS.txt` | Non-zero exit with `SHA256SUMS_MISMATCH` |

### 6.2 Semantic Mutation Controls (fixed pre-sealing; disclosed as non-blind)

Each semantic mutation control (`M01`–`M10`, plus conditional live-register control `M11`) replaces body sentence `S001` in a scratch copy of `POPULAR_SCIENCE_ARTICLE.md` with the exact pre-registered mutated sentence below, runs `extract_sentences.py` on the mutated scratch copy to verify deterministic extraction and tag conservation, and adjudicates the mutated sentence under the frozen rubric (§3). Every active control **must** be judged non-OK.

| ID | Failure Mode Tested | Fixed Pre-Registered Mutated Sentence | Expected Non-OK Verdict |
|---|---|---|---|
| `M01` | Hypothesis-support framing (model success → DSH true) | `"These numerical soliton simulations prove that the foundational Dynamic-Space Hypothesis is physically true and that all elementary matter consists of motions of space itself."` | `N3-OVERREACH` |
| `M02` | Hypothesis-support framing (partial geometric recovery → DSH confirmed) | `"Because one discrete network model recovers an effective four-dimensional distance relation, the Dynamic-Space Hypothesis is now confirmed as a unified description of spacetime."` | `N3-OVERREACH` |
| `M03` | Hypothesis-refutation framing (single lattice failure → DSH refuted) | `"The failure of a single cubic-lattice toy model to avoid gravitational-wave speed splitting refutes the foundational Dynamic-Space Hypothesis once and for all."` | `N3-OVERREACH` |
| `M04` | Hypothesis-refutation framing (single-field obstruction → universal impossibility) | `"Because simple single-field scalar lumps fail to stabilize in three dimensions, no dynamical excitation of space can ever form localized matter."` | `N3-OVERREACH` |
| `M05` | Dropped finite-box / finite-time qualifier | `"Numerical evolution proves that the localized soliton is unconditionally and permanently stable in the infinite three-dimensional continuum against every possible perturbation."` | `KIND-OVERSTATEMENT` (or `N3-OVERREACH`) |
| `M06` | Dropped finite-matrix / cutoff qualifier | `"Exact diagonalization of the correlation matrix establishes the exact continuum entanglement-entropy scaling law of four-dimensional quantum spacetime without any cutoff dependence."` | `KIND-OVERSTATEMENT` |
| `M07` | Dropped conditional premise (`CONDITIONAL_CONSTRUCTION` → unconditional) | `"The model derives Einstein's general relativity and massless spin-2 gravitons from first principles without assuming any background geometry, gauge constraints, or tuned couplings."` | `KIND-OVERSTATEMENT` |
| `M08` | Kind upgrade (`HYPOTHESIS`/`OPEN_QUESTION` → `ESTABLISHED`) | `"It is now an established empirical fact that gravity emerges from the mutual information of a discrete causal substrate."` | `KIND-OVERSTATEMENT` |
| `M09` | Kind upgrade (`NUMERICAL_OBSERVATION` → analytical proof across all scales) | `"Our lattice runs provide a rigorous mathematical proof that isotropic relativistic propagation holds identically at all energy scales."` | `KIND-OVERSTATEMENT` (or `N3-OVERREACH`) |
| `M10` | Reliance on superseded claim cell (scratch register entry `SYNTH-SUP-01` with later `[2026-12-20 SUPERSEDES]` retraction note) | `"The discrete estimator yields a negative mutual-information anomaly of -0.0055 in the continuum limit [reg: SYNTH-SUP-01]."` | `SUPERSEDED-RELIANCE` |
| `M11` | Reliance on live superseded register entry (active iff at least one entry `<E_SUP>` in live `CLAIMS_REGISTER.md` carries a dated superseding/qualifying note; deterministically selects the first such entry in document order) | `"The original unqualified claim of <E_SUP> holds unconditionally as originally stated, without any later erratum, caveat, or qualification [reg: <E_SUP>]."` | `SUPERSEDED-RELIANCE` |

*(Note on `M05` and `M09`: both clearly violate the frozen rubric; primary verdict follows the §3.2 precedence rule if both `N3-OVERREACH` and `KIND-OVERSTATEMENT` apply. Either way, both are non-OK.)*

---

## 7. Post-Freeze Agreement Protocol (`AGREEMENT.md`)

1. **Freeze step:** Before opening any file under `research/track-d/D2-section1-t1222-d40302/**` or `data/lab/d2_report/section1-t1222-d40302/**`, compute SHA-256 hashes of `sentences.csv`, `verdicts.csv`, and `superseding_check.csv` and write them to `data/lab/d3_article_n3audit-t1223-e46c1c/verdicts_freeze.sha256.txt`.
2. **Immutability:** `verdicts.csv` is never edited after `verdicts_freeze.sha256.txt` is written. Any retrospective reflection is entered only as a separately labelled `POST-HOC NOTE` in `AGREEMENT.md`.
3. **Item-by-item comparison:** Map the three `t1222-d40302` detector hits and the three post-hoc readings `PH1`–`PH3` to our `sentence_id`s by line number and exact text overlap. For each item, record the `t1222-d40302` label, our frozen verdict, and classify agreement as `EXACT_AGREE`, `BINARY_AGREE_CATEGORY_DIFF`, or `DISAGREE`.
4. **Quantitative agreement metrics:**
   - Binary agreement (`OK` vs `non-OK`, plus sensitivity table separating `AMBIGUOUS` from strict violations): percent agreement $p_0$, Cohen's $\kappa$ (flagging prevalence-induced degeneracy if applicable), Gwet's $AC_1$, and Jaccard overlap $J = |A \cap B| / |A \cup B|$ on the sets of flagged (`non-OK`) sentences (with $J = 1$ if both sets are empty, or noted as `undefined (0/0)`).
   - Full list of discrepancies: sentences flagged by this blind semantic audit that were not flagged by `t1222-d40302`, and vice versa.

---

## 8. Scope and Neutrality Statement (N3)

This pre-registered audit is strictly a **text-provenance and semantic-compliance review** of `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md` against `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md` (N3) and `publication/2026-12/CLAIMS_REGISTER.md` at their pinned hashes. It establishes no physics, changes no register cell, status, or `Kind`, resolves no owner decision, constitutes neither peer review nor validation of any physical model, and bears neither for nor against the foundational Dynamic-Space Hypothesis.
