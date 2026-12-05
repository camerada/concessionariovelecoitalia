# Agenti SEO open source: cosa copiare per il sito del concessionario

**Ricerca dell'1/12/2026.** Copia nel repo del documento Claude
(https://claude.ai/artifact/4xb4pwK12jtoiftV9aggNs), portata qui il 5/12/2026 perché era
l'unico materiale del progetto chat senza gemello nel repo. È la ricerca che sta dietro a
`2026-12-01-agente-propone-design.md`: quella è la decisione, questa sono le prove.

Stelle lette sulla pagina GitHub l'1/12/2026; commit e autori contati clonando i repository.
L'elenco di chi ha messo le stelle non era accessibile, quindi non si può dimostrare che siano
gonfiate: sono confrontate con l'attività reale.

## Sintesi

Il progetto più vicino al nostro è **seo-autopilot** (l'originale è di bishal-paul-git, Grovlix
ne è un fork): ha già i ritmi giornaliero, settimanale e mensile, IndexNow, la lista di
indicizzazione da fare a mano e un controllo sui fatti. Il metodo da copiare viene soprattutto
da lì, più due idee da iannuttall/seo e da claude-seo.

**Nessun progetto automatizza l'indicizzazione su Google**: tutti preparano la lista e lasciano
il clic a una persona. Il nostro controllo sulle cifre (solo valori del registro, nessuna
modifica) è più severo di tutti quelli letti: lì non c'è niente da imparare, semmai da
rinforzare.

Da scartare: tutto ciò che passa per server MCP gestiti da terzi, che legge istruzioni scaricate
al momento dell'esecuzione, o che spinge a pubblicare molto (12 articoli al mese su un sito di
20 pagine è un rischio, non un obiettivo).

## I progetti

