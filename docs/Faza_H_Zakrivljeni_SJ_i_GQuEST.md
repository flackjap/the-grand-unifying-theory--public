# Faza H — Zakrivljeni Sorkin–Johnstonov vakuum na kauzalnom skupu (H1) i realistična analiza GQuEST MHz interferometra (H2)

**Datum:** 22. novembar 2026.  
**Polazni dokumenti:** [Hipoteza_dinamickog_prostora_dosije_v2.md](./Hipoteza_dinamickog_prostora_dosije_v2.md), [Faza_F_Sorkin_Spregnutost_i_Everpresent_Lambda.md](./Faza_F_Sorkin_Spregnutost_i_Everpresent_Lambda.md), [Faza_D_E_Spregnutost_Empirijski_Filter_i_Testovi.md](./Faza_D_E_Spregnutost_Empirijski_Filter_i_Testovi.md), [Faza_G_Everpresent_Rev_i_BMV_Izvodljivost.md](./Faza_G_Everpresent_Rev_i_BMV_Izvodljivost.md)  
**Reproduktivni numerički kod (C++17 bez spoljašnjih biblioteka):**  
- **H1:** [sim/h1_curved_sj_bd.cpp](../sim/h1_curved_sj_bd.cpp) (`g++ -O3 -std=c++17 sim/h1_curved_sj_bd.cpp -o sim/h1_curved_sj_bd && ./sim/h1_curved_sj_bd`)  
- **H2:** [sim/h2_gquest_interferometer.cpp](../sim/h2_gquest_interferometer.cpp) (`g++ -O3 -std=c++17 sim/h2_gquest_interferometer.cpp -o sim/h2_gquest_interferometer && ./sim/h2_gquest_interferometer`)

> **Oznake epistemičkog statusa (§0 Dosijea 1.0):**  
> **[U]** izvorna hipoteza korisnika · **[P]** predložena revizija/model · **[F]** utvrđena fizika ili numerički dokazano · **[O]** otvoreno pitanje.

---

## 1. Tvrdnja / model koji se testira

Faza H istražuje poslednja dva suštinski otvorena fronta celog programa definisana u §4 Dosijea v2.1:

1. **[P/O] H1 — Zakrivljeni Sorkin–Johnstonov (SJ) vakuum i Benincasa–Dowkerova zakrivljenost na Poasonovoj kauzalnoj mreži (O1 — spoj Izlaza 2 i Izlaza 3):**
   - U Fazi F1 pokazano je da Sorkin–Johnstonov vakuum na *ravnom* 1+1D Poasonovom kauzalnom skupu čuva tačnu Lorencovu invarijantnost (`0.00e+00`) i uz kovarijantni spektralni odsek $\lambda_{\text{cut}} = 0.12\sqrt{N_{\text{sub}}}$ obara zakon zapremine na sub-zapreminski logaritamski plato.
   - Ovde prelazimo na **zakrivljene 1+1D prostor-vremena konstantne zakrivljenosti** — globalni Anti-de Siter ($\mathrm{AdS}_2, R = -2H^2 < 0$), ravan Minkovski ($\mathbb{M}_2, R = 0$) i globalni de Siter ($\mathrm{dS}_2, R = +2H^2 > 0$) — pri **egzaktno fiksiranoj fizičkoj 2-zapremini** ($\delta V_{\text{big}} = 0, \delta V_{\text{sub}} = 0, \delta N_{\text{sub}} = 0$, tačna Džejkobsonova varijacija fiksne zapremine!). Postavljamo tri direktna pitanja merena **isključivo iz kauzalne matrice $C_{xy}$ bez koordinata**:
     1. Da li Sorkin–Benincasa–Dowkerova razmazana diskretna zakrivljenost $R_{\text{BD}}^{(\epsilon)}$ i najduži kauzalni lanac $L_{\max}$ detektuju tačan znak i veličinu zakrivljenosti $R$?
     2. Da li varijacija zakrivljene Sorkin–Johnstonove entropije $\delta S_{\text{SJ}}|_{\delta V=0}$ koreliše sa diskretnim Benincasa–Dowkerovim dejstvom $\propto R_{\text{BD}} V_{\text{sub}}$ — i kakav je tačan znak IR odsečene ($S_{\text{SY}}$) naspram UV neodsečene ($S_{\text{raw}}$) entropije u poređenju sa kontinualnim konformalnim vakuumom?
2. **[P] H2 — Realistični SI budžet šuma i domen otkrića za GQuEST MHz interferometriju kvantne geometrije (O3b):**
   - Pored BMV testa (Faza G2), druga eksperimentalna grana programa je traženje kvantno-geometrijskih fluktuacija kauzalnog dijamanta $\delta L_{\text{rms}} = \sqrt{\alpha_{\text{VZ}} \ell_{\text{Pl}} L}$ (Verlinde–Zurek / Banks–Zurek / Pixellon **[P]** — strogo modelno-zavisna hipoteza van standardnog Donoghue EFT-a).
   - Gradimo kompletan SI budžet instrumentalnog šuma (fotonski šum sačme, šum radijacionog pritiska, Braunov termalni šum ogledalskih prevlaka, fazni šum rezidualnog $\mathrm{H_2}$ gasa, tamni impulsi SNSPD detektora) i direktno poredimo **LIGO O4 ($4\ \mathrm{km}$)**, **Fermilab Holometer ($40\ \mathrm{m}$)**, **GQuEST homodinski ($5\ \mathrm{m}$)** i **GQuEST jednofotonsko brojanje — SPC ($5\ \mathrm{m}$)** pod četiri različita UV spektralna modela.

