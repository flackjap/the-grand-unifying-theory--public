#!/usr/bin/env python3
"""Independent recomputation of TECHNICAL_REPORT.md Section 8 margins and labels.

Task: t1219-5baaf4 (cross-provider audit of Section 8).
This script does NOT import, call, or copy sim/lab/d2_report/section8_margins.py.
It reads the frozen/post-hoc rule specs from data/lab/d2_report/section8/{PREREG,POSTHOC}.md,
extracts every value, cutoff, and budget figure directly from the committed primary
sources (checking both the literal pinned line locators and the claim-ID-resolved rows
in CLAIMS_REGISTER.md plus the underlying CSV/report data files), applies the frozen
and post-hoc rules independently, and compares the results against the printed tables
in publication/2026-12/TECHNICAL_REPORT.md and data/lab/d2_report/section8/{table,posthoc}.csv.

Run with:
    python3 -I sim/lab/d2_s8_xverify_t1219-5baaf4/recompute.py
"""

from __future__ import annotations

import csv
import json
import math
import pathlib
import re
import sys
from decimal import Decimal
from typing import Any


ROOT = pathlib.Path(__file__).resolve().parents[3]
PREREG_PATH = ROOT / "data/lab/d2_report/section8/PREREG.md"
POSTHOC_PATH = ROOT / "data/lab/d2_report/section8/POSTHOC.md"
TABLE_CSV = ROOT / "data/lab/d2_report/section8/table.csv"
POSTHOC_CSV = ROOT / "data/lab/d2_report/section8/posthoc.csv"
TR_PATH = ROOT / "publication/2026-12/TECHNICAL_REPORT.md"
CR_PATH = ROOT / "publication/2026-12/CLAIMS_REGISTER.md"
OUT_CSV = ROOT / "data/lab/d2_s8_xverify_t1219-5baaf4/recompute.csv"

PRIMARY_KINDS = frozenset({"G", "S", "P", "L", "F"})
ALL_KINDS = frozenset({"G", "S", "P", "L", "F", "R", "X"})


def normalize_minus(s: str) -> str:
    return s.replace("\u2212", "-")


def load_lines(rel_path: str) -> list[str]:
    return (ROOT / rel_path).read_text(encoding="utf-8").splitlines()


def load_csv_rows(rel_path: str) -> list[dict[str, str]]:
    with (ROOT / rel_path).open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def parse_claims_register() -> dict[str, tuple[int, str]]:
    """Map register claim ID (e.g. 'B1-04') to (1-based line number, raw line) in the main 7-column claim table."""
    lines = load_lines("publication/2026-12/CLAIMS_REGISTER.md")
    out: dict[str, tuple[int, str]] = {}
    row_re = re.compile(
        r"^\|\s*([A-Z0-9]+-\d+)\s*\|\s*.*?\s*\|\s*(?:ESTABLISHED|MODEL_ASSUMPTION|DERIVATION|"
        r"CONDITIONAL_CONSTRUCTION|NUMERICAL_OBSERVATION|HYPOTHESIS|OPEN_QUESTION)\s*\|"
    )
    for idx, line in enumerate(lines, 1):
        m = row_re.match(line)
        if m and m.group(1) not in out:
            out[m.group(1)] = (idx, line)
    return out


def extract_json_blocks(md_text: str) -> list[Any]:
    blocks = re.findall(r"```json\n(.*?)\n```", md_text, flags=re.DOTALL)
    return [json.loads(b) for b in blocks]


CROSS_ROW_CLAIM_IDS: dict[tuple[str, str], str] = {
    ("I06", "c"): "B2-02",
    ("I12", "c"): "B4K-04",
    ("I14", "c"): "B4K-04",
}

CLAIM_ID_PREFIX_RE = re.compile(r"\b([A-Z][A-Z0-9]*-\d+)\b")


def extract_claim_id_hint(spec: dict[str, Any], item_id: str | None = None, role: str | None = None) -> str | None:
    """Extract an explicit claim-ID hint from CROSS_ROW_CLAIM_IDS or spec['d']."""
    if item_id is not None and role is not None and (item_id, role) in CROSS_ROW_CLAIM_IDS:
        return CROSS_ROW_CLAIM_IDS[(item_id, role)]
    desc = spec.get("d", "")
    if desc:
        m = CLAIM_ID_PREFIX_RE.search(desc)
        if m:
            return m.group(1)
    return None


