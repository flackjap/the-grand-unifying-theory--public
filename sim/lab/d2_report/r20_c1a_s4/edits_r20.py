"""D2 r20 + D1 r14 edit table (single source for apply_r20.py, check_r20.py and run_r20_controls.py).

Each report edit: (finding id, pinned line, old fragment, new fragment, required qualifiers, primary sources,
disposition). The old fragment must occur exactly once on that pinned line of the unedited report.
Primary sources: (path, first line, last line); every numeral of the corrected line must occur in them or in the
pinned line itself (check_r20.py). Register locators are pinned (pre-edit) line numbers.
"""

REPORT = "publication/2026-12/TECHNICAL_REPORT.md"
REGISTER = "publication/2026-12/CLAIMS_REGISTER.md"
PIN_REPORT = "f04f799c49173c546cf177fb5514ee08262f5985616b4e444fc9c5b4d98ffea3"
PIN_REGISTER = "4ffb4b113e814215dc0c94251d7fe696863a30d13f68d1af7ad81109a68ef376"

AU = "research/track-c/C1-virial-identity/AUDIT.md"
NM = "research/track-c/C1-novelty-matrix/NOVELTY_MATRIX.md"
CR = REGISTER
RF = "publication/2026-12/REFERENCES.md"
RV = "docs/research/review-records/t1129-f80d09/r2-antigravity-inv62.json"
NS = "data/lab/c1_virial/nonsolution_controls.csv"
B6V = "research/track-b/B6-derived-vs-assumed/xverify/VERIFICATION.md"
AXV = "research/track-d/D2-s4c1a-xverify-t1219-0062fc/VERIFICATION.md"

AM = "ACCEPTED-MODIFIED"
AA = "ACCEPTED-APPLIED"

FLOOR_REVIEW = ("the cross-provider review record t1129-f80d09 r2 (finding F-R2-4, a suggestion) attributes it to "
                "one-sided boundary-derivative round-off in the flux extraction, as the register's r2 map note of "
                "C1A-04 records without changing the entry")

