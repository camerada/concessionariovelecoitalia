# -*- coding: utf-8 -*-
"""Le occasioni: le ricerche che la gente fa e che il sito non intercetta.

Legge Search Console (query x pagina, ultimi 28 giorni) e le mette in gruppi, con un punteggio.
Non propone niente e non scrive niente: prepara il materiale per `proposte.py`.

Il gruppo che conta di piu' e' `non-nominata`: la pagina compare per quella ricerca ma non usa
mai le parole con cui viene cercata. Sono le occasioni dove basta una frase.

Uso:  python3 -I agente-indicizzazione/occasioni.py        (stampa le prime 20)
"""
import datetime, json, os, re, sys, unicodedata, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comune as C

AMBITO = "https://www.googleapis.com/auth/webmasters"
BASE = ("https://searchconsole.googleapis.com/webmasters/v3/sites/%s"
        % urllib.parse.quote(C.GSC, safe=""))

# --- le due leve del punteggio, in chiaro perche' si possano cambiare -------------------
GIORNI = 28             # la finestra del progetto
RITARDO = 3             # Search Console e' in ritardo di 2-3 giorni
SOGLIA = 3              # impressioni minime: i numeri del sito sono piccoli
PESO_POSIZIONE = [(10, 1.0), (20, 0.7), (50, 0.3)]   # oltre: 0.1
PESO_NOMINA = 1.5       # quanto vale una parola che la pagina non nomina mai

# pagine che non si toccano mai: le decide una persona
ESCLUSE = ("/condizioni-vendita/", "/privacy-policy/", "/cookie-policy/")

# Le ricerche congrue: quelle che nominano qualcosa di nostro. Una ricerca generica come
# «scooter elettrico» secco porta chi cerca un due ruote, non chi cerca uno scooter per la
# mobilita': deciso il 29/10/2026 e confermato da Maurizio l'1/12/2026 («tutte le ricerche che
# non sono congrue vanno eliminate»). Qui dentro stanno la marca e i modelli, la persona a cui
# serve il mezzo, e le categorie che un due ruote non e' mai. Si confronta sul testo
# normalizzato (minuscolo, senza accenti), quindi «mobilita» prende anche «mobilità».
CONGRUE = (
    # marca e modelli
    "veleco", "easyscooter", "easy scooter", "faster", "sharpy", "zt15", "zt 15", "turris",
    "gravis", "advena", "sparky", "sagitta", "cristal", "draco", "rhino",
    # a chi serve
    "anzian", "disabil", "handicap", "invalid", "carrozzin", "ausil", "deambul", "terza eta",
    "over 65", "mobilita ridotta", "ridotta mobilita", "asl", "agevolaz", "legge 104",
    "iva 4", "iva agevolata", "non deambulanti",
    # categorie che un due ruote non e'
    "mobility", "mobilita", "quadricic", "3 ruote", "4 ruote", "tre ruote", "quattro ruote",
    # queste due sono una scelta nostra: ci abbiamo scritto un articolo apposta
    "copert", "con tetto",
)

# Il file delle eccezioni scritte a mano: una riga per voce, `#` per i commenti.
# Una riga normale e' una ricerca (o un pezzo di ricerca) da non lavorare mai, anche se la
# regola la direbbe congrua. Una riga che comincia con `+` fa il contrario: la rende congrua
# anche se la regola la scarterebbe.
ECCEZIONI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ricerche-escluse.txt")

# parole che non dicono niente su cosa cerca la gente
FERMA = {
    "di", "del", "della", "dello", "dei", "degli", "delle", "a", "al", "allo", "alla", "ai",
    "agli", "alle", "da", "dal", "dalla", "in", "nel", "nella", "con", "su", "sul", "sulla",
    "per", "tra", "fra", "il", "lo", "la", "i", "gli", "le", "un", "uno", "una", "e", "o", "ma",
    "se", "che", "chi", "cui", "non", "si", "ci", "mi", "ti", "piu", "meno", "come", "quanto",
    "quanta", "quanti", "quante", "quando", "dove", "perche", "quale", "quali", "cosa", "cos",
    "puo", "può", "posso", "devo", "deve", "sono", "essere", "fare", "fa", "ha", "ho", "the",
    "of", "for", "and", "is", "to", "my",
}

# le domande cominciano cosi', o portano un punto di domanda
DOMANDA = ("come ", "quanto ", "quanta ", "quanti ", "quante ", "quando ", "dove ", "perche",
           "perché", "quale ", "quali ", "cosa ", "si puo", "si può", "posso ", "serve ",
           "bisogna ", "how ", "what ", "where ")


