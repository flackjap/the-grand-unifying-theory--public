# Portability of `make replay-check` (main 9424f21)

**Status:** investigation by a Claude agent, 2026-12-31, backlog item R5. No independent review. The operator session separately repeated one result on the reference Mac: 82 of 82 with the Makefile flags, 63 of 82 with only `-ffp-contract=off` added. No check, threshold or archived result was changed.

The scripts are filed in `sim/lab/replay_portability/` as a record of what was run. They were written for a temporary directory, called `$S` or `/w` below, and need their paths adjusted before reuse. The logs, CSV files and large instrumented copies of the replay program were not kept in the repository.

## Findings

1. **Reproduced.** GCC 14.2.0 on Linux x86-64 with the Makefile flags gives **65 passed, 17 failed**, the reported count. The reference Mac gives 82/82, and its CSV/JSON output is byte-identical to the committed archive.
2. **Cause: last-bit rounding differences, mainly FMA contraction and secondly the math library, amplified by the defect the replay documents.** The pinned strings check the *historical defective* `tqli` arm. That arm skips an update when a computed `r` is exactly `0.0`, so which matrices it damages depends on the last bit. It is not a random-number or standard-library effect.
3. **The corrected solver is portable.** In all 8 non-reference builds in the table below, every table mean from the corrected arm agrees with the reference to 1.6e-8 or better. Formatting the corrected arm gives 56 of the 57 pinned table strings in every build, the Mac included. The one exception (`0.0514` against `0.0527`, I1-2A gap 0.12) is the shift the defect itself causes on the reference build.
4. **On x86-64 no qualitative conclusion changes.** The largest shift is 0.058 of the row's standard error. The Mac and arm64 builds without FMA do show large shifts in the defective arm (up to 3.4 SE, see "Size").
5. **The publication does not cite F1, H1, I1 or this suite.** Not a scientific blocker. One disclosure is needed, because the article invites readers to rerun the checks.

## Pass counts

"Skips" are `r0_false_skips` in the historical arm for F1 / H1 / I1. The corrected arm has 0 skips and passes its residual and orthogonality guards everywhere.

| Build | FMA instructions | Passed | Failed | Skips |
|---|---|---:|---:|---|
| Mac, Apple clang 21, `-O3` (reference) | yes | 82 | 0 | 0 / 0 / 4 |
| Mac, Apple clang 21, `-O3 -ffp-contract=off` | no | 63 | 19 | 2 / 9 / 25 |
| Linux arm64, clang 19.1.7 + libc++, `-O3` | yes | 79 | 3 | 0 / 0 / 5 |
| Linux arm64, clang 19.1.7 + libstdc++, `-O3` | yes | 79 | 3 | 0 / 0 / 5 |
| Linux arm64, clang 19.1.7 + libc++, `-O3 -ffp-contract=off` | no | 57 | 25 | 5 / 11 / 20 |
| Linux arm64, GCC 14.4.0, `-O3` (via `make`) | yes | 77 | 5 | 0 / 0 / 6 |
| Linux arm64, GCC 14.4.0, `-O3 -ffp-contract=off` | no | 57 | 25 | 5 / 11 / 20 |
| **Linux x86-64, GCC 14.2.0, `-O3`** (as reported) | no | **65** | **17** | 3 / 13 / 10 |
| Linux x86-64, GCC 14.2.0, `-O3 -mfma` | yes | 74 | 8 | 1 / 3 / 6 |

- On x86-64, `-O3` and `-O3 -ffp-contract=off` produce **identical binaries**: baseline x86-64 has no FMA instruction, so the flag has nothing to do.
- **GCC `-O0`**: I stopped the full-size runs because they needed hours, so there is no measured 82-check count. In a scratch copy with smaller ensembles covering all phases, `-O0` and `-O3 -ffp-contract=off` gave byte-identical CSV/JSON on both arm64 and x86-64. The expected full-size counts are therefore 57 (arm64) and 65 (x86-64).
- `make replay-check` stops at the first failing command on Linux, so its self-tests never run there. Run by hand on x86-64, the boundary self-test passes 11/11 and `--self-test-fail` exits 1 as designed.

## Failing checks on x86-64, GCC 14.2.0, `-O3`

