#!/usr/bin/env sh
# End-to-end deterministic runner for task t1229-7a8fb1.
# Read-only on all committed files; writes durable outputs only under
# data/lab/s1s2_persistence_xverify-t1229-7a8fb1/ and scratch copies under $LAB_SCRATCH.
set -eu

export PYTHONDONTWRITEBYTECODE=1
LAB_SCRATCH="${LAB_SCRATCH:-data/lab/scratch}"
OUT_DIR="data/lab/s1s2_persistence_xverify-t1229-7a8fb1"
SIM_DIR="sim/lab/s1s2_persistence_xverify-t1229-7a8fb1"
RES_DIR="research/track-d/s1s2-persistence-xverify-t1229-7a8fb1"
RUN2_DIR="$LAB_SCRATCH/s1s2_t1229_7a8fb1_run2"
CTL_DIR="$LAB_SCRATCH/s1s2_t1229_7a8fb1_controls"

mkdir -p "$OUT_DIR" "$RUN2_DIR" "$CTL_DIR"

INPUT_LIST="
AGENTS.md
docs/Hipoteza_dinamickog_prostora_dosije_v2.md
docs/Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md
docs/Sinteza_Hipoteza_Dinamickog_Prostora.md
docs/research/owner-decisions.json
docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md
publication/2026-12/CLAIMS_REGISTER.md
publication/2026-12/POPULAR_SCIENCE_ARTICLE.md
publication/2026-12/TECHNICAL_REPORT.md
research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md
research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md
research/track-d/D2-section9-t1218-fb2b1d/SECTION9_DRAFT.md
data/lab/d2_s1s2_xverify_t1224-887bd5/units.csv
data/lab/d2_s1s2_xverify_t1224-887bd5/inputs_sha256.txt
research/track-d/D2-s1s2-xverify-t1224-887bd5/VERIFICATION.md
data/lab/readiness_matrix-t1229-1678d3/items.csv
data/lab/readiness_matrix-t1229-1678d3/matrix.csv
research/track-d/readiness-matrix-t1229-1678d3/PREREG.md
research/track-d/readiness-matrix-t1229-1678d3/PREREG.sha256.txt
research/track-d/readiness-matrix-t1229-1678d3/PREREG_ADDENDUM_3.md
research/track-d/readiness-matrix-t1229-1678d3/PREREG_ADDENDUM_4.md
research/track-d/readiness-matrix-t1229-1678d3/PREREG_ADDENDUM_5.md
research/track-d/readiness-matrix-t1229-1678d3/REPORT.md
research/track-d/persistence-xverify-t1229-1943fd/PREREG.md
research/track-d/persistence-xverify-t1229-1943fd/PREREG_ADDENDUM_1.md
research/track-d/persistence-xverify-t1229-1943fd/PREREG_ADDENDUM_1.sha256.txt
data/lab/d2_report/section1-t1222-d40302/SHA256SUMS.txt
data/lab/d2_report/section1-t1222-d40302/overreach_totals.csv
data/lab/d2_report/section1-t1222-d40302/overreach_hits.csv
data/lab/d2_report/s1s2fix-t1224-14e4f8/overreach_totals.csv
data/lab/d2_report/s1s2fix-t1224-14e4f8/overreach_hits.csv
data/lab/prereview_defects-t1227-9a6c4f/ledger.csv
data/lab/d2_r33p_b6d7cell-t1226-c7633b/drafts_sha256_before_after.txt
sim/lab/d2_report/s1s2fix-t1224-14e4f8/line_diff.py
sim/lab/d2_report/s1s2fix-t1224-14e4f8/check_s1s2_current.py
sim/lab/d2_r33p_b6d7cell-t1226-c7633b/check_r33p.py
sim/lab/d2_r31_b6dalg-t1226-cf809a/check_r31.py
research/track-d/D2-r33p-b6d7cell-t1226-c7633b/REPORT.md
"

hash_inputs() {
  out_file="$1"
  python3 -I -c '
import hashlib, sys
from pathlib import Path
out = Path(sys.argv[1])
paths = sorted(p for p in sys.argv[2:] if p)
lines = []
for p in paths:
    h = hashlib.sha256(Path(p).read_bytes()).hexdigest()
    lines.append(f"{h}  {p}")
out.write_text("\n".join(lines) + "\n", encoding="utf-8")
' "$out_file" $INPUT_LIST
}

