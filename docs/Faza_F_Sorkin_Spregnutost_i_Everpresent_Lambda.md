# Faza F (Otvoreni problemi O1 i O2): Sorkinova prostorno-vremenska entropija spregnutosti na kauzalnom skupu i kosmološki test *Everpresent $\Lambda$*

**Projekat:** Hipoteza dinamičkog prostora (*The Grand Unifying Theory*)  
**Prethodni izveštaji:**  
- [Hipoteza_dinamickog_prostora_dosije_v2.md](./Hipoteza_dinamickog_prostora_dosije_v2.md) (§4, otvoreni problemi **O1** i **O2**)  
- [Faza_D_E_Spregnutost_Empirijski_Filter_i_Testovi.md](./Faza_D_E_Spregnutost_Empirijski_Filter_i_Testovi.md)  
- [Faza_E2_Kauzalna_Mreza_i_Lorencova_Simetrija.md](./Faza_E2_Kauzalna_Mreza_i_Lorencova_Simetrija.md)  
**Reproduktivni kod simulacija:** [sim/f1_sorkin_entanglement.cpp](../sim/f1_sorkin_entanglement.cpp) i [sim/f2_everpresent_lambda.cpp](../sim/f2_everpresent_lambda.cpp)  
**Datum:** 22. novembar 2026.  
**Status:** **Faza F1 (O1) i Faza F2 (O2) završene.** Numerički su spojeni **Izlaz 2** (kvantna spregnutost) i **Izlaz 3** (Lorenc-invarijantna Poasonova kauzalna mreža) kroz Sorkin–Johnstonov vakuum bez Košijevih preseka, pri čemu je razotkrivena nužnost kovarijantnog spektralnog UV odseka (bez njega nastaje zakon zapremine umesto zakona površine!); istovremeno je na ansamblu od preko 5000 stohastičkih FLRW svemira kvantitativno pokazano da osnovni *Everpresent $\Lambda$* modeli (Model 1 i Model 2) padaju na preciznom Planck CMB + BAO testu zbog prejakih fluktuacija u eri radijacije.

> **Oznake tvrdnji:** **[U]** korisnikova izvorna hipoteza · **[P]** predložena razrada · **[F]** utvrđeno u fizici / matematički i numerički dokazano · **[O]** otvoreno pitanje.

---

# 1. Tvrdnja i dva centralna problema Faze F

U Dosijeu v2.0 (§4) izdvojili smo dva najdublja otvorena teorijsko-kosmološka pitanja preostala nakon Faza A–E:

1. **Faza F1 (O1 — Spajanje Izlaza 2 i Izlaza 3):** U Fazi D1 izračunali smo kvantnu entropiju spregnutosti $S_{\text{EE}}$ na fiksnoj vremenskoj ravni $t = 0$ pravilne rešetke. Može li se kvantna entropija spregnutosti definisati **potpuno prostorno-vremenski i Lorenc-invarijantno**, isključivo iz matrice kauzalnih relacija $C_{xy}$ Poasonove mreže (Sorkin 2012; Sorkin & Yazdi 2018) — bez ijednog Košijevog preseka i bez koordinata?
2. **Faza F2 (O2 — Prvo makroskopsko kosmološko predviđanje Poasonove mreže):** Jedino poznato makroskopsko predviđanje Poasonove diskretne strukture prostor-vremena jeste **fluktuirajuća tamna energija (*Everpresent $\Lambda$*, Sorkin 1990/2004; Zwane–Afshordi–Sorkin 2018)** usled Poasonovih fluktuacija 4-zapremine $\Delta V_4 \sim \sqrt{V_4\,\ell_{\text{Pl}}^4}$. Može li takav stohastički svemir istovremeno reprodukovati današnje $\Omega_{\Lambda,0} \approx 0.685$ **i** preživeti Planck CMB granice rane tamne energije ($< 2\%$), akustični ugao $\theta_*$ ($0.03\%$) i Pantheon+/DESI BAO udaljenosti?

