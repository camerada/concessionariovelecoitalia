# Prompt per la ricerca sulle agevolazioni

Scritto il 5/12/2026. Serve a far fare la ricerca normativa **prima** di scrivere la pagina
sulle agevolazioni. Da incollare in una sessione nuova, con la ricerca sul web attiva (Claude,
ricerca approfondita, o chi fa la ricerca). È un prompt di ricerca: chiede di verificare, non di
scrivere l'articolo.

Perché serve: `/guida-scooter-elettrico-anziani/` prende **113 impressioni** su ricerche di
agevolazioni e disabilità (la famiglia più grossa della pagina), in posizione media **55**, con
**zero clic**. La singola ricerca più grande è «agevolazioni scooter elettrico disabili», 62
impressioni, posizione 49,9. È l'unico argomento con domanda vera che non ha una pagina propria.

Avvertenza: è materia fiscale e sanitaria. Qualche frase già sul sito è segnata in `CLAUDE.md`
come «da confermare» (la sezione sull'usato: niente IVA al 4%, detrazione, garanzia tra privati).
La ricerca serve anche a dire se quelle frasi stanno in piedi.

---

## Il prompt

```
Fammi una ricerca normativa, non un articolo. Voglio sapere con precisione quali agevolazioni
spettano in Italia a chi compra uno scooter elettrico a quattro ruote per anziani e persone con
disabilità, e che documenti servono.

CONTESTO
Sono un concessionario italiano (showroom unico a Genova). Vendo il Veleco Faster: scooter
elettrico a quattro ruote, dispositivo medico di Classe 1 con marcatura CE, si guida senza
patente a passo d'uomo su marciapiedi e aree pedonali, portata 160 kg, velocità massima 12 km/h.
Prezzo 2.200 € la versione con batterie al piombo gel, 2.850 € quella al litio. Non è un veicolo
immatricolato: niente targa, niente bollo, niente assicurazione obbligatoria.
Mi serve per scrivere una pagina informativa per i clienti: gente che compra per il padre o per
la madre e vuole capire se paga meno. Non devo dare consulenza fiscale, devo dire il vero e dire
dove ci si deve fermare e chiedere al proprio CAF o al proprio medico.

LE DOMANDE, IN ORDINE DI IMPORTANZA
1. IVA al 4% invece del 22%. Qual è la norma esatta (articolo, comma, numero di tabella)? Chi ne
   ha diritto? Un mobility scooter come questo rientra fra gli ausili agevolati, e con quale
   voce? Che documenti deve consegnare il cliente al venditore e che cosa deve scrivere il
   venditore in fattura? Serve una prescrizione medica, e di quale medico? È legato alla legge
   104, all'invalidità civile, o a una certificazione diversa?
2. Detrazione IRPEF del 19%. Qual è la norma? Uno scooter elettrico di questo tipo è un «mezzo
   necessario per la locomozione» o un «ausilio tecnico», e cosa cambia fra le due cose? C'è un
   tetto di spesa? Chi può detrarre (il disabile, un familiare, a quali condizioni)? Che prova
   serve in dichiarazione? Si cumula con l'IVA al 4%? C'è l'obbligo di pagamento tracciabile?
3. Fornitura o contributo dell'ASL. Questo tipo di scooter è nel nomenclatore tariffario degli
   ausili, e con quale codice ISO? È compreso nei LEA? Chi può chiederlo, con quale iter e quale
   prescrizione? Se l'ASL lo fornisce, si può comunque comprarlo privatamente e chiedere un
   contributo parziale, o le due strade si escludono? Quanto si aspetta, in media, e chi decide?
4. Legge 104/1992: cosa dà davvero in un acquisto come questo e cosa non dà. Voglio capire se è
   corretto citarla, perché la citano tutti e ho il sospetto che spesso a torto.
5. Altre strade: contributi regionali (dimmi quali regioni hanno misure attive oggi e per quali
   importi), INAIL per infortunio sul lavoro, fondi per l'autonomia e la vita indipendente,
   eventuali bandi di enti locali. Solo quelle che esistono adesso, con la fonte.
6. Cosa NON spetta. In particolare: l'acquisto dell'usato fra privati; chi non ha nessuna
   certificazione di disabilità ma è semplicemente anziano; le spese di consegna e gli
   accessori. E confermami che su un mezzo non immatricolato non c'entrano niente bollo,
   esenzioni auto e passaggi di proprietà.
7. Chi certifica cosa. Spiegami la differenza fra invalidità civile, handicap ai sensi della
   legge 104, certificazione di disabilità grave e certificato dello specialista, e quale di
   queste serve per quale agevolazione. È il punto su cui la gente si perde.

LE FONTI
Solo fonti primarie o ufficiali:
- Normattiva per il testo di legge in vigore;
- Agenzia delle Entrate: l'ultima edizione della guida «Agevolazioni fiscali per le persone con
  disabilità», più circolari, risoluzioni e risposte a interpello pertinenti;
- Ministero della Salute per il nomenclatore degli ausili e i LEA;
- INPS per le certificazioni;
- Gazzetta Ufficiale e siti regionali per le misure locali.
Niente blog, niente siti di venditori di scooter, niente forum, niente pagine di studi che
riassumono senza citare. Per ogni affermazione dimmi: norma o documento, articolo e comma, data,
link. Se una fonte è aggiornata a un anno vecchio, dillo.

COME VOGLIO LE RISPOSTE
- Dove una cosa non è chiara, o dipende dal caso, scrivilo. Mi serve sapere dove ci si deve
  fermare, non una risposta pulita.
- Distingui sempre tre cose: quello che dice la norma, quello che è prassi degli uffici, e quello
  che è interpretazione di qualcuno.
- Segnala quello che è cambiato negli ultimi due anni, con la data di decorrenza.
- Il punto più delicato: se questo scooter conti come «ausilio tecnico» o come «mezzo di
  locomozione», perché cambiano requisiti e documenti. Se la risposta è incerta, dimmi perché e
  qual è l'interpretazione prevalente, con la fonte.
- Non scrivere la pagina e non fare marketing. Mi serve la materia prima.
- Se trovi che una di queste agevolazioni non si applica a un mezzo come il mio, dimmelo chiaro:
  è più utile di una risposta ottimista.

CONTROLLA ANCHE COSA DICIAMO GIÀ NOI
Queste pagine del mio sito parlano già di agevolazioni. Aprile, leggi cosa dicono sul tema e
dimmi, riga per riga, se c'è qualcosa di sbagliato, superato o troppo sicuro:
- https://concessionariovelecoitalia.it/guida-scooter-elettrico-anziani/
- https://concessionariovelecoitalia.it/guida/scooter-per-disabili-chi-puo-guidarlo/
- https://concessionariovelecoitalia.it/ (la sezione sull'IVA agevolata)
- https://concessionariovelecoitalia.it/scooter-elettrico-anziani-prezzi/
- https://concessionariovelecoitalia.it/chi-siamo/
- https://concessionariovelecoitalia.it/condizioni-vendita/
- https://concessionariovelecoitalia.it/guida/scooter-elettrico-anziani-normativa/
- le cinque pagine regionali: /scooter-elettrico-anziani-campania/, -lazio/, -lombardia/,
  -piemonte/, -toscana/
- https://concessionariovelecoitalia.it/rivenditori-veleco-italia/

COSA CONSEGNARE
1. Una risposta secca per ciascuna delle sette domande, da tre a otto righe, in italiano
   semplice: frasi che capisca un figlio che compra per il padre.
2. Una tabella: agevolazione · chi ne ha diritto · documenti necessari · chi li rilascia · norma.
3. L'elenco delle cose incerte o caso per caso, con il motivo dell'incertezza.
4. L'elenco degli errori trovati nelle mie pagine, pagina per pagina, con la correzione.
5. Le fonti, con link e data di consultazione.
```

---

## Dopo la ricerca

Da decidere con Maurizio, non prima: se l'articolo si fa, dove va (`/guida/agevolazioni-...`), e
come si evita di competere con la guida grande e con `/guida/scooter-per-disabili-chi-puo-guidarlo/`,
che su questa famiglia si presentano già entrambi. Sulle cinque pagine che Google serve per
«codice della strada» il problema è lo stesso, e non è ancora stato affrontato.