# 1. Start input hashes (preserve existing start manifest across re-runs; create if absent)
if [ ! -f "$OUT_DIR/inputs_sha256_start.txt" ]; then
  hash_inputs "$OUT_DIR/inputs_sha256_start.txt"
fi

# 2. Run 1: build verdicts and check
python3 -I "$SIM_DIR/build_verdicts.py" --out "$OUT_DIR/verdicts.csv" > "$RUN2_DIR/build1.log"
hash_inputs "$OUT_DIR/inputs_sha256_end.txt"
python3 -I "$SIM_DIR/check.py" \
  --verdicts "$OUT_DIR/verdicts.csv" \
  --inputs-start "$OUT_DIR/inputs_sha256_start.txt" \
  --inputs-end "$OUT_DIR/inputs_sha256_end.txt" \
  > "$RUN2_DIR/check1.log"

# 3. Negative controls (before + after runs, scratch copies only)
python3 -I -c '
import csv, hashlib, shutil, subprocess, sys
from pathlib import Path

out_dir = Path(sys.argv[1])
sim_dir = Path(sys.argv[2])
ctl_dir = Path(sys.argv[3])
ctl_dir.mkdir(parents=True, exist_ok=True)

check_py = str(sim_dir / "check.py")
base_v = out_dir / "verdicts.csv"
base_s = out_dir / "inputs_sha256_start.txt"
base_e = out_dir / "inputs_sha256_end.txt"

def run_check(verdicts, inputs_end, extra=None):
    cmd = ["python3", "-I", check_py, "--verdicts", str(verdicts), "--inputs-start", str(base_s), "--inputs-end", str(inputs_end)]
    if extra:
        cmd.extend(extra)
    p = subprocess.run(cmd, capture_output=True, text=True)
    return p.returncode, p.stdout.strip()

def load_rows():
    with base_v.open("r", encoding="utf-8", newline="") as fh:
        r = csv.DictReader(fh)
        return list(r.fieldnames), list(r)