**Glavni kvantitativni ishodi Faze F (`[F]`):**
- **Ishod F1:** Iz čiste matrice kauzalnog poretka $C_{xy}$ na 1+1D Poasonovoj mreži ($N = 500$) konstruisan je Sorkin–Johnstonov (SJ) kvantni vakuum $W = \mathrm{Pos}(i\Delta)$ sa **tačnom Lorencovom invarijantnošću pod bustom $\beta = 0.60$ na nivou mašinske nule (`diff = 0.00e+00`)**. Međutim, numerički je potvrđeno i čuveno Sorkin–Yazdijevo otkriće (2018): **bez kovarijantnog spektralnog UV odseka**, entropija na kauzalnom skupu daje **zakon zapremine** ($S_{\text{raw}} \propto r^{1.85} \sim N_{\text{sub}}$), a ne zakon površine potreban za Jacobsonovo izvođenje Ajnštajnovih jednačina! Tek uvođenjem kovarijantnog spektralnog odseka ($\lambda_{\text{cut}} \propto \sqrt{N_{\text{sub}}}$) zakon zapremine kolabira u pod-zapreminsko logaritamsko skaliranje ($S_{\text{SY}} \approx 2.9\text{–}3.3$, sa lokalnim nagibom $c_{\text{eff}} \approx 1.09$ na $r/L \in [0.20, 0.28]$).
- **Ishod F2:** Analitički i na ansamblu od **> 5000 stohastičkih FLRW svemira** dokazano je da osnovni *Everpresent $\Lambda$* **Model 1** (nekorelisani Poasonovi koraci u $V_4$) i **Model 2** (korelisani Ornstein–Uhlenbeck u $\ln V_4$) **ne mogu** istovremeno objasniti današnje $\Omega_{\Lambda,0} \approx 0.685$ i proći Planck CMB + BAO (**$0.00\%$ zajedničkog prolaska**). Uzrok je egzaktan geometrijski odnos: u eri radijacije $3 H^2 \sqrt{V_4} = 0.600$ je **$2.16\times$ manje** nego u eri materije ($1.295$), pa svaka amplituda $\alpha_L$ dovoljno velika da danas proizvede $\Omega_{\Lambda,0} \sim 0.7$ nužno stvara katastrofalnu ranu tamnu energiju na rekombinaciji ($|\Omega_\Lambda(z_{\text{CMB}})| \sim 0.52$ naspram Planck granice $< 0.02$) i pomera $\theta_*$ za $\sim 9\%$ ($100\times$ iznad Planckove greške!).

---

# 2. Premise: šta je uvedeno, a šta izvedeno

| Stavka | Status | Objašnjenje |
|---|---|---|
| 1+1D Poasonov kauzalni skup ($N = 500$) i diskretni retardirani propagator $G_R = \frac{1}{2} C$ (Johnston 2009) | **Uvedena premisa `[P]`** | Egzaktna diskretna formulacija bezmasenog kvantnog polja bez koordinata i bez Košijevih preseka. |
| SJ vakuum $W = \frac{1}{2}\sqrt{\Delta^T\Delta} + \frac{i}{2}\Delta$ i tačna bust-invarijantnost $S_{\text{ST}}$ (`0.00e+00`) | **Izvedeno numerički (`F1`)** | Potvrđuje da se kvantna spregnutost može definisati potpuno Lorenc-invarijantno na diskretnoj mreži. |
| Sorkin–Yazdi zakon zapremine ($r^{1.85}$) bez odseka i nužnost kovarijantnog spektralnog UV odseka | **Izvedeno numerički (`F1`)** | Iskrena dijagnoza: sama diskretnost kauzalnog skupa *ne proizvodi automatski* zakon površine — potreban je dodatni kovarijantni UV mehanizam (`[O]`). |
| Unimodularna Poasonova hipoteza $\Lambda(t) = \alpha_L S(t)/V_4(t)$ (Model 1) i korelisani OU u $\ln V_4$ (Model 2) | **Uvedena premisa `[P]`** | Standardni ADGS (2004) i ZAS (2018) modeli fluktuirajuće tamne energije iz kauzalnog skupa. |
| Odnos $3 H^2 \sqrt{V_4} = 0.600$ (radijacija) vs $1.295$ (materija) i opovrgavanje Modela 1–2 Planckovim CMB podacima | **Izvedeno analitički i numerički (`F2`)** | Direktno objašnjava zašto se u savremenoj literaturi (Das–Nasar–Sorkin 2023) traže mehanizmi potiskivanja ranih fluktuacija u eri radijacije. |

