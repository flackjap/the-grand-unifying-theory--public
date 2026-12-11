# D3 article checker (task D3 r1, 2026-12-11)

Machine check of `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md` against the claims register **as it stands** (`publication/2026-12/CLAIMS_REGISTER.md`, read live, never edited), the eligibility rule of `publication/2026-12/README.md`, `publication/2026-12/REFERENCES.md`, and the preregistered forbidden-phrase list.

## Files

| File | Purpose |
|---|---|
| `forbidden_phrases.txt` | Preregistered before any article text was drafted. SHA-256 `58fa02b13d46be2f0cc83f08176bb0aae3133d8f33c308f12cab4679412a90d0`; the checker fails if the file changes. |
| `check_article.py` | The checker (stdlib only). |
| `untagged_allowlist.txt` | Hand-audited list of untagged, non-substantive article sentences (revision 2). |
| `approved_headings.txt` | Non-substantive section labels exempt from the tag requirement (revision 3). The title is fixed in the checker (`APPROVED_TITLE`). |
| `run_controls.py` | Builds corrupted copies of the article in `$LAB_SCRATCH` and requires the checker to exit non-zero on each; writes `data/lab/d3_article/controls.txt`. |

## Commands

```bash
python3 -I sim/lab/d3_article/check_article.py --log data/lab/d3_article/check_pass.log   # must exit 0
python3 -I sim/lab/d3_article/run_controls.py                                             # must exit 0 (all controls rejected)
```

`run_controls.py` writes its corrupted copies to `$LAB_SCRATCH/d3_controls/` (default `data/lab/scratch/d3_controls/`); they are not evidence and are not committed.

## Article tag syntax

| Tag | Meaning | Checked |
|---|---|---|
| `[reg: ID, ID]` | Support from register entries | each ID exists; status is `REVIEWED-SAME-PROVIDER` or `REVIEWED-CROSS-PROVIDER` (no `CONTESTED`); inside a headline zone only `REVIEWED-CROSS-PROVIDER` |
| `[reg-unrev: ID] [UNREVIEWED – not eligible for release text]` | Draft-only citation of an `UNREVIEWED` entry | status is exactly `UNREVIEWED`; the visible marker follows immediately; not allowed in a headline zone |
| `[withdrawn: ID]` | Mentions a withdrawn statement as withdrawn; never support | status is `RETRACTED`; not allowed in a headline zone |
| `[HYPOTHESIS]`, `[OPEN_QUESTION]` | Classification labels | — |
| `[ESTABLISHED: KEY]` | Established physics/mathematics | KEY is a key of the `REFERENCES.md` table whose Verified cell starts with `**Content checked` (revision 2, review R5: REFERENCES.md forbids article use before verification), or the literal `ref needed` (visible placeholder). Bare `arXiv:` ids from register Source cells are rejected (no content-checked ledger row). |
| `[PROVENANCE: path …]` | Owner intuition (N6) or project-process statement; provenance, not evidence | the path exists in the repository |
| `[PLACEHOLDER: text]` | Arc content with no eligible support | not allowed in a headline zone |

Headline zones (revision 1, review F3) are fixed by **document structure**: everything before the first `## ` heading (title and standfirst), and the whole `## Conclusions` section up to the next level-1/2 heading (exactly one Conclusions heading is required). The `<!-- HEADLINE-BEGIN -->` / `<!-- HEADLINE-END -->` markers must each occupy their own line, at least two zones are required, and every non-blank, non-editorial line of the structural zones must lie inside markers. Eligibility is enforced on the union of marked and structural zones, including the marker lines. Lines starting with `*Editorial:*` and HTML comments are excluded from the word count, the forbidden-phrase scan and the claim heuristic; tags in them are still validated, and editorial lines may not carry register tags at all.

## Other checks

