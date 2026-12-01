# -*- coding: utf-8 -*-
"""Registro dei fatti: il freno di sicurezza dell'agente che modifica il sito.

Regola unica: togliere e mettere informazioni e' libero, cambiare il valore di un dato no.
Il registro (`seo/fatti.json`) elenca ogni dato commerciale che il sito puo' dire, nella forma
esatta in cui compare sulle pagine. Prima di scrivere una riga, l'agente passa il testo da qui:

- `controlla` / `controlla_modifica` bloccano un valore che non risulta dal registro e
  un valore giusto scritto in una forma diversa (`2200 €` al posto di `2.200 €`);
- `serve_approvazione` guarda invece cosa si tocca (pagine legali, dati strutturati,
  pagine nuove, campi omessi di proposito), prima ancora dei valori.

Un numero e' un dato solo se porta una unita' della whitelist del registro (`€`, `kg`, `%`...),
in simboli o scritta a parole ("45 chilometri", "circa 8 ore"): "3 ruote", "10 domande", il CAP e il
telefono non fermano niente.
Un dato che appartiene a un altro modello o a un esempio porta nel registro il campo `contesto`
e vale solo accanto alle parole che lo identificano: "40-60 km" e' l'autonomia del Cristal e dello
ZT63 e si ferma se la riga parla del Faster, che fa 45-60 km.
Solo libreria standard.
"""
import decimal, difflib, json, os, re

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.dirname(QUI)
REGISTRO = os.path.join(RADICE, "seo", "fatti.json")
SITEMAP = os.path.join(RADICE, "public_html", "sitemap.xml")
SITO = "https://concessionariovelecoitalia.it"

# stesse liste di "unita" e "unita_prosa" in seo/fatti.json (una prova le tiene allineate).
# Ci sono anche le unita' scritte a parole ("45 chilometri", "circa 8 ore", "2 chili"): il sito le usa,
# e senza di loro l'agente poteva scrivere "400 chilometri" o "45 chilometri orari" senza fermarsi.
UNITA = ["€", "euro", "EUR", "$", "%", "percento", "per cento",
         "kg", "chilo", "chili", "chilogrammo", "chilogrammi", "quintale", "quintali",
         "km/h", "chilometri orari", "chilometro orario", "km", "chilometro", "chilometri",
         "W", "watt", "V", "volt", "Ah", "h", "ora", "ore", "°", "grado", "gradi",
         "anni", "mesi", "giorni"]
# Le forme che sono la stessa unita' scritta in un altro modo: cosi' "45 chilometri" e "45 km" sono lo
# stesso dato e il motivo dice «sul sito si scrive 45 km» invece di «valore che non risulta dal registro».
# `quintale`/`quintali` NON stanno qui di proposito: 2 quintali sono 200 kg, non 2, e una equivalenza
# sbagliata sarebbe peggio del vincolo. Restano unita' a se', che nessun valore del registro accetta,
# quindi un numero in quintali si ferma sempre.
SINONIMI = {"€": "EUR", "EURO": "EUR", "EUR": "EUR",
            "PERCENTO": "%", "PER CENTO": "%",
            "CHILO": "KG", "CHILI": "KG", "CHILOGRAMMO": "KG", "CHILOGRAMMI": "KG",
            "CHILOMETRO": "KM", "CHILOMETRI": "KM",
            "CHILOMETRO ORARIO": "KM/H", "CHILOMETRI ORARI": "KM/H",
            "WATT": "W", "VOLT": "V", "ORA": "H", "ORE": "H", "GRADO": "°", "GRADI": "°"}
# unita' che compaiono anche in prosa ("piu' di 70 anni"): hanno in piu' le forme d'eta'
# (ETA_PRIMA / ETA_DOPO), che lasciano passare l'eta' di una persona
UNITA_PROSA = ["anni", "mesi", "giorni"]


# ---------------------------------------------------------------- registro
def carica_registro(percorso=None):
    """Legge il registro. Senza percorso: `seo/fatti.json` accanto al repository."""
    with open(percorso or REGISTRO, encoding="utf-8") as f:
        return json.load(f)


def omissione(campo, registro):
    """La riga delle omissioni deliberate per quel campo, se c'e'."""
    for o in registro.get("omissioni", []):
        if o.get("campo") == campo:
            return o
    return None


