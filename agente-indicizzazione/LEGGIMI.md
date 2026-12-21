# Agente di indicizzazione — concessionariovelecoitalia.it

Guarda come Google e Bing vedono il sito, prepara proposte di modifica sulle parole chiave, le
manda per email con un pulsante, e **solo sul sì** le esegue: applica il testo
approvato, pubblica, fa il commit, avvisa i motori. **Non decide niente**: decide Maurizio, una
proposta per volta.

Creato il 30/11/2026 come agente di sola lettura; dall'1/12/2026 propone ed esegue sul sì.

## Come fermarlo

Un file `agente-indicizzazione/stato/ferma` nel repository, con dentro il motivo se si vuole:
tutti e due i ritmi escono subito senza toccare niente e lo scrivono nel resoconto.

## Il giro delle proposte

1. **Lunedì** il controllo settimanale cerca le occasioni: le ricerche degli ultimi 28 giorni
   che il sito non intercetta, soprattutto quelle per cui una pagina compare ma che **non
   nomina mai**. Al massimo tre proposte, una per pagina. Guarda solo le ricerche **congrue**
   (vedi sotto): «scooter elettrico» secco porta chi cerca un due ruote, e non è il nostro.
2. Per ognuna, la sessione scrive la frase (con le parole del sito e la voce di Valentina) e
   `proposte.py` controlla che sia ammissibile: niente prezzi, niente dati tecnici, niente
   pagine legali, e il punto d'inserimento deve esistere una volta sola.
3. **Una email sola**, il lunedì: in cima il resoconto di quello che il controllo ha
   analizzato, sotto le proposte numerate, ognuna con cosa fa, **perché** serve (i numeri
   della ricerca), la frase che si leggerà sulla pagina, il codice esatto e il pulsante
   «Guarda e decidi». Niente altro. Fino all'1/12/2026 le email erano due, resoconto e
   proposte separate; Maurizio ne ha chiesta una.
4. Il pulsante apre `/ok/<gettone>` — che il `.htaccess` serve con `/approva/index.php` senza
   redirect — e quella pagina **rimostra** la proposta e offre i due pulsanti, sì e no: un clic
   dall'email non decide niente, perché i programmi di posta aprono i link da soli.
   L'indirizzo è corto e senza parametri di proposito: davanti a un link con una query lunga,
   Gmail ci mette davanti la sua pagina «Redirect Notice» invece di aprirlo (1/12/2026).
5. **Al giro successivo** (giovedì, oppure il lunedì dopo) l'attività legge le risposte, applica
   quelle approvate, carica i file, fa il commit e manda IndexNow. Il gettone dura 7 giorni e
   conta il momento del clic, non quello dell'esecuzione: un sì dato in tempo non scade mai
   perché l'attività gira due volte a settimana.

Il gettone vale una volta sola e scade in 7 giorni. Nel repository non c'è mai il gettone in
chiaro, solo il suo sha256.

## Quali ricerche conta e quali butta via

Non tutte le ricerche che portano impressioni sono nostre. Maurizio, l'1/12/2026: «tutte le
ricerche che non sono congrue vanno eliminate. Certo, scooter elettrico non è il nostro
target.» Quindi `occasioni.py` tiene una ricerca solo se nomina qualcosa di nostro: la marca o
un modello (veleco, faster, sharpy, zt15…), chi ne ha bisogno (anziani, disabili, mobilità
ridotta, invalidità, legge 104, IVA al 4%…), o una categoria che un due ruote non è (mobility
scooter, 3 o 4 ruote, quadriciclo, coperto, con tetto).

Sui 28 giorni dell'1/12/2026: dentro 150 ricerche (2.202 impressioni, **tutti e 14 i clic**),
fuori 103 (374 impressioni, **zero clic**). Le più grosse buttate via: «scooter elettrico»
(124 impressioni), «motorino elettrico» (21), «scooter elettrici genova» (16).

Per correggere la regola caso per caso c'è `agente-indicizzazione/ricerche-escluse.txt`:
una riga con la frase la butta fuori per sempre, una riga che comincia con `+` la tira dentro
anche se la regola non la riconoscerebbe. Un «mai» vince sempre su un «+».

