# Arhivski README (srpski)

> **Arhivski snimak:** Prethodni README, sačuvan pri prelasku na engleski uvod 29. novembra 2026. Tekst, numerički rezultati i tadašnji statusi nisu ažurirani; relativne veze su prilagođene novoj lokaciji. Za trenutni pregled pogledajte [aktuelni README](../../README.md). Komande i putanje u primerima podrazumevaju koren repozitorijuma.

---

# Hipoteza dinamičkog prostora *(The Dynamic-Space Gravity Program)*

**Sistematsko teorijsko i numeričko ispitivanje emergentne gravitacije — Milestone 1 (Faze A–H), Milestone 2 (Faze I0–I2) & Unakrsna revizija 001**  
*18 samostalnih C++17 simulacija + izvršni verifikator (`make verify`) · 13 istraživačkih izveštaja · nezavisni GPT-6 tok (M1–M14) · 8 vektorskih naučnih grafikona · interaktivni BMV & GQuEST laboratorijski simulator*

> **Interaktivni vizuelni pregled:** Otvori [`index.html`](../../index.html) lokalno u pregledaču (ili aktiviraj GitHub Pages na `main / root`) za interaktivni 8-stubni filter, **BMV simulator uživo**, **GQuEST MHz simulator uživo** i pretraživi katalog svih 30 zabeleženih stavki (uključujući reviziju 001 i povučenu stavku #30).

---

## O projektu i polazišnoj ideji

Polazišna tačka istraživanja (izvorni [Dosije v1.0](../../docs/Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md), §§1–2) jeste radikalna ontološka hipoteza **[U]**: **prostor i materija nisu odvojeni entiteti**. Na fundamentalnom nivou postoje samo **prostor i kretanje (dinamika)** — *„ništa ne miruje; nema energije bez kretanja i obrnuto“* — dok su **materija, masa, energija, inercija, gravitacija i rotacioni efekti** emergentne makroskopske posledice organizacije i dinamike te jedne strukture:

> **Aksiom 1.** Prostor i materija su manifestacije jedne fundamentalne fizičke strukture.  
> **Aksiom 2.** Materija nastaje kao lokalizovana, stabilna dinamička konfiguracija te strukture.  
> **Aksiom 3.** Energija i masa su makroskopske veličine povezane sa dinamikom i organizacijom tih konfiguracija.  
> **Aksiom 4 & Hipoteza o gravitaciji.** Prisustvo lokalizovane pobuđenosti menja dinamička svojstva okolne strukture; gravitaciono privlačenje nastaje kao kolektivni odgovor te strukture na takve lokalne promene, dok rotacija i druga organizovana kretanja mogu stvarati dodatne, usmerene efekte.

Ovaj repozitorijum dokumentuje istraživački put kroz jedanaest faza Google/Antigravity toka (**A–H, I0–I2**) i paralelni nezavisni tok **GPT-6 (M1–M14)**, testirajući polaznu ideju do matematičkih i empirijskih granica. Program ne tvrdi da zamenjuje Opštu teoriju relativnosti (GR). Njegov cilj je **naučna falsifikacija**: kandidatski modeli su implementirani kao samostalni dijagnostički programi u C++17 (`sim/*.cpp`, `make test`) i Pythonu (`sim/gpt6/`), uz izvršne samostalne provere tolerancija (`make verify`) i reproduktivni N3 ansambl (`make n3-sweep`), i suočeni sa **8 empirijskih stubova savremene gravitacione fizike** (vidi [Registar empirijskog porekla](../../docs/reviews/empirical-provenance-ledger.md)).

### Ključni zaključak i kalibrisani bilans posle Unakrsne revizije 001 (Faze A–I2)
- **Opovrgnuto u testiranim klasama modela:** jedno realno ili kompleksno skalarno polje, optički medijum promenljive brzine svetlosti ($\eta = 0.26$), linearizovana tenzorska gravitacija bez samosprege ($\frac{4}{3}$ GR za Merkur), 3D spin-2 rešetka bez tačnog gejdž ograničenja (3 dodatna longitudinalna moda — potvrđeno i u GPT-6 M11–M14) ili pod uslovnom procenom prirodnosti bez zaštitne simetrije (model-zavisni 1-petljni integral $\Delta_{3D} = -2/3$ u `I0-2`, `[NAT/ASSUMED]` za Row 5 naspram asimetrične GW170817 granice `[-3e-15, +7e-16]`), testirani slabo spregnuti 1-petljni RG tokovi (QED/QCD/GR), testirane $X/\sqrt{V_4}$ i $T^\mu{}_\mu$-potiskivane parametrizacije *Everpresent $\Lambda$* ($0 / 34\,000$ prolaza), kao i ravan-do-DC Verlinde–Zurek Model I (isključen sa LIGO O4 do $\alpha_{\text{VZ}} < 4.6\times 10^{-8}$).
- **Šta je Faza I0 pokazala (kalibrisano posle Revizije A1/A2/A8/A9):** U već Lorenc-kovarijantnom jednopolnom Sine–Gordon PDE modelu (`sim/i0_medium_challenge.cpp`), kinkovi se kreću bez viskoznog trenja ($\Delta E/E < 5\times 10^{-7}$) i ilustruju Lorenc–Poankare–Belovu unutrašnju konzistenciju uz kinematičku 1D M-M procenu (`t_par/t_perp = 0.999982`) — ali to **ne** izvodi Lorencovu simetriju iz nerelativističkog medijuma niti simulira 2D/3D interferometar. Model-zavisni 1-petljni 3D integral (`I0-2`) ilustruje Collinsov problem prirodnosti ($\Delta_{3D}=-2/3$), a pod zvaničnom asimetričnom GW170817 granicom `[-3e-15, +7e-16]` uslovni RG prag za jako spregnuti CFT iznosi $\gamma_{\text{LV}} \approx 0.71\text{–}0.89$ (zavisno od $\delta c_0$ i $\mu_{\text{IR}}$).
- **Dva glavna preostala istraživačka pravca programa (prioritizacija, ne teorema iscrpnosti — Revizija A7):**
  1. **Pravac A (Jako spregnuti kvantni medijum / kondenzat — Volovik, Bednik–Pujolas–Sibiryakov):** zahteva jako spregnutu konformnu fazu ($\gamma_{\text{LV}} \sim 0.71\text{–}0.89$ kroz $M_{\text{Pl}} \to \mathrm{TeV}$) koja obuhvata i fotone i spin-2 graviton (otvoreno pitanje `[O]`).
  2. **Pravac B (Poasonova kauzalna mreža + dinamički defekti bez odvojenog polja $\phi$):** izbegava privilegovani 3D rešetkasti odsek, ali zahteva rešavanje kontinualne granice uzajamne informacije $I(A:B)$ u 2D/4D i formalnu konstrukciju 3+1D materije i dinamike gravitacije (**N1–N3**).
- **Dve laboratorijske mete (uz kalibraciju Revizije N4/R4):** **BMV gravitaciona spregnutost** (Faze G2 & I2 su **uslovni 1D scenario omotač**: dijamagnetizam blokira linearni Štern–Gerlah na $0.15\ \mathrm{nm}$, a dodatna analiza **N4/R4** pokazuje da invertovano sedlo u vodećem redu širi talasni paket na **$\sigma_z \approx 34.6\ \mu\mathrm{m}$** i pojačava korelisanu grešku gradijenta **$y\coth(y/2)-1 \approx 9.9\times\text{–}11.9\times$** — odnosno $\sim 12.9\times$ za vremenski džiter — uz još neuračunata 3D Maksvelova ograničenja) i **GQuEST jednofotonska MHz interferometrija** (Faza H2).
- **Kalibracija Faze I1 i istorijski `tqli` eratum posle Revizije N3/R1/R3/B1 (`make n3-sweep`, [`data/antigravity/n3_mutual_info_sweep_114.csv`](../../data/antigravity/n3_mutual_info_sweep_114.csv) & kontrolni replay `make replay-check`, [Eratum 002](../../docs/reviews/002-f1-h1-i1-tqli-replay-erratum.md)):** **Stavka #30 iz Dosijea v2.4 (negativno $I_{\text{SY}} = -0.0055$) javno je povučena kao nerobustna.** Source-matched kontrolni replay originalnih `F1`/`H1`/`I1` semenki ([Issue #7](https://github.com/flackjap/the-grand-unifying-theory/issues/7), bez izmene istorijskih fajlova) precizno razdvaja oba efekta za testirane istorijske semenke: (1) u **F1**, **H1**, **`I1-1`** i **`I1-2B`** defekt solvera se nije aktivirao (`0` okidača, per-realization `max |ΔS| = 0.0`, istorijske tabele potvrđene); (2) u **`I1-2A`** (`seed 2026112209ULL`) stari `tqli` bag se zaista aktivirao `4` puta (`max_rel_res = 0.718 → 3.81e-15`) i pomerio `gap=0.12` (`+0.05137 → +0.05273`), dok je negativan prosek `-0.00554` na `gap=0.05` u tom konkretnom semenskom eksperimentu ostao nepromenjen ispravkom solvera (`Arm A = Arm B = -0.00554`) i potiče od neusklađenih odseka (jedan usklađeni odsek vraća `+0.11534 / +0.11618` sa `0/32` negativa i `0/128` kroz sve razmake). Kontinualna granica $I_{\text{raw}}(N)$ ostaje otvorena za Benchmark J2.

Za brz pregled pročitaj [Dosije v2.5](../../docs/Hipoteza_dinamickog_prostora_dosije_v2.md), [Nezavisni audit 001 (GPT-6)](../../docs/reviews/001-independent-audit-a-i0.md), [Naučni odgovor 001 (Antigravity)](../../docs/reviews/001-antigravity-response-a-i2.md), [Registar empirijskog porekla](../../docs/reviews/empirical-provenance-ledger.md) i [Protokol saradnje v0.1](../../docs/reviews/001-cross-model-protocol.md).

---

## Naučni grafikoni (generisani iz C++17 simulacija)

### 1. Automatski 8-stubni empirijski filter (Faze A–D)
![8-Pillar Empirical Filter](../../figures/fig1_eight_pillar_filter.svg)

### 2. Kosmološko opovrgavanje *Everpresent $\Lambda$* i Planck plafon na kauzalno-skupni šum (Faze F2 & G1)
![Everpresent Lambda Bounds](../../figures/fig2_everpresent_lambda_bounds.svg)

### 3. Realistična SI mapa eksperimentalne izvodljivosti BMV testa (Faza G2)
![BMV Feasibility Map](../../figures/fig3_bmv_feasibility_map.svg)

### 4. Zakrivljeni Poasonov kauzalni skup: $R_{\text{BD}}^{(\epsilon)}$ i UV–IR rascep SJ entropije (Faza H1)
![Curved SJ vs BD](../../figures/fig4_curved_sj_vs_bd.svg)

### 5. GQuEST MHz interferometar: SI budžet šuma i domet za UV modele I–IV (Faza H2)
![GQuEST Noise Budget](../../figures/fig5_gquest_noise_budget.svg)

### 6. Direktan „Challenge“ prostora kao medijuma: emergentna SR vs Collins i RG tok (Faza I0)
![Medium Challenge](../../figures/fig6_medium_challenge.svg)

### 7. Kompletan end-to-end BMV inženjering: dijamagnetizam, Hampti–Dampti i spaseni protokoli (Faza I2)
![BMV End-to-End](../../figures/fig7_bmv_end_to_end.svg)

### 8. Uzajamna informacija bez UV odseka (128/128 subaditivno) i kombinatorno Šapirovo kašnjenje (Faza I1)
![Curved MI and Defects](../../figures/fig8_curved_mi_and_defects.svg)

---

## Brzo pokretanje i reproduktivnost (`Makefile`)

Sve simulacije koriste isključivo standardnu C++17 biblioteku (nula eksternih zavisnosti; testirano sa `g++` / `clang++` na macOS i Linuxu):

```bash
# 1. Kompajliraj svih 18 dijagnostičkih simulacija + verifikator + N3 sweep
make all

# 2. Pokreni brzi samostalni unakrsni verifikator sa tolerancijama (vraća exit code != 0 pri padu!)
make verify

# 3. Reprodukuj kompletan 114-realizacioni N3 sweep (N=140..560) i CSV/JSON podatke (~25 s)
make n3-sweep

# 4. Verifikuj zamrznuti Milestone 3 Stage 0 J2 manifest i 1-bajt negativni test (python3 i python3 -O)
make stage0-verify

# 5. Brzo pokretanje dijagnostičkog podskupa (~14 sekundi)
make fast

# 6. Kompletno izvršavanje svih 18 dijagnostičkih simulacija (~3-4 minuta)
make test

# 7. Ponovo generiši svih 8 SVG grafikona (čist Python 3 stdlib)
make figures

# 8. Očisti kompajlirane binarne fajlove
make clean
```

---

## Struktura repozitorijuma

```text
.
├── index.html          # Interaktivni naučni dashboard + BMV & GQuEST simulatori uživo (GitHub Pages ready)
├── Makefile            # Kompajliranje, regresiona verifikacija (`make verify`), N3 sweep i `make stage0-verify`
├── benchmarks/         # Milestone 3 Stage 0 (`FROZEN v0.2`) specifikacije (J1, J2), J2 fiksture & Stage 1 handoff
├── figures/            # 8 publikacijskih vektorskih SVG grafikona (fig1..fig8)
├── scripts/
│   └── generate_figures.py  # Pure-stdlib generator svih SVG grafikona
├── sim/
│   ├── *.cpp                # 18 C++17 simulacija (Faze A-I2) + verify_regressions.cpp + n3_mutual_info_sweep.cpp
│   └── gpt6/                # Nezavisne Python skripte GPT-6 toka (M1-M14)
├── data/
│   ├── antigravity/         # Sirovi CSV/JSON podaci N3 sweep-a (114 realizacija)
│   └── gpt6/                # JSON rezultati GPT-6 toka
└── docs/
    ├── Faza_*.md            # Istorijski tehnički izveštaji (Google/Antigravity, A-I2)
    ├── gpt6/                # Nezavisna arhiva GPT-6 beleški (M1-M14)
    └── reviews/             # Unakrsni auditi, naučni odgovori, registar porekla i protokol saradnje
```

### Mapa svih faza, izveštaja i C++17 simulacija

| Faza | Izveštaj (`docs/`) | Simulacioni kod (`sim/`) | Ključni rezultat |
|---|---|---|---|
| **Dosije v1.0 / v2.5** | [v1.0](../../docs/Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md) · [v2.5](../../docs/Hipoteza_dinamickog_prostora_dosije_v2.md) · [Sinteza](../../docs/Sinteza_Hipoteza_Dinamickog_Prostora.md) | [`verify_regressions.cpp`](../../sim/verify_regressions.cpp) | Kanonski aksiomi, kalibrisani registar posle Revizije 001 i izvršni regresioni testovi (`make verify`) |
| **Faze A & B (E7)** | [Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md](../../docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md) | [`e7_radial.cpp`](../../sim/e7_radial.cpp), [`e7_two_body.cpp`](../../sim/e7_two_body.cpp) | 3D M-FLS solitoni, $E_{\text{int}}/E_N = 1.0000$, WEP $1.000000$, 3+1D slobodni pad (`0.9972`) |
| **Faza C1** | [Faza_C1_Efektivna_Metrika_i_Svetlost.md](../../docs/Faza_C1_Efektivna_Metrika_i_Svetlost.md) | [`c1_light_metric.cpp`](../../sim/c1_light_metric.cpp) | Teorema C1 ($\gamma=-1$), pad optičkog skalara ($\eta=0.260$), spin-2 i Merkur ($4/3 \to 1.002$) |
| **Faza C2** | [Faza_C2_Rotacija_i_Gravitomagnetizam.md](../../docs/Faza_C2_Rotacija_i_Gravitomagnetizam.md) | [`c2_rotation_fd.cpp`](../../sim/c2_rotation_fd.cpp) | 3D vrtložni solitoni ($J_z = \pm Q$), neparni spin-2 gravitomagnetizam ($r^{-2.001}$, GP-B $0.985\times$) |
| **Faza C3** | [Faza_C3_Weinberg_Witten_i_Emergentni_Spin2.md](../../docs/Faza_C3_Weinberg_Witten_i_Emergentni_Spin2.md) | [`c3_emergent_spin2.cpp`](../../sim/c3_emergent_spin2.cpp) | Weinberg–Witten barijera, 3D Gu–Wen spin-2 rešetka ($10^{-16}$ čistoća) i GW170817 problem |
| **Faze D & E** | [Faza_D_E_Spregnutost_Empirijski_Filter_i_Testovi.md](../../docs/Faza_D_E_Spregnutost_Empirijski_Filter_i_Testovi.md) | [`d1_entanglement_geometry.cpp`](../../sim/d1_entanglement_geometry.cpp), [`d2_phase_d_e_benchmark.cpp`](../../sim/d2_phase_d_e_benchmark.cpp) | Rastojanje iz $I(i:j)$ ($R=0.996$), 3D zakon površine ($p=2.009$), 8-stubni filter |
| **Faza E1** | [Faza_E1_BMV_Kvantna_Spregnutost_Gravitacije.md](../../docs/Faza_E1_BMV_Kvantna_Spregnutost_Gravitacije.md) | [`e1_bmv_entanglement.cpp`](../../sim/e1_bmv_entanglement.cpp) | 4-modelna BMV provera: srednje polje ($\mathcal{C}=0$), KTM ($\Gamma_{\text{crit}}=2\chi$), 3-telni kvantni posrednik |
| **Faza E2** | [Faza_E2_Kauzalna_Mreza_i_Lorencova_Simetrija.md](../../docs/Faza_E2_Kauzalna_Mreza_i_Lorencova_Simetrija.md) | [`e2_poisson_causal_network.cpp`](../../sim/e2_poisson_causal_network.cpp) | Poasonova kauzalna mreža čuva Lorencov bust ($1.002$ vs $2.000$), rekonstruiše $d=2,3,4$ i $\Box_{\text{CS}}$ |
| **Faza F (O1 & O2)** | [Faza_F_Sorkin_Spregnutost_i_Everpresent_Lambda.md](../../docs/Faza_F_Sorkin_Spregnutost_i_Everpresent_Lambda.md) | [`f1_sorkin_entanglement.cpp`](../../sim/f1_sorkin_entanglement.cpp), [`f2_everpresent_lambda.cpp`](../../sim/f2_everpresent_lambda.cpp) | Ravni SJ vakuum (`0.00e+00` bust), opovrgavanje osnovnog *Everpresent $\Lambda$* ($0/2000$) |
| **Faza G (G1 & G2)** | [Faza_G_Everpresent_Rev_i_BMV_Izvodljivost.md](../../docs/Faza_G_Everpresent_Rev_i_BMV_Izvodljivost.md) | [`g1_everpresent_rev.cpp`](../../sim/g1_everpresent_rev.cpp), [`g2_bmv_feasibility.cpp`](../../sim/g2_bmv_feasibility.cpp) | Opovrgavanje revidiranog *Everpresent $\Lambda$* ($0/32\,000$, $\alpha \le 1.5\times 10^{-3}$), SI mapa BMV sa štitom |
| **Faza H (H1 & H2)** | [Faza_H_Zakrivljeni_SJ_i_GQuEST.md](../../docs/Faza_H_Zakrivljeni_SJ_i_GQuEST.md) | [`h1_curved_sj_bd.cpp`](../../sim/h1_curved_sj_bd.cpp), [`h2_gquest_interferometer.cpp`](../../sim/h2_gquest_interferometer.cpp) | Zakrivljeni SJ vakuum ($R_{\text{BD}}\ r=+0.893$, UV–IR rascep $+3.9\sigma$) i GQuEST SPC MHz budžet |
| **Faza I0 (Challenge)** | [Faza_I0_Challenge_Prostor_Kao_Medijum.md](../../docs/Faza_I0_Challenge_Prostor_Kao_Medijum.md) | [`i0_medium_challenge.cpp`](../../sim/i0_medium_challenge.cpp) | Lorenc-kovarijantni Sine–Gordon PDE + 1D M-M procena (`0.999982`); Collinsov 3D zid ($\Delta=-2/3$) i uslovni RG prag $\gamma_{\text{LV}} \approx 0.71\text{–}0.89$ |
| **Faza I1 (Teorija)** | [Faza_I1_Zakrivljena_Uzajamna_Informacija_i_Defekti.md](../../docs/Faza_I1_Zakrivljena_Uzajamna_Informacija_i_Defekti.md) | [`i1_curved_mutual_info_and_defects.cpp`](../../sim/i1_curved_mutual_info_and_defects.cpp) | Masa $m>H$ gasi $\mathrm{dS}_2$ višak (`-0.0045`); $I_{\text{raw}}$ `128/128` pozitivno na $N=280$ (kontinuum otvoren); 1+1D hod sa ulaznim $\theta_0$ i konformalni lanac |
| **Faza I2 (BMV E2E)** | [Faza_I2_BMV_Stern_Gerlach_i_Humpty_Dumpty.md](../../docs/Faza_I2_BMV_Stern_Gerlach_i_Humpty_Dumpty.md) | [`i2_bmv_stern_gerlach.cpp`](../../sim/i2_bmv_stern_gerlach.cpp) | Uslovni 1D scenario: dijamagnetni zid ($0.15\ \mathrm{nm}$), sedlo ($1500\ \mathrm{T/m}$); revizija N4/R4 dodaje širenje paketa ($34.6\ \mu\mathrm{m}$) i $9.9\times\text{–}11.9\times$ korelisano $\epsilon_B$ pojačanje |

---

## Milestone 3 — Stage 0 (`FROZEN v0.2`) & Stage 1 Handoff (Benchmark J1 + J2)

Stage 0 specifikacije i zajedničke jezički neutralne fiksture su **formalno zamrznute** u commit-u [`5fdc807`](https://github.com/flackjap/the-grand-unifying-theory/commit/5fdc8071bbb3bc23029c70b37c561843e51c41f9) (PR #6; **Stage 1 slepo paralelno istraživanje još NIJE pokrenuto i čeka eksplicitnu autorizaciju vlasnika**):

- **Benchmark J1 (Spin-2 mikrodinamika / No-Go — spaja C3 + GPT-6 M11–M14):** [Stage 0 Spec (`FROZEN v0.2`)](../../benchmarks/j1/STAGE0_SPEC_v0.2.md) · [Issue #5](https://github.com/flackjap/the-grand-unifying-theory/issues/5) — dvofazni (`J1.1 -> J1.2`) i dvonivovski (`Tier 1 -> Tier 2`) okvir sa razdvojenom ocenom broja modova (`J1-B1`) i izotropije (`J1-B2`), prvorazrednim `NO-GO PROVEN FOR CLASS C` ishodom i eksplicitnom `ANISOTROPIC-SECTOR-ONLY` kvalifikacijom.
- **Benchmark J2 (Kontinualna granica 2D SJ uzajamne informacije — spaja E2/F1/H1/I1):** [Stage 0 Spec (`FROZEN v0.2`)](../../benchmarks/j2/STAGE0_SPEC_v0.2.md) · [Fiksture & 52-bit manifest](../../benchmarks/j2/fixtures/README.md) · [`manifest.json`](../../benchmarks/j2/fixtures/manifest.json) (`sha256: 41af16aaa90385c2ad54ca83ca0bdcd435616e1223dd08acd96f304ac0a29991`) · [Issue #4](https://github.com/flackjap/the-grand-unifying-theory/issues/4) — nezavisna Python + C++ verifikacija za $N \in \{200, 400, 800, 1600, 2400, 3200, 4000\}$ na identičnim SHA-256 52-bitnim kauzalnim skupovima (`make stage0-verify`).
- **Stage 1 Handoff protokol (slepi rad, grane, dozvoljeni kontekst, simultano otkrivanje):** [`benchmarks/STAGE1_HANDOFF.md`](../../benchmarks/STAGE1_HANDOFF.md).
- **Odvojeni housekeeping zadatak (van Stage 1):** [Issue #7](https://github.com/flackjap/the-grand-unifying-theory/issues/7) — kontrolni source-matched replay istorijskih `F1`/`H1`/`I1` programa (`make replay-f1-h1-i1`, [Eratum 002](../../docs/reviews/002-f1-h1-i1-tqli-replay-erratum.md), bez izmene istorijskih fajlova).


---

## Paralelni istraživački tokovi i unakrsne revizije

Repozitorijum čuva nezavisno vođene istraživačke tokove koji dele [polazni dosije](../../docs/Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md), ali ne nužno i pretpostavke, numeričke metode ili zaključke.

- **Faze A-I2 (Google/Antigravity):** postojeći tok u `docs/Faza_*.md`, `sim/*.cpp` i objedinjeni [Dosije v2.5](../../docs/Hipoteza_dinamickog_prostora_dosije_v2.md).
- **GPT-6 M1-M14:** [indeks i kompletne istraživačke beleške](../../docs/gpt6/README.md), uz deo Python koda i JSON rezultata; status je preliminaran i odvojen od ranijih faza.
- **Unakrsna revizija 001 i protokol:** [Audit 001 (GPT-6)](../../docs/reviews/001-independent-audit-a-i0.md) · [Odgovor 001 (Antigravity)](../../docs/reviews/001-antigravity-response-a-i2.md) · [Registar empirijskog porekla](../../docs/reviews/empirical-provenance-ledger.md) · [Protokol saradnje v0.1](../../docs/reviews/001-cross-model-protocol.md).

Unakrsna revizija treba da pokaže gde se rezultati slažu ili razilaze, a ne da ih automatski objedini.
