# Titoli, descrizioni e correzioni — proposta del 5 dicembre 2026

Da approvare **riga per riga**. Finché non ci sono spunte, sul sito non si tocca niente.
Nasce dal punto 1 dell'ordine approvato il 5/12 (vedi `.claude/HANDOFF.md`, sezione 17) e
dall'analisi delle 580 ricerche (`seo/parole-chiave-dicembre-2026.md`).

Cercando le parole da aggiungere è venuta fuori una cosa più importante dei titoli: **sei
pagine dicono ancora che la consegna si paga.** Quella è la parte A, e viene prima.
---

## Revisione del 5/12 sera, dopo la coda di Search Console

Questo file era stato scritto **prima** di poter leggere le ricerche vere. Appena la chiave
Google è tornata a funzionare, l'altra sessione ha scaricato le 433 ricerche di
`sc-domain:` (`seo/coda-search-console-dicembre-2026.md`). Tre pezzi della proposta qui sotto
non reggono. Li correggo qui invece di cancellarli, così resta scritto cosa pensavamo e
perché abbiamo cambiato idea.

### R1. «Motorino»: la parola va **abbandonata** così com'è (era la parte D)

Keyword Planner dà «motorino per anziani» a 100-1.000 ricerche e **CPC 1,58 €**, e io l'avevo
chiamato «il pezzo più interessante». Le ricerche vere dicono questo:

| ricerca | impressioni | posizione | clic |
|---|---|---|---|
| scooter elettrico | 357 | **5,4** | **1** |
| motorino elettrico | 108 | **5,3** | **0** |

Siamo **quinti** su entrambe e non ci clicca nessuno. In quinta posizione il CTR normale è
5-8%: da 465 impressioni dovevano uscire 25-35 clic, ne è uscito **uno**. Non è un problema
di titolo: chi cerca «motorino elettrico» vuole un **due ruote**, vede che il nostro non lo è
e non clicca. È esattamente il rischio già messo in `CLAUDE.md` il 29/10 («*«scooter
elettrico» generico non si inseguue: porta chi cerca un due ruote*»), e adesso è **dimostrato
con i numeri**, non più un sospetto.

Non serve più guardarne la prima pagina: la parola nuda è una trappola. Resta vero che la
forma *qualificata* («motorino per anziani») è un'altra cosa, e su quella non abbiamo nessun
dato perché non compariamo. Quindi la regola, se un giorno si usa: **mai «motorino» da solo,
sempre con «per anziani»**. Per ora fuori dal piano.

### R2. Le pagine regionali: la mia ragione era sbagliata, ma la modifica resta (era il punto B.2)

Avevo scritto: «si cerca Roma, Torino, Milano, **mai una regione**», quindi via la regione dal
titolo e dentro la città. La prima metà della frase non regge: nelle ricerche vere le **21
città del file delle 580 hanno fatto una sola impressione in 138 giorni**. Roma, Torino,
Milano e Napoli non ci cercano. Mettere quelle città nei titoli ottimizza per una domanda che
non si è mai presentata.

C'è però una ragione **migliore** per toccarle, che prima non conoscevo: le regionali stanno
intercettando ricerche che non sono loro.

| ricerca | impr. | pos. | pagina che Google mostra |
|---|---|---|---|
| scooter faster | 113 | 20,7 | **`-lazio/`** |
| negozio scooter per anziani | 27 | 48,0 | **`-piemonte/`** |

«scooter faster» è una ricerca di prodotto nazionale e Google la manda sulla pagina del Lazio.
Un titolo più stretto («…per anziani e disabili **a Roma**») rende la pagina meno adatta a
quelle ricerche e lascia il posto a `/modelli-veleco/` e alla pagina Prezzi. Quindi la
modifica si fa, ma per questo motivo, e **va accompagnata dai link interni** (proposta 2
dell'altra analisi): senza quelli il posto liberato non lo prende nessuno.

### R3. `guida/mobility-scooter-cosa-sono/`: il titolo va cambiato (avevo scritto «non si tocca»)

Avevo lasciato fuori questa pagina. Sbagliato: è **la pagina con più domanda inespressa del
sito**.

- `mobility scooter`: 198 impressioni, posizione **9,2**, **0 clic**.
- La pagina in totale: **444 impressioni, 0 clic** — più impressioni di qualunque altra dopo
  la home.
- Con le varianti e le storpiature (28 modi diversi di scrivere «mobility scooter») la
  famiglia vale oltre 300 impressioni.

E il 5/12 mattina avevo scritto il contrario — «mobility scooter quasi non si cerca» — perché
contavo le frasi dell'autocompletamento, che in italiano non la propone. Nelle ricerche vere è
la seconda famiglia non di marca del sito.

Titolo attuale: `Mobility scooter: cosa sono e quali modelli esistono` (52).
Proposta: **`Mobility scooter: cosa sono gli scooter per anziani e disabili`** (62) — fa da
ponte fra la parola inglese che la gente digita e il nome italiano della cosa, e porta dentro
le due parole che ci servono. In alternativa, più corta:
`Mobility scooter: cosa sono e come scegliere il modello` (54).

Onestà sull'effetto: in posizione 9 si è in fondo alla prima pagina, dove il CTR è 1-2%. Da
198 impressioni un buon titolo porta **2-4 clic**, non venti. Vale la pena perché costa una
riga, non perché cambia il mese.

### R4. Genova: non toccare niente finché non guardiamo la scheda Google

Il dato che salta all'occhio: la home è in posizione **2,5** su «scooter elettrici genova» (56
impressioni) e **4,2** su «scooter elettrico genova» (67), con **zero clic**. Sembra una
perdita enorme.

