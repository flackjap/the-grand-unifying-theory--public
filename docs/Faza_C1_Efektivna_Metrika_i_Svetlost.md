# Faza C1: Efektivna metrika, savijanje svetlosti ($\gamma_{\text{PPN}}$), Šapirovo kašnjenje i precesija perihela ($\beta_{\text{PPN}}$)

**Projekat:** Hipoteza dinamičkog prostora (*The Grand Unifying Theory*)  
**Prethodni izveštaji:**  
- [Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md](./Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md) (§§5.2, 7.2–7.5, 12.4–12.5, 18, 20, 22.6)  
- [Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md](./Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md)  
**Reproduktivni kod simulacija:** [sim/c1_light_metric.cpp](../sim/c1_light_metric.cpp)  
**Datum:** 22. novembar 2026.  
**Status:** **Korak C1 završen.** Dokazana je stroga teorema o nemogućnosti Lorenc-invarijantne skalarne metrike sa savijanjem svetlosti; numerički je opovrgnut „optički/refraktivni“ skalarni model (kršenje principa ekvivalencije $\eta = 0.26$ i Lorencove invarijantnosti); pokazano je kako minimalna simetrična **tenzorska krutost (spin-2)** spregnuta sa $T_{\mu\nu}$ istovremeno rešava savijanje svetlosti ($\gamma_{\text{PPN}} = +1$), Šapirovo kašnjenje i princip ekvivalencije (Laueova teorema), ali i da bez sopstvene nelinearne samosprege daje pogrešan perihel ($+\frac{4}{3}\Delta\phi_{\text{GR}}$ umesto $+1$).

> **Oznake tvrdnji:** **[U]** korisnikova izvorna hipoteza · **[P]** predložena razrada · **[F]** utvrđeno u fizici / matematički i numerički dokazano · **[O]** otvoreno pitanje.

---

# 1. Tvrdnja i istraživačko pitanje koraka C1

U [Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md](./Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md) pokazali smo da bezmaseni skalarni M-FLS model izvodi stabilnu 3D materiju, Njutnov `1/r²` zakon i princip ekvivalencije u mirovanju, ali daje konformno ravnu metriku $ds_{\text{eff}}^2 = \sigma^2(-c_s^2 dt^2 + d\mathbf{x}^2)$ sa $\gamma_{\text{PPN}} = -1$ (nulto savijanje svetlosti).

Prirodna i ključna ideja **Modela B** (§5.2 i §12.4 dosijea) glasi **[U/P]**: *šta ako lokalizovana pobuđenost ne menja samo masu mirovanja drugih pobuđenosti, nego i **lokalnu brzinu prostiranja svetlosti** (indeks prelamanja okoline $n(\mathbf{x}) > 1$)?*

U ovom izveštaju testiramo **tri progresivno bogatija modela efektivne metrike** iznad iste lokalizovane materije:

1. **Nivo 1 — Minimalni skalarni M-FLS (konformna metrika):** $ds^2 = \sigma^2(-c_s^2 dt^2 + d\mathbf{x}^2)$, $\gamma_{\text{PPN}} = -1$, $\beta_{\text{PPN}} = \frac{1}{2}$.
2. **Nivo 2 — Optički / refraktivni skalarni medijum (varijabilna brzina svetlosti $c_{\text{eff}} = c_s\sigma^2$):** $ds^2 = -\sigma^2 c_s^2 dt^2 + \sigma^{-2} d\mathbf{x}^2$, $\gamma_{\text{PPN}} = +1$ (u linearnoj $\sigma = 1-r_g/r$ varijanti $\beta = \frac{1}{2}$, u eksponencijalnoj $\sigma = e^{-r_g/r}$ varijanti $\beta = 1$).
3. **Nivo 3 — Minimalna simetrična tenzorska krutost (linearizovani i nelinearni spin-2 medijum $g_{\mu\nu} = \eta_{\mu\nu} + h_{\mu\nu}$):** spregnuta sa punim tenzorom energije i impulsa $T_{\mu\nu}$ lokalizovane pobuđenosti.

