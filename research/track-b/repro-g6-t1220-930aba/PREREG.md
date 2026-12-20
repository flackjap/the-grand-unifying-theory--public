# G6 reproduction gap — preregistration (task t1220-930aba)

Frozen before the first run. Written 2026-12-20 (UTC ≈ 11:54Z). The SHA-256 of this file is in
`PREREG.sha256.txt` next to it and is re-checked at the end of the task. Amendments, if any, are
appended in a dated section below the freeze line, hashed separately, and may not move any verdict
towards "reproduced".

## P1. Question

Do the unmodified committed commands behind B1-02 … B1-10, B1-19 (B1 TEST 2 controls) and behind
B6C-12 (B6c command C2b on G_ref, G_h32, G_h16, G_r80) regenerate their committed binding outputs when
re-executed from source on this host? Which other draft-cited families have no re-execution record?

## P2. Reference and isolation (MODEL_ASSUMPTION)

- Reference = the committed files at this snapshot: `data/lab/b1/{summary,timeseries,comparison}.csv`;
  `data/lab/b6c/raw/<ID>.txt`, `data/lab/b6c/force_table.csv`, `data/lab/b6c/verdict.csv`.
- Code is run unmodified: `sim/e7_radial.cpp`, `sim/lab/b1/run.py`, `sim/lab/b1/compare.py`,
  `sim/lab/b6c/e7_two_body_param.cpp`, `sim/lab/b6c/analyze.py`.
- Every run happens in a fresh scratch working copy `$LAB_SCRATCH/g6/wc_<item>` containing copies of
  `sim/e7_radial.cpp`, `sim/lab/b1/`, `data/lab/b1/`, `sim/lab/b6c/`, `data/lab/b6c/`. In each copy
  the output files the command is supposed to regenerate are **deleted before the run**, so a stale
  copy cannot pass as regenerated.
- Integrity manifests (SHA-256 of every file) of `data/lab/b1/`, `data/lab/b6c/`, `sim/lab/b1/`,
  `sim/lab/b6c/` in the working tree are taken before the first run and after the last; they must be
  identical.

## P3. Items, commands, binding fields

| Item | Command (in the scratch copy, cwd = copy root) | Compared files | Binding fields | Excluded |
|---|---|---|---|---|
| B1 | `TMPDIR=<copy>/sim/lab/b1 python3 sim/lab/b1/run.py` then `python3 sim/lab/b1/compare.py` (compare.py reads the committed `data/lab/b1/original.txt`, unchanged in the copy) | `data/lab/b1/summary.csv`, `timeseries.csv`, `comparison.csv` | every field of the three files (they contain no timing field) | none. Information only: the regenerated `sim/lab/b1/e7_control.cpp` and compare.py stdout |
| G_h32 | `g++ -O3 -std=c++17 -Wall sim/lab/b6c/e7_two_body_param.cpp -o <copy>/build/e7_two_body_param` (once, shared binary built in scratch), then `<bin> sweep G_h32 64 80 0.32 18,19,20,21,22,23,24,25,26,28,29,30,31,32,34,35,36,37,38 1 > raw/G_h32.txt` | `data/lab/b6c/raw/G_h32.txt` | every stdout line; on `ROW` lines every comma field except the `wall_s` column (located by name from the `HEADER` line) | `wall_s`; the `.time.txt`, `.start.txt`, `.watchdog.txt` files |
| G_r80 | `<bin> sweep G_r80 80 80 0.25 22,23,24,25,26,28,29,30,31,32,34,35,36,37,38,18,19,20,21 0` (the reordered list of B6c amendment A3; no watchdog wrapper — the cap of P5 replaces it) | `raw/G_r80.txt` | as G_h32 | as G_h32 |
| G_ref | `<bin> sweep G_ref 64 80 0.25 <Rlist> 1` | `raw/G_ref.txt` | as G_h32 | as G_h32 |
| G_h16 | `<bin> sweep G_h16 64 80 0.16 <Rlist> 1` | `raw/G_h16.txt` | as G_h32 | as G_h32 |
| FT | in a fresh copy whose `data/lab/b6c/raw/` holds the regenerated `<ID>.txt` for each regenerated grid and the committed raw files for all other grids (G_r40, G_r52, G_z60, and any dropped grid): `python3 -I sim/lab/b6c/analyze.py` | `force_table.csv` rows with `grid ∈ {G_ref,G_h32,G_h16,G_r80}` (16 rows, all columns); `verdict.csv` rows with `grid ∈` those four grids (all columns) — the B6C-12 source cells | all columns of those rows | `timing.csv`, `analyze_stdout`; other grids' rows (information only) |

