# REPORT: consolidated technical-report correction set, prepared and NOT applied (task t1231-ac7673)

*Author:* Claude (research-author role), 2026-12-31. A cross-provider review is required. **Nothing in this package has been applied.**

These files are byte-identical at the start and at the end of the task: `publication/2026-12/TECHNICAL_REPORT.md` (SHA-256 `2ae5bb61…6e1`), `CLAIMS_REGISTER.md`, `POPULAR_SCIENCE_ARTICLE.md`, the Section 1, 2 and 9 drafts, and every file under `publication/2026-12/article-release/`. The evidence is `data/lab/tr_corrections_consolidated-t1231-ac7673/inputs_sha256_start_end.txt`, which ends in `RESULT: start and end identical`. Its task-start snapshot was taken at 2026-12-31T10:18:06Z, before any artifact existed.

Application needs owner decisions OD-016 and OD-019 to be recorded as RESOLVED. Both are open. This report neither anticipates nor reinterprets them (procedural MODEL_ASSUMPTION).

**Scope (N3).** The verdicts concern only the wording of one draft, checked against committed records of finite-grid **algebraic plus floating-point evaluation error** certificates for the B6d discrete $\sigma$ system. Nothing here bears on discretisation, box, continuum or joint-limit error, on any physical model class, or on the foundational hypothesis.

**Rules.**
- `PREREG.md`: SHA-256 `b0ad11905c95b8db72822660df7ca3f833a2df68deb79236dee389cce4365cee`, sealed 2026-12-31T10:19:58Z, before any parser, dry run or check.
- `PREREG_ADDENDUM_1.md`: `fd6b0691…3ac5`, sealed 10:23:11Z, after run 1 and before run 2.
- `PREREG_ADDENDUM_2.md`: `24d27a40…6d99`, sealed 10:23:39Z, after run 2 and before run 3.

- Revision 1 (response to the cross-provider review, findings F1–F5; see §13):
  - `PREREG_ADDENDUM_3.md`: `bb3f49ba…1e0c`, sealed 10:40:11Z, before any revision-1 run.
  - `PREREG_ADDENDUM_4.md`: `4ae5343d…5052`, sealed 10:47:00Z, after the first revision-1 run and before section D ran.
  - `PREREG_ADDENDUM_5.md`: `bbcb5251…d36d`, sealed 10:54:02Z, before the final run.

Addenda 1 and 2 correct trace-*implementation* faults (see §6). Addendum 3 tightens three trace checks, fixes `line_count` and adds successor-check rule (g), three negative controls and the supplementary checker sweep (section C). Addendum 4 adds section D (documented invocations). Addendum 5 corrects one D4 invocation fault. None of them changes a unit, a source string, a verdict category, a merge rule or a verdict rule.

**Reproduce everything.** Run `sh sim/lab/tr_corrections_consolidated-t1231-ac7673/run_all.sh [TASK_START_HASHES_FILE]` from the repository root. The final revision-1 run (10:54:10Z–11:00:27Z) took about 6 min, almost all of it in the checker sweeps (sections C and D). Every NUMERICAL_OBSERVATION below comes from this command unless another command is named. The task-start file passed in was rebuilt from lines 2–20 of the committed `inputs_sha256_start_end.txt` (the 10:18:06Z snapshot).

## 1. Question, success and failure conditions (fixed in PREREG §1 before any run)

**Question.** Are the r33p seven-cell restatements faithful to the stage-5a/5b certificate records? The restatements are in `data/lab/d2_r33p_b6d7cell-t1226-c7633b/proposals.json`: 12 report lines and the line-20 header note. Can they be merged with the 13 non-OD-016 units of package t1231-5a12d9 into one approved set?

**Success.** Every unit gets one verdict, traced to primary records. The approved set dry-runs on a scratch copy. The successor check passes, is byte-identical over two runs, rejects every negative control and passes the benign controls. The protected files are unchanged.

**Failure.** Any of the following: a write outside the scope paths; author-typed wording; a VERIFIED verdict without a trace for each clause; a changed committed checker; an unfinished computation reported as a verdict.

## 2. Headline results

- **NUMERICAL_OBSERVATION** (`run_all.sh` → `consistency.csv`). The 26 units get these verdicts:
  - **VERIFIED-AGAINST-SOURCE 20**
  - **NEEDS-REVIEWER-CHOICE 4** (OD016-L1107 with S11-N5-U044; OD016-L1117 with S11-N5-U051)
  - **CONFLICT-WITH-OTHER-UNIT 1** (the r33p header note)
  - **NOT-ASSESSED 1** (S11-N5-U048, no recorded proposal)
  - A 27th row, `T-S2-53`, targets the Section 2 draft. It is NOT-ASSESSED because it is outside the technical-report set, and it is not counted among the 26.
  - **Final applicable count: 20 of 26.**
- **NUMERICAL_OBSERVATION.** All 13 r33p units are LIVE at head `2ae5bb61…6e1`:
  - The recorded `pre_line_sha256` equals the current line.
  - Each `old` substring occurs exactly once on its line.
  - Applying the substitutions reproduces the recorded `new_line` and `new_line_sha256` byte for byte (`edit_spec.csv`, column `pin_check`).
  - The 13 other units, re-parsed by the **unchanged** t1231-5a12d9 `parse_sources.py`, reproduce that task's committed `edit_spec.csv` byte for byte (`prev_parser_rerun_identical=True`).