SE is the standard error of the row mean over realizations (sample SD / sqrt(n)), computed from the reference build with an instrumented scratch copy. The slope SE is propagated from the row SEs.

| Row | Reference | Linux (historical arm) | Difference | Row SE | Diff / SE | Linux (corrected arm) |
|---|---:|---:|---:|---:|---:|---:|
| H1 AdS_2 (H=1.50) S_raw | 32.8048 | 32.8055 | +6.85e-04 | 0.3003 | 0.002 | 32.8048 |
| H1 AdS_2 (H=1.50) S_SY | 2.2055 | 2.2047 | -8.05e-04 | 0.0138 | 0.058 | 2.2055 |
| H1 AdS_2 (H=1.20) S_raw | 32.7258 | 32.7256 | -1.53e-04 | 0.2771 | 0.001 | 32.7258 |
| H1 AdS_2 (H=1.20) S_SY | 2.2441 | 2.2440 | -1.39e-04 | 0.0182 | 0.008 | 2.2441 |
| H1 dS_2  (H=0.80) S_raw | 32.2163 | 32.2167 | +4.69e-04 | 0.2725 | 0.002 | 32.2163 |
| H1 dS_2  (H=0.80) S_SY | 2.2632 | 2.2630 | -1.50e-04 | 0.0151 | 0.010 | 2.2632 |
| H1 dS_2  (H=1.20) S_raw | 32.7166 | 32.7172 | +6.27e-04 | 0.3075 | 0.002 | 32.7166 |
| H1 dS_2  (H=1.20) S_SY | 2.2483 | 2.2479 | -3.59e-04 | 0.0147 | 0.024 | 2.2483 |
| H1 slope SY | +0.0159 | +0.0160 | +1.03e-04 | 0.0043 | 0.024 | +0.0159 |
| I1-2A gap=0.01 ArmA I_SY | 0.1795 | 0.1784 | -1.03e-03 | 0.0884 | 0.012 | 0.1795 |
| I1-2A gap=0.12 ArmA I_SY | 0.0514 | 0.0527 | +1.36e-03 | 0.0886 | 0.015 | 0.0527 |

The other six failures are invariants on the defective arm:

- H1 per-realization max|old-fix| == 0
- I1-1 per-realization max|old-fix| == 0
- Old F1 skips == 0 (got 3)
- Old H1 skips == 0 (got 13)
- Old I1 skips == 4 (got 10)
- I1-2A gap 0.12 shift in [1e-3, 2e-3] (got about 0)

### Failing pinned rows in the other builds

