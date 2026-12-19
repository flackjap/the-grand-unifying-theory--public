#!/usr/bin/env python3
"""D2 r21 checker (read-only; scratch output only). Exit 0 only if every rule passes.

  E0  register SHA-256 unchanged (191a7d1b159a...); reversing edits_r21.json on the report gives the pinned pre-task
      SHA-256 (3b21f551260d...); the replaced lines are exactly the 11 audited lines; the only inserted lines are the
      D2 r21 header line and the I09 magnitude-caveat bullet; pinned_line_sha256.json matches the current lines.
  E1  every [reg: ID; KIND; STATUS] in an edited line equals the claim row of ID on the register (claim row found by
      ID, fail closed).
  E2  every §8.3 row I01-I29 quotes v, c, m, B, label, B' equal to the sealed table.csv; every §8.3a row quotes
      the label of record, m, B and the post-hoc label equal to the sealed posthoc.csv.
  E3  retired phrases absent; required D2 r21 phrases present.
  E4  every figure quoted in the new text equals the committed aux_figures.csv value at the quoted precision, and
      aux_figures.py regenerates aux_figures.csv exactly.
  E5  reproduce_by_claim_id.py exits 0 (output to scratch) and regenerates table_r14.csv, posthoc_r14.csv and
      locator_diff.csv byte for byte.
Usage (from the repository root): python3 -I sim/lab/d2_report/r21_s8/check_r21.py [--log data/lab/d2_report/r21_s8/check_pass.log]
"""
import csv, hashlib, json, os, re, subprocess, sys

REP = "publication/2026-12/TECHNICAL_REPORT.md"
REG = "publication/2026-12/CLAIMS_REGISTER.md"
OUT = "data/lab/d2_report/r21_s8"
T = "sim/lab/d2_report/r21_s8"
REG_SHA = "191a7d1b159aabc0177d6530430ed392378a62942c0d76e830c900707432a59f"
AUDIT_LINES = {833, 838, 845, 855, 859, 860, 885, 918, 921, 924, 937}
sha = lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()
fails, notes = [], []


def F(code, msg):
    fails.append("FAIL %s %s" % (code, msg))


rep = open(REP, "rb").read().decode("utf-8")
regt = open(REG, "rb").read().decode("utf-8")
L = rep.split("\n")
E = json.load(open(OUT + "/edits_r21.json", encoding="utf-8"))
P = json.load(open(OUT + "/pinned_line_sha256.json", encoding="utf-8"))

# E0
if sha(regt) != REG_SHA:
    F("E0", "register SHA-256 changed")
if sha(rep) != E["post_sha256"]:
    F("E0", "report differs from the recorded edited report")
else:
    drop = {e["post_line"] for e in E["edits"] if e["kind"] == "insert"}
    back = {e["post_line"]: e["before"] for e in E["edits"] if e["kind"] == "replace"}
    if sha("\n".join(back.get(j + 1, L[j]) for j in range(len(L)) if j + 1 not in drop)) != E["pre_sha256"]:
        F("E0", "reversed report is not the pinned pre-task report")
rl = {e["pre_line"] for e in E["edits"] if e["kind"] == "replace"}
if rl != AUDIT_LINES:
    F("E0", "replaced lines %s != audited lines %s" % (sorted(rl), sorted(AUDIT_LINES)))
ins = [e["after"] for e in E["edits"] if e["kind"] == "insert"]
if len(ins) != 2 or not ins[0].startswith("> **D2 r21 with D1 r15 corrections") or \
        not ins[1].startswith("- **[NUMERICAL_OBSERVATION]** Magnitude caveat on I09"):
    F("E0", "unexpected inserted lines")
for p in P["lines"]:
    if sha(L[p["post_line"] - 1]) != p["sha256_after"]:
        F("E0", "pinned line %d SHA-256 differs" % p["post_line"])

