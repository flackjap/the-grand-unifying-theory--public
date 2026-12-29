#!/usr/bin/env python3
"""Deterministic read-only verifier for task t1229-7a8fb1 (23 unresolved N6 S1/S2 units).

Run with: python3 -I sim/lab/s1s2_persistence_xverify-t1229-7a8fb1/check.py [options]
Exits 0 only if every seal, input hash, CSV invariant, verbatim draft quotation, cited
target-file quotation/locator, Basis-cell locator, register tag, and primary-evidence
locator passes. Exits 1 on any mismatch.
"""
import argparse
import csv
import hashlib
import re
import sys
from pathlib import Path

EXPECTED_IDS = [
    "S1-L41", "S1-L42", "S1-L43", "S1-L44", "S1-L45", "S1-L46", "S1-L47",
    "S1-L48", "S1-L49", "S1-L52", "S1-L63", "S1-L82", "S1-L83", "S1-L87",
    "S2-L09", "S2-L54", "S2-L62", "S2-L69", "S2-L70", "S2-L71", "S2-L73",
    "S2-L74", "S2-L75",
]

EXPECTED_FIELDS = [
    "unit_id", "section", "prior_verdict", "target_file", "current_line",
    "quoted_text", "quoted_text_sha256", "cited_locators_checked",
    "persistence_verdict", "faithfulness_verdict", "primary_evidence_locator",
    "undeterminable_reason", "proposed_wording", "gating_pin_or_od", "rationale",
]

PERSISTENCE_VOCAB = {"DEFECT-ADDRESSED", "DEFECT-PERSISTS", "TEXT-ABSENT", "UNDETERMINABLE"}
FAITHFULNESS_VOCAB = {"FAITHFUL", "NEEDS-REWORDING", "MISSING-PREMISE", "ERROR-FOUND", "STALE-OR-SUPERSEDED"}
KINDS = {
    "ESTABLISHED", "MODEL_ASSUMPTION", "DERIVATION", "CONDITIONAL_CONSTRUCTION",
    "NUMERICAL_OBSERVATION", "HYPOTHESIS", "OPEN_QUESTION",
}
STATUSES = {"UNREVIEWED", "REVIEWED-SAME-PROVIDER", "REVIEWED-CROSS-PROVIDER", "CONTESTED", "RETRACTED"}

Q1_RE = re.compile(r"⟦([^⟦⟧]*)⟧\[loc:\s*([^\]:]+):(\d+)\]")
S2_LOC_RE = re.compile(r"`([A-Za-z0-9_./-]+\.md):(\d+)`|(?<![\w`$])(:)(\d+)\b")
DQ_RE = re.compile(r'"([^"]+)"')
REG_TAG_RE = re.compile(r"\[reg:\s*([A-Z0-9]+-[0-9]+);\s*([A-Z_]+);\s*([A-Z-]+)\]")
PE_LOC_RE = re.compile(r"^([^:]+):(\d+)(?:-(\d+))?$")

S2_PATH = "research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md"
TR_PATH = "publication/2026-12/TECHNICAL_REPORT.md"
REG_PATH = "publication/2026-12/CLAIMS_REGISTER.md"
STD_PATH = "docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md"
V1_PATH = "docs/Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md"
OV_TOT_PATH = "data/lab/d2_report/s1s2fix-t1224-14e4f8/overreach_totals.csv"
OV_HIT_PATH = "data/lab/d2_report/s1s2fix-t1224-14e4f8/overreach_hits.csv"

