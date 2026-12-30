# REPORT — Known-defects annex successor r2 (task t1230-65a0a1, 2026-12-30)

**Author:** Claude (fresh session, research-author role). **Review status:** revision 1, after one **same-provider** review (Claude, fresh session) of revision 0, verdict "revise", findings F1–F5. Every finding is addressed below (see §8). Revision 1 is UNREVIEWED. **Scope (N3), for every statement below:** the text and provenance bookkeeping of the 2026-12 provisional drafts and of today's audit records only. Nothing here bears on physics, on M-FLS or any other model class, or on the foundational Dynamic-Space Hypothesis. A defect here is a defect in a sentence's wording or attribution. It is not a defect in any scientific result.

Reader-facing output: [`ANNEX_R2.md`](ANNEX_R2.md), which is generated. Rules: [`PREREG.md`](PREREG.md), sealed `cb4a8d1a58cd06da4786d019acc966a4b3f881adcbaef3e55ea52d30beb767d9` at 2026-12-30T11:54:36Z, and [`PREREG_ADDENDUM_1.md`](PREREG_ADDENDUM_1.md), post-seal and dated, `874233292afd553e72b5393f683b4b1d2f96e045762ac088e2264b87b6711425`, and [`PREREG_ADDENDUM_2.md`](PREREG_ADDENDUM_2.md), post-review and dated, `a7c0238e3eed91c04990d868cf1ea50e62f09c74cd391bd55c2735ed93a2e738` (written 2026-12-30T12:11:15Z, before the revision-1 outputs were regenerated). Addendum 2 changes no verdict, category or threshold.

## 1. Question and pre-stated conditions

Questions: (i) Do the 7 defective units of the spot audit t1230-2578fc (TR-03, ART-02, ART-04, ART-05) and of the census t1230-f68ff6 (P24, P25, P33) still appear in the current drafts? (ii) Do they survive an independent re-adjudication against the primary target each sentence cites? (iii) Do the two audits agree where they overlap?

Success conditions (PREREG §12, written before any re-adjudication): all 7 units mapped mechanically to distinct live locations, with every locator resolving; a persistence verdict and a re-adjudication verdict per location, with machine-checked quotes; both concordances reported; borderline readings reported; two byte-identical builds; all negative controls rejected; input hashes equal at start and end. Failure conditions: those of the task (any edit to an input, correction text from no record, a verdict outside the categories, an unverifiable quote, a changed source verdict, a generalization beyond bookkeeping, an out-of-scope write, or an unreported failure).

## 2. Independence and non-blindness (disclosure)

- **Provider relation.** The re-adjudication is cross-provider relative to the Antigravity-authored spot audit. It is same-provider relative to the Claude-authored census and drafts. The planned reviewer is also Claude.
- **Known before the seal.** The source verdict **classes** were known before the seal, because both `outcome.txt` files list them, and so was the census borderline set. PREREG §2 lists everything read before the seal.
- **Not read until the own verdicts were recorded.** The rationale, quote and wording cells, and the source REPORTs, were not read until the five own verdicts were recorded in scratch at 11:56:40Z. There was **one exception** (Addendum 1 A4). A scoped grep returned the spot audit's REPORT lines 147–154, which are its ART-05 discussion naming D3 r5 and D3 r6. So the ART:9 re-adjudication is not independent of the spot audit's ART-05 reasoning.
- **What cannot be verified (Addendum 2 B4).** The ordering seal (11:54:36Z) → own verdicts recorded in scratch (11:56:40Z) → source rationale read is the author's **self-report**. So is the initial scratch pin at 11:53:04Z. The scratch files (`blind_verdicts.txt` and the initial pin) are not evidence and are no longer present in the workspace, so their content and hashes cannot be committed now. The workspace is not a git repository, so there are no commit timestamps either. The committed start pin is timestamped 11:58:11Z, after both the seal and Addendum 1. **The seal-before-adjudication ordering and the pre-rationale verdict timestamp cannot be verified from committed artefacts.** What is verifiable: the committed verdicts equal those in `adjudication.json`, and every output regenerates from it and the pinned inputs.
- **Post-seal additions.** Addendum 1 adds a locator rule for task labels such as `D3 r4` (A1), a mechanical gating-checker rule (A2) and a three-reading borderline report (A3). It changes no category and no verdict. Addendum 2 (post-review) corrects one quote-role label and the ART:9 rationale (B1). It also makes the class-name semantics more modest (B2), adds checker rules and controls (B3), and adds the disclosure above (B4). It too changes no category and no verdict.