**Glavni rezultat koraka C1 (`[F]`):**
- **Teorema C1 (no-go za skalarnu gravitaciju):** Nijedan Lorenc-invarijantan skalarni model na ravnoj pozadini ne može dati $\gamma_{\text{PPN}} = +1$. Optički skalarni medijum (Nivo 2) dobija tačno savijanje svetlosti **isključivo po cenu dva fatalna loma**: (a) eksplicitnog narušavanja Lorencove invarijantnosti (privilegovani sistem mirovanja „etra“ $u^\mu$), i (b) katastrofalnog narušavanja principa ekvivalencije za unutrašnju kinetičku energiju ($M_g/M_i = 1 + 4 I_{\nabla f}/E$, sa $\eta = 0.26$ naspram MICROSCOPE granice $2\times 10^{-15}$).
- **Nužnost tenzorskog (spin-2) polja + nelinearne samosprege:** Tek simetrično tenzorsko polje $h_{\mu\nu}$ spregnuto sa očuvanim $T_{\mu\nu}$ istovremeno čuva Lorencovu invarijantnost, princip ekvivalencije (zahvaljujući **Laueovoj teoremi** $\int T_{ii}\,d^3x = 0$) i tačno savijanje svetlosti ($\gamma_{\text{PPN}} = +1$). Pritom, čak i **linearizovani** spin-2 bez gravitacione samosprege ($\beta_{\text{PPN}} = 0$) daje $+\frac{4}{3}\Delta\phi_{\text{GR}}$ za precesiju perihela — pa se tačna vrednost $\beta_{\text{PPN}} = +1$ dobija tek kada i samo polje $h_{\mu\nu}$ gravitira (nelinearna samosprega, Deser 1970).

---

# 2. Premise: šta je uvedeno, a šta izvedeno (gde pretpostavke ubacuju rezultat)

| Model | Uvedene premise | Šta je izvedeno | Gde pretpostavke unapred ubacuju ili ruše rezultat |
|---|---|---|---|
| **Nivo 1: M-FLS skalarni** | Lorenc-invarijantno skalarno polje $\sigma$, minimalna sprega svetlosti | $c_{\text{eff}} = c_s$, $\gamma_{\text{PPN}} = -1$, $\Delta\theta = 0$, $\Delta\phi = -\frac{1}{6}\Delta\phi_{\text{GR}}$ | Lorencova simetrija + jedan skalar **matematički prisiljavaju** $g_{\mu\nu} = A(\sigma)\eta_{\mu\nu}$, što automatski ubija skretanje svetlosti. |
| **Nivo 2: Optički skalar** | Dijagonalna metrika $g_{00}=-\sigma^2$, $g_{ij}=\sigma^{-2}\delta_{ij}$ u izabranom sistemu $u^\mu=(1,0,0,0)$ | $\gamma_{\text{PPN}} = +1$, tačno savijanje svetlosti i Šapirovo kašnjenje; **ali** tačan identitet $M_g/M_i = 1 + 4 I_{\nabla f}/E$ | Unapred uveden **privilegovani referentni sistem** $u^\mu$ (PPN $\alpha_1,\alpha_2 \neq 0$); nekonzervirani izvor $\sigma$-polja kvari EP za $\eta \sim 0.26$. |
| **Nivo 3A: Linearizovani spin-2** | Fierz–Paulijeva bezmasena spin-2 krutost $K_h = c_s^4/(16\pi G_{\text{eff}})$, sprega $\frac{1}{2} h_{\mu\nu} T^{\mu\nu}$ na ravnoj pozadini | Laueova teorema $\int T_{ii}=0 \implies$ tačan EP ($M_g/M_i=1$) i $\gamma_{\text{PPN}}=+1$ (svetlost i Šapiro); **ali** $\beta_{\text{PPN}}=0 \implies \Delta\phi = +\frac{4}{3}\Delta\phi_{\text{GR}}$ | Tenzorska struktura spina 2 **unapred je postulirana**, još nije izvedena iz dublje mikrostrukture (zadatak koraka C3 — Weinberg–Wittenova teorema). |
| **Nivo 3B: Nelinearni spin-2 (GR)** | Samosprega tenzorskog polja sa sopstvenim tenzorom energije-impulsa $t_{\mu\nu}[h]$ | $\gamma_{\text{PPN}} = +1$, $\beta_{\text{PPN}} = +1$, $\Delta\phi = 1.000\,\Delta\phi_{\text{GR}}$ | Konzistentna samosprega bezmasenog spin-2 polja jednoznačno rekonstruiše Ajnštajn–Hilbertovu geometriju (Deser 1970). |

---

# 3. Jednačine, simboli, SI jedinice i analitički dokazi

## 3.1. Opšti PPN okvir u izotropnim koordinatama

Za statičnu, sferno simetričnu efektivnu metriku oko izvora mase $M$ sa gravitacionim potencijalom $\Phi(r) = -G_{\text{eff}} M / r < 0$ i gravitacionim poluprečnikom $r_g \equiv G_{\text{eff}} M / c_s^2$ (jedinica: $[\mathrm{m}]$):

