# C2 r3 (lab task t1227-31ebee) — Lin & Zeng source-level check: summary

Author: Claude (research-author role), 2026-12-27. Track C, literature only. Full report: [`research/track-c/C2-reference-verification/r3-t1227-31ebee/REPORT.md`](../../research/track-c/C2-reference-verification/r3-t1227-31ebee/REPORT.md).

**Question.** Is every hypothesis of Lin & Zeng's Theorem 2.3 (arXiv:1703.04016v4) derived in the B4k step-4 record or listed among (A1)–(A4)? Does each draft and register sentence that cites Lin–Zeng say what v4 supports, at its locator?

**Method.**
- A preregistration (19-sentence inventory and verdict rules) was sealed at 10:12:04Z, before the v4 TeX source was retrieved at 10:12:08Z (TeX SHA-256 `3456e546…9ec2e`).
- §2 of v4 was then read in full, and the sealed rules were applied without amendment.

**Results.** Each item below carries its classification; the scope is the inventoried sentences and v4 only (N3).
- [DER] Sentence verdicts: SUPPORTED 4, SUPPORTED-WITH-QUALIFICATION 15, NOT-SUPPORTED 0, NOT-CHECKABLE 0. The qualifications are:
  - missing version pins (t1218-b9a6ae F4);
  - "(2.12)–(2.13)" cited for the form on $E_{i\mu}$, which is (2.11);
  - "Remark 2.15", which in v4 lies in §2.5 and is off-topic;
  - an undisclosed sketch status of the (H1) derivation;
  - $k_i^{\le0}$ versus $k_i^-$ not stated;
  - OQ-5 being narrower than stated, because v4 Theorem 2.2 assumes only (H1)–(H3).
- [DER] Premise audit: every hypothesis and standing assumption of Theorem 2.3 is DERIVED-IN-RECORD, or LISTED-AS-ASSUMPTION ((A1)–(A4)). The record uses each index term of (2.10)–(2.12) with its v4 meaning. One inference step is UNACCOUNTED (F-A): extending $k_i^{\le0}=0$ from $\mu>0$ to $\mu<0$. It is closed by a one-line conjugation argument, recorded as a DERIVATION. Separately, the B4K-25 register cell drops "nonzero" (F-B).
- No hypothesis of Theorem 2.3 is missing from the record. These findings change no count, Kind, Status or verdict.
- Proposals PC-01–PC-08 are in [`PROPOSED_CORRECTIONS.md`](../../research/track-c/C2-reference-verification/r3-t1227-31ebee/PROPOSED_CORRECTIONS.md). **None was applied.** The technical report, the article and the register are byte-identical to their pre-task state.
- Ledger: row `LinZeng2017` added to `publication/2026-12/REFERENCES.md` at the Content-checked level (same-provider reviewed). It includes the Crossref record of doi:10.1090/memo/1347 (Mem. AMS 275, no. 1347). The Memoir's own numbering and print data were not checked.
- [NUM] Checker comparison on scratch copies:
  - check_register: the same `RESULT: FAIL (24 problems)` and the same FAIL lines; only `reference_keys` 10→11 and the REFERENCES.md hash changed;
  - check_article: the same `PASS`, 4992 words;
  - run_controls: the same verdicts, 51/52 rejected, only C33 non-discriminating.

**Mandatory checks** (scratch copy of the final tree; Apple clang 21.0.0, Python 3.14.8):
- verify: `SUMMARY: 30 passed, 0 failed`
- replay-check: `REPLAY REGRESSION CHECKS: 82 passed, 0 failed`; `BOUNDARY SELF-TEST SUMMARY: 11/11 discriminating controls passed`; self-test-fail rejected as required; exit 0
- stage0-verify: VERIFIED OK, both optimization levels; negative control PASS; exit 0

**Open.**
- [OQ] Memoir numbering and print data (the AMS pages were refused by the proxy).
- [OQ] What v4 Theorem 2.2 implies for M-FLS.
- The B4k sketches remain sketches.
