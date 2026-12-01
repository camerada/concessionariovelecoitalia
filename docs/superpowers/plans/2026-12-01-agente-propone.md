# Agente SEO che propone ed esegue — piano di costruzione

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** l'agente analizza Search Console, prepara proposte di modifica alle pagine sulle parole
chiave che la gente cerca, le manda a Maurizio per email con un pulsante «sì» e uno «no», e **solo
sul sì** le esegue da sé: applica il testo approvato, pubblica su Hostinger, fa il commit, manda
IndexNow. Non decide niente.

**Architecture:** Python fa tutto quello che si può provare (analisi, proposta, controllo delle
perdite, applicazione del testo, registro); la sessione Claude dell'attività pianificata fa i tre
mestieri che Python qui non può fare — leggere e scrivere su Hostinger (il connettore MCP è uno
strumento della sessione, non un'API con una chiave nell'ambiente), mandare l'email con Gmail, e
git. È la stessa divisione dell'agente di oggi. Si innesta su `agente-indicizzazione/`: `comune.py`,
`giornaliero.py`, `settimanale.py` e `resoconto.py` si riusano, non si riscrivono.

**Tech Stack:** Python 3.13 della sola libreria standard (`python3 -I`), `openssl` per firmare il
token Google come fa già `comune.py`, PHP sul server per la pagina di conferma, prove con
`unittest`.

**Spec:** `docs/superpowers/specs/2026-12-01-agente-propone-design.md`

## Global Constraints

- **Solo libreria standard di Python 3.13.** Niente pip, niente `requests`. Ogni script si lancia
  con `python3 -I`.
- **Italiano** in commenti, docstring, nomi di funzione, output e messaggi di commit.
- **Niente chiavi nel repository**, e niente comandi preapprovati in `.claude/settings.json`.
  `GOOGLE_SERVICE_ACCOUNT_JSON_B64` arriva dall'ambiente cloud.
- **L'email si manda con Gmail**, non con Brevo: nell'ambiente non c'è nessuna chiave SMTP di
  Brevo, e il connettore Gmail è già attaccato all'attività giornaliera e funziona dal 30/11.
- **Python non parla con Hostinger.** Carica e legge la sessione, con il connettore MCP. Gli script
  preparano («cosa va caricato», «cosa è stato approvato») e registrano l'esito: non fanno l'I/O.
- **L'agente applica il testo scritto nella proposta, byte per byte.** Non lo rigenera al momento.
- **Niente cifre nuove.** Una cifra nel testo proposto passa solo se quel numero esatto è già su
  quella pagina; se la modifica richiederebbe un numero nuovo la proposta lo dice e si ferma.
- **Mai**: righe con cifre, blocchi di dati strutturati, pagine legali (`condizioni-vendita`,
  `privacy-policy`, `cookie-policy`), `.htaccess`, sitemap a mano.
- **Se un pezzo manca, l'agente fa tutto il resto e lo scrive nel resoconto: non si blocca.**
- **Soglie fissate dal progetto**, da non reinventare: finestra **28 giorni**; soglia **3
  impressioni**; posizione quasi-prima-pagina **5-20**; al massimo **3 proposte** per email; il
  gettone scade in **7 giorni**; perdita massima **15%** delle parole; una pagina applicata non si
  ritocca per **28 giorni**; ritmi alle **7:00** e lunedì alle **7:20**.
- **Interruttore di stop:** se esiste `agente-indicizzazione/stato/ferma`, ogni ritmo esce subito
  senza toccare niente e lo dice nel resoconto.
- **Prove:** `python3 -I agente-indicizzazione/prove/tutte.py [modulo ...]` dalla radice. I metodi
  si chiamano `prova_*`: `python3 -m unittest discover` non raccoglie niente e darebbe per buone
  prove mai girate. Nessuna prova chiama la rete, git o Hostinger: dove serve si passa una
  funzione finta.

