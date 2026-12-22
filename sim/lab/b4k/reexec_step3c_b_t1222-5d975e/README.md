# B4k step-3c re-execution, bracket #B only (task t1222-5d975e)

This directory holds a thin driver and a mechanical comparison, implementing
`research/track-b/B4k-krein-index/reexec-step3c-b-t1222-5d975e/PREREG.md` (SHA-256 in `PREREG.sha256.txt`).
No committed file under `sim/lab/b4k/` is edited. Phase `B` imports the unchanged `sim/lab/b4k/certify_step3c.py`, rebinds only its
module constant `KILL_S` from 570.0 to 1500.0 at runtime, and calls the committed `bracket(scr, 'B')`. `prep` and `finish` run the
committed `sh sim/lab/b4k/run_step3c.sh prep|finish` unchanged.

Reproduce from the repository root. Python is stdlib only. You need a C++17 compiler and LAPACK (Accelerate on macOS).
Remove `data/lab/b4k/reexec_step3c_b-t1222-5d975e/runs.json` first. The driver refuses to run phases out of order.

```sh
python3 -I sim/lab/b4k/reexec_step3c_b_t1222-5d975e/run_phase.py check before
python3 -I sim/lab/b4k/reexec_step3c_b_t1222-5d975e/run_phase.py prep     # cap 300 s; export gate cf2ca27f...db01
python3 -I sim/lab/b4k/reexec_step3c_b_t1222-5d975e/run_phase.py B        # one command, ~10-25 min; KILL_S 1500 s, outer cap 1620 s
python3 -I sim/lab/b4k/reexec_step3c_b_t1222-5d975e/run_phase.py finish   # cap 300 s
python3 -I sim/lab/b4k/reexec_step3c_b_t1222-5d975e/run_phase.py check after
python3 -I sim/lab/b4k/reexec_step3c_b_t1222-5d975e/compare.py           # -> verdicts.csv, cmp_*.txt
```

Comparison controls (revision 1, review F2). These run on mutated scratch copies under `$LAB_SCRATCH/controls_t1222` and only read the
committed record:

```sh
python3 -I -B sim/lab/b4k/reexec_step3c_b_t1222-5d975e/controls_compare.py   # expect CONTROLS: 6/6 passed
```

Bulk output (exports, `gate.json`, `peval_*.json`, `eval_*.json`, logs) goes to `$LAB_SCRATCH/reexec_t1222/{out,scr,tmp}`.
Only copies of `bracket.csv`, `checks.csv`, `summary.txt` and the regenerated hash list (`scratch_hashes.txt`) are recorded in
`data/lab/b4k/reexec_step3c_b-t1222-5d975e/`.