`<Rlist>` = `18,19,20,21,22,23,24,25,26,28,29,30,31,32,34,35,36,37,38` (B6c report, command C2b).
Comparison is string comparison of fields after splitting on `,` and stripping a trailing `\r`/`\n`.
No numerical tolerance is used.

## P4. Verdict rules (mechanical; implemented in `sim/lab/repro_g6_t1220-930aba/compare.py`)

- **NOT-DETERMINED** (operational only): build failure, non-zero exit, a command exceeding the
  540 s cap, a grid dropped under P5, or a missing regenerated file. For FT: NOT-DETERMINED if any of
  the four grids was not regenerated (rows of regenerated grids are still compared and listed as
  information).
- **REPRODUCED-BYTE-IDENTICAL**: every compared file byte-identical to its reference (for FT: the
  selected rows byte-identical as lines).
- **REPRODUCED-WITHIN-TOLERANCE**: not byte-identical, but the same number of lines, the same line
  types, and every binding field string-identical (differences only in excluded fields or line endings).
- **NOT-REPRODUCED**: anything else. The comparison log lists every mismatching (file, line, field,
  reference, observed).

## P5. Caps, order, drop rule

- Run order: B1, then G_h32, G_r80, G_ref, G_h16, then FT.
- Per-command wall-clock cap 540 s (subprocess timeout; a timeout gives NOT-DETERMINED).
- Total simulation cap 1500 s (sum of B1 and grid wall times; build and analyze excluded but recorded).
- Projection: after G_h32, projected cost of grid g = measured(G_h32) × archived(g)/230.01, with archived
  real times G_ref 351.62, G_h16 823.00, G_r80 212.01 s.
- Drop rule: before each grid, if projected(g) > 540 s, or the measured sum so far + projected(g) > 1500 s,
  the grid is dropped (NOT-DETERMINED). G_h16, being last and most expensive, is dropped first.
  An additional operational limit of this invocation: G_h16 is also dropped if its projected end is later
  than 2026-12-20T12:24Z (the agent invocation is limited to 60 min and the remaining time is needed for
  comparison, controls, inventory and checks).

## P6. Discriminating controls (`controls.py`, on scratch copies of the regenerated outputs)

1. Unaltered copy of the regenerated B1 outputs → reproduced verdict expected.
2. One binding digit altered in one `summary.csv` field (e.g. last digit of `q160`, baseline row) →
   NOT-REPRODUCED expected.
3. Unaltered copy of a regenerated B6c raw file → reproduced verdict expected.
4. One binding digit altered in one B6c raw `ROW` field (`F_raw` of one row) → NOT-REPRODUCED expected.
5. Timing-only alteration (the `wall_s` field of one `ROW` line) → REPRODUCED-WITHIN-TOLERANCE expected.
If any control gives the wrong verdict, the comparison script is declared non-discriminating and every
verdict of this task becomes NOT-DETERMINED.

## P7. Inventory

`inventory.py` extracts from `publication/2026-12/CLAIMS_REGISTER.md` (main table) every entry ID cited
as `reg: <ID>` in `publication/2026-12/TECHNICAL_REPORT.md` or `POPULAR_SCIENCE_ARTICLE.md`
("draft-cited"). A family = (register prefix, first `research/…/*.md` report path in the entry's Source
cell). Re-execution records = entries cited in the §10.2 rows of the technical report (R1–R6, S2B; all
reproduced) and the entries covered by this task's items (B1-02 … B1-10, B1-19 → item B1; B6C-12 → items
G_* and FT). Label per family: NOT-REPRODUCED if any covering record is NOT-REPRODUCED; otherwise
REPRODUCED if at least one entry is covered by a reproduced record (coverage count reported); otherwise
NOT-RE-RUN.

## P8. Scope (N3)

Verdicts concern reproducibility of committed commands on this host and toolchain only. They say
nothing about solver accuracy, continuum limits, the validity of the B6c conditional construction, or
the foundational hypothesis.
