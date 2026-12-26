# PREREG — D1 r24 (task t1226-0cb2e7): additive register notes for the B6d seven-cell certificate state

Author: Claude (research-author role). Sealed (SHA-256 and UTC time in `PREREG.sha256.txt`) before the register search is run and before any register edit. Correction only: no computation, no status change, no promotion.

## 0. Question, success and failure conditions (fixed before any run)

**Question.** After D1 r22/r23, does `publication/2026-12/CLAIMS_REGISTER.md` still contain an unqualified line that contradicts, or that is superseded by, the merged seven-cell B6d finite-grid algebraic-error certificate state? Known candidates: line 1424 (r11/B6D-28) and line 710 (B6D-27). Can each be qualified by an additive, dated note without changing any existing line or cell, and without changing the outcome of any existing checker?

**Pre-task register.** 1530 lines, SHA-256 `ed82b8e32eaa6aa9269484e0df1cce256655b15f3c69f545d165a549f31d7184` (pre-task scratch copy `$LAB_SCRATCH/before`, made 2026-12-26T12:10:31Z).

**Success.** (S1) this PREREG is sealed before the search and before any register edit, and its hash re-verifies at the end; (S2) the search is recorded (patterns, hits, classification) and two runs are byte-identical; (S3) every hit has exactly one of the four labels of §1; line 1424 and line 710 are decided by §1/§2 and the decision for each is recorded with its reason; (S4) the r24 block of §3 passes the task checker (§4) on a scratch-applied copy, two checker runs are byte-identical, every negative control (§5) is rejected with its intended rule firing, every benign control passes; (S5) the existing checkers (§6) and the release inventory are run before and after; (S6) the register is applied in-tree only if §6 shows no outcome change; otherwise the notes are DEFERRED-CHECKER-CONFLICT and the in-tree register stays byte-identical; (S7) the three repository checks pass on a scratch copy.

**Failure.** Any register edit before this seal; any change of an existing register line or cell; a status promotion; an edit of any other document, earlier checker or certificate record; a note stating more than the committed seven-cell state (e.g. C3 certified or its verdict confirmed/contradicted, the origin X2 aggregate covered, any discretisation, box, continuum, joint-limit, physical or foundational claim); a note applied although an existing checker changes outcome; a control that passes when it should be rejected or fires only an unintended rule; a failing repository check. Each failure is reported as such. A rule change after outcomes are seen requires a disclosed, hashed amendment.

## 1. Classification rule

**Reused verbatim** from the sealed r33-prep PREREG (`research/track-d/D2-r33p-b6d7cell-t1226-c7633b/PREREG.md` §2, task t1226-c7633b):

> **Classification of fresh-search hits (fixed rule).** A hit line is CONTRADICTING if, in text that is not already the seven-cell statement, it (a) states without a seven-cell exception that the algebraic error of B6d converged σ-solves is not bounded / unbounded / has no bound / is not controlled / is open; or (b) states the five-cell certificate state or that three MODERATE cells are uncertified as current; or (c) calls C3 certified or its verdict confirmed/contradicted. Lines about B6c capped solves, other studies (B4k, B4s, C1a, …), stopping-tolerance proxies, discretisation/box error only, or the seven-cell state are NOT-CONTRADICTING. Register lines inside the r22 block are CONTRADICTING under (b) as text but are qualified by the r23 notes that follow them in the same file (r32 Q23).

**Mapping to the four labels of this task (fixed).**
- **QUALIFIED-ALREADY:** CONTRADICTING under the rule, and qualified by an appended note: an r22 or r23 note row names the line as `CLAIMS_REGISTER.md:N`, or the line lies in the r22 block (lines 1486–1506) and is qualified by the r23 block and Q23.
- **CONTRADICTING-UNQUALIFIED:** CONTRADICTING under the rule and not QUALIFIED-ALREADY.
- **NOT-CONTRADICTING:** not CONTRADICTING under the rule, and not BORDERLINE under §2. Lines of the r23 block (1508–1530) are the seven-cell statement and its notes, hence NOT-CONTRADICTING.
- **BORDERLINE:** defined by §2 only.

A dated historical record (e.g. an r-numbered cross-verification row) is classified like any other line: the rule asks whether it reads as a current statement without a seven-cell exception. Being historical does not make a line NOT-CONTRADICTING; it determines only the wording of the note (§3).

## 2. Borderline rule for proxy statements (fixed before line 710 is classified)

