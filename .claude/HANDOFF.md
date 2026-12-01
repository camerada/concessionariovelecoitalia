# HANDOFF – concessionariovelecoitalia

Passaggi di consegne del progetto, dal più recente. Li scrive Claude con la skill handoff (a mano scrivendo "handoff", o in automatico oltre i 300.000 token).

## 01/12/2026, sera – Cambio di rotta: l'agente propone e non decide

**Obiettivo**
Un agente che fa salire le pagine nelle ricerche lavorando sulle **parole chiave**: legge i dati, capisce che cosa la gente cerca, e **sottopone una proposta a Maurizio**. Non scrive sul sito.

**Decisioni dell'utente in questa tornata** (sono due messaggi suoi, e cambiano l'impianto)
1. «Tutto questo lavoro mi sembra un po' esagerato», «mi stai un po' andando fuori rotta». L'agente **non deve scrivere né ragionare su prezzi e dati tecnici**: sono già sul sito. Deve lavorare sulle parole chiave, che «non parlano di prezzi, ma sono pensieri della gente che cerca», e «scrivere eventualmente delle frasi all'interno o i titoli» che permettano l'indicizzazione.
2. **«Partiamo da un altro presupposto: tutto questo documento, tutta questa roba la cancelliamo. L'agente fa un'analisi della situazione, tira giù una proposta e me la sottopone. Quindi non decide niente. Partiamo da questo, vediamo come funziona e poi semmai lo lasciamo decidere.»**

