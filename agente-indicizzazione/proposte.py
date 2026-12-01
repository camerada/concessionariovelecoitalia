# -*- coding: utf-8 -*-
"""Dall'occasione alla proposta: una modifica a una pagina, scritta per intero.

Una proposta e' il contratto fra l'agente e Maurizio: porta il testo **esatto** da aggiungere e
il punto **esatto** dove va. Quello che va online e' questo testo, byte per byte, non una nuova
generazione al momento dell'esecuzione.

`prepara` non inventa il testo: lo controlla. Il testo lo scrive chi compone la proposta, con le
parole del sito; qui si verifica che sia ammissibile, e in caso contrario si dice perche'.
"""
import datetime, hashlib, html as modulo_html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comune as C
import occasioni as O

# quello che si puo' proporre, e nient'altro
TIPI = ("paragrafo", "domanda-risposta", "sottotitolo", "titolo", "meta-description",
        "link-interno", "alt-immagine")

# le unita' che fanno di un numero un prezzo o un dato tecnico.
# Due elenchi perche' il confine di parola si comporta in modo diverso: dopo «kg» serve
# (\b), dopo «€» no, perche' il simbolo non e' un carattere di parola e in «2.200 €.» il
# confine non ci sarebbe mai. Le piu' lunghe prima: «km/h» va cercata prima di «km».
UNITA_PAROLA = ("euro", "eur", "km/h", "kmh", "km", "kg", "cm", "mm", "metri", "metro",
                "kW", "Ah", "W", "V", "A", "ore", "ora", "gradi", "anni", "anno", "mesi",
                "mese", "giorni", "giorno", "settimane", "settimana", "minuti", "minuto", "h")
UNITA_SIMBOLO = ("€", "%", "°")

CIFRA_CON_UNITA = re.compile(
    r"(\d+(?:[.,]\d+)*)\s*(?:(?:%s)\b|(?:%s))"
    % ("|".join(UNITA_PAROLA), "|".join(re.escape(u) for u in UNITA_SIMBOLO)), re.I)

GIORNI_GETTONE = 7       # quanto vive una proposta prima di scadere
GIORNI_QUARANTENA = 28   # una pagina applicata non si ritocca per questo tempo
QUANTE = 3               # al massimo tre proposte per email

REGISTRO = os.path.join(C.STATO, "proposte.jsonl")


# ---------------------------------------------------------------- la regola sulle cifre
def in_chiaro(testo):
    """Il testo con le entita' HTML sciolte e i tag via.

    Senza questo passaggio «2.200 &euro;» non sembra un prezzo, perche' fra il numero e la
    parola «euro» c'e' una «&»: una proposta con un prezzo scritto con le entita' passerebbe
    tutti i controlli. Succede davvero, perche' sul sito gli euro si scrivono cosi'.
    """
    return modulo_html.unescape(re.sub(r"<[^>]+>", " ", testo))


def cifre(testo):
    """I numeri del testo, come stringhe intere: «2.200», «4», «116»."""
    return re.findall(r"\d+(?:[.,]\d+)*", in_chiaro(testo))


def con_unita(testo):
    """I numeri seguiti da un'unita' di misura o da una valuta: prezzi e dati tecnici.

    Sono quelli che il progetto chiama «cifre» e che l'agente non tocca: prezzi, peso, autonomia,
    portata, tempi. «4 ruote» non e' uno di questi, perche' «ruote» non e' un'unita'.
    """
    return CIFRA_CON_UNITA.findall(in_chiaro(testo))


def cifre_ammesse(testo, pagina_html):
    """Vero se nel testo non c'e' nessuna cifra che l'agente non deve scrivere.

    Due condizioni, tutte e due necessarie:
    1. nessun numero accompagnato da un'unita' o da una valuta. Un prezzo o un dato tecnico non
       si scrive **mai**, nemmeno ripetendo quello che la pagina dice gia': se un giorno il
       prezzo cambia, la frase aggiunta dall'agente diventa il secondo posto dove vive il
       numero vecchio, e l'agente avrebbe scritto su un prezzo;
    2. ogni altro numero deve essere gia' su quella pagina, cioe' essere un dato confermato.
       Cosi' «4 ruote» passa, perche' la pagina lo dice gia', e un numero inventato no.

    Chi viene fermato lo viene a sapere con il numero in mano: la cifra la scrive Maurizio.
    """
    unita = con_unita(testo)
    if unita:
        return False, unita
    presenti = set(cifre(pagina_html))
    nuove = [n for n in cifre(testo) if n not in presenti]
    return (not nuove), nuove


