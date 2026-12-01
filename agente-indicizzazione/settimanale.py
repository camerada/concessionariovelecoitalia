# -*- coding: utf-8 -*-
"""Controllo settimanale: lo stato dell'indicizzazione su Search Console.

1. ogni pagina della sitemap ispezionata: indicizzata o no, e perche'
2. stato della sitemap inviata, errori e avvisi
3. Core Web Vitals e usabilita' mobile
4. clic e impressioni rispetto alla settimana prima
5. per le pagine non indicizzate: causa probabile e cosa correggere

Uso:  python3 -I agente-indicizzazione/settimanale.py              il controllo
      python3 -I agente-indicizzazione/settimanale.py --occasioni  cosa si potrebbe proporre
      python3 -I agente-indicizzazione/settimanale.py --proponi    l'email, resoconto + proposte
      python3 -I agente-indicizzazione/settimanale.py --email      l'email col solo resoconto

Dall'1/12/2026 il lunedi' parte UNA email sola: il controllo gira per primo e scrive lo
storico, poi `--proponi` (o `--email`, se non c'e' niente da proporre) ci mette in cima il
resoconto di quello che ha analizzato. Il resoconto tecnico di `resoconto.py` resta al
giornaliero.
"""
import datetime, json, os, sys, time, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comune as C
import esecuzione as E
import occasioni as O
import posta as M
import proposte as P

AMBITO = "https://www.googleapis.com/auth/webmasters"
BASE = "https://searchconsole.googleapis.com/webmasters/v3/sites/%s" % urllib.parse.quote(C.GSC, safe="")

# Come leggere i motivi di Google, e cosa si fa sul sito.
SPIEGAZIONI = {
    "Crawled - currently not indexed": (
        "Google l'ha letta e ha deciso di non tenerla.",
        "Quasi sempre vuol dire contenuto troppo magro o troppo simile ad altre pagine. "
        "Allungare la parte originale, togliere i blocchi ripetuti uguali ad altre pagine, "
        "e darle piu' link interni da pagine che Google gia' visita."),
    "Discovered - currently not indexed": (
        "Google sa che esiste ma non l'ha ancora letta.",
        "Segno che la pagina e' poco collegata o che il sito ha poca autorita'. "
        "Aggiungere link interni da home, guida o pagine regionali."),
    "Duplicate without user-selected canonical": (
        "Google la considera doppione di un'altra pagina.",
        "Mettere un canonical esplicito sulla pagina giusta, o differenziare il contenuto."),
    "Duplicate, Google chose different canonical than user": (
        "Il canonical che abbiamo messo non convince Google.",
        "Google preferisce un'altra pagina. Rinforzare la pagina scelta da noi con link interni "
        "e contenuto diverso, o accettare la scelta di Google."),
    "Page with redirect": (
        "L'indirizzo rimanda altrove.",
        "Togliere l'indirizzo dalla sitemap e metterci quello finale."),
    "Not found (404)": (
        "La pagina non esiste.",
        "O si ripristina la pagina, o si toglie dalla sitemap."),
    "Blocked by robots.txt": (
        "robots.txt vieta la lettura.",
        "Correggere la regola in robots.txt."),
    "Excluded by 'noindex' tag": (
        "La pagina dice a Google di non indicizzarla.",
        "Togliere il meta robots noindex, se e' li' per sbaglio."),
    "URL is unknown to Google": (
        "Google non la conosce proprio: non l'ha mai vista.",
        "La sitemap da sola non basta a farla scoprire. Serve almeno un link interno da una "
        "pagina che Google visita spesso, e una richiesta di indicizzazione a mano in Search Console."),
    "Indexed, not submitted in sitemap": (
        "E' su Google ma non e' nella sitemap.",
        "Aggiungerla alla sitemap, cosi' Google la ripassa con regolarita'."),
    "Alternate page with proper canonical tag": (
        "E' una variante di un'altra pagina, e il canonical punta li'.",
        "Normale, nessun intervento: se pero' doveva stare su Google da sola, il canonical e' sbagliato."),
    "Soft 404": (
        "Risponde 200 ma sembra una pagina vuota.",
        "Dare contenuto vero alla pagina, o farla rispondere 404."),
}


def per_cento(v):
    """«-21,7%» invece di «-21.7%»: la riga la legge Maurizio, non un registro."""
    if v is None:
        return "non confrontabile"
    return ("%+.1f%%" % v).replace(".", ",")


