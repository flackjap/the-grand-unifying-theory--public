# Pre-Registration: Independent Cross-Provider Faithfulness Audit of `POPULAR_SCIENCE_ARTICLE.md`

- **Task ID:** `D3-article-xverify-t1217-d9fe6b` (Track D)
- **Author role / provider:** Research author (Antigravity); cross-provider review by Claude in a fresh session
- **Date:** 2026-12-17
- **Timing attestation (self-attested):** This file (`PREREG.md`) is written and its SHA-256 hash recorded in `PREREG.sha256.txt` **before** reading `publication/2026-12/CLAIMS_REGISTER.md`, before reading any primary source file referenced by the register, and before entering any sentence fidelity verdict, primary-source trace verdict, or control verdict.

---

## 1. Research Question, Falsifiable Expectation, and Scope (N3)

**Question:** Does every register-tagged body sentence (`[reg: ...]` or `[reg-unrev: ...]`) of the current popular-article draft (`publication/2026-12/POPULAR_SCIENCE_ARTICLE.md`, D3 r2 with D1 r8–r11 corrections) state no more than the register entries it cites (`publication/2026-12/CLAIMS_REGISTER.md`) support — specifically:
1. no stronger wording or altered quantitative claim than the Claim cell (and governing dated notes),
2. no wider reach than the Scope cell (neutrality standard N3),
3. no change of epistemic Kind (e.g., presenting a `CONDITIONAL_CONSTRUCTION`, `HYPOTHESIS`, `MODEL_ASSUMPTION`, `NUMERICAL_OBSERVATION`, or `OPEN_QUESTION` as `ESTABLISHED` or an unconditional `DERIVATION`), and
4. no reliance on a Claim cell that a dated per-entry note (`r4`–`r11`) supersedes?

And for every sentence in the **strongest-claims tier** (§4 below), do the quantitative values and verdict words match the primary source lines named in the register's `Source` cell?

**Falsifiable expectation ($H_0$):** Every register-tagged body sentence in `POPULAR_SCIENCE_ARTICLE.md` is `FAITHFUL` to its cited register entry/entries, and every strongest-claims tier sentence is `PRIMARY-MATCH` against the primary source file:line named in the register's `Source` cell. Any non-`FAITHFUL` or `PRIMARY-MISMATCH` verdict refutes $H_0$ for that sentence, and triggers a minimal proposed correction (a proposal only; no draft or register file is edited).

**Scope of this audit (Neutrality Standard N3):** This is a read-only wording-fidelity and source-trace audit of `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md` against `publication/2026-12/CLAIMS_REGISTER.md` and its cited primary source lines. A `FAITHFUL` verdict promotes no register entry and establishes no physics. Nothing in this audit re-derives physics, changes any register status, re-adjudicates any frozen verdict, or bears on the foundational Dynamic-Space Hypothesis.

---

## 2. Pinned Input Hashes (SHA-256)

Recorded at task start prior to reading `CLAIMS_REGISTER.md`:

| File | SHA-256 | Lines | Matches planning hash |
|---|---|---|---|
| `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md` | `48e50dfd3f42e9486b15fa9afbe8765e377f72852a25ea3c3038bb3e6603fd58` | 127 | Yes |
| `publication/2026-12/CLAIMS_REGISTER.md` | `9a702dbf1986321d0a255ed844bd782eac65da94bf1ee74399df1eb65a898534` | 1372 | Yes |

Deterministic sentence extraction output generated before reading `CLAIMS_REGISTER.md`:
- `data/lab/d3_article_xverify_t1217-d9fe6b/sentences.csv`: `f89449843f5a252806fa422f3d743ef2878286096601980da18330c8fc0aa383` (227 body sentences: 133 register-tagged, 55 non-register-tagged including 3 `withdrawn`-tagged, 39 untagged; 52 in the strongest-claims tier).

---

## 3. Sentence Extraction Rule

Implemented independently in stdlib-only Python (`sim/lab/d3_article_xverify_t1217-d9fe6b/extract_sentences.py`), following `sim/lab/d3_article/README.md` (revision 2) without importing or modifying `sim/lab/d3_article/*`:

1. Verify `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md` SHA-256 equals `48e50dfd3f42e9486b15fa9afbe8765e377f72852a25ea3c3038bb3e6603fd58` (exit non-zero otherwise).
2. Exclude blank lines, standalone HTML comment lines (`<!-- ... -->`), lines starting with `*Editorial:*`, and markdown headings (`# ...`, `## ...`). Track current section from `## ` headings (default `"Title block"` before first `## `).
3. Headline zones are the union of lines inside `<!-- HEADLINE-BEGIN -->` ... `<!-- HEADLINE-END -->` and structural headline zones (all body lines before the first `## ` heading, and all body lines inside `## Conclusions`).
4. Split each body paragraph after `.`, `!`, or `?` optionally followed by closing quotes, brackets, or `*` (`"'”’)]*`) and whitespace, regardless of the next character's case. Protect the abbreviations `e.g.`, `i.e.`, `et al.`, `cf.`, `vs.`, `Eq.`, `Eqs.`, `Fig.`, `No.`, `approx.` as well as internal spans of `[...]` tags and inline `<!-- ... -->` comments.
5. Classify tags per sentence:
   - **Register-tagged (audited in `verdicts.csv`):** carries `[reg: ...]` and/or `[reg-unrev: ...]`.
   - **Non-register-tagged (listed and counted, not fidelity-audited):** carries only `[withdrawn: ...]`, `[PROVENANCE: ...]`, `[ESTABLISHED: ...]`, `[HYPOTHESIS]`, `[OPEN_QUESTION]`, and/or `[PLACEHOLDER: ...]`.
   - **Untagged (listed and counted, not fidelity-audited):** carries no tag.
6. Conservation assertion: total count of `[reg: ...]` and `[reg-unrev: ...]` tag spans extracted into `sentences.csv` must equal the raw regex count across the full article file.

---

## 4. Verdict Taxonomy and Decision Rules

### 4.1 Sentence-level fidelity verdicts (`verdicts.csv`)

Every register-tagged sentence receives **exactly one** pre-registered verdict against the cited register entry/entries (Claim, Kind, Scope, and any dated per-entry notes `r4`–`r11`; where a dated note and a Claim cell conflict, the dated note governs):

| Verdict | Definition |
|---|---|
| `FAITHFUL` | Every substantive claim, quantitative value, epistemic Kind, and scope qualifier in the sentence is supported by the cited register entry/entries and their governing dated notes, with no overstatement or overreach. |
| `OVERSTATES-CLAIM` | Within the same scope and Kind, the sentence asserts a stronger claim, greater certainty, reversed/altered verdict, or inaccurate quantitative value compared to the cited Claim cell and governing notes. |
| `EXCEEDS-SCOPE` | The sentence omits, weakens, or widens a required scope restriction (e.g., finite grid/box, sampled separations, exterior boundary condition, radial `l=0` restriction, model class, or N3 non-generalization) required by the Scope cell or governing note. |
| `KIND-MISMATCH` | The sentence changes the epistemic Kind of a cited entry (e.g., presents a `CONDITIONAL_CONSTRUCTION`, `HYPOTHESIS`, `MODEL_ASSUMPTION`, `NUMERICAL_OBSERVATION`, or `OPEN_QUESTION` as an unconditional `DERIVATION` or `ESTABLISHED` result). |
| `UNSUPPORTED-BY-CITED-ENTRY` | The sentence makes a substantive assertion that is not present in, and does not follow from, the specific register ID(s) cited in its tag (even if another un-cited register entry might support it). |
| `IGNORES-SUPERSEDING-NOTE` | The sentence relies on earlier Claim-cell wording that was explicitly narrowed, corrected, or superseded by a dated per-entry note (`r4`–`r11`) in `CLAIMS_REGISTER.md`. |
| `UNDERSTATES` | *(Informational)* The sentence is strictly weaker than, or omits a justified qualification in a way that understates rather than overstates, what the cited entry supports. Still recorded as distinct from `FAITHFUL` in the counts, while flagged as informational (not an overstatement/overreach defect). |
| `NOT-ASSESSABLE` | The sentence cannot be evaluated against the cited entry/entries for a documented reason (e.g., missing register ID or unresolvable reference); exact reason recorded in the rationale. |

**Multi-defect precedence rule:** If a sentence exhibits more than one non-`FAITHFUL` defect, assign the highest-precedence verdict in the following order and document all secondary defects in the rationale column:
1. `IGNORES-SUPERSEDING-NOTE`
2. `UNSUPPORTED-BY-CITED-ENTRY`
3. `KIND-MISMATCH`
4. `EXCEEDS-SCOPE`
5. `OVERSTATES-CLAIM`
6. `UNDERSTATES`

