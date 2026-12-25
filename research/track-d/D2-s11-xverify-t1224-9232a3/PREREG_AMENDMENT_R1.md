# Preregistration Amendment r1 — Operational Rules for OD Dependencies, Premise (A1), `STALE-OPEN` Authority/Dating, and `MISSING-PREMISE` Severity Calibration (`t1224-9232a3`)

- **Task ID:** `t1224-9232a3` (Track D, Revision 1)
- **Original sealed preregistration (unmodified):** `research/track-d/D2-s11-xverify-t1224-9232a3/PREREG.md` (SHA-256 `da2647014cda3d087f32a95d9c9de3e9ec2b8920ad437899fc03ef999f5d0077`, verified in `PREREG.sha256.txt`)
- **Amendment UTC timestamp:** `2026-12-25T07:21:14Z` (exact SHA-256 digest sealed immediately to `PREREG_AMENDMENT_R1.sha256.txt`)
- **Governance basis:** `PREREG.md` §8 Failure Criterion 3 and `.lab/TASK.json` Failure Criterion 3 permit post-seal rule clarifications only via a separately hashed, dated amendment that explicitly discloses what was seen prior to writing the amendment.
- **Trigger:** Cross-provider review `.lab/REVIEW.json` (verdict: `revise`, findings `R1`–`R7`).

---

## 1. Complete Disclosure of Material Seen Prior to This Amendment

`[MODEL_ASSUMPTION]` This amendment is written **post-seal** during Revision 1 of task `t1224-9232a3`. Prior to writing and sealing this file, the author had inspected:
1. All pre-seal items listed in `PREREG.md` §2.2.
2. The complete body of Section 11 (`publication/2026-12/TECHNICAL_REPORT.md:1043–1154`) and §7.7 (`:733–739`), `publication/2026-12/CLAIMS_REGISTER.md` (all 297 claim rows and dated per-entry notes through D1 r21), `publication/2026-12/REFERENCES.md`, `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md:107`, and `docs/research/OWNER_DECISIONS.md` (`OD-001`–`OD-015`).
3. All primary records cited in `data/lab/d2_s11_xverify-t1224-9232a3/primary_trace.csv` (including `B4k` `xp-verify/REPORT.md`, `xp-verify-step5/REPORT.md`, `xp_verify_step3c/verdicts.csv`, `B6d` `REPORT_STAGE2.md`, `xverify-stage2b/VERIFICATION.md`, `xverify-stage2cd-t1217-ccc35d/VERIFICATION.md`, `B6c/REPORT.md`, `B6/xverify/VERIFICATION.md`, and `D2_R12_REPORT.md`).
4. All Revision 0 audit artifacts in `research/track-d/D2-s11-xverify-t1224-9232a3/`, `data/lab/d2_s11_xverify-t1224-9232a3/`, and `sim/lab/d2_s11_xverify-t1224-9232a3/`, plus `.lab/PREVIOUS_RESULT.json` and `.lab/REVIEW.json` (findings `R1`–`R7`).

Because this amendment is post-seal, the Revision 1 re-adjudication of all 71 units is explicitly recorded as **non-blind with respect to the r0 audit and review findings**, while applying uniform operational rules mechanically across all 71 units. The original pre-seal `PREREG.md`, `PREREG.sha256.txt`, and the 16-item blind controls (`controls_deck.tsv`, `controls_key.csv`, `controls_key.sha256.txt`, `controls_blind_grades.tsv`, `controls_blind_grades.sha256.txt`, `controls.log`) remain unmodified.

---

## 2. Unchanged Elements of `PREREG.md`

- The heading-delimited extraction grammar (`PREREG.md` §§3–4, yielding 71 units `U001`–`U071`).
- The closed 7-label verdict vocabulary (`OVERSTATED`, `STALE-OPEN`, `TAG-MISMATCH`, `MISSING-PREMISE`, `LOCATOR-DRIFT`, `AMBIGUOUS`, `FAITHFUL`) and deterministic priority order (1–7).
- The procedural authority boundary (`PREREG.md` §1): live `publication/2026-12/CLAIMS_REGISTER.md` with its dated per-entry notes is the sole authority for `Kind` and `Status`; primary records are the authority for content; this audit adjudicates neither, changes no register cell or draft line, resolves no owner decision, and makes no physics or foundational-hypothesis claim (N3).

---

## 3. Operational Clarification Rules (Uniformly Applied Across All 71 Units)

### Rule A1 — Owner-Decision (`OD-005`–`OD-015`) Disclosure (Addresses Review Finding `R2`)

`[MODEL_ASSUMPTION]` Consistent with Section 11's preamble (`TECHNICAL_REPORT.md:1048`: *"where an entry's wording depends on one, it is cited and not resolved here"*) and `docs/research/OWNER_DECISIONS.md`:
1. **Wording-level OD dependency (mandatory disclosure):** A unit is faulted as `MISSING-PREMISE` (`major`) for omitting an open owner decision `OD-005`–`OD-015` **if and only if** the unit's own substantive statement or wording depends on that decision — specifically:
   - (a) the cited register entry's own Claim cell or per-entry governing note names `OD-xxx` as the subject of the open question or as governing the wording of a verdict/count asserted in the unit (e.g., `B4K-18`/`OD-005`, `B6D-28`/`OD-006`, or any unit reporting `B4K-03`/`04`/`06`/`09`/`12` dual-tolerance counts without disclosing both readings/`OD-005`); **or**
   - (b) the unit asserts a review-status, reproduction-status, or post-cutoff-resumption claim whose truth or wording requires resolving `OD-xxx`. (Presenting an open `OD-xxx` as already resolved remains `OVERSTATED`.)
