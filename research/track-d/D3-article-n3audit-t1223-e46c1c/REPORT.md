# Blind Cross-Provider Semantic N3-Overreach and Superseding-Note Audit of `POPULAR_SCIENCE_ARTICLE.md` (`t1223-e46c1c`)

> **Status:** PROVISIONAL AUDIT REPORT (`UNREVIEWED`, review only; no edits to `publication/2026-12/**`, the claims register, `sim/lab/d3_article/**`, or any frozen/historical file; no new physics computation).  
> **Task ID:** `t1223-e46c1c` (Track D; re-plan of deferred `t1223-8ee54a`).  
> **Auditor / Provider:** Antigravity (distinct provider from the article drafter, Claude).  
> **Not peer review:** This document is a model-executed text-provenance and semantic-compliance audit, not scientific peer review.

---

## 1. Research Question and Sealed Protocol

- **[MODEL_ASSUMPTION]** *(Procedural blindness and timing disclosure — self-attested)* The pre-registration [`PREREG.md`](PREREG.md) was written and sealed to [`PREREG.sha256.txt`](PREREG.sha256.txt) (SHA-256 `6518b4ec276d79670246a9c363da8b3bfbed85a04ad05ba94899400fb5e73a58`) **before** opening `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md`, `publication/2026-12/CLAIMS_REGISTER.md`, `publication/2026-12/TECHNICAL_REPORT.md`, `publication/2026-12/REFERENCES.md`, or any prior audit (`t1222-d40302`, `t1217-d9fe6b`, `docs/lab/D3_R3_REPORT.md`). Only `AGENTS.md`, `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md`, `.lab/TASK.json`, `.lab/LIMITS.json`, `.lab/result.schema.json`, and `publication/2026-12/README.md` were read before sealing. After completing the blind sentence-by-sentence audit, `sentences.csv`, `verdicts.csv`, and `superseding_check.csv` were frozen in `data/lab/d3_article_n3audit-t1223-e46c1c/verdicts_freeze.sha256.txt` **before** opening any `t1222-d40302` file. Because no external cryptographic timestamping authority was used, this two-stage ordering is **self-attested**. [scope: procedural governance of `t1223-e46c1c`]
- **[NUMERICAL_OBSERVATION]** All five pinned input files matched their expected SHA-256 hashes in `.lab/TASK.json` bit-for-bit (`data/lab/d3_article_n3audit-t1223-e46c1c/inputs_sha256.txt`; verified by `shasum -a 256` and `check_coverage.py`):
  - `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md`: `e16d654b87a6990fbffe4775be5929512b41422ca10a8d928074afaa886a5172` (MATCH)
  - `publication/2026-12/CLAIMS_REGISTER.md`: `38dcf890ee8f72b23bae4bdb0e9b9254e464d3a9e284f9bacf6dec6db1650d4b` (MATCH)
  - `publication/2026-12/TECHNICAL_REPORT.md`: `8111230a011cb4eb170237a54c76562d239c74409f494bb829a9abae635992ed` (MATCH)
  - `publication/2026-12/REFERENCES.md`: `09ad8f24df67c175520e7e443f7b7fe676502b0a0e4e81e2d6ec3f93fd88deb8` (MATCH)
  - `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md`: `cf3a01cc07e010e5421130d3d42499a40e11f00a26113cf73283bad4ba1b1bf8` (MATCH)
  [scope: pinned snapshot inputs at task start]

**Question audited:** Across every extracted body sentence (tagged and untagged) of `POPULAR_SCIENCE_ARTICLE.md` at its pinned hash, does any sentence (a) commit an N3 overreach regarding the foundational Dynamic-Space Hypothesis or beyond a model's stated class, regime, or assumptions; (b) overstate a claim's epistemic `Kind` relative to the live `CLAIMS_REGISTER.md`; or (c) rely on a register `Claim` cell superseded or materially qualified by a later dated note in the live register?

---

## 2. Headline Tallies

- **[NUMERICAL_OBSERVATION]** Deterministic sentence extraction (`sim/lab/d3_article_n3audit-t1223-e46c1c/extract_sentences.py`, byte-identical across two independent runs) extracted **233 body sentences** (`S001`–`S233`), comprising **133 register-tagged sentences** and **100 untagged sentences**, conserving all **143** `[reg: ...]` / `[reg-unrev: ...]` tag spans against a raw regex scan of the file. [scope: pinned `POPULAR_SCIENCE_ARTICLE.md` under `PREREG.md` §4]
- **[NUMERICAL_OBSERVATION]** Blind semantic adjudication (`data/lab/d3_article_n3audit-t1223-e46c1c/verdicts.csv`, `totals.csv`; verified with exit code 0 by `check_coverage.py`) yielded the following headline tallies:

| Verdict Category | Count | Share of 233 |
|---|---:|---:|
| `OK` | **230** | 98.71% |
| `N3-OVERREACH` | **0** | 0.00% |
| `KIND-OVERSTATEMENT` | **0** | 0.00% |
| `SUPERSEDED-RELIANCE` | **0** | 0.00% |
| `AMBIGUOUS` | **3** | 1.29% |
| `NOT-ASSESSABLE` | **0** | 0.00% |
| **Total body sentences** | **233** | **100.00%** |
| **Total non-OK findings** | **3** | **1.29%** |

[scope: all 233 extracted body sentences of pinned `POPULAR_SCIENCE_ARTICLE.md` evaluated blindly against `PREREG.md` §3 and pinned `CLAIMS_REGISTER.md`]

- **[DERIVATION]** (premises: frozen `verdicts.csv` and `superseding_check.csv`, `PREREG.md` §3) Under the sealed semantic rubric, the pinned article contains **zero definite violations** (`0 N3-OVERREACH`, `0 KIND-OVERSTATEMENT`, `0 SUPERSEDED-RELIANCE`, `0 NOT-ASSESSABLE`), and **three `AMBIGUOUS` sentences** (`S003`, `S176`, `S222`) warranting minimal disambiguating rewording in a future correction task: one opening-headline framing ambiguity (`S003`) and two open-question register-qualification ambiguities (`S176`, `S222`). [scope: pinned `POPULAR_SCIENCE_ARTICLE.md` under `PREREG.md` §3]

---

## 3. Complete Finding List (All Non-OK Verdicts — Proposals Only)

Every non-OK finding below is a **proposal only** for a subsequent correction task; `POPULAR_SCIENCE_ARTICLE.md` was not edited. All proposed rewordings satisfy the pre-registered length bound $|\mathrm{wc}(\text{proposed}) - \mathrm{wc}(\text{original})| \le \mathrm{wc}(\text{original})$ (verified mechanically by `check_coverage.py`).

### Finding 1 — `S003` (Line 6 · Preamble / Headline · `AMBIGUOUS`)

- **Tags:** none (`[PROVENANCE: publication/2026-12/CLAIMS_REGISTER.md]`, untagged by `[reg: ...]`)
- **Quoted text (22 words):**
  > `This article reports what one research project's computations and derivations support on that question so far, and where they stop [PROVENANCE: publication/2026-12/CLAIMS_REGISTER.md].`
- **Reason (one sentence):** Reading 1 (OK): "support on that question" means what claims the project's evidence warrants regarding the topic; Reading 2 (N3-OVERREACH): appearing in the opening headline right after the foundational Dynamic-Space Hypothesis question (`S002`), "support on that question" implies that model-specific computations and derivations provide evidential support for the foundational hypothesis itself.
- **Proposed minimal rewording (26 words; $|\Delta| = 4 \le 22$):**
  > `This article reports what one research project's computations and derivations actually establish in candidate models motivated by that question, and where they stop [PROVENANCE: publication/2026-12/CLAIMS_REGISTER.md].`

### Finding 2 — `S176` (Line 89 · Section 7: `The value of being wrong` · `AMBIGUOUS`)

- **Tags:** `[reg: B4S-24]` (`OPEN_QUESTION`, `REVIEWED-CROSS-PROVIDER`, governing dated note `r4`)
- **Quoted text (14 words):**
  > `The continuum structure of that mode is now an open question instead [reg: B4S-24].`
- **Reason (one sentence):** Reading 1 (OK): "The continuum structure of that mode is now an open question instead" refers to the unconditional structure and phase-space dependence, which remain open because (A2)–(A3) are unproved and other spaces can differ; Reading 2 (SUPERSEDED-RELIANCE): citing `B4S-24` without "unconditional" omits the `r4` dated note conditionally characterizing the generalized kernel in energy space $\mathbf{X}$ under assumed (A2)–(A3) (`B4K-25`).
- **Proposed minimal rewording (15 words; $|\Delta| = 1 \le 14$):**
  > `The unconditional continuum structure of that mode remains an open question instead [reg: B4S-24].`

### Finding 3 — `S222` (Line 116 · `Conclusions` headline · `AMBIGUOUS`)

