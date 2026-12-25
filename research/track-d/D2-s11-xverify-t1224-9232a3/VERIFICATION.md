# Cross-Provider Verification Report — Technical Report Section 11 "Open problems" (`t1224-9232a3`, Revision 1)

- **Task ID:** `t1224-9232a3` (Track D, Revision 1)
- **Role:** Research author (Antigravity; cross-provider audit of Claude-drafted Section 11 `§§11.1–11.9`; review only — zero edits to `publication/2026-12/**`, zero new physics computation, zero register status changes)
- **Dates:** Revision 0: `2026-12-24`; Revision 1 (post-review amendment & uniform re-adjudication): `2026-12-25`
- **Original preregistration seal (unmodified):** `research/track-d/D2-s11-xverify-t1224-9232a3/PREREG.md`, SHA-256 `da2647014cda3d087f32a95d9c9de3e9ec2b8920ad437899fc03ef999f5d0077` (`PREREG.sha256.txt`, sealed at `2026-12-24T09:47:51Z` before reading any body line of Section 11, any line of `CLAIMS_REGISTER.md`, any line of `REFERENCES.md`, or any primary record)
- **Post-seal amendment seal (Revision 1):** `research/track-d/D2-s11-xverify-t1224-9232a3/PREREG_AMENDMENT_R1.md`, SHA-256 `9539e4f82130d3032c47f0f9f50e8782838b3db2115e41982dddb038bdc56d20` (`PREREG_AMENDMENT_R1.sha256.txt`, sealed at `2026-12-25T07:21:14Z`, disclosing all material seen prior to the amendment per `PREREG.md` §8 Failure Criterion 3)
- **Target snapshot (unmodified, verified start-to-end in `inputs_sha256.txt`):**
  - `publication/2026-12/TECHNICAL_REPORT.md`: `a0c90edd13f35ea2695fd23e0d729edaf850b6d89f8dafc4316518bb719268ad`
  - `publication/2026-12/CLAIMS_REGISTER.md`: `7ad4e89914b70d84af466982fc5b2f427cfb6f8ff2535502f1a5f6257e73dc6b`
  - `publication/2026-12/REFERENCES.md`: `09ad8f24df67c175520e7e443f7b7fe676502b0a0e4e81e2d6ec3f93fd88deb8`

**Standing N3 Scope Sentence:** `[MODEL_ASSUMPTION]` Every finding, verdict, count, and proposed wording in this report applies strictly to the text, `[reg: ...]` / `[unreg: ...]` tags, and provenance alignment of Section 11 (`§§11.1–11.9`) of `publication/2026-12/TECHNICAL_REPORT.md` relative to live `publication/2026-12/CLAIMS_REGISTER.md` (with dated per-entry notes through D1 r21) and the cited primary records at the hashed snapshot above. This audit is text and provenance bookkeeping only: it bears on no physics, on no candidate model's mathematical or physical validity, and not on the foundational Dynamic-Space Hypothesis; it promotes or retracts no register entry and resolves no open owner decision (`OD-005`–`OD-015`).

---

## 1. Executive Verdict Summary

- `[NUMERICAL_OBSERVATION]` (`python3 -IB sim/lab/d2_s11_xverify-t1224-9232a3/extract_units.py` and `tally_verdicts.py`; logs: `data/lab/d2_s11_xverify-t1224-9232a3/coverage.log`, `tally_check.log`) Mechanical heading-delimited extraction over `### 11.1` through `### 11.9` yields **71 statement units** (`U001`–`U071`: 66 bullets, 4 table rows in `§11.9`, and 1 `*Editorial:*` prose line `U060` in `§11.7`), with **0 unassigned** and **0 double-assigned** lines (`extraction_invariant=PASS`). `[scope: §§11.1–11.9 of TECHNICAL_REPORT.md at sha256 a0c90edd...]`
- `[NUMERICAL_OBSERVATION]` (`python3 -IB sim/lab/d2_s11_xverify-t1224-9232a3/check_tags_locators.py`; log: `data/lab/d2_s11_xverify-t1224-9232a3/locators.log`) All **114 `[reg: ID; KIND; STATUS]` tags** present in `§§11.1–11.9` match live `CLAIMS_REGISTER.md` on `ID`, `Kind`, and `Status` (**0 tag mismatches**). All **61/61** `OPEN_QUESTION` entries across the nine declared families (`B1`, `B2`, `B4S`, `B4K`, `B6`, `B6C`, `B6D`, `C1A`, `C1N`) are cited; all 4 `[unreg: U11-1..U11-4]` tags match `§11.9` table rows; all 10 explicit file-path checks (`path_failures=0`) and all 4 `§x.y` cross-references resolve (`CHECK_RESULT=PASS`, fail-closed exit 1 verified on a planted scratch tag-status corruption). `[scope: §§11.1–11.9 tag and locator inventory]`
- `[DERIVATION]` (premises: sealed verdict definitions and tie-breaking precedence in `PREREG.md` §5 as operationalized by sealed `PREREG_AMENDMENT_R1.md` Rules A1–A4; live `CLAIMS_REGISTER.md` main table and dated per-entry notes r2–r21; cited primary records listed in `primary_trace.csv`) Across all 71 extracted units, **61 are `FAITHFUL`** and **10 are non-`FAITHFUL`** (**0 critical, 3 major, 7 minor**):
  - **`OVERSTATED`:** **0** (no excitation-ladder inflation, no N3 foundational overreach, no operational failure cited as scientific evidence, no unauthorized resolution of `OD-005`–`OD-015`).
  - **`STALE-OPEN`:** **0** (no open problem in Section 11 was answered, restricted, or superseded post-2026-12-14 while still presented as untouched open, under register-authority and dating Rule A3; see §2 item 2 and §4 `R1`/`R4`).
  - **`TAG-MISMATCH`:** **0** (114/114 `[reg: ...]` tags match live `CLAIMS_REGISTER.md`).
  - **`MISSING-PREMISE`:** **9** (**3 major**: `U032`, `U044`, `U047`; **6 minor**: `U019`, `U020`, `U031`, `U035`, `U048`, `U051`).
  - **`LOCATOR-DRIFT`:** **1** (**minor**: `U060`, stale `C1N-01 … C1N-04` range after D1 r9 added `C1N-05 … C1N-08`).
  - **`AMBIGUOUS` (primary):** **0** (1 secondary `AMBIGUOUS` flag on `U019`, which resolves to `MISSING-PREMISE` by sealed precedence).
  `[scope: per-unit adjudication of §§11.1–11.9 in data/lab/d2_s11_xverify-t1224-9232a3/units.csv]`

### 1.1 Verdict Totals Table (Independently Verified in `tally_check.log`)

