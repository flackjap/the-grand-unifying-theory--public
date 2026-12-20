"""Information-only listing of every in-repo re-execution / cross-verification record (post-freeze addition
A1-a; review findings F1 and F2). Does NOT change the pre-registered P7 output (inventory.csv).

  python3 -I sim/lab/repro_g6_t1220-930aba/records.py

1. Discovers record directories mechanically: research/**/ names containing 'reexec', 'xverify' or
   'xp-verify', plus the matching receipt directories under data/lab/. The script fails if a discovered
   research directory is missing from the curated table below, or if a curated entry's governing-verdict
   regex does not match its verdict file. The governing verdict is therefore quoted from the record and
   not merely asserted.
2. Writes data/lab/repro_g6_t1220-930aba/prior_records.csv: one row per record, with task id, kind,
   verdict file, governing verdict (as quoted), receipts dir, register IDs named in the record, and the
   draft-cited families it bears on.
3. Writes data/lab/repro_g6_t1220-930aba/inventory_all_records.csv. It keeps one row per P7 family and
   the P7 label unchanged, and adds: the exact §10.2 command and verdict file (F2), all records bearing on
   the family, and an information-only label over all record sources.

Kinds. RE-EXECUTION means the committed command was re-run from source and its outputs compared.
CROSS-VERIFICATION means an independent re-check of claims (derivation audits, re-scoring of archived
outputs, sometimes spot re-runs). Its CONFIRMED/... vocabulary is not a reproduction verdict. WORDING-AUDIT
means a draft wording-fidelity audit (D2/D3). It is listed for completeness and never counts towards a
label.
Bearing. A RE-EXECUTION bears on the family whose source report it re-executes (curated `fams`,
checked to exist as P7 families). A CROSS-VERIFICATION bears on the families of the draft-cited register
IDs it names (mechanical).
"""
import csv
import glob
import os
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
import inventory as inv  # noqa: E402  (same directory; reuses the P7 parsing unchanged)

ROOT = Path.cwd()
OUT = ROOT / "data/lab/repro_g6_t1220-930aba"
B4K = "research/track-b/B4k-krein-index/"
B6D = "research/track-b/B6d-two-body-solver-control/"
TID = re.compile(r"t\d{4}-[0-9a-f]{6}")