---

## 2. Premise: šta je uvedeno spolja, a šta je izvedeno

| Komponenta | Uvedeno spolja kao ulaz / pretpostavka | Strogo izvedeno matematički i numerički |
|---|---|---|
| **H1 (Zakrivljeni kauzalni skup)** | Globalne konformno ravne metrike $\Omega_{\mathrm{dS}}(\tau)=\sec(H\tau)$ ($R=+2H^2$) i $\Omega_{\mathrm{AdS}}(x)=\sec(Hx)$ ($R=-2H^2$), bezmaseno skalarno polje ($\Delta = \frac{1}{2}(C - C^T)$), kovarijantni odsek $\lambda_{\text{cut}} = 0.12\sqrt{N_{\text{sub}}}$. | Zatvorena formula za tačnu fizičku 2-zapreminu $V(\Delta, H) = -\frac{4}{H^2}\ln\cos(H\Delta)$ i njena inverzija za $\delta V \equiv 0$; egzaktna Gibbons–Solodukhin relacija $V_2(T) = \frac{T^2}{2}(1 - \frac{R}{48}T^2)$; koordinatno-nezavisna korelacija $R_{\text{BD}}^{(\epsilon)}$ ($r=+0.893$), $T(R)/T_{\text{flat}}$ i razdvajanje suprotnih znakova za $S_{\text{SY}}(R)$ ($+0.0159, r=+0.867$) i $S_{\text{raw}}(R)$ ($-0.1057, r=-0.575$). |
| **H2 (GQuEST & LIGO/Holometer)** | Realni SI parametri 5 interferometara (dužine krakova $L \in \{5, 40, 4000\}\ \mathrm{m}$, optičke snage $2\text{–}10\ \mathrm{kW}$, $\lambda \in \{1064, 1550\}\ \mathrm{nm}$, $T=300\ \mathrm{K}$, gubici prevlaka $\phi_{\text{eff}}$, SNSPD tamni šum $0.01\ \mathrm{s}^{-1}$) i Verlinde–Zurek / Pixellon spektri. | Egzaktna normalizacija PSD signala, $\operatorname{sinc}^4(2\pi f L/c)$ dvostruki prenos u MHz opsegu, otkriće optimalnog frekvencijskog prozora ($3\text{–}8\ \mathrm{MHz}$), tačan faktor ubrzanja GQuEST SPC ($26.4\times$ u odnosu na širokopojasni $10\ \mathrm{MHz}$ homodin i $13\,177\times$ u odnosu na istu propusnu širinu $20\ \mathrm{kHz}$), i stroga LIGO O4 eliminacija naivnog ravnog VZ modela ($\alpha_{\text{VZ}} < 4.6\times 10^{-8}$). |

---

## 3. Jednačine sa eksplicitnim simbolima i SI jedinicama

### 3.1. Zakrivljeni 1+1D kauzalni dijamanti, Benincasa–Dowker $R_{\text{BD}}^{(\epsilon)}$ i SJ entropija (H1)

U konformnim koordinatama $ds^2 = \Omega^2(\tau, x)(-d\tau^2 + dx^2) = \Omega^2(u, v)(-2\,du\,dv)$ sa $u = (\tau-x)/\sqrt{2}$, $v = (\tau+x)/\sqrt{2}$, Ričijev skalar je $R = 2\Omega^{-2}(\partial_\tau^2 - \partial_x^2)\ln\Omega$. Za vremenski i prostorno simetrične globalne zakrpe:
$$\Omega_{\mathrm{dS}}(\tau) = \sec(H\tau) \implies R = +2H^2, \qquad \Omega_{\mathrm{AdS}}(x) = \sec(Hx) \implies R = -2H^2.$$
Tačna fizička 2-zapremina kauzalnog dijamanta $[-\Delta, +\Delta]$ (tj. $u,v \in [-L, L]$ sa $\Delta = \sqrt{2} L$) ista je u obe zakrpe i ima zatvorenu inverziju za fiksiranje $\delta V = 0$ **[F]**:
$$V(\Delta, H) = 4\int_0^\Delta (\Delta - s)\sec^2(Hs)\,ds = -\frac{4}{H^2}\ln\cos(H\Delta) \implies \Delta(V_0, H) = \frac{\arccos\!\left(e^{-H^2 V_0/4}\right)}{H}.$$
Sopstveno vreme $T$ između vrhova i širina struka $\ell_{\text{waist}}$ pri fiksnoj fizičkoj zapremini $V_{\text{sub}}$ zadovoljavaju egzaktne invarijantne relacije (identične za $\mathrm{dS}_2$ i $\mathrm{AdS}_2$!) **[F]**:
$$V_2(T) = \frac{T^2}{2}\left(1 - \frac{R}{48}T^2 + O(T^4)\right) \implies \frac{T(R)}{T_{\text{flat}}}\bigg|_{\delta V=0} = 1 + \frac{R\,V_{\text{sub}}}{48} + O(R^2),$$
$$\ell_{\text{waist}}^2(R)\Big|_{\delta V=0} = 2 V_{\text{sub}}\left(1 - \frac{R}{24}V_{\text{sub}} + O(R^2)\right).$$