Due scelte fatte da Claude, da ribaltare lì se non piacciono: **«scooter senza patente» resta
fuori** (da solo prende anche chi cerca un cinquantino, anche se abbiamo una pagina sul tema) e
**«coperto»/«con tetto» restano dentro** (ci abbiamo scritto un articolo apposta).

## I freni

| Freno | Il guasto che impedisce |
|---|---|
| Si applica il testo **scritto nella proposta**, byte per byte | che online finisca qualcosa di diverso da quello che Maurizio ha letto |
| Il sì è legato all'impronta della proposta | che un sì valga per un testo diverso |
| Prima di applicare, la pagina dev'essere ancora quella della proposta | che si sovrascriva una modifica fatta a mano |
| Controllo delle perdite: titolo, h1, link, immagini, dati strutturati, canonical, max 15% delle parole, nessun noindex nuovo | che un'aggiunta mal fatta faccia sparire la pagina |
| Nessun numero con un'unità o una valuta, mai, nemmeno se è già sulla pagina | che l'agente scriva su prezzi e dati tecnici |
| Gettone usa-e-getta, 7 giorni, risposte fuori da `public_html` | che un link finito in giro applichi qualcosa |
| Il file `stato/ferma` | che non ci sia modo di fermarlo in fretta |
| Il guardiano: se un ritmo non gira, il resoconto lo dice in cima | che resti rotto in silenzio |

## Perché la sessione fa una parte del lavoro

Da Python non si raggiungono né Hostinger né Gmail: il connettore è uno strumento della
sessione, non un'API con una chiave nell'ambiente. Quindi gli script **preparano** (ecco i file
da caricare, ecco l'email da mandare) e **registrano** l'esito, e la sessione dell'attività
pianificata fa il caricamento, l'email e il git. È la stessa divisione di prima.

## Quando gira

| Quando | Cosa |
|---|---|
| Lunedì alle 7:00 | Esegue i sì arrivati, poi controllo completo e proposte (una email) |
| Giovedì alle 7:00 | Esegue i sì arrivati, poi controllo tecnico leggero (una email) |

Un'attività pianificata sola, «Veleco: indicizzazione (lunedì e giovedì)», `trig_015hPztDEhEkyZ1XkyGSGMXD`,
connettori Gmail e Hostinger. Il suo testo sta anche nel repository, in `prompt-attivita.md`: se i due si
discostano vale quello dell'attività. `prompt-settimanale.md` è il testo della vecchia attività del lunedì,
tenuto per storia.

**Perché due volte a settimana** (21/12/2026, deciso da Maurizio): dall'1 al 21 dicembre il controllo
giornaliero ha dato 19 volte su 21 «tutto a posto», e i due problemi trovati erano di media importanza.
Prima c'erano due attività, giornaliera (7:00) e settimanale (lunedì 7:20, `trig_019Uezqws1JGS5zwAm1oqM1F`, ora
spenta): il lunedì partivano due email e i due commit su `main` andavano in conflitto su `storico.jsonl`.
Con un giro solo al giorno il conflitto non c'è più. Lo stato delle attività prima del cambio è salvato sul Mac
in `~/claude-access/automazioni-backup/`.

Gira da sola nell'ambiente cloud: ogni volta parte una sessione nuova, che esegue gli
script e manda l'email. Non c'è niente da avviare a mano.

## Cosa controlla

**Il giovedì**
1. La sitemap di oggi contro quella dell'ultimo controllo: pagine nuove, modificate, sparite.
2. Per le nuove e modificate: segnalazione a Bing e Yandex con IndexNow, e ispezione su
   Search Console. Una pagina non si risegnala se la sua data di modifica non è cambiata.
