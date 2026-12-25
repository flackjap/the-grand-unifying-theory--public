# REPORT — B6d algebraic-error closure, stage 4b (task t1225-a6a97b): S1 decision run

**Governing verdict for S1 (G_h16, R0=24, two-centre Robin rows, X3): BOUND-BELOW-MARGIN.**
The committed combiner `sim/lab/b6d/alg_bound_s4a_t1225-e152b2/combine4.py` (revision 1, with the stage-3 `combine.py` imported unmodified) returned this verdict on the final-segment outputs. Under the inherited model assumptions listed in §6, the certified algebraic plus floating-point evaluation error bound is $B_{tot}\le 8.464364\times10^{-3}$ pp (rounded up). The committed margin is $\ge 2.630142414\times10^{-2}$ pp (rounded down), so $B_{tot}/\text{margin}\approx0.32$. The outward-rounded enclosure of $100\lvert X_3-1\rvert$ is $[1.9178370607,\,1.9347643117]$ %, which lies strictly above the 1.9 % threshold.

Scope (N3): this concerns only the algebraic and floating-point evaluation error of one committed discrete σ system. That system is G_h16 with $R_0\in\{23,24,25\}$ and the bc2 solver, in the M-FLS constrained adiabatic in-phase S1+S1 configuration with only σ relaxed. It says **nothing** about discretisation, box, continuum or joint-(L,h)-limit error, which stays UNDECIDED per B6D-31. It also says nothing about the exterior condition, other cells, configurations or models, or the foundational Dynamic-Space Hypothesis. This work has not been externally peer reviewed. A cross-provider lab review of revision 0 (Antigravity) asked for revisions. Revision 1 is packaging and documentation only. It restores the 13 segment stdouts that `.gitignore` had dropped (F1, §9 item 5), and adds the labels and cross-references the review asked for (F3, F4). There is no recomputation, and no number or verdict has changed.

## 1. Question and pre-run conditions (restated from the task before any run)

Question: under the sealed stage-3 PREREG (SHA-256 `7e68597c…ae49`) and stage-4a PREREG (`725178aa…00e2`), applied unchanged, is $B_{tot}$ for S1 below the committed margin $100(\hat X-1)-1.9\approx0.0263$ pp?

- Success: seal checks pass; segments run under PREREG §2; combine4.py returns exactly one of the four sealed categories; evidence committed with a passing SHA256SUMS.
- Failure or operational outcome: a gate STOP, an alarm (142), an exhausted 5-segment budget, a build failure or a timeout gives NOT-RUN (operational), which is not a scientific result. Any edit of sealed files or rules invalidates the task.
- Fixed by the task text: the combine4.py revision-1 verdict governs. If it is NOT-CERTIFIED, each reason must be classified against the literal PREREG §3 list (D4 rule). No verdict-changing re-runs are allowed.

## 2. What was run (exact commands; repository root, zsh; `S=$LAB_SCRATCH/s4b`)