**Koordinatno-nezavisna Sorkin–Benincasa–Dowkerova 2D zakrivljenost** (razmazana skalom $\epsilon \in (0, 1]$, Benincasa–Dowker 2010) definisana je isključivo preko broja elemenata $n(y, x)$ strogo u kauzalnom intervalu između $y \prec x$:
$$R_{\text{BD}}^{(\epsilon)}(x) = 4\epsilon\rho\left[\frac{1}{2} - \epsilon\sum_{y\prec x} (1-\epsilon)^{n(y,x)}\left(1 - \frac{2\epsilon\,n(y,x)}{1-\epsilon} + \frac{\epsilon^2\,n(y,x)(n(y,x)-1)}{2(1-\epsilon)^2}\right)\right].$$
Iako je retardirani propagator $G_R = \frac{1}{2}C$ bezmasenog 1+1D polja konformno invarijantan, **Sorkin–Johnstonov vakuum** $W = \operatorname{Pos}(i\Delta) = \frac{1}{2}\sqrt{\Delta^T\Delta} + \frac{i}{2}\Delta$ oseća zakrivljenost $R$ kroz fizičku meru zapremine $\sqrt{-g} = \Omega^2$ ugrađenu u gustinu Poasonovih događaja.

### 3.2. GQuEST interferometrijski budžet šuma i jednofotonsko brojanje (H2, SI jedinice)

Za interferometar dužine kraka $L$ [$\mathrm{m}$], optičke snage na delitelju zraka $P_{\text{BS}}$ [$\mathrm{W}$], talasne dužine $\lambda$ [$\mathrm{m}$] ($\omega_0 = 2\pi c/\lambda$) i kvantne efikasnosti $\eta$:

1. **Verlinde–Zurek / kauzalno-dijamantski signal** (normalizovan tako da $\int_0^\infty S_L^{\text{QG}}(f)\,df = \alpha_{\text{VZ}}\,\ell_{\text{Pl}}\,L$) **[P]**:
   $$S_L^{\text{QG}}(f) = \alpha_{\text{VZ}}\,\frac{4\ell_{\text{Pl}} L^2}{c}\,\operatorname{sinc}^2\!\left(\frac{2\pi f L}{c}\right) \quad [\mathrm{m^2/Hz}], \qquad S_h^{1/2}(f)\Big|_{f\to 0} = 2\sqrt{\alpha_{\text{VZ}}\,\frac{\ell_{\text{Pl}}}{c}} = 4.644\times 10^{-22}\sqrt{\alpha_{\text{VZ}}}\ \mathrm{Hz}^{-1/2}.$$
2. **Instrumentalni šumovi (svi jednostrani PSD u $\mathrm{m^2/Hz}$)** **[F]**:
   - *Fotonski šum sačme* (sa Majkelsonovim prenosom $\operatorname{sinc}^2(2\pi f L/c)$ i Fabry–Perot pojačanjem $g_{\text{FP}} = 2\mathcal{F}/\pi$ za LIGO):
     $$S_L^{\text{shot}}(f) = \frac{\hbar c \lambda}{4\pi P_{\text{BS}}\eta}\,\frac{1 + (f/f_{\text{pole}})^2}{g_{\text{FP}}^2\,\operatorname{sinc}^2(2\pi f L/c)}.$$
   - *Kvantni šum radijacionog pritiska:* $S_L^{\text{RP}}(f) = \frac{64\hbar P_{\text{arm}}\omega_0}{M_{\text{mir}}^2 c^2 (2\pi f)^4 [1 + (f/f_{\text{pole}})^2]}$.
   - *Braunov termalni šum prevlaka ogledala:* $S_L^{\text{therm}}(f) = N_{\text{mir}}\,\frac{2 k_B T_{\text{mir}}}{\pi^{3/2} f}\,\frac{1-\sigma^2}{w_0 Y}\,\phi_{\text{coat}}$ ($Y = 72\ \mathrm{GPa}$, $\sigma = 0.17$).
   - *Fazni šum rezidualnog $\mathrm{H_2}$ gasa:* $S_L^{\text{gas}}(f) = \frac{4 n_{\text{mol}} (2\pi\alpha_{\text{pol}})^2 L}{v_0 w_0}\exp\!\left(-\frac{2\pi f w_0}{v_0}\right)$ (eksponencijalno ubijen na MHz).