## 3. Results

Every numerical or mechanical statement below was produced by `bash sim/lab/known_defects_annex_r2-t1230-65a0a1/run_all.sh` (exit 0), which writes the CSVs under `data/lab/known_defects_annex_r2-t1230-65a0a1/`.

### 3.1 Mapping and persistence

- **NUMERICAL_OBSERVATION** (`run_all.sh` → `items.csv`, `summary.txt`). The 7 units map to **5 distinct locations**: TR:40 (TR-03), ART:9 (ART-05), ART:99 (ART-04, P24), ART:103 (P25) and ART:125 (ART-02, P33). This matches the task's expectation, but it was computed by exact-substring search, not assumed. Every unit is **PRESENT**: its text occurs exactly once, at the recorded line. The 4 spot-audit `sentence_sha256` values match the SHA-256 of the live text. The census records no sentence hash, so that check is n/a for its units. All 21 source-record locators resolve (`quote_check.py` I1/I2).
- **NUMERICAL_OBSERVATION** (same command). None of the 7 units appears in the t1230-774401 annex. The test was twofold: no `items.csv` row with the same draft and found line, and the first 80 characters of the text absent from `ANNEX.md`. This confirms mechanically the census's "3/3 NEW" claim and extends it to the 4 spot-audit units.
- **NUMERICAL_OBSERVATION** (same command, `nonblocking.csv`). The 6 census NEEDS-REWORDING units (P02, P08, P13, P16, P29, P32) are all PRESENT at their recorded lines (13, 17, 27, 45, 109, 111). They are non-blocking and were not re-adjudicated.

### 3.2 Re-adjudication (sealed rule: census-style, target-based; PREREG §5)

| Location | Re-adjudication | Borderline / adjacent | Spot audit | Census |
|---|---|---|---|---|
| TR:40 | ERROR-FOUND | yes / NEEDS-REWORDING | TR-03 ERROR-FOUND (adj. NEEDS-REWORDING) | — |
| ART:9 | **CONSISTENT** | yes / ERROR-FOUND | ART-05 ERROR-FOUND | — |
| ART:99 | ERROR-FOUND | yes / NEEDS-REWORDING | ART-04 ERROR-FOUND | P24 ERROR-FOUND (adj. MISSING-PREMISE) |
| ART:103 | MISSING-PREMISE | yes / NEEDS-REWORDING | — | P25 MISSING-PREMISE (adj. ERROR-FOUND) |
| ART:125 | MISSING-PREMISE | yes / NEEDS-REWORDING | ART-02 MISSING-PREMISE (r0: ERROR-FOUND) | P33 MISSING-PREMISE (adj. ERROR-FOUND) |

