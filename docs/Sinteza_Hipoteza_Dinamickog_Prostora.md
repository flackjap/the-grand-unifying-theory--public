# Hipoteza dinamičkog prostora: Sintezni izveštaj istraživačkog programa (Faze A–H)

**Datum:** 22. novembar 2026.  
**Obim programa:** 8 istraživačkih faza (A–H), 10 tehničkih izveštaja, 15 samostalnih reproduktivnih C++17 simulacija, 26 formalno opovrgnutih hipoteza i zabluda.  
**Izvorni dokumenti:** [Dosije v1.0](./Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md) (kanonski početak, sačuvan neizmenjen) · [Dosije v2.2](./Hipoteza_dinamickog_prostora_dosije_v2.md) (završni tehnički registar).

> **Epistemički standard programa:** Svaka tvrdnja je razvrstana na **[U]** izvornu hipotezu, **[P]** teorijsku reviziju, **[F]** numerički ili analitički dokazanu činjenicu i **[O]** otvoreno pitanje. Ovaj dokument **ne predstavlja** potvrđenu zamenu za Opštu teoriju relativnosti (GR), već rigoroznu mapu onoga što matematički i empirijski opstaje, a šta neminovno pada kada se ideja „dinamičkog prostora“ provuče kroz najstrože savremene testove fizike.

---

## Apstrakt

Polazeći od četiri kanonska aksioma *Hipoteze dinamičkog prostora* — da su prostor i materija manifestacije iste dublje strukture, da je materija stabilna lokalizovana konfiguracija te strukture, te da gravitacija i rotacioni efekti izranjaju iz njenog kolektivnog odgovora — sproveli smo sistematsko teorijsko i numeričko ispitivanje kroz 15 nezavisnih C++17 simulacija. Pokazali smo da se naivne realizacije (jedno realno ili kompleksno skalarno polje, optički medijum promenljive brzine svetlosti, linearna tenzorska elastičnost prostora, pravilna kristalna rešetka, čisti $1/\sqrt{V_4}$ *Everpresent $\Lambda$* modeli tamne energije i naivni ravan-do-DC Verlinde–Zurek fazni šum) **strogo opovrgavaju** kombinacijom Derikove i Weinberg–Wittenove teoreme, principa ekvivalencije (MICROSCOPE), savijanja svetlosti (Cassini), perihela Merkura, brzine gravitacionih talasa (GW170817), kosmičkog mikrotalasnog zračenja (Planck CMB), barionskih akustičnih oscilacija (DESI) i LIGO O4 osetljivosti. Jedini preživeli teorijski okvir koji zadovoljava svih 8 empirijskih stubova GR jeste **sinteza kvantne spregnutosti (Džejkobsonova ravnoteža spregnutosti — Izlaz 2) i Lorenc-invarijantne diskretne Poasonove kauzalne mreže (Izlaz 3)**, gde smo numerički identifikovali tačnu otvorenu UV–IR tenziju zakrivljenog Sorkin–Johnstonovog vakuuma (Faza H1) i mapirali dva kvantitativna eksperimentalna fronta za narednu deceniju: **BMV gravitacionu spregnutost sa superprovodnim štitom** (Faza G2) i **GQuEST jednofotonsku MHz interferometriju** (Faza H2).

---

## 1. Polazna tačka i istraživačka metodologija

Polazni [Dosije v1.0](./Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md) formulisao je četiri radna aksioma **[U]**:
1. Prostor i materija su različiti oblici iste osnovne fizičke strukture.
2. Materija je stabilna, lokalizovana dinamička konfiguracija te strukture.
3. Masa i energija mere unutrašnju dinamiku i organizaciju tih konfiguracija.
4. Prisustvo lokalizovane konfiguracije menja svojstva okoline; gravitacija je kolektivni odgovor strukture, a rotacija stvara usmerene efekte.

Umesto filozofskih analogija, program je nametnuo **strogu hijerarhiju provera**: svaka verzija modela morala je da se zapiše kao zatvoren sistem jednačina, prođe nezavisnu numeričku simulaciju „od nule“ u C++17 (bez crnih kutija i spoljnih biblioteka), i izdrži suočavanje sa **8 empirijskih stubova GR** (Kevendiš/Eöt-Wash $1/r^2$, MICROSCOPE $|\eta|<2.7\times 10^{-15}$, Cassini $|\gamma-1|<2.3\times 10^{-5}$, Merkur/MESSENGER $|\beta-1|<8\times 10^{-5}$, GP-B/LARES gravitomagnetizam, dvostruki pulsar, GW170817 $|c_g/c_\gamma-1|<4.1\times 10^{-16}$ i kosmologija Planck/DESI).

