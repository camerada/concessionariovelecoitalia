# Azioni web da fare adesso — 1/12/2026

Elenco delle cose aperte sui pannelli (Merchant Center, Search Console, Google Cloud), divise fra quelle che può fare solo Maurizio e quelle che posso fare io nel browser del Mac. In fondo le istruzioni pronte da incollare in Claude su Chrome.

Ordine di importanza: la **1** è quella che blocca tutto il resto. Finché i dati dell'attività non sono verificati, i due Faster non compaiono su Google in nessun Paese, e ottimizzare il feed non serve a niente.

---

## A. Solo Maurizio

### 1. Merchant Center: verificare i dati dell'attività — BLOCCA TUTTO

Pagina: <https://merchants.google.com/mc/products/diagnostics/accountissues?a=644395007>

L'avviso dice: **«Business details not verified — Prevents all products from showing in Italy»**. Google chiede di verificare l'attività *e le persone che la gestiscono*; se non si fa, il conto viene sospeso (lo è già stato il 13/11 per lo stesso motivo).

Cosa fare: aprire la pagina, premere **Verify now** e seguire la procedura. Richiede documenti d'identità e dichiarazioni su persone vere, quindi non posso farla io al posto tuo, e il pulsante non risponde a un clic programmato.

Quello che è già a posto, da non rifare: il sito `concessionariovelecoitalia.it` è **Verified e Claimed**, e i dati dell'attività sono completi (Via Giuseppe Pessale 20r, Genova 16167; info@concessionariovelecoitalia.it; +39 328 975 4412).

### 2. ~~Registrare il progetto Cloud~~ — FATTO, resta un ruolo da spuntare

Il progetto Cloud **è registrato** (1/12/2026): non serviva il pannello, la Merchant API ha un
endpoint apposta, `accounts/v1/accounts/644395007/developerRegistration:registerGcp`, che ha
risposto `{"name": "accounts/644395007/developerRegistration", "gcpIds": ["279492594965"]}`.

Resta un passaggio che si fa **solo dal pannello**: Google chiede che almeno un utente verificato
abbia il ruolo **API developer**. Oggi l'account di servizio ha Admin, Standard e «Performance and
insights», ma non quello.

Dove: <https://merchants.google.com/mc/users?a=644395007> → riga
`claude-veleco@veleco-italia.iam.gserviceaccount.com` → **Manage** → spuntare **API developer** →
**Save**.

Il riquadro non si può spuntare da qui: il controllo automatico della sessione blocca le azioni che
cambiano i permessi in un pannello, e fa bene. Sono due clic.

### 3. Facoltativo: collegare un account Google Ads

Secondo avviso del Merchant, minore: «No Google Ads account linked». L'account «Concessionario Veleco» è aperto dal 3/11 e vuoto. Non blocca niente, ma collegarlo togliere l'avviso.

---

## B. Posso farle io nel browser del Mac, se mi autorizzi

Al momento no: il comando che pilota Chrome (`osascript`) è stato **negato dal classificatore della modalità automatica**. Per sbloccarlo basta una delle due:

- quando compare la richiesta di permesso per `osascript`, premere **consenti**;
- oppure, una volta sola, in un terminale sul Mac:

```bash
claude apply-project-settings
```

Appena è autorizzato faccio, in quest'ordine:

1. **Chiedere l'indicizzazione di `/contatti/`** in Search Console. Oggi è «L'URL è sconosciuto a Google»: è nata orfana l'8/11 e nessun link interno la punta. Oltre alla richiesta, va aggiunto un link dal sito (proposta già in attesa del tuo via).
2. **Chiedere l'indicizzazione di `/privacy-policy/`** («Rilevata, ma attualmente non indicizzata»).
3. **Leggere gli avvisi dei due prodotti** `faster-piombo` e `faster-litio`, oggi entrambi «Not approved», e riportarli qui con il motivo preciso.
4. **Leggere le due voci «Incomplete» della Store quality**: *Shipping cost* e *Return window*. Sono campi del conto, non del feed, e si compilano in qualche minuto.
5. Se la pagina lo consente, **registrare il progetto Cloud** (punto A2).

