# HANDOFF – concessionariovelecoitalia

Passaggi di consegne del progetto, dal più recente. Li scrive Claude con la skill handoff (a mano scrivendo "handoff", o in automatico oltre i 300.000 token).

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

## 05/12/2026, pomeriggio (16) – Le 580 ricerche: dove non compariamo

**Obiettivo**

Analisi delle parole chiave **anche dove non compariamo** (priorità approvata da Maurizio:
«mi piace la tua strategia. Parti da lì e poi le butti su Keywords Planner»). A metà lavoro
Maurizio ha caricato il file che serviva:
`Ricerche_Google_su_scooter_per_anziani_e_Veleco_Faster_dicembre_2026.xlsx` — 580 frasi da
autocompletamento, ricerche correlate e «Le persone hanno chiesto anche», più il controllo di
chi tiene la prima pagina su 18 ricerche.

**Decisioni prese**

- Nessuna decisione nuova in questa sezione: l'analisi è finita, le mosse sono **proposte**.
- Resta valida la regola dei due domini approvata stamattina (vedi sezione 15 e `CLAUDE.md`).

**Stato attuale: fatto**

Scritti due file, niente toccato sul sito:
- `seo/parole-chiave-dicembre-2026.md` — l'analisi.
- `seo/ricerche-google-dicembre-2026.tsv` — le 580 frasi con gruppo, fonte, e l'esito del
  confronto col testo visibile di tutte le 30 pagine (frase intera presente sì/no, copertura
  delle parole, parole che il sito non dice mai). È il mazzo da incollare in Keyword Planner.
- Una riga di rimando in testa a `seo/parole-chiave.md`.

**Il dato che conta più di tutti**

Su **«veleco faster»** `easyscootergenova.it` è **2°** e `concessionariovelecoitalia.it`
**non è in prima pagina**. Il sito del noleggio è in prima pagina su 5 ricerche su 18, il
concessionario su 3; dove ci siamo entrambi loro stanno sopra tranne su «veleco». Spegnere
l'acquisto sull'altro sito non basta: le pagine restano e si posizionano meglio delle nostre.

**Gli altri risultati**

- Prima pagina in mano ai negozi generalisti di ausili: carraroautomobili.it 11/18,
  freemo.it 10, vita-facile.it 10, medisanshop.com 8, amazon.it 8. Hanno un carrello, noi no.
  L'**unica** ricerca generica senza marca dove siamo in prima pagina è «scooter elettrico per
  anziani normativa» (6°): vinciamo sulle domande, non sul catalogo.
- Il mercato dice **«disabili» 1,5 volte più di «anziani»** (180 frasi contro 119 su 386 senza
  marca). Gli indirizzi non si toccano, la parola si può aggiungere dove è vera.
- «mobility scooter» quasi non si cerca (2 frasi su 386): `parole-chiave.md` lo dava come buco,
  non lo è.
- Delle 386 frasi senza marca, **206 descrivono davvero il Faster**; 180 chiedono altro (47
  usato, 34 coperto/cabinato, 29 marchi altrui, 27 carrozzina, 18 biposto, 17 pieghevole, 16
  veloce/4x4, 11 noleggio). Da non inseguire. Due da valutare: coperto/cabinato (Veleco ha
  modelli con tetto; il sito non dice mai *cabinato*, *tettuccio*, *coperto*, *chiuso*, e il
  noleggio è 4° su «scooter per anziani con tettuccio») e l'usato, già nella guida.
- Il buco vero sono le **domande nelle parole in cui vengono fatte**: il sito copre il 91% del
  vocabolario ma quasi mai la frase intera. Agevolazioni/ASL/104: **39 frasi, zero**, e sono
  quasi tutte domande che Google mostra già («Posso acquistare uno scooter con la legge 104?»
  ricorre in 8 ricerche, «Qual è la normativa…» in 9). Poi normativa/circolazione 14 → 0,
  città 21 → 0 (si cerca Roma, Torino, Milano, Napoli, Bologna, Bari, Rimini, Verona: mai una
  regione, e noi abbiamo cinque pagine regionali), prestazioni 16 → 0, prezzo 34 → 3.
- **Freno messo per iscritto**: sulla famiglia ASL/bonus la risposta onesta non la sappiamo.
  Se un mobility scooter sia prescrivibile dal nomenclatore tariffario, e cosa siano i «bonus
  2026», va verificato su fonti ufficiali prima di scrivere. Salute e soldi pubblici.

