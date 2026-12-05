# Titoli, descrizioni e correzioni — proposta del 5 dicembre 2026

Da approvare **riga per riga**. Finché non ci sono spunte, sul sito non si tocca niente.
Nasce dal punto 1 dell'ordine approvato il 5/12 (vedi `.claude/HANDOFF.md`, sezione 17) e
dall'analisi delle 580 ricerche (`seo/parole-chiave-dicembre-2026.md`).

Cercando le parole da aggiungere è venuta fuori una cosa più importante dei titoli: **sei
pagine dicono ancora che la consegna si paga.** Quella è la parte A, e viene prima.

---

## A. Correzioni di fatto: la consegna (6 pagine)

L'8 novembre è stato deciso che **la consegna a domicilio in Italia continentale è compresa
nel prezzo, sempre**, e il 10 novembre sono state allineate la pagina Prezzi, la pagina Promo,
`presenta-un-amico` e l'art. 9 delle condizioni di vendita. **La home e le cinque pagine
regionali no**: dicono ancora che i costi si concordano al momento dell'ordine.

Non è una questione di parole chiave. Sulla home, nei dati strutturati, c'è
`shippingRate: 0 €`; nove righe sotto, nel testo visibile sotto il prezzo, c'è «Tempi e costi
si concordano al momento dell'ordine». Le due frasi si contraddicono **nella stessa pagina**,
e a Merchant Center abbiamo dichiarato «Free shipping». Abbiamo già passato un controllo
manuale di Google il 10 novembre: questo è esattamente il genere di cosa che lo fa ripartire.
E nel frattempo promettiamo meno di quello che facciamo.

### A1 — Home, testo sotto il prezzo

| | |
|---|---|
| **prima** | **Consegna in tutta Italia, mezzo già montato.** Tempi e costi si concordano al momento dell'ordine. |
| **dopo** | **Consegna compresa nel prezzo, mezzo già montato.** In tutta Italia continentale; per Sicilia e Sardegna facciamo il conto insieme al telefono. I tempi te li confermiamo al momento dell'ordine. |

### A2 — Le cinque pagine regionali, FAQ «Consegnate anche fuori Genova?»

Da cambiare **in due posti per pagina**: il testo visibile e i dati strutturati `FAQPage`
(Google legge quelli, e se dicono una cosa diversa dal testo è un problema a parte).

| | |
|---|---|
| **prima** | Sì, il Faster viene consegnato già montato in tutta Italia. Tempi e costi si concordano al momento dell'ordine. |
| **dopo** | Sì. Il Faster arriva a casa già montato e la consegna è compresa nel prezzo in tutta Italia continentale; per Sicilia e Sardegna si valuta caso per caso. I tempi te li confermiamo al momento dell'ordine. |

Pagine: `scooter-elettrico-anziani-campania/`, `-lazio/`, `-lombardia/`, `-piemonte/`,
`-toscana/`. È la stessa frase in tutte e cinque.

### A3 — «in tutta Italia» senza «continentale» (minori)

- `modelli-veleco/` — descrizioni og: e twitter: (non si vedono su Google, si vedono quando si
  condivide il link). «consegna in tutta Italia» → «consegna in tutta Italia continentale».
- `index.html`, FAQ «Chi vende gli scooter Veleco in Italia?» — «Vendiamo il Faster in tutta
  Italia» → «in tutta Italia continentale». Qui è una frase di vendita, non una promessa di
  spedizione: si può anche lasciare.
- `chi-siamo/` — «Consegno in tutta Italia e continuo a vendere Veleco e nient'altro.» **Non
  si tocca**: è Valentina che parla in prima persona.

---

## B. Titoli (una passata sola)

Regola seguita: si aggiunge **disabili** solo dove è vero, senza togliere le parole che già
funzionano, e si sta sotto i ~60 caratteri. Oggi *disabili* è in **3 titoli su 25**; con queste
modifiche diventa 13.

| pagina | prima | dopo | car. |
|---|---|---|---|
| `/` (home) | Veleco Italia \| Concessionario ufficiale, Faster 4 ruote | **non si tocca** — test del 29/10 in corso | 56 |
| `guida/` | Guida allo scooter elettrico per anziani \| Veleco Italia | Guida allo scooter elettrico per anziani e disabili \| Veleco | 60 |
| `scooter-elettrico-senza-patente-anziani/` | Scooter elettrico senza patente per anziani: come funziona | Scooter elettrico senza patente per anziani e disabili | 54 |
| `scooter-elettrico-anziani-prezzi/` | Scooter elettrico per anziani: prezzi 2026 e cosa è incluso | Scooter elettrico anziani e disabili: prezzi e cosa include | 58 |
| `promo/` | Promo Veleco Faster: consegna compresa e tre accessori in regalo | Promo Veleco Faster: consegna compresa e tre accessori | 54 |
| `assistenza-ricambi/` | Assistenza e ricambi Veleco \| Concessionario Veleco Italia | Assistenza e ricambi per scooter Veleco \| Concessionario | 56 |
| `-campania/` | Scooter elettrico anziani a Napoli e in Campania \| Veleco | Scooter elettrico per anziani e disabili a Napoli \| Veleco | 58 |
| `-lazio/` | Scooter elettrico anziani a Roma e nel Lazio \| Veleco | Scooter elettrico per anziani e disabili a Roma \| Veleco | 56 |
| `-lombardia/` | Scooter elettrico anziani a Milano e in Lombardia \| Veleco | Scooter elettrico per anziani e disabili a Milano \| Veleco | 58 |
| `-piemonte/` | Scooter elettrico anziani a Torino e in Piemonte \| Veleco | Scooter elettrico per anziani e disabili a Torino \| Veleco | 58 |
| `-toscana/` | Scooter elettrico anziani a Firenze e in Toscana \| Veleco | Scooter elettrico per anziani e disabili a Firenze \| Veleco | 59 |