- **DERIVATION** (premises: the sealed PREREG §5 definitions; the quotes in `verdicts.csv`, machine-checked; the absence counts). TR:40 and ART:99 cite `publication/2026-12/README.md` as the source of the same-provider body / cross-provider headline rule. That file says only "at least `REVIEWED`" (line 13) and contains "headline" 0 times and "provider" 0 times. So under the sealed definition the headline-tier proposition has no support in the cited target: **ERROR-FOUND (attribution)**. The rule itself is true of the repository: it is stated at `CLAIMS_REGISTER.md:7` and enforced at `sim/lab/d3_article/README.md:28`. That is why the adjacent reading NEEDS-REWORDING (a cross-file locator slip) is reasonable, and why both locations are borderline.
- **DERIVATION** (same premises). ART:103 says that "a script checks every tag against the register and its eligibility rules". The cited `sim/lab/d3_article/README.md` table says otherwise: only reg-type tags are checked against the register (line 28), ESTABLISHED keys are checked against REFERENCES.md (line 32), PROVENANCE tags only for path existence (line 33), and classification labels not at all (line 31, cell "—"). The sentence omits this materially narrowing restriction: **MISSING-PREMISE**.
- **DERIVATION** (same premises). ART:125 says that the repository holds the review records behind "every tagged sentence". The cited register states that a source may be "a verified reference" (line 3), which can lie outside the repository, and that some accepting records have their review text withheld (line 26, rule (e); line 754). The universal claim omits this: **MISSING-PREMISE**.
- **DERIVATION** (premises: PREREG §5 plus Addendum 1 A1, by which the cited targets of the ART:9 banner are `docs/lab/D3_R1…R4_REPORT.md` and the t1223-e46c1c audit report). Every explicit clause of the banner is supported by those targets: the D3 r4 date, author and object; the audit's three AMBIGUOUS findings; and the r3, r2 and r1 dates and descriptions. Under the sealed target-based rule ART:9 is therefore **CONSISTENT**. This **disagrees** with the spot audit's ERROR-FOUND (ART-05). The disagreement is reported, not resolved.
- **NUMERICAL_OBSERVATION** (`run_all.sh`, `verdicts.csv` `mechanical_observation` column). The live article SHA-256 `409aa61a…250e` differs from the post-r4 article hash `13eb381e…f210` recorded at `docs/lab/D3_R4_REPORT.md:110`. That file is a **cited** target of the banner under Addendum 1 A1. Revision 0 mislabelled the quote `context`; Addendum 2 B1 corrects this. Uncited records add that later edits to the article were applied: `docs/lab/D3_R5_REPORT.md:124–126` lists the article among its changed files, and `docs/lab/D3_R6_REPORT.md:22` applied article line 71. Together these are the basis of the **adjacent ERROR-FOUND** reading. Under that reading the banner's self-identification as D3 r4 is stale, which is the spot audit's reasoning. The spot audit's ART-05 primary locators also begin at `docs/lab/D3_R4_REPORT.md:110`.
- **DERIVATION** (methodological; premises: PREREG §5 plus Addendum 1 A1; the mechanical hash comparison above). The sealed target-based rule **can** bear on staleness here: the cited D3 r4 record itself pins an article hash that the live file does not match. The CONSISTENT verdict therefore rests on one reading of the banner: that it names the task under which the draft was last labelled, and does not assert that the live text is the r4 text. Under the other reading, that the banner identifies the live text as the D3 r4 draft, a cited target contradicts it and the verdict is ERROR-FOUND. The sealed rule does not decide between these readings. The verdict was recorded and frozen (PREREG §6) before the author recognised that the hash evidence lies inside a cited target, and it is not changed. **Correction of revision 0:** the earlier statements "the contradicting evidence is necessarily uncited" and "not evidence that the spot audit erred" were false and are withdrawn (Addendum 2 B1). On the evidence now stated, the spot audit's ERROR-FOUND has support inside a cited target, and the disagreement is a disagreement about how to read the banner, not about the rule's reach. It remains reported and unresolved. This statement concerns the adjudication of one banner line only.

### 3.3 Inter-audit concordance (`concordance.csv`)

- **NUMERICAL_OBSERVATION** (`run_all.sh`). **ART:99:** ART-04 and P24 are both ERROR-FOUND, so the class AGREEs and the defectiveness AGREEs. **ART:125:** ART-02 and P33 are both MISSING-PREMISE, so both AGREE. The re-adjudication agrees in class with both audits at both overlapping locations.
- **Disagreements reported, not resolved.**
  - (a) At ART:9 the re-adjudication (CONSISTENT) disagrees with the spot audit (ERROR-FOUND) in class and in defectiveness.
  - (b) The borderline **directions** differ. For P24, P25 and P33 the census's recorded adjacent readings are defective (MISSING-PREMISE, ERROR-FOUND, ERROR-FOUND). The re-adjudication's adjacent readings for the same locations are non-defective (NEEDS-REWORDING). So the census treats these three units as defective under both of its readings, while this task finds a reasonable non-defective reading for each.
  - (c) ART-02 was ERROR-FOUND in the spot audit's r0 and was reclassified to MISSING-PREMISE in its r1 (`PREREG_ADDENDUM_R1.md:50`). The re-adjudication agrees with r1.

### 3.4 Readiness-row class changes (`class_changes.csv`; proposals only, nothing applied)

