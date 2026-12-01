# HANDOFF – concessionariovelecoitalia

Passaggi di consegne del progetto, dal più recente. Li scrive Claude con la skill handoff (a mano scrivendo "handoff", o in automatico oltre i 300.000 token).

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

## 01/12/2026, notte (7) – Concorrenti archiviati. Resta una cosa: una sola email

**Deciso da Maurizio, stasera:** «lasciamo stare il discorso concorrenti». Il secondo agente
per l'analisi dei concorrenti e la scelta del fornitore dati (DataForSEO / Serper) sono
**archiviati**: non si fanno.

**L'agente deve funzionare così, e così funziona già:** email → un pulsante → pagina sul sito
con sì/no → sul sì l'agente applica da sé, carica e avvisa i motori. Provato oggi sul titolo di
`/rivenditori-veleco-italia/`.

**L'UNICA cosa che resta da fare:** oggi il settimanale manda **due** email (resoconto tecnico
da `resoconto.py`, proposte da `posta.py`). Maurizio ne vuole **una sola**: in cima il resoconto
di quello che ha analizzato, sotto le proposte numerate, ognuna col suo perché e il suo
pulsante. Niente altro. È una modifica a `posta.py` (una funzione che mette in cima le righe
del resoconto) e al testo dell'attività pianificata settimanale, che deve mandare una email
invece di due.

**Dove sta l'agente:** `agente-indicizzazione/` nel repo. `LEGGIMI.md` spiega tutto.
`settimanale.py --occasioni` trova le occasioni, `--proponi` compone l'email;
`giornaliero.py --esegui` applica i sì, `--confermato` fa IndexNow; `posta.py` scrive l'email;
`resoconto.py` scrive il resoconto tecnico. Prove: `python3 -I agente-indicizzazione/prove/tutte.py`
(183 verdi). Attività pianificate: «Veleco: indicizzazione, controllo giornaliero» (7:00) e
«: controllo settimanale» (lunedì 7:20, `trig_019Uezqws1JGS5zwAm1oqM1F`).

## 01/12/2026, notte (6) – L'email diventa un'analisi, e un secondo agente per i concorrenti

**Obiettivo.** Seconda fase decisa da Maurizio: l'email dell'agente non deve più essere solo
«ecco tre frasi da approvare», ma un'**analisi** — parole chiave più pertinenti, su cosa
lavorare e **perché**, un elenco numerato di cose da fare che lui approva o no — più un pezzo
di **analisi dei concorrenti** sulle stesse parole chiave, fatto da un **secondo agente
separato**.

**Decisioni di Maurizio (stasera)**
- **Una sola email più ricca**, non due separate: «prima». L'analisi in cima, poi 3-4 cose da
  fare numerate, ognuna col suo perché e il suo pulsante attaccato.
- Ogni cosa da fare deve **spiegare perché è utile**.
- **Due agenti separati**: «Sì, sì, va bene i 2 agenti così separati». Il secondo gira la
  domenica e scrive la sua analisi in un file; il lunedì il settimanale la legge e la mette
  nell'email. Se la domenica è andata male, l'email parte comunque e dice che quel pezzo manca.
- «Scooter senza patente» resta fuori dalle ricerche congrue: scritte per nome in
  `agente-indicizzazione/ricerche-escluse.txt`. Commit `d63d5f4`, unito in `main`.

**Ricognizione fatta (dati freschi, non ancora trasformati in disegno)**

Search Console 90 giorni (31/8 → 28/11), 553 righe ricerca+pagina. **In target: 344 righe,
4.576 impressioni, 52 clic.** Fuori: 209 righe, 990 impressioni, **1 clic**.
- **Marca e modelli**: 65 ricerche, 3.634 impressioni, **50 clic su 52**, posizione media 10,8.
- Tutto il resto insieme: ~940 impressioni e **2 clic**. «anziani» 430 impressioni e posizione
  42,4; «mobilità ridotta» 321 e posizione 13,8; «normativa e uso» 238 e posizione 39,6;
  «disabili e invalidità» 182 e posizione 38,2; «ruote 3/4» 167 e posizione 13,5.
