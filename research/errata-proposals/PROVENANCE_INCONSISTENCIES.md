# Provenance inconsistencies found while seeding the claims register (D1, 2026-12-03)

**Status: proposal only; owner and independent review required.**

This report lists disagreements between the merge record, as stated in non-evidence documents (daily reports, README), and the committed artifacts. It also lists internal slips found while trying to break the registered claims. **None is resolved here by assumption.** Each is recorded so that the owner can decide. The register (`publication/2026-12/CLAIMS_REGISTER.md`) applies the rule "record both, take the lower status".

Evidence base: only files in this sanitized snapshot. There is no Git metadata (`git rev-parse HEAD` is unavailable), so no merge commit, PR head or review file can be verified directly.

## 1. Review status: merge record versus artifact header

| # | Artifact (cited revision) | What the committed artifact says | What non-evidence documents say | Register consequence |
|---|---|---|---|---|
| P-1 | B2 r3, `research/track-b/B2_MFLS_BRANCH_CRITERIA.md:3–4` | r0, r1, r2 reviewed cross-provider (Codex), verdict *revise* each time; "r3 itself has **not** been re-reviewed"; "A cross-provider re-review is still required before any publication use" | `docs/research/daily-reports/2026-12-01-lab-20261201-0921-3653.md:135`: Codex gave "cross-provider reviews of B2 r3 (accept, 3 minor)"; `2026-12-02…md:195`: PR #42 "merged as 593f6678afee"; `:72`: B2-R3-01…03 "open after merge"; `:149`: "Codex actually reviewed it, which made B2 cross-provider" | No committed r3 review. All B2 entries are UNREVIEWED. The header was not updated after the reported review, or the review is not committed; which of the two is undetermined. |
| P-2 | C1a r2, `research/track-c/C1-virial-identity/AUDIT.md:8`, `:830` | r0, r1 reviewed cross-provider by Codex (both *revise*); "**r2 itself has not been reviewed**"; same-provider review and exact-head gates outstanding | `2026-12-02…md:146`: "Antigravity: Reviewed C1a r2"; `:152`: Antigravity "independently confirmed the author" on R1; `:197`: PR #43 "merged as f0cba1143ecb"; `:73`: minor findings "open after merge" | No committed r2 review. All C1A entries are UNREVIEWED; C1A-13 is CONTESTED. |
| P-3 | B1, `research/track-b/B1-e7-reproduction/REPORT.md` | No author line, revision label or review record in the artifact | `2026-12-01…md:137`: Claude "gave cross-provider reviews of B1 (accept)"; `2026-12-02…md:191`: PR #40 "merged as 1c181fa7e566"; `:70`: Claude reviewer findings R1–R4 "open after merge" | UNREVIEWED. |
| P-4 | B6c, `research/track-b/B6c-two-body-force-convergence/REPORT.md:3` | No review record | `2026-12-02…md:39`: "PR #44, same-provider review only"; `:119` recommends "Mark B6c REVIEWED-SAME-PROVIDER"; `:201`: "merged as 3c817d4c0db3" | UNREVIEWED; the daily-report recommendation is not followed, because no review is committed. |
| P-5 | J1.1 review, `benchmarks/j1/reviews/codex-on-antigravity.md` | No review-of-review record | `2026-12-02…md:44`, `:193`: PR #41 "merged as 2b4d8daf53bb", "Codex author, Claude reviewer"; `:71`: reviewer asks to "withdraw the incorrect conservation-enforcement sub-finding" | UNREVIEWED; J1R-12 CONTESTED. |
| P-6 | B6, `research/track-b/B6-derived-vs-assumed/AUDIT.md:292–299` | r1 answers findings F1–F5 of a review stored in `.lab/REVIEW.json` (not committed; reviewer and provider not named); no acceptance of r1 recorded | No PR or merge record for B6 found in the quoted daily reports | UNREVIEWED. |
| P-7 | `README.md:204` | — | "Three of those checks have been reviewed and merged so far. Each was written by one AI system and reviewed by a system from a different provider." | Inconsistent with P-1 (B2 r3 header), P-2 (C1a r2 header) and P-4 (B6c same-provider). Errata candidate L-04. |

## 2. Recorded disagreements that the committed record cannot settle

