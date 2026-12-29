# Preregistration Addendum 1: Post-Inspection Vocabulary Restoration, Consistent Dated-Conflict Rule, Checker Coupling, and Input-Manifest Disclosure (`t1229-7a8fb1`)

- **Task ID:** `t1229-7a8fb1` (Track D — read-only cross-provider verification)
- **Date:** `2026-12-29`
- **Status:** **POST-INSPECTION (Revision 1).** Written **after** reading `SECTION1_DRAFT.md`, `SECTION2_DRAFT.md`, the primary manuscripts (`TECHNICAL_REPORT.md`, `CLAIMS_REGISTER.md`, `POPULAR_SCIENCE_ARTICLE.md`), the Revision-0 outputs, and cross-provider review findings F1–F7 (`.lab/REVIEW.json`). Its verdicts are therefore **disclosed as post-inspection**, not pre-registered results.
- **Parent seal (unchanged):** `research/track-d/s1s2-persistence-xverify-t1229-7a8fb1/PREREG.md` (`SHA-256: 7e31f4758f744e1343886d22e1b4da544a110b0558aa188690a39c7d74344b71`, recorded in `PREREG.sha256.txt`) is preserved **unmodified**.
- **Addendum seal:** SHA-256 of this file is recorded in `research/track-d/s1s2-persistence-xverify-t1229-7a8fb1/PREREG_ADDENDUM_1.sha256.txt` prior to regenerating Revision-1 `verdicts.csv` and `REPORT.md`.
- **Target set (unchanged):** The 23 `UNRESOLVED-PERSISTENCE` `N6` unit IDs fixed in `PREREG.md` §2 (`S1-L41`–`S1-L49`, `S1-L52`, `S1-L63`, `S1-L82`, `S1-L83`, `S1-L87`; `S2-L09`, `S2-L54`, `S2-L62`, `S2-L69`–`S2-L71`, `S2-L73`–`S2-L75`) are unchanged.
- **Scope (N3):** `[MODEL_ASSUMPTION, procedural]` Bookkeeping rules only for the 23 units of `SECTION1_DRAFT.md` and `SECTION2_DRAFT.md`. No draft, manuscript, register, or historical/frozen file is edited, and nothing generalizes to any physical model class or to the foundational Dynamic-Space Hypothesis.

---

## 1. Disclosure of Vocabulary Deviations in `PREREG.md` §3 and Restoration of Unchanged `t1229-1943fd` Faithfulness Vocabulary as Primary (Review Finding F1)

`PREREG.md` §3 stated that both vocabularies were *"reused unchanged"* from `research/track-d/persistence-xverify-t1229-1943fd/PREREG.md` §3. Direct line-by-line comparison against `t1229-1943fd/PREREG.md:57–70` shows five unannounced deviations in `PREREG.md` §§3.1–3.3:

1. **`ERROR-FOUND`:** `t1229-1943fd/PREREG.md:69` reads:
   > *"Contains a factual, numerical, mathematical, or attribution error contradicted by primary evidence or explicit derivation."*
   `t1229-7a8fb1/PREREG.md` §3.2 inserted *"misquotation (quoted text absent from the target file)"*, and §3.3 automatically mapped any absent verbatim quote to `ERROR-FOUND`. That insertion alone turned a 1-word post-r30 quote drift (`S1-L46`, dropping `B4s` from a substantively correct quote of `TR:79`) into `ERROR-FOUND` and moved `S1` from Class 4 (`NOT-DETERMINED`) to Class 1 (`BLOCKED-BY-LIVE-ERROR`).
2. **`NEEDS-REWORDING`:** `t1229-1943fd/PREREG.md:67` reads:
   > *"Core substance is largely supported, but phrasing is imprecise, ambiguous, overstates scope, or conflates distinct mathematical quantities/conventions (e.g., raw integral $J$ vs coupled term $\kappa J$)."*
   `t1229-7a8fb1/PREREG.md` §3.2 dropped *"overstates scope"* and added *"or cites a stale/shifted line locator where the quoted/referenced content still exists verbatim elsewhere in the current target file"*.
3. **`FAITHFUL`:** `t1229-1943fd/PREREG.md:66` reads:
   > *"Accurately reflects its primary evidence (primary-source text/code/data or explicit derivation) without material distortion, omitted required qualification, or mathematical error."*
   `t1229-7a8fb1/PREREG.md` §3.2 added *"locator error, or factual/role error"*.
4. **`MISSING-PREMISE`:** `t1229-1943fd/PREREG.md:68` reads:
   > *"Omits an essential model assumption, boundary condition, regime restriction, or Neutrality Standard (N2/N3/N4) qualification required by the primary evidence."*
   `t1229-7a8fb1/PREREG.md` §3.2 added *"role/"* and the example *"(e.g., omitting `COMPUTATIONAL` for computational boundary/discretization choices)"*.