| Build | Row | Reference | Historical arm | Difference | Row SE | Diff / SE | Corrected arm |
|---|---|---:|---:|---:|---:|---:|---:|
| Mac, no FMA | I1-1 m=0.0 Flat S_SY | 2.0771 | 2.0759 | -1.14e-03 | 0.0180 | 0.064 | 2.0771 |
| Mac, no FMA | I1-1 m=0.0 dS_SY(dS-AdS) | +0.1077 | +0.1076 | -3.36e-05 | 0.0298 | 0.001 | +0.1077 |
| Mac, no FMA | I1-1 m=0.0 dS_raw(dS-AdS) | +0.8139 | +0.8158 | +1.84e-03 | 0.5066 | 0.004 | +0.8139 |
| Mac, no FMA | I1-1 m=5.0 Flat S_SY | 1.9956 | 1.9952 | -4.61e-04 | 0.0182 | 0.025 | 1.9956 |
| Mac, no FMA | I1-1 m=5.0 dS S_SY | 1.9911 | 1.9884 | -2.63e-03 | 0.0163 | 0.161 | 1.9911 |
| Mac, no FMA | I1-1 m=5.0 dS_SY(dS-AdS) | +0.0646 | +0.0620 | -2.63e-03 | 0.0249 | 0.106 | +0.0646 |
| Mac, no FMA | I1-1 m=5.0 dS_raw(dS-AdS) | +0.1243 | +0.1260 | +1.66e-03 | 0.5030 | 0.003 | +0.1243 |
| Mac, no FMA | I1-2A gap=0.01 ArmA I_SY | 0.1795 | 0.1773 | -2.19e-03 | 0.0884 | 0.025 | 0.1795 |
| Mac, no FMA | I1-2A gap=0.05 ArmA I_SY | -0.0055 | -0.0056 | -8.73e-05 | 0.0535 | 0.002 | -0.0055 |
| Mac, no FMA | I1-2A gap=0.12 ArmA I_SY | 0.0514 | 0.0527 | +1.36e-03 | 0.0886 | 0.015 | 0.0527 |
| Mac, no FMA | I1-2B dS_2  (H=1.40) I_raw m=3 | 0.1691 | 0.1895 | +2.05e-02 | 0.0078 | 2.610 | 0.1691 |
| arm64 GCC, FMA | I1-2A gap=0.01 ArmA I_SY | 0.1795 | 0.1785 | -1.00e-03 | 0.0884 | 0.011 | 0.1795 |
| arm64 GCC, FMA | I1-2A gap=0.12 ArmA I_SY | 0.0514 | 0.0527 | +1.36e-03 | 0.0886 | 0.015 | 0.0527 |
| arm64 GCC, no FMA | F1 r/L=0.20 S_SY | 2.9189 | 2.9410 | +2.21e-02 | 0.1311 | 0.169 | 2.9189 |
| arm64 GCC, no FMA | F1 c_eff | 4.201 | 4.182 | -1.90e-02 | 0.4729 | 0.040 | 4.201 |
| arm64 GCC, no FMA | H1 AdS_2 (H=1.20) S_SY | 2.2441 | 2.2444 | +2.47e-04 | 0.0182 | 0.014 | 2.2441 |
| arm64 GCC, no FMA | H1 slope SY | +0.0159 | +0.0158 | -2.62e-05 | 0.0043 | 0.006 | +0.0159 |
| arm64 GCC, no FMA | I1-1 m=0.0 Flat S_SY | 2.0771 | 2.0787 | +1.60e-03 | 0.0180 | 0.089 | 2.0771 |
| arm64 GCC, no FMA | I1-1 m=2.5 AdS S_SY | 2.0370 | 2.0371 | +2.62e-05 | 0.0200 | 0.001 | 2.0370 |
| arm64 GCC, no FMA | I1-1 m=2.5 dS_SY(dS-AdS) | +0.0590 | +0.0589 | -2.62e-05 | 0.0280 | 0.001 | +0.0590 |
| arm64 GCC, no FMA | I1-1 m=5.0 Flat S_SY | 1.9956 | 1.9953 | -3.43e-04 | 0.0182 | 0.019 | 1.9956 |
| arm64 GCC, no FMA | I1-2A gap=0.05 ArmA I_SY | -0.0055 | -0.0034 | +2.12e-03 | 0.0535 | 0.040 | -0.0055 |
| arm64 GCC, no FMA | I1-2A gap=0.12 ArmA I_SY | 0.0514 | 0.0527 | +1.36e-03 | 0.0886 | 0.015 | 0.0527 |
| arm64 GCC, no FMA | I1-2A gap=0.24 I_raw | 0.0951 | 0.0960 | +9.48e-04 | 0.0056 | 0.170 | 0.0951 |
| arm64 GCC, no FMA | I1-2A gap=0.24 ArmA I_SY | 0.0841 | 0.0826 | -1.51e-03 | 0.0779 | 0.019 | 0.0841 |
| arm64 GCC, no FMA | I1-2B AdS_2 (H=1.40) I_raw m=0 | 0.1783 | 0.1871 | +8.78e-03 | 0.0110 | 0.795 | 0.1783 |
| arm64 GCC, no FMA | I1-2B Flat M_2 (H=0) I_raw m=0 | 0.1822 | 0.2144 | +3.22e-02 | 0.0094 | 3.416 | 0.1822 |
| arm64 GCC, no FMA | I1-2B dS_2  (H=1.40) I_raw m=0 | 0.2039 | 0.2042 | +2.96e-04 | 0.0088 | 0.034 | 0.2039 |
| arm64 GCC, no FMA | I1-2B dS_2  (H=1.40) I_raw m=3 | 0.1691 | 0.1697 | +6.79e-04 | 0.0078 | 0.087 | 0.1691 |
| arm64 clang, FMA | I1-2A gap=0.12 ArmA I_SY | 0.0514 | 0.0527 | +1.36e-03 | 0.0886 | 0.015 | 0.0527 |
| x86-64 GCC, `-mfma` | F1 r/L=0.20 S_raw | 7.4099 | 7.4108 | +8.59e-04 | 0.5812 | 0.001 | 7.4099 |
| x86-64 GCC, `-mfma` | I1-2A gap=0.05 I_raw | 0.1936 | 0.2030 | +9.36e-03 | 0.0105 | 0.888 | 0.1936 |
| x86-64 GCC, `-mfma` | I1-2A gap=0.12 ArmA I_SY | 0.0514 | 0.0527 | +1.36e-03 | 0.0886 | 0.015 | 0.0527 |

