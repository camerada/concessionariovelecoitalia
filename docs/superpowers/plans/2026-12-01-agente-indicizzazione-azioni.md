# Agente di indicizzazione che agisce — piano di costruzione

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** far diventare l'agente di indicizzazione un agente che gira da solo sul Mac, modifica il sito per far salire le pagine nelle ricerche, segnala ai motori, e si fermaa chiedere il via quando la modifica tocca prezzi, consegna o condizioni.

**Architecture:** Python fa i fatti, Claude fa le scelte. Gli strumenti Python (deterministici, provati) leggono Search Console, estraggono i dati dai testi, misurano gli effetti, pubblicano e aprono le richieste di approvazione; `launchd` avvia `claude -p` con un prompt fisso, e Claude decide quale occasione vale la pena e come si riscrive un titolo. Tre ritmi: giornaliero tecnico che agisce subito, settimanale che legge e accumula senza toccare niente, mensile che fa l'infornata di modifiche.

**Tech Stack:** Python 3 della sola libreria standard (niente pip), `openssl` per firmare il token Google, `/bin/sh` per `carica.sh`, `osascript` per Chrome, `gh api` per GitHub, `smtplib` verso il relay SMTP di Brevo, `launchd` per l'avvio. Prove con `unittest` della libreria standard.

**Spec:** `docs/superpowers/specs/2026-12-01-agente-indicizzazione-azioni-design.md`

**Deciso dopo il progetto (Maurizio, 1/12/2026):** l'approvazione arriva **dall'email con un pulsante**, non dall'unione del ramo su GitHub. Parole sue: «basta che mi spieghi cosa fa e se ritengo lo approvo». Vale per ogni categoria, prezzi e condizioni compresi; in cambio l'email porta, per ogni riga che cambia, **il testo di prima e quello di dopo scritti per intero**, e una riga marcata quando si tocca un dato commerciale. L'email porta anche le **proposte fuori programma**: cose che l'agente ritiene da migliorare e che non rientrano nei suoi tre ritmi, ognuna con il suo pulsante. La richiesta su GitHub resta disponibile per chi vuole il diff, ma non è più l'unico canale. Il controllo del registro dei fatti **non si salta mai**: un valore che non risulta dal registro non va online, cliccato o no. Vedi il compito 11.

## Global Constraints

- **Solo libreria standard di Python 3.** Nessuna dipendenza da installare: il token Google si firma con `openssl` come fa già `comune.py`. Ogni script si lancia con `python3 -I`.
- **Gira su macOS** (Python 3 di sistema, `/bin/sh`, zsh) e le prove girano su Linux: niente percorsi `/Users/...` scritti dentro il codice, niente `osascript` nelle prove.
- **Italiano** in commenti, docstring, output, messaggi di commit e nomi di funzione, come il resto del repository.
- **Niente segreti nel repository.** `GOOGLE_SERVICE_ACCOUNT_JSON_B64` e `BREVO_SMTP_KEY` arrivano dall'ambiente, caricati da `~/.veleco/ambiente.sh` (permessi 600). L'elenco dei comandi preapprovati sta in `~/.veleco/permessi.json`, **fuori dal repository**.
- **Mai alterare il valore di un dato.** Togliere e mettere informazioni è libero, cambiarne il valore no: mai `2.300 €` al posto di `2.200 €`.
- **Mai `push --force`, mai risolvere un conflitto da solo.** Davanti a un conflitto l'agente si ferma e lo scrive nell'email.
- **Se un pezzo manca, l'agente fa tutto il resto e lo scrive nell'email: non si blocca.**
- **Valori esatti dal progetto**, da usare testualmente dove servono: Faster Piombo Gel `2.200 €`, Litio `2.850 €`; peso `116 kg` piombo e `100 kg` litio; `1000 W`, `60 V`, `20 Ah`, `45-60 km`, `12 km/h`, pendenza `17°`, portata `160 kg`, carica `8 h`; IVA agevolata al `4%`; garanzia `2 anni`; tre accessori in regalo fino al `31/12/2026`; consegna compresa nel prezzo in Italia continentale, Sicilia e Sardegna caso per caso.
- **Soglie fissate dal progetto**, da non reinventare: finestra di misura **28 giorni** contro i 28 precedenti; «meglio» = posizione migliore di almeno **3** posti oppure clic da **0 a 1 o più**; «peggio» = posizione peggiore di almeno **3** posti; due verdetti non positivi di fila sullo stesso tipo di azione lo sospendono **60 giorni**; una pagina toccata non si tocca per **28 giorni**; al massimo **5** richieste di indicizzazione al giorno e la stessa pagina non prima di **7 giorni**; una richiesta di approvazione si ricorda una volta dopo **14 giorni** e poi si chiude.
- **Prove:** `python3 -I agente-indicizzazione/prove/tutte.py [nome-modulo ...]`. I metodi di prova si chiamano `prova_*` come il resto del progetto, quindi **non** si usa `python3 -m unittest discover`, che raccoglie solo i metodi `test*` e non troverebbe nulla, dando per buone prove che non sono mai girate. Nessuna prova chiama la rete, `osascript`, `git`, `gh` o `ssh`: dove serve, si passa una funzione finta.

## Review Focus

Cinque casi che il progetto implica e che nessun passo coprirebbe da sé. Ognuno ha la sua prova nel compito che possiede il codice.

1. **Un valore giusto scritto in una forma diversa** (`2200 €`, `€ 2.200`, `2.200€`) passa invece di essere bloccato, e il sito perde la forma di casa. Il progetto dice «un valore del registro scritto diverso → bloccato»: va riconosciuto *quale* dato è, e poi pretesa la forma esatta. → Compito 1.
2. **Un numero legittimo e non commerciale** (`3 ruote`, `10 domande`, il CAP `16167`, il telefono `328 975 4412`) blocca ogni modifica, e l'agente non agisce mai più. → Compito 1.
3. **Search Console risponde con zero righe o con un errore**, e il registro delle occasioni viene svuotato: l'agente «scarta» tutto quello che aveva trovato prima. → Compito 3.
4. **Due giri nello stesso giorno** (`launchd` più un avvio a mano, o un giro che si pianta): doppie segnalazioni a IndexNow e contatore delle richieste di indicizzazione falsato. → Compito 7 per il contatore, Compito 9 per il blocco.
5. **`carica.sh --elenco` con un file che non esiste in locale, o con l'albero git sporco su file che l'agente non ha toccato**: pubblicazione parziale, e online finisce metà di una modifica. → Compito 5.

## Struttura dei file

Tutto l'agente resta sotto `agente-indicizzazione/`, dove già vive. `comune.py`, `giornaliero.py`, `settimanale.py` e `resoconto.py` si riusano: sono buoni (il progetto lasciava la scelta al costruttore, questa è la scelta).

| File | Di cosa risponde |
|---|---|
| `seo/fatti.json` | il registro dei fatti e delle omissioni deliberate: la legge di tutto quello che l'agente scrive |
| `agente-indicizzazione/fatti.py` | estrae i dati da un testo e li confronta col registro |
| `agente-indicizzazione/effetti.py` | registro «azione → prima/dopo», verdetti, sospensioni, pagine in quarantena |
| `agente-indicizzazione/occasioni.py` | registro delle occasioni, priorità, pertinenza commerciale, motivazione in tre parti |
| `agente-indicizzazione/pubblica.py` | git del giro e pubblicazione dei soli file toccati |
| `agente-indicizzazione/approvazione.py` | rami e richieste di modifica su GitHub, promemoria e chiusura |
| `agente-indicizzazione/browser.py` | Chrome via AppleScript: richiesta di indicizzazione e volumi di Keyword Planner |
| `agente-indicizzazione/posta.py` | l'email dal Mac col relay SMTP di Brevo |
| `agente-indicizzazione/guardiano.py` | il controllo dal cloud che l'agente sia vivo |
| `agente-indicizzazione/istruzioni/` | i tre prompt per `claude -p`: `giornaliere.md`, `settimanali.md`, `mensili.md` |
| `agente-indicizzazione/mac/` | `chrome-scheda.applescript`, `avvio.sh`, i tre `.plist`, `permessi.json.esempio` |
| `agente-indicizzazione/prove/` | le prove, `prova_*.py` |
| `carica.sh` | modalità non interattiva su elenco di file, senza toccare il comportamento di oggi |

*Scelta mia:* il progetto scriveva `~/veleco-agente/mac/chrome-scheda.applescript`, cioè `mac/` nella radice del repository. Lo metto sotto `agente-indicizzazione/mac/`, così i file dell'agente stanno insieme e la radice di un sito statico non si riempie di roba che non è il sito. Il percorso sul Mac diventa `~/veleco-agente/agente-indicizzazione/mac/chrome-scheda.applescript`.

---

### Compito 1: Registro dei fatti e controllo dei dati

È il compito che regge l'anti-obiettivo più grave («un prezzo cambia senza approvazione»). Si fa per primo: senza, nessun altro pezzo può scrivere una riga sul sito.

**Files:**
- Create: `seo/fatti.json`
- Create: `agente-indicizzazione/fatti.py`
- Create: `agente-indicizzazione/prove/tutte.py`
- Test: `agente-indicizzazione/prove/prova_fatti.py`

**Interfaces:**
- Consumes: niente.
- Produces:
  - `carica_registro(percorso: str | None = None) -> dict` — il registro letto; `percorso` nullo significa `seo/fatti.json` accanto al repository.
  - `dati_nel_testo(testo: str) -> list[tuple[str, str]]` — coppie `(forma trovata, forma normalizzata)` per ogni dato commerciale nel testo.
  - `controlla(testo: str, registro: dict) -> tuple[bool, list[str]]` — `(True, [])` se ogni dato del testo sta nel registro nella forma prevista.
  - `controlla_modifica(prima: str, dopo: str, registro: dict) -> tuple[bool, list[str]]` — applica `controlla` alle sole righe che cambiano.
  - `omissione(campo: str, registro: dict) -> dict | None` — la riga delle omissioni deliberate per quel campo, se c'è.
  - `serve_approvazione(file: str, campo: str | None = None, registro: dict | None = None) -> tuple[bool, str]` — vero, con il motivo, quando la modifica va approvata **per quello che tocca**, prima ancora di guardare i valori: pagine legali, dati strutturati, pagine nuove, campi che stanno fra le omissioni deliberate.

- [ ] **Step 1: Scrivere il lanciatore delle prove**

`agente-indicizzazione/prove/tutte.py`: mette `unittest.TestLoader.testMethodPrefix = "prova_"`, aggiunge `agente-indicizzazione/` al percorso dei moduli, scopre i `prova_*.py` nella propria cartella (o solo quelli nominati sulla riga di comando) e torna 1 se qualcosa fallisce. Senza questo, `unittest` non raccoglie nessun metodo `prova_*` e le prove risultano verdi senza essere mai girate.

- [ ] **Step 2: Compilare `seo/fatti.json`**

