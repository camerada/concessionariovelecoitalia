# Agente di indicizzazione che agisce — progetto

Data: 1/12/2026 · Deciso con Maurizio in sessione · **Stato: approvato da Maurizio l'1/12/2026**

## Intento

Oggi l'agente di indicizzazione guarda e manda un'email. Deve diventare un agente che
**ogni giorno verifica e, quando serve, agisce**: modifica il sito per far salire le pagine
nelle ricerche, segnala le pagine ai motori, e quando la modifica riguarda prezzi, consegna
o condizioni si ferma e chiede il via a Maurizio con una notifica.

### Perché adesso

I numeri dicono che il problema non è più l'indicizzazione: 22 pagine su 24 sono su Google e
le due che mancano (`/contatti/`, `/privacy-policy/`) non portano clienti. Il problema è la
**posizione** e il **tasso di clic**. Dai dati di Search Console (1–28 novembre 2026):

| Frase | Impressioni | Clic | Posizione |
|---|---|---|---|
| mobility scooter | 154 | 0 | 9,1 |
| scooter elettrico | 124 | 0 | 3,7 |
| scooter elettrico per anziani codice della strada | 91 | 0 | 32,5 |
| scooter per anziani senza patente | 61 | 0 | 31,9 |
| scooter elettrici genova | 16 | 0 | 1,1 |

Due buchi distinti: frasi dove siamo in prima pagina e **nessuno clicca** (titolo e descrizione
nel risultato), e frasi con molte impressioni dove siamo **a un passo** dalla prima pagina
(contenuto da rinforzare). Entrambi si chiudono con modifiche al sito, che un agente può fare.

## Obiettivi

1. Ogni giorno una **verifica** e una **decisione**: agire o non agire, con il motivo scritto.
2. Le modifiche che non toccano prezzi e condizioni l'agente le fa e le pubblica da solo.
3. Le modifiche che toccano prezzi, consegna, condizioni, promozioni, disponibilità o
   specifiche tecniche diventano una **richiesta di approvazione** su GitHub, con notifica.
4. Un registro «azione fatta → posizione prima/dopo», così l'agente sa cosa ha funzionato e
   smette di insistere su quello che non funziona.
5. Gira da solo sul Mac, senza che Maurizio avvii niente.

## Non obiettivi

- Non è un generatore di contenuti: non scrive articoli nuovi né post social.
- Non tocca la scheda Google, Instagram, Metricool, **né il Merchant Center**
  (deciso da Maurizio l'1/12/2026, vedi «Merchant Center: fuori dall'agente»).
- Non inventa pagine nuove da sé (vedi «le pagine nuove» più sotto).
- Non ottimizza la velocità del sito: la misura e la segnala.

## Anti-obiettivi (il lavoro è fallito se succede questo)

- **Un prezzo, un tempo di consegna o una condizione di vendita cambiano sul sito senza che
  Maurizio li abbia approvati.** È il rischio più grave: lì si sbaglia con un cliente.
- Il sito cambia così spesso che non si capisce più quale modifica ha funzionato.
- `main` e il sito online divergono, e un `git pull` + `carica.sh` dal Mac rimette online la
  versione vecchia.
- L'agente gira, fallisce e nessuno se ne accorge.

## Vincoli verificati

| Vincolo | Verifica |
|---|---|
| **Google non ha API per «Richiedi indicizzazione»** | L'Indexing API vale solo per annunci di lavoro ed eventi. Il pulsante esiste solo nel browser |
| **Una sessione cloud non può pilotare il Mac da sola** | L'aggancio richiede un clic umano ogni volta. È il motivo per cui l'agente vive sul Mac, non un problema aperto |
| **Il Chrome di Maurizio si pilota con AppleScript** | Verificato l'1/12/2026: `osascript chrome-scheda.applescript "<pezzo di indirizzo>" "<JS>"` trova la scheda in qualsiasi finestra, la porta davanti e vi esegue JavaScript. Niente porta di debug, niente profilo dedicato, niente Playwright |
| **Il Mac è sempre acceso, non va in stop, e Chrome resta loggato** | Dichiarato da Maurizio l'1/12/2026. Restano aperte le schede di Search Console (Veleco), Google Ads (camecomunicazione, per Keyword Planner) e il profilo Google. Tutte e tre lette e verificate l'1/12 |
| **Claude non interattivo nega quello che non è preapprovato** | `claude -p` senza modo permessi parte in manuale e si ferma: serve l'elenco in `.claude/settings.json` |
| L'account di servizio ha **scrittura** su Search Console | `permissionLevel: siteFullUser` |
| Brevo manda l'email dal Mac | Relay SMTP attivo su `smtp-relay.brevo.com:587`, 300 invii/giorno sul piano gratuito |
| `carica.sh` oggi **chiede conferma a mano** | `read -r ok`: va aggiunta una modalità non interattiva |