**Conseguenza: cade tutto l'impianto costruito per far scrivere l'agente da solo**
- `seo/fatti.json` (il registro dei 58 dati), `agente-indicizzazione/fatti.py` e le 92 prove: erano il freno fra l'agente e le pagine. Se non scrive, non serve un freno.
- La pagina del registro da approvare (artifact https://claude.ai/artifact/Qb7Y58fhL3cGx86gUZnLPr): non serve più l'approvazione.
- Del piano a 11 compiti restano 4: leggere le parole chiave da Search Console, scrivere la proposta, mandare l'email, far girare i tre ritmi sul Mac. Cadono: pubblicazione non interattiva (5), approvazioni su GitHub (6), pulsanti cliccabili nell'email (11), guardiano nel cloud (10).
- **Niente è ancora stato cancellato**: aspetto il via, perché sono dieci commit del ramo.

**Stato attuale**
- Ramo `claude/gifted-archimedes-hxjkb6`, HEAD `fb86791`, pushato. Ultimo commit utile: il contesto del dato sul freddo diventa la frase «la batteria rende sensibilmente meno» (con «batteria», prosa comune, passava «supera pendenze di 5 gradi con la batteria carica», che è falsa: la pendenza è 17°). 92 prove verdi, invariante del sito a 13 righe.
- In `git stash`: il taglio a metà di `controlla_modifica` (regola «solo aggiunte»), **sospeso**. Se l'agente non scrive, si butta con il resto.
- Letta la ricerca sui progetti SEO open source (doc di Claude Docs, artifact `4xb4pwK12jtoiftV9aggNs`). Quello che resta valido nel nuovo impianto: i **quattro gruppi di query** di Search Console da cui nascono le proposte (quasi-prima-pagina 5–20, domande, in crescita +50%, scoperte senza pagina), punteggio impressioni × opportunità; «query per cui la pagina compare ma che non nomina mai» (iannuttall) = la fonte dei paragrafi nuovi; una sola parola chiave principale per pagina; una sezione per gruppo di query, mai una pagina per query; **registro delle proposte con lo stato «scartata + motivo»**, così il ritmo settimanale non ripropone ciò che Maurizio ha già rifiutato; osservazione di 28 giorni dopo ogni modifica, senza ritocchi; soglie tarate sui numeri piccoli (20–40 clic a settimana).

**Punti aperti**
- **Domanda fatta a Maurizio, in attesa**: il clic su «Richiedi indicizzazione» in Search Console e il ping IndexNow a Bing sono azioni che non cambiano il sito. Si tengono o diventano anche quelli una voce nell'email?
- La correzione dei pesi in `guida/autonomia` (116/100 kg) è ancora **da caricare sul server**.
- Video di verifica del Merchant Center: solo Maurizio, in showroom. Indipendente.

**Prossimi passi**
1. Via libera di Maurizio: cancellare registro, controllo, prove e la parte del piano che non serve più.
2. Riscrivere il progetto e il piano sul nuovo presupposto (4 compiti), e farli approvare.
3. Costruire: lettura delle parole chiave, proposta scritta, email, tre ritmi sul Mac.

## 01/12/2026, dopo la seconda compattazione – Compito 1 al sesto giro, ri-revisione in corso

**Obiettivo**
Chiudere il compito 1 del piano: il registro dei fatti `seo/fatti.json` e il controllo `agente-indicizzazione/fatti.py`, l'unica barriera fra l'agente automatico e le pagine pubbliche.

**Contesto**
Dalla sezione precedente: una ri-revisione scoperta su opus dei giri 4 e 5 ha trovato quattro difetti importanti e nessun critico. Sono stati corretti in un sesto giro chirurgico (concesso da me: i giri 4 e 5 erano allargamenti d'ambito che avevo ordinato io, non tentativi falliti, quindi il tetto di cinque giri non era esaurito sui rilievi veri). **L'utente non ha scritto in questa tornata: nessuna nuova decisione sua.**

**Decisioni prese (dall'utente, nelle tornate precedenti e ancora valide)**
- **I dati tecnici non si toccano.** L'agente può aggiungere paragrafi e titoli per le parole chiave a coda lunga, ma non riscrive i numeri già confermati sulle pagine.
- Peso del Faster = quello del manuale: 116 kg piombo, 100 kg litio.

**Decisioni mie in questa tornata** (nel ledger come `Ruling:`, da correggere se non vanno)
- **Niente vincolo sulle grandezze nel codice.** `Il Veleco Faster costa 1.880 €` passa il controllo, perché 1.880 € è un prezzo registrato (quello di Amazon). Si chiude al chiamante e non nel controllo: **il testo nuovo scritto dall'agente non contiene nessuna cifra con unità**, né tecnica né di prezzo. Un paragrafo che ha bisogno di una cifra va nell'infornata mensile con approvazione. Da portare nei dispacci dei compiti 8 e 9.
- **L'agente non scrive dentro i blocchi delle specifiche né dentro i dati strutturati**, per nessun motivo: li tocca solo una persona.
- Le 9 righe `<ul class="specs">` di `modelli-veleco` che si fermano **restano ferme**: il nome del mezzo sta nell'`<h3>` oltre 160 caratteri sopra, fuori da qualunque finestra ragionevole.

**Stato attuale**
- Nove commit sul ramo `claude/gifted-archimedes-hxjkb6`, **tutti pushati**, l'ultimo `480fcd7`.
- **92 prove verdi** (`python3 -I agente-indicizzazione/prove/tutte.py`). Registro a **58 dati**, 4 affermazioni, 4 omissioni, 34 unità, 3 unità di prosa, 3 pagine legali, 25 campi strutturati.
- Giro 6: il motivo di uno scambio ora dice per ogni posizione quale valore c'era e quale ci va (prima diceva due volte lo stesso numero, e quel testo è ciò che Maurizio legge nell'email); i contesti di cinque voci non sono più parole di prosa comune ma frasi identificanti prese dalle pagine; i campi del prezzo si confrontano come famiglia (`price` → `lowPrice` non passa più); riconosciute le unità scritte a parole (`300 chili`, `1.500 EUR`, `2 quintali`).
- Un dato nuovo nel registro: `freddo-rendimento-batteria` (5 gradi, contesto «batteria»), vero sulle pagine Piemonte. Verificato da me.
- Integrità verificata da me fra `e78aedf` e `480fcd7`: **nessun valore alterato**, nessuna unità tolta, nessuna prova indebolita. Le tre voci che hanno guadagnato una forma (`45 chilometri`, `0 EUR`, `8 ore`) sono grafie a parole dello stesso valore.
- Le righe del sito che si fermano salgono da 10 a 13 motivi (le 9 `specs`, il commento «90 giorni» voluto, più «200 kg», «51 kg» e «10-15 km/h» dove il nome del modello esce dalla finestra).
- **IN CORSO**: ultima ri-revisione scoperta del solo diff `e78aedf..480fcd7`, dispacciata a un revisore fresco su sonnet, in background. Rapporto atteso in `.superpowers/sdd/.../compito-1-rirevisione-giro-6.md`.
- Compiti 2-11: **nessuna riga scritta**.

**Materiali**
- `agente-indicizzazione/fatti.py`, `agente-indicizzazione/prove/` – il controllo e le prove
- `seo/fatti.json` – il registro
- `docs/superpowers/plans/2026-12-01-agente-indicizzazione-azioni.md` – il piano, 11 compiti
- `.superpowers/sdd/2026-12-01-agente-indicizzazione-azioni/` – ledger, brief, rapporti, ri-revisioni (git-ignorato)

**Punti aperti**
- **`seo/fatti.json` va approvato da Maurizio in forma leggibile** (una pagina, non il JSON): 58 dati, 4 affermazioni, 4 omissioni, con in evidenza il dato nuovo sul freddo e i campi che d'ora in poi chiedono approvazione se cambiano (fra cui `priceRange`, che vale `"€€"` su 7 pagine). Nessun compito che scrive sul sito parte prima.
- Minori rinviati alla revisione finale: microdata `<span itemprop="price">`; i 6 falsi positivi su frasi vere (10 h, 24 h, oltre 20 anni, 100%, 2 anni, 220 V); `width`/`depth` fuori dai campi strutturati; l'invariante del sito che non è ancora una prova automatica.
- La correzione dei pesi in `guida/autonomia` è **da caricare sul server**.
- Frase in sospeso: se «in 3 giorni ti diciamo peso e misure» va bene sul sito, va nel registro come fatto approvato, non aggirata nel codice.
- Video di verifica del Merchant Center: solo Maurizio, in showroom. Indipendente da tutto il resto.

**Prossimi passi**
1. Rapporto dell'ultima ri-revisione; se pulita o con soli minori, chiudere il compito 1 nel ledger.
2. Far approvare il registro a Maurizio in forma leggibile.
3. Compiti 2-8, poi il 9 (tre ritmi e launchd), poi l'11 (pulsanti), poi il 10 (guardiano).
4. Revisione finale di tutto il ramo, poi `superpowers:finishing-a-development-branch`.
5. Maurizio: clone sul Mac, `~/.veleco/ambiente.sh` con le chiavi, prova a mano, `launchctl`.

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

## 30/11–01/12/2026 – Riassunto delle sezioni più vecchie

- **30/11, agente di indicizzazione in funzione** (in `main`): `agente-indicizzazione/` con `comune.py`, `giornaliero.py`, `settimanale.py`, `resoconto.py`, `LEGGIMI.md`, storico in `stato/storico.jsonl`. Due attività pianificate cloud: giornaliera 7:00 (`trig_015hPztDEhEkyZ1XkyGSGMXD`) e settimanale lunedì 7:20 (`trig_019Uezqws1JGS5zwAm1oqM1F`). Regola di Maurizio di allora: l'agente segnala e propone, non tocca il sito. Prima esecuzione: 24 pagine, tutte 200, 22 indicizzate su 24 (fuori `/contatti/` e `/privacy-policy/`). Il connettore Gmail non viene portato dalle attività create da qui: va attivato una volta su claude.ai. La chiave IndexNow `public_html/61862ab8789f7300e8da75ab601b1de3.txt` è in locale ma **non online**.
- **01/12, progetto dell'agente che agisce**: scritto, revisionato e poi approvato da Maurizio — `docs/superpowers/specs/2026-12-01-agente-indicizzazione-azioni-design.md`. Decisioni sue, tutte ancora valide: tutto sul Mac con `launchd`, niente cervello nel cloud; GitHub resta memoria e canale di approvazione; «può togliere o mettere le informazioni per perseguire l'obiettivo ma non può modificare le informazioni»; testi nuovi solo con fatti già nel repo; prezzi, consegna e condizioni con notifica e approvazione; ogni azione motivata; Merchant Center poi **escluso** dall'agente. Scoperta tecnica: il Chrome del Mac si pilota con `osascript`, sul profilo vero, non con la porta di debug (`chrome-scheda.applescript`, da copiare nel repo nel compito 7); le letture di pagina vengono spesso negate dal classificatore, i clic passano.
- **01/12, Merchant Center letto dall'API**: progetto Cloud registrato e ruolo API developer dato all'account di servizio; nel feed nessun problema; i due Faster fermi solo per `verification_required`, che si toglie col video in showroom (solo Maurizio). La nota del 30/11 su `/contatti/` orfana **era sbagliata**: 26 pagine del sito la linkano.

