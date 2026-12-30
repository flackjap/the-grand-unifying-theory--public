# Known defects and corrections: annex to the provisional drafts (t1230-774401)

**What this is** [MODEL_ASSUMPTION: the snapshot files are authentic; they are pinned by SHA-256 in `data/lab/known_defects_annex-t1230-774401/inputs_sha256_start.txt`]. A reader's list of 33 known, still-live defects in the provisional technical report, article, claims register and the Section 1, 2 and 9 drafts. **This annex changes no draft, register cell, status, checker or owner decision, and grants no clearance.** Every correction below is copied from a committed record field; none was written by this task. Scope (N3): the text and provenance of the drafts only, with no claim about physics, any model class or the foundational hypothesis. Classes are carried as recorded, not re-adjudicated.

**Summary** [NUMERICAL_OBSERVATION; command: `sh sim/lab/known_defects_annex-t1230-774401/run_all.sh`]. Persistence: 2 AMBIGUOUS, 31 PRESENT. Items with a recorded correction: 22 of 33. ERROR-FOUND primary-evidence verdicts: 8 CORRECTION-CONFIRMED.

**How to read an entry** [NUMERICAL_OBSERVATION; same command]. *Defective text* is the exact string searched for; its SHA-256 is of its UTF-8 bytes. *Persistence* is PRESENT (once, at the recorded line), MOVED, ABSENT or AMBIGUOUS (more than one occurrence). *Replaces* is the text the recorded correction replaces, when the record gives it; it can differ in span from the defective text. *Gating* is copied verbatim from the record; "(source field ends here)" marks a record field that ends without terminal punctuation. A *caveat* is a verbatim line from a committed record that qualifies the correction.

## L2V-CR:446: Claims register line 446

[NUMERICAL_OBSERVATION; command: `sh sim/lab/known_defects_annex-t1230-774401/run_all.sh`; row `L2V-CR:446` of `items.csv`]

- **Class (as recorded):** ERROR-FOUND
- **Location:** `publication/2026-12/CLAIMS_REGISTER.md:446`
- **Persistence:** PRESENT (quoted-text source: record:anchor)
- **Source record line:** `data/lab/prereview_defects_r2-t1228-1494b9/verdicts.csv:41`
- **Defective text** (SHA-256 `dde39fada2ffa0fa62958575d82ce338156316f19f677c9cdab76ea04dce8297`):

~~~~text
holds only at the endpoint
~~~~

- **Replaces** (SHA-256 `dde39fada2ffa0fa62958575d82ce338156316f19f677c9cdab76ea04dce8297`):

~~~~text
holds only at the endpoint
~~~~

- **Recorded correction** (from `data/lab/prereview_defects_r2-t1228-1494b9/verdicts.csv:41#correction_new`, type record-field, SHA-256 `c11d81a61e5414a0178c8229f4b760a9cbee0b786311ac6c7783b4b9c95a31fb`):

~~~~text
holds at the endpoint but not at every sample
~~~~

- **Gating owner decision or checker (verbatim):** checker named by record: checker:b2b1_pin_stage(data/lab/prereview_defects_r2-t1228-1494b9/blockers.csv:112) | checker named by record: checker:d3r6_prehash_pin_stage(data/lab/prereview_defects_r2-t1228-1494b9/blockers.csv:113)
- **OD reference reading (as recorded):** n/a (n/a)
- **Independent primary-evidence verdict:** **CORRECTION-CONFIRMED**. Evidence: data/lab/b1/original.txt:35-43; data/lab/b1/timeseries.csv (col core_charge); data/lab/b1/summary.csv (col amplitude). Command: `python3 -I sim/lab/known_defects_annex-t1230-774401/primary_checks.py --root . --items data/lab/known_defects_annex-t1230-774401/items.csv --out data/lab/known_defects_annex-t1230-774401`. Values: see `primary_checks.csv`, row `L2V-CR:446`.

## PC-08: Claims register line 676

[NUMERICAL_OBSERVATION; command: `sh sim/lab/known_defects_annex-t1230-774401/run_all.sh`; row `PC-08` of `items.csv`]

- **Class (as recorded):** S1
- **Location:** `publication/2026-12/CLAIMS_REGISTER.md:676`
- **Persistence:** PRESENT (quoted-text source: record:check_string)
- **Source record line:** `data/lab/prereview_defects-t1227-9a6c4f/ledger.csv:19`
- **Defective text** (SHA-256 `530c214eabfe6a43723f9ad3e1e7cdf125b161fa90ddcc51e3370dd96e7a0091`):

~~~~text
and no purely imaginary eigenvalue with nonpositive Krein signature, in $\mathbf X$.
~~~~

- **Replaces** (SHA-256 `530c214eabfe6a43723f9ad3e1e7cdf125b161fa90ddcc51e3370dd96e7a0091`):

~~~~text
and no purely imaginary eigenvalue with nonpositive Krein signature, in $\mathbf X$.
~~~~

- **Recorded correction** (from `data/lab/prereview_defects-t1227-9a6c4f/ledger.csv:19#new_string`, type record-field, SHA-256 `7a5dd11947a856b607d6269327b98383817bdadaf7df3d4c8663d2f5030804bb`):

~~~~text
and no nonzero purely imaginary eigenvalue with nonpositive Krein signature, in $\mathbf X$ (the eigenvalues $-i\mu$ follow from $i\mu$ by complex conjugation, since $J$ and $L$ are real).
~~~~

- **Gating owner decision or checker (verbatim):** owner decision OD-017 (OPEN); its blocks item(s): Correction of register cells B4K-22, B4K-24, B4K-25 and B4K-28 (C2 r3 proposals PC-01a, PC-04a, PC-05a and PC-08) | checker named by record: checker:L1[LIVE: check_register.py R14/R17/R19/R23/R32 row snapshots, D1 r25 check_applied.py (pins deferred state)] | checker paths (A3 B1 map): check_register.py=sim/lab/d1_register/check_register.py(exists), check_applied.py=sim/lab/d1_r25-t1227-9152cc/check_applied.py(exists)
- **OD reference reading (as recorded):** n/a (n/a)

## V3S-ART:57: Popular-science article line 57

[NUMERICAL_OBSERVATION; command: `sh sim/lab/known_defects_annex-t1230-774401/run_all.sh`; row `V3S-ART:57` of `items.csv`]

- **Class (as recorded):** ERROR-FOUND
- **Location:** `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md:57`
- **Persistence:** PRESENT (quoted-text source: line-only)
- **Source record line:** `data/lab/b2b1_xverify-t1228-a581a6/sentence_verdicts.csv:8`
- **Defective text** (SHA-256 `128a222ba819b9571b282b43f3076d1b1e12f07a923deb08ea5f69539947bbc1`):

~~~~text
An archival single-perturbation run of one lump also needed correcting [reg-unrev: B1-05] [UNREVIEWED – not eligible for release text]. Its historical "charge change below 0.003%" holds only at the final time; the largest excursion during the run exceeds it [reg-unrev: B1-05] [UNREVIEWED – not eligible for release text].
~~~~

- **Recorded correction** (from `data/lab/b2b1_xverify-t1228-a581a6/sentence_verdicts.csv:8#replacement`, type record-field, SHA-256 `6b5720dfb1690407c1f617193a2fa9eacedb5eea3bf759f9ae900abbb837c7f6`):

~~~~text
The core charge changed by less than 0.003% at the final time but the largest sampled excursion exceeded that bound.
~~~~

- **Gating owner decision or checker (verbatim):** no OD and no checker recorded for this item (source field ends here)
- **OD reference reading (as recorded):** n/a (n/a)
- **Independent primary-evidence verdict:** **CORRECTION-CONFIRMED**. Evidence: data/lab/b1/original.txt:35-43; data/lab/b1/timeseries.csv (col core_charge); data/lab/b1/summary.csv (col amplitude). Command: `python3 -I sim/lab/known_defects_annex-t1230-774401/primary_checks.py --root . --items data/lab/known_defects_annex-t1230-774401/items.csv --out data/lab/known_defects_annex-t1230-774401`. Values: see `primary_checks.csv`, row `V3S-ART:57`.

## L2V-ART:57: Popular-science article line 57

[NUMERICAL_OBSERVATION; command: `sh sim/lab/known_defects_annex-t1230-774401/run_all.sh`; row `L2V-ART:57` of `items.csv`]

- **Class (as recorded):** ERROR-FOUND
- **Location:** `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md:57`
- **Persistence:** PRESENT (quoted-text source: record:anchor)
- **Source record line:** `data/lab/prereview_defects_r2-t1228-1494b9/verdicts.csv:72`
- **Defective text** (SHA-256 `2f5548aa97999ca5ee2265a8a1a2894ee9c3ca6d328cafae4c7aad7cbf6ffb79`):

~~~~text
holds only at the final time
~~~~

- **Replaces** (SHA-256 `dd740861fa5a081f558755ed6f3ad811f6b2f5611698d15bfed6abcbbddcd926`):

~~~~text
holds only at the final time;
~~~~

- **Recorded correction** (from `data/lab/prereview_defects_r2-t1228-1494b9/verdicts.csv:72#correction_new`, type record-field, SHA-256 `4803657ec239a3554cc3616ec927ddcf9811adc3def65c53c2ff8f96b9664cd6`):

~~~~text
holds at the final time;
~~~~

- **Gating owner decision or checker (verbatim):** checker named by record: checker:b2b1_pin_stage(data/lab/prereview_defects_r2-t1228-1494b9/blockers.csv:168) | checker named by record: checker:d3r6_prehash_pin_stage(data/lab/prereview_defects_r2-t1228-1494b9/blockers.csv:169)
- **OD reference reading (as recorded):** n/a (n/a)
- **Independent primary-evidence verdict:** **CORRECTION-CONFIRMED**. Evidence: data/lab/b1/original.txt:35-43; data/lab/b1/timeseries.csv (col core_charge); data/lab/b1/summary.csv (col amplitude). Command: `python3 -I sim/lab/known_defects_annex-t1230-774401/primary_checks.py --root . --items data/lab/known_defects_annex-t1230-774401/items.csv --out data/lab/known_defects_annex-t1230-774401`. Values: see `primary_checks.csv`, row `L2V-ART:57`.

## L2V-TR:92: Technical report line 92

[NUMERICAL_OBSERVATION; command: `sh sim/lab/known_defects_annex-t1230-774401/run_all.sh`; row `L2V-TR:92` of `items.csv`]

- **Class (as recorded):** ERROR-FOUND
- **Location:** `publication/2026-12/TECHNICAL_REPORT.md:92`; found on lines 92;743
- **Persistence:** AMBIGUOUS (quoted-text source: record:anchor)
- **Source record line:** `data/lab/prereview_defects_r2-t1228-1494b9/verdicts.csv:4`
- **Defective text** (SHA-256 `dde39fada2ffa0fa62958575d82ce338156316f19f677c9cdab76ea04dce8297`):

~~~~text
holds only at the endpoint
~~~~

- **Replaces** (SHA-256 `dde39fada2ffa0fa62958575d82ce338156316f19f677c9cdab76ea04dce8297`):

~~~~text
holds only at the endpoint
~~~~

- **Recorded correction** (from `data/lab/prereview_defects_r2-t1228-1494b9/verdicts.csv:4#correction_new`, type record-field, SHA-256 `c11d81a61e5414a0178c8229f4b760a9cbee0b786311ac6c7783b4b9c95a31fb`):

~~~~text
holds at the endpoint but not at every sample
~~~~

- **Gating owner decision or checker (verbatim):** owner decision OD-016 (OPEN); its blocks item(s): Correction-only application of the twelve deferred B6d algebraic-error report lines and the r31 header note / Consistent B6d solver-error wording in technical report §§4.5, 7.2, 7.3, 7.12, 8 and 11.6 for the 12-28 review package | owner decision OD-017 (OPEN); its blocks item(s): Correction of register cells B4K-22, B4K-24, B4K-25 and B4K-28 (C2 r3 proposals PC-01a, PC-04a, PC-05a and PC-08) / Removal of D1 r25 divergence items 3 and 4 (article line 81 and the report versus register B4K-24 and B4K-25) / Any future correction-only edit to a register Claim cell frozen by the r (source field ends here)
- **OD reference reading (as recorded):** n/a (n/a)
- **Independent primary-evidence verdict:** **CORRECTION-CONFIRMED**. Evidence: data/lab/b1/original.txt:35-43; data/lab/b1/timeseries.csv (col core_charge); data/lab/b1/summary.csv (col amplitude). Command: `python3 -I sim/lab/known_defects_annex-t1230-774401/primary_checks.py --root . --items data/lab/known_defects_annex-t1230-774401/items.csv --out data/lab/known_defects_annex-t1230-774401`. Values: see `primary_checks.csv`, row `L2V-TR:92`.