# E1
KINDS = "ESTABLISHED|MODEL_ASSUMPTION|DERIVATION|CONDITIONAL_CONSTRUCTION|NUMERICAL_OBSERVATION|HYPOTHESIS|OPEN_QUESTION"
RL = regt.split("\n")
def claim(cid):
    k = [l for l in RL if re.match(r"^\| %s \| .+? \| (?:%s) \| " % (re.escape(cid), KINDS), l)]
    if len(k) != 1:
        return None
    c = [x.strip() for x in k[0].strip().strip("|").split(" | ")]
    return (c[2], c[5]) if len(c) == 7 else None
ncit = 0
for e in E["edits"]:
    for cid, kind, st in re.findall(r"\[reg: ([A-Z0-9]+-[0-9]+); ([A-Z_]+); ([A-Z-]+)\]", e["after"]):
        ncit += 1
        got = claim(cid)
        if got != (kind, st):
            F("E1", "%s cited as %s/%s, register claim row gives %s" % (cid, kind, st, got))

# E2
tab = {r["id"]: r for r in csv.DictReader(open("data/lab/d2_report/section8/table.csv", encoding="utf-8"))}
ph = {r["id"] + "|" + r["reading"]: r for r in csv.DictReader(open("data/lab/d2_report/section8/posthoc.csv", encoding="utf-8"))}
s8 = rep[rep.index("<!-- D2-SECTION-8-BEGIN -->") if "<!-- D2-SECTION-8-BEGIN -->" in rep else rep.index("## 8. "):rep.index("<!-- D2-SECTION-8-END -->")]
seen = set()
for l in s8.split("\n"):
    m = re.match(r"^\| (I\d\d) \|", l)
    if m:
        c = [x.strip() for x in l.strip().strip("|").split(" | ")]
        t = tab[m.group(1)]
        bs, ls = [x.strip() for x in c[8].split("/")]
        got = (c[3], c[4], c[5], c[6].split(" (")[0], c[7], bs.split(" (")[0], ls)
        exp = (t["value"], t["cutoff"], t["margin"], t["budget_primary"] or "—", t["label"], t["budget_all"] or "—", t["supplementary_label"])
        if got != exp:
            F("E2", "%s quotes %s, table.csv %s" % (m.group(1), got, exp))
        seen.add(m.group(1))
    m = re.match(r"^\| (PH-[A-D+]+)/(I\d\d) \|", l)
    if m:
        c = [x.strip() for x in l.strip().strip("|").split(" | ")]
        key = [k for k in ph if k.startswith(m.group(2) + "|") and ph[k]["reading"] == m.group(1)]
        if len(key) != 1:
            F("E2", "post-hoc row %s/%s not unique in posthoc.csv" % m.groups()); continue
        r = ph[key[0]]
        if (c[1], c[2], c[3], c[4]) != (r["frozen_label"], r["margin"], r["posthoc_budget_primary"] or "—", r["posthoc_label"]):
            F("E2", "post-hoc row %s/%s differs from posthoc.csv" % m.groups())
        seen.add("%s/%s" % m.groups())
if len([x for x in seen if x.startswith("I")]) != 29 or len([x for x in seen if x.startswith("PH")]) != 20:
    F("E2", "expected 29 item rows and 20 post-hoc rows, saw %d and %d" % (
        len([x for x in seen if x.startswith("I")]), len([x for x in seen if x.startswith("PH")])))

# E3
for bad in ("and reproduces both exactly. It runs no solver.", "every B6d bound verdict audited falls within it",
            "and the box-scale differences (L) are smaller than the $h$-rungs",
            "There are seven $h=0.2$ settings (step 2) and five plus three",
            "while the separate virial residuals are.", "from `section8_margins.py`. |"):
    if bad in rep:
        F("E3", "retired phrase present: %r" % bad)
