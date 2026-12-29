# HANDOFF – concessionariovelecoitalia

Passaggi di consegne del progetto, dal più recente. Li scrive Claude con la skill handoff (a mano scrivendo "handoff", o in automatico oltre i 300.000 token).

## 29/12/2026, ore 19:55 (28) – Recensioni online, stato dei post, YouTube da collegare

**Obiettivo**
Recensioni Google sul sito per farsi indicizzare meglio; poi il punto sui post e il collegamento di YouTube a Metricool.

**Contesto**
Maurizio ha chiesto la verifica delle recensioni, poi di metterle sul sito. Search Console: una sola ricerca con
«recensioni», una impressione, quindi nessuna pagina dedicata.

**Decisioni prese (da Maurizio)**
- Il report per Valentina sulle risposte AI non serve.
- Sì al caricamento delle 13 pagine GEO rimaste e alla richiesta di rilettura per home e 5 regionali.
- YouTube va collegato a Metricool.

**Stato attuale**
- Online: 10 recensioni in home, 4 per ogni regionale, pagine GEO, `llms.txt`, sitemap. File uguali al repo.
- Rilettura chiesta a Google per 6 pagine, registrata in `agente-indicizzazione/`.
- Metricool (brand 7853509): 49 post pubblicati dal 5/11 al 29/12, restano i 2 del 31/12, gennaio vuoto.
- YouTube **collegato** da Maurizio la sera del 29/12, verificato: canale `@velecoitalia`.

**Materiali**
`recensioni/google-2026-12-29.md`, `seo/calendario-gennaio-2027.md`, `seo/fine-promo-31-dicembre.md`,
`seo/youtube.md`, reel in `bozze/video/`. Collegamenti: https://app.metricool.com/brands/connections?blogId=7853509

**Punti aperti**
- Ritmo di gennaio: Claude ha proposto 3 post a settimana su Google e 1 su Instagram, meglio video. Non approvato.
- `/promo/` dopo il 31/12: Claude consiglia il 301 verso Prezzi. Non deciso.
- 14 domande FAQ marcate diversamente dal testo a video: scelta di Maurizio.
- Merchant Center: il 29/12 lo stato non è stato ricontrollato; negli appunti manca il video in showroom.

**Prossimi passi**
1. ~~Collegare YouTube a Metricool~~: fatto e verificato.
2. ~~Short e reel di gennaio~~: programmati il 5, 12, 19 e 26 alle 12:00. Il 5/1 dopo le 12 controllare che siano usciti.
3. Fine promo fra il 31/12 e l'1/1.
4. Immagini e inserimento dei post di gennaio (primo il 5/1), dopo il sì sul ritmo.

## 21/12/2026, sera (27) – Agente di indicizzazione: un'attività sola, lunedì e giovedì

**Decisione di Maurizio**: nella revisione di tutte le automazioni, il controllo giornaliero diventa
due volte a settimana («va bene il cambio, va bene da lunedì al venerdì se tanto guarda qualche giorno
indietro»; i dati: 19 giri su 21 «tutto a posto» dall'1 al 21/12).

**Stato: fatto**
- `trig_015hPztDEhEkyZ1XkyGSGMXD` rinominata «Veleco: indicizzazione (lunedì e giovedì)», 7:00 lun e gio,
  connettori solo Gmail e Hostinger, testo nuovo = `agente-indicizzazione/prompt-attivita.md`.
- `trig_019Uezqws1JGS5zwAm1oqM1F` (settimanale) **spenta**: da cancellare dall'app (l'API non cancella).
- LEGGIMI e CLAUDE.md aggiornati. Prima prova: giovedì 24/12 alle 7:00, controllare l'email.

## 07/12/2026, notte (26) – Immagini: misure, i quattro colori, sitemap immagini

**Obiettivo**

Eseguire i tre interventi che Maurizio aveva approvato dopo il censimento delle immagini, e
caricarli.

**Decisioni dell'utente**

- «**fai il punto 1**»: gli attributi `width`/`height` sulle 35 immagini delle cinque pagine
  regionali.
- «**anche le immagini dei colori del faster le puoi mettere, dove parliamo del faster**»: via
  libera al blocco «I quattro colori» sulla pagina Prezzi.
- «**e aggiorniamo anche la sitemap**»: sitemap immagini.
- «**Crea le immagini che servono e poi aggiorna. Ho connesso anche Hostinger.**», con allegata
  la **foto del Faster rosso nel verso giusto** (guarda a destra, come blu, nero e antracite:
  quella vecchia era specchiata).

**Stato: fatto nel repo**

1. **Misure sulle regionali** – 35 immagini, 7 per pagina, `width`/`height` reali dopo l'`alt`.
   Verificato con Playwright: nessuna deformazione. Si è scoperto che il difetto era meno grave
   di come l'avevo presentato: `.f-media` ha già `aspect-ratio:4/3`, quindi solo le 5 hero
   facevano saltare il layout, non 35.
2. **Blocco «I quattro colori»** sulla pagina Prezzi, dopo la scheda tecnica. Testo: «Il Faster
   esiste in rosso, blu, nero e antracite. La meccanica è la stessa: cambia solo la carrozzeria.
   Dicci quale ti interessa quando ci chiami.» Nessuna promessa su disponibilità o tempi.
3. **Sitemap immagini** – namespace `sitemap-image/1.1` e **75 tag `image:image` su 11 URL**.
   Loghi esclusi. `lastmod` a `2026-12-07` sulle 6 pagine toccate.
4. **Foto rossa nuova** – da PNG 788×678 a `assets/veleco-faster-rosso.webp` **550×481, 30.180
   byte**, ritagliando il bianco in eccesso perché il soggetto riempisse il **96%** come nelle
   altre tre; attributi in pagina aggiornati da `450 450` a `550 481`. Verificato a schermo:
   quattro scooter della stessa dimensione, tutti rivolti nello stesso verso.

**Lezioni tecniche**

- `convert -quality` **non arriva al delegato webp** su questa macchina: quattro qualità diverse
  davano tutte 22.626 byte. `cwebp` non è installato. Si usa **Pillow**
  (`r.save(f, 'WEBP', quality=82, method=6)`), che risponde: 82 → 27,5 KB, 86 → 31 KB, 90 → 38 KB.
- Gli attributi `width`/`height` **fissano l'altezza e annullano `aspect-ratio`** se nel CSS manca
  `height:auto`. Le foto colore venivano 260×450, 260×489, 260×550, 260×499.
- Gli screenshot con `file://` non caricano `/assets/...`: serve `python3 -m http.server 8777`
  dentro `public_html`. E va cliccato «Accetta» sul banner, che altrimenti copre il fondo.

**Punti aperti**

- L'indirizzo di Via Oberdan: rinviato, si decide con Valentina (27 pagine, 72 punti, 5 forme).
- Verifica Merchant Center: il video in showroom resta l'unica cosa che tiene i due Faster fuori
  da Google. Ma entrare significa stare nella stessa fila di Galox a 1.840 €.
- La FAQ della pagina Prezzi nomina **solo Amazon**: contro Galox (officina, garanzia, 108
  recensioni a 5,0) quella risposta non copre.
- Difetti del censimento non toccati: foto Valentina 359 KB (ed è l'immagine che si posiziona
  meglio), `video-anteprima.jpg` 258 KB, e **14 pagine su 26 senza nessuna immagine propria**.
- Bozza Ads da ripulire in `seo/report-settembre-2026-e-annunci-ads.md`.
- `/guida/` da togliere dalla coda delle richieste di indicizzazione.

**Prossimi passi**

1. Caricare su Hostinger: `assets/veleco-faster-rosso.webp` **prima**, poi `sitemap.xml`,
   `scooter-elettrico-anziani-prezzi/index.html` e le 5 regionali. Verificare online = locale dopo.
2. Unire il ramo in `main` subito dopo il caricamento.


## 06/12/2026, notte (25) – Le schermate: tre correzioni mie, e un concorrente che avevamo già scritto

**Obiettivo**

Guardare, schermata per schermata, cosa c'è davvero nelle ricerche dove non prendiamo clic.
Maurizio ha mandato cinque immagini; sono fatti osservati, non misure.

**Decisioni dell'utente, dalla parte precedente**

- «**1 SCRIVILO**»: il paragrafo di risposta in apertura dell'articolo normativa. Fatto, online,
  commit `a1266f4`.
- «**2 DIREI DI NO**»: su «scooter per anziani senza patente» non si fa niente. Quella schermata
  è fatta di prodotti e lì non si entra scrivendo meglio.

**Le tre cose che avevo detto male**

1. **Avevo affermato che su «scooter per anziani senza patente» non comparivamo.** Falso:
   `concessionariovelecoitalia.it` è in **fondo alla prima pagina**, con uno snippet buono («Il
   Veleco Faster, quattro ruote senza patente · Autonomia 45-60 km · Portata 160 kg · 12 km/h»).
   Ci siamo anche su «scooter elettrico senza patente e assicurazione», ultimo risultato della
   prima pagina (coerente con la posizione media 16,4).
2. **Il Faster a 1.889 € l'avevo attribuito a eBay IT.** In questa schermata la fonte è
   **Amazon.it**. Il carosello sponsorizzato ruota: la fonte di quella scheda non è un dato fermo.
3. **GaloxScooter a 1.840 € l'ho presentato come scoperta nuova. Non lo è**: era già scritto nei
   nostri appunti del 5 dicembre, `seo/ricerche-concorrenti/chat-claude.md`, con anche il **Faster
   con tetto a 2.180 €**. Non l'ho riletto quando ho consigliato il video di verifica Merchant.

**Quello che le schermate aggiungono su Galox, e che non avevamo**