| # | UTC | Command | Outcome |
|---|---|---|---|
| 0 | 12:35:09 | `date -u` | invocation start; **T_END_UTC = 2026-12-25T13:35:00Z** (`T_END_UTC.txt`) |
| 1 | 12:35:25 | `grep -v sealed_utc <PREREG.sha256.txt> \| shasum -a 256 -c` (4a and stage 3); `grep 'algb_ckpt.cpp$' data/lab/b6d/alg_bound_s4a-t1225-e152b2/SHA256SUMS.txt \| shasum -a 256 -c`; full `shasum -a 256 -c` of the 4a SHA256SUMS | all OK (`seal_check.txt`) |
| 2 | 12:35:26 | `bash sim/lab/b6d/alg_bound_s4a_t1225-e152b2/build.sh $S/bin` | `build_id=289a6688c7b916d9`, the same as in 4a (`build_id.txt`) |
| 3 | 12:35:32–13:02:11 | `T_END_UTC=2026-12-25T13:35:00Z bash sim/lab/b6d/alg_bound_s4a_t1225-e152b2/run_seg.sh s1 $S/bin $S/s1`, 4 times, each one foreground command with a 600000 ms tool timeout, nothing else heavy running | segments 1–4, see §3 |
| 4 | 13:02:15 | `python3 -I sim/lab/b6d/alg_bound_s4a_t1225-e152b2/combine4.py $S/s1 data/lab/b6d/alg_bound_s4b-t1225-a6a97b` | exit 0; **BOUND-BELOW-MARGIN** (`bounds.csv`, `controls.csv`, `premise_checks.csv`, `repro.csv`, `combine4_stdout.txt`) |
| 5 | 13:02:32–13:07:25 | `make verify`, `make replay-check`, `make stage0-verify` in an rsync copy of this workspace under `$LAB_SCRATCH/repo` (build products in scratch), after S1 end | all exit 0 (`repo_checks.txt`) |
| 6 | 13:07:52 | end hash checks: stage-3 `combine.py`, both PREREGs, 4a SHA256SUMS, solver | `seal_check_end.txt` (its line 5, the bare `17`, is the count of `: OK` lines from `shasum -a 256 -c data/lab/b6d/alg_bound_s4a-t1225-e152b2/SHA256SUMS.txt`, i.e. 17/17 OK; the log is left unedited) |
| 7 (rev. 1) | 13:20:32–13:20:52 | `python3 -I research/track-b/B6d-two-body-solver-control/alg-bound-s4b-t1225-a6a97b/restore_segment_stdouts.py data/lab/b6d/alg_bound_s4b-t1225-a6a97b` | exit 0; 13/13 segment stdouts restored as `segments/<name>.seg<k>.out.txt`, each SHA-256-equal to its revision-0 digest (`segments_restore_r1.txt`); see §9 item 5 |
| 8 (rev. 1) | 13:20:32 | the §11 re-derivation recipe on the committed files | combine4.py exit 0, BOUND-BELOW-MARGIN, all four CSVs and stdout byte-identical (`rederive_check_r1.txt`) |

## 3. Segment and gate records (`segments_s1.txt`, verbatim content summarised)

| seg | GATE4 t_now | remaining_min | required | decision | processes (exit) | end |
|---|---|---|---|---|---|---|
| 1 | 12:35:32Z | 59.47 | 50 | START | S1_R23 75, S1_R24 75, S1_R25 75, GC_S1_R24 **0** | 12:43:34Z |
| 2 | 12:43:38Z | 51.37 | 12 | START | S1_R23 75, S1_R24 75, S1_R25 75 | 12:51:43Z |
| 3 | 12:51:48Z | 43.20 | 12 | START | S1_R23 75, S1_R24 75, S1_R25 75 | 12:59:50Z |
| 4 | 12:59:56Z | 35.07 | 12 | START | S1_R23 **0**, S1_R24 **0**, S1_R25 **0** | 13:02:11Z |

`S1 start 2026-12-25T12:35:32Z`, `S1 end 2026-12-25T13:02:11Z`. Four segments were used out of the 5 allowed. No alarm fired (no exit 142) and no checkpoint was refused (no exit 3). Each process's checkpoint or resume line is in `segments/<name>.seg<k>.err`. Example for S1_R24: phase 3 (adjoint) saved at 481.1 s, phase 4 (adjoint) at 484.8 s, phase 6 (barrier) at 482.2 s, then finished. Main-run WALL totals are 1583.6, 1573.1 and 1558.9 s (`controls.csv` info rows). The final outputs `S1_R23.txt`, `S1_R24.txt`, `S1_R25.txt` and `GC_S1_R24.txt` are byte copies of each process's last-segment stdout. All segment stdouts and stderrs are in `segments/`. After segment 4 no process had exited 75, so the stopping condition of the task was met and I made no further `run_seg.sh` call.

