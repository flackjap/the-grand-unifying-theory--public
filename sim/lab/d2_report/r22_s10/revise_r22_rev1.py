"""D2 r22 / D1 r16 revision 1 (review findings F2, F3, F5, F8; PREREG_R22_REV1.md).
Applies text replacements to the revision-0 output (checked by SHA-256) and rewrites edits_r22.json
(full text of every r22 line after revision 1, the revision-0 text of each line changed here, tokens, numbers).
Usage: python3 -I sim/lab/d2_report/r22_s10/revise_r22_rev1.py      (from the repository root; text only)"""
import hashlib, importlib.util, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("e0", os.path.join(HERE, "edits_r22.py")); e0 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(e0)
REP, REG = e0.REP, e0.REG
POST0_REP = "894c67632e6eb4bc1ebfddda8c7e9330cb66cd90fd571c91418398082549ffe7"
POST0_REG = "6f1730424bdf1eb8988c516806322fb994c6085cf172ad38f0df605c69aaa6d9"
EJ = "data/lab/d2_report/r22_s10/edits_r22.json"
B4K, G5R, RES, G6V, S2C, S2CR, AUD = e0.B4K, e0.G5R, e0.RES, e0.G6V, e0.S2C, e0.S2CR, e0.AUD
G6P = "research/track-b/repro-g6-t1220-930aba/REPORT.md"
INV, INVA, INVE = ("data/lab/repro_g6_t1220-930aba/inventory.csv", "data/lab/repro_g6_t1220-930aba/inventory_all_records.csv",
                   "data/lab/repro_g6_t1220-930aba/inventory_entries.csv")
PKG = "data/lab/b4s/reexec-t1220-b1229c/packaging_check.log"

HEADER = ("> **D2 r22 with D1 r16 corrections, revision 1 (lab task D2 r22 with D1 r16, 2026-12-21; author: Claude, research-author role; "
          "revision 1 addresses the cross-provider review of this task), correction only, no status, Kind, Reviews or label change, UNREVIEWED until this task's review.** "
          "§10.4 now records the five merged re-execution records for G1, G2, G5, G6 and G7 with the restrictions of the cross-provider audit t1221-9da2ce (an audit of "
          "reproduction records, not a review of register entries), keeps G3 open, and §10.5 gains rows U10-14 to U10-19. No other report "
          "section changes. See `docs/lab/D2_R22_REPORT.md`.")

def r(old, a, b):
    assert old.count(a) == 1, a
    return old.replace(a, b)

G1 = r(e0.ROWS["G1"][0], "record `" + B4K + "` §4, ", "record `" + B4K + "` §§4.1, 4.3, ")
G2 = r(e0.ROWS["G2"][0], "record `" + B4K + "` §5 ", "record `" + B4K + "` §§4.2, 4.3, `data/lab/b4k/reexec_step3ab-t1219-d21a87/verdicts.csv` ")
G7C = r(e0.ROWS["G7-2c"][0], "No register entry is credited by this row ",
        "No register entry is credited by this row; the stage-2c entries B6D-21 … B6D-28 stay uncredited ")
G5 = r(e0.ROWS["G5"][0], "(runs C and D governing): ",
       "(runs C and D governing; packaging revision t1220-ecdb9d consolidated the tables and changed no finding): ")
G5 = r(G5, "run B is not the historical r2 pinned rerun. ",
       "run B is not the historical r2 pinned rerun; runs C and D ran as chunked contexts, with the same chunk of C and D concurrently "
       "(8 omega jobs on 8 logical CPUs, deviation D10); the C3/C4 controls were not recomputed (archived r0 lines reused). ")
G5 = r(G5, "record `" + G5R + "` §§9–11, `sh sim/lab/b4s/reexec_t1220-b1229c/g5_final.sh` ",
       "record `" + G5R + "` §§9–12; the G5 record is re-checked by `sh sim/lab/b4s/reexec_t1220-b1229c/packaging_check.sh <scratch dir>/verdict_table.csv` "
       "(unpacks the consolidated tables in scratch; log `" + PKG + "`). `g5_final.sh` needs `pack_tables.py unpack` first and is not to be run directly on the committed packaged directory ")
