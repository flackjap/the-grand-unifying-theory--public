# PREREG — B6d algebraic-error closure, stage 4a (task t1225-e152b2)

Written and sealed **before** any G_h16 computation and before the first equivalence run of this task. The seal (SHA-256 and UTC time) is in `PREREG.sha256.txt`. Nothing below may be edited after sealing; any departure is a numbered deviation in `REPORT.md`.

## 0. What this stage does and does not do

Stage 4a prepares the decision run (stage 4b) for the last undecided draft-cited cell **S1** (G_h16, R0=24, two-centre Robin rows, $100\lvert X_3-1\rvert=1.9263\,\%$ vs $1.9\,\%$, margin $0.0263$ pp; `data/lab/b6d/stage2b/verdict.csv:34`). It **computes and prints no G_h16 bound, `eta`, `rho`, barrier, adjoint, MMS or GRADCHECK quantity and no S1 verdict.** The only G_h16 computation allowed in 4a is the throughput measurement of §5 (sweep timing and sweep counts only).

## 1. Sealed stage-3 rules that stay binding for stage 4b (by reference, unchanged)

Stage 4b decides S1 under `research/track-b/B6d-two-body-solver-control/alg-bound-s3-t1225-91c627/PREREG.md` (SHA-256 `7e68597c0af5a52e348848696750d8bbaa21eeea0d136aa4d2a2351d1c70ae49`), applied unchanged in all of the following:

- §4 reproduction rule for S1 (byte match of the `REPRO` strings against `data/lab/b6d/stage2b/ladder.csv` lines 45, 47, 49; derived strings `1.0192630142` and `1.9263`; GRADCHECK `REPRO` = R=24 `REPRO`);
- §4 completeness rule (record set, fail closed), premises, controls (i), (ii), (ii-DWR), (iii-DWR), (iii), (iv);
- §4 GRADCHECK gate and its preregistered tolerances;
- §4 S1 bound mathematics (exact rational boxes, half-unit widening, E evaluation allowance $\gamma_{N+24}$, uncertified F allowance $10^{-10}$, corners, $64u\lvert\hat X\rvert$, outward rounding), $B_{alg}$ and $B_{tot}$ definitions, margin $100(\hat X-1)-1.9$, the 1.9 % threshold;
- §5 verdict categories (NOT-RUN (operational), NOT-CERTIFIED, BOUND-BELOW-MARGIN, BOUND-EXCEEDS-MARGIN) and publication rounding;
- the certificate mathematics of `sim/lab/b6d/alg_bound_t1224-4a0c60/algb.cpp` (stage-1 tool), the solver `sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp` (SHA-256 `6e55f910…72f5`), and the stage-1 sweep caps: solver regeneration cap $10^6$ iterations, tol $10^{-11}$; each barrier $80\times500$ SOR sweeps ($\omega=1.95$); each adjoint at most 80 000 sweeps in chunks of 2000 ($\omega=1.9$), stop when the certified remainder is $<10^{-11}$; MMS cases 0–2.

The stage-3 combiner `sim/lab/b6d/alg_bound_s3_t1225-91c627/combine.py` is imported **unmodified**; its function `s1()` evaluates S1 exactly as sealed. The only thing stage 4 replaces is the **execution mechanism** (stage-3 PREREG §4 "Runs" line and §6 runtime gate), and with it the source of the per-process status records that `s1()` consumes (§3 below).

## 2. Replaced execution mechanism (binding for stage 4b)

**Tool.** `sim/lab/b6d/alg_bound_s4a_t1225-e152b2/algb_ckpt.cpp`, a copy of the stage-1 `algb.cpp` whose only addition is deterministic checkpoint/resume at existing sweep-chunk boundaries (solver regeneration, the two barriers, the two adjoint loops, the MMS block). Stage 4b may use it only if (a) its SHA-256 equals the value committed in `data/lab/b6d/alg_bound_s4a-t1225-e152b2/SHA256SUMS.txt` at the end of 4a and (b) the 4a equivalence control (§4 C1, C2) passed. Otherwise S1 = NOT-RUN (operational) in 4b. Built as in the 4a README (default `-ffp-contract`, `-O3 -std=c++17`), binary and checkpoints in scratch only.

**Processes.** `algb_ckpt 64 80 0.16 two R two` for R = 23, 24, 25 and `ALGB_GRADCHECK=1 algb_ckpt 64 80 0.16 two 24 two`, the four processes running **in parallel** within each segment.

**Segments.** Each segment is one foreground command (`run_seg.sh`) that runs one segment of every unfinished process, each under `perl -e "alarm 540; exec @ARGV"` (hard per-segment alarm **540 s**) with a soft deadline `ALGB_DEADLINE_S=480` (the tool checkpoints and exits with resume code **75** at the first chunk boundary after 480 s of segment wall time). Exit 0 = finished; 75 = checkpoint written, resume needed; any other code (including 142 = alarm, 3 = checkpoint refused) = failed process.

**Start gate.** Let $T_{end}$ be the stage-4b invocation end (invocation start rounded down to the minute + 60 min). Segment 1 may start only if $T_{end}-t_{now}\ge 50$ min. Every later segment may start only if $T_{end}-t_{now}\ge 12$ min. A failed gate ends the run; any process not finished at that point → S1 NOT-RUN (operational).

