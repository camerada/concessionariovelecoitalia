# -*- coding: utf-8 -*-
"""L'email delle proposte: quella con i pulsanti.

Il criterio di Maurizio e' «basta che mi spieghi cosa fa e se ritengo lo approvo», quindi ogni
proposta ha in cima una riga che dice cosa fa, poi i numeri della ricerca, poi il testo esatto
che andrebbe sulla pagina, e sotto il pulsante che apre la pagina di conferma.

Il gettone in chiaro vive solo qui e nel link: nel registro va la sua impronta.
"""
import datetime, hashlib, html as modulo_html, json, os, re, secrets, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comune as C

A_CHI = "info@camecomunicazione.it"

# i colori della testata del sito, sobri e leggibili anche dove le immagini sono spente
VERDE = "#1b6b4f"
GRIGIO = "#5b6b67"
INCHIOSTRO = "#1b2b28"
CARTA = "#f4f6f5"

COSA_FA = {
    "paragrafo": "Aggiunge un paragrafo alla pagina.",
    "domanda-risposta": "Aggiunge una domanda con la sua risposta fra le domande frequenti.",
    "sottotitolo": "Aggiunge un sottotitolo dentro la pagina.",
    "titolo": "Cambia il titolo della pagina, quello che si legge nei risultati di Google.",
    "meta-description": "Cambia la descrizione che Google mostra sotto il titolo.",
    "link-interno": "Aggiunge un link da questa pagina a un'altra del sito.",
    "alt-immagine": "Aggiunge la descrizione di un'immagine, quella che leggono i non vedenti.",
}


# ---------------------------------------------------------------- gettoni
def gettone():
    """Un gettone usa-e-getta e la sua impronta. Il gettone non si salva mai da nessuna parte."""
    g = secrets.token_hex(16)
    return g, impronta_gettone(g)


def impronta_gettone(g):
    return hashlib.sha256(g.encode("utf-8")).hexdigest()


def collegamento(g):
    """L'indirizzo corto della pagina di conferma: niente parametri, solo il gettone.

    Prima era `/approva/?p=...&g=...&r=si`. Gmail, davanti a un link con una query lunga,
    ci mette davanti la sua pagina «Redirect Notice» invece di aprirlo (visto l'1/12/2026).
    `/ok/<gettone>` lo riscrive il server (`.htaccess`) su `/approva/index.php?g=<gettone>`:
    una riscrittura interna, non un redirect, quindi l'indirizzo nella barra resta questo.
    """
    return "%s/ok/%s" % (C.SITO, g)


def voce_di_registro(proposta, impronta_del_gettone):
    """La proposta come va annotata: con l'impronta del gettone, non col gettone."""
    voce = dict(proposta)
    voce["impronta_gettone"] = impronta_del_gettone
    return voce


def file_aperta(proposta, impronta_del_gettone):
    """(nome, contenuto) del file che tiene aperta la proposta sul server.

    Si chiama con l'impronta del gettone: chi ha il file non ha il gettone, e chi legge la
    cartella non puo' costruire un link valido. Dentro c'e' quello che la pagina di conferma deve
    rimostrare, cosi' il server non ha bisogno di sapere niente d'altro.
    """
    dati = {
        "ident": proposta["ident"], "impronta": proposta["impronta"],
        "scadenza": proposta["scadenza"], "query": proposta["query"],
        "pagina": proposta["pagina"], "tipo": proposta["tipo"],
        "cosa_fa": COSA_FA.get(proposta["tipo"], "Modifica la pagina."),
        "testo": proposta["testo"], "prima": proposta.get("prima", ""),
        "impressioni": proposta.get("impressioni", 0),
        "posizione": proposta.get("posizione", 0),
    }
    return ("%s.json" % impronta_del_gettone,
            json.dumps(dati, ensure_ascii=False, indent=1, sort_keys=True))


# ---------------------------------------------------------------- l'email
def _s(testo):
    """Scappa l'HTML: il testo della proposta si deve leggere, non interpretare."""
    return modulo_html.escape(str(testo), quote=True)


def leggibile(testo):
    """La frase come la leggera' chi apre la pagina: senza tag e con le entita' sciolte.

    Serve al criterio di Maurizio, «basta che mi spieghi cosa fa»: nell'email deve leggere la
    frase, non «c&rsquo;&egrave;». Il codice esatto resta sotto, per il verbale.
    """
    t = re.sub(r"<[^>]+>", " ", testo)
    t = modulo_html.unescape(t)
    return re.sub(r"\s+", " ", t).strip()


def _numero(x):
    """I numeri si scrivono all'italiana: 2,8 e non 2.8."""
    return str(x).replace(".", ",")


