# Faza A i Faza B: Najmanji matematički konzistentan mikrodinamički model (M-FLS) i numerički eksperiment E7

**Projekat:** Hipoteza dinamičkog prostora (*The Grand Unifying Theory*)  
**Nadovezuje se na:** [Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md](./Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md) (verzija 1.0, posebno §§2, 4, 5, 8, 12, 13.7, 17–22)  
**Reproduktivni kod simulacija:** [sim/e7_radial.cpp](../sim/e7_radial.cpp) i [sim/e7_two_body.cpp](../sim/e7_two_body.cpp)  
**Datum:** 22. novembar 2026.  
**Status:** **Faza A (A1–A5) i Faza B (B1–B6) završene za minimalni skalarni prototip; model uspešno izvodi stabilnu „materiju“, Njutnov `1/r²` zakon i princip ekvivalencije u mirovanju iz čiste mikrodinamike, ali je u sadašnjoj skalarnoj (spin-0) formi već opovrgnut relativističkim testovima GR (Faza C je sledeći nužni korak).**

> **Oznake tvrdnji (preuzete iz §0 dosijea):**  
> - **[U]** Izvorna korisnikova hipoteza  
> - **[P]** Predložena matematička revizija / razrada  
> - **[F]** Utvrđeno u fizici ili rigorozno numerički/matematički dokazano za dati model  
> - **[O]** Otvoreno pitanje / nerešen problem

---

# 1. Tvrdnja i izbor najmanjeg konzistentnog modela

## 1.1. Zašto još jednostavniji modeli (jedno polje) padaju — dve stroge prepreke

Pre uvođenja najmanjeg uspešnog modela, moramo pokazati zašto **nijedan model sa jednim jednostavnim poljem** (poput ilustrativnog primera iz §12.2 dosijea) ne može ispuniti zahteve Faze A i Faze B:

1. **[F] Prepreka 1 — Derikova teorema (Derrick, 1964) za jedno realno skalarno polje (§12.2):**  
   Za statično lokalizovano rešenje jednačine $\partial_t^2 u - c_s^2 \nabla^2 u + \omega_0^2 u + \lambda u^3 = 0$ u $d=3$ prostorne dimenzije, energija $E = I_2 + I_0$ pri skaliranju $\mathbf{x}\to\alpha\mathbf{x}$ prelazi u $E(\alpha) = \alpha^{-1} I_2 + \alpha^{-3} I_0$. Uslov stacionarnosti $dE/d\alpha|_{\alpha=1} = -I_2 - 3I_0 = 0$ za nenegativan potencijal ($I_0 \ge 0$) ne dopušta nijedno netrivijalno stabilno rešenje. Numerička provera (`TEST 0` u [sim/e7_radial.cpp](../sim/e7_radial.cpp)) potvrđuje da se za $\lambda = 0, +1, -0.5$ lokalizovani 3D talasni paket rasipa na $<4.5\%$ početne energije jezgra već do $t = 40$.
2. **[F] Prepreka 2 — Jedno masivno kompleksno polje (Colemanova Q-kugla) ne daje univerzalnu `1/r²` silu:**  
   Uvođenjem unutrašnje fazne dinamike $\psi(\mathbf{x}, t) = f(r) e^{-i\omega t}$ sa očuvanim $U(1)$ nabojem $Q$ zaista se **zaobilazi Derikova teorema** (član $I_Q \propto \alpha^{+3}$ stabilizuje pobuđenost protiv kolapsa!). To daje neočekivanu, rigoroznu matematičku potporu korisnikovoj intuiciji **[U]** (§1.2, §2.1) da je unutrašnja dinamika presudna za stabilnost lokalizovane materije.  
   **Međutim**, ako postoji samo jedno masivno polje $\psi$ sa procepom $\omega_0 > 0$, njegov rep opada eksponencijalno ($f \sim e^{-\kappa r}/r$), pa je interakcija dve pobuđenosti: (a) **kratkodometna**, a ne $1/r^2$, i (b) **fazno zavisna** ($\propto -\cos\Delta\theta$), odnosno **odbojna** za $\Delta\theta = \pi$ (potvrđeno u `TEST 3C(ii)` u [sim/e7_two_body.cpp](../sim/e7_two_body.cpp)).

## 1.2. Najmanji konzistentni mikrodinamički model: Bezmaseni Friedberg–Lee–Sirlinov model (M-FLS)

**[P]** Najmanji matematički konzistentan kontinuirani model u $3+1$ dimenzije koji istovremeno realizuje **Model B** (§5.2 dosijea — *lokalizovana pobuđenost menja lokalna dinamička svojstva strukture, bez „usisavanja“ i trošenja prostora*) i daje stabilnu 3D materiju + dugodometnu univerzalnu privlačnu `1/r²` silu jeste **bezmaseni Friedberg–Lee–Sirlinov (M-FLS) model** (*dilatonsko-oscilacioni model*, u literaturi poznat i kao bezmasene FLS Q-kugle, Friedberg–Lee–Sirlin 1976; Loiko–Perapechka–Shnir 2018):

- **Strukturni modul okoline $\sigma(\mathbf{x}, t) \in \mathbb{R}$ (bezdimenziono polje):** opisuje lokalnu dinamičku krutost / efektivnu rezonantnu skalu fundamentalne strukture, sa vakuumskom vrednošću $\sigma \to \sigma_0 = 1$ na beskonačnosti i **bez sopstvenog masenog procepa** ($V(\sigma) \equiv 0$, bezmaseni/gapless mod).
- **Lokalizovana oscilatorna pobuđenost $\psi(\mathbf{x}, t) \in \mathbb{C}$ (bezdimenziono kompleksno polje, ekvivalentno dvokomponentnom realnom oscilatoru $\psi = \psi_1 + i\psi_2$):** njena lokalna sopstvena frekvencija određena je lokalnim stanjem strukture $\omega_{\text{lok}}(\mathbf{x}) = \omega_0 \sigma(\mathbf{x})$.

