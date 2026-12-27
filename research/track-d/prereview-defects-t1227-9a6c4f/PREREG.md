# PREREG — Pre-review known-defects ledger (task t1227-9a6c4f, 2026-12-27)

Author: Claude (research-author role). Read-only bookkeeping on text and provenance. Sealed before any collection script is written or run; its SHA-256 is in `PREREG.sha256.txt`. (A first seal attempt at 11:31:08Z produced a file holding only the hash table, because the shell here-document was blocked; it was overwritten by this complete text before any script existed. Disclosed in REPORT §9.)

**Scope (N3).** This ledger concerns draft text, provenance and checker bookkeeping only. It says nothing about physics, any model class or the foundational hypothesis. It changes no draft, no register status and resolves no owner decision. It is not release clearance.

## P1. Question, success and failure conditions
Question: which known defects recorded by merged lab records since 2026-12-21 are still present in the three drafts (technical report TR, claims register CR, popular article ART) and the Section 1/2/9 drafts (S1, S2, S9), and which open owner decision (OD) blocks each one?
Success: TASK.json success criteria 1–8, unchanged. Failure: TASK.json failure criteria, unchanged. A disagreement between the two implementations, or an undetected control, is reported, not reconciled.

## P2. Corpus (fixed before collection)
**C (label-qualifying records).** Exactly the files in the P8 table whose path matches one of:
- `research/track-d/<dir>/REPORT.md` or `PREREG*.md`, where `<dir>` carries a task id `t12DD-xxxxxx` with DD ≥ 21;
- `research/track-c/C2-reference-verification/r3-t1227-31ebee/REPORT.md`, `PREREG.md` (the only C2 subdirectory dated ≥ 12-21 with such files; the top-level C2 r1 files are dated 2026-12-12 and excluded; `r2/` has no REPORT/PREREG);
- `docs/lab/D1_R*_REPORT.md`, `D2_R*_REPORT.md`, `D3_R*_REPORT.md` whose first date string is ≥ 2026-12-21 (D3_R5 has no date string; its task ids are t1227, so it is included), and `D2_R33P_REPORT.md`;
- `docs/lab/RELEASE_INVENTORY_2026-12-26.md`.

**OD register.** `docs/research/owner-decisions.json` (authoritative for status and `blocks`) and `docs/research/OWNER_DECISIONS.md`.