| Verdict | Total | Critical | Major | Minor | None |
|---|---:|---:|---:|---:|---:|
| `FAITHFUL` | 61 | 0 | 0 | 0 | 61 |
| `OVERSTATED` | 0 | 0 | 0 | 0 | 0 |
| `STALE-OPEN` | 0 | 0 | 0 | 0 | 0 |
| `TAG-MISMATCH` | 0 | 0 | 0 | 0 | 0 |
| `MISSING-PREMISE` | 9 | 0 | 3 | 6 | 0 |
| `LOCATOR-DRIFT` | 1 | 0 | 0 | 1 | 0 |
| `AMBIGUOUS` | 0 | 0 | 0 | 0 | 0 |
| **Total** | **71** | **0** | **3** | **7** | **61** |

### 1.2 Per-Subsection Breakdown

| Subsection | Units | `FAITHFUL` | `STALE-OPEN` | `MISSING-PREMISE` | `LOCATOR-DRIFT` | Non-`FAITHFUL` IDs |
|---|---:|---:|---:|---:|---:|---|
| `§11.1` B1 | 4 | 4 | 0 | 0 | 0 | — |
| `§11.2` B2 | 10 | 10 | 0 | 0 | 0 | — |
| `§11.3` B4s | 13 | 11 | 0 | 2 | 0 | `U019`, `U020` |
| `§11.4` B4k | 8 | 5 | 0 | 3 | 0 | `U031`, `U032`, `U035` |
| `§11.5` B6 & B6c | 12 | 10 | 0 | 2 | 0 | `U044`, `U047` |
| `§11.6` B6d | 6 | 4 | 0 | 2 | 0 | `U048`, `U051` |
| `§11.7` C1a & C1N | 7 | 6 | 0 | 0 | 1 | `U060` |
| `§11.8` Parked items | 6 | 6 | 0 | 0 | 0 | — |
| `§11.9` N3 & unreg | 5 | 5 | 0 | 0 | 0 | — |
| **Total** | **71** | **61** | **0** | **9** | **1** | **10 units** |

---

## 2. Direct Answers to the Four Research Sub-Questions

1. **`[DERIVATION]` `[reg: ...]` tag fidelity:** Every one of the 114 `[reg: ID; KIND; STATUS]` tags in `§§11.1–11.9` matches live `CLAIMS_REGISTER.md` on `ID`, `Kind`, and `Status` (0 mismatches; `locators.log`, `CHECK_RESULT=PASS`). Six inline register IDs appear without a companion `[reg: ...]` tag in their unit (`B4K-22` in `U019`, `B4K-31` in `U034`, `B6C-07` in `U044`, `B6C-12` in `U048`, and `C1N-01`/`C1N-04` in editorial prose `U060`); each of those IDs exists in the live register. `[scope: §§11.1–11.9]`
2. **`[DERIVATION]` `STALE-OPEN` screening:** **Zero** units are `STALE-OPEN` under `PREREG.md` §1/§5 and `PREREG_AMENDMENT_R1.md` Rule A3. Specifically:
   - `U030` (`B4K-19`) and `U034` (`B4K-35`) were already updated in D1 r10 / D2 r16 (2026-12-17) and faithfully match their governing `r10` notes (`S3C-4`/`S3C-8` and `S3C-7`).
   - `U035` (`B4K-44`/`OQ5-5`) is **not** `STALE-OPEN` under Rule A3(1): the register's governing dated note on `xp-verify-step5` (`CLAIMS_REGISTER.md:1408`, `r10 W4`, 2026-12-17) explicitly confirms *"B4K-44 is an OPEN_QUESTION stated without overstatement. No correction."* Inferring a partial answer from the verifier's sources table would contradict `r10 W4` and exceed this audit's authority; `U035` is graded `MISSING-PREMISE` (`minor`) solely for dropping `"in the step-5 session"` and omitting `r10 W3`'s `$\theta\in(0,1]$` clarification for `(C_Rob)`.
   - `U051` (`B6D-20`) is **not** `STALE-OPEN` under Rule A3(2): `B6D-20`'s governing `"Partly answered"` note is `D1 r5` (`CLAIMS_REGISTER.md:1125`), dated **2026-12-12** (two days *before* the 2026-12-14 drafting), and `r7` (`:1362`, 2026-12-14) confirms that *"The joint-limit question stays open"*, which agrees with `U051`'s `"the others stay open"` for all three remaining sub-items. `U051` is graded `MISSING-PREMISE` (`minor`) for omitting the pre-drafting `r5` (and `r7`) partial-answer qualifications (`B6D-27` tolerance proxy, stage-2d attempt `B6D-30..32`, and `B6D-19`). `[scope: §§11.1–11.9]`
3. **`[DERIVATION]` Overstatement, operational failures, premises, and `OD-005`–`OD-015`:** **Zero** units are `OVERSTATED` — no unit inflates an excitation-ladder level (`X0`–`X5`), generalizes beyond M-FLS to the foundational hypothesis, cites an operational failure as scientific evidence, or anticipates an owner decision. Under uniform Rule A1, all three wording-level OD dependencies in `§§11.1–11.9` (`U029`/`OD-005`, `U031`/`OD-010`, `U052`/`OD-006`) are explicitly disclosed as open, while background status-level and governance ODs (`OD-006`, `OD-007`, `OD-010`, `OD-013`, `OD-014`, `OD-015`) are logged in `primary_trace.csv` and uniformly exempt from per-bullet repetition where `[reg: ...]` tags faithfully copy live `Status`. **Nine** units are `MISSING-PREMISE`: **3 major** for dropping a mandatory domain/channel (`U032`), criterion (`U044`), or numerical-regime (`U047`) restriction, and **6 minor** for secondary dated-note, exposition, or session/parameter qualifiers (`U019`, `U020`, `U031`, `U035`, `U048`, `U051`). `[scope: §§11.1–11.9]`
4. **`[DERIVATION]` `§11.8` parked items and `§11.9` N3/unregistered statements:** All 6 units of `§11.8` (`U061`–`U066`) and all 5 units of `§11.9` (`U067`–`U071`) are **`FAITHFUL`**. No parked item is described as being worked on; `U061`'s `"(A2)–(A4) stay assumed"` is faithful under Rule A2 (consistent with `U019` and `B4K-25`/`B4K-26`); `U11-1` (`B6b` redo) accurately reflects `B6-01`, `B6-02` (confirmed with convention correction in D1 r8), and `B6-13`; `U11-2` (`X5`) matches `MODEL_ASSUMPTIONS_AND_NEUTRALITY.md` §2.2/§4.1, `TECHNICAL_REPORT.md` §7.7 (`L738`), and `POPULAR_SCIENCE_ARTICLE.md:107`; `U11-3` (Track A `J1R` out of scope; Section 5 remains absent from `TECHNICAL_REPORT.md`) matches `D2_R12_REPORT.md:51`; and `U11-4` accurately implements neutrality principles N1, N3, and N7. `[scope: §§11.8–11.9]`