- **NUMERICAL_OBSERVATION** (`clause_trace.csv`). All 23 seven-cell clause checks K1–K10 PASS. This held on the third run, and it still holds on the final revision-1 run with K2, K3b and K6 tightened under addendum 3 (§4).
- **NUMERICAL_OBSERVATION** (`ratio_recheck.csv`; also `python3 -I sim/lab/d2_r33p_b6d7cell-t1226-c7633b/check_r33p.py --ratios OUT`, run unchanged). Every one of the seven cells has $B_{\rm tot}/m<1$:
  - On the current tree the r33p ratio check prints `RATIO_RECHECK: PASS (7 certified cells + C3 NOT-CERTIFIED row)`.
  - Its output is byte-identical to the committed `data/lab/d2_r33p_b6d7cell-t1226-c7633b/ratio_recheck.csv`.
- **NUMERICAL_OBSERVATION.** The dry run applies the 20 approved units to a scratch copy:
  - Post SHA-256 is `4f8262c8e64d8fe1d587d94e35dd9cd3b569ec10230a8a9946d94588e801db2c`.
  - Exactly 20 lines change: 40, 92, 440, 445, 477, 682, 683, 743, 793, 814, 843, 1076, 1077, 1091, 1092, 1095, 1110, 1115, 1118 and 1125 (`dryrun_sha256.txt`, `approved.json`).
  - Two full builds are byte-identical.
  - `approved.json` `line_count` is now 1154, the number of LF-terminated lines, matching `wc -l`. It was 1155 before revision 1 (finding F3).
- **NUMERICAL_OBSERVATION.** The successor check passes, and the controls behave as designed:
  - `SUCCESSOR_CHECK: PASS (approved lines 20)`, byte-identical over two runs.
  - `CONTROLS: OK (negative rejected 13/13 in full mode; 7/13 also by line-level checks alone; benign 3/3 PASS)` (`controls.log`).
- **NUMERICAL_OBSERVATION** (`checker_sweep.txt`, sections A–D). Applying the set makes **at least 14 committed scripts, in 10 task directories, go from exit 0 at the head to a non-zero exit on the dry-run copy** (§7). This revises the unqualified "five" of the first submission (finding F1). The count is a **lower bound** over the sweep's discovery rules. 29 argument-requiring scripts and 3 timeouts in section C were not assessed with arguments, except those that sections A, B and D cover. Checkers that do not name the report are outside the discovery rule.
- **DERIVATION** (premises: TR1125 new string; Rubakov & Levin, arXiv:1010.0030, Eqs. (8)–(10), retrieved this session). The TR1125 locator "Levin–Rubakov Eqs. (9)–(10)" is **verified true**, with one caveat on the retrieval route (§5).

## 3. Unit table (strings and hashes in `edit_spec.csv`, reasons in `consistency.csv`)