# ---------------------------------------------------------------- estrazione
# Non sono testo da leggere: percorsi SVG, immagini incorporate, CSS. Un "100%" di
# `width:100%` non e' un dato commerciale e non deve fermare l'agente.
_NON_TESTO = [
    re.compile(r"data:[^\"')\s]+"),
    re.compile(r"""\s(?:d|points|viewBox)=("[^"]*"|'[^']*')"""),
    re.compile(r"""\sstyle=("[^"]*"|'[^']*')"""),
    re.compile(r"<style\b.*?</style>", re.S | re.I),
    re.compile(r"(?<![\w-])(?:min-|max-)?(?:width|height)\s*:[^;{}\"'<>]*"),
    re.compile(r"(?<![\w-])(?:margin|padding|top|left|right|bottom|inset|gap|flex|opacity|"
               r"line-height|font-size|border-radius|background|transform|object-position)"
               r"(?:-[a-z]+)?\s*:[^;{}\"'<>]*"),
    re.compile(r"(?<![\w-])(?:translate[XY]?|scale|calc|clamp|min|max|minmax|repeat|rgba?|hsla?|"
               r"linear-gradient|radial-gradient)\((?:[^()]|\((?:[^()]|\([^()]*\))*\))*\)"),
    re.compile(r"""(?:\.|\s)(?:width|height)\s*=\s*["'][^"']*["']"""),
    re.compile(r"\b\d+%\s*\{"),
]
# "1° gennaio" e' un numero ordinale, non un angolo
_ORDINALE = re.compile(r"(\d+)°(?=\s+(?:gennaio|febbraio|marzo|aprile|maggio|giugno|luglio|agosto|"
                       r"settembre|ottobre|novembre|dicembre)\b)", re.I)

# "2 200" (spazio come separatore delle migliaia) e un numero solo; "328 975 4412" no
_NUM = r"(?:\d{1,3}(?:[ \u00a0]\d{3})+(?!\d)|\d+)(?:[.,]\d+)*"
_TRATTO = r"[-–—]"


def _vuoto(m):
    """Spazi al posto del testo tolto, a pari lunghezza: non avvicina frammenti che erano lontani."""
    return re.sub(r"[^\n]", " ", m.group(0))


def _ripulisci(testo):
    for r in _NON_TESTO:
        testo = r.sub(_vuoto, testo)
    # gli ordinali ("1° gennaio") non sono angoli; "3° posto" invece si' e si blocca: l'agente
    # scrive di rado ordinali, e fermarsi a chiedere e' il verso giusto dell'errore
    return _ORDINALE.sub(_vuoto, testo)


def _regex_dati(unita):
    alt = "|".join(re.escape(u) for u in sorted(unita, key=len, reverse=True))
    return re.compile(
        r"(?<![\w.,])(?:"
        r"(?P<euro_prima>€)\s?(?P<num_prima>%s)"
        r"|(?P<num>%s(?:\s?%s\s?%s)?)\s?(?P<unita>%s)(?![\w/])"
        r")" % (_NUM, _NUM, _TRATTO, _NUM, alt), re.I)


def _numero(s):
    """'2.200' -> '2200', '129,11' -> '129.11', '2.200,00' -> '2200': solo il valore."""
    if re.fullmatch(r"\d{1,3}(?:\.\d{3})+(?:,\d+)?", s):
        s = s.replace(".", "")
    s = s.replace(",", ".")
    try:
        return format(decimal.Decimal(s).normalize(), "f")
    except decimal.InvalidOperation:  # "1.2.3 kg": non e' un numero, resta com'e' e non risultera' dal registro
        return s


def _sigla(unita):
    """L'unita' in forma normale: €, euro ed EUR sono la stessa cosa, "chilometri" e' km, maiuscole
    equiparate. Gli spazi interni si riducono a uno ("chilometri  orari")."""
    u = re.sub(r"\s+", " ", unita.strip()).upper()
    return SINONIMI.get(u, u)


def _normalizza(num, unita):
    """Serve a capire QUALE dato e': via separatori e spazi, euro = €, maiuscole equiparate."""
    num = re.sub(r"\s", "", num)
    return "-".join(_numero(p) for p in re.split(_TRATTO, num)) + _sigla(unita)


