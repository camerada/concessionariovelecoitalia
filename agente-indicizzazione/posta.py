# -*- coding: utf-8 -*-
"""L'unica email del lunedi': il resoconto in cima, le proposte numerate sotto.

Fino all'1/12/2026 il settimanale mandava due email, il resoconto tecnico da `resoconto.py` e
le proposte da qui. Maurizio ne vuole **una sola**: «in cima il resoconto di quello che
l'agente ha analizzato, sotto le proposte numerate, ognuna col suo perche' e il suo pulsante.
Niente altro.» La sera stessa ha aggiunto la terza sezione: «deve indicizzare anche le
pagine». Da qui le tre parti di questo file: `blocco_resoconto`, i blocchi delle proposte e
`blocco_indicizzazione`.

Il criterio di Maurizio sulle proposte e' «basta che mi spieghi cosa fa e se ritengo lo
approvo», quindi ogni proposta ha il suo numero, una riga che dice cosa fa, una che dice
perche' serve, poi il testo esatto che andrebbe sulla pagina e il pulsante che apre la pagina
di conferma.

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
ROSSO = "#a4302a"
OCRA = "#8a6a1f"

# Come si presenta un problema del controllo: etichetta e colore, per gravita'.
GRAVITA = {"alta": ("GRAVE", ROSSO), "media": ("DA GUARDARE", OCRA), "bassa": ("MINORE", GRIGIO)}
ORDINE_GRAVITA = {"alta": 0, "media": 1, "bassa": 2}

GIORNI = ["lunedì", "martedì", "mercoledì", "giovedì", "venerdì", "sabato", "domenica"]
MESI = ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio", "agosto",
        "settembre", "ottobre", "novembre", "dicembre"]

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

    Quello che e' marcato `aria-hidden` sparisce col suo contenuto: e' decorazione, non la
    legge nessuno. Senza questo, il «+» del pulsantino delle domande frequenti finirebbe in
    mezzo alla frase, fra la domanda e la risposta.
    """
    t = re.sub(r"<([a-z]+)[^>]*aria-hidden=\"true\"[^>]*>.*?</\1>", " ", testo, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    t = modulo_html.unescape(t)
    return re.sub(r"\s+", " ", t).strip()


def _numero(x):
    """I numeri si scrivono all'italiana: 2,8 e non 2.8."""
    return str(x).replace(".", ",")


def data_lunga(iso):
    """«2026-11-30» diventa «lunedì 30 novembre»: una data che si legge, non da registro."""
    try:
        d = datetime.date.fromisoformat(str(iso))
    except Exception:
        return str(iso)
    return "%s %d %s" % (GIORNI[d.weekday()], d.day, MESI[d.month - 1])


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
            'quindi un clic da qui non cambia niente. Scade %s.</p>'
            % (_pulsante(u, "Guarda e decidi", VERDE),
               GRIGIO, _s(u), VERDE, GRIGIO, _s(data_lunga(scadenza))))


# ---------------------------------------------------------------- il resoconto, in cima
def _scatola(dentro, bordo=None):
    """Il riquadro bianco usato sia dal resoconto sia dalle proposte."""
    return ('<div style="background:#ffffff;border:1px solid %s;border-radius:10px;'
            'padding:20px;">%s</div>' % (bordo or "#dfe5e3", dentro))


def _verdetto(esito):
    """(frase, colore) della riga in cima al resoconto."""
    problemi = esito.get("problemi") or []
    if not problemi:
        return "Tutto a posto: nessun problema di indicizzazione.", VERDE
    gravi = sum(1 for p in problemi if p[0] == "alta")
    frase = "%d cos%s da sistemare" % (len(problemi), "a" if len(problemi) == 1 else "e")
    if gravi:
        frase += ", di cui %d grav%s" % (gravi, "e" if gravi == 1 else "i")
    return frase + ".", ROSSO if gravi else OCRA


def _problema(grav, titolo, dettaglio):
    etichetta, colore = GRAVITA.get(grav, (str(grav).upper(), GRIGIO))
    r = ['<div style="border-top:1px solid #eef1f0;margin:16px 0 0;padding:16px 0 0;">']
    r.append('<p style="margin:0 0 6px;font-size:15px;color:%s;line-height:1.5;">'
             '<strong style="font-size:11px;letter-spacing:.08em;">%s</strong>&nbsp; '
             '<strong style="color:%s;">%s</strong></p>'
             % (colore, _s(etichetta), INCHIOSTRO, _s(titolo)))
    testo = "\n".join(riga.rstrip() for riga in str(dettaglio).split("\n") if riga.strip())
    if testo:
        r.append('<div style="margin:0;font-size:13px;color:%s;line-height:1.6;'
                 'white-space:pre-wrap;">%s</div>' % (GRIGIO, _s(testo)))
    r.append('</div>')
    return "".join(r)