| Unit | Source | Line | On-line count / file count | Pin | Status | Verdict | Applicable |
|---|---|---|---|---|---|---|---|
| R33P-HDR | r33p `T-HDR` (append) | 20 | 1 / – | match | LIVE | CONFLICT-WITH-OTHER-UNIT (lists 1107, 1117, which are not approved) | no |
| TR40 | annex r2 `TR-03` | 40 | 1/1 | match | LIVE | VERIFIED | **yes** |
| TR92 | annex `L2V-TR:92` | 92 | 1/**2** | match | LIVE (rule L) | VERIFIED | **yes** |
| R33P-L440 | r33p `T-R31-440` | 440 | 1/1 | match | LIVE | VERIFIED | **yes** |
| R33P-L445 | `T-R31-445` | 445 | 1/1 | match | LIVE | VERIFIED | **yes** |
| R33P-L477 | `T-R31-477` | 477 | 1/1 | match | LIVE | VERIFIED | **yes** |
| R33P-L682 | `T-R31-682` | 682 | 1/1 | match | LIVE | VERIFIED | **yes** |
| R33P-L683 | `T-R31-683` | 683 | 1/1 | match | LIVE | VERIFIED | **yes** |
| TR743 | annex `L2V-TR:743` | 743 | 1/1 | match | LIVE | VERIFIED | **yes** |
| R33P-L793 | `T-R31-793` | 793 | 1/1 | match | LIVE | VERIFIED | **yes** |
| R33P-L814 | `T-R31-814` | 814 | 1/1 | match | LIVE | VERIFIED | **yes** |
| R33P-L843 | `T-R31-843` | 843 | 1/1 | match | LIVE | VERIFIED | **yes** |
| S11-N5-U019 | s11 `proposals.csv` | 1076 | 1/1 | match | LIVE | VERIFIED | **yes** |
| S11-N5-U020 | " | 1077 | 1/1 | match | LIVE | VERIFIED | **yes** |
| S11-N5-U031 | " | 1091 | 1/1 | match | LIVE | VERIFIED under the PREREG §5 rule; CONFLICT-WITH-REGISTER under the t1231-5a12d9 rule | **yes** |
| S11-N5-U032 | " | 1092 | 1/1 | match | LIVE | VERIFIED | **yes** |
| S11-N5-U035 | " | 1095 | 1/1 | match | LIVE | VERIFIED | **yes** |
| R33P-L1107 | `T-R31-1107` | 1107 | 1/1 | match | LIVE | NEEDS-REVIEWER-CHOICE (span 512–646 overlaps U044's 262–580) | no |
| S11-N5-U044 | s11 | 1107 | 1/1 | match | LIVE | NEEDS-REVIEWER-CHOICE | no |
| S11-N5-U047 | s11 | 1110 | 1/1 | match | LIVE | VERIFIED | **yes** |
| S11-N5-U048 | s11 `verdicts.csv` only | 1114 | – | – | NO-PROPOSAL | NOT-ASSESSED | no |
| R33P-L1115 | `T-R31-1115` | 1115 | 1/1 | match | LIVE | VERIFIED | **yes** |
| R33P-L1117 | `T-R31-1117` (2 subs) | 1117 | 1;1 / 1;1 | match | LIVE | NEEDS-REVIEWER-CHOICE (sub-2 span 488–523 touches U051's insertion, slide range 486–488) | no |
| S11-N5-U051 | s11 | 1117 | 1/1 | match | LIVE | NEEDS-REVIEWER-CHOICE | no |
| R33P-L1118 | `T-R31-1118` | 1118 | 1/1 | match | LIVE | VERIFIED | **yes** |
| TR1125 | C1N-01 `sentence_verdicts.csv` | 1125 | 1/1 | match | LIVE | VERIFIED | **yes** |
| *(R33P-S2-53)* | `T-S2-53` | Section 2 draft :53 | – | – | OUT-OF-TARGET | NOT-ASSESSED | no |

- **DERIVATION, TR92/TR743** (premises: PREREG §4 rule L; annex `items.csv`). "holds only at the endpoint" occurs twice in the file (lines 92 and 743), but only once on line 92. TR743's old string "holds only at the endpoint, also" occurs once in the file, on line 743. Anchoring each unit to its recorded line therefore resolves the ambiguity that the annex recorded as `persistence = AMBIGUOUS, found_lines 92;743`. Both units are line-unique, hash-matched and on different lines.
- **DERIVATION, rule M** (premises: PREREG §3; `edit_spec.csv` `changed_span`).
  - On line 1107 the two edits rewrite overlapping text. Both say, in different words, that B6D-11 is partly answered. They cannot be composed.
  - On line 1117, U051 is a pure insertion just before "the others stay open", and r33p sub-2 replaces exactly that phrase. The spans touch, so the order of composition is not fixed by either record.
  - Under the sealed rule, all four units are NEEDS-REVIEWER-CHOICE. No merged text is composed.
- **DERIVATION, header note** (premises: PREREG §5 dependency rule). The r33p note states that lines 440 … 1107, 1115, 1117 and 1118 "are qualified … to the seven … certificates". Lines 1107 and 1117 are not approved, so applying the note would misstate the report.
  - The note may be applied only together with a reviewer choice for both lines.
  - If S11-U044 and S11-U051 are chosen instead, only the reviewer can decide whether the S11 wording counts as "qualified to the seven certificates". The note's line list would then need a recorded restatement, which is not composed here.
- **NUMERICAL_OBSERVATION, register checks** (`consistency.csv`).
  - No new string contains a superseded clause. These are the two fixed r22 clauses ("five cells only", "three MODERATE uncertified cells") and every `superseded by` quotation of at least 20 characters in the register, with backticks removed.
  - Every `[reg: ID; KIND; STATUS]` tag on every post-edit line equals the Kind and Status cells of its unique register row.
  - The only claim ID that does not resolve under the t1231-5a12d9 pattern is `OD-010` (U031).
- **MODEL_ASSUMPTION / procedural, claim-ID rule change** (PREREG §5, disclosed). Owner-decision IDs (`OD-nnn`) are excluded from the register-ID check, and must instead occur literally in `docs/research/OWNER_DECISIONS.md`. `OD-010` does occur there, and the register itself cites it as an open owner decision (`CLAIMS_REGISTER.md:99`, `:107`, `:161`). U031 is therefore CONFLICT-WITH-REGISTER under the old rule and VERIFIED under the new rule. The approved set uses the new rule. If the reviewer rejects the rule change, the count becomes 19 of 26 and line 1091 drops out. The dry-run hash would then change.

## 4. Trace of the seven-cell block against the stage-5a/5b records (`clause_trace.csv`)

Every r33p report line carries the seven-cell block, either verbatim or, on line 814, lower-cased at the start and without the final full stop. The block is `proposals.json` `std7_block`, SHA-256 `b5926f46…f344`. Each factual clause was checked by script against the primary records:

| Clause | Statement in the block | Primary record (row / section) | Result |
|---|---|---|---|
| K1 ×7 | Cell identities: P1 `G_ref` R0=24 two-centre $\lvert X_3-1\rvert$; S1 `G_h16` 24 two X3; S2 `G_h32` 36 origin X2; S3 `G_h32` 36 origin X3; S4 `G_r52` 36 origin X1; C1 `G_ref` 36 origin X2; C2 `G_r80` 24 two X3 | synthesis `coverage.csv` rows `stage2b/verdict.csv:28, :34, :37`, `stage2/verdict.csv:110, :123, :195, :107` (grid, R0, bc), and each cell's own `bounds.csv` row (quantity, grid) | PASS |
| K2 ×7 | BOUND-BELOW-MARGIN for all seven | synthesis `recheck.csv` `coverage_status` + the per-cell `bounds.csv` `verdict` of the **unique row of that cell** (P1, S1–S4; filter tightened by addendum 3, so S2 and S4, which share `alg_bound_s2-t1225-03ddfb/bounds.csv`, are each checked on their own row); s5a `bounds.csv` rows C1, C2 `verdict` | PASS; $B_{\rm tot}/m$ = 0.391575, 0.321822, 0.0336243, 0.0392087, 0.0692494, 0.118259, 0.0956433 (exact rationals in `ratio_recheck.csv`) |
| K3 | S1 premises A3–A6, where A4 is the uncertified `1e-10` F allowance and A5 the inferred `G_h16` tool equivalence | stage-4b REPORT premise table rows A4, A5 and "A3–A6" | PASS |
| K3b | P1, S2–S4 premises: stage-1 §3 Lemma 1 to Proposition 4 and premises 1–4 | stage-1 REPORT (t1224-4a0c60) §3, including the premise labels (P1)–(P4) (added by addendum 3) | PASS |
| K4 | C1/C2 premises Lemma 1, Corollary 2, Proposition 3, re-checked per matrix in stage 5a | s5a `premise_checks.csv` (every non-`info` row `ok=1`, both cells); s5a REPORT §2 item D | PASS |
| K5 | C2: inherited uncertified `1e-10` F allowance; stage-3 tolerance-proxy check not available | s5a `bounds.csv` C2 `proxy_iv` = `(iv) NOT AVAILABLE`; s5a REPORT §3 item 4 and the `F_EVAL_UNCERT` paragraph | PASS |
| K6 | C3 (`G_h16`, R0=36, origin, X2) NOT-CERTIFIED by the fail-closed reproduction rule; one `E_tot` string mismatch; no bound | s5b `bounds.csv` C3 `verdict` = NOT-CERTIFIED with empty $B_{\rm tot}$; s5b `repro.csv`: exactly one row with `match=0`, field `E_tot` (`4.929375182285298e+01` vs `…297e+01`); `coverage.csv` `stage2/verdict.csv:113`, with grid `G_h16`, R0 `36`, bc `origin` and quantity `X2` all asserted (bc and quantity added by addendum 3) | PASS |
| K7 | Origin X2 aggregate `stage2/verdict.csv:117` not covered, `2/12` | `stage2/verdict.csv:117` (`bound,ALL,ALL,X2,…'HOLDS': 12`); s5b REPORT §7 ("still not covered: 2/12") | PASS |
| K8 | No bound on discretisation, box, continuum or joint-limit error; joint limit at R0=24 UNDECIDED (B6D-31) | s5a REPORT §10 "Not claimed"; s5b REPORT scope sentence; register B6D-31 row ("UNDECIDED") | PASS |
| K9 | (440, 445, 477, 683, 793) The P1/S1 excesses of 0.0015 pp and 0.0263 pp exceed the certified bound | `recheck.csv` P1, S1 `margin_indep_pp` and `B_tot_pp` (5.873619e-04 < 0.0015; 8.464364e-03 < 0.0263); verdict rows `stage2b/verdict.csv:28`, `:34` | PASS |
| K10 | (814) Converged $X_1-1\in[2.0060619631, 2.0069394562]\%$, above 2% under the S4 premises | `recheck.csv` S4 `enc_lo`/`enc_hi` (exact rationals); synthesis REPORT L7 | PASS |

- **DERIVATION** (manual read, outside the scripted K-list and disclosed as such; command in `commands_run`). Line 814 also states three things:
  - "the test (a) verdict row is not a certificate source and stays UNCERTIFIED".
  - "nothing bounds the capped PASS side".
  - "ladder.csv lines 43 and 59".

  These agree verbatim with the register's r23/L1492 note (`CLAIMS_REGISTER.md:1517`: "the test (a) row stays UNCERTIFIED and nothing bounds its capped side") and with synthesis REPORT L7 (ladder lines 43 single0 and 59 two, R=36, `G_r52`). `sed -n 43p;59p data/lab/b6d/stage2/ladder.csv` shows the two `G_r52` solves.
- **DERIVATION** (premises: the K-checks). The P1/S1 excess clauses on lines 440, 445, 477, 683 and 793 state that the certified bound is below each excess *under per-cell premises*. That is K9, and it is conditional exactly as stated.
  - Line 793 says "excluded as the cause"; the others say "not artefacts".
  - Both readings are conditional on the premises named in the same sentence. Neither claims a limit statement. This is a wording-strength observation for the reviewer, not a faithfulness failure.
- **DERIVATION** (premises: K1–K10). The block contains no clause that contradicts Q23 (`CLAIMS_REGISTER.md:1512`) or the stage-5a/5b reports. Within the scope of these records, the seven-cell restatements are **faithful**.

## 5. TR1125 locator (Levin–Rubakov Eqs. (9)–(10))

- **ESTABLISHED** (V. Rubakov and A. Levin, "Q-balls with scalar charges", arXiv:1010.0030, Mod. Phys. Lett. A **26** (2011) 409–413; retrieved in the first submission from arxiv.org/abs and through its ar5iv HTML rendering, and in revision 1 as the original TeX source from arxiv.org/e-print/1010.0030). The paper's equations read:
  - Eq. (7): $E(R)=\pi Q/R+2\pi\phi_1^2R$.
  - Minimising gives Eq. (8) $R=\sqrt{Q}/(\sqrt2\,\phi_1)$, Eq. (9) $E=2\sqrt2\,\pi\phi_1\sqrt{Q}$ and Eq. (10) $C=\phi_1R=\sqrt{Q/2}$.
  - These are stated to be valid for $Q\gg Q_c$ ("exact in the large-$Q$ limit").
- **DERIVATION** (premises: Eqs. (9)–(10); identification $\phi_1\leftrightarrow\sigma_\infty$, which is the FLS reading of TR1125 and an assumption of that sentence). The relation follows from those two equations alone: $4\pi C\phi_1=4\pi\phi_1\sqrt{Q/2}=2\sqrt2\,\pi\phi_1\sqrt Q=E$. So the TR1125 statement holds as worded: "Levin–Rubakov's large-$Q$ formulas (their Eqs. (9)–(10)) imply it only in the large-$Q$ limit". **verified: true.**
- **Caveat.** In the first submission the author read the equations from the ar5iv rendering, through a summarising fetch tool. The tool could not parse the PDF bytes.
- **Reviewer confirmation (finding F5, recorded as the reviewer's observation).** The cross-provider reviewer downloaded the original LaTeX source (`arxiv.org/e-print/1010.0030`, file `text-aug19final.tex`). According to the reviewer, it contains the following:
  - Title "Q-balls with scalar charge." and authors "A. Levin, V. Rubakov". This is the order of the TR1125 wording "Levin–Rubakov". The arXiv abstract-page metadata lists "V. Rubakov, A. Levin" and the plural title "Q-balls with scalar charges".
  - Eqs. (7)–(10) exactly as quoted above, and their validity for $Q\gg Q_c$.
- **Author re-check from the TeX source (revision 1, NUMERICAL_OBSERVATION).** The author also retrieved `https://arxiv.org/e-print/1010.0030` in this session. The gzip tar has SHA-256 `b724018c…9952` and contains `text-aug19final.tex`, `F1_v2.pdf` and `F2.pdf`. It went into its own scratch directory and was only read as text. In it:
  - The title block reads "Q-balls with scalar charge." and the authors are "A.~Levin, V.~Rubakov". This confirms the reviewer's observation.
  - Counting the numbered `equation`/`eqnarray` rows from `\begin{document}` (rows with `\nonumber` skipped), number 9 is `E = 2\sqrt{2}\pi\phi_1\sqrt Q` (label `11`) and number 10 is `C = \phi_1 R = \sqrt{Q/2}` (label `12`). Eq. (7) is the unlabelled $E(R)$ and Eq. (8) is label `4+`.
  - The text after Eq. (11) (label `5*`) says that "the expressions (8), (9), (10) are exact in the large-$Q$ limit" for $Q\gg Q_c$.
  - The locator "Levin–Rubakov Eqs. (9)–(10)" is therefore verified directly against the primary source. It no longer depends on the ar5iv rendering.
  - The counting command is listed in `commands_run`. The download is scratch-only and is not committed.
  - The citation above uses the arXiv metadata order and title. The TeX title block has the order Levin, Rubakov. Neither ordering affects the locator.

## 6. Disclosed deviations

- **D1 (addendum 1).** Run 1, at 10:22:42Z after the 10:19:58Z seal, printed `trace=FAIL` with 10 VERIFIED verdicts. Two checks had faulty implementations:
  - K1/S4 read the test label `a3` as the quantity.
  - K4 required `ok=1` on informational rows.

  Both were fixed under addendum 1 before run 2.
- **D2 (addendum 2).** Run 2 still failed K1 for P1, because the stage-1 `bounds.csv` uses a `cell` label `P1 G_ref R0=24 bc=two` and has no `grid` column. This was fixed under addendum 2 before run 3. Run 3 and every later run print `trace=PASS`.

The first two runs' outputs were overwritten in the task directory. Their summary lines are recorded here and in the addenda.

- **D3.** Of the 26 units, the 13 non-r33p units are verified for **string provenance and register consistency**: live, line-unique, hash-matched to their source record, with tags and IDs resolved. Their content verification is inherited from their own source tasks' sealed verdicts. For TR1125, the cited locator was additionally re-checked here (§5). Their factual content was not re-traced in this task, and this is a stated limitation.
- **D4 (withdrawn in revision 1, finding F2).** The first submission did not run `make replay-check`. It justified this by citing OD-001, and that citation was inaccurate. OD-001 was resolved by raising the runner's timeout for replay-check, not by path-scoped skipping. In revision 1 the check was run (§12).
- **D5 (addendum 3, revision 1).** Three changes:
  - K2, K3b and K6 were looser than the assertions logged in `clause_trace.csv` (finding F4). They are now tightened, and all still PASS on the real data. No false pass had occurred, and the reviewer's direct inspection confirmed this.
  - `approved.json` `line_count` was off by one (1155) and is now 1154. Successor-check rule (g) and the `pre`/`changed_lines` cross-checks were added, together with controls N11–N13 (finding F3).
  - Benign additions are disclosed. K3b and K10 were scripted checks beyond the PREREG §6 list K1–K9, and they only add requirements. The OD-ID lookup searches only `docs/research/OWNER_DECISIONS.md`. That is stricter than the PREREG §5 wording ("docs/**/*.md and CLAIMS_REGISTER.md"), and the result is the same: `OD-010` occurs in `OWNER_DECISIONS.md`.