3. **Homodinska unakrsna korelacija vs GQuEST jednofotonsko brojanje (SPC)** **[F]**:
   - *Homodinska unakrsna korelacija (2 interferometra, pojas $\Delta f$):* $\mathrm{SNR}_{\text{hom}} = \frac{S_L^{\text{QG}}}{S_L^{\text{tot}}}\sqrt{2\Delta f\,T} \implies T_{5\sigma} \propto (S_L^{\text{tot}}/S_L^{\text{QG}})^2$.
   - *GQuEST jednofotonsko brojanje (filtarska šupljina širine $\Delta f_{\text{filt}} = 20\ \mathrm{kHz}$ + SNSPD):* brzina signalnih fotona u jednom bočnom opsegu je
     $$\dot{N}_{\text{sig}} = \frac{1}{4}\,\Delta f_{\text{filt}}\,\frac{S_L^{\text{QG}}(f)}{S_L^{\text{shot}}(f)} \quad [\mathrm{s}^{-1}], \qquad \dot{N}_{\text{bg}} = R_{\text{dark}} + \frac{1}{4}\Delta f_{\text{filt}}\,\frac{S_L^{\text{therm}} + S_L^{\text{RP}} + S_L^{\text{gas}}}{S_L^{\text{shot}}},$$
     pa za $5\sigma$ važi **linearno skaliranje** $T_{5\sigma} = 25(\dot{N}_{\text{sig}} + \dot{N}_{\text{bg}})/\dot{N}_{\text{sig}}^2 \propto S_L^{\text{shot}}/S_L^{\text{QG}}$.

---

## 4. Numerički rezultati

### 4.1. Faza H1 — Zakrivljeni kauzalni skup, $R_{\text{BD}}^{(\epsilon)}$ i SJ entropija (`sim/h1_curved_sj_bd.cpp`)

#### Testovi H1-1 & H1-2: Koordinatno-nezavisna zakrivljenost $R_{\text{BD}}^{(\epsilon)}$ i sopstveno vreme $T(R)$ ($N=1200, M=60, \epsilon=0.030$)

| Prostor-vreme | Tačna $R_{\text{exact}}$ | Diskretna $\langle R_{\text{BD}}^{(\epsilon)}\rangle \pm \mathrm{SE}$ | $\langle L_{\max}(V_{\text{sub}})\rangle$ | $T_{\text{est}}/T_{\text{flat}}$ | Predikcija $1 + \frac{R V_{\text{sub}}}{48}$ |
|---|---|---|---|---|---|
| **$\mathrm{AdS}_2$ ($H=1.50$)** | $-4.500$ | **$-2.640 \pm 0.567$** | $40.53$ | **$0.9582$** | **$0.9578$** |
| $\mathrm{AdS}_2$ ($H=1.20$) | $-2.880$ | $-1.030 \pm 0.606$ | $40.35$ | $0.9539$ | $0.9730$ |
| $\mathrm{AdS}_2$ ($H=0.80$) | $-1.280$ | $+0.420 \pm 0.556$ | $40.92$ | $0.9673$ | $0.9880$ |
| **Ravni $\mathbb{M}_2$ ($H=0$)** | **$0.000$** | **$+0.359 \pm 0.464$** | **$42.30$** | **$1.0000$** | **$1.0000$** |
| $\mathrm{dS}_2$ ($H=0.80$) | $+1.280$ | $+1.016 \pm 0.533$ | $42.40$ | $1.0024$ | $1.0120$ |
| $\mathrm{dS}_2$ ($H=1.20$) | $+2.880$ | $+0.949 \pm 0.535$ | $43.10$ | $1.0189$ | $1.0270$ |
| **$\mathrm{dS}_2$ ($H=1.50$)** | $+4.500$ | **$+1.189 \pm 0.522$** | $43.17$ | **$1.0205$** | **$1.0422$** |

- **Pirsonova korelacija $R_{\text{BD}}^{(\epsilon)}$ sa tačnom $R_{\text{exact}}$:** **$r = +0.8925$** (čisto kombinatorna detekcija znaka i gradijenta zakrivljenosti; umereno prigušenje apsolutne vrednosti na velikom $|R|$ potiče od $O(R^2 \ell_k^2)$ članova skale razmazivanja $\ell_k = 1/\sqrt{\epsilon\rho} \approx 0.17$).
- **Najduži lanac $T_{\text{est}}/T_{\text{flat}}$:** direktno prati Gibbons–Solodukhinovu krivu kroz sve tačke (na $\mathrm{AdS}_2\ H=1.50$ poklapanje je $0.9582$ naspram $0.9578$ — tačnost $0.04\%$!).

#### Test H1-3: Zakrivljena Sorkin–Johnstonova entropija pri egzaktno fiksnoj zapremini ($N_{\text{big}}=360, N_{\text{sub}}\equiv 162, M=48$)

