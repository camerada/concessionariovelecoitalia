# HANDOFF – concessionariovelecoitalia

Passaggi di consegne del progetto, dal più recente. Li scrive Claude con la skill handoff (a mano scrivendo "handoff", o in automatico oltre i 300.000 token).

## 01/12/2026 17:15 – Compito 1 costruito e portato attraverso cinque giri di correzione

**Obiettivo**
Compito 1 del piano: il registro dei fatti (`seo/fatti.json`) e il controllo che ne fa valere le regole (`agente-indicizzazione/fatti.py`), cioè l'unica barriera fra l'agente automatico e le pagine pubbliche del sito.

**Contesto**
Esecuzione a sottoagenti partita: un implementer fresco per compito, un revisore fresco dopo. Il compito 1 è l'unico affrontato in questa tornata, perché la revisione ha trovato buchi veri a ogni giro e ognuno ne ha aperti altri. **Dopo la compattazione l'utente non ha scritto: nessuna nuova decisione sua in questa tornata.**

**Decisioni mie in questa tornata** (tutte registrate nel ledger come `Ruling:`, da correggere se non vanno)
- Il confronto fra testo vecchio e nuovo passa da **insieme di valori** a **sequenza ordinata** (`difflib.SequenceMatcher`), su **tutto il testo** e non per blocco: con l'insieme, uno scambio fra due valori registrati (2.200 ↔ 2.850), una duplicazione o una riga spostata altrove nella pagina passavano senza approvazione.
- La finestra di contesto intorno a un numero **non si spezza** più a fine riga né sul punto di «art. 5»: 200 caratteri prima e 80 dopo, nel testo con i tag svuotati. Più larga = blocca di più = verso giusto.
- **Rovesciata** la regola sulle unità di prosa: un numero in `anni`/`mesi`/`giorni` è un dato da registrare **salvo** poche forme d'età elencate (solo `anni`, solo fra 50 e 110). Conseguenza voluta: «In 3 giorni ti diciamo peso e misure» ora si ferma, ed è giusto, perché CLAUDE.md vieta di scrivere i tempi di consegna sulle pagine.
- `controlla_modifica` si accorge **da sé** del cambio di valore di un campo dei dati strutturati (`"price": "2200"` → `"2850"`), senza che il chiamante dichiari il campo: era l'ultimo modo per cui un prezzo andava online senza approvazione.
- Giro 5 dispacciato a un **implementer fresco su opus** e non al solito: il difetto è nei dati che il solito implementer ha scritto, e l'ha riprodotto venti volte di fila.

