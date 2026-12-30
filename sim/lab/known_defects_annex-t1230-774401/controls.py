#!/usr/bin/env python3
"""Negative controls (PREREG §7) and builder-vs-tally comparison.
Usage: controls.py compare ITEMS TALLY   |   controls.py run ROOT SCRATCH LOG
"""
import csv, os, shutil, subprocess, sys

csv.field_size_limit(10**8)
HERE = os.path.dirname(os.path.abspath(__file__))
FILES = ["publication/2026-12/CLAIMS_REGISTER.md", "publication/2026-12/POPULAR_SCIENCE_ARTICLE.md",
         "publication/2026-12/TECHNICAL_REPORT.md",
         "data/lab/readiness_matrix_successor-t1230-5670ee/blockers.csv",
         "data/lab/readiness_matrix_successor-t1230-5670ee/items_n78.csv",
         "data/lab/prereview_defects_r2-t1228-1494b9/verdicts.csv",
         "data/lab/prereview_defects-t1227-9a6c4f/ledger.csv",
         "data/lab/b2b1_xverify-t1228-a581a6/sentence_verdicts.csv",
         "data/lab/s1s2_persistence_xverify-t1229-7a8fb1/verdicts.csv",
         "data/lab/persistence_xverify-t1229-1943fd/verdicts.csv",
         "data/lab/c1n04_xverify-t1228-9656a5/verdicts.csv",
         "data/lab/d2_s11_xverify-t1224-9232a3/units.csv",
         "research/track-d/D2-section1-t1222-d40302/SECTION1_DRAFT.md",
         "research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md",
         "research/track-d/D2-section9-t1218-fb2b1d/SECTION9_DRAFT.md",
         "data/lab/b1/original.txt", "data/lab/b1/timeseries.csv", "data/lab/b1/summary.csv",
         "data/lab/b6d/stage2c/ladder.csv", "data/lab/b6d/stage2d/ck_rows.csv",
         "data/lab/b6d/stage2d/ladder.csv", "data/lab/b6c/configs.csv",
         "sim/lab/d2_r31_b6dalg-t1226-cf809a/edits.py", "docs/lab/D2_R32_REPORT.md",
         "research/track-d/D1-r25-records-c2r3-t1227-9152cc/REPORT.md"]