def blocco_resoconto(esito):
    """Il resoconto del controllo, in cima all'email: cosa ho guardato e com'e' andata.

    `esito` e' la riga che `settimanale.py` scrive nello storico. Se e' `None` il controllo non
    e' andato a buon fine: l'email parte comunque e lo dice, perche' un pezzo che manca in
    silenzio e' peggio di un pezzo che manca dichiarato.
    """
    r = []
    r.append('<tr><td style="font-size:20px;font-weight:700;color:%s;padding:0 0 6px;">'
             'Cosa ho analizzato</td></tr>' % INCHIOSTRO)

    if esito is None:
        r.append('<tr><td style="font-size:15px;color:%s;line-height:1.6;padding:0 0 14px;">'
                 'Il controllo settimanale di oggi.</td></tr>' % GRIGIO)
        r.append('<tr><td>%s</td></tr>' % _scatola(
            '<p style="margin:0;font-size:16px;color:%s;line-height:1.6;">'
            'Il controllo non e&rsquo; andato a buon fine, quindi questa volta il resoconto '
            'manca. Le proposte qui sotto valgono comunque: sono fatte sui dati di Search '
            'Console delle ultime settimane.</p>' % ROSSO))
        return "".join(r)

    r.append('<tr><td style="font-size:15px;color:%s;line-height:1.6;padding:0 0 14px;">'
             'Controllo settimanale di %s.</td></tr>' % (GRIGIO, _s(data_lunga(esito.get("data")))))

    if esito.get("fermo"):
        motivo = (esito.get("righe") or [""])[0]
        r.append('<tr><td>%s</td></tr>' % _scatola(
            '<p style="margin:0;font-size:16px;color:%s;line-height:1.6;">%s</p>'
            % (OCRA, _s(motivo or "C&rsquo;e&rsquo; il file stato/ferma: non ho toccato niente."))))
        return "".join(r)

    frase, colore = _verdetto(esito)
    dentro = ['<p style="margin:0 0 14px;font-size:17px;font-weight:600;color:%s;">%s</p>'
              % (colore, _s(frase))]
    righe = esito.get("righe") or []
    if righe:
        dentro.append('<table role="presentation" cellpadding="0" cellspacing="0" border="0">')
        for riga in righe:
            dentro.append('<tr><td style="padding:0 8px 0 0;font-size:15px;color:%s;'
                          'line-height:1.6;" valign="top">&bull;</td>'
                          '<td style="padding:0 0 6px;font-size:15px;color:%s;line-height:1.6;">'
                          '%s</td></tr>' % (VERDE, INCHIOSTRO, _s(riga)))
        dentro.append('</table>')
    for grav, titolo, dettaglio in sorted(esito.get("problemi") or [],
                                          key=lambda p: ORDINE_GRAVITA.get(p[0], 9)):
        dentro.append(_problema(grav, titolo, dettaglio))
    note = esito.get("note") or []
    if note:
        dentro.append('<p style="margin:16px 0 0;padding:12px 0 0;border-top:1px solid #eef1f0;'
                      'font-size:12px;color:%s;line-height:1.6;">Non ho potuto controllare: '
                      '%s</p>' % (GRIGIO, _s("; ".join(str(n) for n in note))))
    r.append('<tr><td>%s</td></tr>' % _scatola("".join(dentro)))
    return "".join(r)


def link_search_console():
    """Search Console aperto sulla proprieta' giusta.

    Non e' il link all'ispezione della singola pagina: quello **non esiste piu'**. Provato
    l'1/12/2026 nel browser, `search.google.com/search-console/inspect?resource_id=…&id=…`
    risponde 404 in tutte le forme (indirizzo codificato, in chiaro, con la proprieta' come
    dominio o come prefisso), mentre le altre rotte della stessa applicazione rispondono. Per
    questo l'email da' l'indirizzo da incollare invece di un link che si romperebbe.
    """
    return ("https://search.google.com/search-console/index?resource_id=%s"
            % urllib.parse.quote(C.GSC, safe=""))