def giorno_breve(iso):
    """«2026-11-21» diventa «21/11»."""
    try:
        d = datetime.date.fromisoformat(str(iso))
    except Exception:
        return str(iso)
    return "%d/%d" % (d.day, d.month)


def settimana(fine, giorni=7):
    f = datetime.date.fromisoformat(fine)
    return (f - datetime.timedelta(days=giorni - 1)).isoformat(), f.isoformat()


def totali(tok, inizio, fine):
    d, err = C.gsc(tok, BASE + "/searchAnalytics/query",
                   {"startDate": inizio, "endDate": fine, "rowLimit": 1})
    if err or not d:
        return None, err
    r = (d.get("rows") or [{}])[0]
    return {"clic": r.get("clicks", 0), "impressioni": r.get("impressions", 0),
            "ctr": round((r.get("ctr", 0) or 0) * 100, 2), "posizione": round(r.get("position", 0) or 0, 1)}, None


RADICE_SITO = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                           "public_html")


def ultimo_controllo_di_oggi():
    """L'esito del controllo settimanale di oggi, se c'e' gia' nello storico.

    Serve all'unica email del lunedi': il resoconto in cima e' quello del controllo girato
    poco prima. Se il controllo non e' girato, o e' di un altro giorno, torna `None` e l'email
    dichiara che il resoconto manca invece di mostrarne uno vecchio.
    """
    percorso = os.path.join(C.STATO, "storico.jsonl")
    if not os.path.exists(percorso):
        return None
    ultimo = None
    with open(percorso, encoding="utf-8") as f:
        for riga in f:
            if not riga.strip():
                continue
            try:
                d = json.loads(riga)
            except Exception:
                continue
            if d.get("tipo") == "settimanale" and d.get("data") == C.oggi():
                ultimo = d
    return ultimo


def mostra_occasioni():
    """`--occasioni`: le occasioni che si possono proporre oggi, da dare in pasto alla sessione.

    La sessione legge la pagina indicata, scrive la frase con le parole del sito e la voce di
    Valentina, e la ripassa a `--proponi`: il testo lo scrive lei, i freni li tiene Python.
    """
    try:
        tok = C.token(AMBITO)
    except Exception as e:
        print(json.dumps({"errore": "Search Console non raggiungibile: %s" % e}))
        return 1
    righe_gsc, note = O.raccogli(tok)
    if note:
        # Search Console muta non vuol dire «niente da proporre»: non si tocca niente
        print(json.dumps({"errore": note[0], "occasioni": []}, ensure_ascii=False))
        return 1
    trovate = O.occasioni(righe_gsc, RADICE_SITO)
    registro = P.leggi_registro()
    scelte = P.da_proporre(trovate, registro, C.oggi())
    for o in scelte:
        f = E.file_locale(o["pagina"], RADICE_SITO)
        o["file"] = os.path.relpath(f, os.path.dirname(RADICE_SITO)) if f else None
    print(json.dumps({"occasioni": scelte, "quante_in_tutto": len(trovate)},
                     ensure_ascii=False, indent=1))
    return 0


def proponi():
    """`--proponi`: i candidati scritti dalla sessione diventano proposte, email e file."""
    try:
        candidati = json.load(sys.stdin)
    except Exception as e:
        print(json.dumps({"errore": "candidati illeggibili: %s" % e}))
        return 1
    r = E.componi_proposte(candidati, C.oggi(), RADICE_SITO)
    esito = ultimo_controllo_di_oggi()
    oggetto, corpo = M.email_settimanale(r["proposte"], r["gettoni"], esito)
    print(json.dumps({"oggetto": oggetto, "corpo": corpo,
                      "da_caricare": r["da_caricare"], "note": r["note"],
                      "proposte": [p["ident"] for p in r["proposte"]],
                      "resoconto_in_cima": esito is not None},
                     ensure_ascii=False, indent=1))
    return 0


def solo_email():
    """`--email`: l'unica email col solo resoconto, quando non c'e' niente da proporre.

    Serve perche' l'email del lunedi' parte sempre, anche nelle settimane senza proposte: il
    resoconto di quello che ho analizzato c'e' comunque.
    """
    esito = ultimo_controllo_di_oggi()
    oggetto, corpo = M.email_settimanale([], {}, esito)
    print(json.dumps({"oggetto": oggetto, "corpo": corpo, "da_caricare": [], "note": [],
                      "proposte": [], "resoconto_in_cima": esito is not None},
                     ensure_ascii=False, indent=1))
    return 0


