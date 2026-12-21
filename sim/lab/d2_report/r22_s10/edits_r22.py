"""D2 r22 / D1 r16: apply the pre-registered §10.4/§10.5 and register edits to the pre-edit
files (checked by SHA-256) and write data/lab/d2_report/r22_s10/edits_r22.json.
Usage: python3 -I sim/lab/d2_report/r22_s10/edits_r22.py <pre_report> <pre_register>
No computation: text edits only."""
import hashlib, json, sys

PRE_REP = "e850cf2b79580e608840c053bb220c8917189bc6521afd9dfc5dd1005c6a1c2b"
PRE_REG = "191a7d1b159aabc0177d6530430ed392378a62942c0d76e830c900707432a59f"
REP = "publication/2026-12/TECHNICAL_REPORT.md"
REG = "publication/2026-12/CLAIMS_REGISTER.md"
B4K = "research/track-b/B4k-krein-index/reexec-step3ab-t1219-d21a87/REPORT.md"
S2D = "data/lab/b6d/reexec_stage2d-t1219-df340f/summary.txt"
S2C = "data/lab/b6d/reexec_stage2c-t1220-a8a32f/verdicts.csv"
S2CR = "research/track-b/B6d-two-body-solver-control/reexec-stage2c-t1220-a8a32f/REPORT.md"
G6R = "data/lab/repro_g6_t1220-930aba/cmp_FT.txt"
G6V = "data/lab/repro_g6_t1220-930aba/verdicts.csv"
G5R = "research/track-b/B4s-linear-spectral/reexec-t1220-b1229c/REPORT.md"
AUD = "data/lab/xaudit_reexec_t1221-9da2ce/findings.csv"
RES = " (restriction of audit t1221-9da2ce, a cross-provider audit of reproduction records, not a review of register entries)"

HEADER = ("> **D2 r22 with D1 r16 corrections (lab task D2 r22 with D1 r16, 2026-12-21; author: Claude, research-author role), "
          "correction only, no status, Kind, Reviews or label change, UNREVIEWED until this task's review.** §10.4 now records the five merged "
          "re-execution records for G1, G2, G5, G6 and G7 with the restrictions of the cross-provider audit t1221-9da2ce (an audit of "
          "reproduction records, not a review of register entries), keeps G3 open, and §10.5 gains rows U10-14 to U10-19. No other report "
          "section changes. See `docs/lab/D2_R22_REPORT.md`.")

HEAD104 = "### 10.4 Reproduction gaps and later re-execution records (scoped per gap; restricted per audit t1221-9da2ce)"