The clang `contract=off` build is omitted because its output is byte-identical to GCC arm64 `contract=off`. The clang/libstdc++ build is byte-identical to clang/libc++. Every build in the table except the reference also fails the I1 skip-count check and the gap 0.12 shift check; the full lists are in `out/*.log`.

## How the cause was separated

| Hypothesis | Experiment | Result |
|---|---|---|
| Different random draws | Hash of 1e6 `uniform_real_distribution` draws; hashes of every `u,v` point set | Identical on all platforms tested; 918/918 point sets match on x86-64 GCC, arm64 GCC and Mac without FMA. **Ruled out** |
| `normal` / `poisson` distributions | Read the source; print first draws | These do differ between libc++ and libstdc++, but the replay never uses them. **Not relevant here** |
| Argument evaluation order | Read the source | Every draw is in its own statement or is the only draw in its expression. **Ruled out** |
| Sort instability | Hashes taken after the sort | 918/918 identical. **Ruled out** |
| Standard library | clang on one Linux image, libc++ against libstdc++ | All CSV/JSON files byte-identical. **Ruled out** |
| FMA contraction | Same Mac, same compiler, only `-ffp-contract=off` added | 82 drops to 63. **Sufficient alone.** Adding `-mfma` on x86-64 raises 65 to 74 |
| Compiler | GCC 14.4 against clang 19, both without FMA, same Linux image | All CSV/JSON files byte-identical (57/82 each). **No effect once contraction is off**; with it on, compilers choose different operations to fuse (77 against 79) |
| Math library | Mac against Linux arm64, both without FMA | 63 against 57. `cos`, `log` and `hypot` return different last bits on glibc and macOS, and `hypot` also differs between my two glibc images. **Second contributor**, by elimination |

**Why the damage is confined to one arm.** Old and corrected solvers run side by side on the same inputs. In the three non-reference builds logged per realization, wherever the skip leaves no mark the old arm agrees with the reference to 6.7e-7 per realization. On x86-64 the old arm differs from the corrected one in only 9 of 918 realizations, 5 of them by more than 1e-12. Those account for every failing string but one: at gap 0.12 the *reference* is the affected build.

**A narrower hypothesis failed.** I expected contraction of the single line `r = (d[i]-g)*s + 2.0*c*b` to control the exact zeros. It does not: FMA on that line only gives 66/82 with 24 skips, and FMA everywhere except that line gives 75/82 with 9 skips. Skips are more frequent without FMA in all four builds tested (26 to 36, against 4 to 10 with it), but I have no line-level mechanism.

## Do the erratum's conclusions change?

| Erratum 002 statement | On other builds |
|---|---|
| Matched cutoffs give 0/32 negatives at every gap; 23/128 for mismatched | Same in every build |
| Strict monotonic decay of arms C1 and C2 | Same in every build |
| Negative mean at gap 0.05 comes from cutoffs, not from `tqli` | Same: corrected arm gives -0.0055 everywhere |
| Signs of the H1 slopes | Same in every build |
| F1 and H1: zero skips | **Build-specific**: up to 5 and 13 |
| I1: four skips, residual 0.718 | **Build-specific**: 5 to 25 skips, residual 0.50 to 0.99 |
| Defect shifts gap 0.12 by +0.00136 | **Reference build only.** Elsewhere the defect hits other rows |

The erratum scopes most of these to its stated build and seeds, so they are not wrong, but they should not be read as properties of the algorithm.

One wording point: section 1 attributes the gap 0.12 shift to "the 4 `tqli` bug triggers". On the reference build only 2 of the 4 fall in the gap 0.12 block, and a single realization carries the whole shift (-0.0434 / 32).

