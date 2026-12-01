# -*- coding: utf-8 -*-
"""Il freno: applica il testo approvato e controlla che la pagina non perda niente.

Due regole che reggono l'anti-obiettivo 3 («una pagina che perde quello che aveva»):

1. si applica il testo **scritto nella proposta**, byte per byte, nel punto indicato;
2. prima e dopo si conta quello che la pagina ha, e se qualcosa e' sparito non si applica.

Qui non si scrive su disco: `applica_testo` torna l'HTML nuovo e chi la chiama decide.
"""
import datetime, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comune as C
import proposte as P

PERDITA_PAROLE = 0.15    # oltre questa frazione di parole in meno, non si applica

# tag che un pezzo di testo proposto non puo' contenere: non sono aggiunte, sono altro
VIETATI = ("</body", "</html", "</head", "<script", "<style", "<iframe", "<meta", "<link ")


# ---------------------------------------------------------------- inventario
def parole_visibili(html):
    """Quante parole vede un lettore: senza script, stili, commenti e tag."""
    t = re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->", " ", html, flags=re.S | re.I)
    t = re.sub(r"<[^>]+>", " ", t)
    return len(re.findall(r"[0-9a-zA-Zàèéìòùá-ÿ]+", t))


def inventario(html):
    """Quello che la pagina ha, e che non deve sparire."""
    titolo = re.search(r"<title[^>]*>(.*?)</title>", html, re.S | re.I)
    canonical = re.search(r'<link[^>]+rel=["\']canonical["\'][^>]*>', html, re.I)
    indirizzo = None
    if canonical:
        h = re.search(r'href=["\']([^"\']*)["\']', canonical.group(0), re.I)
        indirizzo = h.group(1) if h else None
    noindex = False
    for m in re.finditer(r'<meta[^>]+name=["\']robots["\'][^>]*>', html, re.I):
        c = re.search(r'content=["\']([^"\']*)["\']', m.group(0), re.I)
        if c and "noindex" in c.group(1).lower():
            noindex = True
    return {
        "titolo": titolo.group(1).strip() if titolo else None,
        "h1": [re.sub(r"<[^>]+>", "", h).strip()
               for h in re.findall(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)],
        "link": len(re.findall(r"<a\s[^>]*href=", html, re.I)),
        "immagini": len(re.findall(r"<img\s", html, re.I)),
        "dati_strutturati": len(re.findall(r'<script[^>]+application/ld\+json', html, re.I)),
        "canonical": indirizzo,
        "noindex": noindex,
        "parole": parole_visibili(html),
    }


def perdite(prima, dopo, tipo=None):
    """L'elenco di quello che si e' perso. Vuoto significa che si puo' applicare.

    `tipo` e' il tipo della modifica, e serve a distinguere il cambiamento voluto da quello
    accidentale: se la proposta e' un titolo nuovo, il titolo **deve** cambiare, e la perdita
    sarebbe che resti vuoto. Senza `tipo` ogni cambiamento di titolo e' una perdita.
    """
    a, b = inventario(prima), inventario(dopo)
    fuori = []
    if tipo == "titolo":
        if not (b["titolo"] or "").strip():
            fuori.append("il titolo e' rimasto vuoto")
    elif a["titolo"] != b["titolo"]:
        fuori.append("il titolo e' cambiato o sparito: era «%s», ora «%s»"
                     % (a["titolo"], b["titolo"]))
    if a["h1"] != b["h1"]:
        fuori.append("gli h1 sono cambiati: erano %s, ora %s" % (a["h1"], b["h1"]))
    for campo, nome in (("link", "link"), ("immagini", "immagini"),
                        ("dati_strutturati", "blocchi di dati strutturati")):
        if b[campo] < a[campo]:
            fuori.append("%d %s in meno (erano %d)" % (a[campo] - b[campo], nome, a[campo]))
    if a["canonical"] != b["canonical"]:
        fuori.append("il canonical e' cambiato o sparito: era «%s», ora «%s»"
                     % (a["canonical"], b["canonical"]))
    if b["noindex"] and not a["noindex"]:
        fuori.append("e' comparso un noindex: la pagina direbbe a Google di ignorarla")
    if a["parole"]:
        persa = (a["parole"] - b["parole"]) / a["parole"]
        if persa > PERDITA_PAROLE:
            fuori.append("il %d%% delle parole e' sparito (da %d a %d), oltre il %d%% ammesso"
                         % (round(persa * 100), a["parole"], b["parole"],
                            round(PERDITA_PAROLE * 100)))
    return fuori


# ---------------------------------------------------------------- dove sta l'ancora
def _zone_testata(html):
    """Gli intervalli di HTML in cui un titolo o una descrizione possono stare piu' volte:
    il contenuto di `<title>` e ogni tag `<meta>` (description, og:title, twitter:description...)."""
    zone = []
    for m in re.finditer(r"<title[^>]*>.*?</title>", html, re.S | re.I):
        zone.append((m.start(), m.end()))
    for m in re.finditer(r"<meta\s[^>]*>", html, re.I):
        zone.append((m.start(), m.end()))
    return zone


def occorrenze(html, punto):
    """(quante in tutto, quante dentro title/meta). Serve a capire se un titolo che compare
    tre volte sia il titolo ripetuto in og: e twitter: — e allora si sostituisce in tutte e
    tre, perche' devono restare uguali — o una frase che vive anche nel testo della pagina."""
    zone = _zone_testata(html)
    tutte = dentro = 0
    i = html.find(punto)
    while i >= 0:
        tutte += 1
        if any(a <= i and i + len(punto) <= b for a, b in zone):
            dentro += 1
        i = html.find(punto, i + 1)
    return tutte, dentro