---

## 3. Closed List of Non-`FAITHFUL` Findings (10 Units; Proposals Only — Zero Edits Made)

Every non-`FAITHFUL` unit from `data/lab/d2_s11_xverify-t1224-9232a3/units.csv` is listed below with its exact report line, verdict, severity, supporting register/primary-record locator, unit-specific justification under `PREREG.md` §5 + `PREREG_AMENDMENT_R1.md` Rules A1–A4, any comparison to prior verification reports, and proposed replacement wording (**proposal only** for a subsequent correction-only task).

### F1 — `U019` (`§11.3`, `TECHNICAL_REPORT.md:1076`, `B4S-23`)
- **Verdict / Severity / Secondary:** `MISSING-PREMISE` · **`minor`** · secondary: `AMBIGUOUS`
- **Supporting locators:** `publication/2026-12/CLAIMS_REGISTER.md:620,673–677,991,1020,1350,1353`; `research/track-b/B4k-krein-index/xp-verify/REPORT.md:9,12,100–105` (2026-12-14).
- **Finding (`[DERIVATION]`):** Writing *"B4K-25 states the continuum count in the energy space $\mathbf X$, and B4K-22 identifies the index theorem"* (with `B4K-22` untagged) places finite-dimensional `B4K-22` (Theorem T as a special case of BJK Theorem 3.1 / Lin–Zeng finite-dimensional eq. (2.13)) inside the continuum clause without stating the `r4` note (`:1020`) that BJK fails in $L^2$ (`B4K-23`) and that the continuum count uses Lin–Zeng Theorem 2.3 in $\mathbf X$ (`B4K-24`), and omits the `r3` finite-matrix split (`B4K-01`/`B4K-12`) and `r7` `CONFIRMED-WITH-CORRECTION` on `B4K-25` (`:1353`).
- **Severity & rule justification:** Graded **`minor`** under Rule A4 because `U005` (`§11.2`, `L1059`) already names `B4K-24` (Lin–Zeng) for the continuum count in $\mathbf X$ and `U019`'s core conclusion (*"so the count is conditional, not unconditional"*) stands. Per Rule A2, `"(A2)–(A4) are assumed, not derived"` copies `B4K-25` (`:676`) verbatim (and `U019` already states `"under (A1)–(A3)"`), so it is not faulted; per Rule A1, background `OD-010` is exempt.
- **Proposed replacement wording (proposal only):**
  > `- **[OPEN_QUESTION]** A rigorous $l=0$ count. The finite-matrix count is derived in Theorem T (B4K-01) and certified for exact targets (B4K-12, both minK tolerance readings; OD-005 open), with its finite-dimensional index theorem identified in B4K-22 (r7 ERROR-FOUND normalization correction $\mathbf D=S/\|\Phi\|^2$). In the continuum, BJK's $L^2$ compactness premises fail (B4K-23); in the energy space $\mathbf X$, Lin–Zeng Theorem 2.3 (B4K-24) gives a conditional count under (A1)–(A3), with (A4) for the zero count (B4K-25, r7 CONFIRMED-WITH-CORRECTION); (A2)–(A4) are assumed, not derived (B4K-26, where (A1) is also an assumed background premise), so the continuum count is conditional, not unconditional. [reg: B4S-23; OPEN_QUESTION; UNREVIEWED] [reg: B4K-25; CONDITIONAL_CONSTRUCTION; REVIEWED-SAME-PROVIDER] [reg: B4K-26; MODEL_ASSUMPTION; UNREVIEWED]`

### F2 — `U020` (`§11.3`, `TECHNICAL_REPORT.md:1077`, `B4S-24`)
- **Verdict / Severity / Secondary:** `MISSING-PREMISE` · **`minor`** · secondary: `NONE`
- **Supporting locators:** `publication/2026-12/CLAIMS_REGISTER.md:621,676,1353`; `research/track-b/B4k-krein-index/xp-verify/REPORT.md:12,103–104` (2026-12-14).
- **Finding (`[DERIVATION]`):** Copies `B4K-25`'s pre-`r7` Claim-cell phrasing (*"takes the zero-mode term from the generalized kernel $\mathrm{span}\{(\Phi,0),(X_1,\Phi)\}$ in $\mathbf X$"*) without reflecting the governing `r7` `CONFIRMED-WITH-CORRECTION` qualifications on `B4K-25` (`:1353`) that directly govern the zero-mode/Jordan-chain statement: the phase zero is separated via the quotient $E_0/\ker L$ with form matrix $[Q']$, the chain identity uses bounded weak pairing admitting a Coulombic derivative tail, and `(A1)` is stated at fixed asymptote into $H^1_{\rm rad}\times\dot H^1_{\rm rad}$.
- **Severity & rule justification:** Graded **`minor`** under Rule A4 because `U020` is already explicitly scoped to $\mathbf X$, explicitly states `"Conditional answer in the register: under (A1)–(A3)"`, and `r7` confirms that the chain, sign, and count hold. The `r4` note (*"In other spaces the kernel can differ (B4K-28, OQ-6)"*, `:1021`) is context rather than a missing premise of this $\mathbf X$-scoped statement (and `B4K-28` `OQ-6` appears in `U033`).
- **Proposed replacement wording (proposal only):**
  > `- **[OPEN_QUESTION]** The continuum Jordan-chain structure and zero-eigenvalue multiplicity of the $l=0$ phase mode. Conditional answer in the register: under (A1)–(A3) (with (A1) at fixed asymptote into $H^1_{\rm rad}\times\dot H^1_{\rm rad}$), B4K-25 (r7 CONFIRMED-WITH-CORRECTION) separates the phase zero via the quotient $E_0/\ker L$ of the generalized kernel $\mathrm{span}\{(\Phi,0),(X_1,\Phi)\}$ in $\mathbf X$ using bounded weak pairing. [reg: B4S-24; OPEN_QUESTION; REVIEWED-CROSS-PROVIDER] [reg: B4K-25; CONDITIONAL_CONSTRUCTION; REVIEWED-SAME-PROVIDER]`