- Casi concreti: **«mobility scooter» 154 impressioni, posizione 9,1, zero clic** su
  `/guida/mobility-scooter-cosa-sono/` — prima pagina e nessun clic, quindi è il titolo;
  **«scooter per anziani senza patente» 61 impressioni, posizione 31,9**;
  «veleco rivenditori» 323 impressioni e 2 clic; «scooter faster» 124 impressioni e zero clic.

Concorrenti (prova con WebSearch su «scooter per anziani senza patente»): il campo è occupato
da **disabili.com** (13 risultati su 15) più autoscout24 sulle auto senza patente. **Non**
concessionari. Limite detto a Maurizio: WebSearch da qui è un indice americano, dà il
panorama e le parole, **non** la posizione vera in Italia.

Strumenti per i dati dei concorrenti, prezzi verificati oggi: **Keyword Planner** gratis ma a
fasce larghe e la sua API vuole un'approvazione di Google; **DataForSEO** 50 $ di deposito una
volta sola, poi 0,0006 $ per SERP (~83.000 SERP con 50 $), dà SERP italiana **e** volumi, ha un
MCP — **è quello che consiglio**; **Serper.dev** 1 $ ogni 1.000 ricerche, minimo 50 $, 2.500
gratis all'iscrizione per 6 mesi. Scartato pilotare Chrome sul Mac per leggere google.it.

**Stato dell'agente, rispondendo alla domanda di Maurizio** («ha fatto solo una modifica, non è
partito»): **ha ragione**. Lo storico dice che il **settimanale è girato una volta sola, lunedì
30/11**, quando l'agente non sapeva ancora proporre (1 problema, 2 note); il giornaliero tre
volte (30/11 due, 1/12, tutte pulite). **L'unica proposta che esiste** è «veleco rivenditori»,
e l'ho preparata io a mano in sessione, non il ritmo automatico. Il primo giro automatico
completo è **lunedì 7/12 alle 7:20**.

**Punti aperti**
- Scelta del fornitore dati per i concorrenti (DataForSEO / Serper / niente): l'account e il
  deposito li apre Maurizio; la chiave va nell'ambiente cloud, **mai nel repo**.
- Il disegno nuovo dell'email non è ancora scritto: serve il documento in
  `docs/superpowers/specs/` e il suo sì **prima** di toccare codice.
- Da chiarire nel disegno: cosa significa il sì su una cosa da fare che l'agente **non** può
  eseguire da sé (pagina nuova, domanda a Valentina), e quante voci per email.
- «coperto»/«con tetto» dentro le congrue: scelta mia, non ancora ratificata.
- La descrizione di `/rivenditori-veleco-italia/` è pronta e verificata ma non proposta.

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

## 01/12/2026, notte (2) – Lavoro recuperato dal bundle, in git e su `main`

