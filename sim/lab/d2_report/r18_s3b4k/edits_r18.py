"""D2 r18 + D1 r12 edit table (single source for apply_r18.py and check_r18.py).

Each report edit: (pinned line number, old fragment, new fragment). The old fragment must
occur exactly once on that pinned line of the unedited report (SHA-256 f12637c1...).
"""

REPORT = "publication/2026-12/TECHNICAL_REPORT.md"
REGISTER = "publication/2026-12/CLAIMS_REGISTER.md"
PIN_REPORT = "f12637c11240c4d6b22147a8369b76645d03b2b3e5683ebde352093fa19b5650"
PIN_REGISTER = "9a702dbf1986321d0a255ed844bd782eac65da94bf1ee74399df1eb65a898534"

# Allowed pinned line ranges (inclusive): Section 3.13-3.23 (heading L220 .. end marker L331) and Section 7.4.
# (revision 1, R18-REV-03: tightened from (220, 333), which reached the Section 4 begin marker on L333.)
ALLOWED = [(220, 331), (691, 703)]

T29 = "[reg: B4K-29; NUMERICAL_OBSERVATION; REVIEWED-SAME-PROVIDER]"
T30 = "[reg: B4K-30; NUMERICAL_OBSERVATION; REVIEWED-SAME-PROVIDER]"
T07 = "[reg: B4K-07; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER]"
T31 = "[reg: B4K-31; NUMERICAL_OBSERVATION; REVIEWED-SAME-PROVIDER]"
T10 = "[reg: B4K-10; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER]"

EDITS = [
    # F01 BJK locator (BJK arXiv:1207.3764v1 retrieved 2026-12-18: (3.7)=reduced problem, (3.8)=pencil Krein index, (3.9)=count)
    ("F01", 224, "BJK (3.8) counts the reduced problem (3.7)",
     "BJK (3.9) counts the reduced problem (3.7)"),
    # F02 outward rounding of data/lab/b4k/step3/bracket.csv rows 2-3, col lam_hi
    ("F02", 249, "[5.518,5.630], [3.664,3.738]", "[5.518,5.631], [3.664,3.739]"),
    # F03
    ("F03", 277,
     "Nothing about the continuum is proven: the certified",
     "No continuum count is proven: the certified"),
    ("F03", 277,
     "and the continuum $l=0$ count stays conditional on (A1)–(A4) (B4K-25, B4K-26).",
     "and the continuum $l=0$ count identity stays conditional on (A1)–(A3), its zero-count corollary also on (A4) (B4K-25, B4K-26)."),
    # F04
    ("F04", 278, "every B4k entry concerns the $l=0$ sector",
     "every B4k entry about the M-FLS model concerns the $l=0$ sector"),
    # F06
    ("F06", 301, "`dgeev` only for the floating-pair rule (a). |",
     "`dgeev` for the floating-pair rule (a) and for the frozen moduli compared with the certified brackets. |"),
    ("F06", 301, "[unreg: U3K-1] |", T07 + " " + T31 + " [unreg: U3K-1] |"),
    # F08
    ("F08", 304, "exact eigenvalue locations", "certified eigenvalue brackets"),
    ("F08", 304, "REVIEWED-SAME-PROVIDER] |",
     "REVIEWED-SAME-PROVIDER] " + T29 + " " + T30 + " |"),
    # F10
    ("F10", 309,
     "the continuum statements hold only under (A1)–(A4) in the energy space $\\mathbf X$ and are linear spectral statements about eigenvalues",
     "the continuum count holds only under (A1)–(A3), its zero-count corollary also under (A4), in the energy space $\\mathbf X$, and both are linear spectral statements about eigenvalues"),
    # F13
    ("F13", 317, "B4k concerns the $l=0$ sector only",
     "B4k's M-FLS entries concern the $l=0$ sector only"),
    # F15
    ("F15", 694,
     "the rule (a) FAILs remain counted, and the three N=399 FAILs are attributed to the `dgeev` split type, not to the exact pair.",
     "the rule (a) FAILs remain counted."),
    # F16
    ("F16", 695,
     "The rule (a) FAIL stays counted as a FAIL by pre-registration, and at (0.474,0.1,60) the FAIL is attributed to the `dgeev` split type, not to the exact pair.",
     "The rule (a) FAIL stays counted as a FAIL by pre-registration."),
    # F17 split the bullet: tally (NUMERICAL_OBSERVATION) / count discrepancy (DERIVATION)
    ("F17", 696,
     "is 5 FAIL, 3 PASS. D2 r7 update, corrected in D1 r10: the step-3c",
     "is 5 FAIL, 3 PASS. " + T10 + "\n- **[DERIVATION]** D2 r7 update, corrected in D1 r10 (premises those of the step-3c correction S3C-4): the step-3c"),
    # (revision 1, R18-REV-04: the B4K-10 tag stays on the DERIVATION bullet too, whose premise "dgeev reports
    #  none" and unchanged tally are B4K-10's; the r0 edit that removed it from that bullet is withdrawn.)
    # F18
    ("F18", 697, "Negative result: the generalized kernel",
     "Negative result, under the finite real pencil premises of Theorem T (§3.13): the generalized kernel"),
    # F19
    ("F19", 699, "15 are INDEX-ZERO-PROVEN, 1 is UNCERTIFIED",
     "15 are INDEX-ZERO-PROVEN (a zero finite-matrix count for the exact-kernel, symmetry-restored target pairs only), 1 is UNCERTIFIED"),
    # F20
    ("F20", 700, "and the binding verdicts are not bit-reproducible.",
     "and the rounding-level values that drive their strict reading are not bit-reproducible across execution contexts."),
    # F21
    ("F21", 701, "which rests on the unverified function-space premise P2",
     "which rests on the background premise P1 and the unverified function-space premise P2"),
]