## Review Focus

Sei casi che il progetto implica e che nessun passo coprirebbe da sé.

1. **Parole che differiscono solo nella forma.** Nei dati veri: «mobility scooters» contro
   «mobility scooter», «mobilità» contro «mobility», «moto elettrica» contro «elettrico». Senza
   normalizzazione l'agente propone di aggiungere un plurale, e Maurizio legge una proposta
   ridicola. → Compito 1.
2. **Una proposta che avrebbe bisogno di una cifra** («quanto costa», «quanto pesa»): deve
   fermarsi e dirlo, non inventare il numero e non copiarlo da un'altra pagina. → Compito 2.
3. **La pagina è cambiata a mano fra la proposta e il sì.** L'applicazione deve rifiutare, non
   sovrascrivere il lavoro di una persona. → Compito 3.
4. **Un sì che arriva due volte** (ricarica della pagina, Maurizio che riclicca, due giri nello
   stesso giorno): la modifica si applica una volta sola. → Compiti 3 e 5.
5. **Il programma di posta che apre i link da sé**: aprire il link non deve approvare niente, da
   cui la conferma in due passi. → Compito 5.
6. **Search Console che risponde a vuoto o in errore**: le proposte aperte non diventano
   «scadute» e non si svuota il registro. → Compiti 1 e 6.

## Struttura dei file

| File | Di cosa risponde |
|---|---|
| `agente-indicizzazione/occasioni.py` | Search Console → le occasioni, in gruppi, con punteggio |
| `agente-indicizzazione/proposte.py` | occasione → proposta concreta; registro `proposte.jsonl` |
| `agente-indicizzazione/applica.py` | controllo delle perdite e applicazione del testo approvato |
| `agente-indicizzazione/posta.py` | l'email delle proposte, con i pulsanti |
| `public_html/approva/index.php` | la pagina di conferma del sì (noindex, non collegata) |
| `agente-indicizzazione/stato/proposte.jsonl` | una riga per proposta, con lo stato |
| `agente-indicizzazione/prove/prova_*.py` | le prove |

**Come torna indietro il sì.** La risposta non si può leggere da fuori `public_html`: l'API
Hostinger rifiuta qualunque percorso sopra la radice del sito (provato: 422). Quindi la pagina PHP
scrive **due** cose: il verbale completo in `../approvazioni/` (fuori dal sito, come
`domande-risposte/` in ottobre) e un **segnale** in `public_html/approva/esiti/`, cartella con un
`.htaccess` che nega l'accesso web (come `.claude/.htaccess` nel repository) ma che l'API legge
perché legge il disco. Il gettone non sta mai nel repository né sul server in chiaro: in
`proposte.jsonl` c'è solo `sha256(gettone)`, i file sul server si chiamano con quell'impronta, e il
gettone in chiaro vive solo nel link dentro l'email.

---

### Compito 1: Le occasioni

**Files:**
- Create: `agente-indicizzazione/occasioni.py`
- Test: `agente-indicizzazione/prove/prova_occasioni.py`

**Interfaces:**
- Consumes: `comune.token`, `comune.gsc`, `comune.leggi_sitemap`.
- Produces:
  - `parole(frase: str) -> list[str]` — le parole utili della frase, senza quelle vuote, ciascuna
    normalizzata.
  - `normalizza(parola: str) -> str` — forma di confronto: minuscole, accenti via, plurali
    italiani e inglesi ricondotti al singolare (`scooters`→`scooter`, `rivenditori`→`rivenditor`,
    `elettrica`→`elettric`).
  - `testo_pagina(url: str, radice: str) -> str | None` — il testo visibile della pagina locale
    (via script, style e tag), `None` se il file non c'è.
  - `non_nominate(query: str, testo: str) -> list[str]` — le parole della query che la pagina non
    nomina mai, confrontate per forma normalizzata.
  - `raccogli(tok, oggi: str) -> tuple[list[dict], list[str]]` — le righe query×pagina degli
    ultimi 28 giorni e le note degli errori.
  - `occasioni(righe: list[dict], radice: str) -> list[dict]` — le occasioni ordinate per
    punteggio, ognuna con `query`, `pagina`, `impressioni`, `clic`, `posizione`, `gruppo`,
    `mancanti`, `punteggio`.