### F3 — `U031` (`§11.4`, `TECHNICAL_REPORT.md:1091`, `B4K-20`)
- **Verdict / Severity / Secondary:** `MISSING-PREMISE` · **`minor`** · secondary: `NONE`
- **Supporting locators:** `publication/2026-12/CLAIMS_REGISTER.md:659,673,1349–1350,1442`; `research/track-b/B4k-krein-index/xp-verify/REPORT.md:9,100–101` (2026-12-14).
- **Finding (`[DERIVATION]`):** Points to `B4K-22` as answering `B4K-20` without flagging the governing `r7` `ERROR-FOUND` dated notes on both `B4K-20` and `B4K-22` (`CLAIMS_REGISTER.md:1349–1350`: `B4K-22`'s frozen Claim-cell *"factor one"* is withdrawn, replaced by $\mathbf D=S/\|\Phi\|^2$, and `B4K-20`'s answer stands *"now with the corrected normalisation of the B4K-22 note"*) or the `r12` locator correction (`:1442`: BJK `(3.9)` rather than `(3.8)`).
- **Severity & rule justification:** Graded **`minor`** under Rule A4 because `U031` asserts only *"a special case of a published index theorem, not new as a theorem"* (which `r7` confirms stands), never repeats the withdrawn *"factor one"* or `(3.8)` locator, and already discloses `OD-010`.
- **Proposed replacement wording (proposal only):**
  > `- **[OPEN_QUESTION]** Whether Theorem T is new. The register answers it in B4K-22 (and C1N-02): a special case of a published index theorem, not new as a theorem; that answer stands under the r7 ERROR-FOUND normalization correction on B4K-20 and B4K-22 ($\mathbf D=S/\|\Phi\|^2$, withdrawing "factor one"; r12 locator (3.9)), and B4K-22 keeps the status the register gives it while OD-010 is open. [reg: B4K-20; OPEN_QUESTION; UNREVIEWED] [reg: B4K-22; DERIVATION; REVIEWED-SAME-PROVIDER]`

### F4 — `U032` (`§11.4`, `TECHNICAL_REPORT.md:1092`, `B4K-27`)
- **Verdict / Severity / Secondary:** `MISSING-PREMISE` · **`major`** · secondary: `NONE`
- **Supporting locators:** `publication/2026-12/CLAIMS_REGISTER.md:690–691,1405–1406`; `research/track-b/B4k-krein-index/xp-verify-step5/REPORT.md:19–20` (task `t1214-db8edc`, 2026-12-15).
- **Finding (`[DERIVATION]`):** Writing unqualified *"and Dirichlet balls are kernel-blind (B4K-40)"* immediately after *"the finite-difference box counts transfer in no direction"* drops `B4K-40`'s mandatory domain and channel restriction (`CLAIMS_REGISTER.md:691`, step-5 review finding F5): **continuum-background** Dirichlet balls are kernel-blind **in the $v$ channel** only (*"not a statement about the finite-difference box matrices, which use a box-solved background and carry a floating phase-mode zero"*). Also omits `r10 W1` `CONFIRMED-WITH-CORRECTION` on `B4K-39` (`:1405`: $n^-\le 1$ is the irreducible assumed content of the index half of `(A4)` relative to any finite set of finite-radius Dirichlet-ball counts).
- **Severity & rule justification:** Graded **`major`** under Rule A4 because dropping `"continuum-background"` and `"in the v channel"` right next to finite-difference box counts materially alters the domain of `B4K-40` and re-introduces step-5 review finding F5. Per Rule A1, background `OD-010` is exempt.
- **Proposed replacement wording (proposal only):**
  > `- **[OPEN_QUESTION]** OQ-1–OQ-3: whether $n^-$ and $\dim\ker$ of the Dirichlet-box $K_0$ converge to those of $K$, whether (A2) is true, and whether $dQ/d\omega\rvert_{\sigma(\infty)=1}<0$ on the whole branch. Partly answered in the register by step 5 (same-provider review only): for continuum Dirichlet balls $n^-(K_R)$ is nondecreasing and equals $n^-$ for $R\ge R_*$, with $R_*$ unquantified (B4K-36); the finite-difference box counts transfer in no direction by a derived argument (B4K-39, r10 W1 CONFIRMED-WITH-CORRECTION), and continuum-background Dirichlet balls are kernel-blind in the $v$ channel (B4K-40; not a statement about the finite-difference box matrices); (A2) and the (A4) count are reduced to the unevaluated condition $(C_{\rm Rob})$, not answered (B4K-37, B4K-38); (A3) is untouched (B4K-44). B4K-27 stays open. [reg: B4K-27; OPEN_QUESTION; REVIEWED-SAME-PROVIDER] [reg: B4K-36; DERIVATION; REVIEWED-SAME-PROVIDER] [reg: B4K-39; DERIVATION; REVIEWED-SAME-PROVIDER] [reg: B4K-40; DERIVATION; REVIEWED-SAME-PROVIDER] [reg: B4K-37; DERIVATION; REVIEWED-SAME-PROVIDER] [reg: B4K-38; DERIVATION; REVIEWED-SAME-PROVIDER] [reg: B4K-44; OPEN_QUESTION; UNREVIEWED]`

### F5 — `U035` (`§11.4`, `TECHNICAL_REPORT.md:1095`, `B4K-44`)
- **Verdict / Severity / Secondary:** `MISSING-PREMISE` · **`minor`** · secondary: `NONE`
- **Supporting locators:** `publication/2026-12/CLAIMS_REGISTER.md:695,1407–1408`; `research/track-b/B4k-krein-index/xp-verify-step5/REPORT.md:21–22` (task `t1214-db8edc`, 2026-12-15).
- **Finding (`[DERIVATION]`):** (1) Drops `B4K-44`'s exact historical-session scope qualifier *"in the step-5 session"* (`CLAIMS_REGISTER.md:695`) when abbreviating `OQ5-5` as *"the unretrieved functional-analytic facts"*. (2) Omits the `r10 W3` clarification (`:1407`) that $(C_{\rm Rob})$ uses $\theta\in(0,1]$ on the radial space $H^1_{\rm rad}(B_R)^2$.
- **Severity & rule justification:** Re-graded from r0's `STALE-OPEN (major)` to **`MISSING-PREMISE` (`minor`)** under Rules A3(1) and A4: `CLAIMS_REGISTER.md:1408` (`r10 W4`, 2026-12-17) explicitly confirms *"B4K-44 is an OPEN_QUESTION stated without overstatement. No correction."* Therefore Section 11 must not introduce an unregistered partial-answer claim on `OQ5-5`; if narrowing `OQ5-5` is wanted (to reflect Evans Sobolev/Rellich retrieval in `xp-verify` or W1–W3 inline proofs in `xp-verify-step5`), that belongs to a register (`D1`) task first.
- **Proposed replacement wording (proposal only):**
  > `- **[OPEN_QUESTION]** OQ5-1–OQ5-5: whether $(C_{\rm Rob})$ holds for some $R\ge R_{\rm ext}(\theta)$ and $\theta\in(0,1]$ on $H^1_{\rm rad}(B_R)^2$ (r10 W3), a quantitative $R_*$, whether plain Neumann bracketing is lossy, the sign premise (A3), and the functional-analytic facts unretrieved in the step-5 session. [reg: B4K-44; OPEN_QUESTION; UNREVIEWED]`

