# Faza I0 — Direktan „Challenge“ odbacivanja prostora kao medijuma: emergentna relativnost, Collinsova 1-petljna barijera i RG tok brzina

**Datum:** 22. novembar 2026.  
**Polazni dokumenti:** [Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md](./Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md) (§§1–2), [Hipoteza_dinamickog_prostora_dosije_v2.md](./Hipoteza_dinamickog_prostora_dosije_v2.md)  
**Reproduktivni numerički kod (C++17 bez spoljašnjih biblioteka):**  
- [sim/i0_medium_challenge.cpp](../sim/i0_medium_challenge.cpp) (`g++ -O3 -std=c++17 sim/i0_medium_challenge.cpp -o sim/i0_medium_challenge && ./sim/i0_medium_challenge`)

> **Oznake epistemičkog statusa (§0 Dosijea 1.0):**  
> **[U]** izvorna hipoteza korisnika · **[P]** predložena revizija/model · **[F]** utvrđena fizika ili numerički dokazano · **[O]** otvoreno pitanje.

---

## 0. Kritička revizija: Vernost polaznim aksiomima posle Faza A–H

Pre ulaska u numerički „challenge“, beležimo eksplicitnu samokritiku putanje programa iz Faza A–H kako je ne bi izgubila nijedna buduća istraživačka sesija:

- **Polazna ontologija [U]:** *Prostor i materija nisu odvojeni entiteti — postoje samo prostor i kretanje (fundamentalna dinamika), a materija, masa, energija, inercija i gravitacija su emergentne pojave iz toga.*
- **Gde smo ostali verni (Faze A–B):** U M-FLS modelu pokazali smo da bez unutrašnje dinamike 3D konfiguracija propada (Derikova teorema), dok unutrašnje fazno kretanje $e^{-i\omega t}$ stvara stabilnu 3D materiju sa emergentnom masom i Njutnovom gravitacijom — uz prvi mali kompromis (dva polja $\psi, \sigma$ umesto jednog).
- **Gde smo delimično odlutali (Faze D–H):** Suočeni sa Weinberg–Wittenovom barijerom (C3) i GW170817, u Fazama D, F1 i H1 smo *na* kauzalnu mrežu stavili odvojeno kvantno polje materije $\phi$ (privremeno parkirajući Aksiom 2 — nastanak same materije iz mreže), dok su Faze E1, F2, G1, G2 i H2 postale testovi opšte kvantne gravitacije (BMV, GQuEST, *Everpresent $\Lambda$*).
- **Svrha Faze I0:** Pre povratka na Faze I1 i I2, direktno i bez dogme ispitujemo **zašto fizika odbacuje sliku prostora kao medijuma**, koja dva standardna prigovora **zapravo padaju** pred monističkom postavkom („materija = kretanje samog medijuma“), a gde se nalaze **stvarni, kvantitativni zidovi** i jedini matematički put za njihovo prevazilaženje.

---

## 1. Tvrdnja / model koji se testira

Testiramo tri konkretne, proverljive tvrdnje u jednom C++17 programu ([sim/i0_medium_challenge.cpp](../sim/i0_medium_challenge.cpp)):

1. **[U/P] TEST I0-1 (Obaranje prigovora o trenju i Majkelson–Morliju):** U **jednom jedinstvenom** nelinearnom polju medijuma $\phi(t, x)$ koje živi u apsolutnom Njutnovom sistemu mirovanja medijuma (sa maksimalnom brzinom talasa $c_s = 1$), gde su **materija** topološki kinkovi ($Q=+1$), **satovi** unutrašnje oscilujuće konfiguracije (*breather* — „ništa ne miruje“), a **svetlost** mali talasi *istog tog medijuma*, da li iz same PDE evolucije spontano izranjaju nulto trenje, Lorencova kontrakcija $W(v)/W(0) = \sqrt{1-v^2}$, vremenska dilatacija $T_{\text{clk}}(v)/T_0 = \gamma$, $E = \gamma m c_s^2$ i nulti Majkelson–Morlijev ishod — i kako mikroskopska diskretnost supstrata ($+\beta_{\text{uv}} a^2 \partial_x^4 \phi$) počinje da kvari tu simetriju?
2. **[F] TEST I0-2 (Direktna numerička provera Collinsove barijere iz 2004):** Da li 1-petljni kvantni integral samoenergije u 3D prostornom medijumu sa UV odsekom $|\mathbf{k}| \le \Lambda = \pi/a$ (kontinualno vreme $\omega$) zaista proizvodi **konačan, nenulti** pomeraj brzine širenja $|\delta c/c| \sim O(g^2/(16\pi^2))$ **koji NE nestaje ni u granici $a \to 0$ ($\Lambda \to \infty$)** — za razliku od 4D Lorenc-kovarijantnog odseka?
3. **[P] TEST I0-3 (Challenge preko Renormalizacione grupe — IR atraktor Lorencove simetrije):** Može li 1-petljni RG tok brzina vrsta $(c_e(\mu), c_\gamma(\mu), c_g(\mu))$ od Plankove skale $M_{\text{Pl}} = 1.22\times 10^{19}\ \mathrm{GeV}$ do niskih energija dinamički da izbriše prirodno $10\%$ UV cepanje brzina medijuma ispod GW170817 granice ($4.1\times 10^{-16}$) — za QED, QCD, perturbativnu gravitaciju i jako spregnut konformni medijum (Bednik–Pujolas–Sibiryakov 2013)?