ROWS = {
"G1": ("| G1 | **[NUMERICAL_OBSERVATION]** B4k step 3a, five $h=0.1$ settings, re-executed by record t1219-d21a87: REPRODUCED-WITHIN-TOLERANCE on this host and toolchain only. "
       "Agreement is cited only for the binding fields of its rule E2: all 5 step-3a verdicts are INDEX-ZERO-PROVEN, the rule (a) binding tally FAIL=4, PASS=1, and the bracket certificates of `bracket.csv`. "
       "Observed matches outside the binding rule (E3), not reproduced claims: the sign of $S$, numerical deltas (`minK_delta`, `checks.csv` `value`) and the `dgeev` diagnostics. "
       "Uncommitted scratch exports, `dgeev` files and synthetic inputs are unavailable for rehashing. Not a reproduction of the full entries B4K-06, B4K-07 or B4K-08" + RES + " "
       "| `sh sim/lab/b4k/run_step3.sh`; record `" + B4K + "` §4, `data/lab/b4k/reexec_step3ab-t1219-d21a87/verdicts.csv` "
       "| 643 s committed (`data/lab/b4k/step3/summary.txt`); 574.4 s re-run "
       "| [reg: B4K-06; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [reg: B4K-07; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [reg: B4K-08; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [unreg: U10-14] |",
       [("INDEX-ZERO-PROVEN", B4K), ("FAIL=4, PASS=1", B4K), ("574.4 s", B4K), ("643", "data/lab/b4k/step3/summary.txt"), ("REPRODUCED-WITHIN-TOLERANCE", B4K)]),
"G2": ("| G2 | **[NUMERICAL_OBSERVATION]** B4k step 3b at (0.30, 0.1, 60), (0.70, 0.1, 60), (0.90, 0.1, 60) with the exact bracket at (0.474, 0.1, 60), re-executed by record t1219-d21a87: REPRODUCED-WITHIN-TOLERANCE on this host and toolchain only. "
       "Agreement is cited only for the E2 binding fields: VERDICT TALLY INDEX-ZERO-PROVEN=3, the rule (a) binding tally FAIL=1, PASS=2, the dual-tolerance readings and the bracket certificate (`lam_lo`, `lam_hi`, signs). "
       "Observed matches outside the binding rule (E3), not reproduced claims: `minK_delta`, conjugacy and positive-real counts, `dgeev_mag`, `dgeev_type` and the B4K-11 magnitude and factor. "
       "Uncommitted scratch exports, `dgeev` files and synthetic inputs are unavailable for rehashing. Not a reproduction of the full entries B4K-09, B4K-10 or B4K-11" + RES + " "
       "| `sh sim/lab/b4k/run_step3b.sh`; record `" + B4K + "` §5 "
       "| 700 s committed (`data/lab/b4k/step3b/summary.txt`); 705.7 s re-run "
       "| [reg: B4K-09; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [reg: B4K-10; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [reg: B4K-11; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [unreg: U10-14] |",
       [("INDEX-ZERO-PROVEN=3", B4K), ("FAIL=1, PASS=2", B4K), ("705.7 s", B4K), ("700", "data/lab/b4k/step3b/summary.txt")]),
"G7-2d": ("| G7-2d | **[NUMERICAL_OBSERVATION]** B6d stage-2d ladder, re-executed by record t1219-df340f: governing verdict REPRODUCED-WITHIN-TOLERANCE on this host and toolchain only. "
       "It reproduces the X3 limit verdict UNDECIDED under both exterior conditions at $R_0=24$ only, with x_inf-1 = 1.9194 ± 0.0303 pp (two-centre) and 1.9234 ± 0.0951 pp (origin-centred), string-identical to the committed `summary.txt`. "
       "Nothing is stated for other $R_0$, for solver accuracy or for the joint limit "
       "| stage-2d runner in `sim/lab/b6d/stage2d/`; record `research/track-b/B6d-two-body-solver-control/reexec-stage2d-t1219-df340f/REPORT.md`, `" + S2D + "` "
       "| summed `__command__` wall time 964 s in the committed `timing.csv` "
       "| [reg: B6D-31; NUMERICAL_OBSERVATION; UNREVIEWED] [unreg: U10-15] |",
       [("1.9194", S2D), ("0.0303", S2D), ("1.9234", S2D), ("0.0951", S2D), ("UNDECIDED", S2D)]),
"G7-2c": ("| G7-2c | **[NUMERICAL_OBSERVATION]** B6d stage-2c ladder, re-executed by the record t1220-a8a32f (finished in t1220-dcffc0): the governing pre-registered verdict of record is NOT-REPRODUCED (`verdicts.csv` row `OVERALL`, column `verdict`), from one binding difference, the pilot label `decision` (committed PARTIAL-GO, regenerated GO). "
       "Beside it, not replacing it: the record's diagnosis that `decision` depends on wall-clock time alone, and the reading under the sealed P4 rule, which excluded `decision`, REPRODUCED-WITHIN-TOLERANCE (column `verdict_sealed_P4`). "
       "Whether `decision` is a timing field is an open owner decision; final wording pending OD-013. No register entry is credited by this row "
       "| stage-2c runner in `sim/lab/b6d/stage2c/`; record `" + S2CR + "` §§1, 3, 4; `" + S2C + "` "
       "| summed `__command__` wall time 1366 s in the committed `timing.csv` "
       "| [unreg: U10-16] |",
       [("NOT-REPRODUCED", S2C), ("REPRODUCED-WITHIN-TOLERANCE", S2C), ("PARTIAL-GO", S2CR), ("OVERALL", S2C), ("verdict_sealed_P4", S2C)]),
"G5": ("| G5 | **[NUMERICAL_OBSERVATION]** B4s spectra, re-executed in the record lineage t1220-b1229c / t1220-663391 (runs C and D governing): G5-CLOSED-VERDICT-FIELDS on this host and toolchain only. "
       "Governing are the C/D verdict fields and threshold checks: R1 12/12 IDENTICAL in both runs, R2 pass, the GROWING threshold NOT CROSSED; no verdict movement observed, so B4S-14 is neither confirmed nor refuted. "
       "Descriptive (R3) or post hoc, not binding: peak and rounding-level comparisons, e.g. `max_re` string-identical in 46/48 (C) and 38/48 (D) main rows. "
       "Disclosed: the H12 structural prediction fails at (0.70, 1) in run D (and A, B) outside the label; the A/B label mapping is post hoc; run B is not the historical r2 pinned rerun. "
       "Not a reproduction of the full entries B4S-01, B4S-02, B4S-03 or B4S-14" + RES + " "
       "| `sh sim/lab/b4s/run_all.sh`; record `" + G5R + "` §§9–11, `sh sim/lab/b4s/reexec_t1220-b1229c/g5_final.sh` "
       "| 11 min (archived r0 run) and 13 min (r2 pinned run), B4s report §10 "
       "| [reg: B4S-01; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [reg: B4S-02; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [reg: B4S-03; NUMERICAL_OBSERVATION; REVIEWED-CROSS-PROVIDER] [reg: B4S-14; NUMERICAL_OBSERVATION; UNREVIEWED] [unreg: U10-18] |",
       [("G5-CLOSED-VERDICT-FIELDS", G5R), ("12/12 IDENTICAL", G5R), ("46/48", G5R), ("38/48", G5R), ("NOT CROSSED", G5R), ("not** the historical r2", G5R)]),
"G6": ("| G6 | **[NUMERICAL_OBSERVATION]** Re-executed by record t1220-930aba, on log evidence only (no retained raw rerun pairs): the B1 TEST 2 generated controls (REPRODUCED-WITHIN-TOLERANCE), and the B6c ladders of the four selected grids G_ref, G_h32, G_h16 and G_r80 under the capped origin-centred setup, with the selected rows (16 `force_table.csv` and 36 `verdict.csv` rows) REPRODUCED-BYTE-IDENTICAL. "
       "Excluded from this reproduction statement: the smaller-box test (c) failures at $R_0=36$ on G_r52 and G_z60, whose grids were not re-run (committed raw inputs reused). "
       "Not a reproduction of the full entries B6C-12, B1-02 to B1-10 or B1-19" + RES + ". "
       "Never re-run (inventory `data/lab/repro_g6_t1220-930aba/inventory.csv`): 18 of 25 family rows are NOT-RE-RUN, carrying 143 draft-cited entries, 66 of them numerical, in the prefixes B4K, B4S, B6, B6D, C1N, E2S and J1R "
       "| the commands named in the respective reports; record `research/track-b/repro-g6-t1220-930aba/REPORT.md`, `" + G6V + "` "
       "| not assessed "
       "| [reg: B6C-12; CONDITIONAL_CONSTRUCTION; REVIEWED-SAME-PROVIDER] [reg: B1-19; NUMERICAL_OBSERVATION; UNREVIEWED] [unreg: U10-17] |",
       [("ref=16", G6R), ("ref=36", G6R), ("REPRODUCED-BYTE-IDENTICAL", G6V), ("REPRODUCED-WITHIN-TOLERANCE", G6V), ("G_r52", "research/track-b/repro-g6-t1220-930aba/PREREG.md")]),
}
OLD_G = {"G1": "| G1 |", "G2": "| G2 |", "G7": "| G7 |", "G5": "| G5 |", "G6": "| G6 |"}