**Fatto.** Maurizio ha ricaricato `agente-propone.bundle` nella conversazione. Bundle verificato (testa `33ba4b9`, chiedeva `bdd1e46`, che c'era), portato dentro su un riferimento di recupero, unito nel ramo senza conflitti (i miei due commit toccavano altri file), **157 prove verdi** fatte girare da me, spinto su GitHub e unito in **`main`** (`eb99a6c`). I sette commit recuperati sono il piano e i sei compiti; in tutto 20 file e 3.032 righe.

**Verificato da me, non preso sulla fiducia**
- Il giro normale dei due ritmi **non è cambiato**: tutto il nuovo sta dietro le bandiere `--occasioni`, `--proponi`, `--esegui`, `--confermato`. Senza quelle, il controllo delle 7:00 fa quello che faceva prima, più il controllo dell'interruttore di stop e una riga di avviso se un ritmo non gira. Quindi unire in `main` **non ha armato l'agente**.
- `public_html/approva/index.php` sul server è **identico** a quello del repo (7.582 byte, 162 righe): server e repo allineati. La pagina si comporta come deve (410 col gettone consumato, `aperte/` e `esiti/` negate al web con `Require all denied`).

**Cosa manca per armarlo, in ordine**
1. **Maurizio**: aprire su claude.ai «Veleco: indicizzazione, controllo settimanale» e attivare **Gmail e Hostinger**. Oggi quell'attività non porta nessun connettore, quindi non potrebbe né mandare l'email delle proposte né leggere il sito. Dall'API non si fa.
2. **Io, prima di aggiornare i prompt**: leggere `applica.py`, `proposte.py` e `occasioni.py` con i miei occhi. Le prove passano e i freni ci sono per disegno, ma quel codice modificherà pagine vere e non l'ho scritto io.
3. **Io, dopo**: aggiornare i prompt delle due attività pianificate con le bandiere giuste. Finché non lo faccio, un sì di Maurizio resta lì e non viene eseguito (la pagina di conferma gli dice «la metto online domattina alle 7», che diventa vero solo da quel momento).

## 01/12/2026, notte – L'agente è costruito, ma i 37 commit sono fuori da git *(superata: recuperati)*

**Obiettivo**
Costruire l'agente deciso stamattina: analizza le parole chiave, prepara al massimo tre proposte a settimana, le manda a Maurizio per email con un pulsante sì e uno no, e **sul sì esegue da sé** (modifica, pubblica, commit, indicizzazione). Non decide niente.

**Contesto**
Il lavoro è stato fatto da una sessione parallela aperta stamattina (`session_01CAjD1XL2wabVERTMFAENhk`, «Veleco: agente che propone ed esegue»), nel **suo** contenitore, non in questo. Quella sessione non aveva `camerada/concessionariovelecoitalia` fra le fonti autorizzate: il clone in lettura passava, il push dava 403. Ha committato tutto in locale e, non potendo spingere, ha mandato i commit all'utente come **bundle git** (`agente-propone.bundle`, 191 KB) nella scheda file della conversazione.

**Stato attuale — da leggere prima di tutto il resto**
- In **questo** contenitore e su **GitHub** il ramo `claude/gifted-archimedes-hxjkb6` è fermo a `4d32bfd`: del codice dell'agente **non c'è una riga**. `main` è a `bdd1e46`.
- Il contenitore della sessione parallela risulta **disconnesso dal worker**, quindi i suoi 37 commit sono quasi certamente persi con il contenitore. Non ho potuto verificarlo: i messaggi fra sessioni sono bloccati dal classificatore della modalità automatica, in tutte e due le direzioni.
- Quindi **l'unica copia del lavoro è il file `agente-propone.bundle` nella scheda file della conversazione**. Finché quella scheda c'è, il lavoro si recupera; va scaricato e rimesso in git.
- Quello che la sessione parallela dice di aver costruito (157 prove verdi, piano in `docs/superpowers/plans/2026-12-01-agente-propone.md`, 355 righe): `occasioni.py` (Search Console → occasioni raggruppate con punteggio), `proposte.py` (occasione → proposta ammissibile, registro `proposte.jsonl`), `applica.py` (controllo delle perdite + applicazione byte per byte), `posta.py` (email con i pulsanti), `esecuzione.py` e le bandiere nei due ritmi.
- **L'unica cosa già online**: la pagina di conferma `public_html/approva/` è caricata su Hostinger e provata per davvero — primo clic «Confermi?», conferma «Approvata», secondo tentativo 410; il segnale in `approva/esiti/` dà 403 dal web e l'API Hostinger lo legge. Quei file stanno sul server ma **non in git**, perché sono fra i 37 commit.

**Decisioni dell'utente in questa tornata**
Nessuna: non ha scritto da quando ha approvato la direzione (propone, e sul sì esegue). Restano valide quelle della sezione precedente.

**Scostamenti dal progetto deciso dalla sessione parallela** (da verificare quando il codice torna in git)
- **Gmail al posto di Brevo** per l'email: nell'ambiente non c'è nessuna chiave SMTP di Brevo, e Gmail è già attaccato.
- **Il sì torna indietro da dentro `public_html`**: l'API Hostinger rifiuta qualunque percorso sopra la radice del sito (422). Il verbale resta fuori; dentro c'è solo un segnale protetto da `.htaccess`. Nel repo entra solo lo sha256 del gettone, mai il gettone.
- **Regola sulle cifre più stretta** del progetto: un numero con unità o valuta è rifiutato sempre, anche se è già sulla pagina, perché la frase dell'agente diventerebbe il secondo posto dove vive il prezzo vecchio. «4 ruote» resta utilizzabile.

**Punti aperti**
- **Il bundle va rimesso in git.** Due strade: l'utente lo ricarica come allegato in questa conversazione e lo spingo io (questa sessione ha `camerada/concessionariovelecoitalia` fra le fonti autorizzate e un ramo assegnato); oppure dal Mac, in un clone del repo, `git fetch <bundle> claude/gifted-archimedes-hxjkb6:claude/gifted-archimedes-hxjkb6` e `git push -u origin claude/...`. Sul Mac, dentro la cartella che questa sessione vede (`~/claude-access`), **non c'è né il bundle né un clone del repo**: cercati, non trovati.
- **Non toccare i prompt delle due attività pianificate** finché il codice non è su `main`: girano da lì, e cambiarli adesso romperebbe l'agente.
- **L'attività settimanale non porta nessun connettore** (`mcp_connections: []`): non potrebbe né mandare l'email né leggere Hostinger. Va aperta su claude.ai e attivati Gmail e Hostinger. Dall'API non si fa.
- `/approva/` è online ma fuori da git: finché non si uniscono i commit, un `git pull` + `carica.sh` dal Mac non la cancella (carica.sh non cancella niente), ma il repo e il server restano disallineati.
- **Chiusi in questa tornata, verificati io stesso**: la chiave IndexNow è online (200, contenuto giusto), quindi IndexNow è pronto per davvero; e la correzione dei pesi in `guida/autonomia` **era davvero mancante** — online c'era ancora «117 invece di 133» in una frase scritta senza «kg», che i controlli precedenti non avevano visto. Caricata l'1/12 (online identico al locale, 30.925 byte, stesso cksum), dopo aver verificato che il file online corrispondeva byte per byte a `3ff5849`, cioè che nessuno l'aveva modificato a mano.
- Il video di verifica del Merchant Center: solo Maurizio, in showroom. Indipendente da tutto il resto.

**Prossimi passi**
1. Recuperare il bundle e spingere i 37 commit: è l'unica cosa urgente, tutto il resto ne dipende.
2. Unire il ramo in `main` (`/approva/` è già online, e la regola del repo dice di unire subito dopo ogni caricamento).
3. Solo allora: aggiornare i prompt delle due attività e attivare Gmail e Hostinger sulla settimanale.
4. Rileggere il codice recuperato con occhi miei prima di fidarmene: non l'ho scritto io e non l'ho visto girare.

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

## 01/12/2026, notte e sera (riassunto delle sezioni di quella giornata)

- **Progetto approvato e piano scritto.** Maurizio ha approvato il progetto dell'agente e poi, la stessa notte, ha chiesto che l'approvazione delle proposte arrivasse **dall'email con un clic**, non da una risposta scritta: da qui la pagina di conferma e i pulsantini. Criterio suo: «basta che mi spieghi cosa fa e se ritengo lo approvo». Il piano di allora era a 11 compiti; è stato cancellato e riscritto a 6 quando la rotta è cambiata (sezione «Cambio di rotta»).
- **Merchant Center leggibile dall'API.** Registrato il progetto Cloud con `registerGcp` e dato il ruolo *API developer* all'account di servizio: Google vuole almeno un utente verificato con quel ruolo. Nel feed non c'è un solo problema. I due Faster hanno due avvisi: `verification_required` su tutte le destinazioni (si toglie **solo** col video in showroom, e tiene i prodotti fuori da Google) e `personal_hardships_policy_violation` solo sulla pubblicità personalizzata, che **non si insegue**: non blocca né le schede gratuite né Shopping, e l'unico modo di toglierla sarebbe nascondere a chi serve lo scooter. Collegamento con Google Ads rimandato da Maurizio: non serve finché non si fa pubblicità. Trovato un collegamento **WooCommerce** residuo del vecchio sito WordPress, immutabile dall'API: forse è il motivo per cui Google conosce ancora i vecchi indirizzi `/shop/...`.
- **Due scoperte sull'indicizzazione.** `/contatti/` **non è orfana**: 26 pagine del sito la linkano, home compresa — la nota del 30/11 era sbagliata e la proposta di aggiungere un link interno è archiviata. E in 480 giorni di Search Console **nessun indirizzo fuori dalla sitemap ha impressioni** tranne la home in `http://`: il redirect dei vecchi indirizzi WordPress servirebbe solo a non sprecare scansioni, priorità bassa.
- **Pilotare Chrome sul Mac**: `osascript /Users/mauri/claude-access/veleco/chrome-scheda.applescript "<pezzo di indirizzo>" "<JS>"` trova la scheda in qualsiasi finestra e vi esegue il JavaScript. I clic passano, le letture del testo di pagina vengono spesso negate dal classificatore.

## 30/11–01/12/2026 – Riassunto delle sezioni più vecchie

- **30/11, agente di indicizzazione in funzione** (in `main`): `agente-indicizzazione/` con `comune.py`, `giornaliero.py`, `settimanale.py`, `resoconto.py`, `LEGGIMI.md`, storico in `stato/storico.jsonl`. Due attività pianificate cloud: giornaliera 7:00 (`trig_015hPztDEhEkyZ1XkyGSGMXD`) e settimanale lunedì 7:20 (`trig_019Uezqws1JGS5zwAm1oqM1F`). Regola di Maurizio di allora: l'agente segnala e propone, non tocca il sito. Prima esecuzione: 24 pagine, tutte 200, 22 indicizzate su 24 (fuori `/contatti/` e `/privacy-policy/`). Il connettore Gmail non viene portato dalle attività create da qui: va attivato una volta su claude.ai. La chiave IndexNow `public_html/61862ab8789f7300e8da75ab601b1de3.txt` è in locale ma **non online**.
- **01/12, progetto dell'agente che agisce**: scritto, revisionato e poi approvato da Maurizio — `docs/superpowers/specs/2026-12-01-agente-indicizzazione-azioni-design.md`. Decisioni sue, tutte ancora valide: tutto sul Mac con `launchd`, niente cervello nel cloud; GitHub resta memoria e canale di approvazione; «può togliere o mettere le informazioni per perseguire l'obiettivo ma non può modificare le informazioni»; testi nuovi solo con fatti già nel repo; prezzi, consegna e condizioni con notifica e approvazione; ogni azione motivata; Merchant Center poi **escluso** dall'agente. Scoperta tecnica: il Chrome del Mac si pilota con `osascript`, sul profilo vero, non con la porta di debug (`chrome-scheda.applescript`, da copiare nel repo nel compito 7); le letture di pagina vengono spesso negate dal classificatore, i clic passano.
- **01/12, Merchant Center letto dall'API**: progetto Cloud registrato e ruolo API developer dato all'account di servizio; nel feed nessun problema; i due Faster fermi solo per `verification_required`, che si toglie col video in showroom (solo Maurizio). La nota del 30/11 su `/contatti/` orfana **era sbagliata**: 26 pagine del sito la linkano.

