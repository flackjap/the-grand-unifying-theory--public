# REPORT — B6d algebraic-error closure, stage 4a (task t1225-e152b2)

**Scope (N3).** This report covers only the algebraic and floating-point evaluation error of committed discrete σ systems (M-FLS constrained adiabatic in-phase S1+S1 configuration, committed bc2 solver), and the execution mechanism used to certify that error. It says nothing about discretisation, box, continuum or joint-limit error, the exterior condition, other models, or the Dynamic-Space Hypothesis. **No S1 (G_h16) bound, `eta`, `rho` or verdict was computed or printed in this stage.**

Preregistration: `PREREG.md`, SHA-256 `725178aa…00e2`, sealed 2026-12-25T11:24:31Z (`PREREG.sha256.txt`). The first equivalence run started at 11:27:49Z and the first G_h16 computation (throughput only) at 11:33:08Z, both after the seal (`data/lab/b6d/alg_bound_s4a-t1225-e152b2/runs.json`). These are self-recorded timestamps that this snapshot cannot authenticate externally (open question in §10). The hash is unchanged at the end (final paragraph of §10).

**Revision 1** (2026-12-25, after a same-provider review). This revision fixes the wrapper's mapping of a failed start gate (F1), makes the runner refuse to write records when nothing is resumable (F2), and lists the departures from the PREREG §5 order (F3, §7a). It adds regression cases with intended-reason checks and runner-produced records (F4) and further fail-closed consistency checks (F5, deviation D4). It also rewords the throughput "worst case" (F6) and adds the timestamp caveat (F7). The tool `algb_ckpt.cpp`, the sealed PREREG and the evidence of C1–C5 are unchanged. No G_h16 computation of any kind was run in revision 1.

## 1. Question and pre-stated conditions

Can the unchanged stage-1 certificate mathematics for S1 be executed as foreground segments of at most 540 s each, with output provably equal to an uninterrupted run, so that stage 4b can decide S1 under rules sealed now? And does the stage-3 S1 arithmetic in `combine.py` reproduce the stage-1 P1 bound on committed data?

The success and failure conditions are those of `.lab/TASK.json`, made concrete as controls C1–C6 in PREREG §4 before any run.

## 2. Results at a glance

| Control | Criterion (PREREG §4) | Result | Evidence |
|---|---|---|---|
| C1 segmented equivalence, P1 R=24 | ≥3 resumes in ≥2 phases; every non-WALL line byte-identical to `raw_P1_R24.txt` | **PASS**: 7 segments and 6 resumes, with checkpoints in 5 phase instances of 3 kinds (regen, barrier_E, adjoint_E ×2, adjoint_F, MMS case-1 barrier). Only line 23 (`WALL`) differs | `equivalence_diff.txt`, `segments_log.txt` |
| C2 uninterrupted copy | same byte identity | **PASS**: only line 23 (`WALL`) differs | `equivalence_diff.txt` |
| C3 negative controls | refused, exit ∉{0,75}, diagnostic | **PASS**: all three exit 3 with 0 stdout lines (checksum mismatch, truncated, identity mismatch) | `negative_controls.log` |
| C4 combiner smoke test | $\lvert B_{alg}/B_3-1\rvert\le10^{-4}$ | **PASS**: $B_{alg}=5.873620\times10^{-4}$ pp (rounded up) vs $B_3=5.873619\times10^{-4}$ pp, rel. diff $1.7\times10^{-7}$. $B_{tot}=5.884689\times10^{-4}$ pp | `smoke_bounds.csv` |
| C5 throughput, G_h16 | timing only, forbidden-token grep empty | **PASS**. The projection (§6) is a HYPOTHESIS | `throughput.log` |
| C6 wrapper regression | 0 failures | **PASS** (revision 1): 38 cases, 0 failures. They are the baseline, 27 synthetic-record mutations, 2 real-runner baselines (R0, M30) and 8 new mutations (M28–M29, M31–M36), 3 of them built from records written by the real `run_seg.sh`. Each case must give the expected class **and** contain its intended reason substring | `regress4.csv` |
| C6 discriminating control (revision 1) | the new cases must fail on the pre-revision code | the old wrapper and old runner give 9 failures; the old wrapper with the new runner gives 8, including M28: a real seg-1 STOP comes out NOT-CERTIFIED, which is the F1 defect | `regress4_discriminating.txt` |
| Repository checks | exit 0 | verify: SUMMARY: 30 passed, 0 failed. replay-check: 82 passed, 0 failed, boundary self-test 11/11, `--self-test-fail` exit 1 as required. stage0-verify: VERIFIED OK, both optimization levels, negative corruption control passed. These results are from revision 0. They were not re-run in revision 1, which changes only in-scope files that no repository check reads. The runner re-runs all three at integration | `runs.json` |

## 3. The checkpointing tool (objective 2)

`sim/lab/b6d/alg_bound_s4a_t1225-e152b2/algb_ckpt.cpp` is a copy of `sim/lab/b6d/alg_bound_t1224-4a0c60/algb.cpp`. The original is untouched (SHA-256 `74c4f5d1…f04d`, verified at the end). The full unified diff is in Appendix A and in `data/…/algb_ckpt.diff`. It is 249 lines, of which 6 lines are removed or replaced. Summary of the diff:

1. **Checkpoint machinery** (namespace `s4a`, additions only). It contains a FIPS 180-4 SHA-256 (the trailer of the first checkpoint was checked against `shasum -a 256` of the payload: equal, `runs.json` C1-seg1), a `Phase` record (kind, done flag, two counters, one double, one exact state vector), and `Ckpt`. `Ckpt` has an identity string (tool version, build id = SHA-256 prefix of tool+solver source, the six arguments, the GRADCHECK flag), a soft deadline from `ALGB_DEADLINE_S`, `save()` (binary dump, SHA-256 trailer, write to tmp then rename), and `init()`, which loads the checkpoint with bounds-checked parsing. `init()` refuses with exit 3 on: bad magic, truncation, malformed lengths, trailing bytes, checksum mismatch, identity mismatch, or a non-final phase that is not done.
2. **`make_barrier`**: the same loop of 80 chunks × 500 SOR sweeps. After each failed check (an existing chunk boundary) the state (v, sweeps, next chunk index) is stored and `boundary()` may dump and exit 75. A completed barrier is restored and its slack is recomputed by the same `barrier_slack` on the same v.
3. **Solver regeneration** `regen()`: the unmodified `solve_sigma_elliptic` is called in chunks of 1000 iterations, not once with cap $10^6$ (see §3.1).
4. **Adjoint loop** in `dwr`: the same 2000-sweep chunks. The state (z, sweep count) is stored at each chunk boundary. A completed adjoint is restored and `apply` is recomputed on the same z.
5. **MMS block**: no change of its own. Its three barriers go through `make_barrier` (phases 5–7).
6. **`WALL`** prints the cumulative wall time over segments. A final consistency check refuses a checkpoint that has more phases than the run used.
7. **Throughput mode** `ALGB_THROUGHPUT=N`: N regeneration iterations, N SOR sweeps on A (ω = 1.95) and on Aᵀ (ω = 1.9) with a unit right-hand side. It prints only phase, node count, sweep count and seconds, and returns before any certificate step.