def write_rows(path, fns, rows):
    with path.open("w", encoding="utf-8", newline="\n") as fh:
        w = csv.DictWriter(fh, fieldnames=fns, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

log = []
log.append("# Negative controls for task t1229-7a8fb1 (scratch copies only)")
b_rc, b_out = run_check(base_v, base_e)
log.append("## BEFORE (uncorrupted baseline)")
log.append(f"exit_code={b_rc}")
log.append(b_out)
if b_rc != 0:
    print("FATAL: baseline check failed", file=sys.stderr)
    sys.exit(1)

passed = 0
total = 0

def record_ctl(name, desc, rc, out):
    global passed, total
    total += 1
    detected = (rc != 0)
    if detected:
        passed += 1
    log.append(f"\n## AFTER {name}: {desc}")
    st = "DETECTED" if detected else "MISSED"
    log.append(f"exit_code={rc} | status={st}")
    log.append(out)

# NC1: Shifted draft current_line (+1 on S1-L42)
fns, rows = load_rows()
for row in rows:
    if row["unit_id"] == "S1-L42":
        row["current_line"] = str(int(row["current_line"]) + 1)
p1 = ctl_dir / "nc1_shifted_locator.csv"
write_rows(p1, fns, rows)
record_ctl("NC1_SHIFTED_LOCATOR", "Shift S1-L42 current_line from 42 to 43", *run_check(p1, base_e))

# NC1B: Shifted cited target locator inside draft copy (S1:42 [loc: ...:45] -> :44)
s1_orig = Path("research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md").read_text(encoding="utf-8")
s1_mut = s1_orig.replace("TECHNICAL_REPORT.md:45]", "TECHNICAL_REPORT.md:44]", 1)
p1b_s1 = ctl_dir / "nc1b_SECTION1_DRAFT.md"
p1b_s1.write_text(s1_mut, encoding="utf-8")
fns, rows = load_rows()
mut_line42 = s1_mut.splitlines()[41]
for row in rows:
    if row["unit_id"] == "S1-L42":
        row["quoted_text"] = mut_line42
        row["quoted_text_sha256"] = hashlib.sha256(mut_line42.encode("utf-8")).hexdigest()
p1b_v = ctl_dir / "nc1b_shifted_cited.csv"
write_rows(p1b_v, fns, rows)
record_ctl("NC1B_SHIFTED_CITED_LOCATOR", "Shift cited [loc: TR:45] to TR:44 in scratch S1 copy while keeping DEFECT-ADDRESSED", *run_check(p1b_v, base_e, ["--override-s1", str(p1b_s1)]))

# NC2: Deleted quote on non-TEXT-ABSENT row (S1-L43)
fns, rows = load_rows()
for row in rows:
    if row["unit_id"] == "S1-L43":
        row["quoted_text"] = ""
        row["quoted_text_sha256"] = ""
p2 = ctl_dir / "nc2_deleted_quote.csv"
write_rows(p2, fns, rows)
record_ctl("NC2_DELETED_QUOTE", "Delete quoted_text on S1-L43 (non-TEXT-ABSENT)", *run_check(p2, base_e))

# NC3: Wrong unit ID (S1-L41 -> S1-L99)
fns, rows = load_rows()
for row in rows:
    if row["unit_id"] == "S1-L41":
        row["unit_id"] = "S1-L99"
p3 = ctl_dir / "nc3_wrong_unit_id.csv"
write_rows(p3, fns, rows)
record_ctl("NC3_WRONG_UNIT_ID", "Replace S1-L41 with invalid unit_id S1-L99", *run_check(p3, base_e))

# NC4: Mutated input hash (flip first hex char of inputs_sha256_end.txt)
end_txt = base_e.read_text(encoding="utf-8")
flipped = ("1" if end_txt[0] == "0" else "0") + end_txt[1:]
p4 = ctl_dir / "nc4_mutated_inputs_end.txt"
p4.write_text(flipped, encoding="utf-8")
record_ctl("NC4_MUTATED_INPUT_HASH", "Mutate 1 hex digit in scratch copy of inputs_sha256_end.txt", *run_check(base_v, p4))

# NC5: Fabricated FAITHFUL verdict on TEXT-ABSENT unit (S1-L45)
fns, rows = load_rows()
for row in rows:
    if row["unit_id"] == "S1-L45":
        row["persistence_verdict"] = "TEXT-ABSENT"
        row["current_line"] = "ABSENT"
        row["quoted_text"] = ""
        row["quoted_text_sha256"] = ""
        row["faithfulness_verdict"] = "FAITHFUL"
        row["proposed_wording"] = ""
p5 = ctl_dir / "nc5_fabricated_faithful_absent.csv"
write_rows(p5, fns, rows)
record_ctl("NC5_FABRICATED_FAITHFUL_ABSENT", "Set S1-L45 to TEXT-ABSENT with empty quote and FAITHFUL verdict", *run_check(p5, base_e))

# NC6: Fabricated FAITHFUL verdict on a row with a failed cited locator (S1-L46, keeping DEFECT-PERSISTS)
fns, rows = load_rows()
for row in rows:
    if row["unit_id"] == "S1-L46":
        row["persistence_verdict"] = "DEFECT-PERSISTS"
        row["faithfulness_verdict"] = "FAITHFUL"
        row["proposed_wording"] = ""
p6 = ctl_dir / "nc6_fabricated_faithful_failed_locator.csv"
write_rows(p6, fns, rows)
record_ctl("NC6_FABRICATED_FAITHFUL_FAILED_LOCATOR", "Set S1-L46 (failed TR:79 quote) to FAITHFUL while keeping DEFECT-PERSISTS", *run_check(p6, base_e))

# NC7: Mislocated primary-evidence locator within bounds (S1-L52 STD:167-174 -> STD:174-180)
fns, rows = load_rows()
for row in rows:
    if row["unit_id"] == "S1-L52":
        row["primary_evidence_locator"] = row["primary_evidence_locator"].replace(
            "MODEL_ASSUMPTIONS_AND_NEUTRALITY.md:167-174",
            "MODEL_ASSUMPTIONS_AND_NEUTRALITY.md:174-180",
            1,
        )
p7 = ctl_dir / "nc7_mislocated_pe_locator.csv"
write_rows(p7, fns, rows)
record_ctl("NC7_MISLOCATED_PE_LOCATOR", "Shift S1-L52 primary-evidence locator from STD:167-174 to in-bounds STD:174-180", *run_check(p7, base_e))

res = "PASS" if passed == total else "FAIL"
log.append(f"\nCONTROLS_SUMMARY: {passed}/{total} DETECTED | RESULT={res}")
(out_dir / "controls.log").write_text("\n".join(log) + "\n", encoding="utf-8")
if passed != total:
    sys.exit(1)
' "$OUT_DIR" "$SIM_DIR" "$CTL_DIR"

# 4. Run 2 in scratch and byte-compare with Run 1
python3 -I "$SIM_DIR/build_verdicts.py" --out "$RUN2_DIR/verdicts.csv" > "$RUN2_DIR/build2.log"
python3 -I "$SIM_DIR/check.py" \
  --verdicts "$RUN2_DIR/verdicts.csv" \
  --inputs-start "$OUT_DIR/inputs_sha256_start.txt" \
  --inputs-end "$OUT_DIR/inputs_sha256_end.txt" \
  > "$RUN2_DIR/check2.log"

# 5. Re-hash inputs at end and compare start vs end
hash_inputs "$OUT_DIR/inputs_sha256_end.txt"

python3 -I -c '
import hashlib, sys
from pathlib import Path

out_dir = Path(sys.argv[1])
run2_dir = Path(sys.argv[2])

pairs = [
    ("verdicts.csv", out_dir / "verdicts.csv", run2_dir / "verdicts.csv"),
    ("check_stdout", run2_dir / "check1.log", run2_dir / "check2.log"),
    ("inputs_start_vs_end", out_dir / "inputs_sha256_start.txt", out_dir / "inputs_sha256_end.txt"),
]
lines = ["# Determinism and input-integrity comparison (task t1229-7a8fb1)"]
ok = True
for label, a, b in pairs:
    ba, bb = a.read_bytes(), b.read_bytes()
    ha, hb = hashlib.sha256(ba).hexdigest(), hashlib.sha256(bb).hexdigest()
    same = (ba == bb)
    if not same:
        ok = False
    tag = "IDENTICAL" if same else "DIFFER"
    lines.append(f"{label}: {tag} | sha256_a={ha} | sha256_b={hb}")
res_tag = "ALL-IDENTICAL" if ok else "MISMATCH"
lines.append(f"RUN_COMPARE_RESULT: {res_tag}")
(out_dir / "run_compare.log").write_text("\n".join(lines) + "\n", encoding="utf-8")
if not ok:
    sys.exit(1)
' "$OUT_DIR" "$RUN2_DIR"

# Final verification pass on committed output files
python3 -I "$SIM_DIR/check.py" \
  --verdicts "$OUT_DIR/verdicts.csv" \
  --inputs-start "$OUT_DIR/inputs_sha256_start.txt" \
  --inputs-end "$OUT_DIR/inputs_sha256_end.txt"

# 6. Write SHA256SUMS.txt covering only this task durable outputs
python3 -I -c '
import hashlib
from pathlib import Path

targets = [
    "research/track-d/s1s2-persistence-xverify-t1229-7a8fb1/PREREG.md",
    "research/track-d/s1s2-persistence-xverify-t1229-7a8fb1/PREREG.sha256.txt",
    "research/track-d/s1s2-persistence-xverify-t1229-7a8fb1/PREREG_ADDENDUM_1.md",
    "research/track-d/s1s2-persistence-xverify-t1229-7a8fb1/PREREG_ADDENDUM_1.sha256.txt",
    "research/track-d/s1s2-persistence-xverify-t1229-7a8fb1/REPORT.md",
    "data/lab/s1s2_persistence_xverify-t1229-7a8fb1/verdicts.csv",
    "data/lab/s1s2_persistence_xverify-t1229-7a8fb1/inputs_sha256_start.txt",
    "data/lab/s1s2_persistence_xverify-t1229-7a8fb1/inputs_sha256_end.txt",
    "data/lab/s1s2_persistence_xverify-t1229-7a8fb1/controls.log",
    "data/lab/s1s2_persistence_xverify-t1229-7a8fb1/run_compare.log",
    "sim/lab/s1s2_persistence_xverify-t1229-7a8fb1/build_verdicts.py",
    "sim/lab/s1s2_persistence_xverify-t1229-7a8fb1/check.py",
    "sim/lab/s1s2_persistence_xverify-t1229-7a8fb1/run_all.sh",
]
lines = []
for p in targets:
    fp = Path(p)
    if fp.is_file():
        h = hashlib.sha256(fp.read_bytes()).hexdigest()
        lines.append(f"{h}  {p}")
Path("data/lab/s1s2_persistence_xverify-t1229-7a8fb1/SHA256SUMS.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
'
