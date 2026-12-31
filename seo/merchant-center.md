# Merchant Center — scheda prodotto Veleco Faster

Aggiornato il 4/11/2026. Account «Concessionario Veleco», sito concessionariovelecoitalia.it.

## Premesse decise

- **Niente «Promozioni» registrate.** Le promozioni di Merchant Center (il bollino «Omaggio»)
  chiedono che il regalo sia confermato nel carrello o alla cassa. Noi non abbiamo carrello,
  quindi quella funzione non ci è accessibile. I tre accessori si scrivono dentro la
  descrizione del prodotto: si vedono lo stesso, senza chiedere niente a Google.
- **Niente tempi di consegna dichiarati.** Dalla fabbrica entro 90 giorni, ma si concordano
  al telefono: non si scrivono né sul sito né nel feed.
- **Tutte e due disponibili** (4/11/2026): un Piombo Gel pronto in magazzino e un Litio in
  arrivo il 5/11. Tutte e due `in stock`, che è l'unico stato che non chiede una *data di
  disponibilità*. **Quando Valentina vende l'ultimo pezzo di una versione, quella torna
  `backorder`** — qui e nei dati della pagina Prezzi.
- **Due prodotti, un gruppo solo**: stesso `item group id`, perché sono due versioni dello
  stesso scooter. Serve anche perché condividono lo stesso codice produttore.

---

## Prodotto 1 — Faster Piombo Gel

| Campo | Valore |
|---|---|
| ID | `faster-piombo` |
| Titolo | Veleco Faster 4 ruote — scooter elettrico per anziani senza patente, batteria piombo gel |
| Descrizione | vedi sotto |
| Link | `https://concessionariovelecoitalia.it/scooter-elettrico-anziani-prezzi/#piombo` |
| Link immagine | `https://concessionariovelecoitalia.it/assets/post-google/foto/veleco-faster.jpg` |
| Immagini aggiuntive | `…/veleco-faster-hero.jpg` · `…/veleco-faster-showroom.jpg` |
| Condizione | Nuovo |
| Disponibilità | In stock |
| Prezzo | 2200.00 EUR |
| Marca | Veleco |
| Codice produttore (MPN) | FASTER-PB |
| GTIN | *vuoto. NON «identificatore esistente = no»: abbiamo marca e MPN — vedi la nota qui sotto* |
| Gruppo di prodotti | `veleco-faster` |
| Categoria Google | Salute e bellezza > Assistenza sanitaria > Mobilità e accessibilità > Scooter per la mobilità |
| Tipo di prodotto | Scooter elettrici > Scooter per anziani > Veleco Faster |
| Spedizione | Italia — 0.00 EUR |
| Paese di vendita | IT |

**Descrizione (da incollare così):**

> Scooter elettrico a quattro ruote per anziani e per chi cammina con fatica. Si guida senza patente, senza assicurazione e senza casco: è un dispositivo medico di Classe 1 CE.
>
> Autonomia 45-60 km con una carica. Portata 160 kg. Velocità 12 km/h, regolabile. Supera pendenze fino al 30%. Lunghezza 160 cm, larghezza 67 cm, raggio di sterzata 220 cm, peso 133 kg. Telecomando e allarme di serie.
>
> Batteria al piombo gel: si ricarica direttamente sul mezzo, in circa 8 ore.
>
> Il prezzo è quello che paghi: consegna a casa compresa in tutta Italia continentale, scooter già montato e collaudato. Fino al 31 gennaio 2027 ricevi anche tre accessori originali Veleco in regalo: borsa da bracciolo, supporto per il telefono e copertura impermeabile.