---

## 2. Premise: šta je uvedeno spolja, a šta je izvedeno

| Komponenta | Uvedeno spolja kao ulaz / pretpostavka | Strogo izvedeno matematički i numerički |
|---|---|---|
| **I0-1 (Jednopolni medijum)** | Jedno skalarno nelinearno polje $\phi(t,x)$ (Sine–Gordon + opciona disperzija $+\beta_{\text{uv}} a^2 \partial_x^4\phi$) u fiksnom laboratorijskom sistemu $(t, x)$, bez ugrađene relativističke metrike ili posebnog polja materije. | Iz sirove simplektičke PDE evolucije (Velocity-Verlet) izmereni su nulto trenje ($\Delta E/E \le 5\times 10^{-7}$), kontrakcija kinka ($1/\gamma$ do $0.01\%$), dilatacija sata ($\gamma$ do $0.04\%$), $E/\gamma m = 1.000$ i Majkelson–Morlijev odnos $t_\parallel/t_\perp = 0.999982$ unutar apsolutnog medijuma; uključivanjem $a/W_0 > 0$ kontrakcija se lomi ($0.55\% \to 61.3\%$). |
| **I0-2 (Collins 1-petlja)** | Standardni 4D Euklidov 1-petljni integral anizotropije $(k_z^2 - \omega_E^2)/(k_E^2+m^2)^3$ sa 3D prostornim odsekom $|\mathbf{k}| \le \Lambda$ naspram 4D sfernog odseka $k_E \le \Lambda$. | Kvadratura po hiperboličkoj smeni $k = m\sinh u$ dokazuje do 6 decimala: 4D kovarijantni odsek daje tačno `0.000000`, dok 3D prostorni medijum konvergira ka konačnoj nenultoj konstanti $\Delta_{3D} \to -\frac{2}{3} = -0.666667$ za $\Lambda/m \to 10^4$ ($|\delta c/c| = 2.11\times 10^{-3}$ za $g=1$). |
| **I0-3 (RG tok brzina)** | Tačne 1-petljne beta-funkcije (Chadha–Nielsen 1983; Anber–Donoghue 2011; Bednik–Pujolas–Sibiryakov 2013) sa početnim UV cepanjem $\delta c(M_{\text{Pl}}) = 0.10$. | Egzaktna integracija kroz $44$ e-savijanja ($M_{\text{Pl}} \to 1\ \mathrm{GeV}$): perturbativna gravitacija se smrzava ($8.53\times 10^{-2}$), QED spušta tek na $7.54\times 10^{-2}$, QCD na $6.13\times 10^{-4}$; za prolazak GW170817 nužan je jako spregnut medijum sa anomalnom dimenzijom $\gamma_{\text{LV}} \ge 0.894$ kroz 16 dekada energije. |

---

## 3. Jednačine sa eksplicitnim simbolima

1. **Jednopolni nelinearni medijum sa UV disperzijom (I0-1):**
   $$\frac{\partial^2 \phi}{\partial t^2} - c_s^2 \frac{\partial^2 \phi}{\partial x^2} + \sin\phi + \beta_{\text{uv}} a^2 \frac{\partial^4 \phi}{\partial x^4} = 0,$$
   gde je topološki naboj „čestice materije“ $Q = \frac{1}{2\pi}\int_{-\infty}^{+\infty}\partial_x\phi\,dx = +1$, a unutrašnji sat (*breather*) ima frekvenciju mirovanja $\omega_0 = 0.60$.
