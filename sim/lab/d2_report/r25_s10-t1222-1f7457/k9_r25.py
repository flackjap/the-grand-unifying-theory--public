"""K9 (field-bound values and verdicts) and K10 (paths anywhere) for check_r25.py (sealed PREREG_REV1 A3;
tightened by K9a-K9c of the sealed PREREG_REV2 B3).

Every number and verdict word in a changed unit must sit inside a bound template. A bound template is a text
fragment whose record id, setting and field name are fixed here. Its values are read from that specific committed
field. No data value is written as a literal in this file. After all templates are found and blanked, the residual
text may hold digits only inside declared non-data contexts, and no verdict word at all.
"""
import csv, hashlib, json, math, os, re

R1, R2 = "t1221-0eef92", "t1222-5d975e"
D1 = "data/lab/b4k/reexec_step3c-t1221-0eef92"
D2 = "data/lab/b4k/reexec_step3c_b-t1222-5d975e"
IMPOSSIBLE = "\x01premise-failed\x01"  # a template whose data premise fails can never be found
VERDICT_RE = re.compile(r"(?<![\w-])(NOT-DETERMINED|REPRODUCED-WITHIN-TOLERANCE|IDENTICAL|DIFFERS|CERTIFIED|OUTSIDE|"
                        r"INSIDE|UNDECIDABLE|MATCH|PASS|FAIL|REAL|IMAG)(?![\w-])")
PATH_ANY = re.compile(r"(?<![\w/.-])((?:research|data|sim|docs|publication|benchmarks)/[A-Za-z0-9_.\-/]*[A-Za-z0-9_\-/])")
BARE = re.compile(r"`([A-Za-z0-9_.\-]+\.(?:py|csv|txt|json|md|sh))`")
BARE_DIRS = [D1, D2, "data/lab/b4k/step3c", "sim/lab/b4k", "sim/lab/b4k/reexec_step3c_t1221-0eef92",
             "sim/lab/b4k/reexec_step3c_b_t1222-5d975e", "data/lab/d2_report/r25_s10-t1222-1f7457"]
# declared non-data contexts (PREREG_REV1 A3), applied after templates and paths are blanked
REC1 = "research/track-b/B4k-krein-index/reexec-step3c-t1221-0eef92/REPORT.md"
REC2 = "research/track-b/B4k-krein-index/reexec-step3c-b-t1222-5d975e/REPORT.md"
COV = "data/lab/d2_report/r25_s10-t1222-1f7457/coverage.csv"
# PREREG_REV3 C3: further citations bound by templates
PREREG = "research/track-d/D2-r25-g3-t1222-1f7457/PREREG.md"
TASKREP = "docs/lab/D2_R25_REPORT.md"
LOG = "data/lab/d2_report/r25_s10-t1222-1f7457/check.log"
# PREREG_REV2 B3 K9a: record ids (bare or inside a path) are NOT a declared context; they must sit inside a template.
# K9b: item (I), span (C) and timing-field (T) ids are NOT a declared context either.
DECLARED_CTX = [
    r"\bt\d{4}-[0-9a-f]{6}\b",                       # other task ids (t1221-9da2ce, t1222-1f7457); R1/R2 are rejected before this
    r"\b\d{4}-\d{2}-\d{2}\b",                        # dates
    r"\bD[12]\b", r"\br\d+\b",                       # revision tags D2 r25, D1 r18, r24
    r"§§?\s?\d+(?:\.\d+)?(?:\s?[–,]\s?\d+)*",         # section signs with their numbers
    r"\b(?:U10|B4K)-\d+\b",                          # report / register row ids
    r"\b[FPKG]\d+(?:–[FPKG]?\d+)?\b",                # finding, PREREG-section, rule and report-row ids (F1–F3, P3, K2, G3)
    r"PR #\d+",                                       # PR number (task statement)
    r"\bSHA-256\b", r"\bpython3\b", r"\bB4k\b", r"\bstep[ -]3[a-d]\b",
]


def _csv(root, p):
    return list(csv.DictReader(open(os.path.join(root, p), newline="")))


def _setting(r, compact=False):
    t = (float(r["omega"]), r["h"], int(float(r["r_max"])))
    return ("(%.2f,%s,%d)" if compact else "(%.2f, %s, %d)") % t


def _sgn(x):
    v = int(x)
    return ("−%d" if v < 0 else "+%d") % abs(v)


def _num(x):
    v = float(x)
    return "%d" % v if v == int(v) else "%s" % x


