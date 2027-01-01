# PREREG — OD-006 LF-normalized stage-2b manifest and OD-011 dated C33 control repair (task t1231-09b038)

Date: 2026-12-31 (repair date named by the task; written before any classification or control run).
Author: research agent (Claude), track D. Reviewer: cross-model reviewer per task file.
This file is hashed into `PREREG.sha256.txt` **before** the first run of any script below. It is not edited afterwards; any deviation is reported in `REPORT.md` as a deviation.

Nature: file-integrity provenance (Part A) and checker negative-control maintenance (Part B). Neither part says anything about solver correctness, physical convergence, reproduction of B6d results, or the truth of any article statement. No register, article, technical-report or REFERENCES.md text is edited. No claim status is promoted or relabelled.

## Part A — OD-006 option A (stage-2b manifest)

### Question
Is every discrepancy between the 14 files listed in `data/lab/b6d/stage2b/SHA256SUMS.txt` (the "original manifest") and that manifest a CRLF→LF line-ending difference only?

### Path resolution (fixed before the run)
An entry path containing no `/` is resolved relative to `data/lab/b6d/stage2b/` (the manifest's directory); an entry path containing `/` is resolved relative to the repository root. No other path is read.

### Recorded per entry
path, resolved path, committed SHA-256 (of the workspace bytes), manifest SHA-256, number of CR (0x0D) bytes, number of LF (0x0A) bytes, SHA-256 of the bytes after the LF→CRLF transform `bytes.replace(b"\n", b"\r\n")`, class.

### Classes
- **RAW-MATCH**: committed SHA-256 equals the manifest SHA-256.
- **LINE-ENDING-ONLY**: not RAW-MATCH, the committed bytes contain **zero** CR bytes, and the SHA-256 of the LF→CRLF transform equals the manifest SHA-256 exactly.
- **OTHER-DISCREPANCY**: anything else (including a missing or unreadable file, or CR bytes present with a hash mismatch).

### Stop rule (not changeable after seeing data)
If **any** entry is OTHER-DISCREPANCY: write **no** LF manifest and no LF check script run against it; record `classification.csv`, report the file(s) and the evidence, and return status partial/failed for Part A.
If none is: write the additive manifest `data/lab/b6d/stage2b_lf_manifest-t1231-09b038/SHA256SUMS_LF.txt`, dated 2026-12-31, whose `#` header names the source manifest path, the original manifest's SHA-256 and the normalization rule, followed by 14 lines `<sha256 of committed (LF) bytes>  <path as in the original>` in the original order.

### Check script `check_lf_manifest.py` (hashed in `input_hashes.txt`)
With `--root R` (default: repository root) it passes (exit 0) only if all hold:
1. the original manifest under R has the SHA-256 stated in the LF manifest header;
2. the LF manifest lists exactly the original's paths, in the same order;
3. every one of the 14 files under R has zero CR bytes;
4. every file's SHA-256 equals its LF-manifest hash;
5. every file's LF→CRLF-transformed SHA-256 equals its original-manifest hash (re-derivation);
6. re-deriving the LF manifest body from the files reproduces the committed body byte-for-byte.

### Controls (expected outcomes)
- **PA0** committed tree: PASS (exit 0).
- **PA0s** unmodified scratch copy of the 14 files + both manifests: PASS (copy-procedure control).
- **NA1** one flipped byte (XOR 0x01 of one byte) in a data file (`data/lab/b6d/stage2b/pilot.csv`) in a scratch copy: FAIL (exit ≠ 0).
- **NA2** one stray CR inserted (before the first LF of `control.csv`) in a scratch copy: FAIL.
- **NA3** mixed line endings (every second LF of `gate.csv` turned into CRLF) in a scratch copy: FAIL.
- **NA4a** one line of the original manifest copy edited (one hex digit of its first hash changed): FAIL.
- **NA4b** one line of the LF manifest copy edited (one hex digit of its first hash changed): FAIL.
Any control that does not fail is reported as a negative result; the check is not altered to make it fail.

Byte-unchanged requirement: SHA-256 of the original manifest and of the 14 files recorded before and after all Part A runs; they must be identical.

## Part B — OD-011 dated C33 repair (2026-12-31)

Unchanged: `sim/lab/d3_article/run_controls.py`, `sim/lab/d3_article/check_article.py`, `data/lab/d3_article/controls.txt`, `publication/2026-12/REFERENCES.md`, the article and the register (hashes before and after).

Successor runner `sim/lab/od006_od011_repairs-t1231-09b038/run_controls_c33_successor.py`:
- **before**: imports the original `run_controls.py` as a module (its `CONTROLS` and `main()` are used unmodified); only its output path `OUT` and scratch directory are redirected into this task's data directory / scratch area so the original `controls.txt` is not rewritten. Expected: baseline exit 0; C33 `NOT DISCRIMINATING`; all 51 other controls `REJECTED (ok)`; final line `ALL CONTROLS REJECTED: NO`; output byte-identical to the recorded `data/lab/d3_article/controls.txt` (a difference is reported, not hidden).
- Synthetic row: key `SynthOD011Ctl` (matches the checker's key regex, absent from register and REFERENCES.md), appended as a 6-cell table row directly after the last existing REFERENCES table row in a **scratch copy**; its Verified cell is `**Record only**, 2026-12-31 synthetic OD-011 control row, not a reference` (level below Content checked).
- **C33R (after)**: article anchor `these conditions are sufficient for that conclusion [ESTABLISHED: ref needed]` → `... [ESTABLISHED: SynthOD011Ctl]`; checker called with `--references <scratch copy>`. Expected: exit ≠ 0 and a FAIL line containing the original C33 expected text `Content checked` that names `SynthOD011Ctl`.
- **P1**: unmodified article, same scratch copy → exit 0.
- **N1**: the C33R article, scratch copy in which the synthetic row's Verified cell is `**Content checked**, 2026-12-31 synthetic OD-011 control row, not a reference` → no FAIL line containing `Content checked`; expected exit 0.
- **N2**: the C33R article, scratch copy with the synthetic row deleted (i.e. the unmodified REFERENCES bytes) → a FAIL line containing `in neither REFERENCES.md nor a register cell`, and no FAIL line containing `Content checked`; exit ≠ 0.
The checker rule and the original expected text are not changed. Original C33 outcome (NOT DISCRIMINATING) stays recorded as is; the repair is additive.

## Success / failure
Success: all predictions above hold, frozen files byte-unchanged, patch within scope and limits. Failure: any prediction fails (reported as found), any frozen file changes, or a required command fails/times out.
