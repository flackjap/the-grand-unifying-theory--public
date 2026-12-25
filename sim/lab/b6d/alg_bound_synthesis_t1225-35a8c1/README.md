# B6d algebraic-error closure synthesis (t1225-35a8c1): scripts

Implements the sealed `research/track-b/B6d-two-body-solver-control/alg-bound-synthesis-t1225-35a8c1/PREREG.md`.
There are no solver runs and no certificate or bound computations. The scripts read only committed CSV and draft files. They import no stage combiner: `check.py` imports only `synth.py` and `inventory_spec.py` from this directory.

| File | Role |
|---|---|
| `synth.py` | §1 cell extraction, §2 margin (exact `Fraction`), §3 status/band, §4 independent re-check of the five certificates (R1–R5), §5.1 wording extraction, and the merge with `inventory_spec.py` |
| `inventory_spec.py` | hand classification and proposed replacement text for every sealed wording match (§5.2/§5.3), written after sealing |
| `check.py` | checker: baseline plus negative controls N1–N5 (§6) and N6–N8 (revision 1, REPORT D8) |

## Exact commands (from the repository root)

```bash
OUT=data/lab/scratch/t/out2            # scratch; not evidence
D=data/lab/b6d/alg_bound_synthesis-t1225-35a8c1
python3 -I -B sim/lab/b6d/alg_bound_synthesis_t1225-35a8c1/synth.py . $OUT
cp $OUT/{coverage.csv,recheck.csv,inventory.csv,coverage_summary.txt} $D/
python3 -I -B sim/lab/b6d/alg_bound_synthesis_t1225-35a8c1/check.py . $D    # exit 0 = baseline PASS and N1–N8 REJECTED
```

`controls.log` holds the `check.py` output, followed by the extraction log: files excluded by rule, and pattern-matched lines that fall outside the B6d context.
Byte identity: `data/lab/b6d/alg_bound_synthesis-t1225-35a8c1/drafts_unchanged.txt`.