---

# 3. Jednačine, simboli i SI/kosmološke jedinice

## 3.1. Sorkin–Johnstonov vakuum i prostorno-vremenska entropija (`sim/f1_sorkin_entanglement.cpp`)

Iz čiste matrice kauzalnog poretka $C_{xy} \in \{0, 1\}$ ($1$ ako $x \prec y$) i Pauli–Jordanovog komutatora $\Delta = \frac{1}{2}(C - C^T)$:

$$
W = \mathrm{Pos}(i\Delta) = R + \frac{i}{2}\Delta,
\qquad
R \equiv \frac{1}{2}\sqrt{\Delta^T \Delta} \ge 0.
$$

Za bilo koji ugnježdeni kauzalni pod-dijamant $\mathcal{O} \subset \mathcal{C}$ sa $N_{\mathcal{O}}$ događaja, generalisani problem sopstvenih vrednosti $R_{\mathcal{O}} v = \nu (i\Delta_{\mathcal{O}}) v$ svodi se na realnu simetričnu matricu $A = R_{\mathcal{O}}^{-1/2}\Delta_{\mathcal{O}}^T R_{\mathcal{O}}^{-1}\Delta_{\mathcal{O}} R_{\mathcal{O}}^{-1/2}$ sa parovima sopstvenih vrednosti $\mu_m = 1/\nu_m^2 \in (0, 4]$, pa je **tačna prostorno-vremenska entropija spregnutosti**:

$$
S_{\text{ST}}(\mathcal{O}) = \sum_{\nu_m > 1/2} \left[
\left(\nu_m + \frac{1}{2}\right)\ln\left(\nu_m + \frac{1}{2}\right)
- \left(\nu_m - \frac{1}{2}\right)\ln\left(\nu_m - \frac{1}{2}\right)
\right].
$$

Kovarijantni relacioni Sorkin–Yazdi UV odsek u 1+1D odbacuje sopstvene modove $i\Delta_{\mathcal{O}}$ ispod praga $\lambda_{\text{cut}}(\mathcal{O}) = \alpha_{\text{uv}}\sqrt{N_{\mathcal{O}}}$ (bez upotrebe koordinata, potpuno bust-invarijantno!).

## 3.2. *Everpresent $\Lambda$* i egzaktna 4-zapremina prošlog svetlosnog konusa (`sim/f2_everpresent_lambda.cpp`)

U ravnom FLRW svemiru (jedinice $c = 1$, $H_0 = 1$, $\Omega_{r,0} = 9.15\times 10^{-5}$, $\Omega_{m,0} = 0.315$):

$$
H^2(a) = \frac{\Omega_{r,0}}{a^4} + \frac{\Omega_{m,0}}{a^3} + \frac{\Lambda(t)}{3},
\qquad
V_4(t) = \frac{4\pi}{3}\int_0^t a(t')^3 \big[\eta(t) - \eta(t')\big]^3\, dt',
$$

gde je $\eta(t) = \int_0^t dt'/a(t')$ konformno vreme. U dubokoj eri radijacije i eri materije važe **tačne analitičke konstante**:

$$
\left.3 H^2\sqrt{V_4}\right|_{\text{rad}} = 3\sqrt{\frac{4\pi}{315}} = \mathbf{0.5992},
\qquad
\left.3 H^2\sqrt{V_4}\right|_{\text{mat}} = 3\sqrt{\frac{8\pi}{135}} = \mathbf{1.2946}.
$$