def riga_del_punto(pagina_html, punto):
    """La riga di HTML in cui si trova `punto`, per guardare se contiene cifre."""
    indice = pagina_html.find(punto)
    if indice < 0:
        return None
    inizio = pagina_html.rfind("\n", 0, indice) + 1
    fine = pagina_html.find("\n", indice)
    return pagina_html[inizio:fine if fine >= 0 else len(pagina_html)]


# ---------------------------------------------------------------- impronte
def impronta(proposta):
    """Sha256 di quello a cui il si' resta legato: query, pagina, tipo, testo, punto."""
    pezzi = [proposta.get("query", ""), proposta.get("pagina", ""), proposta.get("tipo", ""),
             proposta.get("testo", ""), proposta.get("punto", "")]
    return hashlib.sha256("\u0000".join(pezzi).encode("utf-8")).hexdigest()


def impronta_testo(testo):
    return hashlib.sha256(testo.encode("utf-8")).hexdigest()


# ---------------------------------------------------------------- preparare una proposta
def prepara(occasione, pagina_html, testo, tipo, punto, oggi):
    """Torna (proposta, motivo). La proposta e' None quando non si puo' fare, e il motivo lo dice."""
    percorso = occasione["pagina"].replace(C.SITO, "") or "/"

    if percorso in O.ESCLUSE:
        return None, "E' una pagina legale: la cambia solo una persona."
    if tipo not in TIPI:
        return None, "Tipo di modifica non previsto: %s." % tipo
    if not testo.strip():
        return None, "Il testo della proposta e' vuoto."

    ok, numeri = cifre_ammesse(testo, pagina_html)
    if not ok:
        if con_unita(testo):
            return None, ("Il testo contiene un prezzo o un dato tecnico (%s). Quelli non si "
                          "scrivono mai, nemmeno ripetendo quello che la pagina dice gia': "
                          "li scrive Maurizio." % ", ".join(numeri))
        return None, ("Servirebbe una cifra nuova (%s) che su questa pagina non c'e'. "
                      "La scrive Maurizio: l'agente non propone numeri." % ", ".join(numeri))

    if tipo in ("titolo", "meta-description"):
        if punto not in pagina_html:
            return None, "Il tag da sostituire non si trova nella pagina."
    else:
        quante = pagina_html.count(punto)
        if quante == 0:
            return None, "Il punto d'inserimento non si trova nella pagina."
        if quante > 1:
            return None, ("Il punto d'inserimento compare %d volte: non si indovina quale. "
                          "Serve un'ancora piu' precisa." % quante)
        riga = riga_del_punto(pagina_html, punto)
        if riga and cifre(riga):
            return None, ("La riga dove andrebbe inserito contiene cifre (%s): quelle righe "
                          "non si toccano." % ", ".join(cifre(riga)))

    # una proposta che non aggiunge la parola cercata non serve a niente
    mancanti = occasione.get("mancanti") or []
    if mancanti:
        aggiunte = set(O.parole(testo))
        if not any(O.normalizza(m) in aggiunte for m in mancanti):
            return None, ("Il testo non nomina nessuna delle parole cercate (%s): "
                          "la proposta non chiuderebbe la distanza." % ", ".join(mancanti))

    riga = riga_del_punto(pagina_html, punto) or ""
    p = {
        "ident": "", "data": oggi,
        "query": occasione["query"], "pagina": occasione["pagina"],
        "impressioni": occasione.get("impressioni", 0), "clic": occasione.get("clic", 0),
        "posizione": occasione.get("posizione", 0), "gruppo": occasione.get("gruppo", []),
        "mancanti": mancanti,
        "tipo": tipo, "testo": testo, "punto": punto,
        # il testo va subito PRIMA dell'ancora, cosi' l'ancora resta intera: il confronto
        # leggibile deve mostrarlo nello stesso ordine in cui finira' nella pagina
        "prima": riga.strip(),
        "dopo": (testo.strip() + "\n" + riga.strip()) if tipo not in ("titolo", "meta-description")
                else testo.strip(),
        "impronta_pagina": impronta_testo(pagina_html),
        "scadenza": (datetime.date.fromisoformat(oggi)
                     + datetime.timedelta(days=GIORNI_GETTONE)).isoformat(),
        "stato": "proposta", "motivo": "",
    }
    p["impronta"] = impronta(p)
    p["ident"] = "%s-%s" % (oggi, p["impronta"][:8])
    return p, ""


