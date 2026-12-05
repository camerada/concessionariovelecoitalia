# Agente SEO che propone ed esegue — progetto

**Scritto il 1/12/2026.** Sostituisce `2026-12-01-agente-indicizzazione-azioni-design.md`, che
partiva da un altro presupposto (l'agente scriveva da sé, con un registro di fatti come freno).
La ricerca che sta sotto queste scelte — dieci agenti SEO open source letti uno per uno, con
cosa copiare e cosa no — è in `2026-12-01-agenti-seo-open-source-ricerca.md`.

## L'intento

Il sito di Concessionario Veleco Italia prende circa 20-40 clic a settimana da Google, quasi tutti
da ricerche di marca. Le ricerche che la gente fa davvero — «scooter elettrico per anziani senza
patente», «quanto dura la batteria», «si può andare sul marciapiede» — portano impressioni ma non
clic, perché nessuna pagina le nomina con le parole con cui vengono cercate.

L'agente serve a chiudere quella distanza, e lavora sulle **parole chiave**: le frasi e i titoli con
cui la gente cerca. Non sui prezzi e non sui dati tecnici, che sono già scritti sulle pagine,
confermati, e non si riscrivono.

## Come funziona, in una riga

**L'agente analizza, prepara una proposta, la manda a Maurizio per email. Se Maurizio dice sì,
l'agente la esegue da sé: modifica la pagina, la pubblica, chiede l'indicizzazione. Non decide
niente: decide Maurizio, una proposta per volta.**

## Obiettivi

- Far trovare le pagine per le ricerche che la gente fa e che oggi il sito non intercetta.
- Togliere lavoro a Maurizio: lui legge una proposta e dice sì o no, non scrive e non pubblica.
- Lasciare una traccia leggibile di ogni cosa fatta e di ogni cosa rifiutata.

## Non obiettivi

- Non è uno strumento di analisi: se finisce in un rapporto che nessuno applica, non è servito.
- Non pubblica articoli a ritmo industriale. Su un sito di 25 pagine ogni modifica pesa.
- Non inventa dati, non cerca volumi di ricerca a pagamento, non compra link.

## Anti-obiettivi (le cose che renderebbero il lavoro un danno)

1. **Una modifica online che Maurizio non ha approvato.** Vale anche per una modifica «giusta».
2. **Una cifra o un dato tecnico cambiato.** Prezzi, peso, autonomia, portata, condizioni di
   vendita: l'agente non li propone e non li tocca.
3. **Una pagina che perde quello che aveva**: testo, titolo, link interni, immagini, dati
   strutturati, canonical. Un'aggiunta mal fatta può far sparire una pagina dalle ricerche.
4. **Una proposta già rifiutata che ritorna.** Se Maurizio ha detto no, non lo deve ridire.
5. **Un agente che continua a girare rotto**, in silenzio, per settimane.

## Con cosa si fa (tutto roba che c'è già)

- **Attività pianificate dell'ambiente cloud**: quelle dell'agente di indicizzazione, che girano
  già ogni giorno alle 7:00 e il lunedì alle 7:20. Niente Mac, niente `launchd`, nessuna chiave
  da installare da nessuna parte: è la semplificazione più grossa rispetto al progetto
  precedente.
- **Chiave di servizio Google** `claude-veleco@veleco-italia` (variabile d'ambiente
  `GOOGLE_SERVICE_ACCOUNT_JSON_B64`): Search Console e GA4, in lettura.
- **Hostinger**: lo spazio di lavoro. L'API carica i file; la pagina di conferma del sì sta sul
  sito in `public_html/approva/` (noindex, non collegata, come fu `domande/` in ottobre) e le
  risposte si scrivono **fuori da `public_html`**, in `domains/.../approvazioni/`.
- **Brevo** (`smtp-relay.brevo.com`, 300 invii al giorno) per l'email a
  `info@camecomunicazione.it`.
- **IndexNow** per Bing: la chiave c'è già in `agente-indicizzazione/stato/indexnow.json`.
- **GitHub**: la memoria. Ogni modifica applicata diventa un commit sul ramo di lavoro.
- Solo libreria standard di Python.

Vincoli: niente chiavi nel repo; i testi delle proposte usano solo fatti già presenti sul sito;
niente elenco di comandi preapprovati dentro `.claude/settings.json` del repository.

## Il giro, passo per passo

1. **Analisi** (sola lettura). Search Console (query, pagine, posizione, impressioni, clic), le
   pagine del sito, la sitemap. GA4 per il comportamento.
2. **Occasioni.** Le query degli ultimi 28 giorni in quattro gruppi: quasi-prima-pagina (posizione
   5-20), domande, in crescita, scoperte (nessuna pagina le copre). Più il gruppo più utile: le
   query per cui una pagina compare ma che **non nomina mai**. Punteggio: impressioni ×
   opportunità. Soglia bassa (3 impressioni), perché i numeri del sito sono piccoli.
3. **Proposta.** Una proposta è **una modifica a una pagina**, e porta con sé: la ricerca che vuole
   intercettare e i suoi numeri; il testo esatto da aggiungere (frase, paragrafo, titolo, meta
   description); il punto esatto dove va; il confronto prima/dopo leggibile; e l'impronta di tutto
   questo.
4. **Email.** Le proposte della settimana, al massimo tre, ognuna con un pulsante «sì» e uno «no».
   Il pulsante apre `concessionariovelecoitalia.it/approva/`, che rimostra la proposta e chiede una
   conferma: un clic solo non basta, perché i programmi di posta aprono i link da sé. La risposta
   finisce in un file fuori dal sito.
5. **Esecuzione**, sul sì e solo sul sì. In ordine: la pagina online è ancora quella su cui era
   stata fatta la proposta → applica **esattamente** il testo approvato → controllo delle perdite →
   pubblica → commit e push → chiede l'indicizzazione a Google (Chrome, Search Console) e manda
   IndexNow a Bing → scrive nel registro cosa ha fatto.
6. **Verifica.** La pagina non si ritocca per 28 giorni. Il rapporto settimanale dice com'è andata:
   clic e impressioni prima e dopo, e se è peggiorata lo propone come ritorno alla versione
   precedente — proposta, non applicata.

## Cosa l'agente può proporre, e cosa non tocca mai

**Può proporre**: un paragrafo nuovo, una domanda e risposta nelle FAQ, un sottotitolo, il titolo
della pagina, la meta description, un link interno da una pagina a un'altra, l'alt di un'immagine.

**Non tocca mai, e non propone**: righe che contengono cifre (prezzi, peso, autonomia, portata,
tempi), i blocchi dei dati strutturati, le pagine legali (condizioni di vendita, privacy, cookie),
il `.htaccess`, la sitemap a mano. Se la modifica che servirebbe richiede una cifra nuova, la
proposta lo dice e si ferma lì: la scrive Maurizio.

## I freni, e a che servono

| Freno | Il guasto che impedisce |
|---|---|
| L'agente applica il testo **scritto nella proposta**, byte per byte, non lo rigenera al momento | che quello che va online non sia quello che Maurizio ha letto |
| Il sì è legato all'impronta della proposta | che un sì valga per un testo diverso |
| Prima di applicare, la pagina online deve essere ancora quella della proposta | che una modifica si sovrapponga a una fatta a mano nel frattempo |
| Controllo delle perdite: non più del 15% delle parole, e nessuna perdita di titolo, h1, link, immagini, dati strutturati, canonical; nessun noindex aggiunto | che un'aggiunta mal fatta faccia sparire la pagina |
| Niente cifre, niente dati strutturati, niente pagine legali | che un dato commerciale cambi senza una persona |
| Codice del sì usa-e-getta, scadenza 7 giorni, risposte salvate fuori da `public_html` | che un link finito in giro applichi qualcosa |
| Interruttore di stop: un file `agente-indicizzazione/stato/ferma` blocca tutto | che non ci sia modo di fermarlo in fretta |
| Il guardiano: se un ritmo non gira o va in errore, Maurizio lo viene a sapere | che resti rotto in silenzio |

## Il registro delle proposte

Un file (`agente-indicizzazione/stato/proposte.jsonl`), una riga per proposta, con lo stato:
`proposta`, `approvata`, `applicata`, `scartata` (con il motivo), `scaduta`. Due regole che ne
derivano: una proposta scartata non si ripropone mai più, e una applicata resta legata alla sua
data, perché la verifica a 28 giorni la ritrovi.

## I due ritmi (le attività pianificate che ci sono)

- **Giornaliero** (7:00): i controlli tecnici di oggi — sitemap contro il giorno prima, codici di
  risposta, noindex, redirect, IndexNow per le pagine nuove o modificate — più **l'esecuzione di
  quello che Maurizio ha approvato**. Email solo se c'è qualcosa da dire.
- **Settimanale** (lunedì 7:20): l'analisi delle parole chiave, le proposte, l'email con i
  pulsanti, com'è andata la settimana e la verifica a 28 giorni delle modifiche applicate.

Un terzo ritmo mensile si aggiunge solo se serve: per ora il settimanale copre anche la verifica.

**L'indicizzazione.** IndexNow (Bing, Yandex) parte da sé, è una chiamata HTTP. Il clic su
«Richiedi indicizzazione» di Google non si può fare dal cloud, perché vuole Chrome aperto e
loggato: l'email lo mette come voce con il link pronto da aprire, una riga per pagina. Si
automatizza pilotando Chrome sul Mac solo se il resto funziona e se vale la pena — è l'unico punto
che si rompe senza avviso quando Google cambia una pagina.

## Le decisioni di Maurizio che questo progetto mette per scritto

- L'agente propone e, sul sì, esegue in automatico: non esegue Maurizio e non esegue una sessione
  di Claude (1/12/2026). «Gli devo dare autorizzazione io dopo che mi fa le proposte.»
- Si usa quello che c'è — GitHub, le skill, Hostinger, le attività pianificate — e si tiene
  semplice (1/12/2026).
- Sull'ok fa tutto quello che serve, indicizzazione compresa (1/12/2026).
- Non scrive né ragiona su prezzi e dati tecnici: lavora sulle parole chiave (1/12/2026).
- Niente va online senza il suo via, blocco per blocco; l'email deve portare pulsanti cliccabili,
  col criterio «basta che mi spieghi cosa fa e se ritengo lo approvo».
- Il peso del Faster è quello del manuale: 116 kg piombo, 100 kg litio.

## Approcci considerati

1. **Agente che analizza e basta** (quello che c'è oggi): manda un resoconto, le modifiche le fa
   una persona. Scartato da Maurizio: «la gente fa delle proposte e poi se gli dico di sì le
   esegue».
2. **Agente che scrive da sé, con un registro dei fatti come freno** (il progetto precedente, un
   compito costruito e poi cancellato): 58 valori registrati, controllo su ogni cifra, approvazione
   solo per prezzi e pagine legali. Scartato perché decide l'agente, ed era un impianto grande per
   difendere una libertà che non serve.
3. **Agente che propone ed esegue sul sì** (questo): l'agente non decide, e il freno è semplice —
   esegue la proposta approvata e nient'altro. La proposta che Maurizio legge è il contratto.

## Cosa resta al costruttore

Come scrivere le frasi (le prende dal sito, e il taglio è quello della voce di Valentina), come
disegnare l'email e la pagina di conferma, dove mettere i file di stato. I numeri che contano — le
soglie, le scadenze, il 15%, i 28 giorni, gli orari — sono qui sopra.
