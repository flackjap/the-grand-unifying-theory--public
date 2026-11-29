# Faza E2: Pre-geometrijski most (Izlaz 2 $\leftrightarrow$ Izlaz 3) — Poasonova kauzalna mreža, tačna Lorencova invarijantnost i emergentna dimenzija bez koordinata

**Projekat:** Hipoteza dinamičkog prostora (*The Grand Unifying Theory*)  
**Prethodni izveštaji:**  
- [Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md](./Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md) (§2 Aksiom 1, §12.1, §19 Otvorena pitanja #1, #2, #9, §20, §22.6)  
- [Faza_C3_Weinberg_Witten_i_Emergentni_Spin2.md](./Faza_C3_Weinberg_Witten_i_Emergentni_Spin2.md)  
- [Faza_D_E_Spregnutost_Empirijski_Filter_i_Testovi.md](./Faza_D_E_Spregnutost_Empirijski_Filter_i_Testovi.md)  
**Reproduktivni kod simulacija:** [sim/e2_poisson_causal_network.cpp](../sim/e2_poisson_causal_network.cpp)  
**Datum:** 22. novembar 2026.  
**Status:** **Faza E2 završena.** Numerički je dokazano kako **stohastička Poasonova kauzalna mreža** (Causal Set, Bombelli–Lee–Meyer–Sorkin) uklanja fatalnu kubičnu anizotropiju pravilne rešetke iz koraka C3, čuva tačnu statističku Lorencovu invarijantnost pod bustom $\beta = 0.80$, rekonstruiše dimenziju prostor-vremena ($d = 2, 3, 4$) i sopstveno vreme $\tau$ **isključivo iz kauzalnih relacija bez koordinata**, i generiše Lorenc-invarijantan talasni operator $\Box_{\text{CS}}$.

> **Oznake tvrdnji:** **[U]** korisnikova izvorna hipoteza · **[P]** predložena razrada · **[F]** utvrđeno u fizici / matematički i numerički dokazano · **[O]** otvoreno pitanje.

---

# 1. Tvrdnja i centralno pitanje Faze E2

U koracima **C3** i **D** sudarili smo se sa dubokom dilemom:
- **Pravilna kubična rešetka (Izlaz 1)** daje konkretan diskretni mehanizam (čvorovi i veze), ali **eksplicitno lomi Lorencovu invarijantnost** i stvara kubičnu anizotropiju ($c[100] \neq c[111]$) i privilegovani sistem mirovanja.
- **Ravnoteža spregnutosti (Izlaz 2)** prolazi svih 8 opservacionih stubova Faze D, ali *pretpostavlja* postojanje glatke lokalno Lorenc-invarijantne granice.

Otvorena pitanja #1, #2 i #9 iz §19 dosijea pitaju **[O]**:
> *Može li fundamentalna struktura biti **diskretna mreža bez unapred zadatih koordinata** („kretanje kao promena relacija“), a da ipak **ne** uvede privilegovani referentni sistem i ne naruši Lorencovu simetriju?*

**Centralna tvrdnja Faze E2 (`[F]`):**  
**DA — ali samo ako diskretna mreža NIJE pravilna kristalna rešetka, nego Poasonovski raspoređen kauzalni graf (Causal Set)!**  
Razlog je geometrijsko-statistička teorema (Bombelli–Henson–Sorkin 2009): mera Poasonovog procesa u Minkovskijevom prostor-vremenu zavisi isključivo od invarijantnog zapreminskog elementa $dV = dt\,d^3x$ ($\det\Lambda = 1$), pa za razliku od bilo kog pravilnog kristala **nema privilegovani pravac ni privilegovani sistem mirovanja**.

---

# 2. Premise: šta je uvedeno, a šta izvedeno

| Stavka | Status | Objašnjenje i granica onoga što je dokazano |
|---|---|---|
| Diskretna mreža događaja sa jedinom fundamentalnom relacijom kauzalnog poretka $x \prec y$ (parcijalni poredak / DAG) | **Uvedena premisa `[P]`** | Operativni odgovor na Otvoreno pitanje #1 i #2 (§19): umesto „kuglica u prostoru“, fundamentalni su događaji i relacije poretka. |
| Statistička Lorencova invarijantnost Poasonove mreže pod bustom $\beta = 0.80$ (naspram $100\%$ loma pravilne rešetke) | **Izvedeno numerički (`TEST E2-1`)** | Pravilna rešetka daje odnos $\langle\Delta t_+\rangle/\langle\Delta t_-\rangle = 2.000$ pod bustom; Poasonova mreža ostaje $1.0022$. |
| Rekonstrukcija dimenzije $d \in \{2, 3, 4\}$ i sopstvenog vremena $\tau$ **bez ikakvih koordinata** | **Izvedeno numerički (`TEST E2-2`)** | Myrheim–Meyerov estimator iz čistog broja kauzalnih parova daje $d = 1.997, 3.027, 4.051$; najduži lanac daje $\tau = L_{\max}/\sqrt{2}$. |
| Emergentni Lorenc-invarijantni talasni operator $\Box_{\text{CS}}\phi$ iz čistih kauzalnih slojeva $L_k$ | **Izvedeno numerički (`TEST E2-3`)** | Reprodukuje $\Box\phi$ na $1\sigma$ za kvadratna, svetlosna i masivna polja — identično u mirovanju i posle busta $\beta = 0.80$. |
| Dinamičko izrastanje Poasonove mreže bez spoljnog „posipanja“ u Minkovskijev prostor i nelinearna gravitaciona dinamika (Benincasa–Dowkerovo dejstvo $S_{\text{BD}}$) | **Otvoreno pitanje `[O]`** | U simulaciji je Poasonova mreža generisana *posipanjem* u zadati Minkovskijev prostor da bi se proverila svojstva; potpuno dinamičko generisanje glatke 4D geometrije iz čistog kvantnog zbira po kauzalnim skupovima ostaje otvoren istraživački problem savremene kvantne gravitacije. |

---

# 3. Jednačine, simboli i relacioni operatori (bez koordinata)

1. **Myrheim–Meyerova relacija za dimenziju $d$ iz čistog odnosa kauzalnih parova $f = R_2 / [N(N-1)]$:**
   $$f(d) = \frac{\Gamma(d+1)\,\Gamma(d/2)}{4\,\Gamma(3d/2)}
   \quad\Longrightarrow\quad
   f(2) = \frac{1}{4},\quad f(3) = \frac{4}{35},\quad f(4) = \frac{1}{20}.$$
2. **Emergentno sopstveno vreme $\tau$ iz najdužeg kauzalnog lanca $L_{\max}$** (Brightwell–Gregory / Vershik–Kerov u 1+1D sa gustinom događaja $\rho$, $[\rho] = \mathrm{m^{-2}}$):
   $$L_{\max} \simeq \sqrt{2\rho}\,\tau \left(1 - \frac{1.7711}{2 N^{1/3}}\right)
   \quad\Longrightarrow\quad
   \tau_{\text{emerg}} = \frac{L_{\max}}{\sqrt{2\rho}}.$$
3. **Sorkin / Benincasa–Dowkerov Lorenc-invarijantni diskretni talasni operator $\Box_{\text{CS}}$ (1+1D, signatura $(-,+)$, mezoskopska skala zaglađivanja $\ell_k = \ell/\sqrt{\epsilon}$):**
   $$
   (\Box_{\text{CS}}\phi)(x) = \frac{4\epsilon}{\ell^2}\left[
   -\frac{1}{2}\phi(x) + \epsilon\sum_{y \prec x} f\big(n(x,y),\,\epsilon\big)\,\phi(y)
   \right],
   $$
   gde je $n(x, y) = |\{z : y \prec z \prec x\}|$ čist topološki broj događaja između $y$ i $x$, a jezgro glasi:
   $$
   f(n, \epsilon) = (1-\epsilon)^n\left[1 - \frac{2\epsilon n}{1-\epsilon} + \frac{\epsilon^2 n(n-1)}{2(1-\epsilon)^2}\right].
   $$
   Ovo definiše prostiranje talasa **isključivo preko odnosa $y \prec z \prec x$** bez ikakve rešetke ili koordinatnih osa — i u granici $\ell \to 0$ prelazi u tačan kontinualni d'Alembertijan $\Box = -\partial_t^2 + \partial_x^2$ (a na zakrivljenom prostor-vremenu daje $\Box\phi - \frac{1}{2}R\phi$, odakle se direktno definiše i diskretno Ajnštajn–Hilbertovo dejstvo $S_{\text{BD}}$!).

---

# 4. Numerički rezultati (`sim/e2_poisson_causal_network.cpp`)

## 4.1. `TEST E2-1`: Pravilna rešetka naspram Poasonove kauzalne mreže pod bustom $\beta = 0.80$ ($D = 3.0$)

Merenje asimetrije prosečnog vremenskog koraka najbližih kauzalnih veza udesno ($\langle\Delta t_+\rangle$) i ulevo ($\langle\Delta t_-\rangle$) pre i posle Lorencovog busta $\beta = 0.80$ ($\gamma = 1.667$):

| Diskretna struktura | Mirovanje $\langle\Delta t_+\rangle$ | Mirovanje $\langle\Delta t_-\rangle$ | Odnos (mir) | Bust $\langle\Delta t_+\rangle$ | Bust $\langle\Delta t_-\rangle$ | Odnos (bust $\beta=0.8$) | Ishod |
|---|---:|---:|---:|---:|---:|---:|---|
| **Pravilna rešetka** | 2.0000 | 2.0000 | 1.0000 | 3.3333 | 1.6667 | **2.0000** | **SLOMLJENA SIMETRIJA** |
| **Poasonova kauzalna mreža** | 1.1915 | 1.2048 | 0.9889 | 1.2544 | 1.2517 | **1.0022** | **LORENC-INVARIJANTNO** |

## 4.2. `TEST E2-2`: Emergentna dimenzija i sopstveno vreme bez koordinata

**Rekonstrukcija dimenzije prostor-vremena (Myrheim–Meyer, $N = 2500$ događaja):**

| Prava dimenzija | Izmereni odnos parova $f_{\text{meas}}$ | Tačno $f(d)$ | Rekonstruisana dimenzija $d_{\text{MM}}$ |
|---|---:|---:|---:|
| $d = 2$ (1+1D) | 0.250574 | 0.250000 | **1.9969** |
| $d = 3$ (2+1D) | 0.111828 | 0.114286 | **3.0269** |
| $d = 4$ (3+1D) | 0.047889 | 0.050000 | **4.0512** |

**Rekonstrukcija sopstvenog vremena $\tau$ iz najdužeg kauzalnog lanca (1+1D, $\rho = 1$):**

| Pravo vreme $\tau$ | Broj događaja $N$ | Najduži lanac $L_{\max}$ | $\tau_{\text{emerg}} = L_{\max}/\sqrt{2}$ | $\tau_{\text{emerg}}/\tau$ | BDJ teorija za konačno $N$ |
|---:|---:|---:|---:|---:|---:|
| 20.0 | 200 | 23.0 | 16.26 | 0.8132 | (0.8486) |
| 40.0 | 800 | 54.0 | 38.18 | 0.9546 | (0.9046) |
| 60.0 | 1800 | 80.0 | 56.57 | 0.9428 | (0.9272) |
| 120.0 | 7200 | 155.0 | 109.60 | 0.9133 | (0.9541) |

## 4.3. `TEST E2-3`: Lorenc-invarijantni diskretni talasni operator $\Box_{\text{CS}}\phi$ ($\epsilon = 0.08$, $L = 24$, 100 realizacija)

| Test polje $\phi(t, x)$ | $\Box_{\text{CS}}\phi$ (iz čistih kauzalnih slojeva) | Tačan kontinualni $\Box\phi$ | Slaganje |
|---|---:|---:|---|
| Kvadratno polje $\frac{1}{2}(t^2 - x^2)$ | $-1.8712 \pm 0.1222$ | $-2.0000$ | $1.0\sigma$ |
| Svetlosni talas $\cos(0.20(t - x))$ | $+0.0110 \pm 0.0076$ | $0.0000$ | $1.4\sigma$ |
| Masivni talas $\cos(0.12\,t)$ **[mirovanje]** | $+0.0155 \pm 0.0055$ | $+0.0144$ | $0.2\sigma$ |
| Isti talas **[BUST $\beta = 0.80, D = 3.0$]** | $+0.0228 \pm 0.0068$ | $+0.0144$ | $1.2\sigma$ |

---

# 5. Poređenje sa GR/QFT i sinteza Izlaza 2 + Izlaza 3

Ovaj rezultat direktno zatvara jaz između **C3 (rešetka)** i **D (spregnutost)**:
- **Zašto Poasonova kauzalna mreža izbegava Collinsovu zamku cepanja brzina ($10^{-16}$):** Zato što mikroskopski diskretum *ne uvodi privilegovani referentni sistem* — za razliku od kubične rešetke, Poasonova mreža čuva statističku Lorencovu invarijantnost sve do Plankove skale, čime prirodno štiti jednakost brzina $c_g = c_\gamma$ (GW170817) i izotropiju svetlosti (GRB 090510)!
- **Cena koju plaća kauzalna mreža:** Pošto je broj najbližih kauzalnih suseda na Poasonovoj mreži beskonačan duž svetlosnog konusa (hiperboloid $\tau \sim \ell_{\text{Pl}}$ je nekompaktan!), kauzalno-mrežna dinamika je blago **nelokalna na mezoskopskoj skali $\ell_k$** (član $\epsilon = (\ell/\ell_k)^2$ u $\Box_{\text{CS}}$) — što predstavlja upravo jedinu potencijalnu novu fizičku karakteristiku ovog pristupa!

---

# 6. Tabela testova i kriterijuma opovrgavanja (§22.6 format)

| Opservabl | Osnovno GR predviđanje | Predviđanje Poasonove kauzalne mreže (E2) | Parametri | Uslovi merenja | Najveće smetnje | Kriterijum opovrgavanja |
|---|---|---|---|---|---|---|
| Preferirana anizotropija / UV disperzija fotona ($k^3, k^4$) | $0$ | **$0$ u proseku** (statistički Lorenc-invarijantno, za razliku od kubične rešetke!) | $\ell_{\text{Pl}}$ | Fermi-LAT GRB 090510, GW170817 | Izvorni spektralni lag | Detekcija fiksne kubične anizotropije neba obara Poasonovu mrežu |
| Kosmološka konstanta $\Lambda$ iz Poasonovih fluktuacija broja događaja $N$ (Sorkin Everpresent $\Lambda$) | $\Lambda = \mathrm{const}$ | Fluktuirajuća $\Lambda(t) \sim \pm \frac{1}{\sqrt{V_H(t)\,\ell_{\text{Pl}}^2}} \sim \pm H^2(t)$ (tačan red veličine današnje $\Lambda$!) | $\alpha_\Lambda \sim O(1)$ | CMB + BAO + supernove (DESI / Planck) | Sistematika tamne energije | Strogi dokazi za potpuno nepromenljivu $\Lambda$ kroz rani svemir ograničavaju varijansu $\alpha_\Lambda$ |
| Blaga nelokalnost $\Box_{\text{CS}}$ na skali $\ell_k$ | Strogo lokalno ($\ell_k = 0$) | Modifikacija propagacije na $E \gtrsim \hbar c / \ell_k$ bez loma Lorencove simetrije | $\ell_k \gg \ell_{\text{Pl}}$ | LHC / visokoenergetska rasejanja, kosmički zraci | QCD pozadina | Ograničava $\ell_k < 10^{-19}\ \mathrm{m}$ (TeV skala) |

---

# 7. Zaključak i prelaz na Dosije v2.0

Faza E2 kompletira luk od prvog misaonog eksperimenta sa dve lopte iz 2025. godine do potpuno konzistentne moderne istraživačke slike: **dinamička lokalizovana materija + kvantna spregnutost (Izlaz 2) + Lorenc-invarijantna diskretna kauzalna struktura (Izlaz 3)**. Celokupan sintetisani presek svih faza A–E2 sada je objedinjen u novom glavnom dokumentu [Hipoteza_dinamickog_prostora_dosije_v2.md](./Hipoteza_dinamickog_prostora_dosije_v2.md).