- **D-1 (C1a, finding R1).** The deformed local-trace signs. Codex r1 finding R1 (major) is answered "not accepted, with evidence" (`AUDIT.md:911`). The pointwise check in `data/lab/c1_virial/trace_deformed.csv` is consistent with the author, but D1 did not re-derive the algebra. A resolution by Antigravity is claimed only in a daily report (`2026-12-02…md:152`). → C1A-13 `CONTESTED`.
- **D-2 (C1a, finding F3 signs).** The r0 F3 sign part was rejected by the author (`AUDIT.md:303`). The r1 review record (`:903–905`) lists "the undeformed trace" among re-derivations and calls the "trace + Laue route" supported, but gives no explicit disposition on the local-form signs. → C1A-14 `CONTESTED`.
- **D-3 (J1.1 review, J1-E sub-finding).** The review says the driver prints unconditional guard success (`codex-on-antigravity.md:29`). The replayed log shows the message with `max_dE=2.897162e-07` (`replication/codex-on-antigravity/replay.log:13–14`). The submission source (`disclosed/j1.1/antigravity/`) is absent from this workspace, so whether a conservation failure would suppress the message cannot be checked. A refuting control is claimed only in daily reports (`2026-12-01…md:137`, `2026-12-02…md:71`), and that control is not committed. → J1R-12 `CONTESTED`.
- **D-4 (B2-R3-02 per daily report).** The daily report says the r3 review asked to "use K < 183 consistently" (`2026-12-02…md:72`). The committed prose (`B2…:334–336`: 1.72, 183, 67.8, 34.3) uses truncated, conservative versions of the table values (1.727, 183.8, 67.80, 34.36, `B2…:330`; `data/lab/b2_summary.txt:174–176`). This is not an error in direction. The register uses the table values (B2-19).

## 3. Internal slips found by the D1 break attempts (artifact text versus its own data)

| # | Artifact line | Artifact text | Data | Effect |
|---|---|---|---|---|
| S-1 | `research/track-b/B1-e7-reproduction/REPORT.md:53` | second endpoint-charge refinement difference "$4.77\times10^{-6}$" percentage points | `data/lab/b1/summary.csv`: baseline − fine $q_{\rm endpoint}$ = $4.7649\times10^{-6}$ → 4.76e-6 | Last-digit rounding slip; no conclusion changes (B1-09). |
| S-2 | `research/track-c/C1-virial-identity/AUDIT.md:644–646` | "For ω ≥ 0.45 … agree with $C_{\rm flux}(R)$ to $\le3\times10^{-12}$ relative: the flux at $R/2$ …" | `data/lab/c1_virial/family.csv`, relative to $C_{\rm flux}(R)$. At ω = 0.45: flux at $R/2$ 2.51e-10, free-$a$ fit 3.21e-12. At ω = 0.75: flux at $R/2$ 3.83e-12; flux at $3R/4$, one-parameter fit and source integral 3.20e-12 each. At ω = 0.60 and 0.90: all within (max 2.07e-12, 2.35e-12) | The stated bound fails materially for one extraction (flux at $R/2$, ω = 0.45) and marginally (≤ 3.9e-12) for five more extraction/frequency pairs. The virial result is unaffected (C1A-10). r0 of this report listed only the two $R/2$ cases; the review of r0 (D1-R0-07) found the 3.20e-12 group, and r1 found the free-$a$ case. The daily report (`2026-12-02…md:73`) mentions an item of this kind as an open reviewer finding. |
| S-3 | `research/track-b/B6c-two-body-force-convergence/REPORT.md:16–19`, `:235–236` | (b) "20 of 21 scored points pass"; (c) "19 of 21" | `data/lab/b6c/verdict.csv`: 18 scored points per test (six scored grids × three $R_0$; `G_z100` dropped per PLAN A2); 17/18 pass in (b), 16/18 in (c) | Miscount; both FAIL verdicts are unchanged (B6C-03, B6C-04). **Not** mentioned in any daily report. |
| S-4 | `research/track-b/B2_MFLS_BRANCH_CRITERIA.md:334–336` vs `:330` | prose thresholds 1.72 / 183 / 67.8 / 34.3 | table and `b2_summary.txt:174–176`: 1.727 / 183.8 / 67.80 / 34.36 | Truncation (conservative); presentation only. |
| S-5 | `research/track-c/C1-virial-identity/AUDIT.md:566` | b1–b4 deviations "$10^{-4}$–$10^{-1}$" | `nonsolution_controls.csv`: $\lvert{\rm dev}\rvert$ from 1.0e-4 to 2.0e-1 | Order-of-magnitude phrasing; the register states the data range (C1A-07). |
| S-6 (r1) | `research/track-c/C1-virial-identity/AUDIT.md:806` (Claim 8) | $\Sigma=E-2I_m$ "confirmed to $10^{-11}$" | `msigma_control.csv`, col `diff`, rows with $m_\sigma>0$: 3.7e-12 to 1.170e-11 (largest at $m_\sigma=0.30$) | Order-of-magnitude phrasing, slightly exceeded; presentation only (C1A-33). |
| S-7 (r1) | `research/track-b/B2_MFLS_BRANCH_CRITERIA.md:158` (A8 row also at `:354`) | source slopes "off by up to 53%" | `data/lab/b2_summary.txt:191–195`: largest relative deviation 53.157% | Rounded down by 0.16 percentage points; presentation only. The register states 53.2% (B2-12). |