- **D6 (addenda 4 and 5, revision 1).** Addendum 3 item 4 claimed that the zero-argument section C covers the reviewer-named scripts. That was false for the annex r2 `build.py`/`quote_check.py`, which take positional arguments and crash with no arguments. It was false for the annex r2 `run_all.sh`, which does not name the report. It was false for `dry_run.py`, which needs arguments. Section D was added under addendum 4, using documented invocations. In its first run, D4 failed on the current tree too, because addendum 4 replaced the documented `--outdir`. That was an invocation fault, corrected by addendum 5. The first-run D4 result is not used as a verdict.

## 7. Checker sweep (`checker_sweep.txt`; committed checkers run unchanged on scratch copies)

**Discovery rules and scope (revised in revision 1, finding F1).** `checker_sweep.txt` has four sections:
- **A.** The t1231-5a12d9 `pin_sweep.py`, verbatim: `check*.py` with no arguments, plus documented arguments for the S11 checker.
- **B.** The three named checkers of the t1231-5a12d9 `run_all.sh`, with their documented arguments.
- **C (addendum 3).** Every `*.py`/`*.sh` under `sim/lab/` naming `TECHNICAL_REPORT.md` or `2ae5bb61`: 142 candidates, each run with zero arguments in fresh clones of the current tree and of the dry-run tree.
- **D (addenda 4 and 5).** The documented invocations of the reviewer-named scripts that C cannot exercise.