def find_register_line_for_pattern(
    pattern: str,
    old_line: int,
    reg_id_hint: str | None,
    cr_lines: list[str],
    cr_by_id: dict[str, tuple[int, str]],
) -> tuple[bool, int | None, re.Match[str] | None, str]:
    """Check literal old_line first; if stale, resolve by claim ID or unique scan (fail loudly if ambiguous)."""
    if 1 <= old_line <= len(cr_lines):
        m_old = re.search(pattern, normalize_minus(cr_lines[old_line - 1]))
        if m_old:
            return True, old_line, m_old, "EXACT"

    # Resolve via explicit claim-ID hint if it matches
    if reg_id_hint and reg_id_hint in cr_by_id:
        cur_ln, cur_text = cr_by_id[reg_id_hint]
        m_cur = re.search(pattern, normalize_minus(cur_text))
        if m_cur:
            return False, cur_ln, m_cur, f"STALE_LINE(old={old_line},cur={cur_ln},shift={cur_ln - old_line:+d})"

    # Fallback: scan all register table rows for a UNIQUE match (never guess a line-shift constant)
    hits: list[tuple[str, int, re.Match[str]]] = []
    for cid, (ln, text) in cr_by_id.items():
        m_hit = re.search(pattern, normalize_minus(text))
        if m_hit:
            hits.append((cid, ln, m_hit))
    if len(hits) == 1:
        _, cur_ln, m_hit = hits[0]
        return False, cur_ln, m_hit, f"STALE_LINE(old={old_line},cur={cur_ln},shift={cur_ln - old_line:+d})"
    if len(hits) > 1:
        matched_ids = [cid for cid, _, _ in hits]
        raise ValueError(
            f"Ambiguous register pattern (old L{old_line}, hint={reg_id_hint!r}): "
            f"matched multiple claim IDs {matched_ids} for pattern {pattern!r}"
        )
    return False, None, None, f"UNRESOLVED(old={old_line})"


def eval_scalar_spec(
    spec: dict[str, Any],
    reg_id_hint: str | None,
    cr_lines: list[str],
    cr_by_id: dict[str, tuple[int, str]],
) -> tuple[float, str, bool, str, str]:
    """Return (value, resolved_locator, literal_locator_ok, locator_note, raw_token)."""
    rel_f = spec["f"]
    old_ln = spec["l"]
    pat = spec["re"]
    scale = float(spec.get("scale", 1.0))

    if rel_f == "publication/2026-12/CLAIMS_REGISTER.md":
        lit_ok, cur_ln, m, note = find_register_line_for_pattern(pat, old_ln, reg_id_hint, cr_lines, cr_by_id)
        if m is None or cur_ln is None:
            raise ValueError(f"Pattern not matched in {rel_f} (old L{old_ln}): {pat}")
        resolved_loc = f"{rel_f}:{cur_ln}"
    else:
        lines = load_lines(rel_f)
        if not (1 <= old_ln <= len(lines)):
            raise ValueError(f"Line out of range in {rel_f}:{old_ln}")
        m = re.search(pat, normalize_minus(lines[old_ln - 1]))
        if m is None:
            raise ValueError(f"Pattern not matched in {rel_f}:{old_ln}: {pat}")
        lit_ok = True
        note = "EXACT"
        resolved_loc = f"{rel_f}:{old_ln}"

    if "literal" in spec:
        val = float(spec["literal"])
        raw_tok = str(spec["literal"])
    else:
        raw_tok = m.group(1).rstrip(".")
        val = float(raw_tok) * scale
    return val, resolved_loc, lit_ok, note, raw_tok


def match_csv_row(rows: list[dict[str, str]], kv_list: list[str], rel_f: str) -> dict[str, str]:
    pairs = [(kv_list[i], kv_list[i + 1]) for i in range(0, len(kv_list), 2)]
    matched = [r for r in rows if all(r.get(k, "").strip() == v for k, v in pairs)]
    if len(matched) != 1:
        raise ValueError(f"Expected 1 row in {rel_f} for {pairs}, found {len(matched)}")
    return matched[0]


