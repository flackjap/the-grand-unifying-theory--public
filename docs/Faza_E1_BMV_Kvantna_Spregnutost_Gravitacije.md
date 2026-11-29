# Faza E1: Gravitaciono indukovana kvantna spregnutost (BMV), granica klasično-stohastičke gravitacije i debata 2025–2026 (`[R15, R19–R21]`)

**Projekat:** Hipoteza dinamičkog prostora (*The Grand Unifying Theory*)  
**Prethodni izveštaji:**  
- [Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md](./Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md) (§15 #8, §16 `[R15, R19–R21]`, §18 Faza E, §20, §22.6)  
- [Faza_D_E_Spregnutost_Empirijski_Filter_i_Testovi.md](./Faza_D_E_Spregnutost_Empirijski_Filter_i_Testovi.md)  
**Reproduktivni kod simulacija:** [sim/e1_bmv_entanglement.cpp](../sim/e1_bmv_entanglement.cpp)  
**Datum:** 22. novembar 2026.  
**Status:** **Faza E1 završena.** Tačnom kvantnom simulacijom četiri mikroskopska modela posrednika (srednje polje, klasični LOCC/KTM Lindblad, potpuno kvantovani 3-telni bozonski posrednik dimenzije 96 i materijom posredovane petlje pod klasičnom gravitacijom) precizno je razgraničeno šta BMV eksperiment stvarno može da dokaže ili opovrgne.

> **Oznake tvrdnji:** **[U]** korisnikova izvorna hipoteza · **[P]** predložena razrada · **[F]** utvrđeno u fizici / matematički i numerički dokazano · **[O]** otvoreno pitanje.

---

# 1. Tvrdnja i centralno pitanje Faze E1

Nakon Faze D znamo da jedini istraženi kandidat koji prolazi svih 8 klasičnih opservacionih stubova GR jeste **emergentna geometrija iz kvantne spregnutosti (Izlaz 2)**. Međutim, to odmah otvara ključno ontološko i eksperimentalno pitanje:

> **Da li je fundamentalna struktura prostora (Aksiom 1) suštinski *kvantna* (sposobna za kvantnu superpoziciju geometrije), ili je efektivna metrika $g_{\mu\nu}$ samo *klasično* termodinamičko / srednje polje iznad kvantne materije?**

Test **BMV / Marletto–Vedral** (`[R15]`, Bose et al. 2017) predlaže dve mezoskopske mase $A$ i $B$ ($m = 10^{-14}\ \mathrm{kg}$) u prostornim superpozicijama $|+\rangle = \frac{1}{\sqrt{2}}(|L\rangle + |R\rangle)$ koje interaguju samo gravitaciono. Debata iz 2025–2026 (`[R19]` Aziz & Howl, *Nature* 2025; `[R20]` *PRD* okt. 2026; `[R21]` *PRD* nov. 2026) postavila je oštro pitanje da li i klasična gravitacija preko kvantne materije može stvoriti spregnutost.

**Glavni kvantitativni rezultat Faze E1 (`[F]`):**
1. **Model 1 — Semiklasična gravitacija srednjeg polja ($G_{\mu\nu} = 8\pi G\langle\hat{T}_{\mu\nu}\rangle$):** daje lokalni fazni pomeraj pojedinačnog interferometra ($0.2825\ \mathrm{rad}$), ali **strogo nultu spregnutost** ($S(\rho_A) \equiv 0$, $\mathcal{C} \equiv 0$, $\mathcal{N} \equiv 0$).
2. **Model 2 — Klasična merenje-i-povratna-sprega gravitacija (Kafri–Taylor–Milburn 2014 / Oppenheim CQ-gravitacija):** numeričko rešavanje tačne 4×4 Lindbladove jednačine otkriva **oštar fazni prelaz** na tačnoj LOCC granici $\Gamma_{\text{crit}} = 2\chi$: za svaku klasičnu stohastičku gravitaciju ($\Gamma \ge 2\chi$) spregnutost je **identički nula** ($\mathcal{C}_{\max} \equiv 0$), uz **neizbežnu minimalnu dekoherenciju** pojedinačne čestice ($V_A(t) \le e^{-2\chi t}$) koja se može opovrgnuti čak i pre dostizanja pune Bellove spregnutosti!
3. **Model 3 — Lokalno kvantovano gravitaciono polje ($\mathcal{H}_A \otimes \mathcal{H}_B \otimes \mathcal{H}_{\text{polje}}$):** tačna unitarna 3-telna evolucija pokazuje kako samo polje na pola perioda ulazi u makroskopsku „mačju“ superpoziciju spregnutu sa masama ($S(\rho_{\text{polje}}) = 0.758$, $\langle n\rangle = 0.500$), a zatim se čisto raspliće ($S(\rho_{\text{polje}}) = 0.00000$) ostavljajući **maksimalnu Bellovu spregnutost** između $A$ i $B$ ($\mathcal{C}_{AB} = 1.00000$, $S(\rho_A) = \ln 2$, svedok $W_{\text{BMV}} = -1.00000$).
4. **Model 4 — Revizija debate 2025–2026 (`[R19]` vs `[R20–R21]`):** Za realno lokalizovane mezoskopske dijamantske sfere ($m = 10^{-14}\ \mathrm{kg}$, $d = 200\ \mu\mathrm{m}$, $\tau = 2.5\ \mathrm{s}$), sve petlje masivne materije su eksponencijalno potisnute ($e^{-10^9} \equiv 0$), a mešana petlja bezmasenih fotona + klasična gravitacija je potisnuta za **39 redova veličine** ($\sim 2.1\times 10^{-40}\ \mathrm{rad}$ naspram BMV signala $0.791\ \mathrm{rad}$). Time je kvantitativno potkrepljen nalaz `[R21]`.

---

# 2. Premise: šta je uvedeno, a šta izvedeno

| Stavka | Status | Objašnjenje |
|---|---|---|
| Geometrija Bose et al. (2017): $m = 10^{-14}\ \mathrm{kg}$, $D = 450\ \mu\mathrm{m}$, $\Delta x = 250\ \mu\mathrm{m}$, $d_{\min} = 200\ \mu\mathrm{m}$, $\tau = 2.5\ \mathrm{s}$ | **Uvedena eksperimentalna postavka** | Standardna referentna konfiguracija u literaturi `[R15]`. |
| LOCC teorema (lokalne operacije + klasična komunikacija ne mogu stvoriti spregnutost) | **Utvrđena teorema `[F]`** | Matematička osnova razdvajanja Modela 1–2 od Modela 3. |
| Oštar prelaz $\Gamma_{\text{crit}} = 2\chi$ u Lindbladovoj jednačini za KTM gravitaciju | **Izvedeno numerički (`TEST E1-2`)** | Tačna 4×4 evolucija potvrđuje $\mathcal{C}_{\max} = 0.0062$ pri $\Gamma/\chi = 1.9$ i $\mathcal{C}_{\max} = 0.0000$ pri $\Gamma/\chi \ge 2.0$. |
| Prolazna spregnutost samog kvantnog polja ($S_{\text{polje}} = 0.758 \to 0$) i čista Bellova spregnutost masa | **Izvedeno numerički (`TEST E1-3`)** | Potvrđuje lokalni mehanizam bez „dejstva na daljinu“. |
| Potiskivanje materijom posredovane spregnutosti pod klasičnom gravitacijom za 39+ redova veličine | **Izvedeno (`TEST E1-4`)** | Važi pod uslovom realne lokalizacije i konačnog trajanja $\tau$ (`[R21]`); ne negira da ne-lokalna idealizovana QFT formulacija može formalno proizvesti spregnutost (`[R19, R20]`). |

---

# 3. Jednačine, simboli i SI jedinice

Za četiri grane rastojanja $d_{RL} = D - \Delta x$, $d_{LL} = d_{RR} = D$, $d_{LR} = D + \Delta x$, čista spregnuta faza i efektivna stopa kuplovanja $\chi$ ($[\mathrm{rad/s}]$) iznose:

$$
\Delta\Phi_{\text{ent}} = \frac{G m^2 \tau}{\hbar}\left(\frac{1}{D-\Delta x} + \frac{1}{D+\Delta x} - \frac{2}{D}\right),
\qquad
\chi \equiv \frac{\Delta\Phi_{\text{ent}}}{4\tau}.
$$

Za $m = 10^{-14}\ \mathrm{kg}$, $D = 450\ \mu\mathrm{m}$, $\Delta x = 250\ \mu\mathrm{m}$, $\tau = 2.5\ \mathrm{s}$: $\phi_{RL} = 0.7911\ \mathrm{rad}$, $\Delta\Phi_{\text{ent}} = 0.3139\ \mathrm{rad}$, $\chi = 0.03139\ \mathrm{rad/s}$.

- **Model 2 (KTM Lindbladova jednačina za $\rho_{AB}$):**
  $$\frac{d\rho_{AB}}{dt} = -\frac{i}{\hbar}\left[-\hbar\chi\, Z_A Z_B,\, \rho_{AB}\right] + \frac{\Gamma}{2}\left(Z_A\rho_{AB}Z_A - \rho_{AB}\right) + \frac{\Gamma}{2}\left(Z_B\rho_{AB}Z_B - \rho_{AB}\right).$$
  Klasični LOCC uslov nulte spregnutosti glasi $\Gamma \ge \Gamma_{\text{crit}} = 2\chi$.
- **Model 3 (Potpuni 3-telni kvantovani posrednik):**
  $$\hat{H} = \hbar\Omega\,\hat{a}^\dagger\hat{a} + \hbar g\left(\hat{a} + \hat{a}^\dagger\right)\left(Z_A + Z_B\right),
  \qquad \chi_{\text{eff}} = \frac{2 g^2}{\Omega}.$$
- **Optimalni BMV svedok spregnutosti** (za svako separabilno stanje važi $W_{\text{BMV}} \ge 0$; $W_{\text{BMV}} < 0$ strogo dokazuje spregnutost):
  $$W_{\text{BMV}} \equiv 1 - \left|\langle Y_A Z_B\rangle + \langle Z_A Y_B\rangle\right|.$$

---

# 4. Numerički rezultati (`sim/e1_bmv_entanglement.cpp`)

## 4.1. `TEST E1-1` i `E1-2`: Srednje polje naspram klasične stohastičke gravitacije (KTM)

- **Model 1 (semiklasično srednje polje, $\tau = 2.5\ \mathrm{s}$):** lokalni fazni pomeraj $= 0.2825\ \mathrm{rad}$, ali $S(\rho_A) = \mathbf{0.00}$, konkurentnost $\mathcal{C} = \mathbf{0.00}$, negativnost $\mathcal{N} = \mathbf{0.00}$.
- **Model 2 (KTM Lindblad na $T_{\text{Bell}} = \pi/(4\chi) = 25.02\ \mathrm{s}$ i maksimum $\mathcal{C}_{\max}$ kroz celo vreme):**

| $\Gamma / \chi$ | Vidljivost $e^{-\Gamma T_{\text{Bell}}}$ | $\mathcal{C}(T_{\text{Bell}})$ | $\mathcal{N}(T_{\text{Bell}})$ | $W_{\text{BMV}}(T_{\text{Bell}})$ | $\mathcal{C}_{\max}$ (za svako $t$) | Režim |
|---:|---:|---:|---:|---:|---:|---|
| 0.00 | 1.0000 | **1.0000** | **0.5000** | **$-1.0000$** | 1.0000 | Čista kvantna gravitacija |
| 0.50 | 0.6752 | 0.4032 | 0.2016 | $-0.3505$ | 0.4656 | Kvantno + slab šum |
| 1.00 | 0.4559 | 0.0599 | 0.0299 | $+0.0881$ | 0.2054 | Kvantno (slaba spregnutost) |
| 1.90 | — | 0.0000 | 0.0000 | $> 0$ | 0.0062 | Tik ispod LOCC granice |
| **2.00** | **0.2079** | **0.0000** | **0.0000** | **$+0.5842$** | **0.0000** | **Klasični LOCC (KTM granica)** |
| 2.10 | — | 0.0000 | 0.0000 | $> 0$ | **0.0000** | **Klasični LOCC** |

## 4.2. `TEST E1-3`: Potpuna 3-telna kvantna evolucija ($\mathcal{H}_A \otimes \mathcal{H}_B \otimes \mathcal{H}_{\text{polje}}$, $\Omega = 1, g = 0.25, N_{\text{Fock}} = 28$)

| $t / T_{\text{osc}}$ | $\langle n_{\text{polje}}\rangle$ | $S(\rho_{\text{polje}})$ (spregnutost polja!) | $S(\rho_A)$ | Konkurentnost $\mathcal{C}_{AB}$ | Svedok $W_{\text{BMV}}$ |
|---:|---:|---:|---:|---:|---:|
| 0.000 | 0.0000 | 0.00000 | 0.00000 | 0.00000 | $+1.00000$ |
| 0.250 | 0.2500 | 0.54419 | 0.35594 | 0.03495 | $+0.77849$ |
| **0.500** | **0.5000** | **0.75781** | 0.59813 | 0.26411 | $+0.14224$ |
| 0.625 | 0.4268 | 0.70858 | 0.65856 | 0.42733 | **$-0.19586$** |
| 0.875 | 0.0732 | 0.25364 | 0.69298 | 0.86791 | **$-0.85843$** |
| **1.000** | **0.0000** | **0.00000** | **0.69315** ($=\ln 2$) | **1.00000** | **$-1.00000$** |

## 4.3. `TEST E1-4`: Revizija materijom posredovane spregnutosti pod klasičnom gravitacijom (`[R19–R21]`)

- Komptonov preklop sfera ($m = 10^{-14}\ \mathrm{kg}$): $\lambda_C = 3.52\times 10^{-29}\ \mathrm{m} \implies d/\lambda_C = 5.69\times 10^{24}$ ($e^{-5.7\times 10^{24}} \equiv 0$).
- Virtuelna $e^+e^-$ petlja: $\lambda_C(e^-) = 3.86\times 10^{-13}\ \mathrm{m} \implies 2d/\lambda_C = 1.04\times 10^9$ ($e^{-10^9} \equiv 0$).
- Bezmasena fotonska petlja + klasični gravitacioni vrh: kompaktnost $r_g/d = 3.71\times 10^{-38} \implies \Delta\Phi_{\text{meš}} \sim \alpha_{\text{EM}}(r_g/d)\Delta\Phi_{\text{BMV}} \approx \mathbf{2.14\times 10^{-40}\ \mathrm{rad}}$ (**39 redova veličine ispod BMV signala**).

---

# 5. Poređenje sa GR/QFT i empirijskim ograničenjima

- **Oppenheimova / KTM stohastička klasična gravitacija** već je snažno ograničena postojećim eksperimentima sa preciznim oscilatorima i hladnim atomima (Oppenheim et al. 2023; Donadi & Hossenfelder), jer obavezno $\Gamma \ge 2\chi$ predviđa zagrevanje i dekoherenciju.
- **Debata `[R19–R21]`** upozorava na metodološku opreznost: BMV eksperiment **ne dokazuje** kvantnost gravitacije „nezavisno od teorije“ za svaku zamislivu ne-lokalnu teoriju (`[R20]`), ali za lokalne kvantne sisteme konačnog trajanja (`[R21]`) efektivno isključuje sve klasične lokalne modele gravitacije (srednje polje i LOCC/KTM) kada se izmeri $W_{\text{BMV}} < 0$.

---

# 6. Tabela testova i kriterijuma opovrgavanja (§22.6 format)

| Opservabl | Klasično srednje polje / KTM | Kvantovani posrednik / spregnut prostor (Izlaz 2) | Parametri | Uslovi merenja | Najveće smetnje | Kriterijum opovrgavanja |
|---|---|---|---|---|---|---|
| BMV svedok $W_{\text{BMV}}$ i konkurentnost $\mathcal{C}_{AB}$ | $\mathcal{C}_{AB} = 0$, $W_{\text{BMV}} \ge 0$ | $\Delta\Phi_{\text{ent}} = 0.314\ \mathrm{rad}$ ($2.5\ \mathrm{s}$), $\mathcal{C} \to 1$, $W_{\text{BMV}} < 0$ | $m=10^{-14}\ \mathrm{kg}$, $D=450\ \mu\mathrm{m}$, $\Delta x=250\ \mu\mathrm{m}$ | Kriogeni UHV slobodni pad sa NV-spinovima | Kazimir–Polder ($2.3\%$), dekoherencija gasa, elektrostatika | Merenje $W_{\text{BMV}} < 0$ obara lokalnu klasičnu gravitaciju; odsustvo pri $V_A > 0.9$ obara kvantnu superpoziciju metrike |
| Jednočestična dekoherencija $\Gamma_{\text{dec}}$ | KTM zahteva $\Gamma \ge 2\chi = 0.0628\ \mathrm{s^{-1}}$ | Kvantna gravitacija dopušta $\Gamma \ll \chi$ | $\chi = 0.0314\ \mathrm{rad/s}$ | Pojedinačni mezoskopski interferometar | Termička emisija fotona, zaostali gas | Merenje koherencije sa $\Gamma < 2\chi$ obara KTM klasičnu gravitaciju čak i bez drugog tela |

---

# 7. Status i veza sa Fazom E2

Faza E1 precizno definiše **eksperimentalni** lakmus-test za kvantnu prirodu prostora. Preostaje poslednje duboko **teorijsko** pitanje iz Faze D: kako dobiti **lokalnu Lorencovu invarijantnost bez privilegovane kubične rešetke** u pre-geometrijskoj diskretnoj strukturi? Upravo to rešava **Faza E2** ([Faza_E2_Kauzalna_Mreza_i_Lorencova_Simetrija.md](./Faza_E2_Kauzalna_Mreza_i_Lorencova_Simetrija.md)).