$$
ds_{\text{eff}}^2 = -\left(1 + \frac{2\Phi}{c_s^2} + 2\beta_{\text{PPN}}\frac{\Phi^2}{c_s^4}\right) c_s^2 dt^2
+ \left(1 - 2\gamma_{\text{PPN}}\frac{\Phi}{c_s^2}\right) d\mathbf{x}^2.
$$

Iz uslova za nulti geodezik svetlosti ($ds_{\text{eff}}^2 = 0$) i jednačine kretanja probnog tela slede tri univerzalne PPN formule:

1. **Efektivni indeks prelamanja za svetlost** ($n(r) \equiv c_s / |d\mathbf{x}/dt|$):
   $$
   n(r) \simeq 1 + (1 + \gamma_{\text{PPN}})\frac{r_g}{r}.
   $$
2. **Ugao skretanja svetlosti (parametar sudara $b$, $[\mathrm{m}]$) i Šapirovo kašnjenje (putanja $[-x_s, +x_s]$):**
   $$
   \Delta\theta_\infty = \frac{1 + \gamma_{\text{PPN}}}{2}\cdot \frac{4 r_g}{b},
   \qquad
   \Delta t_{\text{Shapiro}} = \frac{1 + \gamma_{\text{PPN}}}{2}\cdot \frac{2 r_g}{c_s}
   \ln\left(\frac{\sqrt{x_s^2 + b^2} + x_s}{\sqrt{x_s^2 + b^2} - x_s}\right).
   $$
3. **Precesija perihela po orbiti** (poluparametar $p = a(1-e^2)$, $[\mathrm{m}]$):
   $$
   \Delta\phi_{\text{peri}} = \frac{2 + 2\gamma_{\text{PPN}} - \beta_{\text{PPN}}}{3}\cdot \frac{6\pi r_g}{p}.
   $$

## 3.2. Dokaz Teoreme C1 (nemogućnost Lorenc-kovarijantne skalarne metrike sa $\gamma_{\text{PPN}} = +1$)

**[F]** Neka na ravnoj pozadini $\eta_{\mu\nu} = \mathrm{diag}(-1, +1, +1, +1)$ postoji samo jedno realno skalarno polje $\sigma(\mathbf{x}, t)$ sa statičnim asimptotskim ponašanjem $\sigma(r) = 1 - C_\sigma/r$. Najopštija Lorenc-kovarijantna simetrična metrika konstruisana od $\eta_{\mu\nu}$ i $\sigma$ (uključujući i disformalni član prvih izvoda) ima oblik:

$$
g_{\mu\nu}^{\text{eff}} = A(\sigma)\,\eta_{\mu\nu} + B(\sigma)\,\partial_\mu\sigma\,\partial_\nu\sigma.
$$

Za statičan izvor $\partial_0\sigma = 0$ i $\partial_r\sigma = C_\sigma / r^2$, pa je disformalni član reda $\partial_\mu\sigma\partial_\nu\sigma \sim O(r_g^2 / r^4)$, tj. **nula** na redu $O(r_g / r)$! Preostaje samo konformni deo $A(\sigma)\eta_{\mu\nu}$. Zbog zahteva da Njutnov limit bude $g_{00} \simeq -(1 - 2 r_g/r)$, mora biti $A(\sigma) \simeq 1 - 2 r_g/r$, odakle **nužno** sledi:

$$
g_{ij}^{\text{eff}} = A(\sigma)\,\delta_{ij} \simeq \left(1 - \frac{2 r_g}{r}\right)\delta_{ij}
\implies \gamma_{\text{PPN}} = -1, \quad n(r) = 1, \quad \Delta\theta = 0.
$$

*Posledica:* Da bi se dobilo $g_{ij}^{\text{eff}} = (1 + 2 r_g/r)\delta_{ij}$ ($\gamma_{\text{PPN}} = +1$) sa istim znakom suprotnim od $g_{00}$, mora se uvesti ili **(a)** spoljašnji privilegovani 4-vektor brzine etra $u^\mu$ ($g_{\mu\nu} = \sigma^{-2}\eta_{\mu\nu} + (\sigma^{-2}-\sigma^2)u_\mu u_\nu$, što eksplicitno ruši Lorencovu invarijantnost), ili **(b)** fundamentalno **tenzorsko polje** $h_{\mu\nu}$ (spin-2).

## 3.3. Analitički dokaz loma principa ekvivalencije u optičkom skalarnom modelu (Nivo 2)

