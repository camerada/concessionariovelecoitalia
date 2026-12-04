# Prompt per Claude nell'app desktop (Chrome) — «Richiedi indicizzazione»

Perché esiste: per le pagine normali Google **non ha nessuna API** di indicizzazione
(l'Indexing API vale solo per annunci di lavoro e dirette) e il pulsante «Richiedi
indicizzazione» di Search Console non ha un equivalente da chiamare. Serve il clic di una
persona collegata — oppure di Claude che guida Chrome al posto suo.

Da Claude Code in sessione cloud **non si può**: il classificatore della modalità automatica
nega qualunque scrittura nella pagina (provato l'1/12/2026, anche il solo `focus()` sulla
casella). Le navigazioni e le letture invece passano.

Si usa così: apri l'app Claude sul Mac, con Chrome aperto e Search Console collegato
all'account che ha accesso alla proprietà, e incolla il blocco qui sotto sostituendo l'elenco
degli indirizzi con quelli dell'email del lunedì.

---

Sei in Chrome sul mio Mac. Devi chiedere a Google di indicizzare alcune pagine di
concessionariovelecoitalia.it in Search Console. Non devi cambiare niente altro.

La proprietà è `sc-domain:concessionariovelecoitalia.it` e sono già collegato con l'account che
ha accesso. Se non c'è già una scheda aperta su Search Console, apri questa:
https://search.google.com/search-console/index?resource_id=sc-domain%3Aconcessionariovelecoitalia.it

Attenzione: **non esiste** un link diretto all'ispezione di una singola pagina
(`search-console/inspect?resource_id=…&id=…` risponde 404). Si passa sempre dalla casella in
alto, «Controlla qualsiasi URL in concessionariovelecoitalia.it».

Indirizzi da far indicizzare, uno per volta e in quest'ordine:

1. INDIRIZZO
2. INDIRIZZO

Per ciascuno:

1. Clicca la casella in alto, incolla l'indirizzo esatto, premi Invio.
2. Aspetta il risultato dell'ispezione: può volerci da qualche secondo a un minuto. Scrivimi
   che cosa dice — «L'URL è su Google» oppure «L'URL non è su Google» — e il motivo o lo stato
   della copertura che compare sotto.
3. Se dice che la pagina ha un problema vero — noindex, blocco in robots.txt, reindirizzamento,
   errore 404 o 5xx — **fermati su quell'indirizzo**, non chiedere l'indicizzazione e scrivimelo:
   è un difetto da correggere sul sito prima, e chiedere l'indicizzazione non servirebbe.
4. Altrimenti clicca «RICHIEDI INDICIZZAZIONE». Google prova la pagina dal vivo: aspetta che
   finisca, circa un minuto, senza chiudere la finestrella.
5. Scrivimi il messaggio esatto che compare alla fine (per esempio «URL aggiunto alla coda di
   indicizzazione prioritaria»).
6. Se Google dice che la quota giornaliera delle richieste è esaurita, fermati, non riprovare, e
   scrivimelo.

Regole, valgono per tutto:

- Non toccare nient'altro in Search Console: niente rimozioni, niente convalide di correzioni,
  niente sitemap, niente impostazioni, nessun cambio di proprietà.
- Non chiedere l'indicizzazione di indirizzi che non sono nell'elenco qui sopra, nemmeno se
  l'interfaccia te ne suggerisce altri.
- Se l'interfaccia è in inglese va bene uguale: i pulsanti sono «Request indexing», «URL is on
  Google», «URL is not on Google».
- Non accedere ad altre schede, ad altri account Google o alla posta.

Alla fine fammi un riassunto corto: per ogni indirizzo, lo stato di prima e il messaggio di
dopo. Se qualcosa non è andato, dillo chiaramente invece di darlo per fatto.

---

## Che cosa mettere nell'elenco

Al posto di `INDIRIZZO` vanno le pagine dell'email del lunedì, e solo quelle, con due regole.

Una pagina **mai indicizzata** («Rilevata, ma attualmente non indicizzata», «URL sconosciuto a
Google») si chiede subito.

Una pagina **modificata** si chiede **dopo** che la modifica è online, non prima: se la fai
rileggere mentre il server ha ancora la versione vecchia, Google rilegge quella e la richiesta
è sprecata. Verifica prima che il testo nuovo sia davvero sul sito.

E una pagina **già in coda non si richiede di nuovo**: Google dice che «l'invio ripetuto di
una stessa pagina non altera la posizione nella coda o la priorità». L'agente non tiene il
conto di quello che è stato chiesto e l'email del lunedì rifà l'elenco ogni volta, quindi
prima di incollare guarda `richieste-a-mano.md`, dove sono registrate le richieste fatte, con
la data e lo stato di partenza.