Every result in this section is a **lower bound** over these rules. In section C, 29 scripts are NEEDS-ARGS and 3 are TIMEOUT, so none of those 32 was assessed. The only exceptions are the scripts that A, B or D run with arguments (`check_applied.py`, the t1230-774401 `build.py`, `dry_run.py`). A committed checker that neither names the report nor is reached through a script that does is outside every rule.

**Pass at the head, fail on the dry-run copy (NUMERICAL_OBSERVATION): at least 14 scripts in 10 task directories.** Each row gives the failing check, with its file and line where the output or the source pins it.

| # | Checker (section) | Failing check or pin | Covered by |
|---|---|---|---|
| 1 | `sim/lab/d2_report/foundfix-t1224-90a972/line_diff.py` (A, B, C) | `pretask_lines.json` rebuild (`line_diff.py:19–23`): "rebuilt pre-task text does not match the recorded SHA-256" → `LINE_DIFF: FAIL` | **OD-016** (named explicitly) |
| 2 | `sim/lab/d1_r25-t1227-9152cc/check_applied.py` (B, `--root .`) | `TR_PRETASK_SHA256` at `check_applied.py:17` = `2ae5bb61…` | not named in OD-016 |
| 3 | `sim/lab/known_defects_annex-t1230-774401/build.py` (B) | report pin at `build.py:37`; plus `CORRECTION-OLD-NOT-ON-LINE` for the applied annex and OD016 items (8 errors) | not named in OD-016 |
| 4 | `sim/lab/s1s2_persistence_xverify-t1229-7a8fb1/check.py` (A, C) | input-hash files `data/lab/s1s2_persistence_xverify-t1229-7a8fb1/inputs_sha256_start.txt`/`_end.txt` (defaults at `check.py:318–319`): "input hash mismatch for publication/2026-12/TECHNICAL_REPORT.md" | not named in OD-016 |
| 5 | `sim/lab/s1s2_persistence_xverify-t1229-7a8fb1/run_all.sh` (C) | wraps #4; exit 0 → 1 | not named in OD-016 |
| 6 | `sim/lab/s11_premise_fixes-t1230-d7fa2e/check.py` (A, documented arguments) | K6 input pin set (`check.py:204–217`) and K1/K9 old-text liveness for the six applied S11 units (20 FAIL rows, 141/160) | not named in OD-016 |
| 7 | `sim/lab/ready_rows_spotaudit-t1230-2578fc/quote_check.py` (C) | `quote_check.py:138`: "TR-03: draft_quote not found verbatim on publication/2026-12/TECHNICAL_REPORT.md:40" (the TR40 unit rewrites the quoted text) | not named in OD-016 |
| 8 | `sim/lab/ready_rows_spotaudit-t1230-2578fc/run_all.sh` (C) | exit 0 → 1. Its last output line on the dry run is "TWO CLEAN RUNS BYTE-IDENTICAL: OK", so the failing later step is **not localized** in this task (candidates: its quote check, or the start/end input-hash `cmp` at `run_all.sh:44`) | not named in OD-016 |
| 9 | `sim/lab/d2_s11_xverify-t1224-9232a3/run_compare.py` (C) | its subprocess `tally_verdicts.py --report publication/2026-12/TECHNICAL_REPORT.md …` exits non-zero (`CalledProcessError`). The pin inside `tally_verdicts.py` is **not localized** here | not named in OD-016 |
| 10 | `sim/lab/release_inventory_r2-t1226-724016/tally_check.py` (C) | `TALLY CHECK: AGREE` → `DISAGREE` (summary at `tally_check.py:206`). The disagreeing tally is **not localized** here | not named in OD-016 |
| 11 | `sim/lab/tr_corrections_prep-t1231-5a12d9/run_all.sh` (C) | `dry_run.py:171` `assert sha(tr) == HEAD, "pre-file is not the recorded head"` | not named in OD-016 |
| 12 | `sim/lab/tr_corrections_prep-t1231-5a12d9/dry_run.py` (D4, documented arguments) | same assertion, `dry_run.py:171`; at the head it prints `applicable=7 … (scratch only, not applied)` | not named in OD-016 |
| 13 | `sim/lab/known_defects_annex_r2-t1230-65a0a1/run_all.sh` (D1) | `INPUT HASH MISMATCH before build`: the start pin `data/lab/known_defects_annex_r2-t1230-65a0a1/inputs_sha256_start.txt`, compared at `run_all.sh:14–16`, does not match the dry-run report hash `4f8262c8…` | not named in OD-016 |
| 14 | `sim/lab/known_defects_annex_r2-t1230-65a0a1/build.py` (D2) | `IndexError` at `build.py:169`, in the annex-item `found_lines` lookup (`hits[0]` empty once the TR40 defect text is no longer on line 40) | not named in OD-016 |