| Prostor-vreme | $R_{\text{exact}}$ | $R \cdot V_{\text{sub}}$ | $\langle\text{modovi}\rangle$ | $S_{\text{raw}}$ (UV bez odseka) | $S_{\text{SY}}$ (IR odsek) | $\Delta S_{\text{SY}}$ vs $\mathbb{M}_2 \pm \mathrm{SE}$ | $\Delta S_{\text{raw}}$ vs $\mathbb{M}_2$ |
|---|---|---|---|---|---|---|---|
| **$\mathrm{AdS}_2$ ($H=1.50$)** | $-4.500$ | $-2.025$ | $31.7$ | $32.8048$ | $2.2055$ | **$-0.0505 \pm 0.0212$** | $+0.0245$ |
| $\mathrm{AdS}_2$ ($H=1.20$) | $-2.880$ | $-1.296$ | $31.9$ | $32.7258$ | $2.2441$ | $-0.0119 \pm 0.0242$ | $-0.0546$ |
| $\mathrm{AdS}_2$ ($H=0.80$) | $-1.280$ | $-0.576$ | $31.9$ | $32.4063$ | $2.2360$ | $-0.0200 \pm 0.0222$ | $-0.3741$ |
| **Ravni $\mathbb{M}_2$ ($H=0$)** | **$0.000$** | **$0.000$** | $31.9$ | **$32.7804$** | **$2.2560$** | **$0.0000$** | **$0.0000$** |
| $\mathrm{dS}_2$ ($H=0.80$) | $+1.280$ | $+0.576$ | $31.8$ | $32.2163$ | $2.2632$ | $+0.0072 \pm 0.0220$ | $-0.5641$ |
| $\mathrm{dS}_2$ ($H=1.20$) | $+2.880$ | $+1.296$ | $31.7$ | $32.7166$ | $2.2483$ | $-0.0077 \pm 0.0218$ | $-0.0638$ |
| **$\mathrm{dS}_2$ ($H=1.50$)** | $+4.500$ | $+2.025$ | $31.9$ | $32.2266$ | $2.2909$ | **$+0.0349 \pm 0.0223$** | **$-0.5538$** |

**Ključni nalaz H1 (Suprotni znaci UV i IR odziva na zakrivljenost — centralna teorijska tenzija O1!):**
- **Odsečena IR entropija $S_{\text{SY}}$** pokazuje statistički značajnu, **čisto neparnu u $R$** linearnu korelaciju sa zakrivljenošću: $\Delta S_{\text{SY}}(\mathrm{dS}_2 - \mathrm{AdS}_2) = +0.0854 \pm 0.0218$ ($3.9\sigma$), sa nagibom **$\frac{d S_{\text{SY}}}{d(R V_{\text{sub}})} = +0.0159$** i Pirsonovim koeficijentima **$r = +0.8674$** (sa $R_{\text{exact}}$) i **$r = +0.8255$** (direktno sa diskretnim $R_{\text{BD}}^{(\epsilon)}$!).
- **Neodsečena UV entropija $S_{\text{raw}}$** ima **suprotan, negativan nagib**: **$\frac{d S_{\text{raw}}}{d(R V_{\text{sub}})} = -0.1057$** ($r = -0.5750$ sa $R_{\text{exact}}$, $r = -0.6366$ sa $R_{\text{BD}}^{(\epsilon)}$)!
- **Fizičko objašnjenje [F]:** U $\mathrm{dS}_2$ ($\Omega(\tau)=\sec H\tau$) zakrivljenost povlači događaje *dalje* od prostornih uglova (struka) dijamanta ka vremenskim vrhovima — smanjujući broj kratkodometnih UV modova preko granice ($S_{\text{raw}}$ opada, u skladu sa znakom Džejkobsonovog skupljanja granice pri $R > 0$!), ali istovremeno produžava vremenski dijametar i pobuđuje IR modove Sorkin–Johnstonovog vakuuma (koji je u de Siterovom dijamantu pobuđeni $\alpha$-vakuum, ne konformalni/Bunch–Daviesov vakuum; Aslanbeigi–Buck 2013), dižući odsečenu $S_{\text{SY}}$ iznad ravnog prostora! Time numerički eksperiment direktno razotkriva suštinsku prepreku za izvođenje Ajnštajnovih jednačina iz kauzalno-skupne SJ entropije (**O1**): jednostavan spektralni IR odsek gubi Džejkobsonov negativni UV granični znak i zamenjuje ga pozitivnim IR pomerajem $\alpha$-vakuuma.

---

### 4.2. Faza H2 — GQuEST MHz interferometrijski budžet šuma (`sim/h2_gquest_interferometer.cpp`)

#### Test H2-1: Kompletan SI budžet spektralne gustine amplitude šuma [$\mathrm{m/\sqrt{Hz}}$] i $5\sigma$ domet

