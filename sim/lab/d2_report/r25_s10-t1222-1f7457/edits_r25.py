#!/usr/bin/env python3
"""Apply the D2 r25 / D1 r18 edits (units U-H, U-G3, U-23, U-RN, U-PE of the sealed PREREG P2).

Usage: python3 -I -B edits_r25.py <base_report> <base_register> <out_report> <out_register>
       python3 -I -B edits_r25.py --register-only <base_register> <out_register>   (revision 1)
       python3 -I -B edits_r25.py --masked <G3-masked base_report> <base_register> <out_report> <out_register>   (revision 2)
Deterministic text substitution only; refuses to run if the base hashes differ from PREREG P1.
"""
import hashlib, sys

BASE_REPORT_SHA = "5ce6df7ba3c0cc4fb72203b62360b80c744cf4551c0cba7feb9bedab540a11d4"
BASE_REGISTER_SHA = "65b1d02d4ad682eae5eba6c4433db3cbfcd5147f923fd72a97619bc429bd485c"

R1 = "t1221-0eef92"
R2 = "t1222-5d975e"
REC1 = "research/track-b/B4k-krein-index/reexec-step3c-t1221-0eef92/REPORT.md"
REC2 = "research/track-b/B4k-krein-index/reexec-step3c-b-t1222-5d975e/REPORT.md"
V1 = "data/lab/b4k/reexec_step3c-t1221-0eef92/verdicts.csv"
V2 = "data/lab/b4k/reexec_step3c_b-t1222-5d975e/verdicts.csv"
COV = "data/lab/d2_report/r25_s10-t1222-1f7457/coverage.csv"

HEADER_APPEND = (
    " **D2 r25 with D1 r18 corrections (lab task D2 r25 with D1 r18, task t1222-1f7457, 2026-12-22; author: Claude, "
    "research-author role), correction only, no status, Kind, Reviews or label change, UNREVIEWED until this task's review.** "
    "**[DERIVATION]** (premises: the committed `verdicts.csv` of the two G3 re-execution records and the per-item coverage rule "
    "sealed in `research/track-d/D2-r25-g3-t1222-1f7457/PREREG.md`) The §10.4 G3 row now reports the merged bracket-#B "
    f"re-execution record {R2} (governing REPRODUCED-WITHIN-TOLERANCE, with the certifier hard kill `KILL_S` raised from 570 "
    "to 1500 s as its only override to the evaluation code; its review record was not in this task's authoring snapshot of "
    "2026-12-22 and is not cited) beside the record "
    f"{R1}, whose governing NOT-DETERMINED (operational) stays of record; §10.5 gains row U10-23 with the per-item coverage "
    "of the 18 original binding items, a derivation and not a new verdict, under which none remains NOT-DETERMINED, on the "
    "recorded host and toolchain of each record only. No other report section changes. See `docs/lab/D2_R25_REPORT.md`."
)

