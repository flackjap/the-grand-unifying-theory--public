# D1 claims-register numeric check

`check_register.py` reads the table in `publication/2026-12/CLAIMS_REGISTER.md` and extracts every numeric token from the **Claim** and **Scope** columns. It then checks each token against the source assigned to it in `value_map.json`:

- `data`: the number recomputed from a committed data file (CSV row/column, aggregate over rows, regex on a log line, or an arithmetic expression of those) must equal the displayed number to within half a unit in its last displayed digit;
- `upper` / `lower`: displayed bounds must hold **exactly** for the data value (no rounding slack, since r1). With `"strict": true` the comparison is strict, used where the claim says "<" or "below";
- `quote`: thresholds, parameters and quoted historical or artifact numbers must occur verbatim on the cited lines of the cited file. These are not data outputs;
- `const`: mathematical constants (e.g. $2^4=16$), each with a stated reason.

It also enforces:
- every token is mapped, and the specs account for every **occurrence** of a token (multiplicity; a spec covers one occurrence or `count` occurrences). No spec may be stale;
- every file used by an entry's specs is named in that entry's Source cell;
- every `path:line` locator in a Source cell exists and lies within the file;
- a list of qualitative **assertions** holds in the data. Examples: $E/Q<1$ and $dQ/d\omega<0$ on every valid B2 row; strict monotonicity of the B2 low-end deviation; all 133 B6c two-body solves capped; identical SHA-256 of the three B6c guard outputs; the B6c grid set with $L_\rho\ge64$, $L_z=80$;
- the **coverage table**: every ID it names exists, IDs in its open-question column are `OPEN_QUESTION`, IDs in its withdrawn column are `RETRACTED`, and every `OPEN_QUESTION` / `RETRACTED` entry of a family appears there;
- the kind and status **vocabulary**, and a non-empty scope sentence on `RETRACTED` rows;
- **references**: for each key in `publication/2026-12/REFERENCES.md`, the "Cited by" list equals the set of entries whose Source cell names the key.

The SHA-256 of every file read is logged, together with counts of entries by kind and by status.

Usage (from the repository root, Python ≥ 3.9, standard library only):

```sh
python3 -I sim/lab/d1_register/check_register.py --log data/lab/d1_register/check_pass.log
# negative controls (each must exit 1)
python3 -I sim/lab/d1_register/check_register.py --corrupt B1-05:0.00517 --log data/lab/d1_register/check_negcontrol_corrupt.log
python3 -I sim/lab/d1_register/check_register.py --corrupt B6C-03:+2.504 --log data/lab/d1_register/check_negcontrol_corrupt2.log
python3 -I sim/lab/d1_register/check_register.py --inject B2-02 --log data/lab/d1_register/check_negcontrol_inject.log
python3 -I sim/lab/d1_register/check_register.py --replace C1A-03 '5\times10^{-12}' '4.9\times10^{-12}' --log data/lab/d1_register/check_negcontrol_bound.log
python3 -I sim/lab/d1_register/check_register.py --replace C1A-09 '3.3e-12' '3.2e-12' --log data/lab/d1_register/check_negcontrol_bound2.log
python3 -I sim/lab/d1_register/check_register.py --retag B2-42 NUMERICAL_OBSERVATION --log data/lab/d1_register/check_negcontrol_retag.log
```

- `--corrupt ENTRY:TOKEN` changes the last digit of TOKEN in the register text **and** renames the matching spec, so only the data comparison can catch it.
- `--inject ENTRY` appends an unmapped number.
- `--replace ENTRY OLD NEW` replaces raw claim text and renames the spec token. With a bound tightened below its data value it tests the exact bound semantics; this is the reviewer's counterexample to r0, 4.9e-12 against data 4.937e-12.
- `--retag ENTRY KIND` changes an entry's kind in memory and tests the coverage-table check.

The register and the value map are never modified on disk.

Limits: the check verifies numbers, the listed assertions, the coverage table, the vocabulary and the reference cross-links. It does **not** verify:
- the prose meaning of a claim, or the correctness of a derivation;
- that a result absent from both the register and the coverage table exists in an artifact;
- which occurrence of a repeated token a spec refers to. The specs for a token are checked independently, and only their total count is matched;
- numbers in the seeding note, the coverage table or the provenance notes. Only the 7-column entry table is parsed for numbers.