---

## C. Istruzioni pronte da incollare in Claude su Chrome

Se preferisci farle fare a Claude nel browser, incolla questi blocchi uno alla volta. Sono scritti perché si fermi e chieda invece di inventare.

### C1. Registrare il progetto Cloud nel Merchant Center

```
Apri https://merchants.google.com/mc/users?a=644395007

Cerca nelle impostazioni del Merchant Center la sezione «Accesso API» o «Sviluppatori»
(in inglese «API access» o «Developer access»). Se non la trovi in questa pagina, guarda
in Impostazioni → Accesso API/sviluppatori.

Lì devo registrare un progetto Google Cloud. Il numero da inserire è:

279492594965

(il nome del progetto è veleco-italia)

Regole:
- Non toccare nessun altro campo o impostazione.
- Non rimuovere utenti o accessi esistenti.
- Se la pagina chiede qualcosa che non è nel mio messaggio, fermati e dimmi esattamente
  cosa chiede, senza inventare un valore.
- Quando hai finito, dimmi che messaggio di conferma ha dato Google.
```

### C2. Chiedere l'indicizzazione delle due pagine

```
Apri https://search.google.com/search-console?resource_id=sc-domain%3Aconcessionariovelecoitalia.it

Per ciascuno di questi due indirizzi, uno alla volta:

1. https://concessionariovelecoitalia.it/contatti/
2. https://concessionariovelecoitalia.it/privacy-policy/

Fai così:
- incolla l'indirizzo nella barra «Controlla qualsiasi URL» in alto e premi Invio;
- aspetta che finisca il controllo;
- premi «RICHIEDI INDICIZZAZIONE»;
- aspetta la conferma «Richiesta di indicizzazione aggiunta alla coda prioritaria»;
- poi passa al secondo indirizzo.

Regole:
- Non premere niente altro, in particolare non toccare sitemap, rimozioni o impostazioni.
- Se Google dice che la quota giornaliera è esaurita, fermati e dimmelo: si riprova domani.
- Alla fine riportami, per ciascuno dei due indirizzi, lo stato che Search Console mostra
  («L'URL è su Google», «L'URL non è su Google», o il testo esatto che vedi).
```

### C3. Leggere gli avvisi dei prodotti e la Store quality

```
Apri https://merchants.google.com/mc/items?a=644395007

Ci sono due prodotti, faster-piombo e faster-litio, entrambi «Not approved».
Apri la scheda di ciascuno e riportami, parola per parola:
- il motivo per cui non è approvato;
- l'elenco dei problemi segnalati, con la loro gravità;
- quali campi Google indica come mancanti o da correggere.

Poi apri la sezione «Store quality» (o «Qualità del negozio») del conto e riportami
che cosa manca nelle due voci segnate «Incomplete»: «Shipping cost» e «Return window».

Regole:
- Solo leggere. Non modificare, non caricare, non cancellare niente.
- Non premere «Request review» né «Verify»: quelle le decidiamo dopo.
- Copia i testi come sono, in inglese se sono in inglese, senza riassumerli.
```

---

## Numeri di riferimento

| Cosa | Valore |
|---|---|
| Merchant Center, conto | 644395007 |
| Progetto Google Cloud | `veleco-italia`, numero 279492594965 |
| Account di servizio | `claude-veleco@veleco-italia.iam.gserviceaccount.com` (Admin e Verified sul Merchant) |
| Search Console | `sc-domain:concessionariovelecoitalia.it` |
| Prodotti nel feed | `faster-piombo` 2.200 € · `faster-litio` 2.850 € |
| Pagine in sitemap | 24, di cui 22 indicizzate |