**Da aggiornare nel foglio Google** (31/12/2026): questa descrizione sul feed dice ancora «fino al 31 dicembre». Dopo la proroga va portata al **31 gennaio 2027**, e va tolto il «fino al 31 dicembre 2026» attaccato alla consegna, che non scade mai (vedi `seo/fine-promo.md`). Si cambia nel foglio «Feed Merchant Center - Concessionario Veleco», origine dati «PRODUCTS SOURCE 2», poi «Update» e verifica nei dati grezzi.
>
> Due anni di garanzia gestiti direttamente da noi, con un numero diretto a cui risponde chi te l'ha venduto. Concessionario ufficiale Veleco per l'Italia, showroom a Genova Nervi: la prova è gratuita.

---

## Prodotto 2 — Faster Litio estraibile

Uguale al primo, tranne:

| Campo | Valore |
|---|---|
| ID | `faster-litio` |
| Titolo | Veleco Faster 4 ruote — scooter elettrico per anziani senza patente, batteria al litio estraibile |
| Link | `https://concessionariovelecoitalia.it/scooter-elettrico-anziani-prezzi/#litio` |
| Prezzo | 2850.00 EUR |
| Codice produttore (MPN) | FASTER-LI |
| Gruppo di prodotti | `veleco-faster` (lo stesso) |

**Nella descrizione cambia solo il paragrafo della batteria e il peso:**

> …peso 117 kg…
>
> Batteria al litio estraibile: si sgancia dal mezzo e si ricarica in casa, alla presa di corrente. È la scelta di chi vive in condominio o non ha un garage con la presa.

---

## Da chiedere a Valentina

1. **Il codice a barre (GTIN/EAN)** del Faster: è sulla scatola o in fattura. Senza, si dichiara
   il campo vuoto tenendo marca e MPN, e funziona lo stesso, ma con il codice il prodotto si
   aggancia meglio alle ricerche.
2. **Avvisarci quando vende i pezzi pronti.** È l'unica manutenzione che chiede questa scheda:
   finito il magazzino di una versione, quella passa a `backorder`.

## Il messaggio di Natale

In magazzino ci sono **due Faster pronti**: un Piombo Gel a 2.200 € e un Litio a 2.850 €
(in arrivo il 5/11). Con 90 giorni dalla fabbrica, sono **gli unici due che possono arrivare
prima di Natale**. È vero, non costa niente e ha una scadenza sua: quando sono venduti, il
messaggio si spegne da solo. Vale per i post, per la scheda Google e per una riga sulla
pagina Promo.


## GTIN: i tre codici trovati NON sono di Veleco (verificato il 4/11/2026)

Maurizio aveva trovato su eBay e u-buy tre EAN-13 attribuiti al Veleco Faster, distinti per
colore: Rosso `5060463912314`, Blu `5060463912321`, Grigio `5060463912345`. Tutti e tre con
cifra di controllo corretta.

**La verifica sul registro ufficiale GS1 («Verified by GS1») li ha smentiti.** L'ha fatta
Maurizio, perché il sito chiede di accettare le proprie condizioni d'uso:

| | Risultato |
|---|---|
| Chi ha licenziato `5060463912314` | **Lunex Technology Limited** — Unit 9D Shefford Industrial Estate, Shefford SG17 5HQ, Regno Unito. Licenza `506046391`, GS1 UK. Il sito `lunextechnology.co.uk` oggi rimanda a autolamp.com |
| Licenza GS1 di Veleco | **VELECO SPÓŁKA Z OGRANICZONĄ ODPOWIEDZIALNOŚCIĄ** — ul. Bernarda Ludwika Hantkego 7, 42-202 Częstochowa, Polonia. Licenza **`59045539942`**, GS1 **Poland**. GLN 5904553994210 |

L'indirizzo polacco è lo stesso che il manuale indica come produttore: è Veleco, senza dubbi.

**Conclusione: quei tre codici appartengono a una società britannica, non a Veleco.** Sono
i codici con cui un rivenditore o importatore inglese ha messo a catalogo lo scooter. Non
sono i GTIN del produttore.

**Perché non vanno usati.** Nel feed dichiariamo marca «Veleco». Google confronta il GTIN
con il registro GS1: troverebbe un codice intestato a Lunex Technology e una marca Veleco,
cioè la non corrispondenza fra identificativo e marca. È precisamente il motivo di rifiuto
che stiamo cercando di togliere di mezzo con il riesame in corso.