- **Model 1 (ADGS 2004 / ZAS 2018):** $S_k = S_{k-1} + \xi_k\sqrt{\Delta V_4}$ ($\xi_k \sim \mathcal{N}(0,1)$), $\Lambda(t) = \alpha_L S(t)/V_4(t)$, odakle je $\mathrm{rms}(\Omega_\Lambda) = \frac{\alpha_L}{3 H^2 \sqrt{V_4}}$.
- **Model 2 (ZAS 2018 korelisani OU u $\ln V_4$):** $X_k = e^{-\gamma_{\text{OU}}\Delta\ln V_4} X_{k-1} + \sqrt{1 - e^{-2\gamma_{\text{OU}}\Delta\ln V_4}}\,\xi_k$, $\Lambda(t) = \alpha_L X(t)/\sqrt{V_4(t)}$.

---

# 4. Numerički rezultati (`sim/f1_sorkin_entanglement.cpp` i `sim/f2_everpresent_lambda.cpp`)

## 4.1. Faza F1: Sorkin–Johnstonova prostorno-vremenska entropija (prosek 10 Poasonovih mreža, $N = 500$, $\alpha_{\text{uv}} = 0.12$)

| Pod-dijamant $r/L$ | $\langle N_{\text{sub}}\rangle$ | $S_{\text{raw}}$ (bez odseka) | $S_{\text{raw}}/N_{\text{sub}}$ | $\langle\text{modovi}\rangle$ (sa odsekom) | $S_{\text{SY}}$ (kovarijantni odsek) |
|---:|---:|---:|---:|---:|---:|
| 0.14 | 8.7 | 3.293 | 0.3785 | 4.6 | 2.048 |
| 0.20 | 19.3 | 7.410 | 0.3839 | 8.8 | 2.919 |
| 0.28 | 38.4 | 14.204 | 0.3699 | 13.6 | 3.042 |
| 0.38 | 70.1 | 23.282 | 0.3321 | 20.4 | 3.295 |
| 0.50 | 124.6 | 34.936 | 0.2804 | 27.6 | 3.108 |
| 0.68 | 228.9 | 46.305 | 0.2023 | 38.2 | 2.457 |
| 0.82 | 337.9 | 40.905 | 0.1211 | 47.2 | 1.747 |

- **Bez odseka ($r/L \le 0.50$):** $S_{\text{raw}}(r) \propto r^{\mathbf{1.849}}$ — jasan **zakon zapremine** ($S \propto N_{\text{sub}}$) sa Page-preokretom čistog stanja iznad $r/L \approx 0.68$.
- **Sa kovarijantnim odsekom ($\lambda_{\text{cut}} = 0.12\sqrt{N_{\text{sub}}}$):** broj modova skalira linearno sa $r$, a entropija pada sa $34.94$ na pod-zapreminski logaritamski plato $2.92\text{–}3.29$ (lokalni nagib $0.20\to 0.28$ daje $c_{\text{eff}} = \mathbf{1.09}$ naspram tačnog CFT $c = 1.00$; za potpuno simetričnu Page krivu $S(r)=S(1-r)$ isti fizički odsek mora se primeniti i na globalno $i\Delta_{\mathcal{C}}$).
- **Tačna Lorencova invarijantnost pod bustom $\beta = 0.60$ ($D = 2.0$):** $S_{\text{mir}} = 2.7764215833$ naspram $S_{\text{bust}} = 2.7764215833$ (**razlika = `0.00e+00`**).

## 4.2. Faza F2: Ansambl *Everpresent $\Lambda$* svemira naspram Planck CMB + BAO

Referentni Planck $\Lambda$CDM: $\Omega_{\Lambda,0} = 0.6849$, $100\theta_* = 1.0453$ (Planck opažanje: $1.0411 \pm 0.0003$).

**Model 1 (ADGS / ZAS, nekorelisani koraci u $V_4$, 500 svemira po $\alpha_L$):**

