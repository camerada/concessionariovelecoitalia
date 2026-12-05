# La coda di Search Console incrociata con le 580 frasi — 5 dicembre 2026

Il pezzo che il 5/12 era rimasto in sospeso: scaricare **tutte** le ricerche vere, coda
compresa, e vedere cosa dicono rispetto alle 580 frasi di autocompletamento raccolte da
Maurizio (`seo/ricerche-google-dicembre-2026.tsv`).

Dati grezzi: `seo/query-search-console-dicembre-2026.tsv` — 433 ricerche con impressioni,
clic, posizione, Italia/estero, famiglia, se sono nel file delle 580, se siamo oltre la
posizione 20 e su quale pagina. Niente è stato toccato sul sito.

## Due avvertenze da leggere prima dei numeri

**1. Non ci sono 16 mesi.** La proprietà `sc-domain:concessionariovelecoitalia.it` ha dati
dal **21 luglio 2026**: 138 giorni, non 16 mesi. Non è un limite dell'API, è la data in cui
la proprietà è stata verificata; prima non esiste storico e non c'è modo di recuperarlo.
Il periodo analizzato è quindi 21/7/2026 → 5/12/2026, con `dataState: "all"` (dati freschi
inclusi) e paginazione: **433 ricerche, nessun taglio** (lo stesso scarico fatto mese per
mese dà esattamente le stesse 433, quindi l'elenco è completo).

**2. Google ne nasconde più della metà.** Nello stesso periodo:

| come si chiede il dato | impressioni | clic |
|---|---|---|
| per giorno | 14.624 | 430 |
| per pagina | 17.206 | 436 |
| **per ricerca** | **5.984** | **83** |

Le ricerche con un nome sono il **41% delle impressioni e il 19% dei clic**. Gli altri
**347 clic sono arrivati da ricerche che Google non dice**, perché fatte da troppe poche
persone. Quindi: la coda che si vede non è la coda. Tutto quello che segue vale per la metà
che Google mostra, e quella metà è sbilanciata verso le ricerche frequenti — cioè verso la
marca. Non si può dire «il 94% dei clic è di marca» e fermarsi lì: il 94% vale sugli 83 clic
nominati, non sui 430 veri.

## La risposta alla domanda più scomoda: il file delle 580 frasi

Delle **580 frasi**, quelle che in 138 giorni ci hanno portato **almeno un'impressione** sono
**74 (13%)**. Togliendo le 118 marcate come estere restano 462 frasi italiane, e quelle con
almeno un'impressione sono **63 (14%)**.

| gruppo nel file delle 580 | frasi | con impressioni | impressioni |
|---|---|---|---|
| Veleco – modelli e brand | 177 | 41 | 5.118 |
| Senza patente | 45 | 8 | 209 |
| Generiche (testa) | 30 | 7 | 146 |
| Prezzo / costo | 34 | 4 | 24 |
| Agevolazioni / ASL / 104 / gratis | 39 | 7 | 21 |
| Sinonimi e nomi del mezzo | 48 | 3 | 5 |
| Coperto / cabinato / tettuccio | 28 | 2 | 2 |
| Usato / seconda mano | 41 | 1 | 1 |
| Città / zona | 21 | 1 | 1 |
| Pieghevole / trasportabile | 17 | 0 | 0 |
| 2 posti / biposto | 16 | 0 | 0 |
| Prestazioni (velocità, autonomia, durata) | 16 | 0 | 0 |
| Normativa / circolazione / assicurazione | 14 | 0 | 0 |
| Marchi concorrenti | 14 | 0 | 0 |
| Dove comprare / venditori | 12 | 0 | 0 |
| Noleggio / affitto | 11 | 0 | 0 |
| Ricambi / batterie / accessori | 9 | 0 | 0 |
| Scelta / confronto | 8 | 0 | 0 |

Sette gruppi interi — 85 frasi — non hanno **mai** prodotto un'impressione. Non vuol dire che
nessuno le cerchi: vuol dire che su quelle non compariamo affatto, nemmeno a pagina 5. È un
dato più duro della posizione 50: lì almeno Google ci considera.

**Conseguenza pratica**: il file delle 580 frasi resta buono come mazzo da dare a Keyword
Planner, ma non è una misura di domanda, e Search Console non può confermarlo né smentirlo
per l'87% delle frasi. I volumi restano l'unica strada, come già deciso.

## 1. Ricerche vere della coda che non sono nel file

Delle 433 ricerche vere, **56 compaiono nel file** come frase identica. Le altre 377 no. Ma
non sono tutte ricerche: **70 sono rumore** (205 impressioni in tutto) ed è giusto che il file
non le abbia.

| tipo | ricerche | impressioni |
|---|---|---|
| ricerche normali | 340 | 5.726 |
| storpiature di «mobility scooter» (*mobilty, movility, monility, motability, mobility scoiter*…) | 28 | 142 |
| frammenti di conversazione (*dove si compra?, serve il patentino, mi servono ricambi, che batteria monta, pec, pdf, 😱😱😱😱, еще есть сайты?*) | 21 | 24 |
| storpiature di «veleco» (*velleco, velenco, voleco, vecco, velexo, eleco*) | 9 | 22 |
| termini solo in inglese (*mobility cart, motorized scooters, disability cart*) | 23 | 53 |
| altre storpiature (*scuter, scoter, elttrico, eletrrico*) | 12 | 17 |

Due note su questo rumore, perché non è solo rumore:

- Le **storpiature di «mobility scooter» sono 28 ricerche diverse**: significa che la gente
  prova a scrivere un termine che non sa scrivere. Google le riconduce al termine giusto, non
  c'è niente da fare sul sito, ma è la conferma che quel termine si cerca davvero (vedi punto 2).
- I **frammenti di conversazione** («dove si compra?», «serve certificato medico?», «è un
  marchio italiano», «si dammi informazioni», un'emoji) non sono ricerche digitate in una
  barra: sono battute dentro una conversazione con l'AI di Google. Sono poche impressioni, ma
  sono la prima traccia che le superfici conversazionali ci stanno già mandando persone, e il
  tipo di domanda che fanno — *dove si compra, serve il patentino, serve il certificato medico* —
  è esattamente quello che il piano aveva già individuato come buco.

Restano **284 ricerche normali vere che il file non ha** (2.257 impressioni, 5 clic), di cui
**255 senza la parola Veleco** (1.867 impressioni):

| famiglia | ricerche fuori dal file | impressioni |
|---|---|---|
| Generiche (testa) | 107 | 804 |
| Veleco – modelli e brand | 32 | 525 |
| «mobility scooter» e varianti | 9 | 239 |
| Normativa / patente / circolazione | 29 | 208 |
| Città / zona | 16 | 145 |
| Agevolazioni / ASL / 104 | 1 | 63 |
| Prestazioni / batterie | 4 | 60 |
| Dove comprare / venditori | 18 | 50 |
| Noleggio / affitto | 9 | 29 |
| Coperto / cabinato / tettuccio | 4 | 25 |
| le altre 7 famiglie | 32 | 109 |

**Il buco strutturale del file delle 580**: mancano i **termini secchi**, cioè i semi. Il file
è stato costruito dall'autocompletamento, che restituisce *estensioni* di una frase, non la
frase nuda. Così nel file ci sono nove varianti di «veleco faster …» ma non c'è
**«veleco faster»** — che è la nostra ricerca vera con 77 impressioni e posizione 10,8. Stesso
buco per:

| ricerca secca, assente dal file | impressioni | pos. |
|---|---|---|
| scooter elettrico | 357 | 5,4 |
| mobility scooter | 198 | 9,2 |
| scooter faster | 113 | 20,7 |
| motorino elettrico | 108 | 5,3 |
| veleco faster | 77 | 10,8 |
| scooter elettrico genova | 67 | 4,2 |
| scooter elettrici | 49 | 6,9 |
| scooter veleco | 55 | 8,4 |

Da fare quando si incollano le frasi in Keyword Planner: **aggiungere i semi**, non solo le
estensioni. Sono le righe con più volume e il file non le contiene.

## 2. Famiglie che ci portano già impressioni senza che ce ne accorgessimo

**a) «mobility scooter», in inglese, cercato dall'Italia.** 198 impressioni sulla frase secca,
**più di 300 con le varianti e le storpiature**, posizione media 9-10. Il 99% dall'Italia
(197 su 198). L'analisi del 5/12 diceva: *«mobility scooter quasi non si cerca (2 frasi su
386): `parole-chiave.md` lo dava come buco, non lo è»*. **Quella frase va corretta**: nel
mazzo dell'autocompletamento non c'era perché l'autocompletamento italiano non la propone, ma
nelle ricerche vere è la seconda famiglia non di marca del sito. La pagina
`/guida/mobility-scooter-cosa-sono/` raccoglie 444 impressioni — ed è la pagina che più ci
porta impressioni dopo la home — con **0 clic** e posizione media 19,2. La domanda c'è, la
pagina c'è, i clic no.

