# English Documentation Translation Plan, Inventory, Glossary & Tracking Matrix

> **Initiative:** Beads Epic `repo-f42` (Task `repo-f42.1`)  
> **Baseline Snapshot:** `main` @ `2d1d120dfb7bd1c15e69861b9f84cec0128b3577` *(open PR #8's English addendum `docs/reviews/002-f1-h1-i1-tqli-replay-erratum.md` is tracked separately as pending merge)*  
> **Language Policy:** **English** is the primary language for all future scientific specifications, research reports, protocols, errata, and cross-model reviews.  
> **Scientific Isolation:** This documentation initiative is **strictly independent** of Milestone 3 Stage 1 blind research (`J1`, `J2`) and any deferred proposals (`J3`). No Stage 1 branches, frozen Stage 0 artifacts, or protected scientific results are accessed or modified.

---

## 1. Non-Negotiable Immutability & Preservation Guardrails

1. **Immutable Historical Sources Stay 100% Untouched:**  
   During translation, **zero modifications, renames, or moves** are permitted on:
   - The canonical v1.0 axiom dossier: [`docs/Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md`](../Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md)
   - All 13 historical Google/Antigravity phase reports: `docs/Faza_*.md`
   - The complete independent GPT-6 archive: [`docs/gpt6/README.md`](../gpt6/README.md) and `docs/gpt6/notes/*.md` (15 notes)
   - Historical review records: `docs/reviews/001-*`
   - All frozen Milestone 3 Stage 0 specifications and fixtures: `benchmarks/j1/STAGE0_SPEC_v0.2.md`, `benchmarks/j2/*` (`5fdc807`)
   - All historical simulation sources (`sim/*.cpp`, `sim/gpt6/*.py`) and raw data archives (`data/`)
2. **Side-by-Side Translations Only for Historical Records:**  
   Every translated historical document is created as a **new file** alongside its untouched Serbian original and MUST begin with the standardized provenance banner (§2.2).
3. **Faithful Historical Translation — Never Retroactively "Correct" History:**  
   Translations of immutable historical reports (`Faza_*.md`, v1.0 dossier, `docs/gpt6/notes/*.md`) must faithfully preserve original claims, caveats, negative results, and historical wording—even where later audits (Audit 001, Erratum 002) calibrated or retracted an item. Post-hoc calibrations belong strictly in living summaries (`README.md`, `Dosije v2`) or explicit translator notes referencing [`docs/reviews/001-independent-audit-a-i0.md`](../reviews/001-independent-audit-a-i0.md), [`docs/reviews/001-antigravity-response-a-i2.md`](../reviews/001-antigravity-response-a-i2.md), or `Erratum 002`—never silently rewritten into historical prose.
4. **Verbatim Scientific Invariants:**  
   All mathematical equations, LaTeX symbols, variable names, numerical values, uncertainties, signs, SI/natural units, citations (`[R01]`..`[Rxx]`), and epistemic/provenance tags (`[U]`, `[P]`, `[F]`, `[N]`, `[O]`, `[SIM]`, `[THM]`, `[NAT/ASSUMED]`, `[GR-INH]`) MUST be preserved **verbatim**.

---

## 2. Canonical Naming Convention & File Layout

### 2.1 Target Directory Layout

```text
README.md                                                   # Wave 1: Migrated to English primary (links to Serbian edition)
index.html                                                  # Explorer UI: Localized to English primary (post-Wave 1, repo-dak.2)
docs/
├── sr/
│   └── README.sr.md                                        # Wave 1: Archived Serbian edition of README.md
├── en/
│   ├── TRANSLATION_STATUS.md                               # This tracking matrix, migration plan & glossary (repo-f42.1)
│   ├── Dynamic_Space_Hypothesis_Dossier_v2.md              # Wave 1: Side-by-side EN edition of living Dosije v2.5
│   ├── Synthesis_Dynamic_Space_Hypothesis.md               # Wave 1: Side-by-side EN translation of historical A-H Synthesis
│   ├── Dynamic_Space_Hypothesis_Research_Dossier_v1.md     # Wave 2: Side-by-side EN translation of immutable v1.0 dossier
│   └── phases/                                             # Wave 3A & 3B: Side-by-side EN translations of immutable Faza_*.md
│       ├── Phase_A_B_Microdynamic_Model_MFLS_E7.md
│       ├── Phase_C1_Effective_Metric_and_Light.md
│       ├── Phase_C2_Rotation_and_Gravitomagnetism.md
│       ├── Phase_C3_Weinberg_Witten_and_Emergent_Spin2.md
│       ├── Phase_D_E_Entanglement_Empirical_Filter_and_Tests.md
│       ├── Phase_E1_BMV_Quantum_Entanglement_of_Gravity.md
│       ├── Phase_E2_Causal_Network_and_Lorentz_Symmetry.md
│       ├── Phase_F_Sorkin_Entanglement_and_Everpresent_Lambda.md
│       ├── Phase_G_Everpresent_Rev_and_BMV_Feasibility.md
│       ├── Phase_H_Curved_SJ_and_GQuEST.md
│       ├── Phase_I0_Challenge_Space_As_Medium.md
│       ├── Phase_I1_Curved_Mutual_Information_and_Defects.md
│       └── Phase_I2_BMV_Stern_Gerlach_and_Humpty_Dumpty.md
├── gpt6/
│   ├── README.md                                           # Immutable Serbian original (untouched)
│   ├── notes/01.md .. 15_M14.md                            # Immutable Serbian originals (untouched)
│   └── en/                                                 # Wave 4: Side-by-side EN translations of GPT-6 M1-M14 archive
│       ├── README.md
│       └── notes/01.md .. 15_M14.md                        # Exact 1-to-1 numeric filename parity
└── reviews/                                                # Already English primary
```

### 2.2 Mandatory Provenance Header Template (All Historical Side-by-Side Translations)

Every translated file under `docs/en/` and `docs/gpt6/en/` MUST start with this metadata blockquote directly below the H1 title:

```markdown
> **English Translation Provenance:** Faithful English translation of the unmodified Serbian historical source [`<relative-path-to-sr-source>`](<relative-path-to-sr-source>) at commit `2d1d120dfb7bd1c15e69861b9f84cec0128b3577`.  
> **Authoritative Historical Record:** In case of any discrepancy, the untouched Serbian original remains authoritative for historical wording, equations, and numerical tables.  
> **Scientific-Accuracy Review:** `Pending` *(replace with reviewer model, PR/commit SHA, and verdict upon completion of `repo-f42.7`)*.
```

---

## 3. Four-Wave Migration Order & Executive Summary

Bulk translation is executed strictly in **four sequential/scoped waves** (each delivered as a clean, reviewable documentation PR off `main`), followed by Explorer UI localization (`repo-dak.2`) and an independent cross-model scientific-accuracy review (`repo-f42.7`):

| Wave / Scope | Beads ID | Files | Lines (`main` @ `2d1d120`) | Mutability Class | Goal & Dependency |
|---|---|---:|---:|---|---|
| **Plan & Glossary** | `repo-f42.1` | 1 *(new)* | — | Planning | Establish inventory, naming layout, glossary, and checklist (`TRANSLATION_STATUS.md`). |
| **Wave 1 — Living Entrypoints** | `repo-f42.2` | 3 MD | 323 | Living / Historical Snapshot | Migrate `README.md` to English primary (archiving `docs/sr/README.sr.md`), add EN `Dosije v2` and EN `Synthesis` (explicitly marked as A–H v2.2 snapshot). Depends on `repo-f42.1`. |
| **Wave 2 — Canonical v1.0 Dossier** | `repo-f42.3` | 1 MD | 1,060 | Immutable Historical | Translate foundational axiom dossier v1.0 verbatim alongside unmodified original. Depends on `repo-f42.1`. |
| **Wave 3A — Historical Phases A–E2** | `repo-f42.4` | 7 MD | 1,386 | Immutable Historical | Translate `Faza_A_B` through `Faza_E2` into `docs/en/phases/`. Depends on `repo-f42.1`. |
| **Wave 3B — Historical Phases F–I2** | `repo-f42.5` | 6 MD | 882 | Immutable Historical | Translate `Faza_F` through `Faza_I2` into `docs/en/phases/`. Depends on `repo-f42.1`. |
| **Wave 4 — GPT-6 Archive M1–M14** | `repo-f42.6` | 16 MD | 4,637 | Immutable Independent Archive | Translate `docs/gpt6/README.md` + 15 notes (`01.md`..`15_M14.md`) into `docs/gpt6/en/`. Depends on `repo-f42.1`. |
| **Interactive Explorer UI** | `repo-dak.2` | 1 HTML | 1,013 | Living Web UI | Localize `index.html` UI, catalog, and interactive simulators to English primary. Depends on `repo-f42.2`. |
| **Already English on `main`** | — | 8 MD | 881 | Frozen / Audit / Ledger | No translation required (`benchmarks/*`, `docs/reviews/001-*`, `empirical-provenance-ledger.md`). |
| **Pending PR #8 (Already EN)** | `repo-78w.1` | *(+1 MD)* | *(73)* | Audit Erratum | `docs/reviews/002-f1-h1-i1-tqli-replay-erratum.md` (already English; pending PR #8 merge). |
| **Total on `main` (`2d1d120`)** | `repo-f42` | **42 files** (`34 SR` + `8 EN`) | **10,182 lines** (`9,301 SR` + `881 EN`) | — | Cross-model scientific-accuracy verification (`repo-f42.7`) runs once Waves 1–4 are complete. |

---

## 4. Complete Verified File Inventory & Tracking Matrix (`main` @ `2d1d120`)

### 4.1 Serbian Files Scheduled for Translation (34 Files: 33 Markdown + 1 HTML)

| # | Source File (Serbian) | Lines | Class | Wave | Target English Path | Status |
|---:|---|---:|---|---|---|---|
| 1 | [`README.md`](../../README.md) | 157 | Living Entrypoint | Wave 1 | `README.md` *(EN primary)* + `docs/sr/README.sr.md` *(SR archive)* | `Pending` |
| 2 | [`docs/Hipoteza_dinamickog_prostora_dosije_v2.md`](../Hipoteza_dinamickog_prostora_dosije_v2.md) | 79 | Living Dossier | Wave 1 | `docs/en/Dynamic_Space_Hypothesis_Dossier_v2.md` | `Pending` |
| 3 | [`docs/Sinteza_Hipoteza_Dinamickog_Prostora.md`](../Sinteza_Hipoteza_Dinamickog_Prostora.md) | 87 | Historical Snapshot (A–H) | Wave 1 | `docs/en/Synthesis_Dynamic_Space_Hypothesis.md` | `Pending` |
| 4 | [`docs/Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md`](../Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md) | 1,060 | Immutable Historical (v1.0) | Wave 2 | `docs/en/Dynamic_Space_Hypothesis_Research_Dossier_v1.md` | `Pending` |
| 5 | [`docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md`](../Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md) | 308 | Immutable Historical | Wave 3A | `docs/en/phases/Phase_A_B_Microdynamic_Model_MFLS_E7.md` | `Pending` |
| 6 | [`docs/Faza_C1_Efektivna_Metrika_i_Svetlost.md`](../Faza_C1_Efektivna_Metrika_i_Svetlost.md) | 247 | Immutable Historical | Wave 3A | `docs/en/phases/Phase_C1_Effective_Metric_and_Light.md` | `Pending` |
| 7 | [`docs/Faza_C2_Rotacija_i_Gravitomagnetizam.md`](../Faza_C2_Rotacija_i_Gravitomagnetizam.md) | 183 | Immutable Historical | Wave 3A | `docs/en/phases/Phase_C2_Rotation_and_Gravitomagnetism.md` | `Pending` |
| 8 | [`docs/Faza_C3_Weinberg_Witten_i_Emergentni_Spin2.md`](../Faza_C3_Weinberg_Witten_i_Emergentni_Spin2.md) | 212 | Immutable Historical | Wave 3A | `docs/en/phases/Phase_C3_Weinberg_Witten_and_Emergent_Spin2.md` | `Pending` |
| 9 | [`docs/Faza_D_E_Spregnutost_Empirijski_Filter_i_Testovi.md`](../Faza_D_E_Spregnutost_Empirijski_Filter_i_Testovi.md) | 189 | Immutable Historical | Wave 3A | `docs/en/phases/Phase_D_E_Entanglement_Empirical_Filter_and_Tests.md` | `Pending` |
| 10 | [`docs/Faza_E1_BMV_Kvantna_Spregnutost_Gravitacije.md`](../Faza_E1_BMV_Kvantna_Spregnutost_Gravitacije.md) | 119 | Immutable Historical | Wave 3A | `docs/en/phases/Phase_E1_BMV_Quantum_Entanglement_of_Gravity.md` | `Pending` |
| 11 | [`docs/Faza_E2_Kauzalna_Mreza_i_Lorencova_Simetrija.md`](../Faza_E2_Kauzalna_Mreza_i_Lorencova_Simetrija.md) | 128 | Immutable Historical | Wave 3A | `docs/en/phases/Phase_E2_Causal_Network_and_Lorentz_Symmetry.md` | `Pending` |
| 12 | [`docs/Faza_F_Sorkin_Spregnutost_i_Everpresent_Lambda.md`](../Faza_F_Sorkin_Spregnutost_i_Everpresent_Lambda.md) | 156 | Immutable Historical | Wave 3B | `docs/en/phases/Phase_F_Sorkin_Entanglement_and_Everpresent_Lambda.md` | `Pending` |
| 13 | [`docs/Faza_G_Everpresent_Rev_i_BMV_Izvodljivost.md`](../Faza_G_Everpresent_Rev_i_BMV_Izvodljivost.md) | 189 | Immutable Historical | Wave 3B | `docs/en/phases/Phase_G_Everpresent_Rev_and_BMV_Feasibility.md` | `Pending` |
| 14 | [`docs/Faza_H_Zakrivljeni_SJ_i_GQuEST.md`](../Faza_H_Zakrivljeni_SJ_i_GQuEST.md) | 173 | Immutable Historical | Wave 3B | `docs/en/phases/Phase_H_Curved_SJ_and_GQuEST.md` | `Pending` |
| 15 | [`docs/Faza_I0_Challenge_Prostor_Kao_Medijum.md`](../Faza_I0_Challenge_Prostor_Kao_Medijum.md) | 134 | Immutable Historical | Wave 3B | `docs/en/phases/Phase_I0_Challenge_Space_As_Medium.md` | `Pending` |
| 16 | [`docs/Faza_I1_Zakrivljena_Uzajamna_Informacija_i_Defekti.md`](../Faza_I1_Zakrivljena_Uzajamna_Informacija_i_Defekti.md) | 112 | Immutable Historical | Wave 3B | `docs/en/phases/Phase_I1_Curved_Mutual_Information_and_Defects.md` | `Pending` |
| 17 | [`docs/Faza_I2_BMV_Stern_Gerlach_i_Humpty_Dumpty.md`](../Faza_I2_BMV_Stern_Gerlach_i_Humpty_Dumpty.md) | 118 | Immutable Historical | Wave 3B | `docs/en/phases/Phase_I2_BMV_Stern_Gerlach_and_Humpty_Dumpty.md` | `Pending` |
| 18 | [`docs/gpt6/README.md`](../gpt6/README.md) | 47 | Immutable GPT-6 Archive | Wave 4 | `docs/gpt6/en/README.md` | `Pending` |
| 19 | [`docs/gpt6/notes/01.md`](../gpt6/notes/01.md) | 285 | Immutable GPT-6 Archive | Wave 4 | `docs/gpt6/en/notes/01.md` | `Pending` |
| 20 | [`docs/gpt6/notes/02_M2a.md`](../gpt6/notes/02_M2a.md) | 344 | Immutable GPT-6 Archive | Wave 4 | `docs/gpt6/en/notes/02_M2a.md` | `Pending` |
| 21 | [`docs/gpt6/notes/03_M2c.md`](../gpt6/notes/03_M2c.md) | 334 | Immutable GPT-6 Archive | Wave 4 | `docs/gpt6/en/notes/03_M2c.md` | `Pending` |
| 22 | [`docs/gpt6/notes/04_M3.md`](../gpt6/notes/04_M3.md) | 349 | Immutable GPT-6 Archive | Wave 4 | `docs/gpt6/en/notes/04_M3.md` | `Pending` |
| 23 | [`docs/gpt6/notes/05_M4.md`](../gpt6/notes/05_M4.md) | 366 | Immutable GPT-6 Archive | Wave 4 | `docs/gpt6/en/notes/05_M4.md` | `Pending` |
| 24 | [`docs/gpt6/notes/06_M5.md`](../gpt6/notes/06_M5.md) | 388 | Immutable GPT-6 Archive | Wave 4 | `docs/gpt6/en/notes/06_M5.md` | `Pending` |
| 25 | [`docs/gpt6/notes/07_M6.md`](../gpt6/notes/07_M6.md) | 299 | Immutable GPT-6 Archive | Wave 4 | `docs/gpt6/en/notes/07_M6.md` | `Pending` |
| 26 | [`docs/gpt6/notes/08_M7.md`](../gpt6/notes/08_M7.md) | 331 | Immutable GPT-6 Archive | Wave 4 | `docs/gpt6/en/notes/08_M7.md` | `Pending` |
| 27 | [`docs/gpt6/notes/09_M8.md`](../gpt6/notes/09_M8.md) | 251 | Immutable GPT-6 Archive | Wave 4 | `docs/gpt6/en/notes/09_M8.md` | `Pending` |
| 28 | [`docs/gpt6/notes/10_M9.md`](../gpt6/notes/10_M9.md) | 340 | Immutable GPT-6 Archive | Wave 4 | `docs/gpt6/en/notes/10_M9.md` | `Pending` |
| 29 | [`docs/gpt6/notes/11_M10.md`](../gpt6/notes/11_M10.md) | 145 | Immutable GPT-6 Archive | Wave 4 | `docs/gpt6/en/notes/11_M10.md` | `Pending` |
| 30 | [`docs/gpt6/notes/12_M11.md`](../gpt6/notes/12_M11.md) | 295 | Immutable GPT-6 Archive | Wave 4 | `docs/gpt6/en/notes/12_M11.md` | `Pending` |
| 31 | [`docs/gpt6/notes/13_M12.md`](../gpt6/notes/13_M12.md) | 340 | Immutable GPT-6 Archive | Wave 4 | `docs/gpt6/en/notes/13_M12.md` | `Pending` |
| 32 | [`docs/gpt6/notes/14_M13.md`](../gpt6/notes/14_M13.md) | 311 | Immutable GPT-6 Archive | Wave 4 | `docs/gpt6/en/notes/14_M13.md` | `Pending` |
| 33 | [`docs/gpt6/notes/15_M14.md`](../gpt6/notes/15_M14.md) | 312 | Immutable GPT-6 Archive | Wave 4 | `docs/gpt6/en/notes/15_M14.md` | `Pending` |
| 34 | [`index.html`](../../index.html) | 1,013 | Living Explorer UI | Explorer (`repo-dak.2`) | `index.html` *(localized EN primary)* | `Pending` |

### 4.2 Already-English Files (8 on `main` + 1 Pending in PR #8)

| # | Path | Lines | Class | Status |
|---:|---|---:|---|---|
| 1 | [`benchmarks/STAGE1_HANDOFF.md`](../../benchmarks/STAGE1_HANDOFF.md) | 131 | Milestone 3 Protocol | `Already EN` |
| 2 | [`benchmarks/j1/STAGE0_SPEC_v0.2.md`](../../benchmarks/j1/STAGE0_SPEC_v0.2.md) | 80 | Frozen Stage 0 (`5fdc807`) | `Already EN (Frozen)` |
| 3 | [`benchmarks/j2/STAGE0_SPEC_v0.2.md`](../../benchmarks/j2/STAGE0_SPEC_v0.2.md) | 111 | Frozen Stage 0 (`5fdc807`) | `Already EN (Frozen)` |
| 4 | [`benchmarks/j2/fixtures/README.md`](../../benchmarks/j2/fixtures/README.md) | 44 | Frozen Stage 0 (`5fdc807`) | `Already EN (Frozen)` |
| 5 | [`docs/reviews/001-independent-audit-a-i0.md`](../reviews/001-independent-audit-a-i0.md) | 177 | Immutable Audit Record | `Already EN` |
| 6 | [`docs/reviews/001-cross-model-protocol.md`](../reviews/001-cross-model-protocol.md) | 92 | Immutable Protocol Proposal | `Already EN` |
| 7 | [`docs/reviews/001-antigravity-response-a-i2.md`](../reviews/001-antigravity-response-a-i2.md) | 187 | Audit Response Record | `Already EN` |
| 8 | [`docs/reviews/empirical-provenance-ledger.md`](../reviews/empirical-provenance-ledger.md) | 59 | Living Provenance Ledger | `Already EN` |
| *(+1)* | `docs/reviews/002-f1-h1-i1-tqli-replay-erratum.md` *(open PR #8)* | *(73)* | Audit Erratum | `Already EN (Pending PR #8 merge)` |

---

## 5. Canonical Serbian-to-English Domain Terminology Glossary

Use these standardized translations across **all** waves and tracks so technical terminology remains uniform between Antigravity reports (`A`–`I2`), the v1.0/v2.5 dossiers, and the GPT-6 archive (`M1`–`M14`).

### 5.1 Program Ontology & Foundational Axioms (v1.0)

| Serbian Term | Canonical English Translation | Usage Notes |
|---|---|---|
| *Hipoteza dinamičkog prostora* | **Dynamic Space Hypothesis** *(program subtitle: The Dynamic-Space Gravity Program)* | Use consistently in titles and references. |
| *Istraživački dosije* / *Sintezni izveštaj* | **Research Dossier** / **Synthesis Report** | Distinguish v1.0 (canonical historical baseline) vs. v2.5 (calibrated living register). |
| *fundamentalna fizička struktura* | **fundamental physical structure** | Canonical Axiom 1 wording. |
| *lokalizovana, stabilna dinamička konfiguracija* | **localized, stable dynamical configuration** | Canonical Axiom 2 wording. |
| *pobuđenost* / *lokalizovana pobuđenost* | **excitation** / **localized excitation** | Avoid translating as "perturbation" unless the source says *perturbacija*. |
| *kolektivni odgovor* | **collective response** | Canonical Gravity Hypothesis wording. |
| *radni postulati* | **working postulates** | Explicitly distinct from proven physical laws or closed mathematical axioms. |
| *miro-masa* | **rest mass** | Standard relativistic term. |
| *usisavanje / uvlačenje prostora* | **space "inflow" / "suction"** *(historical intuitive variant)* | Preserve quotation marks where the source flags heuristic terminology. |
| *mikrodinamika fundamentalnih stepena slobode* | **microdynamics of fundamental degrees of freedom** | Canonical ontological interpretation (§2.1 item 4 of v1.0). |

### 5.2 Epistemic, Provenance & Citation Tags (**INVARIANT — NEVER TRANSLATE OR ALTER**)

| Tag | Canonical Meaning (Preserve Token Verbatim) |
|---|---|
| `[U]` | Original user hypothesis / foundational axiom |
| `[P]` | Proposed theoretical construction or revision |
| `[F]` | Established physical theorem or empirical observation (with domain of validity) |
| `[N]` | Numerical observation of a specific implementation (conditional on parametrization/resolution) |
| `[O]` | Open scientific question or unresolved obstruction |
| `[SIM]`, `[THM]`, `[NAT/ASSUMED]`, `[GR-INH]` | Provenance classifications from [`docs/reviews/empirical-provenance-ledger.md`](../reviews/empirical-provenance-ledger.md) |
| `[R01]`..`[Rxx]` | Bibliography keys from v1.0 §16 and phase reports |

### 5.3 Field Theory, Solitons & Emergent Spin-2 (Phases A–C3, I0, GPT-6 M1–M14)

| Serbian Term | Canonical English Translation |
|---|---|
| *bezmaseni Friedberg–Lee–Sirlinov model (M-FLS)* | **Massless Friedberg–Lee–Sirlin (M-FLS) model** |
| *Q-loptica* | **Q-ball** |
| *vrtložni soliton* / *toroidalni vrtložni soliton* | **vortex soliton** / **toroidal vortex soliton** |
| *neparna komponenta polja ($S_{\text{odd}}$)* | **odd field component ($S_{\text{odd}}$)** |
| *savijanje svetlosti* / *Šapirovo kašnjenje* | **light bending (deflection)** / **Shapiro time delay** |
| *precesija perihela* | **perihelion precession** |
| *princip ekvivalencije* / *slabi princip ekvivalencije (WEP)* | **equivalence principle** / **Weak Equivalence Principle (WEP)** |
| *gravitomagnetizam* / *povlačenje referentnog sistema* | **gravitomagnetism** / **frame-dragging** |
| *viskozno trenje* / *nulta disipacija* | **viscous drag (friction)** / **zero dissipation** |
| *nelinearna samosprega* | **nonlinear self-coupling** |
| *Derikova teorema* | **Derrick's theorem** |
| *Weinberg–Wittenova prepreka / teorema* | **Weinberg–Witten obstruction / theorem** |
| *gejdž ograničenje* / *Gaussov uslov / Gaussov sektor* | **gauge constraint** / **Gauss constraint / Gauss sector** |
| *dodatni longitudinalni modovi* / *meki skalarno pobuđenje* | **extra longitudinal modes** / **soft scalar excitation (mode)** |
| *mrežna tensorijalna dinamika* / *qutrit mreža* | **lattice tensor dynamics** / **qutrit lattice** |
| *energetski procep* / *odsecanje fluksa* | **energy gap** / **flux truncation (cutoff)** |
| *Izlaz 1 / Izlaz 2 / Izlaz 3* | **Exit 1 / Exit 2 / Exit 3** *(the three formal Weinberg–Witten escape routes)* |
| *Pravac A / Pravac B* | **Direction A / Direction B** *(program's two prioritized open research tracks)* |
| *Collinsov problem prirodnosti / finog podešavanja* | **Collins naturalness / fine-tuning problem** |
| *1-petljni RG tok* / *konformni IR atraktor* | **1-loop RG flow** / **conformal IR attractor** |
| *optički / refraktivni skalar* | **optical / refractive scalar (medium)** |
| *privilegovani sistem mirovanja* | **preferred rest frame** |

### 5.4 Quantum Entanglement, Causal Sets & Cosmology (Phases D, E2, F–I1)

| Serbian Term | Canonical English Translation |
|---|---|
| *kvantna spregnutost* / *entropija spregnutosti* | **quantum entanglement** / **entanglement entropy** |
| *uzajamna informacija ($I(A:B)$)* | **mutual information ($I(A:B)$)** |
| *zakon površine* / *zakon zapremine* | **area law** / **volume law** |
| *Prvi zakon entropije spregnutosti* | **First Law of Entanglement Entropy** |
| *Džejkobsonova ravnoteža spregnutosti* | **Jacobson entanglement equilibrium** |
| *8-stubni empirijski filter* | **8-pillar empirical filter** |
| *kauzalni skup* / *Poasonova kauzalna mreža* | **causal set** / **Poisson causal network (sprinkling)** |
| *Poasonovo posipanje* | **Poisson sprinkling** |
| *parcijalni kauzalni poredak* | **partial causal order** |
| *Lorencov bust* / *bust-invarijantnost* | **Lorentz boost** / **boost invariance** |
| *Dalamberov operator ($\Box_{\text{CS}}$)* | **d'Alembertian operator ($\Box_{\text{CS}}$)** |
| *Sorkin–Johnstonov (SJ) vakuum* | **Sorkin–Johnston (SJ) vacuum** |
| *spektralno odsecanje* / *UV odsek* | **spectral truncation** / **UV cutoff** |
| *neusklađeni odseci* / *usklađeni odsek* | **mismatched cutoffs** / **matched (single shared) cutoff** |
| *subaditivnost* | **subadditivity** |
| *najduži vremenski lanac* / *konformalno produženje* | **longest timelike chain** / **conformal prolongation (lengthening)** |
| *zakrivljenost ($R$, $R_{\text{BD}}^{(\epsilon)}$)* | **curvature ($R$, Benincasa–Dowker curvature $R_{\text{BD}}^{(\epsilon)}$)** |
| *Everpresent $\Lambda$* / *potiskivanje tragom $T^\mu{}_\mu$* | **Everpresent $\Lambda$** / **trace-$T^\mu{}_\mu$ suppression** |
| *kosmičko mikrotalasno zračenje (CMB)* | **Cosmic Microwave Background (CMB)** |
| *barionske akustične oscilacije (BAO)* | **Baryon Acoustic Oscillations (BAO)** |

### 5.5 Experimental Tests & Laboratory Engineering (Phases E1, G2, H2, I2)

| Serbian Term | Canonical English Translation |
|---|---|
| *gravitaciono indukovana kvantna spregnutost (BMV)* | **gravitationally induced quantum entanglement (BMV)** |
| *srednje polje* / *klasično-stohastička gravitacija (KTM)* | **mean-field** / **classical-stochastic gravity (Kafri–Taylor–Milburn, KTM / LOCC)** |
| *3-telni kvantni posrednik* | **3-body quantum mediator** |
| *superprovodni štit* | **superconducting shield** |
| *Kazimirovo–Polderova granica* | **Casimir–Polder bound (limit)** |
| *optimalno Belovo vreme ($\tau_{\text{opt}}$)* | **optimal Bell time ($\tau_{\text{opt}}$)** |
| *Štern–Gerlahov gradijent* / *dijamagnetni zid* | **Stern–Gerlach gradient** / **diamagnetic wall** |
| *invertovano sedlo* | **inverted saddle** |
| *širenje talasnog paketa* | **wave-packet spreading (broadening)** |
| *korelisanа greška gradijenta* / *vremenski džiter* | **correlated gradient error** / **timing jitter** |
| *„Hampti–Dampti“ rekombinacija* | **"Humpty–Dumpty" recombination** |
| *jednofotonsko brojanje (SPC / SNSPD)* | **single-photon counting (SPC / SNSPD)** |
| *budžet šuma* / *kristalne prevlake ogledala* | **noise budget** / **crystalline mirror coatings** |
| *uslovni 1D scenario omotač* | **conditional 1D scenario envelope** |

### 5.6 Audit, Governance & Reproducibility Terminology

| Serbian Term | Canonical English Translation |
|---|---|
| *unakrsna revizija* / *nezavisni audit* | **cross-review** / **independent audit** |
| *registar empirijskog porekla* | **empirical provenance ledger** |
| *eratum* / *povučena stavka* | **erratum** / **retracted item** |
| *opovrgnuto* / *uslovno pokazano* | **falsified (refuted)** / **conditionally shown** |
| *slepa paralelna implementacija* | **blind parallel implementation** |
| *zamrznuta specifikacija* / *fiksture* | **frozen specification** / **shared fixtures** |
| *izvršni regresioni verifikator* | **executable regression verifier** |
| *istraživačka beleška* | **research note** |

---

## 6. Per-PR Translation & Scientific-Accuracy Review Checklist

Every translation PR (`Wave 1` through `Wave 4`, plus `repo-dak.2`) MUST pass this checklist before merge and before final cross-model sign-off (`repo-f42.7`):

- [ ] **Immutability verified:** `git diff --name-only main` contains **zero** modifications to immutable Serbian sources (`docs/Faza_*.md`, v1.0 dossier, `docs/gpt6/README.md`, `docs/gpt6/notes/*.md`, `docs/reviews/001-*`), frozen Stage 0 files (`benchmarks/j1/STAGE0_SPEC_v0.2.md`, `benchmarks/j2/*`), historical code (`sim/`), or raw data (`data/`).
- [ ] **Provenance header included:** Every side-by-side historical translation includes the §2.2 provenance banner linking to the exact unmodified Serbian file and commit SHA `2d1d120dfb7bd1c15e69861b9f84cec0128b3577`.
- [ ] **Mathematical & numerical fidelity:** Every equation, variable symbol, numerical value, sign, uncertainty, and unit matches the Serbian source verbatim.
- [ ] **Epistemic & citation fidelity:** Every `[U]`, `[P]`, `[F]`, `[N]`, `[O]`, `[SIM]`, `[THM]`, `[NAT/ASSUMED]`, `[GR-INH]`, and `[Rxx]` tag is preserved without alteration or strength inflation.
- [ ] **No retroactive revisionism:** Historical limitations, caveats, negative results, and retracted items (e.g., Item #30) are preserved honestly as written in the original source.
- [ ] **Glossary consistency:** All recurring physical and governance terms follow §5 consistently.
- [ ] **Link & repository integrity:** All relative Markdown links resolve cleanly (`0` broken links), `make stage0-verify` passes, and `TRANSLATION_STATUS.md` is updated to mark completed files as `Translated (Pending Review)` -> `Verified`.
- [ ] **Independent scientific-accuracy review (`repo-f42.7`):** Reviewed by a separate model/pass verifying scientific fidelity against the Serbian originals without introducing claim drift.
