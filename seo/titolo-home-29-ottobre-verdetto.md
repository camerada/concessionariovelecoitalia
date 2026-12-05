# Il titolo della home del 29/10: perché il test non si può vincere

Misurato il 5/12/2026 con Search Console (account di servizio `claude-veleco@veleco-italia`),
due periodi di 35 giorni: **prima** 24/9–28/10, **dopo** 29/10–2/12. Il titolo è cambiato il
29/10 in «Veleco Italia | Concessionario ufficiale, Faster 4 ruote».

## I numeri

| | clic | impressioni | CTR | posizione |
|---|---|---|---|---|
| Home, prima | 46 | 2.275 | 2,02% | 6,3 |
| Home, dopo | 26 | 1.769 | **1,47%** | 5,9 |
| Resto del sito, prima | 66 | 1.636 | 4,03% | 12,7 |
| Resto del sito, dopo | 99 | 5.761 | **1,72%** | 12,7 |

## Perché non dice niente

**Il calo della home non è distinguibile dal rumore.** z = −1,32: c'è il **19%** di probabilità
di vedere uno scarto così per puro caso. Con queste quantità servirebbe uno scarto di almeno
**1,17 punti** di CTR per essere sicuri; lo scarto osservato è 0,55.

**E il controllo smonta l'ipotesi.** Nello stesso periodo il resto del sito, dove nessun titolo
era stato toccato, ha perso **2,32 punti** di CTR, un calo quattro volte più grande e questo sì
significativo (z = −5,6). Il motivo è nei numeri accanto: le sue impressioni sono passate da
1.636 a 5.761, **+252%**, guadagnate su ricerche dove siamo in posizione 12,7 o oltre, dove
quasi nessuno clicca. Più visibilità lontano dalla cima **abbassa** il CTR medio: non è un
peggioramento, è una diluizione.

Letto bene, il quadro del sito è in crescita: **clic totali da 112 a 125** (+12%), impressioni
da 3.911 a 7.530 (+93%). Le impressioni della home calano −22% mentre quelle delle pagine
interne quasi quadruplicano: Google ha spostato le ricerche dalla home alle pagine interne
(già visto: la pagina Lazio per «scooter faster», la Piemonte per «negozio scooter per
anziani»). Quel travaso non ha niente a che fare con il titolo.

## La conseguenza, che vale più del verdetto

Per rilevare **mezzo punto** di CTR sulla home (da 2,0% a 2,5%) servirebbero circa **12.300
impressioni per periodo**: ai ritmi attuali, 50 impressioni al giorno, sono **otto mesi**. Due
volte otto mesi per confrontare due titoli.

Quindi la regola «un test alla volta, aspettiamo di valutare il titolo precedente» **va
abbandonata per i titoli**: non costa prudenza, costa un anno per decidere una riga di testo, e
la misura non arriverebbe comunque. I titoli si decidono per **pertinenza** — cosa cerca la
gente, con quali parole, e cosa scrivono i concorrenti — non per esperimento.

Resta misurabile quello che si muove di più del rumore: **clic e impressioni per pagina**, e la
comparsa di una pagina su una famiglia di ricerche dove prima non c'era. Su quelle grandezze il
sito dà segnali veri già a quattro settimane.

## Cosa non è stato fatto, e perché

Non è stato rimesso il titolo precedente: non c'è nessuna prova che quello nuovo abbia fatto
danno, e cambiarlo di nuovo aggiungerebbe solo un'altra variabile a un confronto già inquinato.
Lo strumento della misura è in `/tmp` e non nel repo: è una query di dieci righe su
`report/strumenti/dati-google.py`, si rifà quando serve.