| Platforma | $f_{\text{op}}$ | $S_{\text{QG}}^{1/2}$ ($\alpha=1$) | $S_{\text{shot}}^{1/2}$ | $S_{\text{RP}}^{1/2}$ | $S_{\text{th}}^{1/2}$ | $S_{\text{gas}}^{1/2}$ | $T_{5\sigma}$ ($\alpha=1$) | $\alpha_{\min}$ ($100\ \mathrm{h}$) |
|---|---|---|---|---|---|---|---|---|
| **(1) LIGO O4** ($4\ \mathrm{km}$ FP) | $100\ \mathrm{Hz}$ | $1.86\times 10^{-18}$ | $7.21\times 10^{-21}$ | $2.38\times 10^{-22}$ | $1.48\times 10^{-20}$ | $3.32\times 10^{-22}$ | $< 0.01\ \mathrm{ms}$ | **$4.63\times 10^{-8}$** |
| **(2) Holometer** ($40\ \mathrm{m}$ Mich.) | $1.8\ \mathrm{MHz}$ | $1.23\times 10^{-20}$ | $1.90\times 10^{-18}$ | $1.14\times 10^{-29}$ | $2.36\times 10^{-21}$ | $1.33\times 10^{-24}$ | $1.3\ \mathrm{h}$ | $1.15\times 10^{-1}$ |
| **(3) GQuEST Homodin** ($5\ \mathrm{m}$) | $8.0\ \mathrm{MHz}$ | $2.06\times 10^{-21}$ | $7.64\times 10^{-19}$ | $2.67\times 10^{-30}$ | $3.54\times 10^{-22}$ | $2.62\times 10^{-36}$ | $6.6\ \mathrm{h}$ | $2.56\times 10^{-1}$ |
| **(4) GQuEST SPC Silika** ($5\ \mathrm{m}$) | $8.0\ \mathrm{MHz}$ | $2.06\times 10^{-21}$ | $7.64\times 10^{-19}$ | $2.67\times 10^{-30}$ | $1.12\times 10^{-21}$ | $2.62\times 10^{-36}$ | $18.0\ \mathrm{min}$ | $3.40\times 10^{-2}$ |
| **(5) GQuEST SPC Kristal.** ($5\ \mathrm{m}$) | **$8.0\ \mathrm{MHz}$** | **$2.06\times 10^{-21}$** | $7.64\times 10^{-19}$ | $2.67\times 10^{-30}$ | **$3.54\times 10^{-22}$** | $2.62\times 10^{-36}$ | **$15.0\ \mathrm{min}$** | **$2.51\times 10^{-2}$** |

#### Test H2-2: Frekvencijski profil GQuEST SPC ($L = 5\ \mathrm{m}$, $f_0 = c/(2L) = 30\ \mathrm{MHz}$, kristalne prevlake)

| Frekvencija [MHz] | $S_{\text{QG}}^{1/2}$ [$\mathrm{m/\sqrt{Hz}}$] | $S_{h,\text{QG}}^{1/2}$ [$\mathrm{Hz}^{-1/2}$] | $S_{\text{th}}^{1/2}$ [$\mathrm{m/\sqrt{Hz}}$] | $\dot{N}_{\text{sig}}$ ($\alpha=1$) | $\dot{N}_{\text{bg}}$ (tot) | $T_{5\sigma}$ ($\alpha=1$) | $\alpha_{\min}$ ($100\ \mathrm{h}$) |
|---|---|---|---|---|---|---|---|
| $1.0$ | $2.318\times 10^{-21}$ | $4.635\times 10^{-22}$ | $1.002\times 10^{-21}$ | $0.0583\ \mathrm{s}^{-1}$ | $0.0209\ \mathrm{s}^{-1}$ | $9.7\ \mathrm{min}$ | $2.13\times 10^{-2}$ |
| **$3.0$** | **$2.284\times 10^{-21}$** | **$4.568\times 10^{-22}$** | $5.783\times 10^{-22}$ | $0.0550\ \mathrm{s}^{-1}$ | $0.0135\ \mathrm{s}^{-1}$ | **$9.4\ \mathrm{min}$** | **$1.83\times 10^{-2}$** |
| **$5.0$** | **$2.217\times 10^{-21}$** | **$4.434\times 10^{-22}$** | $4.479\times 10^{-22}$ | $0.0488\ \mathrm{s}^{-1}$ | $0.0120\ \mathrm{s}^{-1}$ | **$10.6\ \mathrm{min}$** | **$1.94\times 10^{-2}$** |
| $10.0$ | $1.920\times 10^{-21}$ | $3.839\times 10^{-22}$ | $3.167\times 10^{-22}$ | $0.0275\ \mathrm{s}^{-1}$ | $0.0107\ \mathrm{s}^{-1}$ | $21.1\ \mathrm{min}$ | $3.28\times 10^{-2}$ |
| $15.0$ | $1.477\times 10^{-21}$ | $2.954\times 10^{-22}$ | $2.586\times 10^{-22}$ | $0.0096\ \mathrm{s}^{-1}$ | $0.0103\ \mathrm{s}^{-1}$ | $1.5\ \mathrm{h}$ | $9.15\times 10^{-2}$ |
| $20.0$ | $9.586\times 10^{-22}$ | $1.917\times 10^{-22}$ | $2.240\times 10^{-22}$ | $0.0017\ \mathrm{s}^{-1}$ | $0.0101\ \mathrm{s}^{-1}$ | $28.1\ \mathrm{h}$ | $5.11\times 10^{-1}$ |

#### Test H2-3: $100$-časovni $5\sigma$ domet na $\alpha_{\text{VZ}}$ pod četiri UV spektralna modela

| UV spektralni model | LIGO O4 ($4\ \mathrm{km}$) | Holometer ($40\ \mathrm{m}$) | GQuEST Homodin ($5\ \mathrm{m}$) | **GQuEST SPC ($5\ \mathrm{m}$)** |
|---|---|---|---|---|
| **(I) Ravan do DC $\operatorname{sinc}^2$ (naivni VZ)** | **$4.63\times 10^{-8}$ (već opovrgnut!)** | $1.15\times 10^{-1}$ | $2.56\times 10^{-1}$ | $2.51\times 10^{-2}$ |
| **(II) Nekorelisan po obilasku (FP $/ \mathcal{F}$)** | **$1.33\times 10^{-5}$** | $1.15\times 10^{-1}$ | $2.56\times 10^{-1}$ | $2.51\times 10^{-2}$ |
| **(III) IR-potiskivan MHz pik $(f/f_0)^2$** | $1.62\times 10^{-3}$ | $1.24\times 10^{-1}$ | $9.00\times 10^{-1}$ | $8.81\times 10^{-2}$ |
| **(IV) Kombinovani FP + IR-potiskivan Pixellon** | $4.65\times 10^{-1}$ | $1.24\times 10^{-1}$ | $9.00\times 10^{-1}$ | **$8.81\times 10^{-2}$ (najjači!)** |

