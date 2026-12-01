# -*- coding: utf-8 -*-
"""Quello che i due ritmi fanno in piu' da quando l'agente propone ed esegue.

Qui non si parla ne' con Hostinger ne' con Gmail: il connettore e' uno strumento della
sessione, non un'API con una chiave nell'ambiente. Queste funzioni **preparano** (ecco i file
da caricare, ecco l'email da mandare) e **registrano** l'esito; l'I/O lo fa la sessione.
"""
import datetime, json, os, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import applica as A
import comune as C
import occasioni as O
import posta as M
import proposte as P

# ogni quanto ci si aspetta un giro, prima di dire che qualcosa non gira
ATTESO = {"giornaliero": 2, "settimanale": 8}


# ---------------------------------------------------------------- dove sta una pagina
def file_locale(url, radice):
    """Il file del sito che risponde a quell'indirizzo, o None."""
    percorso = urllib.parse.urlparse(url).path.strip("/")
    cartella = os.path.realpath(os.path.join(radice, percorso)) if percorso \
        else os.path.realpath(radice)
    if not cartella.startswith(os.path.realpath(radice)):
        return None
    f = os.path.join(cartella, "index.html")
    return f if os.path.isfile(f) else None


# ---------------------------------------------------------------- il giornaliero: eseguire
def esegui_approvate(esiti, oggi, radice, percorso_registro=None, percorso_letti=None):
    """Applica ai file locali quello che Maurizio ha approvato.

    `esiti` sono i segnali che la sessione ha letto da `approva/esiti/` con l'API Hostinger.
    Torna cosa c'e' da caricare, cosa e' stato scartato e le note. Lo stato diventa
    «approvata»: «applicata» si scrive solo dopo `conferma_caricamento`, perche' finche' il
    file non e' online la modifica non e' fatta.
    """
    letti = set()
    if percorso_letti and os.path.exists(percorso_letti):
        try:
            letti = set(json.load(open(percorso_letti, encoding="utf-8")))
        except Exception:
            letti = set()

    nuovi = [e for e in esiti if e.get("file") not in letti or not e.get("file")]
    registro = P.leggi_registro(percorso_registro)
    aperte = P.ultime(registro)

    da_caricare, approvate, scartate, note = [], [], [], []

    for p in A.da_scartare(aperte, nuovi, oggi):
        P.aggiorna_stato(p["ident"], "scartata", percorso_registro,
                         "Maurizio ha detto no")
        scartate.append(p["ident"])

    pronte, note_pronte = A.pronte(aperte, nuovi, oggi)
    note.extend(note_pronte)

    for p in pronte:
        f = file_locale(p["pagina"], radice)
        if not f:
            note.append("La pagina %s non esiste in locale: non applico." % p["pagina"])
            continue
        with open(f, encoding="utf-8") as fh:
            html = fh.read()
        nuovo, motivo = A.applica_testo(html, p)
        if nuovo is None:
            note.append("Proposta %s non applicata: %s" % (p["ident"], motivo))
            continue
        with open(f, "w", encoding="utf-8") as fh:
            fh.write(nuovo)
        P.aggiorna_stato(p["ident"], "approvata", percorso_registro, "applicata in locale")
        approvate.append(p["ident"])
        da_caricare.append(os.path.relpath(f, radice))

    for p in A.scadute(aperte, oggi):
        P.aggiorna_stato(p, "scaduta", percorso_registro, "nessuna risposta entro la scadenza")

    if percorso_letti:
        letti |= {e["file"] for e in nuovi if e.get("file")}
        os.makedirs(os.path.dirname(percorso_letti) or ".", exist_ok=True)
        with open(percorso_letti, "w", encoding="utf-8") as fh:
            json.dump(sorted(letti), fh, ensure_ascii=False, indent=1)

    return {"da_caricare": da_caricare, "approvate": approvate, "scartate": scartate,
            "note": note}


def conferma_caricamento(identificativi, percorso_registro=None):
    """Dopo che la sessione ha caricato i file: adesso la modifica e' davvero fatta."""
    fatti = []
    for ident in identificativi:
        if P.aggiorna_stato(ident, "applicata", percorso_registro, "online"):
            fatti.append(ident)
    return fatti


# ---------------------------------------------------------------- il settimanale: proporre
def componi_proposte(candidati, oggi, radice, percorso_registro=None):
    """Da candidati (occasione + testo scritto dalla sessione) a proposte registrate.

    Torna le proposte buone, i gettoni in chiaro (che vivono solo fino all'invio dell'email),
    i file da caricare in `approva/aperte/` e le note su quelle fermate.
    """
    proposte, gettoni, da_caricare, note = [], {}, [], []
    for c in candidati:
        occasione = c["occasione"]
        f = file_locale(occasione["pagina"], radice)
        if not f:
            note.append("La pagina %s non esiste in locale: salto." % occasione["pagina"])
            continue
        with open(f, encoding="utf-8") as fh:
            html = fh.read()
        p, motivo = P.prepara(occasione, html, c["testo"], c["tipo"], c["punto"], oggi)
        if p is None:
            note.append("«%s» su %s: %s" % (occasione["query"], occasione["pagina"], motivo))
            continue
        # la prova del nove: la modifica si applica davvero e non fa perdere niente
        nuovo, motivo = A.applica_testo(html, p)
        if nuovo is None:
            note.append("«%s»: la modifica non si applica (%s)" % (occasione["query"], motivo))
            continue
        g, impronta = M.gettone()
        voce = M.voce_di_registro(p, impronta)
        P.annota(voce, percorso_registro)
        proposte.append(voce)
        gettoni[p["ident"]] = g
        nome, contenuto = M.file_aperta(p, impronta)
        da_caricare.append(("approva/aperte/" + nome, contenuto))
    return {"proposte": proposte, "gettoni": gettoni, "da_caricare": da_caricare, "note": note}


# ---------------------------------------------------------------- il guardiano
def guardiano(storico, oggi):
    """Avvisi se un ritmo non gira da troppo tempo: un agente rotto in silenzio e' il guaio 5."""
    avvisi = []
    for tipo, giorni in ATTESO.items():
        voci = [v for v in storico if v.get("tipo") == tipo and v.get("data")]
        if not voci:
            continue
        ultima = max(v["data"] for v in voci)
        try:
            quanti = (datetime.date.fromisoformat(oggi)
                      - datetime.date.fromisoformat(ultima)).days
        except Exception:
            continue
        if quanti > giorni:
            avvisi.append("Il controllo %s non gira dal %s, %d giorni fa: qualcosa non va "
                          "nell'attivita' pianificata." % (tipo, ultima, quanti))
    return avvisi