**Punti aperti**

- **I volumi**: non si leggono da qui (Supermetrics non abbonato, account Ads senza spesa →
  solo fasce). Li legge Maurizio da Keyword Planner dell'account CAME, o Claude in Chrome.
- **Search Console non è leggibile in questa sessione**: la variabile
  `GOOGLE_SERVICE_ACCOUNT_JSON_B64` non è più nell'ambiente cloud «clienti-siti» (verificato
  con `get_environment`: c'è solo `PABBLY_WEBHOOK_VELECO`). Quindi la coda delle ricerche a
  1-3 impressioni non è stata guardata. Maurizio la può rimettere dalle impostazioni
  dell'ambiente (menu dell'ambiente nella barra del titolo → Edit); una sessione nuova la
  prende.
- Restano aperti i punti della sezione 15 (Cowork, Conoscenza del progetto chat, Search
  Console fra qualche giorno, bozza Ads da ripulire).
- **Non ancora scritta** l'integrazione approvata degli 11 blocchi: 4 paragrafi in `CLAUDE.md`
  (IVA confermata il 5/12; i tre divieti e il limite sulla voce di Valentina; la regola dei due
  domini con la distinzione referral «uno a scelta» / promo «tutti e tre»; il modo di lavorare)
  più il solo file nuovo `docs/strade-chiuse.md`, e una riga su Liguria e una su Brevo.

**Prossimi passi**

1. Maurizio decide sulle pagine Veleco di `easyscootergenova.it` (togliere o reindirizzare):
   è la mossa che costa zero contenuti e nessun'altra la rende irrilevante.
2. Volumi su `seo/ricerche-google-dicembre-2026.tsv` da Keyword Planner, poi la domanda che
   decide: i gruppi con volume sono le stesse persone o un altro mercato?
3. Rimettere `GOOGLE_SERVICE_ACCOUNT_JSON_B64` nell'ambiente, per leggere la coda di Search
   Console.
4. Scrivere l'integrazione degli 11 blocchi (elenco sopra).

## 05/12/2026 (15) – Cosa tenere in chat e cosa nel repo; recuperati due documenti

**Obiettivo**

Quattro domande di Maurizio: dove conviene lavorare (progetti di Claude Code o progetti della
chat di Claude), se può fare tutto in Code, cosa fare della Conoscenza del progetto chat, e —
prima di svuotarla — se in chat c'è qualcosa che serve.

**Decisioni prese**

- Nessuna decisione operativa nuova. Lo svuotamento della Conoscenza resta una **proposta**
  di Claude, sospesa da Maurizio in attesa della verifica.

**Lo schema di lavoro, come l'ho spiegato**

- **Code ha i fatti**: repo, git, Search Console, GA4, Merchant API, Metricool, server. Tutto
  quello che tocca dati, file o numeri — analisi comprese — si fa qui.
- **La chat non ha i fatti**: la Conoscenza è una copia ferma. Serve per domande generiche
  (più sbrigativa: una sessione Code accende un container e clona il repo) e per documenti.
- **La prova per scegliere**: «per rispondere bene, serve guardare qualcosa?» Se sì, è lavoro
  da Code anche senza scrivere codice.
- **Tre livelli nel repo**: `CLAUDE.md` (fatti stabili) · `.claude/HANDOFF.md` (dove siamo
  adesso) · file tematici in `seo/`, `post-google/`, `agente-indicizzazione/`, `report/`.
- **Il ponte**: una decisione presa in chat non esiste finché il paragrafo che la spiega non è
  nel repo.

**Stato attuale: la verifica degli artifact è finita**

Prima avevo filtrato per «veleco» e mi era sfuggito un titolo che non contiene quella parola.
Guardato tutto l'elenco (oltre 60 voci, gli altri clienti non riguardano Veleco). Esito:

| Documento | Esito |
|---|---|
| Veleco: cose da fare (3/11) | gemello in `seo/cose-da-fare.md` |
| Agente indicizzazione (30/11) | gemello in `agente-indicizzazione/LEGGIMI.md` |
| Le novità dell'11 novembre | gemelli in `report/` e `seo/giornata-11-11-2026.md` |
| Domande per Valentina (15/10) | risposte in `CLAUDE.md`, pagina tolta il 21/10 |
| Registro dei fatti (1/12) | niente, e va bene: la specifica lo registra come approccio scartato |
| **Report Analitico 90 giorni (20/09)** | mancava → `seo/report-settembre-2026-e-annunci-ads.md` |
| **Agenti SEO open source (1/12)** | mancava → `docs/superpowers/specs/2026-12-01-agenti-seo-open-source-ricerca.md` |
| Brief per Claude Code: 16 aggiunte ai siti (30/09) | **non è di Veleco**: è il sito del servizio online di CAME; Veleco compare solo nel portfolio |

I due recuperati sono l'unico materiale di quel progetto chat che non aveva gemello nel repo.
La ricerca sugli agenti SEO è quella che sta sotto `2026-12-01-agente-propone-design.md`: dieci
progetti letti uno per uno (seo-autopilot, iannuttall/seo, claude-seo e gli altri) con stelle,
commit, licenza, e per ciascuno cosa copiare e cosa no. Il collegamento fra i due file è ora
scritto in testa alla specifica.

**Punti aperti: resta solo quello che può controllare Maurizio**

- **Il progetto Cowork** `.../cowork/project/019f33e3-26b1-739e-aecf-3ed1cc39707c`: da una
  sessione cloud **non è raggiungibile**, verificato con quattro tentativi (strumenti degli
  artifact e dei Doc). Non è un permesso da sistemare, è una risposta definitiva.