Za optičku metriku $g_{00} = -\sigma^2$, $g_{ij} = \sigma^{-2}\delta_{ij}$ ($\sqrt{-g} = \sigma^{-2}$), Lagranžijan za pobuđenost $\psi$ i svetlost $\chi$ u SI jedinicama ($[K_\sigma] = \mathrm{N}$, $[k_0] = \mathrm{m^{-1}}$) glasi:

$$
\mathcal{L}_{\text{opt}} = K_\sigma\left[
\frac{1}{2}\left(\frac{1}{c_s^2}(\partial_t\sigma)^2 - |\nabla\sigma|^2\right)
+ \frac{1}{\sigma^4 c_s^2}|\partial_t\psi|^2 - |\nabla\psi|^2 - \frac{k_0^2}{\sigma^2}|\psi|^2
\right]
+ \frac{1}{2}\left[\frac{1}{\sigma^4 c_s^2}(\partial_t\chi)^2 - |\nabla\chi|^2\right].
$$

Za stacionarni soliton $\psi = f(r)e^{-i\omega t}$ (bezdimenziono $k_0 = c_s = 1$, $\sigma(\infty) = 1$) jednačine su:
$$
f'' + \frac{2}{r}f' = (\sigma^{-2} - \omega^2\sigma^{-4})f,
\qquad
\sigma'' + \frac{2}{r}\sigma' = (4\omega^2\sigma^{-5} - 2\sigma^{-3})f^2.
$$

Označimo $I_Q = \int \omega^2\sigma^{-4} f^2 d^3x$, $I_{\nabla f} = \int |\nabla f|^2 d^3x$, $I_{\nabla\sigma} = \frac{1}{2}\int |\nabla\sigma|^2 d^3x$, $I_{\text{int}} = \int \sigma^{-2}f^2 d^3x$. Iz $f$-jednačine sledi $I_Q = I_{\nabla f} + I_{\text{int}}$, a iz Derikovog skaliranja $I_{\nabla\sigma} = 2 I_{\nabla f}$, pa je ukupna energija $E = 4 I_{\nabla f} + 2 I_{\text{int}}$. Množenjem $\sigma$-jednačine sa $\sigma_0 = \sigma + \phi$ (gde $\phi = 1 - \sigma \to C_\sigma/r$) i integracijom:
- $\int \sigma \nabla^2\sigma\, d^3x = 4 I_Q - 2 I_{\text{int}} = 4 I_{\nabla f} + 2 I_{\text{int}} = E$,
- $\int \phi \nabla^2\sigma\, d^3x = \int |\nabla\phi|^2\, d^3x = 2 I_{\nabla\sigma} = 4 I_{\nabla f}$.

Sabiranjem dobijamo **tačnu formulu narušavanja principa ekvivalencije**:

$$
\boxed{
\frac{M_{\text{grav}}}{M_{\text{inert}}} = \frac{4\pi K_\sigma C_\sigma}{E}
= 1 + \frac{4 I_{\nabla f}}{E} > 1.
}
$$

Kako odnos unutrašnje gradijentne (kinetičke) energije $I_{\nabla f}/E$ zavisi od unutrašnje frekvencije i vezivne strukture materije, dva različita tela u optičkom skalarnom modelu **ne padaju istim ubrzanjem**.

## 3.4. Minimalni tenzorski (spin-2) medijum i Laueova teorema (Nivo 3)

Zamenimo skalar $\sigma$ bezmasenim simetričnim tenzorom deformacije/krutosti $h_{\mu\nu}(\mathbf{x}, t)$ ($g_{\mu\nu}^{\text{eff}} = \eta_{\mu\nu} + h_{\mu\nu}$) sa tenzorskom krutošću $K_h \equiv \frac{c_s^4}{16\pi G_{\text{eff}}}$ ($[K_h] = \mathrm{N}$). U harmonijskom gejdžu $\partial^\mu \bar{h}_{\mu\nu} = 0$ ($\bar{h}_{\mu\nu} \equiv h_{\mu\nu} - \frac{1}{2}\eta_{\mu\nu} h$), jednačina tenzorskog polja spregnutog sa očuvanim tenzorom energije i impulsa $T_{\mu\nu}$ ($\partial^\mu T_{\mu\nu} = 0$) glasi:

$$
\boxed{
\left(-\frac{1}{c_s^2}\frac{\partial^2}{\partial t^2} + \nabla^2\right) \bar{h}_{\mu\nu}
= -\frac{1}{K_h} T_{\mu\nu} = -\frac{16\pi G_{\text{eff}}}{c_s^4} T_{\mu\nu}.
}
$$