| Progetto | Licenza | Ultimo commit | Stelle | Attività reale | Cosa fa e con cosa |
|---|---|---|---|---|---|
| [Grovlix/seo-autopilot](https://github.com/Grovlix/seo-autopilot) | MIT | 1/12/2026 | 0 (fork); originale [bishal-paul-git](https://github.com/bishal-paul-git/seo-autopilot): 2 | 214 commit, 6 autori, 84 commit firmati «Claude» | CLI Node + GitHub Actions; Search Console via API, IndexNow, Claude Code per le bozze, server MCP locale. 38 agenti in Markdown |
| [himanshu-nocodeassistant/seo-agent-orchestrator](https://github.com/himanshu-nocodeassistant/seo-agent-orchestrator) | MIT | 15/9/2026, fermo | 0 | 97 commit, 1 autore | Python + Claude Agent SDK; Search Console, DataForSEO, scrittura su Webflow; bacheca Kanban con approvazioni |
| [mprietob/Seo-agent-starter](https://github.com/mprietob/Seo-agent-starter) | AGPL-3.0 | 28/11/2026 | non letta (pagina bloccata) | 5 commit, 2 autori | Facciata TypeScript sopra DispatchSEO; quasi tutto documentazione e decisioni, poche integrazioni reali |
| [iannuttall/seo](https://github.com/iannuttall/seo) | Apache-2.0 | 1/12/2026 | 586 | 1.245 commit, 1 autore principale | CLI + server MCP (ospitato su seoskill.dev o locale); Search Console, Bing, crawl, DataForSEO/Ahrefs opzionali |
| [muhmdusman/seo-agent](https://github.com/muhmdusman/seo-agent) | MIT | 30/11/2026 | 2 | 128 commit, 4 autori; progetto da hackathon | Dashboard FastAPI + Strands su AWS; Search Console, PageSpeed, email settimanale; modello Groq/Bedrock |
| [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | MIT | 1/12/2026 | 30.700 | 772 commit, 60 autori, 320 commit a novembre | Plugin Claude Code: 20 agenti, script Python, hook di sicurezza; Search Console, IndexNow, estensioni a pagamento |
| [Illyism/seo-skills](https://github.com/Illyism/seo-skills) | MIT | 1/12/2026 | 2.100 | 29 commit, 3 autori | 30 file SKILL.md; rimanda ai servizi dell'autore (LinkDR, AI SEO Tracker) per Search Console e link |
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | MIT | 26/11/2026 | 60.200 | 1.683 commit, 97 autori | Skill di marketing generiche (SEO è una parte); nessuna integrazione propria |
| [NeoZi12/dispatchseo](https://github.com/NeoZi12/dispatchseo) | AGPL-3.0 | 1/12/2026 | ~21 (AlternativeTo, non riverificato) | 978 commit, 4 autori | Docker + Supabase + MCP; Claude Code headless costruisce pull request ogni mattina |
| [Palicz91/seo-pilot](https://github.com/Palicz91/seo-pilot) | MIT | 29/9/2026 | non letta | 5 commit, 1 autore | Python, Search Console con account di servizio; misura l'effetto delle modifiche dopo 14 giorni |

Dove le cifre stonano: Illyism ha 2.100 stelle con 29 commit e 3 autori, un rapporto anomalo;
claude-seo e marketingskills hanno stelle alte ma anche attività e contributori coerenti. Le
stelle qui misurano il pubblico dell'autore più che la qualità: il progetto più utile per noi
(seo-autopilot) ne ha 2.

## I quattro punti: come li risolvono

**(a) Approvazione umana.** Lo schema più solido è in seo-autopilot: la proposta nasce come
issue con le prove (dati di Search Console), l'etichetta `approved` fa partire la bozza, la
bozza diventa una pull request, il merge mette la pagina in coda e uno scheduler la pubblica a
ritmo fisso (3 al giorno). Due dettagli valgono per noi:

- **L'approvazione scade se il contenuto cambia.** Un'etichetta messa prima dell'ultimo commit
  non conta: va rimessa. Equivale a legare il pulsante dell'email all'impronta (hash) del testo
  proposto.
- **Prima di applicare, si ricontrolla lo stato attuale.** seo-agent-orchestrator confronta la
  pagina viva con quella su cui era stata fatta la proposta; se nel frattempo è cambiata, la
  proposta torna in revisione.

In più, seo-autopilot ha una regola fissa: le pagine non possono perdere più del 15% delle
parole, un titolo, un link interno, un'immagine o i dati strutturati senza un'approvazione
esplicita, e la soglia si legge dalla configurazione della versione **pubblicata**, non da
quella proposta.

**(b) Indicizzazione Google non automatizzabile.** Tutti concordano con
[Google](https://developers.google.com/search/apis/indexing-api/v3/using-api?hl=it): l'Indexing
API vale solo per offerte di lavoro e dirette video. Le soluzioni: seo-autopilot prepara una
lista settimanale di massimo 10 URL ordinate per priorità (prima «sconosciuta a Google», poi
«rilevata», poi «scansionata ma non indicizzata»); redirect e duplicati sono esclusi perché
vanno corretti, non segnalati. DispatchSEO fa quello che facciamo noi: un agente nel browser
clicca «Richiedi indicizzazione», poi chiude il giro verificando lo stato reale con la URL
Inspection API (sola lettura). iannuttall/seo classifica ogni motivo di Google in «da
correggere / da controllare / atteso / indicizzata» e ricorda che i 404 sono normali. Due
progetti dichiarano di «richiedere l'indicizzazione» (muhmdusman/seo-agent nel README;
iannuttall tramite il servizio a pagamento Index My Site): nel codice di seo-agent non si trova
nessuna chiamata che lo faccia.

**(c) Fatti falsi.** Tre approcci, dal più debole al più forte:

1. Regole nel prompt («non inventare prezzi»): Illyism, marketingskills, DispatchSEO. Utile, non
   verificabile.
2. Estrattore di affermazioni + secondo agente revisore: claude-seo (`content_verify.py`) e
   seo-autopilot (`facts.mjs` + agente fact-checker). Cercano solo percentuali, prezzi, «500+»,
   «3x», premi: **non vedono «25 km» o «40 kg»**, cioè proprio le nostre cifre.
3. Fonte unica dei fatti: seo-autopilot (`verified-facts.json`, con stato «confermato dal
   titolare» o «da verificare») e Illyism proof-kb (un file per fatto, con data e fonte, più un
   indice pagina→fatti per aggiornare tutte le pagine quando un dato cambia).

Il nostro registro congelato con blocco su qualsiasi cifra è già al livello 3, ed è più severo.
Quello che manca, e che loro hanno: lo stato «da confermare», l'indice inverso pagina→fatti, e
un blocco deterministico prima della scrittura (vedi sotto).

**(d) Coda lunga.** Il metodo comune parte da Search Console, non da strumenti esterni.
seo-autopilot divide le query degli ultimi 28 giorni in quattro gruppi: quasi-prima-pagina
(posizione 5–20), domande, in crescita (+50%), scoperte (nessuna pagina le copre); il punteggio
è impressioni × opportunità, e le idee generate dall'IA sono marcate «non verificate».
iannuttall/seo aggiunge «query per cui la pagina compare ma che non nomina mai»: è esattamente
la fonte dei paragrafi nuovi. Tre regole utili: una sola parola chiave principale per pagina,
con un registro per evitare che due pagine si contendano la stessa ricerca (orchestrator);
coprire un gruppo di query con una sezione, mai una pagina per query (iannuttall); prima di
scrivere, leggere i primi 5 risultati e scrivere solo se si ha qualcosa che loro non hanno
(Illyism, DispatchSEO). Con 20–40 clic a settimana i numeri sono piccoli: le soglie di
seo-autopilot (3 impressioni) sono tarate per siti come il nostro.

## Progetto per progetto: copiare o no

| Progetto | Da copiare | Da non copiare, e perché |
|---|---|---|
| seo-autopilot | 1. Controllo di non-perdita: blocca se una modifica toglie più del 15% del testo, un titolo, un link, un'immagine, i dati strutturati, o aggiunge un noindex. 2. Osservazione per 28 giorni dopo ogni modifica, con ritorno automatico alla versione precedente **proposto** (non applicato) se la pagina perde clic più del resto del sito. 3. Interruttore unico di pausa e limite di ritmo (pagine al giorno e alla settimana). | Il pilota automatico che unisce da solo le modifiche «di routine»: con 20 pagine ogni modifica pesa. Le integrazioni a pagamento sono state provate solo con risposte registrate, lo dichiarano loro. |
| iannuttall/seo | 1. Registro delle proposte con stato (avviata, fatta, scartata con motivo): una scartata non torna più. 2. Una pagina modificata non si giudica e non si ritocca prima di 28 giorni. 3. Un aggiornamento di Google si riporta come coincidenza temporale, mai come causa. | Il server MCP ospitato: i dati di Search Console passerebbero da un terzo. Il servizio a pagamento che «manda a Google» le pagine. |
| claude-seo | 1. Hook `PreToolUse` di Claude Code: uno script che gira prima di ogni scrittura e la blocca in modo deterministico. È il posto giusto per il nostro controllo sulle cifre. 2. Fotografia di riferimento di titolo, meta, canonical, intestazioni e schema per ogni pagina, confrontata a ogni giro («drift»). 3. Le parole chiave senza dati di volume sono marcate «non misurate», mai con numeri stimati. | L'installazione intera (600 file, estensioni a pagamento) e i suggerimenti automatici di Google inviati a terzi. |
| seo-agent-orchestrator | 1. Prima di applicare una proposta approvata, confronto con la pagina attuale. 2. Ogni ritmo ha un tetto di turni, costo e tempo. 3. Una scrittura incerta non si ripete in automatico: va in revisione. | Webflow, Kanban, database: inutili per un sito statico. Progetto fermo da settembre. |
| muhmdusman/seo-agent | 1. Ogni compito porta una condizione verificabile («il titolo deve essere X») che il codice controlla sulla pagina viva: il modello non può dichiarare chiuso un lavoro. 2. Confronto prima/dopo su 7 giorni completi, escluso il giorno della modifica e gli ultimi 3 (dati di Search Console in ritardo). | L'architettura AWS e il README che promette azioni di indicizzazione non presenti nel codice. |
| Illyism/seo-skills | 1. Un file per ogni fatto, con data, fonte e argomenti, più un indice pagina→fatti: quando cambia un prezzo si aggiornano tutte le pagine che lo citano. 2. «Se la stessa correzione fallisce due volte, fermati e segnala.» | I volumi (12 articoli e 12 correzioni a settimana) e le skill che scaricano istruzioni da siti esterni a ogni esecuzione: possono cambiare senza che tu lo sappia. |
| marketingskills | 1. Un documento di contesto unico (prodotto, clienti, parole che usano i clienti) con numero di versione e registro delle modifiche, letto da tutti i ritmi. 2. Casi di prova per ogni skill: domanda di esempio + cosa deve contenere la risposta. | Le liste di modificatori per fase d'acquisto sono pensate per software B2B, non per anziani e figli che cercano uno scooter. |
| DispatchSEO | 1. Controllo di «somiglianza»: una bozza troppo simile a pagine già pubblicate viene respinta. 2. Ogni pagina nuova deve contenere almeno un'informazione che nessun concorrente ha. | Le istruzioni servite dal server al momento (`get_instructions`) e la licenza AGPL. |
| mprietob, seo-pilot | Niente di nuovo rispetto ai precedenti. | mprietob è quasi solo documentazione; seo-pilot ha 5 commit. |

## Cosa prendere, in ordine

1. **Spostare il controllo sui fatti in un hook `PreToolUse`** (da claude-seo). Oggi è un
   controllo; con l'hook diventa una barriera che il modello non può aggirare, perché gira
   prima di ogni scrittura.
2. **Controllo di non-perdita prima di ogni modifica mensile** (seo-autopilot): parole, titoli,
   link, immagini, schema, noindex, canonical.
3. **Osservazione di 28 giorni e niente ritocchi nel frattempo** (seo-autopilot, iannuttall),
   con proposta di ritorno alla versione precedente nell'email, mai applicata da sola.
4. **Approvazione legata all'impronta del testo** e ricontrollo della pagina viva prima di
   applicare (seo-autopilot, orchestrator).
5. **Registro delle proposte con lo stato «scartata + motivo»** (iannuttall): il ritmo
   settimanale non riproporrà quello che è già stato rifiutato.
6. **Coda lunga dai quattro gruppi di Search Console** (quasi-prima-pagina, domande, in
   crescita, scoperte), una parola chiave principale per pagina, una sezione per gruppo di
   query (seo-autopilot, orchestrator, iannuttall).
7. **Chiusura verificata**: ogni proposta porta una condizione controllabile dal codice sulla
   pagina viva; per l'indicizzazione, verifica con la URL Inspection API dopo la richiesta
   manuale (seo-agent, DispatchSEO).
8. **Fatti come file singoli con indice pagina→fatti e stato «da confermare»** (Illyism,
   seo-autopilot).

## Criticità a medio e lungo termine

- **Fatti senza cifre.** Il controllo blocca i numeri, ma su un sito per anziani le affermazioni
  più rischiose spesso non ne hanno: «non serve la patente», «rimborsabile», «IVA agevolata»,
  «omologato». seo-autopilot tratta salute, fisco e legge come categoria che richiede sempre una
  persona. Domanda aperta: il nostro registro copre anche queste frasi?
- **Cifre travestite.** Numeri scritti in lettere («venticinque chilometri»), intervalli,
  conversioni di unità, cifre dentro il JSON-LD o negli attributi alt. Vale la pena provare il
  controllo su questi casi.
- **Chrome pilotato via AppleScript.** È l'unico punto del sistema che non passa da
  un'interfaccia ufficiale: un cambio della pagina di Search Console o una verifica anti-robot
  lo interrompe senza avviso. DispatchSEO fa lo stesso ma chiude il giro verificando lo stato
  con l'API; seo-autopilot lascia il clic alla persona, circa 10 al giorno.
- **Pochi dati.** Con 20–40 clic a settimana, una pagina può perdere metà dei clic per caso. Le
  soglie di ritorno alla versione precedente vanno tarate sul sito (seo-autopilot chiede almeno
  100 impressioni e 10 clic persi prima di agire).
- **Dipendenze.** Le idee sopra sono tutte riproducibili in poche righe nostre. Nessuna richiede
  di installare questi progetti: due di loro sono AGPL e altri dipendono da server o istruzioni
  dei rispettivi autori.

## Fonti

README e file letti nei repository clonati l'1/12/2026 (link nella tabella). Pagina Google sulla
[Indexing API](https://developers.google.com/search/apis/indexing-api/v3/using-api?hl=it).
[DispatchSEO su AlternativeTo](https://alternativeto.net/software/dispatchseo/about/) per le
stelle. Non letta: la pagina GitHub di mprietob/Seo-agent-starter (limite di richieste).