# Fragments that must be absent from the edited report (reverting any APPLIED edit reintroduces one).
# Old fragments that are generic tag tails and legitimately occur elsewhere are exempt.
SUBSTRING_OLD = ("[unreg: U3K-1] |", "REVIEWED-SAME-PROVIDER] |")
FORBIDDEN = [old for (_f, _n, old, _new) in EDITS if old not in SUBSTRING_OLD]

HEADER_AFTER_LINE = 14
HEADER_LINE = (
    "> **D2 r18 with D1 r12 corrections (lab task D2 r18 with D1 r12, 2026-12-18; author: Claude, "
    "research-author role), correction only, no status change, UNREVIEWED.** §§3.13–3.23 and §7.4 are "
    "corrected after an independent primary-source re-check of the findings of the cross-provider text audit "
    "t1218-b9a6ae (B4K-08 bracket upper end points rounded outward, BJK count locator (3.9), Theorem T premises "
    "and P1 restored in §7.4, unregistered `dgeev` attributions removed, continuum wording narrowed). "
    "Dispositions and before/after table: `docs/lab/D2_R18_REPORT.md`. These corrections have not been reviewed."
)

R12_NOTE_ANCHOR = "## D1 r11 revision note (task D1 r11 with D2 r17, 2026-12-17; author: Claude, research-author role)"
R12_NOTE = """## D1 r12 revision note (task D1 r12 with D2 r18, 2026-12-18; author: Claude, research-author role; UNREVIEWED)

**What r12 does.** r12 records two register text corrections confirmed by an independent primary-source re-check of the cross-provider text audit `research/track-d/D2-s3b4k-xverify-t1218-b9a6ae/VERIFICATION.md` (task t1218-b9a6ae), as dated superseding notes ("Per-entry notes, r12", at the end of this file): the B4K-08 printed bracket upper end points, and the BJK count locator in the r7 note on B4K-22. The B4K-08 Claim cell stays as the earlier record because `sim/lab/d1_register/check_register.py` binds it: replacing its two upper end points in memory (`--r11-reg-replace`) adds 9 failures (2 unmapped numeric tokens, 2 stale value specs, and the R14, R17, R19, R23 and R32 snapshot checks). The r7 note on B4K-22 is not bound by R23 or R32, which hash only the Claim, Kind, Scope and Source cells of claim rows; the same in-memory replacement of its locator adds no failure. It is left unedited only by the convention that dated per-entry notes are superseded, not rewritten. Both rows carry an r12 pointer in their Reviews / PRs cell, as the r7, r8 and r10 notes do. The finding list, rubric and controls were pre-registered in `data/lab/d2_report/r18_s3b4k/PREREG_R18.md` (SHA-256 in `PREREG_R18.sha256`, recorded before the first register or draft edit; timing self-attested). The audit's scoring was not blind; no finding was adopted without its own primary-source check.

**Statuses: none changes.** No entry is added or deleted, and no Claim, Kind, Scope, Source or Status cell changes; only the Reviews / PRs cells of B4K-08 and B4K-22 gain an r12 pointer. `sim/lab/d2_report/r18_s3b4k/check_r18.py` compares all 297 statuses with the pre-edit register. These notes have not been reviewed. Before/after and dispositions: `docs/lab/D2_R18_REPORT.md`.

"""