Za **svaki** statičan, samovezan lokalizovani soliton (ma koliko mu bila velika unutrašnja kinetička energija $I_{\nabla f}$!), iz lokalne konzervacije $\partial_i T^{ij} = 0$ sledi **Laueova teorema (1911)**:
$$
\int_{\mathbb{R}^3} T_{ij}\, d^3x = 0 \implies \text{monopolni rep } \bar{h}_{ij}(r) = 0 + O(r^{-3}).
$$
Iz toga automatski sledi $\bar{h}_{00}(r) = \frac{4 G_{\text{eff}} E}{c_s^4 r} = \frac{4 r_g}{r}$, trag $\bar{h} = -\bar{h}_{00} = -\frac{4 r_g}{r}$, i inverzijom $h_{\mu\nu} = \bar{h}_{\mu\nu} - \frac{1}{2}\eta_{\mu\nu}\bar{h}$:

$$
\boxed{
h_{00}(r) = +\frac{2 r_g}{r}, \qquad
h_{ij}(r) = +\frac{2 r_g}{r}\delta_{ij}
\quad\Longrightarrow\quad
\frac{M_{\text{grav}}}{M_{\text{inert}}} = 1, \quad \gamma_{\text{PPN}} = \lim_{r\to\infty}\frac{h_{rr}}{h_{00}} = +1.
}
$$

---

# 4. Provera konzistentnosti i rezultati numeričkih eksperimenata (`sim/c1_light_metric.cpp`)

Svi proračuni ispod izvršeni su u C++ (`-O3`, dvostruka preciznost) u [sim/c1_light_metric.cpp](../sim/c1_light_metric.cpp).

## 4.1. `TEST C1-1A` i `C1-1B`: Revizija principa ekvivalencije — optički skalar naspram spin-2 tenzora

**Optički skalarni soliton (`TEST C1-1A`):**

| $\sigma(0)$ | $\tilde{\omega}$ | $\tilde{E}$ | $I_{\nabla f}/\tilde{E}$ | $4\pi\tilde{C}_\sigma/\tilde{E}$ (numerički) | $1 + 4 I_{\nabla f}/\tilde{E}$ (teorema) | $I_{\nabla\sigma}/(2 I_{\nabla f})$ |
|---:|---:|---:|---:|---:|---:|---:|
| 0.4617 | 0.88796 | 2.954 | 0.09660 | **1.386380** | **1.386380** | 1.000000 |
| 0.6103 | 0.87190 | 3.996 | 0.07735 | **1.309389** | **1.309389** | 1.000000 |
| 0.7649 | 0.89991 | 5.328 | 0.04524 | **1.180959** | **1.180959** | 1.000000 |
| 0.9070 | 0.95479 | 5.244 | 0.01677 | **1.067081** | **1.067081** | 1.000000 |

- Numerički odnos $4\pi\tilde{C}_\sigma/\tilde{E}$ poklapa se sa analitičkom teoremom $1 + 4 I_{\nabla f}/\tilde{E}$ na **svih šest decimala**.
- Eötvösov parametar između $\tilde{\omega}=0.888$ i $\tilde{\omega}=0.955$ iznosi **$\eta = 0.2603$** (26% kršenje principa ekvivalencije — **14 redova veličine iznad MICROSCOPE granice** $2\times 10^{-15}$!).

**Linearizovani spin-2 tenzor sa tačnim $T_{\mu\nu}$ M-FLS solitona (`TEST C1-1B`):**

| $\tilde{\omega}$ | $\tilde{E}$ | $\int T_{ii}\,d^3x / \tilde{E}$ (Laueova teorema) | $M_g / M_i$ (spin-2) | $\gamma_{\text{PPN}} = h_{rr}/h_{00}$ |
|---:|---:|---:|---:|---:|
| 0.28841 | 85.542 | $+1.24\times 10^{-8}$ | **1.000000** | **+1.000000** |
| 0.47403 | 43.658 | $+3.32\times 10^{-9}$ | **1.000000** | **+1.000000** |
| 0.66397 | 25.359 | $+8.72\times 10^{-10}$ | **1.000000** | **+1.000000** |
| 0.85555 | 13.393 | $+1.01\times 10^{-10}$ | **1.000000** | **+1.000000** |

- Laueova teorema je potvrđena na $10^{-10}\text{–}10^{-8}$ kroz ceo raspon unutrašnjih energija, dajući istovremeno tačan EP ($1.000000$) i tačan $\gamma_{\text{PPN}} = +1.000000$.