Forma del file, due parti:

```json
{
  "dati": [
    {"id": "prezzo-piombo", "forme": ["2.200 €"], "normale": "2200EUR",
     "fonte": "CLAUDE.md, seo/merchant-center.md", "nota": "Faster Piombo Gel"}
  ],
  "omissioni": [
    {"campo": "deliveryTime", "motivo": "i tempi si dicono all'ordine", "quando": "2026-11-04"}
  ],
  "unita": ["€", "euro", "%", "kg", "km/h", "km", "W", "V", "Ah", "h", "°", "anni", "mesi", "giorni"]
}
```

I dati si raccolgono da `CLAUDE.md`, `seo/specifiche-faster-manuale.md`, `seo/merchant-center.md` e dalle pagine vere in `public_html/`, nella forma esatta in cui compaiono sul sito. Minimo da coprire: i valori elencati nei **Global Constraints** di questo piano. Le omissioni: almeno le quattro della tabella del progetto (`deliveryTime` nei dati strutturati, tempi di consegna sulle pagine, magazzino e scorte, numero di telefono nei post della scheda Google).

- [ ] **Step 3: Scrivere le prove che falliscono**

```python
import unittest
import fatti

R = fatti.carica_registro()


class ProvaEstrazione(unittest.TestCase):
    def prova_trova_il_prezzo(self):
        trovati = dict(fatti.dati_nel_testo("Il Faster costa 2.200 €."))
        self.assertIn("2.200 €", trovati)

    def prova_ignora_i_numeri_senza_unita(self):
        # Review Focus 2: se questi contassero, l'agente non potrebbe mai scrivere niente
        for testo in ["Lo scooter a 3 ruote", "La guida ha 10 domande",
                      "Genova Nervi, 16167", "Chiama il 328 975 4412"]:
            self.assertEqual(fatti.dati_nel_testo(testo), [], testo)


class ProvaControllo(unittest.TestCase):
    def prova_passa_il_dato_del_registro(self):
        ok, motivi = fatti.controlla("Il Faster Piombo Gel costa 2.200 €.", R)
        self.assertTrue(ok, motivi)

    def prova_blocca_il_valore_inventato(self):
        ok, motivi = fatti.controlla("Il Faster costa 2.300 €.", R)
        self.assertFalse(ok)
        self.assertTrue(any("2.300 €" in m for m in motivi))

    def prova_blocca_la_forma_diversa(self):
        # Review Focus 1: il valore e' giusto, la forma no
        for forma in ["2200 €", "€ 2.200", "2.200€", "2200 euro"]:
            ok, motivi = fatti.controlla("Costa %s." % forma, R)
            self.assertFalse(ok, forma)
            self.assertTrue(any("forma" in m for m in motivi), (forma, motivi))

    def prova_la_V_di_Veleco_non_e_un_dato(self):
        ok, motivi = fatti.controlla("Il Veleco Faster e' un mezzo per anziani.", R)
        self.assertTrue(ok, motivi)

    def prova_blocca_il_peso_vecchio(self):
        ok, _ = fatti.controlla("Pesa 133 kg.", R)
        self.assertFalse(ok)

    def prova_passa_il_peso_del_manuale(self):
        ok, motivi = fatti.controlla("Pesa 116 kg nella versione a piombo.", R)
        self.assertTrue(ok, motivi)


class ProvaModifica(unittest.TestCase):
    def prova_guarda_solo_le_righe_cambiate(self):
        prima = "Costa 2.200 €.\nConsegna compresa."
        dopo = "Costa 2.200 €.\nConsegna compresa in tutta Italia continentale."
        ok, motivi = fatti.controlla_modifica(prima, dopo, R)
        self.assertTrue(ok, motivi)

    def prova_blocca_una_riga_cambiata_con_un_valore_nuovo(self):
        prima = "Costa 2.200 €."
        dopo = "Costa 1.999 €."
        ok, _ = fatti.controlla_modifica(prima, dopo, R)
        self.assertFalse(ok)


class ProvaOmissioni(unittest.TestCase):
    def prova_delivery_time_e_una_omissione_deliberata(self):
        o = fatti.omissione("deliveryTime", R)
        self.assertIsNotNone(o)
        self.assertEqual(o["quando"], "2026-11-04")


class ProvaServeApprovazione(unittest.TestCase):
    def prova_le_pagine_legali_sempre(self):
        for pagina in ("condizioni-vendita", "privacy-policy", "cookie-policy"):
            serve, motivo = fatti.serve_approvazione("public_html/%s/index.html" % pagina)
            self.assertTrue(serve, pagina)
            self.assertIn("legale", motivo.lower())

    def prova_una_pagina_normale_no(self):
        serve, _ = fatti.serve_approvazione("public_html/chi-siamo/index.html")
        self.assertFalse(serve)

    def prova_una_pagina_nuova_sempre(self):
        serve, motivo = fatti.serve_approvazione("public_html/guida/nuovo-articolo/index.html")
        self.assertTrue(serve)
        self.assertIn("nuova", motivo.lower())

    def prova_i_campi_dei_dati_strutturati_sempre(self):
        for campo in ("price", "availability", "shippingRate", "weight", "offers", "sku", "mpn"):
            serve, _ = fatti.serve_approvazione("public_html/index.html", campo=campo)
            self.assertTrue(serve, campo)

    def prova_un_campo_fra_le_omissioni_non_si_aggiunge(self):
        serve, motivo = fatti.serve_approvazione("public_html/index.html",
                                                 campo="deliveryTime", registro=R)
        self.assertTrue(serve)
        self.assertIn("i tempi si dicono all'ordine", motivo)
```

- [ ] **Step 4: Verificare che falliscano**

Run: `python3 -I agente-indicizzazione/prove/tutte.py prova_fatti`
Expected: FAIL, `ModuleNotFoundError: No module named 'fatti'`

- [ ] **Step 5: Scrivere `agente-indicizzazione/fatti.py`**

`dati_nel_testo` riconosce un numero **solo se porta una delle unità** del registro, accanto o legata (`2.200 €`, `€ 2.200`, `116 kg`, `12 km/h`, `4%`, `2 anni`): è la whitelist di unità che risolve il Review Focus 2, non un elenco di numeri da ignorare. La normalizzazione serve a capire *quale* dato è: via i separatori di migliaia e gli spazi, `euro` e `€` diventano la stessa cosa, le unità in maiuscolo e minuscolo si equiparano. Poi la forma trovata deve stare **testualmente** fra le `forme` del dato riconosciuto: se il valore è noto ma la forma no, il motivo dice «forma non prevista» (Review Focus 1); se non è noto nessun dato con quella normalizzazione, il motivo dice «valore che non risulta dal registro».

Il confronto con confine di parola e maiuscole rispettate, come chiede il progetto, altrimenti `V` compare in «Veleco».

`controlla_modifica` confronta le due versioni riga per riga con `difflib.ndiff` e passa a `controlla` solo le righe aggiunte o cambiate.

`serve_approvazione` guarda **il percorso e il campo, non i valori**, e vale prima del controllo dei dati: è la rete che tiene in piedi le quattro categorie che il progetto mette «da approvare in ogni caso». Una pagina è nuova se il suo file non è nella sitemap (`public_html/sitemap.xml`). Un campo che sta fra le omissioni deliberate non si aggiunge nemmeno se Google lo segnala come mancante: il motivo che torna è quello scritto nel registro, così finisce in chiaro nell'email e nella richiesta.

- [ ] **Step 6: Verificare che passino**

Run: `python3 -I agente-indicizzazione/prove/tutte.py prova_fatti`
Expected: PASS, tutte

- [ ] **Step 7: Commit**

```bash
git add seo/fatti.json agente-indicizzazione/fatti.py agente-indicizzazione/prove/tutte.py agente-indicizzazione/prove/prova_fatti.py
git commit -m "Agente: registro dei fatti e controllo dei dati prima di pubblicare"
```

- [ ] **Step 8: Far approvare il registro a Maurizio**

Il progetto lo chiede esplicitamente: «Maurizio lo legge e lo approva una volta, perché diventa la legge di tutto quello che l'agente scriverà». Si apre una richiesta di modifica su GitHub col solo `seo/fatti.json`, e l'elenco dei dati scritto in chiaro nel corpo, riga per riga, così si legge dal telefono senza aprire il file. **Nessun compito che scrive sul sito parte prima di questa approvazione.**

---

### Compito 2: Registro degli effetti

**Files:**
- Create: `agente-indicizzazione/effetti.py`
- Test: `agente-indicizzazione/prove/prova_effetti.py`
- Modify: `agente-indicizzazione/stato/.gitignore` (lo stato si committa: `azioni.jsonl` e `occasioni.json` non vanno ignorati)

**Interfaces:**
- Consumes: `comune.carica`, `comune.salva`, `comune.oggi`.
- Produces:
  - `annota(voce: dict, percorso: str | None = None) -> None` — aggiunge una riga a `stato/azioni.jsonl`.
  - `verdetto(prima: dict, dopo: dict) -> str` — `"meglio"`, `"uguale"` o `"peggio"`.
  - `da_misurare(azioni: list[dict], oggi: str) -> list[dict]` — le azioni con 28 giorni compiuti e senza numeri «dopo».
  - `sospensioni(azioni: list[dict], oggi: str) -> dict[str, str]` — tipo di azione → data in cui la sospensione finisce.
  - `pagina_libera(azioni: list[dict], pagina: str, oggi: str) -> bool` — falso nei 28 giorni dopo l'ultima azione su quella pagina.

Forma di una riga di `azioni.jsonl`:
`{"data": "2026-12-01", "tipo": "titolo", "file": "public_html/index.html", "pagina": "/", "frase": "mobility scooter", "prima": {"posizione": 9.1, "clic": 0, "impressioni": 154}, "dopo": null, "verdetto": null, "motivazione": {"segnale": "...", "attesa": "...", "controllo": "..."}}`

- [ ] **Step 1: Scrivere le prove che falliscono**