### F6 — `U044` (`§11.5`, `TECHNICAL_REPORT.md:1107`, `B6C-15`, `B6C-16`)
- **Verdict / Severity / Secondary:** `MISSING-PREMISE` · **`major`** · secondary: `NONE`
- **Supporting locators:** `publication/2026-12/CLAIMS_REGISTER.md:567,667,983`; `research/track-b/B6d-two-body-solver-control/REPORT_STAGE2.md:294`.
- **Finding (`[DERIVATION]`):** Writes unqualified `"(B6C-07 NOT-SUPPORTED)"` (citing `B6C-07` inline without `[reg:]`), omitting the mandatory criterion restriction in `B6D-07` (`:667`), the `r3` note on `B6C-07` (`:983`), and `REPORT_STAGE2.md:294`: `NOT-SUPPORTED` is the verdict under the **pre-registered four-quantity criterion** only, explicitly *not* a verdict on the narrower registered `B6C-07` sentence about interaction energy and its derivative alone (where 0/6 capped vs. 6/6 converged is consistent, though "dominated by" is not tested).
- **Severity & rule justification:** Graded **`major`** under Rule A4 because dropping the four-quantity criterion restriction makes `B6C-07` appear flatly refuted on its narrower registered claim. Per Rule A1, background `OD-007` (governing `B6D-07..12` `UNREVIEWED` status) is exempt.
- **Proposed replacement wording (proposal only):**
  > Replace `"(B6C-07 NOT-SUPPORTED)"` with `"(B6C-07 NOT-SUPPORTED under the pre-registered four-quantity criterion; 0/6 capped vs. 6/6 converged for energy and derivative alone is consistent with the narrower registered sentence, though 'dominated by' is untested)"`.

### F7 — `U047` (`§11.5`, `TECHNICAL_REPORT.md:1110`, `B6C-19`)
- **Verdict / Severity / Secondary:** `MISSING-PREMISE` · **`major`** · secondary: `NONE`
- **Supporting locators:** `publication/2026-12/CLAIMS_REGISTER.md:569,579,719`; `research/track-b/B6c-two-body-force-convergence/REPORT.md:267`; `research/track-b/B6d-two-body-solver-control/xverify-stage2cd-t1217-ccc35d/VERIFICATION.md:206` (2026-12-17).
- **Finding (`[DERIVATION]`):** Links `B6D-36` (*"stage 2d gives this quantity no admissible extrapolation under its frozen rule"*) directly to `B6C-19`'s post-hoc box limits of $F_{\rm corr}/F_N$—which are at **$R_0=30$ and $R_0=36$** (`B6C-09`, `B6c/REPORT.md:267`)—while omitting `B6D-36`'s mandatory numerical-regime restriction **at $R_0=24$ only** (`CLAIMS_REGISTER.md:719`, where stage 2d ran no extrapolation at $R_0=30,36$).
- **Severity & rule justification (and comparison with prior verification):** Graded **`major`** under Rule A4 because `B6C-09`/`B6C-19` and `B6D-36` refer to disjoint separations ($R_0=30,36$ vs. $R_0=24$), and `$R_0=24$` appears nowhere in `§11.5`'s heading or adjacent units. **Recorded disagreement with prior verification:** `research/track-b/B6d-two-body-solver-control/xverify-stage2cd-t1217-ccc35d/VERIFICATION.md:206` classified §11 as *"Consistent"* and logged this same omission as a *"Minor context note: L1081 cites B6D-36 for $F_{\rm corr}/F_N$ without noting stage 2d tested $R_0=24$ only"*. That task screened drafts broadly for contradictions against `B6D-21..37`; under this audit's per-unit `MISSING-PREMISE` rubric (Rule A4), omitting a disjoint numerical-regime restriction across two linked entries (`B6C-19` at $R_0=30,36$ vs. `B6D-36` at $R_0=24$) is `major`.
- **Proposed replacement wording (proposal only):**
  > `- **[OPEN_QUESTION]** Whether the post-hoc box limit of $F_{\rm corr}/F_N$ (at $R_0=30,36$, B6C-09) survives a proper box and grid extrapolation with a converged solver; stage 2d tested $R_0=24$ only and gave this quantity no admissible extrapolation there under its frozen rule ($R_0=30,36$ were not extrapolated). [reg: B6C-19; OPEN_QUESTION; UNREVIEWED] [reg: B6D-36; NUMERICAL_OBSERVATION; UNREVIEWED]`

### F8 — `U048` (`§11.6`, `TECHNICAL_REPORT.md:1114`, `B6D-10`)
- **Verdict / Severity / Secondary:** `MISSING-PREMISE` · **`minor`** · secondary: `NONE`
- **Supporting locators:** `publication/2026-12/CLAIMS_REGISTER.md:572,699,1121,1123,1358`; `research/track-b/B6d-two-body-solver-control/xverify-stage2b/VERIFICATION.md:48` (2026-12-14).
- **Finding (`[DERIVATION]`):** Cites `B6C-12` (inline) and `B6D-16` on tested finite grids while omitting the explicit `r5` citation rule (`:1121,1123`) that `B6C-12` and `B6D-16` be accompanied by the stage-2d joint-limit qualifier (`UNDECIDED` at $R_0=24$, `B6D-31`, and `BC-CONSISTENT-LIMIT`, `B6D-32`; `BC-CONSISTENT-LIMIT` is omitted everywhere in `§11.6`) and `r7` `CONFIRMED_WITH_CAVEATS` on `B6D-16` (`:1358`).
- **Severity & rule justification:** Graded **`minor`** under Rule A4 because `U048` already scopes the failure to *"on the tested finite grids"* and `U053` in the same subsection states stage-2d `UNDECIDED`. Per Rule A1, background `OD-006` (governing stage-2b `UNREVIEWED` status) is exempt.
- **Proposed replacement wording (proposal only):**
  > Append before tags: `"; in the joint $(L,h)$ limit at $R_0=24$ the $D_1/F_{\rm corr}$ bound is UNDECIDED (B6D-31) with BC-CONSISTENT-LIMIT (B6D-32)."`