def templates(root, base_register, cov):
    arch = {r["setting"]: r for r in _csv(root, "data/lab/b4k/step3c/bracket.csv")}
    rer = {r["setting"]: r for r in _csv(root, D2 + "/bracket.csv")}
    A, B, B2 = arch["A"], arch["B"], rer["B"]
    v1 = {(r["item"].split()[0], r["setting"]): r for r in _csv(root, D1 + "/verdicts.csv")}
    v2 = {(r["item"].split()[0], r["setting"]): r for r in _csv(root, D2 + "/verdicts.csv")}
    ov1, ov2 = v1[("OVERALL", "all")], v2[("OVERALL", "B")]
    c1 = dict(re.findall(r"(IDENTICAL|DIFFERS|NOT-DETERMINED) (\d+)", ov1["note"]))
    c2 = dict(re.findall(r"(IDENTICAL|DIFFERS|NOT-DETERMINED) (\d+)", ov2["note"]))
    runs1 = {p["phase"]: p for p in json.load(open(os.path.join(root, D1 + "/runs.json")))}
    runs2 = {p["phase"]: p for p in json.load(open(os.path.join(root, D2 + "/runs.json")))}
    m = re.search(r"KILL_S committed ([\d.]+) -> runtime override ([\d.]+)", open(os.path.join(root, D2 + "/stdout_B.txt")).read())
    k0, k1 = (_num(m.group(1)), _num(m.group(2))) if m else (IMPOSSIBLE, IMPOSSIBLE)
    if not (m and float(m.group(2)) == float(runs2["B"].get("kill_s_override", -1))):
        k0 = k1 = IMPOSSIBLE
    cap2 = _num(runs2["B"]["cap_seconds"])
    # PREREG_REV2 B3 K9c: driver limits, bound to runs.json and to the record's own statement of them (its REPORT §1)
    rec2text = open(os.path.join(root, REC2)).read()
    cpf = runs2["prep"].get("cap_seconds"), runs2["finish"].get("cap_seconds")
    cappf = _num(cpf[0]) if cpf[0] is not None and cpf[0] == cpf[1] else IMPOSSIBLE
    if not ("set by runtime rebinding of the module constant" in rec2text
            and ("an outer cap of %s s on the single background command" % cap2) in rec2text
            and ("%s s caps on `prep` and `finish`" % cappf) in rec2text):
        cappf = IMPOSSIBLE
    # K9b: the timing-field list is read from the record's own sentence
    mt = re.findall(r"differences confined to the sealed timing fields (T\d+(?:, T\d+)* and T\d+)\.", rec2text)
    tfields = mt[0] if len(set(mt)) == 1 else IMPOSSIBLE
    # K9a: record-specific citations; each cited verdicts.csv row must exist in that record's file
    have = lambda root_d, names: all(os.path.exists(os.path.join(root, root_d, n)) for n in names)
    rows2 = lambda its: all((i, "B") in v2 for i in its) and ("OVERALL", "B") in v2
    cmpfiles = have(D1, ["verdicts.csv", "cmp_bracket.txt", "cmp_summary.txt"]) and \
        have(D2, ["verdicts.csv", "cmp_bracket.txt", "cmp_summary.txt"])
    snap = "was not in this task's authoring snapshot of 2026-12-22 and is not cited"
    hosts = []
    for d in (D1, D2):
        h = [l.strip() for l in open(os.path.join(root, d, "toolchain.txt")) if l.strip().startswith("Apple ")]
        hosts.append(h[0] if h else None)
    host = hosts[0] if hosts[0] and hosts[0] == hosts[1] else IMPOSSIBLE
    p1, p2 = runs1["prep"]["prereg_sha_start"][:8], runs2["prep"]["prereg_sha_start"][:8]
    setA, setB, setAc, setBc = _setting(A), _setting(B), _setting(A, True), _setting(B, True)
    if _setting(B2) != setB:
        setB = IMPOSSIBLE
    idn1 = lambda its, s: all(v1.get((i, s), {}).get("result") == "IDENTICAL" for i in its)
    idn2 = lambda its, s: all(v2.get((i, s), {}).get("result") == "IDENTICAL" for i in its)
    T1 = {"seconds_lo", "seconds_hi"}
    b_equal = list(B) == list(B2) and all(B[k] == B2[k] for k in B if k not in T1)
    lam8 = lambda r: "$[%.6f, %.6f]\\times10^{-8}$" % (float(r["lam_lo"]) * 1e8, float(r["lam_hi"]) * 1e8)

    def fields(r, rec_ok):
        if not rec_ok:
            return IMPOSSIBLE
        return ("`n_neg` %s/%s, `sign detQ` %s/%s, %s, the location %s and %s for the frozen `dgeev` modulus %s"
                % (r["n_neg_lo"], r["n_neg_hi"], _sgn(r["signdetQ_lo"]), _sgn(r["signdetQ_hi"]), r["outcome"], lam8(r),
                   r["dgeev_vs_location"], r["dgeev_mag"]))

    # coverage counts and parts
    n_items = len(cov)
    n1 = sum(1 for r in cov if r["covering_record"] == R1)
    r2rows = [r for r in cov if r["covering_record"] == R2]
    n2 = len(r2rows)
    i58 = sorted(r["item"] for r in r2rows) == ["I5", "I6", "I7", "I8"] and all(r["setting"] == "B" for r in r2rows)
    ncomp = sum(1 for r in cov if "composition" in r["coverage"])
    remaining = [r for r in cov if r["coverage"] == "NOT-DETERMINED"]
    c3 = [r for r in cov if r["item"] == "C3"]
    c2r = [r for r in cov if r["item"] == "C2"]
    c3parts = dict(x.split(":") for x in c3[0]["parts"].split("; ")) if c3 and c3[0]["parts"] else {}
    c2parts = dict(x.split(":") for x in c2r[0]["parts"].split("; ")) if c2r and c2r[0]["parts"] else {}
    nlines = re.match(r"(\d+) lines", v1[("C3", "all")]["reference"])
    nlines = nlines.group(1) if nlines else IMPOSSIBLE
    c3r2 = [k for k, v in c3parts.items() if v == R2]
    c3r1 = [k for k, v in c3parts.items() if v == R1]
    parts_ok = (c2parts == {"row A": R1, "row B": R2} and len(c3r2) == 1 and len(c3r1) == len(c3parts) - 1)
    lastline = c3r2[0].split()[-1] if parts_ok else IMPOSSIBLE
    none_nd = "none remains NOT-DETERMINED" if not remaining else IMPOSSIBLE
    no_orig_nd = "no original item remains NOT-DETERMINED" if not remaining else IMPOSSIBLE
    selftest = re.search(r"SELF-TEST: (\w+)", v1[("I1", "all")]["observed"])
    selftest = selftest.group(1) if selftest and idn1(["I1"], "all") else IMPOSSIBLE
    gates = {v1[("I3", s)]["observed"].split("|")[-1] for s in "AB"} if idn1(["I3"], "A") and idn1(["I3"], "B") else set()
    gate = gates.pop() if len(gates) == 1 else IMPOSSIBLE
    # ratio interval of B4K-31 for setting B: [dgeev/lam_hi, dgeev/lam_lo], rounded outward to 4 decimals
    rlo = math.floor(float(B["dgeev_mag"]) / float(B["lam_hi"]) * 1e4) / 1e4
    rhi = math.ceil(float(B["dgeev_mag"]) / float(B["lam_lo"]) * 1e4) / 1e4
    ratio = "[%.4f, %.4f]" % (rlo, rhi)
    row31 = [l for l in base_register.split("\n") if l.startswith("| B4K-31 |")]
    if not row31 or ratio not in row31[0]:
        ratio = IMPOSSIBLE
    cnt = lambda c, sep: sep.join(["%s IDENTICAL" % c.get("IDENTICAL", "0"), "%s DIFFERS" % c.get("DIFFERS", "0"),
                                   "%s NOT-DETERMINED" % c.get("NOT-DETERMINED", "0")])
    wA1, wB1, capB1 = _num(runs1["A"]["wall_seconds"]), _num(runs1["B"]["wall_seconds"]), _num(runs1["B"]["cap_seconds"])
    if not runs1["B"]["timed_out"]:
        capB1 = IMPOSSIBLE
    wB2 = _num(runs2["B"]["wall_seconds"])

    # PREREG_REV3 C3 (K9d): every citation must sit inside a template with a data premise
    c1row = v1.get(("C1", "all"), {})
    mc1 = re.match(r"C1 (\S+) byte identity$", c1row.get("item", ""))
    c1name = mc1.group(1) if mc1 and c1row.get("result") == "IDENTICAL" else IMPOSSIBLE
    try:
        covfile = _csv(root, COV)
    except FileNotFoundError:
        covfile = None
    covpath = COV if covfile is not None and [dict(r) for r in covfile] == [dict(r) for r in cov] else IMPOSSIBLE
    pre = os.path.join(root, PREREG)
    pre_ok = os.path.exists(pre) and "\n## P3." in open(pre).read()
    if pre_ok:
        line =open(os.path.join(os.path.dirname(pre), "PREREG.sha256.txt")).read().split()
        pre_ok = len(line) >= 2 and line[1] == "PREREG.md" and \
            hashlib.sha256(open(pre, "rb").read()).hexdigest() == line[0]
    prereg = PREREG if pre_ok else IMPOSSIBLE
    vok = ("OVERALL", "all") in v1 and ("OVERALL", "B") in v2
    d2rep = os.path.join(root, TASKREP)
    taskrep = TASKREP if os.path.exists(d2rep) and "| Item | Setting |" in open(d2rep).read() else IMPOSSIBLE
    lg = os.path.join(root, LOG)
    lres = [l for l in open(lg).read().splitlines() if l.startswith("RESULT:")] if os.path.exists(lg) else []
    log = LOG if lres and lres[-1].startswith("RESULT: PASS") else IMPOSSIBLE

    T = {}
    T["U-H"] = [
        "(premises: the committed `verdicts.csv` of the two G3 re-execution records" if vok else IMPOSSIBLE,
        "the per-item coverage rule sealed in `%s`" % prereg,
        "See `%s`." % taskrep,
        "record %s (governing %s, with the certifier hard kill `KILL_S` raised from %s to %s s as its only override to the "
        "evaluation code; its review record %s)" % (R2, ov2["result"], k0, k1, snap),
        "the record %s, whose governing %s (operational) stays of record" % (R1, ov1["result"]),
        "per-item coverage of the %d original binding items" % n_items,
        "under which " + none_nd,
    ]
    T["U-G3"] = [
        "`%s` byte for byte" % c1name,
        "recorded as a DERIVATION in row U10-23 (`%s`)" % covpath,
        "(the same %s host class)" % host,
        "Record %s (PREREG SHA-256 `%s…`; accepting cross-provider review record `docs/research/review-records/%s/`)"
        % (R1, p1, R1),
        "its governing pre-registered verdict stays **%s (operational)** as of record, with %s items IDENTICAL, %s DIFFERS "
        "and %s NOT-DETERMINED" % (ov1["result"], c1.get("IDENTICAL"), c1.get("DIFFERS"), c1.get("NOT-DETERMINED")),
        "the pencil self-test %s" % selftest,
        "both matrix gates (%s)" % gate,
        "for %s the binding fields %s" % (setA, fields(A, idn1(["I5", "I6", "I7", "I8"], "A"))),
        "Its %s evaluations were killed at the sealed %s s phase cap" % (setB, capB1),
        "Record %s (bracket #B only; PREREG SHA-256 `%s…`; merged as PR #135 after a cross-provider review whose findings "
        "F1–F3 its REPORT revision 1 answers; that review record %s here)" % (R2, p2, snap),
        "its governing pre-registered verdict is **%s**, with %s items IDENTICAL, %s DIFFERS and %s NOT-DETERMINED and "
        "differences confined to the sealed timing fields %s."
        % (ov2["result"], c2.get("IDENTICAL"), c2.get("DIFFERS", "0"), c2.get("NOT-DETERMINED", "0"), tfields),
        "Its only override to the committed evaluation code was the certifier hard kill, with `KILL_S` raised from %s to %s s "
        "by runtime rebinding of the module constant; separately, its driver limits were an outer cap of %s s on the phase-B "
        "background command and %s s caps on prep and finish. For %s it gave %s (%s), string-identical to the archive"
        % (k0, k1, cap2, cappf, setB, fields(B2, b_equal and idn2(["I5", "I6", "I7", "I8"], "B")), B2["dgeev_type"]),
        ("| `sh sim/lab/b4k/run_step3c.sh prep\\|A\\|B\\|finish`, driven by `python3 -I sim/lab/b4k/reexec_step3c_%s/"
         "run_phase.py <phase>` and `compare.py`; record `%s` §§2–3, 5; `%s/verdicts.csv` row `OVERALL`. Bracket #B: "
         "`python3 -I sim/lab/b4k/reexec_step3c_b_%s/run_phase.py check before\\|prep\\|B\\|finish\\|check after` and "
         "`compare.py`; record `%s` §§1–3, 5; `%s/verdicts.csv` row `OVERALL` |" % (R1, REC1, D1, R2, REC2, D2))
        if have("sim/lab/b4k/reexec_step3c_" + R1, ["run_phase.py", "compare.py"])
        and have("sim/lab/b4k/reexec_step3c_b_" + R2, ["run_phase.py", "compare.py"]) and rows2([]) else IMPOSSIBLE,
        "The %s per-evaluation times were %s/%s s in the archive and %s/%s s in %s"
        % (setB, B["seconds_lo"], B["seconds_hi"], B2["seconds_lo"], B2["seconds_hi"], R2),
        "every one of the %d original binding items of %s is shown IDENTICAL for its exact fields by a committed record: "
        "%d by %s, %d (I5–I8 at %s) by %s, and the %d span items C2 and C3 part by part by the two records; %s, so G3 is "
        "no longer open for the binding fields of %s" % (n_items, R1, n1, R1, n2 if i58 else -1, setB, R2, ncomp, no_orig_nd, setB),
        "%s s phase A; phase B killed at %s s (cap %s s); archive %s/%s s (A) and %s/%s s (B) per evaluation; %s: phase B "
        "%s s (outer cap %s s), %s/%s s (B) per evaluation" % (wA1, wB1, capB1, A["seconds_lo"], A["seconds_hi"], B["seconds_lo"],
                                                              B["seconds_hi"], R2, wB2, cap2, B2["seconds_lo"], B2["seconds_hi"]),
    ]
    T["U-23"] = [
        "of the %d original binding items of %s, %d are shown IDENTICAL by %s, %d (I5–I8 at %s, with reference strings "
        "byte-equal in both records) by %s" % (n_items, R1, n1, R1, n2 if i58 else -1, setB, R2),
        # PREREG_REV3 C1/C3: primary premises; the cmp files are supplementary only
        "(premises: the committed `verdicts.csv` files and the REPORT §3 tables of records %s and %s" % (R1, R2)
        if vok else IMPOSSIBLE,
        "and the coverage rule P3 sealed in `%s`; the records' `cmp_bracket.txt` and `cmp_summary.txt` serve only as "
        "supplementary consistency checks)" % prereg if cmpfiles else IMPOSSIBLE,
        "the span items C2 (`bracket.csv` rows %s) and C3 (`summary.txt` lines 1–%s) part by part"
        % (" and ".join(k.split()[-1] for k in c2parts) if parts_ok else IMPOSSIBLE, nlines),
        "rows and lines of %s and prep by %s, row B and line %s by %s; %s" % (setA, R1, lastline, R2, none_nd),
        "the governing verdicts stay %s (operational) for %s and %s for %s, the latter with `KILL_S` raised from %s to %s s "
        "as its only override to the evaluation code" % (ov1["result"], R1, ov2["result"], R2, k0, k1),
        "| `%s`, `%s/verdicts.csv`, `%s/verdicts.csv`, `%s`, `docs/lab/D2_R25_REPORT.md` |" % (COV, D1, D2, REC2),
    ]
    T["U-RN"] = [
        "**What r18 records.** **[NUMERICAL_OBSERVATION]**",
        "The merged pre-registered re-execution record %s (`%s`; bracket #B at %s only, with the certifier hard kill `KILL_S` "
        "raised from %s to %s s as its only override to the evaluation code; governing %s; its review record %s)"
        % (R2, REC2, setBc, k0, k1, ov2["result"], snap),
        "bears on the %s part of B4K-30 and B4K-31, beside the record %s, whose governing %s (operational) stays of record"
        % (setBc, R1, ov1["result"]),
        "**They change no claim cell and no status.** **[DERIVATION]**",
        "cell changes (`%s`)" % log,
    ]
    loc_raw = "[%s, %s]" % (B2["lam_lo"], B2["lam_hi"])
    T["r18/header"] = ["### Per-entry notes, r18: bracket-#B re-execution record %s (D1 r18, 2026-12-22; UNREVIEWED)" % R2]
    T["r18/B4K-30"] = [
        "| r18/B4K-30 | B4K-30 | `%s` §§1–3; `%s/verdicts.csv` rows I5, I6, I7 and `OVERALL`; `%s` |" % (REC2, D2, COV)
        if rows2(["I5", "I6", "I7"]) else IMPOSSIBLE,
        "(NUMERICAL_OBSERVATION, host-limited; %s part).** Record %s gives %s (%s)" % (setBc, R2, ov2["result"], cnt(c2, ", ")),
        "`KILL_S` raised from %s to %s s as the only override to the evaluation code (driver outer cap %s s on phase B): `n_neg` %s/%s, `sign detQ` %s/%s, %s and the location %s, "
        "string-identical to the archive" % (k0, k1, cap2, B2["n_neg_lo"], B2["n_neg_hi"], _sgn(B2["signdetQ_lo"]),
                                            _sgn(B2["signdetQ_hi"]), B2["outcome"], loc_raw)
        if b_equal and idn2(["I5", "I6", "I7"], "B") else IMPOSSIBLE,
        "The earlier record %s keeps its governing %s (operational) as of record" % (R1, ov1["result"]),
    ]
    T["r18/B4K-31"] = [
        "| r18/B4K-31 | B4K-31 | `%s` §§3, 5; `%s/verdicts.csv` rows I7, I8 and `OVERALL` |" % (REC2, D2)
        if rows2(["I7", "I8"]) else IMPOSSIBLE,
        "(NUMERICAL_OBSERVATION, host-limited; %s part).** In record %s the re-certified %s bracket again classifies the "
        "frozen step-3b `dgeev` modulus %s (%s) as %s" % (setBc, R2, setBc, B2["dgeev_mag"], B2["dgeev_type"], B2["dgeev_vs_location"])
        if idn2(["I8"], "B") else IMPOSSIBLE,
        "The %s part rests on record %s" % (setAc, R1) if idn1(["I5", "I6", "I7", "I8"], "A") else IMPOSSIBLE,
        "The ratio interval %s of this entry" % ratio,
    ]
    return T