# Le unita' di prosa (anni, mesi, giorni) sono un dato da registrare: "reso entro 30 giorni" o
# "finanziamento a 24 mesi" sono promesse commerciali. Fanno eccezione solo queste forme, che
# parlano dell'eta' di una persona. E' QUESTO elenco a dover essere completo, non quello delle
# parole di contesto del registro: ogni forma che manca qui si ferma e chiede approvazione (verso
# giusto dell'errore), mentre ogni parola che mancasse la' lascerebbe passare un dato commerciale.
#
# Le forme valgono solo per `anni` e solo per numeri da ETA_MIN a ETA_MAX: questo sito scrive l'eta'
# dei suoi clienti, che sono anziani, e un "oltre 10 anni" o "piu' di 5 anni" non e' mai un'eta':
# e' quasi sempre una promessa su ricambi, durata o assistenza, cioe' proprio cio' che deve passare
# dall'approvazione. Per questo "oltre i" vuole la "i" e "mesi"/"giorni" non hanno eccezioni.
ETA_MIN, ETA_MAX = 50, 110
ETA_PRIMA = [  # testo subito prima del numero
    r"\bchi\s+ha\s+$", r"\b(?:più|piu'|piu)\s+di\s+$", r"\boltre\s+i\s+$",
    r"\bdopo\s+i\s+$", r"\bdai\s+$", r"\bover\s+$",
]
ETA_DOPO = [  # testo subito dopo "anni"
    r"^\s+(?:di\s+et[àa]|d'et[àa])\b",
]
# Parole del campo `contesto` del registro cercate in questa finestra di caratteri intorno al numero,
# senza spezzare su niente (ne' fine riga ne' punti): le tabelle e l'HTML a mano vanno su piu' righe.
# Il contesto vale per QUALUNQUE unita', non solo per quelle di prosa: "40-60 km" e' l'autonomia del
# Cristal e dello ZT63, non del Faster, e senza il vincolo l'agente potrebbe scriverla sul Faster.
FINESTRA_PRIMA, FINESTRA_DOPO = 200, 80


def _e_un_eta(testo, inizio, fine, sigla, num):
    if sigla != "ANNI" or not re.fullmatch(r"\d+", num) or not ETA_MIN <= int(num) <= ETA_MAX:
        return False
    prima = testo[max(0, inizio - 40):inizio].lower()
    dopo = testo[fine:fine + 40].lower()
    return (any(re.search(r, prima) for r in ETA_PRIMA)
            or any(re.search(r, dopo) for r in ETA_DOPO))


def _trova(testo, registro=None):
    """Come `dati_nel_testo`, ma con unita', id delle voci ammesse e posizione: (forma, normale, unita, ids, posizione).

    `ids` sono le voci del registro che possono accettare quel numero: una voce senza `contesto`
    e' sempre ammessa, una voce con `contesto` solo se una delle sue parole sta nella finestra
    intorno al numero. Vale per qualunque unita': cosi' "40-60 km" e' accettato accanto a «Cristal»
    o «ZT63» e rifiutato accanto al Faster, che fa 45-60 km.
    `ids` e' None solo senza registro; un insieme vuoto vuol dire che nessuna voce lo accetta.

    Le unita' di prosa hanno in piu' le forme d'eta' (`ETA_PRIMA`, `ETA_DOPO`): valgono solo quando
    nessuna voce accetta il numero, cioe' una parola di contesto nella finestra non lo salva.
    """
    unita = (registro or {}).get("unita") or UNITA
    prosa = {u.upper() for u in ((registro or {}).get("unita_prosa") or UNITA_PROSA)}
    pulito = _ripulisci(testo)
    trovati = []
    for m in _regex_dati(unita).finditer(pulito):
        if m.group("euro_prima"):
            u, num = "€", m.group("num_prima")
        else:
            u, num = m.group("unita"), m.group("num")
        sigla = _sigla(u)
        ids = None
        if registro is not None:
            finestra = pulito[max(0, m.start() - FINESTRA_PRIMA):m.end() + FINESTRA_DOPO].lower()
            ids = {d["id"] for d in registro.get("dati", [])
                   if d["normale"].endswith(sigla)
                   and (not d.get("contesto")
                        or any(w.lower() in finestra for w in d["contesto"]))}
        # senza una voce che lo accetta, un'unita' di prosa puo' ancora essere l'eta' di una persona;
        # altrimenti resta fuori registro, come "6 mesi" in "dopo 6 mesi d'uso", che e' registrato
        # con un altro significato (l'onere della prova)
        if sigla in prosa and not ids and _e_un_eta(pulito, m.start(), m.end(), sigla, num):
            continue
        trovati.append((m.group(0), _normalizza(num, u), sigla, ids, m.start()))
    return trovati


