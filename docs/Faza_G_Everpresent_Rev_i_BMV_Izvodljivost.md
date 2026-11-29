# Faza G — Revidirana *Everpresent $\Lambda$* kosmologija (G1) i realistična mapa eksperimentalne izvodljivosti BMV testa (G2)

**Datum:** 22. novembar 2026.  
**Polazni dokumenti:** [Hipoteza_dinamickog_prostora_dosije_v2.md](./Hipoteza_dinamickog_prostora_dosije_v2.md), [Faza_F_Sorkin_Spregnutost_i_Everpresent_Lambda.md](./Faza_F_Sorkin_Spregnutost_i_Everpresent_Lambda.md), [Faza_E1_BMV_Kvantna_Spregnutost_Gravitacije.md](./Faza_E1_BMV_Kvantna_Spregnutost_Gravitacije.md)  
**Reproduktivni numerički kod (C++17 bez spoljašnjih biblioteka):**  
- **G1:** [sim/g1_everpresent_rev.cpp](../sim/g1_everpresent_rev.cpp) (`g++ -O3 -std=c++17 sim/g1_everpresent_rev.cpp -o sim/g1_everpresent_rev && ./sim/g1_everpresent_rev`)  
- **G2:** [sim/g2_bmv_feasibility.cpp](../sim/g2_bmv_feasibility.cpp) (`g++ -O3 -std=c++17 sim/g2_bmv_feasibility.cpp -o sim/g2_bmv_feasibility && ./sim/g2_bmv_feasibility`)

> **Oznake epistemičkog statusa (§0 Dosijea 1.0):**  
> **[U]** izvorna hipoteza korisnika · **[P]** predložena revizija/model · **[F]** utvrđena fizika ili numerički dokazano · **[O]** otvoreno pitanje.

---

## 1. Tvrdnja / model koji se testira

Nakon što je Faza F2 opovrgla osnovni Sorkinov *Everpresent $\Lambda$* (Model 1 i Model 2, $0/2000$ prolaza kroz Planck CMB + BAO), a Faza E1 pokazala da je BMV eksperiment najčistiji laboratorijski test kvantnosti gravitacije (čistoća $10^{39}$ naspram materijom posredovanih petlji), Faza G zatvara dva konkretna pitanja na granici empirijske proverljivosti programa (Otvoreni problemi **O2** i **O3**):

1. **[P] G1 — Revidirana *Everpresent $\Lambda$* kosmologija i modelno-nezavisna granica kauzalno-skupnog šuma (O2):**
   - *Hipoteza spasenja (G1-A / G1-B):* Ako se fluktuacije kosmološke konstante na Poasonovoj kauzalnoj mreži sprežu sa nekonformalnim tragom tenzora energije-impulsa $T^\mu{}_\mu = -(\rho - 3p) = -\rho_m$ (ili Ričijevim skalarom $R$), potiskujući $\Lambda$ u eri radijacije faktorom $f_m(a) = \rho_m / (\rho_r + \rho_m)$ ili $f_m(a)^2$, mogu li realizacije istovremeno pogoditi današnju $\Omega_{\Lambda,0} \approx 0.685$, Planck CMB granicu ($\Omega_\Lambda(z_{\text{CMB}}) < 2\%$, $|\delta\theta_*/\theta_*| < 0.1\%$) i DESI/Pantheon+ krivu $d_L(z), H(z)$ — i da li prirodno reprodukuju DESI naznaku dinamičke tamne energije $(w_0 > -1, w_a < 0)$ sa fantomskim prelazom?
   - *Kontrolni idealizovani test (G1-D):* Čak i ako nepoznati UV mehanizam identički ugasi $\Lambda \equiv 0$ za čitav rani svemir ($z > 10$), može li čist skalirajući zakon $\rho_\Lambda \propto X/\sqrt{V_4}$ na $z < 10$ proći BAO/SNe i integrisani $\theta_*$?
   - *Modelno-nezavisna granica šuma (G1-C):* Kolika je maksimalna dozvoljena amplituda kauzalno-skupnih fluktuacija $\alpha_{\text{noise}}$ superponiranih na konstantnu $\Lambda_{\text{bare}}$ pre nego što razbiju Planck $\theta_*$, i može li ta amplituda objasniti DESI signal?
2. **[P] G2 — Realistična mapa eksperimentalne izvodljivosti BMV testa gravitacione spregnutosti (O3):**
   - Kada se u tačnu $4\times 4$ Lindbladovu jednačinu iz Faze E1 uključe **svi realni mikroskopski kanali dekoherencije u SI jedinicama** (sudari sa preostalim He gasom sa punim kvantnim presekom ekstinkcije $2\pi R^2$, tačni Plank-Kirhofovi integrali Rejlijevog rasejanja, apsorpcije i unutrašnje termalne emisije fotona, kao i Kazimirovo-Polderovo EM rasejanje sa i bez superprovodnog štita), gde tačno leže eksperimentalne granice $(P_{\max}(m), T_{\text{int,max}}(m), \tau_{\text{opt}}(m))$ za merljivu gravitacionu spregnutost ($\mathcal{N} \ge 0.05$) i za nadmašivanje KTM praga klasične gravitacije ($\Gamma_{\text{tot}} < 2\chi$)?

---

## 2. Premise: šta je uvedeno spolja, a šta je izvedeno