def eval_budget_spec(
    bspec: dict[str, Any],
    v_val: float,
    reg_id_hint: str | None,
    cr_lines: list[str],
    cr_by_id: dict[str, tuple[int, str]],
) -> tuple[float, str, bool, str]:
    """Evaluate a single budget entry; return (value, resolved_loc, literal_ok, loc_note)."""
    op = bspec["op"]
    rel_f = bspec["f"]
    scale = float(bspec.get("scale", 1.0))

    if op == "num":
        val, loc, lit_ok, note, _ = eval_scalar_spec(bspec, reg_id_hint, cr_lines, cr_by_id)
        return val, loc, lit_ok, note

    if op == "rel":
        rel_factor, loc, lit_ok, note, _ = eval_scalar_spec(bspec, reg_id_hint, cr_lines, cr_by_id)
        return rel_factor * abs(v_val), f"{loc} (x|v|)", lit_ok, note

    if op == "absdiff":
        old_ln = bspec["l"]
        pat = bspec["re"]
        if rel_f == "publication/2026-12/CLAIMS_REGISTER.md":
            lit_ok, cur_ln, m, note = find_register_line_for_pattern(pat, old_ln, reg_id_hint, cr_lines, cr_by_id)
            if m is None or cur_ln is None:
                raise ValueError(f"absdiff pattern not matched in {rel_f} (old L{old_ln}): {pat}")
            loc = f"{rel_f}:{cur_ln}"
        else:
            lines = load_lines(rel_f)
            m = re.search(pat, normalize_minus(lines[old_ln - 1]))
            if m is None:
                raise ValueError(f"absdiff pattern not matched in {rel_f}:{old_ln}: {pat}")
            lit_ok = True
            note = "EXACT"
            loc = f"{rel_f}:{old_ln}"
        a = float(m.group(1))
        b = float(m.group(2))
        return abs(a - b) * scale, loc, lit_ok, note

    if op in ("csvdiff", "csvpair"):
        rows = load_csv_rows(rel_f)
        r1 = match_csv_row(rows, bspec["rows"][0], rel_f)
        r2 = match_csv_row(rows, bspec["rows"][1], rel_f)
        col = bspec["col"]
        val = abs(float(r1[col]) - float(r2[col])) * scale
        loc = f"{rel_f} ({bspec['rows'][0]} vs {bspec['rows'][1]} col {col})"
        return val, loc, True, "EXACT"

    if op == "c1a_hfloor":
        rows = load_csv_rows(rel_f)
        col = bspec["col"]
        h01 = [r for r in rows if abs(float(r["alpha_b"])) < 1e-12 and abs(float(r["h"]) - 0.01) < 1e-12]
        worst = max(h01, key=lambda r: abs(float(r[col])))
        w_om = worst["omega"]
        w_R = worst["R"]
        h02 = [
            r for r in rows
            if abs(float(r["alpha_b"])) < 1e-12
            and r["omega"] == w_om
            and r["R"] == w_R
            and abs(float(r["h"]) - 0.02) < 1e-12
        ]
        if len(h02) != 1:
            raise ValueError(f"Expected 1 h=0.02 row for omega={w_om} R={w_R}, found {len(h02)}")
        val = abs(float(worst[col]) - float(h02[0][col]))
        loc = f"{rel_f} (omega={w_om}, R={w_R}, h=0.01 vs 0.02 col {col})"
        return val, loc, True, "EXACT"

    if op == "csvminus":
        rows = load_csv_rows(rel_f)
        r = match_csv_row(rows, bspec["rows"], rel_f)
        col = bspec["col"]
        base_val = float(r[col])
        mspec = bspec["minus"]
        mlines = load_lines(mspec["f"])
        mm = re.search(mspec["re"], normalize_minus(mlines[mspec["l"] - 1]))
        if mm is None:
            raise ValueError(f"csvminus pattern not matched in {mspec['f']}:{mspec['l']}")
        sub_val = (10.0 ** int(mm.group(1))) if mspec.get("pow10") else float(mm.group(1))
        val = base_val - sub_val
        loc = f"{rel_f} ({bspec['rows']} col {col}) - {mspec['f']}:{mspec['l']}"
        return val, loc, True, "EXACT"

    if op == "csvratiodiff":
        rows = load_csv_rows(rel_f)
        col = bspec["col"]
        r0 = float(match_csv_row(rows, bspec["rows"][0], rel_f)[col])
        r1 = float(match_csv_row(rows, bspec["rows"][1], rel_f)[col])
        r2 = float(match_csv_row(rows, bspec["rows"][2], rel_f)[col])
        r3 = float(match_csv_row(rows, bspec["rows"][3], rel_f)[col])
        val = abs((r0 / r1) - (r2 / r3)) * scale
        loc = f"{rel_f} (ratio {bspec['rows'][0]}/{bspec['rows'][1]} vs {bspec['rows'][2]}/{bspec['rows'][3]} col {col})"
        return val, loc, True, "EXACT"

    raise ValueError(f"Unknown budget op: {op}")