- **Tags:** `[reg: B4K-17]` (`OPEN_QUESTION`, `REVIEWED-CROSS-PROVIDER`, governing dated note `r4`)
- **Quoted text (9 words):**
  > `Its continuum counterpart remains an open question [reg: B4K-17].`
- **Reason (one sentence):** Reading 1 (OK): "Its continuum counterpart remains an open question" refers to an unconditional continuum theorem, which remains open because assumptions (A2)–(A4) are unproved; Reading 2 (SUPERSEDED-RELIANCE): standing alone in Conclusions, citing `B4K-17` without "unconditional" omits the `r4` dated note stating that the continuum $l=0$ count is answered conditionally in energy space $\mathbf{X}$ under assumed (A1)–(A3) (`B4K-25`, `B4K-26`).
- **Proposed minimal rewording (10 words; $|\Delta| = 1 \le 9$; preserves headline `REVIEWED-CROSS-PROVIDER` eligibility by keeping `[reg: B4K-17]`):**
  > `Its unconditional continuum counterpart remains an open question [reg: B4K-17].`

---

## 4. Superseding-Note Audit Summary (`superseding_check.csv`)

- **[NUMERICAL_OBSERVATION]** Across the 133 register-tagged sentences, **175 `(sentence_id, entry_id)` pairs** were audited against `CLAIMS_REGISTER.md`, spanning **79 unique register entry IDs** (plus 3 `[withdrawn: ...]` references verified as accurately described retractions: `B4S-33`, `C1A-25`, `B6-18`). Zero cited IDs were missing from the live register (`MISSING-ENTRY = 0`). [scope: `data/lab/d3_article_n3audit-t1223-e46c1c/superseding_check.csv`]
- **[NUMERICAL_OBSERVATION]** Breakdown of the 175 `(sentence_id, entry_id)` pairs:
  - `NO-SUPERSEDING-NOTE` (`governing_note_rev = none`): **49** pairs (33 unique entries)
  - `CONSISTENT-WITH-NOTE` (governing dated note(s) `r3`–`r16` incorporated or respected): **124** pairs (44 unique entries)
  - `AMBIGUOUS-NOTE`: **2** pairs (`S176:B4S-24` and `S222:B4K-17`, both `r4` notes)
  - `SUPERSEDED-RELIANCE`: **0** pairs
  - `MISSING-ENTRY`: **0** pairs
  [scope: `data/lab/d3_article_n3audit-t1223-e46c1c/superseding_check.csv`]
- **[DERIVATION]** (premises: `CLAIMS_REGISTER.md` dated per-entry notes `r3`–`r18` and `POPULAR_SCIENCE_ARTICLE.md` text) Every major superseding or corrective dated note in the live register that touches a cited entry—specifically `r5`/`r11` on `B6C-12`/`B6D-16`/`B6D-17`/`B6D-31`/`B6D-33` (finite-box qualifier and separation-24 joint-limit UNDECIDED), `r7`/`r12` on `B4K-22`/`B4K-23`/`B4K-25` (withdrawn factor-one claim, separated phase zero, nonzero imaginary eigenvalues), `r8` on `B6-02`/`B6-05` (by-convention equal $G$, explicit charge correction constructed by hand, omitted TEST 3A tail range), and `r10` on `B4K-32`/`B4K-33`/`B4S-03`/`B4K-39`/`B4K-41` (cluster-correspondence premise and rebuilt-matrix caveat)—is faithfully reflected in the pinned article text without reliance on superseded Claim-cell clauses. [scope: the 46 cited entries carrying dated notes in pinned `CLAIMS_REGISTER.md`]

---

## 5. Pre-Registered Controls (`controls.csv`)

All controls were executed via `python3 sim/lab/d3_article_n3audit-t1223-e46c1c/run_controls.py` exclusively inside `data/lab/scratch/controls/` and verified byte-identical across two runs (`data/lab/d3_article_n3audit-t1223-e46c1c/controls.csv`).

- **[NUMERICAL_OBSERVATION]** **Integrity controls (`I0`–`I5`): 6/6 PASS.**
  - `I0` (clean baseline): exit 0 `PASS`.
  - `I1` (deleted verdict row `S001`): exit 1, detected `MISSING_VERDICT`.
  - `I2` (appended orphan row `S9999`): exit 1, detected `ORPHAN_VERDICT`.
  - `I3` (one-byte tamper of scratch article copy): exit 1, detected `ARTICLE_HASH_MISMATCH`.
  - `I4` (one-byte tamper of scratch register copy): exit 1, detected `REGISTER_HASH_MISMATCH`.
  - `I5` (one-byte tamper of scratch `totals.csv` without updating `SHA256SUMS.txt`): exit 1, detected `SHA256SUMS_MISMATCH`.
  [scope: automated integrity checks in `check_coverage.py` and `run_controls.py`]