### F9 — `U051` (`§11.6`, `TECHNICAL_REPORT.md:1117`, `B6D-20`)
- **Verdict / Severity / Secondary:** `MISSING-PREMISE` · **`minor`** · secondary: `NONE`
- **Supporting locators:** `publication/2026-12/CLAIMS_REGISTER.md:703,1125,1362,1420,1423`; `research/track-b/B6d-two-body-solver-control/xverify-stage2cd-t1217-ccc35d/VERIFICATION.md:206` (task `t1217-ccc35d`, 2026-12-17).
- **Finding (`[DERIVATION]`):** While *"the others stay open"* is substantively true for all three remaining `B6D-20` items (rigorous algebraic-error bound `B6D-28`; joint-limit $X_3$ bound `B6D-37`; neglected exterior content and residual drift `B6D-37`), `U051` omits the governing pre-drafting `r5` (`2026-12-12`, `:1125`) and `r7` (`2026-12-14`, `:1362`) partial-answer qualifications: (1) stage 2c tested a tighter stopping tolerance as a proxy on the `G_ref` 0.0015 pp excess (`B6D-27`, insensitive to tested tightening, not a rigorous algebraic-error bound; `B6D-27` is omitted throughout `§11.6`); (2) stage 2d already attempted the joint $(L,h)$ extrapolation at $R_0=24$ (`B6D-30`/`B6D-31` `UNDECIDED`, `B6D-32` `BC-CONSISTENT-LIMIT`, not needing a first pre-registered stage); and (3) `B6D-24`'s companion caveat that neither exterior condition is selected (`B6D-19`).
- **Severity & rule justification (and comparison with prior verification):** Re-graded from r0's `STALE-OPEN (major)` to **`MISSING-PREMISE` (`minor`)** under Rules A3(2) and A4: the governing `"Partly answered"` note (`r5`, `2026-12-12`) **pre-dates** Section 11's `2026-12-14` drafting, `r7` (`:1362`) explicitly confirms *"The joint-limit question stays open"*, stage-2d `UNDECIDED` is explicit two lines later (`U053`), and `B6D-19` is explicit three lines above (`U048`). This revised `minor` grade aligns with `xverify-stage2cd-t1217-ccc35d/VERIFICATION.md:206`, which logged the omitted `B6D-27` proxy as a *"Minor context note"*. Per Rule A1, background `OD-006` and `OD-013` are exempt.
- **Proposed replacement wording (proposal only):**
  > `- **[OPEN_QUESTION]** The stage-2b list: the algebraic-error bound for the two-centre solves (stage 2c tested a tighter stopping tolerance as a proxy, B6D-27, with the G_ref 0.0015 pp excess insensitive, but a rigorous algebraic-error bound stays open, B6D-28), whether the $X_3$ excess at $R_0=24$ persists in the joint $(L,h)$ limit (attempted in stage 2d: UNDECIDED under both conditions, B6D-30/B6D-31, with BC-CONSISTENT-LIMIT, B6D-32; still open, B6D-37), the neglected exterior content and residual drift (still open, B6D-37), and whether the B6c tests and F1 change under the two-centre condition (answered on the tested grids by B6D-22 … B6D-24: they change verdict, failures cannot be stated as condition-independent, and neither condition is selected as correct, B6D-19). [reg: B6D-20; OPEN_QUESTION; UNREVIEWED] [reg: B6D-22; NUMERICAL_OBSERVATION; UNREVIEWED] [reg: B6D-23; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [reg: B6D-24; DERIVATION; REVIEWED-CROSS-PROVIDER]`

### F10 — `U060` (`§11.7`, `TECHNICAL_REPORT.md:1129`, `*Editorial:*` prose line on C1N)
- **Verdict / Severity / Secondary:** `LOCATOR-DRIFT` · **`minor`** · secondary: `NONE`
- **Supporting locators:** `publication/2026-12/CLAIMS_REGISTER.md:115,721–728` (D1 r9, 2026-12-15).
- **Finding (`[DERIVATION]`):** The substantive statement (*"The C1N family has no OPEN_QUESTION entry under the extraction rule"*) remains true in the live register (`C1N-01`–`C1N-08` are all `DERIVATION`), but enumerating the family's rule outputs as `(C1N-01 … C1N-04)` drifted after D1 r9 (2026-12-15) added `C1N-05 … C1N-08` (Section 6 / E2 novelty-matrix rows R3a–R3d).
- **Proposed replacement wording (proposal only):**
  > `*Editorial:* The C1N family has no OPEN_QUESTION entry under the extraction rule; its Track B/C M-FLS/C3 rule outputs (C1N-01 … C1N-04; C1N-05 … C1N-08 were added in D1 r9 for Section 6 / E2) are cited above only where they bear on a C1a question.`

---

## 4. Revision 1 Disposition of Cross-Provider Review Findings (`R1`–`R7`)

| Finding | Severity | Action Taken in Revision 1 |
|---|---|---|
| **`R1`** (`U035` vs. `r10 W4`) | major | Fixed. Added sealed Rule A3(1) in `PREREG_AMENDMENT_R1.md`. Re-graded `U035` from `STALE-OPEN (major)` to `MISSING-PREMISE (minor)` (dropped `"in the step-5 session"` + `r10 W3` $\theta\in(0,1]$). Removed the unregistered partial-answer wording from `F5` and noted that any `OQ5-5` narrowing must go through a register (`D1`) task first. |
| **`R2`** (OD rule & `(A1)` rule inconsistency) | major | Fixed. Sealed explicit Rules A1 (wording-level vs. background-status-level ODs) and A2 (`(A1)` premise) in `PREREG_AMENDMENT_R1.md` and re-applied them uniformly across all 71 units in `units.csv` and `primary_trace.csv`. Dropped background OD-omission reasons from `U019`, `U032`, `U044`, `U048`, `U051`; re-graded `U034` to `FAITHFUL` (tracks `S3C-7`, which does not cite `OD-010`, and `B4K-35` asks about cross-provider review); aligned `U019` and `U061` under Rule A2. |
| **`R3`** (Severity calibration of `U019`, `U020`, `U031`, `U034`, `U047`) | minor | Fixed. Sealed Rule A4 in `PREREG_AMENDMENT_R1.md`. Re-graded `U019`, `U020`, `U031` to `minor` with unit-specific justifications; re-graded `U034` to `FAITHFUL`; retained `U047` as `major` (disjoint $R_0=30,36$ vs. $R_0=24$ regimes) and explicitly recorded the comparison with `xverify-stage2cd-t1217-ccc35d/VERIFICATION.md:206` on both `U047` and `U051`. |
| **`R4`** (`U051` dating & `STALE-OPEN` widening) | minor | Fixed. Sealed Rule A3(2). Corrected the dating of `r5` (`2026-12-12`, pre-drafting), re-graded `U051` to `MISSING-PREMISE (minor)`, and narrowed the defect strictly to the omitted partial-answer qualifiers (`B6D-27` proxy, stage-2d attempt `B6D-30..32`, `B6D-19`) rather than `"the others stay open"`. |
| **`R5`** (`check_tags_locators.py` fail-closed) | minor | Fixed. `check_tags_locators.py` now writes `path_failures` and `CHECK_RESULT=PASS/FAIL` and exits `1` whenever `reg_tag_mismatches > 0`, `len(missing_oq) > 0`, `not unreg_match`, or `path_failures > 0`. Verified exit `1` on a planted `B6D-18` tag-status corruption in `$LAB_SCRATCH`. |
| **`R6`** (`run_compare.py` `__pycache__`) | minor | Fixed. Updated both subprocess invocations in `run_compare.py` from `"-I"` to `"-IB"`. Verified zero `__pycache__` directories or `.pyc` files after execution. |
| **`R7`** (Controls & boilerplate `FAITHFUL` rationales) | suggestion | Addressed. Replaced the boilerplate rationale on all 61 `FAITHFUL` rows in `units.csv` with unit-specific rationales pointing to exact `CLAIMS_REGISTER.md` lines and `primary_trace.csv` rows. Original 16 sealed blind controls are kept intact (preserving cryptographic seal integrity and verified compatible with Rules A1–A4); harder positives and boundary-case negatives are recorded in §9 as a recommendation for future audits. |

