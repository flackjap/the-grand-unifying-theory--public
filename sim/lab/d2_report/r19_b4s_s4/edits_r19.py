"""D2 r19 + D1 r13 edit table (single source for apply_r19.py, check_r19.py and run_r19_controls.py).

Each report edit: (id, pinned line number, old fragment, new fragment, required qualifiers, primary sources).
The old fragment must occur exactly once on that pinned line of the unedited report (SHA-256 81a2d0cf...).
Primary sources: (path, first line, last line); every numeral of the edited line must occur in them (check_r19.py).
"""

REPORT = "publication/2026-12/TECHNICAL_REPORT.md"
REGISTER = "publication/2026-12/CLAIMS_REGISTER.md"
PIN_REPORT = "81a2d0cf3c8747f4eb0abd231871c17c667718b834b2f20809d1204ce55da61e"
PIN_REGISTER = "6fc704c79cd4b6de85b94e80841e40461bad432ccb04592bfa1e1a489c69df7f"

# Revision 3 (review R19-R2-02): back to the task's six audited units; the §3.3 X3 edit (pinned line 74) is removed
# and deferred (X3_DEFERRED below). check_r19.py checks these lines against its own fixed TASK_UNITS set.
ALLOWED_LINES = (123, 124, 126, 129, 208, 387)

CR = REGISTER
AU = "research/track-b/B4k-krein-index/B4S_CONSISTENCY_AUDIT.md"
B4S = "research/track-b/B4s-linear-spectral/REPORT.md"
S3C = "research/track-b/B4k-krein-index/REPORT_STEP3C.md"

EDITS = [
    ("G-35", 123,
     "both maxima are real eigenvalues in the $l=0$ phase-mode zero cluster, and the margins",
     "both maxima were returned by `dgeev` with zero imaginary part and lie in the $l=0$ phase-mode zero cluster, "
     "but \"real\" is uncertified solver output on unstored matrices at (0.30,0.1,60) and (0.30,0.05,40) "
     "(r3 audit caveat: step 3b later certified a unique positive real eigenvalue of the (0.30,0.1,60) re-export, "
     "and step 3c brackets that root on the matching re-export between 5.323091e-08 and 5.432230e-08 (B4K-30), "
     "but the identity of the re-export with the unstored original matrix, and so the magnitude of the "
     "corresponding original eigenvalue, remain unestablished (B4K-33, §3.16); at three bracketed re-exports "
     "`dgeev`'s split type is certified wrong); the margins",
     ("uncertified", "unstored matrices", "step 3c brackets that root on the matching re-export",
      "unstored original matrix", "remain unestablished"),
     ((CR, 546, 546), (CR, 933, 933), (CR, 626, 626), (CR, 629, 629), (CR, 1346, 1346), (S3C, 12, 15),
      (AU, 141, 141), (AU, 192, 192), (AU, 233, 233), (AU, 275, 276))),
    ("G-36", 124,
     "The binding verdicts are not bit-reproducible: on a rerun individual verdicts may move between INCONCLUSIVE "
     "and NO RESOLVED GROWING MODE, so they carry no information beyond \"no resolved growth was found at "
     "rounding-level precision\".",
     "The rounding-level values that drive the strict refinement reading of the binding verdicts are not "
     "bit-reproducible across execution contexts (B4k corroborates this), while the documented pinned rerun left "
     "every verdict flag identical. That a rerun could move an individual verdict between INCONCLUSIVE and NO "
     "RESOLVED GROWING MODE is a hypothesis, not an observation, and \"no resolved growth was found at "
     "rounding-level precision\" rests on threshold comparisons and is not an error bound (r3 audit caveat).",
     ("is a hypothesis", "not an error bound", "left every verdict flag identical"),
     ((CR, 556, 556), (CR, 935, 935), (AU, 142, 142), (AU, 232, 232), (AU, 279, 280), (B4S, 348, 348))),
    ("G-38", 126,
     "$K_0$ has exactly one eigenvalue below −1e-8 at all 16 $l=0$ verdict settings (most negative eigenvalue "
     "between −0.1749314 and −0.04686320); D6 does not apply to $l=0$, so the $l=0$ result rests on the "
     "non-symmetric eigensolver.",
     "In the archived `dsyev` output on unstored matrices, $K_0$ has exactly one eigenvalue below −1e-8 at all 16 "
     "$l=0$ verdict settings (most negative eigenvalue between −0.1749314 and −0.04686320); the count is exact for "
     "the 13 B4k re-exports, and at (0.474,0.1,60) `dsyev` returns the wrong near-kernel sign on the re-export "
     "(r3 audit caveat). D6 does not apply to $l=0$. Within B4s the $l=0$ result rested on the non-symmetric "
     "eigensolver; that clause is superseded for the certified exact target matrices by B4k (§3.15).",
     ("archived `dsyev` output", "unstored matrices", "superseded", "wrong near-kernel sign"),
     ((CR, 547, 547), (CR, 934, 934), (AU, 143, 143), (AU, 193, 193), (AU, 270, 272))),
    ("G-41", 129,
     "In the continuum, $\\langle\\Phi,\\Phi+GX_1^\\infty\\rangle=dQ/d\\omega\\rvert_{\\sigma(\\infty)=1}$ is only a "
     "formal projection, and no continuum Jordan-chain length or multiplicity statement follows.",
     "In B4s's $L^2$ (D5a) continuum calculation, $\\langle\\Phi,\\Phi+GX_1^\\infty\\rangle=dQ/d\\omega"
     "\\rvert_{\\sigma(\\infty)=1}$ is only a formal projection, and no continuum Jordan-chain length or multiplicity "
     "statement follows from it. B4k step 4 replaces the formal projection by an exact form value "
     "$S^\\infty=dQ/d\\omega\\rvert_{\\sigma(\\infty)=1}$ in $\\mathbf X$, conditional on the assumed (A1)–(A3) "
     "(r4 note; B4K-25, §3.17); the withdrawn $L^2$ multiplicity statement stays withdrawn (B4S-33).",
     ("In B4s's $L^2$ (D5a)", "(A1)–(A3)", "conditional on the assumed"),
     ((CR, 550, 550), (CR, 964, 964), (CR, 621, 621), (CR, 575, 575))),
    ("G-62", 208,
     "$K_0$ exactly one eigenvalue below −1e-8 at 16 settings.",
     "archived `dsyev` output on unstored matrices gives $K_0$ exactly one eigenvalue below −1e-8 at 16 settings.",
     ("archived `dsyev` output",),
     ((CR, 547, 547), (CR, 934, 934), (AU, 143, 143), (AU, 178, 178), (AU, 234, 234))),
    ("G-62", 208,
     "| consistent; scope: a statement about computed smallest eigenvalues of finite matrices,",
     "| consistent on the archived solver output; scope: a statement about computed smallest eigenvalues of finite "
     "matrices; r3 audit caveat: the $K_0$ count is exact for the B4k re-exports, and at (0.474,0.1,60) `dsyev` "
     "returns the wrong near-kernel sign on the re-export;",
     ("r3 audit caveat",),
     ((CR, 547, 547), (CR, 934, 934), (AU, 143, 143), (AU, 178, 178), (AU, 234, 234))),
    ("G-07", 387,
     "- **[NUMERICAL_OBSERVATION]** All B6c values behind B6C-12",
     "- **[MODEL_ASSUMPTION]** All B6c values behind B6C-12",
     ("- **[MODEL_ASSUMPTION]** All B6c values",),
     ((CR, 647, 647),)),
]

