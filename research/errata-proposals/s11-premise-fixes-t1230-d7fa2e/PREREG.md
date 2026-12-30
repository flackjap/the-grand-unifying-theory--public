# PREREG — Section 11 missing-premise units: independent re-adjudication and correction proposals (task t1230-d7fa2e)

*Author:* Claude (research-author role). *Written:* 2026-12-30T08:58Z, before the `rationale` and `supporting_locator` columns of the audit units file were read. Sealed by SHA-256 in `PREREG.sha256.txt`.
*Nature:* bookkeeping and scope-fidelity only (N3). No physical model is introduced or assessed; nothing here bears for or against the foundational Dynamic-Space Hypothesis or any model family.

## P0. What was read before sealing (disclosure)

- `AGENTS.md`, the neutrality standard, `.lab/TASK.json`, `.lab/LIMITS.json`.
- Audit units file `data/lab/d2_s11_xverify-t1224-9232a3/units.csv`: **only** the columns `unit_id, subsection, unit_type, start_line, end_line, unit_text_sha256, verdict, severity, secondary_flags`, extracted with a column-restricted script. The `supporting_locator` and `rationale` columns were not printed.
- Annex `data/lab/known_defects_annex-t1230-774401/items.csv`: only the columns `item, defect_class, target_file, recorded_line, found_lines, persistence, quoted_text_sha256, recorded_hash_match, correction_kind, correction_text` (the `reason_text` and `note` columns were not printed). The annex Markdown was hashed, not read.
- Readiness-successor `blockers.csv`: header line only.
- Technical report §11 (lines 1044–1154), read in full.
- Claims register: header, rules (lines 1–30) and the heading list. Register rows were located by ID (line numbers only) but their cells were not yet read.

Audit grades seen (not rationales): U019 minor (secondary flag AMBIGUOUS), U020 minor, U031 minor, U032 major, U035 minor, U044 major, U047 major, U048 minor, U051 minor. Each unit's live line hashes to the audit's `unit_text_sha256` (SHA-256 of the line without its newline). The whole technical-report file hash differs from the audit's pin, so it has been edited elsewhere since the audit, but the nine unit lines are unchanged.

## P1. Inputs and pins

These are pinned by SHA-256 at start and at end (`data/lab/s11_premise_fixes-t1230-d7fa2e/input_hashes_start_end.txt`): the technical report, the claims register, the audit `units.csv`, the annex `items.csv` and `ANNEX.md`, the successor `blockers.csv`, and every primary research record whose line is cited in `verdicts.csv`. A difference between the start and end hashes is a checker FAIL, not a verdict.

## P2. Governing sources and the rule for a "mandatory qualification"

For a unit $u$ and each register ID $e$ tagged `[reg: e; …]` on $u$:

- **G1 (register cells).** The governing text is the Claim cell and the Scope cell of row $e$ in the main register table. Kind, Status and Reviews cells are governing only for the tag triple itself: a tag whose kind or status differs from the row is a tag defect, recorded as a secondary observation and not as a missing premise.
- **G2 (dated superseding notes).** These are also governing: a dated per-entry note or revision note in the register that names $e$ and restricts, qualifies or supersedes its Claim or Scope (for example "stays open", "on the tested grids", "conditional on", "same-provider review only", "not shown").
- **G3 (primary record).** The Source cell of $e$ names the primary research record. That line (or the nearest table row it points to) is quoted to anchor the verdict. A primary record can corroborate a register restriction but cannot by itself create a mandatory qualification that the register does not state. A primary-only restriction is reported as an observation and does not trigger CONFIRMED.
- **Mandatory qualification.** A restriction $q$ (scope, premise, domain, criterion or regime) stated in G1 or G2 for $e$ is mandatory for $u$ when $u$ makes a proposition about $e$, or about the question $e$ answers, whose truth as a register statement depends on $q$. In other words, without $q$ the unit reads as asserting more (wider class, unconditional, answered, settled, reviewed) than $e$ records.
- **Omission test.** $u$ omits $q$ if no clause of $u$ states $q$ verbatim or by a clear equivalent. A clear equivalent names the same restriction and the same restricted object. A restriction already carried by a sibling clause of the same unit that governs the same proposition counts as present.

## P3. Verdict categories (exactly one per unit)

- **MISSING-PREMISE-CONFIRMED:** at least one mandatory qualification (P2) is omitted and the audit grade matches P4.
- **SEVERITY-DISPUTED:** at least one mandatory qualification is omitted, but the P4 grade differs from the audit grade. A proposal is still given.
- **MISSING-PREMISE-DISPUTED:** every mandatory qualification for every proposition of $u$ is present. The verdict quotes the source text that contradicts the flag.
- **NOT-DETERMINED:** a governing source is missing, or the restriction cannot be read unambiguously from G1/G2, or a pin or checker fails. This is never reported as a scientific verdict.