Probabilmente non lo è: su una ricerca locale Google mette in cima il **riquadro delle mappe**,
e noi lì ci siamo con la scheda. I clic di quelle ricerche sono andati quasi certamente alla
scheda Google — telefonate, indicazioni, visite al sito — e **la scheda non compare in Search
Console**. Prima di cambiare una parola per Genova bisogna guardare i dati della scheda.

Resta però un'asimmetria che vale una decisione: **abbiamo cinque pagine per cinque città che
non ci cercano, e nessuna per Genova**, che è la famiglia con la posizione media migliore del
sito (145 impressioni, posizione 3,7) e l'unico posto dove c'è davvero lo showroom. Il 5/12
avevo scritto «non si fanno pagine nuove adesso», e lo confermo come regola; questa è l'unica
candidata che i dati giustificano. Da decidere con calma, non adesso.

### R5. Le domande: non più paragrafi nella guida grande (era il punto 2 dell'ordine)

Avevo proposto di mettere le domande «dentro la guida che c'è già, non pagine nuove». I dati
dicono che la guida grande è già **sovraccarica**: `/guida-scooter-elettrico-anziani/` sta a
posizione media **58,2** e ci si appoggiano nove famiglie di ricerche diverse («scooter per
anziani», «scooter elettrico per disabili», «codice della strada», «agevolazioni»,
«autonomia»…), tutte fra la 33 e la 75. È lunga, risponde a tutto, e Google non sa su cosa
metterla.

Aggiungerci altri paragrafi **peggiora** il problema. La direzione giusta è quella già
avviata: staccare i pezzi negli articoli di `/guida/` e lasciare alla guida grande il ruolo di
indice. Tre dei quattro articoli che servono esistono già — e intanto non intercettano le
ricerche: «codice della strada» (127 impressioni) lo serve ancora la guida grande, non
`/guida/scooter-elettrico-anziani-normativa/`. Anche qui: **link interni prima di testi
nuovi**.

### Quello che i dati veri confermano

- **La parte A resta, e più urgente di prima.** La home prende **70 degli 83 clic nominati** e
  i risultati prodotto portano 42 clic con CTR 3,8% contro l'1,4% del sito: è la pagina che
  lavora, e nel testo sotto il prezzo contraddice i propri dati strutturati.
- **Il titolo della home non si tocca**, e adesso per una ragione forte: è l'unica pagina del
  sito che porta clic, su posizione 3-5 nelle ricerche di marca. Non si tocca quello che
  rende.
- **«disabili» nei titoli si fa**, con l'aspettativa giusta: su «scooter elettrico per
  disabili» siamo in posizione 46,5 e su «scooter elettrici per disabili» in posizione 75,5.
  Mettere la parola è il minimo per essere ammessi; da sola non sposta niente.
- **`veleco faster`**: 77 impressioni, posizione **10,8**, zero clic — mentre su quella
  ricerca `easyscootergenova.it` è secondo. Il redirect già chiesto a Valentina è la cosa che
  vale più di tutti i titoli di questo file.


---

## A. Correzioni di fatto: la consegna (6 pagine)

L'8 novembre è stato deciso che **la consegna a domicilio in Italia continentale è compresa
nel prezzo, sempre**, e il 10 novembre sono state allineate la pagina Prezzi, la pagina Promo,
`presenta-un-amico` e l'art. 9 delle condizioni di vendita. **La home e le cinque pagine
regionali no**: dicono ancora che i costi si concordano al momento dell'ordine.

