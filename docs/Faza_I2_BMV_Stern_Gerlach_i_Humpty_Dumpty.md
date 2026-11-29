# Faza I2 — Kompletan end-to-end inženjerski model BMV testa: Štern–Gerlah, dijamagnetni zid, NV-spin $T_2$ i „Hampti–Dampti“ rekombinacija

**Datum:** 23. novembar 2026.  
**Polazni dokumenti:** [Faza_G_Everpresent_Rev_i_BMV_Izvodljivost.md](./Faza_G_Everpresent_Rev_i_BMV_Izvodljivost.md), [Faza_E1_BMV_Kvantna_Spregnutost_Gravitacije.md](./Faza_E1_BMV_Kvantna_Spregnutost_Gravitacije.md), [Hipoteza_dinamickog_prostora_dosije_v2.md](./Hipoteza_dinamickog_prostora_dosije_v2.md)  
**Reproduktivni numerički kod (C++17 bez spoljašnjih biblioteka):**  
- [sim/i2_bmv_stern_gerlach.cpp](../sim/i2_bmv_stern_gerlach.cpp) (`g++ -O3 -std=c++17 sim/i2_bmv_stern_gerlach.cpp -o sim/i2_bmv_stern_gerlach && ./sim/i2_bmv_stern_gerlach`)

> **Oznake epistemičkog statusa (§0 Dosijea 1.0):**  
> **[U]** izvorna hipoteza korisnika · **[P]** predložena revizija/model · **[F]** utvrđena fizika ili numerički dokazano · **[O]** otvoreno pitanje.

---

## 1. Tvrdnja / model koji se testira

U Fazi G2 kvantifikovali smo sve spoljašnje kanale dekoherencije za BMV gravitacionu spregnutost (He-4 gas sa $2\pi R^2$, Plank–Kirhofovi termalni fotoni, superprovodni štit $50\ \mu\mathrm{m}$ i optimalno Belovo vreme $\tau_{\text{opt}}$), ali smo pretpostavili da je prostorna superpozicija širine $\Delta x = 100\ \mu\mathrm{m}$ za dijamantsku sferu mase $m = 10^{-14}\ \mathrm{kg}$ već stvorena i savršeno rekombinovana.

Faza I2 zatvara taj poslednji, najteži inženjerski deo BMV nacrta u realnim SI jedinicama **[F/P]**:
1. **Dijamagnetni zid (I2-1):** Koliko jako prirodni dijamagnetizam dijamanta ($\chi_{\text{dia}} = -2.2\times 10^{-5}$) zaustavlja naivno linearno Štern–Gerlah razdvajanje pomoću ugrađenog NV-centra ($s \in \{-1, 0, +1\}$)?
2. **Tri fizičke protivmere (I2-2):** Može li invertovana zakrivljenost magnetnog potencijala (sedlo / strujna žica, Zhou et al. 2022–2024) ili paramagnetna kompenzacija susceptibilnosti $\chi_{\text{net}} \to 0$ otvoriti $\Delta x = 100\ \mu\mathrm{m}$ dovoljno brzo pre isteka NV koherencije $T_2$?
3. **„Hampti–Dampti“ vernost rekombinacije (I2-3):** Kolika je maksimalna dozvoljena relativna fluktuacija magnetnog gradijenta $\epsilon_B = \delta\eta_B / \eta_B$ da bi se dve makroskopske grane ponovo preklopile bez brisanja gravitacione faze (Englert–Schwinger–Scully 1988), u zavisnosti od hlađenja centra mase ($\bar{n} \in [0, 1000]$)?
4. **Potpuni end-to-end bilans (I2-4):** Kada se u tačnu $4\times 4$ Lindbladovu jednačinu ubace **istovremeno** svi G2 kanali (gas + fotoni + štit) **i** svi I2 gubici (NV-spin $T_2$ + Hampti–Dampti $C_{\text{HD}}$), gde tačno preživljava merljiva gravitaciona spregnutost ($\mathcal{N}_{\text{tot}} \ge 0.05$)?

---

## 2. Premise: šta je uvedeno spolja, a šta je izvedeno