- **La Conoscenza del progetto chat**: non è visibile da qui. Servono i nomi dei file.
- Offerta non accolta: rendere automatica la lettura di `.claude/HANDOFF.md` a ogni sessione
  nuova (oggi l'hook `SessionStart` scatta solo dopo la compattazione).

**Prossimi passi**

1. Maurizio guarda il progetto Cowork e l'elenco dei file della Conoscenza, e dice se c'è
   qualcosa che non ha gemello nel repo.
2. Fra qualche giorno, ricontrollare in Search Console «Ultima scansione» di `/`,
   `/guida/mobility-scooter-cosa-sono/`, `/modelli-veleco/` e lo stato di `/contatti/` e
   `/privacy-policy/`.
3. Prima di usare la bozza Google Ads, correggere le cose invecchiate elencate in fondo a
   `seo/report-settembre-2026-e-annunci-ads.md` (Milano come se fosse una sede, 8 recensioni,
   consegna in Italia continentale compresa nel prezzo).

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

## 01/12/2026, 22:15 (12) – Il link diretto a Search Console non esiste: sezione riscritta

**Obiettivo**

Mettere in funzione la terza sezione dell'email del lunedì, quella chiesta da Maurizio
(«deve indicizzare anche le pagine»), e provarla davvero nel suo browser.

**Scoperta, verificata nel browser di Maurizio (già collegato a Search Console)**

L'indirizzo che aprirebbe l'ispezione di una singola pagina **non esiste più: dà 404.**
Provate tutte le forme:

- `…/search-console/inspect?resource_id=sc-domain%3A…&id=https%3A%2F%2F…` → 404
- la stessa con i valori in chiaro → 404
- `resource_id` come prefisso URL invece di `sc-domain:` → 404

Mentre rispondono `…/search-console?resource_id=…` («Introduzione») e
`…/search-console/index?resource_id=…` («Indicizzazione delle pagine»). Quindi i link che il
commit `222971a` aveva messo nell'email erano **tutti rotti**.

**Come è stata risolta**

La sezione ora dà **gli indirizzi da copiare**, uno per riga col suo motivo, più **un** link che
apre Search Console sulla proprietà giusta (rotta `/search-console/index`, che esiste), con
l'istruzione: incolla l'indirizzo nella casella in alto («Controlla qualsiasi URL»), premi
Invio, poi «Richiedi indicizzazione». Un link che si rompe in silenzio è peggio di un
indirizzo da copiare.

- `posta.py`: via `_indicizzazione()` e `link_indicizzazione`; dentro `link_search_console()`.
- `giornaliero.py`: `da_indicizzare` è ora `{"pagine": […], "search_console": <link>}`.
- `LEGGIMI.md` e `prompt-settimanale.md` allineati, col 404 scritto nero su bianco perché una
  sessione futura non rimetta il link per pagina.
- 206 prove verdi.

**Il clic non si può dare da qui: il classificatore lo blocca**

Sul Mac **passano** navigazioni (`location.href=…`), `focus()`, clic semplici e letture mirate.
**Sono stati negati** (`[Auto-Mode Bypass]`): eventi tastiera sintetici, `System Events …
keystroke` (digitazione vera), il dump di tutti gli anchor, un comando composto con variabili.
Senza digitare non si può né incollare l'indirizzo nella casella né premere il pulsante.
È una decisione di Maurizio: autorizzare la digitazione sul suo Mac, oppure farlo lui dalle
righe dell'email (quattro indirizzi, una volta ciascuno).

**Stato attuale**

Niente è andato in giro: nessuna email inviata, niente caricato sul server,
`stato/proposte.jsonl` intatto, nessun pulsante premuto in Search Console.

**Materiali**

- `agente-indicizzazione/posta.py`, `giornaliero.py`, `prove/prova_posta.py`
- anteprima:
  `/tmp/claude-0/-home-user-concessionariovelecoitalia/34f5ae82-2194-5931-90a2-9af0d801f0b1/scratchpad/anteprima-email-lunedi.png`
- sul Mac: `/Users/mauri/claude-access/veleco/chrome-scheda.applescript` — trova la scheda in
  qualsiasi finestra e vi esegue JS (`osascript … "<pezzo di indirizzo>" "<JS>"`)

**Punti aperti**

- Il clic su «Richiedi indicizzazione» per `/contatti/`, `/privacy-policy/`, `/` e
  `/modelli-veleco/`: aspetta la decisione di Maurizio.
- Non è escluso che un formato di link diretto funzionante esista; per trovarlo servirebbe
  aprire l'ispezione dall'interfaccia e leggere `location.href`, cosa che richiede di digitare.
- Nota del Mac da riferire: ci sono impostazioni locali di Claude Code non accettate per le
  sessioni cloud; si rivedono con `claude apply-project-settings` in un terminale lì.

**Prossimi passi**

1. Far vedere l'anteprima rifatta e spiegare il 404.
2. Chiedere a Maurizio come procedere col clic (autorizza la digitazione sul Mac, o lo fa lui).
3. Se autorizza: fare le quattro pagine e riferire l'esito.

## 01/12/2026, notte (11) – Terza sezione: le pagine da far indicizzare

**Chiesto da Maurizio:** «deve indicizzare anche le pagine. Search Console, indicizzare le
pagine. Il browser aperto o lo fa da terminale, non so.»

**Risposta, verificata:** da terminale **non si può**. Per le pagine normali Google non ha
nessuna API — l'Indexing API vale solo per annunci di lavoro e dirette (documentazione Google,
ricontrollata l'1/12/2026) — e il pulsante «Richiedi indicizzazione» di Search Console non ha
un equivalente da chiamare. Serve il clic di una persona collegata. Bing e Yandex invece sono
già automatici da sempre, con IndexNow nel controllo giornaliero.

**Quindi l'email ha una terza sezione, «Da far indicizzare: serve un clic tuo»:** un link per
pagina che apre Search Console già sull'ispezione giusta. Ci finiscono le pagine che Google non
ha (dal controllo di stamattina, col motivo scritto) e quelle che cambiano se Maurizio approva
una proposta di quell'email. Se non c'è niente da chiedere, la sezione non compare.
Nell'anteprima sono quattro: `/contatti/`, `/privacy-policy/`, `/` e `/modelli-veleco/`.

Aggiunto anche a `giornaliero.py --confermato`: dopo aver applicato una proposta restituisce
`da_indicizzare` con lo stesso link, da mettere nel messaggio a Maurizio.

206 prove verdi (erano 200). Due prove sistemate: quella del «niente altro» ora controlla che
le sezioni siano **tre** e che non ci sia nient'altro; l'altra contava il link senza tener
conto che nell'HTML la `&` diventa `&amp;`.

Testo dell'attività settimanale aggiornato di conseguenza (dichiara la terza sezione, se no una
sessione futura la toglierebbe credendo di rispettare il «niente altro»).

**Mobility scooter:** Maurizio ha detto di lasciar perdere per ora («non so se ci servono tutte
queste visualizzazioni»). Resta scritto in (10) com'è la situazione, se un giorno si riprende.

## 01/12/2026, notte (10) – Fatto tutto: attività aggiornata e ramo unito in main

Maurizio ha detto di procedere, e le due cose che mancavano sono fatte.