### 3a. D1's own r0 errors, corrected in r1 (recorded for transparency)

| # | r0 statement or mechanism | Problem | r1 correction |
|---|---|---|---|
| D1-1 | `check_register.py` compared `upper`/`lower` bounds with half a display unit of slack | A violated bound could pass. The cross-provider review of r0 showed a bound of 4.9e-12 passing against data 4.937e-12 (finding D1-R0-01) | Bounds are now exact, with strict comparison where the claim says "<"; a negative control (`--replace C1A-03 …`) must fail and does |
| D1-2 | C1A-09 stated "differs … by 1.1e-4 to 6.0e-4", checked as bounds | 6.015e-4 > 6.0e-4; it passed only through the slack | C1A-09 now states the data range, 1.138e-4 to 6.015e-4 |
| D1-3 | B2-12 "up to 53%" | 53.157% > 53% | "up to 53.2%" |
| D1-4 | Omitted B2 S27, B2 S32/S33, C1a Claim 8 and Claim 12, B6 C1-01 and AB-07 | Coverage gap (D1-R0-02, D1-R0-07) | Added B2-42, B2-43, C1A-33, C1A-32, B6-22, B6-23. The checker now enforces coverage-table completeness for OPEN_QUESTION and RETRACTED entries; it cannot detect a result that is absent from both the table and the register |
| D1-5 | Several data-derived numbers were checked as prose quotes | The check did not reach the data (D1-R0-03) | B2-04, B2-18, B2-34, B6C-04, B6C-10 and B6C-12 now read data files; B6C-01 and B6C-06 have data assertions |
| D1-6 | E-17 attributed both failure points to both tests (b) and (c) | Test (b) fails only at $L_\rho=52$, $R_0=36$ | E-17 corrected |
| D1-7 | AUTHOR_RESULT of r0 marked four references `verified: true` for equation-level content that had not been read | Overstatement (D1-R0-04) | References re-retrieved; verification levels are stated per key in `REFERENCES.md`, and the structured result now separates record-level from content-level verification |

## 4. Gaps in the provenance chain

- **G-1.** No Git metadata: merge commits, PR heads and "exact-head" gate runs cannot be attested. Both C1a (`AUDIT.md:8`) and B1 (`REPORT.md:78`) say so themselves.
- **G-2.** Reviewer controls cited in daily reports (the Claude control on J1-E; the Antigravity 3D trace/RK4/d=4 controls on C1a; the B6c "converged-solver control", `2026-12-01…md:137`) are not committed artifacts. They cannot support any status here.
- **G-3.** The B6 review (`.lab/REVIEW.json` of that task) is not committed.
- **G-4.** The B6c PLAN freeze time ("frozen 12:56:52Z", `REPORT.md:3`) cannot be verified independently in this snapshot.
- **G-5.** The register's J1R entries are not about M-FLS. The D1 task assumption "every entry concerns the classical two-field M-FLS model" does not hold for them. Their N3 scope sentences say so explicitly.

## 5. What the owner would need to decide

1. Whether the reported B2 r3 (Codex) and C1a r2 (Antigravity) reviews exist. If they do, commit them so that the register can be raised to `REVIEWED-CROSS-PROVIDER` for exactly those revisions after an independent D1 review.
2. Whether to commit the B1 and J1.1-review reviewer records, and the B6c same-provider review.
3. The C1a R1 and F3 dispositions, and the J1-E sub-finding.
4. Whether S-1 to S-3 warrant small corrective PRs to the lab artifacts. They are lab artifacts, not frozen history, but changing them needs a new revision and a new review.