# Revision 3 (review R19-R2-02): the revision-0/1/2 same-class §3.3 X3 correction, NOT applied (outside the task's
# six-unit boundary). Kept verbatim for the follow-up and for controls C07/C22, which must be rejected.
X3_DEFERRED = (
    "X3-74", 74,
     "$K_0$ has exactly one eigenvalue below $-10^{-8}$, so the $l=0$ result rests on the non-symmetric eigensolver.",
     "in the archived `dsyev` output on unstored matrices $K_0$ has exactly one eigenvalue below $-10^{-8}$ (exact "
     "for the B4k re-exports); within B4s the $l=0$ result rested on the non-symmetric eigensolver, a clause "
     "superseded for the certified exact target matrices by B4k (§3.15).",
     ("archived `dsyev` output", "superseded"),
     ((CR, 543, 543), (CR, 547, 547), (CR, 934, 934), (AU, 143, 143), (AU, 166, 166)))
X3_PINNED_LINE = 74

# Revision-0 G-35 parenthetical, superseded in revision 1 (review finding R19-01; PREREG_R19_REV1.md B).
R0_G35 = ("step 3b later certified a unique positive real eigenvalue of the (0.30,0.1,60) re-export, "
          "while its identity with the archived matrix and the magnitude stay open;")
R1_G35 = ("step 3b later certified a unique positive real eigenvalue of the (0.30,0.1,60) re-export, "
          "and step 3c brackets that root on the matching re-export between 5.323091e-08 and 5.432230e-08 (B4K-30), "
          "but the identity of the re-export with the unstored original matrix, and so the magnitude of the "
          "corresponding original eigenvalue, remain unestablished (B4K-33, §3.16);")

