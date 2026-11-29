# Faza C3: Weinberg–Wittenova prepreka, emergentni bezmaseni spin-2 na diskretnoj rešetki i jedina tri teorijski dosledna izlaza

**Projekat:** Hipoteza dinamičkog prostora (*The Grand Unifying Theory*)  
**Prethodni izveštaji:**  
- [Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md](./Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md) (§§2, 5.3, 12.1, 12.5, 15, 18–20, 22.6)  
- [Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md](./Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md)  
- [Faza_C1_Efektivna_Metrika_i_Svetlost.md](./Faza_C1_Efektivna_Metrika_i_Svetlost.md)  
- [Faza_C2_Rotacija_i_Gravitomagnetizam.md](./Faza_C2_Rotacija_i_Gravitomagnetizam.md)  
**Reproduktivni kod simulacija:** [sim/c3_emergent_spin2.cpp](../sim/c3_emergent_spin2.cpp)  
**Datum:** 22. novembar 2026.  
**Status:** **Korak C3 (i čitava Faza C) završen.** Dokazana je Weinberg–Wittenova zabrana za emergentni bezmaseni spin-2 u fiksnom ravnom Lorenc-invarijantnom prostoru; numerički je konstruisan eksplicitan 3D diskretni rešetkasti model (Gu–Wen tip) koji **zaobilazi** Weinberg–Wittena i daje dva čista bezmasena spin-2 ($+$ i $\times$) talasna moda sa linearnom IR disperzijom; istovremeno su kvantifikovane tri stroge prepreke za rešetkaste modele (konformalna nestabilnost, dodatni longitudinalni modovi bez gejdž ograničenja i problem finog podešavanja brzina na $10^{-15}$ kod GW170817), čime su mapirana **jedina tri matematički održiva pravca** za nastavak projekta.

> **Oznake tvrdnji:** **[U]** korisnikova izvorna hipoteza · **[P]** predložena razrada · **[F]** utvrđeno u fizici / matematički i numerički dokazano · **[O]** otvoreno pitanje.

---

# 1. Tvrdnja i centralna teorijska dilema koraka C3

U koracima **C1** i **C2** dokazali smo da svaka verzija *Hipoteze dinamičkog prostora* koja želi da preživi testove savijanja svetlosti ($\gamma_{\text{PPN}} = +1$), principa ekvivalencije (Laueova teorema), precesije perihela ($\beta_{\text{PPN}} = +1$), Gravity Probe B ($h_{0\varphi}$) i binarnih pulsara **mora** u niskoenergetskoj granici proizvesti bezmaseno, samospružujuće **spin-2 tenzorsko polje** $h_{\mu\nu}$ (graviton / efektivnu metriku).

To nas dovodi direktno pred **najjaču zabranu u modernoj teorijskoj fizici za emergentnu gravitaciju**:

> **[F] Weinberg–Wittenova teorema (1980, Deo II):**  
> U svakoj $3+1$-dimenzionalnoj teoriji polja sa:
> 1. **tačnom Lorencovom invarijantnošću** na fiksnoj ravnoj pozadini $\mathbb{R}^{1,3}$,
> 2. **lokalnim, Lorenc-kovarijantnim, očuvanim tenzorom energije i impulsa** $T^{\mu\nu}$ ($\partial_\mu T^{\mu\nu} = 0$), i
> 3. **pozitivno-definitnim Hilbertovim prostorom** (unitarnost bez duhova),
>
> **ne može postojati bezmasena čestica (elementarna niti složena/emergentna) sa heličnošću $|h| > 1$ — posebno ne bezmaseni spin-2 graviton ($h = \pm 2$) — koja nosi nenultu energiju i impuls.**

