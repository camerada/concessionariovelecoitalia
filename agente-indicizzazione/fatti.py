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

# stessa lista di "unita" in seo/fatti.json (una prova li tiene allineati)
UNITA = ["€", "euro", "%", "kg", "km/h", "km", "W", "V", "Ah", "h", "°", "anni", "mesi", "giorni"]

# pagine legali: ogni modifica va approvata, qualunque cosa cambi
PAGINE_LEGALI = ("condizioni-vendita", "privacy-policy", "cookie-policy")

# campi dei dati strutturati (schema.org): toccarli va sempre approvato
CAMPI_STRUTTURATI = {
    "price", "pricecurrency", "pricevaliduntil", "availability", "shippingrate", "shippingdetails",
    "weight", "offers", "offer", "sku", "mpn", "gtin", "brand", "itemcondition",
    "inproductgroupwithid", "hasmerchantreturnpolicy", "aggregaterating", "review",
}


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


def _ripulisci(testo):
    for r in _NON_TESTO:
        testo = r.sub(" ", testo)
    return _ORDINALE.sub(lambda m: " " * len(m.group(0)), testo)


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


def _normalizza(num, unita):
    """Serve a capire QUALE dato e': via separatori e spazi, euro = €, maiuscole equiparate."""
    num = re.sub(r"\s", "", num)
    num = "-".join(_numero(p) for p in re.split(_TRATTO, num))
    u = unita.strip()
    u = "EUR" if u.lower() in ("€", "euro") else u.upper()
    return num + u


def dati_nel_testo(testo, unita=None):
    """Coppie (forma trovata, forma normalizzata) per ogni dato commerciale nel testo."""
    trovati = []
    for m in _regex_dati(unita or UNITA).finditer(_ripulisci(testo)):
        if m.group("euro_prima"):
            trovati.append((m.group(0), _normalizza(m.group("num_prima"), "€")))
        else:
            trovati.append((m.group(0), _normalizza(m.group("num"), m.group("unita"))))
    return trovati


# ---------------------------------------------------------------- controllo
def controlla(testo, registro):
    """(True, []) se ogni dato del testo sta nel registro nella forma prevista."""
    per_valore = {}
    for d in registro.get("dati", []):
        per_valore.setdefault(d["normale"], set()).update(d["forme"])
    motivi = []
    for forma, normale in dati_nel_testo(testo, registro.get("unita")):
        if normale not in per_valore:
            motivi.append("«%s»: valore che non risulta dal registro" % forma)
        elif forma not in per_valore[normale]:
            ammesse = " | ".join(sorted(per_valore[normale]))
            motivi.append("«%s»: forma non prevista, sul sito si scrive %s" % (forma, ammesse))
    return (not motivi), motivi


def controlla_modifica(prima, dopo, registro):
    """Applica `controlla` alle sole righe aggiunte o cambiate."""
    nuove = [r[2:] for r in difflib.ndiff(prima.splitlines(), dopo.splitlines()) if r.startswith("+ ")]
    return controlla("\n".join(nuove), registro)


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
    """(True, motivo) se la modifica va approvata per quello che tocca, prima dei valori."""
    percorso = file.replace("\\", "/")
    for pagina in PAGINE_LEGALI:
        if "/%s/" % pagina in "/" + percorso:
            return True, "pagina legale (%s): ogni modifica va approvata" % pagina
    if campo:
        o = omissione(campo, registro if registro is not None else carica_registro())
        if o:
            return True, ("il campo «%s» e' un'omissione deliberata dal %s: %s; non si aggiunge "
                          "nemmeno se Google lo segnala come mancante" % (campo, o.get("quando", "?"), o["motivo"]))
        if campo.lower() in CAMPI_STRUTTURATI:
            return True, "dato strutturato («%s»): ogni modifica va approvata" % campo
    indirizzo = _indirizzo_della_pagina(percorso)
    if indirizzo:
        in_sitemap = _pagine_in_sitemap()
        if in_sitemap is None:
            return True, "sitemap illeggibile: non si puo' sapere se la pagina e' nuova"
        if indirizzo not in in_sitemap:
            return True, "pagina nuova (non e' nella sitemap): va approvata"
    return False, ""