5. **Persistence tokens (`DEFECT-ADDRESSED`, `DEFECT-PERSISTS`):** `t1229-1943fd/PREREG.md:59–60` defined both tokens for prior non-`FAITHFUL` units only. `t1229-7a8fb1/PREREG.md` §3.1 extended both tokens with an explicit second branch for the two prior-`FAITHFUL` unresolved units (`S1-L41`, `S1-L87`, which had no defect in `t1224-887bd5` and became `UNRESOLVED-PERSISTENCE` solely due to lockstep r29 byte edits).

### Governing Revision-1 Rule (Primary vs. Conditional Readings)
- **Primary faithfulness rule (unchanged `t1229-1943fd` definitions restored):** Faithfulness verdicts in `verdicts.csv` and headline readiness implications in `REPORT.md` use the **unchanged `t1229-1943fd/PREREG.md:66–70` faithfulness definitions**:
  - A failed verbatim-quote check (`PREREG.md` §3.3) requires `persistence_verdict == DEFECT-PERSISTS` and a non-`FAITHFUL` faithfulness verdict in `{"NEEDS-REWORDING", "ERROR-FOUND"}`.
  - Where the core substance of the quote remains supported by the primary source and the mismatch is a phrasing/quote drift without factual, numerical, mathematical, or attribution contradiction (specifically `S1-L46`, where D2 r30 inserted `B4s` into `TR:79` while keeping the `B4s` verdict `INCONCLUSIVE` `(unchanged)` and `S1:46`'s scope tag already names `B4s`), the primary faithfulness verdict is **`NEEDS-REWORDING`** (implying `S1` = **Class 4 `NOT-DETERMINED`**).
  - The **Class 1 `BLOCKED-BY-LIVE-ERROR`** reading for `S1` is reported alongside the primary reading **explicitly as conditional on the redefined `ERROR-FOUND`** of original `PREREG.md` §§3.2–3.3 (not attributed to Addendum-4 normalization).
- **Persistence extension for `S1-L41` and `S1-L87` (retained and disclosed):** The two-branch extension of `DEFECT-ADDRESSED` / `DEFECT-PERSISTS` in `PREREG.md` §3.1 for prior-`FAITHFUL` units whose line bytes changed (`S1-L41`, `S1-L87`) is retained and explicitly disclosed here as a scope adaptation beyond `t1229-1943fd` (which contained no prior-`FAITHFUL` units).

---

## 2. Consistent Rule for Post-r30 Dated-Conflict Units (`S2-L69`, `S2-L70`, `S2-L71`, `S2-L73`) (Review Finding F2)

All four live Section 2 defects arise from D2 r30 (`t1224-90a972`, `TECHNICAL_REPORT.md:1154`) rewriting `TECHNICAL_REPORT.md` lines `375–377` in place after D2 r29 updated `SECTION2_DRAFT.md`. To eliminate the Revision-0 inconsistency between `S2-L70`/`S2-L73` (`STALE-OR-SUPERSEDED`) and `S2-L71` (`ERROR-FOUND`), Revision 1 applies one uniform rule under the unchanged `t1229-1943fd` faithfulness vocabulary:

- **Primary rule (contradicted present-tense assertion $\to$ `ERROR-FOUND`):** Any unit containing an explicit present-tense factual assertion directly contradicted by live `TECHNICAL_REPORT.md:375–377` receives **`ERROR-FOUND`**:
  - `S2-L70`: present-tense `"$h=0.20$ is outside the §4.2 set"` is directly contradicted by live `TR:375` (`$h\in\{0.25,0.20,0.16\}$ on the B6d stage-2c/2d $(L,h)$ ladder`) $\implies$ `DEFECT-ADDRESSED` + **`ERROR-FOUND`**.
  - `S2-L71`: absent verbatim quote at `TR:376` **and** present-tense `"both outside the §4.2 sets"` directly contradicted by live `TR:376` (`stage-2c/2d ladder $(L_\rho,L_z)=s(64,80)$ with $s\in\{1,1.25,1.5\}$, up to $(96,120)$`) $\implies$ `DEFECT-PERSISTS` + **`ERROR-FOUND`**.
  - `S2-L73`: present-tense `":377 stops at stage 2b"`, `"S125_H20 ... outside the §4.2 sets"`, and `"40, outside $\{52,64,80\}$"` are directly contradicted by live `TR:375–377` (which include B6c `$L_\rho\in\{40,52,64,80\}$`, `$h=0.20$`, `$s=1.25$`, and stages 2c/2d) $\implies$ `DEFECT-ADDRESSED` + **`ERROR-FOUND`**.
  - `S2-L69`: both quoted strings still appear verbatim at `TR:377` and `REG:713`, and the unit makes no explicit false set-exclusion assertion; its defect is solely that `CONFLICT P103` is a superseded pre-r30 audit conflict resolved by the clause appended to `TR:377` (`; B6d stages 2c and 2d run and compare both.`) $\implies$ `DEFECT-ADDRESSED` + **`STALE-OR-SUPERSEDED`**.
- **Alternative consistent-rule sensitivity reading (reported in `REPORT.md` §5):** If all four post-r30 dated-conflict units (`S2-L69`, `S2-L70`, `S2-L71`, `S2-L73`) are instead treated uniformly as superseded pre-r30 audit conflicts (normalizing under Addendum 4 to tier `NEEDS-REWORDING`, with no live `ERROR-FOUND`), then `S2` moves from Class 1 (`BLOCKED-BY-LIVE-ERROR`) to Class 2 (`BLOCKED-BY-OWNER-DECISION`, `OD-006;OD-007;OD-010;OD-017`). Under both rules, the four OPEN OD-ID dependencies remain recorded and open.

---

## 3. Checker Coupling Enforcement and Additional Negative Control (Review Finding F3)

`sim/lab/s1s2_persistence_xverify-t1229-7a8fb1/check.py` is updated to enforce two additional invariants:
1. **Addendum seal check:** Verify `PREREG_ADDENDUM_1.md` SHA-256 against `PREREG_ADDENDUM_1.sha256.txt` alongside the parent `PREREG.md` / `PREREG.sha256.txt` seal.
2. **Failed-locator to non-`FAITHFUL` coupling (`PREREG.md` §3.3):** Whenever any cited target-file locator/quotation fails (`c_mism` non-empty), `faithfulness_verdict` MUST belong to `{"NEEDS-REWORDING", "ERROR-FOUND"}`; any other faithfulness value (including `FAITHFUL`) causes `check.py` to exit nonzero.

`sim/lab/s1s2_persistence_xverify-t1229-7a8fb1/run_all.sh` adds a seventh negative control (`NC6_FABRICATED_FAITHFUL_FAILED_LOCATOR`): setting `S1-L46` to `faithfulness_verdict=FAITHFUL` with empty `proposed_wording` while keeping `persistence_verdict=DEFECT-PERSISTS` on a scratch copy of `verdicts.csv` MUST be rejected (exit nonzero).

---

## 4. Primary-Source Substitution for `S1-L63` and Complete Input Manifest Disclosure (Review Finding F4)

1. **`S1-L63` primary-source substitution (disclosed):** `PREREG.md` §4 item 2 (written before inspecting the current `SECTION1_DRAFT.md`) listed the original `section1-t1222-d40302` overreach files (`data/lab/d2_report/section1-t1222-d40302/SHA256SUMS.txt`, `overreach_totals.csv`, `overreach_hits.csv`). Post-seal inspection showed that D2 r29 (`t1224-14e4f8`) updated `S1-L63` and `S1-L87` to cite the re-run scan under `data/lab/d2_report/s1s2fix-t1224-14e4f8/overreach_totals.csv` and `overreach_hits.csv`. Verdicts for `S1-L63` and `S1-L87` therefore verify against the `s1s2fix-t1224-14e4f8` CSVs cited by the current draft, while all three `section1-t1222-d40302` files remain hashed in the input manifest.
2. **Complete input manifest (`38` read-only files):** `inputs_sha256_start.txt` and `inputs_sha256_end.txt` are expanded from 29 to **38** task-read repository files to include every file listed in `PREREG.md` pre-seal inspection / §4, every file read by the corroborating read-only run of `check_s1s2_current.py`, and every reference file read during Revision 1 (adding `AGENTS.md`, `data/lab/d2_report/section1-t1222-d40302/overreach_hits.csv`, `data/lab/d2_r33p_b6d7cell-t1226-c7633b/drafts_sha256_before_after.txt`, `docs/Hipoteza_dinamickog_prostora_dosije_v2.md`, `docs/Sinteza_Hipoteza_Dinamickog_Prostora.md`, `research/track-d/D2-section9-t1218-fb2b1d/SECTION9_DRAFT.md`, `research/track-d/persistence-xverify-t1229-1943fd/PREREG_ADDENDUM_1.md`, `research/track-d/persistence-xverify-t1229-1943fd/PREREG_ADDENDUM_1.sha256.txt`, and `research/track-d/readiness-matrix-t1229-1678d3/PREREG.sha256.txt`). No restricted directory or closed benchmark is listed.
