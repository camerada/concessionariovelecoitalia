# Prompt per la chat di Claude — ricerca dei concorrenti

Da incollare in una chat di Claude nuova (claude.ai), con la ricerca web attiva.
Scritto il 5/12/2026. Serve a sapere **chi sono i concorrenti italiani** su 14 ricerche e
**con che parole** chiamano il prodotto. Non chiede le posizioni di Google: una chat non le
vede, e un elenco di posizioni sarebbe inventato.

Quando torna la risposta, va salvata in `seo/concorrenti-dicembre-2026.md` e confrontata con
`seo/serp-da-controllare-dicembre-2026.md` (le prime pagine vere, viste in incognito).

---

## IL PROMPT (copia da qui in giù)

Devi fare una ricerca di mercato per un negozio italiano. **Usa la ricerca web per tutto:
non rispondere a memoria.** Fai le ricerche in italiano.

### Chi siamo

Concessionario ufficiale Veleco Italia (EasyScooter di Valentina Colomba), showroom unico a
**Genova Nervi**, vendita in tutta Italia. Sito: concessionariovelecoitalia.it

Vendiamo **scooter elettrici a quattro ruote per anziani e persone con difficoltà motorie**,
marca Veleco (produttore polacco). Il modello principale è il **Faster**:

- 1000 W, 60 V, velocità 12 km/h, autonomia 45-60 km, portata 160 kg
- **si guida senza patente**, è un **dispositivo medico di Classe 1 CE**, va a passo d'uomo su
  marciapiedi e aree pedonali
- **2.200 €** versione piombo-gel, **2.850 €** versione litio
- consegna a casa **compresa nel prezzo** in Italia continentale, mezzo già montato
- 8 recensioni Google, voto 5,0

Non è un motorino a due ruote, non è una carrozzina elettrica, non è una microcar.

### Le 14 ricerche da studiare

**Gruppo A — il mercato principale**
1. scooter per disabili
2. mobility scooter
3. scooter elettrico per anziani
4. scooter per anziani
5. scooter elettrico per disabili
6. scooter per anziani senza patente

**Gruppo B — la marca**
7. veleco faster
8. scooter faster

**Gruppo C — le domande**
9. scooter elettrico per anziani codice della strada
10. scooter per disabili dove possono circolare
11. agevolazioni scooter per disabili legge 104

**Gruppo D — da chiarire**
12. scooter elettrico
13. motorino per anziani
14. scooter elettrico genova

### Cosa devi fare

Per ogni ricerca: cercala, **apri i siti italiani che escono** e leggili davvero (pagine
prodotto, categorie, articoli). Poi, alla fine di tutto, rispondimi su questi punti.

**1. Chi sono i concorrenti.** Elenco dei siti italiani che compaiono più spesso su queste
ricerche, con per ognuno: che tipo di azienda è (produttore, rivenditore multimarca,
e-commerce di ausili, marketplace, farmacia-sanitaria, blog), se vende online con carrello o
solo per telefono, quali marche tratta, e su quali delle 14 ricerche l'hai incontrato.

**2. Il vocabolario.** La cosa che mi interessa di più: **con che parole chiamano questo
prodotto** i siti che stanno davanti? Fai l'elenco dei termini che usano nei titoli, nei nomi
delle categorie e nei nomi dei prodotti, con quanti siti usano ognuno. Mi serve sapere se
dicono «scooter per disabili», «scooter elettrico per anziani», «mobility scooter», «scooter
per invalidi», «ausili per la mobilità», «minicar», «quadriciclo» o altro — e quale di questi
è il termine **dominante**. Dimmi anche le parole che usano loro e che io non uso.

**3. I prezzi.** Cosa costano i modelli comparabili al nostro (4 ruote, senza patente, 12-15
km/h, uso su marciapiede) sui siti che hai aperto. Marca, modello, prezzo, e se la consegna è
compresa. Dimmi dove ci collochiamo noi a 2.200 €.

**4. Dove sono sottili.** Per i primi cinque o sei concorrenti: cosa **non** spiegano, o
spiegano male? Guarda in particolare se dicono chiaramente dove si può circolare, se serve la
patente, se serve l'assicurazione e il casco, che autonomia e che peso ha il mezzo, quanto
costa davvero tutto compreso, se c'è assistenza e ricambi, e se si capisce chi c'è dietro
(persone, indirizzo, telefono). Questi sono i buchi in cui possiamo infilarci scrivendo.

**5. Le tre domande del gruppo C.** Chi risponde oggi a «dove possono circolare», «codice
della strada» e «legge 104 / agevolazioni»? Sono negozi, blog, siti istituzionali, patronati,
giornali? E rispondono bene? Per la legge 104 e le agevolazioni dimmi **quali fonti ufficiali
citano** (norme, nomenclatore tariffario, pagine di ASL o INPS), perché su quello voglio
verificare prima di scriverne.

**6. Le tre del gruppo D, una risposta secca per ognuna:**
- «**scooter elettrico**»: i risultati parlano di mezzi a **due ruote** (motorini, moto,
  monopattini) o di mezzi a quattro ruote per anziani? Quale dei due domina?
- «**motorino per anziani**»: chi la usa, questa espressione? Negozi come il nostro, o siti di
  motorini? Vale la pena che la usiamo anche noi?
- «**scooter elettrico genova**»: quali negozi di Genova e dintorni escono, e vendono questo
  tipo di mezzo o altro (bici, monopattini, moto)?

**7. Intelligenza artificiale.** Durante la ricerca, dimmi se su queste domande trovi pagine
che vengono citate spesso come fonte (Wikipedia, grandi portali, forum, Reddit, Quora,
associazioni): sono i posti da cui le AI prendono le risposte.

### Regole, importanti

- **Non inventare numeri.** Niente posizioni su Google, niente volumi di ricerca, niente
  quote di mercato: non li puoi vedere e non li voglio stimati. Dammi solo cosa hai letto
  sulle pagine.
- **Distingui sempre** quello che hai visto («sul sito X c'è scritto...») da quello che
  deduci («probabilmente...»). Se una cosa non l'hai trovata, scrivi che non l'hai trovata.
- **Cita i siti per nome e indirizzo**, così posso riaprirli.
- Se una ricerca ti dà risultati stranieri o fuori tema, dimmelo invece di adattarli.
- **Non scrivermi testi per il sito** e non darmi consigli di scrittura: questo è solo lavoro
  di ricerca. I testi li scrivo io dopo.
- Alla fine, **cinque righe di conclusione**: le cinque cose che hai scoperto che cambierebbero
  il modo in cui descriviamo il prodotto.
