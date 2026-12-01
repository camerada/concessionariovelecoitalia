# -*- coding: utf-8 -*-
"""Controllo giornaliero dell'indicizzazione. Legge, non tocca niente del sito.

1. sitemap di oggi contro quella di ieri: pagine nuove, modificate, sparite
2. per le nuove e modificate: IndexNow (Bing e Yandex) e ispezione su Search Console
3. robots.txt e tag noindex sulle pagine importanti
4. codici di risposta e catene di redirect

Uso:  python3 -I agente-indicizzazione/giornaliero.py
"""
import json, os, re, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comune as C
import esecuzione as E
import posta as M
import proposte as P

AMBITO = "https://www.googleapis.com/auth/webmasters"


def regole_robots(testo):
    """Le righe Disallow che valgono per tutti i robot."""
    regole, dentro = [], False
    for riga in testo.splitlines():
        riga = riga.split("#")[0].strip()
        if not riga:
            continue
        if ":" not in riga:
            continue
        campo, valore = riga.split(":", 1)
        campo, valore = campo.strip().lower(), valore.strip()
        if campo == "user-agent":
            dentro = valore in ("*", "googlebot")
        elif campo == "disallow" and dentro and valore:
            regole.append(valore)
    return regole


def bloccata(percorso, regole):
    return [r for r in regole if percorso.startswith(r)]


def indexnow(indirizzi, problemi, note):
    """Avvisa Bing e Yandex. Non fa niente se la chiave non e' ancora online."""
    conf = C.carica("indexnow.json", {})
    chiave = conf.get("chiave")
    if not chiave:
        note.append("IndexNow non e' configurato: nessuna chiave in stato/indexnow.json.")
        return []
    # la chiave deve essere raggiungibile sul sito, altrimenti i motori rifiutano
    c, _, t = C.scarica("%s/%s.txt" % (C.SITO, chiave))
    if c != 200 or t.strip() != chiave:
        problemi.append(("media", "La chiave IndexNow non e' online",
                         "Il file %s/%s.txt risponde %s. Finche' non c'e', Bing e Yandex "
                         "rifiutano le segnalazioni. Va caricato sul server." % (C.SITO, chiave, c)))
        return []
    corpo = json.dumps({
        "host": urllib.parse.urlparse(C.SITO).netloc,
        "key": chiave,
        "keyLocation": "%s/%s.txt" % (C.SITO, chiave),
        "urlList": indirizzi,
    }).encode()
    esiti = []
    for nome, punto in [("Bing", "https://www.bing.com/indexnow"),
                        ("Yandex", "https://yandex.com/indexnow")]:
        c, _, t = C.scarica(punto, metodo="POST", dati=corpo,
                            intestazioni={"Content-Type": "application/json; charset=utf-8"})
        esiti.append((nome, c))
        if c not in (200, 202):
            note.append("IndexNow %s ha risposto %s (%s)." % (nome, c, t.strip()[:120] or "-"))
    return esiti


RADICE_SITO = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                           "public_html")


def esegui():
    """`--esegui`: applica quello che Maurizio ha approvato.

    Gli esiti arrivano dallo standard input: li legge la sessione da `approva/esiti/` con il
    connettore Hostinger, perche' da Python quel connettore non si raggiunge.
    """
    try:
        esiti = json.load(sys.stdin)
    except Exception as e:
        print(json.dumps({"errore": "esiti illeggibili sullo standard input: %s" % e}))
        return 1
    if not isinstance(esiti, list):
        esiti = [esiti]
    r = E.esegui_approvate(esiti, C.oggi(), RADICE_SITO,
                           percorso_letti=os.path.join(C.STATO, "esiti-letti.json"))
    print(json.dumps(r, ensure_ascii=False, indent=1))
    return 0