### Le tre scelte che vanno spiegate

1. **Pagina Prezzi: via l'anno.** «prezzi 2026» fra tre settimane è vecchio e ogni gennaio
   bisogna ricordarsi di cambiarlo. Si perde qualcosa su chi cerca «prezzi 2026» — poche
   ricerche — e non si deve più manutenere. Se preferisci tenerlo, diventa «prezzi 2027».
2. **Pagine regionali: via la regione dal titolo, resta la città.** Dall'analisi: si cerca
   Roma, Torino, Milano, Napoli, Bologna, Bari, Rimini, Verona, **mai una regione**. La regione
   resta nell'indirizzo, nel titolo in pagina e nel testo: non si perde niente, si libera lo
   spazio per *disabili*. Sono cinque pagine insieme: se preferisci, si fa su una sola e si
   guarda come va.
3. **Promo: titolo accorciato.** 64 caratteri Google li taglia a metà frase. Via «in regalo»,
   che è già nella descrizione.

### Quello che non si tocca, e perché

- **Home**: c'è un test in corso dal 29/10, mai valutato. Primo dato, poi si decide.
- **`guida/scooter-elettrico-anziani-normativa/`**: siamo 6° su una ricerca generica senza
  marca, l'unica. Non si tocca una pagina che funziona.
- **`modelli-veleco/`, `guida-scooter-elettrico-anziani/`, `guida/scooter-per-disabili-chi-puo-guidarlo/`**:
  *disabili* c'è già.
- **`guida/autonomia...`, `guida/mobility-scooter...`, `guida/...coperto`**: titoli da domanda,
  già giusti così.
- **`chi-siamo/`, `rivenditori-veleco-italia/`, `contatti/`, `presenta-un-amico/`**: pagine di
  marca o interne, le parole generiche non c'entrano.
- **`privacy-policy/`, `cookie-policy/`, `condizioni-vendita/`**: pagine legali.

---

## C. Descrizioni

Le descrizioni non fanno salire in classifica: fanno cliccare. Si cambiano solo dove c'è un
motivo.

- **Home** — dice «consegna in tutta Italia», che è sbagliato, e non dice che è compresa, che
  è il nostro argomento più forte. La nuova sarebbe: *«Concessionario ufficiale Veleco per
  l'Italia. Faster 4 ruote per anziani da 2.200 €, senza patente né bollo. Prova gratuita a
  Genova, consegna compresa nel prezzo.»* (163 car.)
  **Ma**: la descrizione cambia il CTR, e il CTR è esattamente la cosa che stiamo misurando
  sul titolo del 29/10. Propongo di **tenerla ferma** finché non leggiamo quel dato, e di
  correggere intanto solo il testo in pagina (A1), che nel CTR non entra.
- **Le cinque regionali** — vanno bene così: dicono già «consegna a domicilio», che non è
  sbagliato. Si aggiorneranno quando si rifà il testo.
- **Tutte le altre** — nessun motivo per toccarle.

---

## D. «Motorino», in attesa

«motorino per anziani»: 100-1.000 ricerche al mese, **CPC 1,58 €**, cioè lo stesso valore
della parola più grande. Il sito lo dice in 2 pagine su 30. È una parola da bar, e i cataloghi
scrivono in burocratese: può essere terra libera.

**Prima di usarla va guardata la sua prima pagina**, che non abbiamo nel foglio delle 18.
Quando c'è, il posto naturale non è un titolo ma `guida/mobility-scooter-cosa-sono/`: è la
pagina che spiega come si chiamano questi mezzi, quindi è lì che ha senso elencare i nomi veri
che usa la gente — mobility scooter, scooter per disabili, **motorino per anziani**, quadriciclo.
Un paragrafo, non un titolo.

---

## Come si fa, quando è approvato

1. Si modificano i file in locale, un commit per blocco (A, B, C).
2. Si verifica che i file online siano identici alla versione precedente in git — **sul server
   non c'è copia di sicurezza**.
3. Si carica con l'API Hostinger (intestazioni TUS `X-Auth` e `X-Auth-Rest`).
4. Si verifica online file per file.
5. **Si unisce subito il ramo in `main`**, altrimenti il prossimo `carica.sh` dal Mac rimette
   online la versione vecchia.
