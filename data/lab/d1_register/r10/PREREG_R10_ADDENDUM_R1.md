# D1 r10, revision r1: preregistration addendum (frozen before the r1 edits)

Date: 2026-12-17. Author: Claude (research-author role). Timing self-attested: the SHA-256 of this file is written to
`PREREG_R10_ADDENDUM_R1.sha256` before any r1 edit of the register, the technical report, the checker, the value map
or the control runner. `PREREG_R10.md` and its digest are unchanged; this addendum adds to it and relaxes nothing.

## 1. Question for r1

Do the r10 edits still (a) presuppose the unshown cluster-correspondence premise anywhere in the technical report,
(b) let the checker accept an explicit denial of that premise, (c) misstate the earlier-control breakdown, or
(d) leave register notes without project labels or derivation premises? These are review findings F1–F5 of the r1
cross-provider review (Codex).

Success: every finding is fixed or rebutted specifically; the checker passes on the final tree; every new and old
negative control is rejected as required; every register status still equals the r9 baseline.
Failure: any status change; any frozen or out-of-scope edit; any weakened check; any new control accepted.

## 2. Mapping and wording rules (r1 additions)

- M-r1-1 (F1). No technical-report sentence may ask why `dgeev` "misplaces" the near-zero clusters, or speak of
  factors 1.3–2.5, unless the sentence itself is conditional on cluster correspondence. The unconditional open
  question is whether the computed pairs correspond to $\pm\lambda^*$ and, if they do, what explains the ratios.
  The observed ratios are reported as a discrepancy between magnitudes only.
- M-r1-2 (F3). The §3.16 B4K-32 premises name B4K-10's frozen zero reported positive-real count explicitly; given
  correspondence the type discrepancy of the pair follows; whether correspondence holds is the unresolved question.
- M-r1-3 (F5). Register notes S3C-2, S3C-3, S3C-6, S3C-8 carry project labels; S3C-4 and S3C-8 name B4K-10; W2
  states its premises (V8 and the smooth positive radial background); W3 displays the radial restriction bound
  $\|w|_{B_R}\|_{H^1(B_R)}\le\sqrt{1+R^2/2}\,\|w\|_{\dot H^1}$ (XP5:305). S3C-7 records that the claim-cell question
  presupposes correspondence.
- M-r1-4 (F4). The earlier-control breakdown is 30 r8 negative controls, 1 r8 positive control and 11 reconstructed
  r1–r7 controls (42 in total); other historical controls were not individually re-run.

## 3. Checker additions (additive; new keys in `value_map_r10.json`)

- R31a (F2). Every in-scope attribution sentence (the existing `attribution_re`, plus new `attribution_ext_re`
  matching "split-type attribution" or "attribut… split type" within one clause) must match `affirm_re` (an
  affirmative conditional naming the cluster-correspondence premise) and must not match `deny_re` (a negation,
  "without", "independent of", "regardless of", "irrespective of" before the premise, or "unnecessary / not needed /
  superfluous / dispensable / irrelevant" after it). The existing presence test on `attribution_need` stays.
- R31b (F1). Every technical-report sentence matching `presup_re` (`misplac…` or `1.3–2.5`) must match
  `presup_affirm_re` and must not match `deny_re`.
- R31c. Required phrases `sections_r1` (added to, not replacing, `sections`).
- R30a (F5). Per-row `require_r1` phrases (added to, not replacing, `require`).
- No existing check, phrase list, threshold or control is removed or relaxed.

## 4. New negative controls (each must be rejected, exit 1 with the stated text)

1. `premise_denial` — the reviewer's mutation: "is conditional on the cluster-correspondence premise, that this pair
   corresponds" → "does not require the cluster-correspondence premise, that this pair corresponds". Expect R31.
2. `premise_not_conditional` — in the §11.4 B4K-19 line, "is conditional on the cluster-correspondence premise, which
   is not shown" → "is not conditional on the cluster-correspondence premise". Expect R31.
3. `tr_misplace_3_19` — the pre-r1 §3.19 question "Why does Accelerate `dgeev` misplace these near-zero clusters by
   factors of 1.3–2.5?" restored in front of the new §3.19 text. Expect R31.
4. `tr_misplace_11_4` — the pre-r1 §11.4 unconditional "Why Accelerate `dgeev` misplaces the near-zero clusters by
   factors of 1.3–2.5" restored. Expect R31.
5. `tr_drop_b4k10_premise` — the B4K-10 premise removed from §3.16. Expect R31.
6. `note_drop_restriction_bound` — the displayed bound removed from register note W3. Expect R30.
7. `note_drop_label_s3c8` — the OPEN_QUESTION label removed from register note S3C-8. Expect R30.
8. `attr_ext_denial` — U3K-A3 row "the split-type attribution is conditional on the cluster-correspondence premise"
   → "the split-type attribution holds without the cluster-correspondence premise". Expect R31.

All 13 r10 controls of `PREREG_R10.md` and the 42 earlier controls must still behave as before.

## 5. Limitation stated in advance

R31a/R31b are lexical. They catch the listed negation and presupposition forms, not every possible paraphrase.
They are a guard against regression of the specific wording, not a semantic proof.
