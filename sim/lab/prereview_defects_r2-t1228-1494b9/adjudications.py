#!/usr/bin/env python3
"""Author adjudications (PREREG Q5) for every location in locations.csv -> verdicts.json.

Each entry: verdict, verbatim anchor, basis (naming the re-derivation file), the t1228 verdict where one exists
(compared, not adopted), and for NEEDS-REWORDING / ERROR-FOUND the minimal correction (old -> new substring)
used only by the blocker probe on a scratch copy.
Usage: python3 -I adjudications.py --root . --out data/lab/prereview_defects_r2-t1228-1494b9
"""
import argparse, csv, json, re
from pathlib import Path

NA = "NOT-APPLICABLE"
S = {
("TR",80,"F-B1"):("HOLDS-AS-WORDED","the endpoint core-charge change is below 0.003% but the maximum excursion exceeds it","b1_samples.csv: endpoint 0.0027304% < 0.003; max 0.0051734% > 0.003; no exclusivity claim",""),
("TR",91,"F-B1"):("HOLDS-AS-WORDED","is 0.00273% from the archived output (regenerated baseline −0.002679%)","b1_samples.csv t=160 0.0027304304 -> 0.00273; b1_dense.csv baseline endpoint 0.0026792040 (signed negative in summary.csv) -> 0.002679",""),
("TR",92,"F-B1"):("ERROR-FOUND","holds only at the endpoint","b1_samples.csv: bound (d<0.003) holds at t=0, 20, 160 (two sampled times t>0); 'only at the endpoint' contradicted. Numbers 0.00517 (0.0051734) and 0.005139 (0.0051390) agree",""),
("TR",93,"F-B1"):("HOLDS-AS-WORDED","the largest endpoint charge change stays below 0.003% while every sampled maximum exceeds it","b1_dense.csv: 7 perturbed cases; largest endpoint 0.0026921 (coarse) < 0.003; smallest max 0.0051272 (fine) > 0.003",""),
("TR",215,"F-B1"):("HOLDS-AS-WORDED","the excursion exceeds 0.003% at six of the nine sample times ($t=40$ to $140$)","b1_samples.csv: d>=0.003 exactly at t=40,60,80,100,120,140 (six); endpoint below bound",""),
("TR",743,"F-B1"):("ERROR-FOUND","holds only at the endpoint, also under every perturbed control","b1_samples.csv: t=20 also below bound; b1_dense.csv: in every perturbed case 181-196 sampled times t>0 are below the bound",""),
("TR",806,"F-B1"):("HOLDS-AS-WORDED","B1 maximum-excursion bound fails","maximum exceeds bound in archive and in every perturbed dense case; no exclusivity claim",""),
("TR",860,"F-B1"):("HOLDS-AS-WORDED","| 0.00517 | 0.003 | 0.00217 |","0.0051734-0.003=0.0021734 -> 0.00217",""),
("TR",1010,"F-B1"):(NA,"the B1 TEST 2 generated controls","reproduction-record row; no bound statement",""),
("CR",428,"F-B1"):(NA,"strict charge bound on the maximum excursion","mapping table",""),
("CR",445,"F-B1"):("HOLDS-AS-WORDED","0.00273% from the archived rounded output (69.5861 → 69.5842)","b1_samples.csv t=0 69.5861, t=160 69.5842, 0.0027304 -> 0.00273; dense -0.002679",""),
("CR",446,"F-B1"):("ERROR-FOUND","holds only at the endpoint","b1_samples.csv: bound holds at t=0, 20, 160; exclusivity contradicted. Other numbers agree: 0.00517; t=40 (0.00474) and t=60 (0.00517) exceed; dense 0.005139 at t=46.25","t1228-a581a6 claim_verdicts B1-05 CONFIRMED-WITH-QUALIFICATION 'Endpoint exclusivity contradicted' (claim level; the cell sentence was not adjudicated there)"),
("CR",460,"F-B1"):("HOLDS-AS-WORDED","under every perturbed control the largest endpoint charge change stays below 0.003% while every sampled maximum exceeds it","as TR 93",""),
("CR",779,"F-B1"):(NA,"Checked. The endpoint statement passes","checker bookkeeping",""),
("CR",780,"F-B1"):(NA,"the archived maximum is computed over all nine","checker bookkeeping",""),
("CR",791,"F-B1"):(NA,"Checked: the bound is compared with the largest endpoint change","checker bookkeeping",""),
("CR",1245,"F-B1"):(NA,"the artifact carries no revision label","revision bookkeeping",""),
("CR",1259,"F-B1"):(NA,"the artifact carries no revision label","revision bookkeeping",""),
("CR",1452,"F-B1"):(NA,"Reproduction-record note","reproduction bookkeeping",""),
("ART",57,"F-B1"):("ERROR-FOUND","holds only at the final time","b1_samples.csv: bound also holds at t=20 (and t=0); sentence 1 ('needed correcting') holds","t1228-a581a6 57.2 ERROR-FOUND (agrees)"),
("TR",109,"F-RANGE"):(NA,"column is a backward secant","B2-12 slope column; no range statement",""),
("TR",110,"F-RANGE"):("NEEDS-REWORDING","Negative result against the historical range: there is no lower endpoint","H:200 ('kroz ceo opseg ... [0.22, 0.95]') does not state that no solution exists below 0.22 and H:56 claims all of (0,1); the sentence credits the historical range with an endpoint without marking it as a reading. Numbers agree: lowp min 0.002636893336, subnormal min 0.002536446485 -> 0.0025364",""),
("TR",216,"F-RANGE"):("HOLDS-AS-WORDED","to 0.002636893336 (subnormal control 0.0025364)","range_minima.csv",""),
("TR",746,"F-RANGE"):(NA,"column is a backward secant","B2-12 slope; no range statement",""),
("TR",747,"F-RANGE"):("HOLDS-AS-WORDED","there is no lower endpoint of the branch near","states the computed continuation only (range_minima.csv); no attribution to the historical source",""),
("TR",809,"F-RANGE"):("NEEDS-REWORDING","Historical slope column and lower endpoint refuted","'historical ... lower endpoint' credits H with an endpoint that H:200 states only ambiguously and H:56 contradicts",""),
("TR",975,"F-RANGE"):(NA,"all 12 data files of the B2 report","reproduction row",""),
("CR",394,"F-RANGE"):(NA,"B2-12 now reads","checker-history note",""),
("CR",429,"F-RANGE"):("HOLDS-AS-WORDED","A5 refuted as an endpoint","marks the endpoint as a reading ('as an endpoint')",""),
("CR",472,"F-RANGE"):(NA,"first-order backward secant","B2-12 slope; no range statement",""),
("CR",473,"F-RANGE"):("HOLDS-AS-WORDED","There is no lower endpoint near","computed continuation only; numbers agree with range_minima.csv (0.002636893336; 0.0025364); no attribution to the historical source",""),
("CR",496,"F-RANGE"):(NA,"hard double-precision floor","withdrawn statement about the archive's low end, not the historical range",""),
("CR",798,"F-RANGE"):(NA,"53.157%","B2-12 slope",""),
("CR",799,"F-RANGE"):("HOLDS-AS-WORDED","range read as an endpoint","marks the endpoint as a reading",""),
("CR",1441,"F-RANGE"):(NA,"lam_hi","B4K bracket; 'lower end' unrelated",""),
("ART",91,"F-RANGE"):("NEEDS-REWORDING","A supposed lower end of the family of lumps does not exist where it was reported","H:200 does not report a lower end (ambiguous 'whole range' with [0.22,0.95]); H:56 claims (0,1). Sentence 2 (B2-12, 53.2%) is not a range statement","t1228-a581a6 91.3 NEEDS-REWORDING (agrees)"),
("S2",74,"F-RANGE"):(NA,"existence ESTABLISHED under the ansatz","quotes the neutrality standard's existence interval; no lower-end claim",""),
("TR",499,"F-EXPL"):("NEEDS-REWORDING","whether the explicit statement for massless FLS Q-balls has appeared before is unknown","lr_check.txt: Levin-Rubakov Eqs. (9),(10) (TeX labels 11,12), 'exact in the large-$Q$ limit', give E=4 pi phi1 C; 'the explicit statement' does not exclude the large-Q case",""),
("TR",532,"F-EXPL"):("HOLDS-AS-WORDED","whether the exact identity for massless-hair FLS Q-balls outside the large-$Q$ estimate has been published","already restricted to the exact identity","t1228-20156b HOLDS (agrees)"),
("TR",534,"F-EXPL"):("NEEDS-REWORDING","has the explicit relation (scalar charge times asymptotic value equals energy) for massless-hair FLS Q-balls been published?","as TR 499; its 'forward-citation search is the next step' is now done by t1228-20156b (noted, outside the three defects)",""),
("TR",719,"F-EXPL"):("HOLDS-AS-WORDED","unknown whether novel for the specific M-FLS identity","speaks of the exact M-FLS identity; no 'explicit' wording","t1228-20156b HOLDS (agrees)"),
("TR",1125,"F-EXPL"):("NEEDS-REWORDING","Whether the explicit relation for massless-hair FLS Q-balls has been published","as TR 499","t1228-20156b NEEDS-REWORDING (agrees)"),
("TR",1129,"F-EXPL"):(NA,"The C1N family has no OPEN_QUESTION entry","editorial note",""),
("CR",236,"F-EXPL"):(NA,"No status changes.","status bookkeeping",""),
("CR",267,"F-EXPL"):(NA,"What r4 does.","bookkeeping",""),
("CR",276,"F-EXPL"):(NA,"Left `UNREVIEWED`, with reasons.","bookkeeping",""),
("CR",280,"F-EXPL"):(NA,"r4 revision 1.","bookkeeping",""),
("CR",376,"F-EXPL"):(NA,"The 31 r1 entries whose status changed","bookkeeping",""),
("CR",505,"F-EXPL"):("NEEDS-REWORDING","Whether the explicit statement for massless FLS Q-balls has appeared before is unknown.","as TR 499 (register claim cell C1A-02)",""),
("CR",524,"F-EXPL"):("NEEDS-REWORDING","has the explicit relation (scalar charge times asymptotic value equals energy) for massless-hair FLS Q-balls been published?","as TR 499 (register claim cell C1A-21)",""),
("CR",721,"F-EXPL"):("HOLDS-AS-WORDED","Whether the exact identity for massless-hair FLS Q-balls outside the large-$Q$ estimate has been published","already restricted to the exact identity",""),
("CR",722,"F-EXPL"):(NA,"C1 novelty matrix, row R4","other row; C1N-01 only as cross-reference",""),
("CR",723,"F-EXPL"):(NA,"C1 novelty matrix, row R5","other row",""),
("CR",892,"F-EXPL"):(NA,"UNREVIEWED → REVIEWED-CROSS-PROVIDER","status-transition row quoting a review record",""),
("CR",896,"F-EXPL"):(NA,"UNREVIEWED → REVIEWED-CROSS-PROVIDER","status-transition row quoting review record text verbatim",""),
("CR",998,"F-EXPL"):(NA,"PN-C1N-R4.","provenance note",""),
("CR",1022,"F-EXPL"):("HOLDS-AS-WORDED","the exact identity outside the large-$Q$ estimate is unknown whether novel","already restricted",""),
("CR",1026,"F-EXPL"):(NA,"Read against the operative matrix","provenance bookkeeping",""),
("ART",39,"F-EXPL"):("NEEDS-REWORDING","Whether the explicit statement for this kind of Q-ball has appeared in print before is an open question","C1A-21 sentence: as TR 499. The C1N-01 sentence ('placed it in the \"reformulated\" category') holds","t1228-20156b: C1N-01 sentence HOLDS; C1A-21 sentence flagged with the same ambiguity, optional wording (agrees)"),
}
for k in (106, 107, 120, 864, 865, 1061):
    S[("TR", k, "F-RANGE")] = (NA, None, "analysis on the chosen interval [0.22,0.95]; no lower-end claim", "")
