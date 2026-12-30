#!/usr/bin/env python3
"""Build verdicts.csv from the author's adjudication spec (below) and units.csv.

The article quote of each unit is copied from units.csv (the mechanical
extraction). Each target quote is located in its file; the line number is the
unique line containing it (the build aborts if the quote is absent or occurs on
more than one line). Verdicts and wordings are the author's judgement; they are
verified independently by quote_check.py.

Usage (from repository root):
  python3 -I sim/lab/article_provenance_census-t1230-f68ff6/build_verdicts.py \
     --units data/lab/article_provenance_census-t1230-f68ff6/units.csv \
     --out data/lab/article_provenance_census-t1230-f68ff6/verdicts.csv
"""
import argparse, csv, sys

DOS = "docs/Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md"
MA = "docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md"
CR = "publication/2026-12/CLAIMS_REGISTER.md"
REF = "publication/2026-12/REFERENCES.md"
PRM = "publication/2026-12/README.md"
D3 = "sim/lab/d3_article/README.md"
AG = "AGENTS.md"
ART = "publication/2026-12/POPULAR_SCIENCE_ARTICLE.md"
SPOT = "research/track-d/ready-rows-spotaudit-t1230-2578fc/REPORT.md"

# unit: (verdict, borderline, [(path, quote)], rationale, (old, new) or None, spot-audit quote or None)
SPEC = {
 "P01": ("CONSISTENT", "yes (vs NEEDS-REWORDING)",
   [(CR, "Each entry: **ID** · claim (exact wording used in the article or report) · **kind**"),
    (CR, "Negative results are registered with the same care as positive ones.")],
   "The register is the ledger of the article's claims with kinds (DERIVATION, NUMERICAL_OBSERVATION, ...) and N3 scopes, including negative results; this supports the framing 'what computations and derivations show ... and where they stop'. Borderline: no section is named and support is diffuse across the file.",
   None, None),
 "P02": ("NEEDS-REWORDING", "yes (vs CONSISTENT)",
   [(DOS, "**[U]** Ako se talasno-čestična priroda shvati ozbiljno"),
    (DOS, "## 1.1. Prvobitni misaoni eksperiment: dve lopte"),
    (DOS, "# 1. Poreklo i razvoj ideje")],
   "§1.3 is an [U] intuition, but it is not where the project 'began': the dossier's origin chapter (§1 'Poreklo', origin) opens with §1.1 'Prvobitni misaoni eksperiment' (original thought experiment). The statement is supported by the file; the locator is imprecise (PREREG §4 locator rule). Translation judgement.",
   ("dosije.md §1.3]", "dosije.md §1.1, §1.3]"), None),
 "P03": ("CONSISTENT", "yes (vs NEEDS-REWORDING)",
   [(DOS, "**[U]** „Ništa ne miruje“"),
    (DOS, "Interakcije talasa mogle bi stvoriti stabilne trodimenzionalne (možda sferne) oscilatorne obrasce."),
    (DOS, "nego određeni *način postojanja* prostora")],
   "§2.1 'nothing is at rest'; §1.3 'stable three-dimensional (perhaps spherical) oscillatory patterns' and 'a particular way of existence of space'. 'and move' is a gloss supported by the §2.1 motion intuitions. Translation judgement.",
   None, None),
 "P04": ("CONSISTENT", "no",
   [(DOS, "Njihova ukupna organizovana rotacija mogla bi da stvori dodatnu tangencijalnu komponentu kretanja fundamentalne strukture.")],
   "§1.5 [U]: the organized rotation of large bodies (planets, stars) could create an additional tangential motion of the fundamental structure. 'wondered whether' preserves the conditional.",
   None, None),
 "P05": ("CONSISTENT", "no",
   [(MA, "**N6 — Provenance of intuitions.** The owner's documented original intuitions (v1.0 §§1.3–1.5, §2.1")],
   "N6 names exactly the dossier sections cited in the preceding sentences as the owner's documented original intuitions.",
   None, None),
 "P06": ("CONSISTENT", "yes (vs NEEDS-REWORDING)",
   [(MA, "are provenance `[U]`. They motivate candidate models;")],
   "N6: provenance [U] that motivates candidate models. 'history' paraphrases 'provenance'.",
   None, None),
 "P07": ("CONSISTENT", "no",
   [(MA, "they are **not** evidence and do not privilege any model family.")],
   "Near-verbatim restatement of N6 ('model family' rendered as 'particular mathematical model').",
   None, None),
 "P08": ("NEEDS-REWORDING", "yes (vs CONSISTENT)",
   [(DOS, "> **Aksiom 1.** Prostor i materija su manifestacije jedne fundamentalne fizičke strukture."),
    (DOS, "> **Aksiom 2.** Materija nastaje kao lokalizovana, stabilna dinamička konfiguracija te strukture."),
    (DOS, "> **Aksiom 3.** Energija i masa su makroskopske veličine povezane sa dinamikom i organizacijom tih konfiguracija."),
    (DOS, "> **Aksiom 4.** Prisustvo lokalizovane pobuđenosti menja dinamička svojstva okolne strukture.")],
   "Axioms 1, 3, 4 are faithfully paraphrased. Axiom 2 says 'localized, stable dynamical configuration'; the article's 'self-sustaining' replaces 'stable' and drops 'dynamical' (paraphrase drift, not a contradiction). Translation judgement.",
   ("localized, self-sustaining configuration", "localized, stable, self-sustaining dynamical configuration"), None),
 "P09": ("CONSISTENT", "no",
   [(DOS, "> **Hipoteza o gravitaciji.** Gravitaciono privlačenje nastaje kao kolektivni odgovor te strukture na takve lokalne promene")],
   "Faithful restatement of the gravity hypothesis; the omitted rotation rider does not narrow the sentence.",
   None, None),
 "P10": ("CONSISTENT", "yes (vs NEEDS-REWORDING)",
   [(DOS, "**Status:** Ovo su **radni postulati**, ne aksiomi u smislu neoborivih činjenica niti matematički sistem iz kojeg je gravitacija već izvedena."),
    (DOS, "Iz njih samih još ne sledi znak sile, njen domet, univerzalnost, brzina propagacije, postojanje stabilnih čestica ili GR.")],
   "'working postulates', not a system from which gravity is already derived; sign, range, universality, propagation speed and GR do not yet follow. 'nothing about gravity' is a compact but fair summary of that list. Translation judgement.",
   None, None),
 "P11": ("CONSISTENT", "no",
   [(DOS, "**Ne sledi** da su ta polja doslovno pobuđenja prostor-vremena")],
   "§1.3 [F] comment: it does not follow that those fields are literally excitations of spacetime.",
   None, None),
 "P12": ("CONSISTENT", "yes (vs NEEDS-REWORDING)",
   [(MA, "does not prescribe a particular microscopic geometry, topology, discretization, continuity, excitation shape, or fundamental dimensionality.")],
   "N1 list rendered as geometry / lattice (discretization) / continuum (continuity) / excitation shape / fundamental dimensionality. The lead-in 'does not say what space is made of' is a gloss (Axiom 1 does posit one fundamental structure).",
   None, None),
 "P13": ("NEEDS-REWORDING", "yes (vs CONSISTENT)",
   [(MA, "Positive and negative results are scoped to their stated assumptions, mathematical model class, numerical regime, and evidence."),
    (MA, "A broader exclusion requires an explicit argument that the excluded class or assumptions cover the broader hypothesis.")],
   "N3 scopes results to assumptions, model class, regime and evidence, and admits broader exclusion given an explicit argument. 'a result about that model only' is stricter than N3 and drops the assumptions/regime part; not a defect because it errs on the conservative side and line 111 supplies the argument clause.",
   ("is a result about that model only [", "is a result about that model only, under its stated assumptions, unless an explicit argument shows that it covers a broader class ["), None),
 "P14": ("CONSISTENT", "no",
   [(REF, "| Giulini2018 | D. Giulini, \"Laue's Theorem Revisited"),
    (REF, "Hypotheses: symmetric, stationary, conserved $T$ on Minkowski space"),
    (ART, "the spatial stresses integrate to zero; these conditions are sufficient for that conclusion [ESTABLISHED: ref needed]")],
   "REFERENCES.md lists Giulini2018 as Content checked with the hypotheses the article states; the article's own preceding sentence carries [ESTABLISHED: ref needed], so 'not yet attached ... placeholder' is accurate.",
   None, None),
 "P15": ("CONSISTENT", "no",
   [(MA, "an imposed geometric ansatz or symmetry reduction; existence of a solution under that ansatz;")],
   "N4 separates the imposed ansatz (a premise) from the existence result.",
   None, None),
 "P16": ("NEEDS-REWORDING", "yes (vs MISSING-PREMISE and vs CONSISTENT)",
   [(MA, "An imposed radial ansatz can yield a meaningful conditional existence result, but it does not demonstrate spontaneous spherical organization or unrestricted stability.")],
   "N4 says the ansatz result 'does not demonstrate' spontaneous organization, and that it 'can yield a meaningful conditional existence result'. 'says nothing about' is stronger than 'does not demonstrate'; 'nature' goes beyond N4, which speaks of model levels.",
   ("says nothing about", "says nothing conclusive about"), None),
 "P17": ("CONSISTENT", "yes (vs NEEDS-REWORDING)",
   [(DOS, "Gravitaciono privlačenje nastaje kao kolektivni odgovor te strukture na takve lokalne promene"),
    (DOS, "> **Aksiom 4.** Prisustvo lokalizovane pobuđenosti menja dinamička svojstva okolne strukture.")],
   "Axiom 4 plus the gravity hypothesis posit that excitations affect each other through the structure. The conditional 'If ... should' keeps it at hypothesis level; borderline because §2 Status says the sign and range of the force do not yet follow.",
   None, None),
 "P18": ("CONSISTENT", "no",
   [(CR, "| B6C-12 | Conditional on $L_\\rho\\ge64$, $L_z$ = 80")],
   "B6C-12's kind cell is CONDITIONAL_CONSTRUCTION (same register row).",
   None, None),
 "P19": ("CONSISTENT", "no",
   [(MA, "Even rigorous no-go theorems are conditional on their assumptions.")],
   "Direct paraphrase of N3.",
   None, None),
 "P20": ("CONSISTENT", "yes (vs NEEDS-REWORDING)",
   [(CR, "Withdrawn claims are marked `RETRACTED` with a reason and are never deleted."),
    (CR, "Negative results are registered with the same care as positive ones.")],
   "Second clause is the register's rule (line 8). 'Many ... are corrections': 23 of 297 main-table entries are RETRACTED (status tally, see REPORT) and many more carry dated correction notes; 'many' is vague but supported.",
   None, None),
 "P21": ("CONSISTENT", "yes (vs NEEDS-REWORDING)",
   [(AG, "Instructions for every AI agent and session working in this repository (Claude Code, Codex, Antigravity, and others)."),
    (AG, "The owner merges; agents do not merge PRs without explicit owner authorization.")],
   "AGENTS.md shows multi-provider agents under written rules with owner authority. The quantity 'much of the research' is not stated in AGENTS.md.",
   None, None),
 "P22": ("CONSISTENT", "no",
   [(AG, "Observe each benchmark's permitted read list and blindness rules"),
    (AG, "before owner-authorized disclosure")],
   "Blindness rules and owner-authorized disclosure are stated.",
   None, None),
 "P23": ("CONSISTENT", "no",
   [(CR, "**kind** (ESTABLISHED / MODEL_ASSUMPTION / DERIVATION"),
    (CR, "**scope** (N3 sentence: class, assumptions, regime)"),
    (CR, "**review status** (UNREVIEWED → REVIEWED-SAME-PROVIDER → REVIEWED-CROSS-PROVIDER")],
   "The register's entry format has classification, scope sentence and review status.",
   None, None),
 "P24": ("ERROR-FOUND", "yes (vs MISSING-PREMISE)",
   [(PRM, "**Rule:** an article sentence that makes a substantive claim must cite a `CLAIMS_REGISTER` ID whose status is at least `REVIEWED`."),
    (CR, "A *headline* claim (abstract, title, conclusions) needs `REVIEWED-CROSS-PROVIDER`.")],
   "Source-attribution error (PREREG §4): the sole cited target, publication/2026-12/README.md, states only 'at least REVIEWED' and does not mention the same-provider body / cross-provider headline split, which is the sentence's main proposition. The split is stated in CLAIMS_REGISTER.md:7 (and sim/lab/d3_article/README.md:28). Not contradicted, so the adjacent reading is MISSING-PREMISE (still defective).",
   ("README.md].", "README.md] [PROVENANCE: publication/2026-12/CLAIMS_REGISTER.md]."),
   "| `ART-04` | ART | `ART:95:8` | `READY-AS-LABELLED` | `POPULAR_SCIENCE_ARTICLE.md:99`"),
 "P25": ("MISSING-PREMISE", "yes (vs ERROR-FOUND)",
   [(D3, "| `[PROVENANCE: path …]` | Owner intuition (N6) or project-process statement; provenance, not evidence | the path exists in the repository |"),
    (D3, "| `[HYPOTHESIS]`, `[OPEN_QUESTION]` | Classification labels | — |"),
    (D3, "*Untagged-sentence allowlist*: every untagged body sentence must appear verbatim")],
   "The allowlist clause is supported. But 'a script checks every tag against the register and its eligibility rules' omits a restriction the target states: only reg/reg-unrev/withdrawn tags are checked against the register; ESTABLISHED tags are checked against REFERENCES.md, PROVENANCE tags only for path existence, and HYPOTHESIS/OPEN_QUESTION labels not at all. The omission materially widens what the reader is told was machine-checked, including for this very PROVENANCE population. Adjacent reading ERROR-FOUND (read as a universal claim the target's table contradicts).",
   ("a script checks every tag against the register and its eligibility rules;", "a script checks every register tag against the register and its eligibility rules (provenance tags only for the existence of the cited path, and classification labels not at all);"),
   None),
 "P26": ("CONSISTENT", "yes (vs NEEDS-REWORDING)",
   [(D3, "They catch removal or simple reversal of a caveat, not every paraphrase that weakens it; a reader is still needed for faithfulness.")],
   "Target: pattern checks miss weakening paraphrases; a reader is still needed. 'careful human or cross-provider reader' specifies 'a reader' without contradiction.",
   None, None),
 "P27": ("CONSISTENT", "no",
   [(D3, "| `[reg-unrev: ID] [UNREVIEWED – not eligible for release text]` | Draft-only citation of an `UNREVIEWED` entry | status is exactly `UNREVIEWED`; the visible marker follows immediately;")],
   "Visible UNREVIEWED marker, draft-only, not eligible for release text.",
   None, None),
 "P28": ("CONSISTENT", "no",
   [(MA, "| **Stochastic & relational discrete structures** | E2, F, G1, H1, I1 |"),
    (MA, "| **Collective quantum structures without pre-existing spatial geometry** |"),
    (MA, "| **Regular discrete microscopic structures & local Hamiltonians** | C3; GPT-6 M5–M14 |")],
   "§5 lists these families with status Active / Admissible.",
   None, None),
 "P29": ("NEEDS-REWORDING", "yes (vs CONSISTENT)",
   [(CR, "All findings concern the submitted classes or narrower regimes."),
    (CR, "| DERIVATION | As J1R-01; that sector only. |"),
    (CR, "for C3's implemented unprojected, penalised velocity-Verlet dynamics")],
   "C1N-04 and J1R-03 concern one construction or sector. J1R-14 is scoped 'As J1R-01', whose scope is 'the lattice/rotor classes ... of the J1.1 submission' ('the submitted classes'), i.e. the classes of one submission rather than a single construction. Imprecise, not contradicting the sentence's point (not families as a whole).",
   ("Those entries concern single constructions [", "Those entries concern single constructions or the submitted classes of a single benchmark submission ["),
   None),
 "P30": ("CONSISTENT", "no",
   [(CR, "All findings concern the submitted classes or narrower regimes.")],
   "Absence claim. Among the 297 main-table rows (lines 391-739), none of the 13 rows containing 'famil' concerns discrete or relational model families as a whole (REPORT §4, command listed). The E2S rows concern specific sprinkled ensembles.",
   None, None),
 "P31": ("CONSISTENT", "yes (vs NEEDS-REWORDING)",
   [(MA, "Positive and negative results are scoped to their stated assumptions, mathematical model class, numerical regime, and evidence."),
    (MA, "A broader exclusion requires an explicit argument that the excluded class or assumptions cover the broader hypothesis.")],
   "Scoping clause matches N3. 'neither confirm nor exclude' follows from N3 plus the absence of an explicit covering argument, which N3 itself does not assert.",
   None, None),
 "P32": ("NEEDS-REWORDING", "yes (vs CONSISTENT)",
   [(MA, "Preferred wording for negative results: *\"A failed model excludes the tested construction or justified model class; broader implications depend on the assumptions and evidence.\"*"),
    (MA, "A broader exclusion requires an explicit argument that the excluded class or assumptions cover the broader hypothesis.")],
   "First clause matches §7. The second clause ('would need an argument that the excluded class covers the hypothesis') is N3's wording, not §7's ('depend on the assumptions and evidence'). Locator slip within the same file.",
   ("NEUTRALITY.md §7]", "NEUTRALITY.md N3, §7]"), None),
 "P33": ("MISSING-PREMISE", "yes (vs ERROR-FOUND)",
   [(CR, "Where the accepting record's review text is withheld, claim-level coverage cannot be checked"),
    (ART, "the citation is not yet attached in this draft, so the reference stays a placeholder here"),
    (D3, "| `[PROVENANCE: path …]` | Owner intuition (N6) or project-process statement; provenance, not evidence |")],
   "The cited register records that some review texts are withheld (rule (e)). 'the claims register behind every tagged sentence' also omits that PROVENANCE-tagged sentences (33 tags) rest on project files, not register entries, and that [ESTABLISHED: ref needed] and [PLACEHOLDER] tags have no register or reference support yet. Adjacent reading ERROR-FOUND (universal 'every tagged sentence' is false for those tags).",
   ("behind every tagged sentence in this article [", "behind every tagged sentence in this article (provenance-tagged sentences point to project files instead, some review texts are withheld, and remaining reference placeholders are marked) ["),
   "| `ART-02` | ART | `ART:123:10` | `READY-AS-LABELLED` | `POPULAR_SCIENCE_ARTICLE.md:125`"),
}