- [x] **Step 1: Prove che falliscono**

In `prova_occasioni.py`, su dati finti (nessuna rete): `normalizza` riconduce `scooters` e
`scooter` alla stessa forma, e `elettrica`/`elettrico` pure; `non_nominate` non segnala una parola
presente solo al plurale sulla pagina; una query di sole parole vuote non produce occasioni; con
`righe` vuota `occasioni` torna `[]` senza errore; il punteggio mette prima una query a posizione 6
con 90 impressioni che una a posizione 48 con 90.

- [x] **Step 2: Scrivere `occasioni.py`**

`raccogli` chiama `searchAnalytics/query` con `dimensions: ["query","page"]`, `rowLimit` 25000,
finestra di 28 giorni che finisce 3 giorni fa (Search Console è in ritardo). Soglia: almeno 3
impressioni. I gruppi: `quasi-prima-pagina` (posizione 5-20), `domanda` (la query comincia per
come/quanto/quando/dove/perché/quale/si può o contiene un punto di domanda), `scoperta` (nessuna
pagina della sitemap la copre), `non-nominata` (la pagina compare ma non nomina qualche parola).
Una riga può stare in più gruppi; `non-nominata` è quella che conta.

Punteggio: `impressioni × peso_posizione × peso_nomina`, con `peso_posizione` 1,0 fra 5 e 10, 0,7
fra 11 e 20, 0,3 fra 21 e 50, 0,1 oltre, e `peso_nomina` 1,5 se ci sono parole non nominate, 1,0
altrimenti. *Scelta mia*: il progetto fissa «impressioni × opportunità» e lascia la forma al
costruttore; queste sono le due leve, scritte in chiaro in cima al file perché si possano cambiare.

Pagine escluse sempre: le tre legali. Esclusi gli errori di lettura: se `raccogli` torna una nota
d'errore, `occasioni` non vede righe e **nessuno** chiama questo «niente da proporre».

- [x] **Step 3: Far passare le prove**

`python3 -I agente-indicizzazione/prove/tutte.py prova_occasioni`

---

### Compito 2: Dall'occasione alla proposta

**Files:**
- Create: `agente-indicizzazione/proposte.py`
- Test: `agente-indicizzazione/prove/prova_proposte.py`

**Interfaces:**
- Consumes: `occasioni`, `comune`.
- Produces:
  - `cifre(testo: str) -> list[str]` — i numeri nel testo.
  - `cifre_ammesse(testo: str, pagina_html: str) -> tuple[bool, list[str]]` — vero se ogni numero
    del testo è già su quella pagina; falso con l'elenco dei numeri nuovi.
  - `impronta(proposta: dict) -> str` — sha256 di query, pagina, testo, punto e tipo: è quello a
    cui il sì resta legato.
  - `prepara(occasione: dict, html: str) -> dict | None` — la proposta, o `None` con il motivo
    quando non si può fare.
  - `apri_registro() / leggi_registro() -> list[dict]`, `annota(voce: dict)`,
    `aggiorna_stato(ident: str, stato: str, motivo: str = "")`.
  - `da_proporre(occasioni: list[dict], registro: list[dict], oggi: str, quante: int = 3) -> list[dict]`
    — toglie quello che non si ripropone e tiene le prime `quante`.

- [x] **Step 1: Prove che falliscono**