# ---------------------------------------------------------------- parole
def normalizza(parola):
    """Forma di confronto: minuscole, accenti via, plurali e generi ricondotti a una forma.

    Serve a non proporre di aggiungere un plurale: nei dati veri «mobility scooters» e
    «mobility scooter» sono la stessa ricerca, e «elettrica» e «elettrico» la stessa parola.
    E' un'approssimazione per togliere rumore, non una analisi grammaticale.
    """
    p = unicodedata.normalize("NFKD", parola.lower())
    p = "".join(c for c in p if not unicodedata.combining(c))
    p = re.sub(r"[^a-z]", "", p)
    # plurale inglese: scooters -> scooter
    if len(p) > 3 and p.endswith("s"):
        p = p[:-1]
    # genere e numero italiani: elettrico/elettrica/elettrici -> elettric, negozio/negozi -> negoz
    while len(p) > 3 and p[-1] in "aeio":
        p = p[:-1]
    # l'h di comodo dei plurali italiani: elettriche -> elettrich -> elettric
    if len(p) > 3 and p.endswith("h"):
        p = p[:-1]
    return p


def piana(frase):
    """La frase in forma di confronto: minuscola, senza accenti, senza punteggiatura.

    Tiene gli spazi e le cifre, perche' «3 ruote» e «mobilita ridotta» sono due parole.
    """
    t = unicodedata.normalize("NFKD", (frase or "").lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]+", " ", t)).strip()


def leggi_eccezioni(percorso=None):
    """Le due liste scritte a mano: (mai, sempre). Se il file non c'e', due liste vuote."""
    mai, sempre = [], []
    try:
        with open(percorso or ECCEZIONI, encoding="utf-8") as f:
            righe = f.read().splitlines()
    except OSError:
        return mai, sempre
    for riga in righe:
        riga = riga.split("#", 1)[0].strip()
        if not riga:
            continue
        if riga.startswith("+"):
            voce = piana(riga[1:])
            if voce:
                sempre.append(voce)
        else:
            voce = piana(riga)
            if voce:
                mai.append(voce)
    return mai, sempre


def congrua(query, eccezioni=None):
    """Se questa ricerca ci riguarda.

    L'ordine conta: le eccezioni scritte a mano passano davanti alla regola, e un «mai»
    passa davanti a un «sempre». Chi scrive il file ha sempre l'ultima parola.
    """
    q = piana(query)
    if not q:
        return False
    mai, sempre = eccezioni if eccezioni is not None else leggi_eccezioni()
    if any(v in q for v in mai):
        return False
    if any(v in q for v in sempre):
        return True
    return any(v in q for v in CONGRUE)


def coppie(frase):
    """Coppie (parola come l'ha scritta la gente, forma di confronto).

    Si tengono tutte e due: il confronto va fatto sulla forma normalizzata, ma a Maurizio e
    nella proposta va mostrata la parola vera, non il suo moncone.
    """
    fuori, viste = [], set()
    for grezza in re.findall(r"[0-9a-zA-Zàèéìòùá-ÿ]+", frase.lower()):
        if grezza in FERMA:
            continue
        n = normalizza(grezza)
        if len(n) < 3 or n in viste:
            continue
        viste.add(n)
        fuori.append((grezza, n))
    return fuori


def parole(frase):
    """Le forme di confronto delle parole utili della frase."""
    return [n for _, n in coppie(frase)]


# ---------------------------------------------------------------- testo delle pagine
def pulisci(html):
    """Il testo che un lettore vede, normalizzato per il confronto.

    Dentro ci sono anche il titolo, la meta description e gli alt delle immagini: sono parole
    scritte per chi legge e per Google, quindi nominano. Fuori restano script, stili e i dati
    strutturati, che nessuno legge.
    """
    pezzi = []
    for m in re.finditer(r'<meta[^>]+name=["\']description["\'][^>]*>', html, re.I):
        c = re.search(r'content=["\']([^"\']*)["\']', m.group(0), re.I)
        if c:
            pezzi.append(c.group(1))
    for m in re.finditer(r'<img[^>]*>', html, re.I):
        c = re.search(r'alt=["\']([^"\']*)["\']', m.group(0), re.I)
        if c:
            pezzi.append(c.group(1))
    corpo = re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->", " ", html, flags=re.S | re.I)
    corpo = re.sub(r"<[^>]+>", " ", corpo)
    pezzi.append(corpo)
    return " ".join(normalizza(p) for p in re.findall(r"[0-9a-zA-Zàèéìòùá-ÿ]+", " ".join(pezzi)))


def testo_pagina(url, radice):
    """Il testo della pagina locale che risponde a quell'indirizzo, o None se non c'e'."""
    percorso = urllib.parse.urlparse(url).path.strip("/")
    cartella = os.path.realpath(os.path.join(radice, percorso)) if percorso else os.path.realpath(radice)
    if not cartella.startswith(os.path.realpath(radice)):
        return None                                    # un indirizzo che prova a uscire: si ignora
    for candidato in (os.path.join(cartella, "index.html"), cartella):
        if os.path.isfile(candidato):
            with open(candidato, encoding="utf-8", errors="replace") as f:
                return pulisci(f.read())
    return None