| Row (12-30 matrix) | Old class | Proposed (conservative) | Re-adj. strict | Re-adj. adjacent | Lenient (all readings defective) |
|---|---|---|---|---|---|
| TR:36:3 | READY-WITH-DISCLOSED-LIMITATION | BLOCKED-BY-LIVE-ERROR | BLOCKED-BY-LIVE-ERROR | unchanged | unchanged |
| ART:preamble | READY-AS-LABELLED | BLOCKED-BY-LIVE-ERROR | **unchanged** | BLOCKED-BY-LIVE-ERROR | unchanged |
| ART:95:8 | READY-AS-LABELLED | BLOCKED-BY-LIVE-ERROR | BLOCKED-BY-LIVE-ERROR | unchanged | unchanged |
| ART:123:10 | READY-AS-LABELLED | BLOCKED-BY-LIVE-ERROR | BLOCKED-BY-LIVE-ERROR | unchanged | unchanged |

- **DERIVATION** (premises: PREREG §8 and `class_changes.csv`). Under the conservative rule all 4 rows change from READY-* to BLOCKED-BY-LIVE-ERROR. Under the source audits' own readings, including their adjacent readings, the 3 ART rows stay blocked. The TR row stays blocked under the spot audit's primary reading and returns to READY under its own NEEDS-REWORDING alternative. Under the lenient reading no row changes. Every proposed class change therefore depends on how the borderline readings are resolved. That resolution is a reviewer or owner judgement, and this task does not make it.
- **MODEL_ASSUMPTION** (procedural; Addendum 2 B2, qualifying PREREG §8). The class name `BLOCKED-BY-LIVE-ERROR` is borrowed **by analogy** from the 12-30 matrix vocabulary. The pinned inputs do not establish what the matrix rule means by it: that rule is inherited from a task outside this task's inputs, and it was neither inspected nor re-run. In `matrix.csv` all 23 existing rows of that class carry a non-empty blocker. Some of them have `worst_live_verdict` equal to `none`, `FAITHFUL` or `CONFIRMED` (for example `TR:123:3.6`, `TR:164:3.8`, `ART:73:6`). The four rows proposed here all have blocker `none`. The matrix's own rule might therefore assign these rows a different class. The PREREG §8 statement that this "is the existing 12-30 matrix class name for rows carrying live ERROR-FOUND/MISSING-PREMISE defects" was stronger than the evidence supports, and it is qualified accordingly.
- **DERIVATION** (premises: the spot audit's PREREG_ADDENDUM_R1 §1 and this task's TR:40 verdict). The TR filter outcome of the spot audit rests on TR-03 alone. The re-adjudication reaches the same strict verdict (ERROR-FOUND) independently, cross-provider, from the same evidence: README.md lacks the headline clause. It also judges the unit borderline, with the same alternative (NEEDS-REWORDING). The re-adjudication therefore **does not resolve** the TR-03 sensitivity. FILTER-UNDERMINED (strict) versus FILTER-SUPPORTED (alternative) remains open. No bound is recomputed here.

### 3.5 Gating

- **NUMERICAL_OBSERVATION** (`run_all.sh`; recorded fields). No owner decision (`OD-\d+`) and no `checker:` token is recorded in any unit's source cells or in the four matrix rows. All four rows have blocker `none`. So the recorded gating is `NONE-RECORDED-IN-INPUTS`.
- **NUMERICAL_OBSERVATION** (Addendum 1 A2, extracted mechanically). The checker that would gate a correction is `python3 -I sim/lab/d2_report/check_section3.py` for TR:40 (named at `TECHNICAL_REPORT.md:41`). For the ART locations it is `python3 -I sim/lab/d3_article/check_article.py --log …` (pointer at article line 9, command at `sim/lab/d3_article/README.md:18`). Neither checker was run, because both write logs outside this task's scope. No owner decision is inferred.

### 3.6 Reproducibility and controls

