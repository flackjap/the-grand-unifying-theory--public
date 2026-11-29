# Faza C2: Rotirajući (vrtložni) solitoni, neparna komponenta polja $S_{\text{odd}}$ i gravitomagnetizam (frame-dragging bez viskoznog trenja)

**Projekat:** Hipoteza dinamičkog prostora (*The Grand Unifying Theory*)  
**Prethodni izveštaji:**  
- [Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md](./Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md) (§§1.5, 9, 10.4, 13.3–13.4, 17 #7–#9/#13, 19 #11, 20, 22.6)  
- [Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md](./Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md)  
- [Faza_C1_Efektivna_Metrika_i_Svetlost.md](./Faza_C1_Efektivna_Metrika_i_Svetlost.md)  
**Reproduktivni kod simulacija:** [sim/c2_rotation_fd.cpp](../sim/c2_rotation_fd.cpp)  
**Datum:** 22. novembar 2026.  
**Status:** **Korak C2 završen.** Numerički su konstruisane stabilne 3D rotirajuće (toroidalne vrtložne, $m_\varphi = \pm 1$) lokalizovane pobuđenosti sa tačno kvantovanim ugaonim momentom $J_z = m_\varphi Q$; dokazano je da je skalarno polje $\sigma$ potpuno slepo na smer rotacije ($\sigma_{\text{odd}} \equiv 0$), dok vremensko-prostorna komponenta $h_{0\varphi}$ tenzorskog (spin-2) polja daje čistu neparnu komponentu $S_{\text{odd}}(J)$, tačnu Gravity Probe B / Lense–Thirringovu precesiju, progradno skretanje radijalnog pada **bez viskoznog trenja** i Mashhoonov efekat sata.

> **Oznake tvrdnji:** **[U]** korisnikova izvorna hipoteza · **[P]** predložena razrada · **[F]** utvrđeno u fizici / matematički i numerički dokazano · **[O]** otvoreno pitanje.

---

# 1. Tvrdnja i istraživačko pitanje koraka C2

U §1.5 i §19 (#11) dosijea postavljena je izvorna hipoteza **[U]** i otvoreno pitanje **[O]**:
> *Može li organizovana rotacija ili fazna struktura materije stvoriti dodatnu usmerenu, neparnu komponentu polja $S_{\text{odd}}(\omega)$ u smeru rotacije — i kako se takvo „povlačenje“ razlikuje od klasičnog viskoznog vučenja fluida (§9.5, §17 #8)?*

U ovom izveštaju direktno testiramo ovu ideju u 3D osno-simetričnim PDE simulacijama:
1. **Rotirajuća „materija“ iz čiste fazne organizacije:** Umesto čvrstog rotirajućeg tela, uvodimo fazno namotavanje $\psi(\rho, z, \varphi, t) = f(\rho, z) e^{i(m_\varphi \varphi - \omega t)}$ ($m_\varphi = \pm 1$) u M-FLS mikrodinamici. Dobijamo tačne **3D toroidalne vrtložne solitone** sa ugaonim momentom $J_z = m_\varphi Q$ i nenultim azimutalnim tokom impulsa $\mathcal{P}_\varphi \neq 0$.
2. **Poređenje skalarnog polja $\sigma$ i tenzorske komponente $h_{0\varphi}$ (gravitomagnetizam):**
   - **[F]** Skalarno polje $\sigma$ iz Faza A–B ima strogo $\sigma_{\text{odd}} \equiv 0$: ono „vidi“ samo parnu promenu energije i spljoštenog kvadrupola $Q_2$, ali **ne može** da razlikuje smer rotacije ($+J$ vs $-J$).
   - **[F]** Tek sprega vremensko-prostorne komponente $h_{0i}$ spin-2 tenzora sa tokom impulsa $T_{0i} = -c_s \mathcal{P}_i$ generiše čisto neparni gravitomagnetski potencijal $\mathbf{A}_g = c_s \mathbf{h}_0 \simeq -\frac{2 G_{\text{eff}}}{c_s^2}\frac{\mathbf{J}\times\mathbf{r}}{r^3}$.
3. **Razrešenje zablude o „viskoznom vučenju“ (§9.5, §9.6, §17 #8):**  
   Gravitomagnetizam deluje kao **konzervativna Lorencova sila** $\mathbf{a}_{\text{GM}} = -\partial_t\mathbf{A}_g + \mathbf{v}\times\mathbf{B}_g$:
   - na **nepokretnu** probnu masu ($\mathbf{v} = 0$) pored ravnomerno rotirajućeg tela ($\dot{J}=0$) deluje **tačno nula** tangencijalne sile ($a_\varphi = 0$);
   - na probnu masu puštenu iz mirovanja u **radijalni pad** ($v_r < 0$), čim počne da pada, sila $\mathbf{v}\times\mathbf{B}_g$ je blago skreće u **progradnom** smeru ($\dot\varphi = \frac{2 G_{\text{eff}} J}{c_s^2 r^3}(1 - r/r_0)$) uz **nultu disipaciju energije** ($\mathbf{v}\cdot(\mathbf{v}\times\mathbf{B}_g) \equiv 0$);
   - na **žiroskop** daje dipolnu Lense–Thirringovu precesiju suprotnih znakova na polu ($+\frac{2GJ}{c^2 r^3}$) i ekvatoru ($-\frac{GJ}{c^2 r^3}$), sa polarnim prosekom $+\frac{GJ}{2c^2 r^3}$ (Gravity Probe B);
   - pri **ubrzavanju** rotora ($\dot{J} \neq 0$) javlja se tranzijentna gravitomagnetska Faradejeva indukcija $-\partial_t\mathbf{A}_g = +\frac{2G\dot{J}}{c^2 r^2}\hat{\boldsymbol{\varphi}}$ koja prestaje čim $\dot{J} = 0$.

---

# 2. Premise: šta je uvedeno, a šta izvedeno

| Stavka | Status | Objašnjenje i gde pretpostavke ubacuju rezultat |
|---|---|---|
| Fazna organizacija $\psi = f(\rho,z)e^{i(m_\varphi\varphi - \omega t)}$, $m_\varphi \in \mathbb{Z}$ | **Uvedena premisa** | Prirodni topološki sektor istog kompleksnog polja $\psi$ iz Faza A–B (ne uvodi se novo polje materije!). |
| Toroidalni profil, $J_z = m_\varphi Q$, oblatni kvadrupol $Q_2 < 0$, $4\pi K_\sigma C_\sigma = E$ i Laueova teorema | **Izvedeno** | Direktno iz rešavanja 2D nelinearnih PDE (`TEST C2-1`); $J_z/Q = \pm 1$ je stroga posledica Noetherove teoreme. |
| Odsustvo neparnog signala u skalarnom polju ($\sigma_{\text{odd}} \equiv 0$) | **Izvedeno** | Zbog $|\psi|^2 = f^2(\rho,z)$ nezavisnog od znaka $m_\varphi$, nijedan čisto skalarni model ne može dati frame-dragging. |
| Jednačina za $h_{0i}$: $\nabla^2 h_{0i} = +\frac{16\pi G_{\text{eff}}}{c_s^3}\mathcal{P}_i$ | **Uvedena premisa (iz C1 spin-2)** | Direktna posledica jednačine $\square\bar{h}_{\mu\nu} = -\frac{16\pi G_{\text{eff}}}{c_s^4}T_{\mu\nu}$ iz C1; postojanje spin-2 polja ostaje zadatak za korak **C3**. |
| Dipolni oblik $A_\varphi \propto r^{-2}$, $\Omega_{\text{LT}} \propto r^{-3}$ sa odnosom pol/ekvator $=-2$, GP-B prosek, radijalni pad bez disipacije i Mashhoonov efekat sata | **Izvedeno** | Dobijeno direktno rešavanjem vektorske PDE iz mikroskopske gustine impulsa $\mathcal{P}_\varphi$ vrtložnog solitona i integracijom jednačina kretanja (`TEST C2-2`, `C2-3`). |

---

# 3. Jednačine, simboli, SI jedinice i analitičko izvođenje

## 3.1. Rotirajući vrtložni soliton ($m_\varphi = \pm 1$)

U cilindričnim koordinatama $(\rho, z, \varphi)$ za $\psi(\rho, z, \varphi, t) = f(\rho, z) e^{i(m_\varphi\varphi - \omega t)}$, $\sigma = \sigma(\rho, z)$, stacionarne jednačine iz Lagranžijana M-FLS (bezdimenziono $k_0 = c_s = 1$, $\sigma(\infty) = 1$) glase:

$$
-\left(\frac{\partial^2 f}{\partial \rho^2} + \frac{1}{\rho}\frac{\partial f}{\partial \rho} + \frac{\partial^2 f}{\partial z^2} - \frac{m_\varphi^2}{\rho^2} f\right) + \left(\sigma^2 - \omega^2\right) f = 0,
\qquad
\nabla^2 \sigma = 2 f^2 \sigma.
$$

Azimutalna gustina impulsa polja u SI jedinicama ($[\mathcal{P}_\varphi] = \mathrm{kg/(m^2\cdot s)}$) i ukupan ugaoni moment ($[J_z] = \mathrm{J\cdot s}$):

$$
\mathcal{P}_\varphi(\rho, z) = \frac{2 K_\sigma}{c_s^2}\frac{m_\varphi \omega}{\rho} f^2(\rho, z),
\qquad
\boxed{J_z = \int d^3x\, \rho\,\mathcal{P}_\varphi = m_\varphi\, Q.}
$$

Centrifugalni član $m_\varphi^2 f^2 / \rho^2$ skalira se kao $\alpha^{-1}$ pri $\mathbf{x}\to\alpha\mathbf{x}$, identično gradijentu $|\nabla f|^2$; zato sva tri tačna identiteta ($I_Q = I_{\nabla f} + I_{\text{int}}$, $I_{\nabla\sigma} = 2 I_{\nabla f}$, $4\pi K_\sigma C_\sigma = E$) i Laueova teorema ($\int T_{ii}\,d^3x = 0$) **važe i za rotirajući toroidalni soliton**.

## 3.2. Gravitomagnetski potencijal, Lorencova sila i efekti na posmatrače

U harmonijskom gejdžu za spin-2 polje ($\bar{h}_{0i} = h_{0i}$, $T_{0i} = -c_s \mathcal{P}_i$), azimutalna komponenta $h_{0\hat{\varphi}}(\rho, z)$ zadovoljava vektorsku Poasonovu jednačinu:

$$
\boxed{
\frac{\partial^2 h_{0\hat{\varphi}}}{\partial \rho^2}
+ \frac{1}{\rho}\frac{\partial h_{0\hat{\varphi}}}{\partial \rho}
- \frac{h_{0\hat{\varphi}}}{\rho^2}
+ \frac{\partial^2 h_{0\hat{\varphi}}}{\partial z^2}
= +\frac{16\pi G_{\text{eff}}}{c_s^3} \mathcal{P}_\varphi(\rho, z).
}
$$

Izvan izvora ($r \gg R_{\text{jezgra}}$), dipolno rešenje za $\mathbf{A}_g \equiv c_s \mathbf{h}_0$ ($[\mathbf{A}_g] = \mathrm{m/s}$) i gravitomagnetsko polje $\mathbf{B}_g \equiv \nabla \times \mathbf{A}_g$ ($[\mathbf{B}_g] = \mathrm{s^{-1}}$) glase:

$$
\mathbf{A}_g(\mathbf{r}) \simeq -\frac{2 G_{\text{eff}}}{c_s^2}\frac{\mathbf{J}\times\mathbf{r}}{r^3}
= -\frac{2 G_{\text{eff}} J \sin\theta}{c_s^2 r^2}\,\hat{\boldsymbol{\varphi}},
\qquad
\mathbf{B}_g(\mathbf{r}) \simeq \frac{2 G_{\text{eff}}}{c_s^2 r^3}\left[\mathbf{J} - 3(\mathbf{J}\cdot\hat{\mathbf{r}})\hat{\mathbf{r}}\right].
$$

Iz efektivnog Lagranžijana sporog probnog tela $L \simeq \frac{1}{2}m v^2 - m\Phi + m\mathbf{A}_g\cdot\mathbf{v}$ slede četiri tačne relacije (sve **neparne** u $J$, bez disipacije):

1. **Jednačina ubrzanja (konzervativna gravitomagnetska Lorencova sila):**
   $$\frac{d\mathbf{v}}{dt} = -\nabla\Phi - \frac{\partial \mathbf{A}_g}{\partial t} + \mathbf{v}\times\mathbf{B}_g.$$
2. **Radijalni pad iz mirovanja sa $r_0$ u ekvatoru** (očuvanje kanonskog momenta $p_\varphi = m r^2\dot\varphi + m r A_{g,\varphi} = \mathrm{const}$):
   $$\dot\varphi(r) = \frac{2 G_{\text{eff}} J}{c_s^2 r^3}\left(1 - \frac{r}{r_0}\right), \qquad \frac{dE_{\text{meh}}}{dt} = 0.$$
3. **Lense–Thirringova precesija žiroskopa** ($\boldsymbol{\Omega}_{\text{LT}} = -\frac{1}{2}\mathbf{B}_g$):
   $$\boldsymbol{\Omega}_{\text{LT}}(\mathbf{r}) = \frac{G_{\text{eff}}}{c_s^2 r^3}\left[3(\mathbf{J}\cdot\hat{\mathbf{r}})\hat{\mathbf{r}} - \mathbf{J}\right]
   \implies
   \Omega_{\text{LT}}(\text{pol}) = +\frac{2G_{\text{eff}}J}{c_s^2 r^3},\quad
   \Omega_{\text{LT}}(\text{ekv}) = -\frac{G_{\text{eff}}J}{c_s^2 r^3},\quad
   \langle\Omega_{\text{LT}}\rangle_{\text{pol. orb.}} = +\frac{G_{\text{eff}}J}{2c_s^2 r^3}.$$
4. **Mashhoonov gravitomagnetski efekat sata** (razlika perioda progradne i retrogradne kružne ekvatorijalne orbite istog poluprečnika $r$):
   $$T_+ - T_- = \frac{4\pi J}{M c_s^2} \quad (\text{nezavisno od } r \text{ i } G_{\text{eff}}\text{!}).$$

---

# 4. Provera konzistentnosti i numerički rezultati (`sim/c2_rotation_fd.cpp`)

Svi proračuni izvršeni su u 2D osno-simetričnoj četvrt-ravni ($L_\rho = L_z = 60$, korak $h = 0.25$, jedinice $k_0 = c_s = 1$, $G_{\text{eff}} = \frac{1}{4\pi}$) u [sim/c2_rotation_fd.cpp](../sim/c2_rotation_fd.cpp).

## 4.1. `TEST C2-1`: Tačni 3D rotirajući toroidalni solitoni ($Q = 90$, $m_\varphi = 0, +1, -1$)

| $m_\varphi$ | $\tilde{\omega}$ | $\tilde{Q}$ | $J_z$ | $\tilde{E}$ | Poluprečnik prstena $R_{\text{peak}}$ | $4\pi\tilde{C}_\sigma/\tilde{E}$ | $I_{\nabla\sigma}/(2I_{\nabla f})$ | $\int T_{ii}/\tilde{E}$ | Kvadrupol $Q_2/\tilde{E}$ ($r<45$) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $0$ | 0.40065 | 90.000 | $0.000$ | 55.314 | 0.12 (sfera) | **0.99953** | 0.99913 | $+8.0\times 10^{-4}$ | $+0.010$ (sferno) |
| $+1$ | 0.49777 | 90.000 | **+90.000** | 64.846 | **5.12 (torus)** | **0.99941** | 0.99838 | $+7.8\times 10^{-4}$ | **$-27.970$ (oblatno)** |
| $-1$ | 0.49777 | 90.000 | **$-90.000$** | 64.846 | **5.12 (torus)** | **0.99941** | 0.99838 | $+7.8\times 10^{-4}$ | **$-27.970$ (oblatno)** |

- Rotirajući $m_\varphi = \pm 1$ soliton je **torus** sa poluprečnikom jezgra $R_{\text{peak}} = 5.12$ i većom ukupnom energijom ($\Delta E = +9.532$ od unutrašnje rotacione dinamike), a princip ekvivalencije ($4\pi C_\sigma/E = 0.9994$) i Laueova teorema ($7.8\times 10^{-4}$) važe na isti način kao kod nerotirajuće sfere.
- Istovremeno, oblatni kvadrupol $Q_2/E = -27.970$ direktno ilustruje ispravku iz §10.4 i §17 #7: spoljašnje polje rotirajućeg tela **ne zavisi samo od $M$ i $J$**, već nosi i parne više multipole ($Q_2$) od centrifugalnog spljoštenja.

## 4.2. `TEST C2-2`: Paritetna dekompozicija ($S_{\text{even}}, S_{\text{odd}}$) i daljinsko skaliranje $h_{0\varphi}$

- **Paritetna provera ($m_\varphi = +1$ vs $-1$, §9.4):**
  - Skalarno polje $\sigma$: $\max|\sigma_{\text{odd}}| = \mathbf{0.000 \times 10^0}$ (**potpuno slepo na smer rotacije**).
  - Gravitomagnetsko polje $h_{0\varphi}$: $\max|A_{\text{even}}| = \mathbf{0.000 \times 10^0}$, $\max|A_{\text{odd}}| = \mathbf{0.274627}$ (**100% čisto neparno u $J$**).

| Rastojanje $r$ | $A_\varphi(\text{ekv})$ | Dipol $-\frac{2GJ}{r^2}$ | Odnos | $\Omega_{\text{LT}}(\text{pol})$ | Tačno $+\frac{2GJ}{r^3}$ | Odnos | $\Omega_{\text{LT}}(\text{ekv})$ | Tačno $-\frac{GJ}{r^3}$ | Odnos |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 14.12 | $-0.073385$ | $-0.071794$ | 1.0222 | $+0.004658$ | $+0.005083$ | 0.9164 | $-0.002684$ | $-0.002541$ | 1.0561 |
| 24.12 | $-0.024802$ | $-0.024611$ | 1.0077 | $+0.000990$ | $+0.001020$ | 0.9699 | $-0.000522$ | $-0.000510$ | 1.0236 |
| 38.12 | $-0.009885$ | $-0.009855$ | 1.0031 | $+0.000255$ | $+0.000259$ | 0.9876 | $-0.000130$ | $-0.000129$ | 1.0092 |
| 46.12 | $-0.006747$ | $-0.006733$ | **1.0021** | $+0.000145$ | $+0.000146$ | **0.9913** | $-0.000073$ | $-0.000073$ | **1.0060** |

- **Stepeni fitovi ($r \in [24, 46]$):** $|A_\varphi| \propto r^{-\mathbf{2.0009}}$ (tačno $-2.000$), $|\Omega_{\text{LT}}| \propto r^{-\mathbf{2.955}}$ (konvergira ka $-3.000$ kako toroidalni oktupol reda $O(R_{\text{peak}}^2/r^2)$ opada). Odnos znakova pol/ekvator tačno je $-2.0$.

## 4.3. `TEST C2-3`: Dinamika probnih čestica i žiroskopa direktno u numeričkom polju

Integracijom jednačina kretanja u numerički dobijenim poljima $(\Phi, A_\varphi)$ (u režimu slabog polja $\epsilon_g = 10^{-2}$):

1. **Nepokretna čestica ($\mathbf{v} = 0$, $r = 25$):** $a_{\text{rad}} = -8.585\times 10^{-5}$, **$a_{\text{tang}} = 0.000000$** — nema nikakvog statičkog viskoznog vučenja.
2. **Radijalni pad iz mirovanja ($r_0 = 28 \to r = 14$ u ekvatoru):**
   - Za $m_\varphi = +1$: $\dot\varphi = +2.715\times 10^{-5}$ (dipolna formula: $+2.611\times 10^{-5}$, odnos $1.0396$ — tačan $+4\%$ doprinos toroidalnog oktupola na $r=14$).
   - Za $m_\varphi = -1$: tačno suprotan smer $\dot\varphi = -2.715\times 10^{-5}$ (čisto neparno u $J$!).
   - **Nulta disipacija:** mehanička energija očuvana na $\Delta E/E = \mathbf{4.41\times 10^{-11}}$, kanonski moment na $\Delta p_\varphi = \mathbf{7.9\times 10^{-8}}$.
3. **Progradna vs retrogradna ekvatorijalna orbita ($r = 26$, Mashhoonov efekat sata):**  
   $T_{\text{pro}} = 3610.273$, $T_{\text{ret}} = 3593.108 \implies T_+ - T_- = \mathbf{+17.165}$ naspram tačnog $4\pi J/E = \mathbf{+17.441}$ (odnos **$0.9842$**, gde $-1.6\%$ potiče od oblatnog kvadrupola $Q_2$ i magnetnog oktupola na $r=26$).
4. **Gravity Probe B — prosek precesije žiroskopa po polarnoj orbiti ($r = 26$):**  
   $\langle\Omega_{\text{LT}, z}\rangle_{\text{polar}} = \mathbf{+2.0060\times 10^{-6}}$ naspram $+\frac{G_{\text{eff}} J}{2 c_s^2 r^3} = \mathbf{+2.0374\times 10^{-6}}$ (odnos **$0.9846$**).

---

# 5. Poređenje sa GR/QFT i empirijskim ograničenjima

- **Gravity Probe B [R04] i LAGEOS/LARES:** Za Zemlju ($J_\oplus \approx 5.86\times 10^{33}\ \mathrm{kg\,m^2/s}$, $r = 7.02\times 10^6\ \mathrm{m}$), polarni prosek $+\frac{GJ_\oplus}{2 c^2 r^3}$ daje $\approx 39.2\ \mathrm{mas/god}$ (mereno GP-B: $37.2 \pm 7.2\ \mathrm{mas/god}$). Isti mehanizam iz našeg tenzorskog $h_{0\varphi}$ sektora tačno reprodukuje GP-B, dok čisto skalarna M-FLS verzija daje tačno $0$ i time je opovrgnuta sa $>5\sigma$.
- **Laboratorijski eksperiment E3 (§13.3 dosijea):** Za disk od $100\ \mathrm{kg}$, $R = 0.1\ \mathrm{m}$, $1000\ \mathrm{o/min}$ ($J \approx 52\ \mathrm{kg\,m^2/s}$), na $r = 1\ \mathrm{m}$ je $\Omega_{\text{LT}} \sim 8\times 10^{-26}\ \mathrm{s^{-1}}$, a pri mirnom testnom telu statička tangencijalna sila je **nula** (indukciona sila pri zaletu rotora je $\sim 10^{-26}\ \mathrm{m/s^2}$). Time je precizno potvrđeno upozorenje iz §13.3 i §17 #9: ako bi laboratorijska torziona vaga videla merljiv neparni signal od rotora, to bi morao biti ili novi ne-GR efekat (koji bi odmah morao objasniti zašto nije viđen u GP-B i binarnim pulsarima) ili — daleko verovatnije — magnetna/mehanička sistematika.
- **Tačna uloga korisnikove intuicije o rotaciji (§1.5 `[U]`):** Intuicija da organizovana rotacija izvora stvara usmerenu neparnu komponentu okoline **jeste fizički stvarna** u tenzorskoj gravitaciji ($h_{0\varphi} \propto J$, $S_{\text{odd}} \neq 0$), ali njen zakon delovanja nije viskozno vučenje u miru, već konzervativna gravitomagnetska sprega zavisna od brzine ($\mathbf{v}\times\mathbf{B}_g$), ubrzanja izvora ($-\partial_t\mathbf{A}_g$) ili spina žiroskopa ($\boldsymbol{\Omega}_{\text{LT}} = -\frac{1}{2}\mathbf{B}_g$).

---

# 6. Tabela testova i kriterijuma opovrgavanja (§22.6 format)

**Iskreno priznanje (§20, tačka 6):** U granici $r \gg R_{\text{jezgra}}$ tenzorski gravitomagnetizam iz koraka C2 reprodukuje tačna GR predviđanja (ne uvodi proizvoljnu novu silu veću od GR). Jedino specifično mikrodinamičko odstupanje u ovom modelu javlja se na mikroskopskoj skali jezgra $r \sim R_{\text{peak}} \sim k_0^{-1}$ (toroidalni kvadrupol $Q_2$ i magnetni oktupol pojedinačne kvantne/solitonske pobuđenosti), što je u makroskopskoj fizici agregirano u klasični moment inercije i multipole tela.

| Opservabl | Osnovno GR predviđanje | Predviđanje testiranih varijanti (C2) | Parametri | Uslovi merenja | Najveće smetnje | Kriterijum opovrgavanja |
|---|---|---|---|---|---|---|
| Neparna komponenta polja $S_{\text{odd}}(J)$ | $h_{0\varphi} = -\frac{2GJ\sin\theta}{c^3 r^2}$ | M-FLS skalar: $\sigma_{\text{odd}} \equiv 0$; Spin-2 $h_{0\varphi}$: tačan GR dipol ($r^{-2.001}$) | $K_h, c_s, J = m_\varphi Q$ | GP-B, LAGEOS/LARES, binarni pulsari | $J_2$ Zemlje, magnetizam | $S_{\text{odd}} = 0$ (**M-FLS skalar opovrgnut**) |
| Polarni prosek žiroskopa (GP-B) | $+\frac{GJ}{2c^2 r^3}$ ($39.2\ \mathrm{mas/god}$) | Spin-2 vrtložni soliton: $0.985\times$ dipol (sa oktupolom) | $G_{\text{eff}}, J$ | Satelitski žiroskopi u polarnoj orbiti | Geodetski drift, elektrostatika rotora | Odstupanje od GP-B ($37.2 \pm 7.2\ \mathrm{mas/god}$) |
| Statična tangencijalna sila pri $\mathbf{v}=0, \dot{J}=0$ (E3) | $a_\varphi = 0$ | Spin-2: $a_\varphi = 0$; naivni viskozni fluid: $a_\varphi \neq 0$ | — | Torziona vaga pored stalnog rotora | Magnetizam, vibracije, strujanje vazduha | Merljivo $a_\varphi \neq 0$ pri $\dot{J}=0$ obara GR (ali i svaku konzervativnu teoriju bez trenja!) |
| Radijalni pad u ekvatoru ($v_\varphi(0)=0$) | $\dot\varphi = \frac{2GJ}{c^2 r^3}(1 - r/r_0)$, $\Delta E = 0$ | Numerička PDE + RK4: poklapanje $1.040$ ($+4\%$ oktupol), $\Delta E/E = 4\times 10^{-11}$ | $G_{\text{eff}}, J, r_0$ | Pad u jakom polju (Kerr / astrofizika) | Početni ugaoni moment, multipoli $Q_2$ | Disipativni gubitak energije ili pogrešan znak pri $J \to -J$ |
| Mashhoonov efekat sata ($T_+ - T_-$) | $\frac{4\pi J}{M c^2}$ (nezavisno od $r$) | Numerički na $r=26$: $0.984 \times \frac{4\pi J}{E}$ | $J / M$ | Par suprotnih ekvatorijalnih satelita | Kvadrupol $Q_2$ Zemlje, otpor atmosfere | Odstupanje od $\frac{4\pi J}{M c^2}$ nakon oduzimanja $Q_2$ |

---

# 7. Status i sledeći korak (prelaz na C3)

- **Zaključak koraka C2:** Rotirajući 3D solitoni nastali čistom faznom organizacijom ($m_\varphi = \pm 1$) predstavljaju stabilan izvor ugaonog momenta $J_z = m_\varphi Q$. U paru sa **C1**, sada imamo potpunu dijagnozu niskoenergetske gravitacije: **bezmaseno, nelinearno samospružujuće spin-2 tenzorsko polje $h_{\mu\nu}$ spregnuto sa očuvanim $T_{\mu\nu}$** istovremeno daje Njutnov limit, princip ekvivalencije (Laueova teorema), savijanje svetlosti ($\gamma_{\text{PPN}} = +1$), perihel ($\beta_{\text{PPN}} = +1$), konzervativni gravitomagnetizam / GP-B ($h_{0\varphi}$) i kvadrupolne spin-2 gravitacione talase (LVK, PSR J0737−3039A/B).
- **Konačno, najdublje teorijsko pitanje — korak C3 (Weinberg–Wittenova prepreka):**  
  Sve do sada u C1 i C2 uveli smo tenzorsko spin-2 polje $h_{\mu\nu}$ kao *efektivni* opis strukture. Sada moramo odgovoriti na centralno ontološko pitanje projekta (§19 #1, #2, #9, #10):
  **Može li bezmaseno spin-2 polje (graviton / efektivna metrika) uopšte biti *emergentno* iz fundamentalne mikrodinamike — uprkos Weinberg–Wittenovoj teoremi (1980)?**  
  U koraku **C3** analiziraćemo tačne pretpostavke Weinberg–Wittenove i Weinbergove teoreme [R14] i mapirati **jedina tri matematički dosledna izlaza** za Hipotezu dinamičkog prostora: (1) emergentnu Lorencovu simetriju iz diskretne/kondenzovane mikrostrukture (sa konkretnim testom i problemom finog podešavanja brzina na $10^{-15}$), (2) indukovanu/holografsku gravitaciju (Sakharov / Jacobson [R01] / Van Raamsdonk [R12]), i (3) fundamentalnu pozadinski nezavisnu dinamiku (bez fiksne ravne pozadine $\eta_{\mu\nu}$).