# ---------------------------------------------------------------- applicare
def testo_ben_formato(testo):
    """Vero se il pezzo proposto e' un'aggiunta e non qualcosa d'altro.

    Niente tag che chiudono la pagina (porterebbero via tutto quello che viene dopo), niente
    script, stili o iframe: una proposta aggiunge parole, non comportamenti.
    """
    basso = testo.lower()
    for v in VIETATI:
        if v in basso:
            return False, "il testo contiene «%s», che non e' un'aggiunta di parole" % v.strip("<")
    aperti = re.findall(r"<([a-zA-Z][a-zA-Z0-9]*)(?=[\s>/])", testo)
    chiusi = re.findall(r"</([a-zA-Z][a-zA-Z0-9]*)\s*>", testo)
    vuoti = {"br", "img", "hr", "input", "source", "wbr"}
    conta = {}
    for t in aperti:
        if t.lower() not in vuoti:
            conta[t.lower()] = conta.get(t.lower(), 0) + 1
    for t in chiusi:
        conta[t.lower()] = conta.get(t.lower(), 0) - 1
    sbilanciati = [t for t, n in conta.items() if n != 0]
    if sbilanciati:
        return False, "i tag %s non sono chiusi nel testo proposto" % ", ".join(sorted(sbilanciati))
    return True, ""


def applica_testo(html, proposta):
    """Torna (html nuovo, "") oppure (None, motivo)."""
    # 1. la pagina deve essere ancora quella su cui era stata fatta la proposta
    attesa = proposta.get("impronta_pagina")
    if attesa and P.impronta_testo(html) != attesa:
        return None, ("La pagina e' cambiata da quando e' stata fatta la proposta: "
                      "qualcuno l'ha modificata a mano. Non si sovrascrive.")

    testo, punto, tipo = proposta.get("testo", ""), proposta.get("punto", ""), proposta.get("tipo")
    if tipo not in P.TIPI:
        return None, "Tipo di modifica non previsto: %s." % tipo

    # 2. le cifre si ricontrollano qui: non si fida di quello che dice la proposta
    ok, numeri = P.cifre_ammesse(testo, html)
    if not ok:
        return None, "Il testo contiene cifre che non si scrivono (%s)." % ", ".join(numeri)

    ok, motivo = testo_ben_formato(testo)
    if not ok:
        return None, motivo

    if tipo in ("titolo", "meta-description"):
        tutte, dentro = occorrenze(html, punto)
        if tutte == 0:
            return None, "Il testo da sostituire non si trova piu' nella pagina."
        if dentro < tutte:
            return None, ("Il testo da sostituire compare %d volte, e %d di queste sono nel "
                          "corpo della pagina e non fra titolo e meta: non si sostituisce."
                          % (tutte, tutte - dentro))
        # title, og: e twitter: devono restare uguali fra loro: si cambiano tutte e tre
        nuovo = html.replace(punto, testo)
    else:
        quante = html.count(punto)
        if quante == 0:
            return None, "Il punto d'inserimento non si trova piu' nella pagina."
        if quante > 1:
            return None, ("Il punto d'inserimento compare %d volte: non si indovina quale."
                          % quante)
        riga = P.riga_del_punto(html, punto)
        if riga and P.cifre(riga):
            return None, ("La riga dove andrebbe inserito contiene cifre (%s): "
                          "quelle righe non si toccano." % ", ".join(P.cifre(riga)))
        # il testo va subito prima dell'ancora, cosi' l'ancora resta intera
        rientro = re.match(r"[ \t]*", punto).group(0)
        nuovo = html.replace(punto, rientro + testo.strip() + "\n" + punto, 1)

    guai = perdite(html, nuovo, tipo)
    if guai:
        return None, "La modifica farebbe perdere qualcosa alla pagina: " + "; ".join(guai)
    return nuovo, ""


# ---------------------------------------------------------------- cosa eseguire oggi
def _ultimo_per_ident(proposte_aperte):
    return {p["ident"]: p for p in proposte_aperte if p.get("ident")}


def _validi(proposte_aperte, esiti, oggi, risposta):
    per_ident = _ultimo_per_ident(proposte_aperte)
    fuori, note, visti = [], [], set()
    for e in esiti:
        ident = e.get("ident")
        if ident in visti:
            continue
        p = per_ident.get(ident)
        if not p:
            note.append("Esito per una proposta che non e' nel registro: %s." % ident)
            continue
        if e.get("impronta") != p.get("impronta"):
            note.append("Esito con impronta diversa da quella della proposta %s: ignorato."
                        % ident)
            continue
        if p.get("stato") not in ("proposta", "approvata"):
            note.append("La proposta %s e' gia' «%s»: non si riapplica."
                        % (ident, p.get("stato")))
            continue
        scadenza = p.get("scadenza")
        quando = e.get("quando") or oggi
        if scadenza and quando > scadenza:
            note.append("Risposta arrivata il %s, oltre la scadenza del %s: proposta %s scaduta."
                        % (quando, scadenza, ident))
            continue
        if e.get("risposta") != risposta:
            continue
        visti.add(ident)
        fuori.append(p)
    return fuori, note


def pronte(proposte_aperte, esiti, oggi):
    """Le proposte approvate da eseguire oggi, e le note su quelle scartate."""
    return _validi(proposte_aperte, esiti, oggi, "si")


def da_scartare(proposte_aperte, esiti, oggi):
    """Le proposte a cui Maurizio ha detto no: si segnano e non si ripropongono mai piu'."""
    return _validi(proposte_aperte, esiti, oggi, "no")[0]


def scadute(proposte_aperte, oggi):
    """Gli ident delle proposte aperte il cui gettone e' scaduto senza risposta."""
    return P.da_scadere(proposte_aperte, oggi)