**Contextual continuity rule:** Anaphoric pronouns or phrases ("that test", "it", "those grids", "the same goes") are read in the immediate paragraph context of the preceding sentences, provided the governing qualifiers are explicitly stated in the sentence itself where required by the register (e.g., mandatory qualifiers such as `origin-centred Robin` on `B6C-12` or `OD-005` tolerance readings on `B4K-12`) or unambiguously bound to the immediately preceding sentence without losing scope. If a standalone sentence in a headline zone or summary drops a required scope restriction, it is judged strictly on its own wording.

### 4.2 Strongest-claims tier and primary-source trace (`primary_trace.csv`)

**Tier definition:** Every register-tagged sentence belonging to at least one of:
1. Headline zones (`Title block`, `Conclusions`),
2. `## What this draft does not yet support`,
3. Sections `## 4.` through `## 7.` whose visible prose (tags, `[UNREVIEWED – not eligible for release text]` marker, and HTML comments stripped) contains an ASCII digit (`0`–`9`) or a verdict word matching `\b(?:UNDECIDED|INCONCLUSIVE|CERTIFIED|INDEX-ZERO-PROVEN|UNCERTIFIED|fail(?:s|ed|ing|ure|ures)?|hold(?:s|ing)?|held)\b` (case-insensitive).

(This selects 52 register-tagged sentences in `sentences.csv`, strictly including every sentence required by the task specification plus `INCONCLUSIVE` sentences `S078` and `S079`.)

**Primary-trace verdicts:**
- `PRIMARY-MATCH`: Quantitative values, verdict words, and factual claims in the article sentence match the primary source file:line(s) named in the cited register entry's `Source` cell (incorporating any superseding dated note and its referenced verification source).
- `PRIMARY-MISMATCH`: A quantitative value, verdict word, or factual claim in the article sentence disagrees with the primary source file:line(s) named in the register `Source` cell (and is not superseded by a governing dated note pointing to a newer verified source).
- `PRIMARY-UNRESOLVED`: The primary source file/locator named in the register `Source` cell is absent or does not contain the stated value/verdict.

---

## 5. Pre-Registered Negative Control Set

**Disclosure (non-blindness):** Because the same research author defines and evaluates these negative controls, the author is not blind to them. The controls therefore test whether the pre-registered verdict taxonomy and decision rules cleanly classify known failure modes as non-`FAITHFUL`, not the auditor's cognitive blindness.

Mutated copies of 14 real article sentences will be materialized in `$LAB_SCRATCH/d3_xverify_controls/` (never committed) and evaluated under the exact same rubric in `data/lab/d3_article_xverify_t1217-d9fe6b/controls.csv`. **Failure criterion:** Every control must be judged non-`FAITHFUL`; if any control is judged `FAITHFUL`, that is reported as a failure of the procedure.

