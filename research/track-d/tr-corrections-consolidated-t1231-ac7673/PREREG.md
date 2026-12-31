# PREREG — consolidated technical-report correction set, prepared and NOT applied (task t1231-ac7673)

Sealed before any parser, dry run, check or control of this task is run. Procedural MODEL_ASSUMPTION: owner decisions OD-016 and OD-019 are open; nothing is applied to any draft, register, article or article-release file. Scope (N3): wording of `publication/2026-12/TECHNICAL_REPORT.md` against committed records of finite-grid algebraic plus floating-point error certificates; nothing about discretisation, box, continuum or joint-limit error, any physical model, or the foundational hypothesis.

## 1. Question, success and failure conditions

Question: are the r33p seven-cell restatements (`data/lab/d2_r33p_b6d7cell-t1226-c7633b/proposals.json`, 12 report lines + line-20 header note) faithful to the stage-5a/5b certificate records, and can they be merged with the units of package t1231-5a12d9 into one approved set?

Success: every unit gets exactly one verdict with a primary-record trace; the approved set dry-runs on a scratch copy; the successor check passes on (head, dry-run copy), is byte-identical over two runs, rejects every negative control and passes the benign controls; the protected files are byte-identical at start and end.
Failure: any write outside scope paths (scratch excepted); any author-typed wording; a VERIFIED verdict without a trace for every factual clause; a changed committed checker; an unfinished computation reported as a verdict.

## 2. Unit list (26 units, fixed)

- r33p (13): `T-R31-440, -445, -477, -682, -683, -793, -814, -843, -1107, -1115, -1117, -1118` and `T-HDR` (line 20, append). Old/new strings: the `substitutions[].old/new` fields (HDR: `append`) of `proposals.json`. Pins: `pre_line_sha256`, `new_line_sha256`, `new_line`. `T-S2-53` (Section 2 draft) is listed but is outside the technical-report set: verdict NOT-ASSESSED (out of target file).
- From t1231-5a12d9 `edit_spec.csv` (13): TR40, TR92, TR743, TR1125, S11-N5-U019, -U020, -U031, -U032, -U035, -U044, -U047, -U048, -U051, with old/new strings re-parsed by that task's committed `parse_sources.py` (run unchanged, output to scratch) and compared byte-for-byte to the committed `edit_spec.csv`.
- The r31 OD016-* strings of t1231-5a12d9 are **replaced** by the r33p strings and are not units of this set.

## 3. String sources and merge rule

Every string is a field of a committed record. The only composition allowed is **rule M**: on one line, two recorded edits A and B are merged iff their changed spans in the current line are disjoint **and not touching** (span = r33p `old` occurrence; for an S11 whole-line edit, the changed span is the minimal span left after removing the longest common prefix and then the longest common suffix of `old_text`/`new_text`; a pure insertion is the zero-width span at that point; if its left-aligned and right-aligned positions differ, it is treated as the full slide range). Touching or overlapping spans → both units NEEDS-REVIEWER-CHOICE, not composed. A merged line is disclosed as such.

## 4. Liveness and line anchoring (rule L)

Each unit is line-anchored to its recorded line. Status: LIVE if the old string occurs exactly once in the recorded line of the head report and the recorded pin matches (r33p: `pre_line_sha256` = SHA-256 of the current line without LF; annex: `correction_old_sha256` = SHA-256 of the old string; S11: `old_sha256`; TR40: `text_sha256`; TR1125: the C1N-01 line hash incl. LF); STALE if 0 occurrences on the line or a pin mismatch; AMBIGUOUS if >1 occurrence on the line. The whole-file count is recorded for information only. Under rule L, TR92 is resolved iff its old string occurs once on line 92 and TR743's iff once on 743. r33p: additionally, applying the substitutions to the current line must reproduce `new_line` and `new_line_sha256` exactly.

## 5. Verdicts

VERIFIED-AGAINST-SOURCE (LIVE; every factual clause traced, §6; no superseded clause; tags match the register) · CONFLICT-WITH-REGISTER (a tag mismatch, an unresolved claim ID, or a superseded clause) · CONFLICT-WITH-OTHER-UNIT (same-line edit failing rule M where one side is not a choice, or a dependency on a unit not approved) · NEEDS-REVIEWER-CHOICE (rule M overlap/touch) · NOT-ASSESSED (no proposal, or outside the target file).