# Old fragments that must be absent after editing (each is long enough to be unique to its line).
FORBIDDEN = [e[2] for e in EDITS if e[0] not in ("G-62",)] + [
    "32 settings; $K_0$ exactly one eigenvalue below −1e-8 at 16 settings.",
    "| consistent; scope: a statement about computed smallest eigenvalues of finite matrices, with",
    R0_G35,
]

HEADER_AFTER_LINE = 15  # insert after pinned line 15 (the D2 r18 header line)
HEADER_LINE = (
    "> **D2 r19 with D1 r13 corrections (lab task D2 r19 with D1 r13, 2026-12-18; author: Claude, research-author "
    "role), correction only, no status change, UNREVIEWED.** The B4s lines of §3.6 (B4S-04, B4S-14, the $l=0$ part "
    "of B4S-05, B4S-08) and the §3.12 row U-A5 are corrected, after an independent primary-source re-check of the "
    "findings of the cross-provider text audit t1218-812684, to the register's r3 audit caveats (B4S-04, B4S-05, "
    "B4S-14) and r4 note (B4S-08); the §4.3 B6D-19 line now carries the label of its register Kind, "
    "MODEL_ASSUMPTION (audit t1218-51f576). No other report unit is changed; a same-class §3.3 X3 ($l=0$) "
    "qualification is deferred as a separately authorized follow-up. Dispositions and before/after table: "
    "`docs/lab/D2_R19_REPORT.md`. "
    "These corrections are UNREVIEWED until the review of this task."
)

R13_NOTE_ANCHOR = ("## D1 r12 revision note (task D1 r12 with D2 r18, 2026-12-18; author: Claude, research-author "
                   "role; UNREVIEWED)")
R13_NOTE = """## D1 r13 revision note (task D1 r13 with D2 r19, 2026-12-18; author: Claude, research-author role; UNREVIEWED)

**What r13 records.** The cross-provider audits t1218-812684 (`research/track-d/D2-s3b1b2b4s-xverify-t1218-812684/VERIFICATION.md`) and t1218-51f576 (`research/track-d/D2-s4force-xverify-t1218-51f576/VERIFICATION.md`) are text audits of technical-report sections, not reviews of register entries. Their six findings were re-checked against this register's r3 notes on B4S-04, B4S-05 and B4S-14, its r4 note on B4S-08 and the B6D-19 entry, and were applied to the technical report only (task D2 r19): §3.6, the §3.12 row U-A5 and the §4.3 B6D-19 line. The same-class §3.3 X3 row is not changed; it is a deferred follow-up.

**They change no claim cell and no status.** No entry is added or deleted, and no Claim, Kind, Scope, Source, Status or Reviews / PRs cell and no per-entry note changes; this revision note is the only register change. The r2 claim cells of B4S-04, B4S-05 and B4S-14 stay as written and remain governed by their r3 notes, and B4S-08 by its r4 note. `sim/lab/d2_report/r19_b4s_s4/check_r19.py` compares all 297 statuses with the pre-edit register. This note and the D2 r19 corrections are UNREVIEWED until the review of this task. Before/after and dispositions: `docs/lab/D2_R19_REPORT.md`.

"""


def apply_report(text):
    """Pinned report text -> edited report text (raises AssertionError on any ambiguity)."""
    lines = text.split("\n")
    for fid, n, old, new, _q, _s in EDITS:
        assert lines[n - 1].count(old) == 1, f"{fid}: fragment not unique on pinned line {n}: {old[:60]!r}"
        lines[n - 1] = lines[n - 1].replace(old, new)
    lines.insert(HEADER_AFTER_LINE, HEADER_LINE)
    return "\n".join(lines)


def apply_register(text):
    """Pinned register text -> edited register text (one revision note inserted, nothing else)."""
    assert text.count(R13_NOTE_ANCHOR) == 1, "r12 anchor not unique"
    return text.replace(R13_NOTE_ANCHOR, R13_NOTE + R13_NOTE_ANCHOR)


def reverse_report(text):
    """Edited report text -> the pinned text it must have come from (inverse of apply_report)."""
    lines = text.split("\n")
    assert lines[HEADER_AFTER_LINE] == HEADER_LINE, "header record line missing or moved"
    del lines[HEADER_AFTER_LINE]
    for fid, n, old, new, _q, _s in reversed(EDITS):
        assert lines[n - 1].count(new) == 1, f"{fid}: applied fragment not found once on pinned line {n}: {new[:60]!r}"
        lines[n - 1] = lines[n - 1].replace(new, old)
    return "\n".join(lines)


def reverse_register(text):
    """Edited register text -> the pinned text it must have come from (inverse of apply_register)."""
    assert text.count(R13_NOTE + R13_NOTE_ANCHOR) == 1, "r13 revision note missing, altered or moved"
    return text.replace(R13_NOTE + R13_NOTE_ANCHOR, R13_NOTE_ANCHOR)
