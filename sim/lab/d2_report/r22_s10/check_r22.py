"""D2 r22 / D1 r16 checker (revision 1). Usage: python3 -I sim/lab/d2_report/r22_s10/check_r22.py [report] [register]
Exit 0 iff PREREG_R22 P4 (a)-(f) and PREREG_R22_REV1 Q3 (g)-(j) hold ((k) is register_fields.py).
Reads committed files only; no computation beyond counting CSV rows and summing committed timing fields."""
import csv, hashlib, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from numtok import numbers

D = "data/lab/d2_report/r22_s10/"
E = json.load(open(D + "edits_r22.json"))
rep = sys.argv[1] if len(sys.argv) > 1 else "publication/2026-12/TECHNICAL_REPORT.md"
reg = sys.argv[2] if len(sys.argv) > 2 else "publication/2026-12/CLAIMS_REGISTER.md"
R = open(rep).read(); G = open(reg).read()
RL = R.split("\n"); GL = G.split("\n")
fails = []
def fail(code, msg): fails.append(f"FAIL {code} {msg}")
def sha(s): return hashlib.sha256(s.encode()).hexdigest()

# P0 pre-registration hashes
for p in ("PREREG_R22", "PREREG_R22_REV1"):
    h = hashlib.sha256(open(D + p + ".md", "rb").read()).hexdigest()
    if open(D + p + ".sha256").read().split()[0] != h: fail("P0", p + " hash mismatch")
# (a) changed lines present verbatim
for l in E["report_changed_lines"]:
    if l not in RL: fail("A1", "report line missing/altered: " + l[:70])
for l in E["register_added_lines"]:
    if l and l not in GL: fail("A2", "register line missing/altered: " + l[:70])
# (b) declared tokens: in source file and in the row; declared paths exist
rows = {k: next((l for l in RL if l.startswith("| " + k + " |")), "") for k in E["row_tokens"]}
for k, toks in E["row_tokens"].items():
    for tok, src in toks:
        try: s = open(src).read()
        except OSError: fail("B1", f"{k}: source missing {src}"); continue
        if tok not in s: fail("B2", f"{k}: token {tok!r} not in {src}")
        chk = tok.split("=")[1] + " `" if tok.startswith("ref=") else tok
        if chk not in rows[k] and not tok.startswith("not**"): fail("B3", f"{k}: declared token {tok!r} absent from row (changed number?)")
for path in re.findall(r"`((?:research|data|sim)/[^`*<>]+?)`", "\n".join(E["report_changed_lines"] + E["register_added_lines"])):
    if not os.path.exists(path): fail("B4", "path not found: " + path)
# (e) inventory counts recomputed from the committed CSVs (needed by (j))
P = "data/lab/repro_g6_t1220-930aba/"
inv = list(csv.DictReader(open(P + "inventory.csv"))); alr = {(x["prefix"], x["family_source"]): x for x in csv.DictReader(open(P + "inventory_all_records.csv"))}
ent = list(csv.DictReader(open(P + "inventory_entries.csv")))
def kinds(fams):
    ids = {i for x in fams for i in (x["covered_ids"] + " " + x["uncovered_ids"]).split()}
    ks = [e["kind"] for e in ent if e["id"] in ids]
    return ks.count("NUMERICAL_OBSERVATION"), ks.count("CONDITIONAL_CONSTRUCTION"), len(ks)
n = [x for x in inv if x["label"] == "NOT-RE-RUN"]
w = [x for x in n if alr[(x["prefix"], x["family_source"])]["label_all_records"].startswith(("REPRODUCED", "NOT-REPRODUCED"))]
z = [x for x in inv if alr[(x["prefix"], x["family_source"])]["label_all_records"] in ("NO-RECORD-FOUND", "CROSS-VERIFIED-ONLY")]
no_, cc_, nent = kinds(n); nz, cz, _ = kinds(z)
calc = {"p7": {"rows": len(inv), "not_re_run": len(n), "draft_cited": sum(int(x["n_draft_cited"]) for x in n),
               "numkind": sum(int(x["n_numerical"]) for x in n), "numobs": no_, "cc": cc_},
        "p7_with_record": {"rows": len(w), "draft_cited": sum(int(x["n_draft_cited"]) for x in w), "numkind": sum(int(x["n_numerical"]) for x in w)},
        "all_records_none": {"rows": len(z), "no_record_found": sum(alr[(x["prefix"], x["family_source"])]["label_all_records"] == "NO-RECORD-FOUND" for x in z),
                             "cross_verified_only": sum(alr[(x["prefix"], x["family_source"])]["label_all_records"] == "CROSS-VERIFIED-ONLY" for x in z),
                             "draft_cited": sum(int(x["n_draft_cited"]) for x in z), "numkind": sum(int(x["n_numerical"]) for x in z),
                             "numobs": nz, "cc": cz, "prefixes": sorted({x["prefix"] for x in z})}}