**b) Il codice della strada.** `scooter elettrico per anziani codice della strada`: **127
impressioni, posizione 33,7, zero clic**. È la singola ricerca non di marca con più
impressioni dopo i generici, e ci risponde la guida grande. Nel file delle 580 il gruppo
«Normativa / circolazione» ha 14 frasi e zero impressioni: la domanda vera non è formulata
come le 14 frasi, è formulata così.

**c) Genova.** `scooter elettrico genova` 67 impressioni in posizione 4,2 e
`scooter elettrici genova` 56 in posizione 2,5; con le varianti locali (`concessionari scooter
genova`, `motorini elettrici genova`, `noleggio scooter genova`, `nervi scooter`,
`zona di genova`) la famiglia città vale 145 impressioni a posizione media 3,7 — **la posizione
media migliore di tutto il sito**. Un clic. Nel file delle 580 il gruppo «Città / zona» ha 21
frasi (Roma, Torino, Milano, Napoli…) e **una sola** impressione: le città che cercano noi non
sono quelle, è Genova, dove siamo primi e dove c'è lo showroom.

**d) I modelli Veleco che non vendiamo.** Le ricerche sui modelli diversi dal Faster portano
impressioni e nessun clic, quasi tutte oltre la 20:

| modello | ricerche | impressioni | pos. | nominato sul sito |
|---|---|---|---|---|
| faster | 10 | 442 | 12,9 | sì |
| zt15 | 3 | 57 | 8,2 | sì |
| sharpy | 3 | 32 | 30,9 | sì |
| advena | 3 | 30 | 19,9 | sì |
| turris | 2 | 25 | 34,0 | sì |
| gravis | 5 | 18 | 30,1 | sì |
| **sparky** | 1 | 17 | 15,6 | **no** |
| draco | 2 | 12 | 33,1 | sì |
| **sagitta** | 1 | 9 | 23,9 | **no** |
| cristal | 2 | 8 | 29,6 | sì |
| zt16 | 3 | 8 | 22,1 | sì |
| zt63 | 3 | 8 | 22,9 | sì |

