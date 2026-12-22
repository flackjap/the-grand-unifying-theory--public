# Report — D2 Section 2: model classes, consolidated registers and cross-section audit (task t1222-d60bf4)

Author: Claude (research-author role), 2026-12-22; revision r1 the same day, after the cross-provider review (verdict: revise; findings F1–F6, §7). UNREVIEWED. Drafting and consistency check only: no new computation, no register entry, and no status, Kind or claim cell changed.

## 1. Question and pre-stated conditions

Which model classes do the report's results concern? Do the model assumptions of §3.2, §4.2, §4.17, §6.1, §7.10 and the register agree on fixed keys? Is every `MODEL_ASSUMPTION` entry attributed to exactly one class? Success and failure conditions are those of `.lab/TASK.json`. Rules, keys, conflict definition and negative controls are in `PREREG.md`, sealed at 2026-12-22T07:42:52Z (`PREREG.sha256.txt`: PREREG `507014bb…`, inventory `statements.json` `91878464…`) before the first audit run. Read-before-sealing disclosure: PREREG §0.

## 2. Splice decision

The technical report is **not edited**. On a scratch copy with a dummy Section 2 block and one header line, the committed checker `sim/lab/d2_report/r23_s7/check_r23.py` (which passes on the unmodified report) fails with rules C2-PREFIX and C9-LOCATOR (32 failures; line locators shift). Per the task assumption, Section 2 is delivered as `SECTION2_DRAFT.md` for a later splice. Baseline: of the 16 committed section checkers, 14 already fail on the unmodified report through their snapshot-hash/locator rules; `check_r23.py` and `section9-t1218-fb2b1d/check_section9.py` pass, and both still pass after this task.

## 3. Audit result

`python3 -I sim/lab/d2_report/section2-t1222-d60bf4/audit_section2.py` produced 224 pairs: primary 47 AGREE / 3 CONFLICT / 154 NOT-COMPARABLE; secondary (neutrality standard) 5 AGREE / 3 CONFLICT / 12 NOT-COMPARABLE. 13 `MODEL_ASSUMPTION` rows: CL1 B1-14, C1A-34, B6C-14, B4S-42, B4K-26; CL2 B6-01, B6-02, B6-04; CL4 B4S-15, B6D-09, B6D-19; CL5 E2S-09; UNATTRIBUTED J1R-17 (a review premise, not a model assumption). CL3 has no `MODEL_ASSUMPTION` entry. B4S-42 is cited nowhere in the report or the article; §3.1/§3.2 cite the same field equations as `[unreg: U-1]`.

### Conflicts (verbatim, with locators)

| Pair | Key | A | B |
|---|---|---|---|
| P103 (R3, primary) | boundary/exterior | `TECHNICAL_REPORT.md:376` (§4.2): "Exterior Robin condition for $\sigma$: origin-centred (B6c, B6d stages 1 and 2a) or two-centre (B6d stage 2b)" | `CLAIMS_REGISTER.md:678` (B6D-30): "two-centre $x^\infty-1$ = 1.9194 pp with $U$ = 0.0303 pp, **UNDECIDED**; origin-centred $x^\infty-1$ = 1.9234 pp" |
| P153 (R3, primary) | discretisation | `TECHNICAL_REPORT.md:374` (§4.2): "$h\in\{0.32,0.25,0.16\}$" | `CLAIMS_REGISTER.md:677` (B6D-29): "on the nine grids $(L_\rho,L_z)=s(64,80)$, $s\in\{1,1.25,1.5\}$, $h\in\{0.25,0.20,0.16\}$" |
| P161 (R3, primary) | box | `TECHNICAL_REPORT.md:375` (§4.2): "Finite box $L_\rho\in\{52,64,80\}$, $L_z\in\{60,80\}$" | `CLAIMS_REGISTER.md:677` (B6D-29), as above ($L_\rho=96$; $L_z=100,120$) |
| P064 (R2, secondary) | ω / X1 | `MODEL_ASSUMPTIONS_AND_NEUTRALITY.md:100`: "**X1** existence ESTABLISHED under the ansatz for $\tilde\omega\in[0.22,0.95]$" | `TECHNICAL_REPORT.md:65` (§3.2): "X1 numerical at sampled points" |
| P195, P196 (R2, secondary) | point counts | `MODEL_ASSUMPTIONS_AND_NEUTRALITY.md:132`: "The Minkowski embedding and the Poisson sprinkling procedure are **supplied**" | `TECHNICAL_REPORT.md:600` (§6.1): "fixed point counts, not Poisson counts, in all three tests"; `CLAIMS_REGISTER.md:702` (E2S-09): "fixed point counts rather than Poisson counts (all tests)" |