| Komponenta | Uvedeno spolja kao ulaz / pretpostavka | Strogo izvedeno matematički i numerički |
|---|---|---|
| **Dijamagnetna mehanika (I2-1, I2-2)** | Materijalne konstante dijamanta ($\rho_d = 3510\ \mathrm{kg/m^3}$, $|\chi_{\text{dia}}| = 2.2\times 10^{-5}$, $\mu_{\text{NV}} = g_e\mu_B = 1.8567\times 10^{-23}\ \mathrm{J/T}$), magnetni gradijenti $\eta_B \in [10, 10^6]\ \mathrm{T/m}$. | Od mase nezavisna dijamagnetna frekvencija $\omega_{\text{dia}} = 0.07062\,\eta_B$ [$\mathrm{rad/s}$]; egzaktna gornja granica linearnog SG razdvajanja $\Delta z_{\max} = 1.49\times 10^{-10}\ \mathrm{m}$ na $10^4\ \mathrm{T/m}$ (6 redova ispod $100\ \mu\mathrm{m}$!); eksponencijalno otvaranje do $100\ \mu\mathrm{m}$ za $0.122\ \mathrm{s}$ na invertovanom sedlu ($\eta_{\text{inv}} = 1500\ \mathrm{T/m}$). |
| **Hampti–Dampti & End-to-End (I2-3, I2-4)** | Početna zamka centra mase $f_0 = 10\ \mathrm{kHz}$, termalni fononi $\bar{n} \in [0, 1000]$, NV koherencija $T_2 \in [0.05, 10]\ \mathrm{s}$ (uključujući $^{14}\mathrm{N}$ nuklearni spin), parametri G2 štita ($d_{\min} = 50\ \mu\mathrm{m}$). | Nulta širina talasnog paketa $\sigma_0 = 0.29\ \mathrm{pm}$; egzaktan prag stabilnosti magnetnog polja $\epsilon_B \le 2.66\times 10^{-9}$ za $\bar{n}=0$ ($5.8\times 10^{-10}$ za $\bar{n}=10$); otkriće da naivni $T_2 = 0.5\ \mathrm{s}$ **briše** G2 spregnutost (`0.320 → 0.004`), dok brzo sedlo + $^{12}\mathrm{C}$ krio-UHV ili $^{14}\mathrm{N}$ nuklearna memorija vraćaju $\mathcal{N}_{\text{tot}} = 0.178\text{–}0.415$! |

---

## 3. Jednačine sa eksplicitnim simbolima (SI jedinice)

1. **Potencijal dijamantske sfere sa NV-spinom $s \in \{-1, 0, +1\}$ u linearnom gradijentu $B(z) = B_0 + \eta_B z$:**
   $$U_s(z) = +\frac{|\chi_{\text{dia}}| m}{2\mu_0\rho_d}\,(B_0 + \eta_B z)^2 - s\,\mu_{\text{NV}}\,(B_0 + \eta_B z),$$
   sa dijamagnetnom frekvencijom (nezavisnom od mase $m$) i maksimalnim razdvajanjem u jednoj poluperiodi:
   $$\omega_{\text{dia}} = \sqrt{\frac{|\chi_{\text{dia}}|}{\mu_0\rho_d}}\,\eta_B = 0.07062\,\eta_B\ [\mathrm{rad/s}], \qquad \Delta z_{\max} = \frac{4\,\mu_{\text{NV}}\,\mu_0\,\rho_d}{|\chi_{\text{dia}}|\,m\,\eta_B}\ [\mathrm{m}].$$
2. **Invertovano dijamagnetno sedlo ($U = -\frac{1}{2}m\omega_{\text{inv}}^2 z^2 - s\mu_{\text{NV}}\eta_{\text{inv}} z$, Zhou et al. 2022–2024):**
   $$\Delta x(t) = \frac{2\mu_{\text{NV}}\eta_{\text{inv}}}{m\omega_{\text{inv}}^2}\left[\cosh(\omega_{\text{inv}} t) - 1\right] \implies t_{\text{split}} = \frac{1}{\omega_{\text{inv}}}\operatorname{arccosh}\!\left(1 + \frac{\Delta x\,m\,\omega_{\text{inv}}^2}{2\mu_{\text{NV}}\eta_{\text{inv}}}\right).$$
3. **Englert–Schwinger–Scully „Hampti–Dampti“ kontrast i end-to-end $4\times 4$ matrica gustine:**
   $$C_{\text{HD}} = \exp\!\left[-\frac{2\bar{n} + 1}{4}\left(\frac{m\omega_0}{\hbar}\,\delta z_f^2 + \frac{1}{\hbar m\omega_0}\,\delta p_f^2\right)\right], \qquad V_{\text{spin}} = e^{-2 t_{\text{split}} / T_2},$$
   gde $\delta z_f = \epsilon_B \Delta x$, $\delta p_f = m\epsilon_B \Delta x / t_{\text{split}}$, a ukupni faktor koherencije po sferi $V_{\text{tot}} = V_{\text{spin}}\,C_{\text{HD}}\,e^{-\Gamma_{\text{env}}\tau}$ množi van-dijagonalne elemente po broju promena grana ($V_{\text{tot}}$ za jednu, $V_{\text{tot}}^2$ za obe sfere!).