Correzione a `CLAUDE.md`, che elenca «Advena, Sparky, Sagitta» come modelli cercati e non
presenti: **Advena ora c'è**. Mancano solo **Sparky** e **Sagitta**, e insieme fanno 26
impressioni: poca cosa. Il problema vero non sono i modelli assenti, sono quelli presenti e in
posizione 30.

**e) I risultati prodotto portano metà dei clic nominati.** Per aspetto nella ricerca:
`PRODUCT_SNIPPETS` 1.095 impressioni e **42 clic (CTR 3,8%)**, contro una media del sito
dell'1,4%. `REVIEW_SNIPPET` 13 impressioni. I dati strutturati della pagina Prezzi, messi per
Merchant Center, stanno lavorando anche nella ricerca normale.

**f) Tutti i clic nominati li prende la home.** Per pagina:

| pagina | ricerche | impressioni | clic | pos. |
|---|---|---|---|---|
| `/` | 251 | 4.475 | 70 | 6,7 |
| `/guida/mobility-scooter-cosa-sono/` | 65 | 444 | 0 | 19,2 |
| `/modelli-veleco/` | 58 | 413 | 0 | 13,9 |
| `/guida-scooter-elettrico-anziani/` | 31 | 291 | 0 | **58,2** |
| `/scooter-elettrico-senza-patente-anziani/` | 52 | 262 | 0 | 34,7 |
| `/scooter-elettrico-anziani-lombardia/` | 24 | 200 | 0 | 22,0 |
| `/rivenditori-veleco-italia/` | 9 | 145 | 4 | 4,1 |
| `/chi-siamo/` | 15 | 139 | 2 | 8,8 |
| `/scooter-elettrico-anziani-campania/` | 26 | 119 | 3 | 23,6 |
| `/scooter-elettrico-anziani-prezzi/` | 29 | 80 | 0 | 30,3 |

