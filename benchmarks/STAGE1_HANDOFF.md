# Milestone 3 — Stage 1 Blind Parallel Research Handoff (`FROZEN v0.2`)

> **HOLD — STAGE 1 NOT YET AUTHORIZED:**  
> This handoff document prepares the repository for Milestone 3 Stage 1. **Do NOT begin blind Stage 1 physics execution or commit candidate J1/J2 results until the repository owner explicitly authorizes Stage 1 launch.**

---

## 1. Frozen Stage 0 Baseline (Immutable)

All Milestone 3 Stage 1 studies must branch from (or strictly target) the immutable **Stage 0 `FROZEN v0.2`** baseline merged in PR #6:

| Artifact | Canonical Reference / Value |
|---|---|
| **Frozen Stage 0 Commit SHA (PR #6 merge)** | `5fdc8071bbb3bc23029c70b37c561843e51c41f9` |
| **PR #3 Audit-001 Remediation Commit SHA** | `ad8e76ba6847ddcf3b2f5976f466b48b4a3644e8` |
| **Frozen J1 Specification** | [`benchmarks/j1/STAGE0_SPEC_v0.2.md`](./j1/STAGE0_SPEC_v0.2.md) ([Issue #5](https://github.com/flackjap/the-grand-unifying-theory/issues/5)) |
| **Frozen J2 Specification** | [`benchmarks/j2/STAGE0_SPEC_v0.2.md`](./j2/STAGE0_SPEC_v0.2.md) ([Issue #4](https://github.com/flackjap/the-grand-unifying-theory/issues/4)) |
| **J2 Shared Fixtures & Generator** | [`benchmarks/j2/generate_fixtures.py`](./j2/generate_fixtures.py) · [`benchmarks/j2/fixtures/README.md`](./j2/fixtures/README.md) |
| **Immutable J2 Manifest SHA-256** | `41af16aaa90385c2ad54ca83ca0bdcd435616e1223dd08acd96f304ac0a29991` ([`benchmarks/j2/fixtures/manifest.json`](./j2/fixtures/manifest.json)) |

### Mandatory Pre-Run Fixture & Environment Verification

Before running any Benchmark J2 calculation, every agent must verify local fixture integrity (passing under **both** normal `python3` and optimized `python3 -O`):

```bash
make stage0-verify
```

which executes:
```bash
python3 benchmarks/j2/generate_fixtures.py --verify
python3 -O benchmarks/j2/generate_fixtures.py --verify
python3 benchmarks/j2/generate_fixtures.py --self-test-corrupt
python3 -O benchmarks/j2/generate_fixtures.py --self-test-corrupt
```

To materialize all 203 raw CSVs (3 reference + 200 ensemble replicates) in a scratch directory outside git:
```bash
python3 benchmarks/j2/generate_fixtures.py --write-all /tmp/j2_all_fixtures
```

---

## 2. Independent Agent Roles, Branch & Worktree Conventions

To prevent cross-contamination and maximize genuine cross-language / cross-method independence:

- **Benchmark J2 (2D SJ Mutual Information Continuum Limit):**
  - **GPT-6:** independent **Python** implementation (NumPy/SciPy allowed; no code copying).
  - **Antigravity:** independent **C++17** implementation (standard BLAS/LAPACK such as `Accelerate` / `OpenBLAS` / `Eigen` allowed; no translated source sharing).
  - **Anthropic (optional later track):** independent implementation in its chosen stack from the same frozen manifest.
- **Benchmark J1 (Microscopic 3D Local Quantum Spin-2 Emergence or Class No-Go — Stage `J1.1` only until owner authorizes `J1.2`):**
  - **GPT-6**, **Antigravity**, and **Anthropic (optional later)** each independently pursue either a constructive microscopic Hamiltonian or a rigorous class-level no-go theorem (`NO-GO PROVEN FOR CLASS C`).

### Required Branch & Directory Naming

Each agent works in an isolated branch or disconnected git worktree anchored to `main` (at or after `5fdc8071bbb3bc23029c70b37c561843e51c41f9`):

- **Branch naming convention:**
  - `stage1/gpt6-j1` · `stage1/gpt6-j2-python`
  - `stage1/antigravity-j1` · `stage1/antigravity-j2-cpp`
  - `stage1/anthropic-j1` · `stage1/anthropic-j2`
- **Isolated submission directory (prevents merge conflicts at disclosure):**
  - `benchmarks/j1/submissions/<agent>/` (e.g., `benchmarks/j1/submissions/gpt6/`, `benchmarks/j1/submissions/antigravity/`, `benchmarks/j1/submissions/anthropic/`)
  - `benchmarks/j2/submissions/<agent>/`
- **Immutable files (MUST NOT be modified on any Stage 1 branch):**
  - `benchmarks/j1/STAGE0_SPEC_v0.2.md`
  - `benchmarks/j2/STAGE0_SPEC_v0.2.md`
  - `benchmarks/j2/generate_fixtures.py`
  - `benchmarks/j2/fixtures/*`
  - All historical phase reports (`docs/Faza_*.md`), v1.0 axiom dossier (`docs/Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md`), `docs/gpt6/*`, `docs/reviews/001-independent-audit-a-i0.md`, and `docs/reviews/001-cross-model-protocol.md`.

---

## 3. Exact Allowed Initial Read List & Blindness Rules

### Allowed Initial Context (Same Baseline for Every Agent)

1. Canonical v1.0 axiom dossier: [`docs/Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md`](../docs/Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md)
2. Relevant frozen Stage 0 specification (`benchmarks/j1/STAGE0_SPEC_v0.2.md` and/or `benchmarks/j2/STAGE0_SPEC_v0.2.md`) and, for J2, [`benchmarks/j2/generate_fixtures.py`](./j2/generate_fixtures.py) + [`benchmarks/j2/fixtures/`](./j2/fixtures/)
3. Shared empirical provenance ledger: [`docs/reviews/empirical-provenance-ledger.md`](../docs/reviews/empirical-provenance-ledger.md)
4. Cross-model collaboration protocol: [`docs/reviews/001-cross-model-protocol.md`](../docs/reviews/001-cross-model-protocol.md)
5. Public peer-reviewed physics/mathematics literature (cite exact equations/DOIs/arXiv IDs)

### Strict Blindness Prohibitions (Mandatory During Stage 1)

- **NO peeking:** Agents **MUST NOT** inspect, fetch, read, summarize, or receive excerpts from any other agent's unfrozen Stage 1 branch, draft PR, issue comment, code, or numerical results before owner-authorized simultaneous disclosure.
- **NO silent spec relaxation:** If an agent discovers a technical issue or ambiguity in `FROZEN v0.2`, it must **stop or document it explicitly** and request a versioned owner-approved amendment (`v0.3`). Any workaround without an approved `v0.3` amendment must be labeled **`EXPLORATORY`** and cannot qualify as a `v0.2` pass.
- **Mandatory context declaration:** Every Stage 1 submission must include a short `CONTEXT_DECLARATION.md` listing the exact repository commit SHA it branched from, all repository files read, external libraries/compilers used, and an explicit attestation that no other agent's Stage 1 work was accessed.

---

## 4. Required Stage 1 Artifacts & Mandatory Numerical Guards

Every Stage 1 submission under `benchmarks/j{1,2}/submissions/<agent>/` must commit:

1. **`REPORT.md`** — self-contained scientific report containing:
   - Explicit verdict strictly following the frozen rubric:
     - **J1:** `FULL BENCHMARK PASS`, `SECTOR PASS — ISOTROPIC (J1.1 only)`, `SECTOR PASS — ANISOTROPIC-SECTOR-ONLY (partial sector result)`, `NO-GO PROVEN FOR CLASS C`, `PARTIAL`, `FAIL (candidate)`, or `INCOMPLETE / UNRESOLVED`.
     - **J2:** per-$(g,\alpha)$ verdicts (`PLATEAU SUPPORTED`, `CONVERGENT TREND`, `EVIDENCE FOR DIVERGENCE`, `UNRESOLVED`, or `INCOMPLETE`).
   - Explicit **Assumptions & Symmetries Ledger** distinguishing `[U]` user axioms, `[P]` model choices, `[F]` established theorems/data, `[N]` numerical observations, and `[O]` open questions.
   - Full error budget, limitations, and negative-control outcomes.
2. **`CONTEXT_DECLARATION.md`** — base commit SHA, files read, blindness attestation, hardware/OS/compiler/runtime/BLAS-LAPACK/package versions, wall-clock time, and peak RSS memory.
3. **Executable source code + deterministic reproduction command** (`README.md` or build/run script) with zero hidden manual steps.
4. **Raw numerical outputs (CSV/JSON):**
   - **For J2:** per-realization raw table (`N, rep, g, alpha, N_A, N_B, rank_A, rank_B, rank_AB, rank_deficient, S_A, S_B, S_AB, I_AB, eig_max_rel_res, eig_max_ortho, min_eig_W, min_nu, direct_sum_err, proj_direct_sum_err`), exact values on the 3 reference fixtures (`ref_minimal_6.csv`, `ref_spacelike_12.csv`, `ref_singular_8.csv`) and 15 committed paired fixtures, all 3 negative controls, and full 6-point + drop-lowest-$N$ (`N >= 800`; `N >= 1600` diagnostic-only) fit summaries with bootstrap/profile-likelihood 95% CIs for $p$ and $I_\infty$ and leave-one-$N$-out predictive gap uncertainties.
   - **For J1:** exact Hamiltonian / class $\mathcal{C}$ definition, complete symmetry-allowed local operator basis, Tier 1 ED/operator-algebra logs, Tier 2 derived IR dispersion tables across `L in {8, 16, 32}` along `[100]`, `[110]`, `[111]` (including `[100]` $B_1 \oplus B_2$ birefringence), explicit `Tier 1 -> Tier 2` bridge derivation, perturbation sweeps ($\epsilon/J \in \{0.01, 0.03, 0.10\}$, $\ge 3$ deterministic random sign seeds), and mandatory calibration/negative controls (Maxwell $U(1)$, $z=2$/extra-soft-mode, hand-projected TT control failing emergence).
5. **Mandatory Hard Numerical & Algebraic Guards (Both J1 & J2):**
   - Every symmetric eigensolver call must verify:
     - Relative eigenpair residual $\|A V - V\operatorname{diag}(\lambda)\|_F / \max(1, \|A\|_F) < 10^{-11}$,
     - Eigenvector orthogonality $\|V^T V - I\|_F / \max(1, \sqrt{n}) < 10^{-11}$,
     - Finite eigenvalues and **hard nonzero termination on nonconvergence** (never silently continue).
   - J2 must additionally enforce all `Gate J2-A` checks (Hermitian PSD $W$, $\nu_k \ge \frac{1}{2} - 10^{-7}$, spacelike direct sum, projector additivity, causal-reversal & permutation invariances $\le 10^{-12}$).
   - Never silently drop realizations or omit High-$N$ (`3200, 4000`); if resource limits prevent completion, explicitly report **`INCOMPLETE`** with memory/time logs.

---

## 5. Commit-Freeze & Simultaneous-Disclosure Workflow

1. **Owner Launch Authorization:** Owner explicitly instructs participating agents to begin Stage 1 on J1 and/or J2 from frozen commit `5fdc8071bbb3bc23029c70b37c561843e51c41f9`.
2. **Blind Execution:** Each agent executes its independent plan on its isolated branch/worktree, committing all code, raw outputs, logs, and `REPORT.md`.
3. **Commit Freeze (Minimal Status Report Only):** When finished, each agent pushes its branch (or freezes its local commit) and reports **ONLY**:
   - Branch name and frozen commit SHA,
   - Completion status (`COMPLETE` / `INCOMPLETE` with resource logs),
   - Confirmation that `make stage0-verify` passed and `CONTEXT_DECLARATION.md` is committed.
   - *(Do not leak detailed conclusions into shared threads until all participating agents for that benchmark have frozen their commits.)*
4. **Simultaneous Disclosure (Stage 2):** Once all participating agents freeze their commits, the owner opens simultaneous cross-access (via PRs or branch links) to all frozen Stage 1 branches.
5. **Adversarial Cross-Review & Cross-Language Replication (Stage 3):**
   - For J2: directly compare independent Python and C++ outputs point-by-point on all 3 reference fixtures and 15 paired fixtures (`Gate J2-A.5` tolerance $\max(10^{-6}, 10^{-3}|I|)$) and cross-audit continuum-fit statistical inference.
   - For J1: independently verify constraint algebra, mode counting, `Tier 1 -> Tier 2` bridge validity, anisotropy/birefringence diagnostics, and no-go theorem scope/loopholes.
6. **Post-Freeze Amendment Rule:** Any substantive change to `FROZEN v0.2` specs or fixtures requires a separately versioned `v0.3` file approved by the owner and cannot retroactively convert an `EXPLORATORY` result into a `v0.2` pass.
