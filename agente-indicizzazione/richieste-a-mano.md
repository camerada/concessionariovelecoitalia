# Richieste di indicizzazione fatte a mano in Search Console

Perché questo registro: per le pagine normali Google **non ha nessuna API** di indicizzazione
(l'Indexing API vale solo per annunci di lavoro e dirette), quindi «Richiedi indicizzazione» lo
deve premere una persona — o Claude che guida Chrome sul Mac. L'agente non tiene traccia di
quello che è già stato chiesto: l'email del lunedì rifà l'elenco ogni volta, e senza questo
registro si rischia di richiedere due volte la stessa pagina.

Google è esplicito sul punto: «L'invio ripetuto di una stessa pagina non altera la posizione
nella coda o la priorità». Quindi una pagina già in coda **non si richiede di nuovo**: si
aspetta, e si guarda «Ultima scansione» nell'ispezione.

Il prompt da incollare è in `prompt-indicizzazione-chrome.md`. Dopo aver chiesto, si registra
anche nello stato dell'agente, così l'email del lunedì non le ripropone:

    python3 -I agente-indicizzazione/chieste.py /contatti/ /privacy-policy/

Una pagina registrata torna fra quelle da chiedere se cambia dopo la richiesta o se dopo 30
giorni Google non l'ha presa. Il dettaglio è in `LEGGIMI.md`, sezione «Da far indicizzare».

## 5 dicembre 2026, notte tarda (seconda infornata)

La passata «spedizione gratuita»: 23 punti su 9 file, dove il sito diceva ancora che i costi di
consegna si concordano al momento dell'ordine mentre a Google dichiariamo spedizione gratuita.
Caricati e verificati online byte per byte prima di chiedere la rilettura.

| Indirizzo | Che cosa è cambiato | Esito |
|---|---|---|
| `/rivenditori-veleco-italia/` | la frase sui costi all'ordine, in 2 posti (FAQ e dati strutturati) | aggiunto alla coda prioritaria |

**Non** sono state richieste le altre sei pagine col testo cambiato (home e cinque regionali):
erano **già in coda dallo stesso giorno** per i cambi precedenti, e Google quando ci arriva
legge la pagina dal vivo, quindi prende comunque il testo nuovo. Ripresentarle avrebbe speso la
quota giornaliera senza spostare la coda. `/condizioni-vendita/` non è stata richiesta: è una
pagina legale, con poche impressioni, e il cambio è una riga dell'art. 2.

## 5 dicembre 2026, notte tarda

La pagina Prezzi è diventata **la pagina del Veleco Faster** (commit `eb7de07`): titolo,
descrizione, H1, breadcrumb, cinque righe nuove di scheda tecnica, e su 25 pagine il link nel
piè è passato da «Prezzi degli scooter per anziani» a «Veleco Faster: prezzi e scheda tecnica».
Caricata e verificata online byte per byte **prima** di chiedere la rilettura; richiesta fatta
da Maurizio e accettata.

| Indirizzo | Che cosa è cambiato | Esito |
|---|---|---|
| `/scooter-elettrico-anziani-prezzi/` | title, description, H1, breadcrumb, scheda tecnica | aggiunto alla coda prioritaria |

È la **seconda** richiesta per questa pagina nello stesso giorno: la prima era per il titolo del
mattino, questa per la versione del Faster. La data in `stato/indicizzazione-chieste.json` non
cambia (è la stessa giornata), e va bene così: quello che Google leggerà quando arriverà è la
pagina dal vivo, cioè questa.

Le altre 24 pagine non sono state richieste: è cambiata una riga del piè di pagina, non il
contenuto, e i loro `lastmod` sono rimasti quelli di prima di proposito — falsarli farebbe
ripartire 24 riscansioni inutili.

**Da sistemare quando si torna sull'agente:** `/guida/` è ancora nella coda delle richieste
(segnata il 5/12 al mattino), ma dalla sera di quel giorno risponde **301** verso
`/guida-scooter-elettrico-anziani/` e non è più nella sitemap. La voce non fa danni — nessun
ritmo la ripesca, perché le pagine da chiedere vengono dalla sitemap — ma è una riga da togliere
per non confondere chi legge il file.

## 5 dicembre 2026

Titoli e meta description riscritti lo stesso giorno (passata del vocabolario dei concorrenti,
commit `fc614bf`), caricati e verificati online file per file **prima** di chiedere la
rilettura. Tutte e tre erano già indicizzate, ma con il titolo vecchio. Richieste fatte da
Claude in Chrome sul Mac, tutte accettate, limite giornaliero non raggiunto:

| Indirizzo | Stato prima | Esito |
|---|---|---|
| `/guida/` | «L'URL si trova su Google», «La pagina è indicizzata» | aggiunto alla coda prioritaria |
| `/scooter-elettrico-anziani-prezzi/` | idem | aggiunto alla coda prioritaria |
| `/scooter-elettrico-senza-patente-anziani/` | idem | aggiunto alla coda prioritaria |

Escluse di proposito, benché modificate lo stesso giorno: la **home** e
`/guida/mobility-scooter-cosa-sono/`, già in coda dal 4/12 — Google quando ci arriva legge la
pagina dal vivo, quindi prende comunque il titolo nuovo, e ripresentarle non sposta la coda. Le
cinque **regionali** e la **promo**: titolo cambiato ma poche impressioni, e la quota
giornaliera è limitata.

Cosa guardare, e quando: il titolo nuovo nei risultati di ricerca (non la posizione: tre giorni
non dicono niente) e «Ultima scansione» nell'ispezione. Sulla **home** il titolo del 29/10 è
ancora da valutare con il CTR prima/dopo: è quella misura, non questa, che dice se cambiare un
titolo serve.

## 4 dicembre 2026

Cinque indirizzi, tutti accettati, nessun avviso di quota esaurita. Messaggio identico per
tutti: «L'URL è stato aggiunto a una coda di scansione prioritaria. L'invio ripetuto di una
stessa pagina non altera la posizione nella coda o la priorità.»

Mai indicizzate (dal controllo settimanale dell'1/12, stato «Rilevata, ma attualmente non
indicizzata»; nessun noindex, blocco robots, redirect o errore):

| Indirizzo | Stato prima |
|---|---|
| `/contatti/` | L'URL non si trova su Google |
| `/privacy-policy/` | L'URL non si trova su Google |

Modificate il 3/12 con le tre proposte approvate il 2/12 e verificate online prima di chiedere
la rilettura (erano già indicizzate, ma con il testo vecchio):

| Indirizzo | Che cosa è cambiato |
|---|---|
| `/` | FAQ «Questo è il sito ufficiale Veleco?» |
| `/guida/mobility-scooter-cosa-sono/` | FAQ «Dove si comprano i mobility scooter in Italia?» |
| `/modelli-veleco/` | meta description nuova |

Da ricontrollare dopo qualche giorno. Per le due mai indicizzate la richiesta non garantisce
niente: «Rilevata, ma non indicizzata» è una scelta di priorità di Google, e contatti e privacy
policy hanno poco contenuto proprio. `/contatti/` è linkata da 26 pagine del sito, home
compresa, quindi non è un problema di collegamenti interni.

### Una cosa controllata e archiviata

Nell'ispezione di `/privacy-policy/` la «Pagina di referral» compare in `http://` invece che in
`https://`. Non è un link interno da correggere: nel sito non esiste **nessun** riferimento in
chiaro al nostro dominio (gli unici `http://` sono i namespace di w3.org negli SVG e lo schema
di sitemaps.org nella sitemap), e dei 33 link interni alla privacy policy 32 sono in `https://`
e uno è relativo. È un ritrovamento storico: Google aveva scansionato
`http://concessionariovelecoitalia.it/`, che risponde 301 verso `https://` (un salto solo), e
ha registrato la provenienza con quell'indirizzo. Niente da fare.

## 29 dicembre 2026

Chieste da Claude Code con Chrome sul Mac, dopo il caricamento delle recensioni (10 in home, 4 diverse per regionale) e
delle domande FAQ come titoli. Tutte già su Google prima della richiesta, tutte accettate («Indicizzazione richiesta»):
`/` e le regionali Campania, Lazio, Lombardia, Piemonte, Toscana.

Da sapere: Chrome apre Search Console con l'account «DOJO», che non ha accesso. Quello giusto è il secondo:
`https://search.google.com/u/1/search-console?resource_id=sc-domain%3Aconcessionariovelecoitalia.it`.