## L2V-TR:743: Technical report line 743

[NUMERICAL_OBSERVATION; command: `sh sim/lab/known_defects_annex-t1230-774401/run_all.sh`; row `L2V-TR:743` of `items.csv`]

- **Class (as recorded):** ERROR-FOUND
- **Location:** `publication/2026-12/TECHNICAL_REPORT.md:743`
- **Persistence:** PRESENT (quoted-text source: record:anchor)
- **Source record line:** `data/lab/prereview_defects_r2-t1228-1494b9/verdicts.csv:17`
- **Defective text** (SHA-256 `11f1cb184d325179e6b3bc793a59b7d5cca9169e79cf2d871b593982c889e0bb`):

~~~~text
holds only at the endpoint, also under every perturbed control
~~~~

- **Replaces** (SHA-256 `1a569de43d3e8c1c63004fdb96a06923f0493d0b01177c035f6ca8edf38068a4`):

~~~~text
holds only at the endpoint, also
~~~~

- **Recorded correction** (from `data/lab/prereview_defects_r2-t1228-1494b9/verdicts.csv:17#correction_new`, type record-field, SHA-256 `c746c97e18c8530f00161cc61481c90d8e64d4600e17c7ae1d39c2f3a525fd87`):

~~~~text
holds at the endpoint but not at every sample, also
~~~~

- **Gating owner decision or checker (verbatim):** owner decision OD-016 (OPEN); its blocks item(s): Correction-only application of the twelve deferred B6d algebraic-error report lines and the r31 header note / Consistent B6d solver-error wording in technical report §§4.5, 7.2, 7.3, 7.12, 8 and 11.6 for the 12-28 review package | owner decision OD-017 (OPEN); its blocks item(s): Correction of register cells B4K-22, B4K-24, B4K-25 and B4K-28 (C2 r3 proposals PC-01a, PC-04a, PC-05a and PC-08) / Removal of D1 r25 divergence items 3 and 4 (article line 81 and the report versus register B4K-24 and B4K-25) / Any future correction-only edit to a register Claim cell frozen by the r (source field ends here)
- **OD reference reading (as recorded):** n/a (n/a)
- **Independent primary-evidence verdict:** **CORRECTION-CONFIRMED**. Evidence: data/lab/b1/original.txt:35-43; data/lab/b1/timeseries.csv (col core_charge); data/lab/b1/summary.csv (col amplitude). Command: `python3 -I sim/lab/known_defects_annex-t1230-774401/primary_checks.py --root . --items data/lab/known_defects_annex-t1230-774401/items.csv --out data/lab/known_defects_annex-t1230-774401`. Values: see `primary_checks.csv`, row `L2V-TR:743`.

## N8-S2-L70: `research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md` line 70

[NUMERICAL_OBSERVATION; command: `sh sim/lab/known_defects_annex-t1230-774401/run_all.sh`; row `N8-S2-L70` of `items.csv`]

- **Class (as recorded):** ERROR-FOUND
- **Location:** `research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md:70`
- **Persistence:** PRESENT (quoted-text source: record:quoted_text)
- **Source record line:** `data/lab/s1s2_persistence_xverify-t1229-7a8fb1/verdicts.csv:20`
- **Defective text** (SHA-256 `8bb7164fd7d9b8a8584d5d8dc31883d445d300b9d10f616f26fe09a2f3738875`):

~~~~text
- **[NUMERICAL_OBSERVATION]** CONFLICT P153 (discretisation, rule R3): §4.2 (`publication/2026-12/TECHNICAL_REPORT.md:375`) says "$h\in\{0.32,0.25,0.16\}$", while the register (`publication/2026-12/CLAIMS_REGISTER.md:712`, B6D-29) records stage 2d "on the nine grids $(L_\rho,L_z)=s(64,80)$, $s\in\{1,1.25,1.5\}$, $h\in\{0.25,0.20,0.16\}$"; $h=0.20$ is outside the §4.2 set. [reg: B6D-29; NUMERICAL_OBSERVATION; UNREVIEWED] [unreg: U2-11]
~~~~

- **Recorded correction** (from `data/lab/s1s2_persistence_xverify-t1229-7a8fb1/verdicts.csv:20#proposed_wording`, type record-field, SHA-256 `a003f8777d074de7a2d4ff4bf5d5706dbd16126bd3ce979bea41e947420624fd`):

~~~~text
PROPOSED, NOT APPLIED: Qualify S2-L70 as a historical pre-r30 audit conflict resolved in TR §4.2 by D2 r30 (t1224-90a972): 'Historical pre-r30 CONFLICT P153 (discretisation, rule R3; resolved in live §4.2 by D2 r30): the pre-r30 §4.2 text listed only "$h\in\{0.32,0.25,0.16\}$", whereas live §4.2 (`publication/2026-12/TECHNICAL_REPORT.md:375`) now adds "$h\in\{0.25,0.20,0.16\}$ on the B6d stage-2c/2d $(L,h)$ ladder", covering the $h=0.20$ spacing in `publication/2026-12/CLAIMS_REGISTER.md:712` (B6D-29).' (Preserve existing bold label and [reg: B6D-29; ...] [unreg: U2-11] tags.)
~~~~

- **Gating owner decision or checker (verbatim):** [INDIRECT: OD-006 is an indirect, ID-level OD reference per the source; the source states no OPEN OD covers these lines directly] owner decision OD-006 (OPEN); its blocks item(s): Register promotion of B6D-13…B6D-20 (D1) / Review status of the boundary-sensitivity caveat in technical report §4.5 and §7.2 and in the article's §5 (source field ends here)
- **OD reference reading (as recorded):** INDIRECT-PER-SOURCE (OD-006)
- **Independent primary-evidence verdict:** **CORRECTION-CONFIRMED**. Evidence: publication/2026-12/TECHNICAL_REPORT.md:375; publication/2026-12/CLAIMS_REGISTER.md:712; publication/2026-12/TECHNICAL_REPORT.md:375; data/lab/b6d/stage2d/ladder.csv (cols grid,s,h,bc,conv). Command: `python3 -I sim/lab/known_defects_annex-t1230-774401/primary_checks.py --root . --items data/lab/known_defects_annex-t1230-774401/items.csv --out data/lab/known_defects_annex-t1230-774401`. Values: see `primary_checks.csv`, row `N8-S2-L70`.

## N8-S2-L71: `research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md` line 71

[NUMERICAL_OBSERVATION; command: `sh sim/lab/known_defects_annex-t1230-774401/run_all.sh`; row `N8-S2-L71` of `items.csv`]

- **Class (as recorded):** ERROR-FOUND
- **Location:** `research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md:71`
- **Persistence:** PRESENT (quoted-text source: record:quoted_text)
- **Source record line:** `data/lab/s1s2_persistence_xverify-t1229-7a8fb1/verdicts.csv:21`
- **Defective text** (SHA-256 `b4595fa1c35d9ce391be8caa73adc0e143e6fb09c5f69c5e8514a249a8831177`):

~~~~text
- **[NUMERICAL_OBSERVATION]** CONFLICT P161 (box, rule R3): §4.2 (`publication/2026-12/TECHNICAL_REPORT.md:376`) says "Finite box $L_\rho\in\{52,64,80\}$, $L_z\in\{60,80\}$", while the same B6D-29 scope cell (`publication/2026-12/CLAIMS_REGISTER.md:712`), "on the nine grids $(L_\rho,L_z)=s(64,80)$, $s\in\{1,1.25,1.5\}$", gives $L_\rho=96$ (at $s=1.5$) and $L_z\in\{100,120\}$ (at $s=1.25$ and $1.5$), both outside the §4.2 sets. [reg: B6D-29; NUMERICAL_OBSERVATION; UNREVIEWED] [unreg: U2-11]
~~~~

- **Recorded correction** (from `data/lab/s1s2_persistence_xverify-t1229-7a8fb1/verdicts.csv:21#proposed_wording`, type record-field, SHA-256 `c16652d14cbe3fd74e72b18e48dc38aff8106a1a71dc7c5dae1c2abe1cac2a83`):

~~~~text
PROPOSED, NOT APPLIED: Replace the broken quote and superseded present-tense conflict claim on SECTION2_DRAFT.md:71 with: 'Historical pre-r30 CONFLICT P161 (box, rule R3; resolved in live §4.2 by D2 r30): the pre-r30 §4.2 text listed only $L_\rho\in\{52,64,80\}$, $L_z\in\{60,80\}$, whereas live §4.2 (`publication/2026-12/TECHNICAL_REPORT.md:376`) now lists "stage-2c/2d ladder $(L_\rho,L_z)=s(64,80)$ with $s\in\{1,1.25,1.5\}$, up to $(96,120)$", covering the B6D-29 scope cell (`publication/2026-12/CLAIMS_REGISTER.md:712`, "on the nine grids $(L_\rho,L_z)=s(64,80)$, $s\in\{1,1.25,1.5\}$").' (Preserve existing bold label and [reg: B6D-29; ...] [unreg: U2-11] tags.)
~~~~

- **Gating owner decision or checker (verbatim):** [INDIRECT: OD-006 is an indirect, ID-level OD reference per the source; the source states no OPEN OD covers these lines directly] owner decision OD-006 (OPEN); its blocks item(s): Register promotion of B6D-13…B6D-20 (D1) / Review status of the boundary-sensitivity caveat in technical report §4.5 and §7.2 and in the article's §5 (source field ends here)
- **OD reference reading (as recorded):** INDIRECT-PER-SOURCE (OD-006)
- **Independent primary-evidence verdict:** **CORRECTION-CONFIRMED**. Evidence: publication/2026-12/TECHNICAL_REPORT.md:376; publication/2026-12/CLAIMS_REGISTER.md:712; publication/2026-12/TECHNICAL_REPORT.md (whole file); data/lab/b6d/stage2d/ladder.csv (cols grid,s,h,bc,conv); data/lab/b6d/stage2d/ck_rows.csv (cols Lrho,Lz_req). Command: `python3 -I sim/lab/known_defects_annex-t1230-774401/primary_checks.py --root . --items data/lab/known_defects_annex-t1230-774401/items.csv --out data/lab/known_defects_annex-t1230-774401`. Values: see `primary_checks.csv`, row `N8-S2-L71`.

## N8-S2-L73: `research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md` line 73

[NUMERICAL_OBSERVATION; command: `sh sim/lab/known_defects_annex-t1230-774401/run_all.sh`; row `N8-S2-L73` of `items.csv`]

- **Class (as recorded):** ERROR-FOUND
- **Location:** `research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md:73`
- **Persistence:** PRESENT (quoted-text source: record:quoted_text)
- **Source record line:** `data/lab/s1s2_persistence_xverify-t1229-7a8fb1/verdicts.csv:22`
- **Defective text** (SHA-256 `5d404fef127ee1383a693d8d97c1d5d52cded57102a4740f415925172b6a4ae0`):

~~~~text
- **[NUMERICAL_OBSERVATION]** Post-hoc, not pre-registered (revision r1, review finding F2; outside the 61-statement inventory, so not part of the tally): §4.2 (`publication/2026-12/TECHNICAL_REPORT.md:369`, :377) stops at stage 2b, but stage 2c also re-scores under both exterior conditions (`publication/2026-12/CLAIMS_REGISTER.md:705`, B6D-22: "B6c tests re-scored under the two-centre condition on the committed stage `2b` data") and ran a partial joint $(L,h)$ ladder (`publication/2026-12/CLAIMS_REGISTER.md:708`, B6D-25: "3 of 9 pre-registered grids not run under the budget rule"; :710, B6D-27: "the S125_H20 ladder solves"). By its name, `S125_H20` is the $s=1.25$, $h=0.20$ grid, outside the §4.2 sets. B6c also has an unscored grid `G_r40` (`publication/2026-12/CLAIMS_REGISTER.md:563`, B6C-03). The register does not state its $L_\rho$, which by its name would be 40, outside $\{52,64,80\}$. So B6D-21 … B6D-28 are, like stage 2d, to be read with their own scope cells. [reg: B6D-22; NUMERICAL_OBSERVATION; UNREVIEWED] [reg: B6D-25; NUMERICAL_OBSERVATION; UNREVIEWED] [unreg: U2-14]
~~~~