- **NUMERICAL_OBSERVATION, not reached.** `known_defects_annex_r2-t1230-65a0a1/quote_check.py` (D3) passes at the head (`quote_check: PASS (0 failures)`). On the dry-run copy it is never reached, because D2 crashes first and the documented sequence stops. The reviewer reports that, given a head build, it fails V5 at `quote_check.py:167` ("TR:40 defective text not on draft line"). That is the reviewer's observation and was not reproduced here.
- **NUMERICAL_OBSERVATION, sections C and D summary.** Section C classes: `BREAKS-ON-APPLICATION=8; FAILS-BOTH-CHANGED=3; FAILS-BOTH-SAME=74; NEEDS-ARGS=29; PASS-BOTH=25; TIMEOUT=3`. Many FAILS-BOTH-SAME entries are zero-argument runs of scripts that expect arguments without printing `usage:`. They are not checker verdicts.

These checkers already fail at the head and **gain failures** on application (sections A and C):
- `d2_r31_b6dalg-t1226-cf809a/check_r31.py`: 3 → 4, through C1 "differs … outside the declared lines".
- `d2_r32_b6ds5-t1226-dac83d/check_r32.py`: 3 → 4, through R4, the line-378 segment.
- `persistence_xverify-t1229-1943fd/check.py`: 1 → 2, through the report input hash.
- `d2_s10_xverify_t1223-96f0ef/coverage.py` (section C): it already fails at the head on its `PINNED_REPORT_SHA` assertion (an older pin). Only the reported hash changes, to `4f8262c8…`.