def k9_k10(root, units, base_register, cov, F):
    T = templates(root, base_register, cov)
    for u, text in units.items():
        # K10: every repository path anywhere (including inside command spans) and every bare file name must exist
        for p in PATH_ANY.findall(text):
            if not os.path.exists(os.path.join(root, p.rstrip("/"))):
                F("K10", "%s: path does not exist: %s" % (u, p))
        for b in BARE.findall(text):
            if "/" not in b and not any(os.path.exists(os.path.join(root, d, b)) for d in BARE_DIRS):
                F("K10", "%s: bare file name not found in the declared directories: %s" % (u, b))
        # K9: required bound templates
        tl = T.get(u)
        if tl is None:
            F("K9", "%s: no bound-template list" % u)
            continue
        res = text
        for t in tl:
            if IMPOSSIBLE in t:
                F("K9", "%s: data premise of a bound template fails: %s" % (u, t.replace(IMPOSSIBLE, "<?>")[:90]))
            elif t not in text:
                F("K9", "%s: bound template absent (value, verdict, record or setting differs): %s" % (u, t[:110]))
        for t in tl:
            if IMPOSSIBLE not in t:
                res = res.replace(t, " ")
        # PREREG_REV2 B3 K9a: no record id may remain, bare or inside a path, outside its bound template
        for rid in (R1, R2):
            for mm in re.finditer(re.escape(rid), res):
                F("K9", "%s: record id %s outside any bound template (attribution or citation not bound): ...%s..."
                  % (u, rid, res[max(0, mm.start() - 40):mm.end() + 10]))
        # PREREG_REV3 C3 K9d: no repository path and no backticked file name may remain outside a bound template
        for mm in PATH_ANY.finditer(res):
            F("K9", "%s: K9d path outside any bound template (citation not bound to its context): %s" % (u, mm.group(1)))
        for mm in BARE.finditer(res):
            F("K9", "%s: K9d file name outside any bound template (citation not bound to its context): %s ...%s..."
              % (u, mm.group(1), res[max(0, mm.start() - 40):mm.start()]))
        res = PATH_ANY.sub(" ", res)
        res = BARE.sub(" ", res)
        for rx in DECLARED_CTX:
            res = re.sub(rx, " ", res)
        for mm in re.finditer(r"\d+", res):
            F("K9", "%s: number outside any bound template or declared context: ...%s..." % (u, res[max(0, mm.start() - 30):mm.end() + 10]))
        for mm in VERDICT_RE.finditer(res):
            F("K9", "%s: verdict word outside any bound template: ...%s..." % (u, res[max(0, mm.start() - 30):mm.end() + 10]))


def mask_g3(text):
    """PREREG_REV1 A2: replace the single report line starting '| G3 |' by '| G3 | <masked> |'."""
    lines = text.split("\n")
    g = [k for k, l in enumerate(lines) if l.startswith("| G3 |")]
    if len(g) == 1:
        lines[g[0]] = "| G3 | <masked> |"
    return "\n".join(lines)