Una proposta il cui testo contiene `2.200 €` che non è su quella pagina → rifiutata, con il motivo
«servirebbe una cifra nuova». La stessa cifra già presente sulla pagina → ammessa. Una pagina
legale → mai proposta. Una query già **scartata** non torna mai più. Una pagina **applicata** 10
giorni fa non si ritocca; a 29 giorni sì. Una proposta `proposta` da 8 giorni risulta `scaduta`.
`impronta` cambia se cambia una virgola del testo. `da_proporre` non torna più di 3 voci e non
torna due proposte sulla stessa pagina nello stesso giro.

- [x] **Step 2: Scrivere `proposte.py`**

Tipi di modifica che si possono proporre, e nient'altro: `paragrafo`, `domanda-risposta`,
`sottotitolo`, `titolo`, `meta-description`, `link-interno`, `alt-immagine`. Una proposta porta:
`ident` (data + impronta corta), `data`, `query` e i suoi numeri, `pagina`, `tipo`, `testo` (il
testo esatto, con il tag), `punto` (l'ancora esatta dove va: la stringa di HTML esistente dopo la
quale inserire), `prima` e `dopo` (le righe interessate, per il confronto leggibile), `impronta`,
`impronta_pagina` (sha256 del file come è adesso), `impronta_gettone`, `scadenza`, `stato`.

Il testo lo scrive chi esegue il compito, con le parole del sito e il taglio della voce di
Valentina; `prepara` controlla che sia ammissibile, non lo inventa. Nel registro, una riga per
proposta in `stato/proposte.jsonl`, stati `proposta`, `approvata`, `applicata`, `scartata`,
`scaduta`.

- [x] **Step 3: Far passare le prove**

---

### Compito 3: Controllo delle perdite e applicazione

**Files:**
- Create: `agente-indicizzazione/applica.py`
- Test: `agente-indicizzazione/prove/prova_applica.py`

**Interfaces:**
- Produces:
  - `inventario(html: str) -> dict` — titolo, h1, numero di link, di immagini, di blocchi
    `application/ld+json`, canonical, presenza di noindex, numero di parole visibili.
  - `perdite(prima: str, dopo: str) -> list[str]` — l'elenco di quello che si è perso; vuoto se
    non si è perso niente.
  - `applica_testo(html: str, proposta: dict) -> tuple[str | None, str]` — l'HTML nuovo, o `None`
    con il motivo.
  - `pronte(registro, esiti, oggi) -> tuple[list[dict], list[str]]` — le proposte approvate da
    eseguire oggi, e le note.

- [x] **Step 1: Prove che falliscono**

Su HTML sintetico: un inserimento pulito passa e l'inventario resta uguale. Un `punto` che non si
trova nell'HTML → rifiuto. Un `punto` che compare due volte → rifiuto (non si indovina quale).
`impronta_pagina` diversa da quella del file → rifiuto («la pagina è cambiata»). Togliere il
titolo, un h1, un link, un'immagine, un blocco di dati strutturati o il canonical → perdita
segnalata. Aggiungere `noindex` → perdita segnalata. Perdere il 16% delle parole → perdita; il 14%
→ passa. Un `punto` dentro una riga che contiene una cifra → rifiuto. Una proposta già `applicata`
non si applica una seconda volta.

- [x] **Step 2: Scrivere `applica.py`**

`applica_testo` inserisce `proposta["testo"]` subito **prima** dell'unica occorrenza di
`proposta["punto"]`, così l'ancora resta intera (inserire dopo `<p id="fine">` metterebbe il
paragrafo nuovo dentro quel tag),
poi passa da `perdite`, e torna `None` al primo problema. Per `titolo` e `meta-description` la
modifica è una sostituzione del solo tag, con lo stesso controllo. Nessuna scrittura su disco qui:
`applica.py` torna il testo nuovo, chi lo chiama lo scrive.

- [x] **Step 3: Far passare le prove**

---

### Compito 4: L'email con i pulsanti

**Files:**
- Create: `agente-indicizzazione/posta.py`
- Test: `agente-indicizzazione/prove/prova_posta.py`
- Modify: `agente-indicizzazione/resoconto.py` (una sezione per le proposte nel resoconto)

