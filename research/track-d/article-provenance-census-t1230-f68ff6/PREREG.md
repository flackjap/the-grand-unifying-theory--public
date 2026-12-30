# PREREG — Article PROVENANCE-tag census (task `t1230-f68ff6`)

> Sealed 2026-12-30 by SHA-256 in `PREREG.sha256.txt` before any cited target text is read for adjudication. Any later change is a dated addendum (`PREREG_ADDENDUM_<n>.md`) with its own hash. Author: Claude (research-author role). Read-only on every input.

## 0. Pre-seal reading disclosure

[MODEL_ASSUMPTION; scope: this audit's blindness] Before sealing, the author read: the task file; `AGENTS.md` and `docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md` in full (both are mandatory binding reading for every session and both are also cited PROVENANCE targets, so the author is **not blind** to those two targets); the article's PROVENANCE-bearing lines; the 12-30 spot audit's report (taxonomy, ART-02/ART-04/ART-05 entries, hypothesis); the header of the 12-30 known-defects annex and the header of the 12-30 release-blocking list. No adjudication was done before sealing. The dossier (`docs/Hipoteza_…`), `CLAIMS_REGISTER.md`, `REFERENCES.md`, `publication/2026-12/README.md` and `sim/lab/d3_article/README.md` were not read for content before sealing. The author knows from the spot audit that units on article lines 99 (README sentence) and 125 were previously judged defective.

## 1. Question

Do the PROVENANCE-tagged sentences of `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md` (SHA-256 `409aa61a…250e`, 33 tags) state what their cited targets support, as worded?

## 2. Inputs (hashed at start and at end)

Listed in `sim/lab/article_provenance_census-t1230-f68ff6/inputs.txt`; start hashes in `data/lab/article_provenance_census-t1230-f68ff6/inputs_sha256_start.txt`:

```
409aa61ac79daa5fe374360601d1918ba044e07171992c91e8d8930cb308250e  publication/2026-12/POPULAR_SCIENCE_ARTICLE.md
602c821b49537f62d34b6d32cff70240246e8f9a378ba46c081ae1b16a88ac68  publication/2026-12/CLAIMS_REGISTER.md
e297d23973cd09c4029e310dd94371ffd47f658bdb389f768423bdaf6e93f11d  publication/2026-12/REFERENCES.md
7ada9fc260f69723753e130e0a978236a30c1550fe11b03cae87f6ba92ee5d05  publication/2026-12/README.md
b744c5f4002a25322a8e9736f5f26a1edd459f48c9f66de82312f4badb77248d  sim/lab/d3_article/README.md
63dcc263c961939ab8d18eba93ba1a1edc27310b6eb41ea0b801cc1112a1f957  docs/Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md
cf3a01cc07e010e5421130d3d42499a40e11f00a26113cf73283bad4ba1b1bf8  docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md
0b938228158403f7e4707a27d9183bab632772f46b5534b6f3bfd2ef630a4c97  AGENTS.md
33df392f8442e909f13d9ed54a849e97d6363548187df2ec9fbca2ed7b96ad1b  research/track-d/known-defects-annex-t1230-774401/ANNEX.md
5cb85afc491d84d1b0fd01c43d937e63789aec546f1c5d344da8653a4aa868b2  data/lab/readiness_matrix_successor-t1230-5670ee/blockers.csv
33c70803ce20429c653925bd8a6152972f8bfc12a22d822be50e047886376726  research/track-d/ready-rows-spotaudit-t1230-2578fc/REPORT.md
5b42e53a48b62c00513f8afde55672eb4bb3ba56697953b8c348fbc4fdc163c3  data/lab/ready_rows_spotaudit-t1230-2578fc/verdicts.csv
```

The last four are cross-reference inputs only (annex, release-blocking list, spot audit), not adjudication targets.

## 3. Unit-extraction rule (mechanical; `extract.py`)

1. A *tag* is a match of the regex `\[PROVENANCE: ([^\]]+)\]` anywhere in the article. Expected total: 33. The script aborts if the total differs.
2. Each article line is split into sentences at every position matched by `(?<=[.?!])\s+(?=[A-Z*])` (a terminal `.`, `?` or `!`, then whitespace, then an uppercase ASCII letter or `*`). No abbreviation list is used. The split is applied to the raw line, including tags and HTML comments.
3. A *unit* is one sentence containing at least one tag. A sentence with several tags is one unit; it is judged against each of its targets.
4. The target of a tag is the tag body. It is parsed as `<path>` optionally followed by a space and a section locator (e.g. `§1.3, §2.1`, `N6`, `§7`). The script records the path, the locator, and whether the path exists.
5. Reconciliation: sum of tags over units must equal the total tag count; every tag's character offset must fall inside exactly one unit. Any failure aborts the run. Units are numbered `P01…` in document order.

## 4. Adjudication question and verdict taxonomy

Per assumption 3 of the task, the verdict asks whether **the cited target (file, and section where named) supports the sentence's provenance or process statement as worded**. It does not ask whether any physics is true. Where a sentence makes a claim about the content of a target (e.g. "the archive labels these as…", "the register records…"), the claim about the target is what is checked.

Taxonomy (taken over from the 12-30 spot audit `PREREG.md` §6, with "governing register / primary record" read as "cited target"):

| Verdict | Rule | Defective |
|---|---|---|
| `CONSISTENT` | Supported by the cited target(s) at the named section; no contradiction; no omission of a qualification the target makes mandatory. | No |
| `NEEDS-REWORDING` | Not contradicted and omits no mandatory qualification, but minor imprecision, ambiguous phrasing, paraphrase drift, or a section locator that is imprecise while the cited file still supports the statement. | No |
| `MISSING-PREMISE` | Omits a qualification, condition or scope restriction that the cited target states and that materially narrows the sentence's statement. | Yes |
| `ERROR-FOUND` | Contradicted by the cited target, or the cited target(s) (at the named section, or, if no section is named, anywhere in the file) do not contain support for the sentence's main proposition (source-attribution error), or the target path does not exist. | Yes |
| `NOT-DETERMINED` | Cannot be adjudicated from the snapshot; reason stated. | No |

Section-locator rule: if a named section does not support the sentence but another section of the same file does, the verdict is `NEEDS-REWORDING` (locator slip), not `ERROR-FOUND`, unless the other section's content differs materially from what the sentence states. Multi-target rule: a unit is judged against each target; it is `CONSISTENT` only if each tag's own target supports the clause it is attached to; the unit verdict is the worst per-tag verdict (order ERROR-FOUND > MISSING-PREMISE > NOT-DETERMINED > NEEDS-REWORDING > CONSISTENT). Language: the dossier is in Serbian; a faithful paraphrase of Serbian text is support. Translation judgements are flagged in the rationale.

Borderline rule: any unit whose verdict the author judges could reasonably fall into an adjacent class is flagged `borderline=yes` and gets an explicit sensitivity reading (the outcome recomputed under the adjacent reading).

## 5. Census outcome rule (fixed in advance)

- `PROVENANCE-SUPPORTED` if no unit is `ERROR-FOUND` or `MISSING-PREMISE`; otherwise `PROVENANCE-UNDERMINED`.
- `NEEDS-REWORDING` and `NOT-DETERMINED` counts are reported separately. If more than 3 units are `NOT-DETERMINED`, the outcome is additionally flagged `INCONCLUSIVE-AT-RISK` and the worst-case reading (all ND defective) is reported.
- Relation to the spot audit's hypothesis: the hypothesis ("PROVENANCE sentences may be systematically under-checked and carry undetected defects") is counted as **confirmed for this population** if at least one defective unit is `NEW` (not already listed in the annex or the release-blocking list); **not confirmed** if every defective unit is already listed or there are none. A sensitivity reading is given for every borderline unit.

## 6. Quote-check method (`quote_check.py`)

`verdicts.csv` columns: `unit_id, article_line, article_quote, targets, target_quotes, verdict, borderline, rationale, advisory_wording, cross_ref`.

- `article_quote` must equal the exact unit sentence produced by `extract.py` (byte-identical) and occur on `article_line`.
- `target_quotes` is a ` || `-separated list of `path:line|quote`; each quote must be a non-empty verbatim substring of that line of that file. Each unit must have at least one target quote from each of its cited target paths, unless verdict is `ERROR-FOUND` for a nonexistent path.
- For every `ERROR-FOUND`, `MISSING-PREMISE` and `NEEDS-REWORDING` unit, `advisory_wording` is required and must be insertion-only relative to `article_quote` (the old sentence is a character subsequence of the new one, and they differ). For `CONSISTENT` units it must be empty. Wordings are advisory and never applied.
- `cross_ref` for defective units must be `NEW` or `ALREADY-LISTED:<path>:<line>`; each cited line must exist and contain the article line locator (`POPULAR_SCIENCE_ARTICLE.md:<n>`) or the unit's verbatim distinguishing text.
- `--self-test`: runs the checker on (a) the real file (must pass), (b) a copy with one target quote mutated (must fail), (c) a copy with one advisory wording mutated by deleting its first character (must fail as non-insertion). The self-test passes only if (a) passes and (b), (c) both fail.

## 7. Cross-reference sources

Known-defects annex: `research/track-d/known-defects-annex-t1230-774401/ANNEX.md`. Release-blocking list: `data/lab/readiness_matrix_successor-t1230-5670ee/blockers.csv`. A defect is `ALREADY-LISTED` only if one of these lists an item at the same article line whose described defect is the same defect. Listing only in the spot audit (not in either list) counts as `NEW` for this rule but is disclosed.

## 8. Independence

The author is the same provider (Claude) as the article's author. This audit is not independent. Independence comes only from the cross-provider review.

## 9. Scope (N3)

The outcome concerns only the fidelity of the article's provenance sentences to their cited targets at the pinned hashes. It says nothing about physics, any model, any model class, or the foundational hypothesis.