galoxscooter.com (Galox Group, Lentate sul Seveso, MB) sulle nostre stesse ricerche:
- **compra annunci Google** («Scooter Anziani Senza Patente – Scopri La Gamma a 4 Ruote», con
  cinque sitelink di categoria);
- ha una **scheda Google locale** con pulsanti Sito web / Indicazioni / Chiamaci e **108
  recensioni a 5,0** (noi: 8 a 5,0);
- esce anche in **organico normale** sulla ricerca dove usciamo noi, col prezzo in snippet.

Dagli appunti del 5/12, non verificato stanotte: carrello, officina in Brianza, ritiro e
riconsegna in tutta Italia, garanzia, e «**è il negozio che spiega meglio il quadro normativo**»
(cita artt. 46 e 190). Nessuna persona dell'azienda nominata.

**Perché conta**

1.840 € contro 2.200 € sono **360 €**, più del nostro margine minimo (300–500 €). E contro Galox
l'argomento «da noi c'è l'assistenza» è più debole che contro Amazon: loro hanno officina,
garanzia e 108 recensioni. La **FAQ della pagina Prezzi nomina solo Amazon** («circa 1.880 €»):
contro un rivenditore italiano strutturato quella risposta non copre.

**Non verificato alla fonte**: galoxscooter.com risponde **202 con corpo vuoto** alla lettura
automatica (come easyscootergenova.it; ebay.it 403, veleco.it e shop.veleco.eu 403). I prezzi
stanotte vengono dagli snippet di Google, non dalle pagine.

**Correzione alla correzione (Maurizio, subito dopo)**

Le posizioni medie **escludono la prima pagina**: 16,4 e 31,2 sono seconda pagina e oltre. Il
«fondo della prima pagina» che avevo letto nelle schermate era **seconda pagina**: le immagini
scorrono di continuo e non mostrano dove finisce la prima. Quindi l'affermazione di partenza
(«non siamo in prima pagina») era giusta, e l'ho corretta con una sbagliata. Un solo risultato
nostro è in prima pagina su queste ricerche: l'articolo normativa, posizione 8,8.

**Le immagini: ci siamo, e si misura** (letto da Search Console, `type: "image"`, 21/7–5/12)

| tipo di ricerca | impressioni | clic | CTR | posizione |
|---|---|---|---|---|
| web | 14.711 | 430 | 2,92% | 8,5 |
| **immagini** | **515** | **6** | 1,17% | **32,0** |
| video | 0 | 0 | – | – |

Pagine: `/` 129 impr (1 clic, pos 24,8); `/scooter-elettrico-senza-patente-anziani/` 111 impr
(**0 clic**, pos 44,5); `/modelli-veleco/` 62 (0, pos 39,7); **`/chi-siamo/` 55 impr, 3 clic, pos
12,1** — metà dei clic da immagini del sito, e la sola pagina con immagini in alto; poi le
regionali (Campania 49, Piemonte 33, Lombardia 31).

Il fatto che conta: **le foto delle persone si posizionano, quelle del prodotto no.** `/chi-siamo/`
sta a 12,1 e porta clic; le pagine di prodotto stanno fra 37 e 48 e portano zero. «veleco
assistenza» per immagini è in **posizione 3,0**.

Su «scooter per anziani senza patente» le nostre immagini sono a **posizione 58,3** con 3
impressioni: l'immagine in alto nel blocco della schermata **probabilmente non è nostra**, anche
se il titolo tronco combacia col nostro `<title>` e l'alt nostro comincia con «Veleco Faster».
Non verificabile da una schermata.

**Punti aperti**

- Cosa fare del confronto di prezzo: è una decisione commerciale, non SEO. Non proposta.
- Il video di verifica Merchant resta l'unica cosa che tiene i Faster fuori da Google, ma entrare
  significa stare nella stessa fila di Galox a 1.840 €.
- Tutto il resto dei punti aperti è nelle sezioni precedenti.

## 06/12/2026, notte fonda (24) – Agevolazioni caricate; la concorrenza interna sul Codice della Strada

**Obiettivo**

Due cose: chiudere la riscrittura delle frasi su IVA 4% e detrazione (fatto e online), e la
«mossa» sulla concorrenza interna, cioè dire a Google quale nostra pagina risponde alla domanda
sul Codice della Strada.

**Decisioni dell'utente**

- «**Vai con tutto**»: applicare e caricare tutti i punti del blocco A.
- **Blocco B: no.** «Di ASL non ne parliamo, neanche dell'incapienza.»
- **Blocco C: no.** I riferimenti che cambiano il 1° gennaio 2027 restano come sono.
- **Blocco D: no.** «Valentina verifica i documenti e li fa vedere al commercialista, quindi è
  certa.» Niente clausola di tutela.
- **Privacy: non è un problema.** Valentina fa firmare un'informativa sua quando ritira i
  documenti, diversa da quella del sito.
- **L'indirizzo si rinvia**: lo showroom si sta spostando, si decide insieme a Valentina.
- «**Ok, fai la mossa**» sulla concorrenza interna.

**Stato attuale – fatto e online**

**35 righe su 13 pagine** riscritte prendendo i dati solo dalla guida AdE di febbraio 2026,
caricate via API Hostinger e verificate identiche online. Commit `c001589` (il cui messaggio dice
«ventisei punti»: il conteggio giusto è trentacinque, detto a Maurizio), più il PDF della guida
nel repo e la regola in CLAUDE.md. Tutto unito in `main`.