G3_ROW = (
    "| G3 | **[NUMERICAL_OBSERVATION]** B4k step 3c (exact brackets), covered by two separate pre-registered re-execution "
    "records with separate PREREGs and separate governing verdicts, not one combined run; each statement holds on the recorded "
    "host and toolchain of its record (the same Apple M2 host class) only (row replaced in r24 and again in r25). "
    f"Record {R1} (PREREG SHA-256 `ab6d36f8…`; accepting cross-provider review record "
    f"`docs/research/review-records/{R1}/`): its governing pre-registered verdict stays **NOT-DETERMINED (operational)** "
    "as of record, with 12 items IDENTICAL, 0 DIFFERS and 6 NOT-DETERMINED. It reproduced identically the pencil self-test "
    "PASS, both dyadic end-point pairs, both matrix gates (MATCH) and export SHA-256 values, `checks.csv` byte for byte, and "
    "for (0.90, 0.1, 60) the binding fields `n_neg` 600/599, `sign detQ` −1/+1, CERTIFIED, the location "
    "$[3.536115, 3.608875]\\times10^{-8}$ and OUTSIDE for the frozen `dgeev` modulus 4.646556e-08. Its (0.30, 0.1, 60) "
    "evaluations were killed at the sealed 540 s phase cap; that timeout is not evidence for or against that bracket. "
    f"Record {R2} (bracket #B only; PREREG SHA-256 `dad14a11…`; merged as PR #135 after a cross-provider review whose "
    "findings F1–F3 its REPORT revision 1 answers; that review record was not in this task's authoring snapshot of 2026-12-22 and is not cited "
    "here): its governing pre-registered "
    "verdict is **REPRODUCED-WITHIN-TOLERANCE**, with 10 items IDENTICAL, 0 DIFFERS and 0 NOT-DETERMINED and differences "
    "confined to the sealed timing fields T1, T2 and T6. Its only override to the committed evaluation code was the "
    "certifier hard kill, with `KILL_S` raised from 570 to 1500 s by runtime rebinding of the module constant; separately, "
    "its driver limits were an outer cap of 1620 s on the phase-B background command and 300 s caps on prep and finish. "
    "For (0.30, 0.1, 60) it gave "
    "`n_neg` 600/599, `sign detQ` −1/+1, CERTIFIED, the location $[5.323091, 5.432230]\\times10^{-8}$ and OUTSIDE for the "
    "frozen `dgeev` modulus 1.320616e-07 (REAL), string-identical to the archive. The (0.30, 0.1, 60) per-evaluation times "
    f"were 390.4/395.3 s in the archive and 714.7/721.9 s in {R2}, a host observation only; neither the earlier kill nor the "
    "longer time is evidence for or against the bracket. The `dgeev` moduli are frozen step-3b inputs and were not re-run. "
    "Per the item-by-item composition recorded as a DERIVATION in row U10-23 (`" + COV + "`), every one of the 18 original "
    f"binding items of {R1} is shown IDENTICAL for its exact fields by a committed record: 12 by {R1}, 4 (I5–I8 at "
    f"(0.30, 0.1, 60)) by {R2}, and the 2 span items C2 and C3 part by part by the two records; no original item remains "
    "NOT-DETERMINED, so G3 is no longer open for the binding fields of (0.30, 0.1, 60) on the recorded host and toolchain. "
    "Not a reproduction of the full entries B4K-29, B4K-30 or B4K-31 (restriction of audit t1221-9da2ce, a cross-provider "
    "audit of reproduction records, not a review of register entries); the cluster-correspondence premise of B4K-32/B4K-33 "
    "is not addressed; nothing is stated about other hosts, the continuum, nonlinear stability or the hypothesis "
    "| `sh sim/lab/b4k/run_step3c.sh prep\\|A\\|B\\|finish`, driven by "
    "`python3 -I sim/lab/b4k/reexec_step3c_t1221-0eef92/run_phase.py <phase>` and `compare.py`; record "
    f"`{REC1}` §§2–3, 5; `{V1}` row `OVERALL`. Bracket #B: "
    "`python3 -I sim/lab/b4k/reexec_step3c_b_t1222-5d975e/run_phase.py check before\\|prep\\|B\\|finish\\|check after` and "
    f"`compare.py`; record `{REC2}` §§1–3, 5; `{V2}` row `OVERALL` "
    "| 526.5 s phase A; phase B killed at 540.1 s (cap 540 s); archive 323.2/316.4 s (A) and 390.4/395.3 s (B) per "
    f"evaluation; {R2}: phase B 722.4 s (outer cap 1620 s), 714.7/721.9 s (B) per evaluation "
    "| [reg: B4K-29; NUMERICAL_OBSERVATION; REVIEWED-SAME-PROVIDER] [reg: B4K-30; NUMERICAL_OBSERVATION; "
    "REVIEWED-SAME-PROVIDER] [reg: B4K-31; NUMERICAL_OBSERVATION; REVIEWED-SAME-PROVIDER] [unreg: U10-20] [unreg: U10-23] |"
)

