# -*- coding: utf-8 -*-
"""Pezzi condivisi dall'agente di indicizzazione: token Google, rete, stato su disco.

Niente librerie esterne: il token si firma con openssl, come gli altri strumenti del progetto.
"""
import base64, datetime, json, os, re, subprocess, tempfile, urllib.error, urllib.parse, urllib.request

SITO = "https://concessionariovelecoitalia.it"
GSC = "sc-domain:concessionariovelecoitalia.it"
SITEMAP = SITO + "/sitemap.xml"
QUI = os.path.dirname(os.path.abspath(__file__))
STATO = os.path.join(QUI, "stato")

# pagine che non devono mai sparire o rompersi: se una di queste cade, e' grave
IMPORTANTI = [
    "/", "/modelli-veleco/", "/scooter-elettrico-anziani-prezzi/",
    "/scooter-elettrico-senza-patente-anziani/", "/guida-scooter-elettrico-anziani/",
    "/rivenditori-veleco-italia/", "/chi-siamo/", "/assistenza-ricambi/", "/contatti/",
]

AGENTE = "Mozilla/5.0 (compatible; AgenteIndicizzazioneVeleco/1.0)"


# ---------------------------------------------------------------- token Google
def token(ambito):
    chiave = os.environ.get("GOOGLE_SERVICE_ACCOUNT_JSON_B64")
    if not chiave:
        raise RuntimeError("Manca GOOGLE_SERVICE_ACCOUNT_JSON_B64 nell'ambiente.")
    sa = json.loads(base64.b64decode(chiave))
    b64 = lambda b: base64.urlsafe_b64encode(b).rstrip(b"=")
    adesso = int(datetime.datetime.now(datetime.timezone.utc).timestamp())
    testata = b64(json.dumps({"alg": "RS256", "typ": "JWT"}).encode())
    corpo = b64(json.dumps({"iss": sa["client_email"], "scope": ambito, "aud": sa["token_uri"],
                            "iat": adesso, "exp": adesso + 3600}).encode())
    messaggio = testata + b"." + corpo
    with tempfile.NamedTemporaryFile("w", suffix=".pem", delete=False) as f:
        f.write(sa["private_key"]); percorso = f.name
    try:
        firma = subprocess.run(["openssl", "dgst", "-sha256", "-sign", percorso],
                               input=messaggio, capture_output=True, check=True).stdout
    finally:
        os.remove(percorso)
    dati = urllib.parse.urlencode({"grant_type": "urn:ietf:params:oauth:grant-type:jwt-bearer",
                                   "assertion": (messaggio + b"." + b64(firma)).decode()}).encode()
    return json.load(urllib.request.urlopen(
        urllib.request.Request(sa["token_uri"], data=dati), timeout=30))["access_token"]


def gsc(tok, url, corpo=None):
    """Chiamata a Search Console. Torna (dati, None) o (None, 'spiegazione dell'errore')."""
    r = urllib.request.Request(
        url, data=json.dumps(corpo).encode() if corpo is not None else None,
        headers={"Authorization": "Bearer " + tok, "Content-Type": "application/json"},
        method="POST" if corpo is not None else "GET")
    try:
        return json.load(urllib.request.urlopen(r, timeout=60)), None
    except urllib.error.HTTPError as e:
        return None, "%s %s" % (e.code, e.read().decode(errors="replace").replace("\n", " ")[:240])
    except Exception as e:
        return None, str(e)[:240]


# ---------------------------------------------------------------- rete semplice
def scarica(url, metodo="GET", intestazioni=None, dati=None, timeout=35):
    """Torna (codice, intestazioni, testo). Non segue i redirect: vogliamo vederli."""
    class Fermo(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *a, **k): return None
    ap = urllib.request.build_opener(Fermo)
    r = urllib.request.Request(url, data=dati, method=metodo,
                               headers=dict({"User-Agent": AGENTE}, **(intestazioni or {})))
    try:
        with ap.open(r, timeout=timeout) as c:
            return c.getcode(), dict(c.headers), c.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read().decode("utf-8", "replace")[:4000]
    except Exception as e:
        return 0, {}, str(e)[:240]


def catena(url, massimo=5):
    """Segue i redirect a mano. Torna (codice finale, [tappe])."""
    tappe, corrente = [], url
    for _ in range(massimo):
        c, h, _ = scarica(corrente, metodo="GET")
        if c in (301, 302, 303, 307, 308) and h.get("Location"):
            dest = urllib.parse.urljoin(corrente, h["Location"])
            tappe.append((corrente, c, dest)); corrente = dest; continue
        return c, tappe
    return 0, tappe