if nent != calc["p7"]["draft_cited"]: fail("E0", f"inventory_entries.csv covers {nent} of {calc['p7']['draft_cited']} P7 NOT-RE-RUN entries")
if calc != E["inventory"]: fail("E1", f"inventory counts {calc} != declared {E['inventory']}")
a, b, c = calc["p7"], calc["p7_with_record"], calc["all_records_none"]
want = [f"{a['not_re_run']} of {a['rows']} family rows are NOT-RE-RUN, carrying {a['draft_cited']} draft-cited entries, {a['numkind']} of them numerical or conditional (`n_numerical`: {a['numobs']} NUMERICAL_OBSERVATION, {a['cc']} CONDITIONAL_CONSTRUCTION)",
        f"of those {a['not_re_run']} rows ({b['draft_cited']} draft-cited entries, {b['numkind']} numerical or conditional) are the families whose re-execution records are reported in rows G1, G2, G5, G7-2d and G7-2c",
        f"{c['rows']} of {a['rows']} family rows have no re-execution record ({c['no_record_found']} NO-RECORD-FOUND, {c['cross_verified_only']} CROSS-VERIFIED-ONLY), carrying {c['draft_cited']} draft-cited entries, {c['numkind']} of them numerical or conditional ({c['numobs']} NUMERICAL_OBSERVATION, {c['cc']} CONDITIONAL_CONSTRUCTION), in the prefixes " + ", ".join(c["prefixes"][:-1]) + " and " + c["prefixes"][-1]]
for x in want:
    if x not in rows["G6"]: fail("E2", "G6 inventory sentence does not match the inventory CSVs: " + x[:60])
if b["rows"] != 5: fail("E3", f"{b['rows']} P7 NOT-RE-RUN rows have a record, text says five")
# (j) every number of every r22 line declared with a verbatim (or recomputed) source
def tsum(path): return round(sum(float(x["wall_s"]) for x in csv.DictReader(open(path)) if x["job"] == "__command__"))
COMP = {"COMPUTED:inventory": {str(v) for d in calc.values() for v in d.values() if isinstance(v, int)},
        "COMPUTED:timing2d": {str(tsum("data/lab/b6d/stage2d/timing.csv"))}, "COMPUTED:timing2c": {str(tsum("data/lab/b6d/stage2c/timing.csv"))}}
def key(l):
    m = re.match(r"\| ([^|]+?) \|", l)
    if m: return m.group(1)
    if l.startswith("> **D2 r22"): return "header"
    if l.startswith("### 10.4"): return "heading"
    return "r16note"
cache = {}
for l in E["report_changed_lines"] + E["register_added_lines"]:
    k = key(l)
    for x in numbers(l):
        src = E["numbers"].get(k, {}).get(x)
        if src is None: fail("B5", f"{k}: number {x} not declared"); continue
        if src.startswith("COMPUTED:"):
            if x not in COMP[src]: fail("B6", f"{k}: number {x} not equal to {src}")
            continue
        if src not in cache: cache[src] = open(src).read()
        if not re.search(r"(?<![\d.])" + re.escape(x) + r"(?![\d])", cache[src]): fail("B6", f"{k}: number {x} not found in {src}")
# (c) required phrases
need = {"G7-2c": ["governing pre-registered verdict of record is NOT-REPRODUCED", "final wording pending OD-013", "wall-clock time alone", "B6D-21 … B6D-28 stay uncredited"],
        "G7-2d": ["UNDECIDED under both exterior conditions at $R_0=24$ only", "1.9194 ± 0.0303 pp", "1.9234 ± 0.0951 pp"],
        "G6": ["Excluded from this reproduction statement: the smaller-box test (c) failures at $R_0=36$ on G_r52 and G_z60", "selected rows", "log evidence only",
               "capped origin-centred setup", "P7 scope", "not that a family was never re-run", "`data/lab/b1/original.txt` remain a fixed input"],
        "G5": ["Descriptive (R3) or post hoc, not binding", "H12", "post hoc", "run B is not the historical r2", "t1220-ecdb9d", "packaging_check.sh",
               "needs `pack_tables.py unpack` first", "chunked contexts", "C3/C4 controls were not recomputed", "§§9–12"],
        "G1": ["outside the binding rule (E3)", "unavailable for rehashing", "Not a reproduction of the full entries B4K-06", "§§4.1, 4.3"],
        "G2": ["outside the binding rule (E3)", "unavailable for rehashing", "Not a reproduction of the full entries B4K-09", "§§4.2, 4.3"]}
for k, ph in need.items():
    for x in ph:
        if x not in rows.get(k, ""): fail("C1", f"{k}: required phrase missing: {x!r}")
if not any(l.startswith("| G3 | **[OPEN_QUESTION]** B4k step 3c (exact brackets)") for l in RL): fail("C2", "G3 open-gap row changed or missing")
# (d)/(h)/(i) forbidden patterns over the whole current r22 regions
def block(L, start, stop):
    i = next((j for j, x in enumerate(L) if start(x)), None)
    if i is None: return []
    k = next((j for j in range(i + 1, len(L)) if stop(L[j])), len(L))
    return L[i:k]