EDITS = [
    ("Q050", 488,
     r"P3 ($m_\sigma=0$), P4 (stationarity, $\psi\propto e^{-i\omega t}$, $\sigma$ static), P5 (P5a exponential "
     r"fall-off of $\hat\psi$;",
     r"P3 ($m_\sigma=0$; the audit's premise table writes $V(\sigma)\equiv0$, no $\sigma$ potential), P4 "
     r"(stationarity, $\psi\propto e^{-i\omega t}$, $\sigma$ static), P5 (sufficient fall-off: P5a "
     r"$\lvert\hat\psi\rvert+\lvert\nabla\hat\psi\rvert=O(e^{-\kappa' r})$ for some $\kappa'>0$;",
     (r"\lvert\nabla\hat\psi\rvert", r"V(\sigma)\equiv0"),
     ((CR, 455, 455), (AU, 92, 114)), AM),
    ("Q006", 489,
     r"- **[DERIVATION]** $\sigma_0$ normalization caveat: the historical relation $4\pi K_\sigma C_\sigma="
     r"\sigma_0\,\partial E/\partial\sigma_0=E$ holds only for $\sigma_0=1$; in general the identity reads "
     r"$4\pi K_\sigma C_\sigma\sigma_0=E$.",
     r"- **[DERIVATION]** $\sigma_0$ normalization caveat: in general (premises of C1A-01, no derivative needed) the "
     r"identity reads $4\pi K_\sigma C_\sigma\sigma_0=E$. The historical relation $4\pi K_\sigma C_\sigma="
     r"\sigma_0\,\partial E/\partial\sigma_0=E$ additionally needs, for its derivative, a branch of solutions "
     r"differentiable in $(\omega,\sigma_0)$ on which $\sigma_0$ varies with finite energy, with $\partial E/"
     r"\partial\sigma_0$ taken at fixed charge $Q$ (the audit's premises at `AUDIT.md:356` and `:370`, not stated in "
     r"the C1A-15 cell; the massive-$\sigma$ control supplies no such branch); on such a branch "
     r"$\partial E/\partial\sigma_0|_Q=4\pi K_\sigma C_\sigma$, so its first equality holds only for $\sigma_0=1$, "
     r"provided $E\ne0$.",
     ("at fixed charge $Q$", "differentiable in $(\\omega,\\sigma_0)$", "provided $E\\ne0$",
      "not stated in the C1A-15 cell"),
     ((CR, 469, 469), (AU, 356, 378)), AM),
    ("Q070", 490,
     r"which is imposed, not derived, and which no register entry of C1A-01 … C1A-33 states. [unreg: U4C-1]",
     r"which is imposed, not derived; C1A-01 states only the identity, and the identification is registered "
     r"separately as C1A-34 (status UNREVIEWED). [reg: C1A-34; MODEL_ASSUMPTION; UNREVIEWED]",
     ("registered separately as C1A-34", "[reg: C1A-34; MODEL_ASSUMPTION; UNREVIEWED]"),
     ((CR, 488, 488), (CR, 1097, 1097)), AM),
    ("Q069", 497,
     r"so the instantaneous identity does not hold for arbitrary non-stationary data.",
     r"so the cutoff-free moment form of the identity is ill-defined (`AUDIT.md:581`) and the stationary proof does "
     r"not extend to non-stationary data, although that divergence alone does not show the identity fails. "
     r"Separately, the audit t1219-0062fc gives an initial-data argument "
     r"(`research/track-d/D2-s4c1a-xverify-t1219-0062fc/VERIFICATION.md:55`): keeping the instantaneous fields of "
     r"stationary data and adding a smooth, nonzero, compactly supported velocity to the initially static $\sigma$ "
     r"raises the canonical kinetic energy while $\sigma_\infty$ and $C$ are unchanged, so the instantaneous "
     r"identity cannot hold for both data sets and does not hold for arbitrary non-stationary data; for a fixed ball "
     r"a finite-radius tensor virial identity holds without stationarity, and whether a time-averaged identity holds "
     r"is open (C1A-20).",
     ("ill-defined", "alone does not show", "initial-data argument", "compactly supported velocity",
      "does not hold for arbitrary non-stationary data", "finite-radius tensor virial identity"),
     ((CR, 470, 470), (AU, 572, 590), (AXV, 19, 19), (AXV, 55, 55)), AM),
    ("Q002", 502,
     r"the last refinement, 0.02 → 0.01, does not show a factor 16, and the deviations there are consistent with an "
     r"undiagnosed floor of a few 1e-12.",
     r"the last refinement, 0.02 → 0.01, does not consistently show a factor 16 (per-frequency ratios at "
     r"`research/track-c/C1-virial-identity/AUDIT.md:678–688`), and the deviations there are consistent with a floor of a few 1e-12 that "
     r"the audit artifact did not diagnose; " + FLOOR_REVIEW + ".",
     ("does not consistently show", "AUDIT.md:678–688", "did not diagnose", "F-R2-4",
      "without changing the entry"),
     ((CR, 458, 458), (CR, 844, 844), (AU, 686, 693)), AM),
    ("Q004", 508,
     r"What does discriminate, in every case tested on the listed trial families: the separate residuals $V_1$ and "
     r"$V_2$ (C1A-05).",
     r"What does discriminate, in every case tested on the listed trial families: the separate residuals read "
     r"jointly ($V_1$, $V_2$, the Gauss and $\phi$-multiplication residuals and the pointwise field-equation "
     r"residuals; C1A-05, `AUDIT.md:568`), not $V_1$ alone, which is at rounding level ($\le1.2\times10^{-16}$ in "
     r"magnitude) for the b1 and b3 trials.",
     ("read jointly", "not $V_1$ alone", "b1 and b3"),
     ((CR, 459, 459), (AU, 505, 570), (NS, 2, 31)), AM),
    ("Q033", 509,
     r"so the historical printed `1.000000` is an implementation and consistency check that cannot fail for a "
     r"correctly coded, accurately integrated decaying solution;",
     r"so, for a well-tuned decaying trajectory, the historical printed `1.000000` equals 1 only up to "
     r"discretisation error, the residual $f$-surface terms at the end radius and coding errors, which these exact "
     r"identities do not bound by themselves, and it prints as `1.000000` only while the absolute value of their "
     r"combined deviation lies strictly inside the six-decimal rounding margin; it is an implementation and "
     r"consistency check that cannot fail for a correctly coded, accurately integrated decaying solution;",
     ("only up to discretisation error", "do not bound by themselves",
      "combined deviation lies strictly inside"),
     ((CR, 460, 460), (AU, 706, 748)), AM),
    ("Q016", 529,
     r"the D1 reference record lists those equations as not retrieved by D1, so the locator rests on the matrix "
     r"author's retrieval.",
     r"the reference record lists those equations as not retrieved by D1 but records a later content check "
     r"(C2 r1, 2026-12-12) that read Eqs. (1)–(12) from the arXiv TeX source, with equation numbers inferred from "
     r"the TeX, so the locator rests on the matrix author's and the C2 r1 retrievals, not on a D1 retrieval.",
     ("C2 r1", "equation numbers inferred from the TeX", "not on a D1 retrieval"),
     ((RF, 13, 13), (NM, 377, 377), (NM, 439, 439)), AM),
    ("Q058", 538,
     r"| `IMPOSED` | [unreg: U4C-2] [unreg: U4C-1] |",
     r"| `IMPOSED` | [unreg: U4C-2] [reg: C1A-34; MODEL_ASSUMPTION; UNREVIEWED] |",
     ("[reg: C1A-34; MODEL_ASSUMPTION; UNREVIEWED]",),
     ((CR, 488, 488),), AM),
    ("Q036", 543,
     r"Newton iteration on the radial equations; the residual floor at $h=0.01$ is not diagnosed (C1A-04).",
     r"Newton iteration on the radial equations; the residual floor at $h=0.01$ is not diagnosed in the audit "
     r"artifact (C1A-04); " + FLOOR_REVIEW + ".",
     ("not diagnosed in the audit artifact", "F-R2-4"),
     ((CR, 458, 458), (CR, 844, 844), (AU, 785, 785)), AM),
    ("Q043", 545,
     r"| `IMPOSED` | [unreg: U4C-2] [unreg: U4C-1] |",
     r"| `IMPOSED` | [unreg: U4C-2] [reg: C1A-34; MODEL_ASSUMPTION; UNREVIEWED] |",
     ("[reg: C1A-34; MODEL_ASSUMPTION; UNREVIEWED]",),
     ((CR, 488, 488),), AM),
    ("Q079", 557,
     r"Limitation: every numerical statement above is on the spherical branch (one frequency for the "
     r"massive-$\sigma$ control), in double precision, with an undiagnosed residual floor;",
     r"Limitation: every numerical statement above is spherical and in double precision; the solved statements are "
     r"on the spherical branch (one frequency for the massive-$\sigma$ control), while the trial-family statements "
     r"(b1–b5) use spherical off-shell trial profiles that are not solutions; the solved-branch deviations at "
     r"$h=0.01$ are consistent with a floor of a few 1e-12 that the audit artifact did not diagnose (" + FLOOR_REVIEW + ");",
     ("off-shell trial profiles", "consistent with a floor", "did not diagnose", "F-R2-4"),
     ((CR, 458, 459), (CR, 844, 844), (AU, 505, 530), (AU, 686, 693)), AM),
    ("Q032", 564,
     r"Proposed for a later D1 task: add it as a MODEL_ASSUMPTION entry.",
     r"Since registered (D1 r6) as C1A-34, MODEL_ASSUMPTION, status UNREVIEWED; this row is kept as the D2 r4 "
     r"record.",
     ("registered (D1 r6) as C1A-34",),
     ((CR, 488, 488), (CR, 1083, 1083)), AM),
    ("Q065", 565,
     r"`research/track-c/C1-virial-identity/AUDIT.md:92–114`, `:700–702`, `:806`;",
     r"`research/track-c/C1-virial-identity/AUDIT.md:92–114`, `:505–570` (off-shell trial families), "
     r"`:686–702`, `:780–789` (solver and register layers), `:806`; review record "
     r"`docs/research/review-records/t1129-f80d09/r2-antigravity-inv62.json` finding F-R2-4 (floor attribution, "
     r"r2 map note of C1A-04);",
     (":505–570", ":780–789", "F-R2-4"),
     ((AU, 505, 570), (AU, 686, 702), (AU, 780, 789), (RV, 90, 100)), AM),
    ("Q026", 567,
     r"`research/track-c/C1-novelty-matrix/NOVELTY_MATRIX.md:377`, `:441`;",
     r"`research/track-c/C1-novelty-matrix/NOVELTY_MATRIX.md:377`, `:439`;",
     (r"NOVELTY_MATRIX.md:377`, `:439`",),
     ((NM, 377, 377), (NM, 439, 439)), AA),
    ("Q057", 576,
     r"Fixed: §4.10 states the identity without $M_g$ and adds the identification as a separate MODEL_ASSUMPTION "
     r"(U4C-1).",
     r"Fixed: §4.10 states the identity without $M_g$ and adds the identification as a separate MODEL_ASSUMPTION "
     r"(U4C-1 at the time; since registered by D1 r6 as C1A-34, MODEL_ASSUMPTION, status UNREVIEWED, and the "
     r"register's r6 note on C1A-01 says that C1A-01 states only the identity).",
     ("C1A-34", "states only the identity"),
     ((CR, 488, 488), (CR, 1083, 1083), (CR, 1097, 1097)), AM),
    ("Q062", 578,
     r'Fixed: §4.13 says "in every case tested on the listed trial families".',
     r'Fixed: §4.13 says "in every case tested on the listed trial families". D2 r20: on b5 both $V_1$ and $V_2$ '
     r"are nonzero; across all listed families the discriminating statement holds for the residuals read jointly "
     r"(`AUDIT.md:568`), since $V_1$ alone is at rounding level for the b1 and b3 trials.",
     ("read jointly", "b1 and b3"),
     ((AU, 505, 570), (NS, 2, 31)), AM),
    ("Q029", 709,
     r"yet the ratio equals 1 to rounding while the virial residual $V_1$ is far from zero.",
     r"yet the ratio equals 1 to rounding while the virial residual $V_1$ is far from zero (the b5 values of $V_1$, "
     r"from below one percent to over a fifth in magnitude, are tabulated at "
     r"`research/track-c/C1-virial-identity/AUDIT.md:532–543`), whereas on the solved branch the separate "
     r"residuals are below 4e-12 (C1A-03).",
     ("AUDIT.md:532–543", "4e-12", "C1A-03"),
     ((CR, 457, 459), (REPORT, 507, 507), (AU, 532, 543)), AM),
    ("Q023", 710,
     r"For a correctly coded, accurately integrated decaying solution the printed `1.000000` cannot fail;",
     r"For a correctly coded, accurately integrated decaying solution the printed `1.000000` cannot fail, provided "
     r"the absolute value of the combined deviation from discretisation error and the residual $f$-surface terms at "
     r"the end radius lies strictly inside the six-decimal rounding margin (two contributions each inside that "
     r"margin can sum to one outside it);",
     ("provided", "combined deviation", "strictly inside the six-decimal rounding margin", "$f$-surface terms"),
     ((CR, 460, 460), (AU, 706, 748)), AM),
    ("Q012", 727,
     r"Consequence, with premises B6-01 … B6-04 and B6-07: within M-FLS only the scalar-sector force is "
     r"model-internal (§4.1), so no tensor-sector or GR-like result in the historical reports counts as derived "
     r"from M-FLS.",
     r"Consequence, with premises B6-01 … B6-04 and B6-07 and the positive scalar-sector support of B6-05 and "
     r"B6-06 (§4.1): among the historical results examined by B6, only the scalar-sector force is model-internal "
     r"within M-FLS, so none of the examined tensor-sector or GR-like results (post-Newtonian, light-bending, "
     r"Shapiro, perihelion and rotation results) counts as derived from M-FLS.",
     ("B6-05 and B6-06", "examined by B6", "examined tensor-sector"),
     ((CR, 489, 495), (CR, 1326, 1332), (B6V, 13, 19)), AM),
]