| Komponenta | Uvedeno spolja kao ulaz / pretpostavka | Strogo izvedeno matematički i numerički |
|---|---|---|
| **G1-0 (Kosmološko skaliranje)** | Ravna FLRW pozadina sa Planck 2018 bazom ($\Omega_{m,0}=0.315$, $\Omega_{r,0}=9.15\times 10^{-5}$, $z_{\text{CMB}}=1089.9$, $R_b = 680$). | Tačne bezdimenzione vrednosti $3H^2\sqrt{V_4}$ duž čitave kosmičke istorije: analitički $\frac{3}{4}\sqrt{\frac{8\pi}{105}} = 0.3669$ (radijacija) i $\frac{4}{3}\sqrt{\frac{3\pi}{55}} = 0.5519$ (materija), potvrđeno numerički do 4 cifre; tačna vrednost $f_m(z_{\text{CMB}}) = 0.7602$. |
| **G1-A, B, D, C (Ansambli)** | Ornstein–Uhlenbeckov stohastički proces $X_{\text{ou}}$ u $\ln V_4$ (sporo $\gamma_{\text{ou}}=0.04$ i brzo $\gamma_{\text{ou}}=0.25$ dekorisanje) i faktori potiskivanja $f_m$, $f_m^2$ ili kasni prekidač ($z<10$). | Tačna nelinearna povratna integracija $H(a)$, $V_4(a)$, $r_s(z_*)$, $\theta_*$, $d_L(z)$, $H(z)$, CPL fit $(w_0, w_a)$ i stope preživljavanja kroz $32\,000$ realizacija (G1-A/B/D) i $14\,000$ realizacija (G1-C). |
| **G2 (BMV mikrofizika)** | Materijalne konstante dijamanta ($\rho_d = 3510\ \mathrm{kg/m^3}$, $\varepsilon_r = 5.7$, $\operatorname{Im}\frac{\varepsilon-1}{\varepsilon+2} = 10^{-4}$ u dalekom IR, $m_{\text{He}} = 6.646\times 10^{-27}\ \mathrm{kg}$), maksimalno vreme slobodnog pada $\tau_{\max} = 2.5\ \mathrm{s}$, geometrija sa i bez superprovodnog štita debljine $W = 1\ \mu\mathrm{m}$. | Dve **od mase nezavisne** Kazimirovo-Polderove granice ($d_{\text{CP}}$ i $d_{\text{štit}}$), tačne stope dekoherencije integrisane bez aproksimacija, tačna $4\times 4$ negativnost $\mathcal{N}(\tau)$, otkriće optimalnog Belovog vremena $\tau_{\text{opt}} = \min(\tau_{\max}, \pi/(4\chi))$, bisekcijske granice $P_{\max}(m)$ i $T_{\text{int,max}}(m)$, i KTM margina $2\chi/\Gamma_{\text{tot}}$. |

---

## 3. Jednačine sa eksplicitnim simbolima i SI jedinicama

### 3.1. Kosmološke jednačine i 4-zapremina prošlog svetlosnog konusa (G1)