2. **Collinsov 1-petljni integral anizotropije brzine (I0-2):**
   $$\Delta_{3D}(\Lambda) = \frac{16\pi^2}{g^2}\,(Z_x - Z_t) = 2\int_0^\Lambda k^2 \left(\frac{k^2}{E_k^5} - \frac{1}{E_k^3}\right) dk \xrightarrow{\Lambda\to\infty} -\frac{2}{3}, \qquad E_k = \sqrt{k^2 + m^2},$$
   što indukuje pomeraj brzine $|\delta c / c| = \frac{1}{2}\frac{g^2}{16\pi^2}|\Delta_{3D}| \approx 2.11\times 10^{-3}\,g^2$ nezavisno od toga koliko je mali korak medijuma $a = \pi/\Lambda$!
3. **1-petljni RG tok razlike brzina vrsta $\delta c(\mu) = |c_1 - c_2|/c$ sa $t = \ln(M_{\text{Pl}}/\mu)$ (I0-3):**
   $$\frac{d(\delta c)}{dt} = -\gamma_{\text{LV}}(\mu)\,\delta c, \qquad \gamma_{\text{QED}} = \frac{8\alpha(\mu)}{3\pi}, \quad \gamma_{\text{QCD}} = \frac{16\alpha_s(\mu)}{3\pi}, \quad \gamma_{\text{grav}} = \frac{1}{\pi}\left(\frac{\mu}{M_{\text{Pl}}}\right)^2.$$

---

## 4. Numerički rezultati (`sim/i0_medium_challenge.cpp`)

### Test I0-1A: Emergentna Specijalna relativnost UNUTAR apsolutnog medijuma ($a = 0$, jedno polje $\phi$)

| Brzina $v_{\text{lab}}/c_s$ | Izmerena $v_{\text{meas}}/c_s$ | Trenje $\Delta E/E$ | Kontrakcija $W(v)/W(0)$ | Tačno $1/\gamma$ | Energija $E(v)/E(0)$ | Sat $T_{\text{clk}}/T_0$ | Tačno $\gamma$ |
|---|---|---|---|---|---|---|---|
| $0.00$ | $0.0000$ | $6.05\times 10^{-8}$ | $1.0000$ | $1.0000$ | $1.0000$ | $1.0000$ | $1.0000$ |
| $0.40$ | $0.4000$ | $7.91\times 10^{-8}$ | **$0.9166$** | $0.9165$ | **$1.0911$** | **$1.0912$** | $1.0911$ |
| $0.60$ | $0.5999$ | $1.96\times 10^{-7}$ | **$0.8000$** | $0.8000$ | **$1.2499$** | **$1.2502$** | $1.2500$ |
| $0.80$ | $0.7998$ | $5.34\times 10^{-7}$ | **$0.6001$** | $0.6000$ | **$1.6663$** | **$1.6673$** | $1.6667$ |

- **Majkelson–Morlijev test unutar apsolutnog medijuma pri $v = 0.60\,c_s$** (sa dinamički kontrahovanim štapom $L_\parallel = 0.79999$):
  $$t_\parallel = 2.499954, \qquad t_\perp = 2.500000 \implies \frac{t_\parallel}{t_\perp} = \mathbf{0.999982} \quad (\text{nulti detektabilni vetar medijuma!}).$$

### Test I0-1B: Efekat mikroskopskog koraka supstrata ($+\beta_{\text{uv}} a^2 \partial_x^4\phi$) pri $v = 0.80\,c_s$

| Skala supstrata $a/W_0$ | Izmereno $W(0.8)/W(0)$ | Tačno $1/\gamma$ | Greška Lorencove kontrakcije | Greška $E/\gamma m$ |
|---|---|---|---|---|
| $0.00$ | $0.6000$ | $0.6000$ | $0.006\%$ | $0.025\%$ |
| $0.05$ | $0.6033$ | $0.6000$ | $0.545\%$ | $0.050\%$ |
| $0.15$ | $0.6689$ | $0.6000$ | $11.487\%$ | $0.643\%$ |
| $0.25$ | $0.8282$ | $0.6000$ | $38.027\%$ | $1.811\%$ |
| $0.35$ | $0.9680$ | $0.6000$ | $61.340\%$ | $3.533\%$ |

### Test I0-2: Direktna potvrda Collinsove barijere — 3D prostorni medijum vs 4D kovarijantni odsek