# ---------------------------------------------------------------- sitemap
def leggi_sitemap():
    c, _, t = scarica(SITEMAP)
    if c != 200:
        return None, "la sitemap risponde %s" % c
    pagine = {}
    for blocco in re.findall(r"<url>(.*?)</url>", t, re.S):
        loc = re.search(r"<loc>\s*(.*?)\s*</loc>", blocco, re.S)
        if not loc:
            continue
        lm = re.search(r"<lastmod>\s*(.*?)\s*</lastmod>", blocco, re.S)
        pagine[loc.group(1)] = (lm.group(1) if lm else "")
    if not pagine:
        return None, "la sitemap non contiene nessun indirizzo"
    return pagine, None


# ---------------------------------------------------------------- stato su disco
def carica(nome, vuoto):
    p = os.path.join(STATO, nome)
    if not os.path.exists(p):
        return vuoto
    try:
        with open(p, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return vuoto


def salva(nome, dati):
    os.makedirs(STATO, exist_ok=True)
    with open(os.path.join(STATO, nome), "w", encoding="utf-8") as f:
        json.dump(dati, f, ensure_ascii=False, indent=1, sort_keys=True)


def annota_storico(voce):
    os.makedirs(STATO, exist_ok=True)
    with open(os.path.join(STATO, "storico.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps(voce, ensure_ascii=False, sort_keys=True) + "\n")


def oggi():
    return datetime.date.today().isoformat()


# ------------------------------------------- richieste di indicizzazione fatte a mano
CHIESTE = "indicizzazione-chieste.json"
GIORNI_RICHIESTA = 30


def chieste():
    """Le richieste fatte a mano in Search Console: indirizzo -> data (AAAA-MM-GG).

    Le scrive `chieste.py` dopo che una persona (o Claude in Chrome) ha premuto
    «Richiedi indicizzazione»: l'agente non puo' farlo da se', quindi non puo'
    nemmeno accorgersene da se'.
    """
    d = carica(CHIESTE, {})
    return d if isinstance(d, dict) else {}


def segna_chiesta(url, data=None):
    """Registra la richiesta per `url` e torna la data con cui e' stata segnata."""
    elenco = chieste()
    data = data or oggi()
    elenco[url] = data
    salva(CHIESTE, elenco)
    return data


def in_coda(url, lastmod=None, adesso=None, elenco=None):
    """Vero se `url` e' gia' in coda da Google: chiesta di recente e non piu' cambiata.

    Ripresentarla non serve: Google risponde che «l'invio ripetuto di una stessa pagina
    non altera la posizione nella coda o la priorita'». Due casi la riportano fra quelle
    da chiedere: la pagina e' cambiata dopo la richiesta, quindi c'e' una versione nuova
    da leggere, oppure sono passati piu' di GIORNI_RICHIESTA giorni e Google non l'ha
    presa, e allora vale ritentare.

    `elenco` serve alle prove per dare uno stato finto: a None si legge quello su disco.

    `lastmod` e' quello della sitemap, che su questo sito si scrive a mano: se nessuno
    l'ha aggiornato dopo una modifica, qui non si vede. Per questo il limite dei giorni
    conta piu' del confronto fra le date, e non si fa affidamento solo su lastmod.
    """
    data = (chieste() if elenco is None else elenco).get(url)
    if not data:
        return False
    if lastmod and lastmod > data:
        return False
    try:
        giorni = (datetime.date.fromisoformat(adesso or oggi())
                  - datetime.date.fromisoformat(data)).days
    except ValueError:
        return False
    return 0 <= giorni <= GIORNI_RICHIESTA


# ---------------------------------------------------------------- interruttore di stop
def fermo(cartella=None):
    """Vero se c'e' il file `stato/ferma`: allora nessun ritmo tocca niente."""
    return os.path.exists(os.path.join(cartella or STATO, "ferma"))


def motivo_fermo(cartella=None):
    """Quello che c'e' scritto dentro `ferma`, se c'e' scritto qualcosa."""
    p = os.path.join(cartella or STATO, "ferma")
    try:
        with open(p, encoding="utf-8") as f:
            return f.read().strip()
    except Exception:
        return ""