## P4. Severity rule (used only to compare with the audit grade)

- **major:** the omission makes the unit state a stronger epistemic status than the register gives. Examples: unconditional where the register says conditional; answered or bounded where it says open or unbounded; a result valid in general where it is stated only on tested finite grids or cells; settled where it awaits an owner decision.
- **minor:** the omission drops a scope detail (a function space, a numerical regime, a sub-question, a review-only qualifier) but the unit's stated status does not become stronger.

## P5. Adjudication procedure (blind order)

1. For each unit, read the G1 rows of every tagged ID and the G2 notes, found by searching the register for the ID string. Then read the primary-record line named in each Source cell.
2. Decide the verdict by P2–P4 and write `verdicts.csv` (columns: `unit_id, tr_line, verdict, my_grade, audit_grade, register_lines, primary_locators, governing_quote, omitted_qualifications`).
3. Draft proposals (P6).
4. **Only then** read the audit `rationale` and `supporting_locator` columns. Any change made after that reading goes in a dated `PREREG_ADDENDUM_*.md` (or a dated REPORT section) disclosed as non-blind, and the blind verdict stays recorded beside it.

## P6. Proposal minimality rule

- **M1 (insertion-only).** The proposed text is the live line with insertions only: the live line's characters form a subsequence of the proposal, in order, and every maximal inserted span is one contiguous block. Nothing in the live line is deleted or reordered, so no restricting rider can be removed and no tag, kind or status is changed.
- **M2 (provenance).** Every inserted block, once an allowed connective frame is stripped, equals one declared qualifier. A qualifier is either (a) a verbatim substring of its cited source line, or (b) a declared normalised paraphrase. In (b) the qualifier equals the source substring after the declared normalisation $N$ (lowercase; collapse whitespace; drop backticks, `**`, `$` and `\,`; map `\lvert`/`\rvert` to `|`; strip leading/trailing punctuation), and `checks.csv` records both strings.
- **M3 (source ownership).** A qualifier's source line must be the G1 row of an ID tagged on the unit, or a G2 note line that names that ID.
- **M4 (no new positive proposition).** An inserted block may hold only the declared qualifier and allowed connective words. The connective list is fixed here: `; `, `, `, ` (`, `)`, ` `, `and`, `the register records`, `as recorded:`, `only`, `—`. A qualifier that is a positive proposition is admissible only when it is a verbatim substring of the Claim or Scope cell of an ID already tagged on the unit (M3). The checker therefore rejects any other inserted wording.
- **M5 (one proposal per confirmed or severity-disputed unit).** Exactly one proposal per such unit, and none for DISPUTED or NOT-DETERMINED units.

## P7. Checker and controls

The checker `sim/lab/s11_premise_fixes-t1230-d7fa2e/check.py` runs these checks:

- **K1:** old text equals the live line at the stated line number, and its SHA-256 equals both the recorded hash and the audit's `unit_text_sha256`.
- **K2:** the insertion-only subsequence property (M1).
- **K3:** each inserted block is covered by declared qualifiers plus connectives only (M2, M4).
- **K4:** each qualifier is found in its source line, verbatim or under $N$.
- **K5:** the source line is owned by a tagged ID (M3).
- **K6:** input hashes are equal at start and end.
- **K7:** each verdict row cites at least one register line and one primary locator, and its governing quote occurs verbatim on the cited register or primary line.

**Pre-registered negative controls** (each must make the checker FAIL, on the named check):

1. Mutated old text, one character changed (K1).
2. A qualifier absent from its source line (K4).
3. A deleted rider: a proposal that removes a restricting clause of the live line (K2).
4. An added positive proposition: an inserted clause not declared as a qualifier (K3).
5. A swapped unit locator: a proposal's line number exchanged with another unit's (K1).
6. A changed input hash: one start-hash digit altered (K6).
7. A qualifier sourced from a register line of an ID not tagged on the unit (K5).
8. A governing quote not present on the cited line (K7).

A positive control is the unmodified proposal set, which must PASS.

**Determinism:** the checker is run twice and the outputs are compared byte for byte (`run_compare.log`).

**Independent tally:** `tally.py` shares no code or import with `check.py`. It re-derives K1, K2, K3 and K4 with a different algorithm (`difflib.SequenceMatcher` opcodes instead of a greedy subsequence scan) and re-counts the verdicts. Agreement on all nine verdicts and every proposal check is required.

## P8. Reporting

- Repository checks (`make verify`, `make replay-check`) run in a scratch copy and are reported by summary lines only.
- A failure of a pin, checker, tally or command is reported as a failure.
- Nothing in this task edits the report, register, annex, article, drafts or any existing checker.
