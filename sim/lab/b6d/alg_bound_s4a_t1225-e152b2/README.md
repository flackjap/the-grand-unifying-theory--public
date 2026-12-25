# B6d algebraic-error closure, stage 4a (task t1225-e152b2)

- Preregistration: `research/track-b/B6d-two-body-solver-control/alg-bound-s4a-t1225-e152b2/PREREG.md` (seal in `PREREG.sha256.txt`).
- Report: `research/track-b/B6d-two-body-solver-control/alg-bound-s4a-t1225-e152b2/REPORT.md`.
- Evidence: `data/lab/b6d/alg_bound_s4a-t1225-e152b2/` (checksums in `SHA256SUMS.txt`).

| File | Purpose |
|---|---|
| `algb_ckpt.cpp` | Copy of `sim/lab/b6d/alg_bound_t1224-4a0c60/algb.cpp` (unmodified original, SHA-256 `74c4f5d1…f04d`) plus deterministic checkpoint/resume at existing chunk boundaries. All additions are marked `[S4A]`. The full diff is in `data/…/algb_ckpt.diff` and REPORT appendix A. |
| `build.sh` | Builds into a scratch directory, using the stage-1 flags and embedding a build id (SHA-256 prefix of tool and solver source). |
| `run_seg.sh` | Runs **one** foreground segment of every unfinished process, in parallel, each under `perl alarm 540`. Call it repeatedly. Modes: `s1` (stage 4b), `p1eq` (C1), `p1uni` (C2). |
| `combine4.py` | Stage-4 wrapper. Imports stage-3 `combine.py` unmodified and replaces only `stamps` with `stamps4` (PREREG §3). |
| `smoke4.py` | C4 combiner smoke test on committed stage-1 P1 data, via a scratch copy of `combine.py` with listed constant substitutions. |
| `regress4.py` | C6 fail-closed regression control (revision 1: 38 cases = baseline, 27 synthetic mutations, real-runner cases R0/M28/M29/M30 built with an empty BINDIR or a non-computing stub `algb_ckpt` and a `date` shim written to scratch, and M31-M36). Each case must give the expected class and its intended reason substring. |

Tool environment: `ALGB_CKPT=<file>` enables dump/resume. `ALGB_DEADLINE_S=<s>` is the soft per-segment deadline: at the first chunk boundary after it, the tool writes the checkpoint and exits 75. `ALGB_THROUGHPUT=<N>` runs the timing-only mode. `ALGB_GRADCHECK=1` works as in stage 1. Exit codes: 0 finished, 75 resume, 3 checkpoint refused, 2 usage, 142 alarm (from perl). `run_seg.sh` exit codes: 0 every launched process exited 0 or 75; 1 some process failed; 3 gate STOP; 4 segment budget exhausted; 5 nothing to resume, no record written (revision 1).

## Exact commands (repository root, bash; build products and checkpoints in scratch only)

```bash
export LAB_SCRATCH=${LAB_SCRATCH:-$PWD/data/lab/scratch}; T=sim/lab/b6d/alg_bound_s4a_t1225-e152b2; S=$LAB_SCRATCH/s4a
bash $T/build.sh $S/bin                                                    # build_id 289a6688c7b916d9 in 4a
# C2 (uninterrupted copy) in parallel with C1 segment 2+; C1 segment 1 first:
DEADLINE_S=3  bash $T/run_seg.sh p1eq $S/bin $S/c1                         # seg 1 (exits 75 inside regeneration)
bash $T/run_seg.sh p1uni $S/bin $S/c2 &                                    # C2, ~4 min (joined by `wait` below)
DEADLINE_S=15 bash $T/run_seg.sh p1eq $S/bin $S/c1                         # seg 2
for i in $(seq 3 14); do l=$(awk '$1=="P1_R24"{x=$3} END{print x}' $S/c1/segments_p1eq.txt); [ "$l" = exit=75 ] || break
  DEADLINE_S=45 bash $T/run_seg.sh p1eq $S/bin $S/c1; done; wait          # seg 3..7; whole command < 5 min
diff data/lab/b6d/alg_bound-t1224-4a0c60/raw_P1_R24.txt $S/c1/P1_R24.txt   # only the WALL line may differ
diff data/lab/b6d/alg_bound-t1224-4a0c60/raw_P1_R24.txt $S/c2/P1_R24u.txt
# C3 negative controls (from the last C1 checkpoint)
mkdir -p $S/neg; cd $S/neg; K=$S/c1/P1_R24.ckpt; sz=$(stat -f %z $K)
cp $K corrupt.ckpt; perl -e 'open(F,"+<","corrupt.ckpt");binmode F;seek(F,4096,0);read(F,$b,1);seek(F,4096,0);print F chr(ord($b)^1)'
head -c $((sz/2)) $K > trunc.ckpt; cp $K args.ckpt
for t in "corrupt|64 80 0.25 two 24 two" "trunc|64 80 0.25 two 24 two" "args|64 80 0.25 two 23 two"; do n=${t%%|*}; a=${t#*|}
  ALGB_CKPT=$S/neg/$n.ckpt perl -e "alarm 120; exec @ARGV" $S/bin/algb_ckpt $a > $n.out 2> $n.err; echo "NEG_$n exit=$? $(cat $n.err)"; done; cd -
# C5 throughput (G_h16; timing and sweep counts only)
ALGB_THROUGHPUT=2000 $S/bin/algb_ckpt 64 80 0.16 two 24 two
for i in 1 2 3 4; do ( ALGB_THROUGHPUT=2000 $S/bin/algb_ckpt 64 80 0.16 two 24 two > $S/tp$i.txt ) & done; wait
# C4 smoke test and C6 regression
python3 -I $T/smoke4.py $S/smoke data/lab/b6d/alg_bound_s4a-t1225-e152b2/smoke_bounds.csv
python3 -I $T/regress4.py $S/regress data/lab/b6d/alg_bound_s4a-t1225-e152b2/regress4.csv
shasum -a 256 -c data/lab/b6d/alg_bound_s4a-t1225-e152b2/SHA256SUMS.txt
```

Revision-1 discriminating control (`data/.../regress4_discriminating.txt`): copy `combine4.py smoke4.py regress4.py run_seg.sh` to a scratch
directory D. In D/combine4.py, replace the function `stamps4` by the revision-0 version (the `def stamps4` ... `def prepare_raw` block of
the revision-0 file) and set `S3COMB` to the repository-relative stage-3 path. For variant A, also delete the `# revision 1 (review F2)` block
of D/run_seg.sh and restore its unfiltered `awk '{l[$1]=$3} ...'` S1-end test. Then, from the repository root:
`python3 -I D/regress4.py $S/regress_old $S/regress_old.csv` (variant A: 9 failures; variant B, revised run_seg.sh: 8 failures).

## Stage 4b (not run here). PREREG §2 is binding

```bash
export T_END_UTC=<invocation start rounded down to the minute + 60 min>      # e.g. 2026-12-26T09:00:00Z
bash $T/build.sh $S/bin     # the algb_ckpt.cpp SHA-256 must equal the value in SHA256SUMS.txt
bash $T/run_seg.sh s1 $S/bin $S/s1     # segment 1 (gate: >= 50 min left); one foreground command, <= 540 s
bash $T/run_seg.sh s1 $S/bin $S/s1     # segments 2..5 (gate: >= 12 min left each), until it exits 5 or 3 (or no process exits 75)
# an extra call after the end is harmless: it exits 5 and writes nothing (revision 1, review F2)
python3 -I $T/combine4.py $S/s1 data/lab/b6d/<stage-4b dir>
```