# Per-unit content anchors for every primary_evidence_locator token (in token order).
# Prevents a bounds-only pass when a primary-evidence locator points at wrong lines.
PE_CONTENT_ANCHORS: dict[str, list[tuple[str, tuple[str, ...]]]] = {
    "S1-L41": [
        (S2_PATH, ("UNREVIEWED",)),
        (S2_PATH, ("five physical and computational model classes",)),
        (S2_PATH, ("CL4 is a computational representation",)),
        (STD_PATH, ("N2 — Physical assumptions versus computational representations",)),
    ],
    "S1-L42": [
        (TR_PATH, ("dimensionless two-field M-FLS system",)),
        (REG_PATH, ("| B4S-42 |",)),
    ],
    "S1-L43": [
        (TR_PATH, ("| X0 ansatz |",)),
        (REG_PATH, ("| B1-14 |",)),
    ],
    "S1-L44": [
        (TR_PATH, ("| X1 existence under the ansatz |", "no existence proof")),
        (REG_PATH, ("| B1-01 |",)),
        (REG_PATH, ("| B2-01 |",)),
    ],
    "S1-L45": [
        (TR_PATH, ("| X2 validation against the unrestricted equations |",)),
        (REG_PATH, ("| B4S-27 |",)),
    ],
    "S1-L46": [
        (TR_PATH, ("| X3 (criteria)", "Criterion level only")),
        (TR_PATH, ("| X3 (spectral, $l=0$)", "Binding pre-registered B4s verdict INCONCLUSIVE")),
        (TR_PATH, ("| X3 (direct dynamical)", "+5% amplitude perturbation")),
        (REG_PATH, ("| B2-02 |",)),
        (REG_PATH, ("| B4S-01 |",)),
        (REG_PATH, ("| B1-04 |",)),
    ],
    "S1-L47": [
        (TR_PATH, ("| X4 symmetry-breaking |", "NOT ESTABLISHED")),
        (REG_PATH, ("| B1-17 |",)),
        (REG_PATH, ("| B2-26 |",)),
    ],
    "S1-L48": [
        (TR_PATH, ("| X5 spontaneous formation |", "NOT ESTABLISHED")),
    ],
    "S1-L49": [
        (TR_PATH, ("Result type: existence under the ansatz plus criterion-based evidence",)),
        (REG_PATH, ("| B4S-13 |",)),
    ],
    "S1-L52": [
        (STD_PATH, (
            "## 5. Research families and actual status (N7)",
            "Continuous nonlinear & multicomponent field dynamics",
            "Regular discrete microscopic structures & local Hamiltonians",
            "Stochastic & relational discrete structures",
            "Collective quantum structures without pre-existing spatial geometry",
        )),
        (TR_PATH, ("## Outline", "5. Relativistic gravity and spin-2")),
        (TR_PATH, ("Track A", "out of scope here")),
        (V1_PATH, ("Diskretna dinamička mreža", "Kolektivno kvantno stanje")),
    ],
    "S1-L63": [
        (OV_TOT_PATH, ("679336d0c230702e", "13eb381e710cce19")),
        (OV_HIT_PATH, ("TR:113:1", "ART:116:6")),
    ],
    "S1-L82": [
        (S2_PATH, ("CL1", "CL5")),
        (TR_PATH, ("one candidate model class, not the foundational Dynamic-Space Hypothesis",)),
    ],
    "S1-L83": [
        (TR_PATH, ("| X0 ansatz |", "Result type:")),
    ],
    "S1-L87": [
        (OV_HIT_PATH, ("TR:113:1", "ART:116:6")),
        (OV_TOT_PATH, ("679336d0c230702e", "13eb381e710cce19")),
    ],
    "S2-L09": [
        (S2_PATH, ("§3.2 (B1, B2, B4s)", "C1a")),
        (TR_PATH, ("shooting",)),
        (TR_PATH, ("Independent radial solver", "Newton iteration")),
        (REG_PATH, ("| B4S-36 |",)),
        (REG_PATH, ("| B4S-38 |",)),
        (REG_PATH, ("| B4K-01 |",)),
        (REG_PATH, ("| B4K-02 |",)),
        (REG_PATH, ("| B4K-22 |",)),
        (REG_PATH, ("| J1R-17 |",)),
    ],
    "S2-L54": [
        (REG_PATH, ("| B6D-19 |", "Neither condition is presented as the correct one")),
        (TR_PATH, ("neither is designated the correct one",)),
    ],
    "S2-L62": [
        (TR_PATH, ("fixed point counts", "COMPUTATIONAL")),
        (TR_PATH, ("finite windows", "COMPUTATIONAL")),
        (REG_PATH, ("| E2S-09 |",)),
        (STD_PATH, ("N2 — Physical assumptions versus computational representations",)),
        (STD_PATH, ("`IMPOSED`", "`COMPUTATIONAL`", "Multiple qualified roles")),
    ],
    "S2-L69": [
        (TR_PATH, ("Exterior Robin condition", "B6d stages 2c and 2d run and compare both")),
        (TR_PATH, ("D2 r30", "t1224-90a972")),
        (REG_PATH, ("| B6D-30 |",)),
    ],
    "S2-L70": [
        (TR_PATH, ("$h\\in\\{0.32,0.25,0.16\\}$", "$h\\in\\{0.25,0.20,0.16\\}$")),
        (TR_PATH, ("D2 r30", "t1224-90a972")),
        (REG_PATH, ("| B6D-29 |",)),
    ],
    "S2-L71": [
        (TR_PATH, ("Finite boxes:", "up to $(96,120)$")),
        (TR_PATH, ("D2 r30", "t1224-90a972")),
        (REG_PATH, ("| B6D-29 |",)),
    ],
    "S2-L73": [
        (TR_PATH, ("stage2b/",)),
        (TR_PATH, ("$h\\in\\{0.25,0.20,0.16\\}$", "B6c $L_\\rho\\in\\{40,52,64,80\\}$", "stages 2c and 2d")),
        (TR_PATH, ("D2 r30", "t1224-90a972")),
        (REG_PATH, ("| B6D-22 |",)),
        (REG_PATH, ("| B6D-25 |",)),
        (REG_PATH, ("| B6D-27 |",)),
        (REG_PATH, ("| B6C-03 |",)),
    ],
    "S2-L74": [
        (STD_PATH, ("**X1** existence ESTABLISHED",)),
        (TR_PATH, ("X1 numerical at sampled points",)),
    ],
    "S2-L75": [
        (STD_PATH, ("Minkowski embedding and the Poisson sprinkling",)),
        (TR_PATH, ("fixed point counts, not Poisson counts",)),
        (REG_PATH, ("| E2S-09 |",)),
    ],
}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


