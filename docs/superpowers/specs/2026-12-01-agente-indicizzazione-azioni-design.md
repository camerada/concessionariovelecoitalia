# Agente di indicizzazione che agisce — progetto

Data: 1/12/2026 · Deciso con Maurizio in sessione · Stato: da approvare

## Intento

Oggi l'agente di indicizzazione guarda e manda un'email. Deve diventare un agente che
**ogni giorno verifica e, quando serve, agisce**: modifica il sito per far salire le pagine
nelle ricerche, segnala le pagine ai motori, e quando la modifica riguarda prezzi, consegna
o condizioni si ferma e chiede il via a Maurizio con una notifica.

### Perché adesso

I numeri dicono che il problema non è più l'indicizzazione: 22 pagine su 24 sono su Google e
le due che mancano (`/contatti/`, `/privacy-policy/`) non portano clienti. Il problema è la
**posizione** e il **tasso di clic**. Dai dati di Search Console (1–28 novembre 2026):

| Frase | Impressioni | Clic | Posizione |
|---|---|---|---|
| mobility scooter | 154 | 0 | 9,1 |
| scooter elettrico | 124 | 0 | 3,7 |
| scooter elettrico per anziani codice della strada | 91 | 0 | 32,5 |
| scooter per anziani senza patente | 61 | 0 | 31,9 |
| scooter elettrici genova | 16 | 0 | 1,1 |

Due buchi distinti: frasi dove siamo in prima pagina e **nessuno clicca** (titolo e descrizione
nel risultato), e frasi con molte impressioni dove siamo **a un passo** dalla prima pagina
(contenuto da rinforzare). Entrambi si chiudono con modifiche al sito, che un agente può fare.

## Obiettivi

1. Ogni giorno una **verifica** e una **decisione**: agire o non agire, con il motivo scritto.
2. Le modifiche che non toccano prezzi e condizioni l'agente le fa e le pubblica da solo.
3. Le modifiche che toccano prezzi, consegna, condizioni, promozioni, disponibilità o
   specifiche tecniche diventano una **richiesta di approvazione** su GitHub, con notifica.
4. Un registro «azione fatta → posizione prima/dopo», così l'agente sa cosa ha funzionato e
   smette di insistere su quello che non funziona.
5. Gira da solo sul Mac, senza che Maurizio avvii niente.

## Non obiettivi

- Non è un generatore di contenuti: non scrive articoli nuovi né post social.
- Non tocca Merchant Center, la scheda Google, Instagram, Metricool.
- Non inventa pagine nuove da sé (vedi «le pagine nuove» più sotto).
- Non ottimizza la velocità del sito: la misura e la segnala.

## Anti-obiettivi (il lavoro è fallito se succede questo)

- **Un prezzo, un tempo di consegna o una condizione di vendita cambiano sul sito senza che
  Maurizio li abbia approvati.** È il rischio più grave: lì si sbaglia con un cliente.
- Il sito cambia così spesso che non si capisce più quale modifica ha funzionato.
- `main` e il sito online divergono, e un `git pull` + `carica.sh` dal Mac rimette online la
  versione vecchia.
- L'agente gira, fallisce e nessuno se ne accorge.

## Vincoli verificati