---

## 2. Put kroz osam faza (A–H): Šta je dokazano, a šta opovrgnuto

### 2.1. Stabilna 3D materija i nastanak Njutnove gravitacije (Faze A & B)
- **Opovrgnuto [F]:** Jedno realno skalarno polje (§12.2) neminovno se rasipa u 3D prostoru (Derikova teorema); jedno kompleksno polje (Coleman Q-loptica) daje silu eksponencijalno kratkog dometa koja čak postaje odbojna na suprotnoj fazi ($\Delta\theta = \pi$).
- **Dokazano [F]:** Minimalni bezmaseni Friedberg–Lee–Sirlinov (M-FLS) model (kompleksno polje materije $\psi$ spregnuto sa bezmasenim realnim poljem okoline $\sigma$) daje **stabilne 3D lokalizovane solitone** bez veštačkog potencijala, tačan virijalni identitet jednakosti gravitacione i inercione mase ($4\pi K_\sigma C_\sigma / E = 1.000000$ kroz opseg masa od $16.5\times$), statičku $1/r^2$ silu ($E_{\text{int}}/E_N = 1.0000$, $F_z/F_N = 1.0030$) i realno-vremenski slobodni pad u 3+1D PDE simulaciji (`aRel/1PN = 0.9972`).
- **Dijagnoza [F]:** Znak 1PN korekcije otkrio je da je ovaj model u stvari **Nordströmova skalarna gravitacija**, što je direktno otvorilo test svetlosti u Fazi C1.

### 2.2. Svetlost, princip ekvivalencije, rotacija i prelaz na spin-2 (Faze C1 & C2)
- **Teorema C1 [F]:** Svaka Lorenc-invarijantna skalarna gravitacija u ravnom prostoru ima $\gamma_{\text{PPN}} = -1$ i proizvodi **tačno nulto savijanje svetlosti** (potvrđeno 2D talasnim paketom: $\Delta\theta/\Delta\theta_{\text{GR}} = 0.000$, naspram Cassini $\gamma = +1$).
- **Opovrgavanje optičkog medijuma [F]:** Pokušaj da se savijanje svetlosti „spasi“ promenljivom brzinom svetlosti $c_{\text{eff}} = c_s\sigma^2$ daje $\gamma = +1$, ali **katastrofalno ruši princip ekvivalencije** jer unutrašnja kinetička energija solitona teži više od potencijalne ($M_g/M_i = 1 + 4I_{\nabla f}/E \implies \eta = 0.2603$, četrnaest redova veličine iznad MICROSCOPE granice!) i uvodi privilegovani sistem mirovanja.
- **Tenzorski spin-2 i rotacija [F]:** Prelazak na spin-2 polje $h_{\mu\nu}$ spregnuto sa $T_{\mu\nu}$ solitona zadovoljava **Laueovu teoremu** ($\int T_{ii}/E \sim 10^{-10}$), tačan WEP ($1.000000$) i savijanje svetlosti ($\gamma = +1$). Konstruisani 3D toroidalni vrtložni solitoni ($m_\varphi = \pm 1, J_z = \pm Q$) daju tačno nulto skalarno povlačenje ($\sigma_{\text{odd}} \equiv 0$), ali **tačan neparni spin-2 gravitomagnetizam** ($h_{0\varphi} \propto r^{-2.001}$, GP-B precesija $0.985\times$, Mashhoonov efekat sata $0.984\times$, bez ikakvog viskoznog trenja: $\Delta E/E = 4.4\times 10^{-11}$).
- **Nužnost nelinearnosti [F]:** Čisto linearno spin-2 polje daje $+\frac{4}{3}\Delta\phi_{\text{GR}}$ za perihel Merkura ($\beta_{\text{PPN}} = 0$); tek nelinearna samosprega (koja vodi direktno u Ajnštajn–Hilbertovo dejstvo) vraća tačan GR ($1.0017$).