**Come si riconosce un GTIN vero di Veleco:** comincia per **`590`** (GS1 Polonia) e
precisamente per uno dei prefissi licenziati a Veleco. Dalla ricerca per nome sul registro
GS1 (Maurizio, 4/11/2026) ne sono emersi tre, tutti con sede in ul. Bernarda Ludwika
Hantkego 7, 42-202 Częstochowa, tutti GS1 Poland:

| Ragione sociale | Licenza GS1 | Lunghezza | Codici possibili | GLN |
|---|---|---|---|---|
| VELECO sp. z o.o. | `5905525308` | 10 cifre | 100 | 5904553994210 |
| VELECO sp. z o.o. | `59045539942` | 11 cifre | 10 | 5904553994210 |
| VELECO Jakub Marek | `59054136526` | 11 cifre | 10 | 5909000836716 |

«VELECO Jakub Marek» è la ditta individuale, stessa sede: probabilmente la forma originaria
dell'attività, con le licenze più vecchie rimaste intestate lì. Il prefisso più capiente è
`5905525308`, che da solo permette cento articoli: è il candidato più probabile per la gamma
di scooter.

La ricerca restituisce **7 voci** in tutto per «veleco»: quattro non sono state aperte, quindi
potrebbero esserci altri prefissi. Per il nostro scopo basta la regola del `590`.

**Il GLN non è un GTIN.** `5904553994210` (cifra di controllo corretta) identifica azienda e
sede, non l'articolo: serve in fatture, documenti di trasporto e scambi EDI. Nel campo GTIN
di Merchant Center non si può usare.

**Domanda per Valentina:** *«Sulla scatola del Faster c'è un'etichetta con un codice a barre
e 13 cifre sotto. Me le mandi, per il piombo gel e per il litio?»* Lo scooter di Valentina arriva dalla
Polonia, quindi l'etichetta dovrebbe portare un codice che comincia per `590`, e in
particolare per uno dei tre prefissi della tabella qui sopra. Se comincia per `5060463` è
l'etichetta dell'importatore inglese e non ci serve.

Resta poi da capire, se il codice arriva, se Veleco ne assegna uno diverso per le due
batterie: i nostri due prodotti a feed si distinguono per quello, e due prodotti con prezzi
diversi non possono portare lo stesso GTIN.


## Il GTIN si può lasciare vuoto (deciso il 4/11/2026)

**Sì, e non è quello che ci blocca.** I due prodotti sono «Non approvati» per l'immagine in
elaborazione e per «il sito o il negozio online deve essere migliorato»: nessuno dei due
avvisi parla di identificativi. Il GTIN non c'entra con il riesame in corso.

Google chiede il GTIN **solo se il produttore ne ha assegnato uno** e noi lo conosciamo.
Non conoscendolo, la scheda resta valida.

**Come va configurato, però, non è come avevo scritto prima.** `identifier_exists = no` è
per i prodotti che non hanno **né GTIN né MPN né marca**. Il nostro ha marca («Veleco») e un
MPN, quindi la configurazione giusta è:

- **GTIN**: vuoto
- **Marca**: `Veleco`
- **MPN**: `FASTER-PB` / `FASTER-LI`
- **`identifier_exists`**: *non impostarlo a «no»*

Mettere «no» avendo marca e MPN è dichiarare il falso a Google e può generare un avviso di
identificativo incoerente — l'opposto di quello che vogliamo adesso.

**Nota onesta sull'MPN**: `FASTER-PB` e `FASTER-LI` li abbiamo inventati noi, non sono codici
di Veleco (il manuale non riporta nessun codice articolo, solo il numero di serie, diverso per
ogni pezzo). Google non verifica gli MPN contro un registro esterno come fa con i GTIN, quindi
il rischio è basso ed è una pratica diffusa fra i rivenditori. Se Veleco dà un codice articolo
vero, si sostituisce.