- Body word count in [3000, 5000] (tags, markers, comments and editorial lines excluded; inline math counts as one word).
- Forbidden phrases: case-insensitive whole-phrase match per sentence. A hit needs an inline `<!-- fp-ok: reason -->` in the same sentence. Entries marked `@od005` (`proven`, `index-zero-proven`) need the same sentence to name `OD-005` and both tolerance readings (`prospective`, `step-1`); `fp-ok` does not exempt them.
- Claim heuristic: a sentence that contains a digit or a result word (found, shows, holds, fails, theorem, verdict, computed, derived, bound, result, identity, count, …) must carry a tag. This is a heuristic; it does not replace human review of whether a sentence is substantive.
- Required content: citations of B4K-22, B4K-25, B4K-26, B6C-12, B6D-16, B6D-17, C1A-02, B6-01, B6-03, and an N3 sentence ("neither confirm … nor exclude … foundational …"). `withdrawn` tags never satisfy this check.
- Revision 1 (review F1/F4; **added after drafting, not preregistered**):
  - *Required caveats*: for each required ID, at least one sentence citing it must contain the caveat wording (e.g. B4K-22 "not new as a theorem"; B4K-25/26 "conditional, not established"; B4K-25 "radial"; B6D-16 "fail"; B6D-17 "change"/"sensitiv"; C1A-02 "does not claim novelty"/"no novelty is claimed"; B6-03 "does not produce relativistic gravity"; B6-02 "does not produce a spin-2"; B6-01 "imposed").
  - *Mandatory qualifier*: every sentence citing B6C-12 must contain "origin-centred Robin" (register r4 note on B6C-12).
  - *No novelty assertion*: sentences citing B4K-01, B4K-22, C1A-02, C1A-21, C1N-01 or C1N-02 must not contain "unprecedented", "is new", "is novel", "new result", "first ever", etc.
  - *Withdrawal statement*: a sentence with a `withdrawn` tag must state, outside the tag, that the statement "was/is/has been … withdrawn/retracted".
  - These are pattern checks. They catch removal or simple reversal of a caveat, not every paraphrase that weakens it; a reader is still needed for faithfulness.
- Revision 2 (review R1–R6; **added after drafting, not preregistered**):
  - *One-line tags*: a tag must lie on one physical line. The checker fails if folding line breaks finds more tags than the per-line scan, if a tag opener is unclosed at line end, or if a tag-like bracket is malformed (e.g. `[ reg: …]`).
  - *Sentence splitting*: sentences split after `.`, `!` or `?` (optionally followed by closing quotes, brackets or `*`) and whitespace, whatever the next character's case; `e.g.`, `i.e.`, `et al.`, `cf.`, `vs.`, `Eq.`, `Eqs.`, `Fig.`, `No.` and `approx.` are protected.
  - *Tags end the sentence*: in a tagged sentence no letter or digit may follow the last tag (apart from the UNREVIEWED marker).
  - *Untagged-sentence allowlist*: every untagged body sentence must appear verbatim (whitespace-normalized) in `untagged_allowlist.txt`, a hand-audited list of non-substantive sentences (questions, transitions, reading guidance). The allowlist SHA-256 is printed in the log.
  - *Withdrawal statement* (tightened): only "was/were/has been/have been withdrawn/retracted" counts, and the sentence may contain no negation or reinstatement word (`not`, `never`, `no`, `still`, `valid`, `remains`, `stands`, `reinstated`, …).
  - *Further caveat patterns*: B4K-25 "symmetry zero mode" and "nonzero purely imaginary"; B4K-26 "in plain words"; B6C-12 "24, 30 and 36" and "in-phase"; C1A-01 "gradient" and "massless". Any sentence containing "purely imaginary" must also contain "nonzero".
- Revision 3 (review D3-R2-01…05; **added after drafting, not preregistered**):
  - *Headings*: headings are no longer skipped. The single level-1 heading must be exactly the owner's title `What If Matter Is a Motion of Space Itself?`, which is exempt from the phrase scan by exact match only, and only once. Any other level-1 heading fails. A lower-level heading is exempt only if it appears verbatim in `approved_headings.txt`. Otherwise it must carry a tag, and then goes through the sentence checks and the line-wise headline eligibility check. An untagged, unapproved heading fails.
  - *fp-ok token*: each `<!-- fp-ok: … -->` comment is replaced internally by the private-use character U+E000. The article may not contain U+E000 or the retired literal `FPOKSENTINEL`, so visible prose cannot impersonate an annotation.
  - *Banned paraphrase*: "zero-energy direction" (misstates premise A2 of B4K-26).
  - *Further caveat patterns*: B4K-26 "maps to zero" and "far-field value of σ"; B6C-12 "at least 64 units", "80 units" and "two exterior conditions tested"; B4K-12 "radial".
  - The log reports distinct IDs in `reg`/`reg-unrev` tags (withdrawn mentions excluded) and distinct withdrawn IDs separately.
- `--list-untagged` prints every untagged body sentence (normalized) to stderr, which is the input to the manual audit behind `untagged_allowlist.txt`. `--allowlist P` selects another allowlist.

Exit codes: 0 pass, 1 check failure, 2 I/O error.