def dati_nel_testo(testo, registro=None):
    """Coppie (forma trovata, forma normalizzata) per ogni dato commerciale nel testo.

    Con il registro si applicano le sue unita' e le forme d'eta' delle unita' di prosa.
    """
    return [(f, n) for f, n, _, _, _ in _trova(testo, registro)]


# ---------------------------------------------------------------- controllo
def controlla(testo, registro):
    """(True, []) se ogni dato del testo sta nel registro nella forma prevista.

    Una voce con `contesto` conta solo se una delle sue parole e' nella finestra intorno al numero:
    il dato di un altro modello non passa dove il sito sta parlando del Faster.
    """
    motivi = []
    for forma, normale, _, ids, _ in _trova(testo, registro):
        forme = set()
        for d in registro.get("dati", []):
            if d["normale"] == normale and (ids is None or d["id"] in ids):
                forme.update(d["forme"])
        if not forme:
            motivi.append("«%s»: valore che non risulta dal registro" % forma)
        elif forma not in forme:
            motivi.append("«%s»: forma non prevista, sul sito si scrive %s" % (forma, " | ".join(sorted(forme))))
    return (not motivi), motivi


def _blocchi_cambiati(prima, dopo):
    """(numero di riga in `dopo`, righe prima, righe dopo) per ogni pezzo aggiunto o cambiato."""
    p, d = prima.splitlines(), dopo.splitlines()
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, p, d, autojunk=False).get_opcodes():
        if tag in ("insert", "replace"):
            yield j1 + 1, p[i1:i2], d[j1:j2]


def _valore_json(testo, pos):
    """Il valore che comincia in `pos`: stringa, numero oppure oggetto/lista (fino alla chiusura)."""
    if testo[pos:pos + 1] in "{[":
        chiusura, profondita = {"{": "}", "[": "]"}[testo[pos]], 0
        for i in range(pos, len(testo)):
            profondita += testo[i] in "{["
            profondita -= testo[i] in "}]"
            if profondita == 0:
                return re.sub(r"\s+", "", testo[pos:i + 1])
        return re.sub(r"\s+", "", testo[pos:])
    m = re.match(r"\"((?:[^\"\\]|\\.)*)\"|([^,\s}\]<]+)", testo[pos:])
    return (m.group(1) if m.group(1) is not None else m.group(2)).strip() if m else ""


def _campi_strutturati_nel_testo(testo, registro):
    """{campo: [valori]} dei campi del registro (`campi_strutturati`) che compaiono come chiave JSON-LD
    (`"price": "2200"`, `"price":2200`) o come attributo di un meta (`itemprop="price" content="2200"`).
    Il nome si confronta senza distinguere le maiuscole; il valore senza virgolette ne' spazi intorno."""
    trovati = {}
    for campo in registro.get("campi_strutturati", []):
        nome = re.escape(campo)
        valori = []
        for m in re.finditer(r'"%s"\s*:\s*' % nome, testo, re.I):
            valori.append(_valore_json(testo, m.end()))
        for m in re.finditer(r"<[^>]*\b(?:itemprop|property|name)\s*=\s*[\"']%s[\"'][^>]*>" % nome, testo, re.I):
            c = re.search(r"\bcontent\s*=\s*[\"']([^\"']*)[\"']", m.group(0), re.I)
            if c:
                valori.append(c.group(1).strip())
        if valori:
            trovati[campo] = valori
    return trovati


def _breve(v):
    """Un oggetto intero dentro il motivo non e' leggibile: si taglia."""
    return v if len(v) <= 60 else v[:60] + "..."


