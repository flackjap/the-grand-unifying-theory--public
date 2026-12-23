# Section 10 Cross-Provider Audit Tooling (`t1223-96f0ef`)

Standard-library Python 3 scripts reproducing the blind extraction, control-mutant seeding, SHA-256 verification, independent G3 per-item composition, and unblinding/coverage checks for the cross-provider audit of `publication/2026-12/TECHNICAL_REPORT.md` Section 10 (§§10.1–10.5).

No solver, re-execution pipeline, or physics runner is invoked by any script here.

## Scripts

- `make_controls.py` — Extracts all 59 in-scope genuine units between `<!-- D2-SECTION-10-BEGIN -->` (line 953) and `<!-- D2-SECTION-10-END -->` (line 1040), generates 12 deterministic control mutants (`SEED = 20261223`), shuffles genuine units and mutants into `statements.csv`, writes `controls_key.csv`, and seals `controls_key.sha256.txt` without leaking key assignments to stdout. By default, writes to `$LAB_SCRATCH/d2_s10_xverify_repro` (or `--out-dir`) and compares against the committed files without overwriting them in place.
- `check_g3_and_hashes.py` — Independently recomputes the G3 per-item composition strictly from the committed `verdicts.csv` files and `REPORT.md` §3 tables of `t1221-0eef92` and `t1222-5d975e` (with `cmp_bracket.txt` / `cmp_summary.txt` as supplementary consistency checks, and without reading `data/lab/d2_report/r25_s10-t1222-1f7457/coverage.csv`), writing `g3_composition.csv`; and recomputes SHA-256 digests of every committed file whose hash is quoted in Section 10, writing `hash_checks.csv` (or checking `statements.csv` under `--blind`). By default, writes to `$LAB_SCRATCH/d2_s10_xverify_repro` (or `--out-dir`) and verifies byte-identical match to the committed CSVs.
- `coverage.py` — Verifies the pinned snapshot hashes and cryptographic seals (`PREREG.sha256.txt` and `verdicts.sha256.txt` raw; `controls_key.sha256.txt` raw or CRLF-reconstructed per disclosed Deviation D1), validates `primary_trace.csv` schema/outcomes, checks 100% verdict coverage, unblinds `verdicts.csv` against `controls_key.csv`, reports control-mutant detection and exact-class match rates, maps genuine verdicts to exact `TECHNICAL_REPORT.md` line numbers, evaluates $H_0$, and writes `coverage.log` to `$LAB_SCRATCH/d2_s10_xverify_repro` (comparing byte-for-byte against the committed `coverage.log`).

## Reproduction Commands (from repository root; read-only on committed files)

```sh
# 1. Verify pre-registration and sealed artifact hashes on the committed tree
shasum -a 256 -c research/track-d/D2-s10-xverify-t1223-96f0ef/PREREG.sha256.txt
shasum -a 256 -c data/lab/d2_s10_xverify_t1223-96f0ef/verdicts.sha256.txt
# Disclosed Deviation D1: patch transport normalized controls_key.csv from CRLF (csv.writer default)
# to LF (0 CR bytes). Original sealed CRLF digest in controls_key.sha256.txt is preserved unchanged;
# verify exact LF->CRLF reconstruction against the seal:
python3 -I -c 'import hashlib, pathlib; raw=pathlib.Path("data/lab/d2_s10_xverify_t1223-96f0ef/controls_key.csv").read_bytes(); seal=pathlib.Path("data/lab/d2_s10_xverify_t1223-96f0ef/controls_key.sha256.txt").read_text().split()[0]; assert b"\r" not in raw; crlf=raw.replace(b"\n",b"\r\n"); h_raw=hashlib.sha256(raw).hexdigest(); h_crlf=hashlib.sha256(crlf).hexdigest(); print(f"controls_key.csv: raw_lf={h_raw} crlf_reconstructed={h_crlf} sealed={seal}"); assert h_crlf == seal; print("controls_key.csv (CRLF-reconstructed): OK")'

# 2. Reproduce blind extraction, mutant generation, and shuffle in $LAB_SCRATCH and compare with committed files
python3 -I sim/lab/d2_s10_xverify_t1223-96f0ef/make_controls.py

# 3. Reproduce independent G3 composition and genuine Section 10 SHA-256 checks in $LAB_SCRATCH and compare
python3 -I sim/lab/d2_s10_xverify_t1223-96f0ef/check_g3_and_hashes.py

# 4. Reproduce unblinding, primary_trace validation, mutant scoring, 100% coverage check, and H0 decision
python3 -I sim/lab/d2_s10_xverify_t1223-96f0ef/coverage.py

# 5. Informational check only (unchanged Section 10 checker)
python3 -I sim/lab/d2_report/check_section10.py
```