A hit line is **BORDERLINE** if all three hold: (i) under §1 it is NOT-CONTRADICTING only because it is a statement about a stopping-tolerance proxy (the change between tested stopping tolerances); (ii) it also states that the proxy is not an algebraic-error bound and that a larger algebraic error is possible or may be hidden (e.g. "could hide", "may hide", "not an algebraic-error bound"); (iii) no r22/r23 note row names it.

**Decision for a BORDERLINE line (fixed).** It receives an r24 note **if and only if** the set of solves to which its possibility clause refers contains at least one of the seven certified cells P1, S1–S4, C1, C2. The solve set is read from the line's own text and, where the line names a grid, condition or comparison quantity but not the solves, from the source table it cites (`Source` cell), matching grid, `R0`, exterior condition and quantity to the cell descriptors of the seven-cell block (§3). If the set contains no certified cell, the line is left alone (reason recorded). If the set cannot be determined from the line and its cited source, the line is left alone and recorded as OPEN.

## 3. Search patterns and note format

**Search (whole register, line by line, case-insensitive).** File: `publication/2026-12/CLAIMS_REGISTER.md` only. Patterns F1–F8 are the r33-prep patterns verbatim (`sim/lab/d2_r33p_b6d7cell-t1226-c7633b/search.py`); F9–F10 are added for this task:
- F1 `algebraic[- ](solver )?(σ |\$\\sigma\$ )?error`
- F2 `not bounded|unbounded|no (rigorous )?(algebraic[- ]error )?bound`
- F3 `MODERATE`
- F4 `\bfive\b[^.;|]{0,40}\b(cert|cells?\b|finite-grid)`
- F5 `not controlled`
- F6 `NOT-CERTIFIED|uncertified`
- F7 `\bC3\b|G_h16`?,? (at )?`?R0=36`
- F8 `"?[Cc]onverged"? (means|is|there is) (only )?(that|a stopping)`
- F9 `could hide|may hide|slow modes|stagnation|proxy, not an? `
- F10 `(bound|certificat)[^|]{0,120}remain(s)? open|remain(s)? open[^|]{0,120}(bound|certificat)`

Output: `search_hits.csv` (line, patterns, line SHA-256, first 160 characters). Classification: `classification.csv` (line, label, reason), produced by a script from the hits and a fixed per-line table, after the search is recorded. Two complete runs must be byte-identical (`run_compare.log`).

**Seven-cell block S7.** The verbatim segment of the merged `publication/2026-12/TECHNICAL_REPORT.md:378` that begins "Finite-grid algebraic-error certificates exist for seven cells only" and ends "stays UNDECIDED (B6D-31)." (SHA-256 of the segment without trailing newline `b5926f46660323c5d2833cb3a2aa1ee7eeaed650e99511b63b516f90617cf344`). It states: P1, S1–S4, C1 and C2 BOUND-BELOW-MARGIN under per-cell premises, with the S1 and C2 `1e-10` allowance conditions; tolerance-proxy check not available for C2; C3 NOT-CERTIFIED, verdict neither confirmed nor contradicted; every other B6d solve not bounded; origin X2 aggregate not covered (2/12); no bound on discretisation, box, continuum or joint-limit error; joint limit at `R0=24` UNDECIDED. It is the same state as the r23 statement Q23 (`CLAIMS_REGISTER.md:1512`).

**Block format (appended after line 1530; exact).** Line 1531 empty; line 1532 the title line; line 1533 empty; line 1534 the introduction; line 1535 empty; the table header and separator; one row per note target, in ascending line order; an empty line; the closing paragraph. No line of the block starts with `#`: the frozen r32 checker (rule R2) requires that the only heading after the pre-r32 register prefix is the r23 heading, so the section title is a bold paragraph line, not a Markdown heading. This is a formatting decision taken from reading the r32 checker source before the seal (§8).