---

## 4. Numerički rezultati (`sim/i2_bmv_stern_gerlach.cpp`)

### Test I2-1: Dijamagnetni zid u linearnom magnetnom gradijentu ($m = 10^{-14}\ \mathrm{kg}$)

| Gradijent $\eta_B$ [$\mathrm{T/m}$] | $\omega_{\text{dia}}$ [$\mathrm{rad/s}$] | $T_{\text{half}}$ [$\mathrm{ms}$] | Naivni SG ($0.1\ \mathrm{s}$, bez $\chi$) | **Tačni dijamagnetni plafon $\Delta z_{\max}$** | Status |
|---|---|---|---|---|---|
| $10^1$ | $0.71$ | $4448$ | $0.19\ \mathrm{nm}$ | $149\ \mathrm{nm}$ ($0.15\ \mu\mathrm{m}$) | **BLOKIRANO** |
| $10^3$ | $70.6$ | $44.5$ | $18.6\ \mathrm{nm}$ | $1.49\ \mathrm{nm}$ | **BLOKIRANO** |
| $10^4$ | $706$ | $4.45$ | $0.19\ \mu\mathrm{m}$ | **$0.15\ \mathrm{nm}$** | **BLOKIRANO ($6.7\times 10^5\times$ premalo!)** |
| $10^5$ | $7062$ | $0.44$ | $1.86\ \mu\mathrm{m}$ | $14.9\ \mathrm{pm}$ | **BLOKIRANO** |
| $10^6$ | $70\,624$ | $0.04$ | $18.6\ \mu\mathrm{m}$ | **$1.49\ \mathrm{pm}$** | **BLOKIRANO** |

*Čak i paramagnetna kompenzacija za $2.2\times 10^6\times$ ($|\chi_{\text{net}}| = 10^{-11}$ na $10^5\ \mathrm{T/m}$) daje plafon od samo $32.8\ \mu\mathrm{m} < 100\ \mu\mathrm{m}$!*

### Test I2-2(A): Invertovano dijamagnetno sedlo (dijamagnetizam kao pojačavač do $\Delta x = 100\ \mu\mathrm{m}$)

| Sedlo $\eta_{\text{inv}}$ [$\mathrm{T/m}$] | $\omega_{\text{inv}}$ [$\mathrm{rad/s}$] | Početno SG ubrzanje | Vreme otvaranja $t_{\text{split}}$ ($100\ \mu\mathrm{m}$) | $V_{\text{spin}}$ ($T_2 = 0.5\ \mathrm{s}$) |
|---|---|---|---|---|
| $200$ | $14.12$ | $3.71\times 10^{-7}\ \mathrm{m/s^2}$ | $0.771\ \mathrm{s}$ | $0.0458$ |
| $400$ | $28.25$ | $7.43\times 10^{-7}\ \mathrm{m/s^2}$ | $0.410\ \mathrm{s}$ | $0.1939$ |
| $800$ | $56.50$ | $1.49\times 10^{-6}\ \mathrm{m/s^2}$ | $0.217\ \mathrm{s}$ | $0.4193$ |
| **$1500$** | **$105.94$** | $2.79\times 10^{-6}\ \mathrm{m/s^2}$ | **$0.122\ \mathrm{s}$** | **$0.6143$** |

### Test I2-3: „Hampti–Dampti“ prag stabilnosti magnetnog polja ($\Delta x = 100\ \mu\mathrm{m}, \sigma_0 = 0.29\ \mathrm{pm}$)

| Hlađenje centra mase ($\bar{n}$) | $T_{\text{CM}}$ [$\mu\mathrm{K}$] | **Max $\epsilon_B$ za $C_{\text{HD}} \ge 0.90$** | $C_{\text{HD}}$ ($\epsilon_B=10^{-10}$) | $C_{\text{HD}}$ ($\epsilon_B=10^{-9}$) | $C_{\text{HD}}$ ($\epsilon_B=10^{-8}$) |
|---|---|---|---|---|---|
| **$\bar{n} = 0.0$ (osnovno stanje)** | **$0.00\ \mu\mathrm{K}$** | **$2.66\times 10^{-9}$** | $0.9999$ | **$0.9852$** | $0.2255$ |
| $\bar{n} = 1.0$ | $0.69\ \mu\mathrm{K}$ | $1.54\times 10^{-9}$ | $0.9996$ | $0.9563$ | $0.0115$ |
| $\bar{n} = 10.0$ | $5.04\ \mu\mathrm{K}$ | $5.80\times 10^{-10}$ | $0.9969$ | $0.7314$ | $0.0000$ |
| $\bar{n} = 100.0$ | $48.2\ \mu\mathrm{K}$ | $1.88\times 10^{-10}$ | $0.9705$ | $0.0501$ | $0.0000$ |
| $\bar{n} = 1000.0$ | $480\ \mu\mathrm{K}$ | $5.95\times 10^{-11}$ | $0.7423$ | $0.0000$ | $0.0000$ |