G6 = r(e0.ROWS["G6"][0], "the B1 TEST 2 generated controls (REPRODUCED-WITHIN-TOLERANCE), ",
       "the B1 TEST 2 generated controls (REPRODUCED-WITHIN-TOLERANCE; the historical rounded samples in `data/lab/b1/original.txt` remain a fixed input, not re-derived), ")
INV_OLD = ("Never re-run (inventory `data/lab/repro_g6_t1220-930aba/inventory.csv`): 18 of 25 family rows are NOT-RE-RUN, carrying 143 draft-cited entries, "
           "66 of them numerical, in the prefixes B4K, B4S, B6, B6D, C1N, E2S and J1R ")
INV_NEW = ("Inventory in its P7 scope (`" + INV + "`, where NOT-RE-RUN means no re-execution record in §10.2 or in t1220-930aba, not that a family was never re-run): "
           "18 of 25 family rows are NOT-RE-RUN, carrying 143 draft-cited entries, 66 of them numerical or conditional (`n_numerical`: 63 NUMERICAL_OBSERVATION, 3 CONDITIONAL_CONSTRUCTION). "
           "Five of those 18 rows (66 draft-cited entries, 36 numerical or conditional) are the families whose re-execution records are reported in rows G1, G2, G5, G7-2d and G7-2c of this table "
           "(G7-2c with the governing NOT-REPRODUCED). Repository-wide (`" + INVA + "`), 13 of 25 family rows have no re-execution record "
           "(7 NO-RECORD-FOUND, 6 CROSS-VERIFIED-ONLY), carrying 77 draft-cited entries, 30 of them numerical or conditional (28 NUMERICAL_OBSERVATION, 2 CONDITIONAL_CONSTRUCTION), "
           "in the prefixes B4K, B6, B6D, C1N, E2S and J1R ")
G6 = r(G6, INV_OLD, INV_NEW)

U17_OLD = next(u for u in e0.UROWS if u.startswith("| U10-17 |"))
U18_OLD = next(u for u in e0.UROWS if u.startswith("| U10-18 |"))
U17 = ("| U10-17 | **[NUMERICAL_OBSERVATION]** G6 re-execution t1220-930aba: B1 TEST 2 generated controls (`original.txt` a fixed historical input) and selected rows of four grids, log evidence only; "
       "G_r52/G_z60 test (c) failures excluded; inventory counts in the P7 scope and repository-wide (13 of 25 family rows with no re-execution record) "
       "| `" + G6P + "`, `" + G6V + "`, `" + INV + "`, `" + INVA + "`, `" + INVE + "` | not yet eligible for the article |")
U18 = ("| U10-18 | **[NUMERICAL_OBSERVATION]** G5 record (lineage t1220-b1229c / t1220-663391, packaging t1220-ecdb9d): C/D verdict fields and thresholds governing, no movement observed; "
       "peaks and rounding descriptive or post hoc; H12 failure, post hoc A/B mapping, chunked concurrent C/D contexts and reused C3/C4 controls disclosed; run B is not historical r2 "
       "| `" + G5R + "` §§9–12, `data/lab/b4s/reexec-t1220-b1229c/g5_final.txt`, `" + PKG + "` | not yet eligible for the article |")

REPL_REP = {e0.HEADER: HEADER, e0.ROWS["G1"][0]: G1, e0.ROWS["G2"][0]: G2, e0.ROWS["G7-2c"][0]: G7C, e0.ROWS["G5"][0]: G5,
            e0.ROWS["G6"][0]: G6, U17_OLD: U17, U18_OLD: U18}