3. `robots.txt` non deve bloccare le pagine importanti, e nessuna pagina deve avere
   `noindex` per sbaglio (si guardano sia il meta tag sia l'intestazione `X-Robots-Tag`).
4. Tutte le pagine della sitemap devono rispondere 200, senza catene di redirect.

**Il lunedì** (al posto del controllo leggero)
1. Ogni pagina ispezionata su Search Console: indicizzata o no, e perché.
2. Stato della sitemap inviata, errori e avvisi.
3. Core Web Vitals e usabilità mobile.
4. Clic e impressioni rispetto alla settimana prima.
5. Per ogni pagina non indicizzata: causa probabile e cosa correggere sul sito.

## Il resoconto

Arriva a **info@camecomunicazione.it**. In alto c'è «tutto a posto» oppure l'elenco dei
problemi in ordine di gravità (GRAVE, DA GUARDARE, MINORE), poi il quadro, i numeri della
ricerca e come andava nei controlli precedenti.

**Il lunedì il resoconto non viaggia da solo:** sta in cima all'unica email della settimana,
scritto da `posta.py` in HTML leggibile, e sotto ci sono le proposte. Il formato a macchina da
scrivere di `resoconto.py` resta al **controllo giornaliero**, che di proposte non ne fa.
Se il controllo del lunedì non arriva in fondo, l'email parte comunque e dichiara che il
resoconto manca: un pezzo che manca in silenzio è peggio di un pezzo che manca dichiarato.

**La terza sezione: «Da far indicizzare»** (1/12/2026 sera, chiesta da Maurizio: «deve
indicizzare anche le pagine»). In fondo all'email: gli indirizzi da far indicizzare, uno per
riga e col motivo, più un link che apre Search Console sulla proprietà giusta. Maurizio incolla
l'indirizzo nella casella in alto («Controlla qualsiasi URL»), preme Invio e poi «Richiedi
indicizzazione». Ci finiscono le pagine che Google non ha (dal controllo di stamattina, col
motivo) e quelle che cambiano se approva una proposta di quell'email. Se non c'è niente da
chiedere, la sezione non compare.

**Le pagine già chieste restano fuori** (4/12/2026). L'elenco lo rifà il controllo ogni lunedì
dallo stato di indicizzazione, quindi senza un filtro riproporrebbe ogni settimana le stesse
pagine — e ripresentarle non serve: Google risponde che «l'invio ripetuto di una stessa pagina
non altera la posizione nella coda o la priorità». L'agente non può premere il pulsante, quindi
non può nemmeno accorgersi da sé che la richiesta è stata fatta: glielo si dice dopo averla
fatta, con

    python3 -I agente-indicizzazione/chieste.py /contatti/ /privacy-policy/
    python3 -I agente-indicizzazione/chieste.py --elenco

che scrive `stato/indicizzazione-chieste.json` (indirizzo → data). `comune.in_coda` decide: una
pagina chiesta resta fuori dall'elenco, ma ci torna se è cambiata dopo la richiesta (lastmod
della sitemap più recente della data) o se sono passati più di `GIORNI_RICHIESTA` giorni, 30,
senza che Google l'abbia presa. Sulla sitemap non si fa affidamento da sola: il `lastmod` di
questo sito si scrive a mano, e se nessuno l'aggiorna la modifica non si vede — per questo
conta anche il limite dei giorni. Il registro in prosa, con lo stato di partenza di ogni
richiesta e cosa ricontrollare, è in `richieste-a-mano.md`.

**Perché non un link per pagina:** l'indirizzo che aprirebbe l'ispezione di una singola pagina
(`search.google.com/search-console/inspect?resource_id=…&id=…`) **non esiste più**. Provato
nel browser l'1/12/2026 in tutte le forme: risponde sempre 404, mentre le altre rotte della
stessa applicazione rispondono. Quindi si dà l'indirizzo da copiare, non un link che si
romperebbe in silenzio.

