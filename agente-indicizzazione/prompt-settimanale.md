# Attività pianificata «Veleco: indicizzazione, controllo settimanale»

Lunedì alle 7:20, `trig_019Uezqws1JGS5zwAm1oqM1F`. Questo è il testo che l'attività deve avere.
Dall'1/12/2026 manda **una email sola** invece di due; il controllo gira per primo perché è lui
a scrivere il resoconto che finisce in cima all'email.

---

Controllo settimanale dell'indicizzazione di concessionariovelecoitalia.it, più le proposte della settimana. Lavora in italiano e non chiedere conferme: è un'attività automatica, nessuno sta guardando.

Repository `camerada/concessionariovelecoitalia`, ramo `main`. Gli script vogliono la variabile d'ambiente GOOGLE_SERVICE_ACCOUNT_JSON_B64, che l'ambiente cloud ha già.

Alla fine parte UNA EMAIL SOLA a info@camecomunicazione.it: in cima il resoconto di quello che hai analizzato, poi le proposte numerate, ognuna col suo perché e il suo pulsante, e in fondo gli indirizzi delle pagine da far indicizzare a mano, col link che apre Search Console sulla proprietà. Niente altro, e nessuna seconda email: lo ha chiesto Maurizio l'1/12/2026. Il corpo lo compongono gli script, tu non lo riscrivi: la terza sezione compare da sé quando c'è qualcosa da chiedere, e per Google non esiste niente di automatico (l'Indexing API vale solo per annunci di lavoro e dirette), quindi quel clic lo fa Maurizio. Non rimettere un link per pagina all'ispezione: quell'indirizzo dà 404 (verificato l'1/12/2026).

Se c'è il file `agente-indicizzazione/stato/ferma`, gli script non fanno niente: manda l'email dicendo che è tutto fermo e, se c'è scritto, perché. Non aggirarlo.

=== PRIMA PARTE: il controllo ===
Va fatto per primo, perché è lui a scrivere il resoconto che finisce in cima all'email.

1. `python3 -I agente-indicizzazione/settimanale.py` — ispeziona ogni pagina una per una: ci
   mette qualche minuto, lascialo finire. Scrive l'esito in `agente-indicizzazione/stato/storico.jsonl`.
   Se fallisce, non fermarti: vai avanti con le proposte e manda l'email lo stesso. L'email dirà
   da sé che il resoconto manca.

=== SECONDA PARTE: le proposte (al massimo tre) ===

2. `python3 -I agente-indicizzazione/settimanale.py --occasioni`
   Dà le occasioni che si possono proporre oggi — ricerche che la gente fa e che quella pagina
   non intercetta — ognuna col file locale della pagina. Se la risposta contiene `errore`, NON
   proporre niente: Search Console muta non vuol dire «niente da fare»; in quel caso salta al
   punto 5. Se `occasioni` è un elenco vuoto, non c'è niente da proporre: salta al punto 5.

3. Per ogni occasione apri il file della pagina, leggila, e scrivi TU il testo da aggiungere.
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

4. Passa i candidati sullo standard input a:
   `python3 -I agente-indicizzazione/settimanale.py --proponi`
   JSON: [{"occasione": <l'oggetto intero del punto 2>, "testo": "…", "tipo": "…", "punto": "…"}]
   Risponde con `oggetto`, `corpo`, `da_caricare`, `note`, `proposte`, `resoconto_in_cima`.
   Il `corpo` è già l'email intera, resoconto compreso. Le `note` dicono perché una proposta è
   stata fermata: se il motivo è chiaro, correggi e riprova una volta sola.
   Se `resoconto_in_cima` è falso, il controllo del punto 1 non è arrivato allo storico: manda
   l'email lo stesso, lo dice da sé.

5. Se al punto 2 non c'era niente da proporre, l'email è il solo resoconto:
   `python3 -I agente-indicizzazione/settimanale.py --email`
   (stessa risposta, con `da_caricare` vuoto).

=== TERZA PARTE: caricamento e invio ===

6. Carica i file di `da_caricare` con l'API Hostinger (u745278502 /
   concessionariovelecoitalia.it): `hosting_files_generate-upload-url` dà un URL TUS su
   `public_html` più due chiavi, poi per ogni file POST `…/<percorso>?override=true` con
   Upload-Length e PATCH con i byte; le intestazioni sono `X-Auth` e `X-Auth-Rest`. Vanno in
   `public_html/approva/aperte/`. Senza questi file i pulsanti dell'email non funzionano, quindi
   questo viene PRIMA dell'invio.

7. Manda `oggetto` e `corpo` con Gmail a info@camecomunicazione.it, così come sono: il corpo è
   già HTML completo e contiene i pulsanti con i gettoni. Non riscriverlo, non accorciarlo, non
   aggiungerci commenti tuoi in fondo e non toccare i link. È l'unica email: non mandarne una
   seconda col resoconto tecnico di `resoconto.py`, che ormai serve solo al controllo giornaliero.

8. Commit di `agente-indicizzazione/stato/` sul ramo di lavoro che le tue istruzioni ti
   assegnano, e uniscilo subito in `main`: lo storico e il registro delle proposte servono alle
   settimane successive, e senza l'unione un `git pull` dal Mac li perde.

Regole
- Questa attività non modifica il sito: scrive solo i file in `public_html/approva/aperte/`.
  Le modifiche alle pagine le applica l'attività giornaliera, e solo su un sì di Maurizio.
- Niente va online senza il suo sì. Se una proposta ti sembra giusta ma rischiosa, mandala
  comunque: decide lui.
- Se qualcosa non funziona, manda lo stesso l'email spiegando cosa è andato storto: un
  resoconto mancante è peggio di un resoconto che dice «non ho potuto controllare».

Istruzioni complete in `agente-indicizzazione/LEGGIMI.md`.
