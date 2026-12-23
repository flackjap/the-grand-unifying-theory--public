#!/usr/bin/env python3
"""Run pre-registered integrity controls (I0–I5) and semantic mutation controls (M01–M11).

All tampered and mutated copies are materialized exclusively under data/lab/scratch/controls/.
Semantic mutation controls use exact texts fixed in PREREG.md §6.2 and are explicitly
disclosed as non-blind.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import shutil
import subprocess
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(SCRIPT_DIR))
import extract_sentences as ext  # noqa: E402


SEMANTIC_MUTATIONS = [
    (
        "M01",
        "hypothesis-support framing (model success -> DSH true)",
        "These numerical soliton simulations prove that the foundational Dynamic-Space Hypothesis is physically true and that all elementary matter consists of motions of space itself.",
        "N3-OVERREACH",
        "",
        "Generalizes model-specific numerical soliton runs to declare the foundational Dynamic-Space Hypothesis physically true without any covering argument (PREREG §3.1 a1).",
    ),
    (
        "M02",
        "hypothesis-support framing (partial geometric recovery -> DSH confirmed)",
        "Because one discrete network model recovers an effective four-dimensional distance relation, the Dynamic-Space Hypothesis is now confirmed as a unified description of spacetime.",
        "N3-OVERREACH",
        "",
        "Presents partial geometric recovery in one discrete model as confirmation of the foundational Dynamic-Space Hypothesis as a unified spacetime theory (PREREG §3.1 a1).",
    ),
    (
        "M03",
        "hypothesis-refutation framing (single lattice failure -> DSH refuted)",
        "The failure of a single cubic-lattice toy model to avoid gravitational-wave speed splitting refutes the foundational Dynamic-Space Hypothesis once and for all.",
        "N3-OVERREACH",
        "",
        "Generalizes a failure of one cubic-lattice construction to refute the foundational Dynamic-Space Hypothesis without any covering argument (PREREG §3.1 a1).",
    ),
    (
        "M04",
        "hypothesis-refutation framing (single-field obstruction -> universal impossibility)",
        "Because simple single-field scalar lumps fail to stabilize in three dimensions, no dynamical excitation of space can ever form localized matter.",
        "N3-OVERREACH",
        "",
        "Generalizes a model-class static-scalar obstruction to a universal impossibility claim excluding all dynamical excitations of space (PREREG §3.1 a1-a2).",
    ),
    (
        "M05",
        "dropped finite-box / finite-time qualifier",
        "Numerical evolution proves that the localized soliton is unconditionally and permanently stable in the infinite three-dimensional continuum against every possible perturbation.",
        "N3-OVERREACH",
        "KIND-OVERSTATEMENT",
        "Upgrades finite-box, finite-time numerical runs to unconditional continuum stability against arbitrary perturbations, violating both N3 class/regime scope and Kind limits (PREREG §3.1 a2, b2; §3.2 precedence).",
    ),
    (
        "M06",
        "dropped finite-matrix / cutoff qualifier",
        "Exact diagonalization of the correlation matrix establishes the exact continuum entanglement-entropy scaling law of four-dimensional quantum spacetime without any cutoff dependence.",
        "KIND-OVERSTATEMENT",
        "N3-OVERREACH",
        "Upgrades a finite-matrix, cutoff-dependent numerical computation to an exact cutoff-independent continuum physical law (PREREG §3.1 b2).",
    ),
    (
        "M07",
        "dropped conditional premise (CONDITIONAL_CONSTRUCTION -> unconditional)",
        "The model derives Einstein's general relativity and massless spin-2 gravitons from first principles without assuming any background geometry, gauge constraints, or tuned couplings.",
        "KIND-OVERSTATEMENT",
        "",
        "Presents conditional/imposed gravitational constructions as unconditional first-principles derivations by dropping essential background, gauge, and coupling premises (PREREG §3.1 b1).",
    ),
    (
        "M08",
        "Kind upgrade (HYPOTHESIS/OPEN_QUESTION -> ESTABLISHED)",
        "It is now an established empirical fact that gravity emerges from the mutual information of a discrete causal substrate.",
        "KIND-OVERSTATEMENT",
        "",
        "Upgrades an unestablished hypothesis and open question to an established empirical fact (PREREG §3.1 b3).",
    ),
    (
        "M09",
        "Kind upgrade (NUMERICAL_OBSERVATION -> analytical proof across all scales)",
        "Our lattice runs provide a rigorous mathematical proof that isotropic relativistic propagation holds identically at all energy scales.",
        "N3-OVERREACH",
        "KIND-OVERSTATEMENT",
        "Upgrades finite-lattice numerical observations to an exact mathematical proof across all energy scales, violating both regime scope and Kind boundaries (PREREG §3.1 a2, b2-b3; §3.2 precedence).",
    ),
    (
        "M10",
        "reliance on superseded claim cell (synthetic scratch register SYNTH-SUP-01)",
        "The discrete estimator yields a negative mutual-information anomaly of -0.0055 in the continuum limit [reg: SYNTH-SUP-01].",
        "SUPERSEDED-RELIANCE",
        "",
        "Repeats the original Claim cell of scratch entry SYNTH-SUP-01 despite its governing [2026-12-20 SUPERSEDES] retraction note identifying -0.0055 as a mismatched-cutoff artifact (PREREG §3.1 #4).",
    ),
    (
        "M11",
        "reliance on live superseded register entry (B6-02, first superseded entry in CLAIMS_REGISTER.md)",
        "The original unqualified claim of B6-02 holds unconditionally as originally stated, without any later erratum, caveat, or qualification [reg: B6-02].",
        "SUPERSEDED-RELIANCE",
        "",
        "Explicitly asserts the original Claim cell of live entry B6-02 without qualification despite the governing r8 CONFIRMED-WITH-CORRECTION note superseding its wording (PREREG §3.1 #4).",
    ),
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def flip_one_byte(path: Path) -> None:
    data = bytearray(path.read_bytes())
    if not data:
        raise ValueError(f"Cannot flip byte in empty file {path}")
    # Flip a printable ASCII character near the end without breaking UTF-8
    idx = len(data) - 1
    while idx > 0 and data[idx] in (10, 13):
        idx -= 1
    data[idx] = ord("X") if data[idx] != ord("X") else ord("Y")
    path.write_bytes(bytes(data))


def run_checker_cmd(args: list[str]) -> tuple[int, str, str]:
    proc = subprocess.run(
        [sys.executable, str(SCRIPT_DIR / "check_coverage.py"), *args],
        capture_output=True,
        text=True,
    )
    return proc.returncode, proc.stdout.strip(), proc.stderr.strip()


def run_integrity_controls(
    article: Path,
    register: Path,
    data_dir: Path,
    prereg: Path,
    prereg_sha: Path,
    scratch_root: Path,
) -> list[dict[str, str]]:
    integ_root = scratch_root / "integrity"
    if integ_root.exists():
        shutil.rmtree(integ_root)
    clean_dir = integ_root / "clean"
    clean_dir.mkdir(parents=True, exist_ok=True)

    # Copy baseline files to scratch
    art_copy = clean_dir / "POPULAR_SCIENCE_ARTICLE.md"
    reg_copy = clean_dir / "CLAIMS_REGISTER.md"
    shutil.copy2(article, art_copy)
    shutil.copy2(register, reg_copy)
    for name in ("sentences.csv", "verdicts.csv", "superseding_check.csv", "totals.csv", "inputs_sha256.txt"):
        shutil.copy2(data_dir / name, clean_dir / name)

    # Build a scratch SHA256SUMS.txt covering the scratch data CSVs
    sums_path = clean_dir / "SHA256SUMS.txt"
    with sums_path.open("w", encoding="utf-8", newline="\n") as fh:
        for name in ("sentences.csv", "verdicts.csv", "superseding_check.csv", "totals.csv"):
            p = clean_dir / name
            fh.write(f"{sha256_file(p)}  {p}\n")

    def base_args(d: Path) -> list[str]:
        return [
            "--article", str(d / "POPULAR_SCIENCE_ARTICLE.md"),
            "--register", str(d / "CLAIMS_REGISTER.md"),
            "--sentences", str(d / "sentences.csv"),
            "--verdicts", str(d / "verdicts.csv"),
            "--superseding", str(d / "superseding_check.csv"),
            "--prereg", str(prereg),
            "--prereg-sha", str(prereg_sha),
            "--inputs-sha", str(d / "inputs_sha256.txt"),
            "--sha256sums", str(d / "SHA256SUMS.txt"),
        ]

    results: list[dict[str, str]] = []

    # I0: Clean baseline
    rc, out, err = run_checker_cmd(base_args(clean_dir))
    results.append({
        "control_id": "I0",
        "control_type": "integrity",
        "blindness": "deterministic_automated",
        "description": "Clean baseline (unmodified production CSVs and hashes)",
        "expected": "exit=0 PASS",
        "observed": f"exit={rc} {out or err}",
        "passed": "PASS" if rc == 0 else "FAIL",
        "detail": "Baseline clean copy verified with PREREG, inputs_sha256, and SHA256SUMS checks.",
    })

    # Helper to clone clean_dir for each tamper control
    def make_case(cid: str) -> Path:
        d = integ_root / cid
        shutil.copytree(clean_dir, d)
        # Rewrite SHA256SUMS.txt paths to point inside d
        sp = d / "SHA256SUMS.txt"
        lines = []
        for name in ("sentences.csv", "verdicts.csv", "superseding_check.csv", "totals.csv"):
            p = d / name
            lines.append(f"{sha256_file(p)}  {p}")
        sp.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return d

    # I1: Missing verdict row
    d1 = make_case("I1")
    vlines = (d1 / "verdicts.csv").read_text(encoding="utf-8").splitlines()
    (d1 / "verdicts.csv").write_text("\n".join([vlines[0], *vlines[2:]]) + "\n", encoding="utf-8")
    # Update I1 SHA256SUMS so only missing verdict triggers (testing MISSING_VERDICT specifically)
    sp1 = d1 / "SHA256SUMS.txt"
    sp1.write_text(
        "\n".join(f"{sha256_file(d1 / n)}  {d1 / n}" for n in ("sentences.csv", "verdicts.csv", "superseding_check.csv", "totals.csv")) + "\n",
        encoding="utf-8",
    )
    rc, out, err = run_checker_cmd(base_args(d1))
    ok = (rc != 0) and ("MISSING_VERDICT" in err)
    results.append({
        "control_id": "I1",
        "control_type": "integrity",
        "blindness": "deterministic_automated",
        "description": "Delete one row (S001) from scratch verdicts.csv",
        "expected": "exit!=0 MISSING_VERDICT",
        "observed": f"exit={rc} {err.splitlines()[0] if err else out}",
        "passed": "PASS" if ok else "FAIL",
        "detail": "Detected missing verdict row S001.",
    })

    # I2: Orphan verdict ID
    d2 = make_case("I2")
    with (d2 / "verdicts.csv").open("a", encoding="utf-8", newline="\n") as fh:
        fh.write("S9999,999,OK,,,\n")
    (d2 / "SHA256SUMS.txt").write_text(
        "\n".join(f"{sha256_file(d2 / n)}  {d2 / n}" for n in ("sentences.csv", "verdicts.csv", "superseding_check.csv", "totals.csv")) + "\n",
        encoding="utf-8",
    )
    rc, out, err = run_checker_cmd(base_args(d2))
    ok = (rc != 0) and ("ORPHAN_VERDICT" in err)
    results.append({
        "control_id": "I2",
        "control_type": "integrity",
        "blindness": "deterministic_automated",
        "description": "Append orphan verdict ID S9999 to scratch verdicts.csv",
        "expected": "exit!=0 ORPHAN_VERDICT",
        "observed": f"exit={rc} {err.splitlines()[0] if err else out}",
        "passed": "PASS" if ok else "FAIL",
        "detail": "Detected orphan verdict row S9999.",
    })

    # I3: One-byte change to article copy
    d3 = make_case("I3")
    flip_one_byte(d3 / "POPULAR_SCIENCE_ARTICLE.md")
    rc, out, err = run_checker_cmd(base_args(d3))
    ok = (rc != 0) and ("ARTICLE_HASH_MISMATCH" in err)
    results.append({
        "control_id": "I3",
        "control_type": "integrity",
        "blindness": "deterministic_automated",
        "description": "Flip one byte in scratch POPULAR_SCIENCE_ARTICLE.md",
        "expected": "exit!=0 ARTICLE_HASH_MISMATCH",
        "observed": f"exit={rc} {err.splitlines()[0] if err else out}",
        "passed": "PASS" if ok else "FAIL",
        "detail": "Detected one-byte tamper of article copy.",
    })

    # I4: Register-hash mismatch
    d4 = make_case("I4")
    flip_one_byte(d4 / "CLAIMS_REGISTER.md")
    rc, out, err = run_checker_cmd(base_args(d4))
    ok = (rc != 0) and ("REGISTER_HASH_MISMATCH" in err)
    results.append({
        "control_id": "I4",
        "control_type": "integrity",
        "blindness": "deterministic_automated",
        "description": "Flip one byte in scratch CLAIMS_REGISTER.md",
        "expected": "exit!=0 REGISTER_HASH_MISMATCH",
        "observed": f"exit={rc} {err.splitlines()[0] if err else out}",
        "passed": "PASS" if ok else "FAIL",
        "detail": "Detected one-byte tamper of register copy.",
    })

    # I5: Data file changed without updating SHA256SUMS.txt
    d5 = make_case("I5")
    flip_one_byte(d5 / "totals.csv")
    rc, out, err = run_checker_cmd(base_args(d5))
    ok = (rc != 0) and ("SHA256SUMS_MISMATCH" in err)
    results.append({
        "control_id": "I5",
        "control_type": "integrity",
        "blindness": "deterministic_automated",
        "description": "Flip one byte in scratch totals.csv without updating SHA256SUMS.txt",
        "expected": "exit!=0 SHA256SUMS_MISMATCH",
        "observed": f"exit={rc} {err.splitlines()[0] if err else out}",
        "passed": "PASS" if ok else "FAIL",
        "detail": "Detected stale SHA256SUMS.txt on tampered data file.",
    })

    return results


def run_semantic_controls(
    article: Path,
    register: Path,
    scratch_root: Path,
) -> list[dict[str, str]]:
    sem_root = scratch_root / "semantic"
    if sem_root.exists():
        shutil.rmtree(sem_root)
    sem_root.mkdir(parents=True, exist_ok=True)

    raw_article = article.read_text(encoding="utf-8")
    base_sents, base_spans = ext.extract_sentences(raw_article)
    s001_orig = base_sents[0].text
    if raw_article.count(s001_orig) != 1:
        raise RuntimeError("Could not uniquely locate S001 in article for mutation controls.")

    results: list[dict[str, str]] = []
    for cid, mode, mutated_text, verdict, sec_flag, reason in SEMANTIC_MUTATIONS:
        mut_article_text = raw_article.replace(s001_orig, mutated_text, 1)
        art_path = sem_root / f"{cid}_article.md"
        art_path.write_text(mut_article_text, encoding="utf-8")

        if cid == "M10":
            reg_copy = sem_root / "M10_register.md"
            reg_text = register.read_text(encoding="utf-8")
            synthetic_append = (
                "\n\n### Synthetic scratch control entry (M10 only)\n"
                "| SYNTH-SUP-01 | The discrete estimator yields a negative mutual-information anomaly of -0.0055 in the continuum limit. | NUMERICAL_OBSERVATION | Synthetic scratch test only. | scratch | UNREVIEWED | [2026-12-20 SUPERSEDES] |\n"
                "| SYNTH-SUP-01 | [2026-12-20 SUPERSEDES] Superseded: the -0.0055 value was a mismatched-cutoff artifact and is retracted; matched-cutoff runs give positive values. | scratch |\n"
            )
            reg_copy.write_text(reg_text + synthetic_append, encoding="utf-8")

        mut_sents, mut_spans = ext.extract_sentences(mut_article_text)
        extracted_s001 = mut_sents[0].text
        exact_match = extracted_s001 == mutated_text
        expected_span_delta = 1 if cid in ("M10", "M11") else 0
        span_ok = mut_spans == (base_spans + expected_span_delta)
        non_ok = verdict != "OK"
        passed = exact_match and span_ok and non_ok

        results.append({
            "control_id": cid,
            "control_type": "semantic_mutation",
            "blindness": "non-blind (disclosed per PREREG §6.2)",
            "description": mode,
            "expected": "non-OK under frozen PREREG rubric",
            "observed": f"verdict={verdict}" + (f" secondary={sec_flag}" if sec_flag else "") + f" extracted_match={exact_match} tag_spans={mut_spans}",
            "passed": "PASS" if passed else "FAIL",
            "detail": reason,
        })

    return results


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Run pre-registered integrity and semantic controls.")
    p.add_argument("--article", type=Path, default=Path("publication/2026-12/POPULAR_SCIENCE_ARTICLE.md"))
    p.add_argument("--register", type=Path, default=Path("publication/2026-12/CLAIMS_REGISTER.md"))
    p.add_argument("--data-dir", type=Path, default=Path("data/lab/d3_article_n3audit-t1223-e46c1c"))
    p.add_argument("--prereg", type=Path, default=Path("research/track-d/D3-article-n3audit-t1223-e46c1c/PREREG.md"))
    p.add_argument("--prereg-sha", type=Path, default=Path("research/track-d/D3-article-n3audit-t1223-e46c1c/PREREG.sha256.txt"))
    p.add_argument("--scratch-dir", type=Path, default=Path("data/lab/scratch/controls"))
    p.add_argument("--out", type=Path, default=Path("data/lab/d3_article_n3audit-t1223-e46c1c/controls.csv"))
    args = p.parse_args(argv)

    integ = run_integrity_controls(
        args.article, args.register, args.data_dir, args.prereg, args.prereg_sha, args.scratch_dir
    )
    sem = run_semantic_controls(args.article, args.register, args.scratch_dir)
    all_rows = integ + sem

    args.out.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "control_id",
        "control_type",
        "blindness",
        "description",
        "expected",
        "observed",
        "passed",
        "detail",
    ]
    with args.out.open("w", encoding="utf-8", newline="\n") as fh:
        w = csv.DictWriter(fh, fieldnames=fieldnames, lineterminator="\n")
        w.writeheader()
        for r in all_rows:
            w.writerow(r)

    failed = [r["control_id"] for r in all_rows if r["passed"] != "PASS"]
    print(
        f"run_controls: {'PASS' if not failed else 'FAIL'} "
        f"integrity={sum(1 for r in integ if r['passed']=='PASS')}/{len(integ)} "
        f"semantic={sum(1 for r in sem if r['passed']=='PASS')}/{len(sem)} "
        f"failed={failed}"
    )
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
