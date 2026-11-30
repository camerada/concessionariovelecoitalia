# HANDOFF – concessionariovelecoitalia

Passaggi di consegne del progetto, dal più recente. Li scrive Claude con la skill handoff (a mano scrivendo "handoff", o in automatico oltre i 300.000 token).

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