# dir, kind, verdict file (relative to dir), regex quoted from it, governing verdict, receipts, families
RECORDS = [
    ("research/track-b/B4k-krein-index/reexec-step3ab-t1219-d21a87", "RE-EXECUTION", "REPORT.md",
     r"Step 3a verdict: REPRODUCED-WITHIN-TOLERANCE.*?\n(.|\n)*Step 3b verdict: REPRODUCED-WITHIN-TOLERANCE",
     "REPRODUCED-WITHIN-TOLERANCE (step 3a); REPRODUCED-WITHIN-TOLERANCE (step 3b)",
     "data/lab/b4k/reexec_step3ab-t1219-d21a87/verdicts.csv", [B4K + "REPORT_STEP3.md", B4K + "REPORT_STEP3B.md"]),
    ("research/track-b/B4s-linear-spectral/reexec-t1220-b1229c", "RE-EXECUTION", "REPORT.md",
     r"GOVERNING VERDICT: G5_OUTCOME = G5-CLOSED-VERDICT-FIELDS",
     "G5-CLOSED-VERDICT-FIELDS (reproduced for the pre-registered verdict fields only)",
     "data/lab/b4s/reexec-t1220-b1229c/g5_final.txt", ["research/track-b/B4s-linear-spectral/REPORT.md"]),
    (B6D + "reexec-stage2b", "RE-EXECUTION", "REPORT.md",
     r"\| I1 \(V4\) \| `gate.csv` \| REPRODUCED-BYTE-IDENTICAL",
     "8 of 8 items reproduced (= technical report §10.2 row S2B)",
     "data/lab/b6d/reexec_stage2b/verdicts.csv", [B6D + "REPORT_STAGE2B.md"]),
    (B6D + "reexec-stage2c-t1220-a8a32f", "RE-EXECUTION", "REPORT.md",
     r"Governing verdict \(stated first\)\s*\*\*NOT-REPRODUCED\.\*\*",
     "NOT-REPRODUCED (governing; binding field pilot.csv decision: committed PARTIAL-GO, regenerated GO)",
     "data/lab/b6d/reexec_stage2c-t1220-a8a32f/verdicts.csv", [B6D + "REPORT_STAGE2C.md"]),
    (B6D + "reexec-stage2d-t1219-df340f", "RE-EXECUTION", "REPORT.md",
     r"Preregistered verdict: \*\*REPRODUCED-WITHIN-TOLERANCE\*\*",
     "REPRODUCED-WITHIN-TOLERANCE", "data/lab/b6d/reexec_stage2d-t1219-df340f/verdicts.csv",
     [B6D + "REPORT_STAGE2D.md"]),
    ("research/errata-proposals/xverify-ab", "CROSS-VERIFICATION", "VERIFICATION.md",
     r"CONFIRMED 15, CONFIRMED-WITH-CORRECTION 3, ERROR-FOUND 0",
     "CONFIRMED 15, CONFIRMED-WITH-CORRECTION 3, ERROR-FOUND 0", "data/lab/errata_xverify_ab", None),
    (B4K + "xp-verify", "CROSS-VERIFICATION", "REPORT.md", r"\| ERROR-FOUND \|",
     "per item: CONFIRMED 5, CONFIRMED-WITH-CORRECTION 2, ERROR-FOUND 1", "(none found)", None),
    (B4K + "xp-verify-step3c", "CROSS-VERIFICATION", "REPORT.md", r"data/lab/b4k/xp_verify_step3c/verdicts.csv",
     "see data/lab/b4k/xp_verify_step3c/verdicts.csv (not summarised here)",
     "data/lab/b4k/xp_verify_step3c/verdicts.csv", None),
    (B4K + "xp-verify-step5", "CROSS-VERIFICATION", "REPORT.md",
     r"W1 \(`B4K-39`(.|\n)*Verdict: `CONFIRMED-WITH-CORRECTION`",
     "W1-W5: CONFIRMED 3, CONFIRMED-WITH-CORRECTION 2", "(none found)", None),
    ("research/track-b/B6-derived-vs-assumed/xverify", "CROSS-VERIFICATION", "VERIFICATION.md",
     r"\| B6-01 \| CONFIRMED \|", "per cell: CONFIRMED 8, CONFIRMED-WITH-CORRECTION 2, ERROR-FOUND 2",
     "(none found)", None),
    (B6D + "xverify-stage2b", "CROSS-VERIFICATION", "VERIFICATION.md",
     r"\| B6D-16 \| NUMERICAL_OBSERVATION \| CONFIRMED_WITH_CAVEATS \|",
     "per claim: CONFIRMED 5, CONFIRMED_WITH_CAVEATS 2, NOT_CHECKED 1", "data/lab/b6d/xverify_stage2b", None),
    (B6D + "xverify-stage2cd-t1217-ccc35d", "CROSS-VERIFICATION", "VERIFICATION.md",
     r"15 are `CONFIRMED`\*\* and \*\*2 are `CONFIRMED-WITH-CORRECTION`\*\*",
     "B6D-21..37: CONFIRMED 15, CONFIRMED-WITH-CORRECTION 2 (B6D-26, B6D-35), ERROR-FOUND 0",
     "data/lab/b6d/xverify_stage2cd_t1217-ccc35d", None),
] + [(d, "WORDING-AUDIT", "VERIFICATION.md", r"FAITHFUL", "wording-fidelity audit of draft text (not a reproduction record)",
      "data/lab/" + os.path.basename(d).lower().replace("-xverify-", "_xverify_").replace("-", "_", 1), None)
     for d in ("research/track-d/D2-s3b1b2b4s-xverify-t1218-812684", "research/track-d/D2-s3b4k-xverify-t1218-b9a6ae",
               "research/track-d/D2-s4c1a-xverify-t1219-0062fc", "research/track-d/D2-s4force-xverify-t1218-51f576",
               "research/track-d/D2-s8-xverify-t1219-5baaf4", "research/track-d/D3-article-xverify-t1217-d9fe6b")]


def discover():
    found = set()
    for pat in ("research/**/*reexec*", "research/**/*xverify*", "research/**/*xp-verify*"):
        found |= {p for p in glob.glob(pat, recursive=True) if os.path.isdir(p)}
    data = set()
    for pat in ("data/lab/*xverify*", "data/lab/*/*reexec*", "data/lab/*/*xverify*", "data/lab/*/*xp_verify*"):
        data |= {p for p in glob.glob(pat) if os.path.isdir(p) and not p.startswith("data/lab/scratch")}
    return found, data


def section_102_rows():
    t = (inv.PUB / "TECHNICAL_REPORT.md").read_text()
    sec = t.split("### 10.2", 1)[1].split("### 10.3", 1)[0]
    rows = {}
    for ln in sec.splitlines():
        m = re.match(r"\| (R\d|S2B) \|", ln)
        if not m:
            continue
        cells = ln.split(" | ")
        cmd = [c for c in re.findall(r"`([^`]+)`", cells[1]) if re.match(r"(sh |python3|c\+\+|e7bc2|B4K)", c)]
        vfile = re.findall(r"`([^`]+)`", cells[2])
        for rid in re.findall(r"reg: ([A-Z0-9]+-\d+)", ln):
            rows.setdefault(rid, []).append((m[1], cmd[0] if cmd else "(not parsed)", " ".join(vfile)))
    return rows


