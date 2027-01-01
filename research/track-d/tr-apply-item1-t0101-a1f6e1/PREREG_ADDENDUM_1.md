# PREREG addendum 1: Part B composition rule (task t0101-a1f6e1)

Sealed after Part A was applied and verified (08:21Z run: post `4f8262c8…db2c`, successor PASS, controls OK) and before any composed text exists. The PREREG §5 budget condition holds: at least 20 minutes remain.

**Disclosure (non-blind).** Before sealing, I inspected the character positions of the difflib opcodes of R33P-L1107, S11-N5-U044, R33P-L1117 and S11-N5-U051 against the pre-edit lines. I composed and read no combined text. So this rule is fixed knowing which S11 insertions each variant keeps. The rule below keeps every S11 insertion that does not fall strictly inside an r33p-consumed range. That keeps the maximum of verified premise text compatible with keeping r33p verbatim.

## Composition rule (mechanical; no author-typed characters)
1. **r33p-consumed ranges.** The half-open ranges $[s,e)$ of each `old_string` segment of the r33p unit on the pre-edit line. Segments are separated by ` ‖ `, and each must occur exactly once.
2. **S11 ops.** The non-equal opcodes of `difflib.SequenceMatcher(None, pre_line, s11_new_line, autojunk=False)`, where `s11_new_line` is the pre line with the S11 unit's `old_string` → `new_string`.
3. An S11 op **overlaps** if it replaces or deletes a character inside a consumed range, or if it is an insertion at a position $p$ with $s<p<e$. An insertion at $p=s$ or $p=e$ is adjacent and does not overlap.
4. **Composed line.** Start from the pre-edit line. Apply every r33p segment substitution and every non-overlapping S11 op, in descending position order. At a tie where an insertion sits at the start of an r33p segment, the inserted text goes before the segment. Overlapping S11 ops are dropped, and the r33p text is kept for that clause (rule: r33p restatement verbatim).
5. For each dropped S11 qualifier (from `qualifiers_json` in `data/lab/s11_premise_fixes-t1230-d7fa2e/proposals.csv`), the composed line must contain the r33p phrase that carries it. The pairs are fixed here:
   - "the capped solves still carry no algebraic-error certificate" ↔ "The capped solves carry no algebraic-error certificate";
   - "for the converged solves B6D-11 stays partly answered" ↔ "For the converged solves B6D-11 is partly answered";
   - (if U051 ops were dropped) "B6D-20 stays partly answered for its first item" ↔ "partly answered: P1 at `G_ref`, S1 at `G_h16` and C2 at `G_r80`, all at `R0=24`"; "the other two-centre solves outside the seven cells stay open" ↔ "open for the other two-centre solves".

## Trace checks (`compose_trace.py`; all must PASS, or Part B is not applied)
- **T1.** Every r33p new segment occurs verbatim in the composed line. The seven-cell block equals `std7_block` of `data/lab/d2_r33p_b6d7cell-t1226-c7633b/proposals.json`. Every row of the ac7673 `clause_trace.csv` is PASS.
- **T2.** Every kept S11 insertion occurs verbatim in the composed line. The S11 `new_string` in `edit_spec.csv` equals `new_text` of its row in the s11 `proposals.csv`. The s11 `verdicts.csv` verdict is `MISSING-PREMISE-CONFIRMED`.
- **T3.** Every S11 qualifier occurs on its register `src_line`: verbatim, or for mode `normalised` after lower-casing and removing backticks and `$`. A kept qualifier occurs verbatim in the composed line. A dropped qualifier has its fixed r33p carrier phrase (rule 5) in the composed line, and that carrier phrase's key words ("capped solves", "no algebraic-error certificate", "partly answered") occur on the same register `src_line`.
- **T4.** No superseded clause: no fragment from the register's "superseded by" notes (same extraction as ac7673 `build.py` `superseded_fragments`, re-implemented), and neither "five cells only" nor "three MODERATE uncertified cells", occurs in a composed line or the header note.
- **T5.** Header note = R33P-HDR `new_string` appended verbatim to line 20. The line list it states, parsed from "Lines … are qualified", equals the set of applied r33p lines {440, 445, 477, 682, 683, 793, 814, 843, 1107, 1115, 1117, 1118}. Each of those lines in the composed post file contains "seven cells only" or the r33p seven-cell qualifier for that line (its r33p `new_string`).
- **T6.** `regtags.py` passes on all 23 edited lines. `check_register.py` shows no new failure relative to the pre-edit tree.
- **T7.** Lines 1114 (U048) and every line outside the 23 are unchanged.

## Application protocol
1. Produce the 23-line post file in scratch and record its SHA-256 in `data/lab/tr_apply_item1-t0101-a1f6e1/partB_dryrun_sha256.txt` before the real application.
2. Then apply from the Part A file and require the same hash.
3. The successor check is extended as follows. Reversing the three Part B lines must give `4f8262c8…db2c`, and reversing the 20 Part A lines from there must give `2ae5bb61…d6e1`. The check covers all 23 lines' old and new SHA-256. Controls are as in PREREG §3, plus one that targets a Part B line.
4. The original checkers are rerun on PRE and the final POST.

**Fallback.** If anything fails, or time runs short before step 2, the report stays at `4f8262c8…db2c`. Part B is then recorded as prepared and not applied.