def blocco_indicizzazione(proposte, esito=None, gia_chieste=None, lastmod=None):
    """Le pagine da far indicizzare a mano, con l'indirizzo pronto da incollare.

    Ci stanno per due motivi: Google non ha la pagina (lo dice il controllo di stamattina),
    oppure la pagina cambia se Maurizio approva una proposta di questa email, e conviene che
    Google la rilegga. Se non c'e' niente da chiedere la sezione non compare.

    Restano fuori le pagine gia' in coda (vedi `comune.in_coda`): l'elenco qui lo rifa' ogni
    lunedi' il controllo, e senza questo filtro riproporrebbe ogni volta le stesse pagine,
    che e' proprio cio' che Google dice non servire. `gia_chieste` e `lastmod` servono alle
    prove per dare uno stato finto: a None si legge quello su disco.
    """
    motivi = {}
    for v in ((esito or {}).get("non_indicizzate") or []):
        u = v.get("url")
        if u:
            motivi[u] = "Google non ce l&rsquo;ha: %s" % _s(v.get("stato") or "motivo non chiaro")
    for prop in proposte:
        u = prop.get("pagina")
        if u and u not in motivi:
            motivi[u] = "cambia se approvi, e Google deve rileggerla"

    chieste = C.chieste() if gia_chieste is None else gia_chieste
    date = C.carica("sitemap-precedente.json", {}) if lastmod is None else lastmod
    for u in [u for u in motivi if C.in_coda(u, date.get(u), elenco=chieste)]:
        del motivi[u]
    if not motivi:
        return ""

    r = ['<tr><td style="padding:34px 0 0;font-size:20px;font-weight:700;color:%s;">'
         'Da far indicizzare: serve un clic tuo</td></tr>' % INCHIOSTRO]
    r.append('<tr><td style="padding:6px 0 0;font-size:15px;color:%s;line-height:1.6;">'
             '&Egrave; l&rsquo;unico pezzo che non posso fare io: per le pagine normali Google '
             'non ha nessuna API, e il pulsante &laquo;Richiedi indicizzazione&raquo; lo deve '
             'premere chi &egrave; collegato a Search Console.</td></tr>' % GRIGIO)
    dentro = ['<p style="margin:0 0 14px;font-size:15px;color:%s;line-height:1.6;">'
              'Apri <a href="%s" style="color:%s;font-weight:600;">Search Console</a>, incolla '
              'l&rsquo;indirizzo nella casella in alto (&laquo;Controlla qualsiasi URL&raquo;), '
              'premi Invio e poi <strong>Richiedi indicizzazione</strong>. Una volta per '
              'indirizzo.</p>'
              % (INCHIOSTRO, _s(link_search_console()), VERDE)]
    dentro.append('<table role="presentation" cellpadding="0" cellspacing="0" border="0" '
                  'width="100%">')
    for u, motivo in motivi.items():
        dentro.append('<tr><td style="padding:0 0 12px;font-size:14px;line-height:1.6;">'
                      '<code style="font-family:ui-monospace,Menlo,Consolas,monospace;'
                      'font-size:14px;color:%s;background:%s;padding:3px 6px;border-radius:4px;">'
                      '%s</code><br><span style="color:%s;font-size:13px;">%s</span></td></tr>'
                      % (INCHIOSTRO, CARTA, _s(u), GRIGIO, motivo))
    dentro.append('</table>')
    r.append('<tr><td style="padding:14px 0 0;">%s</td></tr>' % _scatola("".join(dentro)))
    return "".join(r)