BULLET = ("- **[MODEL_ASSUMPTION]** Every re-execution statement in this table concerns only committed finite outputs of the classical M-FLS implementations on the recorded host and toolchain of each record; "
          "it says nothing about physical accuracy, continuum limits, portability or the Dynamic-Space Hypothesis, raises no register status, and OD-005, OD-007, OD-009, OD-010, OD-012 and OD-013 remain open. [unreg: U10-19]")

UROWS = [
"| U10-14 | **[NUMERICAL_OBSERVATION]** B4k steps 3a/3b re-execution t1219-d21a87: binding verdicts, rule (a) tallies and bracket certificates agree; E3 fields are observed matches only; no full-entry reproduction of B4K-06 to B4K-11 | `" + B4K + "`, `data/lab/b4k/reexec_step3ab-t1219-d21a87/verdicts.csv`, `" + AUD + "` | not yet eligible for the article |",
"| U10-15 | **[NUMERICAL_OBSERVATION]** Stage-2d re-execution t1219-df340f: UNDECIDED under both exterior conditions at $R_0=24$ only | `research/track-b/B6d-two-body-solver-control/reexec-stage2d-t1219-df340f/REPORT.md`, `" + S2D + "` | not yet eligible for the article |",
"| U10-16 | **[NUMERICAL_OBSERVATION]** Stage-2c re-execution: governing NOT-REPRODUCED; timing diagnosis and sealed-P4 reading beside it; final wording pending OD-013 | `" + S2CR + "`, `" + S2C + "` | not yet eligible for the article |",
"| U10-17 | **[NUMERICAL_OBSERVATION]** G6 re-execution t1220-930aba: B1 TEST 2 generated controls and selected rows of four grids, log evidence only; G_r52/G_z60 test (c) failures excluded; never-re-run inventory counts | `research/track-b/repro-g6-t1220-930aba/REPORT.md`, `" + G6V + "`, `data/lab/repro_g6_t1220-930aba/inventory.csv` | not yet eligible for the article |",
"| U10-18 | **[NUMERICAL_OBSERVATION]** G5 record: C/D verdict fields and thresholds governing, no movement observed; peaks and rounding descriptive or post hoc; H12 failure and post hoc A/B mapping disclosed; run B is not historical r2 | `" + G5R + "` §§9–11, `data/lab/b4s/reexec-t1220-b1229c/g5_final.txt` | not yet eligible for the article |",
"| U10-19 | **[MODEL_ASSUMPTION]** Scope of all §10.4 re-execution statements (N3); audit t1221-9da2ce restricts, and does not review, register entries | `research/track-b/xaudit-reexec-t1221-9da2ce/AUDIT.md`, `" + AUD + "` | not yet eligible for the article |",
]

