# Richiedi indicizzazione — 5 dicembre 2026 (tre pagine)

Istanza del prompt generale (`prompt-indicizzazione-chrome.md`) per i titoli riscritti il
5/12/2026. Da incollare nell'app Claude sul Mac, con Chrome aperto e Search Console collegato.

Perché solo tre: la home e `/guida/mobility-scooter-cosa-sono/` sono state messe in coda il
4/12 e Google, quando ci arriverà, leggerà già la versione di oggi — richiederle non sposta
niente («l'invio ripetuto di una stessa pagina non altera la posizione nella coda o la
priorità»). Le cinque pagine regionali e la promo sono escluse di proposito: il titolo è
cambiato ma portano poche impressioni, e la quota giornaliera di richieste è limitata.

---

Sei in Chrome sul mio Mac. Devi chiedere a Google di indicizzare tre pagine di
concessionariovelecoitalia.it in Search Console. Non devi cambiare niente altro.

La proprietà è `sc-domain:concessionariovelecoitalia.it` e sono già collegato con l'account che
ha accesso. Se non c'è già una scheda aperta su Search Console, apri questa:
https://search.google.com/search-console/index?resource_id=sc-domain%3Aconcessionariovelecoitalia.it

Attenzione: **non esiste** un link diretto all'ispezione di una singola pagina
(`search-console/inspect?resource_id=…&id=…` risponde 404). Si passa sempre dalla casella in
alto, «Controlla qualsiasi URL in concessionariovelecoitalia.it».

Indirizzi da far indicizzare, uno per volta e in quest'ordine:

1. https://concessionariovelecoitalia.it/guida/
2. https://concessionariovelecoitalia.it/scooter-elettrico-anziani-prezzi/
3. https://concessionariovelecoitalia.it/scooter-elettrico-senza-patente-anziani/

Tutte e tre sono già indicizzate, ma con il titolo vecchio: il titolo nuovo è online da oggi
(verificato file per file dopo il caricamento), quindi la rilettura prende la versione giusta.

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
  l'interfaccia te ne suggerisce altri, e **non** chiedere la home né
  `/guida/mobility-scooter-cosa-sono/`: sono già in coda dal 4 dicembre.
- Se l'interfaccia è in inglese va bene uguale: i pulsanti sono «Request indexing», «URL is on
  Google», «URL is not on Google».
- Non accedere ad altre schede, ad altri account Google o alla posta.

Alla fine fammi un riassunto corto: per ogni indirizzo, lo stato di prima e il messaggio di
dopo. Se qualcosa non è andato, dillo chiaramente invece di darlo per fatto.

---

## Quando è fatto

Registra le richieste, così l'email del lunedì non le ripropone:

```
python3 -I agente-indicizzazione/chieste.py /guida/ /scooter-elettrico-anziani-prezzi/ /scooter-elettrico-senza-patente-anziani/
```

E aggiungi la riga in `richieste-a-mano.md` con lo stato di partenza che Claude ha riferito.