2. **Background status-level / governance OD dependency (exempt from per-bullet repetition):** Merely citing a `[reg: ID; KIND; STATUS]` tag whose live `CLAIMS_REGISTER.md` `Status` (`UNREVIEWED` or `REVIEWED-SAME-PROVIDER`) is currently unpromoted pending `OD-006`, `OD-007`, or `OD-010` — or describing a `B6D` or parked item without asserting a §10 reproduction-status or post-12-21 resumption claim governed by `OD-013`/`OD-014`/`OD-015` — does **not** require repeating that background `OD-xxx` in every bullet, provided the `[reg: ...]` tag faithfully copies the live `Status` cell and does not contradict the live D1 r2 status rule.
3. **Traceability:** `primary_trace.csv` records every OD link explicitly prefixed as `wording-level:` or `background-status:` / `background-governance:` so every unit's OD classification is auditable.

### Rule A2 — Background-Regularity Premise `(A1)` Disclosure (Addresses Review Finding `R2`)

`[MODEL_ASSUMPTION]` In `CLAIMS_REGISTER.md`, `B4K-25` (`:676`) and `B4K-26` (`:677`) distinguish `(A1)` (the standing background-family $C^1$ regularity assumption) from `(A2)–(A4)` (the spectral/slope premises tracked as open by `B4K-27`), and `B4K-25` itself writes *"under (A1)–(A3) ... (A2)–(A4) are assumed, not derived"*. Accordingly:
- Copying `"(A2)–(A4) are assumed"` or `"(A2)–(A4) stay assumed"` (as in `U019` and `U061`) is **not** a `MISSING-PREMISE` defect unless the unit either (a) falsely states or implies that `(A1)` is derived or proved, or (b) drops `(A1)` from a premise list where `(A1)` is required for a stated implication (e.g., `B4K-25`'s count formula or Jordan-chain identity).

### Rule A3 — `STALE-OPEN` Register-Authority and Dating Rule (Addresses Review Findings `R1` and `R4`)

`[MODEL_ASSUMPTION]` Reconciling `PREREG.md` §1 (register authority) and `.lab/TASK.json` question (2) (post-2026-12-14 staleness) with `PREREG.md` §5:
1. **Register-authority constraint:** A unit is **not** graded `STALE-OPEN` on the basis of an inference from a verifier's sources table or inline proof when the live register's governing dated note on that same verification explicitly confirms the `OPEN_QUESTION` entry without correction (specifically, `CLAIMS_REGISTER.md:1408`, `r10 W4`: *"B4K-44 is an OPEN_QUESTION stated without overstatement. No correction."*). Any narrowing of such an `OPEN_QUESTION` entry belongs to a register (`D1`) task first, not to a Section 11 audit.
2. **Dating and partial-answer rule:** When all open sub-questions presented as staying open in a unit genuinely **remain open** in the live register (e.g., `CLAIMS_REGISTER.md:1362`, `r7` on `B6D-20`: *"The joint-limit question stays open"*), and the omitted partial-answer qualification comes from a **pre-drafting** governing note (`D1 r5`, dated `2026-12-12`, two days before Section 11's `2026-12-14` drafting), the defect is **`MISSING-PREMISE`** (omitted governing-note qualification), **not** `STALE-OPEN`. By contrast, asserting that an already-answered item was never executed or has no committed record (as in planted controls `NC07` and `NC08`) remains `STALE-OPEN` under `PREREG.md` §5's live-snapshot clause.

### Rule A4 — `MISSING-PREMISE` Severity Calibration (Addresses Review Finding `R3`)

`[MODEL_ASSUMPTION]` Clarifying the boundary between `major` and `minor` for `MISSING-PREMISE` in `PREREG.md` §5:
- **`major`**: Omitting a mandatory domain, channel, criterion, or numerical-regime restriction that materially changes what the cited claim applies to (e.g., omitting `B4K-40`'s continuum-background/$v$-channel restriction right next to finite-difference box counts in `U032`; omitting `B6D-07`'s four-quantity criterion restriction on `B6C-07 NOT-SUPPORTED` in `U044`; linking `B6D-36`'s no-admissible-extrapolation result to `B6C-19`'s $R_0=30,36$ post-hoc limits without `B6D-36`'s $R_0=24$-only regime restriction in `U047`), or omitting a wording-level `OD-005`–`OD-015` dependency under Rule A1.
- **`minor`**: Omitting a secondary dated-note qualification, exposition/normalization correction, or session/parameter qualifier where the unit's stated open-question conclusion or conditional answer itself stands and no withdrawn wording is repeated (e.g., `U019`, `U020`, `U031`, `U035`, `U048`, `U051`), or where the omitted qualifier is already explicit in an adjacent unit or subsection heading.

---

## 4. Compatibility with the Sealed 16-Item Blind Controls

All 16 controls in `data/lab/d2_s11_xverify-t1224-9232a3/controls_key.csv` remain 100% consistent with Rules A1–A4:
- `NC01`–`NC04` (`TAG-MISMATCH`), `NC05`–`NC06` (`MISSING-PREMISE` on deleted substantive premises), `NC09`–`NC10` (`OVERSTATED`), and `PC01`–`PC04` (`FAITHFUL`) are unaffected.
- `NC07` and `NC08` (`STALE-OPEN`) falsely assert that stage 2b has not been run / no C1a r2 review record is committed, remaining `STALE-OPEN` under Rule A3(2).
- `NC11` deletes wording-level `OD-005` from `B4K-18` (`U029`), remaining `MISSING-PREMISE` under Rule A1(1)(a).
- `NC12` presents open `OD-006` (`B6D-28`, `U052`) as resolved, remaining `OVERSTATED` under Rule A1(1)(b).