## 4.2. `TEST C1-2`: Realno-vremensko prostiranje talasnog paketa „svetlosti“ pored solitona (2D PDE)

Lokalizovani Gausov talasni paket bezmasenog polja $\chi(x, y, t)$ ($k_0 = 3.2$, $\sigma_w = 3.0$, Rejlijeva dužina $z_R = 28.8$, mreža $h = 0.12$, $L_x = 36, L_y = 48$) pušten je od $x_0 = -24$ do $x_f \approx +24$ pored izvora sa $r_g = 0.18$ na parametrima sudara $b \in \{14, 18, 22, 26\}$, rešavanjem tačne konzervativne talasne PDE $A(x,y)\partial_t^2\chi = \nabla\cdot(B(x,y)\nabla\chi)$ u realnom vremenu (kalibracija ravnog prostora: $\theta_{\text{flat}} = 0.000000\ \mathrm{rad}$):

| Model metrike | $b$ | $\Delta\theta_{\text{PDE}}$ (rad) | $\Delta\theta_{\text{GR}}$ (rad) | Odnos $\theta/\theta_{\text{GR}}$ | $\Delta t_{\text{Shapiro}}$ | $\Delta t_{\text{GR}}$ | Odnos $\Delta t/\Delta t_{\text{GR}}$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| **M-FLS skalarni ($\gamma=-1$)** | 14.0 | $+0.000015$ | $+0.044423$ | **0.000** | $+0.0018$ | $+0.9418$ | **0.002** |
| | 18.0 | $+0.000007$ | $+0.032000$ | **0.000** | $+0.0014$ | $+0.7910$ | **0.002** |
| | 22.0 | $+0.000004$ | $+0.024125$ | **0.000** | $+0.0011$ | $+0.6798$ | **0.002** |
| | 26.0 | $+0.000002$ | $+0.018783$ | **0.000** | $+0.0009$ | $+0.5947$ | **0.001** |
| **Optički skalar ($\gamma=+1$)** | 14.0 | $+0.049198$ | $+0.044423$ | 1.108 | $+1.0108$ | $+0.9418$ | 1.073 |
| | 18.0 | $+0.034639$ | $+0.032000$ | 1.082 | $+0.8302$ | $+0.7910$ | 1.050 |
| | 22.0 | $+0.025750$ | $+0.024125$ | 1.067 | $+0.7048$ | $+0.6798$ | 1.037 |
| | 26.0 | $+0.019860$ | $+0.018783$ | 1.057 | $+0.6120$ | $+0.5947$ | 1.029 |
| **Spin-2 tenzor ($\gamma=+1$)** | 14.0 | $+0.048612$ | $+0.044423$ | 1.094 | $+1.0047$ | $+0.9418$ | 1.067 |
| | 18.0 | $+0.034321$ | $+0.032000$ | 1.073 | $+0.8264$ | $+0.7910$ | 1.045 |
| | 22.0 | $+0.025556$ | $+0.024125$ | 1.059 | $+0.7022$ | $+0.6798$ | 1.033 |
| | 26.0 | $+0.019733$ | $+0.018783$ | **1.051** | $+0.6100$ | $+0.5947$ | **1.026** |

- **Dijagnostika rezultata:** M-FLS skalarni model daje **nulu** i za ugao skretanja (`0.000`) i za Šapirovo kašnjenje (`0.001–0.002`). Spin-2 tenzorska metrika daje i skretanje i Šapirovo kašnjenje koji monotono konvergiraju ka 1PN GR predviđanju ($1.094 \to 1.051$ za ugao, $1.067 \to 1.026$ za kašnjenje; preostalih $2.6\%\text{–}5\%$ na $b=26$ čine 2PN korekcija reda $O(r_g/b)$ i konačna širina talasnog paketa $(\sigma_w/b)^2$; stepeni fit daje $\Delta\theta_\infty \propto b^{-1.066}$ naspram $b^{-1.000}$).

## 4.3. `TEST C1-3`: Relativističke orbite i precesija perihela — poređenje svih 5 kandidata

Tačna numerička integracija jednačine orbite $(du/d\phi)^2 = \frac{G(u)}{F(u)}\frac{E^2}{L^2} - \frac{G(u)}{L^2} - u^2$ za ekscentričnu orbitu $e = 0.25$, $p = 2000\,r_g$ (1PN GR referenca: $\Delta\phi_{\text{GR}} = 6\pi r_g/p = 0.0094248\ \mathrm{rad}$):