Nessuna pagina della guida ha mai portato un clic nominato. `/modelli-veleco/` ha 413
impressioni e zero clic.

## 3. Dove siamo oltre la posizione 20

**94 ricerche, 995 impressioni (il 17% del totale), 1 clic.** Per famiglia:

| famiglia | ricerche | impressioni |
|---|---|---|
| Normativa / patente / circolazione | 24 | 281 |
| Generiche (testa) | 30 | 262 |
| Veleco – modelli e brand | 24 | 262 |
| Agevolazioni / ASL / 104 | 4 | 73 |
| Prestazioni (autonomia) | 1 | 57 |
| Dove comprare / venditori | 3 | 31 |
| le altre 7 | 8 | 29 |

Le più grosse, con la pagina che Google mostra:

| impr. | pos. | ricerca | pagina |
|---|---|---|---|
| 127 | 33,7 | scooter elettrico per anziani codice della strada | `/guida-scooter-elettrico-anziani/` |
| 113 | 20,7 | scooter faster | `/scooter-elettrico-anziani-lazio/` |
| 76 | 31,2 | scooter per anziani senza patente | `/scooter-elettrico-senza-patente-anziani/` |
| 63 | 47,0 | agevolazioni scooter elettrico disabili | `/guida-scooter-elettrico-anziani/` |
| 57 | 46,1 | autonomia scooter elettrico per anziani | `/guida-scooter-elettrico-anziani/` |
| 57 | 52,8 | scooter per la mobilità | `/guida/mobility-scooter-cosa-sono/` |
| 39 | 44,6 | scooter elettrico per anziani | `/guida-scooter-elettrico-anziani/` |
| 30 | 41,6 | scooter mobilità elettrico | `/guida/mobility-scooter-cosa-sono/` |
| 27 | 38,6 | scooter per anziani | `/guida-scooter-elettrico-anziani/` |
| 27 | 48,0 | negozio scooter per anziani | `/scooter-elettrico-anziani-piemonte/` |
| 23 | 46,5 | scooter elettrico per disabili | `/guida-scooter-elettrico-anziani/` |
| 13 | 75,5 | scooter elettrici per disabili | `/guida-scooter-elettrico-anziani/` |

Tre cose si leggono da sole:

**La guida grande è l'imbuto di tutto e sta in posizione 58.** Su di lei Google appoggia
«scooter per anziani», «scooter elettrico per anziani», «scooter elettrico per disabili»,
«agevolazioni», «autonomia», «codice della strada», «scooter leggero», «moto elettrica per
anziani». Nove ricerche diverse, tutte fra la 33 e la 75. È la pagina che
`seo/piano-operativo.md` ha riscritto il 29/10 con 10 domande e 7 tabelle: è lunga, risponde
a tutto, e per questo Google non sa su cosa posizionarla. Gli articoli di `/guida/` sono stati
fatti per staccarne dei pezzi — la direzione era giusta, ma i pezzi staccati finora
(`mobility-scooter-cosa-sono`, `scooter-per-disabili-chi-puo-guidarlo`,
`autonomia-scooter-elettrico-anziani`) non le hanno ancora toccato le ricerche.