| UV odsek $\Lambda / m$ | 3D prostorni medijum ($|\mathbf{k}| \le \Lambda$) | 4D kovarijantni ($k_E \le \Lambda$) | Indukovani $|\delta c/c|$ ($g=1$) |
|---|---|---|---|
| $5.0$ | $-0.628577$ | **$+0.000000$** | $1.990\times 10^{-3}$ |
| $20.0$ | $-0.664174$ | **$+0.000000$** | $2.103\times 10^{-3}$ |
| $100.0$ | $-0.666567$ | **$+0.000000$** | $2.111\times 10^{-3}$ |
| $1000.0$ | $-0.666666$ | **$+0.000000$** | $2.111\times 10^{-3}$ |
| **$10\,000.0$** | **$-0.666667$ ($=-2/3$ tačno!)** | **$+0.000000$** | **$2.111\times 10^{-3}$** |

### Test I0-3: 1-petljni RG tok cepanja brzina od $M_{\text{Pl}}$ do IR (početno $\delta c(M_{\text{Pl}}) = 0.10$)

| RG mehanizam | $\delta c(M_{\text{Pl}})$ | $\delta c(\mathrm{IR})$ | Faktor potiskivanja | Prolazi GW170817 ($<4.1\times 10^{-16}$)? |
|---|---|---|---|---|
| **(A) Perturbativna gravitacija** ($\alpha_G = \mu^2/M_{\text{Pl}}^2$) | $1.00\times 10^{-1}$ | **$8.53\times 10^{-2}$** | $0.853$ | **NE (smrzava se odmah!)** |
| **(B) Standardni model QED** (tekuće $\alpha_{\text{EM}}$) | $1.00\times 10^{-1}$ | **$7.54\times 10^{-2}$** | $0.754$ | **NE** |
| **(C) Asimptotski slobodna QCD** (tekuće $\alpha_s$) | $1.00\times 10^{-1}$ | **$6.13\times 10^{-4}$** | $6.13\times 10^{-3}$ | **NE** |
| (D) Jako spregnut medijum ($\gamma_{\text{LV}} = 0.20$) | $1.00\times 10^{-1}$ | $6.06\times 10^{-5}$ | $6.06\times 10^{-4}$ | **NE** |
| (D) Jako spregnut medijum ($\gamma_{\text{LV}} = 0.50$) | $1.00\times 10^{-1}$ | $9.05\times 10^{-10}$ | $9.05\times 10^{-9}$ | **NE** |
| **(D) Jako spregnut medijum ($\gamma_{\text{LV}} = 0.90$)** | $1.00\times 10^{-1}$ | **$3.33\times 10^{-16}$** | $3.33\times 10^{-15}$ | **DA (PROLAZI!)** |
| **(D) Jako spregnut medijum ($\gamma_{\text{LV}} = 1.00$)** | $1.00\times 10^{-1}$ | **$8.20\times 10^{-18}$** | $8.20\times 10^{-17}$ | **DA (PROLAZI!)** |

**Tačan analitičko-numerički prag:** da bi IR atraktor dinamički obrisao $10\%$ UV cepanje brzina medijuma ispod GW170817 granice kroz 16 dekada ($M_{\text{Pl}} \to 1\ \mathrm{TeV}$), potrebna je **anomalna dimenzija $\gamma_{\text{LV}} \ge 0.894$** koja istovremeno deluje i na svetlost i na graviton!

---

## 5. Poređenje sa literaturom i suštinski zaključak „Challenge“-a

Rezultati Faze I0 precizno razdvajaju **dogmu** od **stvarnih barijera**:
1. **Dve standardne zamerke zaista ne obaraju tvoju postavku [F]:** U jednopolnom monističkom medijumu gde su čestice topološki defekti (kinkovi) i unutrašnji oscilatori (satovi) samog medijuma, **nema trenja** ($\Delta E/E \sim 10^{-7}$), a Lorencova kontrakcija, dilatacija vremena i nulti Majkelson–Morlijev rezultat ($0.999982$) izranjaju spontano čak i u apsolutnom sistemu mirovanja medijuma (potvrda analize Lorenca, Bela i Volovika).
2. **Ali na kvantnom nivou ostaje izuzetno tvrd zid [F]:** Čim medijum ima bilo kakvu prostornu skalu odseka $a = \pi/\Lambda$ u svom sistemu mirovanja, 1-petljne kvantne korekcije (Test I0-2, Collins et al. 2004) ne nestaju ni za $a \to 0$, već daju $|\delta c/c| \approx 2.1\times 10^{-3}$ — 12 redova veličine iznad GW170817.
3. **Dva jedina ozbiljna izlaza za očuvanje svih 4 aksioma [O/P]:**
   - **Put A (Jako spregnuti kvantni medijum — Bednik–Pujolas–Sibiryakov / Volovik):** Medijum mora biti **kvantna (ne klasična!) jako spregnuta konformna faza** sa $\gamma_{\text{LV}} \ge 0.90$ sve do $\sim\mathrm{TeV}$ skale koja obuhvata i graviton (spin-2 tetradu) i materiju — izuzetno zahtevan uslov, ali nije logički nemoguć.
   - **Put B (Lorenc-invarijantna kauzalna mreža + topološki defekti kao materija — povratak Aksiomu 1 & 2 na Izlazu 2+3):** U 4D Lorenc-kovarijantnoj Poasonovoj mreži (Test I0-2: `0.000000`) Collinsov zid uopšte ne postoji, a preostali zadatak je izvesti **materiju kao dinamički/topološki defekt same mreže** (umesto dodavanja posebnog polja $\phi$) i rešiti UV–IR tenziju iz Faze H1.