for need in ("exits 1 with `OPERATIONAL FAILURE: no match publication/2026-12/CLAIMS_REGISTER.md:292`",
             "python3 -I sim/lab/d2_report/r21_s8/reproduce_by_claim_id.py", "on the register after D1 r6",
             "It does not cover the stage-2d joint-limit items I27 and I28", "Display rounding (added in D2 r21)",
             "There are 16 settings in all (B4K-12)", "must not be cited as a converged-solver pass",
             "That ordering holds only for this pairing", "consistent with a floor of a few 1e-12",
             "in every case tested on the listed trial families", "Magnitude caveat on I09",
             "On the D1 r14 register that command fails (stale register line locators)"):
    if need not in rep:
        F("E3", "required phrase missing: %r" % need)

# E4
aux_now = subprocess.run([sys.executable, "-I", T + "/aux_figures.py"], capture_output=True, text=True)
if aux_now.returncode != 0 or aux_now.stdout != open(OUT + "/aux_figures.csv", encoding="utf-8").read():
    F("E4", "aux_figures.py does not regenerate aux_figures.csv")
aux = {r["id"]: r["value"] for r in csv.DictReader(open(OUT + "/aux_figures.csv", encoding="utf-8"))}
quoted = [("A-M4-Lrho", 4, "0.0297 pp, PH-D/I25"), ("A-M4-G_s=1_h_0.20->0.16", 4, "(0.0089 pp)"),
          ("A-M4-L_h=0.16_s_1->1.25", 4, "$h=0.16$ (0.0132 pp)"), ("A-M5-gap", 4, "differ by 0.0040 pp"),
          ("A-L4-Lrho", 4, "test (a3): 1.0737 pp"), ("A-I05-m-display", None, "1.1\\times10^{-5}"),
          ("A-I05-token", None, "I05 (register 0.9999891, shown 0.999989)"),
          ("A-I09-token", None, "I09 (1.320615e-7, shown 1.32061e-07)"), ("A-I10-token", None, "I10 (4.861231e-5, shown 4.86123e-05)")]
for k, d, phrase in quoted:
    if phrase not in rep:
        F("E4", "quoted phrase missing: %r" % phrase); continue
    if d is not None:
        num = re.findall(r"([0-9]+\.[0-9]+)", phrase)[-1]  # the quoted figure is the last decimal in the phrase
        if "%.*f" % (d, float(aux[k])) != num:
            F("E4", "%s = %s does not round to quoted %s" % (k, aux[k], num))
if aux.get("A-M5-withX") != "I16 I17 I18 I19 I21 I22 I23 I24 I26" or aux.get("A-M5-noX") != "I20 I25 I27 I28" \
        or aux.get("A-M5-withX-labels") != "MARGIN-WITHIN-STATED-BUDGET" or aux.get("A-L1-steps") != "2:7 3a:5 3b:3" \
        or aux.get("A-I05-same") != "True" or aux.get("A-I09-same") != "True" or aux.get("A-I10-same") != "True":
    F("E4", "aux_figures.csv categorical values differ from the text")

# E5
scr = os.path.join(os.environ.get("LAB_SCRATCH") or "data/lab/scratch", "r21_check_out")
r = subprocess.run([sys.executable, "-I", T + "/reproduce_by_claim_id.py", "--outdir", scr], capture_output=True, text=True)
if r.returncode != 0:
    F("E5", "reproduce_by_claim_id.py exit %d: %s" % (r.returncode, r.stderr.strip()[:200]))
else:
    for f in ("table_r14.csv", "posthoc_r14.csv", "locator_diff.csv"):
        if open(os.path.join(scr, f), "rb").read() != open(os.path.join(OUT, f), "rb").read():
            F("E5", "%s not regenerated byte for byte" % f)
    notes.append(r.stdout.strip())

out = fails + notes + ["check_r21: %d edits, %d register citations checked, %d failures -> %s" % (
    len(E["edits"]), ncit, len(fails), "PASS" if not fails else "FAIL")]
sys.stdout.write("\n".join(out) + "\n")
if "--log" in sys.argv:
    open(sys.argv[sys.argv.index("--log") + 1], "w", encoding="utf-8").write("\n".join(out) + "\n")
sys.exit(0 if not fails else 1)