**Cosa si perde senza GTIN**: il prodotto si aggancia peggio al catalogo di Google, quindi
niente pagina di prodotto condivisa, niente recensioni aggregate, confronto prezzi più debole
e in generale un po' meno visibilità. Per un concessionario che vende un modello di nicchia a
2.200 € la perdita è contenuta: non vale il rischio di un identificativo sbagliato.

**Conclusione operativa**: si va avanti senza GTIN. Se un giorno arriva il codice dall'etichetta
di Valentina, si aggiunge e si guadagna qualcosa. Non è una porta chiusa.


---

## Stato all'8/11/2026 (verifica e correzioni con Claude in Chrome)

**Verifica.** I due prodotti erano «Not approved» con due avvisi rossi: «Website or online
store needs improvement – Prevents from showing in Italy» (routing `GEWB` sulle schede
prodotto, `RDAX` sul problema di account, reference `644395007`) e «Personalized
advertising: personal hardships – Limits visibility in Italy». L'avviso «immagine in
elaborazione» **non c'è più** come problema; resta solo l'immagine aggiuntiva
`veleco-faster-showroom.jpg` con la scritta «In progress» su tutti e due, che si sblocca da
sé. Il foglio collegato («PRODUCTS SOURCE 2») legge senza errori.

**L'avviso sul sito viene da un controllo manuale** («Google found this issue through a
manual check»): lo valuta una persona che apre il sito dal vivo, quindi la data dell'ultima
scansione in Search Console non c'entra niente con il riesame. I tre requisiti che Google
elenca sono stati verificati uno per uno l'8/11: pagine di condizioni e dati aziendali ✔,
niente Lorem Ipsum ✔, **tutti i 31 link interni del sito rispondono 200** ✔. Mancava solo
una pagina di contatti: `/contatti/` dava 404. Creata e caricata l'8/11, con il link nel piè
di tutte le pagine.

**Correzioni fatte.**

1. **`identifier_exists` tolto dal foglio** (colonna L, intestazione compresa). Non c'era
   nessuna colonna `gtin`. Origine dati riletta («Update», ultimo aggiornamento 8/11
   01:01) e ricontrollata: la riga «identifier exists» non compare più nei dati grezzi di
   nessuno dei due prodotti, marca «Veleco» e MPN FASTER-PB / FASTER-LI sono ancora lì.
   Nota: dopo la rilettura il valore resta visibile per qualche minuto, l'elaborazione del
   prodotto è più lenta del fetch.
2. **Tempo di transito da 15-15 a 10-90 giorni lavorativi.** Il campo si chiama «Transit
   time (days)» (Min/Max) e «Shipped: Mon – Fri» conferma che sono giorni lavorativi; è
   obbligatorio, non si può lasciare vuoto. Il modulo obbliga anche a compilare «Timezone»
   in «Order cut off»: impostata Rome (GMT+01:00).
   **Il costo è passato da «Flat rate €0.00» a «Free shipping»**: l'editor rifiuta lo zero
   come tariffa fissa («Enter a number 0.01 or greater»), e «Free shipping» è anche la
   rappresentazione giusta di quello che dice il sito. Il cliente paga zero in tutti e due
   i casi, e combacia con `shippingRate` 0 EUR dei dati strutturati.
   ~~Da rivedere dopo il 31/12, quando la consegna compresa nel prezzo finisce.~~ **No: la consegna compresa non finisce** (deciso l'8/11/2026). A scadere sono solo i tre accessori, ora il **31/01/2027**.

**Il riesame** si chiede una volta sola dalla pagina del problema (routing `RDAX`, reference
`644395007`): vale per tutti e due i prodotti e può includere l'intero negozio, per questo
si chiede solo a sito finito.

**Non si tocca**: l'avviso «personal hardships» (limita gli annunci personalizzati e il
remarketing dinamico, che non usiamo; toglierlo vorrebbe dire levare «per anziani» dalla
descrizione) e l'immagine «In progress».

