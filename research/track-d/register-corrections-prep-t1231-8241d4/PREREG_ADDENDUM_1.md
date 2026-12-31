# PREREG addendum 1 — t1231-8241d4 (sealed after the FIRST parser run; disclosed)

**Timing.** Written after one run of `parse_sources.py` (first run, 2026-12-31 ~09:43Z), whose outputs were seen:
PC-01a, PC-04a, PC-08, L2V-CR:446 LIVE; PC-05a AMBIGUOUS (rule C5 FAIL); C1N-04 AMBIGUOUS; R24-L1424 NO-PROPOSAL; C1A-08 AMBIGUOUS (rule C2 FAIL).

**Change (tokenizer of rule C5 only).** The first run used an ad-hoc regex for "numeric token", which counted `1703.04016`
(an arXiv identifier) and `24` (from the entry id `B4K-24`) as new numeric tokens of PC-05a. The register's own number
extraction is `extract_tokens` in the committed `sim/lab/d1_register/check_register.py` (imported read-only, file unchanged),
and the task text names PC-05a's value-map entry as `2.2`. Rule C5 now uses that committed tokenizer. The criterion itself
("new numeric tokens must be within this package's value map, PC-05a: `2.2`") is unchanged, and the value map is unchanged.
With the committed tokenizer the new tokens are: PC-05a `['2.2']`, all other units `[]`.

**No other change.** In particular C1A-08 stays AMBIGUOUS under rule C2: two committed records give two different full
Claim-cell wordings (`data/lab/c1a_b1_xverify-t1229-41a940/proposed_corrections.csv` row 3 and
`data/lab/persistence_xverify-t1229-1943fd/verdicts.csv` target C1A08-REG `proposed_wording`). Choosing between them is
left to the later reviewed application step. The §4 derivation evaluates the scaling statements of both wordings.
Categories, controls, successor-check conditions and the Part B rule are unchanged.
