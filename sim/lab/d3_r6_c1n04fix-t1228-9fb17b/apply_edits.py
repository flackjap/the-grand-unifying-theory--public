"""Apply the D3 r6 correction-only edits to a tree rooted at ROOT.

Usage: python3 -I -B apply_edits.py ROOT [article|register|both]
- Article: replaces sentences 1 and 2 of POPULAR_SCIENCE_ARTICLE.md line 71 only (exact-match precondition);
  sentence 3 and every tag are kept byte-identical.
- Register: appends one dated additive note for C1N-04 after the last byte; no existing byte changes.
Refuses (exit 2) if the preconditions do not hold, e.g. if already applied.
"""
import sys

TAG = ' [reg-unrev: C1N-04] [UNREVIEWED \u2013 not eligible for release text].'
OLD_S1 = 'A related difficulty appeared in a different family studied by the project' + TAG
OLD_S2 = ('In a cubic lattice of tensor links, penalty terms intended to remove unwanted extra modes did not keep '
          'the simulated evolution on the required constraint surface, so those modes were not removed in that '
          'implementation' + TAG)
S3 = 'That too is a statement about one construction, not about lattices in general' + TAG
NEW_S1 = 'A related difficulty appeared in one construction from another family the project studied' + TAG
NEW_S2 = ('In that cubic lattice of tensor links, the penalised update rule does not keep every state on the '
          'constraint surface; the simulation actually run stayed on it because it started in a subspace the rule '
          'preserves' + TAG)

NOTE = '''
**Per-entry note, D3 r6 / D1: C1N-04 cross-provider verdicts and executed-run premise (task t1228-9fb17b, 2026-12-28; UNREVIEWED until this task's cross-provider review).** Additive; it changes no existing line and no Claim, Kind, Scope, Source, Status or Reviews / PRs cell; C1N-04 stays `UNREVIEWED`. **Recorded verdicts** (record t1228-9656a5, `data/lab/c1n04_xverify-t1228-9656a5/verdicts.csv`, as stated there, not re-adjudicated): C1N-04 cell MISSING-PREMISE; article line 71 sentence 1 CONFIRMED-WITH-CORRECTION, sentence 2 ERROR-FOUND, sentence 3 CONFIRMED. **Independently re-derived facts** (all AGREE; exact arithmetic, `research/track-d/D3-r6-c1n04fix-t1228-9fb17b/REPORT.md` §§3–4, `data/lab/d3_r6_c1n04fix-t1228-9fb17b/verdicts.csv`). (I1) **[DERIVATION]** (premises: `sim/c3_emergent_spin2.cpp:188–200, 202–235` executed as written): the transverse-traceless subspace along $z$ ($h_{xx}=-h_{yy}$, $h_{zz}=h_{yz}=h_{zx}=0$ for $h$ and $E$) is exactly invariant under `compute_acc` with velocity-Verlet, frozen end sites included, and C3's executed TEST C3-2 initial data lie in it, so that run stays on $\\Delta_iE_{ij}=0$. (I2) **[DERIVATION]** (same premises): the update rule does not preserve the surface for general data on it: for the exact profile $f_n=n^2/3-n/2$ on $N=12$ sites with $dt=1/20$, $h=\\mathrm{diag}(f,f,0)$, $E=0$ gives $\\Delta_zE_{zz}\\neq0$ at deep-interior sites after one step, sourced by the trace penalty; this is an existential counterexample, and not every non-constant $f$ leaves the surface. (I3) **[DERIVATION]** (premise: `sim/c3_emergent_spin2.cpp:55–98, 202–223`): on the $z$-axis, `build_lattice_dyn_matrix` has eigenvalues $s$ (twice, TT), $5s$ (twice, $yz$, $zx$), a mixed mode $\\tfrac{19}{3}s+O(s^2)$ and a mode tending to $12$, $s=\\tilde k_z^2$; so the two vector modes and the mixed mode stay gapless in that operator's spectrum, and the packet operator uses $10s$ on $yz$ and $zx$. (I4) **[DERIVATION]**, scoped to C3's unprojected penalised operator `build_lattice_dyn_matrix` with $\\lambda_{tr}=4$, $\\lambda_G=10$ (premise: its terms are SO(3)-equivariant in $\\tilde{\\mathbf k}$, checked from the code): $\\det(\\mu-D)=(\\mu-s)^2(\\mu-5s)^2(\\mu^2-(12+9s)\\mu+s(76-10s))$, $s=|\\tilde{\\mathbf k}|^2$, so the mixed mode is negative for $38/5<s\\le12$; C3 ran no 3D dynamics. **Missing premise:** the cell's negative-result sentence is to be read as a property of the update rule for general initial data on the surface (I2); it does not describe C3's executed run, which stayed on the surface (I1). Scope (N3): C3's implemented cubic tensor-link construction only; not lattice models in general, not gauge-projected constructions, not the foundational hypothesis.
'''

ART = 'publication/2026-12/POPULAR_SCIENCE_ARTICLE.md'
REG = 'publication/2026-12/CLAIMS_REGISTER.md'


def edit_article(root):
    p = root + '/' + ART
    with open(p, encoding='utf-8') as fh:
        lines = fh.read().split('\n')
    old = OLD_S1 + ' ' + OLD_S2 + ' ' + S3
    if lines[70] != old:
        print('article precondition failed: line 71 differs'); return 2
    lines[70] = NEW_S1 + ' ' + NEW_S2 + ' ' + S3
    with open(p, 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(lines))
    return 0


def edit_register(root):
    p = root + '/' + REG
    with open(p, encoding='utf-8') as fh:
        txt = fh.read()
    if 'Per-entry note, D3 r6' in txt or not txt.endswith('\n') or '\n#' in NOTE:
        print('register precondition failed'); return 2
    with open(p, 'a', encoding='utf-8') as fh:
        fh.write(NOTE)
    return 0


def revert(root):
    """Reconstruct the pre-edit article and register from an edited tree (used by reproduce.sh)."""
    p = root + '/' + ART
    with open(p, encoding='utf-8') as fh:
        lines = fh.read().split('\n')
    new = NEW_S1 + ' ' + NEW_S2 + ' ' + S3
    if lines[70] != new:
        print('revert precondition failed: article line 71'); return 2
    lines[70] = OLD_S1 + ' ' + OLD_S2 + ' ' + S3
    with open(p, 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(lines))
    p = root + '/' + REG
    with open(p, encoding='utf-8') as fh:
        txt = fh.read()
    if not txt.endswith(NOTE):
        print('revert precondition failed: register tail'); return 2
    with open(p, 'w', encoding='utf-8') as fh:
        fh.write(txt[:-len(NOTE)])
    return 0


def main():
    root = sys.argv[1]; which = sys.argv[2] if len(sys.argv) > 2 else 'both'
    if which == 'revert':
        return revert(root)
    rc = 0
    if which in ('article', 'both'):
        rc |= edit_article(root)
    if which in ('register', 'both'):
        rc |= edit_register(root)
    return rc


if __name__ == '__main__':
    sys.exit(main())
