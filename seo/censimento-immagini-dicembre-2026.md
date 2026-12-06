# Censimento delle immagini del sito — 6 dicembre 2026

Fatto su tutte e 30 le pagine HTML di `public_html/` e su tutti i 167 file immagine di
`public_html/assets/`. Niente è stato modificato.

Numeri: **180 riferimenti a immagini**, di cui 129 tag `<img>`, 22 `og:image`/`twitter:image` e
29 dentro i dati strutturati. I file davvero usati dalle pagine sono **34**, per **2,44 MB**.

## Quello che è a posto

- **Nessun riferimento rotto**: tutti i 180 puntano a un file che esiste.
- **Nessuna immagine esterna**: niente che dipenda da un altro dominio.
- **Alt presenti su tutte e 129 le `<img>`**, nessuno vuoto, nessuno oltre i 125 caratteri, e
  sono descrittivi («Motore brushless Veleco Faster, vista esplosa»), non nomi di file.
- **Nomi dei file leggibili**: `veleco-faster-cruscotto-usb.jpg`, non `IMG_4821.jpg`.
- **Nessuna immagine caricata enorme e poi rimpicciolita** dal browser.
- La prima immagine di ogni pagina **non è mai `loading="lazy"`**: non si ritarda quello che si
  vede subito. 3 pagine hanno `fetchpriority="high"` dove serve.

## I difetti veri

1. **35 `<img>` senza `width` e `height`**, tutte sulle **cinque pagine regionali** (7 per
   pagina: hero, motore, ricarica, sospensioni, freni, luci, cruscotto). Senza quei due numeri il
   browser non sa quanto spazio tenere e il testo salta mentre l'immagine arriva. È una delle tre
   misure di Google sull'esperienza di pagina. Nelle altre 21 pagine ci sono.

2. **La foto di Valentina pesa 359 KB** (`valentina-colomba-veleco.webp`, 1100×654): il file più
   pesante del sito. Ed è l'immagine che si posiziona **meglio di tutte** (`/chi-siamo/`,
   posizione 12,1, 3 clic su 6 di tutto il sito). Si può portare sotto i 150 KB senza che si veda
   la differenza.

3. **Quattro JPG sopra gli 80 KB** che sarebbero più leggeri in WebP come il resto del sito:
   `video-anteprima.jpg` 258 KB, `veleco-faster-cruscotto-usb.jpg` 143 KB,
   `veleco-faster-og.jpg` 135 KB, `veleco-faster-dettaglio-motore.jpg` 80 KB.
   (`veleco-faster-og.jpg` è l'anteprima per i social: **quella deve restare JPG**, Facebook e
   WhatsApp trattano male il WebP.)

4. **Nessuna sitemap delle immagini.** `sitemap.xml` non ha un solo tag `image:image`. È il modo
   che Google indica per far trovare le immagini, e siamo a 515 impressioni con 6 clic.

## Le occasioni mancate

5. **Quattro foto del Faster per colore sono nel sito ma non le usa nessuna pagina**:
   `veleco-faster-rosso.webp`, `-blu.webp`, `-nero.webp`, `-antracite.webp` (24–29 KB l'una).
   Chi cerca uno scooter guarda i colori, e in Google Immagini le varianti sono una porta
   d'ingresso. Oggi stanno su un disco e basta.

6. **14 pagine su 26 non hanno nessuna immagine propria**, solo i due loghi di testata e piè:
   tutti e **sei gli articoli della guida**, `/guida-scooter-elettrico-anziani/`,
   `/rivenditori-veleco-italia/`, `/assistenza-ricambi/`, `/contatti/`, le tre pagine legali e la
   404. Sono le stesse pagine con le posizioni peggiori del sito.

7. **Altri file non usati**: `showroom-genova-nervi.webp` (315 KB),
   `accessorio-borsa-bracciolo-dettaglio.webp`, `accessorio-copertura-dettaglio.webp`, e tre foto
   degli accessori in `/assets/promo/`. I 116 file in `/assets/post-google/` **non sono orfani**:
   servono a Metricool e alla scheda Google e stanno lì apposta.

## Quello che dicono i numeri di Search Console (21/7–5/12)

| tipo di ricerca | impressioni | clic | CTR | posizione |
|---|---|---|---|---|
| web | 14.711 | 430 | 2,92% | 8,5 |
| immagini | 515 | 6 | 1,17% | 32,0 |

Per pagina: `/` 129 impr (1 clic, pos 24,8); `/scooter-elettrico-senza-patente-anziani/` 111
(**0 clic**, pos 44,5); `/modelli-veleco/` 62 (0, pos 39,7); **`/chi-siamo/` 55 (3 clic, pos
12,1)**; regionali 113 in tutto (1 clic).

**Le foto delle persone si posizionano, quelle del prodotto no.** `/chi-siamo/` è in posizione
12,1; le pagine di prodotto fra 37 e 48, con zero clic. «veleco assistenza» per immagini è in
posizione 3,0.

## Portata realistica

Le immagini valgono **6 clic in quattro mesi e mezzo**, contro 430 dalla ricerca normale. Sistemare
tutto quanto sta qui sopra non sposta il fatturato: si fa perché il peso e lo spostamento del
layout riguardano **tutte** le visite, non solo quelle da Google Immagini. Il punto 1 (le
regionali) è il solo che tocchi una misura su cui Google dichiara di basarsi.