R12_ENTRY_SECTION = """
### Per-entry notes, r12: primary-source re-check of the §§3.13–3.23 / §7.4 text audit (D1 r12, 2026-12-18)

Source of record for the findings: `research/track-d/D2-s3b4k-xverify-t1218-b9a6ae/VERIFICATION.md` (Minimal proposals table) and `data/lab/d2_s3b4k_xverify_t1218-b9a6ae/primary_trace.csv`. Each correction below was re-checked against the primary source named in its row. No status changes (D1 r2 rule (a); `OD-010` open). Scope of every note (N3): the named finite matrices and the cited literature locators only; nothing about the continuum, nonlinear stability, other model classes or the foundational hypothesis.

| Item | Entry | Primary source re-checked | Note |
|---|---|---|---|
| r12/B4K-08 | B4K-08 | `data/lab/b4k/step3/bracket.csv` rows `setting`=2 and 3, col `lam_hi` (5.630136e-08, 3.738387e-08) | **Correction (NUMERICAL_OBSERVATION, read from the CSV, no solver re-run).** The printed upper end points 5.630 and 3.738 (units of 1e-8) of the second and third brackets lie inside the certified intervals, so they are not certified. Superseded: "[5.518,5.630], [3.664,3.738]". Replacement, rounded outward (lower end down, upper end up): "[5.518,5.631], [3.664,3.739]". The first and fourth printed brackets, [5.627,5.741] and [5.291,5.399], already contain their CSV intervals. The rule (a) FAILs remain counted. |
| r12/B4K-22 | B4K-22 | Bronski, Johnson and Kapitula, arXiv:1207.3764v1, §3, TeX source retrieved 2026-12-18 (equations numbered within sections: (3.7) label `e:h6`, (3.8) label `e:kindex`, (3.9) label `e:h9`) | **Locator correction (DERIVATION from the retrieved source).** In the r7 note on B4K-22 ("Second V1 finding"), superseded: "BJK (3.8) counts the reduced problem (3.7)". Replacement: "BJK (3.9) counts the reduced problem (3.7); (3.8) defines the pencil negative Krein index on the generalized eigenspace". The rest of that note, including the Jordan-chain qualification of the printed pencil form (3.8), is unchanged. |
| r12/drafts | B4K-10, B4K-11, B4K-12, B4K-15, B4K-25, B4K-32, B4S-09, B4S-14 | `research/track-b/B4k-krein-index/REPORT.md:81`; `REPORT_STEP4.md:18–21`; `REPORT_STEP5.md:191–197`; `research/track-b/B4s-linear-spectral/REPORT.md:229–230,247,347–352`; register rows of the named entries | **Draft alignment only, register text unchanged.** The technical report §§3.13–3.23 and §7.4 now restate these entries' own premises and scope (Theorem T premises for B4K-15, P1 and P2 for B4S-09, the target-pair restriction for B4K-12, (A1)–(A3) with (A4) for the zero count for B4K-25, rounding-level values for B4S-14), drop `dgeev` split-type attributions not in the Claim cells of B4K-08 and B4K-11, and label the B4K-32 count discrepancy as a DERIVATION. |
"""

