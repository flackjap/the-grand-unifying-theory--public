# Erratum Addendum 002 — Source-Matched `tqli` Eigensolver Replay of Historical Phases F1, H1, and I1 (Issue #7)

> **Scope:** Resolves [Issue #7](https://github.com/flackjap/the-grand-unifying-theory/issues/7) (Cross-Model Audit 001, Review **R3** / **B1**) strictly outside Milestone 3 Stage 1 (J1 & J2).  
> **Historical Preservation:** Original source files [`sim/f1_sorkin_entanglement.cpp`](../../sim/f1_sorkin_entanglement.cpp), [`sim/h1_curved_sj_bd.cpp`](../../sim/h1_curved_sj_bd.cpp), [`sim/i1_curved_mutual_info_and_defects.cpp`](../../sim/i1_curved_mutual_info_and_defects.cpp), and all historical phase reports (`docs/Faza_*.md`) remain **100% unmodified**.  
> **Reproducible Driver, Fail-Closed Regression Suite & Raw Data:** [`sim/replay_f1_h1_i1_fixed_tqli.cpp`](../../sim/replay_f1_h1_i1_fixed_tqli.cpp) (regenerate primary observables at `setprecision(17)`: `make replay-f1-h1-i1`; fail-closed exact-format regression verification + corrupted-baseline negative control: `make replay-check`) · [`data/antigravity/replay_f1_h1_i1/`](../../data/antigravity/replay_f1_h1_i1/).

---

## 1. Executive Verdict & Exact Comparison Scope

Using the **exact original PRNG seeds (`2026112201ULL`, `2026112208ULL`, `2026112209ULL`), exact RNG draw order, exact geometries, and exact entropy formulas**, we replayed Phases F1, H1, and I1 side-by-side with the historical defective `tqli` (`if (r == 0.0 && m > l) continue;`, silent `iter > 80` break) vs. the corrected guarded `tqli` (`bool broke`, hard nonconvergence exit `iter > 200`, per-call residual & orthogonality `< 1e-11`):

- **Original-executable baseline check (exact formatted-string match at displayed precision):** Under the stated build (`Apple clang 21.0.0`, `-O3 -std=c++17`, macOS `arm64`) and seeds, `make replay-check` (`--check --no-write`) formats the **63 pinned historical entropy/MI table values and selected summary values** using the exact `printf` format specifiers of the untouched original executables (`sim/f1_sorkin_entanglement`, `sim/h1_curved_sj_bd`, `sim/i1_curved_mutual_info_and_defects`) — 7 F1 rows (`S_raw`, `S_SY`, plus `p_raw`, `c_eff`, `S_rest`, `boost_diff`), 7 H1-3 rows (`S_raw`, `S_SY`, plus both slopes), 3 `I1-1` rows (`AdS_SY`, `Flat_SY`, `dS_SY`, `dS_SY(dS-AdS)`, `dS_raw(dS-AdS)`), 4 `I1-2A` rows (`I_raw`, `Arm A I_SY`, plus `gap=0.05` `Arm B I_SY`), and 3 `I1-2B` rows (`I_raw(m=0)`, `I_raw(m=3)`) — and asserts **exact formatted-string equality** (zero loose rounding tolerances; auxiliary printed columns such as SEs and mode counts are outside these 63 pinned string checks), paired with discriminating single-field display-boundary controls (`--self-test-boundaries` and single-field `--self-test-fail`, both starting from a verified 82/82 passing baseline).
- **Per-realization old-arm vs. fixed-arm double comparison (primary CSV/JSON observables serialized at `setprecision(17)`; solver residual/orthogonality telemetry in `replay_summary.json` serialized at `setprecision(10)`):**
  1. **Phase F1 (`434` eigensolver calls; `70` sub-diamond evaluations):** `0` `r == 0` false-skip triggers, `0` iteration overflows, `max_rel_res = 4.07e-15`, `max_ortho = 4.66e-15`. **Per-realization `max |S_fixed - S_old| = 0.0`** (exact double equality under this build/seed). Historical F1 numerical tables are **revalidated**.
  2. **Phase H1 (`H1-3`, `2,352` eigensolver calls; `336` curved realizations):** `0` `r == 0` false-skip triggers, `0` iteration overflows, `max_rel_res = 3.63e-15`, `max_ortho = 4.14e-15`. **Per-realization `max |S_fixed - S_old| = 0.0`**. Historical H1 numerical tables are **revalidated**.
  3. **Phase I1 (`5,120` historical eigensolver calls) — Defect Confirmed Active (`4` triggers, `max_rel_res = 0.718`):**
     - **GPT-6's B1 caution is empirically vindicated:** the historical `r == 0.0 && m > l` defect **did trigger 4 times** during Phase I1 (`r0_false_skips = 4`), causing a **`71.8%` eigenpair residual failure (`max_rel_res = 7.176e-01`)** in the old solver (reduced to `3.815e-15` in the corrected guarded solver).
     - **`I1-1` (`288` realizations) and `I1-2B` (`96` realizations):** Per-realization `max |Δ| = 0.0` — all historical tables are reproduced and **revalidated**.
     - **`I1-2A` direct 4-arm isolation on `seed 2026112209ULL` (`128` realizations across 4 gaps):**
       - **At `gap = 0.05` (historical retracted `-0.0055`, Item #30):** Arm A (old `tqli` + mismatched cutoffs) = **`-0.00553594...`** (`6/32` neg) agrees with Arm B (fixed `tqli` + mismatched cutoffs) = **`-0.00553594...`** (`6/32` neg, `|ArmB - ArmA| < 1e-12`), whereas Arm C1/C2 (fixed `tqli` + single matched cutoff) restores **`+0.11534` / `+0.11618`** (**`0/32` neg**). **In this specific seeded `I1-2A` experiment (`seed 2026112209ULL`, `gap = 0.05`)**, the negative mean `-0.0055` was unchanged by fixing `tqli` and was entirely attributable to the mismatched region cutoffs (`lcA != lcB != lcAB`) — this establishes causal attribution for that specific historical output, not a generic theorem for arbitrary seeds/geometries.
       - **At `gap = 0.12`:** The 4 `tqli` bug triggers **did shift the historical table value** from **`+0.05137`** (Arm A) to **`+0.05273`** (Arm B, `Δ = +0.001357`, `+2.6%`), while fixing cutoffs (Arm C1/C2) gives **`+0.06244` / `+0.06355`** (**`0/32` neg**). Across all 4 gaps (`128` realizations), both matched arms eliminate all `23/128` negative values and restore strict monotonic distance decay (`0.1741 -> 0.1162 -> 0.0636 -> 0.0373`).

---

## 2. Solver Instrumentation Summary (Before vs. After)

| Phase | Seed | Historical Calls | `r0_false_skips` (Old → Fixed) | `iter > 80` (Old) | `max_rel_res` (Old → Fixed) | `max_ortho` (Old → Fixed) | Per-Realization `max \|Δ\|` | Revalidation Status |
|---|---|---:|---:|---:|---:|---:|---:|---|
| **F1** | `2026112201ULL` | `434` | `0 → 0` | `0` | `4.07e-15 → 4.07e-15` | `4.66e-15 → 4.66e-15` | `0.0` (`70` evals) | **Revalidated** |
| **H1 (`H1-3`)** | `2026112208ULL` | `2,352` | `0 → 0` | `0` | `3.63e-15 → 3.63e-15` | `4.14e-15 → 4.14e-15` | `0.0` (`336` runs) | **Revalidated** |
| **I1** | `2026112209ULL` | `5,120` *(fix incl. arms C: `7,424`)* | **`4 → 0`** | `0` | **`7.18e-01 → 3.81e-15`** | `3.48e-15 → 3.48e-15` | `0.0` (`I1-1`/`I1-2B`); **`1.357e-03`** table shift at `I1-2A gap=0.12` | **`I1-1`/`I1-2B` revalidated; `I1-2A` isolated** |

---

## 3. Side-by-Side Before-vs-After Results

### 3.1 Phase F1 (`f1_before_vs_after.csv`, `setprecision(17)`)
- Untruncated scaling exponent `p_raw`: `1.849188` (Old) vs. `1.849188` (Fixed); original executable printed `1.849`.
- Covariant truncation fit `c_eff`: `4.201100` (Old) vs. `4.201100` (Fixed); original executable printed `4.201`.
- Boost invariance (`β = 0.60`): `S_rest = 2.7764215833` (`diff = 0.00e+00`) in both arms, matching original executable's 10-decimal print.
- All 7 sub-diamond radii (`r/L = 0.14..0.82`) have exact `0.0` per-realization old-vs-fixed difference.

### 3.2 Phase H1 (`h1_before_vs_after.csv`, `setprecision(17)`)
- Truncated slope `dS_SY / d(R*V_sub)`: `+0.015860` (Old) vs. `+0.015860` (Fixed); original executable printed `+0.0159`.
- Untruncated slope `dS_raw / d(R*V_sub)`: `-0.105718` (Old) vs. `-0.105718` (Fixed); original executable printed `-0.1057`.
- All 7 curved spacetimes (`AdS_2 H=1.50` through `dS_2 H=1.50`) have exact `0.0` per-realization old-vs-fixed difference.

### 3.3 Phase I1 — Direct 4-Arm Isolation of `I1-2A` (`i1_2a_isolation.csv`, exact `seed 2026112209ULL`)

| Gap `d_x` | `I_raw` Old = Fixed (`pos/32`) | **Arm A:** Old `tqli` + Mismatched (`neg/32`) | **Arm B:** Fixed `tqli` + Mismatched (`neg/32`) | `Δ(B - A)` *(pure `tqli` bug)* | **Arm C1:** Fixed `tqli` + Matched `avgN` (`neg/32`) | **Arm C2:** Fixed `tqli` + Matched `V_dia` (`neg/32`) |
|---:|---:|---:|---:|---:|---:|---:|
| `0.01` | `0.26882` (`32/32`) | `+0.17947` (`7/32`) | `+0.17947` (`7/32`) | `0.00000` | `+0.17169` (`0/32`) | `+0.17408` (`0/32`) |
| `0.05` | `0.19360` (`32/32`) | **`-0.00554`** (`6/32`) | **`-0.00554`** (`6/32`) | `0.00000` | **`+0.11534`** (`0/32`) | **`+0.11618`** (`0/32`) |
| `0.12` | `0.12784` (`32/32`) | `+0.05137` (`6/32`) | `+0.05273` (`6/32`) | **`+0.00136`** | `+0.06244` (`0/32`) | `+0.06355` (`0/32`) |
| `0.24` | `0.09509` (`32/32`) | `+0.08412` (`4/32`) | `+0.08412` (`4/32`) | `0.00000` | `+0.03737` (`0/32`) | `+0.03729` (`0/32`) |

*Note on `I1-1` (`i1_1_before_vs_after.csv`) and `I1-2B` (`i1_2b_before_vs_after.csv`):* All entries have exact `0.0` per-realization old-vs-fixed difference and match the original executable's 4-decimal printed tables.

---

## 4. Scientific Takeaway & Verification Commands

- No historical physical conclusion from **F1**, **H1**, **`I1-1`**, or **`I1-2B`** was altered by the `tqli` defect under the original seeds and build.
- For **`I1-2A`** (`seed 2026112209ULL`), the two mechanisms flagged in Audit 001 (`B1`) are cleanly disentangled:
  1. At `gap = 0.05`, the retracted negative mean `I_SY = -0.0055` is unchanged by correcting `tqli` and is attributable in this seeded experiment solely to the mismatched region cutoffs (`lcA != lcB != lcAB`).
  2. At `gap = 0.12`, the `tqli` defect **did** fire 4 times (`max_rel_res = 0.718`) and shifted the historical table entry by `+0.00136`, demonstrating why hard eigenpair residual/orthogonality guards (`< 1e-11`) are mandatory in all new code.
- **Executable fail-closed regression verification:**
  ```bash
  make replay-check       # runs --check --no-write (82 assertions: 63 pinned historical entropy/MI table values and selected summary values + 19 invariants), --self-test-boundaries (11 discriminating passing-vs-mutated boundary controls), and single-field --self-test-fail (exits 1)
  make replay-f1-h1-i1    # regenerates CSV/JSON archives in data/antigravity/replay_f1_h1_i1/ (primary observables at setprecision(17); JSON solver telemetry at setprecision(10))
  ```
- The continuum limit of $I_{\text{raw}}(N)$ remains strictly a **Milestone 3 Benchmark J2** question and is intentionally not addressed here.

---

## Dated note, 2026-12-31: which statements hold only on the reference build

Added with the owner's approval. The text above is unchanged. Source: [`REPLAY_PORTABILITY_2026-12-31.md`](../lab/REPLAY_PORTABILITY_2026-12-31.md), a Claude investigation without independent review.

- **Build-specific.** The false-skip counts (`0` for F1, `0` for H1, `4` for I1), the old solver's residual `0.718`, the zero old-versus-fixed differences in F1, H1, `I1-1` and `I1-2B`, and the `+0.00136` shift at `gap = 0.12` describe the stated build only (Apple clang 21, macOS arm64). The defect depends on a computed value being exactly `0.0`, so last-bit rounding decides when it fires. Other compilers and processors give other counts and move other rows. `make replay-check` compares exact printed digits and is expected to fail there.
- **Not build-specific in the builds tested.** The corrected solver agrees with the reference to `1.6e-8` or better in every table mean. The matched cutoffs give `0/32` negative values at every gap, and the negative mean at `gap = 0.05` comes from the cutoffs and not from `tqli`.
- **Correction of an attribution.** Sections 1 and 4 say that the 4 triggers caused the shift at `gap = 0.12`. The instrumented run on the reference build places only 2 of the 4 in that gap, and a single realization carries the whole shift.