**Centralna tvrdnja ovog izveštaja:**  
Iz ovog minimalnog Lagranžijana — **bez ijednog unapred unetog gravitacionog potencijala $\Phi$, bez Poasonove jednačine kao posebnog zakona i bez uvođenja konstante $G$ ili mase $m$** — rigorozno (analitički i direktno numerički iz sirovih talasnih jednačina) slede:
1. postojanje i realno-vremenska dinamička stabilnost 3D lokalizovanih pobuđenosti konačne energije;
2. dugodometna, fazno nezavisna i materija-antimaterija simetrična privlačna interakcija $E_{\text{int}}(R) = -G_{\text{eff}} M_A M_B / R$ i sila $F(R) = -G_{\text{eff}} M_A M_B / R^2$;
3. nastanak efektivne gravitacione konstante $G_{\text{eff}} = c_s^4 / (4\pi K_\sigma)$ i **tačan slabi princip ekvivalencije u mirovanju** ($M_{\text{grav}} / M_{\text{inert}} = 1.000000$ nezavisno od unutrašnje frekvencije i mase pobuđenosti);
4. **istovremeno**, potpuno razotkrivanje relativističkog limita ovog minimalnog modela: on na 1PN nivou odgovara **Nordströmovoj skalarnoj (spin-0) gravitaciji**, čije tačno odstupanje od GR naša sopstvena PDE simulacija direktno meri i koje je empirijski isključeno testovima savijanja svetlosti, perihela, GP-B i binarnih pulsara.

---

# 2. Premise: šta je uvedeno, šta je izvedeno i gde je rezultat „ubacivan unapred“

Ovo poglavlje direktno odgovara na zahtev §20 dosijea: *„Jasno napiši svaku pretpostavku i pokaži gde pretpostavke unapred ubacuju željeni rezultat.“*

