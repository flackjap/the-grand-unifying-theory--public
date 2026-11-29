# Claims register (PROVISIONAL)

Each entry: **ID** · claim (exact wording used in the article or report) · **kind** (ESTABLISHED / MODEL_ASSUMPTION / DERIVATION / CONDITIONAL_CONSTRUCTION / NUMERICAL_OBSERVATION / HYPOTHESIS / OPEN_QUESTION) · **scope** (N3 sentence: class, assumptions, regime) · **source** (repository path + line, or a verified reference) · **review status** (UNREVIEWED → REVIEWED-SAME-PROVIDER → REVIEWED-CROSS-PROVIDER; plus `CONTESTED` / `RETRACTED`) · **reviewers and PRs**.

Rules:
- Entries are added and changed only through lab PRs with an independent review. Withdrawn claims are marked `RETRACTED` with a reason and are never deleted.
- An article claim needs at least `REVIEWED-SAME-PROVIDER`. A *headline* claim (abstract, title, conclusions) needs `REVIEWED-CROSS-PROVIDER`.
- Negative results are registered with the same care as positive ones.

| ID | Claim | Kind | Scope | Source | Status | Reviews / PRs |
|---|---|---|---|---|---|---|
| — | *(entries are added by lab tasks D1/D2; none are pre-seeded, so nothing escapes review)* | | | | | |