- **Attività settimanale** `trig_019Uezqws1JGS5zwAm1oqM1F`: testo nuovo applicato (quello di
  `agente-indicizzazione/prompt-settimanale.md`). Una email sola, e il **controllo gira per
  primo** perché è lui a scrivere nello storico il resoconto che va in cima. Prossimo giro
  lunedì 7/12 alle 7:20.
- **Ramo unito in `main`** in avanti veloce: `main` è a `849b6bd`, identico a
  `claude/tender-hypatia-yqjfx0`. Verificato che su `main` ci siano `blocco_resoconto`,
  `oggetto_email`, `email_settimanale(…, esito)`, `ultimo_controllo_di_oggi` e `solo_email`.
  200 prove verdi.

**Perché contava l'ordine:** con il testo vecchio le proposte venivano prima del controllo, e il
codice nuovo prende il resoconto dallo storico del giorno. Unire `main` e lasciare il testo
vecchio avrebbe mandato due email, e la prima avrebbe dichiarato il controllo fallito mentre
riusciva benissimo poco dopo.

**Resta aperto, da decidere:** le due cose tolte dall'email per via del «niente altro» (i link
«Richiedi indicizzazione» di Search Console, il commento a mano in coda al resoconto), e
«mobility scooter» — 153 impressioni, posizione 9,1, zero clic su
`/guida/mobility-scooter-cosa-sono/` — che l'agente non può aggiustare da sé perché il titolo è
ripetuto in quattro o cinque posti: va fatto a mano.

## 01/12/2026, notte (9) – Compattazione. L'anteprima è pronta da far vedere

Sessione compattata oltre i 300.000 token. Lo stato non è cambiato da (8): il codice dell'email
unica è fatto, provato e spinto; resta l'attività pianificata da aggiornare e il ramo da unire.