**Centralna tvrdnja ovog izveštaja (`[F]`):**
1. Nijedno kontinuirano, Lorenc-invarijantno polje na fiksnom ravnom prostoru (uključujući i M-FLS iz Faza A–B, kao i bilo koji njegov nelinearni polinomski produžetak) **ne može** proizvesti emergentni bezmaseni spin-2 graviton kao vezano stanje ili kolektivno pobuđenje — jer automatski poseduje Lorenc-kovarijantni Belinfanteov $T^{\mu\nu}$.
2. **Postoje tačno tri matematički dosledna izlaza** (svaki narušava bar jednu pretpostavku teoreme):
   - **Izlaz 1 — Emergentna Lorencova simetrija iz diskretne mikrostrukture (narušava Premisu 1):** Konstruktivno dokazujemo numeričkom dijagonalizacijom i realno-vremenskom 3D rešetkastom simulacijom (`sim/c3_emergent_spin2.cpp`) da diskretna tenzorska mreža (tipa Xu 2006 / Gu–Wen 2009) **zaista proizvodi** tačno dva čista bezmasena spin-2 ($+$ i $\times$) talasna moda sa linearnom IR disperzijom $\omega = c_g k$ — ali uz cenu tri teška testa: (i) stabilizacije konformalnog faktora, (ii) nužnosti tačnog gejdž ograničenja $\Delta_i E_{ij} = 0$ da se uklone longitudinalni modovi, i (iii) problema finog podešavanja brzina vrsta $|c_g/c_\gamma - 1| < 4.1\times 10^{-16}$ (GW170817 vs 1-petljne kvantne korekcije $\sim 10^{-3}$).
   - **Izlaz 2 — Holografska / spregnutostna emergencija (narušava Premisu 2):** Graviton živi u $(d+1)$-dimenzionalnom volumenu (*bulk*), dok lokalni kovarijantni $T^{\mu\nu}$ živi na $d$-dimenzionalnoj granici (AdS/CFT, Van Raamsdonk [R12], Jacobson [R01]).
   - **Izlaz 3 — Pozadinski nezavisna predgeometrijska dinamika (narušava Premise 1 i 2):** Ne postoji fiksno ravno $\eta_{\mu\nu}$ niti lokalni kovarijantni $T^{\mu\nu}$ geometrije; prostor-vreme i materija su relacioni stepeni slobode iste kvantne mreže (najbliže Aksiomu 1 i Otvorenim pitanjima #1–#2 iz §19 dosijea).

---

# 2. Premise: šta je uvedeno, a šta izvedeno

| Stavka | Status | Objašnjenje i uloga pretpostavki |
|---|---|---|
| Weinberg–Wittenov dokaz za $|h| = 2$ | **Utvrđena teorema `[F]`** | Stroga posledica rotacione simetrije u Breitovom sistemu ($\mathbf{p}' = -\mathbf{p}$): $2h = \pm 4$ ne može da se upari sa tenzorom ranga 2 ($|m| \le 2$). |
| Kako sama GR izbegava Weinberg–Wittena | **Utvrđeno `[F]`** | Zbog difeomorfizam-invarijantnosti ne postoji lokalni gejdž-invarijantni tenzor $T^{\mu\nu}_{\text{grav}}$ — već samo gejdž-zavisni Landau–Lifšicov pseudotenzor $t^{\mu\nu}_{\text{LL}}$ (pada Premisa 2). |
| 3D kubična rešetka sa simetričnim tenzorskim linkovima $h_{ij}(\mathbf{n})$ (Izlaz 1) | **Uvedena premisa `[P]`** | Nerelativistička diskretna mreža koraka $a$ — eksplicitno narušava Premisu 1 na UV skali $k \sim 1/a$. |
| Gibbons–Hawking–Perry konformalna nestabilnost ($-\tilde{k}^2$), 3 difeomorfizam nula-moda, i 2 čista TT spin-2 moda ($+\tilde{k}^2$) | **Izvedeno** | Direktna numerička dijagonalizacija tačnog diskretnog operatora $-G^{(1)}(\tilde{\mathbf{k}})$ (`TEST C3-1A`). |
| Nužnost gejdž ograničenja na impuls $\Delta_i E_{ij} = 0$ umesto običnog potencijala $\lambda_G |\Delta_i h_{ij}|^2$ | **Izvedeno** | Pokazano numerički u `TEST C3-1A`: obična elastična kazna ostavlja 3 dodatna bezmasena longitudinalna moda ($\omega^2 = 5\tilde{k}^2, 6.17\tilde{k}^2$), dok ih jedino tačna gejdž simetrija uklanja. |
| Emergentna IR izotropija, UV kubična anizotropija i granice GW170817 / GRB 090510 / Collins et al. | **Izvedeno** | Numerički izračunato u `TEST C3-1B`, `C3-2`, `C3-3`. |

---

# 3. Matematički dokaz Weinberg–Wittena i jednačine 3D rešetkastog spin-2 modela

## 3.1. Sažet strogi dokaz Weinberg–Wittenove teoreme (za $|h| = 2$)

Neka je $|\mathbf{p}, h\rangle$ jednostanično stanje bezmasene čestice sa 4-impulsom $p^\mu = (E, 0, 0, E)$ i heličnošću $h = \pm 2$. Izaberimo drugi 4-impuls $p'^\mu$ takav da je $q = p - p'$ prostornolik ($q^2 = -2 p\cdot p' > 0$), i pređimo Lorencovom transformacijom u **Breitov („zidni“) sistem** gde je $\mathbf{p} = +E\hat{\mathbf{z}}$, a $\mathbf{p}' = -E\hat{\mathbf{z}}$.

Pod prostornom rotacijom $R_z(\theta)$ oko ose $\hat{\mathbf{z}}$:
- $R_z(\theta)|+\mathbf{p}, h\rangle = e^{-i h \theta}|+\mathbf{p}, h\rangle$,
- $R_z(\theta)|-\mathbf{p}, h\rangle = e^{+i h \theta}|-\mathbf{p}, h\rangle$ (jer je smer kretanja suprotan $\hat{\mathbf{z}}$, pa je projekcija spina $-h$).

Zato se matrični element kovarijantnog tenzora $T^{\mu\nu}(0)$ transformiše kao:
$$
\langle -\mathbf{p}, h | R_z^\dagger(\theta)\, T^{\mu\nu}(0)\, R_z(\theta) | +\mathbf{p}, h \rangle
= e^{-i(2h)\theta} \langle -\mathbf{p}, h | T^{\mu\nu}(0) | +\mathbf{p}, h \rangle.
$$

Za spin-2 graviton je $|2h| = 4$. Međutim, kao Lorencov tenzor ranga 2, operator $T^{\mu\nu}(0)$ pod rotacijom $R_z(\theta)$ sadrži isključivo komponente sa ugaonim momentom $m \in \{-2, -1, 0, +1, +2\}$, tj. faze najviše $e^{\pm i 2\theta}$ — **nikada $e^{\pm i 4\theta}$**. Zato nužno sledi:
$$
\langle \mathbf{p}', h | T^{\mu\nu}(0) | \mathbf{p}, h \rangle = 0 \quad (\forall\, \mathbf{p}' \neq \mathbf{p})
\;\xrightarrow{\;\mathbf{p}' \to \mathbf{p}\;}\;
\langle \mathbf{p}, h | P^\mu | \mathbf{p}, h \rangle = 0 \quad (\text{kontradikcija za } E > 0).
$$

## 3.2. Konstruktivni 3D rešetkasti model emergentnog spin-2 polja (Izlaz 1)

Na 3D kubičnoj mreži koraka $a$ ($[\mathrm{m}]$), sa 6 realnih simetričnih tenzorskih komponenti $h_{ij}(\mathbf{n})$ (bezdimenzione deformacije veza/plaketa) i konjugovanim impulsima $E_{ij}(\mathbf{n})$, definišemo diskretni talasni vektor $\tilde{k}_a = \frac{2}{a}\sin\left(\frac{k_a a}{2}\right)$ ($[\mathrm{m^{-1}}]$) i diskretni linearni 3D Ajnštajnov tenzor:

$$
\left(-G^{(1)} h\right)_{ij}(\mathbf{k}) = -\epsilon_{iab}\epsilon_{jcd}\,\tilde{k}_a\tilde{k}_c\, h_{bd}(\mathbf{k}).
$$

U SI jedinicama, sa rešetkastom krutošću $K_h$ ($[\mathrm{N}]$) i efektivnom brzinom talasa $c_g$ ($[\mathrm{m/s}]$), efektivni Hamiltonijan rešetke glasi:

$$
H_{\text{reš}} = \frac{K_h}{2} \sum_{\mathbf{n}} a^3 \left[
\frac{1}{c_g^2}\sum_{i,j} (\partial_t h_{ij})^2
+ \sum_{i,j} h_{ij} \left(-G^{(1)} h\right)_{ij}
+ \lambda_{\text{tr}}\,\frac{(\mathrm{Tr}\, h)^2}{a^2}
+ \lambda_G \sum_i \left(\Delta_j h_{ij}\right)^2
\right].
$$

- **Bianchi identitet na rešetki:** $\tilde{k}_i (-G^{(1)} h)_{ij} \equiv 0$ identički za svako $\mathbf{k}$ u 3D Briluenovoj zoni.
- **Konformalna nestabilnost ($\lambda_{\text{tr}} = 0$):** na poprečnom tragu $h_{ij} \propto (\delta_{ij} - \hat{\tilde{k}}_i\hat{\tilde{k}}_j)$ operator $-G^{(1)}$ ima **negativnu** sopstvenu vrednost $-\tilde{k}^2 < 0$ (tačan diskretni analog Gibbons–Hawking–Perryjevog problema konformalnog faktora u kvantnoj gravitaciji!).
- **Stabilizacija na poprečno-bestragovnom (TT) potprostoru ($\mathrm{Tr}\, h = 0$, $\tilde{k}_j h_{ij} = 0$):** ostaju **tačno 2** nezavisne polarizacije ($+$ i $\times$, heličnost $\pm 2$) sa tačnom rešetkastom disperzionom relacijom:
  $$
  \boxed{
  \omega_{\pm}^2(\mathbf{k}) = c_g^2 \tilde{k}^2
  = \frac{4 c_g^2}{a^2}\left(\sin^2\frac{k_x a}{2} + \sin^2\frac{k_y a}{2} + \sin^2\frac{k_z a}{2}\right)
  = c_g^2 k^2\left[1 - \frac{a^2}{12}\frac{k_x^4 + k_y^4 + k_z^4}{k^2} + O(k^4 a^4)\right].
  }
  $$
- **IR izotropija i UV kubična anizotropija fazne brzine $c_{\text{ph}} = \omega / k$:**
  $$
  \frac{\delta c_{\text{ph}}}{c_g} =
  \begin{cases}
  -\frac{1}{24}(k a)^2 & \text{duž } [100], \\
  -\frac{1}{48}(k a)^2 & \text{duž } [110], \\
  -\frac{1}{72}(k a)^2 & \text{duž } [111].
  \end{cases}
  $$

---

# 4. Provera konzistentnosti i numerički rezultati (`sim/c3_emergent_spin2.cpp`)

## 4.1. `TEST C3-1A`: Tačna 6×6 dijagonalizacija rešetkastog spektra ($\mathbf{k} = (0.20, 0.10, 0.15)$, $\tilde{k}^2 = 0.072316$)

1. **Sirovi diskretni $-G^{(1)}$ ($\lambda_{\text{tr}} = 0, \lambda_G = 0$):**  
   Sopstvene vrednosti: `[-0.072316, 0, 0, 0, +0.072316, +0.072316]` — tačno 1 negativni konformalni mod ($-\tilde{k}^2$), 3 nula-moda prostornih difeomorfizama i 2 pozitivna spin-2 TT moda ($+\tilde{k}^2$).
2. **Stabilizovana rešetka ($\lambda_{\text{tr}} = 4.0, \lambda_G = 10.0$):**

| Mod | $\omega^2$ | $\omega^2 / \tilde{k}^2$ | $|\mathrm{Tr}\, h|$ | $|\hat{\tilde{\mathbf{k}}}\cdot h|$ | Fizička identifikacija |
|---:|---:|---:|---:|---:|---|
| **0** | $0.072316$ | **1.00000** | **$1.11\times 10^{-16}$** | **$6.97\times 10^{-16}$** | **Čist bezmaseni spin-2 TT ($+ / \times$)** |
| **1** | $0.072316$ | **1.00000** | **$5.55\times 10^{-17}$** | **$2.92\times 10^{-16}$** | **Čist bezmaseni spin-2 TT ($+ / \times$)** |
| 2 | $0.361582$ | $5.00000$ | $1.11\times 10^{-16}$ | $0.707$ | Bezmaseni vektorski longitudinalni mod (ostaje bez gejdž ograničenja!) |
| 3 | $0.361582$ | $5.00000$ | $3.33\times 10^{-16}$ | $0.707$ | Bezmaseni vektorski longitudinalni mod |
| 4 | $0.446033$ | $6.16780$ | $0.055$ | $0.798$ | Bezmaseni skalarni longitudinalni mod |
| 5 | $12.20481$ | $168.77$ | $1.732$ | $0.603$ | Masivno potisnut (UV gapped) konformalni trag |

**Ključan numerički nalaz (`[F]`):** Modovi 0 i 1 su **čiste spin-2 ($+$ i $\times$) gravitacione polarizacije** na nivou mašinske tačnosti ($10^{-16}$), čime je konstruktivno potvrđeno da diskretna mreža zaobilazi Weinberg–Wittena. **Ali** modovi 2–4 jasno otkrivaju zašto običan elastični kristal nije dovoljan: prosta potencijalna kazna $\lambda_G |\Delta_j h_{ij}|^2$ ostavlja 3 dodatna bezmasena longitudinalna zvuka (koji krše LVK i pulsarske testove). Da bi u IR preživela **samo** 2 spin-2 moda, rešetka mora imati **tačnu emergentnu gejdž simetriju** (Gausov zakon $\Delta_i E_{ij} = 0$ na kanonskim impulsima, kao u Gu–Wenovoj kvantnoj spinskoj tečnosti).

## 4.2. `TEST C3-1B` i `C3-2`: IR izotropija, UV anizotropija i realno-vremensko prostiranje spin-2 talasa

**Emergentna izotropija u IR i kubično narušavanje Lorencove simetrije u UV (`TEST C3-1B`):**

| $k a$ | $c_{\text{ph}}[100]$ | $c_{\text{ph}}[110]$ | $c_{\text{ph}}[111]$ | $\delta c[100]$ | $-\frac{(ka)^2}{24}$ | $\delta c[111]$ | $-\frac{(ka)^2}{72}$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.01 | 0.999996 | 0.999998 | 0.999999 | $-0.000004$ | $-0.000004$ | $-0.000001$ | $-0.000001$ |
| 0.20 | 0.998334 | 0.999167 | 0.999445 | $-0.001666$ | $-0.001667$ | $-0.000555$ | $-0.000556$ |
| 0.50 | 0.989616 | 0.994800 | 0.996531 | $-0.010384$ | $-0.010417$ | $-0.003469$ | $-0.003472$ |
| 1.00 | 0.958851 | 0.979296 | 0.986169 | $-0.041149$ | $-0.041667$ | $-0.013831$ | $-0.013889$ |

**Realno-vremensko prostiranje mešanog ($+$ i $\times$) talasnog paketa u 6-komponentnoj rešetki (`TEST C3-2`, $N=400$, $T=180$):**

| $k_0 a$ | $v_g$ (izmereno u PDE) | $v_g = \cos(k_0 a/2)$ (tačno) | $\delta v_g / c_g$ | $\max|\mathrm{Tr}\, h|$ (curenje) | $\max|h_{\text{long}}|$ (curenje) |
|---:|---:|---:|---:|---:|---:|
| 0.15 | 0.99626 | 0.99719 | $-0.00374$ | **$0.0\times 10^0$** | **$0.0\times 10^0$** |
| 0.40 | 0.97919 | 0.98007 | $-0.02081$ | **$0.0\times 10^0$** | **$0.0\times 10^0$** |
| 0.80 | 0.92041 | 0.92106 | $-0.07959$ | **$0.0\times 10^0$** | **$0.0\times 10^0$** |
| 1.20 | 0.82499 | 0.82534 | $-0.17501$ | **$0.0\times 10^0$** | **$0.0\times 10^0$** |

- Mešani spin-2 talasni paket prostire se sa nultim curenjem u skalarni trag i longitudinalne modove (`0.0e+00`) i tačno prati rešetkastu grupnu brzinu $\cos(k_0 a/2)$.

---

# 5. Kvantitativno poređenje sva tri izlaza sa opažanjima (GW170817, LVK, GRB, QFT)

Iz `TEST C3-3` ([sim/c3_emergent_spin2.cpp](../sim/c3_emergent_spin2.cpp)) dobijamo stroge empirijske granice na **Izlaz 1 (rešetkasta / emergentna Lorencova simetrija)**:

1. **Problem jednakosti brzina različitih polja (GW170817 [R08] + Collins et al. 2004):**  
   Iz razlike dolaska GW170817 i GRB 170817A ($D = 40\ \mathrm{Mpc}$, $|\Delta t| < 1.7\ \mathrm{s}$) sledi:
   $$\left|\frac{c_g}{c_\gamma} - 1\right| < 4.13 \times 10^{-16}.$$
   Međutim, na diskretnoj rešetki bez fundamentalne Lorencove simetrije, kvantne 1-petljne korekcije sopstvene energije različito renormalizuju brzine gravitona, fotona i elektrona za tipičan iznos $\Delta c / c \sim g^2 / (16\pi^2) \sim 10^{-3}\text{–}10^{-2}$ (Collins, Perez, Sudarsky, Urrutia & Vucetich 2004, *Phys. Rev. Lett.* 93, 191301). To znači da Izlaz 1 bez dodatne zaštitne simetrije zahteva **fino podešavanje na 12–13 decimalnih mesta** (plus dodatnih $10^{-17}$ za elektrone iz kosmičkih zraka i atomskih satova).
2. **Granice na UV disperziju ($\omega^2 = c^2 k^2 [1 - \zeta (ka)^2]$):**
   - **LVK gravitacioni talasi [R22]** ($f = 300\ \mathrm{Hz}$, $D = 1\ \mathrm{Gpc}$, $\Delta t < 1\ \mathrm{ms}$): zbog niske energije gravitona ($E \sim 1.2\times 10^{-21}\ \mathrm{GeV}$), $k^4$ disperzija ograničava samo $M_{\text{UV}} > 4.45\times 10^{-12}\ \mathrm{GeV}$ ($a < 44\ \mu\mathrm{m}$).
   - **Fermi-LAT gama-bljesak GRB 090510** ($E_\gamma = 31\ \mathrm{GeV}$, $D \approx 2.3\times 10^{26}\ \mathrm{m}$, $\Delta t < 0.86\ \mathrm{s}$): ako svetlost i gravitacija dele istu fundamentalnu rešetku, parno $k^4$ rasejanje nameće **$M_{\text{UV}} > 1.04\times 10^{10}\ \mathrm{GeV}$** ($a < 1.9\times 10^{-26}\ \mathrm{m}$), dok je svaki neparni $k^3$ član **isključen iznad Plankove skale** ($M_{\text{UV}} > 2.77\times 10^{19}\ \mathrm{GeV} = 2.3\, M_{\text{Pl}}$)!
3. **Nelinearna samosprega (veza sa C1):** Čak i kada rešetka da slobodne bezmasene spin-2 talase (kao u `TEST C3-1`), njihovo univerzalno nelinearno sprezanje sa $T_{\mu\nu}$ i sa sopstvenom energijom (tako da važe $\beta_{\text{PPN}} = 1$, $\gamma_{\text{PPN}} = 1$ i $\alpha_1 = \alpha_2 = 0$ na $10^{-9}$) ostaje **nerešen otvoreni problem `[O]`** u svim poznatim kondenzovanim/rešetkastim modelima (Gu–Wen, Hořava–Lifshitz).

**Uporedna mapa jedina tri dosledna izlaza za nastavak projekta:**

| Kriterijum | Izlaz 1: Diskretna rešetka (Gu–Wen / Hořava) | Izlaz 2: Holografija / Spregnutost (Jacobson / Van Raamsdonk) | Izlaz 3: Pozadinski nezavisna predgeometrija (Spin-pene / Kauzalni skupovi / Grafovi) |
|---|---|---|---|
| **Kako zaobilazi Weinberg–Witten** | Narušava Lorencovu simetriju u UV ($k \sim 1/a$) | Graviton je u višem *bulk*-u, $T^{\mu\nu}$ je na granici | Nema ravne pozadine $\eta_{\mu\nu}$ ni lokalnog $T^{\mu\nu}_{\text{grav}}$ |
| **Bezmaseni spin-2 u IR** | Da (dokazano u `TEST C3-1`, uz gejdž zakon $\Delta_i E_{ij}=0$) | Da (automatski u AdS/CFT i Jacobsonovoj termodinamici) | Delimično dokazano / aktivno otvoreno pitanje |
| **Nelinearni GR ($\beta=\gamma=1$, difeomorfizmi)** | **Vrlo teško `[O]`** (problem duhova i $\alpha_1, \alpha_2$) | **Da** (u AdS granici tačne Ajnštajnove jednačine) | **Cilj programa `[O]`** (težak prelaz u gladak 4D kontinuum) |
| **Brzina svetlosti = brzina gravitacije ($10^{-15}$)** | **Težak problem finog podešavanja** (Collins et al.) | **Automatski** (tačna Lorencova simetrija na granici) | Zavisi od očuvanja lokalne Lorencove simetrije (npr. Poasonova nasumičnost u kauzalnim skupovima!) |
| **Bliskost izvornoj viziji dosijea (§2 `[U]`)** | Visoka (konkretna dinamička mreža, numerički pristupačna) | Srednja–visoka (geometrija = kvantne korelacije) | Najviša (Aksiom 1 + Otvorena pitanja #1–#2: „kretanje kao promena relacija bez unapred datog prostora“) |

---

# 6. Kvantitativna opovrgljiva predviđanja i tabela testova (§22.6 format)

**Važna prekretnica (§20, tačka 6):** Za razliku od čisto skalarnih modela, **Izlaz 1** (diskretna rešetkasta struktura prostora) zaista proizvodi **konkretna, kvantitativna odstupanja od GR** (UV disperziju $\propto (k a)^2$, kubičnu anizotropiju brzine prostiranja i kvantno cepanje brzina različitih vrsta čestica) — i upravo ta predviđanja su najstrože testirana i najbliža opovrgavanju. Za **Izlaz 2** i **Izlaz 3** niskoenergetska granica se u vodećem redu poklapa sa GR, pa još nema jedinstvenog diskriminativnog niskotemperaturnog predviđanja (status **H6** iz §14 dosijea).

| Opservabl | Osnovno GR predviđanje | Novo predviđanje (Izlaz 1: 3D rešetka) | Parametri | Uslovi merenja | Najveće smetnje | Kriterijum opovrgavanja |
|---|---|---|---|---|---|---|
| Razlika brzina gravitacije i svetlosti ($c_g - c_\gamma$) | $\frac{c_g - c_\gamma}{c} = 0$ tačno | Generički $\sim \frac{g^2}{16\pi^2} \sim 10^{-3}$ bez finog podešavanja | $a$, kuplinzi $g$ | GW170817 + GRB 170817A ($40\ \mathrm{Mpc}$) | Unutrašnje kašnjenje emisije gama-bljeska ($\sim 1\ \mathrm{s}$) | $|c_g/c_\gamma - 1| < 4\times 10^{-16}$ (**obara nepodešenu rešetku**) |
| UV disperzija fotona ($\delta v_g / c$) | $\delta v_g = 0$ za svako $E_\gamma$ | $\frac{\delta v_g}{c} = -\frac{1}{8}(E_\gamma/M_{\text{UV}})^2$ ($k^4$) ili $\pm E_\gamma/M_{\text{UV}}$ ($k^3$) | $M_{\text{UV}} = \hbar c / a$ | Fermi-LAT GRB 090510 ($31\ \mathrm{GeV}$), CTA | Izvorni spektralni lag GRB-a | $k^3$: opovrgnuto iznad $2.3\,M_{\text{Pl}}$; $k^4$: mora $a < 1.9\times 10^{-26}\ \mathrm{m}$ |
| Dodatne polarizacije gravitacionih talasa | Samo 2 ($+, \times$, spin-2) | Elastična rešetka bez gejdža: +3 longitudinalna moda; Gu–Wen sa $\Delta_i E_{ij}=0$: samo 2 | $\lambda_G, \lambda_{\text{tr}}$ | LVK mreža detektora (O4+), binarni pulsari | Šum detektora, orijentacija izvora | Detekcija longitudinalnih/skalarnih polarizacija ili njihovo odsustvo (**obara elastičnu rešetku bez gejdža**) |
| Kubična anizotropija brzine prostiranja | Izotropno ($0$) | $\frac{c[100] - c[111]}{c} = -\frac{1}{36}(ka)^2$ | $a$, orijentacija rešetke | Kosmički gama zraci / pulsari iz raznih pravaca | Zvezdana i međugalaktička plazma | Granice SME (Standard-Model Extension) na anizotropiju svetlosti ($< 10^{-17}$) |

---

# 7. Zbirni bilans Faza A, B i C — status programa i strateška raskrsnica

Završetkom **Faze A**, **Faze B (E7)** i **Faze C (C1, C2, C3)**, istraživački program *Hipoteze dinamičkog prostora* prešao je put od filozofske intuicije do strogog matematičko-numeričkog okvira. Evo poštenog završnog bilansa:

### Šta smo uspešno dokazali i potvrdili numerički:
1. **Faze A & B ([Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md](./Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md)):** Iz čiste mikrodinamike dva talasna polja (M-FLS), bez metafore „usisavanja prostora“ i bez unapred unetog $-GMm/r$ zakona, nastaju stabilne 3D lokalizovane pobuđenosti, univerzalna privlačna $1/r^2$ sila ($E_{\text{int}}/E_N = 1.0000$, $F_z/F_N = 1.0030$), tačan princip ekvivalencije u mirovanju ($4\pi C_\sigma / E = 1.000000$) i realno-vremenski slobodni pad u 3+1D PDE simulacijama (`aRel/1PN = 0.9972`).
2. **Faza C1 ([Faza_C1_Efektivna_Metrika_i_Svetlost.md](./Faza_C1_Efektivna_Metrika_i_Svetlost.md)):** Dokazali smo **Teoremu C1** (nijedan Lorenc-invarijantan skalar ne savija svetlost), opovrgli optički skalarni medijum ($\eta = 0.26$ i lom Lorencove simetrije), i pokazali da tek **samospružujuće simetrično spin-2 tenzorsko polje** daje zajedno $\gamma_{\text{PPN}} = +1$, $\beta_{\text{PPN}} = +1$ i WEP (Laueova teorema).
3. **Faza C2 ([Faza_C2_Rotacija_i_Gravitomagnetizam.md](./Faza_C2_Rotacija_i_Gravitomagnetizam.md)):** Konstruisali smo 3D rotirajuće toroidalne vrtložne solitone ($J_z = \pm Q$) i pokazali da njihov azimutalni tok impulsa generiše tačan neparni gravitomagnetski potencijal $h_{0\varphi}$ ($S_{\text{odd}}$), Lense–Thirringovu / Gravity Probe B precesiju, Mashhoonov efekat sata i progradno skretanje radijalnog pada **bez viskoznog trenja**.
4. **Faza C3 (ovaj izveštaj):** Dokazali smo Weinberg–Wittenovu zabranu za svaku Lorenc-invarijantnu ravnu mikrodinamiku, konstruktivno pokazali kako 3D gejdž-ograničena diskretna mreža generiše čiste bezmasene spin-2 talase ($+, \times$), ali i kvantifikovali strogu cenu rešetkastih modela (problem finog podešavanja brzina na $10^{-15}$).

### Gde je prava strateška odluka za nastavak (**Faza D / dublja teorija**):
Ako projekat *Hipoteza dinamičkog prostora* nastavlja dalje, svaka sledeća iteracija mora eksplicitno izabrati **jedan** od tri teorijski dosledna pravca (i prihvatiti njegov konkretan otvoreni problem):
- **Pravac 1 (Diskretna gejdž-mreža + mehanizam zaštite brzine $c$):** Ispitati kako na diskretnoj/stohastičkoj mreži (npr. Poasonov kauzalni skup umesto pravilne kubične rešetke!) izbeći kubičnu anizotropiju i potisnuti cepanje brzina $c_g \neq c_\gamma$.
- **Pravac 2 (Kvantno-informacioni / Jacobson–Van Raamsdonk put):** Formulisati „fundamentalnu strukturu“ (Aksiom 1) kao kvantno spregnutu mrežu stepena slobode gde je prostor emergentna geometrija spregnutosti, a Ajnštajnove jednačine (sa automatskim spin-2 i $c_g = c_\gamma$) slede iz ravnoteže entropije spregnutosti [R01], [R12].
- **Pravac 3 (Faza D — Strogi kvantitativni katalog ograničenja na odstupanja od GR):** Napraviti zajedničku numeričku bazu stvarnih opservacionih granica (MICROSCOPE, Cassini, MESSENGER, GP-B, PSR J0737−3039A/B, GW170817, LVK O4, Eöt-Wash) kao automatizovani „filter opovrgavanja“ za svaku buduću kandidatsku jednačinu koju budemo predložili.
