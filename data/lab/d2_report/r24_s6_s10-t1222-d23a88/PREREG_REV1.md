# D2 r24 with D1 r17, revision 1 — supplemental pre-registration (task t1222-d23a88)

Written 2026-12-22, before any revision-1 edit of `publication/2026-12/TECHNICAL_REPORT.md`, `publication/2026-12/CLAIMS_REGISTER.md` or `docs/lab/D2_R24_REPORT.md`. The original `PREREG.md` and `PREREG.sha256.txt` are preserved unchanged. This file supplements them; it does not replace them.

## Q1. Disclosed omission in the original manifest (review finding R3)

The original statement that `PREREG.sha256.txt` hashes "every input file" was false. Four files read by `recheck.py` (v1) or `check_r24.py` (v1) are missing from it:

| File | Read by | Supports |
|---|---|---|
| `data/lab/d2_report/section6/reimpl_archived_seeds_O3.txt` | `recheck.py:53`, `check_r24.py:197` | the full-precision archived $f$ for $d=4$ (quantile 0.1300) |
| `data/lab/b4k/reexec_step3c-t1221-0eef92/runs.json` | `check_r24.py:214` | G3 phase timings (526.5 s, 540.1 s, cap 540 s) |
| `data/lab/b4k/step3c/bracket.csv` | `check_r24.py:215` | the committed bracket, its timings and `n_neg`/`sign detQ` |
| `data/lab/b6d/reexec_stage1_2a-t1221-6e3d9b/runs.json` | `check_r24.py:217` | the B6d receipt count (21) |

Their SHA-256 values in `PREREG_REV1.sha256.txt` are **retrospective**. They were taken now, after the v1 edits were written and the v1 checks run. They prove the content used from now on, not the content used in v1. The original timing requirement ("hashes of every input written before any draft edit") **cannot be met for these four files** in this task. This is reported as a failure of the original pre-registration and left for owner disposition; it is not repaired by back-dating.

## Q2. Further inputs of revision 1 (hashed now, before the revision-1 edits)

- The revision-1 state of the two publication files before any revision-1 edit (that is, the v1-edited files; scratch copies `rev0_report.md`, `rev0_register.md`). Their hashes are listed under the publication paths with the suffix `#rev0`.
- The review-record files read by `recheck.py:133–139` (already listed in the original manifest; re-listed for completeness).
- The audit derivation `research/track-c/E2-section6-xverify-t1222-755f26/DERIVATION_E2-3.md` (V3: boosted phase even in $0.12(a/3+3b)/\sqrt2$) and `sim/e2_poisson_causal_network.cpp` (lines 240, 251–252, 276). Both were already in the original manifest and are re-listed.
- Disclosure: `sim/lab/d2_report/r24_s6_s10-t1222-d23a88/boostmap_check.py` was written and run once before this file. It reads no data file. Its output is reproduced in `boostmap_check.log` by the command in the README.

## Q3. Revision-1 plan (fixed now)

| Review finding | Planned action |
|---|---|
| R1 (boost map reversed) | Replace the pointwise map with the executable's: null depths $a=-u$, $b=-v$; $t=-(a+b)/\sqrt2$, $x=-(a-b)/\sqrt2$; boosted phase $-m(a/3+3b)/\sqrt2$, so $\phi_B(a,b)=\phi_R(a/D,Db)$; image rectangle $[0,L/D]\times[0,DL]$. Cite `sim/e2_poisson_causal_network.cpp:240, 251–252, 276` and audit V3. State that the source comment at lines 221–223 gives the opposite orientation and is not used as a premise. Apply in report §6.4 (E2S-07 line), register r17/E2S-07 and the D1 r17 note if affected, and `docs/lab/D2_R24_REPORT.md` §2. The integrated identity and the covariance qualification are unchanged (`boostmap_check.py` I3, I4). |
| R2 (checker coverage) | `check_r24.py` v2 adds rule C6. Every numeric token on every line that r24 wrote (located by anchors) must be either a value-map entry recomputed from its data file, or a declared non-data token (identifier, line or section locator, date, rule constant) listed with its reason. Each occurrence is counted, so repeated quotations are each checked. Negative controls are added for the demonstrated corruption (0.111828 → 0.999999 on the E2-2a row) and a §10.5 corruption. |
| R3 (manifest) | This file plus `PREREG_REV1.sha256.txt`. The original manifest is unchanged. |
| R4 (lost `$z$`) | Restore `$z$ = +2.66` and `$z$ = +3.27` in U10-22; the value map covers both. |

Disposition rubric unchanged (original P3): applied / applied-with-modification / rejected-with-reason.

## Q4. Base-file limitation (disclosed in advance)

This workspace has no Git metadata, and the v1 scratch base files did not persist. The pre-edit register can be reconstructed by deleting the two r17 insertions and checked against its PREREG hash. The pre-edit report cannot be reconstructed exactly here, because the original G3 OPEN_QUESTION row's full text is not present in any file of the workspace. The v2 checker is therefore run (a) against the exact register base and a reconstructed report base whose C0 hash is expected to FAIL (disclosed), and (b) against the rev0 files. The C0 PASS with exact bases must be re-run by the reviewer or runner from main (`git show <pre-task main>:…`). No rule is weakened to obtain a pass.