def find_line(path, quote):
    with open(path, encoding="utf-8") as fh:
        hits = [i for i, l in enumerate(fh.read().split("\n"), 1) if quote in l]
    if len(hits) != 1:
        sys.exit(f"ABORT: quote found on {len(hits)} lines of {path}: {quote[:60]!r}")
    return hits[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--units", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    units = list(csv.DictReader(open(a.units, encoding="utf-8")))
    if sorted(SPEC) != sorted(u["unit_id"] for u in units):
        sys.exit("ABORT: spec units differ from extracted units")
    rows = []
    for u in units:
        verdict, border, tq, rat, wording, spot = SPEC[u["unit_id"]]
        tqs = " || ".join(f"{p}:{find_line(p, q)}|{q}" for p, q in tq)
        adv = ""
        if wording:
            old, new = wording
            if u["sentence"].count(old) != 1:
                sys.exit(f"ABORT: {u['unit_id']}: wording anchor not unique")
            adv = u["sentence"].replace(old, new)
        if verdict in ("ERROR-FOUND", "MISSING-PREMISE"):
            xr = "NEW"
            if spot:
                xr += f"; spot-audit:{SPOT}:{find_line(SPOT, spot)}"
        else:
            xr = ""
        rows.append({"unit_id": u["unit_id"], "article_line": u["article_line"],
                     "article_quote": u["sentence"], "targets": u["tag_bodies"],
                     "target_quotes": tqs, "verdict": verdict, "borderline": border,
                     "rationale": rat, "advisory_wording": adv, "cross_ref": xr})
    with open(a.out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"build_verdicts: {len(rows)} verdict rows written")


if __name__ == "__main__":
    main()