**Dove sono i file dell'anteprima** (fuori dal repo, nella cartella temporanea della sessione):
`/tmp/claude-0/-home-user-concessionariovelecoitalia/34f5ae82-2194-5931-90a2-9af0d801f0b1/scratchpad/anteprima-email-lunedi.html`
e `...-lunedi.png`. Composti con i dati veri (controllo del 30/11, occasioni di Search Console
dell'1/12), su registro temporaneo: niente è partito, niente è stato caricato, `stato/proposte.jsonl`
è intatto. Se servono di nuovo si rifanno con `anteprima.py` nella stessa cartella.

**Primo prossimo passo:** far vedere l'anteprima a Maurizio, dicendo che i pulsanti non sono
attivi e che due cose sono state tolte per via del «niente altro» (i link «Richiedi
indicizzazione» di Search Console e il commento a mano in coda al resoconto).

## 01/12/2026, notte (8) – L'email unica è fatta. Resta da applicarla all'attività

**Fatto.** Il lunedì l'agente manda **una email sola**: in cima il resoconto di quello che ha
analizzato, sotto le proposte numerate, ognuna col suo perché e il suo pulsante. Niente altro.
Commit `a10a907` sul ramo `claude/tender-hypatia-yqjfx0`, 200 prove verdi (erano 183).

- `posta.py`: `blocco_resoconto()` scrive il resoconto in HTML leggibile (verdetto, il quadro a
  pallini, i problemi in ordine di gravità con GRAVE/DA GUARDARE/MINORE, e in piccolo le note
  su quello che non si è potuto controllare); `email_settimanale(proposte, gettoni, esito)` lo
  mette sopra le proposte. `esito=None` vuol dire che il controllo non è riuscito, e l'email lo
  **dichiara** invece di tacerlo. Le proposte hanno il numero e la riga «Perché:».
- `settimanale.py`: l'ordine si è rovesciato, il **controllo va per primo** perché è lui a
  scrivere nello storico il resoconto che `--proponi` mette in cima. Nuovo `--email` per le
  settimane senza proposte. Numeri e date della riga sulla ricerca all'italiana (21/11, -21,7%).
- Tolte due cose dall'email, per via del «niente altro»: i link «Richiedi indicizzazione» di
  Search Console in fondo, e il commento a mano della sessione in coda al resoconto. Si
  rimettono quando si vuole, sono in `posta.py` e nel testo dell'attività.
- `leggibile()` butta via quello che è marcato `aria-hidden`: se no il «+» del pulsantino delle
  domande frequenti finiva in mezzo alla frase mostrata a Maurizio.

**Resta da fare, una cosa sola:** l'attività pianificata settimanale
(`trig_019Uezqws1JGS5zwAm1oqM1F`) ha ancora il testo vecchio, che manda due email. Il testo
nuovo è pronto in `agente-indicizzazione/prompt-settimanale.md`, da copiare dentro l'attività.
Da questa sessione il cambio è stato **negato dal classificatore della modalità automatica**;
si applica da una sessione con il permesso, o a mano dall'elenco delle attività su claude.ai.
Finché non è fatto, lunedì 7/12 alle 7:20 partono ancora due email con il codice vecchio —
e il ramo **non è unito in `main`**, che è quello su cui gira l'attività.

**Anteprima vista da Maurizio?** L'email è stata composta con i dati veri (controllo del 30/11,
occasioni di Search Console dell'1/12) e mostrata prima di mettere in giro qualunque cosa:
niente è stato caricato sul server, nessuna email è partita, il registro delle proposte non è
stato toccato (anteprima su registro temporaneo).

**Da sapere, scoperto strada facendo:** la ricerca più grossa di oggi, «mobility scooter» (153
impressioni, posizione 9,1, zero clic su `/guida/mobility-scooter-cosa-sono/`), **l'agente non
la può aggiustare**: la cura è il titolo, e su quella pagina il titolo è ripetuto anche
nell'h1 e nei dati strutturati, quindi `applica_testo` lo rifiuta per non riscrivere il corpo
della pagina di nascosto. Va fatto a mano, nei quattro o cinque posti.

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

## 01/12/2026, notte (5) – Primo giro chiuso, ricerche congrue, link corto

**Obiettivo.** Chiudere il giro proposta → sì → online per la prima volta, poi i due lavori
nuovi chiesti da Maurizio: eliminare le ricerche non congrue e accorciare il link dell'email.

**Decisioni di Maurizio (oggi)**
- «Tutte le ricerche che non sono congrue vanno eliminate. Certo, scooter elettrico non è il
  nostro target.»
- «Fai il link corto, sono d'accordo.»

**Fatto**

1. **Pagina di conferma corretta** (`public_html/approva/index.php`): mostrava solo il pulsante
   del link cliccato, e — difetto mio, su una pagina che autorizza — **approvava per difetto**
   quando la risposta mancava. Ora la scelta vale solo se è `si` o `no` esatti, e la pagina
   offre i due pulsanti in un form POST. Tre prove nuove. Commit `a8be709`.

2. **Prima proposta applicata online.** Maurizio ha premuto il sì; la sessione ha applicato il
   titolo nuovo di `/rivenditori-veleco-italia/` («Rivenditori Veleco in Italia | Concessionario
   ufficiale», tre righe sole: `<title>`, `og:title`, `twitter:title`), verificato online==git
   prima e dopo, IndexNow Bing 200 / Yandex 200. Commit `18005be`. Si valuta in Search Console
   nelle prossime due settimane (oggi: posizione 2,8, 92 impressioni, 1 clic).

3. **Filtro delle ricerche congrue** in `agente-indicizzazione/occasioni.py`: passa solo chi
   nomina marca o modello, chi ne ha bisogno (anziani, disabili, mobilità ridotta, legge 104,
   IVA 4%…) o una categoria che un due ruote non è (mobility, 3/4 ruote, quadriciclo, coperto).
   Sui 28 giorni dell'1/12: **dentro 150 ricerche con tutti e 14 i clic, fuori 103 con 374
   impressioni e zero clic**. Eccezioni a mano in `agente-indicizzazione/ricerche-escluse.txt`
   (riga = mai, riga con `+` = sempre; un «mai» vince su un «+»); per ora vuoto.

4. **Link corto.** Il pulsante dell'email porta a `/ok/<gettone>`, che il `.htaccess` serve con
   `/approva/index.php` per **riscrittura interna** (nessun redirect). Serve perché Gmail,
   davanti alla query lunga di prima, ci metteva davanti la sua pagina «Redirect Notice».
   Un pulsante solo nell'email («Guarda e decidi»), perché il sì e il no si premono sulla
   pagina. `.htaccess` caricato dopo aver verificato online==git; provato live: `/ok/<finto>`
   → 410, `/ok/x` → 404, `/recensione` → 302 come prima, home 200. **183 prove verdi.**
   Commit `447684e`, unito in `main`.

**Da portare a Maurizio**
- Due scelte fatte da me, da ribaltare in `ricerche-escluse.txt` se non piacciono:
  **«scooter senza patente» (8 impressioni) e «scooter elettrico senza patente e assicurazione»
  (5) restano fuori** — da sole prendono anche chi cerca un cinquantino, anche se abbiamo la
  pagina `/scooter-elettrico-senza-patente-anziani/`; **«coperto»/«con tetto» restano dentro**,
  perché ci abbiamo scritto un articolo apposta.
- La descrizione di `/rivenditori-veleco-italia/` è pronta e verificata ma non proposta (una
  proposta per pagina): con la quarantena di 28 giorni toccherebbe verso il 29/12.

**Punti aperti** (gli stessi di prima): indicizzazione a mano di `/contatti/` e
`/privacy-policy/`; Merchant Center, video di verifica in showroom (solo Maurizio) e reso a 14
giorni che l'API legge ancora vuoto; collegamento Merchant ↔ Ads rimandato; redirect dei vecchi
indirizzi WordPress da approvare; frase «in 3 giorni ti diciamo peso e misure» da confermare
con Valentina.

## 01/12/2026, sera (4) – Prova a secco sulle pagine vere: un difetto trovato e corretto

**Obiettivo.** Prima di mandare la prima email di proposte, provare a secco l'applicazione dei
tre testi scelti sulle pagine vere, senza scrivere niente online.

**Fatto**

1. **Difetto vero trovato.** Due proposte su tre venivano fermate con «Il punto d'inserimento
   compare 3 volte». Causa: su queste pagine il **titolo vive in tre posti** (`<title>`,
   `og:title`, `twitter:title`) e la descrizione in due o tre, quindi il controllo di unicità
   dell'ancora rifiutava sempre i due tipi (`titolo`, `meta-description`) che servono di più
   su una pagina quasi in prima pagina. Era rotta la forma con la **frase nuda**; la forma col
   **tag intero** `<title>…</title>` funzionava già.

2. **Corretto** in `agente-indicizzazione/applica.py`: aggiunte `_zone_testata(html)` (gli
   intervalli dell'elemento `<title>` e di ogni tag `<meta>`) e `occorrenze(html, punto)`, che
   torna quante occorrenze in tutto e quante dentro la testata. Per `titolo` e
   `meta-description`: se stanno **tutte** nella testata si sostituiscono tutte (perché `og:` e
   `twitter:` devono restare uguali al titolo); se una sta nel **corpo** della pagina non si
   sostituisce niente. Per gli altri tipi l'ancora resta unica come prima.
   Sei prove nuove in `prove/prova_applica.py` (classe `TitoloEDescrizione`): **163 prove, tutte
   verdi**. Nota di `LEGGIMI.md` riscritta: la prima versione diceva che il tag intero non si
   può usare, e per il titolo non è vero.

3. **Prova a secco rifatta sulle pagine vere**: titolo con frase nuda PASSA (3 posti cambiati),
   titolo col tag intero PASSA (1 posto), paragrafo prima dell'`<h1` PASSA, descrizione della
   guida `mobility-scooter-cosa-sono` **FERMATA** perché quella frase compare anche nel corpo
   della pagina. Il freno nuovo si comporta come deve.

4. **Commit `67e0c22`** spinto sul ramo e unito in `main`.

**Da portare a Maurizio**
- Manca un **elenco di ricerche da ignorare**: la terza occasione trovata è «scooter elettrico»
  generico sulla home, che il 29/10 avevamo deciso di **non** inseguire («porta chi cerca un due
  ruote»). L'agente non ha modo di saperlo.
- Il suo via sui tre testi preparati, prima di mandare la prima email di proposte.

**Punti aperti** (gli stessi di prima, più sopra): prima email di proposte da guardare a mano
prima di lunedì 7/12; indicizzazione a mano di `/contatti/` e `/privacy-policy/`; Merchant
Center, video di verifica in showroom e reso a 14 giorni; frase «in 3 giorni ti diciamo peso e
misure» da confermare con Valentina.

## 01/12/2026, sera (3) – Agente armato: codice letto, prompt riscritti, primo giro vero

**Obiettivo.** Chiudere l'ultimo passo: leggere il codice recuperato con occhi miei e armare
le due attività pianificate, finora costruite ma spente.

**Fatto**

1. **Connettori verificati.** L'attività settimanale (`trig_019Uezqws1JGS5zwAm1oqM1F`) adesso
   porta **Hostinger, Gmail, Notion e Slack** (prima nessuno); la giornaliera li aveva già.
   Entrambe abilitate. Repository raggiungibile: la giornaliera dell'1/12 è girata su `main` e
   ha chiuso bene.

2. **Codice letto riga per riga** (`applica.py`, `proposte.py`, `occasioni.py`, `posta.py`,
   `esecuzione.py`, i due ritmi). Regge. I freni ci sono davvero: il testo approvato si applica
   byte per byte, l'impronta della pagina blocca una modifica fatta nel frattempo, le cifre si
   ricontrollano al momento di applicare, l'ancora deve comparire una volta sola, il controllo
   delle perdite guarda titolo, h1, link, immagini, dati strutturati, canonical, noindex e il
   15% delle parole. `in_chiaro` scioglie le entità HTML prima di cercare i prezzi, quindi
   «2.200 &euro;» viene riconosciuto come prezzo: dettaglio che sul nostro sito serve davvero.
   Se Search Console non risponde, il settimanale non propone niente invece di concludere «non
   c'è nulla da fare».

3. **Tre cose trovate, scritte in `LEGGIMI.md`** (sezione «Tre dettagli che si scoprono solo
   leggendo il codice»):
   - `titolo` e `meta-description` **sostituiscono il testo, non il tag**: `<meta …>` nel testo
     fa rifiutare la proposta. Il `punto` è la frase vecchia nuda, il `testo` quella nuova.
   - **L'impronta della pagina è sul file locale, non su quello online**: Python non vede il
     server. Se qualcuno modifica una pagina a mano su Hostinger, il controllo non lo vede. Per
     questo il prompt della giornaliera impone, prima di ogni caricamento, di confrontare la
     versione online con `git show HEAD:<percorso>` e di non caricare niente se differiscono.
   - **Gli esiti vanno passati col nome del file**: `approva/index.php` scrive solo `ident`,
     `impronta`, `risposta`, `quando`. Il campo `file` lo aggiunge la sessione, altrimenti
     `esiti-letti.json` non funziona e ogni mattina ricompare la stessa nota.

4. **Primo giro vero, in sola lettura**: `settimanale.py --occasioni` ha letto Search Console e
   trovato **157 occasioni**, scegliendone tre. La seconda è un ritrovamento concreto: la pagina
   `/rivenditori-veleco-italia/` sta in **posizione 2,8** per «veleco rivenditori» con 92
   impressioni e **1 solo clic**, e la parola «rivenditori» **non compare in nessun punto
   leggibile** — sta solo dentro gli indirizzi (canonical, og:url, un link nel piè). Titolo e H1
   dicono «Dove comprare». Verificato a mano, non è un falso positivo.

5. **I due prompt riscritti e messi nelle attività.** Via la regola «non modificare mai il
   sito», che era superata; via il ramo fisso `claude/laughing-wozniak-q8lzcp` (ogni sessione
   usa il ramo che le viene assegnato, poi unisce in `main`).
   - **Settimanale**: le proposte per prime (l'ispezione è lenta e i gettoni non si
     rigenerano), poi il controllo di sempre. Due email distinte: quella delle proposte coi
     pulsanti, e il resoconto tecnico.
   - **Giornaliera**: legge `approva/esiti/`, esegue, **confronta online contro git prima di
     caricare**, carica, conferma, IndexNow, commit e unione in `main`.

**Stato.** L'agente è armato. Prossima partenza: giornaliera **2/12 alle 7:00** (senza sì da
eseguire non farà niente di nuovo), settimanale **lunedì 7/12 alle 7:20**, che manderà la prima
email di proposte.

**Punti aperti**
- La prima email di proposte non l'ha ancora vista nessuno: conviene far girare il settimanale
  a mano prima di lunedì e guardarla.
- Richiesta di indicizzazione a mano per `/contatti/` e `/privacy-policy/`: non fatta.
- Merchant Center: resta il video di verifica in showroom, solo Maurizio. E il reso a 14 giorni
  che il pannello non ha salvato.
- Frase in sospeso da confermare con Valentina: «in 3 giorni ti diciamo peso e misure».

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