U23_ROW = (
    "| U10-23 | **[DERIVATION]** (premises: the committed `verdicts.csv` files and the REPORT §3 tables of records "
    f"{R1} and {R2}, and the coverage rule P3 sealed in `research/track-d/D2-r25-g3-t1222-1f7457/PREREG.md`; the records' "
    "`cmp_bracket.txt` and `cmp_summary.txt` serve only as supplementary consistency checks) G3 per-item "
    f"composition (r25): of the 18 original binding items of {R1}, 12 are shown IDENTICAL by {R1}, 4 (I5–I8 at "
    f"(0.30, 0.1, 60), with reference strings byte-equal in both records) by {R2}, and the span items C2 (`bracket.csv` "
    f"rows A and B) and C3 (`summary.txt` lines 1–6) part by part, rows and lines of (0.90, 0.1, 60) and prep by {R1}, "
    f"row B and line 6 by {R2}; none remains NOT-DETERMINED. This is not a pre-registered verdict: the governing verdicts "
    f"stay NOT-DETERMINED (operational) for {R1} and REPRODUCED-WITHIN-TOLERANCE for {R2}, the latter with `KILL_S` "
    "raised from 570 to 1500 s as its only override to the evaluation code. Scope: binding fields only, on the recorded host and toolchain; `dgeev` values frozen, not "
    "re-run; no register status change "
    f"| `{COV}`, `{V1}`, `{V2}`, `{REC2}`, `docs/lab/D2_R25_REPORT.md` | not yet eligible for the article |"
)

RN_BLOCK = (
    "## D1 r18 revision note (task D1 r18 with D2 r25, task t1222-1f7457, 2026-12-22; author: Claude, research-author role; UNREVIEWED)\n"
    "\n"
    f"**What r18 records.** **[NUMERICAL_OBSERVATION]** The merged pre-registered re-execution record {R2} (`{REC2}`; bracket #B at (0.30,0.1,60) only, "
    "with the certifier hard kill `KILL_S` raised from 570 to 1500 s as its only override to the evaluation code; governing "
    "REPRODUCED-WITHIN-TOLERANCE; its review record was not in this task's authoring snapshot of 2026-12-22 and is not "
    "cited) bears on the (0.30,0.1,60) part of B4K-30 and B4K-31, beside the record "
    f"{R1}, whose governing NOT-DETERMINED (operational) stays of record. The dated r18 notes at the end of the file are "
    "additive reproduction-record notes on the recorded host and toolchain; they are not review dispositions.\n"
    "\n"
    "**They change no claim cell and no status.** **[DERIVATION]** (premises: the unchanged D1 status rule; checker rules K2 and K7) No entry is added or deleted; no Claim, Kind, Scope, Source, Status or "
    "Reviews / PRs cell changes (`data/lab/d2_report/r25_s10-t1222-1f7457/check.log`). Under the unchanged D1 status rule a "
    "re-execution record changes the status of no entry.\n"
    "\n"
)