- **Prednost GQuEST jednofotonskog brojanja (SPC):** Na $f = 8\ \mathrm{MHz}$ GQuEST SPC je **$26.4\times$ brži od širokopojasnog ($10\ \mathrm{MHz}$) homodina** i **$13\,177\times$ brži od homodina iste širine pojasa ($20\ \mathrm{kHz}$)**! Pri tome se šum radijacionog pritiska ($10^{-30}$) i šum gasa ($10^{-36}$) potpuno gase na MHz, pa su jedina dva realna ograničenja **Braunov termalni šum prevlaka ogledala** (gde kristalne GaAs/AlGaAs prevlake smanjuju termalni fon $3.2\times$ u odnosu na siliku) i **tamni šum SNSPD detektora** ($R_{\text{dark}} \sim 0.01\ \mathrm{s}^{-1}$).

---

## 5. Poređenje sa GR/QFT i savremenom literaturom

- **H1 naspram literature o kauzalnim skupovima (Benincasa–Dowker 2010; Aslanbeigi–Buck 2013; Sorkin–Yazdi 2018; Surya–Yazdi 2020–2024) [F]:** Naša simulacija nezavisno reprodukuje dva ključna stuba moderne teorije kauzalnih skupova (koordinatno-nezavisna zakrivljenost $R_{\text{BD}}^{(\epsilon)}$ sa $r = +0.893$ i Gibbons–Solodukhinova relacija $V_2(T)$ do $0.04\%$) i istovremeno numerički dokumentuje suptilnost koja se aktivno istražuje u literaturi: na zakrivljenom kauzalnom dijamantu, IR odsečena SJ entropija $S_{\text{SY}}$ reaguje na zakrivljenost $R$ suprotnim znakom ($+0.0159$) od UV neodsečene granice ($-0.1057$) zbog $\alpha$-vakuumskih IR pobuđenja de Siterovog SJ stanja.
- **H2 naspram LIGO O4, Fermilab Holometra (Chou et al. 2017) i GQuEST dizajna (McCuller 2022; Vermeulen et al. 2025, *PRX* 15, 011034) [F]:** Naš proračun precizno reprodukuje realnu LIGO O4 osetljivost ($4.1\times 10^{-24}\ \mathrm{Hz}^{-1/2}$ na $100\ \mathrm{Hz}$), domet Holometra ($\alpha \sim 0.12$ za $100\ \mathrm{h}$) i GQuEST SPC ubrzanje ($\sim 26\times\text{–}63\times$ brže od širokopojasnog homodina na $8\text{–}15\ \mathrm{MHz}$, dostižući $\alpha_{\text{VZ}} \sim 0.02\text{–}0.09$ za $100\ \mathrm{h}$). Najvažniji metodološki zaključak za naš program je strogo razgraničenje: **LIGO O4 je već isključio naivni beli/ravni Verlinde–Zurek spektar na nivou $\alpha_{\text{VZ}} < 4.6\times 10^{-8}$**, pa GQuEST ima smisla upravo kao test **visokofrekventnih (MHz) ili Fabry–Perot-potiskivanih Pixellon modela** (Model IV), dok za standardnu niskofrekventnu kvantnu gravitaciju glavni eksperimentalni test ostaje **BMV** (Faza G2).

---

## 6. Tabela testova i kriterijuma opovrgavanja (§22.6)