def verify_anchor(anchor: dict[str, Any], target_v: float) -> tuple[bool, float]:
    rel_f = anchor["f"]
    rows = load_csv_rows(rel_f)
    col = anchor["col"]
    scale = float(anchor.get("scale", 1.0))
    offset = float(anchor.get("offset", 0.0))
    r1 = match_csv_row(rows, anchor["row"], rel_f)
    if "ratio" in anchor:
        r2 = match_csv_row(rows, anchor["ratio"], rel_f)
        aval = (float(r1[col]) / float(r2[col])) * scale + offset
    else:
        aval = float(r1[col]) * scale + offset
    # B6D-23 (I26) uses absvalue=true on -0.2402%
    diff = min(abs(aval - target_v), abs(abs(aval) - target_v))
    ok = diff <= float(anchor["atol"])
    return ok, aval


def classify(margin: float, figs: list[tuple[str, float]], allowed_kinds: frozenset[str]) -> tuple[float | None, str]:
    vals = [val for kind, val in figs if kind in allowed_kinds]
    if not vals:
        return None, "NO-BUDGET-STATED"
    bmax = max(vals)
    return bmax, ("MARGIN-EXCEEDS-STATED-BUDGET" if margin > bmax else "MARGIN-WITHIN-STATED-BUDGET")


def fmt_g(x: float | None) -> str:
    if x is None:
        return ""
    return f"{x:.6g}"


def approx_eq(a: float | None, b_str: str, rtol: float = 1e-5, atol: float = 1e-15) -> bool:
    if a is None:
        return b_str in ("", "—", "-")
    if b_str in ("", "—", "-"):
        return False
    b = float(normalize_minus(b_str))
    return math.isclose(a, b, rel_tol=rtol, abs_tol=atol)


def exact_decimal_str_eq(raw_tok: str, printed_str: str) -> bool:
    """Check whether printed_str preserves all significant digits of raw_tok (ignoring trailing zeros)."""
    try:
        return Decimal(normalize_minus(raw_tok)) == Decimal(normalize_minus(printed_str))
    except Exception:
        return False


def parse_tr_tables() -> tuple[dict[str, dict[str, str]], dict[str, dict[str, str]]]:
    """Parse printed §8.3 and §8.3a markdown tables from TECHNICAL_REPORT.md for comparison."""
    lines = TR_PATH.read_text(encoding="utf-8").splitlines()
    s83: dict[str, dict[str, str]] = {}
    s83a: dict[str, dict[str, str]] = {}
    for ln in range(851, 880):
        parts = [p.strip() for p in lines[ln - 1].strip().strip("|").split("|")]
        item_id = parts[0]
        # B primary column may look like "4.76e-06 (G)" or "—"
        b_col = parts[6].split()[0] if parts[6] != "—" else ""
        supp_parts = [x.strip() for x in parts[8].split("/")]
        b_supp = supp_parts[0].split()[0] if supp_parts[0] != "—" else ""
        supp_lbl = supp_parts[1]
        s83[item_id] = {
            "line": str(ln),
            "v": parts[3],
            "c": parts[4],
            "m": parts[5],
            "B": b_col,
            "label": parts[7],
            "B_all": b_supp,
            "supp_label": supp_lbl,
        }
    for ln in range(891, 911):
        parts = [p.strip() for p in lines[ln - 1].strip().strip("|").split("|")]
        key = parts[0]  # e.g. PH-A/I16
        s83a[key] = {
            "line": str(ln),
            "frozen_label": parts[1],
            "m": parts[2],
            "B": "" if parts[3] == "—" else parts[3],
            "label": parts[4],
            "note": parts[5],
        }
    return s83, s83a