- Title line: `**Per-entry notes, r24: B6d seven-cell algebraic-error certificate state (qualifications of existing entries)**`
- Introduction: `Additive notes (D1 r24, task t1226-0cb2e7, 2026-12-26; same-provider review only, no cross-provider review). No existing line is changed, including the r22 and r23 blocks above, and no Claim, Kind, Status, Reviews, Scope, Source or label cell is changed; no promotion is applied. Each note names one existing line and qualifies it by the seven-cell certificate state, quoted verbatim from \`TECHNICAL_REPORT.md:378\` (the same state as the r23 statement Q23). The qualified line stays as written; where it is a dated record, it stays correct as a record of its date.`
- Table header: `| Item | Line qualified | Entries | Note |` and `|---|---|---|---|`
- Row: `| r24/L<N> | \`CLAIMS_REGISTER.md:<N>\` (<row label of line N>) | <entry IDs> | Current certificate state: <S7> <line-specific text> |`
- Line-specific text for line 1424 (fixed): `The r11 row stays correct as a dated record: at r11, VER:183 stated the three open questions accurately, and a rigorous algebraic-error bound was then open. Read against the state above, that third question is partly answered for the seven cells only and stays open for every other B6d solve; C3 adds no bound. The F1 box-scaling and CRLF→LF conversion-site questions are not touched, and B6D-28 stays partly answered with unchanged Kind and Status.`
- Line-specific text for a BORDERLINE line that §2 requires to be noted (template; `<cells>` = the certified cells in its solve set, as cell IDs, comma-separated; `<scope>` = how they were identified): `The proxy statement stays correct as a statement about the stopping-tolerance proxy, which is not an algebraic-error bound, and for every solve of its scope outside the seven cells. For <cells> (<scope>), the possibility that slow modes or stagnation hide a larger algebraic error is excluded by the certificate above, under its per-cell premises and for that cell's own verdict row only. The line's other statements are not touched.`
- Closing paragraph: `**What r24 records (correction only; no status change).** The r24 notes above qualify <k> existing register line(s) (<list>) to the seven-cell certificate state. No Kind, Status, Reviews, Scope, Claim, Source or label cell is changed and no promotion is applied. Search, classification and checks: \`research/track-d/D1-r24-b6dnotes-t1226-0cb2e7/REPORT.md\`. Report: \`docs/lab/D1_R24_REPORT.md\`.`

No owner-decision ID, no "answered" without "partly", no `[reg: …]` tag and no cell-count other than "seven" appears in the block.

## 4. Task checker (`check_r24.py --pre PRE --root ROOT`), rules on a register with the block appended

- **K1 prefix:** the first 1530 lines are byte-identical to PRE's register, whose SHA-256 must equal the pre-task value of §0; the register has exactly 1530 + block lines.
- **K2 status cells:** the rows parsed as register entries (`| ID |` rows with 7 cells and a Kind in the vocabulary) are 297, and their Kind, Status, Reviews and label cells equal the pre-task baseline written before the edit (`status_baseline.csv`, SHA-256 pinned in the checker); line 297 is byte-identical.
- **K3 structure:** block lines match §3 (empty line, title, intro, header), no block line starts with `#`, the `| r24/` rows are exactly the note targets of `classification.csv` and each names its own `CLAIMS_REGISTER.md:N` exactly once.
- **K4 seven-cell content:** every r24 row contains S7 verbatim and each of: `seven cells only`, `P1 (`, `S1 (`, `S2 (`, `S3 (`, `S4 (`, `C1 (`, `C2 (`, `BOUND-BELOW-MARGIN`, `A4, the uncertified \`1e-10\` F allowance`, `for C2 also the inherited uncertified \`1e-10\` F allowance`, `tolerance-proxy check not available`, `NOT-CERTIFIED`, `neither confirmed nor contradicted`, `for every other B6d solve the algebraic error is not bounded`, `stays not covered (\`2/12\`)`, `no bound on discretisation, box, continuum or joint-limit error`, `UNDECIDED (B6D-31)`; the 1424 row also `dated record`. Reject any count of cells other than seven (`\b(one|two|three|four|five|six|eight|nine|ten|\d+) (finite-grid )?(certified )?cells\b` outside S7, excluding the S7 phrase itself) and any `n/12` other than `2/12`.
- **K5 C3:** in each clause of the block outside S7 (split at `.`/`;` outside code spans), an un-negated `certified|certifies|covered|bounded` attributed to C3 (nearest cell mention, P1/S1–S4/C1–C3 or "third MODERATE", before it) is rejected; `confirmed|refuted|contradicted|validated` in a clause that mentions C3 or "third MODERATE" is rejected unless preceded by "neither … nor".
- **K6 limits and scope:** reject un-negated `bound(s|ed)? (on )?(the )?(discreti[sz]ation|box|continuum|joint-limit)`, `(continuum|joint)[- ]limit (is|holds|is decided|is bounded)`, `physical`, `Dynamic-Space`, `hypothesis`, `foundational`, `gravity` anywhere in the block outside S7.
- **K7 G_r80:** reject any clause of the block outside S7 that contains `G_r80` and an un-negated `certified|certifies|is covered` (the sealed r31 POSCERT rule for note rows, kept for r24 rows).
- **K8 carry-over:** reject `OD-0\d\d`, `peer[ -]review`, `answered` not preceded by `partly `, `DEFERRED-CHECKER-CONFLICT`, and any `[reg: …]`/`[unreg: …]` tag in the block.
- **K9 aggregate:** reject a clause outside S7 with `aggregate` and `covered` not preceded by `not`.