def _pulsante(indirizzo, etichetta, colore):
    """Una cella-pulsante.

    Il fondo si dichiara con l'attributo HTML `bgcolor`, non solo in CSS: Gmail butta via lo
    stile `background` dei collegamenti e teneva il `color:#ffffff` del testo, quindi il
    pulsante usciva bianco su bianco e non si vedeva (succede davvero, 1/12/2026). `bgcolor`
    e' HTML e nessun client lo tocca.
    """
    return ('<td bgcolor="%s" style="background-color:%s;border-radius:8px;" align="center">'
            '<a href="%s" style="display:block;color:#ffffff;text-decoration:none;'
            'font-weight:600;font-size:16px;padding:14px 26px;">%s</a></td>'
            % (colore, colore, _s(indirizzo), _s(etichetta)))


def _pulsanti(g, scadenza):
    """Un pulsante solo, piu' lo stesso indirizzo come link di testo.

    Il si' e il no stanno sulla pagina di conferma, non qui: due pulsanti nell'email
    porterebbero allo stesso indirizzo e direbbero una cosa falsa, perche' il clic non decide
    niente. Il link di testo e' la rete di sicurezza, se un client rovina anche il `bgcolor`.
    """
    u = collegamento(g)
    return ('<table role="presentation" cellpadding="0" cellspacing="0" border="0" '
            'style="margin:4px 0 0;"><tr>%s</tr></table>'
            '<p style="margin:12px 0 0;font-size:12px;color:%s;line-height:1.7;">'
            'Se il pulsante non si vede: '
            '<a href="%s" style="color:%s;font-weight:600;">guarda e decidi</a></p>'
            '<p style="margin:8px 0 0;font-size:12px;color:%s;">Il pulsante apre una pagina '
            'che ti rimostra la proposta e ti fa scegliere: s&igrave; o no si premono l&igrave;, '
            'quindi un clic da qui non cambia niente. Scade il %s.</p>'
            % (_pulsante(u, "Guarda e decidi", VERDE),
               GRIGIO, _s(u), VERDE, GRIGIO, _s(scadenza)))


def _indicizzazione(pagina):
    return "https://search.google.com/search-console/inspect?resource_id=%s&id=%s" % (
        urllib.parse.quote(C.GSC, safe=""), urllib.parse.quote(pagina, safe=""))


def _blocco(proposta, g):
    percorso = proposta["pagina"].replace(C.SITO, "") or "/"
    r = []
    r.append('<tr><td style="padding:22px 0 0;">')
    r.append('<div style="background:#ffffff;border:1px solid #dfe5e3;border-radius:10px;'
             'padding:20px;">')
    r.append('<p style="margin:0 0 4px;font-size:13px;color:%s;text-transform:uppercase;'
             'letter-spacing:.06em;">%s</p>' % (GRIGIO, _s(percorso)))
    r.append('<p style="margin:0 0 14px;font-size:18px;font-weight:600;color:%s;">'
             'Cosa fa: %s</p>' % (INCHIOSTRO, _s(COSA_FA.get(proposta["tipo"],
                                                             "Modifica la pagina."))))
    r.append('<p style="margin:0 0 14px;font-size:15px;color:%s;line-height:1.55;">'
             'Serve a farci trovare per <strong>%s</strong>: %s impressioni in %s giorni, '
             'posizione media %s, %s clic. %s</p>'
             % (INCHIOSTRO, _s(proposta["query"]), _s(proposta.get("impressioni", 0)),
                _s(28), _numero(proposta.get("posizione", 0)), _s(proposta.get("clic", 0)),
                ("La pagina non dice mai: %s." % _s(", ".join(proposta["mancanti"])))
                if proposta.get("mancanti") else ""))
    r.append('<p style="margin:0 0 6px;font-size:13px;color:%s;">Quello che si legger&agrave; '
             'sulla pagina:</p>' % GRIGIO)
    r.append('<p style="margin:0 0 14px;padding:12px 14px;background:%s;border-left:3px solid %s;'
             'border-radius:0 6px 6px 0;font-size:16px;line-height:1.6;color:%s;">%s</p>'
             % (CARTA, VERDE, INCHIOSTRO, _s(leggibile(proposta["testo"]))))
    r.append('<p style="margin:0 0 6px;font-size:12px;color:%s;">Il codice esatto che metto, '
             'byte per byte:</p>' % GRIGIO)
    r.append('<pre style="margin:0 0 16px;padding:10px;background:#ffffff;border:1px solid '
             '#dfe5e3;border-radius:6px;font-family:ui-monospace,Menlo,Consolas,monospace;'
             'font-size:12px;line-height:1.5;white-space:pre-wrap;color:%s;">%s</pre>'
             % (GRIGIO, _s(proposta["testo"])))
    if proposta.get("prima"):
        dove = ("Sostituisce" if proposta["tipo"] in ("titolo", "meta-description")
                else "Va subito prima di")
        r.append('<p style="margin:0 0 16px;font-size:12px;color:%s;">%s: '
                 '<code>%s</code></p>' % (GRIGIO, dove, _s(proposta["prima"][:120])))
    if g:
        r.append(_pulsanti(g, proposta["scadenza"]))
    else:
        r.append('<p style="margin:0;font-size:13px;color:%s;">Senza pulsanti: il gettone di '
                 'questa proposta non e\' stato preparato.</p>' % GRIGIO)
    r.append('</div></td></tr>')
    return "".join(r)


