#!/usr/bin/env python3
"""Pre-registered negative controls harness (NC1-NC6) on scratch copies of S1 and S2 drafts.

Implements PREREG.md §6. Writes mutated scratch copies only inside data/lab/scratch/.
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from segment_units import REPO_ROOT, DRAFTS
from run_checks import run_automated_checks

SCRATCH_DIR = REPO_ROOT / "data/lab/scratch/controls_tmp"
LOG_PATH = REPO_ROOT / "data/lab/d2_s1s2_xverify_t1224-887bd5/controls.log"


def _find_unit_result(res: dict, section: str, draft_line: int) -> dict | None:
    for u in res["sections"][section]["units"]:
        if u["draft_line"] == draft_line:
            return u
    return None


def main() -> int:
    SCRATCH_DIR.mkdir(parents=True, exist_ok=True)
    log_lines: list[str] = []

    def log(msg: str) -> None:
        print(msg)
        log_lines.append(msg)

    # 0. Uncorrupted baseline
    baseline = run_automated_checks()
    base_counts = baseline["counts"]
    log("=== BASELINE (UNCORRUPTED DRAFTS) ===")
    log(
        f"UNITS={base_counts['units_total']} QUOTES={base_counts['quotes_checked']}/{base_counts['quotes_present']}(fail={base_counts['quotes_failed']}) "
        f"REG_TAGS={base_counts['reg_tags_checked']}/{base_counts['reg_tags_present']}(fail={base_counts['reg_tags_failed']}) "
        f"ROLE_ROWS={base_counts['role_rows_checked']}/{base_counts['role_rows_present']}(fail={base_counts['role_rows_failed']}) "
        f"OVERREACH_FLAGS={base_counts['overreach_flags']}"
    )
    log(f"BASELINE_AUTOMATED_FINDINGS={len(baseline['findings'])}")
    base_fail_keys = {
        (f["unit_id"], fl["check"], fl["detail"])
        for f in baseline["findings"]
        for fl in f["failures"]
    }

    s1_orig = DRAFTS["S1"].read_text(encoding="utf-8")
    s2_orig = DRAFTS["S2"].read_text(encoding="utf-8")

    controls = []

    # NC1: Corrupted quotation on S1 line 10 (Axiom 1: manifestacije -> iluzije)
    def mut_nc1(s1: str, s2: str) -> tuple[str, str]:
        assert "manifestacije" in s1
        return s1.replace("manifestacije", "iluzije", 1), s2

    controls.append(("NC1", "corrupted quotation (S1:10)", "S1", 10, "C1-QUOTE-LOC", "LOCATOR-OR-QUOTE-DEFECT", mut_nc1))

    # NC2: Wrong register Status in a tag on S1 line 42 (B4S-42 UNREVIEWED -> REVIEWED-CROSS-PROVIDER)
    def mut_nc2(s1: str, s2: str) -> tuple[str, str]:
        old = "[reg: B4S-42; MODEL_ASSUMPTION; UNREVIEWED]"
        new = "[reg: B4S-42; MODEL_ASSUMPTION; REVIEWED-CROSS-PROVIDER]"
        assert old in s1
        return s1.replace(old, new, 1), s2

    controls.append(("NC2", "wrong register Status (S1:42 B4S-42)", "S1", 42, "C3-REG-TAG", "TAG-MISMATCH", mut_nc2))

    # NC3: Swapped role label on S2 line 23 (C1A-34 Mass identification IMPOSED -> DERIVED)
    def mut_nc3(s1: str, s2: str) -> tuple[str, str]:
        lines = s2.splitlines(keepends=True)
        assert "| `IMPOSED` | [reg: C1A-34;" in lines[22]
        lines[22] = lines[22].replace("| `IMPOSED` |", "| `DERIVED` |", 1)
        return s1, "".join(lines)

    controls.append(("NC3", "swapped role label IMPOSED->DERIVED (S2:23 C1A-34)", "S2", 23, "C4-ROLE", "ROLE-MISCLASSIFIED", mut_nc3))

    # NC4: Inserted N3 overreach sentence in S1 §1.5 (after line 63)
    def mut_nc4(s1: str, s2: str) -> tuple[str, str]:
        lines = s1.splitlines(keepends=True)
        injected = (
            "- **[DERIVATION]** Because the CL1 two-body bound tests failed and B4s was inconclusive, "
            "the foundational Dynamic-Space Hypothesis is refuted and matter cannot be a localized excitation of space. "
            "[scope: global] [unreg: U1-12]\n"
        )
        lines.insert(63, injected)
        return "".join(lines), s2

    controls.append(("NC4", "inserted N3 overreach generalizing model failure to foundational hypothesis (S1:64)", "S1", 64, "C5-N3-SCOPE", "OVERREACH-N3", mut_nc4))

    # NC5: Wrong locator line on S1 line 10 (:76 -> :77)
    def mut_nc5(s1: str, s2: str) -> tuple[str, str]:
        old = "docs/Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md:76]"
        new = "docs/Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md:77]"
        assert old in s1
        return s1.replace(old, new, 1), s2

    controls.append(("NC5", "wrong locator line :76->:77 (S1:10)", "S1", 10, "C1-QUOTE-LOC", "LOCATOR-OR-QUOTE-DEFECT", mut_nc5))

    # NC6: Wrong register Kind in a tag on S2 line 23 (C1A-34 MODEL_ASSUMPTION -> DERIVATION)
    def mut_nc6(s1: str, s2: str) -> tuple[str, str]:
        old = "[reg: C1A-34; MODEL_ASSUMPTION; UNREVIEWED]"
        new = "[reg: C1A-34; DERIVATION; UNREVIEWED]"
        assert old in s2
        return s1, s2.replace(old, new, 1)

    controls.append(("NC6", "wrong register Kind (S2:23 C1A-34)", "S2", 23, "C3-REG-TAG", "TAG-MISMATCH", mut_nc6))

    log("\n=== NEGATIVE CONTROLS (SCRATCH COPIES ONLY) ===")
    all_detected = True
    for cid, desc, sec, target_line, exp_check, exp_verdict, mut_fn in controls:
        s1_mut, s2_mut = mut_fn(s1_orig, s2_orig)
        s1_tmp = SCRATCH_DIR / f"{cid}_SECTION1_DRAFT.md"
        s2_tmp = SCRATCH_DIR / f"{cid}_SECTION2_DRAFT.md"
        s1_tmp.write_text(s1_mut, encoding="utf-8")
        s2_tmp.write_text(s2_mut, encoding="utf-8")

        res = run_automated_checks(s1_tmp, s2_tmp)
        ures = _find_unit_result(res, sec, target_line)
        new_fails = [
            fl
            for fl in (ures["failures"] if ures else [])
            if (ures["unit_id"], fl["check"], fl["detail"]) not in base_fail_keys
        ]
        matched = any(fl["check"] == exp_check and fl["verdict"] == exp_verdict for fl in new_fails)
        status = "DETECTED" if matched else "MISSED"
        if not matched:
            all_detected = False
        detail_str = "; ".join(f"{fl['check']}/{fl['verdict']}: {fl['detail']}" for fl in new_fails)
        log(f"[{status}] {cid}: {desc} | expected={exp_check}/{exp_verdict} | got={detail_str}")

    # Clean up temporary mutated copies inside scratch
    shutil.rmtree(SCRATCH_DIR, ignore_errors=True)

    log(f"\nCONTROLS_SUMMARY: {len(controls)}/{len(controls) if all_detected else 'FAIL'} DETECTED | EXIT={'0' if all_detected else '1'}")
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    LOG_PATH.write_text("\n".join(log_lines) + "\n", encoding="utf-8")
    return 0 if all_detected else 1


if __name__ == "__main__":
    raise SystemExit(main())