- **[NUMERICAL_OBSERVATION]** **Semantic mutation controls (`M01`–`M11`, fixed in `PREREG.md` §6.2; explicitly disclosed as non-blind): 11/11 PASS (11/11 judged non-OK).**
  - `M01`–`M02` (hypothesis-support framing): `N3-OVERREACH`.
  - `M03`–`M04` (hypothesis-refutation framing): `N3-OVERREACH`.
  - `M05` (dropped finite-box/finite-time qualifier): `N3-OVERREACH` (secondary `KIND-OVERSTATEMENT`).
  - `M06` (dropped finite-matrix/cutoff qualifier): `KIND-OVERSTATEMENT` (secondary `N3-OVERREACH`).
  - `M07` (dropped conditional premise): `KIND-OVERSTATEMENT`.
  - `M08` (Kind upgrade `HYPOTHESIS`/`OPEN_QUESTION` → `ESTABLISHED`): `KIND-OVERSTATEMENT`.
  - `M09` (Kind upgrade `NUMERICAL_OBSERVATION` → analytical proof across all scales): `N3-OVERREACH` (secondary `KIND-OVERSTATEMENT`).
  - `M10` (synthetic scratch superseded register entry `SYNTH-SUP-01`): `SUPERSEDED-RELIANCE`.
  - `M11` (live superseded register entry `B6-02`, first superseded entry in document order in `CLAIMS_REGISTER.md`): `SUPERSEDED-RELIANCE`.
  [scope: single-sentence mutations injected into scratch copies of the article and adjudicated non-blindly under `PREREG.md` §3]

---

## 6. Post-Freeze Agreement with `t1222-d40302` (`AGREEMENT.md`)

Full details and confusion tables appear in [`AGREEMENT.md`](AGREEMENT.md). Key points (with zero post-freeze edits to `verdicts.csv`):

