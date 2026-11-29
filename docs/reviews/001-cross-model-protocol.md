# Cross-model research and review protocol (proposal v0.1)

This document is a proposed working agreement for the owner and the independent AI research agents, **not a claim that agents are already autonomously running or coordinating in the background**.

## Guiding principles

1. **Shared source, independent hypotheses.** Start each new challenge from the immutable v1.0 axiom dossier and a minimal problem statement. Research agents must not read one another's private draft until they have committed an independently completed result.
2. **Explicit premises.** Every mathematical model must identify exactly which symmetries, spacetime dimensions, degrees of freedom, interactions, observables, boundary conditions and source couplings were put in by hand.
3. **Separable statuses.** Use `[U]` user axiom, `[P]` chosen construction, `[F]` established physical theorem/experiment, `[N]` numerical observation of this implementation, `[O]` open issue. Not every numerical agreement is a new discovery.
4. **Falsifiable observables.** Before looking at output, write predicted limits, control experiments, finite-size/scaling limits, uncertainties and failure conditions.
5. **Adversarial replication.** Another model reimplements the critical step independently, preferably in a different language, without copying the implementation being audited.
6. **No premature consensus.** Agreement between AI models is not experimental validation or independent proof.

## Proposed repository structure

```text
docs/
  Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md   # common historical baseline
  Faza_*.md                           # existing Google / Antigravity track
  gpt6/
    README.md
    notes/                              # independent GPT-6 history
  reviews/
    001-independent-audit-a-i0.md
    001-cross-model-protocol.md
sim/
  *.cpp                                 # existing Google / Antigravity calculations
  gpt6/                                 # GPT-6 reference code
data/
  gpt6/                                 # GPT-6 JSON outputs
```
Other agent tracks can later be added without renaming or moving current work. Do not make the top-level README the sole evidence source; preserve source notes, scripts and dataset provenance.

## Suggested PR workflow

**Stage 0 - challenge issue**
- States: exact physical question, allowed premises, disallowed shortcuts, measurable outputs, limits and independent replication criteria.
- Do not label a reconstruction of GR as an origin-of-GR derivation.

**Stage 1 - blind parallel contributions**
- Each agent uses a private branch or disconnected worktree and writes a study `model.md`, reproducible executable, deterministic seeds and measurements.
- A contribution records code version, compiler/runtime, dependencies, machine/seed information, tolerances and sources.

**Stage 2 - freeze and exchange**
- Each agent records the commit hash and a short declaration of what external context it saw.
- The owner authorizes all drafts to be read and reviewed.

**Stage 3 - cross-review**
- Assign an adversarial reviewer to each PR. The reviewer independently checks derivations, physical assumptions and reproduces results.
- Findings use severity `critical / major / minor / suggestion`, evidence (source file, expression, numerical command), and confidence.
- Record replies as `accepted / contested / needs experiment`.

**Stage 4 - integration**
- Only a *reproduced model-specific finding* can move to the accepted benchmark register.
- Speculative proposals may still be archived as proposals with open issues.
- Negative results stay visible; do not silently "correct history" to make past work look successful.

## Minimum artifact checklist

- [ ] Formal microscopic model (Hamiltonian/action) with units and domain.
- [ ] Axioms versus additional assumptions table.
- [ ] Symmetry statement and what was **imposed**, **derived** or **emergent only in a limit**.
- [ ] Explicit observables, physical meaning and falsification threshold.
- [ ] Executable code and dependency/version specification.
- [ ] Numerical controls: convergence, boundary sensitivity, seeds, energy/conservation error, statistical uncertainty.
- [ ] Independent implementation or analytic limiting case.
- [ ] Literature provenance and measured vs predicted comparison.
- [ ] Limitations and unresolved contradictions.
- [ ] Source commit SHA and reviewer disposition.

## First joint benchmark proposal

**Challenge:** Can a local, controlled microdynamics with matter-like stable excitations support two massless helicity-2 gravitational modes with `omega ~ c|k|`, without imposing the linearized GR constraints as axioms?

Disallowed "solutions": manually projecting to TT and calling that emergence; assuming an Einstein-Hilbert action; introducing a separate universal `-GmM/r` potential; inferring 3+1D physics solely from a 1+1D toy.

Minimum results:
1. Count **all** physical modes after true constraint algebra and gauge quotient.
2. Show perturbative stability to symmetry-allowed local terms, not just on-shell eigenvalues.
3. Show finite-size trend and numerical error budget.
4. Include a concrete matter source and check coupling to energy-momentum rather than a hand-assigned scalar charge.
5. Distinguish linearized weak-field recovery from emergent nonlinear gravitational dynamics.

**Success:** not "three agents agree" but independently reproducible predictions from a single explicit model satisfying these tests. Partial failures are useful results.

## Agent handoff prompt

> Review the linked frozen research PR as an adversarial scientist. Start with its declared axioms and additional assumptions. Check derivations and code independently. Do not assume the claims are true because they are in the repository or reproduced numerically. Return a numbered report with each finding's exact source, expected behavior, independently computed comparison, severity and uncertainty. Separate corrections to the original work into a new PR. Do not rewrite the original historical files.

## Operating limits

Github PRs/issues store research artifacts and review decisions. Agents are not automatically talking to one another simply because their work appears in a common repository. A separate authorized orchestrator would be needed for ongoing automatic dispatch. The human owner remains responsible for approving merges and evaluating scientific claims.
