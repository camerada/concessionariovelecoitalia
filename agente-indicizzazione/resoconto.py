# -*- coding: utf-8 -*-
"""Trasforma l'esito di un controllo nel testo del resoconto da mandare per email.

Uso:
    python3 -I agente-indicizzazione/giornaliero.py | python3 -I agente-indicizzazione/resoconto.py
    python3 -I agente-indicizzazione/resoconto.py --ultimo        (legge l'ultima riga dello storico)
    python3 -I agente-indicizzazione/resoconto.py --ultimo --html
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comune as C

ORDINE = {"alta": 0, "media": 1, "bassa": 2}
ETICHETTA = {"alta": "GRAVE", "media": "DA GUARDARE", "bassa": "MINORE"}


def ultimo_storico():
    p = os.path.join(C.STATO, "storico.jsonl")
    if not os.path.exists(p):
        sys.exit("Nessuno storico: lanciare prima un controllo.")
    with open(p, encoding="utf-8") as f:
        righe = [r for r in f if r.strip()]
    return json.loads(righe[-1])


def andamento_storico(tipo, quanti=6):
    """Le ultime righe dello storico dello stesso tipo, per vedere la tendenza."""
    p = os.path.join(C.STATO, "storico.jsonl")
    if not os.path.exists(p):
        return []
    fuori = []
    with open(p, encoding="utf-8") as f:
        for r in f:
            if not r.strip():
                continue
            try:
                d = json.loads(r)
            except Exception:
                continue
            if d.get("tipo") == tipo:
                fuori.append(d)
    return fuori[-quanti:]


def testo(e):
    tipo = "settimanale" if e.get("tipo") == "settimanale" else "giornaliero"
    problemi = sorted(e.get("problemi", []), key=lambda p: ORDINE.get(p[0], 9))
    r = []

    # --- in alto: va tutto bene o no
    if not problemi:
        r.append("TUTTO A POSTO")
        r.append("Nessun problema di indicizzazione trovato nel controllo %s del %s." % (tipo, e.get("data")))
    else:
        gravi = sum(1 for p in problemi if p[0] == "alta")
        r.append("DA SISTEMARE: %d %s%s" % (len(problemi), "problema" if len(problemi) == 1 else "problemi",
                                            (", di cui %d grave/i" % gravi) if gravi else ""))
        r.append("Controllo %s del %s." % (tipo, e.get("data")))
        r.append("")
        for i, (grav, titolo, dettaglio) in enumerate(problemi, 1):
            r.append("%d. [%s] %s" % (i, ETICHETTA.get(grav, grav.upper()), titolo))
            for riga in str(dettaglio).split("\n"):
                r.append("   " + riga.strip() if riga.strip() else "")
            r.append("")

    # --- il quadro
    r.append("")
    r.append("--- IL QUADRO ---")
    for riga in e.get("righe", []):
        r.append("- " + riga)

    # --- dettagli del settimanale
    if e.get("tipo") == "settimanale":
        a = e.get("andamento")
        if a:
            r.append("")
            r.append("--- RICERCA GOOGLE ---")
            r.append("Settimana %s - %s contro %s - %s:" % (a["settimana"][0], a["settimana"][1],
                                                            a["precedente"][0], a["precedente"][1]))
            r.append("  clic:        %4d  (prima %d, %s%%)" % (a["ora"]["clic"], a["prima"]["clic"], a["variazione_clic"]))
            r.append("  impressioni: %4d  (prima %d, %s%%)" % (a["ora"]["impressioni"], a["prima"]["impressioni"], a["variazione_impressioni"]))
            r.append("  posizione media: %s" % a["ora"]["posizione"])
        cwv = e.get("core_web_vitals") or {}
        if cwv:
            r.append("")
            r.append("--- VELOCITA' (CORE WEB VITALS) ---")
            for pag, d in cwv.items():
                r.append("  %s" % pag)
                r.append("    da utenti reali: %s" % (d["da_utenti_reali"] if isinstance(d["da_utenti_reali"], str)
                                                      else ", ".join("%s %s" % (k, v) for k, v in d["da_utenti_reali"].items())))
                r.append("    in laboratorio:  %s" % ", ".join("%s %s" % (k, v) for k, v in d["in_laboratorio"].items() if v))

    # --- andamento nel tempo
    storia = andamento_storico(e.get("tipo", "giornaliero"))
    if len(storia) > 1:
        r.append("")
        r.append("--- COME ANDAVA PRIMA ---")
        for d in storia:
            n = len(d.get("problemi", []))
            if d.get("tipo") == "settimanale":
                r.append("  %s  %d pagine indicizzate su %d, %d problemi"
                         % (d.get("data"), d.get("indicizzate", 0), d.get("pagine", 0), n))
            else:
                r.append("  %s  %d pagine, %d nuove, %d problemi"
                         % (d.get("data"), d.get("pagine", 0), len(d.get("nuove", [])), n))

    if e.get("note"):
        r.append("")
        r.append("--- NOTE TECNICHE ---")
        for n in e["note"]:
            r.append("  - " + str(n))

    r.append("")
    r.append("")
    r.append("Nessuna modifica e' stata fatta al sito: questo agente guarda e basta.")
    r.append("Storico completo: agente-indicizzazione/stato/storico.jsonl nel repository.")
    return "\n".join(r)


def oggetto(e):
    problemi = e.get("problemi", [])
    tipo = "settimanale" if e.get("tipo") == "settimanale" else "giornaliero"
    if not problemi:
        return "Veleco - indicizzazione %s: tutto a posto" % tipo
    gravi = sum(1 for p in problemi if p[0] == "alta")
    return "Veleco - indicizzazione %s: %d da sistemare%s" % (
        tipo, len(problemi), (" (%d grave/i)" % gravi) if gravi else "")


def main():
    if "--ultimo" in sys.argv:
        e = ultimo_storico()
    else:
        e = json.load(sys.stdin)
    if "--oggetto" in sys.argv:
        print(oggetto(e)); return
    if "--html" in sys.argv:
        corpo = testo(e).replace("&", "&amp;").replace("<", "&lt;")
        print("<pre style=\"font-family:ui-monospace,Menlo,Consolas,monospace;font-size:13px;"
              "line-height:1.55;white-space:pre-wrap;color:#1b2b28;\">%s</pre>" % corpo)
        return
    print(testo(e))


if __name__ == "__main__":
    main()