| Vincolo | Verifica |
|---|---|
| **Google non ha API per «Richiedi indicizzazione»** | L'Indexing API vale solo per annunci di lavoro ed eventi. Il pulsante esiste solo nel browser |
| **Una sessione cloud non può raggiungere il Mac da sola** | L'aggancio richiede un clic umano ogni volta: nessun permesso lo rende automatico |
| **Claude in Chrome non si avvia da solo** | L'estensione la apre una persona dal pannello laterale |
| **Chrome ≥136 ignora la porta di debug sul profilo predefinito** | Serve un profilo dedicato con `--user-data-dir` diverso ([Google](https://developer.chrome.com/blog/remote-debugging-port?hl=it)) |
| **Claude non interattivo nega quello che non è preapprovato** | `claude -p` senza modo permessi parte in manuale e si ferma: serve l'elenco in `.claude/settings.json` |
| L'account di servizio ha **scrittura** su Search Console | `permissionLevel: siteFullUser` |
| Brevo manda l'email dal Mac | Relay SMTP attivo su `smtp-relay.brevo.com:587`, 300 invii/giorno sul piano gratuito |
| `carica.sh` oggi **chiede conferma a mano** | `read -r ok`: va aggiunta una modalità non interattiva |

## Approcci considerati

**A — Tutto sul Mac** (scelto da Maurizio). Il Mac è sempre acceso e collegato, ha il repo, la
chiave SSH per pubblicare e il browser. `launchd` avvia Claude dal terminale; GitHub resta la
memoria e il canale di approvazione.
*Costo:* due installazioni in più (Chrome dedicato, Playwright) e i segreti in un file sul Mac.
*Vantaggio:* è l'unico che fa anche i clic nel browser, e ha un cervello solo.

**B — Analisi nel cloud, browser sul Mac.** Le attività pianificate cloud continuano a
misurare, un pezzo locale fa i clic.
*Scartato:* due pianificatori che modificano lo stesso sito si pestano i piedi, e il vantaggio
(gira a Mac spento) non serve a un Mac sempre accesso.

**C — Tutto sul Mac, senza browser.** Si rinuncia al pulsante «Richiedi indicizzazione».
*Scartato ma tenuto come ripiego:* vale poco (22 pagine su 24 già indicizzate) e il pezzo
browser è uno script a parte, quindi si può aggiungere o togliere senza rifare niente.

**Conseguenza di A:** le due attività pianificate cloud sull'indicizzazione
(`trig_015hPztDEhEkyZ1XkyGSGMXD` giornaliera, `trig_019Uezqws1JGS5zwAm1oqM1F` settimanale)
vengono **spente**, non cancellate, così si possono riaccendere se il Mac resta fermo.

## Com'è fatto

### Chi fa cosa: Python decide i fatti, Claude decide le scelte

Il lavoro deterministico resta in Python, come oggi: leggere la sitemap, chiamare Search
Console, segnalare con IndexNow, controllare le risposte, misurare gli effetti, pubblicare.
Il lavoro di giudizio è di Claude: quale occasione vale la pena, come si riscrive un titolo,
se una modifica è «libera» o «da approvare», cosa scrivere nell'email.

`launchd` avvia **Claude dal terminale** (`claude -p`) con un prompt fisso; Claude esegue gli
strumenti Python e prende le decisioni. Niente che possa essere deterministico viene lasciato
al giudizio.

### I tre livelli di azione

**Verde — fa e pubblica, poi lo scrive nell'email.**
- Titolo (`<title>`) e descrizione (`meta description`).
- Sottotitoli, paragrafi e domande frequenti di contenuto informativo.
- Link interni fra pagine esistenti, testo del link compreso.
- Testo alternativo delle immagini.
- `lastmod` della sitemap, IndexNow, reinvio della sitemap a Search Console.
- Richiesta di indicizzazione nel browser.
- Correzione di redirect o errori su indirizzi del sito.

**Rossa — prepara, apre la richiesta su GitHub, aspetta.**
Qualunque modifica che:
1. tocchi uno dei file protetti: `condizioni-vendita/`, `privacy-policy/`, `cookie-policy/`,
   `promo/`, `scooter-elettrico-anziani-prezzi/`, `presenta-un-amico/`, `assets/promo.js`; **oppure**
2. tocchi righe che contengono una parola sentinella: `€`, prezzo, prezzi, costo, consegna,
   spedizione, garanzia, omaggio, regalo, sconto, IVA, disponibil, magazzino, scorte, giorni,
   kg, km, W, V, Ah, `price`, `availability`, `shippingRate`, `deliveryTime`, `weight`,
   `InStock`, `backorder`.

I due controlli sono in OR e il dubbio vale come rosso. Questo copre la regola del progetto:
i testi su prezzi e consegna sono già definiti nel repo e non si cambiano da soli.

**Pagine nuove — sempre rossa** *(mia scelta, non una richiesta di Maurizio)*. Una pagina nuova
impegna la struttura del sito, la sitemap e il piano editoriale: anche se non parla di prezzi,
va approvata. Se Maurizio preferisce diversamente, è una riga da cambiare.

### Il ritmo

Verifica ogni giorno, modifiche quando servono, con quattro regole:

1. Una pagina toccata **non si tocca per 14 giorni**: prima non si sa se è servito.
2. Al massimo **una azione verde al giorno** e **tre a settimana**.
3. Se due azioni dello stesso tipo di fila non hanno dato effetto misurabile, l'agente
   **sospende quel tipo di azione** e lo scrive nell'email, invece di insistere a vuoto.
4. Niente modifiche se c'è una richiesta di approvazione aperta sulla stessa pagina.

### Il registro delle occasioni

`stato/occasioni.json`: per ogni frase trovata in Search Console, la pagina che la riceve, le
impressioni, la posizione, il tipo di azione proposta, la priorità e lo stato (nuova, scelta,
fatta, sospesa, scartata e perché).

La priorità pesa impressioni, distanza dalla prima pagina e **pertinenza commerciale**: le
frasi che indicano un due ruote (regola già del progetto: «scooter elettrico» generico non si
insegue) valgono poco anche con molte impressioni.

### Il registro degli effetti

`stato/azioni.jsonl`, una riga per azione: data, tipo, file toccato, pagina, frase, numeri
**prima** (posizione, clic, impressioni sui 28 giorni precedenti) e, dopo 14 giorni, numeri
**dopo** e un verdetto: meglio, uguale, peggio. È questo registro che fa funzionare la regola 3.

### Come arriva l'approvazione

1. L'agente prepara la modifica su un ramo `claude/agente-<data>-<cosa>`.
2. Apre una richiesta di modifica su GitHub con: cosa cambia, perché (la frase e i numeri),
   e cosa dice oggi il file.
3. Manda l'email con il link e le due righe di spiegazione.
4. Maurizio approva **unendo il ramo**, anche dal telefono.
5. Al giro dopo l'agente vede l'unione e **pubblica sul sito**.

Se non viene approvata resta lì. Dopo 14 giorni l'agente la ricorda una volta, poi la chiude.

### Il browser

`mac/richiedi-indicizzazione.js`: Playwright si collega via CDP al Chrome dedicato su
`127.0.0.1:9222`, apre lo strumento di controllo indirizzi di Search Console e chiede
l'indicizzazione. Regole:

- Solo pagine che l'API ha confermato **non indicizzate**.
- Al massimo **5 al giorno** (la quota di Google è intorno a 10).
- La stessa pagina non si richiede prima di **7 giorni**.
- Selettori per testo, non per classi: sopravvivono ai cambi di interfaccia.
- Se qualcosa non va: schermata in `stato/`, riga nell'email, e **non riprova** nello stesso giorno.

È il pezzo più fragile del progetto e va trattato come tale: se si rompe, tutto il resto
continua a funzionare.

### L'email

Una sola al giorno, a info@camecomunicazione.it, via SMTP di Brevo. In alto, in una riga:
cosa ha fatto, cosa aspetta approvazione, cosa è rotto. Poi i dettagli. Nei giorni in cui non
c'è niente da fare è una riga e basta.

## Le impostazioni sul Mac

| | Cosa | Chi |
|---|---|---|
| 1 | Repo aggiornato e chiave SSH `came` — già presenti | — |
| 2 | `~/.veleco/ambiente.sh` (permessi 600) con `GOOGLE_SERVICE_ACCOUNT_JSON_B64` e `BREVO_SMTP_KEY` | Maurizio |
| 3 | `.claude/settings.json`: elenco dei comandi preapprovati | agente |
| 4 | Due job `launchd` (giornaliero 7:00, settimanale lunedì 7:20) con blocco anti-sovrapposizione, log in `~/Library/Logs/veleco/`, percorsi assoluti | agente scrive, Maurizio carica |
| 5 | Chrome dedicato: profilo `~/.veleco/chrome`, porta 9222, avvio al login, ingresso in Google una volta a mano | agente scrive, Maurizio entra |
| 6 | `npm i playwright` (solo il pacchetto: usa il Chrome del Mac, non scarica browser) | Maurizio, un comando |
| 7 | `carica.sh`: modalità non interattiva (`SENZA_CONFERMA=1`) senza toccare il comportamento di oggi | agente |

Se un pezzo manca, l'agente fa tutto il resto e lo scrive nell'email: non si blocca.

## Cosa resta a chi costruisce

- I pesi esatti della formula di priorità: si tarano sui dati veri al primo giro.
- I selettori di Search Console: da trovare sulla pagina vera.
- Il testo esatto dell'email e della richiesta di approvazione.
- Se riusare `giornaliero.py` e `settimanale.py` così come sono (sono buoni) o accorparli.
- L'elenco delle parole sentinella va riletto una volta sul contenuto vero delle pagine
  protette, per sicurezza che non ci siano falsi negativi.

## Come si vede che funziona

Dopo un mese: il registro degli effetti ha almeno sei azioni con verdetto; le frasi in
posizione 8–30 con molte impressioni sono meno di oggi; i clic settimanali sono sopra i 18 di
adesso. E nessuna modifica a prezzi o condizioni è andata online senza approvazione.