- **Recorded correction** (from `data/lab/s1s2_persistence_xverify-t1229-7a8fb1/verdicts.csv:22#proposed_wording`, type record-field, SHA-256 `4e130d6c1102d2648f0908a1eab57843d40b174b21411be9eee8fe6ad2bc9e1f`):

~~~~text
PROPOSED, NOT APPLIED: Revise SECTION2_DRAFT.md:73 to distinguish the still-unupdated caption at TR:369 from the D2 r30 updates to TR:375-377: state that the §4.2 caption (`publication/2026-12/TECHNICAL_REPORT.md:369`) still names only `sim/lab/b6d/` and `sim/lab/b6d/stage2b/` (open follow-up R30-L369), whereas live §4.2 table rows (`:375`, `:376`, `:377`) were updated by D2 r30 to cover B6c $L_\rho=40$, the stage-2c/2d $(L,h)$ ladder including `S125_H20` ($s=1.25, h=0.20$), and both exterior conditions in stages 2c and 2d; keep the verified REG:705 (B6D-22), REG:708 (B6D-25), REG:710 (B6D-27), REG:563 (B6C-03) citations and existing tags unchanged.
~~~~

- **Gating owner decision or checker (verbatim):** [INDIRECT: OD-006 is an indirect, ID-level OD reference per the source; the source states no OPEN OD covers these lines directly] owner decision OD-006 (OPEN); its blocks item(s): Register promotion of B6D-13…B6D-20 (D1) / Review status of the boundary-sensitivity caveat in technical report §4.5 and §7.2 and in the article's §5 (source field ends here)
- **OD reference reading (as recorded):** INDIRECT-PER-SOURCE (OD-006)
- **Independent primary-evidence verdict:** **CORRECTION-CONFIRMED**. Evidence: publication/2026-12/TECHNICAL_REPORT.md:369; publication/2026-12/TECHNICAL_REPORT.md:369; publication/2026-12/TECHNICAL_REPORT.md:369; publication/2026-12/TECHNICAL_REPORT.md:375; publication/2026-12/TECHNICAL_REPORT.md:376; publication/2026-12/TECHNICAL_REPORT.md:377; publication/2026-12/CLAIMS_REGISTER.md:705; publication/2026-12/CLAIMS_REGISTER.md:708; publication/2026-12/CLAIMS_REGISTER.md:710; publication/2026-12/CLAIMS_REGISTER.md:563; publication/2026-12/CLAIMS_REGISTER.md:563; data/lab/b6d/stage2d/ladder.csv (cols grid,s,h,bc,conv); data/lab/b6d/stage2c/ladder.csv (cols grid,bc); data/lab/b6c/configs.csv (cols grid,Lrho). Command: `python3 -I sim/lab/known_defects_annex-t1230-774401/primary_checks.py --root . --items data/lab/known_defects_annex-t1230-774401/items.csv --out data/lab/known_defects_annex-t1230-774401`. Values: see `primary_checks.csv`, row `N8-S2-L73`.

## S9-OPEN8: `research/track-d/D2-section9-t1218-fb2b1d/SECTION9_DRAFT.md` line 92

[NUMERICAL_OBSERVATION; command: `sh sim/lab/known_defects_annex-t1230-774401/run_all.sh`; row `S9-OPEN8` of `items.csv`]

- **Class (as recorded):** S1
- **Location:** `research/track-d/D2-section9-t1218-fb2b1d/SECTION9_DRAFT.md:92`
- **Persistence:** PRESENT (quoted-text source: record:check_string)
- **Source record line:** `data/lab/prereview_defects-t1227-9a6c4f/ledger.csv:34`
- **Defective text** (SHA-256 `eaa6eebdf37ab40d8492d770ec23ccf89206c0b27041421a579b6dbb0a87be4e`):

~~~~text
[[R:owner_decision_count:open=8]]
~~~~

- **Recorded correction:** no recorded correction. Recorded reason (verbatim, from `data/lab/prereview_defects-t1227-9a6c4f/ledger.csv:34#description+source_wording`):

~~~~text
Section 9 says the register has open=8; live register has 12 open | source_wording: RELEASE_INVENTORY_2026-12-26.md:8 'a stale tally-derived count presented as the register's current state ... candidate target for the later correction-only task'
~~~~

- **Gating owner decision or checker (verbatim):** checker named by record: checker:L1[LIVE: check_section9.py rule S3 (binds the number to the t1218 tally: 'does not match tally (8)'), check_r33p Q10 S9 pin] | checker paths (A3 B1 map): check_section9.py=sim/lab/d2_report/section9-t1218-fb2b1d/check_section9.py(exists)
- **OD reference reading (as recorded):** n/a (n/a)

## C1N-04-CELL: Claims register line 724

[NUMERICAL_OBSERVATION; command: `sh sim/lab/known_defects_annex-t1230-774401/run_all.sh`; row `C1N-04-CELL` of `items.csv`]

- **Class (as recorded):** MISSING-PREMISE
- **Location:** `publication/2026-12/CLAIMS_REGISTER.md:724`
- **Persistence:** PRESENT (quoted-text source: line-only)
- **Source record line:** `data/lab/c1n04_xverify-t1228-9656a5/verdicts.csv:2`
- **Defective text** (SHA-256 `3b5d40ad0f374778fc872c54e587be2d3226f45caa18fbe642b93fd55fe29225`):

~~~~text
| C1N-04 | C1 novelty matrix, row R2b (C3 lattice operator), rule output **UNRESOLVED (rule gap, I3)** for the full row: the row bundles a stencil computation, imposed penalty values and a removal statement whose truth depends on a construction the statement does not specify, and the pre-registered rule has no step for such a bundle. The matrix withdraws its earlier reason I2 (UNRESOLVED because removal is refuted). **Negative result (scoped):** for C3's implemented unprojected, penalised velocity-Verlet dynamics, the penalties do not keep the evolution on the constraint surface $\Delta_iE_{ij}=0$, so they do not remove the longitudinal modes. In projected transverse dynamics, which C3 does not implement, removal holds by construction, in the role of a Gauss-law constraint. Constraint removal is therefore construction-dependent. Sub-results: the bare stencil algebra is REFORMULATED-type given the C3 stencil as a premise, and the penalties are `IMPOSED`. No row-level extension or novelty is claimed. | DERIVATION | C3's constructed tensor-link operator with its imposed penalties only (a physical lattice premise, N2); not lattice models in general, not the foundational hypothesis. | `research/track-c/C1-novelty-matrix/NOVELTY_MATRIX.md:379`, `research/track-c/C1-novelty-matrix/NOVELTY_MATRIX.md:409–416`, `research/track-c/C1-novelty-matrix/NOVELTY_MATRIX.md:460`, `research/track-c/C1-novelty-matrix/NOVELTY_MATRIX.md:471` | UNREVIEWED | PN-C1N-R4 |
~~~~

- **Recorded correction** (from `data/lab/c1n04_xverify-t1228-9656a5/verdicts.csv:2#proposed_minimal_wording`, type record-field, SHA-256 `dec6d47807afb87297bdea499db7836424b3deb113d02f7657c5124efcf5fc80`):

~~~~text
Replace the Negative result sentence with: "Negative result (scoped): for C3's implemented unprojected, penalised velocity-Verlet update rule (sim/c3_emergent_spin2.cpp:202-235), the penalties do not preserve the constraint surface \Delta_i E_{ij} = 0 for general initial data on that surface (e.g. h = diag(f(z),f(z),0), E = 0 with non-constant f excites E_{zz} and \Delta_z E_{zz} != 0 on step 1). In the spectrum of the unprojected penalised operator, three longitudinal modes remain present as gapless propagating modes (and one becomes tachyonic for \tilde{k}^2 > 38/5 in the 3D Brillouin zone), while the trace-dominated mode is gapped (\omega^2 -> 12). By contrast, the TT-initialised 1D z-packet simulation C3 actually executed (TEST C3-2) stayed identically on Tr h = 0, h_{long} = 0, and \Delta_i E_{ij} = 0 because the TT subspace is an exact invariant subspace of the linear packet operator, not because the penalties enforced the constraint; in addition, the packet code's yz/zx divergence-penalty stiffness is twice that of the spectral matrix."
~~~~

- **Gating owner decision or checker (verbatim):** record note (A4 C3): additive note publication/2026-12/CLAIMS_REGISTER.md:1532 (t1228-9fb17b, accepted cross-provider=yes) supplies the premise; cell unchanged (source field ends here)
- **OD reference reading (as recorded):** n/a (n/a)

## N5-U019: Technical report line 1076

[NUMERICAL_OBSERVATION; command: `sh sim/lab/known_defects_annex-t1230-774401/run_all.sh`; row `N5-U019` of `items.csv`]

- **Class (as recorded):** MISSING-PREMISE
- **Location:** `publication/2026-12/TECHNICAL_REPORT.md:1076`
- **Persistence:** PRESENT (quoted-text source: line-only)
- **Source record line:** `data/lab/d2_s11_xverify-t1224-9232a3/units.csv:20`
- **Defective text** (SHA-256 `b562ad2e5b2ea5161ca8ecabeaaf1af9d284cf3bc22347641abf40fdd3c56387`):

~~~~text
- **[OPEN_QUESTION]** A rigorous $l=0$ count. The register gives a conditional answer: under (A1)–(A3), with (A4) for the zero count, B4K-25 states the continuum count in the energy space $\mathbf X$, and B4K-22 identifies the index theorem; (A2)–(A4) are assumed, not derived, so the count is conditional, not unconditional. [reg: B4S-23; OPEN_QUESTION; UNREVIEWED] [reg: B4K-25; CONDITIONAL_CONSTRUCTION; REVIEWED-SAME-PROVIDER] [reg: B4K-26; MODEL_ASSUMPTION; UNREVIEWED]
~~~~

- **Recorded correction:** no recorded correction. Recorded reason (verbatim, from `data/lab/d2_s11_xverify-t1224-9232a3/units.csv:20#rationale`):

~~~~text
Conflates finite-matrix B4K-22 with continuum count B4K-25 inside the continuum clause (omitting r4 note that BJK fails in L^2 per B4K-23 and continuum count uses Lin-Zeng per B4K-24, plus r3 finite-matrix B4K-01/B4K-12 split and r7 CONFIRMED-WITH-CORRECTION on B4K-25); graded minor under Rule A4 because U005 already names B4K-24 and the conditional-not-unconditional conclusion stands. Per Rule A2, '(A2)-(A4) are assumed, not derived' copies B4K-25 verbatim and is not faulted; per Rule A1, background OD-010 is exempt.
~~~~

- **Gating owner decision or checker (verbatim):** no OD and no checker recorded for this item (source field ends here)
- **OD reference reading (as recorded):** n/a (n/a)

## N5-U020: Technical report line 1077

[NUMERICAL_OBSERVATION; command: `sh sim/lab/known_defects_annex-t1230-774401/run_all.sh`; row `N5-U020` of `items.csv`]

- **Class (as recorded):** MISSING-PREMISE
- **Location:** `publication/2026-12/TECHNICAL_REPORT.md:1077`
- **Persistence:** PRESENT (quoted-text source: line-only)
- **Source record line:** `data/lab/d2_s11_xverify-t1224-9232a3/units.csv:21`
- **Defective text** (SHA-256 `db23421720d5332ddd5505816e6371d99eb723af61025fd5069a1e4702d73693`):

~~~~text
- **[OPEN_QUESTION]** The continuum Jordan-chain structure and zero-eigenvalue multiplicity of the $l=0$ phase mode. Conditional answer in the register: under (A1)–(A3), B4K-25 takes the zero-mode term from the generalized kernel $\mathrm{span}\{(\Phi,0),(X_1,\Phi)\}$ in $\mathbf X$. [reg: B4S-24; OPEN_QUESTION; REVIEWED-CROSS-PROVIDER] [reg: B4K-25; CONDITIONAL_CONSTRUCTION; REVIEWED-SAME-PROVIDER]
~~~~