Locators: before revision r1, 17 non-CONFLICT rows had wrong locators (review finding F1; deviation D5). They are corrected now, and all six CONFLICT locators above were already correct and are unchanged.

What this means: the §4.2 register, which §7.10 says applies to the B6d negative results, does not describe the stage-2d grids or its use of both exterior conditions. Stage-2d results (B6D-29 … B6D-37) must be read with their own register scope cells. Post hoc, and outside the frozen 61-statement inventory and the tally (review finding F2): the same holds for stage 2c. §4.2's editorial line (`TECHNICAL_REPORT.md:368`) stops at `stage2b/`. Stage 2c re-scores under both exterior conditions (`CLAIMS_REGISTER.md:670`, B6D-22) and ran a partial joint ladder that includes the grid `S125_H20` (by name $s=1.25$, $h=0.20$; `CLAIMS_REGISTER.md:673`, :675, B6D-25, B6D-27). B6c also has the unscored grid `G_r40` (`CLAIMS_REGISTER.md:528`, B6C-03); the register does not state its $L_\rho$, which by name would be 40. So B6D-21 … B6D-28 are to be read with their own scope cells too. This is not a pre-registered CONFLICT, and it does not change the tally. Draft §2.7, row U2-14. The neutrality standard's historical rows for Phase A and E2 are stronger or different from the later audited statements. None of these sections is edited here. The conflicts are left for a correction task that owns §4.2, §7.10 and the neutrality standard.

## 4. Deviations (dated 2026-12-22, after sealing)

- **D1.** First audit run: exit 1, because my register parser split B4K-26 at a `|` inside LaTeX. I fixed the parser to search for the Kind cell (as `check_r23.py` does). No rule, key or inventory item changed. All quotes had been found on the first run.
- **D2.** `data/lab/d2_report/section2-t1222-d60bf4/` had to be created before the log redirect. This was operational only.
- **D3.** Negative control NC04 (dropped conflict) was first **not** rejected, because P153 is also named in §2.5. I tightened checker rule C: each CONFLICT must appear on a line that says CONFLICT and carries both locators verbatim. This is stricter than PREREG §7's wording ("appears in the draft"). The tightened rule then showed that the draft's P161 unit lacked its register locator, and I added it. Final run: all 15 controls rejected, unmodified draft accepted.
- **D4.** R3 reports only the first family that fails for a pair. For P161 the CSV reason names $L_\rho$ only. $L_z$ = 100 and 120 are also outside the §4.2 set; the draft and this report say so.