def main():
    if "--occasioni" in sys.argv:
        return mostra_occasioni()
    if "--proponi" in sys.argv:
        return proponi()
    if "--email" in sys.argv:
        return solo_email()

    if C.fermo():
        print(json.dumps({"data": C.oggi(), "tipo": "settimanale", "fermo": True,
                          "problemi": [], "note": [], "righe": [
                              "FERMO: c'e' il file agente-indicizzazione/stato/ferma%s. "
                              "Non ho toccato niente."
                              % ((" (" + C.motivo_fermo() + ")") if C.motivo_fermo() else "")]},
                         ensure_ascii=False, indent=1))
        return 0

    problemi, note, righe = [], [], []
    try:
        tok = C.token(AMBITO)
    except Exception as e:
        print(json.dumps({"data": C.oggi(), "tipo": "settimanale",
                          "problemi": [("alta", "Search Console non raggiungibile", str(e))]},
                         ensure_ascii=False))
        return 1

    pagine, errore = C.leggi_sitemap()
    if errore:
        problemi.append(("alta", "Sitemap non leggibile", errore)); pagine = {}

    # ------------------------------------------------- 1. ogni pagina, indicizzata o no
    indicizzate, fuori = [], []
    for u in sorted(pagine):
        d, err = C.gsc(tok, "https://searchconsole.googleapis.com/v1/urlInspection/index:inspect",
                       {"inspectionUrl": u, "siteUrl": C.GSC})
        if err:
            note.append("Ispezione di %s: %s" % (u, err)); continue
        ris = d.get("inspectionResult", {})
        idx = ris.get("indexStatusResult", {})
        stato = idx.get("coverageState", "?")
        voce = {"url": u, "verdetto": idx.get("verdict"), "stato": stato,
                "ultima_lettura": (idx.get("lastCrawlTime") or "")[:10],
                "canonical_google": idx.get("googleCanonical"),
                "canonical_nostro": idx.get("userCanonical"),
                "mobile": (ris.get("mobileUsabilityResult") or {}).get("verdict")}
        if idx.get("verdict") == "PASS" and "indexed" in stato.lower() and "not indexed" not in stato.lower():
            indicizzate.append(voce)
        else:
            perche, cosa = SPIEGAZIONI.get(stato, ("Motivo non fra quelli noti.",
                                                   "Da guardare a mano in Search Console."))
            voce["perche"], voce["cosa_fare"] = perche, cosa
            if voce["canonical_google"] and voce["canonical_nostro"] and \
               voce["canonical_google"] != voce["canonical_nostro"]:
                voce["cosa_fare"] += (" Attenzione: Google usa come canonical %s mentre noi indichiamo %s."
                                      % (voce["canonical_google"], voce["canonical_nostro"]))
            fuori.append(voce)

    righe.append("Indicizzazione: %d pagine su %d sono su Google." % (len(indicizzate), len(pagine)))
    if fuori:
        problemi.append(("alta" if len(fuori) > len(pagine) / 3 else "media",
                         "%d pagine non sono indicizzate" % len(fuori),
                         "\n".join("%s\n    %s\n    -> %s" % (v["url"], v["perche"], v["cosa_fare"])
                                   for v in fuori)))

    # usabilita' mobile, dalla stessa ispezione
    male = [v["url"] for v in indicizzate + fuori if v.get("mobile") not in (None, "PASS", "VERDICT_UNSPECIFIED")]
    if male:
        problemi.append(("media", "%d pagine con problemi di usabilita' mobile" % len(male),
                         "\n".join(male)))

    # ------------------------------------------------- 2. sitemap inviata
    d, err = C.gsc(tok, BASE + "/sitemaps")
    if err:
        note.append("Elenco sitemap: %s" % err)
    else:
        for s in d.get("sitemap", []):
            e, a = int(s.get("errors", 0)), int(s.get("warnings", 0))
            inviati = sum(int(c.get("submitted", 0)) for c in s.get("contents", []))
            righe.append("Sitemap %s: %d indirizzi, %d errori, %d avvisi, ultima lettura %s."
                         % (s.get("path", "?"), inviati, e, a, (s.get("lastDownloaded") or "")[:10]))
            if e:
                problemi.append(("alta", "La sitemap ha %d errori" % e, s.get("path", "")))
            if inviati and len(pagine) and inviati != len(pagine):
                note.append("Google ha letto %d indirizzi, la sitemap online ne ha %d: "
                            "probabilmente non l'ha ancora riletta." % (inviati, len(pagine)))

    # ------------------------------------------------- 3. Core Web Vitals
    cwv = {}
    for prova in ["/", "/scooter-elettrico-anziani-prezzi/"]:
        indirizzo = ("https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url=%s&strategy=mobile"
                     % urllib.parse.quote(C.SITO + prova, safe=""))
        c, _, t = C.scarica(indirizzo, timeout=90)
        if c == 429:          # senza chiave API la quota e' piccola: si riprova una volta
            time.sleep(35)
            c, _, t = C.scarica(indirizzo, timeout=90)
        if c != 200:
            note.append("PageSpeed per %s: codice %s%s" % (prova, c,
                        " (quota esaurita: si puo' aggiungere una chiave API gratuita)" if c == 429 else ""))
            continue
        try:
            d = json.loads(t)
        except Exception:
            note.append("PageSpeed per %s: risposta illeggibile" % prova); continue
        campo = d.get("loadingExperience", {}).get("metrics", {})
        lab = d.get("lighthouseResult", {}).get("audits", {})
        cwv[prova] = {
            "da_utenti_reali": {k: v.get("category") for k, v in campo.items()} or
                               "nessun dato: troppe poche visite perche' Google ne raccolga",
            "in_laboratorio": {
                "LCP": (lab.get("largest-contentful-paint") or {}).get("displayValue"),
                "CLS": (lab.get("cumulative-layout-shift") or {}).get("displayValue"),
                "TBT": (lab.get("total-blocking-time") or {}).get("displayValue"),
            }}
        brutti = [k for k, v in campo.items() if v.get("category") == "SLOW"]
        if brutti:
            problemi.append(("media", "Core Web Vitals lenti su %s" % prova, ", ".join(brutti)))
    if cwv:
        righe.append("Core Web Vitals misurati su %d pagine." % len(cwv))

    # ------------------------------------------------- 4. clic e impressioni
    # Search Console ha 2-3 giorni di ritardo: si guardano le settimane che finiscono 3 giorni fa
    fine = (datetime.date.today() - datetime.timedelta(days=3)).isoformat()
    i1, f1 = settimana(fine)
    i0, f0 = settimana((datetime.date.fromisoformat(i1) - datetime.timedelta(days=1)).isoformat())
    a, e1 = totali(tok, i1, f1)
    b, e2 = totali(tok, i0, f0)
    andamento = None
    if a and b:
        def delta(x, y): return (round((x - y) / y * 100, 1) if y else None)
        andamento = {"settimana": [i1, f1], "precedente": [i0, f0], "ora": a, "prima": b,
                     "variazione_clic": delta(a["clic"], b["clic"]),
                     "variazione_impressioni": delta(a["impressioni"], b["impressioni"])}
        righe.append("Ricerca Google dal %s al %s: %d clic (%s) e %d impressioni (%s) rispetto "
                     "alla settimana prima, posizione media %s."
                     % (giorno_breve(i1), giorno_breve(f1),
                        a["clic"], per_cento(andamento["variazione_clic"]),
                        a["impressioni"], per_cento(andamento["variazione_impressioni"]),
                        str(a["posizione"]).replace(".", ",")))
        if andamento["variazione_clic"] is not None and andamento["variazione_clic"] <= -30:
            problemi.append(("media", "I clic da Google sono calati del %s%%" % abs(andamento["variazione_clic"]),
                             "Da %d a %d clic. Con numeri piccoli puo' essere rumore: "
                             "si guarda se il calo si ripete la settimana dopo." % (b["clic"], a["clic"])))
    else:
        note.append("Clic e impressioni non letti: %s" % (e1 or e2))

    esito = {"data": C.oggi(), "tipo": "settimanale", "pagine": len(pagine),
             "indicizzate": len(indicizzate), "non_indicizzate": fuori,
             "core_web_vitals": cwv, "andamento": andamento,
             "problemi": problemi, "note": note, "righe": righe}
    C.annota_storico(esito)
    print(json.dumps(esito, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