def main() -> int:
    cr_lines = load_lines("publication/2026-12/CLAIMS_REGISTER.md")
    cr_by_id = parse_claims_register()
    prereg_items = extract_json_blocks(PREREG_PATH.read_text(encoding="utf-8"))[0]
    ph_blocks = extract_json_blocks(POSTHOC_PATH.read_text(encoding="utf-8"))
    ph_items = ph_blocks[0] + ph_blocks[1]

    # Printed tables (for comparison only — never used as inputs to recomputation)
    tr_s83, tr_s83a = parse_tr_tables()
    printed_table_csv = {r["id"]: r for r in load_csv_rows("data/lab/d2_report/section8/table.csv")}
    printed_ph_csv = {f"{r['reading']}/{r['id']}": r for r in load_csv_rows("data/lab/d2_report/section8/posthoc.csv")}

    out_rows: list[dict[str, str]] = []
    primary_state: dict[str, dict[str, Any]] = {}

    # 1. Recompute all 29 primary items (I01-I29)
    for item in prereg_items:
        iid = item["id"]
        reg_id = item["reg"]

        v_hint = extract_claim_id_hint(item["v"], iid, "v") or reg_id
        v_raw, v_loc, v_lit_ok, v_loc_note, v_tok = eval_scalar_spec(item["v"], v_hint, cr_lines, cr_by_id)
        if item.get("absvalue"):
            v_val = abs(v_raw)
            v_tok_eff = v_tok.lstrip("-")
        else:
            v_val = v_raw
            v_tok_eff = v_tok

        c_hint = extract_claim_id_hint(item["c"], iid, "c") or reg_id
        c_val, c_loc, c_lit_ok, c_loc_note, c_tok = eval_scalar_spec(item["c"], c_hint, cr_lines, cr_by_id)
        margin = abs(v_val - c_val)

        figs: list[tuple[str, float]] = []
        b_locs: list[str] = []
        b_lit_ok = True
        b_loc_notes: list[str] = []
        for bspec in item["b"]:
            b_hint = extract_claim_id_hint(bspec) or reg_id
            bval, bloc, blok, bnote = eval_budget_spec(bspec, v_val, b_hint, cr_lines, cr_by_id)
            figs.append((bspec["k"], bval))
            b_locs.append(f"{bspec['k']}={fmt_g(bval)}@{bloc}")
            if not blok:
                b_lit_ok = False
                b_loc_notes.append(f"{bspec['k']}:{bnote}")

        b_prim, label = classify(margin, figs, PRIMARY_KINDS)
        b_all, supp_label = classify(margin, figs, ALL_KINDS)

        primary_state[iid] = {
            "reg": reg_id,
            "v": v_val,
            "c": c_val,
            "m": margin,
            "figs": figs,
            "bspecs": item["b"],
            "label": label,
            "v_loc": v_loc,
        }

        # Compare against printed TECHNICAL_REPORT.md §8.3 and table.csv
        tr_row = tr_s83[iid]
        csv_row = printed_table_csv[iid]

        attrs: list[str] = []
        notes: list[str] = []

        if not (v_lit_ok and c_lit_ok and b_lit_ok):
            attrs.append("locator")
            notes.append(f"stale_CLAIMS_REGISTER_locator({v_loc_note})")

        # Numeric comparisons against printed TR and table.csv
        if not (approx_eq(v_val, tr_row["v"]) and approx_eq(v_val, csv_row["value"])):
            attrs.append("value")
            notes.append(f"v_diff(recomp={v_val!r},tr={tr_row['v']},csv={csv_row['value']})")
        elif not exact_decimal_str_eq(v_tok_eff, tr_row["v"]):
            # 6-sig-fig formatting truncated a 7+ digit primary token (e.g. I05, I09, I10)
            if not item["v"].get("scale"):
                attrs.append("rounding")
                # Check if printed |v_printed - c_printed| disagrees with printed m
                m_from_printed = abs(float(tr_row["v"]) - float(tr_row["c"]))
                if not math.isclose(m_from_printed, float(tr_row["m"]), rel_tol=1e-4, abs_tol=1e-15):
                    notes.append(
                        f"printed_v_6sigfig_truncation({v_tok_eff}->{tr_row['v']}); "
                        f"printed |v-c|={m_from_printed:.6g} != printed m={tr_row['m']}"
                    )
                else:
                    notes.append(f"printed_v_6sigfig_truncation({v_tok_eff}->{tr_row['v']})")

        if not (approx_eq(c_val, tr_row["c"]) and approx_eq(c_val, csv_row["cutoff"])):
            attrs.append("cutoff")
            notes.append(f"c_diff(recomp={c_val!r},tr={tr_row['c']},csv={csv_row['cutoff']})")

        if not (approx_eq(margin, tr_row["m"]) and approx_eq(margin, csv_row["margin"])):
            attrs.append("value")
            notes.append(f"m_diff(recomp={margin!r},tr={tr_row['m']},csv={csv_row['margin']})")

        if not (approx_eq(b_prim, tr_row["B"]) and approx_eq(b_prim, csv_row["budget_primary"])):
            attrs.append("budget_figure")
            notes.append(f"B_diff(recomp={b_prim!r},tr={tr_row['B']},csv={csv_row['budget_primary']})")

        if not (approx_eq(b_all, tr_row["B_all"]) and approx_eq(b_all, csv_row["budget_all"])):
            attrs.append("budget_figure")
            notes.append(f"B_all_diff(recomp={b_all!r},tr={tr_row['B_all']},csv={csv_row['budget_all']})")

        if label != tr_row["label"] or label != csv_row["label"] or supp_label != tr_row["supp_label"] or supp_label != csv_row["supplementary_label"]:
            attrs.append("rule_application")
            notes.append(f"label_diff(recomp={label}/{supp_label},tr={tr_row['label']}/{tr_row['supp_label']})")

        # Deduplicate attrs preserving order
        attrs = list(dict.fromkeys(attrs))
        overall_status = "MATCH" if not attrs else "MISMATCH"
        num_lbl_status = "MATCH" if not [a for a in attrs if a != "locator"] else "MISMATCH"

        out_rows.append({
            "table": "8.3",
            "row_id": iid,
            "reg": reg_id,
            "tr_line": tr_row["line"],
            "primary_locator": f"v={v_loc}; c={c_loc}" + (f"; b=[{'; '.join(b_locs)}]" if b_locs else ""),
            "recomputed_v": f"{v_val:.12g}",
            "recomputed_c": f"{c_val:.12g}",
            "recomputed_m": f"{margin:.12g}",
            "recomputed_B": "" if b_prim is None else f"{b_prim:.12g}",
            "recomputed_label": label,
            "recomputed_B_all": "" if b_all is None else f"{b_all:.12g}",
            "recomputed_supp_label": supp_label,
            "printed_v": tr_row["v"],
            "printed_c": tr_row["c"],
            "printed_m": tr_row["m"],
            "printed_B": tr_row["B"],
            "printed_label": tr_row["label"],
            "status": overall_status,
            "numeric_and_label_status": num_lbl_status,
            "mismatch_attribution": "; ".join(attrs),
            "notes": "; ".join(notes),
        })

    # 2. Recompute all 20 post-hoc §8.3a rows
    for ph in ph_items:
        iid = ph["id"]
        reading = ph["reading"]
        key = f"{reading}/{iid}"
        base = primary_state[iid]
        drop_kinds = set(ph.get("drop_kinds", []))

        attrs = []
        notes = []

        # Verify anchor if present (PH-D and PH-A+D)
        anchor_note = ""
        if "anchor" in ph:
            a_ok, a_val = verify_anchor(ph["anchor"], base["v"])
            if not a_ok:
                attrs.append("value")
                notes.append(f"anchor_mismatch(csv={a_val:.12g},v={base['v']:.12g})")
            else:
                anchor_note = f"anchor_ok({ph['anchor']['f']}={a_val:.8g})"

        # Check every CLAIMS_REGISTER.md:<line> locator in posthoc.csv dropped_figures against its actual PREREG pattern
        csv_row = printed_ph_csv[key]
        tr_row = tr_s83a[key]
        dropped_bspecs = [bs for bs in base["bspecs"] if bs["k"] in drop_kinds]
        cited_cr_lines = [
            int(m.group(1))
            for m in re.finditer(r"publication/2026-12/CLAIMS_REGISTER\.md:(\d+)", csv_row["dropped_figures"])
        ]
        if cited_cr_lines:
            cr_dropped_bspecs = [
                bs for bs in dropped_bspecs if bs.get("f") == "publication/2026-12/CLAIMS_REGISTER.md"
            ]
            if len(cited_cr_lines) != len(cr_dropped_bspecs):
                attrs.append("locator")
                notes.append(
                    f"dropped_register_locator_count_mismatch(csv={len(cited_cr_lines)},spec={len(cr_dropped_bspecs)})"
                )
            else:
                for cited_ln, bs in zip(cited_cr_lines, cr_dropped_bspecs):
                    b_hint = extract_claim_id_hint(bs) or base["reg"]
                    lit_ok, cur_ln, m_hit, loc_note = find_register_line_for_pattern(
                        bs["re"], cited_ln, b_hint, cr_lines, cr_by_id
                    )
                    if not lit_ok or m_hit is None:
                        attrs.append("locator")
                        notes.append(f"stale_posthoc_dropped_locator({bs['k']}:{loc_note})")

        figs = [(k, val) for k, val in base["figs"] if k not in drop_kinds]
        added_locs: list[str] = []
        for bspec in ph.get("add", []):
            b_hint = extract_claim_id_hint(bspec) or base["reg"]
            bval, bloc, blok, bnote = eval_budget_spec(bspec, base["v"], b_hint, cr_lines, cr_by_id)
            figs.append((bspec["k"], bval))
            added_locs.append(f"{bspec['k']}={fmt_g(bval)}@{bloc}")
            if not blok:
                attrs.append("locator")
                notes.append(f"stale_added_locator({bnote})")

        b_prim, ph_label = classify(base["m"], figs, PRIMARY_KINDS)

        if base["label"] != tr_row["frozen_label"] or base["label"] != csv_row["frozen_label"]:
            attrs.append("rule_application")
            notes.append(f"frozen_label_diff({base['label']} vs {tr_row['frozen_label']})")
        if not (approx_eq(base["m"], tr_row["m"]) and approx_eq(base["m"], csv_row["margin"])):
            attrs.append("value")
            notes.append(f"m_diff({base['m']!r} vs {tr_row['m']})")
        if not (approx_eq(b_prim, tr_row["B"]) and approx_eq(b_prim, csv_row["posthoc_budget_primary"])):
            attrs.append("budget_figure")
            notes.append(f"B_diff({b_prim!r} vs {tr_row['B']})")
        if ph_label != tr_row["label"] or ph_label != csv_row["posthoc_label"]:
            attrs.append("rule_application")
            notes.append(f"label_diff({ph_label} vs {tr_row['label']})")

        attrs = list(dict.fromkeys(attrs))
        overall_status = "MATCH" if not attrs else "MISMATCH"
        num_lbl_status = "MATCH" if not [a for a in attrs if a != "locator"] else "MISMATCH"
        if anchor_note:
            notes.append(anchor_note)

        out_rows.append({
            "table": "8.3a",
            "row_id": key,
            "reg": base["reg"],
            "tr_line": tr_row["line"],
            "primary_locator": ("; ".join(added_locs) if added_locs else f"drop={sorted(drop_kinds)} from {iid}"),
            "recomputed_v": f"{base['v']:.12g}",
            "recomputed_c": f"{base['c']:.12g}",
            "recomputed_m": f"{base['m']:.12g}",
            "recomputed_B": "" if b_prim is None else f"{b_prim:.12g}",
            "recomputed_label": ph_label,
            "recomputed_B_all": "",
            "recomputed_supp_label": "",
            "printed_v": "",
            "printed_c": "",
            "printed_m": tr_row["m"],
            "printed_B": tr_row["B"],
            "printed_label": tr_row["label"],
            "status": overall_status,
            "numeric_and_label_status": num_lbl_status,
            "mismatch_attribution": "; ".join(attrs),
            "notes": "; ".join(notes),
        })

    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = list(out_rows[0].keys())
    with OUT_CSV.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, lineterminator="\n")
        w.writeheader()
        w.writerows(out_rows)

    # Print concise summary
    n_tot = len(out_rows)
    n_match = sum(1 for r in out_rows if r["status"] == "MATCH")
    n_mis = n_tot - n_match
    n_num_match = sum(1 for r in out_rows if r["numeric_and_label_status"] == "MATCH")
    print(f"Recomputed {n_tot} rows (29 primary + 20 post-hoc): overall MATCH={n_match}, MISMATCH={n_mis}")
    print(f"Excluding stale CLAIMS_REGISTER.md line-shift locators: numeric_and_label MATCH={n_num_match}/{n_tot}")
    for r in out_rows:
        if r["numeric_and_label_status"] != "MATCH":
            print(f"  NON-LOCATOR DIFF: {r['row_id']} ({r['reg']}): attr=[{r['mismatch_attribution']}] | {r['notes']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