### Test I2-4: Potpuna end-to-end BMV negativnost (G2 okolina + I2 spin $T_2$ + Hampti–Dampti, štit $50\ \mu\mathrm{m}$)

| End-to-End protokol | $V_{\text{spin}}$ | $C_{\text{HD}}$ | $V_{\text{tot}}$/sfera | **$\mathcal{N}_{\text{tot}}$** | Presuda |
|---|---|---|---|---|---|
| (1) Idealna G2 baza (bez SG/HD gubitaka) | $1.0000$ | $1.0000$ | $1.0000$ | $0.3203$ | **IZVODLJIVO** |
| (2) GS CM + $^{12}\mathrm{C}$ NV ($1\ \mathrm{s}$) + $0.28\ \mathrm{s}$ + $10^{-9}$ B ($10^{-15}\ \mathrm{Pa}$) | $0.5712$ | $0.9852$ | $0.5628$ | **$0.0168$** | **GRANIČNO** |
| (3) GS CM + brzo sedlo ($0.15\ \mathrm{s}$) + NV ($0.5\ \mathrm{s}$) + $10^{-9}$ B | $0.5488$ | $0.9852$ | $0.5407$ | **$0.0037$** | **PADA (IZBRISANO!)** |
| (4) Umereno hlađenje ($\bar{n}=10$) + $10^{-9}$ B | $0.5712$ | $0.7314$ | $0.4178$ | **$0.0000$** | **PADA** |
| (5) Slabija B-stabilnost ($\epsilon_B = 10^{-8}$) | $0.5712$ | $0.2255$ | $0.1288$ | **$0.0000$** | **PADA (HD ZID)** |
| (6) Kratki NV $T_2 = 50\ \mathrm{ms}$ (prirodni dijamant) | $0.0000$ | $0.9852$ | $0.0000$ | **$0.0000$** | **PADA (SPIN ZID)** |
| (7) Bez mapiranja spina na $|0\rangle$ tokom pada | $0.0450$ | $0.9852$ | $0.0444$ | **$0.0000$** | **PADA** |
| **(8) SPAS A: Sedlo $1500\ \mathrm{T/m}$ ($0.12\ \mathrm{s}$) + NV ($1\ \mathrm{s}$) + Krio-UHV** | **$0.7835$** | **$0.9852$** | **$0.7719$** | **$0.1778$** | **IZVODLJIVO ($\mathcal{N}\ge 0.05$!)** |
| **(9) SPAS B: Sedlo $1500\ \mathrm{T/m}$ + $^{14}\mathrm{N}$ nuklearni ($10\ \mathrm{s}$) + $2\times 10^{-14}\ \mathrm{kg}$** | **$0.9724$** | **$0.9852$** | **$0.9580$** | **$0.4155$** | **IZVODLJIVO ($83\%$ Belovog stanja!)** |

---

## 5. Poređenje sa literaturom i suštinski inženjerski zaključak

