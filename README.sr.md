# The Grand Unifying Theory

**Šta ako je materija prostor u kretanju?** · [English](README.md)

![Dva svetleća čvora nalik talasima dele zakrivljenu plavu mrežu, a u daljini se vidi spiralna galaksija.](figures/dynamic-space-hero.jpg)

*Zamislite da su dva sjajna čvora i prostor između njih sačinjeni od istog. Slika je ilustracija te ideje, generisana veštačkom inteligencijom.*

*Ovo je prevod README-a sa engleskog jezika. Ako se dve verzije razlikuju, merodavna je [engleska verzija](README.md).*

Vrtlog može da ostane na jednom mestu dok voda i dalje teče. Da li bi čestica u mirovanju mogla da bude obrazac neprekidnog kretanja u samom prostoru? I da li bi isti proces koji je drži na okupu mogao da objasni zašto druga čestica pada ka njoj?

Ovu ideju zovemo **hipoteza dinamičkog prostora**. U jednom od naših modela obrazac može da zadrži svoj oblik i da privuče drugi obrazac. **Da li bi se svetlost savila dok prolazi pored njega?** Geometrija koju smo izgradili od polja odgovornog za privlačenje [predvidela je da u vodećem redu uopšte nema skretanja](#zašto-je-gravitaciju-tako-teško-reprodukovati).

[Ideja](#kako-je-počelo) · [Šta nas je navelo da promenimo mišljenje](#kako-se-naše-mišljenje-menjalo) · [Rezultati](#šta-smo-do-sada-otkrili) · [Otvorena pitanja](#kuda-bi-ovo-moglo-da-vodi) · [Kako radi laboratorija](#kako-se-istraživanje-sprovodi) · [Vodič kroz istraživanje](#istražite-rad) · [Pokrenite provere](#reprodukujte-rad)

## Dokle smo stigli

*22. decembar 2026. · Naučni dokazi zaključno sa [21. decembrom](docs/research/daily-reports/2026-12-21-lab-20261221-1413-a3d7.md) · Nezavisno istraživanje uz pomoć veštačke inteligencije · Još bez ljudske recenzije*

- **Šta funkcioniše?** [Jednostavan model unutrašnjeg kretanja](#može-li-se-dinamički-obrazac-ponašati-kao-materija) daje lokalizovan objekat. Umemo da [povežemo njegovu energiju sa jačinom njegovog polja](#šta-meri-polje-dugog-dometa).
- **Šta ostaje otvoreno?** Poremećeni objekat pratili smo oko dvanaest ciklusa. [Svih 12 testova za rast poremećaja](#da-li-raniji-rezultati-izdržavaju-ponovnu-proveru) ostalo je bez zaključka. Uz to smo [prostor-vreme u kome objekat živi uzeli kao zadato](#može-li-i-samo-prostor-vreme-da-nastane).
- **Gde bi recenzent mogao da pomogne?** Kod pet konačnih matrica program za rešavanje [prijavio je manje pozitivnih realnih korena nego što matematika zahteva](#numeričko-pitanje-za-recenzente). Zabeležili smo te brojeve i naveli koji ulazni podaci nedostaju.

Dokazi da materija i gravitacija imaju zajedničko poreklo i dalje su slabi. Nemamo ujedinjenu teoriju, eksperimentalnu potvrdu niti predviđanje koje bi izdvojilo ovu hipotezu. [Procena naučnog savetnika od 22. decembra](docs/research/SCIENTIFIC_ADVISOR_ASSESSMENT_2026-12-22.md) objašnjava šta bi taj sud promenilo.

## Kako je počelo

Ova ideja mi je prvi put pala na pamet **2015. godine**. Ja sam softverski inženjer i zaljubljenik u fiziku. Duboko u sebi verujem da su stvari u prirodi jednostavne, ili da nastaju iz jednostavnih pravila. Stalno sam se vraćao sličnosti između spiralne galaksije i vrtloga. [Talasi gustine](https://en.wikipedia.org/wiki/Density_wave_theory) koji se proučavaju u galaksijama zasebno su fizičko pitanje. Mene je držalo nešto drugo. Lako sam mogao da pokažem prstom na vrtlog, da gledam kako se kreće i da ga doživim kao predmet, iako se voda u njemu stalno menja.

> **Šta ako je materija nešto što prostor čini?**

Deset godina pokušavao sam to pitanje da pretočim u reči dovoljno precizne da se mogu proveriti. Godine 2025. počeo sam da ga razrađujem uz pomoć AI sistema. Godine 2026. počeli smo da pravimo matematičke modele, da pokrećemo simulacije i da od drugih sistema tražimo da osporavaju rezultate. Kada kažem *mi*, mislim na sebe i na [AI sisteme koje usmeravam](#kako-se-istraživanje-sprovodi).

Zašto krenuti od jednog jedinog objekta? U kvantnoj teoriji polja čestice su pobuđenja polja. U opštoj teoriji relativnosti geometrija prostor-vremena odgovara na materiju i energiju. Želeo sam da saznam da li ista pravila mogu da proizvedu i objekat i geometriju oko njega.

Ime projekta izražava tu širu potragu za [teorijom svega](https://en.wikipedia.org/wiki/Theory_of_everything). U fizici čestica [teorija velikog ujedinjenja](https://en.wikipedia.org/wiki/Grand_Unified_Theory) (Grand Unified Theory) ima uži cilj, da ujedini jaku, slabu i elektromagnetnu interakciju. Kao uvod pogledajte [CERN-ov uvod u Standardni model](https://home.cern/science/physics/standard-model/) i tekst [Relativity and the Quantum](https://www.einstein-online.info/en/spotlights/quantum/).

### Četiri aksioma

[Izvorni dosije u §2](docs/Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md) beleži prvobitne postulate na srpskom. Evo njihove formulacije.

> **Aksiom 1.** Prostor i materija su manifestacije jedne fundamentalne fizičke strukture.
>
> **Aksiom 2.** Materija nastaje kao lokalizovana, stabilna dinamička konfiguracija te strukture.
>
> **Aksiom 3.** Energija i masa su makroskopske veličine povezane sa dinamikom i organizacijom tih konfiguracija.
>
> **Aksiom 4.** Prisustvo lokalizovane pobuđenosti menja dinamička svojstva okolne strukture.
>
> **Hipoteza o gravitaciji.** Gravitaciono privlačenje nastaje kao kolektivni odgovor te strukture na takve lokalne promene, dok rotacija i druga organizovana kretanja mogu stvarati dodatne, usmerene efekte.

![Jedna predložena struktura dovodi do postojanih obrazaca i do efektivne geometrije. Zajedno oni određuju kako obrasci međusobno deluju.](figures/concept-map.svg)

*Svaku strelicu tek treba izvesti. Najteže je objasniti kako bi pravila koja stvaraju objekat mogla da odrede i rastojanja, vremena i putanje koje se mere oko njega.*

Pod *kretanjem* podrazumevamo promenu koja leži u osnovi svega. Aksiomi ne kažu šta se menja, kako se menja, niti da li su vreme i rastojanje fundamentalni. Tu nastaje test za samu ideju. Kada bismo reč „prostor“ zamenili rečju „polje“ i sva opažanja ostala ista, kako bi iko mogao da razlikuje te dve ideje?

## Kako se naše mišljenje menjalo

### Novembar 2026. · Obrazac koji bi mogao da se drži na okupu

U [prvom istraživanju lokalizovane materije](docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md) naišli smo na problem. Statična grudva mogla je da snizi svoju energiju tako što se skupi. Jednom polju dali smo unutrašnje kretanje koje može da traje i kada oblik miruje. Drugo polje omogućilo je grudvi da utiče na udaljenog suseda.

Rezultat smo opisali kao stabilnu materiju, privlačenje koje slabi sa kvadratom rastojanja i princip ekvivalencije u mirovanju. Izveštaj je već tada prepoznao teškoću sa svetlošću. Gledano unazad, i reči *stabilan* i *ekvivalentan* koristili smo suviše slobodno.

### Kako je pogrešan odgovor prošao naš test

Uporedili smo jačinu polja daleko od objekta sa ukupnom energijom konfiguracije. Naš program ispisao je `1.000000` za odnos koji treba da bude jednak jedinici ako polja zadovoljavaju jednačine. Zatim je [revizija izvođenja](research/track-c/C1-virial-identity/AUDIT.md#3-broken-premise-counterexamples-and-controls) isprobala profil namerno podešen tako da prođe tu proveru.

**Pogrešan profil je prošao.** U jednom pokušaju odnos je bio jednak jedinici na šesnaest decimala, iako je u jednoj jednačini polja postojala velika greška. Matematički identitet je ostao na snazi. Da bismo proverili predloženo rešenje, morali smo da izmerimo i koliko ono promašuje svaku jednačinu.

Možete pogledati [kontrolne redove u CSV datoteci](data/lab/c1_virial/nonsolution_controls.csv) ili pročitati [dva primera jedan pored drugog](docs/research/SCIENTIFIC_ADVISOR_ASSESSMENT_2026-12-22.md#a-number-that-looked-decisive). Ovo numeričko zapažanje u registru tvrdnji još nije recenzirano (C1A-05).

### Šta je promenila decembarska provera

| Šta smo naučili | Šta smo promenili |
| --- | --- |
| Jedna grudva preživela je jedan poremećaj tokom oko dvanaest ciklusa. Drugačiji test za rast poremećaja dao je [12 ishoda bez zaključka](data/lab/b4s/verdicts.csv). | Sada razlikujemo to koliko je nešto trajalo od dokaza da je stabilno. |
| [Test sile između dva objekta](research/track-b/B6d-two-body-solver-control/REPORT_STAGE2C.md) promenio je ishod iz pada u prolaz kada smo promenili postupak na granici simulacije. | Pre nego što sudimo o zakonu sile, moramo da utvrdimo kako se rezultat ponaša dok se granica udaljava. |
| [Skalarna geometrija](docs/Faza_C1_Efektivna_Metrika_i_Svetlost.md) predvidela je da svetlost u vodećem redu uopšte ne skreće. | Neuspeh sledi iz samih jednačina. Finija rezolucija ga ne može popraviti. |

To nas je vratilo na [pitanje iz §5.3 izvornog dosijea](docs/Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md). Može li **jedan model** da proizvede i objekat, i njegov otpor ubrzanju, i geometriju koju osećaju drugi objekti? Tri uspeha u tri različita modela to pitanje bi i dalje ostavila bez odgovora.

Promenu procene možete pratiti od [4. decembra · rizik da pretpostavimo ono što se nadamo da ćemo izvesti](docs/research/SCIENTIFIC_ADVISOR_ASSESSMENT_2026-12-04.md#4-the-greatest-scientific-danger-circular-emergence) do [22. decembra · šta su eksperimenti zaista mogli da presude](docs/research/SCIENTIFIC_ADVISOR_ASSESSMENT_2026-12-22.md#what-the-original-experiments-could-not-decide). Obe su datirane procene veštačke inteligencije. [Istorija procena](docs/research/assessments/README.md) navodi sve tri datirane procene, uključujući i onu od 17. decembra.

## Šta smo do sada otkrili

### Može li se dinamički obrazac ponašati kao materija?

Zamislite kazaljku sata u svakoj tački prostora. Blizu središta kazaljke su duge. Daleko od njega skupljaju se gotovo do nule. Sve se okreću istom brzinom. U svakom trenutku njihove dužine ocrtavaju isti lokalizovan oblik, iako se svaka kazaljka pomerila.

To je ideja **solitona**, lokalizovane konfiguracije polja koja zadržava svoj oblik. Kazaljke predstavljaju unutrašnju fazu kompleksnog polja. Gustina energije ostaje nepromenjena. Ništa ne mora telesno da se vrti u prostoru.

$$
\psi(\mathbf{x},t)=f(r)e^{-i\omega t}.
$$

Ovde $f(r)$ daje dužinu kazaljke na rastojanju $r$, a $\omega$ određuje brzinu njenog okretanja. [Model sa dva polja i njegove pretpostavke](publication/2026-12/TECHNICAL_REPORT.md#31-model-and-premises) opisuju klasični Friedberg-Lee-Sirlin model sa realnim poljem bez mase (M-FLS). Ravno prostor-vreme, polja i njihovu interakciju zadajemo na samom početku.

### Da li raniji rezultati izdržavaju ponovnu proveru?

**Postojanost.** Amplitudu smo poremetili za 5% bez narušavanja sferne simetrije. Grudva je ostala lokalizovana tokom približno dvanaest unutrašnjih perioda. [Reprodukcija radijalne simulacije](research/track-b/B1-e7-reproduction/REPORT.md) poklopila se sa svih 59 izvornih vrednosti u tabeli i uhvatila dve greške u tome kako smo opisali to izvođenje.

- Naboj u jezgru na kraju se promenio za 0,00273%. Najveće zabeleženo odstupanje usput iznosilo je 0,00517%.
- Izmereni pad energije iznosio je 0,14% **ukupne** energije, što odgovara 2,16% **dodatne** energije koja je uneta. Na ovu brojku utiču postupak na granici domena i oblast u kojoj se meri.

**Stabilnost.** [Drugi program za rešavanje](research/track-b/B2_MFLS_BRANCH_CRITERIA.md#5-numerical-results) našao je dva ohrabrujuća znaka u svih 880 uzorkovanih tačaka. Objekat je imao manje energije nego što bi mu bilo potrebno da se, uz navedene pretpostavke, potpuno rasprši u slobodne čestice. Uz to je njegov naboj opadao kako je rasla brzina unutrašnjeg okretanja. [Nijedan od ta dva testa ne govori nam da li će mali poremećaj rasti](research/track-b/B2_MFLS_BRANCH_CRITERIA.md#7-what-each-criterion-establishes-for-this-system-and-what-it-does-not).

[Izveštaj laboratorije od 2. decembra](docs/research/daily-reports/2026-12-02-lab-20261202-0859-5fff.md) opisuje AI recenziju oba zadatka. [Registar tvrdnji](publication/2026-12/CLAIMS_REGISTER.md) i dalje vodi detaljne numeričke stavke B1-01, B2-02 i B2-04 kao nerecenzirane. Razlog objašnjavaju njegove [beleške sa recenzije](publication/2026-12/CLAIMS_REGISTER.md#per-entry-notes-r2-review-mapping). Recenzent može da potvrdi znak nagiba, a da ne proveri svaku procenu preciznosti. Recenzent sa sistema drugog AI provajdera potvrdio je granicu tog argumenta (B2-17). Tek treba da pokažemo da taj nagib garantuje stabilnost.

Poseban eksperiment pitao je da li mali poremećaji rastu eksponencijalno. Na četiri frekvencije i tri ugaona obrasca dva načina procene usitnjavanja mreže svaki put su se razišla. Pravilo koje smo postavili pre testa daje [12 presuda bez zaključka](data/lab/b4s/verdicts.csv) (B4S-01). Kasniji [rezultat o konačnim matricama](#numeričko-pitanje-za-recenzente) odgovara na drugačije pitanje.

### Šta meri polje dugog dometa?

Drugo polje, $\sigma$, pruža se daleko izvan objekta. Njegova jačina na daljinu zapisana je u koeficijentu $C$. Za stacionarna rešenja koja ovde proučavamo $C$ je vezan za ukupnu energiju $E$.

$$
\sigma(r)=\sigma_\infty-\frac{C}{r}+O(r^{-2}), \qquad 4\pi C\sigma_\infty=E.
$$

[Izvođenje iz skaliranja i ravnoteže napona](research/track-c/C1-virial-identity/AUDIT.md#2-step-by-step-re-derivation) važi za regularna, stacionarna rešenja konačne energije neizmenjenog klasičnog modela sa poljem bez mase, u tri ravne prostorne dimenzije i uz navedeno opadanje u beskonačnosti (C1A-01/02). Ako se skalarni naboj nazove *gravitacionom masom*, dodaje se još jedna pretpostavka. Sama formula ne može da nam kaže da li različiti objekti padaju na isti način.

Polje oblika $1/r$ već ima gradijent srazmeran $1/r^2$. U našem [proračunu sa dva izvora](research/track-b/B6d-two-body-solver-control/REPORT_STAGE2C.md) profile materije držali smo fiksnim i pustili samo skalarno polje da se prilagodi. Nijedan od dva postupka na granici ne rešava pitanje fizičkog limesa (B6D-24). [Tabela ekstrapolacije](data/lab/b6d/stage2d/extrapolation.csv) poredi dve procene sile unutar ovog modela. Procenti u njoj opisuju koliko se one razilaze.

### Zašto je gravitaciju tako teško reprodukovati?

**Okrenite satove unazad.** U [jednačinama polja](publication/2026-12/TECHNICAL_REPORT.md#31-model-and-premises) skalarni izvorni član je $2\lvert\psi\rvert^2\sigma$. Zamena $\omega$ sa $-\omega$ pri fiksnom profilu menja znak naboja, a ovaj član ostaje isti. Veličina frekvencije i dalje može da utiče na profil. Samo privlačenje ne može da nam kaže da li gravitaciju izaziva upravo kretanje.

**Pošaljite talas pored objekta.** Interakcije u tim jednačinama ne sadrže izvode. Oko glatke grudve najviši izvodi i dalje opisuju talase na prvobitnom ravnom prostor-vremenu. Talas može da se raseje ili da nakupi fazni pomak, a da njegov čeoni deo prati isti ravni svetlosni konus. Ova dva zapažanja su naše čitanje jednačina. Modelu i dalje nedostaje fizičko objašnjenje svetlosti.

**Pokušajte da savijete svetlost.** [Zaseban proračun skretanja svetlosti i vremenskog kašnjenja](docs/Faza_C1_Efektivna_Metrika_i_Svetlost.md) pridružio je skalarnom polju kandidatsku geometriju. Uz navedene pretpostavke o regularnosti i asimptotskom ponašanju parametar slabog polja je $\gamma_{\mathrm{PPN}}=-1$. Vodeće skretanje iščezava. Opšta teorija relativnosti daje $+1$, u saglasnosti sa [Kasinijevim merenjem blizu Sunca](https://www.nature.com/articles/nature01997). To isključuje ispitanu konstrukciju za ovu namenu. Druge teorije sa skalarnim poljima ostaju moguće.

### Može li i samo prostor-vreme da nastane?

Pokušali smo da [napravimo model sa dve polarizacije gravitacionih talasa](docs/Faza_C3_Weinberg_Witten_i_Emergentni_Spin2.md). [Revizija tenzorskog proračuna](docs/reviews/001-independent-audit-a-i0.md) našla je da smo sami uneli ograničenja koja biraju željene modove. [Spin-2 benchmark](benchmarks/j1/STAGE0_SPEC_v0.2.md#1-precise-research-question) pita da li takva ograničenja mogu da proisteknu iz mikroskopskih pravila. Ni [recenzija GPT-6 konstrukcije](benchmarks/j1/reviews/antigravity-on-gpt6.md) ni [recenzija Antigravity argumenta](benchmarks/j1/reviews/codex-on-antigravity.md) ne uspostavljaju kandidata koji ispunjava uslove, niti opšti dokaz nemogućnosti.

Uz to smo [rasuli događaje po poznatom prostor-vremenu](docs/Faza_E2_Kauzalna_Mreza_i_Lorencova_Simetrija.md) i vodili evidenciju o tome koji događaji mogu da utiču na druge. Iz tih odnosa mogli smo da rekonstruišemo deo prvobitne geometrije. Teži problem je objasniti zašto je ta geometrija uopšte nastala.

### Šta nismo uradili

Još nismo izveli izmerene mase čestica niti pravila kvantne mehanike. Nemamo mikroskopski opis crnih rupa ni [tamne materije](https://en.wikipedia.org/wiki/Dark_matter). Istražili smo moguće objašnjenje [tamne energije](https://en.wikipedia.org/wiki/Dark_energy) pomoću fluktuirajuće kosmološke konstante. Verzije ispitane u [izvornom kosmološkom istraživanju](docs/Faza_F_Sorkin_Spregnutost_i_Everpresent_Lambda.md) i u [njegovoj reviziji](docs/Faza_G_Everpresent_Rev_i_BMV_Izvodljivost.md) nisu prošle svoje opservacione filtere. Taj zaključak važi samo za ispitane verzije.

## Kuda bi ovo moglo da vodi

**Možemo li predvideti skretanje svetlosti, a da ga ne podešavamo?** Prvo treba pokazati zašto nastaju potrebni modovi gravitacionih talasa i šta isključuje dodatne modove. Zatim, ako neki kandidat ispuni uslove, pad jedne vrste objekata iskoristiti da se odredi jačina interakcije. Potom predvideti pad druge vrste objekata i skretanje ili kašnjenje svetlosti bez ponovnog podešavanja parametara. Čak bi nam i posle uspeha ostalo da nađemo predviđanje po kom se hipoteza razlikuje od postojeće fizike.

Za soliton nam je nadohvat ruke jedno manje pitanje. Šta se dešava ako ga poremetimo samo sa jedne strane? Koristan trodimenzionalni test razlikovao bi pomeranje celog objekta od raspadanja njegovog oblika i proverio bi da li rezultat opstaje u većoj kutiji i na finijoj mreži. [Predloženi testovi stabilnosti](docs/research/SCIENTIFIC_ADVISOR_ASSESSMENT_2026-12-22.md#two-useful-tests-of-the-existing-soliton) objašnjavaju šta bi time bilo utvrđeno i koje [matematičke granice još nedostaju](research/track-b/B4k-krein-index/REPORT_STEP5.md).

Ovo su predlozi. [Zamrznuti redosled benchmarka](benchmarks/j1/STAGE0_SPEC_v0.2.md) zahteva prvu fazu koja ispunjava uslove i posebno odobrenje vlasnika pre rada na sprezi sa materijom.

### Numeričko pitanje za recenzente

**Kako pouzdano prebrojati rastuće modove kada se sopstvena vrednost nalazi izuzetno blizu nule?** Pozitivna realna stopa rasta znači da mali poremećaj u linearizovanom sistemu raste eksponencijalno.

U pet od osam konačnih problema program u dvostrukoj preciznosti nije prijavio nijednu sopstvenu vrednost sa pozitivnim realnim delom i imaginarnim delom tačno jednakim nuli. Promena znaka pokazuje da svaki od osam problema mora imati bar jedan pozitivan realan koren. Cenili bismo granicu greške, referencu ili nezavisnu proveru tog broja.

<details>
<summary><strong>Pogledajte argument o matrici, osam rezultata i ulazne podatke koji nedostaju</strong></summary>

Za neprojektovane matrice sa korakom mreže $h=0.1$ posmatrajte

$$
Q(\lambda)=K+\lambda G+\lambda^2 I.
$$

Zabeležena analiza nalazi da je $K$ nesingularna sa jednom negativnom sopstvenom vrednošću. Tada je $\det Q(0)<0$, a $\det Q(\lambda)>0$ za dovoljno veliko pozitivno $\lambda$. Neprekidnost daje pozitivan realan koren.

- [Prvih pet slučajeva](data/lab/b4k/step3/results.csv) i [preostala tri slučaja](data/lab/b4k/step3b/results.csv) beleže rezultate LAPACK rutine `DGEEV` za kompanjonske matrice (B4K-07 i B4K-10).
- Za $\omega=0.474$, $h=0.1$ i spoljašnji poluprečnik $R=60$ [tačni znaci determinante](data/lab/b4k/step3b/bracket.csv) smeštaju koren između $6.126356\times10^{-8}$ i $6.251503\times10^{-8}$ (B4K-11). To je daleko ispod prvobitnog praga rasta od $10^{-3}$.
- Izvezena matrica, [matrica sa vraćenom faznom simetrijom](research/track-b/B4k-krein-index/REPORT_STEP3B.md) i jednačine neprekidnog polja tri su različita problema. Samo neslaganje u broju ne može da identifikuje određeni vraćeni par, da utvrdi grešku programa za rešavanje niti da presudi o fizičkoj stabilnosti.

[Revizija ponovnog izvođenja](research/track-b/xaudit-reexec-t1221-9da2ce/AUDIT.md) našla je hešove i rezimee, ali nije mogla ponovo da izračuna heš izvornih privremenih izvoza. Benchmark koji se može reprodukovati traži odgovarajuću matricu i proveru koja radi direktno nad njom. Radi poređenja navedite, molimo, kontrolni zbir ulaza, program za rešavanje, preciznost i rezultat.

</details>

## Kako se istraživanje sprovodi

Ja određujem pravac i odlučujem šta će biti objavljeno. Claude Code koordinira veliki deo lokalnog rada. OpenAI Codex i Google Antigravity doprinose proračunima, nezavisnim implementacijama i kritikom. Program u Pythonu, koji zovemo runner, upravlja zadacima i proverama. Zakazani ChatGPT savetnik pregleda napredak.

![Vlasnik usmerava lokalnu laboratoriju. GitHub čuva izveštaje i recenzije, a savetnik vraća preporuke laboratoriji.](figures/lab-loop.svg)

*[Vodič za laboratoriju](docs/research/AI_RESEARCH_WORKFLOW.md#5-life-of-a-research-task) prati zadatak od dodele do recenzije. [Javni snimak](https://github.com/flackjap/the-grand-unifying-theory--public) deli kopiju rada bez privatne Git istorije.*

Zadatak može biti završen, a da dokazi i dalje budu nepotpuni. [Dnevni izveštaji](docs/research/daily-reports/) beleže šta je pokrenuto i šta nije uspelo. [Registar tvrdnji](publication/2026-12/CLAIMS_REGISTER.md) beleži koji su pojedinačni iskazi recenzirani. „Cross-provider“ znači da je rad pregledao sistem drugog AI provajdera. Ljudska recenzija i dalje nedostaje.

### Kako ispravljamo greške

Jedan rani proračun dao je negativnu srednju vrednost uzajamne informacije, mere korelacije između dve oblasti. Našli smo grešku u numeričkom programu za rešavanje. Ispravka te greške ostavila je spornu srednju vrednost nepromenjenom. Kada smo isti odsek primenili na svaku oblast i na njihovu uniju, negativna srednja vrednost u ovom testu je nestala. Prvobitnu tvrdnju smo povukli. [Kontrolisano ponovno izvođenje i povlačenje](docs/reviews/002-f1-h1-i1-tqli-replay-erratum.md) objašnjavaju kako je menjanje po jednog izbora razdvojilo ta dva efekta.

Isti oprez važi i za naše grafikone. U istorijskom poređenju ispod program je ocenjivao vrednosti koje su mu bile zadate. Neke od tih vrednosti došle su pravo iz opšte teorije relativnosti. Svaki red čitajte kao poređenje sa opservacionim granicama. Sam grafikon ne može da vam kaže koja su predviđanja potekla iz samog modela.

![Istorijsko poređenje šest kandidatskih modela na osam testova, uključujući privlačenje, skretanje svetlosti i gravitacione talase.](figures/fig1_eight_pillar_filter.svg)

*[Otvorite grafikon u punoj veličini](figures/fig1_eight_pillar_filter.svg) · [Pratite poreklo brojeva](docs/reviews/empirical-provenance-ledger.md) · [Pročitajte reviziju načina ocenjivanja](docs/reviews/001-independent-audit-a-i0.md)*

## Istražite rad

### Čitanje decembarskih nacrta

| Ako želite da… | Počnite od… |
| --- | --- |
| Pročitate argument bez matematike | [What If Matter Is a Motion of Space Itself?](publication/2026-12/POPULAR_SCIENCE_ARTICLE.md) je radni članak za širu publiku. |
| Proverite neko izvođenje | [Models, results and limits](publication/2026-12/TECHNICAL_REPORT.md) daje jednačine, pretpostavke, numeričke metode i procene greške. |
| Proverite neku tvrdnju ili njene izvore | Potražite u [registru tvrdnji](publication/2026-12/CLAIMS_REGISTER.md) oznaku kao što je `B4S-01`. Pratite kolonu sa dokazima do proračuna, a [bibliografiju](publication/2026-12/REFERENCES.md) do ranijih radova. |
| Vidite šta projekat može da odbrani | [Decembarska procena](docs/research/SCIENTIFIC_ADVISOR_ASSESSMENT_2026-12-22.md#three-outcomes-that-call-for-different-responses) poredi neuspelo predviđanje, test bez zaključka i rezultat osetljiv na svoju postavku. |

[Radni prostor za publikacije](publication/2026-12/README.md) sadrži privremene rukopise. [Pregled dokaza od 21. decembra](docs/research/daily-reports/2026-12-21-lab-20261221-1413-a3d7.md) objašnjava koje su provere u potpunosti pokrile tvrdnje. Za naknadni rad pogledajte [dnevne zapise laboratorije](docs/research/daily-reports/).

### Tehnička mapa

Izvorni izveštaji po fazama pisani su na srpskom. Oznake u zagradama odgovaraju starijim izveštajima i izvornim datotekama. [Popis prevoda](docs/en/TRANSLATION_STATUS.md) prati izdanja na engleskom.

**Materija i gravitacija**

- [Lokalizovana rešenja u modelu sa dva polja (A-B)](docs/Faza_A_B_Mikrodinamicki_Model_MFLS_E7.md) · [Reprodukcija prve simulacije](research/track-b/B1-e7-reproduction/REPORT.md) · [Energija i naboj kao pokazatelji stabilnosti](research/track-b/B2_MFLS_BRANCH_CRITERIA.md)
- [Skretanje svetlosti i vremensko kašnjenje (C1)](docs/Faza_C1_Efektivna_Metrika_i_Svetlost.md) · [Rotacija i povlačenje referentnih sistema (C2)](docs/Faza_C2_Rotacija_i_Gravitomagnetizam.md) · [Dve polarizacije gravitacionih talasa (C3)](docs/Faza_C3_Weinberg_Witten_i_Emergentni_Spin2.md)
- [Privlačenje dugog dometa između solitona](https://arxiv.org/abs/1010.0030) autora Levina i Rubakova i [solitoni u modelu sa poljem bez mase](https://arxiv.org/abs/1805.11929) autora Loika, Perapečke i Šnira daju pozadinu prvog istraživanja.

**Geometrija, kvantne korelacije i kosmologija**

- [Kvantna spregnutost i osam opservacionih testova (D-E)](docs/Faza_D_E_Spregnutost_Empirijski_Filter_i_Testovi.md) · [Rekonstrukcija geometrije iz kauzalnog poretka (E2)](docs/Faza_E2_Kauzalna_Mreza_i_Lorencova_Simetrija.md)
- [Entropija i fluktuirajuća kosmološka konstanta (F)](docs/Faza_F_Sorkin_Spregnutost_i_Everpresent_Lambda.md) · [Revidirana kosmologija i eksperimentalna izvodljivost (G)](docs/Faza_G_Everpresent_Rev_i_BMV_Izvodljivost.md)
- [Korelacije u zakrivljenom prostor-vremenu (I1)](docs/Faza_I1_Zakrivljena_Uzajamna_Informacija_i_Defekti.md) · [Šta je ponovno izvođenje ispravilo](docs/reviews/002-f1-h1-i1-tqli-replay-erratum.md)
- [Mogu li deterministička pravila da reprodukuju kvantnu statistiku?](docs/research/QUANTUM_FOUNDATIONS_OWNER_INPUT.md) beleži mogući budući pravac i ograničenja koja nameću Belove korelacije.

**Eksperimenti i izvodljivost**

- [Može li gravitacija da spregne dve mase? (E1)](docs/Faza_E1_BMV_Kvantna_Spregnutost_Gravitacije.md) uvodi predlog Bosea, Marleta i Vedrala. [Studija o dizajnu interferometra (I2)](docs/Faza_I2_BMV_Stern_Gerlach_i_Humpty_Dumpty.md) ispituje kako bi se putanje mogle razdvojiti i ponovo spojiti.
- [Korelacije vakuuma i budžet šuma za GQuEST (H)](docs/Faza_H_Zakrivljeni_SJ_i_GQuEST.md) istražuje šta bi interferometar mogao da detektuje. Ove studije procenjuju predložene eksperimente. Nemamo nikakvu eksperimentalnu detekciju o kojoj bismo izvestili.

### Da li bi prostor mogao da se ponaša kao medijum?

Ako svetlost putuje kroz medijum, da li bismo mogli da otkrijemo svoje kretanje kroz njega? [Majkelson-Morlijev eksperiment](https://en.wikipedia.org/wiki/Michelson%E2%80%93Morley_experiment) nije našao pomeraj koji se očekivao od jednostavnog nepokretnog [etra](https://en.wikipedia.org/wiki/Luminiferous_aether). Zapitali smo se šta bi lenjir izmerio kada bi i sam bio obrazac napravljen od tog medijuma.

U [studiji o lenjirima i satovima (I0)](docs/Faza_I0_Challenge_Prostor_Kao_Medijum.md) jednodimenzionalni obrazac skratio se onako kako relativnost predviđa. Njegova jednačina već je imala Lorencovu simetriju. Dublja teškoća je objasniti zašto bi različite vrste talasa imale istu graničnu brzinu.

![Levi panel poredi obrazac polja u kretanju sa relativističkim predviđanjima. Desni panel poredi ilustrativne razlike brzina sa ograničenjem iz GW170817.](figures/fig6_medium_challenge.svg)

*[Pogledajte celu sliku](figures/fig6_medium_challenge.svg). Levi panel proverava simetriju koja je ugrađena u jednačine. Da bi se desni panel uporedio sa spajanjem neutronskih zvezda GW170817, talase modela treba poistovetiti sa svetlošću i gravitacionim talasima.*

<details>
<summary><strong>Istorijske paralele, od vrtložnih atoma do slike crne rupe kao reke</strong></summary>

Kelvin je predložio [vrtložne atome](https://en.wikipedia.org/wiki/Vortex_theory_of_the_atom). [Vilijam Kliford](https://en.wikipedia.org/wiki/William_Kingdon_Clifford) istraživao je ideju da bi materija mogla biti varijacija zakrivljenosti prostora. Viler je kasnije proučavao [geone](https://en.wikipedia.org/wiki/Geon_%28physics%29), konfiguracije koje na okupu drži sopstvena gravitacija.

U Painlevé-Gullstrand koordinatama geometrija oko nerotirajuće crne rupe može se zamisliti kao reka koja teče ka unutra. Na horizontu njena brzina dostiže brzinu svetlosti. Hamilton i Lisle opisuju ovaj [model reke za crne rupe](https://arxiv.org/abs/gr-qc/0411060). Isto prostor-vreme može se opisati i bez tog toka.

U [analognoj gravitaciji](https://en.wikipedia.org/wiki/Analog_models_of_gravity) zvuk u fluidu koji teče može da se ponaša kao da putuje kroz zakrivljeno prostor-vreme. Za naš projekat pitanje je zašto bi različite sonde osećale istu geometriju i šta bi upravljalo njenom evolucijom.

</details>

### Arhive, recenzije i benchmark testovi

- **Srpske arhive.** [Izvorni dosije](docs/Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md) čuva prvu formulaciju. [Novembarska sinteza, verzija 2.5](docs/Hipoteza_dinamickog_prostora_dosije_v2.md), okuplja rana istraživanja. [Istorijski tehnički indeks](docs/sr/README.sr.md) sadrži svih osam naučnih grafikona. [Paralelne GPT-6 beleške i prototipovi](docs/gpt6/README.md) pokrivaju M1-M14.
- **Interaktivni pregledač.** Otvorite [lokalni pregledač istraživanja](index.html) u veb pregledaču iz preuzete kopije repozitorijuma. Sadrži istorijsko poređenje i BMV i GQuEST simulatore na srpskom. GitHub prikazuje samo HTML izvorni kod.
- **Trag recenzija.** Pročitajte [prvu nezavisnu AI reviziju](docs/reviews/001-independent-audit-a-i0.md) uporedo sa [odgovorom istraživačkog tima](docs/reviews/001-antigravity-response-a-i2.md). [Standard o pretpostavkama modela](docs/standards/MODEL_ASSUMPTIONS_AND_NEUTRALITY.md) opisuje kako označavamo ulazne pretpostavke, proračune i empirijske dokaze.
- **Benchmark pitanja.** [Mogu li nastati dva moda nalik gravitacionim talasima? (J1)](benchmarks/j1/STAGE0_SPEC_v0.2.md) i [Da li uzajamna informacija konvergira kako kauzalni skup postaje gušći? (J2)](benchmarks/j2/STAGE0_SPEC_v0.2.md#1-scientific-question) unapred određuju testove. [Protokol recenzije](docs/reviews/001-cross-model-protocol.md) i [primopredaja faza](benchmarks/STAGE1_HANDOFF.md) postavljaju granice za zaštićeni rad.

## Reprodukujte rad

Za prvu proveru potrebni su vam C++17 kompajler, Make i Python 3. Iz korena repozitorijuma pokrenite

```bash
make verify         # Provera istorijskih regresionih tvrdnji
make stage0-verify  # Provera zamrznutih J2 podataka i odbijanje oštećene kopije
make replay-check   # Ponovno izvođenje proračuna F1, H1 i I1 uz kontrole
```

Ove komande proveravaju istorijski skup testova i fiksture. Da biste reprodukovali neki decembarski rezultat, koristite komande iz izveštaja na koji upućuje i [beleške o reprodukciji iz tehničkog izveštaja](publication/2026-12/TECHNICAL_REPORT.md#101-scope-and-method).

**Jedan problem sa prenosivošću je i dalje otvoren.** [Referentno ponovno izvođenje](docs/reviews/002-f1-h1-i1-tqli-replay-erratum.md) koristilo je Apple Clang 21 na macOS arm64. Na Linux x86-64 sa GCC 14.2 isti skup prošao je 65 od 82 provere tokom pregleda README-a. Tih 17 neslaganja javilo se i na neizmenjenoj grani `main`. Kada poredite rezultate, navedite, molimo, platformu, kompajler, opcije i redove koji ne prolaze.

<details>
<summary><strong>Još komandi i vodič kroz repozitorijum</strong></summary>

```bash
make all        # Prevođenje istorijskih dijagnostičkih programa
make fast       # Pokretanje manjeg izbora
make test       # Pokretanje kompletnog istorijskog dijagnostičkog skupa
make n3-sweep   # Ponavljanje proračuna N3 ansambla
make figures    # Ponovno generisanje naučnih SVG grafikona
```

Ove ciljeve definiše [Makefile](Makefile). [Izvorni kod simulacija](sim/) proizvodi [numeričke podatke](data/) koje [generator grafikona](scripts/generate_figures.py) koristi da iscrta [naučne grafikone](figures/).

[Dokumentacija](docs/) sadrži rane izveštaje, standarde i recenzije. Kasnija istraživanja nalaze se u direktorijumu [research](research/), zamrznuti testovi u [benchmarks](benchmarks/), a radni rukopisi u [publication](publication/2026-12/). [Direktorijum lab](lab/) sadrži runner i njegova pravila.

</details>

Pre nego što predložite spajanje, sledite [pravila o lokalnoj verifikaciji i istraživanju](AGENTS.md). Sve tri provere moraju proći na tačno onom komitu koji se predlaže.

---

**Svemir ne mora da se povinuje našoj intuiciji. Svrha ovog istraživanja je da otkrije koji delovi te intuicije, ako ikoji, opstaju pred matematikom i dokazima.**