# Revision 1 (R18-REV-01): r12 pointers appended to the Reviews / PRs cell (last cell) of two claim rows, following
# the "· r7 note: ... (no status change)" convention. Each: (entry, old row tail, new row tail). The tail starts at the
# Status cell, so the Claim, Kind, Scope, Source and Status cells are untouched by construction.
_B08 = "| REVIEWED-CROSS-PROVIDER | PN-B4K-R3 · r3 map"
_B22 = ("| REVIEWED-SAME-PROVIDER | PN-B4K-R4 · r4 map · r7 note: B4k xp-verify verification ERROR-FOUND "
        "(no status change); \"factor one\" withdrawn, $\\mathbf D=S/\\lVert\\Phi\\rVert^2$")
POINTERS = [
    ("B4K-08", _B08 + " |",
     _B08 + " · r12 note: printed bracket upper end points superseded by outward-rounded ones, see r12/B4K-08 "
     "(no status change) |"),
    ("B4K-22", _B22 + " |",
     _B22 + " · r12 note: BJK count locator in the r7 note superseded, (3.9) not (3.8), see r12/B4K-22 "
     "(no status change) |"),
]


def apply_report(text):
    """Pinned report text -> edited report text (raises AssertionError on any ambiguity)."""
    lines = text.split("\n")
    for fid, n, old, new in EDITS:
        assert lines[n - 1].count(old) == 1, f"{fid}: fragment not unique on pinned line {n}: {old!r}"
        lines[n - 1] = lines[n - 1].replace(old, new)
    lines.insert(HEADER_AFTER_LINE, HEADER_LINE)
    return "\n".join(lines)


def _row(lines, entry, tail):
    k = [i for i, ln in enumerate(lines) if ln.startswith(f"| {entry} |") and ln.endswith(tail)]
    assert len(k) == 1, f"{entry}: row with tail {tail[-40:]!r} found {len(k)} times"
    return k[0]


def apply_register(text):
    """Pinned register text -> edited register text."""
    assert text.count(R12_NOTE_ANCHOR) == 1, "r11 anchor not unique"
    lines = text.split("\n")
    for entry, old, new in POINTERS:
        i = _row(lines, entry, old)
        lines[i] = lines[i][: -len(old)] + new
    text = "\n".join(lines)
    text = text.replace(R12_NOTE_ANCHOR, R12_NOTE + R12_NOTE_ANCHOR)
    return text.rstrip("\n") + "\n" + R12_ENTRY_SECTION


def reverse_report(text):
    """Edited report text -> the pinned text it must have come from (inverse of apply_report)."""
    lines = text.split("\n")
    assert lines[HEADER_AFTER_LINE] == HEADER_LINE, "header record line missing or moved"
    del lines[HEADER_AFTER_LINE]
    pending = list(EDITS)
    while pending:
        fid, n, old, new = pending.pop()
        # line shift caused by not-yet-reverted edits on earlier pinned lines that add line breaks
        off = sum(e[3].count("\n") - e[2].count("\n") for e in pending if e[1] < n)
        nl = new.count("\n")
        block = "\n".join(lines[n - 1 + off: n + off + nl])
        assert block.count(new) == 1, f"{fid}: applied fragment not found once at pinned line {n}: {new[:50]!r}"
        lines[n - 1 + off: n + off + nl] = block.replace(new, old).split("\n")
    return "\n".join(lines)


def reverse_register(text):
    """Edited register text -> the pinned text it must have come from (inverse of apply_register)."""
    assert text.endswith(R12_ENTRY_SECTION), "r12 per-entry section missing, altered or not at the end"
    text = text[: -len(R12_ENTRY_SECTION)]
    assert text.count(R12_NOTE + R12_NOTE_ANCHOR) == 1, "r12 revision note missing, altered or moved"
    text = text.replace(R12_NOTE + R12_NOTE_ANCHOR, R12_NOTE_ANCHOR)
    lines = text.split("\n")
    for entry, old, new in POINTERS:
        i = _row(lines, entry, new)
        lines[i] = lines[i][: -len(new)] + old
    return "\n".join(lines)