def confermato(identificativi):
    """`--confermato`: i file sono online, quindi adesso le proposte sono applicate.

    Da qui parte anche IndexNow per le pagine toccate, che copre Bing e Yandex. Per Google non
    c'e' niente da chiamare: l'Indexing API vale solo per annunci di lavoro e dirette, quindi
    `da_indicizzare` da' gli indirizzi toccati e il link a Search Console, da mettere nel
    messaggio a Maurizio: incolla l'indirizzo nella casella in alto e preme «Richiedi
    indicizzazione». Il link diretto all'ispezione di una pagina non esiste piu': da' 404.
    """
    fatti = E.conferma_caricamento(identificativi)
    pagine = []
    for v in P.ultime(P.leggi_registro()):
        if v.get("ident") in fatti and v.get("pagina"):
            pagine.append(v["pagina"])
    problemi, note = [], []
    toccate = sorted(set(pagine))
    esiti = indexnow(toccate, problemi, note) if toccate else []
    print(json.dumps({"applicate": fatti, "indexnow": esiti,
                      "da_indicizzare": {"pagine": toccate,
                                         "search_console": M.link_search_console()},
                      "problemi": problemi, "note": note}, ensure_ascii=False, indent=1))
    return 0


def main():
    if "--esegui" in sys.argv:
        return esegui()
    if "--confermato" in sys.argv:
        i = sys.argv.index("--confermato")
        return confermato([a for a in sys.argv[i + 1:] if not a.startswith("--")])

    if C.fermo():
        print(json.dumps({"data": C.oggi(), "tipo": "giornaliero", "fermo": True,
                          "problemi": [], "note": [], "righe": [
                              "FERMO: c'e' il file agente-indicizzazione/stato/ferma%s. "
                              "Non ho toccato niente."
                              % ((" (" + C.motivo_fermo() + ")") if C.motivo_fermo() else "")]},
                         ensure_ascii=False, indent=1))
        return 0

    problemi = []   # (gravita, titolo, dettaglio)
    note = []
    righe = []

    # ---------------------------------------------------------------- 1. sitemap
    pagine, errore = C.leggi_sitemap()
    if errore:
        problemi.append(("alta", "Sitemap non leggibile", errore))
        print(json.dumps({"data": C.oggi(), "tipo": "giornaliero", "problemi": problemi}, ensure_ascii=False))
        return 1

    prima = C.carica("sitemap-precedente.json", {})
    nuove     = sorted(u for u in pagine if u not in prima)
    sparite   = sorted(u for u in prima if u not in pagine)
    modificate = sorted(u for u in pagine if u in prima and pagine[u] != prima[u])

    righe.append("Sitemap: %d indirizzi (%d nuovi, %d modificati, %d spariti)."
                 % (len(pagine), len(nuove), len(modificate), len(sparite)))
    if sparite:
        problemi.append(("media", "%d pagine non sono piu' nella sitemap" % len(sparite),
                         "Se e' voluto va bene; se no, Google smette di ripassarle.\n  "
                         + "\n  ".join(sparite)))

    # ---------------------------------------------------------------- 2. segnalazioni
    da_segnalare = nuove + modificate
    gia = C.carica("indexnow-inviati.json", {})
    # non si risegnala una pagina se la sua data di modifica non e' cambiata
    da_segnalare = [u for u in da_segnalare if gia.get(u) != pagine[u]]
    esiti_indexnow = []
    if da_segnalare:
        esiti_indexnow = indexnow(da_segnalare, problemi, note)
        if any(c in (200, 202) for _, c in esiti_indexnow):
            for u in da_segnalare:
                gia[u] = pagine[u]
            C.salva("indexnow-inviati.json", gia)
        righe.append("IndexNow: %d indirizzi segnalati%s."
                     % (len(da_segnalare),
                        (" (" + ", ".join("%s %s" % (n, c) for n, c in esiti_indexnow) + ")")
                        if esiti_indexnow else " — non inviati"))
    else:
        righe.append("IndexNow: niente da segnalare, nessuna pagina nuova o modificata.")

    # ---------------------------------------------------------------- 3. robots e noindex
    tok = None
    c, _, robots = C.scarica(C.SITO + "/robots.txt")
    if c != 200:
        problemi.append(("alta", "robots.txt non risponde", "Codice %s." % c))
        regole = []
    else:
        regole = regole_robots(robots)
        bloccate = [(p, bloccata(p, regole)) for p in C.IMPORTANTI]
        bloccate = [(p, r) for p, r in bloccate if r]
        if bloccate:
            problemi.append(("alta", "robots.txt blocca pagine importanti",
                             "\n  ".join("%s  (regola: %s)" % (p, ", ".join(r)) for p, r in bloccate)))
        righe.append("robots.txt: %d regole Disallow, nessuna pagina importante bloccata."
                     % len(regole) if not bloccate else "robots.txt: attenzione, vedi sopra.")

    # ---------------------------------------------------------------- 4. stato delle pagine
    rotte, redirette, noindex = [], [], []
    for u in sorted(pagine):
        codice, tappe = C.catena(u)
        if tappe:
            redirette.append((u, tappe))
        if codice != 200:
            rotte.append((u, codice))
            continue
        _, intest, html = C.scarica(u)
        xr = (intest.get("X-Robots-Tag") or "").lower()
        meta = re.search(r'<meta[^>]+name=["\']robots["\'][^>]*>', html, re.I)
        contenuto = (re.search(r'content=["\']([^"\']*)["\']', meta.group(0), re.I).group(1).lower()
                     if meta and re.search(r'content=["\']([^"\']*)["\']', meta.group(0), re.I) else "")
        if "noindex" in xr or "noindex" in contenuto:
            noindex.append(u)

    if rotte:
        problemi.append(("alta", "%d pagine della sitemap non rispondono 200" % len(rotte),
                         "\n  ".join("%s  ->  %s" % (u, c) for u, c in rotte)))
    if redirette:
        problemi.append(("media", "%d pagine della sitemap sono redirette" % len(redirette),
                         "Nella sitemap vanno gli indirizzi finali.\n  "
                         + "\n  ".join("%s  ->  %s" % (u, t[-1][2]) for u, t in redirette)))
    if noindex:
        problemi.append(("alta", "%d pagine hanno il tag noindex" % len(noindex),
                         "Sono nella sitemap ma dicono a Google di non indicizzarle.\n  "
                         + "\n  ".join(noindex)))
    righe.append("Risposte: %d pagine su %d rispondono 200 senza redirect."
                 % (len(pagine) - len(rotte) - len(redirette), len(pagine)))

    # ---------------------------------------------------------------- 5. ispezione delle nuove
    ispezioni = []
    if nuove or modificate:
        try:
            tok = C.token(AMBITO)
        except Exception as e:
            note.append("Search Console non raggiungibile: %s" % e)
        if tok:
            for u in (nuove + modificate)[:20]:
                d, err = C.gsc(tok, "https://searchconsole.googleapis.com/v1/urlInspection/index:inspect",
                               {"inspectionUrl": u, "siteUrl": C.GSC})
                if err:
                    note.append("Ispezione di %s: %s" % (u, err)); continue
                r = d.get("inspectionResult", {}).get("indexStatusResult", {})
                ispezioni.append({"url": u, "verdetto": r.get("verdict"),
                                  "stato": r.get("coverageState"), "robots": r.get("robotsTxtState")})
        if ispezioni:
            righe.append("Ispezionate %d pagine nuove o modificate su Search Console." % len(ispezioni))

    # ---------------------------------------------------------------- guardiano
    storico = []
    percorso_storico = os.path.join(C.STATO, "storico.jsonl")
    if os.path.exists(percorso_storico):
        with open(percorso_storico, encoding="utf-8") as f:
            for r in f:
                try:
                    storico.append(json.loads(r))
                except Exception:
                    continue
    for avviso in E.guardiano(storico, C.oggi()):
        problemi.append(("media", "Un ritmo non gira", avviso))

    # ---------------------------------------------------------------- esito
    C.salva("sitemap-precedente.json", pagine)
    esito = {
        "data": C.oggi(), "tipo": "giornaliero",
        "pagine": len(pagine), "nuove": nuove, "modificate": modificate, "sparite": sparite,
        "segnalate": da_segnalare, "indexnow": esiti_indexnow,
        "rotte": rotte, "redirette": [(u, t[-1][2]) for u, t in redirette], "noindex": noindex,
        "ispezioni": ispezioni, "problemi": problemi, "note": note, "righe": righe,
    }
    C.annota_storico(esito)
    print(json.dumps(esito, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