Via dal sito: «uno di questi» documenti, la certificazione ASL, «a fattura emessa resta al 22%»,
la Legge 104 come condizione dell'aliquota, l'obbligo di pagamento tracciabile, il numero della
Tabella A. Dentro: il **tipo di disabilità A** (niente gravità dell'art. 3 comma 3, niente
accompagnamento), la **detrazione integrale** senza franchigia, il verbale di altre commissioni
pubbliche, il limite di 2.840,51 €, e il familiare a carico spostato sotto la **detrazione**
(per l'IVA la guida lo dà «limitatamente alle agevolazioni auto»).

**La misura della concorrenza interna, chiarita**

Avevo riferito «217 impressioni». Il numero è giusto ma è un altro conteggio, e va detto per
esteso. Su «scooter elettrico per anziani codice della strada», dal 21/7 al 5/12:

| conteggio | valore |
|---|---|
| ricerche (dimensione query) | **132**, 0 clic, posizione media 34,0 |
| impressioni di pagina (dimensione page), somma | **217** |
| differenza | **85 ricerche su 132 (64%) mostrano più di una nostra pagina** |

Le cinque pagine: `/guida-scooter-elettrico-anziani/` 65 impr **pos 60,9**;
`/guida/scooter-elettrico-anziani-normativa/` 58 impr **pos 8,8**;
`/scooter-elettrico-senza-patente-anziani/` 48 impr pos 64,6;
`/guida/scooter-per-disabili-chi-puo-guidarlo/` 35 impr pos 36,3; `/guida/` 11 impr pos 78,9.

**Il dato che conta più della cannibalizzazione**: l'articolo normativa è in **prima pagina**
(posizione 8,8) su 58 impressioni e fa **zero clic**. Quello non è un problema di quale pagina
Google sceglie: è titolo, descrizione o SERP occupata. Da guardare prima di toccare altro.

**La mossa, applicata**

Tre link interni che indicano l'articolo normativa come la pagina della domanda:

1. `scooter-elettrico-senza-patente-anziani` – rimando dopo la tabella «Dove si può guidare»
   (prima non linkava l'articolo **da nessuna parte**).
2. `guida-scooter-elettrico-anziani` – rimando dopo la tabella «Dove si può andare» (prima un
   solo link, nell'elenco finale degli articoli).
3. `guida/scooter-per-disabili-chi-puo-guidarlo` – ancora rafforzata: da «Le regole complete le
   trovi qui» a «Qui trovi tutte le regole del Codice della Strada che lo riguardano».

Testo del rimando: «Queste sono le regole in breve. Per esteso, caso per caso: *scooter elettrico
per anziani, normativa e Codice della Strada*». Verificati: tag chiusi, paragrafo portato fuori
dal contenitore con scorrimento orizzontale nella guida grande, resa fotografata su tutt'e due.

**Portata realistica, da non gonfiare**: tre link interni sono un segnale, non una leva. Non
ribaltano una classifica, e su questo sito un effetto del genere non sarebbe nemmeno misurabile.

**Materiali**

- `/home/user/concessionariovelecoitalia/seo/guida-agenzia-entrate-disabilita-feb-2026.pdf` – **la
  fonte unica** per IVA e detrazione
- `/home/user/concessionariovelecoitalia/seo/ricerca-agevolazioni-dicembre-2026.md` – seconda
  mano, non si cita
- `/home/user/concessionariovelecoitalia/seo/query-search-console-dicembre-2026.tsv` – 433 ricerche
- `/tmp/claude-0/s/875311393773/scratchpad/guida/verifica.py` – i due conteggi a confronto
- `/tmp/claude-0/s/875311393773/scratchpad/carica.sh` – caricamento TUS di un file

**Punti aperti**

- **Zero clic in posizione 8,8** sull'articolo normativa: da capire (titolo? descrizione? AI
  Overview?). È il punto più promettente che abbia visto oggi.
- L'**indirizzo di Via Oberdan**: 27 pagine, 72 punti, 5 forme diverse. Rinviato.
- Tre FAQ della home formulate diversamente fra dati strutturati e testo visibile: disordine, non
  rischio. Da sistemare quando si tocca la home per altro.
- Dalle parti precedenti: le 16 ricerche in incognito (`seo/serp-da-controllare-dicembre-2026.md`);
  l'integrazione degli 11 blocchi; la bozza Ads da ripulire
  (`seo/report-settembre-2026-e-annunci-ads.md`: Milano come se fosse una sede, 8 recensioni e non
  7, consegna compresa); `/guida/` da togliere dalla coda delle richieste di indicizzazione.

**Prossimi passi**

1. Guardare perché l'articolo normativa non prende clic dalla prima pagina.
2. Il resto dei punti aperti, se Maurizio lo chiede.

## 06/12/2026, notte fonda (23) – La guida dell'Agenzia delle Entrate, edizione febbraio 2026

**Obiettivo**

Rifare le frasi del sito che parlano di IVA al 4% e detrazione del 19%, prendendo i dati **solo**
dalla guida ufficiale dell'Agenzia delle Entrate.

**Decisione dell'utente**

«**I dati prendiamoli solo da qui.**» La ricerca normativa fatta col prompt
(`seo/ricerca-agevolazioni-dicembre-2026.md`) resta materiale di seconda mano: si usa per sapere
*dove guardare*, non come fonte. Poi Maurizio ha consegnato l'**edizione febbraio 2026** della
guida, che sostituisce quella del 2023 su cui avevo appena rifatto i testi.

**Stato attuale**

Lette dell'edizione 2026 le pagine 1-3 e 26-34 (spese sanitarie, mezzi di ausilio, IVA ridotta).
Restano da leggere il **quadro riassuntivo e le note, pagine 39-44**: sono quelle che dicono quale
tipo di disabilità serve e quali documenti, cioè la sostanza dei 15 testi del blocco A.

Cosa conferma l'edizione 2026, rispetto a quanto avevo detto sulla base del 2023:

- **La detrazione del 19% sullo scooter è integrale**, senza la franchigia di 129,11 € (p. 27:
  «Nel caso in cui il dispositivo medico rientri tra i mezzi necessari all'accompagnamento, alla
  deambulazione, alla locomozione e al sollevamento delle persone con disabilità ... il diritto
  alla detrazione del 19% può essere fatto valere sull'intero importo»).
- **Niente obbligo di pagamento tracciabile** per i dispositivi medici (p. 29, riquadro). La FAQ
  della home che lo chiede è sbagliata: è il quindicesimo punto del blocco A.
- **Non serve la disabilità grave**: risoluzione 79/E del 2016, «la grave e permanente invalidità
  o menomazione non implica necessariamente la condizione di necessità di sostegno intensivo
  indicata nell'art. 3, comma 3, della legge n. 104/1992» (p. 30).
- **Persona con disabilità** = chi ha l'attestazione della Commissione dell'art. 4 della L. 104,
  **ma anche** chi ha la certificazione di altre Commissioni mediche pubbliche (invalidità civile,
  di lavoro, di guerra). Il possesso si può **autocertificare** (p. 29).
- La detrazione spetta anche al familiare **solo se** la persona con disabilità è fiscalmente a
  suo carico, e spetta **per intero a prescindere dal reddito** (art. 15, comma 3-quater, Tuir).
- Aliquota IVA 4% per «poltrone e veicoli simili, per inabili e persone con disabilità non
  deambulanti, **anche con motore o altro meccanismo di propulsione**» (p. 32). È la voce dello
  scooter.
- **Attenzione**: la documentazione descritta a p. 33 (certificato di invalidità funzionale
  permanente dell'ASL o della Commissione medica integrata, più il medico curante se il
  collegamento funzionale non risulta) sta nella sezione dei **sussidi tecnici e informatici**,
  non in quella dei mezzi di ausilio. Quindi non si può ancora dire che valga per lo scooter:
  serve il quadro riassuntivo.
- Novità dell'edizione 2026: recepisce il **D.Lgs. 62/2024**, che cambia la definizione di
  «persona con disabilità» nell'art. 3 della L. 104. Si applica nei territori in sperimentazione
  dal 1° gennaio 2025 e **sul resto del territorio dal 1° gennaio 2027**.

**Materiali**

- Guida AdE **febbraio 2026**, 50 pagine, la fonte da usare:
  `/root/.claude/uploads/0de1d8c0-92d2-53f2-a6ea-7f8e964baf14/8b235d37-Le_Agevolazioni_fiscali_per_le_persone_con_disabilita_102026.pdf`
  (da copiare nel repo come `seo/guida-agenzia-entrate-disabilita-feb-2026.pdf`)
- Guida AdE febbraio 2023, superata:
  `/root/.claude/uploads/0de1d8c0-92d2-53f2-a6ea-7f8e964baf14/a62c9731-Guida_alle_agevolazioni_fiscali_per_le_persone_con_disabilita_.pdf`
- `/home/user/concessionariovelecoitalia/seo/ricerca-agevolazioni-dicembre-2026.md` – la ricerca,
  verificata frase per frase ma **non fonte**
- `/home/user/concessionariovelecoitalia/seo/prompt-ricerca-agevolazioni.md`

**I quattro blocchi proposti** (niente è stato toccato sul sito)

- **A** – le frasi che espongono Valentina: «uno di questi» documenti, la «certificazione ASL»,
  «IVA al 4% **e Legge 104**», «ai sensi della Legge 104» nelle condizioni di vendita, chi-siamo
  che fa dipendere il 4% dalla classe del dispositivo, «a fattura emessa resta al 22%», e la FAQ
  sul pagamento tracciabile. 15 punti su 5 file.
- **B** – «l'invalidità conta per una cosa sola» (conta per tre); manca la via ASL (codice
  12.23.03.006); manca l'avviso sull'incapienza e sul limite di 2.840,51 € per il familiare a
  carico.
- **C** – il «n. 31» della Tabella A scritto come fatto certo; i riferimenti che cambiano il
  1° gennaio 2027.
- **D** – clausola di tutela nelle condizioni di vendita.

L'argomento che regge tutto: **se l'Agenzia contesta l'aliquota, la differenza la paga il
venditore** – 324,59 € su un Faster piombo, contro un margine di 300-500 €.

**Punti aperti**

- «A fattura emessa resta al 22%»: nessuna delle due edizioni la sostiene o la smentisce. Resta
  la scelta di toglierla senza metterci altro.
- Due righe di confine fra A e B: il «fiscalmente a carico» nella home e l'avviso
  sull'incapienza.
- La via ASL: dirla è onesto ma ci costa. Decide Maurizio.
- Il commit della ricerca (`958ec6c`) è sul ramo, **non ancora unito in `main`**.
- Restano dalle parti precedenti: le 16 ricerche in incognito, l'integrazione degli 11 blocchi,
  la bozza Ads da ripulire, `/guida/` da togliere dalla coda delle richieste di indicizzazione, e
  il **cambio di indirizzo in Via Oberdan** (27 pagine, 72 punti) da non mescolare con questo
  lavoro.

**Prossimi passi**

1. Leggere il quadro riassuntivo e le note (pagine 39-44) dell'edizione 2026.
2. Riverificare su quella fonte i 15 testi del blocco A e dire a Maurizio cosa cambia.
3. Copiare il PDF 2026 nel repo e unire in `main` il commit della ricerca.
4. Col via di Maurizio: applicare, verificare e caricare via API Hostinger.

## 05/12/2026, notte fonda (22) – Qual è l'argomento più cercato della guida grande

**Obiettivo**

Prima di spezzare `/guida-scooter-elettrico-anziani/`, misurare quale dei suoi argomenti ha
domanda vera. Non a naso: con Search Console, ricerca per ricerca.

**La misura**

La pagina, dal 21/7 al 5/12: **673 impressioni, 16 clic**. Google nomina solo il **44%** delle
impressioni (293 su 673), e nelle nominate la pagina ha **0 clic**: i suoi 16 clic vengono da
ricerche che Google non dice. Raggruppate per argomento:

| argomento | impressioni nominate | clic | posizione |
|---|---|---|---|
| **disabili e agevolazioni** | **113** | 0 | 55,1 |
| codice della strada | 69 | 0 | 60,9 |
| «scooter elettrico per anziani» generico | 58 | 0 | 60,2 |
| autonomia e batteria | 44 | 0 | 72,3 |
| modelli e marche | 9 | 0 | 2,2 |

Ricerca singola più grossa: **«agevolazioni scooter elettrico disabili»**, 62 impressioni,
posizione 49,9.

**La scoperta che conta più della risposta: ci facciamo concorrenza da soli**

Su «scooter elettrico per anziani codice della strada» (**217 impressioni**, la ricerca non di
marca più grossa del sito) Google presenta **cinque pagine nostre**: l'articolo normativa 58
impr **in posizione 8,8**, la guida grande 65 impr in 60,9, senza-patente 48 impr in 64,6,
chi-puo-guidarlo 35 impr in 36,3, `/guida/` 11 impr in 78,9. Stessa cosa sulle agevolazioni.

**Conclusione detta a Maurizio**: la guida grande **non va spezzata in nove** — quasi tutti i
suoi argomenti hanno già il loro articolo; il male è che compete con i propri figli. L'unico
argomento con domanda vera e **senza pagina propria sono le agevolazioni** (famiglia completa sul
sito: 4 ricerche nominate, 73 impressioni, 0 clic, posizione media 47).

**Decisione dell'utente**

«Dammi un prompt per la ricerca sulle agevolazioni.» Non l'articolo: prima la ricerca normativa.

**Stato attuale**

Scritto `seo/prompt-ricerca-agevolazioni.md`: il prompt da incollare in una sessione con la
ricerca sul web, sette domande (IVA 4%, detrazione 19%, ASL e nomenclatore, legge 104, contributi
regionali e INAIL, cosa non spetta, chi certifica cosa), fonti solo primarie (Normattiva, Agenzia
delle Entrate, Ministero della Salute, INPS, Gazzetta Ufficiale), e l'ordine di **verificare le
15 pagine nostre** che già parlano di agevolazioni e segnalarne gli errori. Niente è stato
scritto sul sito.

**Materiali**

- `/home/user/concessionariovelecoitalia/seo/prompt-ricerca-agevolazioni.md`
- `/tmp/claude-0/s/875311393773/scratchpad/guida/guida.py` – raggruppa per argomento le ricerche
  che atterrano sulla guida grande
- `/tmp/claude-0/s/875311393773/scratchpad/guida/chi.py` – per una ricerca, quali pagine nostre
  Google serve: è lo strumento che ha trovato la concorrenza interna

**Punti aperti**

- La concorrenza interna su «codice della strada»: cinque pagine, nessuna mossa decisa.
- Le agevolazioni sono materia fiscale: in `CLAUDE.md` alcune frasi sul tema sono già segnate
  «da confermare con Valentina» (la sezione sull'usato).
- `/guida/` è ancora nella coda delle richieste di indicizzazione ma risponde 301: riga da
  togliere da `stato/indicizzazione-chieste.json`, innocua.
- Restano: le 16 ricerche in incognito, l'integrazione degli 11 blocchi, la bozza Ads da ripulire.

**Prossimi passi**

1. Maurizio fa la ricerca con il prompt.
2. Con i risultati in mano: decidere se e dove fare la pagina sulle agevolazioni.
3. Poi la concorrenza interna sul «codice della strada».

## 05/12/2026, notte tarda (21) – «SPEDIZIONE GRATUITA»: il sito smette di contraddirsi

**Obiettivo**

Chiudere la parte A: a Google dichiariamo `shippingRate` 0 € e «Free shipping» su Merchant
Center, ma il sito in più punti diceva ancora che i costi di consegna si concordano all'ordine.

**Decisione presa**

Maurizio, in una parola: **«SPEDIZIONE GRATUITA»**. Poi «TUTTE» sui punti proposti, e «OK» al
caricamento. La consegna a domicilio in Italia continentale è compresa nel prezzo, non è una
promozione e non scade; a scadere il 31/12 sono solo i tre accessori.

**Quanti punti erano davvero**

Ne avevo contati **7**: erano **23**. La prima ricerca cercava «costi» a meno di 60 caratteri da
«consegna» sulla stessa riga, e le frasi delle regionali sono più lunghe. Corretti tutti:

| dove | punti | cosa diceva |
|---|---|---|
| home | 5 | «Tempi e costi si concordano al momento dell'ordine»; e in nessun punto diceva che è compresa |
| 5 regionali | 15 | «Tempi e costi esatti per la tua provincia…» (FAQ visibile + FAQPage) |
| rivenditori | 2 | «Per il resto d'Italia tempi e costi… al momento dell'ordine» |
| condizioni, art. 2 | 1 | «Concordiamo prezzo, pagamento, **tempi e costi** di consegna» |

Adesso si concordano i **tempi**, mai i costi. **Lasciate stare di proposito**: «Per Sicilia e
Sardegna tempi e costi precisi» (le isole si valutano caso per caso) e, nelle condizioni,
l'elenco di ciò che la conferma d'ordine deve contenere — art. 51 comma 7 del Codice del
Consumo, che li indica anche quando sono zero. L'art. 9 era già giusto dal 10/11.

**La trappola del 1° gennaio, disinnescata**

Due **commenti HTML** dicevano «la spedizione è gratuita perché la promozione corre fino al
31/12» (home) e «dal 1° gennaio va aggiornato `shippingRate`» (pagina Prezzi): chi avesse
lavorato qui a gennaio avrebbe rimesso un costo che non esiste. Riscritti. Corretta anche la
voce di `CLAUDE.md` che diceva «Free shipping da rivedere dopo il 31/12».

**Stato attuale: online e verificato**

10 file. Verifica preventiva: **10 identici** alla versione git di partenza. Caricati via TUS,
**10 POST 201 / PATCH 204**. Riscaricati: **10 identici byte per byte**. 66 blocchi JSON-LD, 0
rotti. Contate sulle pagine online, le volte che il sito dice che è compresa: home **5**, ogni
regionale **3**, rivenditori **2**, condizioni **2**. Le due «tempi e costi» rimaste sono quelle
volute. `lastmod` di rivenditori e condizioni portati a oggi. **`main` a `50112af`.**
Richiesta di indicizzazione per `/rivenditori-veleco-italia/` fatta da Maurizio e registrata: **9
pagine in coda**.

**Punti aperti**

- La **guida grande**: 672 impressioni in **posizione 32,2**, nove famiglie di domande su una
  pagina sola. È il buco più grande che i dati mostrano, e si cura spezzandola.
- Le 16 ricerche da guardare in incognito; l'integrazione degli 11 blocchi; la bozza Ads da
  ripulire; `/guida/` da togliere dalla coda delle richieste (è un 301 da ieri sera).

**Prossimi passi**

1. La guida grande, quando lo dice Maurizio.
2. Le 16 ricerche in incognito.

## 05/12/2026, notte tarda (20) – Il sito ha la pagina del Veleco Faster

**Obiettivo**

Chiudere il punto 3 della proposta: dare al sito una pagina che si presenti come **la pagina
del modello**. Prima nessuna lo faceva, e Google rispondeva alle ricerche di marca con la home.

**Contesto**

Ramo `claude/brave-hopper-6ji8rd`. Il punto 2 (rifare la cima di
`/guida/mobility-scooter-cosa-sono/`) è stato **archiviato**: i dati l'hanno smentito. Quella
pagina ha 445 impressioni nominate e **zero clic in assoluto**; la famiglia «mobility» ha 297
impressioni, 251 delle quali in prima pagina, e **zero clic** (4% di probabilità che sia caso),
perché sono quasi tutte storpiature inglesi di chi non cerca in italiano. Le tre ricerche
italiane vere («scooter per la mobilità», «scooter mobilità elettrico», «scooter per mobilità
ridotta») sono in **sesta pagina**, e «mobilità ridotta» non compare in nessuna delle 30 pagine
del sito. Maurizio ha accettato di saltarlo: le due frasi si aggiungeranno quando si tornerà
sulla guida per altri motivi.

**Decisioni prese**

1. **Riusare la pagina Prezzi** come pagina del Faster, anziché creare `/veleco-faster/`: una
   pagina nuova duplicherebbe i dati strutturati `Product` e andrebbe ridichiarata a Merchant
   Center, che ha appena superato il riesame.
2. **Via al caricamento** dei 25 file.

**La diagnosi, in una tabella**

| ricerca | impressioni | clic | posizione | pagina servita |
|---|---|---|---|---|
| veleco faster scooter | 170 | 1 | 9,5 | la home |
| scooter faster | 113 | 0 | 20,7 | **la pagina Lazio** |
| veleco faster | 77 | 0 | 10,8 | la home |
| scooter veleco faster | 29 | 0 | 11,4 | la home |
| faster scooter | 21 | 0 | 8,1 | la home |
| **famiglia Faster** | **442** | **2** | | CTR 0,45% |

Le ricerche di marca in tutto: 3.620 impressioni, 78 clic, **3.510 impressioni servite dalla
home**; 532 impressioni di marca con zero clic assoluto. `/modelli-veleco/` sta in seconda
pagina sulle ricerche di marca **perché la home occupa già il posto buono** sulla stessa query:
il punto 3, come l'avevo formulato, era impreciso.

**Stato attuale: online e verificato**

| | prima | adesso |
|---|---|---|
| title | Scooter elettrico anziani e disabili: prezzi e cosa include | **Veleco Faster: prezzi, scheda tecnica e consegna compresa** |
| description | Prezzi degli scooter elettrici… | **Veleco Faster: 2.200 € con piombo gel, 2.850 € con litio estraibile…** |
| H1 | come il title vecchio | Veleco Faster: prezzi, scheda tecnica e cosa comprende |
| breadcrumb | Home › Prezzi | Home › Veleco Faster |
| link nel piè (25 pagine) | «Prezzi degli scooter per anziani» | **«Veleco Faster: prezzi e scheda tecnica»** |

Il piè di pagina è forse la leva più importante: era il segnale interno più ripetuto del sito e
non nominava mai il modello. Aggiunte cinque righe alla tabella coi dati del manuale: motore
1000 W a 60 V, batteria 20 Ah, 12 km/h, 45-60 km, pendenza 17°.

**Non toccati**: prezzi, indirizzo, i due blocchi `Product`, le ancore `#piombo`/`#litio`, lo
stato `InStock`. Merchant Center non vede differenze.

Caricamento: verifica preventiva dei 25 file online contro `HEAD~1` → **25 identici** (il
«diverso» era `guida/index.html`, falso allarme: `/guida/` è in 301 e curl scaricava il corpo
del redirect; letto con l'API, 24.027 byte = git). Caricati via TUS, **25 POST 201 / PATCH
204**. Riscaricati: **24 identici byte per byte** più `guida/index.html` identico per dimensione
(24.033 byte). Pagina online **200**, titolo e descrizione nuovi, **4 blocchi JSON-LD validi**
con `sku`, `mpn`, `InStock` e peso 116/100 kg, `/guida/` ancora 301 e i cinque figli 200.
**`main` unito in fast-forward `aa00d17..eb7de07` e spinto.**

**Materiali**

- `public_html/scooter-elettrico-anziani-prezzi/index.html` — la pagina del Faster
- 24 altre `public_html/**/index.html` — solo il testo del link nel piè
- `/tmp/claude-0/s/875311393773/scratchpad/ctr/faster.py` — lo script che interroga Search
  Console per pagina e per query filtrata

**Punti aperti**

- **La pagina Prezzi va richiesta a mano in Search Console**: titolo e contenuto sono cambiati.
  Poi registrarla con `python3 -I agente-indicizzazione/chieste.py /scooter-elettrico-anziani-prezzi/`.
- Le due frasi italiane della guida «mobility», quando si tornerà su quella pagina.
- Dalle sessioni precedenti: le 16 ricerche in incognito; la parte A sulla consegna (home);
  l'integrazione degli 11 blocchi; la bozza Ads da ripulire.
- Avvertenza sul metodo: la vista Search Console per **ricerca** mostra solo il 41% delle
  impressioni; per i CTR si usa la vista per **pagina**. E un cambio di titolo su questo sito
  **non è misurabile**: i titoli si decidono per pertinenza.

**Prossimi passi**

1. Chiedere l'indicizzazione della pagina Prezzi e registrarla.
2. Quando lo dice Maurizio: la guida grande (672 impressioni in **posizione 32,2**, nove
   famiglie di domande su una pagina sola), le 16 ricerche in incognito, la parte A sulla
   consegna.

## 05/12/2026, notte (19) – Pubblicato, misurato, e trovato un doppione

**Obiettivo**

Quattro cose: mettere online la passata di titoli e descrizioni; dare a Maurizio il prompt per
le richieste di indicizzazione; **valutare il titolo della home del 29/10**, ora che la chiave
Google è leggibile; e capire quali pagine sono a un passo dal portare clic.

**Contesto**

Ramo `claude/brave-hopper-6ji8rd`, ambiente «clienti-siti». La variabile
`GOOGLE_SERVICE_ACCOUNT_JSON_B64` **adesso c'è** su questo ambiente: Search Console e GA4 si
leggono da qui.

**Decisioni prese**

1. **Via al caricamento**, con la regola detta da Maurizio: «I file su Hostinger sono gli
   ultimi… sono, diciamo, la linea guida». Quindi niente sovrascritture con versioni vecchie
   di git senza prima confrontare.
2. Via al prompt per Claude in Chrome, e poi via all'analisi delle pagine a portata.
3. **Via al punto 1 della proposta**: sciogliere il doppione della guida.

**Stato attuale: fatto**

- **15 file online**, verificati tre volte: scaricati prima e confrontati con `28b0c0c`
  (tutti e 15 identici, nessun lavoro più recente da sovrascrivere), caricati con l'API
  Hostinger (POST 201 / PATCH 204), riscaricati e confrontati byte per byte (**15 identici,
  0 diversi**). `main` aggiornato in fast-forward a `cc6d475`.
- **Tre richieste di indicizzazione** fatte da Maurizio in Search Console, tutte accettate:
  `/guida/`, `/scooter-elettrico-anziani-prezzi/`, `/scooter-elettrico-senza-patente-anziani/`.
  Registrate con `chieste.py` (8 in coda) e in `agente-indicizzazione/richieste-a-mano.md`.
- **`origin/main` è a `cd82909`**: tutto quello che è online è anche su main. L'unico commit del
  ramo che non è su main è il 301 della guida, e giustamente: non è ancora stato caricato.

**Il verdetto sul titolo della home: il test non è vincibile**

| | clic | impressioni | CTR | posizione |
|---|---|---|---|---|
| Home, prima (24/9–28/10) | 46 | 2.275 | 2,02% | 6,3 |
| Home, dopo (29/10–2/12) | 26 | 1.769 | **1,47%** | 5,9 |
| Resto del sito, prima | 66 | 1.636 | 4,03% | 12,7 |
| Resto del sito, dopo | 99 | 5.761 | **1,72%** | 12,7 |

Il calo della home **non è concludente**: z = −1,32, cioè 19% di probabilità che sia caso. E il
controllo smonta l'ipotesi: il resto del sito, dove nessun titolo era cambiato, ha perso il
quadruplo (−2,32 punti, z = −5,6) per **diluizione** — impressioni +252% su posizioni 12,7,
dove nessuno clicca. I clic totali del sito sono **saliti** da 112 a 125.
Per rilevare mezzo punto di CTR sulla home servirebbero 12.300 impressioni per periodo: **otto
mesi**. Conseguenza scritta in `CLAUDE.md`: **la regola «un test alla volta» non vale per i
titoli**, che si decidono per pertinenza. Resta misurabile quello che supera il rumore: clic e
impressioni per pagina, e la comparsa su una famiglia di ricerche nuova.
Numeri e metodo in `seo/titolo-home-29-ottobre-verdetto.md`.

**L'errore trovato: ci sono due guide**

| | parole | link entranti | impressioni | posizione |
|---|---|---|---|---|
| `/guida-scooter-elettrico-anziani/` | 4.764 | **25** | 441 | **36,1** |
| `/guida/` | 1.301 | **0** | poche | — |

Stamattina ho riscritto il titolo di `/guida/` credendo fosse la guida, e su quella ho speso una
delle tre richieste di indicizzazione: i due titoli sono diventati quasi gemelli. Mappando i
link si è visto che `/guida/` è un **doppione funzionale** — linka gli stessi cinque articoli
che la guida grande già linka, e non riceve un solo link.

**Stato attuale: pronto in locale, NON caricato**

Commit **`6684bda`** (ramo, spinto): 301 da `^guida/?$` in `.htaccess` (il `$` esclude i figli
`/guida/<articolo>/`) e via la voce di `/guida/` dalla sitemap. Il `.htaccess` online è già
stato verificato identico a git (2.101 byte entrambi, blocchi ERRORPAGEID intatti), quindi
sovrascriverlo è sicuro. **Serve il via per caricare.**

**Le altre pagine, dove sono i clic (29/10–2/12, 125 clic / 7.530 impressioni)**

- `/guida/scooter-per-disabili-chi-puo-guidarlo/` **18 clic, 900 impr, 2,00%, pos 7,1** — il
  secondo incassatore del sito: il terreno delle domande funziona.
- `/guida/mobility-scooter-cosa-sono/` **1 clic, 579 impr, pos 15,8** — il buco più grande; su
  «mobility scooter» siamo pos 9,1 con 176 impressioni e **zero clic**.
- `/modelli-veleco/` 6 clic, 651 impr, 0,92%, pos 11,7 — seconda pagina sulle ricerche di marca.
- `/guida-scooter-elettrico-anziani/` 9 clic, 441 impr, **pos 36,1** — nove famiglie di domande
  addosso a una pagina sola.

**Materiali**

- `seo/titolo-home-29-ottobre-verdetto.md` — la misura e perché non è ripetibile
- `agente-indicizzazione/prompt-chrome-2026-12-05.md` — il prompt consegnato
- `agente-indicizzazione/richieste-a-mano.md` — sezione «5 dicembre 2026»
- `CLAUDE.md` — paragrafo «Un cambio di titolo su questo sito non è misurabile»

**Punti aperti**

- **Il 301 della guida non è online**: serve il via. Dopo il caricamento, verificare con curl
  che `/guida/` dia **301** e che tutti e 5 i figli diano ancora **200**; se si rompe, rimettere
  il `.htaccess` da git. Poi unire il ramo in `main`.
- Avvertenza sul metodo: la vista Search Console per **ricerca** mostra solo il 41% delle
  impressioni e il 19% dei clic. Per i CTR si usa la vista per **pagina**, che è completa.
- Claude in Chrome **non è pilotabile da qui**: nessun canale verso l'estensione, e
  `list_computer_folders` è rifiutato (`repository_trust_required`, scelta permanente: non l'ho
  chiesta). Strada non provata: digitare con `System Events` invece che con JavaScript.
- Restano: le 16 ricerche in incognito, la parte A sulla consegna, l'integrazione degli 11
  blocchi, i punti della sezione 15.

**Prossimi passi**

1. Chiedere il via per caricare `.htaccess` e `sitemap.xml` (il 301 di `/guida/`), poi
   verificare 301 e 200 con curl e unire in `main`.
2. **Punto 2, già approvato**: rifare la cima di `/guida/mobility-scooter-cosa-sono/` perché chi
   cerca «mobility scooter» veda subito il Faster, il prezzo e il link ai modelli.
3. Punto 3: `/modelli-veleco/` e la guida grande da riportare in prima pagina.

## 05/12/2026, notte (18) – Il vocabolario dei concorrenti è entrato nei titoli

**Obiettivo**

Chiudere il punto 1 dell'ordine approvato nella sezione 17: titoli e descrizioni, una passata
sola, con le parole che usano davvero i concorrenti e i clienti. Prima però serviva saperle:
Maurizio ha fatto fare la ricerca a due strumenti (una chat di Claude e Claude in Chrome sul
Mac) e me ne ha passato i risultati.

**Contesto**

Ramo `claude/brave-hopper-6ji8rd`. **Niente è stato caricato sul server in tutta la sessione**,
e `main` è indietro rispetto al ramo (nessun caricamento, quindi nessuna urgenza).

**Decisioni prese**

1. **La questione dei prezzi è chiusa.** Maurizio: «Lasciamo stare questo ragionamento sui
   prezzi perché Amazon lo vende a 1880. E se il produttore lo propone a 1880 con IVA ridotta,
   non ci interessa.» La frase sulla pagina Prezzi resta come è.
2. **La normativa si lascia stare**, «ne parliamo dopo». Nessuna frase nuova sulla circolazione
   finché non si leggono le norme: le fonti in prima pagina si contraddicono (6, 12, 15 o
   25 km/h) e nessuna è istituzionale.
3. **EasyScooter**: tenere a mente, ne parliamo dopo.
4. **Via libera alla passata sui testi** («ok procedi»), compresa la scelta di toccare **l'H1
   della home e non il title**: l'H1 non si vede nei risultati di ricerca, quindi aggiunge
   pertinenza senza sporcare la valutazione del titolo del 29/10.

**Il vocabolario, in breve**

Sui 14 siti commerciali aperti da Genova, nei **titoli**: «per anziani **e disabili**» 8 volte
(noi in 2 titoli su 20), «**cabinato/con tettuccio**» 6 (noi dicevamo solo «coperto»),
«a 4 ruote» 6, «ausili» 5, «motorino» 2 nei titoli e 5 nei testi, «mobility scooter» 2,
«scooter per invalidi» e «quadriciclo» **zero**. Altri fatti: siamo **11°** su «scooter per
disabili» (non 37°, come avevo detto); il riquadro AI compare su **1 ricerca su 14** e cita
easyscootergenova.it, non noi; `easyscootergenova.it` esce su **5 ricerche su 14 coi nostri
prezzi**; «consegna già montato» non la scrive nessun altro venditore del Faster.

**Stato attuale**

Commit **`fc614bf`** sul ramo, spinto. 14 pagine più la sitemap:

- **11 title riscritti**, tutti sotto 60 caratteri, con og:title, twitter:title, `headline` e
  breadcrumb allineati nello stesso passaggio;
- **9 meta description** riscritte, tutte sotto 160 caratteri;
- **home**: cambiato solo l'H1 («Veleco Faster, lo scooter elettrico a 4 ruote per anziani e
  disabili»), title e description **non toccati**;
- **normativa**: paragrafo nuovo che riconosce «motorino per anziani» come nome d'uso senza
  adottarlo come categoria (il sito spiega giustamente che un motorino è un ciclomotore);
- **coperto**: frase nuova su «scooter con tettuccio» e sul perché «cabinato» non è giusto;
- **sitemap**: 14 `lastmod` al 2026-12-05.

Controllato dopo le modifiche: **45 blocchi di dati strutturati, nessuno rotto**, sitemap XML
valida, un solo H1 per pagina.

**Materiali**

- `seo/ricerche-concorrenti/chrome-google-it.md` (550 righe) — la ricerca più attendibile
- `seo/ricerche-concorrenti/chat-claude.md` (202 righe) — la seconda, concorda
- `seo/ricerche-concorrenti/lettura-5-dicembre-2026.md` — gli 11 punti con le decisioni
- `seo/prompt-ricerca-concorrenti-dicembre-2026.md` — il prompt usato, riusabile
- `seo/serp-da-controllare-dicembre-2026.md` — le 16 ricerche da guardare in incognito

**Punti aperti**

- **Il caricamento sul server non è stato chiesto né fatto**: l'«ok procedi» copriva le
  modifiche, non la pubblicazione. Va chiesto a parte.
- Le 16 ricerche in incognito: l'elenco è pronto, nessuno le ha ancora digitate.
- Il titolo della home del 29/10 **non è ancora stato valutato** (CTR prima/dopo): è la
  condizione per rimettere in discussione quel title.
- La parte A sulla consegna (home: `shippingRate: 0 €` nei dati strutturati e nove righe sotto
  «i costi si concordano»): il via non è ancora stato dato.
- `veleco.it` e `shop.veleco.eu` rispondono **403** a qualunque lettura automatica: servono
  occhi nel browser.
- Non ancora scritta l'integrazione approvata degli 11 blocchi (4 paragrafi in `CLAUDE.md`,
  `docs/strade-chiuse.md`, una riga su Liguria e una su Brevo).

**Prossimi passi**

1. Mostrare a Maurizio il riepilogo prima/dopo e **chiedere il via per il caricamento**.
2. Col suo via: caricare via API Hostinger (verificando prima che online e versione precedente
   in git coincidano, perché sul server non c'è copia di sicurezza) e **unire subito il ramo in
   `main`**.
3. Chiedere l'indicizzazione delle pagine modificate e registrarla con
   `python3 -I agente-indicizzazione/chieste.py /pagina/`.
4. Quando lo dice lui: le 16 ricerche in incognito.
5. La parte A sulla consegna, se dà il via.


## 05/12/2026, sera (17) – Via ai testi: l'ordine è approvato

**Obiettivo**

Decidere cosa fare di testi e parole chiave dopo l'analisi delle 580 ricerche (sezione 16).
Maurizio: «Per quanto riguarda invece i test e le parole chiave, cosa proponi?» → proposta
presentata a parole, senza toccare niente → **«ok»**.

**Contesto**

L'analisi delle 580 frasi e i volumi di Keyword Planner sono finiti e in `main` (commit
`8465838`). Search Console e GA4 **non sono leggibili in questa sessione**: la variabile
`GOOGLE_SERVICE_ACCOUNT_JSON_B64` è sull'ambiente «analisi pos», non su «clienti-siti»
(vedi `CLAUDE.md`). Maurizio la stava rimettendo.

**Decisioni prese**

1. **EasyScooter si lascia com'è per ora.** Le istruzioni per il redirect delle pagine Veleco
   su `easyscootergenova.it` **sono già state mandate a Valentina**, che le deve passare a chi
   gestisce quel sito. Il punto è in moto, in mano a un terzo: da ricontrollare fra due
   settimane che i 301 siano davvero su. Finché non lo sono, su «veleco faster» restiamo
   divisi (loro 2°, noi fuori dalla prima pagina).
2. **Approvato l'ordine di lavoro sui testi** (quattro punti, sotto). In particolare:
   - **non si fanno pagine nuove adesso** (30 pagine, 22 indicizzate, `/contatti/` e
     `/privacy-policy/` non ancora prese da Google);
   - **un test alla volta**: il titolo della home cambiato il 29/10 non è ancora stato
     valutato, quindi si valuta quello prima di riscrivere altri titoli;
   - su «scooter per disabili» (la parola più grande, 1.000-10.000, CPC 1,58 €) **siamo 37° e
     non ci arriveremo** cambiando titoli: la parola serve per essere ammessi alle
     combinazioni che la contengono, non per vincere la testa.

**L'ordine approvato**

- **0. Prima leggere, poi scrivere.** Appena la chiave è sull'ambiente: valutare il titolo
  della home del 29/10 (CTR prima/dopo) e scaricare la coda delle ricerche a 1-3 impressioni,
  per sapere su quali parole siamo già a pagina 3-4. Mezza giornata, sblocca il resto.
- **1. Titoli e descrizioni, 20 pagine, una passata sola.** Aggiungere *disabili* (oggi in 2
  titoli su 20), *motorino* e *4 ruote* dove è vero. Tabella prima/dopo, approvazione riga per
  riga, poi caricamento in un colpo. «Motorino per anziani» è il pezzo più interessante (CPC
  1,58 €, 100-1.000, il sito lo dice in 2 pagine su 30) ma **va guardata prima la sua prima
  pagina**: non ce l'abbiamo nel foglio.
- **2. Le domande, dentro la guida che c'è già.** Dove può circolare, casco, assicurazione, chi
  può guidarlo, quanto costa: è l'unico terreno dove siamo in prima pagina senza averci provato
  (6° su «normativa»). Paragrafi e FAQ in `/guida/`, non pagine nuove.
- **3. In parcheggio, con il perché.** ASL/104/gratis (CPC 0,21 €, pubblico che non compra, e la
  risposta onesta richiederebbe di verificare il nomenclatore: salute e soldi pubblici);
  cabinato/biposto/pieghevole/usato/noleggio (domanda che non serviamo); pagine per città
  (sede sola a Genova; semmai si rivedono le cinque regionali, non se ne aggiungono).

**Stato attuale**

Approvato l'ordine, cominciata la preparazione del **punto 1**: tabella prima/dopo di titoli e
meta description delle pagine, da far approvare riga per riga prima di qualsiasi caricamento.
Niente è stato modificato sul sito.

**Materiali**

- `seo/parole-chiave-dicembre-2026.md` — l'analisi delle 580 frasi + i volumi.
- `seo/ricerche-google-dicembre-2026.tsv` — 580 frasi con esito del confronto.
- `seo/volumi-keyword-planner-dicembre-2026.tsv` — 50 parole con fasce e CPC.
- `CLAUDE.md` — paragrafo sull'ambiente della chiave Google.

**Punti aperti**

- La chiave sull'ambiente «clienti-siti»: Maurizio la stava rimettendo; senza, niente
  Search Console né GA4 né Merchant da qui.
- Prima pagina di «motorino per anziani»: da guardare in incognito prima di usare la parola.
- I 301 su `easyscootergenova.it`: in mano a terzi tramite Valentina, ricontrollare verso il
  19/12.
- **Non ancora scritta** l'integrazione approvata degli 11 blocchi: 4 paragrafi in `CLAUDE.md`
  più il solo file nuovo `docs/strade-chiuse.md`, e una riga su Liguria e una su Brevo.
- Restano i punti della sezione 15 (Cowork, Conoscenza del progetto chat, bozza Ads da
  ripulire: Milano come se fosse una sede, 7→8 recensioni, consegna in Italia continentale
  compresa).

**Prossimi passi**

1. Preparare la tabella prima/dopo di titoli e meta description (punto 1), pronta per quando
   arrivano i dati del punto 0.
2. Nella sessione con la chiave: valutare il titolo home del 29/10 e scaricare la coda di
   Search Console.
3. Guardare la prima pagina di «motorino per anziani».
4. Far approvare la tabella riga per riga, poi caricare in un colpo e unire subito in `main`.
5. Ricontrollare i 301 di `easyscootergenova.it` verso il 19/12.
6. Scrivere l'integrazione degli 11 blocchi.

## 05/12/2026 (15–16) – Riassunto: dove lavorare, e le 580 ricerche

**Sezione 15 – cosa tenere in chat e cosa nel repo.** Lo schema: **Code ha i fatti** (repo, git,
Search Console, GA4, Merchant, Metricool, server), la chat no — la sua Conoscenza è una copia
ferma. La prova per scegliere: «per rispondere bene, serve guardare qualcosa?» Se sì è lavoro da
Code. Tre livelli nel repo: `CLAUDE.md` (fatti stabili) · `.claude/HANDOFF.md` (dove siamo) ·
file tematici. Il ponte: una decisione presa in chat non esiste finché non è nel repo.
Verificati **tutti** gli artifact (oltre 60): solo due non avevano gemello nel repo, ora
recuperati — `seo/report-settembre-2026-e-annunci-ads.md` e
`docs/superpowers/specs/2026-12-01-agenti-seo-open-source-ricerca.md`. Il progetto Cowork
`019f33e3-26b1-739e-aecf-3ed1cc39707c` **non è raggiungibile da una sessione cloud** (quattro
tentativi): risposta definitiva, non un permesso da sistemare. Restano da controllare i nomi dei
file della Conoscenza chat e, prima di usarla, la bozza Ads da ripulire (Milano come se fosse
una sede, 8 recensioni, consegna compresa).

**Sezione 16 – le 580 ricerche.** Analisi in `seo/parole-chiave-dicembre-2026.md`, dati in
`seo/ricerche-google-dicembre-2026.tsv` (580 frasi con gruppo, fonte e confronto col testo di
tutte le 30 pagine). Il dato che conta: su **«veleco faster»** `easyscootergenova.it` è **2°** e
noi non siamo in prima pagina; il sito del noleggio tiene la prima pagina su 5 ricerche su 18,
il concessionario su 3. La prima pagina generica è dei negozi di ausili con carrello
(carraroautomobili 11/18, freemo 10, vita-facile 10): l'unica generica dove siamo in prima
pagina è «scooter elettrico per anziani normativa» (6°) — **vinciamo sulle domande, non sul
catalogo**. Il mercato dice «disabili» 1,5 volte più di «anziani». Delle 386 frasi senza marca,
206 descrivono il Faster e 180 chiedono altro (usato, cabinato, altri marchi, carrozzina,
biposto): da non inseguire. Il buco sono le **domande nelle parole in cui vengono fatte**:
agevolazioni/ASL/104 **39 frasi, zero coperte**; normativa 14 → 0; città 21 → 0 (si cerca Roma,
Torino, Milano, mai una regione, e noi abbiamo cinque pagine regionali). **Freno messo per
iscritto**: su ASL e «bonus 2026» la risposta onesta non la sappiamo, va verificata su fonti
ufficiali prima di scrivere — salute e soldi pubblici.
**Due correzioni arrivate dopo** (vedi `CLAUDE.md` e sezione 17–19): «mobility scooter» **è** un
buco vero (~300 impressioni, 0 clic), al contrario di quanto diceva questa sezione; e le città
che ci cercano sono **Genova** in testa, non Roma o Milano. Quel mazzo di 580 frasi è materiale
per Keyword Planner, non una misura di domanda: solo 74 ci hanno mai portato un'impressione.

## 04/12/2026, notte (14) – Le cinque immagini sono online

Maurizio ha dato il via («carica, al massimo non vengono utilizzate»): le cinque immagini che
erano nel repo ma davano 404 sul server sono state caricate con l'API Hostinger (TUS su
`public_html`, intestazioni `X-Auth` e `X-Auth-Rest`). Aggiunta pura, niente sovrascritto.

| File | Byte |
|---|---|
| `assets/post-google/foto/cliente-faster-blu-nervi.jpg` | 151.806 |
| `assets/post-google/foto/faster-blu-profilo-nervi.jpg` | 180.313 |
| `assets/post-google/foto/faster-blu-strada-nervi.jpg` | 121.264 |
| `assets/post-google/ig/testimonianza-faster.jpg` | 140.771 |
| `assets/post-google/testimonianza-faster.jpg` | 99.380 |

Verificate dopo il caricamento: tutte e cinque rispondono **200** e il `cksum` dei byte online
è **identico** a quello locale. Quindi la voce «Resta aperto» del passaggio 13 è chiusa.

A cosa servono: `assets/post-google/foto/` è la cartella da cui
`post-google/prompt-scheda-google.md` scarica le foto per la scheda Google (Google vuole il
file, non l'indirizzo), e le due `testimonianza-faster.jpg` sono le grafiche del video
testimonianza, 1200×900 per la scheda e 1080×1350 per Instagram. **Nessun post programmato le
usa**: i 24 post Metricool fino al 31/12 hanno le loro immagini su `static.metricool.com`.
Se un giorno finiscono sulla scheda Google, ricordare che **il cliente è riconoscibile in
faccia**: uso autorizzato da Maurizio l'11/11/2026 (`seo/testimonianza-video-nov-2026.md`),
e vale comunque la regola «foto dei clienti solo con permesso e con il Faster».

**Resta da fare**

- Fra qualche giorno, ricontrollare in Search Console «Ultima scansione» delle tre pagine
  modificate (`/`, `/guida/mobility-scooter-cosa-sono/`, `/modelli-veleco/`) e lo stato delle
  due mai indicizzate (`/contatti/`, `/privacy-policy/`).

## 04/12/2026, sera (13) – Ramo di novembre unito, cinque pagine chieste, registro delle richieste

**Fatto**

1. **`main` era indietro di un ramo intero.** `claude/awesome-planck-yclzt2` (24 commit
   dell'11-13/11) non era mai stato unito: 39 file che in `main` non c'erano — canale YouTube,
   video testimonianza con intro/chiusura/logo animato, mappa dei redirect da
   easyscootergenova.it, report per Valentina del 13/11, cinque foto, appunti seo. Unito senza
   conflitti, niente cancellato, e `main` non aveva toccato quei file dopo il 13/11.
   *Intoppo da ricordare:* il primo merge è fallito con «refusing to merge unrelated histories».
   Non erano storie slegate: il clone delle sessioni cloud è **shallow** (57 commit) e l'antenato
   comune di novembre non c'era in locale. Cura: `git fetch --unshallow`, mai
   `--allow-unrelated-histories`.

2. **Chieste cinque indicizzazioni in Search Console** (Claude in Chrome sul Mac), tutte
   accettate, nessun avviso di quota: `/contatti/` e `/privacy-policy/`, mai indicizzate, e `/`,
   `/guida/mobility-scooter-cosa-sono/`, `/modelli-veleco/`, modificate il 3/12 e verificate
   online **prima** di chiedere la rilettura.

3. **L'email del lunedì non ripropone più le pagine già chieste.** Nuovo `chieste.py` +
   `stato/indicizzazione-chieste.json` + `comune.in_coda`: una pagina chiesta resta fuori
   dall'elenco, e rientra solo se cambia dopo la richiesta o se dopo 30 giorni Google non l'ha
   presa. Provato a secco: lunedì 7 la sezione esce vuota. 11 prove nuove, 217 verdi.
   La regola sta in `CLAUDE.md` perché valga da subito in ogni chat nuova.

**Due cose archiviate, per non riaprirle da zero**

- La «Pagina di referral» in `http://` della privacy policy **non** è un link interno da
  correggere: nel sito non c'è nessun riferimento in chiaro al nostro dominio (gli unici
  `http://` sono i namespace di w3.org e lo schema di sitemaps.org). È un ritrovamento storico
  dall'home in `http://`, che risponde 301 in un salto.
- I post programmati su Metricool **non dipendono dal nostro server**: tutte le immagini dei 24
  post fino al 31/12 stanno su `static.metricool.com`, la copia che Metricool si tiene.

**Resta aperto**

- Cinque immagini sono nel repo ma **404 sul server**: le tre in `assets/post-google/foto/`
  (fermi immagine del cliente col Faster blu a Nervi) e le due grafiche `testimonianza-faster.jpg`
  (scheda Google e Instagram). Non servono ai post programmati, ma `foto/` è la cartella da cui
  il prompt della scheda Google scarica le foto del profilo, quindi caricarle ha senso.
  **In attesa del via di Maurizio** (693 KB, API Hostinger, aggiunta pura: niente da
  sovrascrivere). Il cliente è riconoscibile: uso autorizzato da Maurizio l'11/11.
- Ricontrollare fra qualche giorno «Ultima scansione» delle tre modificate e lo stato delle due
  mai indicizzate. Per queste la richiesta non garantisce niente: «Rilevata, ma non indicizzata»
  è una scelta di priorità di Google, e contatti e privacy policy hanno poco contenuto proprio.

## 01/12/2026, notte (8–12) – Riassunto: l'email unica dell'agente, e il 404 di Search Console

Cinque sezioni compresse. Quello che resta buono da sapere:

- **L'email del lunedì è una sola**: in cima il resoconto di quello che l'agente ha analizzato
  (verdetto, quadro a pallini, problemi in ordine di gravità), sotto le proposte numerate col
  loro «Perché:» e il pulsante, e **niente altro**. Il controllo gira **prima** delle proposte,
  perché è lui a scrivere nello storico il resoconto che va in cima. Quando il controllo non
  riesce, l'email lo **dichiara** invece di tacerlo. `posta.py`, `settimanale.py`,
  `giornaliero.py`; 206 prove verdi. Attività `trig_019Uezqws1JGS5zwAm1oqM1F` aggiornata col
  testo di `agente-indicizzazione/prompt-settimanale.md`; ramo unito, `main` a `849b6bd`.
- **Terza sezione, «Da far indicizzare: serve un clic tuo».** Per le pagine normali Google non
  ha **nessuna API**: l'Indexing API vale solo per annunci di lavoro e dirette, e «Richiedi
  indicizzazione» non ha un equivalente da chiamare. Bing e Yandex sì, con IndexNow, già
  automatici nel controllo giornaliero.
- **L'indirizzo che aprirebbe l'ispezione di una singola pagina non esiste più: 404.** Provate
  tutte le forme di `…/search-console/inspect?resource_id=…&id=…`. Rispondono solo
  `…/search-console?resource_id=…` e `…/search-console/index?resource_id=…`. Quindi l'email dà
  **gli indirizzi da copiare**, uno per riga col motivo, più **un** link che apre Search Console
  sulla proprietà giusta. Scritto nero su bianco in `LEGGIMI.md` e `prompt-settimanale.md`
  perché una sessione futura non rimetta il link per pagina.
- **Sul Mac il clic non si può dare da qui**: passano navigazioni, `focus()`, clic semplici e
  letture mirate; sono negati dal classificatore della modalità automatica gli eventi tastiera
  sintetici e `System Events … keystroke`, cioè la digitazione vera. Senza digitare non si
  incolla l'indirizzo nella casella né si preme il pulsante.

## 01/12/2026, notte (6–7) – Riassunto: concorrenti archiviati, email unica decisa

Le due sezioni di quella sera, ridotte a quello che resta valido.

**Deciso da Maurizio:** «lasciamo stare il discorso concorrenti» — il secondo agente e la
scelta del fornitore dati (DataForSEO / Serper) sono **archiviati**. E una email sola il
lunedì, non due: in cima il resoconto, sotto le proposte numerate, ognuna col suo perché e il
suo pulsante, niente altro. (Fatto nelle sezioni 8–12.)

**L'agente funziona così:** email → un pulsante → pagina sul sito con sì/no → sul sì applica
da sé, carica e avvisa i motori. Provato sul titolo di `/rivenditori-veleco-italia/`.
`settimanale.py --occasioni` trova le occasioni, `--proponi` compone l'email; `giornaliero.py
--esegui` applica i sì, `--confermato` fa IndexNow; `posta.py` scrive l'email; `resoconto.py` il
resoconto tecnico.

**La ricognizione di Search Console (90 giorni, 31/8→28/11), che vale ancora:** in target 344
righe, 4.576 impressioni, 52 clic; fuori target 209 righe, 990 impressioni e **1** clic. Marca e
modelli = 50 clic su 52. Casi concreti: «mobility scooter» 154 impressioni in posizione 9,1 e
**zero clic** (prima pagina senza clic: è il titolo, ma Maurizio ha detto di lasciar perdere per
ora); «scooter per anziani senza patente» 61 impressioni in posizione 31,9; «veleco
rivenditori» 323 impressioni e 2 clic. «Scooter senza patente» resta **fuori** dalle ricerche
congrue, scritto in `agente-indicizzazione/ricerche-escluse.txt`.

**Da sapere sui concorrenti, se un giorno si riprende:** il campo è occupato da disabili.com,
non da concessionari; e WebSearch da qui è un indice americano, dà le parole ma **non** la
posizione vera in Italia.

**Punti aperti rimasti:** la descrizione di `/rivenditori-veleco-italia/` è pronta e verificata
ma non è mai stata proposta; «coperto»/«con tetto» fra le congrue è una scelta mia, non
ratificata; cosa significa un sì su una cosa che l'agente non può eseguire da sé (pagina nuova,
domanda a Valentina) resta da chiarire.

## 01/12/2026, sera e notte (3–5) – Riassunto: l'agente di indicizzazione messo in piedi

Tre sezioni condensate: il codice dell'agente letto e i prompt riscritti, la prova a secco sulle
pagine vere (un difetto trovato e corretto), il primo giro completo con le ricerche congrue e il
link corto. Tutto chiuso e documentato in `CLAUDE.md` (paragrafo «Agente di indicizzazione») e in
`agente-indicizzazione/`. Le due attività pianificate girano: giornaliera alle 7:00, settimanale
il lunedì alle 7:20.


## 01/12/2026, dalla mattina alla notte (riassunto delle sezioni 1–2 e di quelle precedenti)

Giornata in cui l'agente è nato, ha cambiato impianto ed è finito in git. In breve:

- **Cambio di rotta, deciso da Maurizio:** «l'agente fa un'analisi, tira giù una proposta e me
  la sottopone, quindi non decide niente». Caduto tutto l'impianto costruito per farlo scrivere
  da sé (registro `seo/fatti.json`, controllo `fatti.py`, 92 prove): se non scrive, non serve
  un freno. Lavora sulle **parole chiave**, non su prezzi e dati tecnici, che sono già sul sito.
- **Regola che resta valida:** il testo nuovo scritto dall'agente **non contiene nessuna cifra
  con unità o valuta**. Non scrive dentro i blocchi delle specifiche né nei dati strutturati:
  quelli li tocca solo una persona. Peso del Faster = manuale (116 kg piombo, 100 litio).
- **I 37 commit fuori da git:** una sessione parallela aveva costruito l'agente nel suo
  contenitore, senza permesso di push. Maurizio ha ricaricato `agente-propone.bundle` nella
  conversazione; bundle verificato, unito, 157 prove verdi, spinto e unito in `main` (`eb99a6c`).
  Lezione: una sessione senza il repo fra le fonti autorizzate può leggere ma non spingere.
- **Verificato allora, ancora vero:** unire in `main` non arma l'agente (tutto il nuovo sta
  dietro le bandiere `--occasioni`, `--proponi`, `--esegui`, `--confermato`), e
  `public_html/approva/` è online, provata per davvero e identica al repo.
- **Scostamenti dal progetto originale:** Gmail invece di Brevo (nessuna chiave SMTP
  nell'ambiente); il sì torna indietro da dentro `public_html` (l'API Hostinger rifiuta
  qualunque percorso sopra la radice del sito), nel repo solo lo sha256 del gettone.
- **Fonti utili alle proposte:** i quattro gruppi di query di Search Console (quasi prima pagina
  5–20, domande, in crescita, scoperte senza pagina), una parola chiave principale per pagina,
  registro delle proposte con lo stato «scartata + motivo», osservazione di 28 giorni.

## 01/12/2026, notte e sera (riassunto delle sezioni di quella giornata)

- **Progetto approvato e piano scritto.** Maurizio ha approvato il progetto dell'agente e poi, la stessa notte, ha chiesto che l'approvazione delle proposte arrivasse **dall'email con un clic**, non da una risposta scritta: da qui la pagina di conferma e i pulsantini. Criterio suo: «basta che mi spieghi cosa fa e se ritengo lo approvo». Il piano di allora era a 11 compiti; è stato cancellato e riscritto a 6 quando la rotta è cambiata (sezione «Cambio di rotta»).
- **Merchant Center leggibile dall'API.** Registrato il progetto Cloud con `registerGcp` e dato il ruolo *API developer* all'account di servizio: Google vuole almeno un utente verificato con quel ruolo. Nel feed non c'è un solo problema. I due Faster hanno due avvisi: `verification_required` su tutte le destinazioni (si toglie **solo** col video in showroom, e tiene i prodotti fuori da Google) e `personal_hardships_policy_violation` solo sulla pubblicità personalizzata, che **non si insegue**: non blocca né le schede gratuite né Shopping, e l'unico modo di toglierla sarebbe nascondere a chi serve lo scooter. Collegamento con Google Ads rimandato da Maurizio: non serve finché non si fa pubblicità. Trovato un collegamento **WooCommerce** residuo del vecchio sito WordPress, immutabile dall'API: forse è il motivo per cui Google conosce ancora i vecchi indirizzi `/shop/...`.
- **Due scoperte sull'indicizzazione.** `/contatti/` **non è orfana**: 26 pagine del sito la linkano, home compresa — la nota del 30/11 era sbagliata e la proposta di aggiungere un link interno è archiviata. E in 480 giorni di Search Console **nessun indirizzo fuori dalla sitemap ha impressioni** tranne la home in `http://`: il redirect dei vecchi indirizzi WordPress servirebbe solo a non sprecare scansioni, priorità bassa.
- **Pilotare Chrome sul Mac**: `osascript /Users/mauri/claude-access/veleco/chrome-scheda.applescript "<pezzo di indirizzo>" "<JS>"` trova la scheda in qualsiasi finestra e vi esegue il JavaScript. I clic passano, le letture del testo di pagina vengono spesso negate dal classificatore.

## 30/11–01/12/2026 – Riassunto delle sezioni più vecchie

- **30/11, agente di indicizzazione in funzione** (in `main`): `agente-indicizzazione/` con `comune.py`, `giornaliero.py`, `settimanale.py`, `resoconto.py`, `LEGGIMI.md`, storico in `stato/storico.jsonl`. Due attività pianificate cloud: giornaliera 7:00 (`trig_015hPztDEhEkyZ1XkyGSGMXD`) e settimanale lunedì 7:20 (`trig_019Uezqws1JGS5zwAm1oqM1F`). Regola di Maurizio di allora: l'agente segnala e propone, non tocca il sito. Prima esecuzione: 24 pagine, tutte 200, 22 indicizzate su 24 (fuori `/contatti/` e `/privacy-policy/`). Il connettore Gmail non viene portato dalle attività create da qui: va attivato una volta su claude.ai. La chiave IndexNow `public_html/61862ab8789f7300e8da75ab601b1de3.txt` è in locale ma **non online**.
- **01/12, progetto dell'agente che agisce**: scritto, revisionato e poi approvato da Maurizio — `docs/superpowers/specs/2026-12-01-agente-indicizzazione-azioni-design.md`. Decisioni sue, tutte ancora valide: tutto sul Mac con `launchd`, niente cervello nel cloud; GitHub resta memoria e canale di approvazione; «può togliere o mettere le informazioni per perseguire l'obiettivo ma non può modificare le informazioni»; testi nuovi solo con fatti già nel repo; prezzi, consegna e condizioni con notifica e approvazione; ogni azione motivata; Merchant Center poi **escluso** dall'agente. Scoperta tecnica: il Chrome del Mac si pilota con `osascript`, sul profilo vero, non con la porta di debug (`chrome-scheda.applescript`, da copiare nel repo nel compito 7); le letture di pagina vengono spesso negate dal classificatore, i clic passano.
- **01/12, Merchant Center letto dall'API**: progetto Cloud registrato e ruolo API developer dato all'account di servizio; nel feed nessun problema; i due Faster fermi solo per `verification_required`, che si toglie col video in showroom (solo Maurizio). La nota del 30/11 su `/contatti/` orfana **era sbagliata**: 26 pagine del sito la linkano.