class RepoFiles:
    def __init__(self, root: Path, overrides: dict[str, Path] | None = None):
        self.root = root
        self.overrides = overrides or {}
        self._lines: dict[str, list[str]] = {}

    def resolve(self, rel: str) -> Path:
        if rel in self.overrides:
            return self.overrides[rel]
        return self.root / rel

    def lines(self, rel: str) -> list[str]:
        if rel not in self._lines:
            p = self.resolve(rel)
            if not p.is_file():
                raise FileNotFoundError(f"missing file: {rel}")
            self._lines[rel] = p.read_text(encoding="utf-8").splitlines()
        return self._lines[rel]


def parse_hash_manifest(path: Path) -> list[tuple[str, str]]:
    entries: list[tuple[str, str]] = []
    for ln, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not raw.strip() or raw.startswith("#"):
            continue
        m = re.fullmatch(r"([0-9a-f]{64})  (.+)", raw)
        if not m:
            raise ValueError(f"{path}:{ln}: malformed sha256 line")
        entries.append((m.group(1), m.group(2)))
    return entries


def parse_register(lines: list[str]) -> dict[str, tuple[int, str, str]]:
    rows: dict[str, tuple[int, str, str]] = {}
    for n, line in enumerate(lines, 1):
        if not line.startswith("| "):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not cells or not re.fullmatch(r"[A-Z0-9]+-[0-9]+", cells[0]):
            continue
        k = next((i for i in range(2, len(cells)) if cells[i] in KINDS), None)
        if k is None:
            continue
        s = next((i for i in range(k + 1, len(cells)) if cells[i] in STATUSES), None)
        if s is None:
            continue
        if cells[0] not in rows:
            rows[cells[0]] = (n, cells[k], cells[s])
    return rows


def check_s1_cited_quotes(quoted: str, rf: RepoFiles) -> tuple[int, list[str]]:
    checked = 0
    mismatches: list[str] = []
    for m in Q1_RE.finditer(quoted):
        checked += 1
        qtxt, path, ln_s = m.group(1), m.group(2), m.group(3)
        ln = int(ln_s)
        src = rf.lines(path)
        if ln < 1 or ln > len(src) or qtxt not in src[ln - 1]:
            mismatches.append(f"S1 quote mismatch at {path}:{ln}: {qtxt[:50]!r}")
    return checked, mismatches