```python
import unittest
import effetti


class ProvaVerdetto(unittest.TestCase):
    def prova_tre_posti_meglio(self):
        self.assertEqual(effetti.verdetto({"posizione": 9.1, "clic": 0},
                                          {"posizione": 6.1, "clic": 0}), "meglio")

    def prova_due_posti_e_uguale(self):
        self.assertEqual(effetti.verdetto({"posizione": 9.1, "clic": 0},
                                          {"posizione": 7.2, "clic": 0}), "uguale")

    def prova_primo_clic_e_meglio(self):
        self.assertEqual(effetti.verdetto({"posizione": 9.1, "clic": 0},
                                          {"posizione": 9.0, "clic": 1}), "meglio")

    def prova_tre_posti_peggio(self):
        self.assertEqual(effetti.verdetto({"posizione": 6.0, "clic": 2},
                                          {"posizione": 9.5, "clic": 2}), "peggio")


class ProvaMisura(unittest.TestCase):
    def prova_a_ventisette_giorni_non_si_misura(self):
        a = [{"data": "2026-11-04", "tipo": "titolo", "dopo": None}]
        self.assertEqual(effetti.da_misurare(a, "2026-12-01"), [])

    def prova_a_ventotto_giorni_si_misura(self):
        a = [{"data": "2026-11-03", "tipo": "titolo", "dopo": None}]
        self.assertEqual(len(effetti.da_misurare(a, "2026-12-01")), 1)


class ProvaSospensione(unittest.TestCase):
    def prova_due_uguali_sospendono_sessanta_giorni(self):
        a = [{"data": "2026-10-01", "tipo": "titolo", "verdetto": "uguale"},
             {"data": "2026-11-01", "tipo": "titolo", "verdetto": "uguale"}]
        s = effetti.sospensioni(a, "2026-12-01")
        self.assertEqual(s.get("titolo"), "2026-12-31")

    def prova_un_meglio_in_mezzo_azzera(self):
        a = [{"data": "2026-10-01", "tipo": "titolo", "verdetto": "uguale"},
             {"data": "2026-11-01", "tipo": "titolo", "verdetto": "meglio"}]
        self.assertEqual(effetti.sospensioni(a, "2026-12-01"), {})

    def prova_tipi_diversi_non_si_sommano(self):
        a = [{"data": "2026-10-01", "tipo": "titolo", "verdetto": "uguale"},
             {"data": "2026-11-01", "tipo": "link-interni", "verdetto": "peggio"}]
        self.assertEqual(effetti.sospensioni(a, "2026-12-01"), {})


class ProvaQuarantena(unittest.TestCase):
    def prova_pagina_toccata_ieri_non_si_tocca(self):
        a = [{"data": "2026-11-30", "pagina": "/", "tipo": "titolo"}]
        self.assertFalse(effetti.pagina_libera(a, "/", "2026-12-01"))

    def prova_pagina_toccata_trenta_giorni_fa_e_libera(self):
        a = [{"data": "2026-11-01", "pagina": "/", "tipo": "titolo"}]
        self.assertTrue(effetti.pagina_libera(a, "/", "2026-12-01"))

    def prova_pagina_mai_toccata_e_libera(self):
        self.assertTrue(effetti.pagina_libera([], "/chi-siamo/", "2026-12-01"))
```

- [ ] **Step 2: Verificare che falliscano**

Run: `python3 -I agente-indicizzazione/prove/tutte.py prova_effetti`
Expected: FAIL, `No module named 'effetti'`

- [ ] **Step 3: Scrivere `agente-indicizzazione/effetti.py`**

Le soglie sono quelle dei **Global Constraints**. `sospensioni` guarda, per ogni tipo, i verdetti in ordine di data e sospende quando **gli ultimi due** sono entrambi non positivi, contando 60 giorni dalla data del secondo. Una sospensione scaduta non compare nel risultato.

- [ ] **Step 4: Verificare che passino**

Run: `python3 -I agente-indicizzazione/prove/tutte.py prova_effetti`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add agente-indicizzazione/effetti.py agente-indicizzazione/prove/prova_effetti.py agente-indicizzazione/stato/.gitignore
git commit -m "Agente: registro degli effetti, verdetti a 28 giorni e sospensioni"
```

---

### Compito 3: Registro delle occasioni, priorità e motivazione

**Files:**
- Create: `agente-indicizzazione/occasioni.py`
- Test: `agente-indicizzazione/prove/prova_occasioni.py`

**Interfaces:**
- Consumes: `comune.gsc`, `comune.token`, `comune.GSC`, `effetti.sospensioni`, `effetti.pagina_libera`.
- Produces:
  - `frasi(tok: str, inizio: str, fine: str) -> tuple[list[dict], str | None]` — righe `query`+`page` di Search Console, o `(None, errore)`.
  - `pertinenza(frase: str) -> float` — `1.0` se la frase qualifica il nostro mezzo, `0.2` altrimenti.
  - `priorita(riga: dict) -> float` — impressioni × pertinenza × guadagno della fascia di posizione.
  - `aggiorna(occasioni: dict, righe: list[dict] | None, oggi: str) -> tuple[dict, list[str]]` — unisce le righe nuove nel registro conservando gli stati, e torna anche le note.
  - `motivazione_valida(m: dict) -> tuple[bool, list[str]]` — vera solo se `segnale`, `attesa` e `controllo` ci sono tutti e tre e non sono vuoti.

Fasce di guadagno, dal progetto («due buchi distinti»): posizione 11–20 è la fascia che rende di più (siamo a un passo dalla prima pagina), poi 4–10 con CTR a zero (è il titolo), poi 21–40, poi il resto. I pesi esatti si tarano al primo giro sui dati veri, come dice il progetto; le fasce no, quelle sono qui.

Qualificatori di pertinenza: `anziani`, `disabili`, `4 ruote`, `quattro ruote`, `senza patente`, `veleco`, `faster`, `mobility scooter`, `elettrico per anziani`. Una frase che non ne ha nessuno vale `0.2`, anche con molte impressioni: è la regola del progetto, «scooter elettrico» generico porta chi cerca un due ruote.

- [ ] **Step 1: Scrivere le prove che falliscono**

```python
import unittest
import occasioni


class ProvaPertinenza(unittest.TestCase):
    def prova_frase_nostra(self):
        self.assertEqual(occasioni.pertinenza("scooter per anziani senza patente"), 1.0)

    def prova_frase_generica(self):
        self.assertEqual(occasioni.pertinenza("scooter elettrico"), 0.2)

    def prova_mobility_scooter_e_nostra(self):
        self.assertEqual(occasioni.pertinenza("mobility scooter"), 1.0)


class ProvaPriorita(unittest.TestCase):
    def prova_undici_venti_batte_quaranta(self):
        vicina = {"frase": "scooter per anziani senza patente", "impressioni": 61, "posizione": 14.0}
        lontana = {"frase": "scooter per anziani senza patente", "impressioni": 61, "posizione": 45.0}
        self.assertGreater(occasioni.priorita(vicina), occasioni.priorita(lontana))

    def prova_la_frase_generica_perde_anche_con_molte_impressioni(self):
        generica = {"frase": "scooter elettrico", "impressioni": 124, "posizione": 3.7}
        nostra = {"frase": "scooter elettrico per anziani codice della strada",
                  "impressioni": 91, "posizione": 32.5}
        self.assertGreater(occasioni.priorita(nostra), occasioni.priorita(generica))


class ProvaAggiorna(unittest.TestCase):
    def prova_conserva_lo_stato_di_una_occasione_nota(self):
        vecchie = {"mobility scooter|/": {"stato": "fatta", "impressioni": 100}}
        nuove = [{"frase": "mobility scooter", "pagina": "/", "impressioni": 154, "posizione": 9.1}]
        reg, _ = occasioni.aggiorna(vecchie, nuove, "2026-12-01")
        self.assertEqual(reg["mobility scooter|/"]["stato"], "fatta")
        self.assertEqual(reg["mobility scooter|/"]["impressioni"], 154)

    def prova_zero_righe_non_svuota_il_registro(self):
        # Review Focus 3
        vecchie = {"mobility scooter|/": {"stato": "nuova"}}
        reg, note = occasioni.aggiorna(vecchie, [], "2026-12-01")
        self.assertEqual(reg, vecchie)
        self.assertTrue(note)

    def prova_errore_non_svuota_il_registro(self):
        # Review Focus 3
        vecchie = {"mobility scooter|/": {"stato": "nuova"}}
        reg, note = occasioni.aggiorna(vecchie, None, "2026-12-01")
        self.assertEqual(reg, vecchie)
        self.assertTrue(note)


class ProvaMotivazione(unittest.TestCase):
    def prova_tre_parti_valide(self):
        ok, _ = occasioni.motivazione_valida(
            {"segnale": "«mobility scooter»: 154 impressioni, 0 clic, posizione 9,1 al 28/11/2026",
             "attesa": "il titolo nuovo porta il CTR da 0 a almeno 1 clic in 28 giorni",
             "controllo": "clic e posizione della frase, 28 giorni dopo contro i 28 prima"})
        self.assertTrue(ok)

    def prova_senza_controllo_non_vale(self):
        ok, motivi = occasioni.motivazione_valida({"segnale": "x", "attesa": "y"})
        self.assertFalse(ok)
        self.assertTrue(any("controllo" in m for m in motivi))

    def prova_parte_vuota_non_vale(self):
        ok, _ = occasioni.motivazione_valida({"segnale": "x", "attesa": "  ", "controllo": "z"})
        self.assertFalse(ok)
```

- [ ] **Step 2: Verificare che falliscano**

Run: `python3 -I agente-indicizzazione/prove/tutte.py prova_occasioni`
Expected: FAIL, `No module named 'occasioni'`

- [ ] **Step 3: Scrivere `agente-indicizzazione/occasioni.py`**

La chiave di un'occasione è `"<frase>|<pagina>"`. `aggiorna` aggiorna i numeri e la data dell'ultima lettura, **non tocca mai lo stato** di un'occasione già presente, e con `righe` vuote o `None` restituisce il registro intatto più una nota che lo dice (Review Focus 3): mai marcare «scartata» per assenza di dati.

`frasi` chiama `searchAnalytics/query` con `dimensions: ["query", "page"]`, e torna `(None, errore)` sull'errore invece di sollevare: il giro continua e la nota finisce nell'email.

- [ ] **Step 4: Verificare che passino**

Run: `python3 -I agente-indicizzazione/prove/tutte.py prova_occasioni`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add agente-indicizzazione/occasioni.py agente-indicizzazione/prove/prova_occasioni.py
git commit -m "Agente: registro delle occasioni, priorita' e motivazione in tre parti"
```

---

### Compito 4: Le due correzioni agli script che già ci sono

Due buchi nei due script esistenti. Primo: una pagina che Google non indicizza non cambia mai, quindi non viene segnalata mai — il 30/11 IndexNow ha ricevuto 4 indirizzi e non c'erano né `/contatti/` né `/privacy-policy/`, cioè le due col problema. Secondo: `settimanale.py` legge `indexStatusResult` e `mobileUsabilityResult` dell'ispezione ma **non** `richResultsResult`, quindi oggi nessuno si accorgerebbe se un campo dei dati strutturati sparisse — e un campo che sparisce è un prodotto che rischia di uscire da Google.

