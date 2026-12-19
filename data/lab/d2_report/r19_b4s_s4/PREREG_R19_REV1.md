# D2 r19 — revision 1 addendum to PREREG_R19.md (written and sealed before any revision-1 draft edit)

Date: 2026-12-18. Author: Claude (research-author role). This addendum responds to the cross-provider review of D2 r19 (`.lab/REVIEW.json`, findings R19-01, R19-02, R19-03). `PREREG_R19.md` (SHA-256 `502a8034…6d86`) and its controls C01–C18 are preserved unchanged. Everything below is a **disclosed post-review amendment**, not part of the original preregistration.

## A. Inputs

- Draft state before revision 1: the revision-0 edited files (report `bd86b98b…93af`, register `26a09400…d2a0`), which reverse to the pinned `81a2d0cf…a61e` / `6fc704c7…df7f`.
- The register is not edited in revision 1. Its r13 note stays as written.

## B. R19-01 (G-35 wording) — the only draft change

Only the G-35 fragment on pinned report line 123 changes. The parenthetical "step 3b later certified a unique positive real eigenvalue of the (0.30,0.1,60) re-export, while its identity with the archived matrix and the magnitude stay open" is replaced by wording that states:
(i) step 3b certified a unique positive real eigenvalue of the (0.30,0.1,60) re-export;
(ii) step 3c brackets that root on the matching re-export between 5.323091e-08 and 5.432230e-08 (B4K-30);
(iii) the identity of the re-export with the unstored original matrix, and so the magnitude of the corresponding original eigenvalue, remain unestablished (B4K-33), with a pointer to §3.16.
Added primary sources for G-35: `REPORT_STEP3C.md`:12–15; register pinned :626 (B4K-30), :629 (B4K-33), :1346 (S3C-5 note). Added required qualifiers: `step 3c brackets that root on the matching re-export`, `unstored original matrix`, `remain unestablished`. The revision-0 parenthetical becomes a forbidden fragment. No other report line changes. Every numeral must still pass check 6.

## C. R19-02 (byte-exact reconstruction)

`check_r19.py` and `apply_r19.py` read the drafts as bytes decoded as UTF-8, with **no newline translation**. The checker additionally requires: (1a) the reversed text, encoded as UTF-8, has the pinned whole-file SHA-256 (`report_sha256` / `register_sha256` in `pinned_line_sha256.json`); (1b) re-applying the edits reproduces the current file bytes exactly; (1c, diagnostic) neither draft contains a CR byte. Checks 2–7 are unchanged in substance.

Added disclosed regression controls (post-review; C01–C18 unchanged):
- C19 report: replace the LF terminator of unlisted report line 5 by CRLF (the reviewer's mutation).
- C20 register: replace the LF terminator of an unlisted register line (line 5) by CRLF.
- C21 report: reinstate the revision-0 G-35 parenthetical in place of the revision-1 wording.
Base must PASS; C01–C21 must all be REJECTED by the full check.

## D. R19-03 (sweep record)

`docs/lab/D2_R19_REPORT.md` §4 will report separately (a) the tag-filtered command defining the pre-registered label check (`[reg: B6D-19;` tags) and (b) the broad discovery grep `grep -n 'B6D-19'`, and record the four further mentions (pinned lines 679, 765, 789, 1014) as inspected and unchanged with reasons. No draft change follows from R19-03.

## E. Success / failure (revision 1)

Success: all of PREREG_R19.md §9, plus C19–C21 rejected and the CRLF mutation no longer accepted. Failure: any draft change other than the G-35 fragment; any change to PREREG_R19.md; any control accepted; base failing.