**Chi preme il pulsante.** Non Claude Code dalla sessione cloud: il classificatore della
modalità automatica nega qualunque scrittura nella pagina, anche il solo `focus()` sulla casella
(provato l'1/12/2026; navigazioni e letture invece passano). Lo preme Maurizio, oppure **Claude
nell'app desktop**, che guida Chrome: il prompt pronto è in
`agente-indicizzazione/prompt-indicizzazione-chrome.md`, si incolla sostituendo l'elenco degli
indirizzi con quelli dell'email.

Perché non lo fa l'agente da sé: **per le pagine normali Google non ha nessuna API**.
L'Indexing API vale solo per annunci di lavoro e dirette, e il pulsante di Search Console non
ha un equivalente da chiamare. A Bing e Yandex invece ci pensa il controllo giornaliero da
solo, con IndexNow. Dopo che una proposta è stata applicata, `giornaliero.py --confermato`
restituisce anche `da_indicizzare`, con lo stesso link per le pagine toccate.

Una cosa che nell'email **non** c'è più, da quando è una sola (1/12/2026, «niente altro»): il
commento scritto a mano dalla sessione in coda al resoconto. Si rimette cambiando il testo
dell'attività pianificata.

## Lo storico

`stato/storico.jsonl` — una riga per controllo, in ordine di tempo. Si legge così:

    python3 -I -c "import json;[print(json.loads(r)['data'], json.loads(r)['tipo'], len(json.loads(r)['problemi']),'problemi') for r in open('agente-indicizzazione/stato/storico.jsonl')]"

`stato/proposte.jsonl` — una riga per proposta, e una riga nuova ogni volta che cambia stato
(`proposta`, `approvata`, `applicata`, `scartata`, `scaduta`): vale l'ultima. Una proposta
scartata non si ripropone **mai più**, e una pagina applicata non si ritocca per 28 giorni.

Gli altri file di `stato/` servono all'agente e non si modificano a mano:
`sitemap-precedente.json` (il confronto di ieri), `indexnow-inviati.json` (per non
risegnalare due volte la stessa pagina), `indexnow.json` (la chiave), `esiti-letti.json`
(i segnali di `approva/esiti/` già letti, per non rileggerli).

## Le prove

    python3 -I agente-indicizzazione/prove/tutte.py            # tutte
    python3 -I agente-indicizzazione/prove/tutte.py prova_posta

I metodi si chiamano `prova_*`: `python3 -m unittest discover` non ne raccoglie nessuno e le
prove risulterebbero verdi senza essere mai girate. Quelle di `/approva/` eseguono il PHP
davvero, a riga di comando; se `php` non c'è si saltano.

## A mano

    # le proposte (il controllo va lanciato PRIMA: scrive il resoconto che finisce in cima)
    python3 -I agente-indicizzazione/settimanale.py --occasioni     # cosa si potrebbe proporre
    python3 -I agente-indicizzazione/settimanale.py --proponi < candidati.json
    python3 -I agente-indicizzazione/settimanale.py --email         # l'email col solo resoconto
    # l'esecuzione, con gli esiti letti da approva/esiti/ con il connettore Hostinger
    python3 -I agente-indicizzazione/giornaliero.py --esegui < esiti.json
    python3 -I agente-indicizzazione/giornaliero.py --confermato <ident> ...

    # i controlli di sempre
    python3 -I agente-indicizzazione/giornaliero.py   | python3 -I agente-indicizzazione/resoconto.py
    python3 -I agente-indicizzazione/settimanale.py   | python3 -I agente-indicizzazione/resoconto.py
    python3 -I agente-indicizzazione/resoconto.py --ultimo           # l'ultimo controllo fatto
    python3 -I agente-indicizzazione/resoconto.py --ultimo --html    # per il corpo dell'email

Serve `GOOGLE_SERVICE_ACCOUNT_JSON_B64` nell'ambiente (account di servizio
`claude-veleco@veleco-italia`, che ha accesso a Search Console). Il settimanale ci mette
qualche minuto: ispeziona ogni pagina una per una.

## Due cose da sapere

**IndexNow è attivo dal 30/11/2026.** Il file della chiave
`public_html/61862ab8789f7300e8da75ab601b1de3.txt` è online (risponde 200 con il contenuto
giusto) e nel controllo del 30/11 Bing e Yandex hanno accettato le segnalazioni (202 tutti e
due). Funziona da solo: se un giorno le risposte tornano a essere rifiuti, la prima cosa da
controllare è che quel file sia ancora al suo posto.

**Google non si può avvisare via API.** L'Indexing API di Google vale solo per annunci di
lavoro ed eventi in diretta: per le pagine normali non esiste un modo di chiedere
l'indicizzazione da programma. Noi possiamo solo tenere la sitemap in ordine, ispezionare
lo stato, e — quando una pagina resta fuori — chiedere l'indicizzazione a mano in Search
Console. IndexNow serve a Bing e Yandex, non a Google.