**Files:**
- Modify: `agente-indicizzazione/giornaliero.py` (la funzione `indexnow` e il punto in `main` che decide gli indirizzi)
- Modify: `agente-indicizzazione/settimanale.py` (leggere `richResultsResult` nell'ispezione, riga 97-108)
- Test: `agente-indicizzazione/prove/prova_indexnow.py`
- Test: `agente-indicizzazione/prove/prova_ricchi.py`

**Interfaces:**
- Consumes: `comune.carica`, `comune.salva`.
- Produces:
  - `da_segnalare(nuove: list[str], modificate: list[str], non_indicizzate: list[str], inviati: dict, oggi: str) -> tuple[list[str], dict]` — gli indirizzi da mandare e il registro degli invii aggiornato.
  - `inviati_normale(grezzo: dict) -> dict` — accetta anche il formato vecchio e piatto (`{url: "data"}`) e lo porta a `{url: {motivo: data}}`.
  - `settimanale.ricchi(ispezione: dict) -> dict` — da `inspectionResult` tira fuori `{"verdetto": ..., "oggetti": {tipo: {"nome": [problemi]}}}`.
  - `settimanale.peggioramenti(prima: dict, dopo: dict) -> list[str]` — i campi e gli oggetti che c'erano e non ci sono più, o il verdetto che è peggiorato.

- [ ] **Step 1: Scrivere le prove che falliscono**

```python
import unittest
import giornaliero as G


class ProvaInviatiNormale(unittest.TestCase):
    def prova_legge_il_formato_vecchio(self):
        v = G.inviati_normale({"https://x/": "2026-11-30"})
        self.assertEqual(v["https://x/"]["modificata"], "2026-11-30")


class ProvaDaSegnalare(unittest.TestCase):
    def prova_una_pagina_non_indicizzata_si_segnala(self):
        quali, _ = G.da_segnalare([], [], ["https://x/contatti/"], {}, "2026-12-01")
        self.assertEqual(quali, ["https://x/contatti/"])

    def prova_non_si_ripete_per_lo_stesso_motivo(self):
        inviati = {"https://x/contatti/": {"non_indicizzata": "2026-12-01"}}
        quali, _ = G.da_segnalare([], [], ["https://x/contatti/"], inviati, "2026-12-20")
        self.assertEqual(quali, [])

    def prova_una_modifica_e_un_motivo_nuovo(self):
        inviati = {"https://x/contatti/": {"non_indicizzata": "2026-12-01"}}
        quali, _ = G.da_segnalare([], ["https://x/contatti/"], [], inviati, "2026-12-20")
        self.assertEqual(quali, ["https://x/contatti/"])

    def prova_una_pagina_nuova_si_segnala_sempre(self):
        quali, _ = G.da_segnalare(["https://x/nuova/"], [], [], {}, "2026-12-01")
        self.assertEqual(quali, ["https://x/nuova/"])

    def prova_niente_doppioni_in_un_giro(self):
        quali, _ = G.da_segnalare(["https://x/a/"], ["https://x/a/"], ["https://x/a/"], {}, "2026-12-01")
        self.assertEqual(quali, ["https://x/a/"])

    def prova_il_registro_porta_il_motivo(self):
        _, inviati = G.da_segnalare([], [], ["https://x/contatti/"], {}, "2026-12-01")
        self.assertEqual(inviati["https://x/contatti/"]["non_indicizzata"], "2026-12-01")
```

- [ ] **Step 2: Verificare che falliscano**

Run: `python3 -I agente-indicizzazione/prove/tutte.py prova_indexnow`
Expected: FAIL, `module 'giornaliero' has no attribute 'da_segnalare'`

- [ ] **Step 3: Scrivere `da_segnalare` e `inviati_normale` in `giornaliero.py`, e usarle in `main`**

Un indirizzo si segnala se è nuovo, modificato, oppure riportato non indicizzato da Search Console e non ancora segnalato **per quel motivo**. Resta il divieto di rimandare la stessa pagina senza una ragione nuova. Il registro passa da `{url: "data"}` a `{url: {"nuova"|"modificata"|"non_indicizzata": "data"}}`, letto da `inviati_normale` così il file che è già sul disco continua a valere.

- [ ] **Step 4: Scrivere le prove del verdetto dei dati strutturati**

```python
import unittest
import settimanale as S

PRIMA = {"inspectionResult": {"richResultsResult": {"verdict": "PASS", "detectedItems": [
    {"richResultType": "Product snippets", "items": [
        {"name": "Veleco Faster Piombo Gel", "issues": [{"issueMessage": "Missing field 'review'",
                                                         "severity": "WARNING"}]}]}]}}}
DOPO_ROTTO = {"inspectionResult": {"richResultsResult": {"verdict": "FAIL", "detectedItems": [
    {"richResultType": "Product snippets", "items": [
        {"name": "Veleco Faster Piombo Gel", "issues": [{"issueMessage": "Missing field 'price'",
                                                         "severity": "ERROR"}]}]}]}}}


class ProvaRicchi(unittest.TestCase):
    def prova_legge_verdetto_e_oggetti(self):
        r = S.ricchi(PRIMA["inspectionResult"])
        self.assertEqual(r["verdetto"], "PASS")
        self.assertIn("Product snippets", r["oggetti"])

    def prova_ispezione_senza_dati_strutturati(self):
        self.assertEqual(S.ricchi({})["oggetti"], {})


class ProvaPeggioramenti(unittest.TestCase):
    def prova_il_verdetto_che_cade_e_un_peggioramento(self):
        p = S.peggioramenti(S.ricchi(PRIMA["inspectionResult"]),
                            S.ricchi(DOPO_ROTTO["inspectionResult"]))
        self.assertTrue(p)
        self.assertTrue(any("price" in x or "FAIL" in x for x in p))

    def prova_un_oggetto_che_sparisce_e_un_peggioramento(self):
        vuoto = {"verdetto": "PASS", "oggetti": {}}
        p = S.peggioramenti(S.ricchi(PRIMA["inspectionResult"]), vuoto)
        self.assertTrue(any("Product snippets" in x for x in p))

    def prova_nessun_cambio_nessun_peggioramento(self):
        r = S.ricchi(PRIMA["inspectionResult"])
        self.assertEqual(S.peggioramenti(r, r), [])

    def prova_la_prima_lettura_non_e_un_peggioramento(self):
        self.assertEqual(S.peggioramenti({}, S.ricchi(PRIMA["inspectionResult"])), [])
```

- [ ] **Step 5: Verificare che falliscano, poi scrivere `ricchi` e `peggioramenti` in `settimanale.py`**

Run: `python3 -I agente-indicizzazione/prove/tutte.py prova_ricchi`
Expected: FAIL, `module 'settimanale' has no attribute 'ricchi'`

L'ispezione che `settimanale.py` già chiama porta anche `richResultsResult`: va solo letto e conservato in `stato/ricchi.json`, pagina per pagina, per poterlo confrontare col giro prima. Un peggioramento va fra i problemi di gravità alta, perché mette a rischio la presenza dei due Faster su Google. **Non** si aggiungono i campi che stanno fra le omissioni (`deliveryTime`), e `aggregateRating` non si inventa: le 8 recensioni a 5,0 sono sull'attività, non sul prodotto, e l'agente lo propone come cosa da decidere invece di riempire il campo.

- [ ] **Step 6: Verificare che passino, e che il resto non si sia rotto**

Run: `python3 -I agente-indicizzazione/prove/tutte.py`
Expected: PASS

- [ ] **Step 7: Commit**

```bash
git add agente-indicizzazione/giornaliero.py agente-indicizzazione/settimanale.py agente-indicizzazione/prove/prova_indexnow.py agente-indicizzazione/prove/prova_ricchi.py
git commit -m "Agente: IndexNow per le pagine non indicizzate, e verdetto dei dati strutturati"
```

---

### Compito 5: Pubblicazione non interattiva dei soli file toccati

**Files:**
- Modify: `carica.sh` (aggiungere la modalità `--elenco`, senza toccare il comportamento di oggi)
- Create: `agente-indicizzazione/pubblica.py`
- Test: `agente-indicizzazione/prove/prova_pubblica.py`

**Interfaces:**
- Consumes: niente dei compiti precedenti.
- Produces:
  - `albero_pulito(stato_git: str, toccati: list[str]) -> tuple[bool, list[str]]` — vero se `git status --porcelain` non mostra niente di sporco fuori dai file toccati.
  - `elenco_valido(file: list[str], esiste) -> tuple[bool, list[str]]` — ogni percorso è dentro `public_html/` ed esiste; `esiste` è la funzione che risponde se un file c'è (nelle prove, una finta).
  - `pubblica(file: list[str], esegui) -> tuple[bool, str]` — lancia `sh carica.sh --elenco`; `esegui` è iniettabile.
  - `giro_git(esegui) -> tuple[bool, str]` — `git pull --ff-only`; falso e spiegazione se non va liscio, **mai** un merge o un force.

- [ ] **Step 1: Scrivere le prove che falliscono**

```python
import unittest
import pubblica


class ProvaElenco(unittest.TestCase):
    def prova_rifiuta_un_file_che_non_esiste(self):
        # Review Focus 5
        ok, motivi = pubblica.elenco_valido(["public_html/index.html"], lambda p: False)
        self.assertFalse(ok)
        self.assertTrue(any("index.html" in m for m in motivi))

    def prova_rifiuta_un_percorso_fuori_dal_sito(self):
        ok, motivi = pubblica.elenco_valido(["seo/fatti.json"], lambda p: True)
        self.assertFalse(ok)

    def prova_rifiuta_la_risalita(self):
        ok, _ = pubblica.elenco_valido(["public_html/../carica.sh"], lambda p: True)
        self.assertFalse(ok)

    def prova_accetta_un_elenco_buono(self):
        ok, motivi = pubblica.elenco_valido(
            ["public_html/index.html", "public_html/chi-siamo/index.html"], lambda p: True)
        self.assertTrue(ok, motivi)


class ProvaAlbero(unittest.TestCase):
    def prova_sporco_sui_file_toccati_va_bene(self):
        ok, _ = pubblica.albero_pulito(" M public_html/index.html\n", ["public_html/index.html"])
        self.assertTrue(ok)

    def prova_sporco_altrove_blocca(self):
        # Review Focus 5
        ok, quali = pubblica.albero_pulito(
            " M public_html/index.html\n M seo/parole-chiave.md\n", ["public_html/index.html"])
        self.assertFalse(ok)
        self.assertIn("seo/parole-chiave.md", quali)

    def prova_albero_vuoto_va_bene(self):
        ok, _ = pubblica.albero_pulito("", [])
        self.assertTrue(ok)


class ProvaGiroGit(unittest.TestCase):
    def prova_conflitto_si_ferma(self):
        def esegui(cmd):
            return 1, "", "error: Your local changes would be overwritten"
        ok, spiega = pubblica.giro_git(esegui)
        self.assertFalse(ok)
        self.assertIn("overwritten", spiega)

    def prova_pull_liscio_va_avanti(self):
        ok, _ = pubblica.giro_git(lambda cmd: (0, "Already up to date.", ""))
        self.assertTrue(ok)
```

- [ ] **Step 2: Verificare che falliscano**

Run: `python3 -I agente-indicizzazione/prove/tutte.py prova_pubblica`
Expected: FAIL, `No module named 'pubblica'`

- [ ] **Step 3: Aggiungere la modalità `--elenco` a `carica.sh`**

`sh carica.sh --elenco <file-con-l-elenco> [cartella]`: legge i percorsi relativi a `public_html/`, **non confronta tutto l'albero** col server, salta la domanda di conferma, e tiene tutto il resto come oggi — la copia di sicurezza in `~/backup-velecoitalia/` e il divieto di cancellare qualunque cosa. Si ferma con un errore se un percorso dell'elenco non esiste in locale. La modalità di oggi (nessun argomento, o la cartella come primo argomento) **non cambia di una riga**: resta interattiva.

- [ ] **Step 4: Scrivere `agente-indicizzazione/pubblica.py`**

`esegui` è un parametro, non `subprocess` chiamato di dentro: è ciò che rende provabile il modulo senza toccare git o il server. In produzione il valore di `esegui` è una funzione che chiama `subprocess.run` e torna `(codice, stdout, stderr)`.

- [ ] **Step 5: Verificare che passino, e provare `carica.sh` a vuoto**

Run: `python3 -I agente-indicizzazione/prove/tutte.py prova_pubblica`
Expected: PASS

Run: `sh -n carica.sh`
Expected: nessun output (sintassi valida)

- [ ] **Step 6: Commit**

```bash
git add carica.sh agente-indicizzazione/pubblica.py agente-indicizzazione/prove/prova_pubblica.py
git commit -m "Agente: pubblicazione non interattiva dei soli file toccati"
```

---

### Compito 6: Richieste di approvazione su GitHub

**Files:**
- Create: `agente-indicizzazione/approvazione.py`
- Test: `agente-indicizzazione/prove/prova_approvazione.py`

**Interfaces:**
- Consumes: `occasioni.motivazione_valida`, `fatti.omissione`.
- Produces:
  - `corpo(titolo: str, motivazione: dict, file: list[str], oggi_dice: str) -> str` — il testo della richiesta: cosa cambia, perché (le tre parti), cosa dice oggi il file.
  - `nome_ramo(oggi: str, cosa: str, esiste) -> str` — `claude/agente-<data>-<cosa>`, con un suffisso numerico se il ramo c'è già.
  - `apri(ramo: str, titolo: str, corpo_testo: str, esegui) -> tuple[str | None, str]` — apre la richiesta con `gh api`; torna l'indirizzo o la spiegazione.
  - `da_ricordare(aperte: list[dict], oggi: str) -> list[dict]` — quelle di 14 giorni, mai ricordate.
  - `da_chiudere(aperte: list[dict], oggi: str) -> list[dict]` — quelle già ricordate e ancora ferme.
  - `unite(aperte: list[dict], esegui) -> tuple[list[dict], list[str]]` — le richieste che Maurizio ha approvato unendo il ramo, e i file che portano: è il passo 5 del progetto, «al giro dopo l'agente vede l'unione e pubblica sul sito». Resta valido anche con l'approvazione dall'email: chi vuole il diff unisce il ramo, e l'agente vede l'una o l'altra.

- [ ] **Step 1: Scrivere le prove che falliscono**

```python
import unittest
import approvazione as A

M = {"segnale": "«scooter per anziani senza patente»: 61 impressioni, 0 clic, posizione 31,9",
     "attesa": "entrare nei primi 20 in 28 giorni",
     "controllo": "posizione della frase, 28 giorni dopo contro i 28 prima"}


class ProvaCorpo(unittest.TestCase):
    def prova_porta_le_tre_parti(self):
        c = A.corpo("Titolo nuovo per la pagina Prezzi", M,
                    ["public_html/scooter-elettrico-anziani-prezzi/index.html"], "Prezzi | Veleco")
        for pezzo in ("61 impressioni", "primi 20", "28 giorni"):
            self.assertIn(pezzo, c)

    def prova_porta_quello_che_dice_oggi(self):
        c = A.corpo("x", M, ["public_html/index.html"], "Veleco Italia | Concessionario")
        self.assertIn("Veleco Italia | Concessionario", c)

    def prova_rifiuta_una_motivazione_incompleta(self):
        with self.assertRaises(ValueError):
            A.corpo("x", {"segnale": "y"}, ["public_html/index.html"], "z")


class ProvaRamo(unittest.TestCase):
    def prova_nome_normale(self):
        self.assertEqual(A.nome_ramo("2026-12-01", "titolo-prezzi", lambda r: False),
                         "claude/agente-2026-12-01-titolo-prezzi")

    def prova_ramo_che_esiste_prende_un_suffisso(self):
        esiste = lambda r: r == "claude/agente-2026-12-01-titolo-prezzi"
        self.assertEqual(A.nome_ramo("2026-12-01", "titolo-prezzi", esiste),
                         "claude/agente-2026-12-01-titolo-prezzi-2")


class ProvaApri(unittest.TestCase):
    def prova_gh_non_autenticato_non_solleva(self):
        def esegui(cmd):
            return 1, "", "gh: To use GitHub CLI in a GitHub Actions workflow, set the GH_TOKEN"
        indirizzo, spiega = A.apri("claude/agente-x", "t", "c", esegui)
        self.assertIsNone(indirizzo)
        self.assertIn("GH_TOKEN", spiega)

    def prova_estrae_l_indirizzo(self):
        def esegui(cmd):
            return 0, '{"html_url": "https://github.com/camerada/x/pull/7"}', ""
        indirizzo, _ = A.apri("claude/agente-x", "t", "c", esegui)
        self.assertEqual(indirizzo, "https://github.com/camerada/x/pull/7")


class ProvaScadenze(unittest.TestCase):
    def prova_quattordici_giorni_si_ricorda(self):
        a = [{"numero": 7, "aperta": "2026-11-17", "ricordata": None}]
        self.assertEqual(len(A.da_ricordare(a, "2026-12-01")), 1)

    def prova_tredici_giorni_no(self):
        a = [{"numero": 7, "aperta": "2026-11-18", "ricordata": None}]
        self.assertEqual(A.da_ricordare(a, "2026-12-01"), [])

    def prova_non_si_ricorda_due_volte(self):
        a = [{"numero": 7, "aperta": "2026-11-01", "ricordata": "2026-11-15"}]
        self.assertEqual(A.da_ricordare(a, "2026-12-01"), [])

    def prova_dopo_il_promemoria_si_chiude(self):
        a = [{"numero": 7, "aperta": "2026-11-01", "ricordata": "2026-11-15"}]
        self.assertEqual(len(A.da_chiudere(a, "2026-12-01")), 1)


class ProvaUnite(unittest.TestCase):
    def prova_una_richiesta_unita_porta_i_suoi_file(self):
        def esegui(cmd):
            if "/files" in " ".join(cmd):
                return 0, '[{"filename": "public_html/index.html"}]', ""
            return 0, '{"merged": true, "number": 7}', ""
        quali, file = A.unite([{"numero": 7}], esegui)
        self.assertEqual(len(quali), 1)
        self.assertEqual(file, ["public_html/index.html"])

    def prova_una_richiesta_ancora_aperta_non_si_pubblica(self):
        quali, file = A.unite([{"numero": 7}], lambda cmd: (0, '{"merged": false, "number": 7}', ""))
        self.assertEqual(quali, [])
        self.assertEqual(file, [])

    def prova_solo_i_file_del_sito_si_pubblicano(self):
        def esegui(cmd):
            if "/files" in " ".join(cmd):
                return 0, '[{"filename": "public_html/index.html"}, {"filename": "seo/fatti.json"}]', ""
            return 0, '{"merged": true, "number": 7}', ""
        _, file = A.unite([{"numero": 7}], esegui)
        self.assertEqual(file, ["public_html/index.html"])
```

- [ ] **Step 2: Verificare che falliscano**

Run: `python3 -I agente-indicizzazione/prove/tutte.py prova_approvazione`
Expected: FAIL, `No module named 'approvazione'`

- [ ] **Step 3: Scrivere `agente-indicizzazione/approvazione.py`**

Si usa `gh api repos/camerada/concessionariovelecoitalia/pulls` (REST), non `gh pr`: la REST funziona sia sul Mac sia da una sessione cloud, quindi lo stesso codice si prova in due posti. `esegui` è iniettabile come nel compito 5. `corpo` solleva `ValueError` se la motivazione non è valida: una richiesta senza il perché non si apre, è la regola del progetto.

Nel corpo della richiesta va la riga di chiusura `_Generated by [Claude Code](https://claude.ai/code)_`, come per ogni cosa che l'agente scrive su GitHub.

- [ ] **Step 4: Verificare che passino**

Run: `python3 -I agente-indicizzazione/prove/tutte.py prova_approvazione`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add agente-indicizzazione/approvazione.py agente-indicizzazione/prove/prova_approvazione.py
git commit -m "Agente: richieste di approvazione su GitHub con la motivazione in tre parti"
```

---

### Compito 7: Il browser

Il pezzo più fragile del progetto: se si rompe, tutto il resto continua a funzionare.

**Files:**
- Create: `agente-indicizzazione/browser.py`
- Create: `agente-indicizzazione/mac/chrome-scheda.applescript`
- Test: `agente-indicizzazione/prove/prova_browser.py`

**Interfaces:**
- Consumes: `comune.carica`, `comune.salva`.
- Produces:
  - `puo_agire(indirizzo: str) -> bool` — vero solo per `search.google.com/search-console` e `ads.google.com`.
  - `schermata_di_accesso(testo: str) -> bool` — riconosce la pagina di login dal testo tornato.
  - `quota_residua(stato: dict, oggi: str) -> int` — quante richieste di indicizzazione restano oggi, su 5.
  - `si_puo_chiedere(stato: dict, pagina: str, oggi: str) -> tuple[bool, str]` — quota e regola dei 7 giorni.
  - `segna_richiesta(stato: dict, pagina: str, oggi: str) -> dict` — scrive **prima** del clic, così un giro che si pianta non fa perdere il conto (Review Focus 4).
  - `esegui_js(pezzo: str, js: str, osa) -> tuple[bool, str]` — `osa` è la funzione che lancia `osascript`, iniettabile.

- [ ] **Step 1: Scrivere le prove che falliscono**

```python
import unittest
import browser as B


class ProvaConfini(unittest.TestCase):
    def prova_search_console_si(self):
        self.assertTrue(B.puo_agire("https://search.google.com/search-console/inspect?resource_id=x"))

    def prova_google_ads_si(self):
        self.assertTrue(B.puo_agire("https://ads.google.com/aw/keywordplanner/ideas"))

    def prova_gmail_no(self):
        self.assertFalse(B.puo_agire("https://mail.google.com/mail/u/0/#inbox"))

    def prova_il_profilo_dell_attivita_no(self):
        self.assertFalse(B.puo_agire("https://www.google.com/search?q=concessionario+veleco"))

    def prova_niente_inganni_sul_nome(self):
        self.assertFalse(B.puo_agire("https://search.google.com.esempio.it/search-console"))


class ProvaAccesso(unittest.TestCase):
    def prova_riconosce_il_login(self):
        self.assertTrue(B.schermata_di_accesso("Accedi con il tuo Account Google"))
        self.assertTrue(B.schermata_di_accesso("Sign in to continue to Search Console"))

    def prova_una_pagina_normale_no(self):
        self.assertFalse(B.schermata_di_accesso("Controllo URL: l'URL e' su Google"))


class ProvaQuota(unittest.TestCase):
    def prova_cinque_al_giorno(self):
        stato = {"richieste": {"2026-12-01": ["a", "b", "c", "d", "e"]}}
        self.assertEqual(B.quota_residua(stato, "2026-12-01"), 0)
        ok, perche = B.si_puo_chiedere(stato, "f", "2026-12-01")
        self.assertFalse(ok)
        self.assertIn("quota", perche)

    def prova_il_giorno_dopo_la_quota_torna(self):
        stato = {"richieste": {"2026-12-01": ["a", "b", "c", "d", "e"]}}
        self.assertEqual(B.quota_residua(stato, "2026-12-02"), 5)

    def prova_la_stessa_pagina_non_prima_di_sette_giorni(self):
        stato = {"richieste": {"2026-11-28": ["https://x/contatti/"]}}
        ok, perche = B.si_puo_chiedere(stato, "https://x/contatti/", "2026-12-01")
        self.assertFalse(ok)
        self.assertIn("7 giorni", perche)

    def prova_dopo_sette_giorni_si_puo(self):
        stato = {"richieste": {"2026-11-20": ["https://x/contatti/"]}}
        ok, _ = B.si_puo_chiedere(stato, "https://x/contatti/", "2026-12-01")
        self.assertTrue(ok)

    def prova_si_segna_prima_del_clic(self):
        # Review Focus 4: due giri nello stesso giorno non devono raddoppiare la quota
        stato = B.segna_richiesta({}, "https://x/contatti/", "2026-12-01")
        self.assertEqual(B.quota_residua(stato, "2026-12-01"), 4)
        stato = B.segna_richiesta(stato, "https://x/contatti/", "2026-12-01")
        self.assertEqual(B.quota_residua(stato, "2026-12-01"), 3)


class ProvaEsecuzione(unittest.TestCase):
    def prova_osascript_che_falisce_non_solleva(self):
        ok, testo = B.esegui_js("search-console", "1", lambda cmd: (1, "", "execution error"))
        self.assertFalse(ok)
        self.assertIn("execution error", testo)
```

- [ ] **Step 2: Verificare che falliscano**

Run: `python3 -I agente-indicizzazione/prove/tutte.py prova_browser`
Expected: FAIL, `No module named 'browser'`

- [ ] **Step 3: Portare `chrome-scheda.applescript` nel repository**

Lo script esiste già sul Mac in `/Users/mauri/claude-access/veleco/chrome-scheda.applescript`, provato l'1/12/2026: trova la scheda in qualsiasi finestra per un pezzo di indirizzo, la porta davanti ed esegue il JavaScript. Va copiato in `agente-indicizzazione/mac/chrome-scheda.applescript`, così vive nel repository e arriva sul Mac col `git pull`.

- [ ] **Step 4: Scrivere `agente-indicizzazione/browser.py`**

`puo_agire` confronta **l'host esatto** più il prefisso di percorso, non una sottostringa: `search.google.com.esempio.it` non deve passare. Lo stato vive in `stato/browser.json`. I selettori si cercano per testo, non per classi, così sopravvivono ai cambi di interfaccia. Davanti a una schermata di accesso l'agente non insiste e non inventa: salta il passo, lo scrive in chiaro nell'email, riprova il giorno dopo.

- [ ] **Step 5: Verificare che passino**

Run: `python3 -I agente-indicizzazione/prove/tutte.py prova_browser`
Expected: PASS

- [ ] **Step 6: Commit**

```bash
git add agente-indicizzazione/browser.py agente-indicizzazione/mac/chrome-scheda.applescript agente-indicizzazione/prove/prova_browser.py
git commit -m "Agente: Chrome via AppleScript, confini delle azioni e quota delle richieste"
```

---

### Compito 8: L'email dal Mac

**Files:**
- Create: `agente-indicizzazione/posta.py`
- Modify: `agente-indicizzazione/resoconto.py` (la riga in cima)
- Test: `agente-indicizzazione/prove/prova_posta.py`

**Interfaces:**
- Consumes: `resoconto.testo`, `resoconto.oggetto`.
- Produces:
  - `riga_in_cima(e: dict) -> str` — una riga: cosa ha fatto, cosa aspetta approvazione, cosa è rotto.
  - `spiega_modifica(m: dict) -> str` — una modifica raccontata a parole: pagina, cosa cambia e perché, poi **il testo di prima e quello di dopo per intero**, uno sotto l'altro, e la riga marcata `⚠ tocca un dato commerciale` quando è il caso. È quello che Maurizio legge per decidere, al posto del diff.
  - `manda(oggetto: str, testo: str, html: str, invia=None) -> tuple[bool, str]` — relay `smtp-relay.brevo.com:587` con STARTTLS; `invia` iniettabile per le prove.

- [ ] **Step 1: Scrivere le prove che falliscono**

```python
import unittest
import posta


class ProvaRigaInCima(unittest.TestCase):
    def prova_giorno_tranquillo(self):
        r = posta.riga_in_cima({"azioni": [], "approvazioni": [], "problemi": []})
        self.assertIn("niente", r.lower())

    def prova_dice_le_tre_cose(self):
        r = posta.riga_in_cima({
            "azioni": [{"tipo": "titolo", "pagina": "/"}],
            "approvazioni": [{"numero": 7}],
            "problemi": [("alta", "Pagina 404", "x")]})
        self.assertIn("1 modifica", r)
        self.assertIn("1 da approvare", r)
        self.assertIn("1 rotto", r)


class ProvaManda(unittest.TestCase):
    def prova_senza_chiave_lo_dice(self):
        import os
        chiave = os.environ.pop("BREVO_SMTP_KEY", None)
        try:
            ok, spiega = posta.manda("o", "t", "<p>t</p>", invia=lambda *a, **k: None)
            self.assertFalse(ok)
            self.assertIn("BREVO_SMTP_KEY", spiega)
        finally:
            if chiave is not None:
                os.environ["BREVO_SMTP_KEY"] = chiave

    def prova_la_spiegazione_porta_prima_e_dopo_per_intero(self):
        s = posta.spiega_modifica({
            "pagina": "/scooter-elettrico-anziani-prezzi/", "tipo": "titolo",
            "prima": "Prezzi Veleco Faster", "dopo": "Veleco Faster: prezzi da 2.200 €",
            "commerciale": True,
            "motivazione": {"segnale": "61 impressioni, 0 clic, posizione 31,9",
                            "attesa": "entrare nei primi 20", "controllo": "posizione a 28 giorni"}})
        self.assertIn("Prezzi Veleco Faster", s)
        self.assertIn("Veleco Faster: prezzi da 2.200 €", s)
        self.assertIn("/scooter-elettrico-anziani-prezzi/", s)
        self.assertIn("61 impressioni", s)
        self.assertIn("dato commerciale", s)

    def prova_una_modifica_non_commerciale_non_e_marcata(self):
        s = posta.spiega_modifica({
            "pagina": "/chi-siamo/", "tipo": "titolo", "prima": "Chi siamo", "dopo": "Chi siamo | Veleco",
            "commerciale": False,
            "motivazione": {"segnale": "x", "attesa": "y", "controllo": "z"}})
        self.assertNotIn("dato commerciale", s)

    def prova_passa_oggetto_e_corpo(self):
        visti = {}

        def finta(messaggio, mittente, destinatari):
            visti["oggetto"] = messaggio["Subject"]
            visti["a"] = destinatari

        posta.manda("Veleco - prova", "testo", "<p>testo</p>", invia=finta)
        self.assertEqual(visti.get("oggetto"), "Veleco - prova")
        self.assertIn("info@camecomunicazione.it", visti.get("a", []))
```

- [ ] **Step 2: Verificare che falliscano**

Run: `python3 -I agente-indicizzazione/prove/tutte.py prova_posta`
Expected: FAIL, `No module named 'posta'`

- [ ] **Step 3: Scrivere `agente-indicizzazione/posta.py` e aggiungere la riga in cima a `resoconto.py`**

`spiega_modifica` è la parte che regge la decisione di Maurizio di approvare dall'email: il testo di prima e quello di dopo vanno scritti **per intero e uno sotto l'altro**, non come diff e non troncati, perché è l'unica cosa che vede prima di cliccare.

Destinatario `info@camecomunicazione.it`. Chiave da `BREVO_SMTP_KEY`, login da `BREVO_SMTP_LOGIN`: se mancano, `manda` torna `(False, spiegazione)` e il giro continua — l'email è l'ultima cosa, non si porta via il lavoro fatto. Nei giorni in cui non c'è niente da fare il corpo è la riga e basta.

- [ ] **Step 4: Verificare che passino**

Run: `python3 -I agente-indicizzazione/prove/tutte.py prova_posta`
Expected: PASS

- [ ] **Step 5: Prova vera, una volta, sul Mac**

Run (sul Mac, con `~/.veleco/ambiente.sh` caricato): `python3 -I agente-indicizzazione/resoconto.py --ultimo | python3 -I -c "import sys,posta; posta.manda('Veleco - prova agente', sys.stdin.read(), '')"`
Expected: l'email arriva a info@camecomunicazione.it

- [ ] **Step 6: Commit**

```bash
git add agente-indicizzazione/posta.py agente-indicizzazione/resoconto.py agente-indicizzazione/prove/prova_posta.py
git commit -m "Agente: email dal Mac col relay Brevo e la riga di riepilogo in cima"
```

---

### Compito 9: I tre ritmi — istruzioni, launchd, permessi

Qui si mette insieme tutto: è il compito che fa girare l'agente da solo.

**Files:**
- Create: `agente-indicizzazione/istruzioni/giornaliere.md`
- Create: `agente-indicizzazione/istruzioni/settimanali.md`
- Create: `agente-indicizzazione/istruzioni/mensili.md`
- Create: `agente-indicizzazione/mac/avvio.sh`
- Create: `agente-indicizzazione/mac/it.veleco.agente.giornaliero.plist`
- Create: `agente-indicizzazione/mac/it.veleco.agente.settimanale.plist`
- Create: `agente-indicizzazione/mac/it.veleco.agente.mensile.plist`
- Create: `agente-indicizzazione/mac/permessi.json.esempio`
- Modify: `agente-indicizzazione/LEGGIMI.md`
- Test: `agente-indicizzazione/prove/prova_avvio.py`

**Interfaces:**
- Consumes: tutti i moduli dei compiti 1–8.
- Produces: niente che altri compiti consumino. È il punto di ingresso.

*Scelta mia:* il progetto parlava di due job `launchd` (giornaliero 7:00, settimanale lunedì 7:20) perché la tabella delle impostazioni è anteriore alla decisione dei tre ritmi. Ne servono **tre**: il mensile, il primo del mese alle 7:40.

- [ ] **Step 1: Scrivere la prova che fallisce**

La prova non lancia `launchd` né `claude`: controlla che i file di avvio dicano quello che devono dire.

```python
import os
import plistlib
import unittest

MAC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "mac")


