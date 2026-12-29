# Pre-review defects ledger r2 — propagation audit of the 12-28 cross-provider findings (task t1228-1494b9)

**MODEL_ASSUMPTION — scope (N3).** Every statement below concerns draft text, provenance and one archived finite-time radial run (A–B `TEST 2`: one soliton at $\tilde\omega=0.47403$, one +5% spherically symmetric perturbation, radially reduced evolution to $t=160$). Nothing here concerns the stability of M-FLS solitons in general, any other model class or the foundational hypothesis. No draft, register, checker, snapshot, value map or earlier record was edited. No register status changes and no owner decision is resolved. This ledger is additive to the 12-27 ledger (`research/track-d/prereview-defects-t1227-9a6c4f/`) and is not release clearance.

**Command R** (all NUMERICAL_OBSERVATION items below; run from the repository root):
`LR_TEX=$LAB_SCRATCH/lr_src/x/text-aug19final.tex sh sim/lab/prereview_defects_r2-t1228-1494b9/run_all.sh`.
Outputs go to `data/lab/prereview_defects_r2-t1228-1494b9/`. `LR_TEX` is the TeX of the arXiv e-print of 1010.0030v1. It was fetched again in the r1 session:
- `mkdir -p "$LAB_SCRATCH/lr_src/x"`
- `curl -sS -m 30 -L -o "$LAB_SCRATCH/lr_src/eprint" https://arxiv.org/e-print/1010.0030v1`
- `tar -xzf "$LAB_SCRATCH/lr_src/eprint" -C "$LAB_SCRATCH/lr_src/x"`

The gzip-tar SHA-256 is `b724018c…9952` and the TeX SHA-256 is `7cd16d12…e7fe744`, both identical to r0. The e-print is not committed. Since r1, `run_all.sh` refuses to run without an existing `LR_TEX` (exit 3), and it writes nothing in that case.

**Revision 1.** This report is revised in response to cross-provider review findings R0-F1 to R0-F5. The rule additions are in the dated, sealed `PREREG_ADDENDUM_R1.md` (SHA-256 `314116d6…59a2`, sealed 13:02:03Z, before any r1 script edit). The changes:
- R0-F1: the d3_r6 pre-hash pin was added to the probe (§5).
- R0-F3: ART:39 now has a zero-net-word correction, and the 5000/5000 baseline word count is recorded (§5).
- R0-F4: the CR:446 anchor is restored (§4).
- R0-F5: R-EXPL now fails closed (§7).
- R0-F2: the §6 arithmetic is corrected.

All r1 outputs were regenerated with Command R and were byte-identical across two full runs.

## 1. Preregistration and procedure
**DERIVATION — ordering.** `PREREG.md` was sealed at 2026-12-28T12:26:17Z (SHA-256 `2857a9df…ac38`, `PREREG.sha256.txt`) before any file existed under `sim/lab/prereview_defects_r2-t1228-1494b9/` or `data/lab/prereview_defects_r2-t1228-1494b9/`. Before sealing, the inputs were read and grepped for orientation, as PREREG states. After the r0 collection, the rules were amended once, by the dated and separately sealed `PREREG_ADDENDUM_R1.md`. It adds the d3_r6 pin check and the fail-closed R-EXPL rule, and changes no Q3/Q5/Q7/Q8 rule. In r0, two disclosed implementation fixes after the seal changed no rule:
- `rederive.py` first counted the `\newcommand{\be}` macro definitions as equations. The count now starts at `\begin{document}`.
- `probe.py` now replaces the random mktemp directory names in failure lines with `<mktemp>/`, so that two runs give byte-identical files.
A shell here-document was refused by the sandbox once, and no file resulted.

**DERIVATION — task wording versus records.** The task calls the range defect "B2-12 range wording". In t1228-a581a6 (`sentence_verdicts.csv`, line 91 ordinal 3), the range defect is attached to **B2-13** and the article sentence 91.3. B2-12 is the slope-column claim. Both IDs are locator triggers (PREREG Q3). Every B2-12 location makes no range statement and is therefore NOT-APPLICABLE for F-RANGE.

## 2. Independent B1 re-derivation (`rederive.py`; no t1228-a581a6 script was read, imported or run)
**NUMERICAL_OBSERVATION (R, `b1_samples.csv`).** $d(t)=100\,|Q_{<20}(t)/Q_{<20}(0)-1|$ over the nine archived samples of `data/lab/b1/original.txt`:

| t | 0 | 20 | 40 | 60 | 80 | 100 | 120 | 140 | 160 |
|---|---|---|---|---|---|---|---|---|---|
| $Q(r<20)$ | 69.5861 | 69.5861 | 69.5828 | 69.5825 | 69.5832 | 69.5836 | 69.5836 | 69.5838 | 69.5842 |
| $d$ (%) | 0 | 0 | 0.0047423 | **0.0051734** | 0.0041675 | 0.0035927 | 0.0035927 | 0.0033053 | 0.0027304 |
| $d<0.003$ | yes | yes | no | no | no | no | no | no | yes |

- **Sampled times satisfying the strict 0.003% bound: $t=0$, $20$ and $160$.** That is 3 of 9, or 2 of the 8 with $t>0$. The bound fails at six sample times, $t=40$ to $140$.
- **Maximum excursion: 0.00517345% at $t=60$.**
- These values match the archived t1228-a581a6 `b1_excursion.csv` to its printed precision: 0.004742326…, 0.005173447…, 0.002730430…. They also match the drafts' printed 0.00517% and 0.00273%. No disagreement.

**NUMERICAL_OBSERVATION (R, `b1_dense.csv`, `timeseries.csv`, 641 rows per case, $\Delta t=0.25$).**
- In the baseline case, 182 sampled times with $t>0$ are below the bound. The excursion is at or above 0.003% from $t=32$ to $t=146.25$.
- The maximum is 0.0051389723% at $t=46.25$, and the endpoint value is 0.0026792040%. Both match `summary.csv` (`q_max_abs_pct` 0.005138972…, `q_endpoint_pct` −0.002679…).
- In every one of the 7 perturbed cases, 181 to 196 sampled times with $t>0$ are below the bound. The largest endpoint value is 0.0026921% (coarse), and the smallest maximum is 0.0051272% (fine).
- The unperturbed `zero` control stays below the bound throughout, with a maximum of $1.33\times10^{-7}$%.
- **DERIVATION.** Neither maximum is a continuous-time supremum. Both are maxima over samples.

**DERIVATION — the historical bound.** `docs/Faza_A_B…E7.md:212` states the bound as "očuvanim nabojem jezgra $Q(r<20)=69.584$ (promena $<0.003\%$)" ("preserved core charge 69.584, change below 0.003%"), which attaches it to the final value. So "holds at the endpoint, fails for the maximum" is supported. "Holds **only** at the endpoint/final time" is contradicted, because $t=20$ (and trivially $t=0$) also satisfies it in the archive, and so do 181 or more dense times in every perturbed control.

## 3. Other re-derivations
**NUMERICAL_OBSERVATION (R, `range_minima.csv`).** The minimum valid $\tilde\omega$ in `b2_lowp.csv` is 0.002636893336 (31/31 rows valid). In `b2_subnormal.csv` it is 0.002536446485 (18/18 valid). These match the drafts' 0.002636893336 and 0.0025364.

**DERIVATION — range source text.** `Faza_A_B…:200` reads "dobijena su rešenja kroz ceo opseg unutrašnjih frekvencija $\tilde\omega\in[0.22,0.95]$", i.e. solutions obtained "throughout the whole range of internal frequencies [0.22, 0.95]". `:56` claims solitons "za sve $\tilde\omega\in(0,1)$" (for all of (0,1)). The source therefore never states that no solution exists below 0.22. A lower endpoint is one reading of `:200`, and `:56` contradicts it.

**ESTABLISHED (retrieved this session; R, `lr_check.txt`).** A. Levin and V. Rubakov, "Q-balls with scalar charges", Mod. Phys. Lett. A 26 (2011) 409–413, arXiv:1010.0030 (v1 TeX, title "Q-balls with scalar charge."). The equations are located by TeX label and by counting numbered environments from `\begin{document}`:
- Eq. (8) [label `4+`]: $R=\sqrt Q/(\sqrt2\phi_1)$.
- Eq. (9) [label `11`]: $E=2\sqrt2\pi\phi_1\sqrt Q$.
- Eq. (10) [label `12`]: $C=\phi_1R=\sqrt{Q/2}$.
- TeX line 218: "(8), (9), (10) are exact in the large-$Q$ limit".