**Se il riesame va male una seconda volta**, il sospetto non è più una pagina mancante ma il
fatto che il sito non ha un carrello: si compra per telefono o WhatsApp, con pagamento via
link sicuro, bonifico o POS. In quel caso la domanda da porsi è se Google consideri il
negozio «online» a sufficienza.

### Fatto l'8/11/2026 (seduta con Claude in Chrome)

- **Spedizione salvata.** «[2748] Google Listings and Ads generated service - IT», Italia,
  **Delivery time 10-90 business days**, **Shipping cost: Free shipping**. Google conferma:
  «Your shipping information has been added to Merchant Center». Il passaggio a «Free
  shipping» è stato obbligato: l'editor rifiuta lo zero come tariffa fissa («Enter a number
  0.01 or greater»). ~~Da rivedere dopo il 31/12~~ — **no: «Free shipping» resta**. L'8/11
  Maurizio ha deciso che la consegna compresa nel prezzo non è una promozione a scadenza, è
  come lavoriamo; a scadere il 31/01/2027 sono solo i tre accessori in regalo.
- **Riesame chiesto**, una volta sola, l'8/11, dalla pagina «Setup and policy issues
  affecting all products» (routing `RDAX`, reference `644395007`), scegliendo **«I fixed the
  issue»** (l'altra voce è «I disagree with the issue») e spuntando «I confirm that I've
  fixed the issue». Risposta: «Review requested. You'll receive an email notification after
  it's completed» e «Review requested on Nov 8, 2026. It can take a few days to complete».
  Il pulsante è sparito. I due prodotti restano «Not approved» finché il riesame non si
  chiude: è normale. **Se non viene approvato c'è un periodo di attesa prima di poterne
  chiedere un altro**, quindi niente modifiche al volo nel frattempo.
- **Non toccati**: «personal hardships», l'immagine `veleco-faster-showroom.jpg` «In
  progress», e un avviso giallo **«No Google Ads account linked»** visto sulla stessa pagina.
  L'account Ads «Concessionario Veleco» esiste (aperto il 3/11, vuoto): collegarlo non serve
  alle schede gratuite, è una scelta da fare quando si parlerà di campagne.

### Letto dall'API l'1/12/2026

Da questa data la scheda si legge con `python3 -I report/strumenti/merchant.py`, che raggruppa
i problemi per codice e gravità. Due cose fatte una volta sola per arrivarci: il progetto Cloud
registrato con `POST accounts/v1/accounts/644395007/developerRegistration:registerGcp`, e il
ruolo **API developer** dato all'account di servizio dal pannello (Access and services →
Manage), perché Google vuole almeno un utente verificato che lo abbia.

**Nel feed non c'è un problema.** I due Faster hanno esattamente due avvisi:

| Codice | Gravità | Destinazioni colpite |
|---|---|---|
| `verification_required` | DISAPPROVED | tutte, **FREE_LISTINGS compreso** |
| `personal_hardships_policy_violation` | DISAPPROVED | solo DISPLAY_ADS, DEMAND_GEN_ADS, DEMAND_GEN_ADS_DISCOVER_SURFACE (NOT_IMPACTED su VIDEO_ADS) |

Quindi **l'unica cosa che tiene i prodotti fuori da Google è la verifica dei dati
dell'attività**. La policy sulla pubblicità personalizzata **non va inseguita**: non colpisce
né le schede gratuite né Shopping, Google la applica agli ausili per la mobilità perché
riguardano salute e disabilità, e l'unico modo di togliercela sarebbe nascondere a chi serve
lo scooter.

### Politica di reso: c'è, manca solo la finestra

Letta dall'API (`accounts/v1/accounts/644395007/onlineReturnPolicies`, id `9470088181`), e
combacia con l'art. 10 delle condizioni di vendita in ogni campo:

| Campo | Valore | Art. 10 dice |
|---|---|---|
| `countries` | IT | — |
| `returnMethods` | IN_STORE, BY_MAIL | «spedisci… oppure consegnalo a mano presso lo showroom» |
| `itemConditions` | NEW | «in condizioni pari al nuovo, con imballo originale integro» |
| `returnShippingFee` | CUSTOMER_PAYING_ACTUAL_FEE | «le spese di spedizione per la restituzione sono a tuo carico» |
| `processRefundDays` | 15 | «il rimborso avviene entro 15 giorni dal ricevimento del reso» |
| `returnPolicyUri` | `/condizioni-vendita/` | (si potrebbe puntare a `#recesso`) |
| **`policy`** | **vuoto** | **«entro 14 giorni solari dalla data di ricevimento»** |

Il campo vuoto è il motivo per cui *Return window* risulta **Incomplete**. Il valore da
mettere, confermato da Maurizio l'1/12/2026, è **14 giorni dalla consegna** (il recesso di
legge per i consumatori).

**Non si può fare dall'API**: la Merchant API v1 ha solo lettura, creazione e cancellazione
delle politiche di reso, non l'aggiornamento (`PATCH` risponde 404), e v1beta non è
raggiungibile. Creare una seconda politica per l'Italia per aggirare il limite non si fa: è una
condizione contrattuale sul conto di un cliente. Si fa dal pannello: menù **Shipping and
returns** (oppure il pulsante **Fix** accanto a *Return window* nella Store quality), e si
imposta la finestra di reso a **14 giorni dalla consegna**.

*Shipping cost* resta **Incomplete** e non è ancora stato aperto: da guardare col pulsante
**Fix** accanto alla voce.

## I due fix rimasti (1/12/2026)

Aperto il flusso **Verify now** dal pannello. Maurizio ha verificato cosa chiede Google:
**solo l'identificazione con un video girato dentro l'attività**. Nessun documento,
nessun altro campo. Tutto il resto del conto risulta a posto.

Finché quel video non è fatto e accettato, `verification_required` tiene i due Faster
fuori da **tutte** le destinazioni, schede gratuite comprese.

Secondo fix, minore: **nessun account Google Ads collegato**.
- Dall'API non si fa: `accounts/v1/accounts/644395007/services` elenca i servizi
  esistenti ma non c'è un metodo per crearne uno verso Google Ads.
- Dal pannello: Settings → Linked accounts → Google Ads → numero cliente (10 cifre),
  poi approvazione dentro Google Ads (Strumenti → Account collegati → Merchant Center).
- **Rimandato da Maurizio l'1/12/2026**: non serve finché non si fa pubblicità.

### Collegamento WooCommerce, residuo del vecchio sito

Leggendo i servizi del conto è saltato fuori un collegamento che non risultava da nessuna parte:

| campo | valore |
|---|---|
| provider | WooCommerce (`providers/260367925`) |
| id esterno | `8037315479` |
| tipo | `accountAggregation` |
| handshake | ESTABLISHED, stabilito da `OTHER_PARTY` |
| mutabilità | **IMMUTABLE** |

È un residuo del vecchio sito WordPress con il negozio. Dall'API non si può togliere.
Potrebbe essere il motivo per cui Google conosce ancora i vecchi indirizzi `/shop/...`
che oggi danno 404. Non blocca niente: si toglie solo scrivendo all'assistenza Google.

### Reso a 14 giorni: non risulta salvato

Il salvataggio fatto nel pannello (Window 14 days + Policy url con `#recesso`) non è
arrivato all'API: a ore di distanza `onlineReturnPolicies` legge ancora `policy: {}` e
`returnPolicyUri` senza l'ancora. Da ricontrollare in
`/mc/returnpolicies/adsorganic/standard/edit?a=644395007&policyId=9470088181`,
scorrendo tutto il modulo prima di salvare: è probabile che il Save sia stato rifiutato
da un campo obbligatorio più in basso.

Da qui non si scrive: la Merchant API v1 non ha il `PATCH` sulle politiche di reso
(404 con e senza `updateMask`) e v1beta non esiste.
