# Rilevamento: siamo nelle risposte AI di Google? (29 dicembre 2026)

Fatto per rispondere alla domanda di Valentina del 29/12/2026: «cosa stiamo facendo
per iniziare a uscire nei motori di ricerca dell'intelligenza artificiale? GEO e AEO?».

È il primo rilevamento dopo quello del 5/12 (`ricerche-concorrenti/chrome-google-it.md` § 7),
dove il riquadro AI compariva su **1 ricerca su 14** e citava easyscootergenova.it al posto nostro.

## Come

Sette ricerche su `google.com/search` con `hl=it&gl=it`, browser senza login, cookie rifiutati,
29/12/2026 intorno alle 14. **Limite da tenere presente:** la posizione del browser non era Genova
(in una prova su Bing risultava Sassari), quindi i risultati locali valgono solo per le ricerche che
contengono «Genova» nel testo. Per il locale vero serve Chrome da Genova, come il 5/12.

## Cosa è uscito

| Ricerca | Risposta AI in cima | Ci cita | Dove siamo nell'organico |
|---|---|---|---|
| chi è il concessionario ufficiale Veleco in Italia | **sì** | **sì: «EasyScooter di Valentina Colomba», showroom a Genova Nervi; il nostro sito è la prima fonte** | 1°, 2° e 3° (chi-siamo, home, rivenditori) |
| serve la patente per guidare uno scooter elettrico per anziani | **sì** | no: cita Ascensoristi.com, Ausilium, Endurrad, Vita Facile, Carraro Automobili | **1° organico** con `/guida/...normativa/` |
| scooter elettrico per anziani IVA agevolata legge 104 come funziona | **sì** | no: cita Vita Facile e altri tre; in organico zamimedicalcare e Vita Facile | non in vista |
| si può usare lo scooter elettrico per anziani quando piove | no | — | **1° organico** con `/guida/...coperto/` |
| quanta autonomia ha uno scooter elettrico per anziani a 4 ruote | no | — | non in vista: 1° è **vegas3.it** (MGS) con una pagina dedicata all'autonomia |
| qual è il miglior scooter elettrico a 4 ruote per anziani | no | — | non in vista: liste «10 migliori», Shopping, annunci |
| Veleco Faster opinioni è affidabile | no | — | non in vista: Amazon (1.880 €), veleco.it, **Trustpilot Veleco 4,8 su 242 recensioni**, forum ElectroYou |
| dove comprare scooter elettrico per anziani a Genova | no | — | **1° nel blocco Luoghi** (5,0 su 9 recensioni) e presenti nell'organico |

## Cosa se ne ricava

1. **Il riquadro AI è cresciuto molto in tre settimane.** Il 5/12 compariva su 1 ricerca su 14;
   il 29/12 su 3 su 7, e sono le ricerche a domanda (patente, agevolazioni), non quelle commerciali.
2. **Sulla domanda di marca ci siamo, e primi.** La risposta AI nomina Valentina per nome e cita il
   sito come prima fonte: è il risultato raccontato nell'articolo di CAME del 14/12.
3. **Il buco vero: le domande senza il nome Veleco.** Su «patente» siamo **primi su Google e assenti
   dalla risposta AI**, che cita siti informativi generalisti. Essere primi non basta per essere citati:
   contano formato della risposta e autorevolezza riconosciuta della fonte.
4. **vegas3.it (MGS) sta facendo le stesse pagine-domanda** e sull'autonomia ci ha superati.
5. **Trustpilot Veleco ha 242 recensioni, noi 9 su Google.** È la fonte che le AI leggono quando si
   chiede se il mezzo è affidabile, e non è nostra.
6. **Niente di tutto questo misura ChatGPT, Perplexity, Gemini o Copilot**: non sono mai stati
   interrogati per questo sito. Search Console vede solo Google. È il punto 1 del metodo GEO di CAME
   (analisi delle citazioni) e per Valentina è ancora da fare.

## Da fare, in ordine

1. Togliere `llms1.txt`, copia di luglio che dice 6 recensioni mentre il sito ne dichiara 8 (Google ne
   mostra 9): è l'unico file che può far uscire una AI con dati **sbagliati**. Poi riallineare `llms.txt`
   alle correzioni di novembre e dicembre (peso 116/100 kg, niente Tabella A, niente certificazione ASL,
   spedizione gratuita, tre omaggi, promo scaduta il 31/12).
2. Riempire `sameAs` (Instagram, canale YouTube, Facebook) su home, chi-siamo e le 5 regionali: oggi
   contiene solo il link a Google Maps, ed è il campo con cui le AI confermano che l'azienda esiste.
3. Trasformare in H2/H3 le domande che oggi stanno dentro `<summary>`: sulla home sono 0 su 45 titoli.
4. Un blocco di risposta breve (40-60 parole) sotto i titoli di home e pagine regionali, che non ce l'hanno.
5. I 39 redirect 301 da easyscootergenova.it, fermi da Giorgio: è il sito gemello che la AI cita al posto nostro.
6. Chiedere le recensioni dopo ogni consegna: 9 contro 242 è la distanza da colmare.
7. Ripetere questo rilevamento ogni mese, stesse ricerche, e aggiungere ChatGPT, Perplexity e Gemini.