R16 = """
## D1 r16 revision note (task D1 r16 with D2 r22, 2026-12-21; author: Claude, research-author role; UNREVIEWED)

**What r16 records.** Five merged pre-registered re-execution records bear on entries of this register: t1219-d21a87 (B4k steps 3a/3b), t1219-df340f (B6d stage 2d), t1220-a8a32f finished in t1220-dcffc0 (B6d stage 2c), t1220-b1229c / t1220-663391 (B4s spectra) and t1220-930aba (B1 TEST 2, B6c ladders, inventory). The cross-provider audit t1221-9da2ce (`research/track-b/xaudit-reexec-t1221-9da2ce/AUDIT.md`) is an audit of those reproduction records, not a review of register entries, and promotes no entry. Its findings were re-checked against each record's own PREREG rule and data files (`docs/lab/D2_R22_REPORT.md`). The dated r16 notes below are additive reproduction-record notes with the audit's restrictions; they are not review dispositions.

**They change no claim cell and no status.** No entry is added or deleted; no Claim, Kind, Scope, Source, Status or Reviews / PRs cell changes; this note and the r16 table at the end of the file are the only register changes (`data/lab/d2_report/r22_s10/register_fields_unchanged.log`).
"""

R16_TABLE_HEAD = ["", "### Per-entry notes, r16: re-execution records, restricted per audit t1221-9da2ce (D1 r16, 2026-12-21; UNREVIEWED)", "",
                  "| Item | Entries | Primary source re-checked | Note |", "|---|---|---|---|"]
R16_ROWS = [
"| r16/B4K | B4K-06, B4K-07, B4K-08, B4K-09, B4K-10, B4K-11 | `" + B4K + "` §§4–5; `data/lab/b4k/reexec_step3ab-t1219-d21a87/verdicts.csv`; PREREG E2/E3 | **Reproduction-record note (NUMERICAL_OBSERVATION, host-limited).** Record t1219-d21a87 gives REPRODUCED-WITHIN-TOLERANCE for steps 3a and 3b on its recorded host and toolchain. Only binding verdicts, rule (a) tallies, dual-tolerance readings and bracket certificates are reproduced; signs, numerical deltas and `dgeev` diagnostics are observed matches outside the binding rule (E3). Not a reproduction of the full entries. No status change. |",
"| r16/B6D-31 | B6D-31 | `research/track-b/B6d-two-body-solver-control/reexec-stage2d-t1219-df340f/REPORT.md`; `" + S2D + "` | **Reproduction-record note (NUMERICAL_OBSERVATION, host-limited).** Record t1219-df340f reproduces the stage-2d X3 limit verdict UNDECIDED under both exterior conditions at $R_0=24$ only (1.9194 ± 0.0303 pp and 1.9234 ± 0.0951 pp). The separate stage-2c record is NOT-REPRODUCED as governing verdict, final wording pending OD-013; it is not credited here. No status change. |",
"| r16/B6C-12 | B6C-12 | `research/track-b/repro-g6-t1220-930aba/PREREG.md` P3; `" + G6R + "` | **Reproduction-record note (NUMERICAL_OBSERVATION, log evidence only).** Record t1220-930aba reproduces the selected rows of the four grids G_ref, G_h32, G_h16 and G_r80 under the capped origin-centred setup. The test (c) failures at $R_0=36$ on G_r52 and G_z60 are excluded from the reproduction statement (grids not re-run). Not a reproduction of the full entry. No status change. |",
"| r16/B1 | B1-02, B1-03, B1-04, B1-05, B1-06, B1-07, B1-08, B1-09, B1-10, B1-19 | `research/track-b/repro-g6-t1220-930aba/REPORT.md`; `" + G6V + "` row `B1` | **Reproduction-record note (NUMERICAL_OBSERVATION, log evidence only).** Record t1220-930aba gives REPRODUCED-WITHIN-TOLERANCE for the B1 TEST 2 generated controls on its recorded host; the historical rounded samples in `data/lab/b1/original.txt` remain fixed inputs, not re-derived. Cited with the G6 family restriction of the audit; not a reproduction of the full entries. No status change. |",
"| r16/B4S | B4S-01, B4S-02, B4S-03, B4S-14 | `" + G5R + "` §11; `data/lab/b4s/reexec-t1220-b1229c/g5_final.txt` | **Reproduction-record note (NUMERICAL_OBSERVATION, host-limited).** Runs C/D give G5-CLOSED-VERDICT-FIELDS: verdict fields and threshold checks agree, no verdict movement observed (B4S-14 neither confirmed nor refuted). Peak and rounding comparisons are descriptive (R3) or post hoc; the H12 failure, the post hoc A/B mapping and that run B is not historical r2 are disclosed in the record. Not a reproduction of the full entries. No status change. |",
]

