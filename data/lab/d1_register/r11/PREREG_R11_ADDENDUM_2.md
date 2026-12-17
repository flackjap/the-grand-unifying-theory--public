# D1 r11 / D2 r17 preregistration, addendum 2 (2026-12-17): A1 wording without numeric tokens

`PREREG_R11.md` and `PREREG_R11_ADDENDUM_1.md` stay frozen. This addendum only adds and relaxes nothing.

**Reason.** The first run of `sim/lab/d1_register/run_r11_a1_section_checkers.py` showed that the A1 sentence of
addendum 1 added two NT6 findings to the out-of-scope D2 r6 checker `check_section4_force_r6.py`. The locator digits
"200" and the second occurrence of "+0.040" were each read as an unregistered number. No checker was changed.
Instead the A1 sentence is reworded so that it adds no numeric token:

- "The +0.040% is a double rounding" → "That $X_3$ value is a double rounding";
- "(VERIFICATION.md:200 of task t1217-ccc35d)" → "(as noted by the cross-provider verification)". The exact locator
  VERIFICATION.md:200 stays in `docs/lab/D1_R11_REPORT.md`.

Consequential edits: the P1 required phrase in `value_map_r11.json` becomes "That $X_3$ value is a double rounding",
with the same content and the same strength. The NC13 expected text and the A1 strings of the two addendum-1 scripts
follow the new wording. The forbidden pattern and the second required phrase ("not a direct three-decimal rounding of
the underlying value") are unchanged. After the rewording, `check_section4_force_r6.py` has the same FAIL multiset
before and after addendum 1 (`section_checkers_a1.log`).

Timing (self-attested): written and hashed before the final runs of both control runners, `check_pass_r11.log` and
the make targets.