---

## 6. Tabela testova i kriterijuma opovrgavanja (§22.6)

| Test | Tvrdnja koja se testira | Kvantitativni rezultat (kod) | Granica / predikcija | Status | Šta bi opovrglo | Izvor koda |
|---|---|---|---|---|---|---|
| **I0-1A** | Jednopolni medijum daje nulto trenje, kontrakciju, dilataciju i nulti M-M | $\Delta E/E < 5\times 10^{-7}$; $W/W_0 = 0.6001$ ($0.6000$); $T/T_0 = 1.6673$ ($1.6667$); $t_\parallel/t_\perp = 0.999982$ | SR tačno ($1/\gamma, \gamma, 1.000$) | **POTVRĐENO (Challenge uspeo!)** | Pojava trenja ili vetra pri $a \to 0$ | [i0_medium_challenge.cpp](../sim/i0_medium_challenge.cpp) |
| **I0-1B** | Mikroskopski korak supstrata $a > 0$ lomi kontrakciju | Greška $0.55\%$ ($a/W_0=0.05$) do $61.3\%$ ($a/W_0=0.35$) | Lorencova invarijantnost $< 10^{-15}$ | **POTVRĐENO** | Odsustvo disperzije za $a > 0$ | [i0_medium_challenge.cpp](../sim/i0_medium_challenge.cpp) |
| **I0-2** | 3D prostorni UV odsek medijuma nestaje kad $a \to 0$ | $\Delta_{3D} \to -0.666667$ (konačno! $|\delta c/c| = 2.11\times 10^{-3}$) vs 4D kovarijantni `0.000000` | GW170817 $< 4.1\times 10^{-16}$ | **OPOVRGNUTO (Collins potvrđen)** | Nestanak $\Delta_{3D} \to 0$ za 3D odsek | [i0_medium_challenge.cpp](../sim/i0_medium_challenge.cpp) |
| **I0-3** | Slabo spregnuti RG tok (QED/QCD/GR) briše UV cepanje brzina | GR: $8.5\times 10^{-2}$; QED: $7.5\times 10^{-2}$; QCD: $6.1\times 10^{-4}$; prolazi tek za $\gamma_{\text{LV}} \ge 0.894$ | GW170817 $< 4.1\times 10^{-16}$ | **OPOVRGNUTO za slabu spregu; prag $\gamma_{\text{LV}} \ge 0.894$** | Otkriće jake CFT faze sa $\gamma_{\text{LV}} \ge 0.9$ koja uključuje graviton | [i0_medium_challenge.cpp](../sim/i0_medium_challenge.cpp) |

---

## 7. Status i sledeći koraci (Faze I1 i I2)

- **Status Faze I0:** **Završena i sinhronizovana sa repozitorijumom (`Dosije v2.3`).** Sada imamo potpuno poštenu, kvantitativnu sliku i polazišnih aksioma i granica „prostora kao medijuma“.
- **Sledeći koraci (Milestone 2):**
  1. **Faza I1 (Teorija — UV–IR tenzija i povratak Aksiomu 1 & 2):** Ispitati UV-konačnu uzajamnu informaciju $I_{\text{SJ}}(A:B)$ i maseno polje ($m \neq 0$) na zakrivljenom kauzalnom skupu (napad na H1 tenziju), te ispitati topološke/dinamičke pobude same kauzalne mreže.
  2. **Faza I2 (Eksperiment — kompletiranje BMV nacrta):** Modelirati Štern–Gerlah magnetno razdvajanje, dijamagnetnu silu, NV-spin $T_2$ dekoherenciju i „Hampti–Dampti“ vernost rekombinacije za BMV dijamante iz Faze G2.