def _non_accoppiati(prima, dopo):
    """Gli indici dei valori che l'allineamento in ordine non ritrova dall'altra parte:
    (indici in `prima`, indici in `dopo`). Due elenchi vuoti vogliono dire che niente e' cambiato."""
    uguali = difflib.SequenceMatcher(None, prima, dopo, autojunk=False).get_matching_blocks()
    tenuti_p = {i + k for i, _, n in uguali for k in range(n)}
    tenuti_d = {j + k for _, j, n in uguali for k in range(n)}
    return ([i for i in range(len(prima)) if i not in tenuti_p],
            [j for j in range(len(dopo)) if j not in tenuti_d])


def _elenco(tolti, messi):
    """Il motivo quando l'allineamento non sa accoppiare i valori: coppie (da stampare, chiave).

    Un valore che sta in entrambi gli elenchi non e' «tolto e rimesso», e' spostato: senza questo
    passaggio il motivo lo nominava due volte ("toglie «2.850 €», mette «2.850 €»") e si leggeva
    come una non-modifica. Cosa si blocca non cambia: la decisione resta a chi chiama.
    """
    restano = [chiave for _, chiave in messi]
    spostati, soli_tolti, soli_messi = [], [], []
    for forma, chiave in tolti:
        if chiave in restano:
            restano.remove(chiave)
            spostati.append(forma)
        else:
            soli_tolti.append(forma)
    for forma, chiave in messi:
        if chiave in restano:
            restano.remove(chiave)
            soli_messi.append(forma)
    return ", ".join("%s %s" % (etichetta, ", ".join("«%s»" % f for f in forme))
                     for etichetta, forme in (("sposta", spostati), ("toglie", soli_tolti),
                                              ("mette", soli_messi)) if forme)


def _motivo_campo(etichetta, prima, dopo):
    """Il motivo per un campo (o una famiglia di campi) il cui valore e' stato sostituito; '' se no.

    Con lo stesso numero di valori la sostituzione si vede posizione per posizione, perche' in uno
    scambio puro difflib tiene uno dei due come «uguale» e nominerebbe l'altro due volte.
    """
    tolti, messi = _non_accoppiati(prima, dopo)
    if not (tolti and messi):
        return ""
    if len(prima) == len(dopo):
        return "; ".join('%s: "%s" sostituito da "%s"' % (etichetta, _breve(a), _breve(b))
                         for a, b in zip(prima, dopo) if a != b)
    return "%s: %s" % (etichetta, _elenco([(_breve(prima[i]), prima[i]) for i in tolti],
                                          [(_breve(dopo[j]), dopo[j]) for j in messi]))


# I sinonimi del prezzo nei dati strutturati: Google legge `lowPrice`/`highPrice` di un AggregateOffer
# come legge `price` di un Offer. Vanno confrontati INSIEME: campo per campo, passare da
# {"@type":"Offer","price":2200} a {"@type":"AggregateOffer","lowPrice":2850} non cambia nessun campo
# (uno sparisce, l'altro appare) e il prezzo mostrato in ricerca cambiava senza approvazione.
CAMPI_PREZZO = ("price", "lowPrice", "highPrice", "minPrice", "maxPrice")


def _campi_strutturati_cambiati(prima, dopo, registro):
    """Motivi per i campi strutturati il cui valore e' stato sostituito da un altro."""
    p = _campi_strutturati_nel_testo(prima, registro)
    d = _campi_strutturati_nel_testo(dopo, registro)
    motivi = []
    for campo in sorted(set(p) & set(d)):
        motivo = _motivo_campo('campo strutturato "%s"' % campo, p[campo], d[campo])
        if motivo:
            motivi.append(motivo)
    # poi il prezzo come famiglia, solo se nessuno dei suoi campi si e' gia' lamentato da se'
    prezzo = [c for c in CAMPI_PREZZO if c in registro.get("campi_strutturati", [])]
    if prezzo and not any('"%s"' % c in m for c in prezzo for m in motivi):
        motivo = _motivo_campo("i campi del prezzo (%s)" % ", ".join(prezzo),
                               [v for c in prezzo for v in p.get(c, [])],
                               [v for c in prezzo for v in d.get(c, [])])
        if motivo:
            motivi.append(motivo)
    return motivi


