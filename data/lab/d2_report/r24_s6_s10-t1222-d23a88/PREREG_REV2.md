# PREREG revision 2: D2 r24 / D1 r17 (task t1222-d23a88), written before any revision-2 edit

This file was written on 2026-12-22, before any revision-2 change to the report, the register, the checker or the logs. `PREREG_REV2.sha256.txt` holds the hashes of every input that revision 2 reads, and of the revision-1 state of every file it may edit. Those hashes were computed immediately after this file was written.

## Review findings addressed (cross-provider review of revision 1)

- **R1** (C6 fails on the exact report base: an extra `3` in row G3). Plan: make C6 base-independent. C6 will examine the **full new text** of every line that r24 wrote or modified, not a word diff against a base line. Every numeric token on those lines must either be recomputed through the C3 value map or be listed as a declared literal with its provenance. A declared line that is not a changed line fails C6. The checker must pass without any approximate-base option.
- **R2** (an ensemble-attribution corruption and a rectangle corruption escape the checker). Plan: add a new rule C7.
  - (a) Every `K=<n>` and `<n>-seed` token in an r24 line is classified by its clause. Clauses naming the frozen ensemble (`frozen`, `as at`, or the `K=… rows of …consistency.csv`) are frozen. Clauses naming the audit ensemble (`independent`, `audit's independent`, or rows of `…mc_summary.csv`) are audit. The value must equal the frozen ensemble size, which is the row count of `data/lab/d2_report/section6/ens_e2_3.csv`, or the audit's K. An occurrence that cannot be classified fails.
  - (b) $\beta$ is read from `sim/e2_poisson_causal_network.cpp`, and $D=\sqrt{(1+\beta)/(1-\beta)}$ is computed from it. On report §6.4 and register r17/E2S-07, the boost-map expression, the `D=` value, the phase and the rectangle $[0,L/D]\times[0,DL]$ must match exactly. Reversed forms are forbidden.
  - NUM will no longer skip digits that follow `/`.
  - Both reviewer mutations become discriminating controls. Each must fail under its own rule (C7a, C7b).
- **R3** (incomplete original pre-registration). The disclosure in `PREREG_REV1.md` Q1 stays unchanged. This file is a complete pre-registration for revision 2: it hashes all inputs, including the four that the original omitted. It cannot retroactively meet the original timing criterion. Owner disposition is still requested (OPEN_QUESTION).
- **R4** (stage0-verify under Python 3.9.6). Plan: run the unchanged target with the newest Python on PATH and record only its summary line. If no compatible interpreter is available, report the failure.

## Disposition rubric (unchanged)

applied / applied-with-modification / rejected-with-reason.

## Fixed constraints

Revision 2 plans no change to report or register prose, unless a C7 check exposes a wording error. No Status, Kind, Reviews or Claim cell changes. No frozen verdict, rule or threshold changes. No pre-existing checker is edited.
