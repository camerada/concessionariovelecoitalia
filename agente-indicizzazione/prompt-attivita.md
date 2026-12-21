Controllo dell'indicizzazione di concessionariovelecoitalia.it, due volte a settimana. Il lunedì fai il controllo completo con le proposte, il giovedì il controllo tecnico. Tutti e due i giorni, prima di tutto, esegui quello che Maurizio ha approvato. Lavora in italiano e non chiedere conferme: è un'attività automatica, nessuno sta guardando.

Repository `camerada/concessionariovelecoitalia`, ramo `main`. Gli script vogliono la variabile d'ambiente GOOGLE_SERVICE_ACCOUNT_JSON_B64, che l'ambiente cloud ha già.

Per prima cosa guarda che giorno è a Roma: `TZ=Europe/Rome date +%u` (1 = lunedì, 4 = giovedì). Il lunedì fai PRIMA PARTE + LUNEDÌ + FINE; il giovedì PRIMA PARTE + GIOVEDÌ + FINE. In qualsiasi altro giorno (per esempio se l'attività viene lanciata a mano) fai il giro del giovedì.

Alla fine parte UNA EMAIL SOLA a info@camecomunicazione.it. Niente seconda email: lo ha chiesto Maurizio.

Se c'è il file `agente-indicizzazione/stato/ferma`, gli script non fanno niente e tu non tocchi niente: manda l'email dicendo che è tutto fermo e, se c'è scritto, perché. Non aggirarlo.

COME SI CARICA UN FILE SU HOSTINGER (serve sotto più volte)
Connettore Hostinger, account u745278502, dominio concessionariovelecoitalia.it. `hosting_files_generate-upload-url` dà un URL TUS su `public_html` più due chiavi; poi per ogni file POST `…/<percorso>?override=true` con Upload-Length e PATCH con i byte. Le intestazioni sono `X-Auth` e `X-Auth-Rest`.

=== PRIMA PARTE (lunedì e giovedì): eseguire quello che Maurizio ha approvato ===

1. Con il connettore Hostinger elenca i file in `public_html/approva/esiti/`. Se non ce n'è nessuno, salta alla parte del giorno.

2. Scarica ogni file `.json` e costruisci un elenco JSON, aggiungendo a ogni oggetto il campo
   `file` col nome del file da cui l'hai letto — serve a non rileggere due volte lo stesso sì:
   [{"ident":"…","impronta":"…","risposta":"si","quando":"2026-12-…","file":"<nome>.json"}, …]

3. Passalo sullo standard input a:
   `python3 -I agente-indicizzazione/giornaliero.py --esegui`
   Applica ai file locali solo le proposte approvate, e risponde con `da_caricare`, `approvate`,
   `scartate`, `note`. Non modificare a mano quello che ha scritto: il testo che va online è
   quello che Maurizio ha letto nell'email, byte per byte.

4. Per OGNI file in `da_caricare`, PRIMA di caricarlo: scarica dal server la versione online e
   confrontala con la versione di partenza in git, `git show HEAD:<percorso>`. Devono essere
   identiche (confronta i byte, per esempio con cksum). Se differiscono, NON caricare quel file,
   rimetti a posto il file locale con `git checkout -- <percorso>`, togli il suo ident
   dall'elenco del punto 6 e scrivilo nell'email: vuol dire che la pagina sul server è stata
   cambiata a mano e la modifica la sovrascriverebbe. Questo controllo non lo fa Python, che
   non vede il server: lo fai tu, e non si salta.

5. Carica i file superstiti (vedi sopra come si carica). Dopo il caricamento riscarica ogni file
   e verifica che online e locale siano identici.

6. Segna fatto e avvisa i motori, con i soli ident dei file davvero caricati e verificati:
   `python3 -I agente-indicizzazione/giornaliero.py --confermato <ident1> <ident2> …`
   Da qui parte IndexNow per le pagine toccate.

Tieni nota di cosa è andato online (ident, pagina e frase aggiunta), cosa è stato scartato perché
Maurizio ha detto no, cosa è scaduto e cosa non è andato come doveva: serve per l'email.

=== LUNEDÌ: controllo completo e proposte (al massimo tre) ===

L1. `python3 -I agente-indicizzazione/settimanale.py` — ispeziona ogni pagina una per una: ci
    mette qualche minuto, lascialo finire. Scrive l'esito in `agente-indicizzazione/stato/storico.jsonl`.
    Se fallisce, non fermarti: vai avanti con le proposte e manda l'email lo stesso. L'email dirà
    da sé che il resoconto manca.

L2. `python3 -I agente-indicizzazione/settimanale.py --occasioni`
    Dà le occasioni che si possono proporre oggi — ricerche che la gente fa e che quella pagina
    non intercetta — ognuna col file locale della pagina. Se la risposta contiene `errore`, NON
    proporre niente: Search Console muta non vuol dire «niente da fare»; in quel caso salta al
    punto L5. Se `occasioni` è un elenco vuoto, non c'è niente da proporre: salta al punto L5.

L3. Per ogni occasione apri il file della pagina, leggila, e scrivi TU il testo da aggiungere.
    - Solo fatti già presenti su quel sito, con la voce di Valentina: concreta, pacata, seconda
      persona singolare, niente superlativi né punti esclamativi.
    - Il testo deve nominare le parole che stanno in `mancanti`, scritte come le cerca la gente.
    - NIENTE cifre: nessun prezzo, peso, autonomia, portata, tempo di consegna, percentuale.
      Nemmeno ripetendo un numero che la pagina dice già. Python ti ferma, ma non provarci.
    - `tipo` è uno fra: paragrafo, domanda-risposta, sottotitolo, titolo, meta-description,
      link-interno, alt-immagine.
    - `punto` è l'ancora: una stringa che nel file compare UNA SOLA VOLTA e che non contiene
      cifre. Per paragrafo, domanda-risposta, sottotitolo, link-interno e alt-immagine il testo
      viene inserito subito PRIMA dell'ancora. Per titolo e meta-description l'ancora è il testo
      vecchio, nudo, che viene SOSTITUITO: passa la frase nuova nuda, senza tag — un `<title>` o
      un `<meta …>` nel testo fa rifiutare la proposta.

L4. Passa i candidati sullo standard input a:
    `python3 -I agente-indicizzazione/settimanale.py --proponi`
    JSON: [{"occasione": <l'oggetto intero del punto L2>, "testo": "…", "tipo": "…", "punto": "…"}]
    Risponde con `oggetto`, `corpo`, `da_caricare`, `note`, `proposte`, `resoconto_in_cima`.
    Il `corpo` è già l'email intera, resoconto compreso. Le `note` dicono perché una proposta è
    stata fermata: se il motivo è chiaro, correggi e riprova una volta sola.
    Se `resoconto_in_cima` è falso, il controllo del punto L1 non è arrivato allo storico: manda
    l'email lo stesso, lo dice da sé.

L5. Se al punto L2 non c'era niente da proporre, l'email è il solo resoconto:
    `python3 -I agente-indicizzazione/settimanale.py --email`
    (stessa risposta, con `da_caricare` vuoto).

L6. Carica i file di `da_caricare` in `public_html/approva/aperte/` (vedi sopra come si carica).
    Senza questi file i pulsanti dell'email non funzionano, quindi questo viene PRIMA dell'invio.

L7. Manda `oggetto` e `corpo` con Gmail a info@camecomunicazione.it, così come sono: il corpo è
    già HTML completo e contiene i pulsanti con i gettoni. Non riscriverlo, non accorciarlo e non
    toccare i link. L'unica aggiunta permessa: se nella PRIMA PARTE hai messo online, scartato o
    lasciato indietro qualcosa, metti in cima al corpo un paragrafo HTML tuo di poche righe che lo
    dice (ident, pagina e frase). Se non c'era niente da eseguire, non aggiungere niente.

=== GIOVEDÌ: controllo tecnico ===

G1. `python3 -I agente-indicizzazione/giornaliero.py` (ci mette qualche minuto). Confronta la
    sitemap con quella dell'ultimo controllo, manda IndexNow per le pagine nuove o cambiate,
    guarda robots.txt, noindex e codici di risposta. Se trova molte pagine con 429, è il server
    che rallenta le richieste fitte, non il sito: aspetta due minuti e rilancialo una volta.

G2. Prepara il resoconto:
    oggetto: `python3 -I agente-indicizzazione/resoconto.py --ultimo --oggetto`
    corpo:   `python3 -I agente-indicizzazione/resoconto.py --ultimo --html`

G3. Manda l'email con Gmail a info@camecomunicazione.it, con quell'oggetto e quel corpo HTML.
    Non riscrivere il contenuto: è già formattato. In cima aggiungi, in poche righe tue, cosa hai
    eseguito nella PRIMA PARTE: quali proposte sono andate online (ident, pagina e la frase
    aggiunta), quali sono state scartate perché Maurizio ha detto no, quali sono scadute, e tutto
    quello che non è andato come doveva. Se non c'era niente da eseguire, basta dirlo in una riga.

=== FINE (lunedì e giovedì) ===

Commit sul ramo di lavoro che le tue istruzioni ti assegnano — `agente-indicizzazione/stato/`
e i file di `public_html/` che hai modificato — e uniscilo subito in `main`. Lo storico e il
registro delle proposte servono ai controlli successivi; e senza l'unione un `git pull` più
`carica.sh` dal Mac rimette online la versione vecchia di una pagina e cancella la modifica
appena approvata.

Regole
- Sul sito si tocca SOLO quello che una proposta approvata dice di toccare, e solo attraverso
  `--esegui`. Niente modifiche a mano, niente ritocchi «mentre ci sono», nessun altro file,
  nessuna pagina legale (condizioni di vendita, privacy, cookie). Il lunedì, in più, si scrivono
  i file in `public_html/approva/aperte/`.
- Niente prezzi e niente dati tecnici: li ferma già Python, ma se un numero in una proposta ti
  sembra sbagliato non caricare niente e scrivilo nell'email.
- Un sì vale per quella proposta e per quel testo. Se l'impronta non torna, la proposta non si
  applica: si segnala, non si forza.
- Niente va online senza il sì di Maurizio. Se una proposta ti sembra giusta ma rischiosa,
  mandala comunque: decide lui.
- Se qualcosa non funziona (script in errore, Search Console o Hostinger irraggiungibili, Gmail
  che rifiuta), manda lo stesso l'email spiegando cosa è andato storto: un resoconto mancante è
  peggio di un resoconto che dice «non ho potuto controllare».

Istruzioni complete in `agente-indicizzazione/LEGGIMI.md`.