**DERIVATION** (premises Eqs. (9), (10)): $E/C=2\sqrt2\pi\phi_1\sqrt Q/\sqrt{Q/2}=4\pi\phi_1$, i.e. $E=4\pi\phi_1C$, in the large-$Q$ limit only. This independently confirms the t1228-20156b premise. It says nothing about whether the exact all-$Q$ identity has been published; that remains **unknown whether novel** (OPEN_QUESTION, as in t1228-20156b).

## 4. Locations and verdicts (`locations.csv`, `verdicts.csv`; anchors machine-checked verbatim)
**NUMERICAL_OBSERVATION (R).** The sealed triggers give 73 (line, family) locations: TR 28, CR 41, ART 3, S2 1, S1 0, S9 0. Verdicts: ERROR-FOUND 4, NEEDS-REWORDING 9, HOLDS-AS-WORDED 17, NOT-APPLICABLE 43. The S1, S2 and S9 drafts contain no location carrying any of the three defects: S2:74 is a NOT-APPLICABLE match on $[0.22,0.95]$, and S1 and S9 have no matches. Non-NA rows (DERIVATION, premises = §2–§3 and PREREG Q5):

| Location | Family | Verdict | Verbatim anchor | Basis / t1228 comparison |
|---|---|---|---|---|
| TR:92 | B1 | **ERROR-FOUND** | `holds only at the endpoint` | bound holds at t=0, 20, 160. Not in either t1228 record (new) |
| TR:743 | B1 | **ERROR-FOUND** | `holds only at the endpoint, also under every perturbed control` | t=20 archived, plus ≥181 dense times in each control. New |
| CR:446 (**register claim cell B1-05**) | B1 | **ERROR-FOUND** | `holds only at the endpoint` (r1: r0's anchor was truncated, R0-F4) | The clause "holds only at the endpoint" is contradicted. All other numbers in the cell hold (0.00517%; t=40 and t=60 exceed; 0.005139% at t=46.25). t1228-a581a6 gave B1-05 CONFIRMED-WITH-QUALIFICATION, "Endpoint exclusivity contradicted", at claim level, without a sentence verdict on the cell. Re-derived here |
| ART:57 | B1 | **ERROR-FOUND** | `holds only at the final time` | agrees with t1228-a581a6 57.2, re-derived |
| TR:80, 91, 93, 215, 806, 860; CR:445, 460 | B1 | HOLDS-AS-WORDED | see `verdicts.csv` | endpoint 0.00273/−0.002679; "six of the nine" (TR:215) exact; B1-19 bounds hold in all 7 perturbed cases; margin 0.00217 |
| TR:110 | RANGE | **NEEDS-REWORDING** | `Negative result against the historical range: there is no lower endpoint` | credits `:200` with an endpoint. New |
| TR:809 | RANGE | **NEEDS-REWORDING** | `Historical slope column and lower endpoint refuted` | same. New |
| ART:91 | RANGE | **NEEDS-REWORDING** | `A supposed lower end of the family of lumps does not exist where it was reported` | agrees with t1228-a581a6 91.3, re-derived |
| TR:216, 747; CR:429, 473, 799 | RANGE | HOLDS-AS-WORDED | see CSV | computed continuation only, or explicitly "read as an endpoint" |
| TR:499 (C1A-02) | EXPL | **NEEDS-REWORDING** | `whether the explicit statement for massless FLS Q-balls has appeared before is unknown` | large-$Q$ case is implied by LR (9)–(10). New |
| TR:534 (C1A-21) | EXPL | **NEEDS-REWORDING** | `has the explicit relation (scalar charge times asymptotic value equals energy) …` | same. New |
| TR:1125 | EXPL | **NEEDS-REWORDING** | `Whether the explicit relation for massless-hair FLS Q-balls has been published` | agrees with t1228-20156b, re-derived |
| CR:505 (cell C1A-02) | EXPL | **NEEDS-REWORDING** | `Whether the explicit statement for massless FLS Q-balls has appeared before is unknown.` | New |
| CR:524 (cell C1A-21) | EXPL | **NEEDS-REWORDING** | `has the explicit relation (…) … been published?` | New |
| ART:39 (C1A-21 sentence) | EXPL | **NEEDS-REWORDING** | `Whether the explicit statement for this kind of Q-ball has appeared in print before is an open question` | t1228-20156b judged only the C1N-01 sentence (HOLDS, which also holds here) and flagged this sentence as optional. Agrees |
| TR:532, 719; CR:721, 1022 | EXPL | HOLDS-AS-WORDED | see CSV | already "exact … outside the large-$Q$ estimate" or "specific M-FLS identity". t1228-20156b agrees on 532 and 719 |

**DERIVATION — internal inconsistency.** TR:215 (six of nine samples exceed the bound) implies three samples satisfy it. This contradicts TR:92 and TR:743 in the same report.

**OPEN_QUESTION (noted, outside the three defects).** TR:534 also says "a forward-citation search is the next step". t1228-20156b has since done that search, so the sentence may be stale. This ledger does not adjudicate it.

## 5. Tested blockers (`blockers.csv`, `probe_baseline.txt`)
**NUMERICAL_OBSERVATION (R).** All 13 NEEDS-REWORDING/ERROR-FOUND locations were probed on a scratch copy. Each copy was restored with SHA-256 equality, and two probe runs gave byte-identical `blockers.csv`. Baseline exits: check_register exits 1 at baseline (5 pre-existing review-record mapping problems), as do check_section1, check_section2, check_r31, check_r32 and article run_controls (C33, OD-011). check_applied_d1r25, line_diff_foundfix, line_diff_s1s2fix, check_foundation_current, check_section9, check_article, the b2b1 pin stage and (r1) the d3_r6 pre-hash pin stage exit 0. There are 13 open ODs (OD-005 to OD-017). Governing OD = an open OD whose text contains a check's mechanism key (PREREG Q6; ADDENDUM A1 for the d3_r6 keys `d3_r6_c1n04fix`, `t1228-9fb17b`). Totals over 13 locations × 14 checks = 182 rows: 26 LIVE-BLOCK, 20 ADDS-FAILURE, 136 NOT-TRIGGERED.

| Locations | LIVE-BLOCK (baseline 0 → fail) | ADDS-FAILURE (already failing) | Governing open OD |
|---|---|---|---|
| TR:92, 110, 499, 534, 743, 809, 1125 | `foundfix-t1224-90a972/line_diff.py` ("LINE_DIFF: FAIL"); `d1_r25…/check_applied.py` ("technical report differs from its pre-task state") | check_r31 (C1), check_r32 (R4) | line_diff: **OD-016**. check_applied: keyword match **OD-017** ("D1 r25" in its `blocks`). OD-017's question is about register cells, so this match is weak. check_r31/r32: none |
| CR:446 (B1-05), CR:505 (C1A-02), CR:524 (C1A-21) | **b2b1 pin stage** (`input_hashes_start.txt` cmp of t1228-a581a6); **d3_r6 pre-hash pin stage** (r1; "pre register hash mismatch", `reproduce.sh:39`, would `exit 4`) | check_register R14 ("Claim/Kind/Scope/Source differ from the r4 snapshot") | b2b1 pin: **none (no governing open OD)**. d3_r6 pin: **none (no governing open OD)**. R14 row snapshot: **OD-017** (its question names the row-snapshot checks R14/R17/R19/R23/R32 that "freeze every existing Claim/Kind/Scope/Source cell", though it asks only about four B4K cells) |
| ART:39, ART:57, ART:91 | **b2b1 pin stage**; **d3_r6 pre-hash pin stage** (r1; "pre article hash mismatch", `reproduce.sh:38`, would `exit 4`) | run_controls: control-copy word-count lines only (see note) | b2b1 pin and d3_r6 pin: **none (no governing open OD)** |

**NUMERICAL_OBSERVATION (R, `art39_wordcount.txt`; review R0-F3).** The committed `check_article.py` gives these body word counts:
- Baseline: **exactly 5000**, the ceiling of its [3000, 5000] range (exit 0). So any net-positive-word edit to the article fails `check_article.py`, whatever its content.
- r1 ART:39 correction (`Whether the exact all-charge statement for these Q-balls`, 9 → 8 words): 4999 (exit 0).
- r0 correction (+11 words): 5011 (exit 1).

**DERIVATION.** r0's check_article LIVE-BLOCK on ART:39 measured the word cap, not the wording fix. The keyword match to OD-011 that followed from it was spurious (OD-011 concerns control C33). With the r1 wording, check_article is NOT-TRIGGERED. The ART:57 and ART:91 corrections shorten the article (−1 and −6 words), and they do not trigger it either.

**DERIVATION — notes.**
- The article run_controls ADDS-FAILURE rows come from the corrupted control copies inheriting the edited text. Their changed word-count output lines are not a block on the edit.
- The b2b1 pin stage was run verbatim from the committed `reproduce.sh` up to its input-hash `cmp`, not as the full solver run (PREREG Q6, disclosed).
- The d3_r6 pin stage was likewise run verbatim. It covers the top of `sim/lab/d3_r6_c1n04fix-t1228-9fb17b/reproduce.sh` through `PRE_REG=` (lines 1–14) and its step 3 (lines 27–40: pre/post copies, `apply_edits.py … revert`, the `PRE_ART`/`PRE_REG` comparisons). Steps 1–2 (derivations, g++ compile, C3 run) and 4–5 were excluded (ADDENDUM A1, disclosed).
  - At baseline the working tree is in the d3_r6 "applied" state. The revert reproduces both pre-state hashes, so the stage exits 0.
  - Any further change to the article or register bytes outside the d3_r6 edits makes the reconstructed pre-state hash differ.
- **Every article and register location is LIVE-BLOCKed by two committed hash pins, t1228-a581a6 and t1228-9fb17b, and no open OD governs either.** Resolving one of them alone would leave all six corrections still failing the other. r0 named only the t1228-a581a6 pin. That was an omission found by the cross-provider review (R0-F1), and it is corrected here.
- **Disclosed completeness scan (ADDENDUM A1; not exhaustive).** Under `sim/lab/`, only `d3_r6_c1n04fix-t1228-9fb17b/reproduce.sh` hard-codes a SHA-256 of the article or register, in either its current or its d3_r6 pre-state. This scan used a Grep for the hex prefixes `409aa61a|602c821b|fd8d9564|e17a90bc`, plus the `*.sh` files that name either file. The other `*.sh` files found (`b4s/reexec_t1220-b1229c/frozen_manifest.sh`, `d1_r24…/existing_checkers.sh`, `d2_r31…/historical_checks.sh`, `d2_report/r20_c1a_s4/isolated_verify.sh`) write manifests or compare pinned historical copies. They were not added to the probe. Pins stored in other forms were not searched exhaustively.

## 6. Persistence delta against the 12-27 ledger (`persistence_1227.csv`)
**NUMERICAL_OBSERVATION (R).** The 12-27 P6 rule was applied unchanged to all 50 items: **0 changed persistence status**. In r1, **25** items are touched under rule (b). All 25 are OD-016 items sharing OD-016 with a today LIVE-BLOCK: 23 PRESENT, R17-LOC106 ABSENT (as on 12-27) and OD016-RESTATE NOT-STRING-CHECKABLE.
- C33 (OD-011) is PRESENT and **no longer touched**.
- In r0 there were 26 touched items: these 25 OD-016 items plus C33. C33's r0 touch came only from the spurious OD-011 match of the +11-word ART:39 probe (§5). r0's text "24 OD-016 items" was an arithmetic slip (R0-F2); the r0 file itself had 25.
- The two pins added in r1 have no governing OD, so they touch no 12-27 item.

No item is touched under rule (a), because no 12-27 item shares a line with a today location. **DERIVATION:** none of the three defects found today was in the 12-27 ledger. The 13 defective locations are therefore additions to the disclosed defect list.

## 7. Controls and integrity
**NUMERICAL_OBSERVATION (R, `controls.log`).**
- NC-B1 PASS: mutating $t=20$ to 69.5821 drops the $t>0$ count from 2 to 1, and the exclusivity verdict flips from ERROR-FOUND to HOLDS-AS-WORDED.
- NC-LOC PASS: a sentence planted in a scratch copy of S1 is found under F-B1 and F-EXPL.
- NC-HASH PASS.
- PC PASS: two locator runs gave the same 73 locations.
- **NC-LR PASS** (r1, review R0-F5): `rederive.py` must fail closed, and it does.
  - With a scratch copy of the TeX whose "are exact in the large-$Q$ limit" sentence is removed, it exits 1 and writes no `lr_check.txt`.
  - With a missing `--lr-tex` path, it exits 1 and writes nothing.
  - With the genuine TeX, it exits 0.
  - `run_all.sh` without `LR_TEX` exits 3 and leaves the committed `lr_check.txt` unchanged (SHA-256 compared).
- In r1, every committed output file in `data/lab/prereview_defects_r2-t1228-1494b9/` matched byte for byte across two full runs of Command R.
- Against r0, only these outputs changed: `verdicts.csv` (CR:446 anchor; ART:39 correction text), `blockers.csv` and `probe_baseline.txt` (d3_r6 pin rows; ART:39 check_article now NOT-TRIGGERED), `persistence_1227.csv` (C33 touched b → no) and `controls.log` (NC-LR). `art39_wordcount.txt` is new. `b1_samples.csv`, `b1_dense.csv`, `range_minima.csv`, `lr_check.txt` and `locations.csv` are unchanged.
- `input_hashes_start.txt` = `input_hashes_end.txt`, covering drafts, register, B1 data and the OD register. The draft and register SHA-256 values equal the PREREG Q9 seal values.

**NUMERICAL_OBSERVATION (`repo_checks.txt`; commands `make verify`, `make replay-check`, `make stage0-verify`, run in r1 in a clean rsync copy of the r1 tree under `$LAB_SCRATCH/repo`).**
- `make verify`: SUMMARY: 30 passed, 0 failed.
- `make replay-check`: 82 passed, 0 failed; 11/11 boundary controls; the self-test failure control exited 1 as required.
- stage0-verify: VERIFIED OK, both optimization levels.
All three exited 0.

## 8. Model-assumptions register (neutrality §3; assessed, not introduced)
| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Two continuous fields $(\sigma,\psi)$, U(1) | `IMPOSED` | `Faza_A_B…:52–55` |
| Mathematical model | Flat-space M-FLS, massless $\sigma$ | `IMPOSED` | standard §4.1 |
| Discretization | Radial finite-volume, $dr=0.05$ (archive); dense series at $\Delta t=0.25$ | `COMPUTATIONAL` | `sim/e7_radial.cpp`; `timeseries.csv` |
| Regulator / cutoff | Core observable $r<20$, $r_{\max}=80$ | `COMPUTATIONAL` | `:212` |
| Boundary conditions | First-order absorbing outer boundary (fixed-boundary control) | `COMPUTATIONAL` | `summary.csv` |
| Other numerical choices | Double precision; printed 4-decimal archive samples | `COMPUTATIONAL` | `original.txt` |
| Excitation ladder | X0 radial ansatz · X3 one finite-time symmetry-preserving test only · X4, X5 not established | mixed | standard §4.1 |
| Geometric facets | 3+1 and flat background imposed; nothing derived here | `IMPOSED` | — |
| Result type | Text and provenance audit of statements about one finite-time run | — | this report |
| Scope sentence (N3) | "These verdicts hold for the wording of the listed draft lines, judged against nine archived samples and eight regenerated series of one radial run to $t=160$, the historical text and one retrieved paper. They imply nothing about the stability of M-FLS solitons in general or about the foundational hypothesis." | | |

## 9. What remains (OPEN_QUESTION)
1. All 13 corrections await owner action:
   - TR edits: OD-016 (line_diff), plus the D1 r25 pre-task hash.
   - Register cells: OD-017 mechanism, **plus** two hash pins with no OD: t1228-a581a6 (`b2b1_xverify…/reproduce.sh` input-hash cmp) and t1228-9fb17b (`d3_r6_c1n04fix…/reproduce.sh:38–39` pre-state reconstruction).
   - Article edits: the same two hash pins, t1228-a581a6 and t1228-9fb17b, neither governed by an OD. The article sits at exactly 5000/5000 words, so any correction must not add net words, or it also fails `check_article.py`.
   - Whether other pins exist in forms the r1 scan did not search remains open (§5).
2. Whether the exact all-$Q$ identity has been published remains unknown whether novel.
3. This snapshot has no Git history. Seal-before-script ordering rests on the PREREG timestamp and the directory listing at seal time (`PREREG.sha256.txt`).