## Approcci considerati

**A — Tutto sul Mac** (scelto da Maurizio). Il Mac è sempre acceso e collegato, ha il repo, la
chiave SSH per pubblicare e il browser. `launchd` avvia Claude dal terminale; GitHub resta la
memoria e il canale di approvazione.
*Costo:* i segreti in un file sul Mac. (Il costo delle due installazioni in piu' — Chrome dedicato e Playwright — e' caduto l'1/12/2026: si usa il Chrome di Maurizio con AppleScript.)
*Vantaggio:* è l'unico che fa anche i clic nel browser, e ha un cervello solo.

**B — Analisi nel cloud, browser sul Mac.** Le attività pianificate cloud continuano a
misurare, un pezzo locale fa i clic.
*Scartato:* due pianificatori che modificano lo stesso sito si pestano i piedi, e il vantaggio
(gira a Mac spento) non serve a un Mac sempre accesso.

**C — Tutto sul Mac, senza browser.** Si rinuncia al pulsante «Richiedi indicizzazione».
*Scartato ma tenuto come ripiego:* vale poco (22 pagine su 24 già indicizzate) e il pezzo
browser è uno script a parte, quindi si può aggiungere o togliere senza rifare niente.

**Conseguenza di A:** la giornaliera cloud (`trig_015hPztDEhEkyZ1XkyGSGMXD`) resta accesa ma
**ridotta a guardiano** *(mia scelta, correzione dopo il riesame)*: non controlla e non modifica
niente, legge la data dell'ultima riga di `stato/storico.jsonl` su GitHub e, se è vecchia di più
di 36 ore, manda un'email. Senza di lei «nessuna email» e «giorno tranquillo» si assomigliano, e
l'anti-obiettivo «l'agente gira, fallisce e nessuno se ne accorge» si realizza in silenzio.
La settimanale cloud (`trig_019Uezqws1JGS5zwAm1oqM1F`) viene **spenta**, non cancellata.

## Com'è fatto

### Chi fa cosa: Python decide i fatti, Claude decide le scelte

Il lavoro deterministico resta in Python, come oggi: leggere la sitemap, chiamare Search
Console, segnalare con IndexNow, controllare le risposte, misurare gli effetti, pubblicare.
Il lavoro di giudizio è di Claude: quale occasione vale la pena, come si riscrive un titolo,
se una modifica è «libera» o «da approvare», cosa scrivere nell'email.

`launchd` avvia **Claude dal terminale** (`claude -p`) con un prompt fisso; Claude esegue gli
strumenti Python e prende le decisioni. Niente che possa essere deterministico viene lasciato
al giudizio.

### IndexNow: non solo le pagine cambiate

*Correzione dell'1/12/2026, trovata provando l'agente di oggi.*

Oggi `giornaliero.py` segnala a IndexNow solo le pagine **nuove o modificate** rispetto alla
sitemap del giorno prima. La regola nasce da un'indicazione giusta di Maurizio («non richiedere
l'indicizzazione della stessa pagina più volte se non è cambiata»), ma lasciata così ha un buco:
una pagina che Google **non indicizza** non cambia mai, quindi non viene segnalata mai. Il 30/11
IndexNow ha ricevuto 4 indirizzi, e non c'erano né `/contatti/` né `/privacy-policy/`, cioè
esattamente le due pagine con il problema.

Regola corretta: l'agente segnala una pagina quando è **nuova, modificata, oppure riportata come
non indicizzata da Search Console e non ancora segnalata per quel motivo**. Resta il divieto di
rimandare la stessa pagina senza una ragione nuova: una segnalazione per «non indicizzata» si fa
una volta, e si ripete solo se l'ispezione cambia verdetto e poi torna indietro.

L'1/12/2026 le due pagine sono state segnalate a mano con la funzione dell'agente: Bing 200,
Yandex 200, e `stato/indexnow-inviati.json` aggiornato.

### La regola unica: comporre libero, non alterare nessun dato

*Deciso da Maurizio il 1/12/2026, e sostituisce la divisione verde/rossa per parole sentinella
del primo giro: quella rendeva «da approvare» proprio le righe da riscrivere (la descrizione
della home contiene «da 2.200 €» e «consegna in tutta Italia»), cioè quasi tutto il lavoro utile.*

L'agente **compone i testi come vuole, per far salire la pagina e per dare alle AI le
informazioni giuste, ma non altera nessun dato**:

- **Togliere** un'informazione: libero. Può decidere che nella descrizione della home il prezzo
  non ci sta.
- **Mettere** un'informazione: libero, purché sia un dato del registro.
- **Cambiare il valore** di un'informazione: **mai**. Non può scrivere 2.300 € al posto di
  2.200 €, né «consegna in Liguria» al posto di «consegna in tutta Italia».

Vale anche per i testi nuovi (paragrafi, domande frequenti): *solo fatti già nel repo*
(risposta di Maurizio, 1/12/2026). L'agente riformula e riorganizza, non afferma niente di
nuovo. Un testo che richiede un fatto che il registro non ha diventa una richiesta da approvare.

#### Il registro dei fatti

`seo/fatti.json`: un dato per riga, nella forma esatta in cui può comparire sul sito. Raccolto
una volta da `CLAUDE.md`, `seo/specifiche-faster-manuale.md`, `seo/merchant-center.md` e dalle
pagine vere. Copre almeno: prezzi (2.200 € piombo, 2.850 € litio), consegna compresa nel prezzo
in Italia continentale, Sicilia e Sardegna caso per caso, tre accessori in regalo fino al
31/12/2026, garanzia 2 anni, IVA agevolata al 4%, prova gratuita a Genova Nervi, peso 116/100 kg,
1000 W, 60 V, 20 Ah, 45-60 km, 12 km/h, pendenza 17°, portata 160 kg, carica 8 h.

**Maurizio lo legge e lo approva una volta**, perché diventa la legge di tutto quello che
l'agente scriverà: un dato sbagliato lì è sbagliato per sempre e in silenzio.

#### Il controllo, a ogni modifica

Prima di pubblicare, su ogni riga di testo che cambia:

1. Estrae ogni dato dal testo nuovo: importi, misure, durate, percentuali, condizioni.
2. Ogni dato estratto deve comparire nel registro **identico**. Un valore che non c'è, o un
   valore del registro scritto diverso → **bloccato**, diventa una richiesta da approvare.
3. Confronto con confine di parola e maiuscole rispettate, altrimenti `V` compare in «Veleco» e
   tutto si blocca.

#### Resta da approvare in ogni caso

- **I dati strutturati** (`price`, `availability`, `shippingRate`, `weight`, `offers`, `sku`,
  `mpn`) *(mia scelta)*. Lì un dato non è una frase ma un campo che alimenta Merchant Center:
  togliere il prezzo «per perseguire l'obiettivo» fa sparire i due Faster da Google Shopping.
- **Le pagine legali**: `condizioni-vendita/`, `privacy-policy/`, `cookie-policy/`. Sono testi
  contrattuali, non testi da posizionare.
- **Le pagine nuove** *(mia scelta)*. Una pagina nuova impegna la struttura del sito, la sitemap
  e il piano editoriale.
- Qualunque modifica su cui il controllo del registro **non sa decidere**. Il dubbio vale come
  «da approvare».

### Ogni azione ha una motivazione

*Richiesta di Maurizio, 1/12/2026: «tutti i dati in qualche modo devono essere motivati, deve
avere un senso quello che fa».*

Nessuna azione parte senza un perché scritto in tre parti:

1. **Il segnale** — il dato che l'ha fatta scattare, con la data: la frase di ricerca con
   impressioni e posizione, l'avviso di Google, il campo mancante.
2. **L'attesa** — cosa dovrebbe cambiare e di quanto.
3. **Il controllo** — come si verifica a 28 giorni.

Un'occasione per cui l'agente non sa compilare le tre parti **non si esegue**: resta nel registro
come «senza motivazione» e finisce nell'email. Vale anche per le richieste di approvazione: la
richiesta porta le tre parti, così Maurizio approva leggendo un perché, non un diff.

### Il registro dice anche quello che non si dice

`seo/fatti.json` ha due parti: i **dati** e le **omissioni deliberate**, ognuna con il motivo e
la data della decisione. Almeno queste:

| Omissione | Motivo | Quando |
|---|---|---|
| `deliveryTime` nei dati strutturati | i tempi si dicono all'ordine | 4/11/2026 |
| tempi di consegna sulle pagine | 90 giorni dalla fabbrica, non si scrivono | 4/11/2026 |
| magazzino e scorte nelle pagine e nei post | non si dichiarano | 4/11/2026 |
| numero di telefono nei post della scheda Google | Google li rimuove | 5/11/2026 |

Un campo che sta in questo elenco **l'agente non lo aggiunge**, nemmeno se Google lo segnala
come mancante. Lo scrive nell'email una volta sola, con il motivo per cui non lo mettiamo.

È il contrappeso necessario all'ottimizzazione automatica: senza, un agente che «colma quello
che manca» avrebbe aggiunto `deliveryTime` ai dati strutturati il primo giorno, disfacendo una
decisione presa.

### Dati strutturati: come si provano

Non serve il browser. L'API di controllo indirizzi di Search Console restituisce **il verdetto di
Google sui risultati arricchiti**, con i campi mancanti per ogni prodotto. *Verificato sulla
pagina Prezzi il 1/12/2026:*

- Snippet prodotto: verdetto PASS, mancano `aggregateRating` e `review` sui due Faster (avviso).
- Schede commercianti: mancano `validFrom`, `deliveryTime`, `returnShippingFeesAmount`.

Cosa fa l'agente con questo:

- **Controlla ogni settimana** il verdetto di tutte le pagine con dati strutturati, e segnala i
  peggioramenti subito: un campo che sparisce è un prodotto che rischia di uscire da Google.
- **Non aggiunge** i campi che stanno fra le omissioni (`deliveryTime`).
- **Non inventa** `aggregateRating`. Le 8 recensioni a 5,0 sono recensioni Google sull'attività,
  non sul prodotto: usarle come voto del prodotto è al limite delle regole di Google. L'agente
  propone di raccogliere recensioni vere sul prodotto, e lo mette fra le cose da decidere.
- **Propone** i campi legittimi che mancano (`validFrom`, `returnShippingFeesAmount`) come
  richiesta di approvazione, perché sono dati commerciali.

### Merchant Center: fuori dall'agente

**Deciso da Maurizio l'1/12/2026: il Merchant Center non entra nell'agente.** Motivo suo:
«non è determinante, è una cosa in più per visibilità». La priorità è indicizzare meglio
le pagine; al Merchant ci si torna dopo.

Condizione che si era posta: entrava se il Merchant dava **parole chiave**. Verificato l'1/12
e la risposta è no. I report della Merchant API funzionano (`reports/v1/…/reports:search`,
tabelle `best_sellers_product_cluster_view`, `best_sellers_brand_view`,
`product_performance_view`), ma quello che restituiscono per la nostra categoria 3512
(scooter elettrici per anziani, Italia) sono **titoli di prodotto e marche della concorrenza
ordinati per domanda**, non le frasi che la gente digita. Settimana del 23/11: in testa
«Quadriciclo Scooter Elettrico Cabinato F4 Ufo Ecobike», «Scooter elettrico cabinato con
volante Rhino» (Wimed), e come marche Wimed, Bytetecpeak, VEVOR, CityCoco, Vitale. Veleco
non compare. È intelligenza di mercato, non parole chiave: quelle restano in Search Console
e in Keyword Planner.

**Cosa resta vero e serve a chi un giorno lo riprenderà.** La lettura del Merchant dall'API
ora funziona: `python3 -I report/strumenti/merchant.py`. Al 1/12/2026 nel feed non c'è un
solo problema; l'unica cosa che tiene i due Faster fuori da Google è `verification_required`,
cioè la verifica dei dati dell'attività, che Google chiede con **un video girato dentro
l'attività** e che può fare solo Maurizio. La policy `personal_hardships_policy_violation`
tocca solo le destinazioni pubblicitarie, non Shopping né le schede gratuite, e non si insegue.
Dettagli campo per campo in `seo/merchant-center.md`.

### Il ritmo: tre ritmi, non uno

*Deciso con Maurizio l'1/12/2026, e sostituisce il «una modifica al giorno, tre a settimana»
del primo giro. Motivo: con 19-36 clic a settimana la differenza fra una settimana e l'altra è
rumore, e Google impiega da una a tre settimane a rivalutare una pagina cambiata. Decidere ogni
giorno significa decidere sul rumore e bruciare la misura.*

| Cosa | Ogni quanto | Agisce |
|---|---|---|
| Guasti tecnici (404, noindex, redirect, pagina sparita dall'indice, sitemap) | ogni giorno, 7:00 | sì, subito |
| Lettura del posizionamento (query, posizioni, CTR, pagine 11-20) | ogni lunedì | no: accumula e prepara |
| Modifiche ai contenuti | **una infornata al mese** | sì |

**Giornaliero.** Verifica tecnica e IndexNow. Modifica solo per riparare un guasto.

**Settimanale.** Legge e accumula: query nuove e sparite, pagine in **posizione 11-20** (a un
passo dalla prima pagina), pagine con molte impressioni e CTR basso (è il titolo, non il testo),
stato di indicizzazione con il motivo, Core Web Vitals, verdetto dei dati strutturati.
Confronta **28 giorni contro i 28 precedenti**, mai settimana su settimana. Non tocca niente:
scrive nel registro delle occasioni cosa propone per il giro mensile.

**Mensile.** L'infornata: titoli e descrizioni delle pagine con CTR basso, testo e intestazioni
delle pagine in posizione 11-20, link interni verso le pagine deboli, sitemap e IndexNow.
Aggiunge i volumi aggiornati di Keyword Planner (letti nel browser, vedi «Il browser»).
Poi **non si tocca più fino al mese dopo**.

Quattro regole valgono sopra i tre ritmi:

1. Una pagina toccata **non si tocca per 28 giorni**, la finestra con cui si misura l'effetto
   (vedi «Quando una modifica ha funzionato»). Una seconda modifica prima di allora rende la
   misura inutile: non si saprebbe quale delle due ha agito.
2. Se due azioni dello stesso tipo di fila non hanno dato effetto, l'agente **sospende quel tipo
   di azione per 60 giorni** e lo scrive nell'email, invece di insistere a vuoto.
3. Niente modifiche se c'è una richiesta di approvazione aperta sulla stessa pagina.
4. **Fuori ciclo, subito:** una pagina esce dall'indice; una pagina perde più della metà dei
   clic rispetto alla media delle 4 settimane prima; una pagina nuova va online e va segnalata.

### Il registro delle occasioni

`stato/occasioni.json`: per ogni frase trovata in Search Console, la pagina che la riceve, le
impressioni, la posizione, il tipo di azione proposta, la priorità e lo stato (nuova, scelta,
fatta, sospesa, scartata e perché).

La priorità pesa impressioni, distanza dalla prima pagina e **pertinenza commerciale**: le
frasi che indicano un due ruote (regola già del progetto: «scooter elettrico» generico non si
insegue) valgono poco anche con molte impressioni.

### Il registro degli effetti

`stato/azioni.jsonl`, una riga per azione: data, tipo, file toccato, pagina, frase, numeri
**prima** (posizione, clic, impressioni sui 28 giorni precedenti) e, dopo 14 giorni, numeri
**dopo** e un verdetto: meglio, uguale, peggio. È questo registro che fa funzionare la regola 3.

### Come arriva l'approvazione

1. L'agente prepara la modifica su un ramo `claude/agente-<data>-<cosa>`.
2. Apre una richiesta di modifica su GitHub con: cosa cambia, perché (la frase e i numeri),
   e cosa dice oggi il file.
3. Manda l'email con il link e le due righe di spiegazione.
4. Maurizio approva **unendo il ramo**, anche dal telefono.
5. Al giro dopo l'agente vede l'unione e **pubblica sul sito**.

Se non viene approvata resta lì. Dopo 14 giorni l'agente la ricorda una volta, poi la chiude.

### Il browser

Si usa **il Chrome di Maurizio**, quello di tutti i giorni, con le sue sessioni Google già
dentro. Il Mac è sempre acceso e non va in stop, quindi le schede restano aperte e loggate.
Si pilota con AppleScript, verificato l'1/12/2026:

```
osascript ~/veleco-agente/mac/chrome-scheda.applescript "<pezzo di indirizzo>" "<JS>"
```

Trova la scheda in qualsiasi finestra, la porta davanti ed esegue il JavaScript. Richiede una
sola impostazione, già attiva: Chrome → Visualizza → Sviluppatore → *Consenti JavaScript dagli
eventi Apple*.

**Leggere: libero** (deciso da Maurizio l'1/12/2026). L'agente può leggere qualsiasi pagina
aperta. **Agire — cliccare, scrivere, navigare — solo su:**

- `search.google.com/search-console` — controllo indirizzi e richiesta di indicizzazione
- `ads.google.com` — Keyword Planner, in sola consultazione

Nella stessa finestra ci sono anche Gmail e il profilo Google dell'attività: l'agente non vi
esegue nessuna azione.

**A cosa serve, in concreto:**

1. **Richiesta di indicizzazione** in Search Console (non esiste API). Solo pagine che l'API ha
   confermato non indicizzate, al massimo **5 al giorno** (la quota di Google è intorno a 10),
   la stessa pagina non prima di **7 giorni**.
2. **Volumi delle parole chiave** da Keyword Planner, una volta al mese. È ciò che rende inutile
   il developer token dell'API di Google Ads, che avrebbe richiesto l'approvazione di Google.

Regole comuni: selettori per testo, non per classi, così sopravvivono ai cambi di interfaccia;
se compare una schermata di accesso l'agente **non insiste e non inventa**, salta il passo, lo
scrive in chiaro nell'email e riprova il giorno dopo; se qualcosa non va, schermata in `stato/`,
riga nell'email, e non riprova nello stesso giorno.

È il pezzo più fragile del progetto e va trattato come tale: se si rompe, tutto il resto
continua a funzionare.

### L'email

Una sola al giorno, a info@camecomunicazione.it, via SMTP di Brevo. In alto, in una riga:
cosa ha fatto, cosa aspetta approvazione, cosa è rotto. Poi i dettagli. Nei giorni in cui non
c'è niente da fare è una riga e basta.

### Dove vive il lavoro: git e pubblicazione

*Decisioni mie, prese dopo il riesame: il progetto non le diceva e indovinare male sarebbe costato caro.*

- **Clone dedicato**, `~/veleco-agente`, non il clone di lavoro di Maurizio. Altrimenti un
  commit automatico alle 7:00 raccoglie il lavoro a metà di Maurizio e lo pubblica.
- **Ogni giro inizia con `git pull`.** Se ci sono conflitti, l'agente si ferma e lo scrive
  nell'email: non risolve conflitti da solo, non fa mai `push --force`.
- **I commit liberi vanno su `main` e vengono spinti subito**, nello stesso giro in cui si
  pubblica sul sito. È la regola del progetto («dopo ogni caricamento, unire il ramo in `main`
  subito») e l'unico modo di evitare che un `git pull` + `carica.sh` dal Mac di Maurizio rimetta
  online la versione vecchia.
- **Lo stato si committa** (`stato/*.json`, `storico.jsonl`, `azioni.jsonl`): un commit al
  giorno, separato da quelli del contenuto, così si può leggere la storia senza rumore.
- **Pubblicazione solo dei file che l'agente ha toccato.** `carica.sh` oggi confronta tutto
  `public_html/` con il server e carica ogni differenza: la conferma a mano è l'unica cosa che
  impedisce di pubblicare per sbaglio. La modalità non interattiva prende quindi **l'elenco dei
  file** da caricare, non l'albero intero. Se l'albero locale non è pulito su file che l'agente
  non ha toccato, non pubblica e lo scrive nell'email.

### Quando una modifica ha funzionato

*Decisione mia: il progetto lasciava i pesi della priorità al costruttore, ma non la soglia, ed è
la soglia che decide se l'agente si spegne da solo entro un mese.*

Si misura sulla **frase**, non sulla pagina: posizione media e clic nei 28 giorni prima contro i
28 giorni dopo (non 14: con 19–36 clic a settimana, in due settimane il rumore è più grande
dell'effetto).

- **Meglio**: la posizione migliora di almeno 3 posti, oppure i clic passano da 0 a 1 o più.
- **Peggio**: la posizione peggiora di almeno 3 posti.
- **Uguale**: tutto il resto.

Due «uguale» o «peggio» di fila sullo stesso tipo di azione lo **sospendono per 60 giorni**, non
per sempre, e l'email lo dice. Una sospensione a vita trasformerebbe la regola in un interruttore
che spegne l'agente e non si riaccende più.

## Le impostazioni sul Mac

| | Cosa | Chi |
|---|---|---|
| 1 | Repo aggiornato e chiave SSH `came` — già presenti | — |
| 2 | `~/.veleco/ambiente.sh` (permessi 600) con `GOOGLE_SERVICE_ACCOUNT_JSON_B64` e `BREVO_SMTP_KEY` | Maurizio |
| 3 | Elenco dei comandi preapprovati in `~/.veleco/permessi.json`, **fuori dal repo** e passato al comando *(mia scelta)*. Nel `.claude/settings.json` del repository darebbe a ogni sessione futura il permesso di pubblicare sul sito senza chiedere | agente |
| 4 | Due job `launchd` (giornaliero 7:00, settimanale lunedì 7:20) con blocco anti-sovrapposizione, log in `~/Library/Logs/veleco/`, percorsi assoluti | agente scrive, Maurizio carica |
| 5 | Chrome di Maurizio sempre aperto con le schede di Search Console e Google Ads loggate, e *Consenti JavaScript dagli eventi Apple* attivo — **già così** | — |
| 6 | Clone dedicato `~/veleco-agente` (`git clone`), separato dal clone di lavoro | Maurizio, un comando |
| 6b | **`gh` autenticato su GitHub**, per aprire le richieste di approvazione. Senza, il canale di approvazione non esiste e resta solo il diff per email. Da dichiarare: sul Mac c'è un accesso che può scrivere su `main` | Maurizio, una volta |
| 7 | `carica.sh`: modalità non interattiva su elenco di file, senza toccare il comportamento di oggi | agente |
| 8 | **`seo/fatti.json` letto e approvato una volta**: diventa la legge di tutto quello che l'agente scriverà | agente lo compila, Maurizio lo approva |

Se un pezzo manca, l'agente fa tutto il resto e lo scrive nell'email: non si blocca.

## Cosa resta a chi costruisce

- I pesi esatti della formula di priorità: si tarano sui dati veri al primo giro.
- I selettori di Search Console: da trovare sulla pagina vera.
- Il testo esatto dell'email e della richiesta di approvazione.
- Se riusare `giornaliero.py` e `settimanale.py` così come sono (sono buoni) o accorparli.
- L'elenco delle parole sentinella va riletto una volta sul contenuto vero delle pagine
  protette, per sicurezza che non ci siano falsi negativi.

## Come si vede che funziona

Dopo **due mesi** (la prima misura arriva a 28 giorni dalla prima modifica, quindi a un mese
non c'è ancora niente da leggere): il registro degli effetti ha almeno sei azioni con verdetto;
le frasi in posizione 8–30 con molte impressioni sono meno delle 25 di oggi; i clic settimanali
sono sopra i 18 di adesso.

E soprattutto: **nessun dato è stato alterato sul sito senza approvazione.** Questo si verifica
senza aspettare due mesi — si rilegge `git log` dell'agente e si controlla ogni riga cambiata
contro il registro dei fatti. Se questo non regge, il resto non conta.