PE_BLOCK = (
    "\n"
    f"### Per-entry notes, r18: bracket-#B re-execution record {R2} (D1 r18, 2026-12-22; UNREVIEWED)\n"
    "\n"
    "| Item | Entries | Primary source re-checked | Note |\n"
    "|---|---|---|---|\n"
    f"| r18/B4K-30 | B4K-30 | `{REC2}` §§1–3; `{V2}` rows I5, I6, I7 and `OVERALL`; `{COV}` "
    "| **Reproduction-record note (NUMERICAL_OBSERVATION, host-limited; (0.30,0.1,60) part).** Record "
    f"{R2} gives REPRODUCED-WITHIN-TOLERANCE (10 IDENTICAL, 0 DIFFERS, 0 NOT-DETERMINED) on its recorded host and "
    "toolchain, with the certifier hard kill `KILL_S` raised from 570 to 1500 s as the only override to the evaluation code "
    "(driver outer cap 1620 s on phase B): `n_neg` 600/599, "
    "`sign detQ` −1/+1, CERTIFIED and the location [5.323091e-08, 5.432230e-08], string-identical to the archive outside "
    f"the timing fields. The earlier record {R1} keeps its governing NOT-DETERMINED (operational) as of record. Not a "
    "reproduction of the full entry; nothing about other hosts, the continuum or nonlinear stability; no status change. |\n"
    f"| r18/B4K-31 | B4K-31 | `{REC2}` §§3, 5; `{V2}` rows I7, I8 and `OVERALL` "
    "| **Reproduction-record note (NUMERICAL_OBSERVATION, host-limited; (0.30,0.1,60) part).** In record "
    f"{R2} the re-certified (0.30,0.1,60) bracket again classifies the frozen step-3b `dgeev` modulus 1.320616e-07 "
    "(REAL) as OUTSIDE, on its recorded host and toolchain. `dgeev` itself was not re-run, so this is a comparison against "
    f"a frozen input. The (0.90,0.1,60) part rests on record {R1}. The ratio interval [2.4310, 2.4810] of this entry was "
    "not a binding item of either record and is not covered. Not a reproduction of the full entry; no status change. |\n"
)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def apply(rep, reg):
    lines = rep.split("\n")
    i19 = 18
    assert lines[i19].startswith("> **D2 r22 with D1 r16 corrections"), "header line 19 moved"
    lines[i19] = lines[i19] + HEADER_APPEND
    g3 = [i for i, l in enumerate(lines) if l.startswith("| G3 |")]
    assert len(g3) == 1
    lines[g3[0]] = G3_ROW
    u22 = [i for i, l in enumerate(lines) if l.startswith("| U10-22 |")]
    assert len(u22) == 1
    lines.insert(u22[0] + 1, U23_ROW)
    rep2 = "\n".join(lines)
    anchor = "## D1 r17 revision note"
    assert reg.count(anchor) == 1
    reg2 = reg.replace(anchor, RN_BLOCK + anchor, 1)
    assert reg2.endswith("\n")
    reg2 = reg2 + PE_BLOCK
    return rep2, reg2


MASKED_BASE_REPORT_SHA = "9659ac4650889155d747d2d273c46a71093d25b4180f052024c1a61ed413cb9d"  # PREREG_REV1 A2


def main():
    if sys.argv[1] == "--masked":  # revision 2 (PREREG_REV2 B2): G3-masked report base; the G3 line is replaced whole
        br, bg, orp, org = sys.argv[2:6]
        rep, reg = open(br, "rb").read(), open(bg, "rb").read()
        if sha(rep) != MASKED_BASE_REPORT_SHA or sha(reg) != BASE_REGISTER_SHA:
            sys.exit("base hash mismatch: refusing to edit")
        rep2, reg2 = apply(rep.decode(), reg.decode())
        open(orp, "w").write(rep2)
        open(org, "w").write(reg2)
        print("edits applied (masked report base):", sha(rep2.encode()), sha(reg2.encode()))
        return
    if sys.argv[1] == "--register-only":  # revision 1: the exact report base is not in the workspace
        bg, org = sys.argv[2:4]
        reg = open(bg, "rb").read()
        if sha(reg) != BASE_REGISTER_SHA:
            sys.exit("base hash mismatch: refusing to edit")
        anchor = "## D1 r17 revision note"
        reg = reg.decode()
        assert reg.count(anchor) == 1 and reg.endswith("\n")
        reg2 = reg.replace(anchor, RN_BLOCK + anchor, 1) + PE_BLOCK
        open(org, "w").write(reg2)
        print("register edits applied:", sha(reg2.encode()))
        return
    br, bg, orp, org = sys.argv[1:5]
    rep, reg = open(br, "rb").read(), open(bg, "rb").read()
    if sha(rep) != BASE_REPORT_SHA or sha(reg) != BASE_REGISTER_SHA:
        sys.exit("base hash mismatch: refusing to edit")
    rep2, reg2 = apply(rep.decode(), reg.decode())
    open(orp, "w").write(rep2)
    open(org, "w").write(reg2)
    print("edits applied:", sha(rep2.encode()), sha(reg2.encode()))


if __name__ == "__main__":
    main()