class ProvaPlist(unittest.TestCase):
    def prova_i_tre_plist_sono_validi_e_hanno_percorsi_assoluti(self):
        for nome in ("giornaliero", "settimanale", "mensile"):
            p = os.path.join(MAC, "it.veleco.agente.%s.plist" % nome)
            with open(p, "rb") as f:
                d = plistlib.load(f)
            self.assertEqual(d["Label"], "it.veleco.agente." + nome)
            for a in d["ProgramArguments"]:
                if a.startswith("/") or "avvio.sh" in a:
                    self.assertTrue(a.startswith("/"), (nome, a))
            self.assertIn("StandardErrorPath", d)

    def prova_gli_orari_sono_quelli_del_progetto(self):
        def quando(nome):
            with open(os.path.join(MAC, "it.veleco.agente.%s.plist" % nome), "rb") as f:
                return plistlib.load(f)["StartCalendarInterval"]
        self.assertEqual(quando("giornaliero"), {"Hour": 7, "Minute": 0})
        self.assertEqual(quando("settimanale"), {"Weekday": 1, "Hour": 7, "Minute": 20})
        self.assertEqual(quando("mensile"), {"Day": 1, "Hour": 7, "Minute": 40})


class ProvaAvvio(unittest.TestCase):
    def prova_lo_script_e_valido_e_prende_il_blocco(self):
        import subprocess
        p = os.path.join(MAC, "avvio.sh")
        self.assertEqual(subprocess.run(["sh", "-n", p]).returncode, 0)
        testo = open(p, encoding="utf-8").read()
        # Review Focus 4: due giri nello stesso giorno non si devono sovrapporre
        self.assertIn("mkdir", testo)
        self.assertIn("ambiente.sh", testo)
        self.assertIn("permessi.json", testo)

    def prova_non_contiene_segreti(self):
        for nome in os.listdir(MAC):
            testo = open(os.path.join(MAC, nome), encoding="utf-8", errors="replace").read()
            for brutto in ("BEGIN PRIVATE KEY", "xkeysib-", "ghp_"):
                self.assertNotIn(brutto, testo, nome)