def controlla_modifica(prima, dopo, registro):
    """I dati delle righe aggiunte o cambiate devono stare nel registro. Poi i dati di TUTTO il testo
    prima e dopo si allineano una volta sola, in ordine: se la modifica toglie un dato e ne mette un
    altro, in qualunque punto e di qualunque unita' (scambi compresi), non passa. Cambiare il valore
    di un campo strutturato (`campi_strutturati` del registro) non passa mai, anche senza unita'
    ("price": "2200"): non dipende dal chiamante che dichiari il campo. Solo togliere, solo
    aggiungere o riscrivere con gli stessi valori nello stesso ordine e' libero."""
    motivi = []
    for _, _, nuove in _blocchi_cambiati(prima, dopo):
        motivi.extend(controlla("\n".join(nuove), registro)[1])
    prima_d, dopo_d = _trova(prima, registro), _trova(dopo, registro)
    i_tolti, i_messi = _non_accoppiati([d[1] for d in prima_d], [d[1] for d in dopo_d])
    tolti, messi = [prima_d[i] for i in i_tolti], [dopo_d[j] for j in i_messi]
    if tolti and messi:
        # Con lo stesso numero di valori prima e dopo, la sostituzione si vede posizione per posizione:
        # in uno scambio puro difflib tiene uno dei due valori come «uguale» e nomina l'altro due volte
        # ("toglie «2.850 €», mette «2.850 €»"), che e' il motivo che legge chi approva.
        coppie = ([(p, d) for p, d in zip(prima_d, dopo_d) if p[1] != d[1]]
                  if len(prima_d) == len(dopo_d) else [])
        if coppie:
            for p, d in coppie:
                motivi.append("riga %d: toglie «%s», mette «%s»"
                              % (dopo[:d[4]].count("\n") + 1, p[0], d[0]))
        else:
            # la riga e' quella del primo valore messo, nel testo ripulito (stessa lunghezza dell'originale)
            motivi.append("riga %d: %s" % (dopo[:messi[0][4]].count("\n") + 1,
                                           _elenco([(d[0], d[1]) for d in tolti],
                                                   [(d[0], d[1]) for d in messi])))
    motivi.extend(_campi_strutturati_cambiati(prima, dopo, registro))
    return (not motivi), motivi


# ---------------------------------------------------------------- cosa si tocca
def _pagine_in_sitemap():
    try:
        with open(SITEMAP, encoding="utf-8") as f:
            return set(re.findall(r"<loc>\s*(.*?)\s*</loc>", f.read(), re.S))
    except OSError:
        return None


def _indirizzo_della_pagina(file):
    """'public_html/chi-siamo/index.html' -> URL; None se il file non e' una pagina."""
    p = file.replace("\\", "/")
    p = p.split("public_html/", 1)[1] if "public_html/" in p else p.lstrip("/")
    if p == "index.html":
        return SITO + "/"
    if p.endswith("/index.html"):
        return SITO + "/" + p[:-len("index.html")]
    return None


def serve_approvazione(file, campo=None, registro=None):
    """(True, motivo) se la modifica va approvata per quello che tocca, prima dei valori.

    Le pagine legali e i campi dei dati strutturati stanno nel registro (`pagine_legali`,
    `campi_strutturati`), cosi' li vede anche chi lo approva.
    """
    if registro is None:
        registro = carica_registro()
    percorso = file.replace("\\", "/")
    for pagina in registro.get("pagine_legali", []):
        if "/%s/" % pagina in "/" + percorso:
            return True, "pagina legale (%s): ogni modifica va approvata" % pagina
    if campo:
        o = omissione(campo, registro)
        if o:
            return True, ("il campo «%s» e' un'omissione deliberata dal %s: %s; non si aggiunge "
                          "nemmeno se Google lo segnala come mancante" % (campo, o.get("quando", "?"), o["motivo"]))
        if campo.lower() in {c.lower() for c in registro.get("campi_strutturati", [])}:
            return True, "dato strutturato («%s»): ogni modifica va approvata" % campo
    indirizzo = _indirizzo_della_pagina(percorso)
    if indirizzo:
        in_sitemap = _pagine_in_sitemap()
        if in_sitemap is None:
            return True, "sitemap illeggibile: non si puo' sapere se la pagina e' nuova"
        if indirizzo not in in_sitemap:
            return True, "pagina nuova (non e' nella sitemap): va approvata"
    return False, ""