- **NUMERICAL_OBSERVATION.** At the current head, `persistence_xverify-t1229-1943fd/check.py` already fails, with one error: the on-disk SHA-256 of `sim/lab/d1_register/check_register.py` (`9484866c…`) differs from its pin (`b2861fba…`). Package t1231-5a12d9 recorded this checker as passing at the head. The cause is a change to a file outside this task, and this task does not address it. In this snapshot, the check therefore no longer passes on its own pins.
- **OPEN_QUESTION (operator/owner).** The OD-016 text (`docs/research/OWNER_DECISIONS.md:127`) names only `line_diff.py`. OD-019 does not appear in `OWNER_DECISIONS.md` or `owner-decisions.json` in this snapshot. It is referred to only in daily reports, as "technical-report correction pins" (`docs/research/daily-reports/2026-12-29-lab-20261229-1152-2e8b.md`). Whether OD-019 covers breaking checkers #2–#14, or the four that gain failures, cannot be determined from the primary decision text available here. On the record, **none of them is explicitly covered**. The operator must settle each one, and any further checker outside the sweep's discovery rules, before application.

## 8. Successor check and controls (`successor_check.py`, `run_controls.py`)

The successor check verifies the following:
- (a) The pre hash equals the approved pin.
- (b) The post hash equals the approved pin.
- (c) The line counts are equal and the final LF matches.
- (d) The changed-line set equals the approved set.
- (e) The old and new SHA-256 of each approved line match.
- (f) The pins are cross-checked against values recorded outside `approved.json`:
  - the head hard-coded in the script;
  - the unique `post` line of `dryrun_sha256.txt`;
  - each line's `new_line_sha256` in `edit_spec.csv`;
  - the `applicable=yes` rows of `consistency.csv`;
  - (addendum 3) the unique `pre` line of `dryrun_sha256.txt`, which must equal the head and the approved `pre_sha256`, and its unique `changed_lines` line, which must equal `approved_lines`.
- (g) (addendum 3, line-level) The `approved.json` `line_count` (1154) equals the LF-terminated line count of PRE and of POST.

| Control | Full | Line-level only |
|---|---|---|
| N1 extra unapproved changed line | REJECTED | REJECTED |
| N2 approved line left unapplied | REJECTED | REJECTED |
| N3 per-line old hash tampered | REJECTED | REJECTED |
| N4 per-line new hash tampered | REJECTED | REJECTED |
| N5 pre pin tampered | REJECTED | accepted (by design) |
| N6 post pin tampered | REJECTED | accepted (by design) |
| N7 self-consistent `approved.json` for a one-character change | REJECTED (only by (f)) | accepted (by design) |
| N8 approved line changed by one character | REJECTED | REJECTED |
| N9 one line deleted | REJECTED | REJECTED |
| N10 duplicated `post` line in `dryrun_sha256.txt` | REJECTED (fail-closed) | accepted (by design) |
| N11 `approved.json` `line_count` = 999999 (revision 1) | REJECTED | REJECTED |
| N12 `pre` line of `dryrun_sha256.txt` tampered (revision 1) | REJECTED | accepted (by design) |
| N13 `changed_lines` line of `dryrun_sha256.txt` gains line 1 (revision 1) | REJECTED | accepted (by design) |
| B1 exact dry-run copy / B2 byte copies elsewhere / B3 line-level mode | PASS / PASS / PASS | |

## 9. How this revises the t1231-5a12d9 main negative result

- **DERIVATION** (premises: §§2–4; t1231-5a12d9 REPORT §1 and §4). This result **supersedes** that package's main negative result as far as the OD-016 lines are concerned. That package found the twelve OD-016 lines and the header note inapplicable, because the r31 `edits.py` strings carry the superseded r22 clauses. That finding was correct **for the r31 strings**, and it stands for them.
  - Its stated consequence, that "these wordings need re-derivation from the stage-5a/5b records", overlooked the existing r33p seven-cell restatements.
  - Those restatements carry neither superseded clause.
  - Their factual clauses trace to the stage-5a/5b records, and they are live and pin-exact at the current head.
  - With them, 10 of the 13 OD-016 units become applicable.
- The two same-line conflicts (1107, 1117) **remain** and are now NEEDS-REVIEWER-CHOICE. The header note **remains** inapplicable, now only through its dependency on them.
- **TR92/TR743**, AMBIGUOUS/OVERLAP before, are resolved by line anchoring.
- **U031** is applicable only under the disclosed OD-ID rule change.
- The applicable count rises from **7 of 26 to 20 of 26**, or 19 of 26 if the reviewer rejects the U031 rule change.

## 10. Negative results and open points