- **D5 (revision r1, 2026-12-22; review finding F1).** `locate()` searched the whole file and returned the first match. For REG:B6D-09 (statement B7) this gave the B6C-02 row (`CLAIMS_REGISTER.md:527`) instead of `:634`. For §7.10 (statement G5) it gave §4.18 (`TECHNICAL_REPORT.md:561`) instead of `:762`. That put wrong locators in 17 rows (P072, P081, P089, P096, P102, P107, P112–P115, P200, P206, P211, P215, P219–P221). `locate()` now searches only the declared source: the `| <ID> |` row for `REG:`, and the `### <sec> ` block up to the next heading for `S<sec>`/`NS:<sec>`. The audit fails if a quote is absent there. Every one of the 61 quotes occurs exactly once in its block. A diff of the CSVs shows only those 17 locator cells changed. Verdicts, the tally and the six CONFLICT rows are identical, and the rerun is byte-deterministic. `statements.json` and PREREG are not changed, and their seals still verify. One operational failure: the first r1 run crashed with a `TypeError` (call site not yet updated) before any output was written.
- **D6 (revision r1, 2026-12-22; review finding F3).** I tightened the checker beyond PREREG §7:
  - Rule R now rejects any `[reg: …]` bracket that does not fully match the strict tag.
  - Rule A now rejects attribution rows for non-`MODEL_ASSUMPTION` IDs, Kind or Status cells that differ from the register, and classes that differ from `statements.json`.
  - New rule Q requires each CSV locator to name a line that holds its quote, and that line must be the cited register row or lie inside the cited section. Rule Q rejects the pre-r1 CSV with 17 failures, exactly the F1 rows.
  - `run_negative_controls.py` now recomputes `SHA256SUMS.txt` for data mutations, so NC05 and NC11 isolate rule A; only NC13 keeps the stale hash. NC11 is now a true row deletion, as PREREG names it.
  - I added controls NC16 (malformed tag, the reviewer's CTRL1), NC17 (extra non-MA row with updated hash, CTRL2), NC18 and NC19 (the two F1 mislocations), and NC20 (wrong Status in the CSV).
  - Result: all 20 controls are rejected, each with only its expected rule, and the unmodified draft is accepted.
- **D7 (revision r1, 2026-12-22; findings F2, F4, F5, F6).** Draft changes:
  - The stage-2c/`G_r40` post-hoc unit (U2-14) was added, and U2-12 now says the same reading holds for stage 2c.
  - The CL3 register-gap row is relabelled `NUMERICAL_OBSERVATION` (it is a register-inventory fact). It now names both the DERIVATION premises (C1A-08, C1A-12, C1A-13) and the NUMERICAL_OBSERVATION tested variants (C1A-09, C1A-33, B6-07, B6-23).
  - §2.1 now excludes pipeline/synthetic controls and general finite-matrix theorems from the five classes (B4S-36/38, B4K-01/02/22, J1R-17).
  - The C1A-08 unit quotes the formula, with $1/(1-\alpha_b)$ in the correction term.
  - The limit on indirect CL1-register comparison is stated in §2.7 (F5).
  - Scope (N3) rows were added for CL3 and CL4, and the methodological nature of N3 is stated in §2.1 and U2-2 (F6).

## 5. Checks run

- `check_section2.py`: RESULT: PASS (0 failures). `run_negative_controls.py`: PASS (all 20 controls rejected, unmodified accepted; r1).
- `check_r23.py`: PASS. `check_section9.py`: PASS (unchanged by this task).
- `make verify`: SUMMARY: 30 passed, 0 failed. `make stage0-verify`: VERIFIED OK at both optimization levels. `make replay-check`: see the task's structured result.

## 6. Limits and N3

The verdicts depend on the frozen tokenisation, which is a judgement made with the sections already read (PREREG §0). NOT-COMPARABLE is not agreement. The four CL1 registers (§3.2, §3.20, §4.2, §4.17) carry disjoint study scopes in the inventory, so R1 makes every direct pair among them NOT-COMPARABLE. On field content, $\sigma(\infty)=1$ and the flat background they were compared only indirectly, each against the union-scoped REG:B4S-42 and §7.10 (review finding F5). The pre-registered inventory also omitted stage 2c and `G_r40` (§3, post-hoc note). The audit covers 61 statements, not every sentence of the report. Model-specific results and failures say nothing about the foundational Dynamic-Space Hypothesis.

## 7. Revision r1: response to the cross-provider review

| Finding | Severity | Response |
|---|---|---|
| F1 locators | major | Fixed (D5). Only the 17 named rows changed; no verdict changed. Rule Q plus NC18/NC19 now guard against recurrence. |
| F2 stage 2c / `G_r40` | minor | Accepted. Post-hoc note added (§3, draft U2-14), kept outside the pre-registered tally; `statements.json` stays frozen. |
| F3 checker fails open | minor | Fixed (D6). NC16/NC17 reproduce the reviewer's CTRL1/CTRL2 and are rejected; `keep_sha` is now effective. |
| F4 labels and wording | minor | Fixed (D7). |
| F5 indirect CL1 comparison | minor | Disclosed (§6, draft §2.7). No re-tokenisation, since that would amend the sealed inventory after the results were seen. |
| F6 N3 label and scope rows | suggestion | Adopted (D7). |