| Stavka | Status | Gde i kako ulazi u model | Da li unapred ubacuje željeni rezultat? |
|---|---|---|---|
| Ravno prostor-vreme $(t, \mathbf{x}) \in \mathbb{R}^{1,3}$ sa brzinom $c_s$ | **Uvedena premisa** | Pozadinske koordinate i Lorencova simetrija su zadate u Lagranžijanu. | **DA za Lorencovu simetriju i $E^2=p^2c_s^2+M^2c_s^4$.** Prostor nije izveden kao emergentna mreža (ostaje **[O]** #1, #2, #9). |
| Dva spregnuta polja $(\sigma, \psi)$ sa $U(1)$ simetrijom $\psi \to e^{i\alpha}\psi$ | **Uvedena premisa** | Minimalan sadržaj polja koji izbegava Derikovu teoremu i kratkodometnost. | **Delimično:** kompleksnost (unutrašnja rotacija faze) omogućava očuvani naboj $Q$ i 3D stabilnost, bez unapred unete čestice. |
| Bezmasenost modula $\sigma$: $V(\sigma) \equiv 0$, granični uslov $\sigma(\infty) = 1$ | **Uvedena premisa** | Odsustvo člana $\frac{1}{2}m_\sigma^2(\sigma-1)^2$ u Lagranžijanu. | **DA za `1/r²` domet!** Upravo uslov $m_\sigma = 0$ čini linearni operator za statično $\sigma$ Laplasijanom $\nabla^2$, što u 3D garantuje `1/r` rep. Ako je $m_\sigma > 0$, dobija se Yukawa ekraniranje (`TEST 3C(i)`). |
| Realni skalarni (spin-0) karakter polja $\sigma$ | **Uvedena premisa** | Kinetički član ima pozitivan znak $+\frac{K_\sigma}{2}[c_s^{-2}(\partial_t\sigma)^2 - |\nabla\sigma|^2]$. | **DA za privlačan znak sile!** U teoriji polja razmena parnog spina (spin-0 ili spin-2) između istih naboja uvek je privlačna (za razliku od spin-1). Istovremeno je to razlog relativističkog neuspeha (spin-0 $\neq$ spin-2). |
| Klasična skalna invarijantnost sprege ($-k_0^2 \sigma^2 |\psi|^2$, bez gole mase $\alpha_b |\psi|^2$) | **Uvedena premisa** | Jedina dimenziona skala za masu $\psi$ dolazi iz $\sigma_0 = 1$. | **DA za princip ekvivalencije!** Zbog ove simetrije $E \propto \sigma_0$ tačno, pa $4\pi K_\sigma C_\sigma = \sigma_0 \partial E/\partial\sigma_0 = E$ za svaku pobuđenost. Čim se doda gola masa $\alpha_b \neq 0$, EP puca (`TEST 1B`). |
| Postojanje i dinamička stabilnost 3D lokalizovanih pobuđenosti | **Izvedeno** | Nije postulirano kao tačkasta čestica; rešavanjem nelinearnih PDE nastaju stabilni solitoni za sve $\tilde{\omega}\in(0,1)$. | Ne — netrivijalan nelinearni rezultat (sa $E < \omega_0 Q$ i $dQ/d\omega < 0$). |
| $M_{\text{grav}} = M_{\text{inert}}$, $G_{\text{eff}} = c_s^4/(4\pi K_\sigma)$, fazna nezavisnost i slobodan pad u PDE | **Izvedeno iz gornjih premisa** | Nigde nije napisano $U=m\Phi$ niti $\mathbf{F}=-GMm\hat{\mathbf{r}}/r^2$. | Izvedeno bez kružnog umetanja Njutnovog zakona, ali **uslovljeno** gornjim premisama ($m_\sigma = 0$, spin-0, $\alpha_b = 0$). |

**Iskrena dijagnoza:** Model **ne vara** tako što krišom ubacuje Njutnov zakon sile ili potencijal $-GMm/r$. Međutim, tri ključna svojstva Njutnove gravitacije (**domet $1/r^2$**, **znak privlačenja**, **univerzalnost $M_g = M_i$**) nisu „čudo ni iz čega“, već stroge posledice tri eksplicitne strukturne osobine mikrodinamike: (1) postojanja **bezmasenog** moda okoline ($m_\sigma = 0$), (2) **parnog spina** tog moda (ovde spin-0), i (3) **skalno-invarijantne sprege** ($\alpha_b = 0$, gde okolina $\sigma$ određuje jedinu skalu mase materije).

---

# 3. Jednačine, simboli, SI jedinice i analitičko izvođenje

## 3.1. Definicija simbola i dimenzionalna analiza (SI)

Dejstvo modela je $S = \int dt \int d^3x\, \mathcal{L}$ (dimenzije $[S] = \mathrm{J\cdot s}$, $[\mathcal{L}] = \mathrm{J/m^3}$):

$$
\boxed{
\mathcal{L} = K_\sigma \left\{
\frac{1}{2}\left[\frac{1}{c_s^2}(\partial_t \sigma)^2 - |\nabla \sigma|^2\right]
+ \frac{1}{c_s^2}|\partial_t \psi|^2 - |\nabla \psi|^2 - k_0^2 \sigma^2 |\psi|^2
\right\}
}
$$

*(Napomena: početna konstanta krutosti $K_\psi$ za polje $\psi$ apsorbovana je bez gubitka opštosti u bezdimenzionu definiciju $\psi \equiv \sqrt{K_\psi/K_\sigma}\,\psi_{\text{izv}}$, tako da klasična dinamika zavisi od tačno **tri** fundamentalna parametra.)*

| Simbol | Fizičko značenje | SI jedinica | Dimenziona provera |
|---|---|---|---|
| $\sigma(\mathbf{x}, t)$ | Realni lokalni strukturni modul okoline ($\sigma(\infty) = \sigma_0 = 1$) | $1$ (bezdim.) | $[\nabla\sigma] = \mathrm{m^{-1}}$ |
| $\psi(\mathbf{x}, t)$ | Kompleksno polje lokalizovane dinamičke pobuđenosti | $1$ (bezdim.) | $[\nabla\psi] = \mathrm{m^{-1}}$ |
| $c_s$ | Karakteristična brzina propagacije talasa u strukturi | $\mathrm{m/s}$ | $[c_s^{-1}\partial_t] = \mathrm{m^{-1}}$ |
| $K_\sigma$ | Strukturna krutost / napetost fundamentalnog medijuma | $\mathrm{N} = \mathrm{J/m}$ | $[K_\sigma |\nabla\sigma|^2] = \mathrm{J/m^3}$ |
| $k_0 = \omega_0 / c_s$ | Mikroskopski talasni broj (inverzna skala jezgra pobuđenosti) | $\mathrm{m^{-1}}$ | $[K_\sigma k_0^2 \sigma^2 |\psi|^2] = \mathrm{J/m^3}$ |
| $Q$ | Očuvani Noetherov $U(1)$ naboj unutrašnje rotacije faze | $\mathrm{J\cdot s}$ (ili bezdim. $\tilde{Q}$) | $Q = \frac{2 K_\sigma}{c_s^2}\int \mathrm{Im}(\psi^*\partial_t\psi)\,d^3x$ |
| $C_\sigma$ | Monopolska dužina dugodometnog repa ($\sigma(r) \simeq 1 - C_\sigma/r$) | $\mathrm{m}$ | $[C_\sigma / r] = 1$ |
| $G_{\text{eff}}$ | Izvedena efektivna gravitaciona konstanta | $\mathrm{m^3/(kg\cdot s^2)}$ | $[c_s^4 / K_\sigma] = \frac{\mathrm{m^4/s^4}}{\mathrm{kg\cdot m/s^2}} = \frac{\mathrm{m^3}}{\mathrm{kg\cdot s^2}}$ |

## 3.2. Ojler–Lagranžove jednačine kretanja i zakoni očuvanja

Variranjem dejstva $S$ po $\sigma$ i $\psi^*$ dobijaju se dve spregnute nelinearne hiperboličke talasne jednačine:

$$
\frac{1}{c_s^2}\frac{\partial^2 \sigma}{\partial t^2} - \nabla^2 \sigma + 2 k_0^2 |\psi|^2 \sigma = 0,
$$

$$
\frac{1}{c_s^2}\frac{\partial^2 \psi}{\partial t^2} - \nabla^2 \psi + k_0^2 \sigma^2 \psi = 0.
$$

Iz simetrija Lagranžijana (vremenska translacija, prostorna translacija, globalna $U(1)$ faza) po Noetherovoj teoremi slede strogi zakoni očuvanja **bez disipacije i bez „trošenja prostora“**:

- **Ukupna energija** (uvek pozitivna, $E \ge 0$):
  $$
  E = K_\sigma \int d^3x \left[
  \frac{1}{2c_s^2}(\partial_t\sigma)^2 + \frac{1}{2}|\nabla\sigma|^2
  + \frac{1}{c_s^2}|\partial_t\psi|^2 + |\nabla\psi|^2 + k_0^2\sigma^2|\psi|^2
  \right],
  $$
- **Ukupni impuls polja:**
  $$
  \mathbf{P} = -K_\sigma \int d^3x \left[
  \frac{1}{c_s^2}(\partial_t\sigma)\nabla\sigma + \frac{1}{c_s^2}\left(\partial_t\psi^*\nabla\psi + \partial_t\psi\nabla\psi^*\right)
  \right],
  $$
- **Očuvani unutrašnji naboj:**
  $$
  Q = \frac{2 K_\sigma}{c_s^2} \int d^3x\, \mathrm{Im}\left(\psi^* \partial_t\psi\right).
  $$

## 3.3. Bezdimenzione jednačine i tačni virijalni identiteti (izvođenje $M_{\text{grav}} = M_{\text{inert}}$)

Uvodimo bezdimenzione veličine $\tilde{\mathbf{x}} = k_0 \mathbf{x}$, $\tilde{t} = k_0 c_s t$, $\tilde{\omega} = \omega/(k_0 c_s)$, $\tilde{E} = \frac{k_0}{K_\sigma} E$, $\tilde{Q} = \frac{k_0^2 c_s}{K_\sigma} Q$, $\tilde{C}_\sigma = k_0 C_\sigma$. Za stacionarnu sferno simetričnu pobuđenost $\psi(\tilde{\mathbf{x}}, \tilde{t}) = f(\tilde{r}) e^{-i\tilde{\omega}\tilde{t}}$ i $\sigma = \sigma(\tilde{r})$ sa $\sigma(\infty) = 1$, jednačine postaju:

$$
f'' + \frac{2}{\tilde{r}} f' = \left(\sigma^2 - \tilde{\omega}^2\right) f, \qquad
\sigma'' + \frac{2}{\tilde{r}} \sigma' = 2 f^2 \sigma.
$$

Označimo četiri pozitivna integrala: $I_Q = \int \tilde{\omega}^2 f^2 d^3\tilde{x}$, $I_{\nabla f} = \int |\tilde{\nabla} f|^2 d^3\tilde{x}$, $I_{\nabla\sigma} = \frac{1}{2}\int |\tilde{\nabla}\sigma|^2 d^3\tilde{x}$, $I_{\text{int}} = \int \sigma^2 f^2 d^3\tilde{x}$. Tada važe **tri tačna identiteta** za svako glatko rešenje konačne energije:

1. **Množenje $f$-jednačine sa $f$ i integracija po $\mathbb{R}^3$:**
   $$I_Q = I_{\nabla f} + I_{\text{int}}.$$
2. **Derikovo prostorno skaliranje $\tilde{\mathbf{x}} \to \alpha\tilde{\mathbf{x}}$ pri fiksnom $\tilde{\omega}$** (granični član pri $r\to\infty$ iščezava kao $-4\pi \tilde{C}_\sigma^2/R \to 0$):
   $$I_{\nabla f} + I_{\nabla\sigma} = 3(I_Q - I_{\text{int}}) = 3 I_{\nabla f} \implies \boxed{I_{\nabla\sigma} = 2 I_{\nabla f}}.$$
3. **Gausova teorema na $\tilde{\nabla}^2 \sigma = 2 f^2 \sigma$:**  
   Izvan jezgra $f(\tilde{r})$ opada eksponencijalno kao $e^{-\sqrt{1-\tilde{\omega}^2}\,\tilde{r}}/\tilde{r}$, pa $\sigma$ ima **tačan dugodometni $1/r$ rep** $\sigma(\tilde{r}) = 1 - \tilde{C}_\sigma/\tilde{r} + O(e^{-2\kappa\tilde{r}})$, gde je $4\pi\tilde{C}_\sigma = \int 2 f^2 \sigma\, d^3\tilde{x}$. Zamenom $\phi = 1 - \sigma$ (pa je $\int 2 f^2 \sigma \phi\, d^3\tilde{x} = \int |\tilde{\nabla}\phi|^2 d^3\tilde{x} = 2 I_{\nabla\sigma}$) dobijamo:
   $$
   4\pi \tilde{C}_\sigma = \int 2 f^2 \sigma (\sigma + \phi)\, d^3\tilde{x}
   = 2 I_{\text{int}} + 2 I_{\nabla\sigma}
   = 2 I_{\text{int}} + 4 I_{\nabla f}
   = I_Q + I_{\nabla f} + I_{\nabla\sigma} + I_{\text{int}} = \tilde{E}.
   $$

Vraćanjem u SI jedinice (gde je inertna miro-masa $M \equiv E / c_s^2$):

$$
\boxed{C_\sigma = \frac{E}{4\pi K_\sigma} = \frac{M c_s^2}{4\pi K_\sigma}.}
$$

## 3.4. Izvođenje Njutnovog zakona, $G_{\text{eff}}$ i 1PN skalarne geodezike

Za dve pobuđenosti $A$ i $B$ na rastojanju $R \gg R_{\text{jezgra}}$ (gde su $f$-repovi eksponencijalno zanemarljivi, $\sigma = 1 - \phi_A - \phi_B$), zbir unakrsnog gradijentnog člana ($+4\pi K_\sigma C_A C_B/R$) i dva unakrsna člana sprege ($-4\pi K_\sigma C_A C_B/R$ na $B$ i $-4\pi K_\sigma C_A C_B/R$ na $A$) daje tačnu energiju interakcije:

$$
\boxed{
E_{\text{int}}(R) = -\frac{4\pi K_\sigma C_{\sigma, A} C_{\sigma, B}}{R}
= -\left(\frac{c_s^4}{4\pi K_\sigma}\right) \frac{M_A M_B}{R}
= -\frac{G_{\text{eff}} M_A M_B}{R},
\qquad
G_{\text{eff}} \equiv \frac{c_s^4}{4\pi K_\sigma}.
}
$$

Da bi $G_{\text{eff}}$ odgovaralo izmerenom $G = 6.6743 \times 10^{-11}\ \mathrm{m^3/(kg\cdot s^2)}$ uz $c_s = c$, potrebna strukturna krutost medijuma iznosi:

$$
K_\sigma = \frac{c^4}{4\pi G} \approx 9.63 \times 10^{42}\ \mathrm{N}
\quad \text{(poređenje: Ajnštajn–Hilbertova krutost } \frac{c^4}{16\pi G} \approx 2.41 \times 10^{42}\ \mathrm{N}\text{).}
$$

**Dinamika kretanja i 1PN efekat:** Zbog Lorencove invarijantnosti Lagranžijana i lokalne skalne relacije $M_{\text{lok}}(\mathbf{x}) = M_0 \sigma(\mathbf{x})$, adijabatsko efektivno dejstvo za sporu pobuđenost u sporopromenljivom polju $\sigma(\mathbf{x})$ glasi:

$$
S_{\text{eff}} = -\int M_0 c_s^2 \sigma(\mathbf{x}) \sqrt{1 - \frac{v^2}{c_s^2}}\, dt.
$$

Za telo pušteno iz mirovanja ($v \ll c_s$), Ojler–Lagranžova jednačina daje **tačnu jednačinu ubrzanja** (uključujući 1PN nelinearnost):

$$
\boxed{
\mathbf{a} = -c_s^2 \frac{\nabla \sigma}{\sigma} = -c_s^2 \nabla \ln\sigma
= -\frac{G_{\text{eff}} M_{\text{izv}}}{R^2} \cdot \frac{1}{1 - \frac{G_{\text{eff}} M_{\text{izv}}}{c_s^2 R}} \, \hat{\mathbf{r}}
= -\frac{G_{\text{eff}} M_{\text{izv}}}{R^2}\left(1 + \frac{G_{\text{eff}} M_{\text{izv}}}{c_s^2 R} + \dots\right)\hat{\mathbf{r}}.
}
$$

Ovo je **izvanredno važan rezultat**: u slabom polju ($r_g/R \ll 1$) model tačno reprodukuje Njutnov zakon $\mathbf{a} = -G_{\text{eff}} M_{\text{izv}}\hat{\mathbf{r}}/R^2$ (nezavisno od $M_0$!), ali u prvom post-Njutnovom (1PN) redu ima znak **$+r_g/R$** umesto GR koeficijenta **$-4 r_g/R$** u izotropnim koordinatama (odnosno $-2 r_g/R$ u Švarcšildovim koordinatama) — tačan potpis **Nordströmove konformno ravne skalarne gravitacije** sa efektivnom metrikom $ds_{\text{eff}}^2 = \sigma^2(-c_s^2 dt^2 + d\mathbf{x}^2)$!

---

# 4. Provera konzistentnosti, graničnih slučajeva i rezultati numeričkog eksperimenta E7

Svi proračuni su sprovedeni u C++ (`-O3`, dvostruka preciznost, konzervativna konačno-zapreminska diskretizacija i simplektički Velocity–Verlet integrator) u fajlovima [sim/e7_radial.cpp](../sim/e7_radial.cpp) i [sim/e7_two_body.cpp](../sim/e7_two_body.cpp).

## 4.1. Faza A5: Porodica tačnih 3D M-FLS pobuđenosti i dinamička stabilnost (`TEST 1` i `TEST 2`)

Metodom gađanja (RK4) sa skalnom redukcijom dobijena su rešenja kroz ceo opseg unutrašnjih frekvencija $\tilde{\omega} \in [0.22, 0.95]$:

| $\sigma(0)$ | $\tilde{\omega}$ | $f(0)$ | $R_{\text{rms}}$ | $\tilde{Q}$ | $\tilde{E}$ | $\tilde{E}/\tilde{Q}$ | $4\pi\tilde{C}_\sigma/\tilde{E}$ | $I_{\nabla\sigma}/(2I_{\nabla f})$ | $d\tilde{Q}/d\tilde{\omega}$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.0022 | 0.21853 | 0.6007 | 8.211 | 324.38 | 121.37 | 0.3742 | **1.000000** | 1.000000 | — |
| 0.0564 | 0.37612 | 0.5292 | 5.335 | 102.78 | 60.29 | 0.5866 | **1.000000** | 1.000000 | $-882.6$ |
| 0.1422 | 0.47403 | 0.4694 | 4.676 | 63.12 | 43.66 | 0.6917 | **1.000000** | 1.000000 | $-405.2$ |
| 0.3984 | 0.66397 | 0.3216 | 4.380 | 30.08 | 25.36 | 0.8431 | **1.000000** | 1.000000 | $-133.7$ |
| 0.6805 | 0.82982 | 0.1693 | 5.181 | 15.97 | 14.90 | 0.9334 | **1.000000** | 1.000000 | $-75.6$ |
| 0.9011 | 0.94858 | 0.0522 | 8.557 | 7.49 | 7.36 | 0.9821 | **1.000000** | 1.000000 | $-74.4$ |

- **[F] Energetska i klasična stabilnost:** Na čitavoj grani važi $\tilde{E}/\tilde{Q} < 1$ (strogo vezano stanje, ne može se raspasti na slobodne ravne talase) i Vakhitov–Kolokolovljev kriterijum $d\tilde{Q}/d\tilde{\omega} < 0$. U granici slabog polja ($\tilde{\omega} \to 1$, $\epsilon = \sqrt{1-\tilde{\omega}^2} \to 0$) sistem se matematički tačno svodi na **Šredinger–Njutnovu jednačinu** ($\nabla_\rho^2 u = (1-2s)u$, $\nabla_\rho^2 s = -2u^2$), za koju je orbitalna stabilnost strogo dokazana (Lieb 1977; Cazenave–Lions 1982).
- **[F] Realno-vremenska stabilnost (`TEST 2`):** Soliton ($\tilde{\omega}=0.474$, period $T=13.26$) perturbovan za **$+5\%$** i integrisan do $t = 160$ (~12 punih unutrašnjih oscilacija) izračuje samo $0.14\%$ viška energije i ostaje trajno lokalizovan sa očuvanim nabojem jezgra $Q(r<20) = 69.584$ (promena $< 0.003\%$).
- **[F] Tačan EP odnos:** Kroz raspon od $16.5\times$ u masi i $43\times$ u naboju, $4\pi \tilde{C}_\sigma / \tilde{E} = 1.000000$ na svih šest decimala.
- **[F] Osetljivost na narušavanje skalne invarijantnosti (`TEST 1B`):** Ako se u Lagranžijan doda ma i $1\%$ od $\sigma$ nezavisne „gole“ mase ($\alpha_b = 0.01$, tj. $\sigma^2 \to (1-\alpha_b)\sigma^2 + \alpha_b$), tačan odnos pada na $M_g/M_i = 1/(1 + 2\alpha_b I_{f^2}/\tilde{E})$, što između $\tilde{\omega}=0.376$ ($M_g/M_i = 0.9566$) i $\tilde{\omega}=0.830$ ($M_g/M_i = 0.9873$) daje Eötvösov parametar $\eta = 3.15 \times 10^{-2}$ — 13 redova veličine iznad MICROSCOPE granice ($|\eta| \lesssim 2\times 10^{-15}$), što odmah nameće $|\alpha_b| \lesssim 10^{-15}$.

## 4.2. Faza B1–B6: Interakcija dve pobuđenosti u 3D osno-simetričnoj mreži (`TEST 3A` i `TEST 3B`)

Za referentni kompaktni soliton `S1` ($\tilde{\omega}=0.66397$, $\tilde{E}_1 = 25.359$, $R_{\text{rms}} = 4.38$, $\tilde{C}_1 = 2.018$) i teži soliton `S2` ($\tilde{\omega}=0.47403$, $\tilde{E}_2 = 43.658$, $\tilde{C}_2 = 3.474$) na 2D cilindričnoj mreži $(\rho, z)$ sa tačnim $1/r$ Robinovim graničnim uslovima (mreža $64\times 80$, korak $h=0.25$; tačnost pojedinačnog solitona $0.001\%$):

| Razmak $R$ | $E_{\text{int}}\|_Q(\Delta\theta=0)$ | $E_{\text{int}}\|_Q(\Delta\theta=\pi)$ | $E_{\text{int}}(\text{anti-}Q)$ | Njutn $-\frac{\tilde{E}_1^2}{4\pi R}$ | $E_0 / E_N$ | Sila $F_z$ (tenzor napona) | Njutn $-\frac{\tilde{E}_1^2}{4\pi R^2}$ | $F_z / F_N$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 12.0 | $-5.1948$ | $-3.5178$ | $-5.1994$ | $-4.2648$ | 1.2181 | $-0.22927$ | $-0.35540$ | 0.6451 |
| 16.0 | $-3.4106$ | $-2.9576$ | $-3.4142$ | $-3.1986$ | 1.0663 | $-0.21264$ | $-0.19991$ | 1.0637 |
| 20.0 | $-2.5864$ | $-2.5112$ | $-2.5895$ | $-2.5589$ | 1.0108 | $-0.13291$ | $-0.12794$ | 1.0389 |
| 24.0 | $-2.1325$ | $-2.1229$ | $-2.1351$ | $-2.1324$ | **1.0001** | $-0.08947$ | $-0.08885$ | **1.0070** |
| 30.0 | $-1.7049$ | $-1.7046$ | $-1.7071$ | $-1.7059$ | **0.9994** | $-0.05703$ | $-0.05686$ | **1.0030** |
| 36.0 | $-1.4226$ | $-1.4226$ | $-1.4244$ | $-1.4216$ | **1.0007** | $-0.03985$ | $-0.03949$ | **1.0092** |
| 44.0 | $-1.1673$ | $-1.1673$ | $-1.1688$ | $-1.1631$ | **1.0036** | $-0.02698$ | $-0.02643$ | **1.0206** |

- **Stepeni fit u režimu slabog polja ($R \in [24, 44]$):**
  - $|E_{\text{int}}(R)| = 50.20 \, R^{-\mathbf{0.9942}}$ (analitički Njutnov limit: $51.18 \, R^{-1.0000}$),
  - $|F_z(R)| = 47.75 \, R^{-\mathbf{1.9773}}$ (analitički Njutnov limit: $51.18 \, R^{-2.0000}$).
- **Nejednake mase (`S2 + S1` na $R = 36$):** $E_{\text{int}} = -2.4567$ naspram $-\tilde{E}_1\tilde{E}_2/(4\pi R) = -2.4469$ (odnos **$1.0040$**).
- **Fazna nezavisnost na velikim razmacima i fazni efekat na kratkim:** Za $R \ge 36$, interakcije za $\Delta\theta=0$ i $\Delta\theta=\pi$ poklapaju se na 5 značajnih cifara (a par $+Q/-Q$ na $0.1\%$); pri preklapanju jezgara ($R \le 16$) javlja se kratkodometna fazno zavisna korekcija od preklopa $\psi$-repova.
- **Konvergencija po veličini kutije i rezoluciji (Faza B6, `TEST 3B` na $R = 30$):**
  - Manja kutija ($40\times 52$, $h=0.25$): $E_{\text{int}}/E_N = 1.0086$, $F_z/F_N = 1.0254$;
  - Osnovna kutija ($52\times 68$, $h=0.25$): $E_{\text{int}}/E_N = 1.0021$, $F_z/F_N = 1.0092$;
  - Veća kutija ($64\times 80$, $h=0.25$): $E_{\text{int}}/E_N = \mathbf{1.0000}$, $F_z/F_N = \mathbf{1.0030}$;
  - Finija mreža ($52\times 68$, $h=0.16$): $E_{\text{int}}/E_N = \mathbf{0.9992}$, $F_z/F_N = \mathbf{1.0091}$.

## 4.3. Realno-vremenski slobodni pad u 3+1D talasnim jednačinama (`TEST 4`)

Dva solitona su puštena **iz mirovanja** na početnom razmaku $R_0 = 28$ (sa adijabatski usklađenim početnim uslovom na lokalnu pozadinu $\sigma_{\text{bg}} = 1 - C_{\text{drugi}}/R_0$, čime je uklonjen početni udarni talas), a zatim su **bez ikakvih ograničenja i bez ijedne gravitacione jednačine** evoluirane sirove talasne PDE ($\partial_t^2 \sigma = \nabla^2\sigma - 2|\psi|^2\sigma$, $\partial_t^2\psi = \nabla^2\psi - \sigma^2\psi$) do $T = 28$ (kauzalno izolovano od spoljašnje granice kutije $48\times 60$):

| Konfiguracija (`R_0 = 28`, `T = 28`) | Pad razmaka $R(t)$ | $a_{\text{rel}} / a_{\text{Njutn}}$ | $a_{\text{rel}} / a_{\text{1PN}}$ | Očuvanje $\Delta E / E$ | Maks. $|P_z|$ |
|---|---:|---:|---:|---:|---:|
| `S1 + S1`, u fazi ($\Delta\theta = 0$, $h = 0.25$) | $28.051 \to 25.763$ | 1.0824 | **0.9981** | $1.2\times 10^{-5}$ | $2.8\times 10^{-15}$ |
| `S1 + S1`, finija mreža ($\Delta\theta = 0$, $h = 0.16$) | $28.051 \to 25.764$ | 1.0812 | **0.9972** | $4.6\times 10^{-5}$ | $3.3\times 10^{-15}$ |
| `S1 + S1`, protivfaza ($\Delta\theta = \pi$) | $28.052 \to 25.779$ | 1.0667 | **0.9837** | $1.2\times 10^{-5}$ | $2.8\times 10^{-15}$ |
| `S1 + anti-S1` ($+Q$ i $-Q$) | $28.052 \to 25.771$ | 1.0738 | **0.9902** | $1.1\times 10^{-5}$ | $2.7\times 10^{-15}$ |
| `S2 + S1`, nejednake mase ($E_2/E_1 = 1.722$) | $28.084 \to 24.800$ | 1.1445 | **1.0099** | $1.5\times 10^{-5}$ | $1.4\times 10^{-1}$ |

**Ključno numeričko otkriće iz `TEST 4`:**
- Za `S1 + S1` na $R \approx 27$, numerički izmereno ubrzanje iz sirovih talasnih jednačina veće je od čistog Njutna za **$+8.12\%$** (nezavisno od rezolucije: $1.0824$ za $h=0.25$ i $1.0812$ za $h=0.16$). To **nije** numerička greška: faktor $\frac{1}{1 - C_1/R} \approx 1.081$ iz tačne skalarne geodezike $\mathbf{a} = -\nabla\ln\sigma$ predviđa upravo taj iznos i slaže se sa PDE simulacijom na **$0.2\%$–$0.3\%$** (`aRel/1PN = 0.9972`)!
- Za nejednake mase `S2 + S1` ($\tilde{\omega}_2 = 0.474$ naspram $\tilde{\omega}_1 = 0.664$), teži soliton `S2` ubrzava manje ($a_A = +0.00303$ vs 1PN $+0.00299$, odnos $1.011$), a lakši `S1` više ($a_B = -0.00552$ vs 1PN $-0.00547$, odnos $1.009$), sa odnosom ubrzanja $|a_B/a_A| = \mathbf{1.8248}$ naspram 1PN predviđanja $\frac{E_2}{E_1}\frac{1-C_1/R}{1-C_2/R} = \mathbf{1.8283}$ (neslaganje od samo **$0.19\%$**!). *(U asimetričnom slučaju `S2+S1`, malo dipolno zračenje $\sigma$ odnosi $|P_z|\sim 0.14$ iz kutije.)*

## 4.4. Negativne kontrole — eksperimentalna opovrgavanja neadekvatnih varijanti

1. **Kontrola 0 (`TEST 0` — §12.2 realno skalarno polje):** Lokalizovani paketi se rasipaju za svako $\lambda \in \{0, +1, -0.5\}$ ($E_{\text{jezgra}}(t=40)/E_0 = 2.5\%\text{–}4.4\%$). **Opovrgnuto.**
2. **Kontrola 1 (`TEST 3C(i)` — masivan medijator $m_\sigma = 0.15$):** Interakcija eksponencijalno opada kao Yukawa potencijal ($E_{\text{int}}(44) = -0.0029$ naspram $-1.1673$ za $m_\sigma = 0$, potiskivanje $400\times$). **Opovrgnuto kao dugodometna `1/r²` sila.**
3. **Kontrola 2 (`TEST 3C(ii)` — jedno kompleksno polje, Colemanova Q-kugla bez $\sigma$):** Interakcija opada eksponencijalno ($-9.32$ na $R=6$ na $-0.0014$ na $R=20$) i **menja znak** u odbojnu za $\Delta\theta = \pi$ ($+4.02$ na $R=6$). **Opovrgnuto kao univerzalna privlačna sila.**
4. **Kontrola 3 (`TEST 1B` — dodavanje gole mase $\alpha_b = 0.01$):** Narušava princip ekvivalencije na nivou $\eta = 3.15\times 10^{-2}$. **Opovrgnuto MICROSCOPE merenjem.**

---

# 5. Poređenje sa GR, QFT i empirijskim ograničenjima

Sledeća analiza pokazuje gde minimalni M-FLS model uspeva kao **konceptualni i Njutnovski dokaz principa**, a gde je **oštro opovrgnut** postojećim opažanjima:

| Empirijski / teorijski test | Status M-FLS modela | Kvantitativno objašnjenje |
|---|---|---|
| **Kavendiš / makroskopsko $1/r^2$ privlačenje** [R05], [R06] | **Prolazi** (uz $m_\sigma = 0$, $K_\sigma = c^4/(4\pi G)$) | Tačan $1/r^2$ limit za $R \gg k_0^{-1}$, bez statičkog „usisavanja“ i trenja. |
| **Princip ekvivalencije u mirovanju (MICROSCOPE)** [R07] | **Prolazi samo za $\alpha_b \lesssim 10^{-15}$** | Klasična skalna invarijantnost daje $M_g/M_i = 1$ tačno (uz Laueovu teoremu za samovezane statične sisteme); kvantne korekcije u QFT tipično narušavaju ovu finu usklađenost (problem mase dilatona). |
| **Kratkodometni testovi `1/r²` (Eöt-Wash)** [R10] | **Ograničava $k_0^{-1}$ i $m_\sigma$** | Preklapanje $\psi$-repova daje faznu/Yukawa korekciju na skali $r \sim k_0^{-1}$ (mora biti $\ll 50\ \mu\mathrm{m}$, tipično subatomska skala); maseni procep $m_\sigma$ mora biti ispod kosmoloških/Sunčevih granica. |
| **Savijanje svetlosti i Šapirovo kašnjenje (Cassini)** | **OPOVRGNUTO** | U konformno ravnoj skalarnoj metrici $ds^2 = \sigma^2(-c^2 dt^2 + d\mathbf{x}^2)$ nulti geodezici (svetlost) **ne skreću** ($\gamma_{\text{PPN}} = -1$ umesto GR $\gamma_{\text{PPN}} = +1$, Cassini: $\gamma - 1 = (2.1\pm 2.3)\times 10^{-5}$). Elektromagnetni tenzor ima trag $T^\mu{}_\mu = 0$, pa se u minimalnoj sprezi uopšte ne vezuje za $\sigma$. |
| **Precesija perihela Merkura i 1PN pad** | **OPOVRGNUTO** | Kao što je `TEST 4` direktno izmerio, skalarna geodezika $\mathbf{a} = -\nabla\ln\sigma$ daje suprotan znak 1PN korekcije i precesiju perihela $-\frac{1}{6}\Delta\phi_{\text{GR}}$ (retrogradna umesto $+43''/\text{vek}$). |
| **Frame-dragging (Gravity Probe B)** [R04] | **OPOVRGNUTO** | Statično skalarno polje $\sigma$ zavisi samo od $|\psi|^2$, ne od toka impulsa $T^{0i}$ ni od ugaonog momenta $J$, pa je $\Omega_{\text{FD}}^{\text{M-FLS}} = 0$ (naspram izmerenih $-37.2 \pm 7.2\ \mathrm{mas/god}$). |
| **Binarni pulsari (PSR J0737−3039A/B) i LVK talasi** [R09], [R22] | **OPOVRGNUTO** | Polje $\sigma$ ima spin-0 (skalarnu „dišuću“) polarizaciju talasa i emituje monopolno/dipolno zračenje u binarnim sistemima, što dupli pulsar isključuje na nivou $1.3\times 10^{-4}$, a LVK testovi polarizacije ograničavaju na čisti bezmaseni spin-2 (Weinberg [R14]). |

---

# 6. Kvantitativna opovrgljiva predviđanja i tabela testova (§22.6)

**Iskreno priznanje (u skladu sa §20, tačka 6):** Minimalni skalarni M-FLS model **ne daje** održivo novo empirijsko predviđanje koje bi pobedilo GR u prirodi — naprotiv, sva njegova kvantitativna odstupanja od GR u relativističkom režimu (1PN znak, $\gamma_{\text{PPN}}=-1$, $\Omega_{\text{FD}}=0$, skalarno zračenje) **već su opovrgnuta** postojećim opažanjima. Njegova stvarna naučna vrednost u ovoj fazi je kao **najmanji tačno rešivi mikrodinamički model** u kojem se (i) numerički dokazuje izvodljivost Faze A i Faze B, i (ii) precizno kvantifikuje *tačno koji strukturni elementi nedostaju* za Fazu C.

| Opservabl | Osnovno GR predviđanje | Novo predviđanje (minimalni M-FLS) | Parametri | Uslovi merenja | Najveće smetnje | Kriterijum opovrgavanja |
|---|---|---|---|---|---|---|
| Ubrzanje pri slobodnom padu u 1PN redu (`TEST 4`) | $a = -\frac{GM}{R^2}\left(1 - 4\frac{GM}{c^2 R}\right)$ (izotr. koord.) | $a = -\frac{G_{\text{eff}}M}{R^2}\left(1 + \frac{G_{\text{eff}}M}{c_s^2 R}\right)$ | $K_\sigma, c_s$ | Numerički 3+1D PDE (ili Sunčev sistem) | Početni talasni tranzijent; veličina mreže | Izmeren suprotan znak 1PN korekcije (**već opovrgnuto** perihelom Merkura) |
| Skretanje svetlosti / PPN parametar $\gamma$ | $\gamma_{\text{PPN}} = +1$ ($\Delta\theta_\odot = 1.75''$) | $\gamma_{\text{PPN}} = -1$ (nulto skretanje u konf. metrici) | — (strukturalno, spin-0) | Radio-interferometrija, Cassini Šapirovo kašnjenje | Sunčeva korona | $\gamma \neq -1$ (**već opovrgnuto** sa $>10^4\sigma$) |
| Eötvösov parametar $\eta$ (različite unutrašnje frekvencije) | $\eta = 0$ | $\eta = 0$ za $\alpha_b = 0$; $\eta \sim 3\,\alpha_b$ za $\alpha_b > 0$ | $\alpha_b$ (udeo gole mase) | MICROSCOPE (Ti vs Pt) | Termičke/elektrostatičke sile | $|\eta| > 2\times 10^{-15} \implies |\alpha_b| \lesssim 10^{-15}$ |
| Frame-dragging precesija $\Omega_{\text{FD}}$ | $\Omega_{\text{FD}} \simeq \frac{2GJ}{c^2 r^3}$ | $\Omega_{\text{FD}} = 0$ (čisto skalarno polje $\sigma$) | — (nema vektorski/tenzorski mod) | Gravity Probe B, LAGEOS | Geodetski drift, polarni momenti Zemlje | Detekcija $\Omega_{\text{FD}} \neq 0$ (**već opovrgnuto** GP-B, $5\sigma$) |
| Kratkodometna devijacija od $1/r^2$ (Eöt-Wash) | $\alpha = 0$ (tačno $1/r^2$) | Fazno zavisna korekcija na $r \sim k_0^{-1}$ i Yukawa $e^{-m_\sigma r}$ ako $m_\sigma > 0$ | $k_0, m_\sigma$ | Torziona vaga ($r \sim 50\ \mu\mathrm{m}$ – $\mathrm{m}$) | Kazimir, elektrostatika, multipoli | Ograničava $k_0^{-1} \ll 50\ \mu\mathrm{m}$ i $m_\sigma \ll (1\ \mathrm{AU})^{-1}$ |

---

# 7. Status i sledeći korak (prelaz na Fazu C)

## 7.1. Trenutni naučni status posle Faze A i Faze B

- **Kriterijum prolaska Faze A — ISPUNJEN:** Model ne zavisi od metafore „usisavanja prostora“, ima strogo definisane promenljive, SI jedinice, lokalne zakone očuvanja i numerički dokazane dinamički stabilne 3D lokalizovane pobuđenosti (`TEST 1`, `TEST 2`).
- **Kriterijum prolaska Faze B — ISPUNJEN:** Iz čistih mikrodinamičkih talasnih jednačina, bez unapred zadatog $-GMm/r$ potencijala, reprodukovani su univerzalno privlačenje, $1/r^2$ zakon ($E_{\text{int}}/E_N = 1.0000$, $F_z/F_N = 1.0030$), nezavisnost od faze i znaka naboja na velikim razmacima, slobodan pad u realnom vremenu i konvergencija po mreži i kutiji (`TEST 3A`, `TEST 3B`, `TEST 4`).
- **Ključna teorijska lekcija (most ka Fazi C):** Minimalni skalarni (spin-0) modul $\sigma$ dovoljan je za Njutnovu granicu i miro-ekvivalenciju, **ali je nedovoljan za relativističku gravitaciju**. Svaki nastavak hipoteze dinamičkog prostora koji želi da preživi testove GR mora zameniti jedno skalarno polje $\sigma(\mathbf{x}, t)$ **tenzorskim strukturnim poljem** (efektivnom simetričnom tenzorskom krutošću / deformacionom metrikom $g_{\mu\nu}(\mathbf{x}, t)$ sa bezmasenim **spin-2** kolektivnim pobuđenjima), uz poštovanje **Weinbergove teoreme** [R14] i **Weinberg–Wittenove teoreme (1980)** (koja zabranjuje složeni bezmaseni spin-2 kvant u fiksiranom Lorenc-invarijantnom ravnom prostoru sa kovarijantnim lokalnim $T_{\mu\nu}$, pa zahteva ili difeomorfizam-invarijantnu / pozadinski nezavisnu formulaciju, ili emergentnu Lorencovu simetriju iz fundamentalno nerelativističke/mrežne strukture!).

## 7.2. Predlog konkretnih koraka za Fazu C

1. **C1 — Dijagnostika efektivne metrike i svetlosti:** Ispitati da li uvođenje **tenzorske krutosti / anizotropnog medijuma** $K^{ij}(\mathbf{x}, t)$ (gde pobuđenost $\psi$ menja i brzinu propagacije i anizotropnu deformaciju strukture, analogno elastičnoj/nematičkoj metrici) može dati izotropni limit $g_{00} = -(1 + 2\Phi/c^2)$, $g_{ij} = (1 - 2\Phi/c^2)\delta_{ij}$ sa $\gamma_{\text{PPN}} = +1$ (tačno savijanje svetlosti).
2. **C2 — Rotacija i gravitomagnetizam (veza sa §1.5 i §9 dosijea):** Proširiti 3+1D simulaciju na **rotirajuće (vrtložne, $m_\varphi \neq 0$) pobuđenosti** i ispitati koji minimalni vektorski/tenzorski stepen slobode strukture (npr. polje toka/pomeranja povezano sa $T^{0i}$) stvara neparni signal $S_{\text{odd}}(\omega)$ i frame-dragging bez viskoznog trenja.
3. **C3 — Weinberg–Wittenova prepreka:** Formalno odlučiti (Otvoreno pitanje #1 i #2 iz §19) da li se ide putem (a) **emergentne Lorencove simetrije** iz diskretne/kvantne mreže ili kondenzovanog analoga (gde se Weinberg–Witten zaobilazi jer Lorencova simetrija nije fundamentalna na UV skali, ali je teško sačuvati je do $10^{-15}$ na IR skali), ili (b) **fundamentalne pozadinski nezavisne dinamike** (gde je sprega sa $T_{\mu\nu}$ automatski kovarijantna i vodi direktno ka Ajnštajnovim jednačinama).