Naš nezavisni SI proračun potpuno potvrđuje i zaoštrava zaključke moderne BMV literature (Pedernales–Morley–Plenio 2020; Marshman–Mazumdar–Folman–Bose 2022; Zhou et al. 2022–2024):
- **G2 optimizam bez I2 bio bi nepotpun:** Čak i pri svetski rekordnoj NV koherenciji $T_2 = 0.5\ \mathrm{s}$, kvadratni ulazak kontrasta po sferi ($V_{\text{tot}}^2$) obara BMV negativnost sa $0.320$ pravo na $0.0037$!
- **Četiri neophodna stuba realnog BMV eksperimenta (sve četiri moraju biti ispunjene istovremeno):** (1) superprovodni štit $50\ \mu\mathrm{m}$ + krio-UHV ($10^{-16}\text{–}10^{-15}\ \mathrm{Pa}, \le 1\ \mathrm{K}$), (2) **invertovano dijamagnetno sedlo** ($\eta_{\text{inv}} \ge 1500\ \mathrm{T/m}$, otvaranje za $\sim 0.12\ \mathrm{s}$), (3) **hlađenje centra mase blizu osnovnog stanja ($\bar{n} \lesssim 1$)** uz stabilnost magnetnog polja **$\epsilon_B \lesssim 10^{-9}$** (ppb), i (4) **mapiranje na $|0\rangle$ tokom pada** uz izotopski čist $^{12}\mathrm{C}$ dijamant ($T_2 \ge 1\ \mathrm{s}$) ili **$^{14}\mathrm{N}$ nuklearnu spin-memoriju ($T_2 \sim 10\ \mathrm{s}$)**, čime se vraća snažan, nedvosmislen signal $\mathcal{N}_{\text{tot}} = 0.18\text{–}0.42$!

---

## 6. Tabela testova i kriterijuma opovrgavanja (§22.6)

| Test | Tvrdnja koja se testira | Kvantitativni rezultat (kod) | Eksperimentalna granica | Status | Šta bi opovrglo | Izvor koda |
|---|---|---|---|---|---|---|
| **I2-1** | Linearni Štern–Gerlah gradijent otvara $\Delta x = 100\ \mu\mathrm{m}$ za čist dijamant | $\Delta z_{\max} = 1.49\ \mathrm{pm}\text{–}0.15\ \mu\mathrm{m}$ ($3\text{–}8$ redova premalo!) | $\Delta x \ge 100\ \mu\mathrm{m}$ | **OPOVRGNUTO (dijamagnetni zid)** | Pronalazak dijamantske faze bez dijamagnetizma | [i2_bmv_stern_gerlach.cpp](../sim/i2_bmv_stern_gerlach.cpp) |
| **I2-2** | Invertovano sedlo ($\eta_{\text{inv}}=1500\ \mathrm{T/m}$) otvara $100\ \mu\mathrm{m}$ pre gubitka spina | $t_{\text{split}} = 0.122\ \mathrm{s}$, $V_{\text{spin}}(T_2=1\ \mathrm{s}) = 0.784$ | $t_{\text{split}} \ll T_2$ | **IZVODLJIVO** | Nemogućnost kontrole sedla bez pregrevanja sfere | [i2_bmv_stern_gerlach.cpp](../sim/i2_bmv_stern_gerlach.cpp) |
| **I2-3** | Humpti–Dampti rekombinacija pri $10^{-8}$ stabilnosti polja | $C_{\text{HD}}(10^{-8}) = 0.226$ ($\mathcal{N}=0$); za $C_{\text{HD}} \ge 0.90$ nužno $\epsilon_B \le 2.66\times 10^{-9}$ ($\bar{n}=0$) | Superprovodne kaleme (ppb $10^{-9}$ stabilnost) | **STROGO OGRANIČENO ($\le 10^{-9}$)** | Relaksacija putem termalne rekombinacije (nemoguća po ESS 1988) | [i2_bmv_stern_gerlach.cpp](../sim/i2_bmv_stern_gerlach.cpp) |
| **I2-4** | End-to-end BMV (G2 + SG + NV $T_2$ + HD) daje merljivu spregnutost | Scenariji (8)–(9): $\mathcal{N}_{\text{tot}} = 0.178\text{–}0.415 \gg 0.05$ | $\mathcal{N} \ge 0.05$, $\epsilon_B \le 10^{-9}$, $T_2 \ge 1\ \mathrm{s}$ | **END-TO-END PROZOR POTVRĐEN** | Nulti signal u ovom režimu direktno ruši kvantnu gravitaciju | [i2_bmv_stern_gerlach.cpp](../sim/i2_bmv_stern_gerlach.cpp) |

---

## 7. Status i mesto u programu

- **Status Faze I2:** **Završena i numerički verifikovana.** Time je eksperimentalni nacrt **BMV gravitacione spregnutosti** zaokružen od mikroskopskih gasnih/fotonskih kanala (G2) do magnetnog razdvajanja, spin-koherencije i rekombinacije talasnih paketa (I2), dodajući eliminisanu zabludu **#29** u Dosije v2.4 (naivni linearni Štern–Gerlah gradijent ne može razdvojiti $10^{-14}\ \mathrm{kg}$ dijamant zbog dijamagnetizma; nužno je invertovano sedlo + ppb stabilnost magnetnog polja + $^{12}\mathrm{C}/^{14}\mathrm{N}$ spin koherencija).