- **NUMERICAL_OBSERVATION** (`run_all.sh` → `run_compare.log`). Two independent builds are byte-identical for all 7 outputs (6 data files and `ANNEX_R2.md`).
- **NUMERICAL_OBSERVATION** (`run_all.sh` → `controls.log`). The unmutated baseline passes `quote_check.py` with no failure code. All 12 mutations are rejected, and each one is counted as rejected only if `quote_check.py` exits non-zero **and** reports the intended check code (V2, V2, V3, I1, I2, V1, I2, V4, C1, V3b, V4b, V6 respectively). The mutations are:
  - (a) a mutated quote;
  - (b) a wrong line number;
  - (c1) a missing quote locator;
  - (c2) a missing wording locator;
  - (d) a correction containing text from no record;
  - (e) a verdict outside the categories;
  - (f) a changed source verdict;
  - (g) a false absence claim;
  - (h) a class outside the matrix vocabulary;
  - (i) an uncited file's quote relabelled `cited`, with the genuinely cited quotes relabelled `context` (the reviewer's F2 mutation);
  - (j) an ERROR-FOUND location with its absence checks removed (F2);
  - (k) a hand edit flipping a verdict in `ANNEX_R2.md` (F5).
- **Negative result (operational, revision 1).** The first run of control (k) was **accepted**. The annex check searched the whole file, and TR:40 and ART:99 have identical verdict lines, so flipping one left a match. V6 was then scoped to each location's own entry, after which (k) is rejected. This is recorded here because it was a real gap in the first version of the new check.
- **What the checker does not check.** The V3b binding is mechanical only as far as the defective text names its targets. The judgement that a cited quote actually **supports or contradicts** the sentence is not machine-checkable. For example, flipping a verdict consistently in both `verdicts.csv` and `ANNEX_R2.md` is accepted.
- **NUMERICAL_OBSERVATION** (`run_all.sh` → `run_compare.log`, `pre-install` lines). Before installation, every installed output was byte-identical to the fresh build (7/7 `pre-install IDENTICAL`).
- **NUMERICAL_OBSERVATION** (`run_all.sh`). The input SHA-256 values at the end equal those at the start for all 28 pinned files (`inputs_sha256_start.txt` = `inputs_sha256_end.txt`). The 20 files pinned in scratch at 11:53:04Z, before anything else was read, also match. No draft, register, earlier annex or earlier record was edited.
- Repository check: the regression suite of `make verify` reported `SUMMARY: 30 passed, 0 failed` (exit 0). In revision 1 it was built from `sim/verify_regressions.cpp` with the Makefile's flags into the scratch area and run there, so nothing was written outside scope. `make replay-check` and the restricted benchmark's verification were not run, because this change touches no file either one reads.

## 4. Model-assumptions register (neutrality standard §3)

This task introduces and assesses **no physical model**. The register is filled for the bookkeeping procedure so that its premises are explicit.

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | None. Not a physics task | NOT APPLICABLE | TASK.json assumptions |
| Mathematical model | Exact-substring matching; target-based five-category verdict rule | IMPOSED (procedural, sealed) | PREREG §§3–5 |
| Discretization / regulator | None | NOT APPLICABLE | — |
| Boundary conditions | The input set is fixed by `inputs.txt` and pinned by SHA-256 | COMPUTATIONAL | `inputs_sha256_start.txt` |
| Other numerical choices | Python stdlib, deterministic, no seeds | COMPUTATIONAL | `build.py` |
| Excitation ladder X0–X5 | NOT APPLICABLE | NOT APPLICABLE | — |
| Geometric facets | NOT APPLICABLE | NOT APPLICABLE | — |
| Result type | Bookkeeping audit (defect list); no existence, stability or formation result | — | — |
| Scope sentence (N3) | "These findings hold for the wording and attribution of the listed sentences of the 2026-12 drafts at the pinned hashes, under the sealed rule; they bear on no physics claim, model class or the foundational hypothesis." | — | — |

## 5. Negative results and limitations