U jedinicama $c = 1, H_0^{\text{ref}} = 1$ (bezdimenziono $H/H_0$ i $H_0^4 V_4$), tačna 4-zapremina prošlog svetlosnog konusa u ravnoj FLRW metrici je:
$$V_4(t) = \frac{4\pi}{3} \int_0^t a(t')^3 \left[\eta(t) - \eta(t')\right]^3 dt', \qquad \eta(t) = \int_0^t \frac{dt'}{a(t')}.$$
U asimptotskim čistim epohama ova integracija daje **tačne analitičke identitete** **[F]**:
$$V_4^{\text{rad}}(t) = \frac{8\pi}{105}\,t^4 \implies 3 H^2 \sqrt{V_4}\Big|_{\text{rad}} = \frac{3}{4}\sqrt{\frac{8\pi}{105}} = 0.36693,$$
$$V_4^{\text{mat}}(t) = \frac{3\pi}{55}\,t^4 \implies 3 H^2 \sqrt{V_4}\Big|_{\text{mat}} = \frac{4}{3}\sqrt{\frac{3\pi}{55}} = 0.55194.$$

Modifikovana Fridmanova jednačina za testirane modele (u bezdimenzionoj normalizaciji $\rho_{\Lambda} \equiv \Lambda/(3 H_0^2)$) glasi **[P]**:
$$H^2(a) = \frac{\Omega_{r,0}}{a^4} + \frac{\Omega_{m,0}}{a^3} + \rho_\Lambda(a), \qquad \rho_\Lambda(a) = \rho_{\Lambda,\text{bare}} + \frac{\alpha_L}{3}\, S(a)\, \frac{X_{\text{ou}}(V_4)}{\sqrt{V_4(a)}},$$
gde je $f_m(a) = \frac{\Omega_{m,0} a^{-3}}{\Omega_{r,0} a^{-4} + \Omega_{m,0} a^{-3}} = (1 + a_{\text{eq}}/a)^{-1}$, a faktori potiskivanja su $S(a) = f_m(a)$ (G1-A), $f_m(a)^2$ (G1-B), $\frac{1}{2}[1 + \tanh(3\ln(a/a_{\text{sw}}))]$ sa $z_{\text{sw}} = 10$ (G1-D), odnosno $\rho_{\Lambda,\text{bare}} = \Omega_{\Lambda,0} = 0.6849$ u modelno-nezavisnom testu šuma (G1-C1: $S=1$, G1-C2: $S=f_m^2$). Efektivna jednačina stanja u Chevallier–Polarski–Linder (CPL) parametrizaciji $w(a) = w_0 + w_a(1-a)$ fituje se metodom najmanjih kvadrata na intervalu $a \in [0.4, 1.0]$ ($z \in [0, 1.5]$) iz tačne relacije:
$$\ln\frac{\rho_\Lambda(a)}{\rho_\Lambda(1)} = -3(1 + w_0)\ln a + 3 w_a(a - 1 - \ln a).$$

### 3.2. Mikroskopski kanali dekoherencije i Kazimirovo-Polderove granice za BMV (G2, SI jedinice)

Za dve dijamantske sfere mase $m$ [$\mathrm{kg}$] i poluprečnika $R = (3m / (4\pi\rho_d))^{1/3}$ [$\mathrm{m}$] u kolinearnoj superpoziciji razmaka $\Delta x$ [$\mathrm{m}$] i minimalne distance $d_{\min}$ [$\mathrm{m}$], sa Klauzijus–Mosotijevim faktorom $\mathcal{K} = \frac{\varepsilon_r - 1}{\varepsilon_r + 2} = 0.6104$:

1. **Gravitaciona brzina sprezanja** $\chi$ [$\mathrm{s}^{-1}$] i **optimalno Belovo vreme** $\tau_{\text{opt}}$ [$\mathrm{s}$]:
   $$\chi = \frac{G m^2}{4\hbar}\left(\frac{1}{d_{\min}} + \frac{1}{d_{\min}+2\Delta x} - \frac{2}{d_{\min}+\Delta x}\right), \qquad \tau_{\text{opt}} = \min\!\left(\tau_{\max},\ \frac{\pi}{4\chi}\right),$$
   gde se pri $\tau = \pi/(4\chi)$ postiže maksimalno Belovo sprezanje ($\Delta\Phi_{\text{ent}} = 4\chi\tau = \pi$, $\mathcal{N}_{\text{ideal}} = 0.5$).
2. **Dve od mase nezavisne Kazimirovo-Polderove granice** **[F]**:
   - *Nezaštićeni sfera–sfera potencijal:* Pošto su i $V_{\text{CP}} \propto R^6/d^7$ i $V_{\text{grav}} \propto m^2/d \propto R^6/d$ proporcionalni sa $m^2$, njihov odnos zavisi samo od gustine $\rho_d$ i $\mathcal{K}$:
     $$\frac{V_{\text{CP}}}{V_{\text{grav}}} = \left(\frac{d_{\text{CP}}}{d_{\min}}\right)^6, \qquad d_{\text{CP}} = \left[\frac{23\hbar c}{4\pi G}\left(\frac{3}{4\pi\rho_d}\right)^2 \mathcal{K}^2\right]^{1/6} = 106.9\ \mu\mathrm{m}.$$
   - *Superprovodni štit (sfera–ploča lokalno privlačenje, van de Kamp et al. 2020):* Uzemljena ploča debljine $W = 1\ \mu\mathrm{m}$ u sredini ($z_{\text{gap}} = (d_{\min} - W)/2$) uklanja međusobnu EM spregnutost ($V_{\text{CP},AB} = 0$), ali privlači svaku sferu lokalnim ubrzanjem koje je takođe **nezavisno od mase $m$**:
     $$a_{\text{CP}}(z_{\text{gap}}) = \frac{3\hbar c}{2\pi z_{\text{gap}}^5}\frac{3}{4\pi\rho_d}\,\mathcal{K}, \qquad \delta z_{\text{plate}}(\tau) = \frac{1}{2}a_{\text{CP}}\tau^2.$$
3. **Kvantno rasejanje rezidualnog He-4 gasa** ($\lambda_{\text{dB}} \approx 0.9\ \mathrm{nm} \ll R \ll \Delta x$, uključen difrakcioni paradoks ekstinkcije $\sigma_{\text{tot}} = 2\pi R^2$) **[F]**:
   $$\Gamma_{\text{gas}} = \frac{P_{\text{gas}}}{k_B T_{\text{env}}}\sqrt{\frac{8 k_B T_{\text{env}}}{\pi m_{\text{He}}}}\,(2\pi R^2) \quad [\mathrm{s}^{-1}].$$
4. **Tačni Plank–Kirhofovi integrali termalnih fotona** (Rejlijevo rasejanje okoline $T_{\text{env}}$, apsorpcija $T_{\text{env}}$ i unutrašnja emisija $T_{\text{int}}$; $\kappa \equiv \frac{k_B T \Delta x}{\hbar c}$) **[F]**:
   $$\Gamma_{\text{scatt}}(T_{\text{env}}) = \frac{8}{3\pi} c R^6 \mathcal{K}^2 \left(\frac{k_B T_{\text{env}}}{\hbar c}\right)^7 \int_0^\infty \frac{x^6}{e^x - 1}\left[1 - \operatorname{sinc}(\kappa_{\text{env}} x)\right] dx,$$
   $$\Gamma_{\text{abs/em}}(T) = \frac{4}{\pi} c R^3 \operatorname{Im}\!\left(\frac{\varepsilon - 1}{\varepsilon + 2}\right) \left(\frac{k_B T}{\hbar c}\right)^4 \int_0^\infty \frac{x^3}{e^x - 1}\left[1 - \operatorname{sinc}(\kappa x)\right] dx.$$
5. **Tačna $4\times 4$ Lindbladova matrica gustine i KTM prag** **[F]**:
   $$\rho_{ab, a'b'}(\tau) = \frac{1}{4}\exp\!\left[i(\omega_{ab} - \omega_{a'b'})\tau - \Gamma_{\text{tot}}\left(\delta_{a\neq a'} + \delta_{b\neq b'}\right)\tau\right], \qquad \Gamma_{\text{tot}} = \Gamma_{\text{gas}} + \Gamma_{\text{scatt}} + \Gamma_{\text{abs}} + \Gamma_{\text{em}}.$$
   Kvantna gravitacija stvara merljivu spregnutost ($\mathcal{N}(\tau) > 0$) i pobeđuje KTM granicu klasične LOCC gravitacije tačno kada je $\Gamma_{\text{tot}} < 2\chi$.

---

## 4. Numerički rezultati

### 4.1. Faza G1 — Kosmološki testovi revidirane *Everpresent $\Lambda$* (`sim/g1_everpresent_rev.cpp`)

#### Test G1-0: Tačno bezdimenziono skaliranje duž Planck $\Lambda$CDM putanje

| Epoha ($z$) | Faktor skale $a$ | $f_m(a)$ | $f_m(a)^2$ | $3H^2\sqrt{V_4}$ | $\Omega_{\Lambda,\Lambda\text{CDM}}$ |
|---|---|---|---|---|---|
| $z = 9995.6$ (radijacija) | $1.000\times 10^{-4}$ | $0.2562$ | $0.0656$ | $0.3959$ | $5.58\times 10^{-13}$ |
| $z = 3393.8$ ($z_{\text{eq}}$) | $2.946\times 10^{-4}$ | $0.5035$ | $0.2535$ | $0.4313$ | $2.80\times 10^{-11}$ |
| **$z = 1084.7$ (CMB $z_*$)** | **$9.210\times 10^{-4}$** | **$0.7602$** | **$0.5780$** | **$0.4809$** | **$1.29\times 10^{-9}$** |
| $z = 97.5$ (materija) | $1.015\times 10^{-2}$ | $0.9722$ | $0.9451$ | $0.5414$ | $2.21\times 10^{-6}$ |
| $z = 9.7$ (materija) | $9.348\times 10^{-2}$ | $0.9969$ | $0.9938$ | $0.5513$ | $1.77\times 10^{-3}$ |
| $z = 1.0$ | $5.016\times 10^{-1}$ | $0.9994$ | $0.9988$ | $0.6388$ | $2.15\times 10^{-1}$ |
| **$z = 0.0$ (danas)** | **$1.000$** | **$0.9997$** | **$0.9994$** | **$1.0521$** | **$0.6849$** |

**Ključni nalaz 1 (zašto $T^\mu{}_\mu / R$-potiskivanje ne spasava CMB):** Rekombinacija ($z_{\text{CMB}} \approx 1090$) dešava se *nakon* jednakosti materije i radijacije ($z_{\text{eq}} \approx 3440$), pa je svemir na CMB već **76% u eri materije** ($f_m = 0.760$, $f_m^2 = 0.578$). Potiskivanje u eri radijacije štiti BBN, ali ostavlja $58\%\text{–}76\%$ fluktuacije potpuno živim na CMB.

#### Testovi G1-A, G1-B i G1-D: Ansambli čistih $1/\sqrt{V_4}$ modela ($N = 2000$ svemira po tački)

| Model i parametri | $\alpha_L$ | Prež. (%) | $\Omega_{\Lambda,0} \in [.6,.76]$ | +EDE $<2\%$ | +$\theta_*<1\%$ | +$d_L<2\%$ | +Planck $0.1\%$ | Medijana (EDE, $\theta_*$, $d_L$) | $\langle w_0 \rangle$ | $\langle w_a \rangle$ |
|---|---|---|---|---|---|---|---|---|---|---|
| **G1-A1** ($f_m$, $\gamma=0.04$) | $0.30$ | $99.7\%$ | $7.5\%$ | $0.15\%$ | $0.00\%$ | **$0.00\%$** | **$0.00\%$** | $(34.6\%, 30.5\%, 18.0\%)$ | $-0.07$ | $-0.15$ |
| **G1-A2** ($f_m$, $\gamma=0.25$) | $0.40$ | $43.6\%$ | $3.8\%$ | $0.10\%$ | $0.00\%$ | **$0.00\%$** | **$0.00\%$** | $(37.4\%, 13.0\%, 14.7\%)$ | $-0.11$ | $-0.12$ |
| **G1-B** ($f_m^2$, $\gamma=0.25$) | $0.25$ | $95.9\%$ | $4.5\%$ | $0.40\%$ | $0.05\%$ | **$0.00\%$** | **$0.00\%$** | $(20.9\%, 9.1\%, 13.9\%)$ | $-0.18$ | $-0.61$ |
| **G1-B** ($f_m^2$, $\gamma=0.25$) | $0.50$ | $25.3\%$ | $1.4\%$ | $0.10\%$ | $0.00\%$ | **$0.00\%$** | **$0.00\%$** | $(28.4\%, 13.9\%, 15.5\%)$ | $+0.52$ | $-2.28$ |
| **G1-D** ($\Lambda\equiv 0$ za $z>10$) | $0.30$ | $100.0\%$ | $8.3\%$ | $8.35\%$ | $0.15\%$ | **$0.00\%$** | **$0.00\%$** | $(0.00\%, 18.3\%, 15.3\%)$ | $-0.23$ | $+0.03$ |
| **G1-D** ($\Lambda\equiv 0$ za $z>10$) | $0.60$ | $88.8\%$ | $7.7\%$ | $7.65\%$ | $0.50\%$ | **$0.00\%$** | **$0.00\%$** | $(0.00\%, 10.9\%, 14.1\%)$ | $-0.10$ | $-0.50$ |
| **G1-D** ($\Lambda\equiv 0$ za $z>10$) | $1.00$ | $65.2\%$ | $4.5\%$ | $4.50\%$ | $0.25\%$ | **$0.00\%$** | **$0.00\%$** | $(0.00\%, 9.9\%, 15.4\%)$ | $+0.29$ | $-1.61$ |

**Ključni nalaz 2 (Strukturna opstrukcija jednačine stanja — `0 / 32,000` prolaza):** Čak i u idealizovanom modelu **G1-D** gde je rana tamna energija na CMB veštački jednaka **tačno nuli** (`EDE = 0.00%`), nijedan od $8\,000$ svemira ne prolazi istovremeno $d_L < 2\%$ i $\theta_* < 0.1\%$! Razlog je direktno vidljiv u koloni $\langle w_0 \rangle$: pošto u eri materije $1/\sqrt{V_4} \propto H^2 \propto a^{-3}$, čista $1/\sqrt{V_4}$ tamna energija u proseku **prati gustinu materije ($w_{\text{eff}} \approx -0.1$ do $-0.2$, a ne $-1$)**, razarajući i kasna BAO/SNe rastojanja ($d_L$ greška $14\%\text{–}15\%$) i integrisanu udaljenost do CMB ($|\delta\theta_*/\theta_*| \approx 10\%\text{–}18\%$).

#### Test G1-C: Modelno-nezavisni plafon za kauzalno-skupni šum ($\Lambda = \Lambda_{\text{bare}} + \delta\Lambda_{\text{CS}}$, $N = 1000$ po tački)

| $\alpha_{\text{noise}}$ | Nepotiskivan (G1-C1) RMS $|\delta\theta_*/\theta_*|$ | G1-C1 Prolaz Planck+DESI | $f_m^2$-potiskivan (G1-C2) RMS $|\delta\theta_*/\theta_*|$ | G1-C2 Prolaz Planck+DESI | RMS $d_L$ greška | RMS $|w_0 + 1|$ | RMS $|w_a|$ | Fantomski prelaz |
|---|---|---|---|---|---|---|---|---|
| $0.0005$ | $0.0529\%$ | $94.2\%$ | $0.0342\%$ | $99.2\%$ | $0.012\%$ | $0.001$ | $0.008$ | $70.7\%$ |
| **$0.0010$** | **$0.1034\%$** | **$67.4\%$** | $0.0689\%$ | $85.2\%$ | $0.024\%$ | $0.002$ | $0.017$ | $72.1\%$ |
| **$0.0020$** | $0.2117\%$ | $37.1\%$ | **$0.1364\%$** | **$53.6\%$** | $0.049\%$ | $0.005$ | $0.034$ | $73.8\%$ |
| $0.0050$ | $0.5429\%$ | $13.6\%$ | $0.3392\%$ | $22.9\%$ | $0.120\%$ | $0.012$ | $0.085$ | $73.1\%$ |
| $0.0100$ | $1.1040\%$ | $5.7\%$ | $0.6390\%$ | $12.6\%$ | $0.233\%$ | $0.026$ | $0.170$ | $73.2\%$ |
| $0.0200$ | $2.1290\%$ | $1.8\%$ | $1.2972\%$ | $3.7\%$ | $0.477\%$ | $0.052$ | $0.346$ | $71.7\%$ |
| **$0.0500$** | $5.1290\%$ | $0.3\%$ | **$3.4770\%$** | **$0.8\%$** | $1.249\%$ | **$0.172$** | **$1.056$** | **$67.9\%$** |

**Ključni nalaz 3 (Planck plafon i DESI test):** Čak i kada se kosmološka konstanta $\Lambda_{\text{bare}} = 0.6849$ zadaje „na poklon“, Planckova granica $|\delta\theta_*/\theta_*| < 0.1\%$ steže kauzalno-skupnu konstantu sprege na **$\alpha_{\text{noise}} \lesssim 1.0\times 10^{-3}$** (nepotiskivano) ili **$\alpha_{\text{noise}} \lesssim 1.5\times 10^{-3}$** ($f_m^2$-potiskivano) — gotovo **tri reda veličine ispod prirodne $O(1)$ Poasonove procene**. Štaviše, da bi stohastički šum objasnio DESI naznaku dinamičke tamne energije ($|w_0 + 1| \approx 0.17, |w_a| \approx 1.06$), potrebno je $\alpha_{\text{noise}} \approx 0.05$, ali to generiše **RMS $|\delta\theta_*/\theta_*| = 3.48\%$** ($35\times$ iznad Planck $3\sigma$ limita, prolaz $0.8\%$). U pojasu dozvoljenom Planckom ($\alpha_{\text{noise}} \le 1.5\times 10^{-3}$), indukovano odstupanje je $|w_0 + 1| \lesssim 0.004, |w_a| \lesssim 0.025$ — praktično nerazlučivo od čistog $\Lambda$CDM.

---

### 4.2. Faza G2 — Realistična mapa BMV izvodljivosti (`sim/g2_bmv_feasibility.cpp`)

#### Univerzalne Kazimirovo-Polderove granice za dijamant (nezavisne od mase $m$)
- **Nezaštićeni sfera–sfera uslov:** $V_{\text{CP}} = V_{\text{grav}}$ na $d_{\text{CP}} = 106.9\ \mu\mathrm{m}$; potiskivanje EM pozadine ispod $10\%$ zahteva $d_{\min} > 156.9\ \mu\mathrm{m}$, a ispod $1\%$ zahteva $d_{\min} > 230.4\ \mu\mathrm{m}$.
- **Superprovodni štit ($W = 1\ \mu\mathrm{m}$, $\tau = 2.5\ \mathrm{s}$):** Zahtev da lokalno Kazimirovo privlačenje ka ploči bude $\delta z_{\text{plate}} < 10\%\,z_{\text{gap}}$ daje donju granicu **$d_{\min} > 33.8\ \mu\mathrm{m}$** (na $d_{\min} = 50\ \mu\mathrm{m}$ lokalno skretanje je samo $\delta z_{\text{plate}} = 0.22\ \mu\mathrm{m} \approx 0.9\%\,z_{\text{gap}}$).

#### Test G2-1: Potpun mikroskopski budžet dekoherencije ($\tau_{\max} = 2.5\ \mathrm{s}$, optimalno Belovo vreme)

| Scenario | $\tau$ [s] | $\chi$ [$\mathrm{s}^{-1}$] | $\Gamma_{\text{gas}}$ [$\mathrm{s}^{-1}$] | $\Gamma_{\text{scatt}}$ [$\mathrm{s}^{-1}$] | $\Gamma_{\text{abs+em}}$ [$\mathrm{s}^{-1}$] | $\Gamma_{\text{tot}}$ [$\mathrm{s}^{-1}$] | $\Gamma/\chi$ | $\mathcal{N}(\tau)$ | Pobeda KTM? |
|---|---|---|---|---|---|---|---|---|---|
| **(A)** Nezašt. baza ($10^{-14}$ kg, $1$ K, $10^{-15}$ Pa) | $2.50$ | $3.14\times 10^{-2}$ | $2.56\times 10^{-2}$ | $1.01\times 10^{-8}$ | $4.47\times 10^{-4}$ | $2.60\times 10^{-2}$ | $0.830$ | $0.0427$ | **DA (IZVODLJIVO)** |
| **(B)** Topla sfera ($T_{\text{int}} = 5$ K) | $2.50$ | $3.14\times 10^{-2}$ | $2.56\times 10^{-2}$ | $1.01\times 10^{-8}$ | **$2.14$** | $2.16$ | $68.85$ | $0.0000$ | **NE (DEKOHER.)** |
| **(C)** Lošiji vakuum ($P = 10^{-13}$ Pa) | $2.50$ | $3.14\times 10^{-2}$ | **$2.56$** | $1.01\times 10^{-8}$ | $4.47\times 10^{-4}$ | $2.56$ | $81.56$ | $0.0000$ | **NE (DEKOHER.)** |
| **(D)** Krio-UHV ($10^{-14}$ kg, $0.15$ K, $10^{-16}$ Pa) | $2.50$ | $3.14\times 10^{-2}$ | $6.61\times 10^{-3}$ | $4.09\times 10^{-16}$ | $3.56\times 10^{-6}$ | $6.61\times 10^{-3}$ | $0.211$ | $0.0688$ | **DA (IZVODLJIVO)** |
| **(E)** Teža sfera ($5\times 10^{-14}$ kg, $0.15$ K, $10^{-16}$ Pa) | **$1.00$** | $7.85\times 10^{-1}$ | $1.93\times 10^{-2}$ | $1.02\times 10^{-14}$ | $1.78\times 10^{-5}$ | $1.93\times 10^{-2}$ | **$0.025$** | **$0.4809$** | **DA (IZVODLJIVO)** |
| **(F)** Štit ($10^{-14}$ kg, $50\,\mu\mathrm{m}$, $1$ K, $10^{-15}$ Pa) | $2.50$ | $1.69\times 10^{-1}$ | $2.56\times 10^{-2}$ | $1.69\times 10^{-9}$ | $7.30\times 10^{-5}$ | $2.57\times 10^{-2}$ | **$0.152$** | **$0.3203$** | **DA (IZVODLJIVO)** |
| **(G)** Štit umereni vak. ($5\times 10^{-15}$ kg, $10^{-14}$ Pa) | $2.50$ | $4.22\times 10^{-2}$ | $1.61\times 10^{-1}$ | $4.23\times 10^{-10}$ | $2.25\times 10^{-4}$ | $1.61\times 10^{-1}$ | $3.827$ | $0.0000$ | **NE (DEKOHER.)** |

#### Test G2-2: Tačne eksperimentalne granice pri optimalnom Belovom vremenu $\tau_{\text{opt}}$ (zahtev $\mathcal{N}(\tau_{\text{opt}}) \ge 0.05$)

| Konfiguracija | Masa $m$ [kg] | $R$ [$\mu\mathrm{m}$] | $\chi$ [$\mathrm{s}^{-1}$] | $\tau_{\text{opt}}$ [s] | $\Delta\Phi_{\text{ent}}$ [rad] | $P_{\max}$ (@$1\ \mathrm{K}$) | $T_{\text{int,max}}$ (@$10^{-16}\ \mathrm{Pa}$) | KTM margina ($2\chi/\Gamma$ @krio) |
|---|---|---|---|---|---|---|---|---|
| **Nezaštićeno ($200\,\mu\mathrm{m}$)** | $2\times 10^{-15}$ | $0.51$ | $1.26\times 10^{-3}$ | $2.500$ | $0.013$ | neizvodljivo | neizvodljivo | $1.1\times$ |
| Nezaštićeno ($200\,\mu\mathrm{m}$) | $5\times 10^{-15}$ | $0.70$ | $7.85\times 10^{-3}$ | $2.500$ | $0.078$ | neizvodljivo | neizvodljivo | $3.8\times$ |
| **Nezaštićeno ($200\,\mu\mathrm{m}$)** | **$1\times 10^{-14}$** | **$0.88$** | **$3.14\times 10^{-2}$** | **$2.500$** | **$0.314$** | **$7.89\times 10^{-16}\ \mathrm{Pa}$** | **$2.01\ \mathrm{K}$** | **$9.5\times$** |
| Nezaštićeno ($200\,\mu\mathrm{m}$) | $3\times 10^{-14}$ | $1.27$ | $2.83\times 10^{-1}$ | $2.500$ | $2.825$ | $5.39\times 10^{-15}\ \mathrm{Pa}$ | $2.80\ \mathrm{K}$ | $41.1\times$ |
| **Nezaštićeno ($200\,\mu\mathrm{m}$)** | **$1\times 10^{-13}$** | **$1.89$** | **$3.14$** | **$0.250$** | **$\pi\ (3.142)$** | **$2.44\times 10^{-14}\ \mathrm{Pa}$** | **$3.43\ \mathrm{K}$** | **$204.4\times$** |
| **Sa štitom ($50\,\mu\mathrm{m}$)** | $2\times 10^{-15}$ | $0.51$ | $6.75\times 10^{-3}$ | $2.500$ | $0.068$ | neizvodljivo | neizvodljivo | $6.0\times$ |
| **Sa štitom ($50\,\mu\mathrm{m}$)** | **$5\times 10^{-15}$** | **$0.70$** | **$4.22\times 10^{-2}$** | **$2.500$** | **$0.422$** | **$2.45\times 10^{-15}\ \mathrm{Pa}$** | **$3.56\ \mathrm{K}$** | **$20.3\times$** |
| **Sa štitom ($50\,\mu\mathrm{m}$)** | **$1\times 10^{-14}$** | **$0.88$** | **$1.69\times 10^{-1}$** | **$2.500$** | **$1.688$** | **$8.54\times 10^{-15}\ \mathrm{Pa}$** | **$4.29\ \mathrm{K}$** | **$51.1\times$** |
| Sa štitom ($50\,\mu\mathrm{m}$) | $3\times 10^{-14}$ | $1.27$ | $1.52$ | $0.517$ | $\pi\ (3.142)$ | $2.64\times 10^{-14}\ \mathrm{Pa}$ | $4.90\ \mathrm{K}$ | $220.9\times$ |
| **Sa štitom ($50\,\mu\mathrm{m}$)** | **$1\times 10^{-13}$** | **$1.89$** | **$16.88$** | **$0.047$** | **$\pi\ (3.142)$** | **$1.32\times 10^{-13}\ \mathrm{Pa}$** | **$6.05\ \mathrm{K}$** | **$1100.0\times$** |

**Ključni nalaz 4 (Optimalno Belovo vreme i izbegavanje $2k\pi$ čvorova rasplitanja):** Naše inicijalno pokretanje pri fiksnom $\tau = 2.5\ \mathrm{s}$ otkrilo je važan fizički efekat: pri $m = 10^{-13}\ \mathrm{kg}$ ($200\,\mu\mathrm{m}$), gravitaciona faza za $2.5\ \mathrm{s}$ dostiže $\Delta\Phi_{\text{ent}} = 31.39\ \mathrm{rad} \approx 10\pi$, tačno pogađajući čvor potpunog **rasplitanja** ($\sin(5\pi) \approx 0$)! Skraćenjem interferometrije na optimalno Belovo vreme $\tau_{\text{opt}} = \pi/(4\chi)$ ($0.250\ \mathrm{s}$ bez štita, samo **$47\ \mathrm{ms}$ sa štitom**!) istovremeno se hvata maksimalna Belova spregnutost i skraćuje vreme akumulacije dekoherencije proporcionalno sa $m^{-2}$, relaksirajući vakuumski zahtev na **$1.32\times 10^{-13}\ \mathrm{Pa}$** i unutrašnju temperaturu na **$6.05\ \mathrm{K}$** uz KTM marginu od **$1100\times$**!

---

## 5. Poređenje sa GR/QFT i savremenim opažanjima i eksperimentima

- **G1 naspram Planck 2018 + DESI 2024–2026 + Pantheon+ [F]:** Rezultati G1 daju najstrožu kvantitativnu dijagnozu Sorkinove *Everpresent $\Lambda$* hipoteze u ovom projektu. Dok su raniji radovi (Ahmed–Dodelson–Greene–Sorkin 2004; Zwane–Afshordi–Sorkin 2018; Das–Nasiri–Yazdi 2023) isticali tenziju sa CMB ranom tamnom energijom, naš test **G1-D** dokazuje da čak ni potpuno gašenje rane tamne energije ($z > 10$) ne spasava čist $1/\sqrt{V_4}$ model zbog praćenja materije ($\langle w_0 \rangle \approx -0.1$ do $-0.2$). A test **G1-C** zatvara i spekulaciju da bi kauzalno-skupni šum oko $\Lambda_{\text{bare}}$ mogao objasniti DESI naznaku dinamičke tamne energije: amplituda potrebna za DESI ($\alpha_{\text{noise}} \approx 0.05$) 35 puta probija Planckovu granicu na $\theta_*$.
- **G2 naspram literature o BMV eksperimentu (Bose et al. 2017; van de Kamp et al. 2020; Rijavec et al. 2021; Schut et al. 2022–2025) [F]:** Naš nezavisni C++17 proračun sa egzaktnim Plank–Kirhofovim integralima i kvantnim presekom $2\pi R^2$ potvrđuje i pooštrava glavne nalaze literature:
  1. Superprovodni štit (van de Kamp et al. 2020) za $m = 10^{-14}\ \mathrm{kg}$ relaksira vakuumski zahtev za faktor **$10.8\times$** ($7.9\times 10^{-16} \to 8.5\times 10^{-15}\ \mathrm{Pa}$) i više nego udvostručuje dozvoljenu temperaturu dijamanta ($2.01 \to 4.29\ \mathrm{K}$).
  2. Dva dominantna realna uska grla su **unutrašnja temperatura sfere** (zbog strmog $T_{\text{int}}^6$ / $T_{\text{int}}^4$ skoka termalne emisije — na $5\ \mathrm{K}$ spregnutost potpuno nestaje u nezaštićenoj konfiguraciji!) i **stvaranje makroskopske Štern–Gerlah superpozicije** $\Delta x \sim 100\text{–}250\ \mu\mathrm{m}$ bez zagrevanja i bez spin-dekoherencije (koje postaje teže sa rastom mase $m \to 10^{-13}\ \mathrm{kg}$, pa je realna slatka tačka eksperimenta $m \in [1, 3]\times 10^{-14}\ \mathrm{kg}$ sa štitom).

---

## 6. Tabela testova i kriterijuma opovrgavanja (§22.6)

| Test | Predikcija modela | Kvantitativni rezultat (kod) | Empirijska granica | Status | Šta bi opovrglo | Izvor koda |
|---|---|---|---|---|---|---|
| **G1-0** | $T^\mu{}_\mu / R$ potiskuje $\Lambda$ na CMB | $f_m(z_{\text{CMB}})=0.760$, $f_m^2=0.578$, $3H^2\sqrt{V_4}=0.481$ | $z_{\text{eq}} \approx 3440 > z_{\text{CMB}} \approx 1090$ | **OPOVRGNUTO (motivacija)** | Nevažeća ako $z_{\text{eq}} < z_{\text{CMB}}$ (suprotno CMB) | [g1_everpresent_rev.cpp](../sim/g1_everpresent_rev.cpp) |
| **G1-A / B** | $f_m$ ili $f_m^2$-potiskivan *Everpresent $\Lambda$* prolazi CMB+BAO | **0 / 24\,000 (0.00%)** prolaza; med. $\theta_*$ greška $9\%\text{–}36\%$, $\langle w_0\rangle \in [-0.18, +0.52]$ | Planck $|\delta\theta_*/\theta_*|<0.1\%$, DESI $d_L < 2\%$ | **OPOVRGNUTO** | Pronalazak nenulte stope $>1\%$ bez finog podešavanja | [g1_everpresent_rev.cpp](../sim/g1_everpresent_rev.cpp) |
| **G1-D** | Idealizovano gašenje za $z>10$ spasava $1/\sqrt{V_4}$ | **0 / 8\,000 (0.00%)** prolaza; $d_L$ greška $14\%\text{–}15\%$, $\langle w_0\rangle \approx -0.1$ | Pantheon+/DESI $d_L < 2\%$, $w_0 \approx -1$ | **OPOVRGNUTO** | Opažanje $w(z) \approx 0$ za tamnu energiju (isključeno $>50\sigma$) | [g1_everpresent_rev.cpp](../sim/g1_everpresent_rev.cpp) |
| **G1-C** | Kauzalni šum oko $\Lambda_{\text{bare}}$ objašnjava DESI $(w_0, w_a)$ | Planck zahteva $\alpha_{\text{noise}} \le 1.5\times 10^{-3} \implies |w_0+1|\le 0.004$; DESI traži $\alpha\approx 0.05 \implies \delta\theta_*=3.5\%$ | Planck $3\sigma$: $0.1\%$; DESI: $|w_0+1|\sim 0.15\text{–}0.25$ | **OGRANIČENO ($\alpha \lesssim 1.5\times 10^{-3}$)** | Merenje korelisanog $\theta_*$ odstupanja ili nemogućnost $\Lambda_{\text{bare}}$ | [g1_everpresent_rev.cpp](../sim/g1_everpresent_rev.cpp) |
| **G2-1** | Kvantni BMV nadmašuje KTM prag uz realnu dekoherenciju | $m=10^{-14}$ kg, štit $50\,\mu\mathrm{m}$, $1$ K, $10^{-15}$ Pa: $\Gamma/\chi = 0.152 < 2$, $\mathcal{N} = 0.320$ | KTM prag $\Gamma < 2\chi$; $V_{\text{CP}} \to 0$ | **IZVODLJIVO (PROLAZI)** | Odsustvo spregnutosti ($\mathcal{N}=0$) pri potvrđenoj koherenciji $\Gamma < 0.2\chi$ opovrgava kvantnu gravitaciju! | [g2_bmv_feasibility.cpp](../sim/g2_bmv_feasibility.cpp) |
| **G2-2** | Optimalno $\tau_{\text{opt}}$ otvara laboratorijski prozor | Sa štitom ($10^{-14}\text{–}10^{-13}$ kg): $P_{\max} = 8.5\times 10^{-15}\text{–}1.3\times 10^{-13}\ \mathrm{Pa}$, $T_{\text{int,max}} = 4.3\text{–}6.1\ \mathrm{K}$ | Krio-UHV cilj $\sim 10^{-15}\ \mathrm{Pa}$, $T_{\text{int}} < 4\ \mathrm{K}$ | **PROZOR IDENTIFIKOVAN** | Nemogućnost postizanja $\Delta x \sim 100\,\mu\mathrm{m}$ bez $T_{\text{int}} > 6\ \mathrm{K}$ | [g2_bmv_feasibility.cpp](../sim/g2_bmv_feasibility.cpp) |

---

## 7. Status i sledeći koraci

- **Status Faze G:** **Završena i numerički verifikovana.**
  - **Otvoreni problem O2 (Everpresent $\Lambda$)** je sada kvantitativno zatvoren za celu klasu čistih $1/\sqrt{V_4}$ i $T^\mu{}_\mu$-potiskivanih modela: dodaju se **eliminisane tvrdnje #23 i #24** u Dosije v2.0 (čak ni gašenje na $z>10$ ne spasava $1/\sqrt{V_4}$ zbog $w_{\text{eff}} \approx 0$; a modelno-nezavisni plafon za kauzalno-skupni šum iznosi $\alpha_{\text{noise}} \lesssim 1.5\times 10^{-3}$, što isključuje objašnjenje DESI signala ovim mehanizmom).
  - **Otvoreni problem O3 (BMV izvodljivost)** je kvantitativno mapiran u SI jedinicama sa svim realnim kanalima dekoherencije, otkrivajući optimalnu radnu zonu ($m \in [1, 3]\times 10^{-14}\ \mathrm{kg}$ sa $1\ \mu\mathrm{m}$ superprovodnim štitom na $d_{\min} = 50\ \mu\mathrm{m}$, $P \lesssim 10^{-14}\ \mathrm{Pa}$, $T_{\text{int}} \lesssim 4.3\text{–}4.9\ \mathrm{K}$, KTM margina $51\times\text{–}221\times$).
- **Preostali suštinski frontovi za eventualnu Fazu H [O]:**
  1. **H1 (O1 — Dinamička 4D/2D zakrivljenost iz spregnutosti na kauzalnom skupu):** Proširiti F1 sa ravnog 1+1D kauzalnog dijamanta na **zakrivljenu** (de Siter / 2D dilaton / slabo zakrivljenu 3+1D) Poasonovu mrežu i proveriti da li varijacija odsečene Sorkin–Johnstonove entropije $\delta S_{\text{SJ}}$ zaista prati varijaciju Benincasa–Dowkerovog dejstva $\delta S_{\text{BD}}$ (direktan spoj Izlaza 2 i Izlaza 3!).
  2. **H2 (O3b — Kvantni šum kauzalnog dijamanta / GQuEST):** Numerički modelirati fazni šum interferometra (Verlinde–Zurek / GQuEST MHz spektar $S_h(f)$ naspram kvantnog šuma sačme i termalnog šuma ogledala) kao drugu, komplementarnu eksperimentalnu granu programa pored BMV-a.