### 2.3. Weinberg–Wittenova barijera i pad pravilnih rešetki (Faze C3 & E2)
- **Weinberg–Wittenova teorema [F]:** Bezmaseni spin-2 graviton **ne može** izroniti kao vezano stanje u Lorenc-invarijantnom ravnom prostoru sa lokalnim tenzorom $T^{\mu\nu}$. Postoje samo tri formalna izlaza: (1) narušavanje UV Lorencove simetrije (rešetka), (2) odsustvo lokalnog bulk $T^{\mu\nu}$ (holografija / kvantna spregnutost), ili (3) odsustvo ravne pozadine (pozadinski nezavisna kauzalna struktura).
- **Opovrgavanje pravilne rešetke [F]:** Naša 3D Gu–Wen spin-2 rešetka daje 2 čista TT moda ($10^{-16}$ čistoća), ali zahteva tačno gejdž ograničenje $\Delta_i E_{ij}=0$ i puca na **Collinsovom problemu finog podešavanja** (1-petljne kvantne korekcije cepaju brzine vrsta na nivou $\sim 10^{-3}$, 12 redova veličine iznad GW170817 granice $4.1\times 10^{-16}$).
- **Rešenje diskretnosti bez narušavanja Lorencove simetrije (Faza E2) [F]:** **Poasonova kauzalna mreža** (nasumično raspoređeni događaji sa parcijalnim kauzalnim poretkom) čuva statističku Lorencovu invarijantnost pod bustom $\beta = 0.80$ (odnos $1.002$ naspram $2.000$ za rešetku), bez koordinata rekonstruiše dimenziju ($d = 1.997, 3.027, 4.051$) i sopstveno vreme, te daje Lorenc-invarijantan Dalamberov operator $\Box_{\text{CS}}$.

### 2.4. Geometrija iz kvantne spregnutosti i 8-stubni filter (Faza D)
- **Dokazano [F]:** Na kvantnim mrežama rastojanje izranja iz uzajamne informacije $I(i:j)$ ($R = 0.996$), 3D Srednickijev zakon površine daje $S/R^2 = 0.2969$ ($p = 2.009$), a 1D $c=1$ CFT sistem potvrđuje **Prvi zakon entropije spregnutosti** $\delta S_{\text{EE}}/\delta K = 1.0025\text{–}1.0156$ (temelj Džejkobsonovog izvođenja Ajnštajnovih jednačina iz ravnoteže spregnutosti).
- **8-stubni filter [F]:** Automatska provera svih 6 razvijenih modela odbacuje Modele (1)–(5); jedini pravac koji prolazi svih 8 empirijskih stubova GR je **ravnoteža spregnutosti (Izlaz 2)** spojena sa **Lorenc-invarijantnom kauzalnom strukturom (Izlaz 3)**.

### 2.5. Kosmološki testovi tamne energije — *Everpresent $\Lambda$* (Faze F2 & G1)
- **Opovrgnuta cela klasa čistih $1/\sqrt{V_4}$ modela [F]:** Zbog toga što je $3H^2\sqrt{V_4} = O(1)$ u svim epohama ($0.367$ u radijaciji, $0.552$ u materiji, $1.052$ danas), osnovni Sorkinov Model 1 i Model 2 imaju **0/2000** prolaza kroz Planck CMB + BAO. Čak ni potiskivanje tragom $T^\mu{}_\mu$ ($f_m$ ili $f_m^2$, jer je CMB na $z=1090$ već $76\%$ u eri materije!), pa **ni idealizovano gašenje $\Lambda \equiv 0$ za čitav rani svemir ($z > 10$)**, ne spasava model (**0/32\,000** prolaza): pošto $1/\sqrt{V_4} \propto H^2$ u eri materije, ovakva tamna energija prati materiju ($\langle w_0\rangle \approx -0.1$ do $-0.2$ umesto $-1$), izazivajući $14\%\text{–}15\%$ grešku u $d_L(z)$ i $10\%\text{–}18\%$ u $\theta_*$.
- **Modelno-nezavisna granica šuma i DESI [F]:** Čak i uz zadatu konstantnu $\Lambda_{\text{bare}}$, Planck $\theta_* < 0.1\%$ steže kauzalni šum na **$\alpha_{\text{noise}} \le 1.5\times 10^{-3}$** (gotovo 3 reda veličine ispod prirodne $O(1)$ procene), što daje $|w_0+1| \le 0.004$ i **isključuje** ovaj mehanizam kao objašnjenje DESI naznake dinamičke tamne energije.