- At ART:9 the re-adjudication's frozen verdict is CONSISTENT, which does not confirm the spot audit's ERROR-FOUND. That verdict depends on a non-identifying reading of the banner. The adjacent ERROR-FOUND reading is supported by a cited target, `D3_R4_REPORT.md:110`, together with a mechanical hash comparison (§3.2). Revision 0 explained the disagreement as the rule's "blindness to staleness". That explanation was wrong and is withdrawn.
- The PREREG §8 semantics of the class name were overstated. They are now used by analogy only, and the matrix rule might assign a different class (§3.4).
- The independence ordering cannot be verified from committed artefacts (§2).
- The re-adjudication cannot break the TR-03 tie. It is borderline in the same way.
- All five locations are borderline. The class changes are therefore conservative proposals whose stability depends on readings this task cannot settle.
- Independence is limited. The source classes were known before the seal. The work is same-provider relative to the census and the drafts. One contamination event affected ART:9.
- The gating checkers were identified but not run. No owner decision covering these corrections was found in the inputs.

## 6. Open questions

- **OPEN_QUESTION.** Does the ART:9 banner assert that the live text **is** the D3 r4 text? If so, the cited `D3_R4_REPORT.md:110` hash contradicts it and the verdict is ERROR-FOUND. If not, it is CONSISTENT. This is a reviewer or owner reading, and the sealed rule does not decide it.
- **OPEN_QUESTION.** Which class would the 12-30 matrix's own rule assign to the four rows if it were re-run with these defects as inputs?
- **OPEN_QUESTION.** How should the borderline readings of TR:40, ART:99, ART:103 and ART:125 be resolved? Each proposed class change depends on it.
- **OPEN_QUESTION.** Which owner decision, if any, gates applying the copied corrections? None is recorded in the inputs.

## 7. Files and reproduction

```bash
bash sim/lab/known_defects_annex_r2-t1230-65a0a1/run_all.sh   # exit 0; rebuilds all outputs twice, checks quotes and controls
```

The scripts are in `sim/lab/known_defects_annex_r2-t1230-65a0a1/`: `build.py`, `quote_check.py` (shares no code with `build.py`), `controls.py`, `run_all.sh`, `inputs.txt`, and `adjudication.json` (verdicts and quotes as recorded). The data are in `data/lab/known_defects_annex_r2-t1230-65a0a1/`: `items.csv`, `verdicts.csv`, `concordance.csv`, `class_changes.csv`, `nonblocking.csv`, `summary.txt`, `inputs_sha256_start.txt`, `inputs_sha256_end.txt`, `controls.log` and `run_compare.log`. The rules are `PREREG.md`, `PREREG_ADDENDUM_1.md` and `PREREG_ADDENDUM_2.md`, each with a `.sha256.txt` file.

## 8. Revision 1: response to the same-provider review of revision 0

| Finding | Disposition | Where |
|---|---|---|
| F1 (major). The ART:9 reasoning "necessarily uncited / cannot see staleness" was false, and `D3_R4_REPORT.md:110` was mislabelled `context` | **Fixed.** The role is relabelled `cited`. The wording is replaced: CONSISTENT depends on a non-identifying reading of the banner, and ERROR-FOUND has support inside a cited target. The revision-0 framing is withdrawn. **The verdict is unchanged** (PREREG §6), and the disagreement stays reported. | `adjudication.json`; ANNEX E2 (regenerated); §3.2, §5, §6; Addendum 2 B1 |
| F2 (minor). Cited-role quotes were not bound to the sentence's own targets, and absence checks were not required for ERROR-FOUND | **Fixed.** New checks V3b and V4b; new controls (i) and (j), both rejected on their intended codes. The residual limit (support is a judgement) is disclosed. | `quote_check.py`, `controls.py`, `controls.log`; §3.6; Addendum 2 B3 |
| F3 (minor). The semantics of the class name were overstated | **Fixed** by a dated addendum. The name is used by analogy, the matrix rule was not inspected, and it might assign a different class. The sealed PREREG is not edited. | ANNEX §3 note (regenerated); §3.4; Addendum 2 B2 |
| F4 (minor). The independence ordering is unverifiable | **Disclosed.** The ordering is self-reported and cannot be verified from committed artefacts. The scratch files no longer exist, so their hashes cannot be committed. | §2; Addendum 2 B4 |
| F5 (suggestion). Hand edits to `ANNEX_R2.md` went undetected | **Fixed.** New check V6 scoped per entry; new control (k), which was accepted at first and then fixed (§3.6); pre-install comparison lines in `run_compare.log`. | `quote_check.py`, `run_all.sh`, `run_compare.log` |
