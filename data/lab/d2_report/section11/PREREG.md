# D2 r12 — Pre-registration: open-question consistency audit and Section 11 checker rules

Task: D2 r12 (lab track D). Author: Claude (research-author role). Written 2026-12-14, before any line of Section 11 was drafted and before the drafts were searched for any entry ID. Its SHA-256 is recorded in `PREREG.sha256.txt` in this directory. Any later change needs a dated deviation note in `docs/lab/D2_R12_REPORT.md` §Deviations and a new hash; the old hash stays quoted there.

This audit is about the **wording of two drafts** relative to the claims register. It establishes no physics claim. A finding concerns one draft sentence about one model-specific register entry and says nothing about the foundational hypothesis (neutrality standard N3).

## P1. Inputs (read only; pinned by SHA-256 at the base of this task)

| File | SHA-256 |
|---|---|
| `publication/2026-12/CLAIMS_REGISTER.md` | `8e2651bb546506885cc9cdb12e432b867b3cd38192a85bbac51c07d5cd2a1717` |
| `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md` | `bd57064c9264722ca588e2e5cb56e1cd795cb271d7f8d3ec9eca787fff9ab8d9` |
| `publication/2026-12/TECHNICAL_REPORT.md` (pre-task) | `2e429e89653c9679e715b1d2c0af1fea88e384a1397527a707727c0e515b9552` |

The audit reads the **pre-task** technical report (929 lines) and the article (127 lines). Line numbers in findings refer to these pre-task files. Section 11 itself is not audited.

## P2. In-scope families and the extraction rule

Families (register ID prefixes): `B1`, `B2`, `B4S`, `B4K`, `B6`, `B6C`, `B6D`, `C1A`, `C1N`. Track A (`J1R`) is out of scope.

Extraction rule E:
1. Read the register line by line. A candidate row is a line matching `^\| ([A-Z0-9]+-[0-9]+[a-z]?) \|`.
2. Split the row into cells with `split_row` of `sim/lab/d1_register/check_register.py` (pipes inside `$…$` or backticks do not split; this matters for rows such as B4K-27 and B4K-44 whose LaTeX contains `|`). Strip each cell.
3. The row is a register entry if it has exactly 7 cells (ID, Claim, Kind, Scope, Source, Status, Reviews/PRs) and the Kind cell is one of the seven kinds. Only the **first** such row per ID counts (later tables in the notes repeat IDs).
4. An entry is in scope if its ID prefix (the part before the last `-`) is one of the families above and its Kind cell is exactly `OPEN_QUESTION`.

The audit count must equal the count E yields. (A dry run of E, made before this file was written, gives 61; the checker recomputes it and the audit CSV must have exactly that many rows.)

## P3. Answering-entry map (fixed now from the register alone, before any draft search)

A later entry *A* answers an open entry *E* if *A* appears after *E* in the register table, addresses *E*'s question (by citing it, its question label, or its exact object), and gives a verdict on it. Type **FULL**: the main question of *E* is answered as asked (a negative or "reduced, not removed" answer counts). Type **CONDITIONAL**: the main question is answered under stated premises that are assumed, not derived. Type **PARTIAL**: only a sub-question is answered or the question is only reduced to another open condition. Only FULL and CONDITIONAL can make an entry STALE-OPEN.

| Open entry | Answering entry/entries | Type | Basis |
|---|---|---|---|
| B4K-19 | B4K-32 | FULL | rule (a) FAIL at (0.90,0.1,60) attributable to a `dgeev` split-type error |
| B4K-20 | B4K-22 (and C1N-02) | FULL | Theorem T "not new as a theorem", SPECIAL-CASE-OF-PUBLISHED |
| B6D-10 | B6D-15, B6D-16 | FULL | two-centre run: two bounds HOLD, the $D_1$ bound FAILS in 2 of 12 cells (finite grids) |
| B6C-17 | B6D-18 | FULL | two-centre condition reduces, does not remove, the box drift |
| B6-12 | B6C-05 | FULL | every two-body $\sigma$ solve capped (the entry itself points to B6C-05) |
| B4K-17 | B4K-25 (premises B4K-26) | CONDITIONAL | continuum $l=0$ count under (A1)–(A3)/(A4) |
| B4S-23 | B4K-25 (and B4K-22) | CONDITIONAL | same count, conditional; the index theorem is identified |
| B4S-24 | B4K-25 | CONDITIONAL | generalized kernel span$\{(\Phi,0),(X_1,\Phi)\}$ under (A1)–(A3) |
| B6C-15 | B6D-08 (with B6D-09) | CONDITIONAL | cap effect measured against stopping-rule-converged solves; algebraic error unbounded |
| B6C-16 | B6D-08, B6D-07 (with B6D-09) | CONDITIONAL | as above; B6C-07 NOT-SUPPORTED for the $h$-behaviour |
| B6D-20 | B6D-22, B6D-23, B6D-24 (last sub-question only) | PARTIAL | the $X_3$ joint limit stays open (B6D-31, B6D-37) |
| B4K-27 | B4K-36, B4K-37, B4K-38 | PARTIAL | reductions to $(C_{\rm Rob})$, restated open in B4K-44 |
| B2-22 | B4K-24, B4K-25 | PARTIAL | $l=0$ part only, conditional; $l\ge1$ and GSS (B4K-28) open |
| B2-30 | B4K-38 | PARTIAL | $\ker K_V=\mathrm{span}\,f$ only |
| B1-18 | B2-01 | PARTIAL | independent solver reproduces six rows, not the branch convergence |
| C1A-24 | (amended in its own cell) | PARTIAL | no later entry; the entry states which part is answered |

Every other in-scope entry has no answering entry. In particular C1N-01 does not answer C1A-21 ("unknown whether novel"), B6D-31 does not answer B6C-19 or B6D-20 (UNDECIDED), and no entry answers B4S-31 (novelty of D7).

