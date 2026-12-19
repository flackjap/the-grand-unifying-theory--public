# PREREG_R20 — D2 r20 + D1 r14 (correction only; sealed before any draft edit)

Author: Claude (research-author role), 2026-12-19. Task: `.lab/TASK.json` (track D, D2 r20 + D1 r14).

## 1. Question

Do the 20 non-FAITHFUL unit verdicts of the cross-provider text audit t1219-0062fc
(`data/lab/d2_s4c1a_xverify_t1219-0062fc/verdicts.csv`) hold up under an independent primary-source re-check?
After they are corrected, do §§4.10–4.20 (C1a part) and §§7.5–7.7 of `publication/2026-12/TECHNICAL_REPORT.md`
state the C1a identity, its normalization derivative, the convergence floor, the discriminating diagnostics and
the imposed gravitational reading no more strongly than the register (C1A-01 … C1A-34, B6-01 … B6-06, with notes)
and the cited primary artifacts allow, with every register status unchanged?

## 2. Pinned inputs (confirmed before sealing)

- `publication/2026-12/TECHNICAL_REPORT.md` SHA-256 `f04f799c49173c546cf177fb5514ee08262f5985616b4e444fc9c5b4d98ffea3` (equal to the audit's sealed hash).
- `publication/2026-12/CLAIMS_REGISTER.md` SHA-256 `4ffb4b113e814215dc0c94251d7fe696863a30d13f68d1af7ad81109a68ef376` (equal to the audit's sealed hash).

## 3. Units (fixed)

Pinned report lines: 488, 489, 490, 497, 502, 508, 509, 529, 538, 543, 545, 557, 564, 565, 567, 576, 578, 709,
710, 727. Plus one header line inserted after pinned line 16 (the D2 r19 header line). No other report byte changes.
Register: one "D1 r14 revision note" section inserted immediately above the "D1 r13 revision note" heading; nothing
else changes (no claim, Kind, Scope, Source, Status or Reviews cell; no per-entry note; no new entry).

## 4. Disposition categories

ACCEPTED-APPLIED (audit proposal applied as stated), ACCEPTED-MODIFIED (finding accepted; wording grounded in the
register / primary source rather than copied from the audit), CHALLENGED (finding rejected, with a primary-source
reason), STALE-NOT-FOUND (the pinned line no longer contains the audited text). Each disposition records a verbatim
fragment of the pinned line and at least one primary-source locator `file:line`.

## 5. Governing sources for the re-check

`research/track-c/C1-virial-identity/AUDIT.md`; `publication/2026-12/CLAIMS_REGISTER.md` (claim cells and dated
notes); `research/track-c/C1-novelty-matrix/NOVELTY_MATRIX.md`; `research/track-b/B6-derived-vs-assumed/xverify/VERIFICATION.md`;
`publication/2026-12/REFERENCES.md`; `docs/research/review-records/t1129-f80d09/r2-antigravity-inv62.json`;
`data/lab/c1_virial/nonsolution_controls.csv` (read only). Audit replacement texts are proposals, not instructions.

## 6. Same-class sweep (record only, never edit)

Over the edited report outside the 20 units, and over `publication/2026-12/POPULAR_SCIENCE_ARTICLE.md`, count
occurrences of these fixed phrases and record every hit as a deferred follow-up:
`[unreg: U4C-1]`; `C1A-01 … C1A-33`; `undiagnosed`; `not diagnosed`; `Proposed for a later D1 task`;
`NOVELTY_MATRIX.md:377\`, \`:441`; `not retrieved by D1`; `far from zero`; `does not hold for arbitrary non-stationary data`;
`exponential fall-off`; `independent confirmation of $M_g=M_i$`; `M_g=M_i`.

## 7. Task checker (`sim/lab/d2_report/r20_c1a_s4/check_r20.py`), PASS requires all of

1. Byte-level read (no newline translation); no CR byte in either draft.
2. Exact reconstruction: reversing the declared edits gives the pinned per-line hashes and the pinned whole-file
   SHA-256 of both drafts; re-applying them reproduces the current bytes.
3. Every declared edit lies on one of the 20 task units (fixed set in the checker, independent of the edit table).
4. Applied text present, old text absent, header line and r14 note present exactly once.
5. Required qualifiers present on each corrected line; every numeral of each corrected line occurs in its declared
   primary-source lines.
6. Claim-row census: statuses equal `sim/lab/d1_register/r10_status_baseline.json` for every row.

## 8. Negative controls (`run_r20_controls.py`; every one must be REJECTED, base must PASS)

N01 edit to an undeclared report line; N02 status change of C1A-15; N03 claim-cell change of C1A-15; N04 CRLF on an
unlisted report line; N05 CRLF on an unlisted register line; N06–N08 revert the fixes at pinned 489, 557 and 490;
N09 delete a required qualifier (fixed-charge premise at 489); N10 unsourced numeral in the 709 line;
N11 edit-table widening (a copy of the edit table declaring an extra edit on pinned line 491, with the draft carrying
it, so exact reconstruction succeeds and only the fixed unit set can reject it); N12 delete the header line;
N13 alter the r14 note.

## 9. Repository checks

Existing section checkers (`check_section4_c1a.py`, `check_section7.py`, `audit_strongest_section4_c1a.py`) and
`check_register.py --brief` are run on the pinned and the edited drafts; differences must be attributable to the
declared edits and are explained. `make verify`, `make replay-check`, `make stage0-verify` run only inside an
isolated copy under `$LAB_SCRATCH` (python3 -I -B, PYTHONDONTWRITEBYTECODE=1). A before/after workspace manifest
must show no change outside `scope_paths`.

## 10. Success / failure

Success: all 20 dispositioned with verbatim match + locator; checker PASS; all controls REJECTED; three repository
checks pass in the copy; no out-of-scope change. Failure: any of these not met, any status/claim-cell change, any
edit outside the units, or an audit proposal applied where the source says otherwise.