---

## 5. Out-of-Extraction-Scope Observations (Section 11 Preamble and Post-12-14 Family Coverage)

`[DERIVATION]` Per `PREREG.md` §3, lines `1046–1048` between `## 11.` and `### 11.1` sit outside `§§11.1–11.9` and are logged separately in `coverage.log` without affecting the 71-unit count. Two post-12-14 editorial drifts appear in line `1048` (recorded here as informational pointers only):
1. Line `1048` says *"Owner decisions `OD-005` … `OD-010` are open"*, lagging later open owner decisions `OD-011`–`OD-015` (see `docs/research/OWNER_DECISIONS.md`).
2. Line `1048` says the D2 r12 consistency-audit findings *"are queued as corrections in `docs/lab/D2_R12_REPORT.md` and are not applied outside this section"*, whereas several queued items (e.g. Q4 in D1 r11 / D2 r17 on `§7.3`/`U7-15`/`U7-38`/`U7-39`; Q1 and Q3 in D3 r4 on the popular article) were subsequently applied outside Section 11.
3. Separately, Track C family `E2s` (`E2S-10`, `OPEN_QUESTION`, added 2026-12-15 in D1 r9 / D2 r14) lives in `§6.7` (`TECHNICAL_REPORT.md:656–658`); Section 11's heading (`L1044`) explicitly restricts Section 11 to `{B1, B2, B4s, B4k, B6, B6c, B6d, C1a, C1N}`, so `E2S-10` is not a missing entry of Section 11, though a future editorial note may wish to cross-reference `§6.7`.
4. Note on `U034` (`B4K-35`, graded `FAITHFUL` in Revision 1): `r10 S3C-7` (`CLAIMS_REGISTER.md:1403`) additionally notes step 3c's same-provider accepting record (`t1212-b1a18a r0`), which a future editorial pass may add optionally for completeness alongside tagging inline `B4K-31`.

---

## 6. Blind Planted Controls Verification

- `[NUMERICAL_OBSERVATION]` (`python3 -IB sim/lab/d2_s11_xverify-t1224-9232a3/build_controls.py` and `unblind_controls.py`; files: `controls_deck.tsv`, `controls_key.csv`, `controls_key.sha256.txt`, `controls_blind_grades.tsv`, `controls_blind_grades.sha256.txt`, `controls.log`) Sixteen planted controls were generated deterministically in r0 (seed `20261224`) by applying controlled mutations to scratch copies of `TECHNICAL_REPORT.md` in `$LAB_SCRATCH/controls_scratch/` and re-extracting through `extract_units.py`: **12 negative controls** (2 `tag_swap_status`, 2 `tag_swap_kind_or_id`, 2 `deleted_premise`, 2 `stale_open_reinsertion`, 2 `overstated_ladder_level`, 2 `dropped_od_dependency`) and **4 positive controls** (unmodified `FAITHFUL` Section 11 units `U002`, `U014`, `U056`, `U067`). All 16 expected labels remain 100% consistent with `PREREG_AMENDMENT_R1.md` Rules A1–A4 (`PREREG_AMENDMENT_R1.md` §4).
- `[MODEL_ASSUMPTION]` **Single-blind grading protocol (preserved unmodified from r0):** `controls_key.csv` was sealed (`c0b7bd76f90a84d457511d9a0735c11eed15d4f439aca3f673c590abe290f42a`) without printing its contents. An isolated, fresh-context read-only `research` subagent (zero shared conversation context; forbidden from reading `controls_key.csv`, `build_controls.py`, `units.csv`, `primary_trace.csv`, `$LAB_SCRATCH`, or `TECHNICAL_REPORT.md` Section 11) graded all 16 opaque items (`CTL-001`–`CTL-016`). Its grades were written to `controls_blind_grades.tsv` and sealed (`7c3a860f73236e083ff7b2543f758c52d59affaa63cdb071d0e7a03384c56b25`) **before** `unblind_controls.py` opened `controls_key.csv`.
- `[NUMERICAL_OBSERVATION]` **Unblinded score (`controls.log`, re-verified in r1):**
  - Both SHA-256 seals: `VERIFIED OK`
  - Negative controls detected: **12/12** (`100%`)
  - Negative controls exact verdict-class match: **12/12** (`100%`)
  - Positive controls graded `FAITHFUL`: **4/4** (`100%`)
  - Overall: **`CONTROLS_RESULT=PASS`** `[scope: 16 planted controls in controls_deck.tsv]`

---

## 7. Model-Assumptions Register (Neutrality Standard §3 — Procedural)