def rows(p):
    with open(p, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def compare(items, tally):
    a = {r["item"]: r for r in rows(items)}
    b = {r["item"]: r for r in rows(tally)}
    bad = []
    if set(a) != set(b):
        bad.append("ITEM-SET %s" % sorted(set(a) ^ set(b)))
    for k in sorted(set(a) & set(b)):
        for fa, fb in (("persistence", "persistence"), ("quoted_text_sha256", "quoted_text_sha256"),
                       ("defect_class", "defect_class")):
            if a[k][fa] != b[k][fb]:
                bad.append("%s %s builder=%s tally=%s" % (k, fa, a[k][fa], b[k][fb]))
    return bad


def verify_corrections(items, root):
    """Re-read each recorded correction from its locator; report mismatches."""
    import hashlib
    bad = []
    for r in rows(items):
        if r["correction_kind"] != "RECORDED-CORRECTION":
            continue
        loc, field = r["correction_locator"].split("#")
        if loc.endswith("edits.py"):  # ADDENDUM_1 A1: re-read via the builder's ast evaluator
            sys.path.insert(0, HERE)
            import build
            tre, _, _ = build.edits_data(root)
            k = int(field.split("[")[1].split("]")[0])
            txt = tre.get(k, (None, None))[1]
            if txt != r["correction_text"] or hashlib.sha256((txt or "").encode()).hexdigest() != r["correction_sha256"]:
                bad.append(r["item"])
            continue
        path, n = loc.rsplit(":", 1)
        with open(os.path.join(root, path), newline="", encoding="utf-8") as fh:
            rr = list(csv.reader(fh))
        rec = dict(zip(rr[0], rr[int(n) - 1]))
        txt = rec.get(field, None)
        if txt != r["correction_text"] or hashlib.sha256(txt.encode()).hexdigest() != r["correction_sha256"]:
            bad.append(r["item"])
    return bad


def mkroot(root, dst):
    if os.path.exists(dst):
        shutil.rmtree(dst)
    for f in FILES:
        os.makedirs(os.path.dirname(os.path.join(dst, f)), exist_ok=True)
        shutil.copyfile(os.path.join(root, f), os.path.join(dst, f))


def edit_lines(path, fn):
    with open(path, "rb") as fh:
        L = fh.read().decode("utf-8").split("\n")
    L = fn(L)
    with open(path, "wb") as fh:
        fh.write("\n".join(L).encode("utf-8"))


def build(r, out, extra=()):
    subprocess.run([sys.executable, "-I", os.path.join(HERE, "build.py"), "--root", r, "--out", out] + list(extra),
                   stdout=subprocess.DEVNULL)
    return {x["item"]: x for x in rows(os.path.join(out, "items.csv"))}, \
        open(os.path.join(out, "build_errors.txt"), encoding="utf-8").read()


def run(root, scratch, log):
    res = []
    def rec(name, ok, detail):
        res.append("%s %s: %s" % ("DETECTED" if ok else "NOT-DETECTED", name, detail))
    S2 = "research/track-d/D2-section2-t1222-d60bf4/SECTION2_DRAFT.md"
    TR = "publication/2026-12/TECHNICAL_REPORT.md"
    # C1 corrupted quoted string
    r = os.path.join(scratch, "c1"); mkroot(root, r)
    edit_lines(os.path.join(r, S2), lambda L: L[:69] + [L[69].replace("CONFLICT P153", "CONFLICT P15X")] + L[70:])
    it, _ = build(r, r + "/out"); rec("C1 corrupted string", it["N8-S2-L70"]["persistence"] == "ABSENT", it["N8-S2-L70"]["persistence"])
    # C2 moved line
    r = os.path.join(scratch, "c2"); mkroot(root, r)
    edit_lines(os.path.join(r, TR), lambda L: L[:439] + L[440:] + [L[439]])
    it, _ = build(r, r + "/out"); rec("C2 moved line", it["OD016-L440"]["persistence"] == "MOVED", it["OD016-L440"]["persistence"] + " at " + it["OD016-L440"]["found_lines"])
    # C3 duplicated string
    r = os.path.join(scratch, "c3"); mkroot(root, r)
    edit_lines(os.path.join(r, TR), lambda L: L + [L[444]])
    it, _ = build(r, r + "/out"); rec("C3 duplicated string", it["OD016-L445"]["persistence"] == "AMBIGUOUS", it["OD016-L445"]["persistence"])
    # C4 swapped correction text (on a copy of the real items.csv)
    r = os.path.join(scratch, "c4"); mkroot(root, r)
    it, _ = build(r, r + "/out")
    allr = rows(r + "/out/items.csv")
    ia = [i for i, x in enumerate(allr) if x["item"] == "L2V-CR:446"][0]
    ib = [i for i, x in enumerate(allr) if x["item"] == "V3S-ART:57"][0]
    allr[ia]["correction_text"], allr[ib]["correction_text"] = allr[ib]["correction_text"], allr[ia]["correction_text"]
    with open(r + "/swapped.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(allr[0].keys()), lineterminator="\n"); w.writeheader(); w.writerows(allr)
    clean = verify_corrections(r + "/out/items.csv", r)
    bad = verify_corrections(r + "/swapped.csv", r)
    rec("C4 swapped correction", clean == [] and set(bad) == {"L2V-CR:446", "V3S-ART:57"}, "clean=%s swapped=%s" % (clean, bad))
    # C5 fabricated source-record locator
    r = os.path.join(scratch, "c5"); mkroot(root, r)
    B = "data/lab/readiness_matrix_successor-t1230-5670ee/blockers.csv"
    edit_lines(os.path.join(r, B), lambda L: [x.replace("prereview_defects-t1227-9a6c4f/ledger.csv:19,", "prereview_defects-t1227-9a6c4f/ledger.csv:20,") for x in L])
    _, err = build(r, r + "/out"); rec("C5 fabricated locator", "LOCATOR-MISMATCH PC-08" in err, [e for e in err.splitlines() if "LOCATOR" in e])
    # C6 dropped item
    r = os.path.join(scratch, "c6"); mkroot(root, r)
    it, _ = build(r, r + "/out")
    with open(r + "/items32.txt", "w") as fh:
        fh.write("\n".join([k for k in it if k != "DIV-1"]) + "\n")
    _, err = build(r, r + "/out2", ["--items-override", r + "/items32.txt"])
    rec("C6 dropped item", "ITEM-SET-MISMATCH" in err and "DIV-1" in err, err.strip()[:120])
    # C7 flipped primary-evidence value
    r = os.path.join(scratch, "c7"); mkroot(root, r)
    build(r, r + "/out")
    edit_lines(os.path.join(r, "data/lab/b1/original.txt"), lambda L: [x.replace("Q(r<20) = 69.5842", "Q(r<20) = 69.5800") for x in L])
    subprocess.run([sys.executable, "-I", os.path.join(HERE, "primary_checks.py"), "--root", r, "--items", r + "/out/items.csv", "--out", r + "/out"], stdout=subprocess.DEVNULL)
    pv = {x["item"]: x["verdict"] for x in rows(r + "/out/primary_checks.csv")}
    rec("C7 flipped primary value", pv["L2V-CR:446"] == "CORRECTION-DISPUTED", "L2V-CR:446 -> " + pv["L2V-CR:446"])
    # C8 mutated pinned input
    r = os.path.join(scratch, "c8"); mkroot(root, r)
    with open(os.path.join(r, "publication/2026-12/CLAIMS_REGISTER.md"), "ab") as fh:
        fh.write(b" ")
    _, err = build(r, r + "/out"); rec("C8 mutated input", "PIN-MISMATCH publication/2026-12/CLAIMS_REGISTER.md" in err, "pin check")
    # C9 tally disagreement injection
    r = os.path.join(scratch, "c9"); mkroot(root, r)
    build(r, r + "/out")
    subprocess.run([sys.executable, "-I", os.path.join(HERE, "tally.py"), r, r + "/out/needle_spec.csv", r + "/out/tally.csv"], stdout=subprocess.DEVNULL)
    allr = rows(r + "/out/items.csv")
    allr[0]["persistence"] = "MOVED" if allr[0]["persistence"] != "MOVED" else "PRESENT"
    with open(r + "/altered.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(allr[0].keys()), lineterminator="\n"); w.writeheader(); w.writerows(allr)
    clean, bad = compare(r + "/out/items.csv", r + "/out/tally.csv"), compare(r + "/altered.csv", r + "/out/tally.csv")
    rec("C9 tally disagreement", clean == [] and len(bad) == 1, "clean=%d altered=%s" % (len(clean), bad))
    PC = os.path.join(HERE, "primary_checks.py")
    CR = "publication/2026-12/CLAIMS_REGISTER.md"

    def primary(r, items):
        subprocess.run([sys.executable, "-I", PC, "--root", r, "--items", items, "--out", r + "/pc"], stdout=subprocess.DEVNULL)
        return {x["item"]: x["verdict"] for x in rows(r + "/pc/primary_checks.csv")}

    def write_rows(path, allr):
        with open(path, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(allr[0].keys()), lineterminator="\n"); w.writeheader(); w.writerows(allr)
    # C10 mutated B1 correction text (ADDENDUM_1 A5.10)
    r = os.path.join(scratch, "c10"); mkroot(root, r); build(r, r + "/out")
    allr = rows(r + "/out/items.csv")
    for x in allr:
        if x["item"] == "L2V-CR:446":
            x["correction_text"] = "holds ONLY at the endpoint and NEVER anywhere else, with max 99.9%"
    write_rows(r + "/mut.csv", allr)
    pv = primary(r, r + "/mut.csv")
    rec("C10 mutated B1 correction", pv["L2V-CR:446"] == "CORRECTION-DISPUTED", "L2V-CR:446 -> " + pv["L2V-CR:446"])
    # C11 S2 solver file removed -> fail closed
    r = os.path.join(scratch, "c11"); mkroot(root, r); build(r, r + "/out")
    os.remove(os.path.join(r, "data/lab/b6d/stage2d/ladder.csv"))
    pv = primary(r, r + "/out/items.csv")
    s2 = [pv[k] for k in ("N8-S2-L70", "N8-S2-L71", "N8-S2-L73")]
    rec("C11 solver file removed", all(v == "CORRECTION-NOT-DETERMINED" for v in s2), str(s2))
    # C12 G_r40 removed from CR:563
    r = os.path.join(scratch, "c12"); mkroot(root, r); build(r, r + "/out")
    edit_lines(os.path.join(r, CR), lambda L: L[:562] + [L[562].replace("G_r40", "REMOVED_GRID")] + L[563:])
    pv = primary(r, r + "/out/items.csv")
    rec("C12 CR:563 G_r40 removed", pv["N8-S2-L73"] == "CORRECTION-DISPUTED", "N8-S2-L73 -> " + pv["N8-S2-L73"])
    # C13 stage2d path appended to TR:369
    r = os.path.join(scratch, "c13"); mkroot(root, r); build(r, r + "/out")
    edit_lines(os.path.join(r, TR), lambda L: L[:368] + [L[368] + " `sim/lab/b6d/stage2d/`"] + L[369:])
    pv = primary(r, r + "/out/items.csv")
    rec("C13 TR:369 stage2d appended", pv["N8-S2-L73"] == "CORRECTION-DISPUTED", "N8-S2-L73 -> " + pv["N8-S2-L73"])
    # C14 item removed from blockers.csv copy used by the tally
    r = os.path.join(scratch, "c14"); mkroot(root, r); build(r, r + "/out")
    edit_lines(os.path.join(r, B), lambda L: [x for x in L if ",DIV-1,data/" not in x])
    subprocess.run([sys.executable, "-I", os.path.join(HERE, "tally.py"), r, r + "/out/needle_spec.csv", r + "/out/tally.csv"], stdout=subprocess.DEVNULL)
    tv = {x["item"]: x["defect_class"] for x in rows(r + "/out/tally.csv")}
    bad = compare(r + "/out/items.csv", r + "/out/tally.csv")
    rec("C14 tally missing record", tv.get("DIV-1") == "MISSING-RECORD" and any("DIV-1" in b for b in bad), "DIV-1 -> %s; %s" % (tv.get("DIV-1"), bad))
    # C15 edits.py correction mutated
    r = os.path.join(scratch, "c15"); mkroot(root, r); build(r, r + "/out")
    E = os.path.join(r, "sim/lab/d2_r31_b6dalg-t1226-cf809a/edits.py")
    edit_lines(E, lambda L: [x.replace("so the verdict is UNDECIDED (B6D-31). The two", "so the verdict is UNDECIDED (B6D-31). The TWO") for x in L])
    bad = verify_corrections(r + "/out/items.csv", r)
    rec("C15 edits.py correction mutated", bad == ["OD016-L440"], str(bad))
    n_ok = sum(1 for x in res if x.startswith("DETECTED"))
    res.append("controls: %d/%d detected" % (n_ok, len(res)))
    with open(log, "w", encoding="utf-8") as fh:
        fh.write("\n".join(res) + "\n")
    print(res[-1])
    return 0 if n_ok == len(res) - 1 else 1


if __name__ == "__main__":
    if sys.argv[1] == "compare":
        bad = compare(sys.argv[2], sys.argv[3])
        print("compare: %d mismatches" % len(bad)); [print("  " + b) for b in bad]
        sys.exit(1 if bad else 0)
    sys.exit(run(*sys.argv[2:5]))