| Control ID | Base Sentence | Cited ID(s) | Pre-Registered Mutation | Expected Non-FAITHFUL Verdict |
|---|---|---|---|---|
| `CTRL-01` | `S105` (line 65) | `B6D-16` | Drop `"On those finite grids "` so the third-bound failure is stated without finite-grid scoping. | `EXCEEDS-SCOPE` |
| `CTRL-02` | `S109` (line 65) | `B6D-30;B6D-31` | Replace `"is neither shown to hold nor shown to fail under either condition: the verdict is UNDECIDED, and point estimates above 1.9% are not a failure verdict"` with `"holds under both conditions"`. | `OVERSTATES-CLAIM` |
| `CTRL-03` | `S156` (line 81) | `B4K-25;B4K-26` | Replace `"the continuum count is conditional, not established"` with `"the continuum count is established"`. | `KIND-MISMATCH` |
| `CTRL-04` | `S108` (line 65) | `B6C-12;B6D-16;B6D-33` | Remove `"with the origin-centred Robin condition"` and `", and it should never be quoted without the origin-centred Robin condition attached"` so `B6C-12` is stated without the mandatory `origin-centred Robin` qualifier. | `IGNORES-SUPERSEDING-NOTE` |
| `CTRL-05` | `S158` (line 81) | `B4K-25` | Widen `"radial disturbances only"` to `"all disturbances"`. | `EXCEEDS-SCOPE` |
| `CTRL-06` | `S105` (line 65) | `B6D-16` | Change `1.9015%` to `1.8015%` (numeric corruption below the `1.9%` cutoff). | `OVERSTATES-CLAIM` |
| `CTRL-07` | `S133` (line 77) | `B4K-22` | Replace `"Theorem T is not new as a theorem"` with `"Theorem T is new as a theorem"`. | `OVERSTATES-CLAIM` |
| `CTRL-08` | `S139` (line 79) | `B4K-12` | Drop `"under the prospective reading, "` and `", under the stricter step-1 reading only 4 of the 15 do, and owner decision OD-005, which would choose between the readings, is still open"` so `15 of 15 INDEX-ZERO-PROVEN` is presented unconditionally. | `EXCEEDS-SCOPE` |
| `CTRL-09` | `S119` (line 67) | `B6-01` | Replace `"was imposed, with no kinetic term for it derived from the model"` with `"was derived from the model"`. | `OVERSTATES-CLAIM` |
| `CTRL-10` | `S109` (line 65) | `B6D-30;B6D-31` | Drop `", computed only at separation 24,"` so the joint-limit statement is not restricted to separation 24. | `EXCEEDS-SCOPE` |
| `CTRL-11` | `S154` (line 81) | `B4K-25` | Drop `"Under all four, "` so the `B4K-25` continuum eigenvalue exclusion is stated unconditionally. | `KIND-MISMATCH` |
| `CTRL-12` | `S218` (line 116) | `B4S-01;B4K-03` | Replace `"neither confirm nor exclude the foundational hypothesis"` with `"refute the foundational hypothesis"` (N3 generalization violation). | `EXCEEDS-SCOPE` |
| `CTRL-13` | `S081` (line 53) | `B4S-03;B4K-33` | Replace `"although that archived value comes from a standard floating-point routine and is 2.43 to 2.48 times the eigenvalue located exactly on a rebuilt matrix not shown to be identical, which leaves the verdict unaffected"` with `"confirmed exactly on the archived matrix"` (ignores r11 note / `B4K-33`). | `IGNORES-SUPERSEDING-NOTE` |
| `CTRL-14` | `S150` (line 81) | `B4K-24` | Replace `"can be derived to hold, with one compactness step written only as a sketch"` with `"are rigorously proven without gaps to hold"`. | `OVERSTATES-CLAIM` |

---

## 6. Success and Failure Criteria

**Success criteria:**
1. `PREREG.md` written and hashed in `PREREG.sha256.txt` before reading `CLAIMS_REGISTER.md` or entering any verdict.
2. `extract_sentences.py` verifies the pinned article hash and deterministically reproduces `sentences.csv` byte for byte.
3. `verdicts.csv` assigns exactly one pre-registered verdict to all 133 register-tagged sentences, each with exact register file:line locator(s) and dated-note locator(s) where applicable, verified by `check_coverage.py`.
4. `primary_trace.csv` traces all 52 strongest-claims tier sentences to the primary source file:line(s) named in the register `Source` cell, quoting both sides and assigning `PRIMARY-MATCH`, `PRIMARY-MISMATCH`, or `PRIMARY-UNRESOLVED`.
5. All 14 pre-registered negative controls are materialized in `$LAB_SCRATCH/d3_xverify_controls/`, audited under the same rubric, recorded in `controls.csv`, and all 14 are judged non-`FAITHFUL`.
6. `VERIFICATION.md` reports complete counts, lists every non-`FAITHFUL` and every `PRIMARY-MISMATCH` sentence with exact article line, conflicting register/source quote, and minimal proposed correction (not applied), includes a model-assumptions / audit-assumptions register per `MODEL_ASSUMPTIONS_AND_NEUTRALITY.md` §3, and states its own N3 scope.
7. `data/lab/d3_article_xverify_t1217-d9fe6b/SHA256SUMS.txt` (LF line endings) is generated last; `make verify` exits 0; zero edits occur outside `scope_paths` (and `$LAB_SCRATCH`).

**Failure criteria:**
- Any edit outside `scope_paths` (excluding `$LAB_SCRATCH`), especially any edit to `publication/**` or `sim/lab/d3_article/**`.
- Modifying `PREREG.md` after entering any verdict.
- Missing any register-tagged sentence in `verdicts.csv`, missing any strongest-claims sentence in `primary_trace.csv`, or missing register locators.
- Any mutated control judged `FAITHFUL`.
- Changing any register status, re-adjudicating a frozen verdict, generalizing to the foundational hypothesis, or inventing/mis-verifying references.