R16B4K_OLD = e0.R16_ROWS[0]; R16B6D_OLD = e0.R16_ROWS[1]; R16B4S_OLD = e0.R16_ROWS[4]
R16B4K = r(R16B4K_OLD, "` §§4–5; ", "` §§4.1–4.3; ")
R16B6D = r(R16B6D_OLD, "it is not credited here. ", "it is not credited here, and B6D-21 … B6D-28 stay uncredited. ")
R16B4S = r(R16B4S_OLD, "`" + G5R + "` §11; `data/lab/b4s/reexec-t1220-b1229c/g5_final.txt` ",
           "`" + G5R + "` §§11–12; `data/lab/b4s/reexec-t1220-b1229c/g5_final.txt`; `" + PKG + "` ")
R16B4S = r(R16B4S, "Runs C/D give G5-CLOSED-VERDICT-FIELDS: ",
           "Runs C/D (tables consolidated by packaging revision t1220-ecdb9d, no finding changed; re-check with `packaging_check.sh`, not `g5_final.sh` on the committed directory) give G5-CLOSED-VERDICT-FIELDS: ")
R16B4S = r(R16B4S, "that run B is not historical r2 are disclosed in the record. ",
           "that run B is not historical r2 are disclosed in the record, as are the chunked contexts with concurrent C/D chunks (deviation D10) and the reused, not recomputed, C3/C4 controls. ")
REV1_NOTE = ("**Revision 1 (same task, after its cross-provider review).** The r16 notes for B4K, B6D-31 and B4S were corrected (locators, the B4s packaging revision t1220-ecdb9d, "
             "the B6D-21 … B6D-28 non-credit, the chunked-context and reused-control disclosure). The field comparison now covers every main-table claim row "
             "(`data/lab/d2_report/r22_s10/register_fields_unchanged.log`). Still UNREVIEWED.")
REPL_REG = {R16B4K_OLD: R16B4K, R16B6D_OLD: R16B6D, R16B4S_OLD: R16B4S}

S3B = "research/track-b/B4k-krein-index/REPORT_STEP3B.md"; S2D = e0.S2D; B4SR = "research/track-b/B4s-linear-spectral/REPORT.md"
PRE1 = "data/lab/d2_report/r22_s10/PREREG_R22_REV1.md"; CI, T2D, T2C = "COMPUTED:inventory", "COMPUTED:timing2d", "COMPUTED:timing2c"
# rule (j): every number token (numtok.py) of every r22 line, keyed by the line's first table cell (or line kind), with its source
NUMBERS = {
 "header": {"1": PRE1}, "heading": {"10.4": REP},
 "G1": {"0.1": B4K, "1": B4K, "4": B4K, "5": B4K, "574.4": B4K, "643": "data/lab/b4k/step3/summary.txt"},
 "G2": {"0.1": B4K, "0.30": S3B, "0.474": B4K, "0.70": S3B, "0.90": S3B, "1": B4K, "2": B4K, "3": B4K, "60": S3B,
        "700": "data/lab/b4k/step3b/summary.txt", "705.7": B4K},
 "G5": {"0.70": G5R, "1": G5R, "8": G5R, "11": B4SR, "12": G5R, "13": B4SR, "38": G5R, "46": G5R, "48": G5R},
 "G6": {"2": CI, "3": CI, "6": CI, "7": CI, "13": CI, "16": "data/lab/repro_g6_t1220-930aba/cmp_FT.txt", "18": CI, "25": CI,
        "28": CI, "30": CI, "36": "data/lab/repro_g6_t1220-930aba/cmp_FT.txt", "63": CI, "66": CI, "77": CI, "143": CI},
 "G7-2d": {"0.0303": S2D, "0.0951": S2D, "1.9194": S2D, "1.9234": S2D, "24": AUD, "964": T2D},
 "G7-2c": {"1366": T2C},
 "U10-15": {"24": AUD}, "U10-17": {"2": G6P, "13": CI, "25": CI},
 "r16note": {"1": PRE1, "2": G6P},
 "r16/B6D-31": {"0.0303": S2D, "0.0951": S2D, "1.9194": S2D, "1.9234": S2D, "24": AUD},
 "r16/B6C-12": {"36": "research/track-b/repro-g6-t1220-930aba/PREREG.md"}, "r16/B1": {"2": G6P},
}

def sha(s): return hashlib.sha256(s.encode()).hexdigest()