TASK_UNITS_DECLARED = (488, 489, 490, 497, 502, 508, 509, 529, 538, 543, 545, 557, 564, 565, 567, 576, 578,
                       709, 710, 727)

FORBIDDEN = ["no register entry of C1A-01 … C1A-33 states"]  # per-line old-text absence: check_r20.py

HEADER_AFTER_LINE = 16  # insert after pinned line 16 (the D2 r19 header line)
HEADER_LINE = (
    "> **D2 r20 with D1 r14 corrections (lab task D2 r20 with D1 r14, 2026-12-19; author: Claude, research-author "
    "role), correction only, no status change, UNREVIEWED.** After an independent primary-source re-check of the 20 "
    "non-FAITHFUL findings of the cross-provider text audit t1219-0062fc (a text audit of report sections, not a "
    "review of register entries), 20 units of the C1a part of Section 4 (§§4.10–4.13, §§4.16–4.20) and of §§7.5–7.6 "
    "are corrected: the C1A-15 derivative now states its fixed-charge, differentiable-branch and $E\\ne0$ premises, "
    "the C1A-16 unit restores the audit's separate initial-data argument, the §4.18 limitation separates the solved "
    "branch from the off-shell trial families, the apparent convergence floor carries the review record's "
    "attribution, the stale U4C-1 pointers name the registered C1A-34 (UNREVIEWED), and "
    "the remaining qualifications follow the register cells and notes. No other report unit is changed; same-class "
    "phrases elsewhere are deferred. See `docs/lab/D2_R20_REPORT.md`."
)