**Interfaces:**
- Produces:
  - `gettone() -> tuple[str, str]` — gettone in chiaro e la sua impronta.
  - `collegamento(ident: str, gettone: str, risposta: str) -> str` —
    `https://concessionariovelecoitalia.it/approva/?p=…&g=…&r=si|no`.
  - `email_proposte(proposte: list[dict], gettoni: dict) -> tuple[str, str]` — oggetto e corpo HTML.
  - `oggetto_proposte(proposte) -> str`.

- [x] **Step 1: Prove che falliscono**

Il corpo contiene, per ogni proposta: la ricerca e i suoi numeri, la pagina, cosa fa la modifica in
una riga, il testo esatto fra prima e dopo, un pulsante «sì» e uno «no» con i due indirizzi
giusti. Nessun gettone in chiaro compare nel registro. Senza proposte, `email_proposte` non torna
un'email vuota ma un «niente da proporre questa settimana». Il testo delle proposte è
scappato in HTML (una proposta che contiene `<` non rompe l'email). Ogni pagina toccata ha la sua
riga con il link pronto per «Richiedi indicizzazione» su Search Console.

- [x] **Step 2: Scrivere `posta.py`**

HTML sobrio e a prova di programma di posta: tabelle, stili in linea, nessuna immagine. I due
pulsanti sono due `<a>` con sfondo e padding, verde per il sì e grigio per il no, abbastanza
grossi da cliccarsi da telefono. Sopra ogni coppia di pulsanti, una riga che spiega cosa fa la
modifica, nel criterio di Maurizio: «basta che mi spieghi cosa fa e se ritengo lo approvo». In
fondo, le voci «Richiedi indicizzazione» con il link a Search Console, una per pagina, perché quel
clic dal cloud non si può fare.

- [x] **Step 3: Far passare le prove**

---

### Compito 5: La pagina di conferma

**Files:**
- Create: `public_html/approva/index.php`
- Create: `public_html/approva/.htaccess`
- Create: `public_html/approva/esiti/.htaccess`, `public_html/approva/aperte/.htaccess`
- Test: `agente-indicizzazione/prove/prova_approva.py`

**Interfaces:**
- Consumes: `approva/aperte/<impronta>.json`, caricato dalla sessione quando manda l'email.
- Produces: `../approvazioni/<ident>-<data>.json` (il verbale, fuori dal sito) e
  `approva/esiti/<impronta>.json` (il segnale che l'agente legge).

- [x] **Step 1: Prove che falliscono**

Le prove girano **il PHP davvero**: nel contenitore c'è `php` 8.3, e la pagina si esegue a riga
di comando riempiendo `$_GET`, `$_POST` e `$_SERVER` (niente socket, niente rete). Se il PHP non
c'è, si saltano invece di dare un falso verde. Coprono:
controllano che il file contenga `noindex`, che non ci sia nessun `echo` di `$_GET` senza
`htmlspecialchars`, che il primo passo non scriva niente (si cerca che `file_put_contents` stia
solo nel ramo del POST), che il verbale vada in un percorso che esce da `public_html`, e che il
file di `aperte/` venga cancellato quando la risposta è registrata. Più una prova della parte
Python che legge gli esiti: un esito la cui impronta non sta nel registro viene ignorato con una
nota; un esito oltre la scadenza viene ignorato; due esiti uguali valgono per uno.

- [x] **Step 2: Scrivere la pagina**

Due passi. Primo (GET): legge `p`, `g`, `r`, calcola `sha256(g)`, cerca `aperte/<impronta>.json`;
se non c'è o è scaduto dice «questa proposta non è più aperta» e si ferma. Se c'è, rimostra la
proposta per intero e mostra **un modulo con un bottone**: «Confermo: aggiungi questa frase» o
«Confermo: non la voglio». Niente si scrive. Secondo (POST): riscontra impronta e scadenza, scrive
il verbale fuori da `public_html`, scrive il segnale in `esiti/`, cancella `aperte/<impronta>.json`
così il gettone è usa-e-getta, e ringrazia. Stile minimo, preso dalla testata del sito, niente
cookie, niente Analytics, `noindex` nel meta e in `X-Robots-Tag`. `esiti/` e `aperte/` hanno un
`.htaccess` che nega tutto al web: la sessione le legge con l'API, che legge il disco.

- [x] **Step 3: Caricare e provare sul serio**

Caricare `approva/` con l'API Hostinger, verificare con `hosting_files_website-content` che
`esiti/` sia leggibile dall'API mentre dal web risponde 403, fare un giro di prova con una proposta
finta (aprire il link, confermare, vedere il segnale comparire), poi togliere la proposta finta.
Subito dopo il caricamento, unire il ramo in `main`.

---

### Compito 6: Innestare i due ritmi

**Files:**
- Modify: `agente-indicizzazione/giornaliero.py`, `agente-indicizzazione/settimanale.py`,
  `agente-indicizzazione/resoconto.py`, `agente-indicizzazione/LEGGIMI.md`
- Test: `agente-indicizzazione/prove/prova_ritmi.py`

**Interfaces:**
- Produces: `settimanale.py --proposte` scrive le proposte nuove e l'email;
  `giornaliero.py --esegui` prende gli esiti letti dalla sessione e torna cosa ha applicato e cosa
  va caricato.

- [x] **Step 1: Prove che falliscono**

Con `stato/ferma` presente, i due ritmi escono subito, non toccano niente e lo dicono. Senza esiti,
il giornaliero fa i suoi controlli di oggi e non applica niente. Con un esito «no», la proposta
diventa `scartata` con il motivo e non si ripropone. Con un esito «sì», il giornaliero torna
l'elenco dei file da caricare e la proposta diventa `applicata` solo **dopo** che chi chiama
conferma il caricamento.

- [x] **Step 2: Innestare**

Nel giornaliero, dopo i controlli di oggi: leggi gli esiti passati dalla sessione, applica quello
che è approvato, torna i file da caricare. Nel settimanale, dopo l'analisi di oggi: le occasioni,
le proposte, l'email, la verifica a 28 giorni delle applicate (clic e impressioni prima e dopo; se
è peggiorata, una proposta di ritorno alla versione precedente — proposta, non applicata). Il
guardiano: se l'ultimo giro di un ritmo è più vecchio del dovuto, il resoconto lo dice in cima.

- [x] **Step 3: Aggiornare LEGGIMI** — i prompt restano da aggiornare: le attività
girano su `main` da GitHub, e finché il codice non è spinto cambiarli romperebbe l'agente.

Riscrivere `LEGGIMI.md`: l'agente ora propone ed esegue sul sì, con la tabella dei freni e il modo
di fermarlo. **Solo quando le prove passano e il giro di prova del Compito 5 è andato bene**,
aggiornare i prompt delle due attività con `mcp__claude-code-remote__update_trigger`
(`trig_015hPztDEhEkyZ1XkyGSGMXD`, `trig_019Uezqws1JGS5zwAm1oqM1F`), senza cancellarle e ricrearle:
i passi nuovi sono leggere `approva/esiti/` con Hostinger, passarli allo script, caricare i file
che lo script indica, e unire in `main` subito dopo.

**Da fare a mano, una volta sola, e va detto a Maurizio:** l'attività settimanale non porta
**nessun** connettore (`mcp_connections: []`), quindi oggi non potrebbe né mandare l'email né
leggere Hostinger. Si apre «Veleco: indicizzazione, controllo settimanale» su claude.ai e si
attivano **Gmail** e **Hostinger**. Dall'API non si può fare: `update_trigger` cambia nome, orario,
stato e prompt, non i connettori.