- NEGATIVE: Six units are not applicable. The four 1107/1117 units need a reviewer choice, the header note depends on them, and U048 has no proposal. No single correction-only task can apply all 26 units without a recorded reviewer choice for 1107 and 1117, and a header-note restatement if the S11 texts are chosen.
- NEGATIVE: Application breaks at least 14 committed scripts that pass today, in 10 task directories (a lower bound over the sweep's discovery rules). Only one of them (`line_diff.py`) is named by OD-016. Revision 1 found nine more than the first submission did, so the first submission's "five" was incomplete (F1).
- NEGATIVE: Three breaking checkers (#8, #9, #10 in §7) were not localized to a specific pin in this task.
- NEGATIVE: The 1943fd persistence checker already fails at the head, on its `check_register.py` pin.
- OPEN_QUESTION: Should the 14 breaking scripts and the 4 that gain failures be superseded by `successor_check.py`, or have their pins re-recorded? This is for the owner, under OD-016 and OD-019. The 29 NEEDS-ARGS and 3 TIMEOUT scripts of section C also still need a with-arguments sweep before application.
- OPEN_QUESTION: Which text should lines 1107 and 1117 receive, the r33p text or the S11 text, or a recorded merge? This is for the reviewer.
- OPEN_QUESTION: Should `T-S2-53` (the Section 2 draft) be applied by a separate task under the Section 2 checkers?

## 11. Model-assumptions register (neutrality standard §3)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | NOT APPLICABLE: editorial and provenance bookkeeping on one draft | NOT APPLICABLE | this task |
| Mathematical model | Assessed records concern the B6d M-FLS constrained adiabatic two-body discrete $\sigma$ system; no model is introduced or changed | INHERITED (from the cited records) | Q23, `CLAIMS_REGISTER.md:1512` |
| Discretisation | Finite grids `G_ref`, `G_h16`, `G_h32`, `G_r52`, `G_r80` as recorded; not assessed | COMPUTATIONAL | stage records |
| Regulator / cutoff | none introduced | NOT APPLICABLE | |
| Boundary conditions | origin-centred or two-centre exterior conditions as recorded; not assessed | COMPUTATIONAL | `coverage.csv` |
| Other numerical choices | certificate premises per cell (A3–A6; Lemma 1 to Prop. 4; the `1e-10` F allowance) as recorded; exact-rational ratio re-check | COMPUTATIONAL / MODEL_ASSUMPTION (A4) | §4 |
| Excitation ladder X0–X5 | NOT APPLICABLE | | |
| Geometric facets | NOT APPLICABLE | | |
| Result type | conditional construction: a correction set whose applicability is conditional on OD-016/OD-019 and on the reviewer choices | | |
| Scope sentence (N3) | "This result holds for the wording of `TECHNICAL_REPORT.md` at head `2ae5bb61…` against the committed finite-grid algebraic-plus-evaluation-error certificate records; it says nothing about discretisation, box, continuum or joint-limit error, any physical model, or the foundational hypothesis." | | |

## 12. Repository checks (summary lines only; rsync copies of this task's tree in the scratch area, excluding the scratch area and `.lab`)

Run 1 (copy taken 10:45:55Z, after the addendum-3 code changes; replay-check 10:46:06Z–11:01:05Z):
- `make verify`: `SUMMARY: 30 passed, 0 failed` (exit 0).
- `make stage0-verify`: VERIFIED OK, both optimization levels (exit 0).
- `make replay-check`: exit 0. Summary lines: `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`; `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`; the deliberate-failure self-test `exited with status 1 on single-field boundary corruption (1/82 failed) as required`.

Deviation from addendum 3 item 5: the replay-check run took about 899 s wall time. That is longer than the "up to 600 s" in the addendum, and the cause was CPU contention with the concurrent checker sweep. It was not killed, it completed, and it exited 0.

Run 2, on the final tree: the results are given in §12a. The copy was taken after every artifact except the deviation paragraph above and §12a, and it differs from run 1 only inside this task's three directories.

## 12a. Repository checks, run 2 (final tree; copy taken 11:04:23Z; replay-check 11:04:29Z–11:10:00Z, about 331 s)

- `make verify`: `SUMMARY: 30 passed, 0 failed` (exit 0).
- `make stage0-verify`: VERIFIED OK, both optimization levels (exit 0).
- `make replay-check`: exit 0. `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`; `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`; the deliberate-failure self-test exited with status 1 as required.
- The copy lacks only the §12 deviation paragraph and this §12a, which were written into this REPORT after the copy was taken. Neither is read by any check.

## 13. Response to the review (revision 1)

| Finding | Disposition | Where |
|---|---|---|
| F1 (major) incomplete checker sweep, unscoped "five" | **Fixed.** Sweep sections C (addendum 3) and D (addenda 4, 5) were added. 14 breaking scripts in 10 task directories are now listed with file, line and pin, three of them not localized. The result is explicitly a lower bound, with NEEDS-ARGS 29 and TIMEOUT 3 left unassessed. The three reviewer-named checkers are all confirmed: `ready_rows_spotaudit` `quote_check.py` (#7), annex r2 `build.py`/`run_all.sh` (#13, #14; `quote_check.py` not reached), and `dry_run.py` (#12). | §2, §7, §10, `checker_sweep.txt` C/D, `sweep_supp.py`, `sweep_doc.sh` |
| F2 (major) `make replay-check` not run; OD-001 mis-cited | **Fixed.** It was run (exit 0, summary lines in §12), and the OD-001 justification is withdrawn (D4). | §6 D4, §12 |
| F3 (minor) `line_count` 1155; unchecked auxiliary fields | **Fixed.** `line_count` is now 1154. Rule (g) and the `pre`/`changed_lines` cross-checks were added. N11–N13 are REJECTED. | `build.py`, `successor_check.py`, `run_controls.py`, §8 |
| F4 (minor) loose K2/K6/K3b; undocumented benign additions | **Fixed.** K2 is now cell-filtered, K6 asserts bc and quantity, and K3b requires (P1)–(P4). All still PASS. K3b, K10 and the stricter OD lookup are disclosed. | `build.py`, §4, §6 D5 |
| F5 (suggestion) TeX-source author order | **Adopted, and re-verified by the author.** The TeX source was retrieved in this session, and the equation numbering was counted. | §5 |

No unit, string, verdict or count changed in revision 1. The applicable count stays **20 of 26** (19 of 26 under the t1231-5a12d9 OD-ID rule). The dry-run post hash stays `4f8262c8…db2c`.