### 2.6. Najdublji teorijski spoj — Zakrivljeni SJ vakuum (Faze F1 & H1)
- **Potvrđeno [F]:** Sorkin–Johnstonov (SJ) vakuum na Poasonovoj mreži je tačno bust-invarijantan (`diff = 0.00e+00`), dok na zakrivljenim $\mathrm{AdS}_2/\mathbb{M}_2/\mathrm{dS}_2$ skupovima koordinatno-nezavisni $R_{\text{BD}}^{(\epsilon)}$ ($r = +0.893$) i najduži lanac $L_{\max}$ ($0.9582$ vs $0.9578$, tačnost $0.04\%$) pouzdano mere zakrivljenost $R$ bez koordinata.
- **Tačno locirana otvorena prepreka [O/F]:** Pri egzaktno fiksiranoj fizičkoj zapremini ($\delta V = 0$), neodsečena UV entropija $S_{\text{raw}}$ opada sa $R$ ($-0.106$, saglasno Džejkobsonovom skupljanju granice), dok IR-odsečena entropija $S_{\text{SY}}$ pokazuje **suprotan pozitivan rast sa $R$** ($+0.0159$, $r = +0.867$, $3.9\sigma$) zbog pobuđenja $\alpha$-vakuuma u konačnom $\mathrm{dS}_2$ dijamantu. Time je precizno definisan poslednji fundamentalni teorijski zadatak programa: konstrukcija kovarijantnog 4D UV regulatora koji uklanja zakon zapremine, a čuva Hadamardov granični znak zakrivljenosti.

---

## 3. Dve mapirane eksperimentalne mete naredne decenije (Faze E1, G2 & H2)

1. **BMV gravitaciona spregnutost — univerzalan test kvantnosti gravitacije (Faze E1 & G2) [F]:**
   - Tačna 4-modelna provera (E1) dokazala je da srednje polje i klasična LOCC gravitacija (KTM) daju strogo $\mathcal{C} = 0$, dok su virtuelne petlje materije potisnute za $\ge 10^{39}$.
   - Uvođenjem svih realnih SI kanala dekoherencije (kvantni presek He gasa $2\pi R^2$, egzaktni Plank–Kirhofovi integrali fotona, i dve od mase nezavisne Kazimirovo-Polderove granice: $d_{\text{CP}} = 106.9\ \mu\mathrm{m}$ bez štita i $d_{\min} > 33.8\ \mu\mathrm{m}$ sa $1\ \mu\mathrm{m}$ superprovodnim štitom) i skraćivanjem interferometrije na **optimalno Belovo vreme** $\tau_{\text{opt}} = \min(2.5\ \mathrm{s}, \pi/(4\chi))$, dobijena je realna laboratorijska zona: **dijamantske sfere $m \in [1, 3]\times 10^{-14}\ \mathrm{kg}$ sa superprovodnim štitom na $d_{\min} = 50\ \mu\mathrm{m}$, vakuum $P \lesssim 8.5\times 10^{-15}\text{–}2.6\times 10^{-14}\ \mathrm{Pa}$, unutrašnja temperatura $T_{\text{int}} \lesssim 4.3\text{–}4.9\ \mathrm{K}$**, uz marginu **$51\times\text{–}221\times$ iznad KTM praga** klasične gravitacije.
2. **GQuEST MHz interferometrija — ciljani test kvantno-geometrijskog šuma (Faza H2) [F]:**
   - Naš SI budžet šuma pokazao je da **LIGO O4 već opovrgava** naivni ravan-do-DC Verlinde–Zurek model do $\alpha_{\text{VZ}} < 4.6\times 10^{-8}$.
   - Međutim, za **Fabry–Perot-potiskivane i MHz-pikovane Pixellon modele** (Model IV), jednofotonsko brojanje GQuEST-a ($L = 5\ \mathrm{m}$, $f \in [3, 8]\ \mathrm{MHz}$, kristalne prevlake ogledala, SNSPD $R_{\text{dark}} \le 0.01\ \mathrm{s}^{-1}$) radi **$26.4\times$ brže** od širokopojasnog homodina ($5\sigma$ za $15\ \mathrm{min}$ pri $\alpha_{\text{VZ}} = 1$) i za $100\ \mathrm{h}$ dostiže **$\alpha_{\min} = 0.088$** — više od $5\times$ osetljivije od LIGO O4.