| $\alpha_L$ | Preživelo do $z=0$ | $\langle|\Omega_{\Lambda,0}|\rangle$ | $\Omega_{\Lambda,0} \in [0.60, 0.76]$ | $+$ CMB EDE $< 2\%$ | $+$ $\theta_* < 1\%$ | $+$ BAO $d_L < 2\%$ | $+$ Planck $0.1\%$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.02 | 100.0% | 0.028 | 0.0% | 0.0% | 0.0% | 0.0% | **0.00%** |
| 0.05 | 100.0% | 0.073 | 0.0% | 0.0% | 0.0% | 0.0% | **0.00%** |
| 0.10 | 99.4% | 0.148 | 0.0% | 0.0% | 0.0% | 0.0% | **0.00%** |
| 0.20 | 55.8% | 0.236 | 0.6% | 0.0% | 0.0% | 0.0% | **0.00%** |
| 0.35 | 14.2% | 0.000* | 0.0% | 0.0% | 0.0% | 0.0% | **0.00%** |

*(\*Za $\alpha_L \ge 0.35$ preživeli svemiri prolaze kroz ranu de Siter inflaciju koja razvlači $V_4 \to \infty$ i potiskuje $\Omega_{\Lambda,0} \to 0$, dok ostalih $86\%$ kolabira pre $z=0$.)*

**Detaljna dijagnostika Modela 1 na $\alpha_L = 0.20$ (2000 svemira):** kolabiralo $42.8\%$; među retkim svemirima koji dostignu $\Omega_{\Lambda,0}\in[0.60, 0.76]$, medijana rane tamne energije je **$|\Omega_\Lambda(z_{\text{CMB}})| = 0.516$** (granica $<0.020$), greška akustičnog ugla **$|\delta\theta_*/\theta_*| = 9.2\%$** (Planck $3\sigma < 0.09\%$), a RMS greška $d_L(z)$ je **$10.7\%$** (Pantheon+/DESI $< 1.5\%$). **Zajednički prolaz: $0 / 2000$ ($0.00\%$).**

**Model 2 (ZAS korelisani OU u $\ln V_4$, $\gamma_{\text{OU}} = 0.06$, 500 svemira po $\alpha_L$):**

| $\alpha_L$ | Preživelo do $z=0$ | $\langle|\Omega_{\Lambda,0}|\rangle$ | $\Omega_{\Lambda,0} \in [0.60, 0.76]$ | $+$ CMB EDE $< 2\%$ | $+$ $\theta_* < 1\%$ | $+$ BAO $d_L < 2\%$ | $+$ Planck $0.1\%$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.05 | 100.0% | 0.071 | 0.0% | 0.0% | 0.0% | 0.0% | **0.00%** |
| 0.15 | 99.8% | 0.211 | 1.0% | 0.0% | 0.0% | 0.0% | **0.00%** |
| 0.30 | 79.4% | 0.391 | **4.0%** | 0.0% | 0.0% | 0.0% | **0.00%** |
| 0.50 | 31.2% | 0.378 | 0.6% | 0.2% | 0.0% | 0.0% | **0.00%** |

---

# 5. Poređenje sa literaturom i teorijski zaključak za program

1. **U Fazi F1** direktno smo potvrdili ključan rezultat Sorkina i Yazdi (2018, *CQG* 35, 074004): spajanje kvantne spregnutosti (Izlaz 2) i Lorenc-invarijantne diskretne kauzalne mreže (Izlaz 3) **jeste matematički izvodljivo bez Košijevih preseka**, ali zahteva **kovarijantni spektralni UV odsek** da bi dalo zakon površine umesto zakona zapremine. Fizičko poreklo tog odseka ostaje jedno od najdubljih otvorenih pitanja u kauzalnoj kvantnoj gravitaciji `[O]`.
2. **U Fazi F2** direktno smo reprodukovali i kvantitativno potvrdili ključnu modernu kosmološku tenziju *Everpresent $\Lambda$* (Zwane–Afshordi–Sorkin 2018; Das–Nasar–Sorkin 2023): **nijedna naivna $\Lambda \propto 1/\sqrt{V_4}$ varijanta sa jednakom amplitudom u eri radijacije i eri materije ne preživljava Planck CMB ($\theta_*$ na $0.03\%$)**!
3. **Konkretan teorijski trag `[P/O]`:** U eri radijacije trag tenzora energije-impulsa i Ričijev skalar iščezavaju ($T^\mu{}_\mu = \rho - 3p = 0 \implies R = 0$), a uključuju se tek posle jednakosti materije i radijacije ($z < 3400$). Buduća varijanta *Everpresent $\Lambda$* u kojoj su fluktuacije potisnute u konformnoj eri radijacije (npr. spregnute sa $R$ ili ne-konformalnim brojem događaja materije) izbegla bi BBN/CMB katastrofu — a i dalje bi ostavila merljiv signal $w(z) \neq -1$ u kasnom svemiru testabilan pomoću **DESI BAO + supernovih**!

