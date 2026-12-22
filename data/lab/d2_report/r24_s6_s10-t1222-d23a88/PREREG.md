# D2 r24 with D1 r17 — pre-registration (task t1222-d23a88)

Written and hashed on 2026-12-22 **before** any edit of `publication/2026-12/TECHNICAL_REPORT.md` or `publication/2026-12/CLAIMS_REGISTER.md`. Hashes of this file and of every input are in `PREREG.sha256.txt` (same directory). Correction only. No new computation. No status, Kind or Reviews change.

## P1. Question

Once the merged cross-provider E2 audit t1222-755f26 and the merged re-execution records t1221-0eef92 (B4k step 3c, G3), t1221-6e3d9b → t1221-2888a9 → t1221-ce8775 (B6d stages 1 and 2a) and t1222-755f26 (E2 archived-seed and ensemble replay) are applied, which sentences of technical report §6 (§§6.3–6.6) and §10.4/§10.5, and which E2S register notes (E2S-04, E2S-06, E2S-07, E2S-08), overstate or misstate what those records support?

## P2. Success and failure conditions (fixed now)

Success: every finding/qualification of t1222-755f26 in P4 has a disposition (P3) backed by a re-check (P5) whose log is committed; §6 no longer states or implies that the E2-3 boost-minus-rest comparison isolates a Lorentz-covariance violation; the E2S-06 paired verdict appears as the frozen K=400 result with the independent K=200 classification beside it; §10.4 has no stale G3 OPEN_QUESTION row; new rows for G3, B6d stage 1/2a and the E2 replay state only binding verdicts and scope; the versioned checker passes on the edited files and rejects the three injected faults of P6.

Failure: any Status, Kind or Reviews cell changes; any entry is added or deleted; a frozen K=400 verdict, preregistered rule or threshold is altered or relabelled; a finding is applied without a logged re-check or silently omitted; text outside §6, §10.4, §10.5, the report header log and the register's dated notes changes; an existing checker is modified; a statement is generalized beyond the historical finite E2 computations or the specific re-executed families.

## P3. Disposition rubric

- **applied** — the re-check reproduces the finding's numbers/logic from committed data and the proposed wording is used as proposed (up to formatting).
- **applied-with-modification** — the re-check supports the substance, but the wording is narrowed, extended by a stated premise, or re-located; the modification and its reason are recorded.
- **rejected-with-reason** — the re-check does not support the finding or the proposed change would overstate/misstate the record; the reason is recorded. "No text change needed" (finding already reflected, or outside the edit scope) is recorded under this label with its reason.

## P4. Findings and qualifications of t1222-755f26 to be dispositioned (exhaustive list fixed now)

Source: `research/track-c/E2-section6-xverify-t1222-755f26/REPORT.md`, `data/lab/e2_xverify_t1222-755f26/{findings.csv,verdicts.csv,mc_summary.csv,quadrature.csv,cmp_bias.txt,cmp_files.txt}`.

| ID | Bears on | Finding / proposed qualification |
|---|---|---|
| A1 | E2S-04, §6.4 | Frozen §§4–5 list measured ordering fractions but the typicality table omits them: add T-f2, T-f3, T-f4 (all TYPICAL, quantiles .5725, .235, .1325 using printed archives). |
| A2 | E2S-04, §6.4 | Ordering-fraction z +0.31, −0.64, +0.03 pass; biases round to −.0002, +.0015, +.0008 (CONFIRMED-WITH-CORRECTION). |
| A3 | E2S-06, §6.4, §6.6 | Retain the K=400 result; explicitly distinguish the failed independent paired classification: independent K=200 boost-minus-rest CONSISTENT with zero (z=+2.66) and with the exact finite value (z=+1.49). |
| A4 | E2S-06 | All four archived fields typical; K=200 field-level: all four requested positive signs agree; only the paired zero test switches. |
| A5 | E2S-07, §6.4, §6.5, §6.6 | The boost changes the wave on a fixed truncated domain, so the boost-minus-rest comparison cannot isolate a violation of Lorentz covariance. |
| A6 | E2S-07 | Independent derivation (V2/V3) EQUIVALENT to E2S-07; independent Simpson rest .01607427, boost .01689155, rest−boost −.00081727614. |
| A7 | E2S-08, §6.6 | S1 UNSUPPORTED (V4 alone would still fail the three wave inputs); S2 UNSUPPORTED; S3 SUPPORTED for the supplied window law only; Λ and entanglement NOT-ASSESSED. |
| A8 | E2S-01, §6.3 | The document check uses token presence within each test block, which alone cannot detect a within-block permutation; the audit's row reading confirms the displayed primary estimates. |
| A9 | E2S-01/02/03/05 | CONFIRMED with no proposed qualification (recorded for completeness; outside the four-entry note scope). |
| A10 | §10.4 | Audit execution limitations: no Git commit for its preregistration, local hashes without independent timestamps, failed independent paired criterion precluded full completion. |