**PageSpeed senza chiave ha una quota piccola** e ogni tanto risponde 429. L'agente
riprova una volta e poi lo annota. Se dà fastidio, si aggiunge una chiave API gratuita.

## Tre dettagli che si scoprono solo leggendo il codice

**`titolo` e `meta-description` sostituiscono, e il testo vecchio vive in più posti.**
Su queste pagine il titolo è scritto tre volte (il tag `<title>`, `og:title`, `twitter:title`)
e la descrizione due o tre. Quindi per questi due tipi l'ancora si può dare in due modi:
la **frase nuda**, e allora viene cambiata in tutti i posti della testata dove compare — che è
quello che si vuole, perché `og:` e `twitter:` devono restare uguali al titolo; o il **tag
intero** `<title>…</title>`, e allora cambia solo quello. Se una delle occorrenze sta nel
**corpo** della pagina, e non fra titolo e meta, non si sostituisce niente: cambiare il testo
visibile non è il lavoro di una proposta sul titolo. Succede davvero, per esempio sulla guida
`mobility-scooter-cosa-sono`, dove la descrizione è ripetuta nell'apertura della pagina.
Per `meta-description` il tag intero **non** si può usare: `testo_ben_formato` rifiuta un testo
che contenga `<meta`, `<link `, `<script`, `<style`, `<iframe` o un tag di chiusura della
pagina, perché una proposta aggiunge parole e non comportamenti. Si passa la frase nuda.
Per tutti gli altri tipi il testo viene inserito **subito prima** dell'ancora, così l'ancora
resta intera, e l'ancora deve comparire una volta sola.

**L'impronta della pagina è calcolata sul file locale, non su quello online.**
`applica_testo` rifiuta di scrivere se il file del repository non è più quello su cui era
stata fatta la proposta — ma non sa niente del server. Se qualcuno ha modificato la pagina
**online** a mano, il controllo non lo vede. Per questo il prompt dell'attività giornaliera
impone, prima di ogni caricamento, di scaricare la versione online e confrontarla con
`git show HEAD:<percorso>`, cioè con la versione di partenza: se differiscono non si carica
niente e lo si scrive nell'email. È lo stesso controllo che `CLAUDE.md` chiede per ogni
caricamento via API, e qui è l'unica cosa che impedisce di sovrascrivere il lavoro di un
altro.

**Gli esiti vanno passati col nome del file.** La pagina `approva/index.php` scrive un
segnale con `ident`, `impronta`, `risposta` e `quando`, e nient'altro. Il campo `file` lo
aggiunge la sessione, col nome del file letto da `approva/esiti/`: serve a
`stato/esiti-letti.json` per non rileggere due volte lo stesso sì. Un esito senza `file`
viene considerato nuovo ogni giorno; non combina guai (la seconda volta l'impronta della
pagina non torna e la modifica viene rifiutata) ma fa comparire ogni mattina la stessa nota.

## Provare un testo senza scrivere niente

    python3 -I agente-indicizzazione/prova-a-secco.py agente-indicizzazione/candidati-pronti.json

Applica ogni candidato su una copia in memoria della pagina e dice se passerebbe, con quante
righe cambierebbe. Non scrive niente, non tocca il registro, non consuma gettoni: serve a
provare un testo prima di farne una proposta vera. In `candidati-pronti.json` stanno i testi
in attesa del via di Maurizio (`nome`, `pagina`, `tipo`, `punto`, `testo`).

**Un limite da sapere:** dove la descrizione della pagina è ripetuta anche nei dati strutturati
JSON-LD — come in `/guida/mobility-scooter-cosa-sono/` — la proposta `meta-description` viene
**sempre** fermata, perché una delle occorrenze è fuori dalla testata. È giusto così: una
proposta sulla descrizione non deve riscrivere di nascosto i dati strutturati. Su quelle pagine
la descrizione si cambia a mano, nei due o tre posti, in un lavoro a parte.