## P4. Verdict set (exactly one per entry)

- **OVERSTATED**: a sentence in either draft asserts or implies an answer to the entry that the register does not support (including describing it as proven, established, shown, resolved, settled, or as answered unconditionally where the register answer is CONDITIONAL or PARTIAL).
- **STALE-OPEN**: the entry has a FULL or CONDITIONAL answer in the P3 map, and at least one draft line cites the entry and presents its question as fully open without citing or stating the answer (the answering entry ID or its verdict) in the same statement unit (bullet, table row or paragraph line).
- **CONSISTENT**: at least one draft line cites the entry and neither of the above applies.
- **NOT-CITED**: no draft line cites the entry (P5 step S1), and the S3 scan attaches no sentence to it.

Precedence if several apply: OVERSTATED > STALE-OPEN > CONSISTENT > NOT-CITED. A secondary finding is named in the reason column. The verdict set is closed; no other word may appear in the verdict column.

## P5. Search procedure over both drafts

- **S1 (citation search).** For each entry ID, find every line of each pre-task draft that contains the ID as a token (`(?<![A-Z0-9-])ID(?![0-9])`), or a range `X … Y` / `X – Y` / `X—Y` / `X...Y` of the same family whose numeric span includes it. Produced mechanically by `data/lab/d2_report/section11/audit_search.py` into `search_hits.csv`.
- **S2 (reading).** The author reads each hit line in full and applies P4. For STALE-OPEN, the hit line is checked mechanically for the answering IDs of P3 (recorded in `search_hits.csv`, column `mentions_answer`), then read.
- **S3 (settled-language scan).** Every line of both drafts matching `(?i)\b(proven|proved|proof|established|shown|resolved|settled|answered|demonstrat\w*|confirm\w*|guarantee\w*|is stable|are stable|novel|new result)\b` is listed in `settled_scan.csv` with the IDs it cites. A line that cites an in-scope open entry, or that (without citing it) asserts an answer to the question of an in-scope open entry, is read and, if it asserts an unsupported answer, attached to that entry as OVERSTATED. Negated uses ("not proven", "no novelty is claimed") are not findings.
- Lines inside the pre-task report's own strongest-claims-audit tables and unregistered-statement tables are searched like any other line.

## P6. Audit CSV

`data/lab/d2_report/section11/audit.csv`, columns: `entry_id, kind, status, verdict, tr_lines, article_lines, answering_entries, answer_type, reason`. `tr_lines` and `article_lines` are `;`-separated line numbers of S1 hits (or `-`). For OVERSTATED and STALE-OPEN the reason names the exact offending line(s).

## P7. Section 11 format and checker rules (`sim/lab/d2_report/check_section11.py`)

Section 11 sits between `<!-- D2-SECTION-11-BEGIN -->` and `<!-- D2-SECTION-11-END -->`, after `<!-- D2-SECTION-10-END -->`. A statement unit is a line starting `- ` or a table body row. The checker rules:

- **S0** markers exactly once each, block after the Section-10 end marker; exactly one header note line starting `> **Section 11, open problems`; removing the block (with its preceding blank line) and the note reproduces the pre-task report SHA-256 of P1; register and article SHA-256 equal P1.
- **L1** every statement unit has exactly one bold label `**[KIND]**` of the seven kinds.
- **R1** every `[reg: ID; KIND; STATUS]` equals the register (P2 parse) exactly; every unit outside the U11 table cites at least one `[reg: …]` or `[unreg: U11-n]`; every cited `U11-n` is a row of the §11 unregistered-statements table.
- **R2** every unit that cites an OPEN_QUESTION entry carries the label `**[OPEN_QUESTION]**`.
- **O1** no unit that cites an OPEN_QUESTION entry, or that is labelled OPEN_QUESTION, contains settled-result language `(?i)\b(proven|proved|established|shown|resolved|settled)\b` unless it is directly negated (`not`, `no`, `nor`, `neither`, `un-` within the three preceding words); and no unit describes an item as being worked on (`(?i)\b(in progress|under way|underway|being worked|is being|currently|ongoing|scheduled)\b`).
- **A1** `audit.csv` has one row per entry of extraction rule E, the same ID set and count, kind and status equal to the register, verdict in the P4 set, line references present for OVERSTATED/STALE-OPEN rows, and every OVERSTATED/STALE-OPEN entry is listed in `docs/lab/D2_R12_REPORT.md`.
- **A2** every in-scope OPEN_QUESTION entry is cited in Section 11 (each open problem is listed).
- **P0** `PREREG.md` has the SHA-256 recorded in `PREREG.sha256.txt`.
- **N3** Section 11 contains a line beginning `- **[MODEL_ASSUMPTION]** N3 scope:`.
- **H0** the report header note contains `UNREVIEWED`.

Negative controls (`sim/lab/d2_report/run_negative_controls_section11.py`), each must make the checker exit 1, the unmodified state must exit 0: NC1 wrong status tag; NC2 wrong kind tag; NC3 dropped audit row; NC4 edit outside Section 11; NC5 injected "proven" on an open item; NC6 unlabelled unit; NC7 verdict outside the set; NC8 unknown `U11` row cited; NC9 an open entry missing from Section 11; NC10 PREREG edited after hashing; NC11 "currently being worked on" wording; NC12 article edited.

## P8. Success and failure conditions (fixed now)

Success: every in-scope entry has exactly one verdict; the audit count equals E; the checker passes and all negative controls are caught; every OVERSTATED/STALE-OPEN finding appears as a queued correction item in the task report with line numbers and register IDs. Failure: any of the task's failure criteria; or any change of P4/P7 after the audit without a disclosed deviation note.