Non è una questione di parole chiave. Sulla home, nei dati strutturati, c'è
`shippingRate: 0 €`; nove righe sotto, nel testo visibile sotto il prezzo, c'è «Tempi e costi
si concordano al momento dell'ordine». Le due frasi si contraddicono **nella stessa pagina**,
e a Merchant Center abbiamo dichiarato «Free shipping». Abbiamo già passato un controllo
manuale di Google il 10 novembre: questo è esattamente il genere di cosa che lo fa ripartire.
E nel frattempo promettiamo meno di quello che facciamo.

### A1 — Home, testo sotto il prezzo

| | |
|---|---|
| **prima** | **Consegna in tutta Italia, mezzo già montato.** Tempi e costi si concordano al momento dell'ordine. |
| **dopo** | **Consegna compresa nel prezzo, mezzo già montato.** In tutta Italia continentale; per Sicilia e Sardegna facciamo il conto insieme al telefono. I tempi te li confermiamo al momento dell'ordine. |

### A2 — Le cinque pagine regionali, FAQ «Consegnate anche fuori Genova?»

Da cambiare **in due posti per pagina**: il testo visibile e i dati strutturati `FAQPage`
(Google legge quelli, e se dicono una cosa diversa dal testo è un problema a parte).

| | |
|---|---|
| **prima** | Sì, il Faster viene consegnato già montato in tutta Italia. Tempi e costi si concordano al momento dell'ordine. |
| **dopo** | Sì. Il Faster arriva a casa già montato e la consegna è compresa nel prezzo in tutta Italia continentale; per Sicilia e Sardegna si valuta caso per caso. I tempi te li confermiamo al momento dell'ordine. |

Pagine: `scooter-elettrico-anziani-campania/`, `-lazio/`, `-lombardia/`, `-piemonte/`,
`-toscana/`. È la stessa frase in tutte e cinque.

### A3 — «in tutta Italia» senza «continentale» (minori)

- `modelli-veleco/` — descrizioni og: e twitter: (non si vedono su Google, si vedono quando si
  condivide il link). «consegna in tutta Italia» → «consegna in tutta Italia continentale».
- `index.html`, FAQ «Chi vende gli scooter Veleco in Italia?» — «Vendiamo il Faster in tutta
  Italia» → «in tutta Italia continentale». Qui è una frase di vendita, non una promessa di
  spedizione: si può anche lasciare.
- `chi-siamo/` — «Consegno in tutta Italia e continuo a vendere Veleco e nient'altro.» **Non
  si tocca**: è Valentina che parla in prima persona.

---

## B. Titoli (una passata sola)

Regola seguita: si aggiunge **disabili** solo dove è vero, senza togliere le parole che già
funzionano, e si sta sotto i ~60 caratteri. Oggi *disabili* è in **3 titoli su 25**; con queste
modifiche diventa 13.

| pagina | prima | dopo | car. |
|---|---|---|---|
| `/` (home) | Veleco Italia \| Concessionario ufficiale, Faster 4 ruote | **non si tocca** — è l'unica pagina che porta clic (vedi R-conferme) | 56 |
| `guida/` | Guida allo scooter elettrico per anziani \| Veleco Italia | Guida allo scooter elettrico per anziani e disabili \| Veleco | 60 |
| `scooter-elettrico-senza-patente-anziani/` | Scooter elettrico senza patente per anziani: come funziona | Scooter elettrico senza patente per anziani e disabili | 54 |
| `scooter-elettrico-anziani-prezzi/` | Scooter elettrico per anziani: prezzi 2026 e cosa è incluso | Scooter elettrico anziani e disabili: prezzi e cosa include | 58 |
| `promo/` | Promo Veleco Faster: consegna compresa e tre accessori in regalo | Promo Veleco Faster: consegna compresa e tre accessori | 54 |
| `assistenza-ricambi/` | Assistenza e ricambi Veleco \| Concessionario Veleco Italia | Assistenza e ricambi per scooter Veleco \| Concessionario | 56 |
| `-campania/` | Scooter elettrico anziani a Napoli e in Campania \| Veleco | Scooter elettrico per anziani e disabili a Napoli \| Veleco | 58 |
| `-lazio/` | Scooter elettrico anziani a Roma e nel Lazio \| Veleco | Scooter elettrico per anziani e disabili a Roma \| Veleco | 56 |
| `-lombardia/` | Scooter elettrico anziani a Milano e in Lombardia \| Veleco | Scooter elettrico per anziani e disabili a Milano \| Veleco | 58 |
| `-piemonte/` | Scooter elettrico anziani a Torino e in Piemonte \| Veleco | Scooter elettrico per anziani e disabili a Torino \| Veleco | 58 |
| `-toscana/` | Scooter elettrico anziani a Firenze e in Toscana \| Veleco | Scooter elettrico per anziani e disabili a Firenze \| Veleco | 59 |
| `guida/mobility-scooter-cosa-sono/` *(aggiunta dopo i dati, R3)* | Mobility scooter: cosa sono e quali modelli esistono | Mobility scooter: cosa sono gli scooter per anziani e disabili | 62 |