def non_nominate(query, testo):
    """Le parole della query che la pagina non nomina mai.

    Il confronto e' sulla forma normalizzata (cosi' «rivenditori» trova «rivenditore»), ma
    quello che torna e' la parola come l'ha cercata la gente.
    """
    presenti = set(testo.split())
    return [grezza for grezza, n in coppie(query) if n not in presenti]


# ---------------------------------------------------------------- Search Console
def finestra(oggi=None):
    fine = (datetime.date.fromisoformat(oggi) if oggi else datetime.date.today()) \
        - datetime.timedelta(days=RITARDO)
    return (fine - datetime.timedelta(days=GIORNI - 1)).isoformat(), fine.isoformat()


def raccogli(tok, oggi=None):
    """Le righe query x pagina della finestra. Torna (righe, note): righe vuote con una nota
    significa «non ho potuto leggere», che non e' la stessa cosa di «non c'e' niente»."""
    inizio, fine = finestra(oggi)
    d, err = C.gsc(tok, BASE + "/searchAnalytics/query",
                   {"startDate": inizio, "endDate": fine,
                    "dimensions": ["query", "page"], "rowLimit": 25000})
    if err:
        return [], ["Search Console non ha risposto: %s" % err]
    return d.get("rows", []), []


# ---------------------------------------------------------------- occasioni
def peso_posizione(posizione):
    for limite, peso in PESO_POSIZIONE:
        if posizione <= limite:
            return peso
    return 0.1


def gruppi(query, posizione, mancanti, coperta):
    g = []
    if 5 <= posizione <= 20:
        g.append("quasi-prima-pagina")
    q = query.lower()
    if q.endswith("?") or any(q.startswith(p) for p in DOMANDA):
        g.append("domanda")
    if mancanti:
        g.append("non-nominata")
    if not coperta:
        g.append("scoperta")
    return g


def occasioni(righe, radice, pagine_sitemap=None, eccezioni=None):
    """Le occasioni ordinate per punteggio. `righe` sono quelle di Search Console.

    `eccezioni` e' la coppia (mai, sempre): se non la si passa, si legge il file scritto a mano.
    """
    cache, fuori = {}, []
    if eccezioni is None:
        eccezioni = leggi_eccezioni()
    for r in righe:
        chiavi = r.get("keys") or []
        if len(chiavi) < 2:
            continue
        query, pagina = chiavi[0], chiavi[1]
        impressioni = r.get("impressions", 0)
        if impressioni < SOGLIA:
            continue
        percorso = urllib.parse.urlparse(pagina).path or "/"
        if percorso in ESCLUSE:
            continue
        if not congrua(query, eccezioni):
            continue                                   # ricerca che non ci riguarda
        if pagina not in cache:
            cache[pagina] = testo_pagina(pagina, radice)
        testo = cache[pagina]
        if testo is None:
            continue                                   # pagina che in locale non c'e': si salta
        if not parole(query):
            continue                                   # query di sole parole vuote
        posizione = round(r.get("position", 0) or 0, 1)
        mancanti = non_nominate(query, testo)
        coperta = (pagine_sitemap is None) or (pagina in pagine_sitemap)
        punteggio = impressioni * peso_posizione(posizione) * (PESO_NOMINA if mancanti else 1.0)
        fuori.append({
            "query": query, "pagina": pagina, "impressioni": impressioni,
            "clic": r.get("clicks", 0), "posizione": posizione,
            "gruppo": gruppi(query, posizione, mancanti, coperta),
            "mancanti": mancanti, "punteggio": round(punteggio, 1),
        })
    return sorted(fuori, key=lambda o: (-o["punteggio"], o["query"]))


def main():
    radice = os.path.join(os.path.dirname(QUI_SU), "public_html")
    try:
        tok = C.token(AMBITO)
    except Exception as e:
        print("Non riesco a leggere Search Console: %s" % e)
        return 1
    righe, note = raccogli(tok)
    for n in note:
        print("nota:", n)
    o = occasioni(righe, radice)
    print("%d occasioni da %d righe." % (len(o), len(righe)))
    for v in o[:20]:
        print("  %7.1f  %4d imp  pos %5.1f  %-40s %-38s %s"
              % (v["punteggio"], v["impressioni"], v["posizione"], v["query"][:40],
                 urllib.parse.urlparse(v["pagina"]).path[:38], ",".join(v["mancanti"]) or "-"))
    return 0


QUI_SU = os.path.dirname(os.path.abspath(__file__))

if __name__ == "__main__":
    sys.exit(main())