for k in (38, 40, 463, 464, 479, 480, 484, 498):
    S[("CR", k, "F-RANGE")] = (NA, None, "analysis on the chosen interval [0.22,0.95]; no lower-end claim", "")
COR = {
("TR",92):("holds only at the endpoint","holds at the endpoint but not at every sample"),
("TR",743):("holds only at the endpoint, also","holds at the endpoint but not at every sample, also"),
("CR",446):("holds only at the endpoint","holds at the endpoint but not at every sample"),
("ART",57):("holds only at the final time;","holds at the final time;"),
("TR",110):("Negative result against the historical range:","Negative result against an endpoint reading of the historical range:"),
("TR",809):("and lower endpoint refuted","and lower-endpoint reading refuted"),
("ART",91):("A supposed lower end of the family of lumps does not exist where it was reported;","The historical table sampled frequencies only down to about 0.22;"),
("TR",499):("the explicit statement","the exact (all-$Q$) statement"),
("TR",534):("the explicit relation","the exact (all-$Q$) relation"),
("TR",1125):("the explicit relation","the exact (all-$Q$) relation"),
("CR",505):("the explicit statement","the exact (all-$Q$) statement"),
("CR",524):("the explicit relation","the exact (all-$Q$) relation"),
("ART",39):("Whether the explicit statement for this kind of Q-ball","Whether the exact all-charge statement for these Q-balls"),  # r1 (ADDENDUM A2): 9 -> 8 words; r0 text was +11 words
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    root, out = Path(a.root), Path(a.out)
    res = []
    for L in csv.DictReader(open(out / "locations.csv", encoding="utf-8")):
        k = (L["target"], int(L["line"]), L["family"])
        v, anc, basis, t = S[k]
        line = (root / L["path"]).read_text(encoding="utf-8").split("\n")[int(L["line"]) - 1]
        if anc is None:
            anc = re.search(r"\[0\.22,\s*0\.95\]", line).group(0)
        o, n = COR.get((L["target"], int(L["line"])), ("", ""))
        if v in ("NEEDS-REWORDING", "ERROR-FOUND"):
            assert o and line.count(o) == 1, k
        res.append({"path": L["path"], "line": int(L["line"]), "family": L["family"], "verdict": v, "anchor": anc,
                    "basis": basis, "t1228_verdict": t, "correction_old": o, "correction_new": n})
    Path(__file__).resolve().parent.joinpath("verdicts.json").write_text(
        json.dumps(res, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("adjudications: %d" % len(res))


if __name__ == "__main__":
    main()