**Total wall budget.** At most **5 segments** per process, so at most $5\times540=2700$ s of segment wall time per process. A process that has not exited 0 after its 5th segment → S1 NOT-RUN (operational).

**Final output.** The tool re-prints every record from restored state on each resume, so the stdout of a process's **last** segment is its complete output file. Only that file is passed to `combine.s1()`; earlier segment outputs are logs.

**No re-runs to change a verdict.** A re-run is allowed only for an operational failure before any certificate record was printed (e.g. an argument error) and must be disclosed.

## 3. Mapping of segment records to stage-3 S1 status semantics (stage-4 wrapper)

The runner writes one record per process segment, `<name> seg=<k> exit=<rc> start=<UTC> end=<UTC>`, one `GATE4` record per segment (`GATE4 seg=<k> t_now=<UTC> T_end=<UTC> remaining_min=<x> required=<50|12> -> START|STOP`), and `S1 start/end` lines. The wrapper `combine4.py` replaces only the stage-3 function `stamps()` (by assignment on the imported module) with a function returning the same pair (notrun, bad) with the same meaning:

- **NOT-RUN (operational)** (`notrun`): any process whose last segment exited with a code other than 0 or 75; any process whose last segment exited 75 (unfinished: budget or gate exhausted); more than 5 segments; a first-segment gate with `STOP` or remaining < 50; a later-segment gate with `STOP`.
- **NOT-CERTIFIED** (`bad`): status file missing; malformed, unrecognised or duplicated record; segment numbers not exactly $1..K$; a non-final segment with exit ≠ 75; a segment starting before this PREREG's seal; segments of one process overlapping or out of order; a segment outside the `S1 start/end` window; gate arithmetic contradicting its printed decision or its UTC stamps (same 0.005 min + 2 s tolerance as stage 3); a gate `required` value other than 50 (segment 1) or 12 (later); a process with final exit 0 whose output file is missing, empty, or (main runs) lacks `WALL`; a `START` gate missing for a segment that ran.
- Otherwise (all processes exit 0 in their final segment) → empty lists, i.e. stage-3 "all exit=0, gate passed, records consistent". Everything after `stamps()` in `s1()` runs unmodified.

## 4. Stage-4a control criteria (fixed now)

- **C1 (segmented equivalence).** `algb_ckpt 64 80 0.25 two 24 two` (P1, G_ref) run as segments under a forced short soft deadline (`ALGB_DEADLINE_S` ≤ 60 s) must resume **at least 3 times** with checkpoints in **at least 2 different phases** (phase = regeneration, barrier E, barrier norm, adjoint E, adjoint F, MMS barrier), and its final output must be byte-identical to `data/lab/b6d/alg_bound-t1224-4a0c60/raw_P1_R24.txt` on every line except the `WALL` line (same number of lines, same order). Any other difference → C1 FAILED and the tool is **not** usable for 4b.
- **C2 (uninterrupted copy).** `algb_ckpt 64 80 0.25 two 24 two` with no deadline: same byte-identity requirement.
- **C3 (negative controls).** A checkpoint with one corrupted double, a truncated checkpoint, and a valid checkpoint presented to a run with different arguments must each be refused: non-zero exit different from 0 and 75, a diagnostic on stderr, and no certificate record beyond what precedes checkpoint loading.
- **C4 (combiner smoke test, closes stage-3 open question 2).** `combine.py`'s `s1()`, unmodified except for grid/cell constants and literals substituted in a scratch copy (list disclosed), applied to the committed stage-1 P1 raw files (`raw_P1_R2{3,4,5}.txt`, `raw_GRADCHECK_R24.txt`). Pass iff it returns B_alg with $\lvert B_{alg}/B_3-1\rvert\le10^{-4}$, $B_3=5.873619\times10^{-4}$ pp (stage-1 `bounds.csv`). Expected direction: $B_{alg}\ge B_3(1-10^{-6})$, because stage 3 widens every radius by half a unit of its printed string, while stage 1 used float arithmetic on the same strings. B_tot is reported (no tolerance; it adds the evaluation radii). A difference beyond the tolerance is a FAILED smoke test, reported with its cause, and is not hidden.
- **C5 (throughput).** The throughput mode prints only `THROUGHPUT` records with phase, sweep count, node count and seconds; a grep of its output for `eta|rho|DWR|BARRIER|MMS|GRADCHECK|REPRO|E_tot|F_ext|max_update` must be empty. The projection is a HYPOTHESIS (planning figure).
- **C6 (wrapper regression).** `regress4.py` applies the published segment-record mutations and requires each to give NOT-RUN or NOT-CERTIFIED as specified in §3, and the uncorrupted P1 smoke baseline to give the C4 result. 0 failures required.

## 5. Order (binding)

1. Seal this file. 2. Build the copy; record the diff. 3. C2 and the first C1 segment may run in parallel; then remaining C1 segments; C3. 4. C4, C6. 5. C5 (G_h16 throughput; not concurrent with the repository checks). 6. Repository checks with build products in scratch. 7. Hash check of this file.

## 6. Scope (N3)

Everything here concerns the algebraic and floating-point evaluation error of committed discrete σ systems of the M-FLS constrained adiabatic in-phase S1+S1 configuration, and the execution mechanism used to certify it. It says nothing about discretisation, box, continuum or joint-limit error, other models, or the Dynamic-Space Hypothesis.