**Google sceglie la pagina sbagliata.** «scooter faster» (113 impressioni) → la pagina
**Lazio**. «negozio scooter per anziani» → la pagina **Piemonte**. Le pagine regionali, scritte
come informative su consegna e uso, stanno intercettando ricerche nazionali e di prodotto al
posto delle pagine giuste (`/modelli-veleco/`, `/contatti/`, `/rivenditori-veleco-italia/`).
Non è un problema di contenuti da scrivere: è un problema di quale pagina merita quella frase.

**«senza patente» è la famiglia con la pagina giusta e la posizione peggiore.** 34 ricerche,
193 impressioni, posizione media **27,5**, zero clic — e la pagina dedicata esiste da prima
(`/scooter-elettrico-senza-patente-anziani/`, 52 ricerche, 262 impressioni, pos. 34,7). Qui
non manca il contenuto: manca il peso.

## Cosa cambia rispetto a quello che credevamo

| detto prima | cosa dicono le ricerche vere |
|---|---|
| «mobility scooter quasi non si cerca, non è un buco» (5/12) | **È un buco**: ~300 impressioni, 2ª famiglia non di marca, 0 clic |
| «le query di marca sono il 94% dei clic» | Vale sugli 83 clic nominati; i 430 clic veri non sono attribuibili |
| «Modelli cercati ma non nel sito: Advena, Sparky, Sagitta» (`CLAUDE.md`) | Advena c'è; mancano solo Sparky e Sagitta (26 impressioni in tutto) |
| «le città che si cercano sono Roma, Torino, Milano…» | Chi arriva cerca **Genova**: 145 impressioni, posizione 3,7, la migliore del sito |
| «il buco sono le domande nelle parole in cui vengono fatte» | Confermato, e si vede: la guida grande prende 9 famiglie di domande, tutte oltre la 33 |

## Proposte, da approvare

Nessuna di queste è stata fatta. In ordine di rapporto fra effetto e fatica:

1. **Semi in Keyword Planner.** Aggiungere al mazzo delle 580 le ricerche secche che il file
   non ha, a partire da quelle elencate al punto 1. Sono le righe con più volume.
2. **Mandare «scooter faster» e «negozio scooter per anziani» sulle pagine giuste.** Oggi
   Google mostra Lazio e Piemonte. Si lavora sui link interni, non scrivendo pagine nuove.
3. **La guida grande**: decidere se resta l'unica pagina su tutto o se le ricerche più grosse
   («scooter per anziani», «codice della strada», «agevolazioni», «autonomia») passano agli
   articoli dedicati, con la guida che fa da indice. Tre dei quattro articoli esistono già.
4. **Il titolo e il taglio di `/guida/mobility-scooter-cosa-sono/`**: 444 impressioni in
   posizione 19 e zero clic. È la pagina con più domanda inespressa del sito.
5. **Non inseguire** Sparky e Sagitta (26 impressioni), i modelli diversi dal Faster, le
   storpiature, i termini inglesi.

Sulla famiglia agevolazioni/ASL/104 resta il freno messo per iscritto il 5/12: 73 impressioni
in posizione 46, ma la risposta onesta va verificata su fonti ufficiali prima di scrivere.
Sono salute e soldi pubblici.

## Come rifare questo scarico

Lo script è `report/strumenti/query-search-console.py` (stessa autenticazione di
`dati-google.py`: account di servizio `claude-veleco@veleco-italia`, variabile
`GOOGLE_SERVICE_ACCOUNT_JSON_B64`, verificata presente sull'ambiente cloud «clienti-siti» il
5/12/2026):

    python3 -I report/strumenti/query-search-console.py 2026-07-01 2026-12-05 seo/query.tsv

Pagina con `startRow`, usa `dataState: "all"`, e scarica anche la coda a 1 impressione.