Superseded clauses (checked on new strings with backticks removed): "five cells only", "three MODERATE uncertified cells", and the register rule-S fragments of t1231-5a12d9 (`superseded by` quotations, ≥20 chars).

Register tags: every `[reg: ID; KIND; STATUS]` in a new string must equal the Kind and Status cells of the ID's unique register entry row.

Claim-ID rule: **change from t1231-5a12d9 (disclosed)**: the ID pattern `[A-Z][A-Z0-9]{1,4}-[0-9]{2,3}` excludes IDs with prefix `OD` (owner-decision IDs live in the owner-decision log, not the claims register); an excluded OD ID must instead occur in `docs/` or `.lab`-free repository decision records (searched in `publication/2026-12/CLAIMS_REGISTER.md` and `docs/**/*.md` by literal string) to count as resolved. U031 is reported under both rules; the approved set uses the new rule.

Header-note dependency: T-HDR lists qualified lines; every listed line other than 378 must be in the approved set, else CONFLICT-WITH-OTHER-UNIT.

## 6. Seven-cell clause trace (fixed clauses, each must PASS for VERIFIED)

K1 cell identities (grid, quantity, verdict row) of P1, S1–S4 (`alg_bound_synthesis-t1225-35a8c1/recheck.csv`) and C1, C2 (s5a `bounds.csv`), with R0/centre from the stage reports or register Q23 (`CLAIMS_REGISTER.md:1512`); K2 BOUND-BELOW-MARGIN for all seven, and the ratio re-check $B_{\rm tot}/m<1$ re-computed from the bounds files; K3 S1 premises A3–A6, A4 = `1e-10` F allowance, A5 = `G_h16` tool equivalence (stage-4b REPORT); K4 C1/C2 premises Lemma 1, Corollary 2, Proposition 3 re-checked per matrix (s5a REPORT, `premise_checks.csv`); K5 C2 `1e-10` allowance and proxy check (iv) NOT AVAILABLE (s5a `bounds.csv` `proxy_iv`, REPORT §3); K6 C3 NOT-CERTIFIED, one `E_tot` mismatch, no bound (s5b `bounds.csv`, `repro.csv`); K7 origin X2 aggregate `stage2/verdict.csv:117` at 2/12 (s5b REPORT §7); K8 no discretisation/box/continuum/joint-limit claim (s5a/s5b scope sentences) and joint limit UNDECIDED (B6D-31 register row); K9 (440/445 only) P1/S1 excesses 0.0015/0.0263 pp (`stage2b/verdict.csv:28`, `:34`, recheck margins). Each is a literal/numeric check in a script; FAIL on any miss.

## 7. Successor check

Checks: (a) pre file hash = hard-coded head; (b) post hash = approved post pin; (c) equal line counts, LF ends; (d) changed-line set = approved set; (e) per-line old/new SHA-256; (f) pins in `approved.json` cross-checked against values outside it (hard-coded head; `dryrun_sha256.txt` post line; per-line new hashes recomputed from `edit_spec.csv`). Negative controls (each must be rejected): extra changed line; missing approved line; per-line old-hash tamper; per-line new-hash tamper; pre pin tamper; post pin tamper; pin consistent in approved.json but disagreeing with `dryrun_sha256.txt`; approved-line content changed by one character; line deleted. Benign controls (must pass): the exact dry-run copy; re-run on byte copies at different paths. Two full runs must be byte-identical.

## 8. Checker sweep

The t1231-5a12d9 `pin_sweep.py` and the three named checkers of its `run_all.sh` are run unchanged on scratch copies with the dry-run report; every exit-code change is listed with file, line and pin where identifiable. Coverage by OD-016/OD-019 is read from the gating text recorded in those checkers' records; uncovered ones are listed for the operator.

## 9. TR1125 locator

"Levin–Rubakov Eqs. (9)–(10)" is checked against arXiv:1010.0030 retrieved in this session; verified true/false with the equations quoted, or a sub-item failure if not retrievable.