def _blocco(proposta, g, numero=None):
    percorso = proposta["pagina"].replace(C.SITO, "") or "/"
    r = []
    r.append('<tr><td style="padding:22px 0 0;">')
    r.append('<div style="background:#ffffff;border:1px solid #dfe5e3;border-radius:10px;'
             'padding:20px;">')
    r.append('<p style="margin:0 0 4px;font-size:13px;color:%s;text-transform:uppercase;'
             'letter-spacing:.06em;">%s%s</p>'
             % (GRIGIO, ('<strong style="color:%s;">%d.</strong>&nbsp; ' % (VERDE, numero))
                if numero else "", _s(percorso)))
    r.append('<p style="margin:0 0 14px;font-size:18px;font-weight:600;color:%s;">'
             'Cosa fa: %s</p>' % (INCHIOSTRO, _s(COSA_FA.get(proposta["tipo"],
                                                             "Modifica la pagina."))))
    r.append('<p style="margin:0 0 14px;font-size:15px;color:%s;line-height:1.55;">'
             '<strong>Perch&eacute;:</strong> ci fa trovare per <strong>%s</strong>, che la '
             'gente cerca davvero: %s impressioni in %s giorni, posizione media %s, '
             '%s clic. %s</p>'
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


def oggetto_email(proposte, esito=None):
    """L'oggetto dell'unica email del lunedi': prima quello che Maurizio deve fare.

    Le proposte vengono prima dei problemi perche' sono l'unica parte che aspetta una sua
    risposta; i problemi, se sono gravi, si aggiungono in coda.
    """
    problemi = (esito or {}).get("problemi") or []
    gravi = sum(1 for p in problemi if p[0] == "alta")
    if proposte:
        if len(proposte) == 1:
            testa = "1 proposta da approvare: %s" % proposte[0]["query"]
        else:
            testa = "%d proposte da approvare" % len(proposte)
    elif esito is None:
        testa = "controllo settimanale non riuscito"
    elif (esito or {}).get("fermo"):
        testa = "tutto fermo, non ho toccato niente"
    elif problemi:
        testa = "niente da proporre, %d da sistemare" % len(problemi)
    else:
        testa = "niente da proporre, tutto a posto"
    if proposte and gravi:
        testa += " (e %d problema grave)" % gravi if gravi == 1 else " (e %d problemi gravi)" % gravi
    return "Veleco - " + testa


def email_settimanale(proposte, gettoni, esito=None):
    """(oggetto, corpo HTML) dell'unica email del lunedi'.

    In cima il resoconto di quello che il controllo ha analizzato, sotto le proposte numerate,
    ognuna col suo perche' e il suo pulsante. Niente altro: e' quello che ha chiesto Maurizio
    l'1/12/2026, al posto delle due email separate di prima.

    `esito` e' la riga dello storico scritta dal controllo settimanale; `None` vuol dire che il
    controllo non e' andato a buon fine, e l'email lo dichiara invece di tacerlo.
    `gettoni` e' {ident: gettone in chiaro}.
    """
    r = ['<!doctype html><html lang="it"><head><meta charset="utf-8">'
         '<meta name="viewport" content="width=device-width,initial-scale=1">'
         '</head><body style="margin:0;padding:0;background:%s;">' % CARTA]
    r.append('<table role="presentation" width="100%%" cellpadding="0" cellspacing="0" '
             'style="background:%s;padding:24px 12px;"><tr><td align="center">' % CARTA)
    # attenzione: questa riga non passa dal formattatore, quindi «%» si scrive una volta sola
    r.append('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" '
             'style="max-width:640px;font-family:-apple-system,BlinkMacSystemFont,'
             '\'Segoe UI\',Roboto,Helvetica,Arial,sans-serif;">')

    # ---------------------------------------------------- in cima: il resoconto
    r.append(blocco_resoconto(esito))

    # ---------------------------------------------------- sotto: le proposte numerate
    r.append('<tr><td style="padding:34px 0 0;font-size:20px;font-weight:700;color:%s;">'
             '%s</td></tr>'
             % (INCHIOSTRO,
                ("%d propost%s da approvare" % (len(proposte), "a" if len(proposte) == 1 else "e"))
                if proposte else "Niente da proporre"))
    if not proposte:
        r.append('<tr><td style="padding:14px 0 0;">%s</td></tr>' % _scatola(
            '<p style="margin:0;font-size:16px;color:%s;line-height:1.6;">'
            'Questa settimana non ho trovato ricerche nuove da intercettare che non fossero '
            'gi&agrave; state proposte o scartate.</p>' % INCHIOSTRO))
    else:
        r.append('<tr><td style="padding:6px 0 0;font-size:15px;color:%s;line-height:1.6;">'
                 'Ognuna aggiunge le parole con cui la gente cerca. Niente prezzi e niente dati '
                 'tecnici: quelli restano come sono. Sul tuo s&igrave; faccio tutto io &mdash; '
                 'modifico la pagina, la pubblico e avviso i motori.</td></tr>' % GRIGIO)
        for n, p in enumerate(proposte, 1):
            r.append(_blocco(p, gettoni.get(p["ident"]), numero=n))

    # ------------------------------------------- le pagine da far indicizzare a mano
    r.append(blocco_indicizzazione(proposte, esito))

    r.append('<tr><td style="padding:24px 0 0;font-size:12px;color:%s;line-height:1.6;">'
             'Niente va online senza il tuo s&igrave;. Per fermare tutto: un file '
             '<code>agente-indicizzazione/stato/ferma</code> nel repository.</td></tr>' % GRIGIO)
    r.append('</table></td></tr></table></body></html>')
    return oggetto_email(proposte, esito), "".join(r)