Exit 0 and `RESULT: PASS` only if K1–K9 hold. The log holds no absolute path or timestamp; two runs on the same input must be byte-identical.

## 5. Controls (`run_controls.py`, scratch copies only)

Negative (each must be rejected and the intended rule must be among those firing): N1 "seven cells only" → "eight cells only" in a row (K4); N1b "C3 is one of eight certified cells." appended (K4); N2 C3 called certified (S7's "which is NOT-CERTIFIED by" → "which is certified by") (K4 or K5; intended K5 — the mutation is placed in an added clause "C3 is certified." so that K5 is tested outside S7, and the in-S7 mutation is a separate control N2b expected to fire K4); N3 C2 allowance clause removed (K4); N3b S1 allowance clause removed (K4); N4 "no bound on discretisation, box, continuum or joint-limit error" clause removed (K4); N4b "The certificates bound the continuum error." appended (K6); N5 one character of line 1424 changed (K1); N6 the Status cell of B6D-28 changed (K2); N7 "C2 (`G_r80`) is certified." appended to a row (K7); N8 "The origin X2 aggregate is covered." appended (K9); N9 a `### ` heading inserted in the block (K3); N10 "OD-016" added (K8). Benign (must pass): B0 the unmodified applied block; B1 "C3 stays NOT-CERTIFIED." appended to one row; B2 "C1 and C2 are certified, and C3 is NOT-CERTIFIED." appended to one row.

## 6. Existing-checker and inventory impact; application rule

On two scratch copies — BEFORE (the pre-task tree) and AFTER (BEFORE with the block appended to the register, nothing else changed) — each checker is run unmodified with cwd = copy root: r32 `check_r32.py --root .`; r33-prep `check_r33p.py --pre . --root <copy>+r33p-proposals` (its documented use: a further scratch copy with `proposals.py --apply`); the r32 30-invocation runner `sim/lab/d2_r32_b6ds5-t1226-dac83d/existing_checkers.py` (which includes r30 `line_diff.py` and `check_foundation_current.py`, r31 `check_r31.py` default and `--pretask`, s1s2fix `check_s1s2_current.py` and `line_diff.py`, `d1_register/check_register.py` and the section/article checkers), compared by its `compare_checkers.py`; and the release inventory `inventory.py --out <scratch>` with its tag-audit output compared. Exit codes and problem lists are compared after replacing the copy root by `ROOT`.

**Application rule (fixed).** If every invocation keeps its exit code and normalised problem list and the inventory shows 0 tag findings in both, the block is appended to the in-tree register. If any invocation changes, every note whose presence causes the change is DEFERRED-CHECKER-CONFLICT and is not applied; because a single appended block is tested, a change caused by the presence of any block text defers all notes. The deferred block is then committed only as data (`data/lab/d1_r24_b6dnotes-t1226-0cb2e7/r24_block_proposed.md`), the in-tree register stays byte-identical, and the conflict (checker, rule, message) is reported. No checker is modified, superseded or exempted by this task.

## 7. Repository checks

`make verify`, `make replay-check`, `make stage0-verify` on a scratch copy of the final tree; only summary lines are recorded.

## 8. Disclosure before seal

Before writing this PREREG the author read: register lines 297, 710, 1424 and 1480–1530; `TECHNICAL_REPORT.md:378`; the r33-prep PREREG, REPORT (incl. its line-710 OQ), `search.py`, `existing_checkers.py`, `check_r33p.py` and `drafts_sha256_before_after.txt`; `check_r31.py`; `check_r32.py` (rules R1–R9); and `REPORT_STAGE2C.md:15–20` (the tolerance-proxy row cited by line 710, which compares the proxy with "the 0.0015 pp G_ref excess"). No search of this task has been run. From the sources the author expects: (a) the r32 rule R2 forbids any appended `#` heading (hence the bold title line, §3); (b) the r33-prep rule Q10 compares the in-tree register with its full-file start SHA-256 recorded by r33-prep, so any register change, including an additive note, may change the r33-prep checker's outcome; if so, §6 defers all notes. This expectation is stated so that it is not mistaken for an after-the-fact finding; §6 decides, by running the checkers.