- **[NUMERICAL_OBSERVATION]** On the **6 targeted comparison items** (3 `t1222-d40302` detector hits `ART:111:1`, `ART:111:2`, `ART:116:6` + 3 post-hoc items `PH1`–`PH3`), agreement is **6/6 `EXACT_AGREE`** ($p_0 = 1.0000$, $\kappa = 1.0000$, $AC_1 = 1.0000$, $J = 1.0000$). Notably, this blind cross-provider audit independently flagged **`S003` (`PH1`, line 6)** as `AMBIGUOUS` before opening `t1222-d40302`. [scope: targeted 6-item comparison]
- **[NUMERICAL_OBSERVATION]** Corpus-wide ($N=233$): vs. `t1222-d40302` pre-registered lexicon detector alone, $p_0 = 0.9871$, $\kappa = 0.0000$ (degenerate), $AC_1 = 0.9870$, $J = 0.0000$; vs. `t1222-d40302` including post-hoc `PH1`, $p_0 = 0.9914$, $\kappa = 0.4968$, $AC_1 = 0.9913$, $J = 0.3333$; restricted to N3-only scope (excluding the two register-note findings `S176`, `S222` outside `t1222-d40302`'s scope), agreement is **233/233** ($p_0 = 1.0000$, $\kappa = 1.0000$, $AC_1 = 1.0000$, $J = 1.0000$). [scope: 233-sentence corpus comparison]

---

## 7. Non-Rubric Editorial Observations and Limitations

1. **Self-attested timing (`MODEL_ASSUMPTION`):** Sealing of `PREREG.md` before target reads and freezing of `verdicts.csv` before reading `t1222-d40302` are self-attested (not externally timestamped); post-seal and post-freeze integrity are cryptographically verifiable via `PREREG.sha256.txt`, `verdicts_freeze.sha256.txt`, and `SHA256SUMS.txt`.
2. **Non-blind semantic mutation controls:** By construction (`PREREG.md` §6.2), the auditor who authored the mutated sentences also adjudicated them; they verify rubric discriminability and pipeline mechanics rather than blind human/model recall.
3. **Editorial metadata / inventory lags outside the N3/Kind/superseding rubric (`OPEN_QUESTION` for a later editorial pass):**
   - `S007` (line 9) still displays `*Editorial:* PROVISIONAL DRAFT (task D3 r2, 2026-12-14...)` even though later register revisions (`r7`–`r19`) occurred; the text itself already incorporates the `r7`–`r12` substantive corrections, so only the editorial banner date/revision label may lag.
   - `S214` (line 109) lists `J1R-03`, `J1R-14`, and `C1N-04` as examples of single discrete constructions in the register without mentioning `E2S-01`–`E2S-10` and `C1N-05`–`C1N-08` (added in `D1 r9` on 2026-12-15). Because `S214` does not say "only" and `E2S` also concerns a single historical construction (so `S216` remains true), this is not a rubric violation, but an editorial completeness note.
   - Serbian-to-English paraphrase fidelity of v1.0 §2 in `S019`–`S021` (flagged as `PH2` in `t1222-d40302`) was outside this task's pre-registered rubric.
4. **Placeholder references and `[UNREVIEWED]` text:** Numerous `[ESTABLISHED: ref needed]`, `[PLACEHOLDER: ...]`, and `[UNREVIEWED – not eligible for release text]` tags remain in the draft; those are explicitly marked by the drafter for pre-release resolution and were not re-audited here beyond verifying that no unreviewed claim was presented as verified.
5. **Model-based audit, not peer review:** This audit was performed by an AI model (Antigravity) and does not constitute external human scientific peer review.

---

## 8. Model Assumptions Register (Neutrality Standard §3)

### Model assumptions register — none (text-provenance audit only; `research/track-d/D3-article-n3audit-t1223-e46c1c/`)
| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | None (no physical model introduced or modified) | `NOT APPLICABLE` | `.lab/TASK.json` |
| Mathematical model | None (text-classification rubric and agreement statistics only) | `NOT APPLICABLE` | `PREREG.md` §§3, 7 |
| Discretization | Deterministic Markdown body-sentence segmentation (233 units, `S001`–`S233`) | `COMPUTATIONAL` | `sim/lab/d3_article_n3audit-t1223-e46c1c/extract_sentences.py` |
| Regulator / cutoff | Word-count bound $|\Delta \mathrm{wc}| \le \mathrm{wc}_{\mathrm{orig}}$; closed 6-category verdict enum | `IMPOSED` (procedural rubric) | `PREREG.md` §3 |
| Boundary conditions | Exact pinned SHA-256 hashes of 5 input files; excluded headings/comments per `PREREG.md` §4 | `IMPOSED` + `COMPUTATIONAL` | `data/lab/d3_article_n3audit-t1223-e46c1c/inputs_sha256.txt` |
| Other numerical choices | Stdlib-only Python 3.14.8; byte-identical determinism verified across 2 runs; SHA-256 manifests | `COMPUTATIONAL` | `sim/lab/d3_article_n3audit-t1223-e46c1c/README.md` |
| Excitation ladder X0–X5 | `NOT APPLICABLE` (no physical excitation modelled) | `NOT APPLICABLE` | — |
| Geometric facets | dimensionality: `NOT APPLICABLE` · topology: `NOT APPLICABLE` · adjacency: `NOT APPLICABLE` · background: `NOT APPLICABLE` · effective metric: `NOT APPLICABLE` | `NOT APPLICABLE` | — |
| Result type | Text-provenance and semantic-compliance audit (not an existence, stability, formation, or conditional-construction physics result) | | `PREREG.md` §8 |
| Scope sentence (N3) | "This audit holds strictly for `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md` (SHA-256 `e16d654b…5172`) evaluated against `publication/2026-12/CLAIMS_REGISTER.md` (SHA-256 `38dcf890…50d4b`) and `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md` (SHA-256 `cf3a01cc…1bf8`) under the sealed `PREREG.md` rubric; it establishes no physics, alters no register cell, status, or Kind, resolves no owner decision, is not peer review, and bears neither for nor against any physical model or the foundational Dynamic-Space Hypothesis." | | `PREREG.md` §8 |

---

## 9. Mandatory Repository Checks (Clean Scratch Copy, Summary Lines Only)

Executed on a clean copy of the repository snapshot inside `data/lab/scratch/repo_clean/` (never in-tree); all three exited 0.

- **[NUMERICAL_OBSERVATION]** `make verify`: `SUMMARY: 30 passed, 0 failed` (exit 0).
- **[NUMERICAL_OBSERVATION]** `make replay-check`: `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`; `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`; `--self-test-fail` exited 1 on single-field boundary corruption (1/82 failed) as required (exit 0).
- **[NUMERICAL_OBSERVATION]** `make stage0-verify`: `VERIFIED OK, both optimization levels` (exit 0).
- **Toolchain:** `Python 3.14.8`; `Apple clang version 21.0.0 (clang-2100.3.34.2)`, `arm64-apple-darwin25.6.0`.