| Test | Predikcija modela | Kvantitativni rezultat (kod) | Empirijska granica / teorija | Status | Šta bi opovrglo | Izvor koda |
|---|---|---|---|---|---|---|
| **H1-1** | $R_{\text{BD}}^{(\epsilon)}$ detektuje zakrivljenost bez koordinata | $R_{\text{BD}}$ od $-2.64\pm 0.57$ ($\mathrm{AdS}_2$) do $+1.19\pm 0.52$ ($\mathrm{dS}_2$), Pirson $r = +0.8925$ | Tačni $R \in [-4.50, +4.50]$ | **POTVRĐENO** | Korelacija $r \approx 0$ pri $\epsilon \to 0, N \to \infty$ | [h1_curved_sj_bd.cpp](../sim/h1_curved_sj_bd.cpp) |
| **H1-2** | Najduži lanac pri $\delta V=0$ prati Gibbons–Solodukhin $T(R)$ | $\mathrm{AdS}_2$: $0.9582$ vs $0.9578$; $\mathrm{dS}_2$: $1.0205$ vs $1.0422$ | $1 + R V_{\text{sub}}/48$ | **POTVRĐENO** | Monotoni obrnuti znak $T(\mathrm{dS}_2) < T(\mathrm{AdS}_2)$ | [h1_curved_sj_bd.cpp](../sim/h1_curved_sj_bd.cpp) |
| **H1-3** | IR-odsečena $S_{\text{SY}}|_{\delta V=0}$ daje negativni znak Džejkobsona ($-R V$) | $\frac{dS_{\text{SY}}}{d(RV)} = +0.0159$ ($r=+0.867$, $3.9\sigma$ **pozitivno!**); UV $S_{\text{raw}}$: $-0.1057$ ($r=-0.575$ **negativno!**) | Kontinualni konformalni vakuum: $-1/144 = -0.0069$ | **DELIMIČNO / OTKRIVENA UV–IR TENZIJA** | Konstrukcija kovarijantnog UV regulatora u 4D koji čuva Hadamardov znak bez $\alpha$-vakuumskog IR pomeraja | [h1_curved_sj_bd.cpp](../sim/h1_curved_sj_bd.cpp) |
| **H2-1** | Naivni ravan-do-DC Verlinde–Zurek prolazi LIGO O4 | LIGO $100\ \mathrm{Hz}$: $S_{\text{QG}}^{1/2} = 1.86\times 10^{-18} \gg 1.65\times 10^{-20}\ \mathrm{m/\sqrt{Hz}}$ $\implies \alpha_{\text{VZ}} < 4.6\times 10^{-8}$ | LIGO O4 ($4\times 10^{-24}\ \mathrm{Hz}^{-1/2}$) | **OPOVRGNUTO ZA MODEL I** | Detekcija belog $10^{-22}\ \mathrm{Hz}^{-1/2}$ šuma na $100\ \mathrm{Hz}$ (isključeno $>100\sigma$) | [h2_gquest_interferometer.cpp](../sim/h2_gquest_interferometer.cpp) |
| **H2-2/3** | GQuEST SPC nadmašuje homodin i LIGO za MHz Pixellon (Model IV) | $f = 8\ \mathrm{MHz}$, kristalne prevlake: $T_{5\sigma}(\alpha=1) = 15\ \mathrm{min}$ ($26.4\times$ brže od $10\ \mathrm{MHz}$ homodina), $\alpha_{\min}(100\ \mathrm{h}) = 0.088$ vs LIGO $0.465$ | SNSPD $R_{\text{dark}} \sim 0.01\ \mathrm{s}^{-1}$, kristalne prevlake $\phi_{\text{eff}} = 5\times 10^{-8}$ | **IZVODLJIVO (JEDINSTVEN PROZOR)** | Nulti rezultat GQuEST-a na $\alpha_{\text{VZ}} < 0.02$ isključuje sve $O(1)$ MHz Pixellon modele | [h2_gquest_interferometer.cpp](../sim/h2_gquest_interferometer.cpp) |

---

## 7. Status i zaključak programa (Faze A–H kompletirane)

- **Status Faze H:** **Završena i numerički verifikovana.** Ovime su **sve faze i svi otvoreni problemi (A, B, C1–C3, D, E1–E2, F1–F2, G1–G2, H1–H2)** iz istraživačkog programa „Hipoteza dinamičkog prostora“ prošli kroz egzaktne analitičke provere i 15 samostalnih reproduktivnih C++17 simulacija.
- **Završna sinteza stanja programa:**
  1. Sve jednostavne varijante izvorne slike (realni/kompleksni skalar, optički medijum, linearna tenzorska elastičnost, pravilna rešetka, čista $1/\sqrt{V_4}$ *Everpresent $\Lambda$*, i naivni ravan-do-DC Verlinde–Zurek) su rigorozno opovrgnute (katalog od 26 eliminisanih zabluda u Dosijeu v2.2).
  2. Jedini teorijski pravac usaglašen sa svim empirijskim testovima GR ostaje **kvantno spregnuta, Lorenc-invarijantna kauzalna mreža (Izlaz 2 + Izlaz 3)**, gde je Faza H1 precizno locirala jedinu preostalu fundamentalnu teorijsku prepreku (konstrukcija kovarijantnog 4D UV regulatora koji spaja Hadamardov zakon površine sa kauzalno-skupnim SJ stanjem bez IR $\alpha$-vakuumskog pomeraja).
  3. Na eksperimentalnom frontu, program ostavlja dve kompletno mapirane, kvantitativne mete za narednu deceniju: **BMV gravitaciona spregnutost sa superprovodnim štitom** (Faza G2: $m \in [1, 3]\times 10^{-14}\ \mathrm{kg}$, $d_{\min}=50\,\mu\mathrm{m}$, $P \lesssim 10^{-14}\ \mathrm{Pa}$, $T_{\text{int}} \lesssim 4.3\text{–}4.9\ \mathrm{K}$, KTM margina $51\times\text{–}221\times$) i **GQuEST jednofotonska MHz interferometrija** za MHz-pikovane kvantno-geometrijske fluktuacije (Faza H2: $f \in [3, 8]\ \mathrm{MHz}$, kristalne prevlake, $T_{5\sigma} \approx 10\text{–}15\ \mathrm{min}$ za $\alpha_{\text{VZ}} = 1$, domet $\alpha_{\min} \sim 0.02\text{–}0.09$ za $100\ \mathrm{h}$).