def main():
    reg = inv.register_rows()
    cited = sorted(i for i in inv.draft_cites() if i in reg)
    fam_of = {i: inv.family_key(i, reg[i]["source"]) for i in cited}
    families = sorted(set(fam_of.values()))
    fam_srcs = {f[1] for f in families}
    found, data_dirs = discover()
    curated = {r[0] for r in RECORDS}
    missing = sorted(d for d in found if d not in curated and "repro-g6-t1220-930aba" not in d)
    if missing:
        sys.exit(f"discovered record dirs missing from curated table: {missing}")
    rec_rows = []
    for d, kind, vf, rx, gv, receipts, fams in RECORDS:
        text = (ROOT / d / vf).read_text()
        m = re.search(rx, text)
        if not m:
            sys.exit(f"governing-verdict regex not found in {d}/{vf}")
        quote = " ".join(m.group(0).split())[:120]
        ids = sorted({i for i in re.findall(r"\b([A-Z][A-Z0-9]{0,4}-\d{1,3})\b",
                                             "".join(Path(f).read_text() for f in glob.glob(f"{d}/*.md"))) if i in reg})
        if kind == "RE-EXECUTION":
            for f in fams:
                if f not in fam_srcs:
                    sys.exit(f"curated family {f} is not a P7 family")
            bears = sorted({fk for fk in families if fk[1] in fams})
        elif kind == "CROSS-VERIFICATION":
            bears = sorted({fam_of[i] for i in ids if i in fam_of})
        else:
            bears = []
        tid = TID.search(d)
        rec_rows.append(dict(record_dir=d, task_id=tid[0] if tid else "(no task id in path)", kind=kind,
                             verdict_file=f"{d}/{vf}", quoted=quote, governing_verdict=gv,
                             receipts=receipts if (receipts.startswith("(") or os.path.exists(receipts))
                             else receipts + " (not found)",
                             register_ids_named=" ".join(ids),
                             bears_on_families="; ".join(f"{p}:{s}" for p, s in bears)))
    with open(OUT / "prior_records.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rec_rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rec_rows)
    p7 = {(r["prefix"], r["family_source"]): r for r in csv.DictReader(open(OUT / "inventory.csv"))}
    s102 = section_102_rows()
    out = []
    for fk in families:
        ids = [i for i in cited if fam_of[i] == fk]
        rows102 = sorted({x for i in ids for x in s102.get(i, [])})
        rx = [r for r in rec_rows if f"{fk[0]}:{fk[1]}" in r["bears_on_families"].split("; ")]
        reexec = [r for r in rx if r["kind"] == "RE-EXECUTION"]
        xv = [r for r in rx if r["kind"] == "CROSS-VERIFICATION"]
        p7label = p7[fk]["label"]
        if p7label == "NOT-REPRODUCED" or any(r["governing_verdict"].startswith("NOT-REPRODUCED") for r in reexec):
            lab = "NOT-REPRODUCED (record exists)"
        elif p7label == "REPRODUCED" or reexec:
            lab = "REPRODUCED (record exists)"
        elif xv:
            lab = "CROSS-VERIFIED-ONLY"
        else:
            lab = "NO-RECORD-FOUND"
        out.append(dict(prefix=fk[0], family_source=fk[1], p7_label=p7label,
                        s102_commands=" || ".join(f"{a}: {b}" for a, b, _ in rows102) or "none",
                        s102_verdict_files=" ".join(sorted({c for _, _, c in rows102})) or "none",
                        this_task_record=("data/lab/repro_g6_t1220-930aba/verdicts.csv"
                                          if (fk[0] in ("B1", "B6C") and p7[fk]["covered_ids"]
                                              and any(i in p7[fk]["covered_ids"].split() for i in
                                                      ["B6C-12"] + [f"B1-{n:02d}" for n in list(range(2, 11)) + [19]]))
                                          else "none"),
                        reexec_records="; ".join(f"{r['task_id']} {r['verdict_file']} => {r['governing_verdict']}"
                                                 for r in reexec) or "none",
                        xverify_records="; ".join(f"{r['record_dir']} => {r['governing_verdict']}" for r in xv) or "none",
                        label_all_records=lab))
    with open(OUT / "inventory_all_records.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(out)
    print(f"record dirs discovered {len(found)} (incl. this task); curated {len(RECORDS)}; "
          f"data receipt dirs discovered {len(data_dirs)}")
    for r in rec_rows:
        print(f"{r['kind']:18s} {r['task_id']:20s} {r['governing_verdict'][:60]:60s} -> {r['bears_on_families'][:90]}")
    n = {}
    for r in out:
        n[r["label_all_records"]] = n.get(r["label_all_records"], 0) + 1
    print("families by label over all record sources (information only):", n)
    for r in out:
        print(f"{r['p7_label']:12s} {r['label_all_records']:32s} {r['prefix']:5s} {r['family_source']}")


if __name__ == "__main__":
    main()