---

## 4. Indeks kompletne arhive projekta

| Dokument / Kod | Tema |
|---|---|
| [Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md](./Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md) | Kanonski Dosije v1.0 (izvorne hipoteze i plan) |
| [Hipoteza_dinamickog_prostora_dosije_v2.md](./Hipoteza_dinamickog_prostora_dosije_v2.md) | Završni Dosije v2.2 (katalog svih 15 kodova i 26 eliminisanih zabluda) |
| [Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md](./Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md) · [e7_radial.cpp](../sim/e7_radial.cpp), [e7_two_body.cpp](../sim/e7_two_body.cpp) | Stabilni 3D M-FLS solitoni, $1/r^2$ sila i slobodni pad |
| [Faza_C1_Efektivna_Metrika_i_Svetlost.md](./Faza_C1_Efektivna_Metrika_i_Svetlost.md) · [c1_light_metric.cpp](../sim/c1_light_metric.cpp) | Teorema C1, savijanje svetlosti, pad optičkog skalara, spin-2 i Merkur |
| [Faza_C2_Rotacija_i_Gravitomagnetizam.md](./Faza_C2_Rotacija_i_Gravitomagnetizam.md) · [c2_rotation_fd.cpp](../sim/c2_rotation_fd.cpp) | 3D vrtložni solitoni i spin-2 gravitomagnetizam bez trenja |
| [Faza_C3_Weinberg_Witten_i_Emergentni_Spin2.md](./Faza_C3_Weinberg_Witten_i_Emergentni_Spin2.md) · [c3_emergent_spin2.cpp](../sim/c3_emergent_spin2.cpp) | Weinberg–Wittenova teorema, 3D Gu–Wen rešetka i GW170817 |
| [Faza_D_E_Spregnutost_Empirijski_Filter_i_Testovi.md](./Faza_D_E_Spregnutost_Empirijski_Filter_i_Testovi.md) · [d1_entanglement_geometry.cpp](../sim/d1_entanglement_geometry.cpp), [d2_phase_d_e_benchmark.cpp](../sim/d2_phase_d_e_benchmark.cpp) | Geometrija iz kvantne spregnutosti i 8-stubni filter |
| [Faza_E1_BMV_Kvantna_Spregnutost_Gravitacije.md](./Faza_E1_BMV_Kvantna_Spregnutost_Gravitacije.md) · [e1_bmv_entanglement.cpp](../sim/e1_bmv_entanglement.cpp) | 4-modelna BMV provera (kvantna vs klasična gravitacija) |
| [Faza_E2_Kauzalna_Mreza_i_Lorencova_Simetrija.md](./Faza_E2_Kauzalna_Mreza_i_Lorencova_Simetrija.md) · [e2_poisson_causal_network.cpp](../sim/e2_poisson_causal_network.cpp) | Poasonova kauzalna mreža i očuvanje Lorencove simetrije |
| [Faza_F_Sorkin_Spregnutost_i_Everpresent_Lambda.md](./Faza_F_Sorkin_Spregnutost_i_Everpresent_Lambda.md) · [f1_sorkin_entanglement.cpp](../sim/f1_sorkin_entanglement.cpp), [f2_everpresent_lambda.cpp](../sim/f2_everpresent_lambda.cpp) | Ravni SJ vakuum i opovrgavanje osnovne *Everpresent $\Lambda$* |
| [Faza_G_Everpresent_Rev_i_BMV_Izvodljivost.md](./Faza_G_Everpresent_Rev_i_BMV_Izvodljivost.md) · [g1_everpresent_rev.cpp](../sim/g1_everpresent_rev.cpp), [g2_bmv_feasibility.cpp](../sim/g2_bmv_feasibility.cpp) | Opovrgavanje revidirane *Everpresent $\Lambda$* i realna SI mapa BMV-a |
| [Faza_H_Zakrivljeni_SJ_i_GQuEST.md](./Faza_H_Zakrivljeni_SJ_i_GQuEST.md) · [h1_curved_sj_bd.cpp](../sim/h1_curved_sj_bd.cpp), [h2_gquest_interferometer.cpp](../sim/h2_gquest_interferometer.cpp) | Zakrivljeni SJ vakuum vs $R_{\text{BD}}$ i realistični GQuEST MHz budžet |