R14_NOTE_ANCHOR = ("## D1 r13 revision note (task D1 r13 with D2 r19, 2026-12-18; author: Claude, research-author "
                   "role; UNREVIEWED)")
R14_NOTE = """## D1 r14 revision note (task D1 r14 with D2 r20, 2026-12-19; author: Claude, research-author role; UNREVIEWED)

**What r14 records.** The cross-provider audit t1219-0062fc (`data/lab/d2_s4c1a_xverify_t1219-0062fc/`) is a text audit of technical-report §§4.10–4.20 and §§7.5–7.7, not an exact-revision review of register entries, and it promotes no entry. Its 20 non-FAITHFUL unit findings were re-checked against this register's cells and notes and the primary artifacts and applied to the report only (`docs/lab/D2_R20_REPORT.md`). As dated, attributed notes (audit t1219-0062fc, 2026-12-19; recorded by D1 r14, not adopted as review dispositions): the audit's per-entry derivation decisions were C1A-01, C1A-02, C1A-14 and C1A-16 PREMISES-SUFFICIENT; C1A-15 MISSING-PREMISE (the derivative $\\partial E/\\partial\\sigma_0$ needs fixed charge $Q$ and a branch differentiable in $(\\omega,\\sigma_0)$ on which $\\sigma_0$ varies with finite energy, `research/track-c/C1-virial-identity/AUDIT.md:356`, `:370`; the "only for $\\sigma_0=1$" also needs $E\\ne0$); C1A-26 MISSING-PREMISE; C1A-27 UNDECIDED. On C1A-16 (no cell change here): the cell's conclusion "does not hold for arbitrary non-stationary data" is not established by the divergence argument of its cited source, which shows only that the cutoff-free moment statement is ill-defined and leaves time-dependent configurations open (`AUDIT.md:580–587`); the audit's PREMISES-SUFFICIENT decision rests on a separate initial-data argument (adding a smooth, nonzero, compactly supported velocity to initially static $\\sigma$ at fixed instantaneous fields raises the energy at unchanged $\\sigma_\\infty$ and $C$; `research/track-d/D2-s4c1a-xverify-t1219-0062fc/VERIFICATION.md:55`), which the cell's Source column does not cite. Whether to add that source is a deferred register-level follow-up.

**They change no claim cell and no status.** No entry is added or deleted, and no Claim, Kind, Scope, Source, Status or Reviews / PRs cell and no per-entry note changes; this revision note is the only register change. `sim/lab/d2_report/r20_c1a_s4/check_r20.py` reconstructs the pinned register from the edited one exactly.

"""