def check_s2_cited_quotes(quoted: str, rf: RepoFiles) -> tuple[int, list[str]]:
    reg_path = "publication/2026-12/CLAIMS_REGISTER.md"
    toks = [(m.start(), m.end(), m.group(1), m.group(2) or m.group(4)) for m in S2_LOC_RE.finditer(quoted)]
    cur = None
    checked = 0
    mismatches: list[str] = []
    for i, (_, en, path, ln_s) in enumerate(toks):
        if path is None:
            if cur is None:
                continue
            path = cur
        cur = path
        ln = int(ln_s)
        src = rf.lines(path)
        checked += 1
        if ln < 1 or ln > len(src) or not src[ln - 1].strip():
            mismatches.append(f"S2 locator missing/blank: {path}:{ln}")
            continue
        seg = quoted[en : toks[i + 1][0] if i + 1 < len(toks) else len(quoted)]
        if path == reg_path:
            mid = re.match(r"`?,? *(?:\()?([A-Z][A-Z0-9]*-[0-9]+)\b", seg)
            if mid and not src[ln - 1].startswith(f"| {mid.group(1)} |"):
                mismatches.append(f"S2 register row mismatch at {path}:{ln} (expected {mid.group(1)})")
        for q in DQ_RE.finditer(seg):
            checked += 1
            if q.group(1) not in src[ln - 1]:
                mismatches.append(f"S2 quote mismatch at {path}:{ln}: {q.group(1)[:50]!r}")
    return checked, mismatches