NUMERICAL_OBSERVATION (command #3): the 4a throughput projection of about 4 segments and about 33 min (a HYPOTHESIS in 4a claim 6) held here. The run took 4 segments and 26.7 min of S1 wall time on this machine. This is one observation, not a guarantee.

## 4. Result (`bounds.csv`, combine4.py output, unmodified)

| field | value |
|---|---|
| committed $100\lvert X_3-1\rvert$ | 1.9263 % (`data/lab/b6d/stage2b/verdict.csv:34`) |
| $100(\hat X-1)$ | 1.92630142414 % |
| margin (rounded down) | $2.630142414\times10^{-2}$ pp |
| $B_{alg}$ (rounded up) | $8.461828\times10^{-3}$ pp |
| $B_{eval}$ (rounded up) | $2.537\times10^{-6}$ pp |
| $B_{tot}$ (rounded up) | $8.464364\times10^{-3}$ pp |
| enclosure | [1.9178370607, 1.9347643117] % |
| proxy (iv) | $B_{tot}\ge\lvert dX_3\rvert=1.426\times10^{-6}$ pp: True |
| verdict | **BOUND-BELOW-MARGIN** (reason field empty) |

Gates (combine4.py / `combine.s1()`, unmodified), from `controls.csv`, `premise_checks.csv` and `repro.csv`:
- Reproduction: all 18 REPRO strings (E_tot, F_ext, F_raw, n, max_update, res_max for R=23, 24, 25) match `data/lab/b6d/stage2b/ladder.csv` lines 45, 47 and 49 byte for byte. The derived strings `1.0192630142` and `1.9263` also match. The GRADCHECK REPRO line equals the R=24 REPRO line (`GC_S1_R24.txt` line 1 vs `S1_R24.txt`).
- Completeness: complete for R23, R24, R25 and GC_R24. Raw-record validation: valid.
- Premises (R=23, 24, 25): Z-matrix and diagonal checks pass, both barriers ok, slack_min > 0, v_min > 0, min_Aw > 0, and σ ∈ [0.363, 0.960] ⊂ [0,1].
- Controls (i), (ii) MMS 0–2, (ii-DWR), (iii) NEG a/b/c and (iv) all PASS. GRADCHECK E/F and the linear-only negative control PASS for both amps. The 300-point monotonicity check PASS.
- Status-record and gate consistency, including all revision-1 D4 checks: PASS ("all exit=0, gate passed, records consistent").

LIMITATION (not a pass, as sealed in stage 3 §4 (iii-DWR)): for each R, 5 of the 6 MMS_DWR sign-flip controls are **NOT DISCRIMINATING**. Only E_tot case 0 is discriminating, and it is rejected. The sealed rule records this as a limitation and does not gate on it. It means the DWR sign-flip negative control has weak power in this cell.

## 5. D4 reporting rule

The verdict is not NOT-CERTIFIED, so there is no reason list to classify. Every status-record check passed, both the literal PREREG §3 `bad` conditions and the stricter revision-1 D4 checks (4a REPORT deviation D4). The D4 checks therefore did not affect the verdict. Removing them could not change it either, because they can only add NOT-CERTIFIED reasons and none fired.

## 6. Model-assumptions register (neutrality standard §3; all inherited, none introduced here)

| # | Assumption | Kind | Where fixed | Effect on this verdict |
|---|---|---|---|---|
| A1 | M-FLS constrained adiabatic in-phase S1+S1 configuration, only σ relaxed | MODEL_ASSUMPTION | stage 2b | defines the discrete system; the verdict is about this system only |
| A2 | bc2 solver `sim/lab/b6d/stage2b/e7_two_body_b6d_bc2.cpp` (SHA-256 `6e55f910…72f5`, re-checked at end) and G_h16 rows of `ladder.csv` 45/47/49 | MODEL_ASSUMPTION | stage 2b | committed system |
| A3 | Stage-1 certificate mathematics (barrier, norm bound, DWR adjoint remainders) and sweep caps | CONDITIONAL_CONSTRUCTION | stage-1 tool, stage-3 PREREG §4 | B_alg is valid conditional on this mathematics and the premises gated in §4 |
| A4 | Uncertified F evaluation-rounding allowance of $10^{-10}$ absolute | MODEL_ASSUMPTION | stage-3 PREREG §4 | part of B_eval; see derivation D-2 |
| A5 | Equivalence of `algb_ckpt` and the stage-1 tool on G_h16, inferred from derivation (4a REPORT §10); established on G_ref only (C1/C2) | CONDITIONAL_CONSTRUCTION | 4a | independent check here: the REPRO byte match of the regeneration phase passed; the certificate phases have no G_h16 byte reference |
| A6 | Committed $Q$, $E_1$, $Q_1$, $\omega$, $C$ strings taken as exact inputs | MODEL_ASSUMPTION | stage-3 PREREG §4 | as in stage 1 |

This compact table restates the inherited assumptions that bear on this verdict. This execution-only task introduces and modifies no model (neutrality standard §7). The full §3-format register, with role vocabulary, ladder and geometric facets, is in `research/track-b/B6d-two-body-solver-control/alg-bound-s4a-t1225-e152b2/REPORT.md` §8. It applies here unchanged.

## 7. Classification ledger

| # | Statement | Kind | Evidence | Scope |
|---|---|---|---|---|
| C1 | The 4a PREREG, stage-3 PREREG, `algb_ckpt.cpp` and all 17 files of the 4a SHA256SUMS hash-check OK at start and end. Stage-3 `combine.py` = `084828f4…a0b3` at end. | NUMERICAL_OBSERVATION | commands #1, #6; `seal_check.txt`, `seal_check_end.txt` | integrity of the inputs |
| C2 | All four processes finished with exit 0 within 4 segments. All 4 gates were START with the preregistered `required` values. | NUMERICAL_OBSERVATION | command #3; `segments_s1.txt` | this execution |
| C3 | combine4.py returns BOUND-BELOW-MARGIN for S1 with $B_{tot}\le8.464364\times10^{-3}$ pp < margin $2.630142414\times10^{-2}$ pp | NUMERICAL_OBSERVATION | command #4; `bounds.csv` | algebraic and evaluation error of the committed G_h16 discrete σ system only (N3) |
| C4 | Given C3 and premises A1–A6, the solver's algebraic (incomplete-iteration) error plus floating-point evaluation error cannot move the committed G_h16 value 1.9263 % to or below 1.9 %. That finite-grid exceedance is robust to these two error sources. | DERIVATION | premises: C3, A1–A6, stage-3 PREREG §4/§5 definitions | this finite-grid cell only; not the joint limit |
| C5 | **D-2:** to first order, the F allowance contributes about $100\,\hat X\cdot10^{-10}/\lvert F_{24}\rvert\approx100\cdot1.019\cdot10^{-10}/0.0892\approx1.1\times10^{-7}$ pp to B_eval. The margin headroom $(2.63-0.846)\times10^{-2}$ pp would tolerate an F allowance up to about $1.6\times10^{-5}$ absolute, roughly $10^5$ times the sealed value. | DERIVATION (first-order linearisation, not certified; premises: $F_{24}=-8.9226\times10^{-2}$ from REPRO, $\hat X$ from `bounds.csv`) | arithmetic on `bounds.csv` and `repro.csv` | sensitivity of the verdict to A4 only; not part of the certificate |
| C6 | 5 of 6 DWR sign-flip controls per R are non-discriminating | NUMERICAL_OBSERVATION | `controls.csv` | power of one negative control in this cell |
| C7 | The repository checks passed: verify 30/0; replay-check 82/0 plus 11/11 boundary controls plus the expected self-test-fail; stage0-verify VERIFIED OK, both optimization levels | NUMERICAL_OBSERVATION | command #5; `repo_checks.txt` | workspace snapshot (not a git checkout; no head SHA available) |
| C8 | Whether the G_h16 exceedance survives discretisation, box and joint-(L,h)-limit error | OPEN_QUESTION | B6D-31 (UNDECIDED) | unaffected by this task |

## 8. Effect on the draft wording "no rigorous algebraic-error bound exists"

No draft or register file was edited. For S1 that wording is **superseded under the sealed rules**. A bound now exists: $B_{tot}\le8.47\times10^{-3}$ pp, below the 0.0263 pp margin, conditional on A3–A6. That includes one uncertified allowance (A4), which C5 shows to be immaterial to first order. A compatible replacement would say roughly: "the certified algebraic plus evaluation error bound of the committed G_h16 system is below the X3 margin (stage 4b), so the finite-grid exceedance does not come from solver algebraic error. Whether it survives discretisation and the joint limit is undecided." The verdict does **not** change the following:
- It does not make the 1.9 % exceedance a continuum or joint-limit statement.
- It does not make it a statement about other cells, the exterior condition or other models.
- It does not make it evidence for or against the Dynamic-Space Hypothesis.
- The adjective "rigorous" still depends on A3–A6, in particular A4 (uncertified) and A5 (equivalence on G_h16 inferred, with only the REPRO phase byte-checked).

The owner and editors decide whether and how to change the drafts.

## 9. Deviations from the sealed PREREGs and from the task procedure

There are no deviations from the PREREG rules, thresholds, code or verdict path. Procedural disclosures:
1. In segment 3 the console output of `run_seg.sh` was piped to `tail`, and the shell (zsh) did not report `${PIPESTATUS[0]}`, so the script's exit code was not captured. The status records show all three processes exited 75 and no failure, and in that case the script returns 0 by construction. Segment 4 was run without a pipe (exit 0 captured). This has no effect on the evidence that combine4.py consumes.
2. The first seal-check attempt ran `shasum -c` from the wrong directory and failed with "No such file". The files are repository-relative, and the seal files contain a `sealed_utc=` line that `shasum` flags as improperly formatted. The recorded check runs from the repository root and filters out that line (`seal_check.txt`). No file was changed.
3. The repository checks ran on an rsync copy of the workspace under the scratch area, so that build products stay in scratch. The workspace is not a git checkout, so no head SHA can be quoted. The runner re-runs these checks at integration.
4. After segment 4 I made no extra `run_seg.sh` call. The README describes such a call as harmless (exit 5), but the task's stopping condition (no process exits 75) was already met.

5. **Revision 1, packaging (reviewer finding F1).** The repository `.gitignore` (line 24, `*.out`) is outside scope_paths and was not edited. It silently dropped all 13 `segments/<name>.seg<k>.out` files from the revision-0 patch. Their SHA-256 digests had already been recorded in revision-0 `SHA256SUMS.txt` before the loss. They are now copied verbatim in `segments_rev0_out_digests.txt`. Without re-running `algb_ckpt` or anything else that could change a verdict, `restore_segment_stdouts.py` (this directory) rebuilds each file as the unique line prefix of the committed final output (`S1_R2{3,4,5}.txt`, `GC_S1_R24.txt`) whose SHA-256 equals the recorded digest. The prefixes are 3/3 lines for GC seg 1, and 9, 11, 16 and 23 of 23 lines for seg 1–4 of each S1_R. The script writes the files under the non-ignored name `segments/<name>.seg<k>.out.txt` and fails unless exactly one prefix matches. All 13 matched (`segments_restore_r1.txt`). Because the hashes are equal, the restored bytes are the originally recorded stdout bytes, up to SHA-256 second-preimage resistance. The independent reviewer had found the same 13 prefix matches. One disclosure: the D4 prefix check and the "final = last-segment stdout" check that combine4.py applies to these files are no longer independent of the final `.txt` files *as committed*. Their independence now rests on the revision-0 digests having been recorded from the original run directory `$LAB_SCRATCH/s4b/s1` (revision-0 command #4 consumed those originals directly). The verdict, B values and all CSVs are unchanged. `SHA256SUMS.txt` was regenerated over the revised file set. The only difference is the `.out` → `.out.txt` names and the new revision-1 files. All other digests are unchanged.

No re-run of any kind was made.

## 10. Limitations

- A5: the certificate phases of `algb_ckpt` on G_h16 have no independent byte reference. Equivalence there is inferred (4a REPORT §10), and only regeneration is byte-checked through REPRO.
- A4 is uncertified. C5 bounds its influence only to first order.
- The sign-flip DWR control has weak power (C6).
- The UTC timestamps in `T_END_UTC.txt`, `segments_s1.txt`, `runs.json` and the other records are self-recorded by this agent's shell. They are not externally authenticated within the workspace snapshot (carried forward from the 4a REPORT §10). The gate decisions were made from the same clock.
- The segment stdouts in `segments/` are hash-verified restorations (§9 item 5), not the original files, although their bytes are identical to the originals.
- This is a single execution on one machine. Determinism of resume printing is checked by the D4 prefix rule, which passed, but not by a second run. A second run would also be a re-run that is not allowed here.

## 11. Files (`data/lab/b6d/alg_bound_s4b-t1225-a6a97b/`)

`T_END_UTC.txt`, `seal_check.txt`, `seal_check_end.txt`, `build_id.txt`, `segments_s1.txt` (all GATE4, process and S1 start/end records), `segments/<name>.seg<k>.err` (13) and `segments/<name>.seg<k>.out.txt` (13; revision 1, §9 item 5), the final outputs `S1_R23.txt`, `S1_R24.txt`, `S1_R25.txt`, `GC_S1_R24.txt`, the combiner outputs `bounds.csv`, `controls.csv`, `premise_checks.csv`, `repro.csv` and `combine4_stdout.txt`, plus `repo_checks.txt`, `runs.json`, `rederive_check.txt`, the revision-1 records `segments_rev0_out_digests.txt`, `segments_restore_r1.txt`, `rederive_check_r1.txt` and `seal_check_end_r1.txt`, and `SHA256SUMS.txt`. `seal_check_end_r1.txt` records the revision-1 end checks at 13:21:50Z. Stage-3 `combine.py` is `084828f4…a0b3`, `combine4.py` matches its 4a SHA256SUMS digest, and the solver is `6e55f910…72f5`. Both PREREGs check OK and all 17 lines of the 4a SHA256SUMS are OK. Check them with `shasum -a 256 -c data/lab/b6d/alg_bound_s4b-t1225-a6a97b/SHA256SUMS.txt` from the repository root. The reviewer can re-derive the verdict without recomputation. Point combine4.py at a directory that holds `segments_s1.txt`, the four final `.txt` files and the segment stdouts under their original `.out` names, in the flat layout that `run_seg.sh` writes (from the repository root):

```sh
D=data/lab/b6d/alg_bound_s4b-t1225-a6a97b; X=$LAB_SCRATCH/X; mkdir -p $X
cp $D/segments_s1.txt $D/S1_*.txt $D/GC_*.txt $X/
for f in $D/segments/*.out.txt; do cp "$f" "$X/$(basename "$f" .txt)"; done
python3 -I sim/lab/b6d/alg_bound_s4a_t1225-e152b2/combine4.py $X $LAB_SCRATCH/OUT
```

Revision 0 ran the earlier form of this recipe at 13:09Z (`rederive_check.txt`). Revision 1 ran the form above at 13:20Z on the committed files (`rederive_check_r1.txt`). Both times combine4.py exited 0 with BOUND-BELOW-MARGIN, and all four CSVs and the stdout were byte-identical to the committed ones. The C5 numbers come from `python3 -c "X=1.0192630142414;F=8.922649827994379e-02;print(100*X*1e-10/F,(2.630142414e-2-8.461828e-3)/(100*X/F))"`, which prints 1.142e-07 and 1.562e-05.