def oggetto_proposte(proposte):
    if not proposte:
        return "Veleco - niente da proporre questa settimana"
    if len(proposte) == 1:
        return "Veleco - 1 proposta da approvare: %s" % proposte[0]["query"]
    return "Veleco - %d proposte da approvare" % len(proposte)


def email_proposte(proposte, gettoni):
    """(oggetto, corpo HTML). `gettoni` e' {ident: gettone in chiaro}."""
    r = ['<!doctype html><html lang="it"><head><meta charset="utf-8">'
         '<meta name="viewport" content="width=device-width,initial-scale=1">'
         '</head><body style="margin:0;padding:0;background:%s;">' % CARTA]
    r.append('<table role="presentation" width="100%%" cellpadding="0" cellspacing="0" '
             'style="background:%s;padding:24px 12px;"><tr><td align="center">' % CARTA)
    # attenzione: questa riga non passa dal formattatore, quindi «%» si scrive una volta sola
    r.append('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" '
             'style="max-width:640px;font-family:-apple-system,BlinkMacSystemFont,'
             '\'Segoe UI\',Roboto,Helvetica,Arial,sans-serif;">')

    if not proposte:
        r.append('<tr><td style="background:#ffffff;border:1px solid #dfe5e3;border-radius:10px;'
                 'padding:22px;font-size:16px;color:%s;line-height:1.6;">'
                 "Questa settimana <strong>niente da proporre</strong>: non ho trovato "
                 "ricerche nuove da intercettare che non fossero gi&agrave; state proposte "
                 "o scartate.</td></tr>" % INCHIOSTRO)
    else:
        r.append('<tr><td style="font-size:20px;font-weight:700;color:%s;padding:0 0 6px;">'
                 '%d %s da approvare</td></tr>'
                 % (INCHIOSTRO, len(proposte),
                    "proposta" if len(proposte) == 1 else "proposte"))
        r.append('<tr><td style="font-size:15px;color:%s;line-height:1.6;">Ognuna aggiunge le '
                 'parole con cui la gente cerca. Niente prezzi e niente dati tecnici: quelli '
                 'restano come sono. Sul tuo s&igrave; faccio tutto io &mdash; modifico la '
                 'pagina, la pubblico e avviso i motori.</td></tr>' % GRIGIO)
        for p in proposte:
            r.append(_blocco(p, gettoni.get(p["ident"])))

        pagine, viste = [], set()
        for p in proposte:
            if p["pagina"] not in viste:
                viste.add(p["pagina"])
                pagine.append(p["pagina"])
        r.append('<tr><td style="padding:26px 0 0;font-size:15px;color:%s;line-height:1.7;">'
                 '<strong style="color:%s;">Da fare a mano, se vuoi.</strong><br>'
                 'Il clic su &laquo;Richiedi indicizzazione&raquo; di Google vuole il browser '
                 'aperto, quindi non lo posso fare io. Uno per pagina, dopo che la modifica '
                 '&egrave; online:<br>%s</td></tr>'
                 % (GRIGIO, INCHIOSTRO,
                    "<br>".join('<a href="%s" style="color:%s;">Richiedi indicizzazione per %s</a>'
                                % (_s(_indicizzazione(u)), VERDE,
                                   _s(u.replace(C.SITO, "") or "/")) for u in pagine)))

    r.append('<tr><td style="padding:24px 0 0;font-size:12px;color:%s;line-height:1.6;">'
             'Niente va online senza il tuo s&igrave;. Per fermare tutto: un file '
             '<code>agente-indicizzazione/stato/ferma</code> nel repository.</td></tr>' % GRIGIO)
    r.append('</table></td></tr></table></body></html>')
    return oggetto_proposte(proposte), "".join(r)
