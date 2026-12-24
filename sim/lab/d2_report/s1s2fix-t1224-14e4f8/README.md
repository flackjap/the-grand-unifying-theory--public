# D2 r29 (task t1224-14e4f8): current-snapshot checks for the revised Section 1/2 drafts

Additive tooling. It edits none of the committed checkers, data or adjudications of t1222-d40302, t1222-d60bf4 or t1224-887bd5. Run every command from the repository root, in this order. Outputs go to `data/lab/d2_report/s1s2fix-t1224-14e4f8/`.

```bash
D=data/lab/d2_report/s1s2fix-t1224-14e4f8; P=sim/lab/d2_report/s1s2fix-t1224-14e4f8
# 1. overreach re-run (committed detector, unchanged) with the additive adjudication file
python3 -I $P/build_additive_adjudications.py              # carries committed adjudications for byte-identical sentences; fails on any new hit
python3 -I sim/lab/d2_report/section1-t1222-d40302/audit_overreach.py --out $D --adjudications $P/adjudications_additive.json
python3 -I sim/lab/d2_report/section1-t1222-d40302/audit_overreach.py --out "$LAB_SCRATCH/r29/or2" --adjudications $P/adjudications_additive.json
cmp $D/overreach_hits.csv "$LAB_SCRATCH/r29/or2/overreach_hits.csv" && cmp $D/overreach_totals.csv "$LAB_SCRATCH/r29/or2/overreach_totals.csv"
# 2. additive checker on the revised drafts (exit 0 = PASS; records input SHA-256)
python3 -I $P/check_s1s2_current.py --log $D/check_pass.log
# 3. line-level diff against the pre-task drafts (manifest written once from copies with the audit-pinned SHA-256)
#    python3 -I $P/line_diff.py --write-manifest --orig1 <pre-task S1 copy> --orig2 <pre-task S2 copy>
python3 -I $P/line_diff.py --log $D/line_diff.log
# 4. negative controls on scratch copies ($LAB_SCRATCH/r29_controls/)
python3 -I $P/run_controls.py --log $D/controls.log
# 5. committed checkers, unmodified; in-place writes backed up and restored byte-identically via $LAB_SCRATCH
python3 -I $P/run_committed_checkers.py --log $D/committed_checkers.log
```

| File | Role |
|---|---|
| `check_s1s2_current.py` | Rules Q1 (S1 `⟦…⟧[loc: path:line]` quotes), Q2 (S2 backticked locators, quotes, register row IDs), B (S1 §1.7 TR basis cells), R (`[reg: ID; KIND; STATUS]` vs the live register), RL (§2.2–§2.6 Role(s) grammar, neutrality standard §2.1 vocabulary), N2 (rows naming windows/boxes/grids/stopping rules/fixed counts carry `COMPUTATIONAL`). |
| `line_diff.py` | Rules D1 (changed lines = finding lines + lockstep S1:41, S1:87), D2 (exactly one empty separator + one r29 editorial line appended), D3 (labels and tags unchanged), D4 (only the expected table cells change). |
| `run_controls.py` | 13 single-mutation negative controls plus an unmutated baseline. |
| `run_committed_checkers.py` | Runs `check_section1.py`, `check_section2.py` (committed CSV), `audit_section2.py`, `check_section2.py` (refreshed CSV). It groups FAIL lines by rule and restores the committed data directories. |
| `build_additive_adjudications.py` / `adjudications_additive.json` | Additive adjudications for the shifted hit keys. Every current hit sentence is byte-identical to a committed adjudicated one. |

`inputs_sha256.txt` in the data directory holds the start and end SHA-256 of the protected inputs (computed with `shasum -a 256`, file list in that file).
