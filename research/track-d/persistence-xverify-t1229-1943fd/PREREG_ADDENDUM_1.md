# Preregistration Addendum 1: Post-Inspection Semantic Redefinition of `TEXT-ABSENT` for Group C (`t1229-1943fd`)

- **Task ID:** `t1229-1943fd`
- **Status:** Post-inspection semantic redefinition (originally dated `2026-12-29T09:26Z`; wording corrected in Revision 1 on `2026-12-29` in response to cross-provider review finding F2).
- **Parent seal:** `PREREG.md` (`SHA-256: 0d8f725feb5e614dab562caf06e622865e6427f8ab547291478c115fc4377996`) is unchanged.
- **Scope of post-inspection semantic redefinition:** The four persistence token names (`DEFECT-PERSISTS`, `DEFECT-ADDRESSED`, `TEXT-ABSENT`, `UNDETERMINABLE`), the five faithfulness token names (`FAITHFUL`, `NEEDS-REWORDING`, `MISSING-PREMISE`, `ERROR-FOUND`, `STALE-OR-SUPERSEDED`), the 19-unit target set, the primary-evidence requirement, and all mechanical checker thresholds remain unchanged. **However, this addendum changes the sealed meaning of `TEXT-ABSENT` for Group C (`group == C`) after target inspection.**

## Reason and Redefinition (Group C Non-Propagation Case)

In `PREREG.md` §3.1, the sealed definition of `TEXT-ABSENT` was: *"Neither the earlier quoted sentence/row/cell nor a corresponding replacement exists in the current target file."*

Inspection of the six Group C targets (`C1A08-REG`, `C1A08-TR-S414`, `C1A08-TR-U4C24`, `C1A08-TR-S75`, `C1A08-TR-U728`, `C1A08-ART-L91S4`) showed that the five downstream manuscript passages **are present** in their respective files, yet **never contained** the defective `"and interaction integrals by $(1-\alpha_b)^{-1/2}$"` wording (which appears only in `CLAIMS_REGISTER.md:511`). Strictly speaking, **no sealed persistence token fit that case verbatim**: `DEFECT-PERSISTS` is false (no defect is present), `DEFECT-ADDRESSED` falsely implies the passage was previously defective and edited, `UNDETERMINABLE` is false (persistence of the defect is determinably negative), and the sealed `TEXT-ABSENT` meant the passage itself was absent.

Rather than inventing a fifth persistence token outside the sealed vocabulary, this post-inspection addendum **redefines `TEXT-ABSENT` for Group C only**:

1. For Group C (`group == C`), `TEXT-ABSENT` is redefined to mean: **the target passage is present in `target_file` at `current_locator`, and the defective C1A-08 scaling-integral wording is absent from it (never propagated)**.
2. For all Group C rows (including `TEXT-ABSENT` rows), `current_locator`, `quoted_text`, and `quoted_text_sha256` MUST remain non-empty and MUST pass verbatim byte-match and SHA-256 verification in `sim/lab/persistence_xverify-t1229-1943fd/check.py`.
3. For Groups A and B (`group in {A, B}`), `PREREG.md` §§3.1 and 4.1 remain unchanged: `TEXT-ABSENT` keeps its sealed meaning (neither the prior quoted passage nor a corresponding replacement exists in `target_file`, with `current_locator == ABSENT` and empty `quoted_text`).