### Size: where the defective arm moves a lot

- arm64, no FMA (GCC and clang): I1-2B flat `I_raw(m=0)` moves from 0.1822 to 0.2144, **3.4 SE**. That also breaks the AdS < flat < dS ordering of that column.
- Mac, no FMA: I1-2B dS `I_raw(m=3)` moves from 0.1691 to 0.1895, **2.6 SE**.

The corrected arm returns 0.1822 and 0.1691 in those builds. So results from the historical solver should be cited only through the corrected arm.

## Publication impact

I searched only `TECHNICAL_REPORT.md`, `CLAIMS_REGISTER.md` and `POPULAR_SCIENCE_ARTICLE.md` in `publication/2026-12/`, for the phase names, source file names, `tqli`, Erratum 002, `replay-check`, and the main pinned values.

- **No claim cites F1, H1, I1, the replay suite or `replay-check`.** "F1" and "H1" do occur, as a review-finding label, a B6d gate value and the hypotheses of a Lin-Zeng theorem.
- Technical report section 6 covers historical phase E2 only and says the other relational phases are not covered. Section 10 limits its reproduction statements to the recorded host and toolchain and disclaims portability.
- The article (line 125) invites readers to "rerun the checks". A Linux reader who runs `make replay-check` will see it fail.

## Recommendation

**Does not block publication**, provided the platform limit is disclosed wherever the check is offered to readers. Do not loosen the check. For the owner to decide:

1. State that `make replay-check` is an exact-string check of a deliberately preserved defective solver, valid on Apple clang 21 / macOS arm64, and that failures elsewhere are expected.
2. Add a dated note to Erratum 002 that skip counts and the gap 0.12 shift are build-specific, and correct the "4 triggers" attribution.
3. Optionally add a *separate* portable check on the corrected arm. The existing one stays as it is.

## Not established

- x86-64 ran under emulation on Apple silicon, not on native hardware. The count matches the report exactly, but I did not have the original list of failing rows to compare.
- Full-size GCC `-O0` counts are inferred from the reduced run (`small.cpp`, `small.sh`), not measured.
- `glibc` versions differ between my images (2.36 in `gcc:14.2`, 2.41 in `gcc:14`), so another Linux distribution may give a slightly different count.
- I ran the replay program, not the three original executables. Its historical arm is described in the source as verbatim; I did not check that.
- Phase E2 is in the publication. `sim/e2_poisson_causal_network.cpp` draws only from `uniform_real_distribution`, but I did not test its portability.

## Commands and toolchains

- Mac: macOS 26.6.2 arm64, Apple clang 21.0.0 (clang-2100.3.34.2).
- `gcc:14` arm64: GCC 14.4.0, glibc 2.41, digest `sha256:5a07fd96b737...`; clang 19.1.7 and libc++ 19 installed inside it with `apt-get`.
- `gcc:14.2` amd64: GCC 14.2.0, glibc 2.36, digest `sha256:b99b86a28812...`.

```bash
S=<temporary directory>
git worktree add --detach ../wt-linux-replay 9424f21     # sources then copied to $S/src
# Mac
g++ -O3 -std=c++17 [-ffp-contract=off] src/sim/replay_f1_h1_i1_fixed_tqli.cpp -o <bin>
<bin> --check --out-dir <dir>
# Linux
docker run --rm --platform linux/arm64 -v $S:/w gcc:14   bash /w/lx_a.sh gcc14_arm64
docker run --rm --platform linux/amd64 -v $S:/w gcc:14.2 bash /w/lx_x86.sh gcc142_amd64
docker run --rm --platform linux/arm64 -v $S:/w gcc:14   bash /w/lx_clang.sh clang_arm64
# Analysis
python3 -I cmp.py out/csv_<build>      # each arm against the committed archive
python3 -I fixfmt.py out/csv_<build>   # corrected arm against the pinned strings
python3 -I per.py <build>              # per-realization comparison and SEs
python3 -I table.py <build>            # failing-row tables
```

`draws.cpp` probes the distributions and the math library, and `instrument.py` makes the logging copy of the replay program. No tracked file was changed during the investigation.
