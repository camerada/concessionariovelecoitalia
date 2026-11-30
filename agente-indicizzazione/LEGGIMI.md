# Agente di indicizzazione — concessionariovelecoitalia.it

Guarda come Google e Bing vedono il sito, e avvisa per email. **Non tocca mai il sito**:
segnala e propone la correzione, applicarla è una decisione di Maurizio.

Creato il 30/11/2026.

## Quando gira

| Quando | Cosa | Attività pianificata |
|---|---|---|
| Ogni giorno alle 7:00 | Controllo leggero | «Veleco: indicizzazione, controllo giornaliero» |
| Lunedì alle 7:20 | Controllo completo | «Veleco: indicizzazione, controllo settimanale» |

Girano da sole nell'ambiente cloud: ogni volta parte una sessione nuova, che esegue lo
script e manda l'email. Non c'è niente da avviare a mano.

## Cosa controlla

**Ogni giorno**
1. La sitemap di oggi contro quella di ieri: pagine nuove, modificate, sparite.
2. Per le nuove e modificate: segnalazione a Bing e Yandex con IndexNow, e ispezione su
   Search Console. Una pagina non si risegnala se la sua data di modifica non è cambiata.
3. `robots.txt` non deve bloccare le pagine importanti, e nessuna pagina deve avere
   `noindex` per sbaglio (si guardano sia il meta tag sia l'intestazione `X-Robots-Tag`).
4. Tutte le pagine della sitemap devono rispondere 200, senza catene di redirect.

**Il lunedì, in più**
1. Ogni pagina ispezionata su Search Console: indicizzata o no, e perché.
2. Stato della sitemap inviata, errori e avvisi.
3. Core Web Vitals e usabilità mobile.
4. Clic e impressioni rispetto alla settimana prima.
5. Per ogni pagina non indicizzata: causa probabile e cosa correggere sul sito.

## Il resoconto

Arriva a **info@camecomunicazione.it**. In alto c'è «tutto a posto» oppure l'elenco dei
problemi in ordine di gravità (GRAVE, DA GUARDARE, MINORE), poi il quadro, i numeri della
ricerca e come andava nei controlli precedenti.

## Lo storico

`stato/storico.jsonl` — una riga per controllo, in ordine di tempo. Si legge così:

    python3 -I -c "import json;[print(json.loads(r)['data'], json.loads(r)['tipo'], len(json.loads(r)['problemi']),'problemi') for r in open('agente-indicizzazione/stato/storico.jsonl')]"

Gli altri file di `stato/` servono all'agente e non si modificano a mano:
`sitemap-precedente.json` (il confronto di ieri), `indexnow-inviati.json` (per non
risegnalare due volte la stessa pagina), `indexnow.json` (la chiave).

## A mano

    python3 -I agente-indicizzazione/giornaliero.py   | python3 -I agente-indicizzazione/resoconto.py
    python3 -I agente-indicizzazione/settimanale.py   | python3 -I agente-indicizzazione/resoconto.py
    python3 -I agente-indicizzazione/resoconto.py --ultimo           # l'ultimo controllo fatto
    python3 -I agente-indicizzazione/resoconto.py --ultimo --html    # per il corpo dell'email

Serve `GOOGLE_SERVICE_ACCOUNT_JSON_B64` nell'ambiente (account di servizio
`claude-veleco@veleco-italia`, che ha accesso a Search Console). Il settimanale ci mette
qualche minuto: ispeziona ogni pagina una per una.

## Due cose da sapere

**IndexNow non è ancora attivo.** La chiave è stata creata, ma il file
`public_html/61862ab8789f7300e8da75ab601b1de3.txt` **non è ancora online**: va caricato
sul server (serve il connettore Hostinger). Finché non c'è, Bing e Yandex rifiutano le
segnalazioni e l'agente lo scrive nel resoconto. Appena il file è online funziona da solo.

**Google non si può avvisare via API.** L'Indexing API di Google vale solo per annunci di
lavoro ed eventi in diretta: per le pagine normali non esiste un modo di chiedere
l'indicizzazione da programma. Noi possiamo solo tenere la sitemap in ordine, ispezionare
lo stato, e — quando una pagina resta fuori — chiedere l'indicizzazione a mano in Search
Console. IndexNow serve a Bing e Yandex, non a Google.

**PageSpeed senza chiave ha una quota piccola** e ogni tanto risponde 429. L'agente
riprova una volta e poi lo annota. Se dà fastidio, si aggiunge una chiave API gratuita.