| Kandidat efektivne metrike | $(\gamma_{\text{PPN}}, \beta_{\text{PPN}})$ | $\Delta\phi_{\text{num}}$ (rad) | $\Delta\phi/\Delta\phi_{\text{GR}}$ | 1PN analitički | Ishod testa |
|---|---:|---:|---:|---:|---|
| **(1) M-FLS skalarni** | $(-1,\; \frac{1}{2})$ | $-0.0015710$ | **$-0.1667$** | $-0.1667$ ($-\frac{1}{6}$) | **OPOVRGNUTO** (retrogradna precesija!) |
| **(2) Linearni optički skalar** ($\sigma = 1-r_g/r$) | $(+1,\; \frac{1}{2})$ | $+0.0110267$ | **$+1.1700$** | $+1.1667$ ($+\frac{7}{6}$) | **OPOVRGNUTO** ($+16.7\%$ višak + WEP/LV) |
| **(3) Linearizovani spin-2** (bez samosprege) | $(+1,\; 0)$ | $+0.0125974$ | **$+1.3366$** | $+1.3333$ ($+\frac{4}{3}$) | **OPOVRGNUTO** ($+33.3\%$ višak: fali samosprega!) |
| **(4) Eksponencijalni optički** ($\sigma = e^{-r_g/r}$) | $(+1,\; +1)$ | $+0.0094428$ | **$+1.0019$** | $+1.0000$ | Prolazi statični 1PN, ali **OPOVRGNUTO** sa LV/WEP/FD/GW |
| **(5) Nelinearni spin-2 / GR** (Švarcšild izotr.) | $(+1,\; +1)$ | $+0.0094410$ | **$+1.0017$** | $+1.0000$ | **PROLAZI** (jedino rešenje za LV + WEP + 1PN) |

*(Minimalno $+0.17\%$ odstupanje iznad $1.0000$ kod (4) i (5) je tačan 2PN doprinos reda $O(r_g/p) = 5\times 10^{-4}$.)*

---

# 5. Poređenje sa GR/QFT i ključna fizička pouka za Hipotezu dinamičkog prostora

1. **Zašto optički/akustični analozi (§15, [R11], [R23]) nisu dovoljni za pravu gravitaciju:**  
   Vizuelno najprimamljivija ideja Model B programa (*„materija usporava svetlost u svom okruženju kao optičko sočivo sa indeksom prelamanja $n = 1 + 2GM/(c^2 r)$“*) zaista reprodukuje savijanje svetlosti i Šapirovo kašnjenje — ali **samo u jednom izabranom sistemu mirovanja**. Čim se taj mehanizam spregne sa sopstvenom dinamikom lokalizovane materije (`TEST C1-1A`), on proizvodi $26\%$ kršenje principa ekvivalencije ($\eta = 0.26$), ruši Lorencovu invarijantnost (PPN parametri $\alpha_1, \alpha_2$, ograničeni na $|\alpha_2| < 2\times 10^{-9}$) i nema ni frame-dragging ni spin-2 talase.
2. **Zašto sama linearna tenzorska elastičnost nije dovoljna (`TEST C1-3`, red 3):**  
   Čak i kada zamenimo skalar $\sigma$ simetričnim tenzorom deformacije $h_{\mu\nu}$ (čime odmah rešavamo svetlost $\gamma_{\text{PPN}}=+1$, Šapirovo kašnjenje i WEP preko Laueove teoreme), **linearna** jednačina $\square \bar{h}_{\mu\nu} = -16\pi G T_{\mu\nu}$ ima $\beta_{\text{PPN}} = 0$ i daje **$+\frac{4}{3}\Delta\phi_{\text{GR}}$** — 33% previše za perihel Merkura! Razlog je dubok: energija samog gravitacionog polja $h_{\mu\nu}$ mora **takođe** biti izvor polja $h_{\mu\nu}$ (*gravitacija gravitira*). Upravo taj nelinearni zahtev (Deser 1970; Feynman) jednoznačno spušta $\frac{4}{3} \to 1$ ($\beta_{\text{PPN}}: 0 \to 1$) i zatvara teoriju u Ajnštajnove jednačine.

---

# 6. Tabela testova i kriterijuma opovrgavanja (§22.6 format)

**Iskreno priznanje (§20, tačka 6):** Korak C1 još ne generiše novo predviđanje izvan GR koje bi bilo kompatibilno sa opažanjima — njegova naučna vrednost je strogo **eliminaciono sužavanje** dopuštenih mikrodinamičkih struktura: dokazano je da nijedna skalarna (spin-0) niti čisto linearna tenzorska varijanta ne može proći Sunčev sistem i MICROSCOPE.