**Supplementary string sources (disclosed addition to the task's corpus definition).** Used only to fetch the verbatim old/new strings of proposals that a corpus record names, never to qualify an item: `research/track-c/C2-reference-verification/r3-t1227-31ebee/PROPOSED_CORRECTIONS.md` (PC-xx strings, as D1 r25 itself parsed them) and `sim/lab/d2_r31_b6dalg-t1226-cf809a/edits.py` (OD-016 line strings and the r31 header note).

**Targets.** TR, CR, ART = `publication/2026-12/{TECHNICAL_REPORT,CLAIMS_REGISTER,POPULAR_SCIENCE_ARTICLE}.md`; S1, S2, S9 = the `SECTION{1,2,9}_DRAFT.md` files in their D2 task directories; checker-control target `sim/lab/d3_article/run_controls.py` (C33 only).

## P3. Qualifying labels
A corpus statement qualifies an item if it labels a draft-text or checker/control defect as: deferred, not applied, held, unresolved, stale, a divergence, a literal defect, not discriminating, or an open question about draft text. The collector also emits every corpus line matching the case-insensitive regex
`deferred|not applied|\bheld\b|unresolved|\bstale\b|divergen|literal defect|not discriminat` to `label_hits.csv`, with a disposition (the item ids whose source locator is that line, or `NOT-ADJUDICATED`). Items are curated by the author from the corpus; every item carries a source locator (path:line) whose line is machine-verified to contain a declared anchor substring. No item without a corpus locator.

## P4. Severity rubric (sealed)
- **S1** literal mathematical or factual error in draft-cited text (including a stale count presented as the current state of a live register).
- **S2** contradiction between two draft documents, or between a draft and its register source or a merged certificate/record it cites.
- **S3** missing qualification, premise, version pin or disclosure, with no contradiction.
- **S4** stale bookkeeping, checker or control defect (not in draft text).
The level is the one matching the source record's own wording; a more severe level is used only when the source record itself states the stronger property (e.g. "contradict", "literal defect").

## P5. Applicability classes (sealed)
- **OD-BLOCKED** an open OD (status OPEN in `owner-decisions.json`) names the item or its mechanism in its question, significance or `blocks`.
- **CHECKER-BLOCKED-NO-OD** a frozen check prevents the edit but no open OD covers it.
- **APPLICABLE-CORRECTION-ONLY** no owner action is needed.
- **ALREADY-TARGETED** an existing deferred or held task's scope covers it (requires a corpus locator naming that task).
Each row gives the blocking OD id or `none`. Where a corpus record calls something an owner-level question but no OD entry exists, the class is CHECKER-BLOCKED-NO-OD (if a frozen check is the obstacle) and the record's wording is quoted.

## P6. Persistence rule (sealed)
Counting is Python `str.count` of the exact recorded string (no normalisation) over the whole target file, and over the recorded target line (1-based, split on `\n`).
- Item with a recorded old string: whole-file count 0 → **ABSENT**; count > 1 → **AMBIGUOUS**; count 1 and the count on the recorded line is 1 → **PRESENT**; count 1 elsewhere → **MOVED** (new line reported). If no line is recorded, count 1 → **PRESENT** (line reported, flagged `line_recorded=none`).
- Where a new string is recorded, its whole-file count is reported (`new_count`). Old ABSENT with new_count = 1 means the correction was applied.
- Item with only a new string (pure addition, e.g. the r31 header note): new_count 0 → **PRESENT** (the addition is missing); new_count 1 → **ABSENT**; > 1 → **AMBIGUOUS**.
- Item recorded only by description: **NOT-STRING-CHECKABLE**. If the author uses a locator string chosen from the target (not recorded by the source), the row is flagged `string_origin=author-anchor` and the verdict is computed by the same rule.
- Delimiters: single backticks wrapping a whole quoted string in a source record, and the double-backtick delimiters of PROPOSED_CORRECTIONS.md, are not part of the string.

## P7. Independent implementation and controls
`verify_independent.py` shares no code with `collect.py`: it re-extracts strings from the supplementary sources with its own parsing (line scan for PC strings; `ast` literal extraction for `edits.py`), re-reads targets and recomputes every verdict, writing `ledger_independent.csv` and `agreement.txt` (AGREE or the list of disagreements). Controls (`run_controls.py`, on scratch copies under `$LAB_SCRATCH`): (a) one PRESENT old string replaced → ABSENT; (b) a line inserted before a PRESENT target line → MOVED; (c) a PRESENT old string duplicated → AMBIGUOUS; (d) a corpus record removed → missing-item report (collector exits nonzero naming the items). Two full runs must be byte-identical; input hashes at start and end must match.

## P8. Input hashes at seal (SHA-256; corpus, OD register, supplementary sources, targets)
```
dcb8117bda463947a221f28d374337824b21174692050df864724ab39e8565f7  docs/lab/D1_R17_REPORT.md
f5add81e57fb29ff984740ddd787f04a252cb08647fc6a5e7bab9900b5af8e75  docs/lab/D1_R20_REPORT.md
c9ef11c2929e1d0b329ca89c368f9829391a0c1a60ae369ca69bed2f39164496  docs/lab/D1_R21_REPORT.md
2626d800affe70f1711b695d3dbdf327b259186c20467f839acbcbac6ddcb7de  docs/lab/D1_R24_REPORT.md
29f3a03427278b9f518cea59d9378a8382bd2ca838ea3ba6fdf873fffaa06eb8  docs/lab/D1_R25_REPORT.md
ae699da7b3e276fc76c2edbfaf758403dd96f309d6b9eea240f8ade932c4893e  docs/lab/D2_R22_REPORT.md
84b97d908c8b4d40a320f462d65771a273907b0cbe1567aed05127a10c5a5078  docs/lab/D2_R23_REPORT.md
c583a95a705a439aaad6be8c45e8fa9ad0633409f00153699bfef5d149832b50  docs/lab/D2_R24_REPORT.md
7740e912da16847a9f2c7adc6220d32b06ee9643f3986de070e3655d756c35e8  docs/lab/D2_R25_REPORT.md
c84a85c55abfb3baa3d36093dbb91a9869e3929272df9d9ae515e700a481efd7  docs/lab/D2_R26_REPORT.md
6d790395225bc10f6c10992bb8fbceddb5dd0d8a0aa752d50a78f34e47716eaf  docs/lab/D2_R29_REPORT.md
a4144981350d22aa7b5595c4eadbe4cc197535db994f6f1bc53a3993119a62a7  docs/lab/D2_R30_REPORT.md
94b34391130d2332624174c330317ea9fd2df1d204f129c7bc79aa16d7041d45  docs/lab/D2_R31_REPORT.md
7e9edbd5bf4f583b97bc4a5c152736e07501b6759e17654e002aa4e14301658f  docs/lab/D2_R32_REPORT.md
1a3d24f3b31da373b31c9a3303ba5f772969ca9e3370e6f0d69452d221a7e433  docs/lab/D2_R33P_REPORT.md
7672567773b80bf36b5d5e80c3c53bcf64a78209e73beac695d2eaf1466e5209  docs/lab/D3_R4_REPORT.md
97a91fe0fd7add2af65bdea5ca25c838686bc8da93e72267373b1ddcd2c3ab23  docs/lab/D3_R5_REPORT.md
770e5f73f6b039e11c7580f5ab11ff60c3ada5e3a2d4850537307d87215a5ce6  docs/lab/RELEASE_INVENTORY_2026-12-26.md
9ccc2b6e51f9e1585c10c64c30c96b21114b630ee1d790d3e70efa4a32aba05e  docs/research/OWNER_DECISIONS.md
d3fa25746f0aef7021c6e3afb0e166c8631e5ce9219d805bc60bed710edfc584  docs/research/owner-decisions.json
e17a90bc9ed280d7f1bd67b9255d669be4c48abf39032df4d705fb79336a314e  publication/2026-12/CLAIMS_REGISTER.md
fd8d95649bbe50566fe619b6dbe893200ff8743153161d358d964ef291a372e0  publication/2026-12/POPULAR_SCIENCE_ARTICLE.md
2ae5bb61cb4373e117b9a3b21bbf1cb996e5230bd0e01bd553d12044edc1d6e1  publication/2026-12/TECHNICAL_REPORT.md
306ae72b2e02e520d1782cd5db60fb89b845e3d07d69a112a5d8498ee4094609  research/track-c/C2-reference-verification/r3-t1227-31ebee/PREREG.md
47c73e62d73a35df9fbdebb76715b42723fd2041a68d7ca47f9b884a9bdbafaa  research/track-c/C2-reference-verification/r3-t1227-31ebee/PROPOSED_CORRECTIONS.md
afae0c55010eff1e734eca95b449b672043560a2f86d95a5089c8ede343771c8  research/track-c/C2-reference-verification/r3-t1227-31ebee/REPORT.md
e62d659884b307b5a24bf2796b709ea57c5e0f95fab93ff2b04ac9a105f4f257  research/track-d/D1-r20-b2r302-t1223-6f190a/PREREG.md
71591f3fe5f2c92421d02967a9e1a70501742623ccd623920acf99160673983e  research/track-d/D1-r20-b2r302-t1223-6f190a/REPORT.md
b9d85793ab7c274e49357a8ffaf7035a72f35729e2da081fc9c56f4cfa64f503  research/track-d/D1-r21-records-t1223-f3de27/PREREG.md
b6e9db2acd723f491863a9fa42b02008ce66ea7d2befe1db8fd8a195ba08d292  research/track-d/D1-r21-records-t1223-f3de27/REPORT.md
236816fd54219859d4c0dd0b94c6ce99fb633059674c2259e424cc54062dbdfd  research/track-d/D1-r24-b6dnotes-t1226-0cb2e7/PREREG.md
ed823a872bf6bf2d763081d54faa6a175fcc3cad45fbcf6f4c594d3bd2437fe9  research/track-d/D1-r24-b6dnotes-t1226-0cb2e7/PREREG_AMENDMENT_1.md
362b456813b9b212108044f55074d24354dd9532551bbdb454dba047788e240c  research/track-d/D1-r24-b6dnotes-t1226-0cb2e7/REPORT.md
902c2aa19c4719fad610f01225711edce290991555fb3720ab58cc68459b15f5  research/track-d/D1-r25-records-c2r3-t1227-9152cc/PREREG.md
2427d277761aa2025885fd6edd5175a9e33bdfd3500cfee275bfc3080536f9be  research/track-d/D1-r25-records-c2r3-t1227-9152cc/PREREG_AMENDMENT_1.md
c8dea238bb27368f6d3acb7a9818f8b73f76b69a4337ea228b2ce0b136e27a1a  research/track-d/D1-r25-records-c2r3-t1227-9152cc/REPORT.md
e181a25de17520c6630ddca14910c8276d4a64229f207390c8f350ac6d1f2184  research/track-d/D2-foundation-xverify-t1224-7274e3/PREREG.md
0f4b450217296c09fb4b817dc2dcd0151ea0ac25ba39d123283c42d2e1d1b38c  research/track-d/D2-r25-g3-t1222-1f7457/PREREG.md
31f61980c2c54869175b227be6e1190fa7300e46f61be657f47db6dc561a4f55  research/track-d/D2-r25-g3-t1222-1f7457/PREREG_REV1.md
3d0e3d43584b52cd46612d41c24b9ce11203095ef52f51c572c0a918364de325  research/track-d/D2-r25-g3-t1222-1f7457/PREREG_REV2.md
3f9d483529ca85b6057e9648f2003a717583e2f1b46398738171c917f398332d  research/track-d/D2-r25-g3-t1222-1f7457/PREREG_REV3.md
8bc4457efa0f1255c6a7414bebc1ee48bfe8b53b911f388d049389301ad002e1  research/track-d/D2-r26-s10fix-t1223-e49518/PREREG.md
7ecb8756e8e7cf385d51eac43dca49d51abc8192f21126c40e22de4dc2bd4e52  research/track-d/D2-r26-s10fix-t1223-e49518/REPORT.md
88d96040540fd0e5c469a667b33bd7d6144d8e40a3b28f7bbb59cb4a28367073  research/track-d/D2-r30-foundfix-t1224-90a972/PREREG.md
e2701bbfb5677a0fecc91175b32a64539bdde5d587fd43e6128449447accf1de  research/track-d/D2-r30-foundfix-t1224-90a972/REPORT.md
89b0035ed745681442f9f04b1a7a4fb65a5fed28331c471d28e413b4b842988d  research/track-d/D2-r31-b6dalg-t1226-cf809a/PREREG.md
fe2cf6cdef2ff9a5c8f9a85bcf13e52134f811c43ed05809d8dc3956ac07a9e2  research/track-d/D2-r31-b6dalg-t1226-cf809a/PREREG_R1_ADDENDUM.md
ab813f28455b87cbeca4a69d5926dd9d5a0d03c97b9e575c7635b6b1a2847761  research/track-d/D2-r31-b6dalg-t1226-cf809a/REPORT.md
b9aa229415887f8c5b7f1c4a9072d10779ad1601ae0de5b5d2ab952ce5923922  research/track-d/D2-r32-b6ds5-t1226-dac83d/PREREG.md
47e3a1c5b22d42ef0f47e1e2228bb3e483912591eeed1f037821dd8e9d12e7bc  research/track-d/D2-r32-b6ds5-t1226-dac83d/REPORT.md
4d1a9305abf50a93745395cac3c618e98d416640688f63ebe24783b622333712  research/track-d/D2-r33p-b6d7cell-t1226-c7633b/PREREG.md
e2eb318d50572cfe919c8a5a8fd17fe2ffc3d2d05063ee344f3f4207b78d48fb  research/track-d/D2-r33p-b6d7cell-t1226-c7633b/PREREG_A1.md
fbccfcacee7f083d6a277564fefe51db177f77a55f64fb675276bc854e597389  research/track-d/D2-r33p-b6d7cell-t1226-c7633b/REPORT.md
0acb1eb7a5f4271df668c0b68997e36758885127a001988147c1483d36807b13  research/track-d/D2-s10-xverify-t1223-96f0ef/PREREG.md
da2647014cda3d087f32a95d9c9de3e9ec2b8920ad437899fc03ef999f5d0077  research/track-d/D2-s11-xverify-t1224-9232a3/PREREG.md
9539e4f82130d3032c47f0f9f50e8782838b3db2115e41982dddb038bdc56d20  research/track-d/D2-s11-xverify-t1224-9232a3/PREREG_AMENDMENT_R1.md
250b5aa4ad3b0efae12f3bced0e3e65d937c591dc1bd452b69e6aa734dd64c38  research/track-d/D2-s1s2-xverify-t1224-887bd5/PREREG.md
4f3bf8031dbd1d3726af5fb655a4e3febfa2a1d859624d4f0bd60103202edc25  research/track-d/D2-s1s2fix-t1224-14e4f8/REPORT.md
81e676e5474550501246caaba68bcf8d583cf3414b609fd3daa55a75a9e85d8b  research/track-d/D2-s7rest-xverify-t1221-0513dd/PREREG.md
6445a091fea45e6812e699883dcaf116710de3b4ac4cd46ae4125113775f57d0  research/track-d/D2-section1-t1222-d40302/PREREG.md
460083c8f0245966e296453ac5e83013ad1083cc73e67bdd7a87a2db3f0df646  research/track-d/D2-section1-t1222-d40302/REPORT.md
629303e28fd42aa820bc0539d5fab7afb4dd640de273f3b94dde419be3ec9bfa  research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md
507014bb1eea6f35b2374d3b07b6bc2ee7105b796395be21afe5f28b34ec73d4  research/track-d/D2-section2-t1222-d60bf4/PREREG.md
2a2d99032457f95c0583a7c86af186319a01443c8b8a5448c644ac6076b49320  research/track-d/D2-section2-t1222-d60bf4/REPORT.md
d799f099813076e713e3f85285f748defd2e99e5709322df4cfd4e196ac7fd5b  research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md
90c61e5674d7b64f1d0cede0ee8d3edc0ba4a1b7901361c7bafa6f332709c6d3  research/track-d/D2-section9-t1218-fb2b1d/SECTION9_DRAFT.md
6518b4ec276d79670246a9c363da8b3bfbed85a04ad05ba94899400fb5e73a58  research/track-d/D3-article-n3audit-t1223-e46c1c/PREREG.md
9120d123ab6169e61b5c31aed06bb6ccc8c7ae0c5a412a83a45dc5656e90f8fa  research/track-d/D3-article-n3audit-t1223-e46c1c/REPORT.md
5b304cb29ad8ddf3ad6a11569b00ac162f24271f3dae13078d1d6a19f5d5ce4e  research/track-d/release-inventory-r2-t1226-724016/PREREG.md
ac4d13fe5e0bd354129d3f8362f91fccf1e23b1cba06065176f2b22f90a763b3  research/track-d/release-inventory-r2-t1226-724016/REPORT.md
bb1414db5adf53565b4ce4009b5fa7379edce0316c5205f10fae8a1b8ff42086  research/track-d/release-inventory-t1222-61f333/PREREG.md
e005a169f2be5697a45119efd47a3061c4a880731dc432aaed8c1c993e148182  research/track-d/release-inventory-t1222-61f333/REPORT.md
b2410af5399b8422018a95e5b36a45459a4b0ff024ac1a879ebc07315d043eff  sim/lab/d2_r31_b6dalg-t1226-cf809a/edits.py
fe07dcd441f23fc02d5f103930ee95115c2c7c8bb6c32d1c09ec47fed5bc08a0  sim/lab/d3_article/run_controls.py
```
