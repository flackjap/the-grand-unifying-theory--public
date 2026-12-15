# D2 r14 — E2 Section 6 audit: reimplementation, ensembles, verdicts

Pre-registration: `research/track-c/E2-section6-audit/PREREG.md` (SHA-256 in `PREREG.sha256.txt`, recorded before any ensemble run).
Python ≥ 3.9, standard library only. C++17 compiler. All commands are run from the repository root. `$S` is a scratch directory (e.g. `$LAB_SCRATCH`), never committed.

```sh
# 0. (provenance) regenerate the reimplementation from the read-only historical source; --check verifies the committed file
python3 -I sim/lab/d2_section6/make_reimpl.py --check

# 1. historical binary from the unmodified source (scratch only)
g++ -O3 -std=c++17 sim/e2_poisson_causal_network.cpp -o $S/e2hist && $S/e2hist > $S/hist_O3.txt

# 2. reimplementation, two optimisation levels
g++ -O3 -std=c++17 sim/lab/d2_section6/e2_reimpl.cpp -o $S/e2_reimpl
g++ -O2 -std=c++17 sim/lab/d2_section6/e2_reimpl.cpp -o $S/e2_reimpl_O2

# 3. control at the archived seeds (the MR lines are machine-readable extras)
$S/e2_reimpl all > data/lab/d2_report/section6/reimpl_archived_seeds_O3.txt
cp $S/hist_O3.txt data/lab/d2_report/section6/historical_binary_output_O3.txt
$S/e2_reimpl_O2 all | grep -v '^MR' | cmp - $S/hist_O3.txt && echo O2-IDENTICAL

# 4. pre-registered ensembles (seeds 1..400 per test; ~14 s wall on 8 threads in this session)
python3 -I sim/lab/d2_section6/run_ensemble.py --bin $S/e2_reimpl --out data/lab/d2_report/section6 --jobs 8

# 5. verdicts (control, typicality, consistency, quadrature, interpretive sentences)
python3 -I sim/lab/d2_section6/analyze.py --dir data/lab/d2_report/section6 \
  --reimpl-out data/lab/d2_report/section6/reimpl_archived_seeds_O3.txt \
  --hist-out data/lab/d2_report/section6/historical_binary_output_O3.txt > data/lab/d2_report/section6/analyze_stdout.txt

# 6. register check (D1 r9 extension: R27, R28) and integrity list
python3 -I sim/lab/d1_register/check_register.py --brief --log data/lab/d2_report/section6/check_register_r9.log
(cd data/lab/d2_report/section6 && shasum -a 256 $(ls | grep -v SHA256SUMS.txt) > SHA256SUMS.txt)
```

Files:
- `make_reimpl.py`: textual seed parameterisation of `sim/e2_poisson_causal_network.cpp`. Each replacement must match exactly once.
- `e2_reimpl.cpp`: the generated reimplementation. Usage: `e2_reimpl <1|2|3|all> [seed]`.
- `run_ensemble.py`: the fixed seed lists. A failing seed is a reported failure and is never replaced.
- `analyze.py`: the PREREG §5 rules. Revision 1: CSVs are written with LF line endings (so `SHA256SUMS.txt` verifies on the committed files), and the control also checks every decimal number of the historical document's E2 table rows against the printed output (negative control: `data/lab/d2_report/section6/negctl_doc_token_E2-1.txt`). Revision 2 (review R1-04): that token check is scoped per test — the printed output is split at the `=== TEST E2-k` headers and each test's table rows are checked only against its own block (discriminating control: `data/lab/d2_report/section6/negctl_doc_token_scope.txt`, where a token moved from the E2-1 block to the E2-3 block is caught by the scoped check and missed by the r1 pooled logic). It also computes the exact finite-setup mean of the E2-3 estimator by composite Gauss–Legendre quadrature (24 and 48 panels of order 8; the difference is reported).

Scope: the historical E2 constructions only (flat Minkowski sprinklings, fixed counts, finite windows). Nothing here bears on M-FLS or the foundational hypothesis.
