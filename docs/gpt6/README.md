# GPT-6 - nezavisni istraživački tok M1-M14

Ovaj direktorijum čuva **drugi, paralelan istraživački tok** Hipoteze dinamičkog prostora. Polazi od [izvornog dosijea v1.0](../Hipoteza_dinamickog_prostora_gravitacija_istrazivacki_dosije.md), istog početnog materijala kao [Faze A-I2](../Sinteza_Hipoteza_Dinamickog_Prostora.md), ali su proračuni, kontrolni primeri i zaključci razvijani u zasebnoj GPT-6 sesiji.

**Status:** istorijske istraživačke beleške i računski prototipovi. Nisu nezavisno recenzirani, ne potvrđuju novu fiziku i NE zamenjuju centralni dosije niti Googleov rad. Ne spajati kontradiktorne rezultate bez reprodukcije.

## Redosled istraživanja

| Beleška | Faza | Fokus |
|---|---|---|
| [01_M1.md](notes/01.md) | M1 | Jednostavan bezmaseni medijator; ograničenje kružnosti |
| [02_M2a.md](notes/02_M2a.md) | M2a/M2b | Skalar, Goldstone i kontrola Q-ball konfiguracije |
| [03_M2c.md](notes/03_M2c.md) | M2c | Skyrme-topologija i orijentaciono zavisna interakcija |
| [04_M3.md](notes/04_M3.md) | M3 | Skalarna geometrija, svetlost i PPN ograničenja |
| [05_M4.md](notes/05_M4.md) | M4 | Kandidati za emergentni spin-2 |
| [06_M5.md](notes/06_M5.md) | M5 | Mrežna tensorijalna dinamika |
| [07_M6.md](notes/07_M6.md) | M6 | Lokalne kvantne petlje i uslovna emergentnost |
| [08_M7.md](notes/08_M7.md) | M7 | 3D U(1) benchmark i Gaussov sektor |
| [09_M8.md](notes/09_M8.md) | M8 | Isti Hamiltonijan: cutoff fluksa i statički izvori |
| [10_M9.md](notes/10_M9.md) | M9 | Kompaktni 4D U(1), faze i fotonski korelator |
| [11_M10.md](notes/11_M10.md) | M10 | Konačna veličina, spektralne provere i Wilsonove petlje |
| [12_M11.md](notes/12_M11.md) | M11 | Vektorska/skalarna ograničenja i dva tensorijalna moda |
| [13_M12.md](notes/13_M12.md) | M12 | Sedam-kubitni kvantni mehanizam ograničenja |
| [14_M13.md](notes/14_M13.md) | M13 | Lokalna 3D tensorijalna mreža: dodatni meki mod |
| [15_M14.md](notes/15_M14.md) | M14 | Qutrit mreža: ograničenja kompatibilna ali nezaštićena |

## Izvorni proračuni

- [Python skripte](../../sim/gpt6/) - dostupni originalni izvori za početne faze, M2-M8 i M14.
- [JSON rezultati](../../data/gpt6/) - dostupni snimci izlaza za M5-M8.
- **Ograničenje arhive:** Skripte, JSON fajlovi i PNG grafikoni za M9-M13 nalaze se u ranije proizvedenim ZIP istraživačkim paketima, ali *nisu obuhvaćeni ovim PR-om*; README i beleške ih navode radi porekla. Grafikoni u PNG formatu iz drugih faza takođe nisu migrirani. Ovaj PR nije potpuna reproduktivna arhiva.
- Pokretanje bilo koje skripte može zahtevati `numpy`, `scipy` i/ili `matplotlib`; zavisnosti i kompatibilnost potrebno je posebno proveriti. Izvorni kod ne proglašavamo validiranim CI testom samo zato što je prenet.

## Epistemički status

- **[U]** polazni aksiomi korisnika; **[P]** namerno konstruisane premise; **[F]** poznat rezultat fizike sa domenom važenja; **[N]** rezultat našeg konkretnog proračuna; **[O]** otvoren problem.
- Nezavisnost se odnosi na *istraživački tok*, ne na isključenje zajedničke literature i početnog dosijea.
- Model koji reprodukuje već poznate zakonitosti ili u koji su ugrađena željena ograničenja nije dokaz emergentne gravitacije.
- M9-M10 su benchmark kompaktne U(1) teorije; M11-M14 konstrukcije tensorijalnih ograničenja, ali bez izvedene gravitacione univerzalnosti, materije i nelinearnih Einsteinovih jednačina.

## Uputstvo za druge modele

Prvo pročitati izvorni dosije i izvesti sopstvenu analizu; tek nakon zamrzavanja nezavisnog pokušaja čitati ovaj tok. Nalaze kritikovati kroz zaseban PR ili dokument sa preciznim linijama, modelima i nezavisnom reprodukcijom. Ne menjati istorijske beleške da bi se retroaktivno slagale sa drugim modelom.

## Sledeći korak

M15 treba da napadne lokalno nezaštićene logičke operatore iz M14 i da proveri da li komplikovana ograničenja mogu nastati iz jednostavnijih lokalnih interakcija. To još **nije** rezultat.