**Stato attuale**
- Sette commit sul ramo `claude/gifted-archimedes-hxjkb6`, tutti pushati: `7602951`+`ec74b29` (compito realizzato, 33 prove), `97e3b24` (pesi dell'autonomia al manuale), `8f5ede4` (giro 1, 48), `f06a462` (giro 2, 56), `3d372a3` (giro 3, 62), `c5cf498` (giro 4, 69).
- Registro a **57 dati**, 4 affermazioni, 4 omissioni, 15 unità, 18 campi strutturati. Invariante tenuta: ogni riga di ogni `.html` e `.js` di `public_html/` passa il controllo, con una sola riga fuori registro (il commento con «90 giorni» nella pagina Prezzi, omissione voluta).
- **Giro 5 in corso** (in background): legare ognuna delle 20 voci `altro-*` al suo modello, perché oggi dicono tutte «dato di un altro modello» senza contesto, e quindi `40-60 km` (Cristal e ZT63) è una forma lecita accanto al Faster, che fa 45-60 km. Difetto trovato leggendo il registro, non da un revisore.
- Compiti 2-11: **nessuna riga scritta**.

**Materiali**
- `agente-indicizzazione/fatti.py`, `agente-indicizzazione/prove/` – il controllo e le prove (`python3 -I agente-indicizzazione/prove/tutte.py`)
- `seo/fatti.json` – il registro
- `docs/superpowers/plans/2026-12-01-agente-indicizzazione-azioni.md` – il piano, 11 compiti
- `.superpowers/sdd/2026-12-01-agente-indicizzazione-azioni/` – ledger, brief, rapporti e pacchetti di revisione (git-ignorato)

**Punti aperti**
- **`seo/fatti.json` va approvato da Maurizio**, in forma leggibile e non come JSON: è la legge di tutto quello che l'agente scriverà, e un numero sbagliato lì finisce online. Nessun compito che scrive sul sito parte prima.
- Da portare nel dispaccio del compito 8: `serve_approvazione` **senza** il parametro `campo` torna sempre «non serve approvazione», quindi chi modifica una pagina deve passare il campo toccato.
- La correzione dei pesi in `guida/autonomia` (116/100 kg) è **da caricare sul server**: online c'è ancora la versione vecchia.
- Frase da chiarire con l'utente: se «in 3 giorni ti diciamo peso e misure» gli va bene sul sito, va nel registro come fatto approvato, non aggirata nel codice.
- Video di verifica del Merchant Center: solo Maurizio, in showroom. Indipendente da tutto il resto.

**Prossimi passi**
1. Rapporto del giro 5, poi ri-revisione scoperta su giri 4 e 5 insieme.
2. Chiuso il compito 1, far approvare il registro a Maurizio in forma leggibile.
3. Compiti 2-8, poi il 9 (tre ritmi e launchd), poi l'11 (pulsanti), poi il 10 (guardiano).
4. Revisione finale di tutto il ramo, poi `superpowers:finishing-a-development-branch`.
5. Maurizio: clone sul Mac, `~/.veleco/ambiente.sh` con le chiavi, prova a mano, `launchctl`.

## 01/12/2026 notte (2) – Piano scritto, approvazione dall'email con un clic

**Obiettivo**
Scrivere il piano di costruzione dell'agente che agisce e partire con l'esecuzione a sottoagenti.

**Decisioni prese (da Maurizio, in questa tornata)**
- **Esecuzione a sottoagenti**: un sottoagente fresco per ogni compito, un revisore fresco prima del compito dopo.
- **L'email deve portare pulsanti cliccabili** per confermare quello che l'agente propone, comprese le cose che ritiene da migliorare ma che non fanno parte del suo programma: «così le fa in automatico».
- **Criterio del clic**: «basta che mi spieghi cosa fa e se ritengo lo approvo». Vale per ogni categoria, prezzi e condizioni compresi. In cambio l'email porta, per ogni riga che cambia, il testo di prima e quello di dopo **scritti per intero**, e una riga marcata quando si tocca un dato commerciale. La mia proposta di tenere prezzi e condizioni solo su GitHub col diff è stata superata da questa.

**Scelte mie (da correggere se non vanno)**
- La pagina di conferma è in **due passaggi**: il pulsante dell'email porta a una pagina che ripete la spiegazione con un solo «Confermo», e solo quel passaggio scrive. Non è una cautela in più: i client di posta e gli antivirus aprono i link da soli per controllarli, quindi un link che approva al primo caricamento si approverebbe da sé, in silenzio.
- Codice usa-e-getta per proposta, scadenza a 7 giorni, risposte scritte **fuori da `public_html`** (come faceva `invia.php` della pagina delle domande) e lette dall'agente via `ssh came`, senza nessun secondo endpoint pubblico.
- Il ritmo mensile parte il giorno 1 alle 7:40 (il progetto prevedeva due ritmi, i `.plist` sono tre).

**Stato attuale**
- `docs/superpowers/plans/2026-12-01-agente-indicizzazione-azioni.md`, **1431 righe, 11 compiti**. L'undicesimo è quello dei pulsanti e delle proposte.
- Tre commit sul ramo `claude/gifted-archimedes-hxjkb6`, tutti pushati.
- **Nessuna riga del codice dell'agente è ancora scritta.** L'esecuzione a sottoagenti non è partita.

**Materiali**
- `docs/superpowers/plans/2026-12-01-agente-indicizzazione-azioni.md` – il piano
- `docs/superpowers/specs/2026-12-01-agente-indicizzazione-azioni-design.md` – il progetto approvato

**Punti aperti**
- Le prove si lanciano con `python3 -I agente-indicizzazione/prove/tutte.py`, **non** con `unittest discover`: nel container non c'è pytest e i metodi si chiamano `prova_*`, che unittest da solo non raccoglie.
- `seo/fatti.json` non esiste ancora: niente che scrive sul sito parte prima che Maurizio l'abbia approvato.
- Video di verifica del Merchant Center: solo Maurizio, in showroom. Indipendente da tutto il resto.

**Prossimi passi**
1. Esecuzione a sottoagenti dal compito 1 (lanciatore delle prove, `seo/fatti.json`, `fatti.py`).
2. Far approvare `seo/fatti.json`.
3. Compiti 2-8, poi l'11 (pulsanti), poi il 9 (i tre ritmi e launchd), poi il 10 (guardiano).
4. Maurizio: clone sul Mac, `~/.veleco/ambiente.sh`, prova a mano, `launchctl`.

## 01/12/2026 notte – Progetto dell'agente APPROVATO, si passa al piano

**Obiettivo**
Trasformare l'agente di indicizzazione da strumento di sola analisi (guarda e manda un'email) ad agente che compie azioni concrete sul sito, sui motori e nel browser.