scan = (block(RL, lambda x: x.startswith("### 10.4 "), lambda x: x == "<!-- D2-SECTION-10-END -->")
        + [x for x in RL if x.startswith("> **D2 r22")]
        + block(GL, lambda x: x.startswith("## D1 r16 revision note"), lambda x: x.startswith("## "))
        + block(GL, lambda x: x.startswith("### Per-entry notes, r16"), lambda x: x.startswith("## ") or x.startswith("### Per-entry notes, r17")))
cur_new = "\n".join(scan)
W1 = ([f"B4K-{i:02d}" for i in range(6, 12)] + ["B6C-12"] + [f"B1-{i:02d}" for i in range(2, 11)] + ["B1-19", "B4S-01", "B4S-02", "B4S-03", "B4S-14"]
      + [f"B6D-{i}" for i in range(21, 29)] + ["B6D-31"])
def negated(pos):
    pre = cur_new[max(0, pos - 8):pos].lower()
    return pre.endswith("not a ") or pre.endswith("no ")
for m in re.finditer(r"(?i)(?:reproduc(?:es|ed|tion of|ing) (?:the )?(?:full |whole |entire )?(?:register )?entr(?:y|ies)|full-entry reproduction of)\s+([^|.;]{0,160})", cur_new):
    hit = [i for i in W1 if i in m.group(1)]
    if hit and not negated(m.start()): fail("D3", f"full-entry reproduction claim for {hit[0]}: " + m.group(0)[:70])
for i in W1:
    for m in re.finditer(re.escape(i) + r"[^|.;]{0,40}\b(?:is|are) (?:fully |now )?reproduced", cur_new):
        fail("D3", f"full-entry reproduction claim for {i}: " + m.group(0)[:70])
for pat, code in [(r"(?i)OD-0(?:05|07|09|10|12|13) (?:is |has been |was )?(?:now )?(resolved|decided|closed)", "D1 open owner decision treated as resolved"),
                  (r"(?i)(peak|max_re)[^|.]{0,60}\bbinding\b(?! rule)(?!, )", "D2 G5 peak cited as binding"),
                  (r"(?i)(?<!not )\bbinding:? (peak|max_re)", "D2 G5 peak cited as binding"),
                  (r"(?i)audit t1221-9da2ce[^|.]{0,30}review(ed|s) (the )?register entr", "D4 audit called a review of register entries")]:
    for m in re.finditer(pat, cur_new):
        if "not a review" in cur_new[max(0, m.start()-5):m.end()+20] or "not binding" in cur_new[m.start():m.end()+5]: continue
        fail(code.split()[0], code[3:] + ": " + m.group(0)[:60])
if "NOT-REPRODUCED" not in rows["G7-2c"] or re.search(r"verdict of record is (?!NOT-REPRODUCED)", rows["G7-2c"]):
    fail("D5", "stage-2c governing verdict not NOT-REPRODUCED")
if re.search(r"(?i)\bnever re-run\b", rows["G6"].replace("not that a family was never re-run", "")): fail("D6", "G6 calls P7 NOT-RE-RUN rows never re-run")
if re.search(r"`sh sim/lab/b4s/reexec_t1220-b1229c/g5_final\.sh", rows["G5"]): fail("D7", "G5 documents g5_final.sh as a direct command")
# (f) outside-region identity; (g) unchanged §10.4/§10.5 lines pinned
OUT = json.load(open(D + "outside_sha256.json"))
def strip_rep(lines):
    out, skip = [], False
    for l in lines:
        if l.startswith("### 10.4 "): skip = True
        if l == "<!-- D2-SECTION-10-END -->": skip = False
        if l.startswith("> **D2 r22 with D1 r16"): continue
        if not skip: out.append(l)
    return sha("\n".join(out))
def strip_reg(lines):
    A = E["register_added_lines"]; p = next(i for i, x in enumerate(A) if x.startswith("### Per-entry notes, r16")) - 1
    a1, a2 = A[:p], A[p:]; L = list(lines)
    i = L.index(a1[0]) if a1[0] in L else -1
    if i >= 0 and L[i:i + len(a1)] == a1: del L[i:i + len(a1)]
    t = 1 if L and L[-1] == "" else 0
    if L[len(L) - t - len(a2):len(L) - t] == a2: del L[len(L) - t - len(a2):len(L) - t]
    return sha("\n".join(L))
if strip_rep(RL) != OUT["report_outside"]: fail("F1", "report changed outside §10.4/§10.5 and the r22 header line")
if strip_reg(GL) != OUT["register_outside"]: fail("F2", "register changed outside the additive r16 note and table (Status/Kind/Reviews/label cells included)")
chg = set(E["report_changed_lines"])
if sha("\n".join(l for l in RL if l not in chg)) != OUT["report_minus_r22_lines_pin"]:
    fail("F3", "an unchanged line of §10.4/§10.5 (G3, G4, U10-1..U10-13, bullets) or elsewhere differs from the pinned text")
for l in fails: print(l)
print(f"check_r22: {len(fails)} failures -> {'FAIL' if fails else 'PASS'}")
sys.exit(1 if fails else 0)
