# -*- coding: utf-8 -*-
"""Registro dei fatti: il freno di sicurezza dell'agente che modifica il sito.

Regola unica: togliere e mettere informazioni e' libero, cambiare il valore di un dato no.
Il registro (`seo/fatti.json`) elenca ogni dato commerciale che il sito puo' dire, nella forma
esatta in cui compare sulle pagine. Prima di scrivere una riga, l'agente passa il testo da qui:

- `controlla` / `controlla_modifica` bloccano un valore che non risulta dal registro e
  un valore giusto scritto in una forma diversa (`2200 €` al posto di `2.200 €`);
- `serve_approvazione` guarda invece cosa si tocca (pagine legali, dati strutturati,
  pagine nuove, campi omessi di proposito), prima ancora dei valori.

Un numero e' un dato solo se porta una unita' della whitelist del registro (`€`, `kg`, `%`...):
"3 ruote", "10 domande", il CAP e il telefono non fermano niente.
Solo libreria standard.
"""
import decimal, difflib, json, os, re

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.dirname(QUI)
REGISTRO = os.path.join(RADICE, "seo", "fatti.json")
SITEMAP = os.path.join(RADICE, "public_html", "sitemap.xml")
SITO = "https://concessionariovelecoitalia.it"

# stesse liste di "unita" e "unita_prosa" in seo/fatti.json (una prova le tiene allineate)
UNITA = ["€", "euro", "$", "%", "kg", "km/h", "km", "W", "V", "Ah", "h", "°", "anni", "mesi", "giorni"]
# unita' che compaiono anche in prosa ("piu' di 70 anni"): sono un dato solo se la frase
# nomina qualcosa che il registro lega a quel dato (campo "contesto" della voce)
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

_NUM = r"\d+(?:[.,]\d+)*"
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
    """L'unita' in forma normale: € e euro sono la stessa cosa, maiuscole equiparate."""
    u = unita.strip()
    return "EUR" if u.lower() in ("€", "euro") else u.upper()


def _normalizza(num, unita):
    """Serve a capire QUALE dato e': via separatori e spazi, euro = €, maiuscole equiparate."""
    num = re.sub(r"\s", "", num)
    return "-".join(_numero(p) for p in re.split(_TRATTO, num)) + _sigla(unita)


_FINE_FRASE = re.compile(r"[.!?](?=\s|$)|\n")


def _frase(testo, pos):
    """La frase (o la riga) che contiene la posizione `pos`."""
    inizio, fine = 0, len(testo)
    for m in _FINE_FRASE.finditer(testo):
        if m.end() <= pos:
            inizio = m.end()
        elif m.start() >= pos:
            fine = m.start()
            break
    return testo[inizio:fine]


def _trova(testo, registro=None):
    """Come `dati_nel_testo`, ma con unita' e id delle voci di contesto: (forma, normale, unita, ids).

    Un dato in unita' di prosa (anni, mesi, giorni) conta solo se la frase nomina il contesto
    di una voce del registro con quella unita'; `ids` sono allora le sole voci con cui confrontarlo.
    Senza registro le unita' di prosa contano sempre (e `ids` e' None).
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
        normale = _normalizza(num, u)
        sigla = _sigla(u)
        ids = None
        if registro is not None and sigla in prosa:
            frase = _frase(pulito, m.start()).lower()
            ids = {d["id"] for d in registro.get("dati", [])
                   if d["normale"].endswith(sigla) and any(w.lower() in frase for w in d.get("contesto", []))}
            if not ids:
                continue
        trovati.append((m.group(0), normale, sigla, ids))
    return trovati


def dati_nel_testo(testo, registro=None):
    """Coppie (forma trovata, forma normalizzata) per ogni dato commerciale nel testo.

    Con il registro si applicano le sue unita' e il contesto delle unita' di prosa.
    """
    return [(f, n) for f, n, _, _ in _trova(testo, registro)]


# ---------------------------------------------------------------- controllo
def controlla(testo, registro):
    """(True, []) se ogni dato del testo sta nel registro nella forma prevista."""
    motivi = []
    for forma, normale, _, ids in _trova(testo, registro):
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


def _per_unita(testo, registro):
    per = {}
    for forma, normale, sigla, _ in _trova(testo, registro):
        per.setdefault(sigla, {}).setdefault(normale, forma)
    return per


def controlla_modifica(prima, dopo, registro):
    """Guarda le sole righe aggiunte o cambiate: i loro dati devono stare nel registro, e un
    dato che c'era non puo' essere sostituito da un altro della stessa unita' (togliere e'
    libero, aggiungere dove non c'era niente di quell'unita' pure, cambiare il valore no)."""
    motivi = []
    for riga, vecchie, nuove in _blocchi_cambiati(prima, dopo):
        motivi.extend(controlla("\n".join(nuove), registro)[1])
        prima_u = _per_unita("\n".join(vecchie), registro)
        dopo_u = _per_unita("\n".join(nuove), registro)
        for sigla, vecchi in prima_u.items():
            tolti = [f for n, f in vecchi.items() if n not in dopo_u.get(sigla, {})]
            messi = [f for n, f in dopo_u.get(sigla, {}).items() if n not in vecchi]
            if tolti and messi:
                motivi.append("riga %d: %s sostituito da %s" % (
                    riga, " e ".join("«%s»" % f for f in tolti), " e ".join("«%s»" % f for f in messi)))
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