### Le tre scelte che vanno spiegate

1. **Pagina Prezzi: via l'anno.** «prezzi 2026» fra tre settimane è vecchio e ogni gennaio
   bisogna ricordarsi di cambiarlo. Si perde qualcosa su chi cerca «prezzi 2026» — poche
   ricerche — e non si deve più manutenere. Se preferisci tenerlo, diventa «prezzi 2027».
2. **Pagine regionali: via la regione dal titolo, resta la città.** Dall'analisi: si cerca
   Roma, Torino, Milano, Napoli, Bologna, Bari, Rimini, Verona, **mai una regione**. La regione
   resta nell'indirizzo, nel titolo in pagina e nel testo: non si perde niente, si libera lo
   spazio per *disabili*. Sono cinque pagine insieme: se preferisci, si fa su una sola e si
   guarda come va.
3. **Promo: titolo accorciato.** 64 caratteri Google li taglia a metà frase. Via «in regalo»,
   che è già nella descrizione.

### Quello che non si tocca, e perché

- **Home**: c'è un test in corso dal 29/10, mai valutato. Primo dato, poi si decide.
- **`guida/scooter-elettrico-anziani-normativa/`**: siamo 6° su una ricerca generica senza
  marca, l'unica. Non si tocca una pagina che funziona.
- **`modelli-veleco/`, `guida-scooter-elettrico-anziani/`, `guida/scooter-per-disabili-chi-puo-guidarlo/`**:
  *disabili* c'è già.
- **`guida/autonomia...`, `guida/mobility-scooter...`, `guida/...coperto`**: titoli da domanda,
  già giusti così.
- **`chi-siamo/`, `rivenditori-veleco-italia/`, `contatti/`, `presenta-un-amico/`**: pagine di
  marca o interne, le parole generiche non c'entrano.
- **`privacy-policy/`, `cookie-policy/`, `condizioni-vendita/`**: pagine legali.

---

## C. Descrizioni

Le descrizioni non fanno salire in classifica: fanno cliccare. Si cambiano solo dove c'è un
motivo.

- **Home** — dice «consegna in tutta Italia», che è sbagliato, e non dice che è compresa, che
  è il nostro argomento più forte. La nuova sarebbe: *«Concessionario ufficiale Veleco per
  l'Italia. Faster 4 ruote per anziani da 2.200 €, senza patente né bollo. Prova gratuita a
  Genova, consegna compresa nel prezzo.»* (163 car.)
  **Ma**: la descrizione cambia il CTR, e il CTR è esattamente la cosa che stiamo misurando
  sul titolo del 29/10. Propongo di **tenerla ferma** finché non leggiamo quel dato, e di
  correggere intanto solo il testo in pagina (A1), che nel CTR non entra.
- **Le cinque regionali** — vanno bene così: dicono già «consegna a domicilio», che non è
  sbagliato. Si aggiorneranno quando si rifà il testo.
- **Tutte le altre** — nessun motivo per toccarle.

---

## D. «Motorino» — SUPERATA dai dati veri, vedi R1 in testa

«motorino per anziani»: 100-1.000 ricerche al mese, **CPC 1,58 €**, cioè lo stesso valore
della parola più grande. Il sito lo dice in 2 pagine su 30. È una parola da bar, e i cataloghi
scrivono in burocratese: può essere terra libera.

**Prima di usarla va guardata la sua prima pagina**, che non abbiamo nel foglio delle 18.
Quando c'è, il posto naturale non è un titolo ma `guida/mobility-scooter-cosa-sono/`: è la
pagina che spiega come si chiamano questi mezzi, quindi è lì che ha senso elencare i nomi veri
che usa la gente — mobility scooter, scooter per disabili, **motorino per anziani**, quadriciclo.
Un paragrafo, non un titolo.

---

## Come si fa, quando è approvato

1. Si modificano i file in locale, un commit per blocco (A, B, C).
2. Si verifica che i file online siano identici alla versione precedente in git — **sul server
   non c'è copia di sicurezza**.
3. Si carica con l'API Hostinger (intestazioni TUS `X-Auth` e `X-Auth-Rest`).
4. Si verifica online file per file.
5. **Si unisce subito il ramo in `main`**, altrimenti il prossimo `carica.sh` dal Mac rimette
   online la versione vecchia.