On resume, the tool re-executes every cheap deterministic step: soliton, fields, assembly, transpose, observables, the RNG draws of GRADCHECK and MMS. It substitutes the stored state of the iterative phases and re-prints every record, so the final segment's stdout is the complete output. In C1, every earlier segment's stdout was a byte prefix of the final output (`segments_log.txt`).

### 3.1 Equivalence argument for chunked regeneration (DERIVATION)

Premises: (P1) one iteration of `solve_sigma_elliptic` (stage-2b solver lines 292–339) depends only on the current σ and on constants recomputed identically on every call (`rho_jac`, `w_sor`, `cp`, `cm`). (P2) Its only cross-iteration control is the stop test `max_res < tol && iter > 20`, with `iter` the call-local index. (P3) The hook is read-only.

Then $k$ iterations in one call and $k$ iterations split over several calls produce bit-identical σ. The uninterrupted run stops at the first global index $G>20$ with `max_res`$<$tol. The chunked run detects that index from the hook history. If a later chunk ran past $G$ (possible only if $G$'s local index was ≤ 20), it redoes that chunk from its saved start state with `max_iter` = local index + 1. Its stats (`iters = G+1`, `last_max_res`, `converged`) are the global ones. If the cap is reached without stopping, it reports `iters = cap`, `converged = 0`, as the routine does.

No committed run of this task exercised the redo branch. (The revision-0 reviewer reports exercising it in scratch tool variants with altered chunk sizes. With the branch active, `REPRO` was reproduced byte for byte; with it disabled, `REPRO` differed. That is reviewer evidence and not part of this task's committed evidence.) In C1 the stop came at iteration 17185 (local index 184 in its chunk). For the S1 rows, the committed n = 36423, 35449, 34699 put the stop at local indices 422, 448, 698, so in 4b the branch can only be reached if the `REPRO` byte match fails anyway. A per-segment deadline does not change chunk boundaries, which are multiples of 1000 iterations counted globally.

### 3.2 Equivalence for the barrier and adjoint loops (DERIVATION)

The stored state is exactly the set of variables that the next loop iteration reads (v or z as exact binary doubles, plus integer counters). The loop body is unchanged. Restoring therefore continues the identical operation sequence. This is not a proof that the compiler emits identical code for the restructured loop. That is why C1/C2 are required (NUMERICAL_OBSERVATION: both byte-identical except `WALL`).

## 4. Equivalence and negative controls (objective 3)

- **C1.** `run_seg.sh p1eq` with soft deadlines of 3 s (seg 1), 15 s (seg 2) and 45 s (segs 3–7). The checkpoint events in `segments_log.txt` (stderr) were: seg1 in phase 0 regen at 14000 iterations; seg2 in phase 1 barrier_E at 10000 sweeps; seg3 in phase 3 adjoint_E at 18000; seg4 in phase 3 adjoint_E at 44000; seg5 in phase 4 adjoint_F at 10000; seg6 in phase 6 (MMS case-1 barrier) at 500; seg7 finished with exit 0. `diff raw_P1_R24.txt final` shows only `23c23 WALL,240.52 → WALL,232.74`.
- **C2.** `run_seg.sh p1uni` (checkpoint machinery active, no deadline): only `WALL,240.52 → WALL,232.26` differs.
- **C3.** All three refusals come from the final C1 checkpoint (9 189 826 bytes): one bit flipped at byte 4096, which lies inside the phase-0 σ vector, gives "checksum mismatch"; the first half of the file gives "truncated checkpoint"; a byte-exact copy presented to `… two 23 two` gives "identity mismatch". **Disclosed operational slip:** the first C3 attempt ran under zsh, which does not word-split `$a`, so the tool exited 2 (usage) before any computation. It was re-run under bash. This was an argument error, not a result.

## 5. Combiner smoke test (objective 4; closes stage-3 open question 2)

`smoke4.py` copies `combine.py` into scratch with exactly these substitutions (each count asserted): `HERE` set to the absolute stage-3 directory (needed so the copy finds the stage-2 module); `DIMS_S1 = (256, 641)`; `S1_LINES = {23: 5, 24: 7, 25: 9}`; `S1_SINGLE = 3`; `head` set to P1/G_ref/`verdict.csv:28`/`1.9015`; the two `id == "G_h16"` asserts and the tolerance-row grid changed to `G_ref`; the verdict line index changed from 33 to 27 and its assert to `G_ref`; the margin literal `"0.0263"` changed to `"0.0015"` (2 occurrences). `stamps` is replaced by the stage-4 `stamps4`, fed with **synthetic** 2-segment status records written at smoke time. These records only exercise the mapping. They are not provenance of the committed stage-1 files. All other `s1()` code runs unmodified on the committed `raw_P1_R2{3,4,5}.txt` and `raw_GRADCHECK_R24.txt`. Row labels inside the control CSVs stay "S1" because they are hard-coded literals in `s1()`.

Result (NUMERICAL_OBSERVATION, `smoke_bounds.csv`): all reproduction strings match (0 mismatches) and there are 0 control FAIL rows. $B_{alg}=5.873620\times10^{-4}$ pp, $B_{eval}=1.107\times10^{-6}$ pp, $B_{tot}=5.884689\times10^{-4}$ pp. Under the stage-3 rules P1 comes out BOUND-BELOW-MARGIN (margin $1.506451851\times10^{-3}$ pp; enclosure [1.9009179829, 1.9020944697] %). This is consistent with the stage-1 enclosure [1.9009191, 1.9020934] %, which it contains.

**Comparison with stage-1 B3.** The relative difference is $1.7\times10^{-7}\le10^{-4}$, so the test passes. Explanation (DERIVATION plus diagnostic): the same corner computation in exact rationals with the stage-1 radii (no widening) gives $5.8736185\times10^{-4}$ pp, slightly below the published 7-digit $B_3$ string. Stage 3 adds half a unit of the last printed digit to every `rho`, `eta` and E string, which raises the exact value to just above $5.873619\times10^{-4}$. Upward rounding to 7 digits then gives 5.873620e-04. The whole difference is the preregistered half-unit widening plus the publication rounding. $B_{tot}-B_{alg}\approx1.1\times10^{-6}$ pp is the stage-3 evaluation allowance ($\gamma_{N+24}$ E terms, the $10^{-10}$ F allowance, $64u\lvert\hat X\rvert$). Stage 1 did not include it. **This P1 verdict is a combiner check, not new evidence about P1 beyond stage 1.**

## 6. Throughput and stage-4b projection (objective 5)

Measured (NUMERICAL_OBSERVATION, `throughput.log`; G_h16, 400 400 nodes, 2000 sweeps, 4 concurrent processes, the slowest of the 4 is used): regeneration 0.667 ms/iteration, SOR on A 3.67 ms/sweep, SOR on Aᵀ 4.63 ms/sweep. A single process ran 10–20 % faster.

Projection (HYPOTHESIS; planning figure, host-dependent):

| Quantity per main process | Cap (stage 1) | Projected s |
|---|---|---|
| regeneration (committed n ≤ 36 423) | 10⁶ | 24 |
| barrier E + norm barrier | 2 × 40 000 | 294 |
| adjoint E + F | 2 × 80 000 | 741 |
| MMS barriers | 3 × 40 000 | 440 |
| **worst case of sweep work under the sweep caps, given that regeneration reproduces the committed n** | | **≈ 1500 s** |

Coverage of this figure (revision 1, review F6). The regeneration row uses the committed n, not the $10^6$ cap. A regeneration that does not reproduce the committed n is NOT-CERTIFIED anyway under the stage-3 `REPRO` rule, but it could still cost up to about $10^6\times0.667$ ms ≈ 667 s more wall time before the run ends. The figure also leaves out the per-chunk `barrier_slack` and `apply` evaluations, and the per-resume re-execution: soliton, assembly, transpose, observables, and the recomputed slack and `apply` of completed phases. These were seconds per segment at G_ref, but they have not been measured at G_h16. With a 480 s soft deadline, at most one chunk of overrun (≤ 2000 Aᵀ sweeps ≈ 9.3 s) and a few seconds of re-execution and dump per segment, a segment gives about 470 s of progress and ends well below the 540 s alarm. On that basis: **4 segments** (1500/470 = 3.2), within the preregistered 5. If regeneration hits its cap, 1500 − 24 + 667 ≈ 2140 s of sweep work needs 5 segments (2140/470 = 4.6). That is still within the budget, but with no reserve: with segment 1 at 50 min left, segment 5 starts at about 17 min left and ends at about 8 min left. That case is NOT-CERTIFIED regardless (non-reproducing `REPRO`). Planning case (G_ref sweep counts × 1.6, adjoints at most at the cap, MMS not included): about 740 s of sweep work, so about 2 segments. GRADCHECK is regeneration plus two observable evaluations, about 30 s, one segment.

**Run plan for 4b.** Run the four processes **in parallel** within each segment (8 logical CPUs; measured contention 10–25 %). Run segments **sequentially**, each as its own foreground command. Sequential processes would need about 3 × 25 min in the worst case and would not fit a 60-min invocation. Worst-case wall time is about 4 × 8.3 min ≈ 33 min. Under the start gate (≥ 50 min left at segment 1) this leaves at least 17 min for the combiner, the hash check and the report. **Stage 4b fits one invocation if segment 1 starts within 10 min of the invocation start** (HYPOTHESIS). If the host is slower, the 5-segment budget or the 12-min gate may run out, giving NOT-RUN (operational), which is not a verdict on S1. Because the finer grid may hit the 80 000-sweep adjoint cap, the bound may be weaker than at G_ref. This is not predicted here.

## 7. Stage-4 combiner wrapper (objective 6)

`combine4.py` imports the stage-3 `combine.py` unmodified and assigns `stamps4` to its `stamps` attribute. `s1()` resolves `stamps` as a module global at call time, so everything after it runs as sealed. A failed or contradicted gate is recorded in both lists, and `s1()` gives NOT-RUN precedence, as in stage 3 (mutations M12, M13).

**Correction (revision 1, review F1).** Revision 0 said that "`stamps4` implements PREREG §3 exactly". That was **false**. The revision-0 `stamps4` evaluated gate records only for segments in which some process had run. After a realistic segment-1 gate STOP, the runner writes only `GATE4 seg=1 … -> STOP` and `S1 end`. The old code then reported "S1 start/end lines missing; no segment record for …" and returned **NOT-CERTIFIED**. PREREG §3 requires **NOT-RUN (operational)**. The revised `stamps4` evaluates every recorded gate. Any gate with STOP or failed arithmetic goes to `notrun`, including gates of segments in which no process ran. The seg-1 STOP layout (gate, `S1 end`, no `S1 start`, no process records) is accepted as such and maps to NOT-RUN (operational). The fix brings the code into line with the sealed PREREG and changes no rule. It is shown by M28 (real runner, seg-1 STOP) and M29 (real runner, seg-2 STOP), and discriminated in `regress4_discriminating.txt`: the old wrapper gives NOT-CERTIFIED on M28.

**Runner (revision 1, review F2).** Before writing any record, `run_seg.sh` now exits with code 5 and writes nothing if `S1 end` is already present or no process's last record is `exit=75`. In revision 0, one extra call after a complete run appended a START gate and a second `S1 end`, which turned a valid record set into NOT-CERTIFIED. M30 checks this on real runner output: the extra call exits 5, the status file is byte-unchanged and the verdict equals the baseline. M28 checks the same after a seg-1 STOP.

**Additional fail-closed checks (revision 1, review F5; deviation D4).** All of these map to `bad` (NOT-CERTIFIED):
- one common `T_end` in all `GATE4` records (M32);
- $T_{end}-t_{now}\le60$ min (+ tolerance) at gate 1, which follows from the PREREG §2 definition "invocation start rounded down to the minute + 60 min" (M34);
- gates numbered 1..G with non-decreasing $t_{now}$, and a STOP only as the last gate, with no process record of that or a later segment;
- `S1 start` not before gate 1 (M35);
- every non-final segment stdout a byte prefix of the final output (M33), which checks the determinism of resume re-printing inside 4b.

The C1 segment outputs of revision 0 had this prefix property (`segments_log.txt`).

`regress4.py` (C6) covers:
- a missing status file;
- final exits 142/75/3/1;
- duplicate or gapped segment numbers, and a non-final exit 0;
- a start before the seal, overlap, and out-of-window segments;
- gate STOP (synthetic M12, M22; real-runner M28, M29), contradiction, wrong `required`, missing gate, and UTC contradiction;
- an unrecognised line, a CR byte, an invalid calendar date;
- more than 5 segments, an unexpected process, a missing process, a missing `S1 end`;
- a final output that differs from the last segment, a missing `WALL`;
- two pass-through content corruptions. M25 alters the R24 `REPRO` `n` and is caught by the stage-3 GRADCHECK-`REPRO` = R24-`REPRO` cross-check ("GRADCHECK evidence incomplete"), not by the ladder byte match; revision 0 described it inaccurately. M31 alters the R23 `REPRO` `E_tot`; R23 has no GRADCHECK cross-check, so it exercises the ladder byte-match path ("repro mismatch R23 E_tot");
- the new consistency checks above;
- two real-runner baselines (R0 and M30, which must reproduce the baseline class and B values).

Each case must give the expected class **and** contain its intended reason substring (review F4). Result: **38/38 as expected** (`regress4.csv`). The real-runner cases use an empty binary directory or a scratch **stub** `algb_ckpt` that computes nothing. The stub prints the first 3 lines of the committed stage-1 P1 raw file and exits 75, then prints the whole file and exits 0. A later-segment STOP is produced with a `date` shim that shifts the clock by +50 min.

**Disclosure (revision 0, kept):** in the first C6 run, two mutation helpers (M18, M25) truncated their own input file before reading it, so they hit the "output empty" rule and not the intended one. They were fixed and re-run. In revision 1, M18, M25 and M31 alter every segment stdout and the final output of the process consistently (`wr_all`), so that the new prefix check cannot pre-empt the intended rule. The S1 verdict path of `combine4.py` was exercised only on P1 smoke data, with synthetic or stub-generated records.

## 7a. Deviations from the sealed PREREG (revision 1, review F3)

- **D1 (order, PREREG §5).** C5 (G_h16 throughput, 11:33:08–11:33:43Z) ran **before** C4 (11:35:32Z) and C6 (11:36Z). §5 lists C4 and C6 as step 4 and C5 as step 5. Effect: none. C4 and C6 are deterministic computations on committed P1 data and on records written at run time, and C5 prints timing only. C5 was not concurrent with the repository checks (11:35:59Z onward), as §5 requires.
- **D2 (order, PREREG §5).** C2 ran concurrently with C1 segments 2–7, whereas §5 allows C2 in parallel with the first C1 segment, followed by the remaining C1 segments. Effect: none on the equivalence evidence. Both outputs are deterministic, and both are byte-identical to the committed raw file except `WALL`. Concurrency affects only `WALL` and the time at which each soft deadline fires, which is the point of C1.
- **D3 (code correction, not a rule change).** The wrapper and runner corrections F1 and F2 (§7) were made after C1–C6 of revision 0, before any stage-4b run. They bring the code into line with PREREG §3. C1–C3 and C5 used the tool binary, which is unchanged (`algb_ckpt.cpp` SHA-256 unchanged). The `p1eq`/`p1uni` modes of `run_seg.sh` are affected only by the new exit-5 early return, which C1/C2 never reached. C4 was re-run with the revised wrapper and is byte-identical to `smoke_bounds.csv`.
- **D4 (stricter wrapper).** PREREG §3 lists the NOT-CERTIFIED conditions and ends "Otherwise → empty lists". Revision 1 adds the consistency checks listed in §7, which are not literally in that list. They can only add entries to `bad`. Because `s1()` gives `notrun` precedence, they never change a NOT-RUN outcome. They can only turn a would-be certificate into NOT-CERTIFIED, never the reverse. They were fixed before any G_h16 certificate quantity exists. The S1 bound, thresholds, allowances and verdict categories are untouched. A stage-4b reviewer may reject D4 and require the literal §3 list. The literal list is the revision-0 `bad` rules plus the F1 gate rule, The D4 checks are listed in the `stamps4` docstring and are exercised individually by M32–M35 (M33: prefix). Removing them would be a small, reviewable code edit.

## 8. Model assumptions register

| Layer | Content | Role(s) | Source |
|---|---|---|---|
| Physical ontology | Not assessed. The stage concerns solver error only | NOT APPLICABLE | — |
| Mathematical model | Committed constrained adiabatic in-phase S1+S1 σ equation of M-FLS (two fields; ψ frozen) | `IMPOSED` (inherited unchanged from stage 2b) | stage-1/3 PREREGs |
| Discretization | Axisymmetric FD grids G_ref (h=0.25, 256×641) for controls, G_h16 (h=0.16, 400×1001) for throughput only | `COMPUTATIONAL` | `ladder.csv` |
| Regulator / cutoff | Box $L_\rho=64$, $L_z=80$ | `COMPUTATIONAL` | as above |
| Boundary conditions | Two-centre Robin (`g_bc.mode=1`) | `COMPUTATIONAL` | stage-2b solver |
| Other numerical choices | SOR solver cap 10⁶, tol 10⁻¹¹; barrier and adjoint caps; IEEE double, default `-ffp-contract`; checkpoint chunking (1000 regen iterations, existing 500/2000-sweep chunks); deadlines 480 s soft, 540 s alarm | `COMPUTATIONAL` | PREREG §1–2 |
| F evaluation allowance $10^{-10}$ | Uncertified allowance (stage 3) | `IMPOSED` (MODEL_ASSUMPTION, inherited) | stage-3 PREREG §4 |
| Excitation ladder X0–X5 | Not assessed (X0 inherited ansatz: axisymmetric two-soliton configuration; X1–X5 not addressed by this stage) | NOT APPLICABLE | — |
| Geometric facets | Not assessed | NOT APPLICABLE | — |
| Result type | Conditional construction plus numerical equivalence controls of an execution mechanism | | |
| Scope sentence (N3) | "These results hold for the algebraic and floating-point evaluation of the committed discrete σ systems with the committed solver, on this toolchain; they say nothing about discretisation, box or joint-limit error, other models or the foundational hypothesis." | | |

## 9. Claims ledger

| # | Statement | Kind | Evidence / premises |
|---|---|---|---|
| 1 | Segmented (7 segments, 6 resumes) and uninterrupted runs of `algb_ckpt` on P1 R=24 are byte-identical to the committed stage-1 output except `WALL` | NUMERICAL_OBSERVATION | `equivalence_diff.txt`; README C1/C2 commands |
| 2 | Chunked regeneration reproduces one uncapped call bit for bit, including stats | DERIVATION | premises P1–P3 of §3.1; redo branch not exercised |
| 3 | Barrier/adjoint resume continues the identical operation sequence | DERIVATION, confirmed by claim 1 on this toolchain | §3.2 |
| 4 | Corrupted, truncated and foreign-argument checkpoints are refused (exit 3) | NUMERICAL_OBSERVATION | `negative_controls.log` |
| 5 | The stage-3 S1 arithmetic reproduces the stage-1 P1 B3 to a relative $1.7\times10^{-7}$; the difference is half-unit widening plus upward rounding | NUMERICAL_OBSERVATION + DERIVATION | `smoke_bounds.csv` |
| 6 | Stage 4b fits one invocation with 4 parallel processes: ≤4 segments in the worst case of sweep work under the sweep caps, given that regeneration reproduces the committed n (per-chunk and per-resume overheads not measured at G_h16); 5 segments if regeneration hits its cap | HYPOTHESIS | `throughput.log`, §6 |
| 7 | The revised wrapper gives the expected class and the intended reason on all 38 published cases, including runner-produced seg-1 and seg-2 STOP records (NOT-RUN (operational)) and a runner-produced complete run (baseline) | NUMERICAL_OBSERVATION | `regress4.csv`; `python3 -I sim/lab/b6d/alg_bound_s4a_t1225-e152b2/regress4.py …` |
| 7a | The revision-0 wrapper mapped a real seg-1 gate STOP to NOT-CERTIFIED, contrary to PREREG §3 (review F1); the new cases discriminate the old from the new code | NUMERICAL_OBSERVATION | `regress4_discriminating.txt` |
| 7b | After the F2 fix, an extra `run_seg.sh s1` call with nothing resumable exits 5 and leaves the status file byte-unchanged | NUMERICAL_OBSERVATION | M28, M30 in `regress4.csv` |
| 8 | The S1 certificate outcome | OPEN_QUESTION (stage 4b) | — |

## 10. Negative results, limitations, open questions

- The regeneration redo branch (§3.1) is untested by any committed run of this task. It cannot be reached in 4b without a `REPRO` mismatch. The revision-0 reviewer reports exercising it in scratch variants; see §3.1.
- Equivalence was shown on G_ref only. G_h16 equivalence is inferred from the derivation and the identical code path. 4b's `REPRO` byte match against `ladder.csv` is an independent check of the regeneration phase.
- The build id identifies the source, not the compiler or flags. Resuming with a binary from a different compiler would not be detected by the checkpoint (mitigation: 4b rebuilds once, with the README command).
- The timing projection is host-dependent (HYPOTHESIS). If the adjoints hit their cap on G_h16, the time estimate stays within the worst case, but the certificate may be weaker. The outcome is not predicted.
- Open: should S2–S4 reuse the same mechanism? Not in scope.
- Open (carried over from the stage-3 REPORT §8 caveat, review F7): the claim that the seal came before the first equivalence run and the first G_h16 computation rests on self-recorded UTC timestamps (`runs.json`, `PREREG.sha256.txt`). This snapshot cannot authenticate them externally, for example against commit times. An owner-side check against the integration commit history is the only independent confirmation available.
- Limitation: the checkpoint and status records protect against accidental corruption only. A re-hashed tampered checkpoint, or consistently forged status records and outputs, would be accepted. That is acceptable for this threat model, but it is not tamper-proof.
- Limitation (D4): the stricter wrapper checks of revision 1 go beyond the literal PREREG §3 list. They are disclosed as deviation D4, and a 4b reviewer may require their removal.

Final check: `shasum -a 256 -c PREREG.sha256.txt` → `PREREG.md: OK` (recorded in the structured result). Originals: `algb.cpp` SHA-256 `74c4f5d1…f04d` (equal to the stage-1 `SHA256SUMS.txt` entry); stage-3 PREREG `7e68597c…ae49` re-verified (`PREREG.md: OK`); stage-3 `combine.py` was only read by this task (SHA-256 at the end `084828f4…a0b3`; no earlier committed hash of it exists to compare against).

## Appendix A — full diff `algb.cpp` → `algb_ckpt.cpp`

```diff
--- sim/lab/b6d/alg_bound_t1224-4a0c60/algb.cpp	2026-12-25 12:17:21
+++ sim/lab/b6d/alg_bound_s4a_t1225-e152b2/algb_ckpt.cpp	2026-12-25 12:26:51
@@ -1,3 +1,4 @@
+// [S4A] Checkpointing copy (task t1225-e152b2) of sim/lab/b6d/alg_bound_t1224-4a0c60/algb.cpp; all additions are marked [S4A].
 // B6d algebraic-error certificate tool (task t1224-4a0c60). PREREG: research/track-b/B6d-two-body-solver-control/
 // alg-bound-t1224-4a0c60/PREREG.md.  The UNMODIFIED stage-2b solver source is textually included (its main is
 // renamed by the preprocessor); its solve_sigma_elliptic, bc_alpha_lat/ax, g_bc, residual_sigma and build_mfls
@@ -10,6 +11,122 @@
 #include SOLVER_SRC
 #undef main
 #include <random>
+// ===================== [S4A] deterministic checkpoint/resume (task t1225-e152b2) =====================
+// Additions only. Every sweep loop runs exactly the same floating-point operations as in algb.cpp; at an existing
+// chunk boundary the loop state (exact doubles + counters) can be dumped and the process exits with code 75.
+// A resumed process re-executes all cheap deterministic steps, substitutes the saved state of the iterative phases,
+// and re-prints every record, so the stdout of the final segment is the complete output.
+// Env: ALGB_CKPT=<file> (enable dump/resume), ALGB_DEADLINE_S=<s> (soft per-segment deadline), ALGB_THROUGHPUT=<N>.
+#include <deque>
+#include <fstream>
+#include <sstream>
+#ifndef ALGB_BUILD_ID
+#define ALGB_BUILD_ID "unset"
+#endif
+namespace s4a {
+struct Sha256 {   // FIPS 180-4
+    uint32_t h[8] = {0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19};
+    unsigned char buf[64]; size_t bl = 0; uint64_t tot = 0;
+    static uint32_t ror(uint32_t x, int n) { return (x >> n) | (x << (32 - n)); }
+    void block(const unsigned char* p) {
+        static const uint32_t K[64] = {0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
+            0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,
+            0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,
+            0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,
+            0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,
+            0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,
+            0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2};
+        uint32_t w[64];
+        for (int i = 0; i < 16; ++i) w[i] = (uint32_t)p[4*i] << 24 | (uint32_t)p[4*i+1] << 16 | (uint32_t)p[4*i+2] << 8 | p[4*i+3];
+        for (int i = 16; i < 64; ++i) {
+            uint32_t s0 = ror(w[i-15], 7) ^ ror(w[i-15], 18) ^ (w[i-15] >> 3), s1 = ror(w[i-2], 17) ^ ror(w[i-2], 19) ^ (w[i-2] >> 10);
+            w[i] = w[i-16] + s0 + w[i-7] + s1; }
+        uint32_t a = h[0], b = h[1], c = h[2], d = h[3], e = h[4], f = h[5], g = h[6], hh = h[7];
+        for (int i = 0; i < 64; ++i) {
+            uint32_t t1 = hh + (ror(e, 6) ^ ror(e, 11) ^ ror(e, 25)) + ((e & f) ^ (~e & g)) + K[i] + w[i];
+            uint32_t t2 = (ror(a, 2) ^ ror(a, 13) ^ ror(a, 22)) + ((a & b) ^ (a & c) ^ (b & c));
+            hh = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; }
+        h[0] += a; h[1] += b; h[2] += c; h[3] += d; h[4] += e; h[5] += f; h[6] += g; h[7] += hh;
+    }
+    void add(const void* d, size_t n) { const unsigned char* p = (const unsigned char*)d; tot += n;
+        while (n) { size_t k = std::min(n, 64 - bl); std::memcpy(buf + bl, p, k); bl += k; p += k; n -= k; if (bl == 64) { block(buf); bl = 0; } } }
+    std::string hex() { uint64_t bits = tot * 8; unsigned char pad = 0x80; add(&pad, 1); unsigned char z = 0;
+        while (bl != 56) add(&z, 1);
+        for (int i = 7; i >= 0; --i) { unsigned char c = (unsigned char)(bits >> (8 * i)); add(&c, 1); }
+        char o[65]; for (int i = 0; i < 8; ++i) std::snprintf(o + 8 * i, 9, "%08x", h[i]); return std::string(o, 64); }
+};
+struct Phase { int32_t kind = -1, done = 0; int64_t i0 = 0, i1 = 0; double d0 = 0; std::vector<double> x; bool resumed = false; };
+static const char* KIND[] = {"regen", "barrier", "adjoint"};
+[[noreturn]] static void refuse(const std::string& why) { std::fprintf(stderr, "CKPT_REFUSED,%s\n", why.c_str()); std::fflush(stdout); std::exit(3); }
+struct Ckpt {
+    std::string path, ident; double deadline = -1, wall_prev = 0; int32_t nseg = 1;
+    std::chrono::steady_clock::time_point t0 = std::chrono::steady_clock::now();
+    std::vector<Phase> loaded; std::deque<Phase> cur;
+    double elapsed() const { return std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count(); }
+    void init(int argc, char** argv) {
+        std::ostringstream id; id << "algb_ckpt-v1|build=" << ALGB_BUILD_ID << "|args=";
+        for (int i = 1; i < argc; ++i) id << argv[i] << (i + 1 < argc ? " " : "");
+        id << "|gradcheck=" << (std::getenv("ALGB_GRADCHECK") ? 1 : 0);
+        ident = id.str();
+        if (const char* d = std::getenv("ALGB_DEADLINE_S")) deadline = std::atof(d);
+        const char* p = std::getenv("ALGB_CKPT"); if (!p) return;
+        path = p; std::ifstream f(path, std::ios::binary); if (!f) return;       // no file: fresh start
+        std::string s((std::istreambuf_iterator<char>(f)), std::istreambuf_iterator<char>());
+        size_t o = 0;
+        auto need = [&](size_t n) { if (o + n > s.size()) refuse("truncated checkpoint (" + std::to_string(s.size()) + " bytes)"); };
+        auto rd = [&](void* d, size_t n) { need(n); std::memcpy(d, s.data() + o, n); o += n; };
+        char mg[8]; rd(mg, 8); if (std::memcmp(mg, "ALGBCKP1", 8) != 0) refuse("bad magic");
+        uint64_t L; rd(&L, 8); need(L); std::string fid = s.substr(o, L); o += L;
+        rd(&nseg, 4); rd(&wall_prev, 8); uint32_t np; rd(&np, 4); if (np > 64) refuse("malformed phase count");
+        for (uint32_t k = 0; k < np; ++k) { Phase P; rd(&P.kind, 4); rd(&P.done, 4); rd(&P.i0, 8); rd(&P.i1, 8); rd(&P.d0, 8);
+            uint64_t n; rd(&n, 8); if (n > (1ull << 28)) refuse("malformed vector length"); P.x.resize(n); rd(P.x.data(), 8 * n);
+            if (P.kind < 0 || P.kind > 2) refuse("malformed phase kind"); loaded.push_back(P); }
+        need(64); std::string stored = s.substr(o, 64); o += 64;
+        if (o != s.size()) refuse("trailing bytes in checkpoint");
+        Sha256 H; H.add(s.data(), o - 64); if (H.hex() != stored) refuse("checksum mismatch (stored " + stored.substr(0, 12) + "...)");
+        if (fid != ident) refuse("identity mismatch: checkpoint '" + fid + "' vs run '" + ident + "'");
+        for (size_t k = 0; k + 1 < loaded.size(); ++k) if (!loaded[k].done) refuse("non-final phase not done");
+        ++nseg;
+        std::fprintf(stderr, "CKPT_RESUME,seg=%d,phases=%zu,last_phase=%zu,last_kind=%s,last_done=%d,i0=%lld\n", nseg, loaded.size(),
+                     loaded.size() - 1, loaded.empty() ? "none" : KIND[loaded.back().kind], loaded.empty() ? 0 : loaded.back().done,
+                     loaded.empty() ? 0LL : (long long)loaded.back().i0);
+    }
+    Phase& enter(int kind, size_t n, int& p) {
+        p = (int)cur.size();
+        if ((size_t)p < loaded.size()) {
+            const Phase& L = loaded[p];
+            if (L.kind != kind) refuse("phase kind mismatch at phase " + std::to_string(p));
+            if (L.x.size() != n) refuse("state length mismatch at phase " + std::to_string(p));
+            cur.push_back(L); cur.back().resumed = true;
+        } else { Phase P; P.kind = kind; cur.push_back(P); }
+        return cur.back();
+    }
+    void done(int p) { cur[p].done = 1; }
+    void save() {
+        std::string s; auto wr = [&](const void* d, size_t n) { s.append((const char*)d, n); };
+        wr("ALGBCKP1", 8); uint64_t L = ident.size(); wr(&L, 8); wr(ident.data(), L);
+        double wall = wall_prev + elapsed(); wr(&nseg, 4); wr(&wall, 8); uint32_t np = (uint32_t)cur.size(); wr(&np, 4);
+        for (auto& P : cur) { wr(&P.kind, 4); wr(&P.done, 4); wr(&P.i0, 8); wr(&P.i1, 8); wr(&P.d0, 8);
+            uint64_t n = P.x.size(); wr(&n, 8); wr(P.x.data(), 8 * n); }
+        Sha256 H; H.add(s.data(), s.size()); s += H.hex();
+        std::string tmp = path + ".tmp";
+        { std::ofstream f(tmp, std::ios::binary | std::ios::trunc); f.write(s.data(), (std::streamsize)s.size()); f.flush();
+          if (!f) refuse("checkpoint write failed"); }
+        if (std::rename(tmp.c_str(), path.c_str()) != 0) refuse("checkpoint rename failed");
+    }
+    // existing chunk boundary of phase p (its state is already stored in cur[p]): dump and exit 75 past the deadline
+    void boundary(int p) {
+        if (deadline < 0 || path.empty() || elapsed() < deadline) return;
+        save();
+        std::fprintf(stderr, "CKPT_SAVED,seg=%d,phase=%d,kind=%s,i0=%lld,i1=%lld,elapsed=%.2f\n", nseg, p, KIND[cur[p].kind],
+                     (long long)cur[p].i0, (long long)cur[p].i1, elapsed());
+        std::fflush(stdout); std::exit(75);
+    }
+    double wall() const { return wall_prev + elapsed(); }
+};
+static Ckpt CK;
+}  // namespace s4a
+// ===================== [S4A] end of checkpoint machinery =====================
 
 static const double U = std::ldexp(1.0, -53);
 static double gam(double n) { return n * U / (1.0 - n * U); }
@@ -242,27 +359,70 @@
     double tmax = 0; for (double x : t) tmax = std::max(tmax, x);
     std::vector<double> rhs(A.n); for (int k = 0; k < A.n; ++k) rhs[k] = 1.25 * t[k] + 0.02 * tmax;
     v.assign(A.n, 0.0); sweeps = 0; int kf;
-    for (int c = 0; c < 80; ++c) {
+    int p; s4a::Phase& P = s4a::CK.enter(1, A.n, p); int c0 = 0;                       // [S4A]
+    if (P.resumed) { v = P.x; sweeps = (int)P.i0; c0 = (int)P.i1; }                     // [S4A]
+    if (P.resumed && P.done) { slack = barrier_slack(A, v, t, vmin, kf); return P.d0 != 0.0; }   // [S4A] same v -> same slack
+    for (int c = c0; c < 80; ++c) {
         sor(A, rhs, v, 1.95, 500); sweeps += 500;
         slack = barrier_slack(A, v, t, vmin, kf);
-        if (slack > 0 && vmin > 0) return true;
+        if (slack > 0 && vmin > 0) { P.x = v; P.i0 = sweeps; P.i1 = c + 1; P.d0 = 1.0; s4a::CK.done(p); return true; }   // [S4A]
+        P.x = v; P.i0 = sweeps; P.i1 = c + 1; s4a::CK.boundary(p);                     // [S4A] chunk boundary
     }
+    P.x = v; P.i0 = sweeps; P.i1 = 80; P.d0 = 0.0; s4a::CK.done(p);                    // [S4A]
     return false;
 }
 
+// [S4A] solver regeneration in chunks of 1000 iterations with the unmodified solve_sigma_elliptic. Equivalence with one
+// call (cap 1e6, tol 1e-11): the routine is memoryless across iterations except its stop test
+// `max_res < tol && iter > 20` (local iter). The read-only hook records max_res per iteration; the first global
+// iteration G with max_res < tol and G > 20 is located; if the chunk ran past it (possible only when the local
+// index was <= 20), the chunk is redone from its start state with max_iter = local index + 1. Stats are global.
+static void regen(const AxisymGrid& g, const std::vector<double>& psi2, std::vector<double>& sig, SolverStats& st) {
+    const long long CAP = 1000000; const double TOL = 1e-11; const int CH = 1000;
+    int p; s4a::Phase& P = s4a::CK.enter(0, sig.size(), p);
+    long long k = 0;
+    if (P.resumed) { sig = P.x; k = P.i0; }
+    if (P.resumed && P.done) { st.iters = (int)P.i0; st.last_max_res = P.d0; st.converged = P.i1 != 0; return; }
+    for (;;) {
+        int m = (int)std::min<long long>(CH, CAP - k);
+        std::vector<double> start = sig, hist;
+        std::function<void(int, double)> hook = [&](int, double r) { hist.push_back(r); };
+        SolverStats ls; solve_sigma_elliptic(g, psi2, sig, 0.0, m, TOL, &ls, &hook);
+        long long ls_ = -1;
+        for (size_t l = 0; l < hist.size(); ++l) if (hist[l] < TOL && k + (long long)l > 20) { ls_ = (long long)l; break; }
+        if (ls_ >= 0) {
+            if (ls_ + 1 != (long long)hist.size()) {       // ran past the uninterrupted stop: redo the chunk exactly
+                sig = start; hist.clear(); solve_sigma_elliptic(g, psi2, sig, 0.0, (int)(ls_ + 1), TOL, &ls, &hook);
+                if ((long long)hist.size() != ls_ + 1) s4a::refuse("regeneration redo length mismatch");
+                std::fprintf(stderr, "CKPT_REGEN_REDO,k=%lld,local=%lld\n", k, ls_);
+            }
+            st.iters = (int)(k + ls_ + 1); st.last_max_res = hist[ls_]; st.converged = true; break;
+        }
+        k += (long long)hist.size();
+        if (k >= CAP) { st.iters = (int)CAP; st.last_max_res = hist.back(); st.converged = false; break; }
+        P.x = sig; P.i0 = k; s4a::CK.boundary(p);            // chunk boundary
+    }
+    P.x = sig; P.i0 = st.iters; P.i1 = st.converged ? 1 : 0; P.d0 = st.last_max_res; s4a::CK.done(p);
+}
+
+// [S4A] throughput mode: fixed sweep counts, timing only; prints no certificate quantity
+static int throughput(const AxisymGrid& g, const Fields& Fd, int N);
+
 int main(int argc, char** argv) {
     if (argc != 7) { std::fprintf(stderr, "usage: algb Lrho Lz h kind R bc\n"); return 2; }
     double Lrho = std::atof(argv[1]), Lz = std::atof(argv[2]), h = std::atof(argv[3]); bool two = std::strcmp(argv[4], "two") == 0;
     double R = std::atof(argv[5]); bool bctwo = std::strcmp(argv[6], "two") == 0;
-    auto T0 = std::chrono::steady_clock::now();
+    auto T0 = std::chrono::steady_clock::now(); (void)T0;
+    s4a::CK.init(argc, argv);                                                          // [S4A]
     RadialSoliton S1 = build_mfls(0.60);
     AxisymGrid g(Lrho, Lz, h);
     double zA = two ? -0.5 * R : 0.0, zB = two ? 0.5 * R : 0.0;
     if (bctwo) { g_bc.mode = 1; g_bc.zA = zA; g_bc.zB = zB; }
     Fields Fd = two ? setup(g, S1, zA, &S1, zB, 0.0, +1, 0.0, true) : setup(g, S1, 0.0, nullptr, 0.0, 0.0, +1, 0.0, false);
     // ---- regenerate the stopped iterate with the unmodified solver routine
+    if (const char* tp = std::getenv("ALGB_THROUGHPUT")) return throughput(g, Fd, std::atoi(tp));   // [S4A]
     SolverStats st; std::vector<double> sig = Fd.sigma;
-    solve_sigma_elliptic(g, Fd.psi2, sig, 0.0, 1000000, 1e-11, &st);
+    regen(g, Fd.psi2, sig, st);                    // [S4A] chunked; equals solve_sigma_elliptic(g, psi2, sig, 0.0, 1000000, 1e-11, &st)
     Obs o = two ? observe(g, Fd, sig, S1, zA, &S1, zB) : observe(g, Fd, sig, S1, 0.0, nullptr, 0.0);
     double rmax_s, rl2_s, rjac_s; residual_sigma(g, Fd.psi2, sig, 0.0, rmax_s, rl2_s, rjac_s);
     std::printf("REPRO,Nr=%d,Nz=%d,n=%d,max_update=%.6e,conv=%d,E_tot=%.15e,F_ext=%.15e,F_raw=%.15e,res_max=%.6e\n",
@@ -346,12 +506,17 @@
     auto dwr = [&](const char* name, const std::vector<double>& gr, const std::vector<double>& gb, double qb) {
         // adjoint: SOR on A^T in chunks until the certified s-remainder is < 1e-11 or 80000 sweeps (any z is admissible)
         std::vector<double> z(A.n, 0.0), s, sab; int asw = 0;
-        for (;;) {
+        int p; s4a::Phase& P = s4a::CK.enter(2, A.n, p);                                 // [S4A]
+        if (P.resumed) { z = P.x; asw = (int)P.i0; }                                    // [S4A]
+        if (P.resumed && P.done) apply(AT, z, &gr, s, sab);                             // [S4A] same z -> same s~
+        else for (;;) {
             sor(AT, gr, z, 1.9, 2000); asw += 2000;
             apply(AT, z, &gr, s, sab);   // s~ = A^T z - g
             std::vector<double> sbt(A.n); for (int k = 0; k < A.n; ++k) sbt[k] = std::abs(s[k]) + sab[k] + gb[k];
             if (dotabs_bound(sbt, v) < 1e-11 || asw >= 80000) break;
+            P.x = z; P.i0 = asw; s4a::CK.boundary(p);                                   // [S4A] chunk boundary
         }
+        P.x = z; P.i0 = asw; s4a::CK.done(p);                                           // [S4A]
         std::printf("ADJOINT,%s,sweeps=%d\n", name, asw);
         double eta = 0; for (int k = 0; k < A.n; ++k) eta += z[k] * r[k];
         // |z^T r_exact - fl(z^T r~)| <= sum|z|(|r~ - r| bound) + gamma_N sum |z r~|
@@ -434,6 +599,23 @@
             }
         }
     }
-    std::printf("WALL,%.2f\n", std::chrono::duration<double>(std::chrono::steady_clock::now() - T0).count());
+    if (s4a::CK.cur.size() < s4a::CK.loaded.size()) s4a::refuse("checkpoint has more phases than the run");   // [S4A]
+    std::printf("WALL,%.2f\n", s4a::CK.wall());   // [S4A] cumulative over segments (WALL is excluded from equivalence)
     return 0;
 }
+
+// [S4A] throughput: N regeneration iterations (unmodified routine), N SOR sweeps on A and on A^T (omega as in the
+// barrier/adjoint loops) with a unit right-hand side. Prints only phase, node count, sweep count and seconds.
+static int throughput(const AxisymGrid& g, const Fields& Fd, int N) {
+    auto now = [] { return std::chrono::steady_clock::now(); };
+    auto sec = [](std::chrono::steady_clock::time_point a, std::chrono::steady_clock::time_point b) { return std::chrono::duration<double>(b - a).count(); };
+    std::vector<double> s = Fd.sigma; SolverStats ls;
+    auto t0 = now(); solve_sigma_elliptic(g, Fd.psi2, s, 0.0, N, 1e-11, &ls); auto t1 = now();
+    std::printf("THROUGHPUT,phase=regen,nodes=%d,sweeps=%d,seconds=%.3f\n", g.Nr * g.Nz, ls.iters, sec(t0, t1));
+    Sys A = assemble(g, Fd.psi2); Sys AT = transpose(A); std::vector<double> one(A.n, 1.0), x(A.n, 0.0), y(A.n, 0.0);
+    t0 = now(); sor(A, one, x, 1.95, N); t1 = now();
+    std::printf("THROUGHPUT,phase=sor_A_w1.95,nodes=%d,sweeps=%d,seconds=%.3f\n", A.n, N, sec(t0, t1));
+    t0 = now(); sor(AT, one, y, 1.9, N); t1 = now();
+    std::printf("THROUGHPUT,phase=sor_AT_w1.9,nodes=%d,sweeps=%d,seconds=%.3f\n", A.n, N, sec(t0, t1));
+    return 0;
+}
```
