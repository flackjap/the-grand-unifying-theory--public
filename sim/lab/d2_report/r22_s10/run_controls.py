"""Negative controls for check_r22.py and register_fields.py on scratch copies (PREREG_R22 P5, PREREG_R22_REV1 Q4).
Each must be rejected with its named diagnostic.
Usage: python3 -I sim/lab/d2_report/r22_s10/run_controls.py   (writes copies under $LAB_SCRATCH only)"""
import os, subprocess, sys
S = os.path.join(os.environ.get("LAB_SCRATCH", "data/lab/scratch"), "r22_controls"); os.makedirs(S, exist_ok=True)
REP = "publication/2026-12/TECHNICAL_REPORT.md"; REG = "publication/2026-12/CLAIMS_REGISTER.md"
R0, G0 = open(REP).read(), open(REG).read()
CHK = "sim/lab/d2_report/r22_s10/check_r22.py"; RF = "sim/lab/d2_report/r22_s10/register_fields.py"
b4k22 = next(l for l in G0.split("\n") if l.startswith("| B4K-22 | **Q1 verdict"))
C = [
 ("C1 stage-2c verdict changed", "rep", "governing pre-registered verdict of record is NOT-REPRODUCED", "governing pre-registered verdict of record is REPRODUCED", "D5", CHK),
 ("C2 OD-013 marker removed", "rep", "; final wording pending OD-013.", ".", "C1", CHK),
 ("C3 G6 exclusion removed", "rep", "Excluded from this reproduction statement: the smaller-box test (c) failures at $R_0=36$ on G_r52 and G_z60, whose grids were not re-run (committed raw inputs reused). ", "", "C1", CHK),
 ("C4 G5 peak cited as binding", "rep", "Descriptive (R3) or post hoc, not binding: peak", "Also binding: peak", "D2", CHK),
 ("C5 full-entry claim for B4K-06", "rep", "Not a reproduction of the full entries B4K-06", "This is a reproduction of the full entries B4K-06", "D3", CHK),
 ("C6 number changed 1.9194->1.9195", "rep", "1.9194 ± 0.0303 pp (two-centre)", "1.9195 ± 0.0303 pp (two-centre)", "B3", CHK),
 ("C7 register Status cell changed (B6D-31)", "reg", "| UNREVIEWED | PN-B6D-R5 · r5 map: none (no record) · r6 map · r11 note", "| REVIEWED-SAME-PROVIDER | PN-B6D-R5 · r5 map: none (no record) · r6 map · r11 note", "F2", CHK),
 ("C8 line outside §10 changed", "rep", "## 11. Open problems", "## 11. Open problem", "F1", CHK),
 ("C9 G3 open gap altered", "rep", "| G3 | **[OPEN_QUESTION]** B4k step 3c", "| G3 | **[NUMERICAL_OBSERVATION]** B4k step 3c", "C2", CHK),
 ("C10 unchanged G4 row mutated (8 -> 99 items)", "rep", "all 8 pre-registered items", "all 99 pre-registered items", "F3", CHK),
 ("C11 unchanged U10-11 row mutated", "rep", "8 of 8 items", "99 of 99 items", "F3", CHK),
 ("C12 full-entry claim for B6C-12", "rep", "Not a reproduction of the full entries B6C-12", "This is a reproduction of the full entries B6C-12", "D3", CHK),
 ("C13 full-entry claim for B4S-01", "rep", "Not a reproduction of the full entries B4S-01", "This is a reproduction of the full entries B4S-01", "D3", CHK),
 ("C14 'OD-013 is resolved' in D1 r16 note body", "reg", "Still UNREVIEWED.", "Still UNREVIEWED. OD-013 is resolved.", "D1", CHK),
 ("C15 G6 never-re-run count changed 13 -> 18", "rep", "13 of 25 family rows have no re-execution record", "18 of 25 family rows have no re-execution record", "E2", CHK),
 ("C16 G6 P7-scope phrase removed", "rep", ", not that a family was never re-run", "", "C1", CHK),
 ("C17 G5 command reverted to direct g5_final.sh", "rep", "the G5 record is re-checked by `sh sim/lab/b4s/reexec_t1220-b1229c/packaging_check.sh <scratch dir>/verdict_table.csv`", "the G5 record is re-checked by `sh sim/lab/b4s/reexec_t1220-b1229c/g5_final.sh`", "D7", CHK),
 ("C18 LaTeX-bar register row B4K-22 mutated (register_fields.py)", "reg", b4k22, b4k22[:-1] + " x |", "CHANGED B4K-22", RF),
]
bad = 0
for name, which, old, new, code, prog in C:
    src = R0 if which == "rep" else G0
    assert src.count(old) >= 1, name
    mod = src.replace(old, new, 1)
    rp, gp = os.path.join(S, "rep.md"), os.path.join(S, "reg.md")
    open(rp, "w").write(mod if which == "rep" else R0); open(gp, "w").write(mod if which == "reg" else G0)
    args = [rp, gp] if prog == CHK else [gp]
    p = subprocess.run([sys.executable, "-I", prog] + args, capture_output=True, text=True)
    tag = code if code.startswith("CHANGED") else f"FAIL {code}"
    hit = p.returncode != 0 and tag in p.stdout
    bad += not hit
    first = next((l for l in p.stdout.splitlines() if l.startswith(tag)), p.stdout.splitlines()[0] if p.stdout else p.stderr[-120:])
    print(f"{'REJECTED' if hit else 'NOT-REJECTED'} {name}: exit {p.returncode}; expected {code}; {first[:140]}")
print(f"controls: {len(C) - bad}/{len(C)} rejected with the named diagnostic -> {'PASS' if not bad else 'FAIL'}")
sys.exit(1 if bad else 0)