# ---------------------------------------------------------------- registro
def leggi_registro(percorso=None):
    """Le voci del registro, in ordine di tempo. Una riga rotta si salta, non fa cadere tutto."""
    percorso = percorso or REGISTRO
    if not os.path.exists(percorso):
        return []
    voci = []
    with open(percorso, encoding="utf-8") as f:
        for riga in f:
            if not riga.strip():
                continue
            try:
                voci.append(json.loads(riga))
            except Exception:
                continue
    return voci


def annota(voce, percorso=None):
    percorso = percorso or REGISTRO
    os.makedirs(os.path.dirname(percorso), exist_ok=True)
    with open(percorso, "a", encoding="utf-8") as f:
        f.write(json.dumps(voce, ensure_ascii=False, sort_keys=True) + "\n")


def aggiorna_stato(ident, stato, percorso=None, motivo=""):
    """Aggiunge una riga nuova con lo stato nuovo: il registro non si riscrive, si accumula."""
    voci = [v for v in leggi_registro(percorso) if v.get("ident") == ident]
    if not voci:
        return False
    nuova = dict(voci[-1])
    nuova["stato"] = stato
    nuova["motivo"] = motivo
    nuova["quando"] = datetime.date.today().isoformat()
    annota(nuova, percorso)
    return True


def stato_corrente(ident, registro):
    voci = [v for v in registro if v.get("ident") == ident]
    return voci[-1].get("stato") if voci else None


def ultime(registro):
    """L'ultima voce di ogni proposta: lo stato che vale adesso."""
    per_ident = {}
    for v in registro:
        if v.get("ident"):
            per_ident[v["ident"]] = v
    return list(per_ident.values())


# ---------------------------------------------------------------- cosa si propone oggi
def _giorni(da, a):
    return (datetime.date.fromisoformat(a) - datetime.date.fromisoformat(da)).days


def da_scadere(registro, oggi):
    """Gli ident delle proposte aperte il cui gettone e' scaduto.

    Lo decide il tempo, non il vuoto: se Search Console non risponde, le proposte aperte restano
    aperte.
    """
    fuori = []
    for v in ultime(registro):
        if v.get("stato") != "proposta":
            continue
        scadenza = v.get("scadenza")
        if scadenza and _giorni(scadenza, oggi) > 0:
            fuori.append(v["ident"])
    return fuori


def da_proporre(occasioni_trovate, registro, oggi, quante=QUANTE):
    """Le occasioni che si possono proporre oggi: le prime `quante`, una per pagina."""
    voci = ultime(registro)
    scartate = {(v.get("pagina"), v.get("query")) for v in voci if v.get("stato") == "scartata"}
    aperte = {(v.get("pagina"), v.get("query")) for v in voci if v.get("stato") == "proposta"}
    quarantena = {v.get("pagina") for v in voci if v.get("stato") == "applicata"
                  and _giorni(v.get("quando") or v.get("data"), oggi) < GIORNI_QUARANTENA}

    fuori, pagine_viste = [], set()
    for o in occasioni_trovate:
        chiave = (o["pagina"], o["query"])
        if chiave in scartate or chiave in aperte:
            continue
        if o["pagina"] in quarantena or o["pagina"] in pagine_viste:
            continue
        pagine_viste.add(o["pagina"])
        fuori.append(o)
        if len(fuori) >= quante:
            break
    return fuori