class ProvaIstruzioni(unittest.TestCase):
    def prova_i_tre_prompt_esistono_e_dicono_il_ritmo(self):
        base = os.path.join(os.path.dirname(MAC), "istruzioni")
        atteso = {"giornaliere.md": "guasto", "settimanali.md": "non tocca",
                  "mensili.md": "infornata"}
        for nome, parola in atteso.items():
            testo = open(os.path.join(base, nome), encoding="utf-8").read().lower()
            self.assertIn(parola, testo, nome)
```

- [ ] **Step 2: Verificare che falliscano**

Run: `python3 -I agente-indicizzazione/prove/tutte.py prova_avvio`
Expected: FAIL, `FileNotFoundError` sui plist

- [ ] **Step 3: Scrivere `avvio.sh`**

Prende il blocco con `mkdir ~/.veleco/giro.lock` (atomico: se c'è già, un altro giro sta girando e questo esce con una riga nel log); un blocco più vecchio di 3 ore si considera abbandonato, si rimuove con una nota. Carica `~/.veleco/ambiente.sh`. Fa `cd` nel clone dedicato `~/veleco-agente`. Lancia `claude -p` col prompt del ritmo passato come primo argomento (`giornaliere`, `settimanali`, `mensili`) e `--settings ~/.veleco/permessi.json`. Log in `~/Library/Logs/veleco/<ritmo>-AAAA-MM.log`. Percorsi assoluti dappertutto, perché `launchd` non eredita il `PATH` del terminale.

- [ ] **Step 4: Scrivere i tre `.plist` e `permessi.json.esempio`**

Orari: giornaliero 7:00, settimanale lunedì 7:20, mensile il giorno 1 alle 7:40. `permessi.json.esempio` elenca i comandi preapprovati (`python3 -I agente-indicizzazione/*`, `sh carica.sh --elenco *`, `git pull/add/commit/push`, `gh api`, `osascript .../chrome-scheda.applescript *`) e **non** finisce in `.claude/settings.json` del repository: lì darebbe a ogni sessione futura il permesso di pubblicare sul sito senza chiedere.

- [ ] **Step 5: Scrivere i tre prompt**

**`giornaliere.md`** — verifica tecnica e IndexNow; agisce solo per riparare un guasto; le quattro eccezioni fuori ciclo del progetto (pagina uscita dall'indice, pagina che perde più della metà dei clic sulla media delle 4 settimane prima, pagina nuova da segnalare).
**`settimanali.md`** — legge e accumula, **non tocca niente**: query nuove e sparite, pagine in posizione 11–20, pagine con molte impressioni e CTR basso, stato di indicizzazione col motivo, Core Web Vitals, verdetto dei dati strutturati. Confronti 28 giorni contro i 28 precedenti, mai settimana su settimana. Scrive nel registro delle occasioni.
**`mensili.md`** — l'infornata, e le quattro regole sopra i tre ritmi: quarantena di 28 giorni per pagina, sospensione di 60 giorni dopo due azioni senza effetto, niente modifiche con un'approvazione aperta sulla stessa pagina, e la motivazione in tre parti obbligatoria. Resta da approvare in ogni caso: dati strutturati, pagine legali (`condizioni-vendita/`, `privacy-policy/`, `cookie-policy/`), pagine nuove, e qualunque modifica su cui il controllo del registro non sa decidere.

Tutti e tre chiudono allo stesso modo: pubblica solo i file toccati, committa e spingi su `main` nello stesso giro, committa lo stato in un commit separato, manda l'email. Se un pezzo manca, fa tutto il resto e lo scrive nell'email.

- [ ] **Step 6: Verificare che passino, e tutte le prove insieme**

Run: `python3 -I agente-indicizzazione/prove/tutte.py`
Expected: PASS, tutte

- [ ] **Step 7: Aggiornare `LEGGIMI.md`**

I tre ritmi al posto delle due attività cloud, i file nuovi, le impostazioni sul Mac, e cosa fare quando un pezzo non va.

- [ ] **Step 8: Commit**

```bash
git add agente-indicizzazione/istruzioni agente-indicizzazione/mac agente-indicizzazione/LEGGIMI.md agente-indicizzazione/prove/prova_avvio.py
git commit -m "Agente: i tre ritmi, avvio con launchd e permessi fuori dal repository"
```

- [ ] **Step 9: Prova a mano sul Mac, prima di `launchctl`**

Run (sul Mac): `cd ~/veleco-agente && sh agente-indicizzazione/mac/avvio.sh giornaliere`
Expected: il giro finisce, il log in `~/Library/Logs/veleco/` lo racconta, l'email arriva. Solo dopo si carica il primo `.plist` con `launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/it.veleco.agente.giornaliero.plist`.

---

### Compito 10: Il guardiano nel cloud

Senza, «nessuna email» e «giorno tranquillo» si assomigliano, e l'anti-obiettivo «l'agente gira, fallisce e nessuno se ne accorge» si realizza in silenzio.

**Files:**
- Create: `agente-indicizzazione/guardiano.py`
- Test: `agente-indicizzazione/prove/prova_guardiano.py`

**Interfaces:**
- Consumes: `comune.scarica`.
- Produces:
  - `troppo_vecchio(ultima: str | None, adesso: str, ore: int = 36) -> tuple[bool, str]` — vero se l'ultima riga dello storico è di più di 36 ore, o se non c'è.
  - `ultima_data(jsonl: str) -> str | None` — la data dell'ultima riga di `storico.jsonl`.

- [ ] **Step 1: Scrivere le prove che falliscono**

```python
import unittest
import guardiano as G


class ProvaUltimaData(unittest.TestCase):
    def prova_prende_l_ultima_riga(self):
        j = '{"data": "2026-11-30", "tipo": "giornaliero"}\n{"data": "2026-12-01", "tipo": "giornaliero"}\n'
        self.assertEqual(G.ultima_data(j), "2026-12-01")

    def prova_file_vuoto(self):
        self.assertIsNone(G.ultima_data(""))

    def prova_riga_rotta_non_solleva(self):
        self.assertIsNone(G.ultima_data("non e' json\n"))


class ProvaTroppoVecchio(unittest.TestCase):
    def prova_di_oggi_va_bene(self):
        vecchio, _ = G.troppo_vecchio("2026-12-01", "2026-12-01T08:00:00")
        self.assertFalse(vecchio)

    def prova_di_ieri_va_ancora_bene(self):
        vecchio, _ = G.troppo_vecchio("2026-11-30", "2026-12-01T08:00:00")
        self.assertFalse(vecchio)

    def prova_di_tre_giorni_fa_no(self):
        vecchio, spiega = G.troppo_vecchio("2026-11-28", "2026-12-01T08:00:00")
        self.assertTrue(vecchio)
        self.assertIn("2026-11-28", spiega)

    def prova_nessuno_storico_e_un_allarme(self):
        vecchio, _ = G.troppo_vecchio(None, "2026-12-01T08:00:00")
        self.assertTrue(vecchio)
```

- [ ] **Step 2: Verificare che falliscano**

Run: `python3 -I agente-indicizzazione/prove/tutte.py prova_guardiano`
Expected: FAIL, `No module named 'guardiano'`

- [ ] **Step 3: Scrivere `agente-indicizzazione/guardiano.py`**

Legge `storico.jsonl` dal ramo `main` su GitHub (indirizzo raw), non dal disco: gira nel cloud, dove il file del Mac non c'è. Non controlla niente del sito e non modifica niente: guarda solo la data e, se è vecchia, manda l'email.

- [ ] **Step 4: Verificare che passino**

Run: `python3 -I agente-indicizzazione/prove/tutte.py prova_guardiano`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add agente-indicizzazione/guardiano.py agente-indicizzazione/prove/prova_guardiano.py
git commit -m "Agente: guardiano nel cloud, avvisa se l'agente sul Mac smette di girare"
```

- [ ] **Step 6: Ridurre la giornaliera cloud a guardiano e spegnere la settimanale**

L'attività `trig_015hPztDEhEkyZ1XkyGSGMXD` («Veleco: indicizzazione, controllo giornaliero») prende un prompt nuovo: lanciare `guardiano.py` e, se dice che l'agente è fermo, mandare l'email. Non controlla e non modifica niente.
L'attività `trig_019Uezqws1JGS5zwAm1oqM1F` («controllo settimanale») si **spegne**, non si cancella: `enabled=false`.
Da fare con gli strumenti delle attività pianificate, non da codice.

---

### Compito 11: Le proposte e l'approvazione con un clic dall'email

*Deciso da Maurizio l'1/12/2026, dopo il progetto. Chiude anche il buco che aveva notato lui: oggi l'agente che trova qualcosa fuori dal suo programma non ha modo di proporlo, quindi non lo propone.*

**Files:**
- Create: `agente-indicizzazione/proposte.py`
- Create: `public_html/conferma/index.php`
- Test: `agente-indicizzazione/prove/prova_proposte.py`
- Modify: `agente-indicizzazione/posta.py` (i due pulsanti in fondo a ogni blocco)
- Modify: `agente-indicizzazione/istruzioni/mensili.md`, `settimanali.md` (quando si apre una proposta)

**Interfaces:**
- Consumes: `posta.spiega_modifica`, `fatti.serve_approvazione`, `pubblica` (per eseguire ciò che è stato approvato).
- Produces:
  - `apri_proposta(registro: dict, proposta: dict, oggi: str, codice=None) -> tuple[dict, dict]` — mette la proposta nel registro con un codice usa-e-getta e la data di scadenza (7 giorni); `codice` è iniettabile per le prove.
  - `pulsanti(proposta: dict) -> str` — l'HTML dei due pulsanti, «Fallo» e «No grazie», verso `/conferma/`.
  - `leggi_risposte(testo_json: str, registro: dict, oggi: str) -> tuple[dict, list[dict]]` — applica al registro quello che è arrivato dal server e torna le proposte da eseguire.
  - `scadute(registro: dict, oggi: str) -> list[dict]` — le proposte senza risposta dopo 7 giorni: si ricordano una volta, poi si chiudono.
  - `gia_proposta(registro: dict, impronta: str) -> dict | None` — così la stessa cosa non torna ogni mese, e un «No grazie» resta un no.

- [ ] **Step 1: Scrivere le prove che falliscono**

```python
import unittest
import proposte as P


class ProvaApertura(unittest.TestCase):
    def prova_la_proposta_prende_codice_e_scadenza(self):
        reg, pr = P.apri_proposta({}, {"impronta": "titolo-prezzi", "tipo": "titolo"},
                                  "2026-12-01", codice=lambda: "z" * 43)
        self.assertEqual(pr["codice"], "z" * 43)
        self.assertEqual(pr["scade"], "2026-12-08")
        self.assertEqual(reg[pr["codice"]]["stato"], "in attesa")

    def prova_il_codice_e_lungo(self):
        _, pr = P.apri_proposta({}, {"impronta": "x", "tipo": "titolo"}, "2026-12-01")
        self.assertGreaterEqual(len(pr["codice"]), 32)


class ProvaNonSiRipete(unittest.TestCase):
    def prova_un_no_resta_un_no(self):
        reg = {"abc": {"impronta": "link-guida", "stato": "rifiutata"}}
        self.assertIsNotNone(P.gia_proposta(reg, "link-guida"))

    def prova_una_cosa_mai_proposta_si_puo_proporre(self):
        self.assertIsNone(P.gia_proposta({}, "link-guida"))


class ProvaRisposte(unittest.TestCase):
    def prova_un_si_mette_la_proposta_da_eseguire(self):
        reg = {"abc": {"impronta": "x", "stato": "in attesa", "scade": "2026-12-08"}}
        reg, da_fare = P.leggi_risposte('[{"codice": "abc", "risposta": "si"}]', reg, "2026-12-02")
        self.assertEqual(reg["abc"]["stato"], "approvata")
        self.assertEqual(len(da_fare), 1)

    def prova_un_no_non_esegue_niente(self):
        reg = {"abc": {"impronta": "x", "stato": "in attesa", "scade": "2026-12-08"}}
        reg, da_fare = P.leggi_risposte('[{"codice": "abc", "risposta": "no"}]', reg, "2026-12-02")
        self.assertEqual(reg["abc"]["stato"], "rifiutata")
        self.assertEqual(da_fare, [])

    def prova_il_codice_si_usa_una_volta_sola(self):
        reg = {"abc": {"impronta": "x", "stato": "approvata", "scade": "2026-12-08"}}
        _, da_fare = P.leggi_risposte('[{"codice": "abc", "risposta": "si"}]', reg, "2026-12-03")
        self.assertEqual(da_fare, [])

    def prova_un_si_dopo_la_scadenza_non_vale(self):
        reg = {"abc": {"impronta": "x", "stato": "in attesa", "scade": "2026-12-08"}}
        reg, da_fare = P.leggi_risposte('[{"codice": "abc", "risposta": "si"}]', reg, "2026-12-20")
        self.assertEqual(da_fare, [])
        self.assertEqual(reg["abc"]["stato"], "scaduta")

    def prova_un_codice_sconosciuto_non_fa_niente(self):
        reg, da_fare = P.leggi_risposte('[{"codice": "mai-visto", "risposta": "si"}]', {}, "2026-12-02")
        self.assertEqual(reg, {})
        self.assertEqual(da_fare, [])

    def prova_risposta_illeggibile_non_solleva(self):
        reg = {"abc": {"stato": "in attesa", "scade": "2026-12-08"}}
        uguale, da_fare = P.leggi_risposte("non e' json", reg, "2026-12-02")
        self.assertEqual(uguale, reg)
        self.assertEqual(da_fare, [])


class ProvaPulsanti(unittest.TestCase):
    def prova_i_due_pulsanti_portano_il_codice(self):
        h = P.pulsanti({"codice": "abc", "titolo": "Titolo nuovo per la pagina Prezzi"})
        self.assertIn("/conferma/?c=abc", h)
        self.assertIn("Fallo", h)
        self.assertIn("No grazie", h)


class ProvaScadute(unittest.TestCase):
    def prova_dopo_sette_giorni_si_ricorda(self):
        reg = {"abc": {"stato": "in attesa", "scade": "2026-12-08", "ricordata": None}}
        self.assertEqual(len(P.scadute(reg, "2026-12-08")), 1)

    def prova_prima_no(self):
        reg = {"abc": {"stato": "in attesa", "scade": "2026-12-08", "ricordata": None}}
        self.assertEqual(P.scadute(reg, "2026-12-05"), [])
```

- [ ] **Step 2: Verificare che falliscano**

Run: `python3 -I agente-indicizzazione/prove/tutte.py prova_proposte`
Expected: FAIL, `No module named 'proposte'`

- [ ] **Step 3: Scrivere `agente-indicizzazione/proposte.py`**

Il codice è 32 byte da `secrets.token_urlsafe(32)`: usa-e-getta, una proposta sola, scadenza a 7 giorni. Il registro vive in `stato/proposte.json` e si committa come il resto dello stato. Un codice sconosciuto, già usato o scaduto non fa niente e non solleva: è il caso normale, non un errore.

L'**impronta** è quello che impedisce all'agente di riproporre ogni mese la stessa cosa: una chiave stabile della proposta (tipo di azione più pagina più frase). `gia_proposta` risponde su quella, e un «No grazie» la chiude per sempre.

- [ ] **Step 4: Scrivere `public_html/conferma/index.php`**

Stesso schema di `invia.php` della pagina delle domande, che su questo server ha già funzionato: il PHP scrive in una cartella **fuori da `public_html`** (`domains/concessionariovelecoitalia.it/approvazioni/`), che il sito non serve.

Due passaggi, e il secondo non è una cautela in più ma la condizione perché il meccanismo funzioni: **i client di posta e gli antivirus aprono i link da soli per controllarli**, quindi un `GET` che approva si approverebbe da sé, in silenzio, prima che Maurizio legga l'email.

1. `GET /conferma/?c=<codice>` — mostra la spiegazione della proposta e un solo pulsante «Confermo» (o «Confermo il no»). Non scrive niente.
2. `POST` dello stesso modulo — scrive `approvazioni/<codice>.json` con `{"codice", "risposta", "quando"}`.

La pagina è `noindex`, non collegata da nessuna parte, senza cookie e senza Analytics, come la pagina delle domande. Un codice che non esiste mostra «questa richiesta non è più valida» e non dice altro.

- [ ] **Step 5: Mettere i pulsanti nell'email e leggere le risposte dal server**

In `posta.py`, in fondo a ogni blocco di `spiega_modifica`, l'HTML di `pulsanti()`. Le risposte si leggono all'inizio di ogni giro con `ssh came cat ~/domains/concessionariovelecoitalia.it/approvazioni/*.json`: l'agente ha già l'alias `came` per `carica.sh`, quindi non serve nessun secondo endpoint pubblico. I file letti si spostano in `approvazioni/fatte/`.

- [ ] **Step 6: Verificare che passino, e provare il PHP**

Run: `python3 -I agente-indicizzazione/prove/tutte.py`
Expected: PASS, tutte

Run: `php -l public_html/conferma/index.php`
Expected: `No syntax errors detected`

- [ ] **Step 7: Prova vera, una volta, sul sito**

Caricare `public_html/conferma/index.php`, aprire `/conferma/?c=<un codice di prova>`, verificare che il `GET` **non** scriva niente e che il `POST` scriva il file. Poi ricaricare la pagina del `GET` cinque volte di fila: la proposta deve restare «in attesa».

- [ ] **Step 8: Commit**

```bash
git add agente-indicizzazione/proposte.py agente-indicizzazione/posta.py public_html/conferma/index.php agente-indicizzazione/prove/prova_proposte.py agente-indicizzazione/istruzioni
git commit -m "Agente: proposte fuori programma e approvazione con un clic dall'email"
```

---

## Ordine e dipendenze

Il compito 1 va per primo: porta il lanciatore delle prove, che serve a tutti, e il registro dei fatti, che va approvato prima che qualunque cosa scriva sul sito. I compiti 2–8 sono indipendenti fra loro: ognuno si può costruire e provare da solo. Il **compito 11 va dopo l'8**, perché i pulsanti vivono dentro l'email. Il 9 li mette insieme e va per ultimo fra quelli sul Mac. Il 10 è indipendente da tutti e si può fare in qualsiasi momento.

Fuori da questo piano, in parallelo e senza dipendenze: il **video di verifica dell'attività** sul Merchant Center, che può fare solo Maurizio in showroom.

## Come si vede che è finito

Le prove passano tutte (`python3 -I agente-indicizzazione/prove/tutte.py`), i tre job sono caricati su `launchd`, il primo giro a mano di ognuno dei tre ritmi è andato a buon fine con l'email arrivata, e un pulsante dell'email cliccato per davvero ha fatto partire la modifica al giro dopo.

Il metro vero del progetto arriva dopo: a due mesi, almeno sei azioni con verdetto nel registro degli effetti, le frasi in posizione 8–30 con molte impressioni meno delle 25 di oggi, i clic settimanali sopra i 18 di adesso. E prima di tutto, verificabile subito rileggendo `git log` dell'agente riga per riga contro `seo/fatti.json`: **nessun dato alterato sul sito senza approvazione.**