### Model assumptions register — Technical Report Section 11 cross-provider text audit (`research/track-d/D2-s11-xverify-t1224-9232a3/`)

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | None introduced; each audited unit inherits the candidate ontology of its cited register entry | `NOT APPLICABLE` / `INHERITED` (from cited entries) | `PREREG.md` §1; `CLAIMS_REGISTER.md:420` |
| Mathematical model | None introduced; text, tag, and provenance audit of `§§11.1–11.9` against live `CLAIMS_REGISTER.md` (with dated per-entry notes) and primary records | `IMPOSED` (procedural authorities: live register, neutrality standard, sealed `PREREG.md` + `PREREG_AMENDMENT_R1.md`) | `PREREG.md` §§1, 5; `PREREG_AMENDMENT_R1.md` §3 |
| Discretization | Mechanical heading-delimited unit extraction (`extract_units.py`: bullets, table rows, blockquotes, prose; 71 units, 0 unassigned) | `COMPUTATIONAL` (deterministic text parser) | `sim/lab/d2_s11_xverify-t1224-9232a3/extract_units.py` |
| Regulator / cutoff | Closed 7-label verdict set, deterministic tie-breaking precedence, 3-level non-FAITHFUL severity rubric, Rules A1–A4, fixed seed `20261224` for control shuffling | `IMPOSED` (pre-registered + dated-amendment procedural rules) | `PREREG.md` §§4–7; `PREREG_AMENDMENT_R1.md` §3 |
| Boundary conditions | Scope strictly `### 11.1` through `### 11.9` up to `<!-- D2-SECTION-11-END -->`; preamble logged separately; zero edits outside `scope_paths` | `IMPOSED` (task boundary) | `.lab/TASK.json`; `PREREG.md` §3 |
| Other numerical choices | Python 3.14.8 stdlib only (`python3 -IB`), SHA-256 content seals, isolated fresh-context blind subagent for r0 controls grading | `COMPUTATIONAL` | `sim/lab/d2_s11_xverify-t1224-9232a3/README.md` |
| Excitation ladder X0–X5 | X0: N/A · X1: N/A · X2: audited as open (`B4S-27`, `FAITHFUL`) · X3/X4: audited as open/conditional (`B1-17`, `B2-26`, `B4S-19`–`24`, `B4K-17`, `U065`) · X5: audited as untested (`U064`/`U11-2`, `FAITHFUL`) | `NOT APPLICABLE` (no physical model constructed; audits documented ladder claims only) | `MODEL_ASSUMPTIONS_AND_NEUTRALITY.md` §2.2 |
| Geometric facets | dimensionality: N/A · topology: N/A · adjacency: N/A · background: N/A · effective metric: N/A | `NOT APPLICABLE` | `PREREG.md` §1 |
| Result type | Text and provenance verification audit (review only; no new physics, no draft edits, no status changes) | — | `.lab/TASK.json` |
| Scope sentence (N3) | "This audit holds for the text, register tags, and provenance alignment of §§11.1–11.9 of `publication/2026-12/TECHNICAL_REPORT.md` at SHA-256 `a0c90edd...` relative to live `CLAIMS_REGISTER.md` (`7ad4e899...`) and cited primary records; it bears on no physics, on no model's validity, and not on the foundational Dynamic-Space Hypothesis." | — | Standing scope |

---

## 8. Reproducibility, Integrity, and Repository Checks

- `[NUMERICAL_OBSERVATION]` **Independent tally (`tally_check.log`):** `extracted_units=71`, `units_csv_rows=71`, `primary_trace_rows=71`, `validation_errors=0`, `FAITHFUL=61`, `MISSING-PREMISE=9` (`3 major`, `6 minor`), `LOCATOR-DRIFT=1` (`1 minor`), `STALE-OPEN=0`, `OVERSTATED=0`, `TAG-MISMATCH=0`, `TALLY_RESULT=PASS`.
- `[NUMERICAL_OBSERVATION]` **Tag & locator fail-closed check (`locators.log`):** `114/114` tags match, `61/61` OQs covered, `unreg_match=True`, `path_failures=0`, `CHECK_RESULT=PASS` (exit 0). Planted discriminating control in `$LAB_SCRATCH/corrupt_tr.md` (changing `B6D-18` status at `U045 L1108` from `UNREVIEWED` to `REVIEWED-CROSS-PROVIDER`) yielded `reg_tag_mismatches=1`, `CHECK_RESULT=FAIL`, exit `1`.
- `[NUMERICAL_OBSERVATION]` **Two-run byte identity (`run_compare.log`):** Two independent runs of `extract_units.py` and `tally_verdicts.py` (with `python3 -IB`, writing zero `__pycache__` files into `sim/lab/d2_s11_xverify-t1224-9232a3/`) produce byte-identical outputs across all 5 compared streams (`extract`, `coverage`, `tally`, `extract_stdout`, `tally_stdout`; `RUN_COMPARE_RESULT=PASS`).
- `[NUMERICAL_OBSERVATION]` **Input SHA-256 integrity (`inputs_sha256.txt`) and cryptographic seals:** Re-hashed at end of Revision 1; `TECHNICAL_REPORT.md`, `CLAIMS_REGISTER.md`, and `REFERENCES.md` remain byte-identical to their pre-seal digests (0 bytes changed); all four seals (`PREREG.sha256.txt`, `PREREG_AMENDMENT_R1.sha256.txt`, `controls_key.sha256.txt`, `controls_blind_grades.sha256.txt`) verify `OK`.
- `[NUMERICAL_OBSERVATION]` **Repository checks** (executed in an isolated mirror inside `$LAB_SCRATCH/check_mirror` so zero binaries or caches were written into the workspace; toolchain: `Apple clang version 21.0.0 (clang-2100.3.34.2)`, `arm64-apple-darwin25.6.0`, `Python 3.14.8`):
  - `make verify`: `SUMMARY: 30 passed, 0 failed` (exit 0).
  - `make replay-check`: `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`; `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`; `[PASS] --self-test-fail exited with status 1 on single-field boundary corruption (1/82 failed) as required.` (exit 0).

---

## 9. Limitations and Negative Results

1. `[MODEL_ASSUMPTION]` **Chronology self-attestation and r1 post-seal amendment transparency:** Because the sanitized workspace contains no `.git` metadata, the pre-seal chronology of `PREREG.md` (`PREREG.sha256.txt`) and `controls_blind_grades.tsv` (`controls_blind_grades.sha256.txt`) is attested by session transcripts and UTC timestamps while content integrity is verified by `shasum -a 256 -c`. Revision 1's operational clarifications (`PREREG_AMENDMENT_R1.md`, Rules A1–A4) were written post-seal after seeing the full target text and review `.lab/REVIEW.json`; this non-blindness is disclosed explicitly in `PREREG_AMENDMENT_R1.md` §1.
2. `[DERIVATION]` **Negative audit findings (`0 critical`, `0 OVERSTATED`, `0 STALE-OPEN`, `0 TAG-MISMATCH`):** Section 11 exhibits zero register-tag mismatches (`114/114` exact), zero overstatements of physics, excitation-ladder levels, or operational failures, and zero genuine post-12-14 `STALE-OPEN` items under the register's own governing notes and dating (Rule A3). Its 10 non-`FAITHFUL` defects comprise **3 major** omitted domain/criterion/regime restrictions (`U032`, `U044`, `U047`), **6 minor** omitted dated-note/session/parameter qualifiers (`U019`, `U020`, `U031`, `U035`, `U048`, `U051`), and **1 minor** range drift (`U060`), all remediable in a bounded correction-only follow-up task.
3. `[MODEL_ASSUMPTION]` **Controls calibration limitation (`R7`):** The 16 sealed blind controls discriminate blatant planted defects (`12/12`) and short unmodified positives (`4/4`), but do not include long multi-tag positive controls or boundary-case negative controls (e.g., wording-level vs. background-status-level OD omissions). Future audits should include such harder boundary controls at pre-registration time.
4. `[OPEN_QUESTION]` **Open owner decisions untouched:** `OD-005` through `OD-015` remain open and unresolved; any future status promotion of entries cited in Section 11 depends on owner rulings outside this audit's authority.
5. `[MODEL_ASSUMPTION]` **No protected benchmark material inspected:** Protected J2 benchmark submissions are absent from this workspace and are neither accessed nor speculated about.