**Contesto**
Dopo la diagnosi del Merchant Center (chiusa: nel feed non c'è un solo problema, manca solo il video di verifica) sono state decise le ultime questioni aperte del progetto. Maurizio ha dato il via con «parti».

**Decisioni prese (da Maurizio, in questa tornata)**
- **Progetto approvato.** Parola sua: «parti».
- **Google Ads rimandato**: «Al momento non serve Google Ads, lo facciamo dopo.» Resta il Keyword Planner in sola lettura, che non chiede né API né developer token.
- **Merchant Center fuori dall'agente**: «non è determinante, è una cosa in più per visibilità… indicizziamo meglio le pagine, poi ci lavoriamo». La condizione che aveva posto — «a meno che il Merchant Center non ci dia delle keyword» — è stata verificata: i report della Merchant API danno titoli di prodotto e marche della concorrenza (Wimed, VEVOR, CityCoco…), **non frasi di ricerca**. Non si realizza, quindi il Merchant resta fuori.
- **Tre ritmi, non uno** (sostituisce «una modifica al giorno, tre a settimana»): giornaliero tecnico che agisce subito sui guasti; settimanale che **legge e accumula senza toccare niente**; mensile che fa l'infornata di modifiche ai contenuti. Motivo: con 19-36 clic a settimana la differenza settimana su settimana è rumore, e Google impiega una-tre settimane a rivalutare una pagina. Confronti sempre a 28 giorni contro i 28 precedenti.
- **Lettura delle pagine senza vincoli**: «le può leggere tutte, tanto non le fa». Resta la distinzione fra leggere (libero) e **agire**, che è limitato a Search Console e Google Ads.
- **Chrome vero, non dedicato**: si usa il Chrome di tutti i giorni, con le sue sessioni Google già dentro. Il Mac è sempre acceso e non va in stop.

**Stato attuale**
- `docs/superpowers/specs/2026-12-01-agente-indicizzazione-azioni-design.md` portato a 439 righe e allineato: stato «approvato», vincoli riscritti (AppleScript invece di porta di debug e Playwright), sezione del ritmo riscritta con i tre ritmi, sezione del browser riscritta, tabella delle impostazioni sul Mac corretta.
- Verificato sul Mac l'1/12 che le tre schede utili (Search Console Veleco, Google Ads camecomunicazione, profilo Google) si leggono con `chrome-scheda.applescript`, che trova la scheda in qualsiasi finestra.
- **Nessuna riga del codice dell'agente è ancora scritta.**

**Materiali**
- `docs/superpowers/specs/2026-12-01-agente-indicizzazione-azioni-design.md` – il progetto approvato
- `seo/azioni-web-01-12-2026.md` – azioni A/B/C, con i blocchi da incollare in Claude su Chrome
- `report/strumenti/merchant.py` – stato conto, avvisi, prodotti per codice e gravità
- `agente-indicizzazione/` – l'agente attuale, di sola analisi
- Sul Mac: `/Users/mauri/claude-access/veleco/chrome-scheda.applescript` (trova la scheda in qualsiasi finestra ed esegue JS) e `chrome-elenco.applescript`

**Punti aperti**
- `seo/fatti.json` non esiste ancora. È il primo passo della costruzione: senza il registro dei fatti approvato, l'agente non può scrivere una riga sul sito.
- **Video di verifica dell'attività** sul Merchant Center: solo Maurizio, in showroom. Unica cosa che sblocca i due Faster. Google non chiede documenti, solo il video.
- Reso a 14 giorni: impostato nel pannello ma l'API legge ancora `policy: {}`. Da ricontrollare.
- Collegamento Merchant ↔ Google Ads: rimandato, non serve finché non si fa pubblicità.
- Redirect dei vecchi indirizzi WordPress: proposta a priorità bassa, da approvare.
- Connettore Gmail sulle due attività pianificate cloud: da attivare una volta su claude.ai.

**Prossimi passi**
1. Piano di costruzione con `superpowers:writing-plans`.
2. `seo/fatti.json` compilato e fatto approvare.
3. File dell'agente: istruzioni dei tre ritmi, `.plist` di launchd, script di avvio con log, blocco anti-sovrapposizione, `~/.veleco/permessi.json`, `mac/chrome-scheda.applescript` nel repo.
4. Maurizio: clone sul Mac, `~/.veleco/ambiente.sh` con le chiavi, prova a mano, poi `launchctl`.
5. In parallelo e indipendente: il video di verifica in showroom.

## 01/12/2026 sera – Merchant letto dall'API, due scoperte sull'indicizzazione

**Obiettivo**
Chiudere le azioni web in sospeso (Merchant Center in testa) prima di scrivere le regole dell'agente che agisce.

**Fatto in questa tornata**
- **Progetto Cloud registrato senza passare dal pannello**: `POST accounts/v1/accounts/644395007/developerRegistration:registerGcp` con `{"developerEmail": "mcamerada@gmail.com"}` → `gcpIds: ["279492594965"]`. Esiste solo `v1` (v1beta dà 404). Poi Maurizio ha dato all'account di servizio il ruolo **API developer** dal pannello: Google vuole almeno un utente *verificato* con quel ruolo, altrimenti risponde 401 anche a progetto registrato.
- **Merchant Center ora leggibile da qui**: `python3 -I report/strumenti/merchant.py`. Lo strumento ora raggruppa i problemi per codice e gravità (prima due avvisi sembravano venti).
- **Esito della diagnosi, definitivo: nel feed non c'è un solo problema.** I due Faster hanno due avvisi. (1) `verification_required` DISAPPROVED su **tutte** le destinazioni, schede gratuite comprese: è l'unica cosa che tiene i prodotti fuori da Google. (2) `personal_hardships_policy_violation` solo su DISPLAY_ADS, DEMAND_GEN_ADS e DEMAND_GEN_ADS_DISCOVER_SURFACE, **non** su Shopping né sulle schede gratuite: è la policy sulla pubblicità personalizzata che Google applica agli ausili per la mobilità. **Non si inseguie**: l'unico modo di toglierla sarebbe nascondere a chi serve lo scooter.
- **IndexNow**: la chiave era già online. Segnalate `/contatti/` e `/privacy-policy/` → Bing 200, Yandex 200.
- Aggiornati `CLAUDE.md`, `seo/merchant-center.md` (due sezioni nuove e corretta la riga dell'8/11 su «Free shipping»: la consegna compresa non scade, scadono solo i tre accessori) e il progetto dell'agente (sezione «IndexNow: non solo le pagine cambiate»).
- Creato `seo/azioni-web-01-12-2026.md`: azioni divise in A (solo Maurizio), B (posso io nel browser), C (blocchi pronti da incollare in Claude su Chrome).

**Due scoperte da riferire**
1. **`/contatti/` non è orfana.** La nota del 30/11 era sbagliata: **26 pagine** del sito la linkano, home compresa. La proposta di aggiungere un link interno, in attesa del via, **è inutile**. Lo stato «Discovered – currently not indexed» è una scelta di Google, non un problema di collegamenti.
2. **Vecchi indirizzi WordPress che danno 404.** Google arriva a `/contatti/` da `/scooter-disabili-anziani/` e da `/shop/veleco-cristal-3-ruote-anziani-disabili/?add-to-cart=5974`: tutti e due 404. Il `.htaccess` copre `^shop/?$` esatto ma non `^shop/.*`. **Però**: in 480 giorni di Search Console nessuno di questi vecchi indirizzi ha una sola impressione (l'unico fuori sitemap è `http://` della home, 1 impressione). Quindi il redirect 301 serve a non far sprecare scansioni a Google, non a recuperare traffico: priorità bassa, da approvare.

**Punti aperti**
- **Reso a 14 giorni: non risulta salvato.** Maurizio ha impostato nel pannello «Window 14 days» e la Policy url con `#recesso`, ma dopo oltre cinque minuti l'API restituisce ancora `policy: {}` e `returnPolicyUri` senza l'ancora. Da ricontrollare nel pannello (`/mc/returnpolicies/adsorganic/standard/edit?a=644395007&policyId=9470088181`): forse il salvataggio è stato rifiutato da un campo obbligatorio. La Merchant API v1 non ha il PATCH, quindi da qui non si può scrivere.
- **Verifica dei dati dell'attività**: solo Maurizio, video in showroom (martedì-sabato 10-20). È l'unica cosa che sblocca i due Faster.
- *Shipping cost* «Incomplete» nello Store quality: la spedizione è completamente dichiarata nell'API, quindi è probabile che sia il punteggio senza dati (0 prodotti approvati). Pulsante «Fix» non ancora aperto.
- Richiesta di indicizzazione di `/contatti/` e `/privacy-policy/` in Search Console: non fatta. Il deep link `/search-console/inspect?...` dà 404, il «Controlla URL» si usa dal campo in cima alla pagina. Resta a Maurizio col blocco C2.
- Il progetto dell'agente **non è approvato**. Nessuna riga del codice nuovo scritta.
- `seo/fatti.json` non esiste ancora.

**Nota tecnica**
Il Chrome del Mac si pilota solo con questa forma di comando (il `cd … && osascript …` viene negato):
`osascript /Users/mauri/claude-access/veleco/chrome-leggi.applescript "https://…"`
`osascript /Users/mauri/claude-access/veleco/chrome-leggi.applescript "ATTIVA" "<JS corto>"`
JS corto e senza IIFE. Tutto ciò che clicca pulsanti o tocca permessi viene bloccato a tratti.

**Prossimi passi**
1. Far ricontrollare a Maurizio il salvataggio dei 14 giorni sul reso.
2. Verifica dei dati dell'attività sul Merchant Center (solo lui).
3. Richiesta di indicizzazione delle due pagine (blocco C2).
4. Decidere sul redirect dei vecchi indirizzi WordPress (priorità bassa).
5. Far approvare il progetto dell'agente, poi il registro dei fatti.
6. Solo dopo: piano con `superpowers:writing-plans` e costruzione.

## 01/12/2026 – Agente che agisce: progetto scritto, azioni web in corso

**Obiettivo**
Trasformare l'agente di indicizzazione da strumento di sola analisi (guarda e manda un'email) ad agente che compie azioni concrete: modifica il sito per far salire le pagine, segnala le pagine ai motori, chiede l'indicizzazione nel browser, controlla e ottimizza il Merchant Center. Deve girare da solo e chiedere il via solo per i dati commerciali.

**Contesto**
Maurizio ha chiesto di fare prima, nel browser, le azioni manuali che sono in sospeso (Merchant Center in testa) e solo dopo di scrivere le regole dell'agente. Il Mac (Mauris-Air.fritz.box) è sempre acceso con Chrome aperto; questa sessione è collegata alla cartella `claude-access`.

**Decisioni prese (da Maurizio)**
- Tutto sul Mac: `launchd` avvia Claude dal terminale. Niente cervello nel cloud.
- Il repo su GitHub resta la memoria del sito e il canale di approvazione (si approva unendo il ramo, anche dal telefono).
- Regola unica sui testi: «può togliere o mettere le informazioni per perseguire l'obiettivo ma non può modificare le informazioni». Compone come vuole, non altera mai un valore (mai 2.300 € al posto di 2.200 €).
- Testi nuovi: solo fatti già nel repo. Riformula e riorganizza, non afferma niente di nuovo.
- Prezzi, consegna e condizioni contrattuali: notifica e sua approvazione.
- Verifica ogni giorno, modifiche quando servono.
- Merchant Center entra fra le cose che l'agente controlla.
- Ogni azione deve essere motivata: «deve avere un senso quello che fa».
- Dati strutturati: da approvare e da provare.

**Stato attuale**
- Progetto scritto, riesaminato da un revisore e pushato: `docs/superpowers/specs/2026-12-01-agente-indicizzazione-azioni-design.md` (385 righe), ramo `claude/gifted-archimedes-hxjkb6`, 3 commit. **Non ancora approvato da Maurizio.**
- Scoperta tecnica: il Chrome del Mac si pilota con AppleScript (`osascript`), non con la porta di debug, e si lavora sul profilo vero con le sessioni Google. Strumento riusabile: `/Users/mauri/claude-access/veleco/chrome-leggi.applescript`.
- Diagnosi Merchant Center completata nel browser (sotto).
- **Bloccato ora**: l'esecuzione di `osascript` sul Mac è stata negata dal classificatore della modalità automatica. Serve che Maurizio autorizzi il comando quando appare, o che incolli lui le istruzioni in Claude su Chrome.

**Materiali**
- `docs/superpowers/specs/2026-12-01-agente-indicizzazione-azioni-design.md` – il progetto
- `agente-indicizzazione/` – `comune.py`, `giornaliero.py`, `settimanale.py`, `resoconto.py`, `LEGGIMI.md`, `stato/storico.jsonl`
- `report/strumenti/merchant.py` – pronto, si ferma e spiega che il progetto Cloud non è registrato
- `/Users/mauri/claude-access/veleco/chrome-leggi.applescript` (sul Mac)
- Merchant Center conto **644395007**: problemi del conto `https://merchants.google.com/mc/products/diagnostics/accountissues?a=644395007`
- Guida registrazione developer: `https://developers.google.com/merchant/api/guides/quickstart/direct-api-calls#step_1_register_as_a_developer`

**Punti aperti**
- **Il blocco vero del Merchant Center**: «Business details not verified — Prevents all products from showing in Italy». Google vuole verificare l'attività e le persone che la gestiscono, altrimenti sospende il conto. Il pulsante *Verify now* non risponde a un clic programmato: serve la mano di Maurizio, e riguarda documenti d'identità, quindi non va fatto al posto suo. Lo store è già Verified e Claimed e i dati dell'attività sono completi.
- Progetto Cloud `veleco-italia` (279492594965) da registrare come developer nella scheda Merchant: finché manca, l'agente è cieco sul Merchant (errore 401 «not registered with the merchant account»).
- Avviso minore: nessun account Google Ads collegato.
- `aggregateRating` non si inventa: le 8 recensioni a 5,0 sono sull'attività, non sul prodotto. Da proporre: raccogliere recensioni di prodotto.
- `deliveryTime`: Google lo segnala mancante, ma il 4/11 si è deciso di non metterlo. È il caso che ha fatto nascere la parte «omissioni deliberate» del registro dei fatti.
- `seo/fatti.json` non esiste ancora: va compilato e approvato una volta, perché diventa la legge di quello che l'agente scriverà.
- Da fare a mano da Maurizio, una volta: `~/.veleco/ambiente.sh` (permessi 600) con la chiave di servizio Google e quella SMTP Brevo (la mette lui), `gh auth login`, registrazione del progetto Cloud, e `claude apply-project-settings` sul Mac.
- `/contatti/` è «sconosciuto a Google» e `/privacy-policy/` «rilevata, non indicizzata»: richiesta di indicizzazione da fare a mano in Search Console.

**Prossimi passi**
1. Dare a Maurizio l'elenco delle azioni web da fare adesso, con le istruzioni pronte da incollare in Claude su Chrome.
2. Verifica dei dati dell'attività sul Merchant Center (solo lui).
3. Registrare il progetto Cloud nella scheda Merchant, poi riprovare `python3 -I report/strumenti/merchant.py`.
4. Chiedere l'indicizzazione di `/contatti/` e `/privacy-policy/` in Search Console.
5. Far approvare il progetto dell'agente, poi il registro dei fatti.
6. Solo dopo: scrivere il piano (skill `superpowers:writing-plans`) e costruire.

## 30/11/2026 13:30 – Agente di indicizzazione in funzione

**Obiettivo**
Avere un controllo automatico dell'indicizzazione del sito, che gira da solo e manda un resoconto a info@camecomunicazione.it.

**Contesto**
Chiesto da Maurizio il 30/11: controllo leggero ogni giorno alle 7:00, controllo completo il lunedì. Regola sua: «non modificare il sito da solo: segnala e proponi, la correzione la applico io»; e «non richiedere l'indicizzazione della stessa pagina più volte se non è cambiata».

**Decisioni prese (da Maurizio)**
- Costruire l'agente con le attività pianificate di Claude Code, non con cron sul Mac (il Mac alle 7:00 è spento).
- L'agente non tocca il sito: segnala e propone.

**Stato attuale**
Fatto e in `main`. Cartella `agente-indicizzazione/` con `comune.py`, `giornaliero.py`, `settimanale.py`, `resoconto.py`, `LEGGIMI.md`, storico in `stato/storico.jsonl`.
Attività pianificate nell'ambiente cloud:
- «Veleco: indicizzazione, controllo giornaliero» — `trig_015hPztDEhEkyZ1XkyGSGMXD` — ogni giorno 7:00 (Europe/Rome)
- «Veleco: indicizzazione, controllo settimanale» — `trig_019Uezqws1JGS5zwAm1oqM1F` — lunedì 7:20

Prima esecuzione reale: 24 pagine in sitemap, tutte 200, nessun redirect, nessun noindex, robots.txt pulito. 22 indicizzate su 24.
- `/contatti/` → «Discovered, currently not indexed»: nata orfana l'8/11, nessun link interno la punta.
- `/privacy-policy/` → «URL is unknown to Google».
Clic 18 contro 23 la settimana prima (−21,7%), impressioni 1.395 (−4,7%), posizione media 10,8: con questi numeri è probabilmente rumore, l'agente segnala solo sotto il −30%.

**Materiali**
- `agente-indicizzazione/LEGGIMI.md` – come funziona, cosa controlla, come si lancia a mano
- `agente-indicizzazione/stato/storico.jsonl` – una riga per controllo
- `public_html/61862ab8789f7300e8da75ab601b1de3.txt` – chiave IndexNow, creata in locale, **non ancora online**
- `DA-FARE-ADESSO.md` – quello che resta aperto

**Punti aperti**
- Connettore Gmail sulle due attività pianificate: le attività create da qui non se lo portano dietro. Da aprire su claude.ai e attivare Gmail, una volta sola. Finché non c'è, i controlli girano ma il resoconto non parte per posta.
- Connettore Hostinger da riautorizzare, per caricare il file della chiave IndexNow.
- Merchant Center: account **sospeso** per «Unverified Business Details». Serve la verifica video in showroom (QR da inquadrare con lo smartphone loggato, ripresa unica: strada e insegna al 20r, scooter e bancone, accesso al retro). Solo Maurizio, da martedì a sabato 10–20. Blocca i due Faster su Google.
- Limite da ricordare: l'Indexing API di Google vale solo per annunci di lavoro ed eventi. Per le pagine normali la richiesta di indicizzazione resta un clic a mano in Search Console; IndexNow serve a Bing e Yandex.
- Proposta in attesa di risposta: aggiungere un link interno a `/contatti/` (è la correzione per la prima delle due pagine non indicizzate).

**Prossimi passi**
1. Aspettare il via di Maurizio sul link interno a `/contatti/`.
2. Verifica video Merchant Center (solo Maurizio, in showroom).
3. Attivare Gmail sulle due attività pianificate.
4. Riautorizzare Hostinger e caricare il file della chiave IndexNow.
5. Report di novembre l'1–2 dicembre: `python3 -I report/strumenti/dati-google.py 2026-11-01 2026-11-30`.