- **Recorded correction:** no recorded correction. Recorded reason (verbatim, from `data/lab/d2_s11_xverify-t1224-9232a3/units.csv:21#rationale`):

~~~~text
Omits governing r7 CONFIRMED-WITH-CORRECTION qualifications on B4K-25 directly affecting the zero-mode/Jordan-chain clause (phase zero separated via quotient E_0/ker L with form matrix [Q'], bounded weak pairing admitting Coulombic derivative tail, fixed-asymptote (A1) into H^1_rad x dot-H^1_rad); graded minor under Rule A4 because U020 is already explicitly scoped to X and states 'Conditional answer ... under (A1)-(A3)' (r4 other-spaces note is context, not a missing premise of the X-scoped statement).
~~~~

- **Gating owner decision or checker (verbatim):** no OD and no checker recorded for this item (source field ends here)
- **OD reference reading (as recorded):** n/a (n/a)

## N5-U031: Technical report line 1091

[NUMERICAL_OBSERVATION; command: `sh sim/lab/known_defects_annex-t1230-774401/run_all.sh`; row `N5-U031` of `items.csv`]

- **Class (as recorded):** MISSING-PREMISE
- **Location:** `publication/2026-12/TECHNICAL_REPORT.md:1091`
- **Persistence:** PRESENT (quoted-text source: line-only)
- **Source record line:** `data/lab/d2_s11_xverify-t1224-9232a3/units.csv:32`
- **Defective text** (SHA-256 `e0da7b3890f8491237a0273e8132abf40cb873ed41994025b2c7f1fe72265a60`):

~~~~text
- **[OPEN_QUESTION]** Whether Theorem T is new. The register answers it in B4K-22: a special case of a published index theorem, not new as a theorem; B4K-22 keeps the status the register gives it while `OD-010` is open. [reg: B4K-20; OPEN_QUESTION; UNREVIEWED] [reg: B4K-22; DERIVATION; REVIEWED-SAME-PROVIDER]
~~~~

- **Recorded correction:** no recorded correction. Recorded reason (verbatim, from `data/lab/d2_s11_xverify-t1224-9232a3/units.csv:32#rationale`):

~~~~text
Cites B4K-22 as answering B4K-20 without flagging the governing r7 ERROR-FOUND normalization correction on B4K-20/B4K-22 (D=S/||Phi||^2 withdrawing 'factor one') and r12 locator correction (BJK (3.9) not (3.8)); graded minor under Rule A4 because U031 asserts only 'not new as a theorem' (which r7 confirms stands) and never repeats the withdrawn 'factor one' or (3.8) locator.
~~~~

- **Gating owner decision or checker (verbatim):** no OD and no checker recorded for this item (source field ends here)
- **OD reference reading (as recorded):** n/a (n/a)

## N5-U032: Technical report line 1092

[NUMERICAL_OBSERVATION; command: `sh sim/lab/known_defects_annex-t1230-774401/run_all.sh`; row `N5-U032` of `items.csv`]

- **Class (as recorded):** MISSING-PREMISE
- **Location:** `publication/2026-12/TECHNICAL_REPORT.md:1092`
- **Persistence:** PRESENT (quoted-text source: line-only)
- **Source record line:** `data/lab/d2_s11_xverify-t1224-9232a3/units.csv:33`
- **Defective text** (SHA-256 `00d2eb8d7c57420a0898233da6ce35569b0d91a8b9278f8d754558632edcfda6`):

~~~~text
- **[OPEN_QUESTION]** `OQ-1`–`OQ-3`: whether $n^-$ and $\dim\ker$ of the Dirichlet-box $K_0$ converge to those of $K$, whether (A2) is true, and whether $dQ/d\omega\rvert_{\sigma(\infty)=1}<0$ on the whole branch. Partly answered in the register by step `5` (same-provider review only): for continuum Dirichlet balls $n^-(K_R)$ is nondecreasing and equals $n^-$ for $R\ge R_*$, with $R_*$ unquantified (B4K-36); the finite-difference box counts transfer in no direction by a derived argument (B4K-39), and Dirichlet balls are kernel-blind (B4K-40); (A2) and the (A4) count are reduced to the unevaluated condition $(C_{\rm Rob})$, not answered (B4K-37, B4K-38); (A3) is untouched (B4K-44). B4K-27 stays open. [reg: B4K-27; OPEN_QUESTION; REVIEWED-SAME-PROVIDER] [reg: B4K-36; DERIVATION; REVIEWED-SAME-PROVIDER] [reg: B4K-39; DERIVATION; REVIEWED-SAME-PROVIDER] [reg: B4K-40; DERIVATION; REVIEWED-SAME-PROVIDER] [reg: B4K-37; DERIVATION; REVIEWED-SAME-PROVIDER] [reg: B4K-38; DERIVATION; REVIEWED-SAME-PROVIDER] [reg: B4K-44; OPEN_QUESTION; UNREVIEWED]
~~~~

- **Recorded correction:** no recorded correction. Recorded reason (verbatim, from `data/lab/d2_s11_xverify-t1224-9232a3/units.csv:33#rationale`):

~~~~text
States unqualified 'Dirichlet balls are kernel-blind (B4K-40)' immediately after finite-difference box counts, dropping B4K-40's mandatory domain/channel restriction to continuum-background Dirichlet balls in the v channel only (step-5 review finding F5: not a statement about finite-difference box matrices); also omits r10 W1 CONFIRMED-WITH-CORRECTION on B4K-39 (index half of (A4) relative to finite sets of finite-radius Dirichlet counts). Graded major under Rule A4 for dropping a mandatory domain/channel restriction; per Rule A1, background OD-010 is exempt.
~~~~

- **Gating owner decision or checker (verbatim):** no OD and no checker recorded for this item (source field ends here)
- **OD reference reading (as recorded):** n/a (n/a)

## N5-U035: Technical report line 1095

[NUMERICAL_OBSERVATION; command: `sh sim/lab/known_defects_annex-t1230-774401/run_all.sh`; row `N5-U035` of `items.csv`]

- **Class (as recorded):** MISSING-PREMISE
- **Location:** `publication/2026-12/TECHNICAL_REPORT.md:1095`
- **Persistence:** PRESENT (quoted-text source: line-only)
- **Source record line:** `data/lab/d2_s11_xverify-t1224-9232a3/units.csv:36`
- **Defective text** (SHA-256 `4af91b0c9af405c42b36de51548e46c70dcd8376282ad06c33bf3db1455dfa18`):

~~~~text
- **[OPEN_QUESTION]** `OQ5-1`–`OQ5-5`: whether $(C_{\rm Rob})$ holds for some $R$ and $\theta$, a quantitative $R_*$, whether plain Neumann bracketing is lossy, the sign premise (A3), and the unretrieved functional-analytic facts. [reg: B4K-44; OPEN_QUESTION; UNREVIEWED]
~~~~

- **Recorded correction:** no recorded correction. Recorded reason (verbatim, from `data/lab/d2_s11_xverify-t1224-9232a3/units.csv:36#rationale`):

~~~~text
Drops B4K-44's 'in the step-5 session' scope qualifier on OQ5-5 ('the unretrieved functional-analytic facts') and omits the r10 W3 parameter/space clarification theta in (0,1] on H^1_rad(B_R)^2 for (C_Rob); NOT STALE-OPEN under Rule A3(1) because governing r10 W4 (CLAIMS_REGISTER.md:1408) explicitly confirmed B4K-44 with 'No correction' (any OQ5-5 narrowing belongs to a register D1 task first). Graded minor under Rule A4.
~~~~

- **Gating owner decision or checker (verbatim):** no OD and no checker recorded for this item (source field ends here)
- **OD reference reading (as recorded):** n/a (n/a)

## N5-U044: Technical report line 1107

[NUMERICAL_OBSERVATION; command: `sh sim/lab/known_defects_annex-t1230-774401/run_all.sh`; row `N5-U044` of `items.csv`]

- **Class (as recorded):** MISSING-PREMISE
- **Location:** `publication/2026-12/TECHNICAL_REPORT.md:1107`
- **Persistence:** PRESENT (quoted-text source: line-only)
- **Source record line:** `data/lab/d2_s11_xverify-t1224-9232a3/units.csv:45`
- **Defective text** (SHA-256 `55cc1d065653857f9c15b4c7fbd7d91c61ebd63ba93580b41c298c45383d589d`):

~~~~text
- **[OPEN_QUESTION]** The true $\sigma$ error behind the capped solver, and how much of the $h$-non-monotonicity and the large-separation residual it explains. Partly answered in the register: the cap's effect on the scored quantities is measured (B6D-02; B6D-08: against solves that met a stopping rule, the cap moves $X_1$, $X_2$ by at most 0.044 pp and $X_3$ by at most 0.55 pp), and B6D-07 gives the cap's effect on the fitted $h$-order (B6C-07 NOT-SUPPORTED); "converged" there is a stopping rule (B6D-09). The algebraic $\sigma$ error itself stays unbounded and open (B6D-11), as does the remaining $F_{\rm corr}$ order (B6D-12); see §11.6. [reg: B6C-15; OPEN_QUESTION; UNREVIEWED] [reg: B6C-16; OPEN_QUESTION; UNREVIEWED] [reg: B6D-02; NUMERICAL_OBSERVATION; REVIEWED-SAME-PROVIDER] [reg: B6D-08; NUMERICAL_OBSERVATION; UNREVIEWED] [reg: B6D-07; NUMERICAL_OBSERVATION; UNREVIEWED] [reg: B6D-09; MODEL_ASSUMPTION; UNREVIEWED] [reg: B6D-11; OPEN_QUESTION; UNREVIEWED] [reg: B6D-12; OPEN_QUESTION; UNREVIEWED]
~~~~

- **Recorded correction:** no recorded correction. Recorded reason (verbatim, from `data/lab/d2_s11_xverify-t1224-9232a3/units.csv:45#rationale`):

~~~~text
Writes unqualified '(B6C-07 NOT-SUPPORTED)' (inline B6C-07 without [reg:]), omitting the mandatory B6D-07/r3-note criterion restriction that NOT-SUPPORTED holds under the pre-registered four-quantity criterion only (whereas 0/6 capped vs 6/6 converged for energy and derivative alone is consistent with the narrower registered B6C-07 sentence, though 'dominated by' is untested). Graded major under Rule A4 for dropping a mandatory criterion restriction; per Rule A1, background OD-007 is exempt.
~~~~

- **Gating owner decision or checker (verbatim):** no OD and no checker recorded for this item (source field ends here)
- **OD reference reading (as recorded):** n/a (n/a)

## N5-U047: Technical report line 1110

[NUMERICAL_OBSERVATION; command: `sh sim/lab/known_defects_annex-t1230-774401/run_all.sh`; row `N5-U047` of `items.csv`]

- **Class (as recorded):** MISSING-PREMISE
- **Location:** `publication/2026-12/TECHNICAL_REPORT.md:1110`
- **Persistence:** PRESENT (quoted-text source: line-only)
- **Source record line:** `data/lab/d2_s11_xverify-t1224-9232a3/units.csv:48`
- **Defective text** (SHA-256 `e82acc59309fcb54b6304904cacd884562984df2b872113b7a2b728307470c2f`):

~~~~text
- **[OPEN_QUESTION]** Whether the post-hoc box limit of $F_{\rm corr}/F_N$ survives a proper box and grid extrapolation with a converged solver; stage 2d gives this quantity no admissible extrapolation under its frozen rule. [reg: B6C-19; OPEN_QUESTION; UNREVIEWED] [reg: B6D-36; NUMERICAL_OBSERVATION; UNREVIEWED]
~~~~

- **Recorded correction:** no recorded correction. Recorded reason (verbatim, from `data/lab/d2_s11_xverify-t1224-9232a3/units.csv:48#rationale`):

~~~~text
Links B6D-36 ('stage 2d gives this quantity no admissible extrapolation under its frozen rule') directly to B6C-19's post-hoc box limits of F_corr/F_N (which exist at R_0=30,36 per B6C-09) while omitting B6D-36's mandatory numerical-regime restriction 'at R_0=24 only' (no stage-2d extrapolation was run at R_0=30,36; R_0=24 appears nowhere in s11.5). Graded major under Rule A4 (explicitly noting that xverify-stage2cd-t1217-ccc35d/VERIFICATION.md:206 logged this omission as a 'Minor context note').
~~~~

- **Gating owner decision or checker (verbatim):** no OD and no checker recorded for this item (source field ends here)
- **OD reference reading (as recorded):** n/a (n/a)

## N5-U048: Technical report line 1114

[NUMERICAL_OBSERVATION; command: `sh sim/lab/known_defects_annex-t1230-774401/run_all.sh`; row `N5-U048` of `items.csv`]

- **Class (as recorded):** MISSING-PREMISE
- **Location:** `publication/2026-12/TECHNICAL_REPORT.md:1114`
- **Persistence:** PRESENT (quoted-text source: line-only)
- **Source record line:** `data/lab/d2_s11_xverify-t1224-9232a3/units.csv:49`
- **Defective text** (SHA-256 `f6b38632cb43a20c9d8cb2e401bfb2d039ac5cf03b3aaceb73f974a61f49af02`):

~~~~text
- **[OPEN_QUESTION]** Whether the B6C-12 bounds survive a two-centre exterior condition. The register answers it on the tested finite grids (B6D-15: two bounds hold; B6D-16: the $D_1$ bound fails in 2 of 12 cells); neither exterior condition is selected (B6D-19). [reg: B6D-10; OPEN_QUESTION; UNREVIEWED] [reg: B6D-15; NUMERICAL_OBSERVATION; UNREVIEWED] [reg: B6D-16; NUMERICAL_OBSERVATION; UNREVIEWED] [reg: B6D-19; MODEL_ASSUMPTION; UNREVIEWED]
~~~~

- **Recorded correction:** no recorded correction. Recorded reason (verbatim, from `data/lab/d2_s11_xverify-t1224-9232a3/units.csv:49#rationale`):

~~~~text
Cites B6C-12 (inline) and B6D-16 on tested finite grids while omitting the explicit r5 citation qualifier that in the joint (L,h) limit at R_0=24 the X_3 bound is UNDECIDED (B6D-31) with BC-CONSISTENT-LIMIT (B6D-32; omitted everywhere in s11.6) and r7 CONFIRMED_WITH_CAVEATS on B6D-16; graded minor under Rule A4 because U048 scopes the failure to tested finite grids and U053 states stage-2d UNDECIDED. Per Rule A1, background OD-006 is exempt.
~~~~

- **Gating owner decision or checker (verbatim):** no OD and no checker recorded for this item (source field ends here)
- **OD reference reading (as recorded):** n/a (n/a)

## N5-U051: Technical report line 1117

[NUMERICAL_OBSERVATION; command: `sh sim/lab/known_defects_annex-t1230-774401/run_all.sh`; row `N5-U051` of `items.csv`]

- **Class (as recorded):** MISSING-PREMISE
- **Location:** `publication/2026-12/TECHNICAL_REPORT.md:1117`
- **Persistence:** PRESENT (quoted-text source: line-only)
- **Source record line:** `data/lab/d2_s11_xverify-t1224-9232a3/units.csv:52`
- **Defective text** (SHA-256 `e8680302a13c775257e173e9d631f1ab151a8046569c1497efb31c981e004724`):

~~~~text
- **[OPEN_QUESTION]** The stage-2b list: the algebraic-error bound for the two-centre solves (it matters for the 0.0015 pp excess at `G_ref`), whether the $X_3$ excess at $R_0=24$ persists in the joint $(L,h)$ limit, the neglected exterior content and residual drift, and whether the B6c tests and F1 change under the two-centre condition. The last part is answered on the tested grids by B6D-22 … B6D-24 (they change verdict, and the failures cannot be stated as condition-independent); the others stay open. [reg: B6D-20; OPEN_QUESTION; UNREVIEWED] [reg: B6D-22; NUMERICAL_OBSERVATION; UNREVIEWED] [reg: B6D-23; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [reg: B6D-24; DERIVATION; REVIEWED-CROSS-PROVIDER]
~~~~

- **Recorded correction:** no recorded correction. Recorded reason (verbatim, from `data/lab/d2_s11_xverify-t1224-9232a3/units.csv:52#rationale`):

~~~~text
Omits the governing pre-drafting r5 (2026-12-12) and r7 (2026-12-14) partial-answer qualifications on B6D-20: stage 2c ran a tighter-tolerance proxy for the G_ref 0.0015 pp excess (B6D-27, omitted throughout s11.6), stage 2d attempted the joint (L,h) extrapolation at R_0=24 (B6D-30/31 UNDECIDED, B6D-32 BC-CONSISTENT-LIMIT), and neither exterior condition is selected (B6D-19). NOT STALE-OPEN under Rule A3(2) because the r5 note pre-dates the 2026-12-14 drafting and r7 confirms the three remaining sub-questions stay open; graded minor under Rule A4 (matching xverify-stage2cd-t1217-ccc35d/VERIFICATION.md:206's 'Minor context note'). Per Rule A1, background OD-006/OD-013 are exempt.
~~~~

- **Gating owner decision or checker (verbatim):** no OD and no checker recorded for this item (source field ends here)
- **OD reference reading (as recorded):** n/a (n/a)

## DIV-3: Claims register line 675

[NUMERICAL_OBSERVATION; command: `sh sim/lab/known_defects_annex-t1230-774401/run_all.sh`; row `DIV-3` of `items.csv`]

- **Class (as recorded):** S2
- **Location:** `publication/2026-12/CLAIMS_REGISTER.md:675`
- **Persistence:** PRESENT (quoted-text source: record:check_string)
- **Source record line:** `data/lab/prereview_defects-t1227-9a6c4f/ledger.csv:30`
- **Defective text** (SHA-256 `6fcec3e62e52b1833bcffca425b452755b446fa9d5bc87ff5fb5de84199b4d47`):

~~~~text
The compactness step is written as a sketch of a standard argument.
~~~~

- **Replaces** (SHA-256 `6fcec3e62e52b1833bcffca425b452755b446fa9d5bc87ff5fb5de84199b4d47`):

~~~~text
The compactness step is written as a sketch of a standard argument.
~~~~

- **Recorded correction** (from `data/lab/prereview_defects-t1227-9a6c4f/ledger.csv:17#new_string`, type pc-cross-reference(PC-04a), SHA-256 `1086f3d851ddea3c6fa360810ae17b27c3f83634d5bb7ac152fee6652afa4f1c`):

~~~~text
The compactness step and the domain bookkeeping for (H1) are written as sketches of standard arguments.
~~~~

- **Caveat** (verbatim, `research/track-d/D1-r25-records-c2r3-t1227-9152cc/REPORT.md:140`):

~~~~text
- The register cell it cites (`[reg: B4K-24]`) and the report still disclose only the compactness sketch (PC-04a/b/d deferred).
~~~~

- **Gating owner decision or checker (verbatim):** owner decision OD-017 (OPEN); its blocks item(s): Removal of D1 r25 divergence items 3 and 4 (article line 81 and the report versus register B4K-24 and B4K-25) | checker named by record: checker:L1[LIVE: check_register.py R14/R17/R19/R23/R32 row snapshots] | checker paths (A3 B1 map): check_register.py=sim/lab/d1_register/check_register.py(exists)
- **OD reference reading (as recorded):** n/a (n/a)

## DIV-4: Claims register line 676

[NUMERICAL_OBSERVATION; command: `sh sim/lab/known_defects_annex-t1230-774401/run_all.sh`; row `DIV-4` of `items.csv`]

- **Class (as recorded):** S2
- **Location:** `publication/2026-12/CLAIMS_REGISTER.md:676`
- **Persistence:** PRESENT (quoted-text source: record:check_string)
- **Source record line:** `data/lab/prereview_defects-t1227-9a6c4f/ledger.csv:31`
- **Defective text** (SHA-256 `530c214eabfe6a43723f9ad3e1e7cdf125b161fa90ddcc51e3370dd96e7a0091`):

~~~~text
and no purely imaginary eigenvalue with nonpositive Krein signature, in $\mathbf X$.
~~~~

- **Replaces** (SHA-256 `530c214eabfe6a43723f9ad3e1e7cdf125b161fa90ddcc51e3370dd96e7a0091`):

~~~~text
and no purely imaginary eigenvalue with nonpositive Krein signature, in $\mathbf X$.
~~~~

- **Recorded correction** (from `data/lab/prereview_defects-t1227-9a6c4f/ledger.csv:19#new_string`, type pc-cross-reference(PC-08), SHA-256 `7a5dd11947a856b607d6269327b98383817bdadaf7df3d4c8663d2f5030804bb`):

~~~~text
and no nonzero purely imaginary eigenvalue with nonpositive Krein signature, in $\mathbf X$ (the eigenvalues $-i\mu$ follow from $i\mu$ by complex conjugation, since $J$ and $L$ are real).
~~~~

- **Caveat** (verbatim, `research/track-d/D1-r25-records-c2r3-t1227-9152cc/REPORT.md:144`):

~~~~text
- This divergence is **pre-existing and unresolved** (PC-08 deferred). Neither register nor report carries the conjugation remark (PC-07a and the PC-08 clause both deferred).
~~~~

- **Gating owner decision or checker (verbatim):** owner decision OD-017 (OPEN); its blocks item(s): Removal of D1 r25 divergence items 3 and 4 (article line 81 and the report versus register B4K-24 and B4K-25) | checker named by record: checker:L1[LIVE: check_register.py R14/R17/R19/R23/R32 row snapshots] | checker paths (A3 B1 map): check_register.py=sim/lab/d1_register/check_register.py(exists)
- **OD reference reading (as recorded):** n/a (n/a)

## R24-L1424: Claims register line 1424

[NUMERICAL_OBSERVATION; command: `sh sim/lab/known_defects_annex-t1230-774401/run_all.sh`; row `R24-L1424` of `items.csv`]

- **Class (as recorded):** S2
- **Location:** `publication/2026-12/CLAIMS_REGISTER.md:1424`; found on lines 1125;1161;1424
- **Persistence:** AMBIGUOUS (quoted-text source: record:check_string)
- **Source record line:** `data/lab/prereview_defects-t1227-9a6c4f/ledger.csv:38`
- **Defective text** (SHA-256 `848b8c28d81f170105f406f9efb2c2616dae201dee88ecb1ba035cf449a78121`):

~~~~text
a rigorous algebraic-error bound
~~~~

- **Recorded correction:** no recorded correction. Recorded reason (verbatim, from `data/lab/prereview_defects-t1227-9a6c4f/ledger.csv:38#description+source_wording`):

~~~~text
Register r11/B6D-28 says the rigorous algebraic-error bound remains open, unqualified against the certificates; prepared note not applied | source_wording: docs/lab/D1_R24_REPORT.md:3,13,21,24 (check_r33p.py Q10 full-file pin; owner question, no OD entry)
~~~~

- **Gating owner decision or checker (verbatim):** no OD and no checker recorded for this item (source field ends here)
- **OD reference reading (as recorded):** n/a (n/a)

## DIV-1: Technical report line 230

[NUMERICAL_OBSERVATION; command: `sh sim/lab/known_defects_annex-t1230-774401/run_all.sh`; row `DIV-1` of `items.csv`]

- **Class (as recorded):** S2
- **Location:** `publication/2026-12/TECHNICAL_REPORT.md:230`
- **Persistence:** PRESENT (quoted-text source: record:check_string)
- **Source record line:** `data/lab/prereview_defects-t1227-9a6c4f/ledger.csv:28`
- **Defective text** (SHA-256 `d7a389dfa5850cdd537ddc9447a2b85646e48f8e36eefb0045ef6c2b3312e2c0`):

~~~~text
as in BJK's own first-order definition and Lin & Zeng (2.12)–(2.13), and an exact finite control
~~~~

- **Replaces** (SHA-256 `d7a389dfa5850cdd537ddc9447a2b85646e48f8e36eefb0045ef6c2b3312e2c0`):

~~~~text
as in BJK's own first-order definition and Lin & Zeng (2.12)–(2.13), and an exact finite control
~~~~

- **Recorded correction** (from `data/lab/prereview_defects-t1227-9a6c4f/ledger.csv:21#new_string`, type pc-cross-reference(PC-02c), SHA-256 `ad0aed0dda017e27b2253745ac11c2f3de9de8a49728efb66d54379be466d06d`):

~~~~text
as in BJK's own first-order definition and Lin & Zeng (2.11) and (2.13), and an exact finite control
~~~~

- **Caveat** (verbatim, `research/track-d/D1-r25-records-c2r3-t1227-9152cc/REPORT.md:135`):

~~~~text
- TR:230 still cites "Lin & Zeng (2.12)–(2.13)" and "`eq. (2.13)`, with the zero term from (2.12)", unpinned and without the premise.
~~~~

- **Gating owner decision or checker (verbatim):** owner decision OD-016 (OPEN); its blocks item(s): Correction-only application of the twelve deferred B6d algebraic-error report lines and the r31 header note / Consistent B6d solver-error wording in technical report §§4.5, 7.2, 7.3, 7.12, 8 and 11.6 for the 12-28 review package (source field ends here)
- **OD reference reading (as recorded):** n/a (n/a)

## OD016-L440: Technical report line 440

[NUMERICAL_OBSERVATION; command: `sh sim/lab/known_defects_annex-t1230-774401/run_all.sh`; row `OD016-L440` of `items.csv`]

- **Class (as recorded):** S2
- **Location:** `publication/2026-12/TECHNICAL_REPORT.md:440`
- **Persistence:** PRESENT (quoted-text source: record:check_string)
- **Source record line:** `data/lab/prereview_defects-t1227-9a6c4f/ledger.csv:2`
- **Defective text** (SHA-256 `c65dc9134800b13429991af1ad9e72b39aa0ca45b2a1d363c6db1d83e93a2ebd`):

~~~~text
so the verdict is UNDECIDED (B6D-31); no rigorous algebraic-error bound exists.
~~~~

- **Replaces** (SHA-256 `c65dc9134800b13429991af1ad9e72b39aa0ca45b2a1d363c6db1d83e93a2ebd`):

~~~~text
so the verdict is UNDECIDED (B6D-31); no rigorous algebraic-error bound exists.
~~~~

- **Recorded correction** (from `sim/lab/d2_r31_b6dalg-t1226-cf809a/edits.py#TR_EDITS[440][1]`, type edits.py, SHA-256 `9e1599e31e52f6e3c16ee8937a5ab52930c4466481692476231840e1677baf97`):

~~~~text
so the verdict is UNDECIDED (B6D-31). The two finite-grid excesses themselves are not artefacts of algebraic or evaluation error: the certified bound is below the excess (P1 at `G_ref`, S1 at `G_h16`). Finite-grid algebraic-error certificates exist for five cells only, P1 (`G_ref`, `R0=24`, two-centre, $\lvert X_3-1\rvert$), S1 (`G_h16`, `R0=24`, two-centre, $\lvert X_3-1\rvert$), S2 (`G_h32`, `R0=36`, origin, $X_2-1$), S3 (`G_h32`, `R0=36`, origin, $\lvert X_3-1\rvert$) and S4 (`G_r52`, `R0=36`, origin, $X_1-1$); for each, a certificate bounds the algebraic plus floating-point evaluation error of the committed discrete $\sigma$ system below the verdict margin (figures: `data/lab/b6d/alg_bound_synthesis-t1225-35a8c1/recheck.csv`), conditional on per-cell premises (S1: A3–A6 of the stage-4b report, where A4, the uncertified `1e-10` F allowance, and A5, the inferred `G_h16` tool equivalence, are S1-specific; P1, S2, S3 and S4: the stage-1 report §3 mathematics, `Lemma 1` to `Proposition 4`, with its `premises 1–4`); for every other B6d solve the algebraic error is not bounded, including the three MODERATE uncertified cells (`G_h16` and `G_ref` at `R0=36`, origin, X2; `G_r80` at `R0=24`, two-centre, X3). The certificates give no bound on discretisation, box, continuum or joint-limit error, and the joint limit at `R0=24` stays UNDECIDED (B6D-31).
~~~~

- **Caveat** (verbatim, `docs/lab/D2_R32_REPORT.md:61`):

~~~~text
- **Restate the twelve r31 proposals first.** The twelve report lines left DEFERRED-CHECKER-CONFLICT by r31 still await the already-open owner decision on superseding the r30 line-diff checker. Their held proposals in `sim/lab/d2_r31_b6dalg-t1226-cf809a/edits.py` predate stage 5a/5b and must be restated to the seven-cell state before they are applied.
~~~~

- **Gating owner decision or checker (verbatim):** owner decision OD-016 (OPEN); its blocks item(s): Correction-only application of the twelve deferred B6d algebraic-error report lines and the r31 header note / Consistent B6d solver-error wording in technical report §§4.5, 7.2, 7.3, 7.12, 8 and 11.6 for the 12-28 review package (source field ends here)
- **OD reference reading (as recorded):** n/a (n/a)

## OD016-L445: Technical report line 445

[NUMERICAL_OBSERVATION; command: `sh sim/lab/known_defects_annex-t1230-774401/run_all.sh`; row `OD016-L445` of `items.csv`]

- **Class (as recorded):** S2
- **Location:** `publication/2026-12/TECHNICAL_REPORT.md:445`
- **Persistence:** PRESENT (quoted-text source: record:check_string)
- **Source record line:** `data/lab/prereview_defects-t1227-9a6c4f/ledger.csv:3`
- **Defective text** (SHA-256 `209184a4accb2f632a10cbaf1e0f782b86b58d3097e36ba30c53b99e3c99fbbe`):

~~~~text
Open: a rigorous bound on the algebraic error of the converged $\sigma$-solves, which matters for the 0.0015 pp excess at `G_ref`; the stopping-tolerance change is a proxy, not such a bound.
~~~~

- **Replaces** (SHA-256 `209184a4accb2f632a10cbaf1e0f782b86b58d3097e36ba30c53b99e3c99fbbe`):

~~~~text
Open: a rigorous bound on the algebraic error of the converged $\sigma$-solves, which matters for the 0.0015 pp excess at `G_ref`; the stopping-tolerance change is a proxy, not such a bound.
~~~~

- **Recorded correction** (from `sim/lab/d2_r31_b6dalg-t1226-cf809a/edits.py#TR_EDITS[445][1]`, type edits.py, SHA-256 `75a7c0aaa489899302acd05721f32d3fd40276e0c1ab2284ceb907321a10d31c`):

~~~~text
Partly answered: a rigorous bound on the algebraic error of the converged $\sigma$-solves, which matters for the 0.0015 pp excess at `G_ref`, exists for that cell and for the `G_h16` excess (P1 at `G_ref`, S1 at `G_h16`). Finite-grid algebraic-error certificates exist for five cells only, P1 (`G_ref`, `R0=24`, two-centre, $\lvert X_3-1\rvert$), S1 (`G_h16`, `R0=24`, two-centre, $\lvert X_3-1\rvert$), S2 (`G_h32`, `R0=36`, origin, $X_2-1$), S3 (`G_h32`, `R0=36`, origin, $\lvert X_3-1\rvert$) and S4 (`G_r52`, `R0=36`, origin, $X_1-1$); for each, a certificate bounds the algebraic plus floating-point evaluation error of the committed discrete $\sigma$ system below the verdict margin (figures: `data/lab/b6d/alg_bound_synthesis-t1225-35a8c1/recheck.csv`), conditional on per-cell premises (S1: A3–A6 of the stage-4b report, where A4, the uncertified `1e-10` F allowance, and A5, the inferred `G_h16` tool equivalence, are S1-specific; P1, S2, S3 and S4: the stage-1 report §3 mathematics, `Lemma 1` to `Proposition 4`, with its `premises 1–4`); for every other B6d solve the algebraic error is not bounded, including the three MODERATE uncertified cells (`G_h16` and `G_ref` at `R0=36`, origin, X2; `G_r80` at `R0=24`, two-centre, X3). The certificates give no bound on discretisation, box, continuum or joint-limit error, and the joint limit at `R0=24` stays UNDECIDED (B6D-31). Open for every other converged $\sigma$-solve; the stopping-tolerance change remains a proxy, not such a bound.
~~~~

- **Caveat** (verbatim, `docs/lab/D2_R32_REPORT.md:61`):

~~~~text
- **Restate the twelve r31 proposals first.** The twelve report lines left DEFERRED-CHECKER-CONFLICT by r31 still await the already-open owner decision on superseding the r30 line-diff checker. Their held proposals in `sim/lab/d2_r31_b6dalg-t1226-cf809a/edits.py` predate stage 5a/5b and must be restated to the seven-cell state before they are applied.
~~~~

- **Gating owner decision or checker (verbatim):** owner decision OD-016 (OPEN); its blocks item(s): Correction-only application of the twelve deferred B6d algebraic-error report lines and the r31 header note / Consistent B6d solver-error wording in technical report §§4.5, 7.2, 7.3, 7.12, 8 and 11.6 for the 12-28 review package (source field ends here)
- **OD reference reading (as recorded):** n/a (n/a)

## OD016-L477: Technical report line 477

[NUMERICAL_OBSERVATION; command: `sh sim/lab/known_defects_annex-t1230-774401/run_all.sh`; row `OD016-L477` of `items.csv`]

- **Class (as recorded):** S2
- **Location:** `publication/2026-12/TECHNICAL_REPORT.md:477`
- **Persistence:** PRESENT (quoted-text source: record:check_string)
- **Source record line:** `data/lab/prereview_defects-t1227-9a6c4f/ledger.csv:4`
- **Defective text** (SHA-256 `acc236adb6ccb44efa81a2f2bb9ec2e0f8c300401cc66ae5cccd94d840be734f`):

~~~~text
the excesses are 0.0263 and 0.0015 pp; no algebraic error bound exists to compare them with (B6D-11);
~~~~

- **Replaces** (SHA-256 `acc236adb6ccb44efa81a2f2bb9ec2e0f8c300401cc66ae5cccd94d840be734f`):

~~~~text
the excesses are 0.0263 and 0.0015 pp; no algebraic error bound exists to compare them with (B6D-11);
~~~~

- **Recorded correction** (from `sim/lab/d2_r31_b6dalg-t1226-cf809a/edits.py#TR_EDITS[477][1]`, type edits.py, SHA-256 `1a62c72da01a459481f23b2876419e198941c046f1cab8d31a96e719201cf407`):

~~~~text
the excesses are 0.0263 and 0.0015 pp; D2 r31 update: the certified algebraic plus evaluation error bound is below both excesses (P1 at `G_ref`, S1 at `G_h16`), so these two finite-grid exceedances are not artefacts of algebraic or evaluation error (B6D-11 partly answered). Finite-grid algebraic-error certificates exist for five cells only, P1 (`G_ref`, `R0=24`, two-centre, $\lvert X_3-1\rvert$), S1 (`G_h16`, `R0=24`, two-centre, $\lvert X_3-1\rvert$), S2 (`G_h32`, `R0=36`, origin, $X_2-1$), S3 (`G_h32`, `R0=36`, origin, $\lvert X_3-1\rvert$) and S4 (`G_r52`, `R0=36`, origin, $X_1-1$); for each, a certificate bounds the algebraic plus floating-point evaluation error of the committed discrete $\sigma$ system below the verdict margin (figures: `data/lab/b6d/alg_bound_synthesis-t1225-35a8c1/recheck.csv`), conditional on per-cell premises (S1: A3–A6 of the stage-4b report, where A4, the uncertified `1e-10` F allowance, and A5, the inferred `G_h16` tool equivalence, are S1-specific; P1, S2, S3 and S4: the stage-1 report §3 mathematics, `Lemma 1` to `Proposition 4`, with its `premises 1–4`); for every other B6d solve the algebraic error is not bounded, including the three MODERATE uncertified cells (`G_h16` and `G_ref` at `R0=36`, origin, X2; `G_r80` at `R0=24`, two-centre, X3). The certificates give no bound on discretisation, box, continuum or joint-limit error, and the joint limit at `R0=24` stays UNDECIDED (B6D-31). Earlier scope search:
~~~~

- **Caveat** (verbatim, `docs/lab/D2_R32_REPORT.md:61`):

~~~~text
- **Restate the twelve r31 proposals first.** The twelve report lines left DEFERRED-CHECKER-CONFLICT by r31 still await the already-open owner decision on superseding the r30 line-diff checker. Their held proposals in `sim/lab/d2_r31_b6dalg-t1226-cf809a/edits.py` predate stage 5a/5b and must be restated to the seven-cell state before they are applied.
~~~~

- **Gating owner decision or checker (verbatim):** owner decision OD-016 (OPEN); its blocks item(s): Correction-only application of the twelve deferred B6d algebraic-error report lines and the r31 header note / Consistent B6d solver-error wording in technical report §§4.5, 7.2, 7.3, 7.12, 8 and 11.6 for the 12-28 review package (source field ends here)
- **OD reference reading (as recorded):** n/a (n/a)

## OD016-L683: Technical report line 683

[NUMERICAL_OBSERVATION; command: `sh sim/lab/known_defects_annex-t1230-774401/run_all.sh`; row `OD016-L683` of `items.csv`]

- **Class (as recorded):** S2
- **Location:** `publication/2026-12/TECHNICAL_REPORT.md:683`
- **Persistence:** PRESENT (quoted-text source: record:check_string)
- **Source record line:** `data/lab/prereview_defects-t1227-9a6c4f/ledger.csv:6`
- **Defective text** (SHA-256 `3fc2e3c778f34f743f1ab0fe0a88b93ec8241b60beb929eb226e56aea8ff7a62`):

~~~~text
No rigorous bound on the algebraic solver error exists, so neither finite-grid excess above 1.9% (the 0.0015 pp excess at `G_ref` and the larger excess at `G_h16`) can be distinguished from algebraic solver error; the register names the `G_ref` excess as the case where a bound matters.
~~~~

- **Replaces** (SHA-256 `3fc2e3c778f34f743f1ab0fe0a88b93ec8241b60beb929eb226e56aea8ff7a62`):

~~~~text
No rigorous bound on the algebraic solver error exists, so neither finite-grid excess above 1.9% (the 0.0015 pp excess at `G_ref` and the larger excess at `G_h16`) can be distinguished from algebraic solver error; the register names the `G_ref` excess as the case where a bound matters.
~~~~

- **Recorded correction** (from `sim/lab/d2_r31_b6dalg-t1226-cf809a/edits.py#TR_EDITS[683][1]`, type edits.py, SHA-256 `c6d1e9bbc58c82b6cf19cf99b5e7a7109088a802253595d1505f43cc0e8adfbc`):

~~~~text
Both finite-grid excesses above 1.9% are now distinguished from algebraic solver error: the certified bound is below the 0.0015 pp excess at `G_ref`, the case the register names, and at `G_h16` (P1 at `G_ref`, S1 at `G_h16`). Finite-grid algebraic-error certificates exist for five cells only, P1 (`G_ref`, `R0=24`, two-centre, $\lvert X_3-1\rvert$), S1 (`G_h16`, `R0=24`, two-centre, $\lvert X_3-1\rvert$), S2 (`G_h32`, `R0=36`, origin, $X_2-1$), S3 (`G_h32`, `R0=36`, origin, $\lvert X_3-1\rvert$) and S4 (`G_r52`, `R0=36`, origin, $X_1-1$); for each, a certificate bounds the algebraic plus floating-point evaluation error of the committed discrete $\sigma$ system below the verdict margin (figures: `data/lab/b6d/alg_bound_synthesis-t1225-35a8c1/recheck.csv`), conditional on per-cell premises (S1: A3–A6 of the stage-4b report, where A4, the uncertified `1e-10` F allowance, and A5, the inferred `G_h16` tool equivalence, are S1-specific; P1, S2, S3 and S4: the stage-1 report §3 mathematics, `Lemma 1` to `Proposition 4`, with its `premises 1–4`); for every other B6d solve the algebraic error is not bounded, including the three MODERATE uncertified cells (`G_h16` and `G_ref` at `R0=36`, origin, X2; `G_r80` at `R0=24`, two-centre, X3). The certificates give no bound on discretisation, box, continuum or joint-limit error, and the joint limit at `R0=24` stays UNDECIDED (B6D-31).
~~~~

- **Caveat** (verbatim, `docs/lab/D2_R32_REPORT.md:61`):

~~~~text
- **Restate the twelve r31 proposals first.** The twelve report lines left DEFERRED-CHECKER-CONFLICT by r31 still await the already-open owner decision on superseding the r30 line-diff checker. Their held proposals in `sim/lab/d2_r31_b6dalg-t1226-cf809a/edits.py` predate stage 5a/5b and must be restated to the seven-cell state before they are applied.
~~~~

- **Gating owner decision or checker (verbatim):** owner decision OD-016 (OPEN); its blocks item(s): Correction-only application of the twelve deferred B6d algebraic-error report lines and the r31 header note / Consistent B6d solver-error wording in technical report §§4.5, 7.2, 7.3, 7.12, 8 and 11.6 for the 12-28 review package (source field ends here)
- **OD reference reading (as recorded):** n/a (n/a)

## OD016-L793: Technical report line 793

[NUMERICAL_OBSERVATION; command: `sh sim/lab/known_defects_annex-t1230-774401/run_all.sh`; row `OD016-L793` of `items.csv`]

- **Class (as recorded):** S2
- **Location:** `publication/2026-12/TECHNICAL_REPORT.md:793`
- **Persistence:** PRESENT (quoted-text source: record:check_string)
- **Source record line:** `data/lab/prereview_defects-t1227-9a6c4f/ledger.csv:7`
- **Defective text** (SHA-256 `fcdd80f90fb8415ef966ebd3dcd256d55325068bd660bceb99b63a507fe9ba38`):

~~~~text
Dependence: the exterior boundary condition (B6D-17), and solver error that is not bounded, so neither the 0.0015 pp `G_ref` excess nor the larger `G_h16` excess can be distinguished from algebraic solver error, and the box size (the gap shrinks with the box, B6D-33; joint limit UNDECIDED, B6D-31);
~~~~

- **Replaces** (SHA-256 `fcdd80f90fb8415ef966ebd3dcd256d55325068bd660bceb99b63a507fe9ba38`):

~~~~text
Dependence: the exterior boundary condition (B6D-17), and solver error that is not bounded, so neither the 0.0015 pp `G_ref` excess nor the larger `G_h16` excess can be distinguished from algebraic solver error, and the box size (the gap shrinks with the box, B6D-33; joint limit UNDECIDED, B6D-31);
~~~~

- **Recorded correction** (from `sim/lab/d2_r31_b6dalg-t1226-cf809a/edits.py#TR_EDITS[793][1]`, type edits.py, SHA-256 `9eb666efa238dec6f63b9ab60268afe22a4229cf62ad9acd9d98b854720329a2`):

~~~~text
Dependence: the exterior boundary condition (B6D-17) and the box size (the gap shrinks with the box, B6D-33; joint limit UNDECIDED, B6D-31). Algebraic solver error is excluded as the cause of the two finite-grid excesses, because the certified bound is below each excess (P1 at `G_ref`, S1 at `G_h16`). Finite-grid algebraic-error certificates exist for five cells only, P1 (`G_ref`, `R0=24`, two-centre, $\lvert X_3-1\rvert$), S1 (`G_h16`, `R0=24`, two-centre, $\lvert X_3-1\rvert$), S2 (`G_h32`, `R0=36`, origin, $X_2-1$), S3 (`G_h32`, `R0=36`, origin, $\lvert X_3-1\rvert$) and S4 (`G_r52`, `R0=36`, origin, $X_1-1$); for each, a certificate bounds the algebraic plus floating-point evaluation error of the committed discrete $\sigma$ system below the verdict margin (figures: `data/lab/b6d/alg_bound_synthesis-t1225-35a8c1/recheck.csv`), conditional on per-cell premises (S1: A3–A6 of the stage-4b report, where A4, the uncertified `1e-10` F allowance, and A5, the inferred `G_h16` tool equivalence, are S1-specific; P1, S2, S3 and S4: the stage-1 report §3 mathematics, `Lemma 1` to `Proposition 4`, with its `premises 1–4`); for every other B6d solve the algebraic error is not bounded, including the three MODERATE uncertified cells (`G_h16` and `G_ref` at `R0=36`, origin, X2; `G_r80` at `R0=24`, two-centre, X3). The certificates give no bound on discretisation, box, continuum or joint-limit error, and the joint limit at `R0=24` stays UNDECIDED (B6D-31).
~~~~

- **Caveat** (verbatim, `docs/lab/D2_R32_REPORT.md:61`):

~~~~text
- **Restate the twelve r31 proposals first.** The twelve report lines left DEFERRED-CHECKER-CONFLICT by r31 still await the already-open owner decision on superseding the r30 line-diff checker. Their held proposals in `sim/lab/d2_r31_b6dalg-t1226-cf809a/edits.py` predate stage 5a/5b and must be restated to the seven-cell state before they are applied.
~~~~

- **Gating owner decision or checker (verbatim):** owner decision OD-016 (OPEN); its blocks item(s): Correction-only application of the twelve deferred B6d algebraic-error report lines and the r31 header note / Consistent B6d solver-error wording in technical report §§4.5, 7.2, 7.3, 7.12, 8 and 11.6 for the 12-28 review package (source field ends here)
- **OD reference reading (as recorded):** n/a (n/a)

## OD016-L1117: Technical report line 1117

[NUMERICAL_OBSERVATION; command: `sh sim/lab/known_defects_annex-t1230-774401/run_all.sh`; row `OD016-L1117` of `items.csv`]

- **Class (as recorded):** S2
- **Location:** `publication/2026-12/TECHNICAL_REPORT.md:1117`
- **Persistence:** PRESENT (quoted-text source: record:check_string)
- **Source record line:** `data/lab/prereview_defects-t1227-9a6c4f/ledger.csv:12`
- **Defective text** (SHA-256 `488c5eedf589467874203abfcc59068dccccbd306950d9ec95d5f87cac0b1de2`):

~~~~text
the algebraic-error bound for the two-centre solves (it matters for the 0.0015 pp excess at `G_ref`),
~~~~

- **Replaces** (SHA-256 `488c5eedf589467874203abfcc59068dccccbd306950d9ec95d5f87cac0b1de2`):

~~~~text
the algebraic-error bound for the two-centre solves (it matters for the 0.0015 pp excess at `G_ref`),
~~~~

- **Recorded correction** (from `sim/lab/d2_r31_b6dalg-t1226-cf809a/edits.py#TR_EDITS[1117][1]`, type edits.py, SHA-256 `bf9178d0d65bb476401adc2406a90267b4b03ac0c6cb3817176371cd1dac30b3`):

~~~~text
the algebraic-error bound for the two-centre solves (it matters for the 0.0015 pp excess at `G_ref`; partly answered: P1 at `G_ref`, S1 at `G_h16`; open for the other two-centre solves),
~~~~

- **Second recorded edit on the same line** (from `sim/lab/d2_r31_b6dalg-t1226-cf809a/edits.py`, `TR_EDITS_EXTRA`): replaces

~~~~text
the others stay open. [reg: B6D-20;
~~~~

  with

~~~~text
the others stay open. Finite-grid algebraic-error certificates exist for five cells only, P1 (`G_ref`, `R0=24`, two-centre, $\lvert X_3-1\rvert$), S1 (`G_h16`, `R0=24`, two-centre, $\lvert X_3-1\rvert$), S2 (`G_h32`, `R0=36`, origin, $X_2-1$), S3 (`G_h32`, `R0=36`, origin, $\lvert X_3-1\rvert$) and S4 (`G_r52`, `R0=36`, origin, $X_1-1$); for each, a certificate bounds the algebraic plus floating-point evaluation error of the committed discrete $\sigma$ system below the verdict margin (figures: `data/lab/b6d/alg_bound_synthesis-t1225-35a8c1/recheck.csv`), conditional on per-cell premises (S1: A3–A6 of the stage-4b report, where A4, the uncertified `1e-10` F allowance, and A5, the inferred `G_h16` tool equivalence, are S1-specific; P1, S2, S3 and S4: the stage-1 report §3 mathematics, `Lemma 1` to `Proposition 4`, with its `premises 1–4`); for every other B6d solve the algebraic error is not bounded, including the three MODERATE uncertified cells (`G_h16` and `G_ref` at `R0=36`, origin, X2; `G_r80` at `R0=24`, two-centre, X3). The certificates give no bound on discretisation, box, continuum or joint-limit error, and the joint limit at `R0=24` stays UNDECIDED (B6D-31). [reg: B6D-20;
~~~~

- **Caveat** (verbatim, `docs/lab/D2_R32_REPORT.md:61`):

~~~~text
- **Restate the twelve r31 proposals first.** The twelve report lines left DEFERRED-CHECKER-CONFLICT by r31 still await the already-open owner decision on superseding the r30 line-diff checker. Their held proposals in `sim/lab/d2_r31_b6dalg-t1226-cf809a/edits.py` predate stage 5a/5b and must be restated to the seven-cell state before they are applied.
~~~~

- **Gating owner decision or checker (verbatim):** owner decision OD-016 (OPEN); its blocks item(s): Correction-only application of the twelve deferred B6d algebraic-error report lines and the r31 header note / Consistent B6d solver-error wording in technical report §§4.5, 7.2, 7.3, 7.12, 8 and 11.6 for the 12-28 review package (source field ends here)
- **OD reference reading (as recorded):** n/a (n/a)

## C1A08-REG: Claims register line 511

[NUMERICAL_OBSERVATION; command: `sh sim/lab/known_defects_annex-t1230-774401/run_all.sh`; row `C1A08-REG` of `items.csv`]

- **Class (as recorded):** NEEDS-REWORDING
- **Location:** `publication/2026-12/CLAIMS_REGISTER.md:511`
- **Persistence:** PRESENT (quoted-text source: record:quoted_text)
- **Source record line:** `data/lab/persistence_xverify-t1229-1943fd/verdicts.csv:15`
- **Defective text** (SHA-256 `3581a4f2c637b77778d51b39dfd8c25e6f7633cc365cc767fef638ea793c0ceb`):

~~~~text
Bare-mass scaling. Premise: the deformation $\sigma^2\lvert\psi\rvert^2\to[(1-\alpha_b)\sigma^2+\alpha_b]\lvert\psi\rvert^2$. The exact map to the $\alpha_b=0$ family scales $I_{f^2}$ by $(1-\alpha_b)^{-3/2}$ and the gradient and interaction integrals by $(1-\alpha_b)^{-1/2}$. It gives $M_g/M_i=1/(1+2\alpha_b\hat I_{f^2}/((1-\alpha_b)\hat E))$. The historical code comment and printed formula $1/(1+2\alpha_b\hat I_{f^2}/\hat E)$ miss a factor $1/(1-\alpha_b)$ in the correction term.
~~~~

- **Recorded correction** (from `data/lab/persistence_xverify-t1229-1943fd/verdicts.csv:15#proposed_wording`, type record-field, SHA-256 `951d4f28089e2839a36e37d78e97ed6789e28b6c4050bef61002de04f084ccac`):

~~~~text
Bare-mass scaling. Premise: the deformation $\sigma^2\lvert\psi\rvert^2\to[(1-\alpha_b)\sigma^2+\alpha_b]\lvert\psi\rvert^2$ ($0\le\alpha_b<1$, $\kappa=1-\alpha_b$, $s=\sqrt{1-\alpha_b}$). The exact map $f(\mathbf x)=\hat f(s\mathbf x)$, $\sigma(\mathbf x)=\hat\sigma(s\mathbf x)$ at $\omega^2=\alpha_b+(1-\alpha_b)\hat\omega^2$ scales the raw volume integrals $I_{f^2}=\int f^2\,d^3x$, $J=\int\sigma^2 f^2\,d^3x$ and $J_1=\int\sigma f^2\,d^3x$ by $s^{-3}=(1-\alpha_b)^{-3/2}$, while the gradient integrals $I_{\nabla f}$, $I_{\nabla\sigma}$ and the $\kappa$-coupled terms $(1-\alpha_b)J$ and $4\pi C=2(1-\alpha_b)J_1$ scale by $s^{-1}=(1-\alpha_b)^{-1/2}$. It gives $M_g/M_i=1/(1+2\alpha_b\hat I_{f^2}/((1-\alpha_b)\hat E))$. The historical code comment and printed formula $1/(1+2\alpha_b\hat I_{f^2}/\hat E)$ miss a factor $1/(1-\alpha_b)$ in the correction term.
~~~~

- **Gating owner decision or checker (verbatim):** source blocker field: OD-017 (OPEN) + sim/lab/d1_register/check_register.py (R14/R17/R19/R23/R32 row-snapshot checks pinning C1A-08 in r4/r5/r6/r7_rows_sha256.json and r10_status_baseline.json)
- **OD reference reading (as recorded):** DIRECT-PER-SOURCE (OD-017)

## S1-L46: `research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md` line 46

[NUMERICAL_OBSERVATION; command: `sh sim/lab/known_defects_annex-t1230-774401/run_all.sh`; row `S1-L46` of `items.csv`]

- **Class (as recorded):** NEEDS-REWORDING
- **Location:** `research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md:46`
- **Persistence:** PRESENT (quoted-text source: record:quoted_text)
- **Source record line:** `data/lab/s1s2_persistence_xverify-t1229-7a8fb1/verdicts.csv:7`
- **Defective text** (SHA-256 `0698ba52764d0578a95ff74bdc37ee769e12bb94291cc6c135364030bbe772ef`):

~~~~text
- **[NUMERICAL_OBSERVATION]** Ladder level X3 for CL1 is reached only at criterion, finite-matrix spectral and single-run level: ⟦Criterion level only⟧[loc: publication/2026-12/TECHNICAL_REPORT.md:78]; ⟦Binding pre-registered verdict INCONCLUSIVE at all four sampled $\omega$⟧[loc: publication/2026-12/TECHNICAL_REPORT.md:79]; ⟦One finite-time, spherically symmetric +5% amplitude perturbation of one family member to $t=160$⟧[loc: publication/2026-12/TECHNICAL_REPORT.md:80]. [reg: B2-02; NUMERICAL_OBSERVATION; UNREVIEWED] [reg: B4S-01; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [reg: B1-04; NUMERICAL_OBSERVATION; UNREVIEWED] [scope: CL1 under the radial ansatz, at the sampled settings of B2, B4s and B1, finite matrices and finite times] [unreg: U1-9]
~~~~

- **Recorded correction** (from `data/lab/s1s2_persistence_xverify-t1229-7a8fb1/verdicts.csv:7#proposed_wording`, type record-field, SHA-256 `829d5c2956861e3be2cd5f256a34831dc897e2917ed4d366cb6a3cde47eafea2`):

~~~~text
PROPOSED, NOT APPLIED: Replace the second verbatim quote on SECTION1_DRAFT.md:46 with ⟦Binding pre-registered B4s verdict INCONCLUSIVE at all four sampled $\omega$⟧[loc: publication/2026-12/TECHNICAL_REPORT.md:79] and include the live TR:79 B4k finite-matrix qualification in prose (preserving existing tags if line_diff.py D3 is kept, or updating the scope tag to 'B2, B4s, B4k and B1' and adding B4K-12 in a pre-splice pass): '(for B4k certified exact target matrices, 15 of 16 settings are INDEX-ZERO-PROVEN (finite-matrix count for exact-kernel, symmetry-restored target pairs only; not boundedness and not a continuum statement), 1, (0.474,0.2,40), is UNCERTIFIED; of the 15, 4 hold under the step-1 minK rule and 15 under the prospective rule, OD-005 open; no transfer to the continuum in either direction)'.
~~~~

- **Gating owner decision or checker (verbatim):** source blocker field: check_r33p.py Q10 historical re-run check (sim/lab/d2_r33p_b6d7cell-t1226-c7633b/check_r33p.py:192-202, comparing DRAFTS entry at :21 against data/lab/d2_r33p_b6d7cell-t1226-c7633b/drafts_sha256_before_after.txt:5; would fail on re-run after an edit, no owner decision makes Q10 binding); check_r31.py C4 FROZEN S1 pin (sim/lab/d2_r31_b6dalg-t1226-cf809a/check_r31.py:26); s1s2fix line_diff.py D2 historical re-run check if a new editorial line is appended (sim/lab/d2_report/s1s2fix-t1224-14e4f8/line_diff.py:85); no OPEN OD covers S1 edits (source field ends here)
- **OD reference reading (as recorded):** NO-OD-REFERENCE (none)

## S2-L69: `research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md` line 69

[NUMERICAL_OBSERVATION; command: `sh sim/lab/known_defects_annex-t1230-774401/run_all.sh`; row `S2-L69` of `items.csv`]

- **Class (as recorded):** NEEDS-REWORDING
- **Location:** `research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md:69`
- **Persistence:** PRESENT (quoted-text source: record:quoted_text)
- **Source record line:** `data/lab/s1s2_persistence_xverify-t1229-7a8fb1/verdicts.csv:19`
- **Defective text** (SHA-256 `e7fcd0f314458df47cfed2982f3ecbbc9544377cc2598af0b28a766424cbb38b`):

~~~~text
- **[NUMERICAL_OBSERVATION]** CONFLICT P103 (boundary/exterior, rule R3): §4.2 (`publication/2026-12/TECHNICAL_REPORT.md:377`) says "Exterior Robin condition for $\sigma$: origin-centred (B6c, B6d stages 1 and 2a) or two-centre (B6d stage 2b)", while the register (`publication/2026-12/CLAIMS_REGISTER.md:713`, B6D-30) records both conditions in stage 2d: "two-centre $x^\infty-1$ = 1.9194 pp with $U$ = 0.0303 pp, **UNDECIDED**; origin-centred $x^\infty-1$ = 1.9234 pp". [reg: B6D-30; NUMERICAL_OBSERVATION; UNREVIEWED] [unreg: U2-11]
~~~~

- **Recorded correction** (from `data/lab/s1s2_persistence_xverify-t1229-7a8fb1/verdicts.csv:19#proposed_wording`, type record-field, SHA-256 `5447802e3b8634d5c6970ffaf1a067868e112d7f8886487084252d5a6824fb43`):

~~~~text
PROPOSED, NOT APPLIED: Qualify S2-L69 as a historical pre-r30 audit conflict resolved in TR §4.2 by D2 r30 (t1224-90a972): 'Historical pre-r30 CONFLICT P103 (boundary/exterior, rule R3; resolved in live §4.2 by D2 r30): the pre-r30 §4.2 text named only B6c and B6d stages 1, 2a and 2b, whereas live §4.2 (`publication/2026-12/TECHNICAL_REPORT.md:377`) now reads "Exterior Robin condition for $\sigma$: origin-centred (B6c, B6d stages 1 and 2a) or two-centre (B6d stage 2b); B6d stages 2c and 2d run and compare both", matching `publication/2026-12/CLAIMS_REGISTER.md:713` (B6D-30).' (Preserve existing bold label and [reg: B6D-30; ...] [unreg: U2-11] tags.)
~~~~

- **Gating owner decision or checker (verbatim):** [INDIRECT: OD-006 is an indirect, ID-level OD reference per the source; the source states no OPEN OD covers these lines directly] source blocker field: check_r33p.py Q10 historical re-run check (sim/lab/d2_r33p_b6d7cell-t1226-c7633b/check_r33p.py:192-202, comparing DRAFTS entry at :22 against data/lab/d2_r33p_b6d7cell-t1226-c7633b/drafts_sha256_before_after.txt:6; would fail on re-run after an edit, no owner decision makes Q10 binding); check_r31.py C4 FROZEN S2 pin (sim/lab/d2_r31_b6dalg-t1226-cf809a/check_r31.py:27); s1s2fix line_diff.py D2 historical re-run check if a new editorial line is appended (sim/lab/d2_report/s1s2fix-t1224-14e4f8/line_diff.py:85); no OPEN OD covers these S2 lines directly (OD-006/007/010/017 are ID-level ODs on S2 cited register entries)
- **OD reference reading (as recorded):** INDIRECT-PER-SOURCE (OD-006)

## Limitations

[OPEN_QUESTION] Whether R24-L1424 is PRESENT (as `blockers.csv` records) or AMBIGUOUS (as its source ledger and this annex find) depends on whether line-specific matching is accepted; this annex does not decide it.

[OPEN_QUESTION] The OD016 corrections are five-cell texts that the caveat says must be restated before they are applied; this annex quotes them as recorded and does not use any restatement.