| Opservabl | Osnovno GR predviđanje | Predviđanje testiranih varijanti (C1) | Parametri | Uslovi merenja | Najveće smetnje | Kriterijum opovrgavanja |
|---|---|---|---|---|---|---|
| Savijanje svetlosti i Šapirovo kašnjenje ($\gamma_{\text{PPN}}$) | $\gamma = +1$ ($\Delta\theta_\odot = 1.75''$) | M-FLS: $\gamma=-1$ ($\Delta\theta=0$); Optički i Spin-2: $\gamma=+1$ | $K_\sigma$ ili $K_h$, $c_s$ | Cassini, VLBI radio-interferometrija | Sunčeva korona | $|\gamma - 1| > 2.3\times 10^{-5}$ (**M-FLS opovrgnut**) |
| Eötvösov parametar $\eta$ (unutrašnja kinetička energija) | $\eta = 0$ (Laueova teorema) | Optički skalar: $M_g/M_i = 1 + 4 I_{\nabla f}/E$ ($\eta \approx 0.26$); Spin-2: $\eta = 0$ | $I_{\nabla f}/E$ (unutrašnja struktura) | MICROSCOPE (Ti vs Pt), LLR | Elektrostatika, termika | $|\eta| > 2\times 10^{-15}$ (**Optički skalar opovrgnut**) |
| Precesija perihela Merkura ($\beta_{\text{PPN}}$) | $\frac{2+2\gamma-\beta}{3} = +1$ ($43.0''/\text{vek}$) | M-FLS: $-\frac{1}{6}$; Lin. optički: $+\frac{7}{6}$; Lin. spin-2: $+\frac{4}{3}$; Nelin. spin-2: $+1$ | $\beta_{\text{PPN}}$, $\gamma_{\text{PPN}}$ | MESSENGER, radarska astrometrija | Kvadrupol Sunca $J_2$, planete | $|\beta - 1| > 8\times 10^{-5}$ (**M-FLS, Lin. optički i Lin. spin-2 opovrgnuti**) |
| Privilegovani referentni sistem ($\alpha_1, \alpha_2$) | $\alpha_1 = \alpha_2 = 0$ | Optički skalar (čak i eksponencijalni!): $\alpha_1, \alpha_2 \neq 0$ zbog $u^\mu$ | $v_{\text{CMB}}/c \sim 1.2\times 10^{-3}$ | Binarni i milisekundni pulsari, LLR | Raspodela mase Zemlje/pulsara | $|\alpha_1| > 10^{-4}$ ili $|\alpha_2| > 2\times 10^{-9}$ (**svaki optički skalar opovrgnut**) |

---

# 7. Status i sledeći korak (prelaz na C2)

- **Zaključak koraka C1:** Svaka relativistički održiva verzija *Hipoteze dinamičkog prostora* **mora** u niskoenergetskoj granici imati efektivno bezmaseno, samospružujuće **simetrično tenzorsko polje (spin-2)** spregnuto sa očuvanim tenzorom $T_{\mu\nu}$ (čime se čuvaju i Lorencova invarijantnost i Laueova teorema).
- **Sledeći korak — C2 (Rotirajući/vrtložni solitoni i gravitomagnetizam, veza sa §1.5 i §9 dosijea):**
  U koraku C2 direktno proveravamo korisnikovu hipotezu **[U]** o ulozi makroskopske i mikroskopske rotacije:
  1. numerički ćemo konstruisati **stabilne rotirajuće (vrtložne, $m_\varphi = 1$) 3D pobuđenosti** sa nenultim ugaonim momentom $J \neq 0$ i nenultim azimutalnim tokom impulsa $T^{0\varphi} \neq 0$;
  2. izračunaćemo tačno gravitomagnetsko polje $h_{0\varphi}(\rho, z)$ (neparna komponenta $S_{\text{odd}}(\omega)$ pri $\omega \to -\omega$) i iz njega izvesti Lense–Thirringovu / Gravity Probe B precesiju $\Omega_{\text{FD}} \simeq \frac{2GJ}{c^2 r^3}$ **bez viskoznog trenja**;
  3. precizno ćemo uporediti kako u takvom polju reaguje žiroskop, kako slobodno radijalno padajuća čestica, a kako kružna orbita (razdvajajući stvarni gravitomagnetizam od pogrešne intuicije „viskoznog povlačenja“ iz §9.5 i §17 #8).