---

# 6. Tabela testova i kriterijuma opovrgavanja (§22.6 format)

| Opservabl | Osnovno $\Lambda$CDM / GR predviđanje | Predviđanje Faze F (Kauzalna mreža) | Parametri | Uslovi merenja | Najveće smetnje | Kriterijum opovrgavanja |
|---|---|---|---|---|---|---|
| Akustični ugao CMB ($100\theta_*$) i rana tamna energija | $100\theta_* = 1.0411$, $\Omega_\Lambda(z_{\text{CMB}}) \approx 10^{-9}$ | Model 1 & 2 sa $\Omega_{\Lambda,0}\sim 0.7$: $|\Omega_\Lambda(z_{\text{CMB}})| \sim 0.5$, $|\delta\theta_*/\theta_*| \sim 9\%$ | $\alpha_L, \gamma_{\text{OU}}$ | Planck CMB, SPT, ACT | Rejonizacija, sočivljenje CMB | **$0 / 2000$ prolaza** — osnovni Model 1 i Model 2 **već opovrgnuti Planckom** |
| Kasna kriva udaljenosti $d_L(z)$ i $w(z)$ ($z \in [0, 2.3]$) | $w(z) \equiv -1$ | Stohastičke oscilacije $w(z) \neq -1$ na Hablovoj skali (čak i za radijaciono-potisnuti model) | $\alpha_{\text{eff}}, \gamma_{\text{OU}}$ | DESI BAO, Pantheon+, Euclid, Rubin | Kalibracija supernovih, $H_0$ tenzija | Granice $|\delta d_L/d_L| < 1\%$ i $w(z) = -1 \pm 0.03$ opovrgavaju velike kasne fluktuacije |
| Skaliranje $S_{\text{ST}}(\mathcal{O})$ na 4D kauzalnom skupu | Zakon površine $S \propto \mathcal{A}$ (Jacobson) | Zakon zapremine bez odseka; zakon površine **samo** uz kovarijantni spektralni UV odsek | $\lambda_{\text{cut}}$ | Teorijsko-numerička provera (4D SJ vakuum) | Konačna veličina skupa $N$ | Nemogućnost izvođenja univerzalne konstante $\eta_{\text{UV}}$ u 4D obara spajanje Izlaza 2 i 3 |

---

# 7. Status programa posle Faze F

Sa **Fazom F** projekat je zaokružio čitav ciklus **A $\to$ B $\to$ C1–C3 $\to$ D $\to$ E1–E2 $\to$ F1–F2** sa **11 nezavisnih, reproduktivnih C++ numeričkih paketa**. Dve konkretne, još uvek potpuno otvorene istraživačke grane za eventualnu **Fazu G** su:
1. **G1 (Kosmološka revizija O2):** Konstruisati i numerički testirati **radijaciono-potisnuti / $T^\mu{}_\mu$-spregnuti** model fluktuirajuće tamne energije na istom Planck + DESI filteru (`sim/f2_everpresent_lambda.cpp`) da bi se proverilo da li može dati nenultu stopu prolaska i objasniti DESI naznake $w(z) \neq -1$.
2. **G2 (Realistična BMV dekoherencija — O3):** Proširiti [sim/e1_bmv_entanglement.cpp](../sim/e1_bmv_entanglement.cpp) realističnim kanalima dekoherencije (zaostali gas, termičko zračenje crnog tela, Kazimir–Polder faza) i nacrtati tačnu eksperimentalnu mapu izvodljivosti $(m, d, T_{\text{env}}, P_{\text{gas}})$ gde $W_{\text{BMV}} < 0$ preživljava.
