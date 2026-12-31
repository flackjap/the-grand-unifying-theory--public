# PREREG addendum 1 — register supersession check (task t1231-5a12d9)

*Dated 2026-12-31, after the first pipeline run and before the second. Sealed in `PREREG_ADDENDUM_1.sha256.txt`.* It adds one rule. It changes no status category, no control, and no part of the sealed PREREG.

**Why.** The first run gave VERIFIED-AGAINST-SOURCE for 10 OD-016 report lines. On reading the register afterwards, the author found that its dated r23 notes (`publication/2026-12/CLAIMS_REGISTER.md:1516–1528`) quote the r22 clauses "Finite-grid algebraic-error certificates exist for five cells only" and "including the three MODERATE uncertified cells (…)" and state that they "are superseded by Q23: seven certified cells". The OD-016 wordings (`edits.py` `STD_TR`) contain the report versions of these clauses. The sealed PREREG §6 compares only claim IDs and `[reg: …]` tags, so it cannot detect a wording that the register has explicitly superseded. This addendum adds that comparison. It can only move a unit **out** of the applicable set, never into it.

**Rule S (supersession).**
1. Register lines considered: every line of the current register that contains `superseded by`.
2. On each such line, take every double-quoted span `"…"` that ends before the first occurrence of `superseded by` on that line. Split each span at `...` or `…`. Keep fragments of at least 20 characters after stripping whitespace.
3. Normalisation, applied to fragments and unit strings alike: delete every backtick character.
4. A unit **conflicts** if, for some fragment, the fragment occurs more often in the normalised new string than in the normalised old string. That is, the edit would introduce or add a superseded clause.
5. A conflicting unit gets CONFLICT-WITH-REGISTER, at the same precedence as the sealed register conflicts (PREREG §6). The evidence records the register line and the fragment. It is left out of the applicable set.

The result is reported as found. The superseded wording is not repaired, and no replacement wording is composed (TASK assumption 2).