def apply_report(text):
    lines = text.split("\n")
    for fid, n, old, new, *_ in EDITS:
        assert lines[n - 1].count(old) == 1, f"{fid}: fragment not unique on pinned line {n}: {old[:60]!r}"
        lines[n - 1] = lines[n - 1].replace(old, new)
    lines.insert(HEADER_AFTER_LINE, HEADER_LINE)
    return "\n".join(lines)


def apply_register(text):
    assert text.count(R14_NOTE_ANCHOR) == 1, "r13 anchor not unique"
    return text.replace(R14_NOTE_ANCHOR, R14_NOTE + R14_NOTE_ANCHOR)


def reverse_report(text):
    lines = text.split("\n")
    assert lines[HEADER_AFTER_LINE] == HEADER_LINE, "header record line missing or moved"
    del lines[HEADER_AFTER_LINE]
    for fid, n, old, new, *_ in reversed(EDITS):
        assert lines[n - 1].count(new) == 1, f"{fid}: applied fragment not found once on pinned line {n}"
        lines[n - 1] = lines[n - 1].replace(new, old)
    return "\n".join(lines)


def reverse_register(text):
    assert text.count(R14_NOTE + R14_NOTE_ANCHOR) == 1, "r14 revision note missing, altered or moved"
    return text.replace(R14_NOTE + R14_NOTE_ANCHOR, R14_NOTE_ANCHOR)