def check_basis_cells(uid: str, quoted: str, rf: RepoFiles) -> tuple[int, list[str]]:
    tr = rf.lines("publication/2026-12/TECHNICAL_REPORT.md")
    s2 = rf.lines("research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md")
    mismatches: list[str] = []
    checked = 0
    if uid == "S1-L82":
        checked += 2
        m_s2 = re.search(r"Section 2 draft line (\d+)", quoted)
        m_tr = re.search(r"TR line (\d+)", quoted)
        if not m_s2 or "CL1" not in s2[int(m_s2.group(1)) - 1]:
            mismatches.append("S1-L82 Basis Section 2 line does not define CL1-CL5")
        if not m_tr or "one candidate model class, not the foundational Dynamic-Space Hypothesis" not in tr[int(m_tr.group(1)) - 1]:
            mismatches.append("S1-L82 Basis TR line does not hold CL1 candidate-class statement")
    elif uid == "S1-L83":
        checked += 1
        m_rng = re.search(r"TR §3\.3, lines (\d+)–(\d+)", quoted)
        if not m_rng:
            mismatches.append("S1-L83 Basis TR §3.3 range missing")
        else:
            a, b = int(m_rng.group(1)), int(m_rng.group(2))
            if not (1 <= a <= b <= len(tr) and tr[a - 1].startswith("| X0 ansatz |") and "Result type:" in tr[b - 1]):
                mismatches.append(f"S1-L83 Basis TR §3.3 range {a}-{b} does not span X0..Result type")
    return checked, mismatches


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--prereg", default="research/track-d/s1s2-persistence-xverify-t1229-7a8fb1/PREREG.md")
    ap.add_argument("--prereg-sha", default="research/track-d/s1s2-persistence-xverify-t1229-7a8fb1/PREREG.sha256.txt")
    ap.add_argument("--addendum", default="research/track-d/s1s2-persistence-xverify-t1229-7a8fb1/PREREG_ADDENDUM_1.md")
    ap.add_argument("--addendum-sha", default="research/track-d/s1s2-persistence-xverify-t1229-7a8fb1/PREREG_ADDENDUM_1.sha256.txt")
    ap.add_argument("--verdicts", default="data/lab/s1s2_persistence_xverify-t1229-7a8fb1/verdicts.csv")
    ap.add_argument("--inputs-start", default="data/lab/s1s2_persistence_xverify-t1229-7a8fb1/inputs_sha256_start.txt")
    ap.add_argument("--inputs-end", default="data/lab/s1s2_persistence_xverify-t1229-7a8fb1/inputs_sha256_end.txt")
    ap.add_argument("--override-s1", default=None)
    ap.add_argument("--override-s2", default=None)
    args = ap.parse_args()

    root = Path(args.root)
    overrides: dict[str, Path] = {}
    if args.override_s1:
        overrides["research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md"] = Path(args.override_s1)
    if args.override_s2:
        overrides["research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md"] = Path(args.override_s2)
    rf = RepoFiles(root, overrides)
    errors: list[str] = []

    # 1. Verify PREREG and PREREG_ADDENDUM_1 seals
    for label, doc_arg, sha_arg in (
        ("PREREG", args.prereg, args.prereg_sha),
        ("PREREG_ADDENDUM_1", args.addendum, args.addendum_sha),
    ):
        doc_path = Path(doc_arg)
        sha_path = Path(sha_arg)
        if not doc_path.is_file() or not sha_path.is_file():
            errors.append(f"{label} or its .sha256.txt seal is missing")
        else:
            seal_entries = parse_hash_manifest(sha_path)
            if len(seal_entries) != 1:
                errors.append(f"{label} seal file must have 1 entry, got {len(seal_entries)}")
            else:
                actual_doc = sha256_file(doc_path)
                if actual_doc != seal_entries[0][0]:
                    errors.append(f"{label} seal mismatch: actual={actual_doc} expected={seal_entries[0][0]}")

    # 2. Verify input hashes start == end == on-disk
    start_path = Path(args.inputs_start)
    end_path = Path(args.inputs_end)
    if not start_path.is_file() or not end_path.is_file():
        errors.append("inputs_sha256_start.txt or inputs_sha256_end.txt missing")
        inputs_checked = 0
    else:
        start_bytes = start_path.read_bytes()
        end_bytes = end_path.read_bytes()
        if start_bytes != end_bytes:
            errors.append("inputs_sha256_start.txt and inputs_sha256_end.txt differ")
        try:
            entries = parse_hash_manifest(start_path)
        except ValueError as exc:
            errors.append(str(exc))
            entries = []
        seen_paths: set[str] = set()
        inputs_checked = len(entries)
        for expected_hex, rel in entries:
            if rel in seen_paths:
                errors.append(f"duplicate input manifest entry: {rel}")
                continue
            seen_paths.add(rel)
            p = root / rel
            if not p.is_file():
                errors.append(f"input file missing on disk: {rel}")
                continue
            actual_hex = sha256_file(p)
            if actual_hex != expected_hex:
                errors.append(f"input hash mismatch for {rel}: actual={actual_hex} expected={expected_hex}")
        # Also verify end manifest lines match on disk even if start==end check already flagged
        try:
            end_entries = parse_hash_manifest(end_path)
            for expected_hex, rel in end_entries:
                p = root / rel
                if p.is_file() and sha256_file(p) != expected_hex:
                    errors.append(f"end input hash mismatch for {rel}")
        except ValueError as exc:
            errors.append(str(exc))

    # 3. Verify verdicts.csv raw bytes (LF-only) and structure
    v_path = Path(args.verdicts)
    if not v_path.is_file():
        errors.append(f"verdicts.csv missing: {v_path}")
        print("FAIL:", "; ".join(errors))
        return 1

    raw_v = v_path.read_bytes()
    if b"\r" in raw_v:
        errors.append("verdicts.csv contains CR characters (must be LF-only)")

    reg_rows = parse_register(rf.lines("publication/2026-12/CLAIMS_REGISTER.md"))

    with v_path.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        if reader.fieldnames != EXPECTED_FIELDS:
            errors.append(f"verdicts.csv header mismatch: got {reader.fieldnames}")
        rows = list(reader)

    if len(rows) != 23:
        errors.append(f"verdicts.csv must have 23 rows, got {len(rows)}")
    ids = [r.get("unit_id", "") for r in rows]
    if ids != EXPECTED_IDS:
        missing = sorted(set(EXPECTED_IDS) - set(ids))
        extra = sorted(set(ids) - set(EXPECTED_IDS))
        errors.append(f"unit_id set/order mismatch: missing={missing} extra={extra}")

    p_counts: dict[str, int] = {k: 0 for k in sorted(PERSISTENCE_VOCAB)}
    f_counts: dict[str, int] = {k: 0 for k in sorted(FAITHFULNESS_VOCAB)}
    quotes_verified = 0
    cited_checks = 0
    reg_tags_checked = 0
    pe_locators_checked = 0
    pe_anchors_checked = 0

    for idx, row in enumerate(rows, 2):
        uid = row.get("unit_id", "")
        pv = row.get("persistence_verdict", "")
        fv = row.get("faithfulness_verdict", "")
        tfile = row.get("target_file", "")
        cline = row.get("current_line", "")
        qtxt = row.get("quoted_text", "")
        qsha = row.get("quoted_text_sha256", "")
        pe = row.get("primary_evidence_locator", "")
        ureason = row.get("undeterminable_reason", "")
        prop = row.get("proposed_wording", "")

        if pv not in PERSISTENCE_VOCAB:
            errors.append(f"row {idx} ({uid}): invalid persistence_verdict {pv!r}")
        else:
            p_counts[pv] += 1
        if fv not in FAITHFULNESS_VOCAB:
            errors.append(f"row {idx} ({uid}): invalid faithfulness_verdict {fv!r}")
        else:
            f_counts[fv] += 1

        # TEXT-ABSENT vs non-TEXT-ABSENT invariants
        if pv == "TEXT-ABSENT":
            if fv == "FAITHFUL":
                errors.append(f"row {idx} ({uid}): forbidden FAITHFUL verdict on TEXT-ABSENT unit")
            if cline != "ABSENT" or qtxt != "" or qsha != "":
                errors.append(f"row {idx} ({uid}): TEXT-ABSENT must have current_line=ABSENT and empty quote/hash")
        else:
            if not qtxt:
                errors.append(f"row {idx} ({uid}): empty quoted_text on non-TEXT-ABSENT row")
            if not re.fullmatch(r"\d+", cline):
                errors.append(f"row {idx} ({uid}): invalid current_line {cline!r}")
            else:
                ln = int(cline)
                try:
                    dlines = rf.lines(tfile)
                except FileNotFoundError as exc:
                    errors.append(f"row {idx} ({uid}): {exc}")
                    dlines = []
                if ln < 1 or ln > len(dlines):
                    errors.append(f"row {idx} ({uid}): current_line {ln} out of bounds for {tfile}")
                elif not qtxt:
                    pass
                elif qtxt not in dlines[ln - 1]:
                    errors.append(f"row {idx} ({uid}): quoted_text not verbatim at {tfile}:{ln}")
                else:
                    quotes_verified += 1
                actual_qsha = sha256_bytes(qtxt.encode("utf-8"))
                if qsha != actual_qsha:
                    errors.append(f"row {idx} ({uid}): quoted_text_sha256 mismatch")

        # UNDETERMINABLE invariant
        if pv == "UNDETERMINABLE" and not ureason.strip():
            errors.append(f"row {idx} ({uid}): UNDETERMINABLE requires non-empty undeterminable_reason")
        if pv != "UNDETERMINABLE" and ureason.strip():
            errors.append(f"row {idx} ({uid}): non-UNDETERMINABLE must have empty undeterminable_reason")

        # Proposed wording invariant
        if fv == "FAITHFUL" and prop.strip():
            errors.append(f"row {idx} ({uid}): FAITHFUL row must have empty proposed_wording")
        if fv != "FAITHFUL" and not prop.startswith("PROPOSED, NOT APPLIED:"):
            errors.append(f"row {idx} ({uid}): non-FAITHFUL row must have proposed_wording starting with 'PROPOSED, NOT APPLIED:'")

        # Primary evidence locators (bounds + content anchors)
        if not pe.strip():
            errors.append(f"row {idx} ({uid}): empty primary_evidence_locator")
        else:
            pe_tokens = [t.strip() for t in pe.split(";")]
            expected_anchors = PE_CONTENT_ANCHORS.get(uid)
            if expected_anchors is None:
                errors.append(f"row {idx} ({uid}): missing PE_CONTENT_ANCHORS definition")
            elif len(pe_tokens) != len(expected_anchors):
                errors.append(
                    f"row {idx} ({uid}): primary_evidence_locator token count {len(pe_tokens)} "
                    f"!= expected anchor count {len(expected_anchors)}"
                )
            for tok_i, tok in enumerate(pe_tokens):
                m = PE_LOC_RE.fullmatch(tok)
                if not m:
                    errors.append(f"row {idx} ({uid}): malformed primary_evidence_locator token {tok!r}")
                    continue
                ppath, a_s, b_s = m.group(1), m.group(2), m.group(3)
                a = int(a_s)
                b = int(b_s) if b_s else a
                try:
                    plines = rf.lines(ppath)
                except FileNotFoundError as exc:
                    errors.append(f"row {idx} ({uid}): {exc}")
                    continue
                if not (1 <= a <= b <= len(plines)):
                    errors.append(f"row {idx} ({uid}): primary locator out of bounds: {tok} (max={len(plines)})")
                else:
                    pe_locators_checked += 1
                    if expected_anchors is not None and tok_i < len(expected_anchors):
                        exp_path, req_subs = expected_anchors[tok_i]
                        if ppath != exp_path:
                            errors.append(
                                f"row {idx} ({uid}): primary locator #{tok_i+1} path {ppath!r} "
                                f"!= expected {exp_path!r}"
                            )
                        else:
                            span_txt = "\n".join(plines[a - 1 : b])
                            for sub in req_subs:
                                pe_anchors_checked += 1
                                if sub not in span_txt:
                                    errors.append(
                                        f"row {idx} ({uid}): primary locator {tok} missing content anchor {sub!r}"
                                    )

        # Re-verify cited target-file locators and register tags inside quoted_text
        if qtxt:
            for rm in REG_TAG_RE.finditer(qtxt):
                reg_tags_checked += 1
                rid, rkind, rstat = rm.groups()
                if rid not in reg_rows:
                    errors.append(f"row {idx} ({uid}): register ID {rid} missing from CLAIMS_REGISTER.md")
                else:
                    _, lk, ls = reg_rows[rid]
                    if (rkind, rstat) != (lk, ls):
                        errors.append(f"row {idx} ({uid}): register tag mismatch for {rid}: got ({rkind},{rstat}) live=({lk},{ls})")

            c_cnt = 0
            c_mism: list[str] = []
            if row.get("section") == "S1":
                if uid in ("S1-L82", "S1-L83"):
                    c_cnt, c_mism = check_basis_cells(uid, qtxt, rf)
                else:
                    c_cnt, c_mism = check_s1_cited_quotes(qtxt, rf)
            elif row.get("section") == "S2" and qtxt.startswith("- "):
                c_cnt, c_mism = check_s2_cited_quotes(qtxt, rf)
            cited_checks += c_cnt

            if pv == "DEFECT-ADDRESSED" and c_mism:
                errors.append(f"row {idx} ({uid}): DEFECT-ADDRESSED but cited locator failed: {'; '.join(c_mism)}")
            if pv == "DEFECT-PERSISTS" and row.get("prior_verdict") == "LOCATOR-OR-QUOTE-DEFECT" and c_cnt > 0 and not c_mism:
                errors.append(f"row {idx} ({uid}): DEFECT-PERSISTS on locator unit but all cited locators matched")
            if c_mism and fv not in ("NEEDS-REWORDING", "ERROR-FOUND"):
                errors.append(
                    f"row {idx} ({uid}): cited locator failed ({'; '.join(c_mism)}) "
                    f"but faithfulness_verdict={fv!r} not in {{NEEDS-REWORDING, ERROR-FOUND}}"
                )

    print(f"CHECK_SUMMARY: rows={len(rows)} quotes_verified={quotes_verified} cited_checks={cited_checks} reg_tags={reg_tags_checked} pe_locators={pe_locators_checked} pe_anchors={pe_anchors_checked} inputs={inputs_checked}")
    print("PERSISTENCE_COUNTS: " + " ".join(f"{k}={v}" for k, v in sorted(p_counts.items())))
    print("FAITHFULNESS_COUNTS: " + " ".join(f"{k}={v}" for k, v in sorted(f_counts.items())))
    if errors:
        for e in errors:
            print(f"ERROR: {e}")
        print(f"RESULT: FAIL ({len(errors)} errors)")
        return 1
    print("RESULT: PASS (0 errors)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