def sha(b): return hashlib.sha256(b).hexdigest()

def main():
    rep_b = open(sys.argv[1], "rb").read(); reg_b = open(sys.argv[2], "rb").read()
    assert sha(rep_b) == PRE_REP and sha(reg_b) == PRE_REG, "pre-edit hash mismatch"
    L = rep_b.decode().split("\n")
    # header line after the D2 r21 header line
    i21 = next(i for i, l in enumerate(L) if l.startswith("> **D2 r21 with D1 r15"))
    L.insert(i21 + 1, HEADER)
    a = L.index("### 10.4 Reproduction gaps (not re-run by this audit; gaps, not failures)")
    L[a] = HEAD104
    b = L.index("### 10.5 Unregistered statements of this section")
    changed = [HEADER, HEAD104]
    for k in ["G1", "G2", "G5", "G6"]:
        j = next(i for i in range(a, b) if L[i].startswith(OLD_G[k]))
        L[j] = ROWS[k][0]; changed.append(L[j])
    j = next(i for i in range(a, b) if L[i].startswith(OLD_G["G7"]))
    L[j:j + 1] = [ROWS["G7-2d"][0], ROWS["G7-2c"][0]]; changed += [ROWS["G7-2d"][0], ROWS["G7-2c"][0]]
    b = L.index("### 10.5 Unregistered statements of this section")
    L.insert(b - 1, ""); L.insert(b, BULLET); changed.append(BULLET)
    e = L.index("<!-- D2-SECTION-10-END -->")
    L[e:e] = UROWS; changed += UROWS
    rep_new = "\n".join(L)
    G = reg_b.decode().split("\n")
    i14 = G.index("## D1 r14 revision note (task D1 r14 with D2 r20, 2026-12-19; author: Claude, research-author role; UNREVIEWED)")
    r16 = R16.strip("\n").split("\n") + [""]
    G[i14:i14] = r16
    tail = R16_TABLE_HEAD + R16_ROWS
    if G[-1] == "": G[-1:-1] = tail
    else: G += tail
    reg_new = "\n".join(G)
    open(REP, "w").write(rep_new); open(REG, "w").write(reg_new)
    tokens = {k: v[1] for k, v in ROWS.items()}
    json.dump({"pre_report_sha256": PRE_REP, "pre_register_sha256": PRE_REG,
               "report_changed_lines": changed, "register_added_lines": r16 + tail,
               "row_tokens": tokens, "header": HEADER, "heading_10_4": HEAD104,
               "inventory": {"rows": 25, "not_re_run": 18, "draft_cited": 143, "numerical": 66,
                             "prefixes": ["B4K", "B4S", "B6", "B6D", "C1N", "E2S", "J1R"]},
               "post_report_sha256": sha(rep_new.encode()), "post_register_sha256": sha(reg_new.encode())},
              open("data/lab/d2_report/r22_s10/edits_r22.json", "w"), indent=1, ensure_ascii=False)
    print("edits applied", sha(rep_new.encode()), sha(reg_new.encode()))

if __name__ == "__main__":
    main()