def main():
    rep = open(REP).read(); reg = open(REG).read()
    assert sha(rep) == POST0_REP and sha(reg) == POST0_REG, "revision-0 output hash mismatch"
    E = json.load(open(EJ))
    L = rep.split("\n")
    pin0 = sha("\n".join(l for l in L if l not in set(E["report_changed_lines"])))
    for a, b in REPL_REP.items():
        assert L.count(a) == 1; L[L.index(a)] = b
    G = reg.split("\n")
    for a, b in REPL_REG.items():
        assert G.count(a) == 1; G[G.index(a)] = b
    anchor = next(i for i, l in enumerate(G) if l.startswith("**They change no claim cell and no status.**"))
    G[anchor + 1:anchor + 1] = ["", REV1_NOTE]
    rep1, reg1 = "\n".join(L), "\n".join(G)
    chg = [REPL_REP.get(l, l) for l in E["report_changed_lines"]]
    added = [REPL_REG.get(l, l) for l in E["register_added_lines"]]
    k = next(i for i, l in enumerate(added) if l.startswith("**They change no claim cell and no status.**"))
    added[k + 1:k + 1] = ["", REV1_NOTE]
    assert all(l in L for l in chg) and all(l in G for l in added if l)
    rows = {k2: v[1] for k2, v in e0.ROWS.items()}
    rows["G5"] = rows["G5"] + [["t1220-ecdb9d", G5R], ["8 omega jobs", G5R], ["C3/C4 controls were not recomputed", G5R],
                               ["G5-CLOSED-VERDICT-FIELDS", PKG], ["packaging_check.sh", G5R]]
    rows["G7-2c"] = rows["G7-2c"] + [["B6D-21 … B6D-28", G6P]]
    rows["G6"] = rows["G6"] + [["NOT-RE-RUN means", G6P], ["original.txt", AUD]]
    E.update({"revision": 1, "numbers": NUMBERS,"prereg_rev1": "data/lab/d2_report/r22_s10/PREREG_R22_REV1.md",
              "report_changed_lines": chg, "register_added_lines": added, "row_tokens": rows,
              "header": HEADER,
              "rev1_before_after": [{"before": a, "after": b} for a, b in list(REPL_REP.items()) + list(REPL_REG.items())] + [{"before": None, "after": REV1_NOTE}],
              "pre_r22_rows_verbatim": "unrecoverable in this workspace (revision-0 scratch snapshot no longer present; no git history); pre-r22 report SHA-256 = pre_report_sha256",
              "post0_report_sha256": POST0_REP, "post0_register_sha256": POST0_REG,
              "post_report_sha256": sha(rep1), "post_register_sha256": sha(reg1),
              "inventory": {"p7": {"rows": 25, "not_re_run": 18, "draft_cited": 143, "numkind": 66, "numobs": 63, "cc": 3},
                            "p7_with_record": {"rows": 5, "draft_cited": 66, "numkind": 36},
                            "all_records_none": {"rows": 13, "no_record_found": 7, "cross_verified_only": 6, "draft_cited": 77, "numkind": 30,
                                                 "numobs": 28, "cc": 2, "prefixes": ["B4K", "B6", "B6D", "C1N", "E2S", "J1R"]}}})
    E.pop("inventory_old", None)
    O = json.load(open("data/lab/d2_report/r22_s10/outside_sha256.json"))
    O["report_minus_r22_lines_pin"] = pin0
    O["pin_note"] = ("SHA-256 of the revision-0 report with every revision-0 r22 line removed; edits_r22.py touches only those lines "
                     "(plus one inserted blank line), so this pins G3, G4, U10-1..U10-13 and every other unchanged line")
    open(REP, "w").write(rep1); open(REG, "w").write(reg1)
    json.dump(E, open(EJ, "w"), indent=1, ensure_ascii=False)
    json.dump(O, open("data/lab/d2_report/r22_s10/outside_sha256.json", "w"), indent=1)
    print("revision 1 applied", sha(rep1), sha(reg1), "pin", pin0)

if __name__ == "__main__":
    main()