Reproduction-record items (task part b): B1 G3 row ← t1221-0eef92; B2 B6d stage-1/2a row ← t1221-6e3d9b/t1221-ce8775; B3 E2 replay row ← t1222-755f26; B4 t1220-930aba inventory counts kept as of record, marked superseded-in-part, not recomputed; B5 the §10.4 scope bullet must not describe E2 as M-FLS.

## P5. Re-check method (no new computation of any physical quantity)

`python3 -I sim/lab/d2_report/r24_s6_s10-t1222-d23a88/recheck.py` reads only committed files and writes `recheck.log`: (i) typicality counts and midrank quantiles of the printed archived f values (historical output) against `section6/ens_e2_2.csv`, rule of `research/track-c/E2-section6-audit/PREREG.md` line 37; (ii) mean $d_{\rm MM}-d$ from `ens_e2_2.csv`; (iii) K=400 paired boost-minus-rest mean/SE/z from `ens_e2_3.csv` against `consistency.csv`; (iv) K=200 z = (mean−target)/SE from `mc_summary.csv` and the 3-SE rule; (v) quadrature values of `quadrature.csv` (2048 panels) against `section6/e2_3_quadrature.csv`; (vi) S1–S4 and E2S labels from the audit `verdicts.csv`; (vii) binding fields of `data/lab/b4k/reexec_step3c-t1221-0eef92/verdicts.csv`, `data/lab/b6d/reexec_stage1_2a-t1221-6e3d9b/verdicts.csv`, `data/lab/e2_xverify_t1222-755f26/cmp_files.txt`; (viii) existence and verdict of the review records in `docs/research/review-records/`. Finding A5 is re-checked by a written derivation from E2S-07's premises and `sim/e2_poisson_causal_network.cpp:221–223` (in `docs/lab/D2_R24_REPORT.md`).

## P6. Checker and negative controls

`sim/lab/d2_report/r24_s6_s10-t1222-d23a88/check_r24.py --base-report <pre-edit report> --base-register <pre-edit register>` (base files verified against the hashes below): C1 every register entry row's ID, Kind, Status and Reviews cells equal the pre-edit ones and no entry is added or deleted; C2 every changed line of the report lies in §6, §10.4, §10.5 or the header log, and every changed line of the register lies in the dated D1 notes (a new D1 r17 revision note section, or the new r17 per-entry notes section at the end); C3 every number in the pinned value map occurs in the edited text and equals its source data value at the stated precision. `run_controls_r24.py` injects (a) a status change, (b) an out-of-section edit, (c) a corrupted number, and requires the checker to FAIL on each.

## P7. Scope (N3)

All statements concern only the historical finite E2 causal-set computations (fixed-count sprinklings of the stated flat windows at the historical parameters) and the specific re-executed classical M-FLS families on their recorded hosts and toolchains. Nothing is generalized to causal sets in general, to other models, or to the foundational Dynamic-Space Hypothesis. OD-005, OD-007, OD-009, OD-010, OD-012, OD-013 and OD-014 stay open; the G7-2c row is untouched.
