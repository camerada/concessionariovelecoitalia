# -*- coding: utf-8 -*-
"""Prove dell'unica email del lunedi': il resoconto in cima, le proposte sotto.

Dall'1/12/2026 il settimanale manda una email sola invece di due, quindi qui si prova anche
che il resoconto del controllo ci sia, che un controllo mancante venga dichiarato e che le
proposte siano numerate.
"""
import re, unittest, urllib.parse

import posta as M
import proposte as P

SITO = "https://concessionariovelecoitalia.it"


def esito(problemi=None, note=None, righe=None, data="2026-12-01", **altro):
    """Un esito di controllo settimanale come lo scrive `settimanale.py` nello storico."""
    d = {"data": data, "tipo": "settimanale", "pagine": 24, "indicizzate": 22,
         "problemi": problemi if problemi is not None else [],
         "note": note if note is not None else [],
         "righe": righe if righe is not None else [
             "Indicizzazione: 22 pagine su 24 sono su Google.",
             "Ricerca Google dal 21/11 al 27/11: 18 clic (-21,7%) e 1395 impressioni (-4,7%) "
             "rispetto alla settimana prima, posizione media 10,8."]}
    d.update(altro)
    return d


def proposta(ident="2026-12-01-abcdef12", testo="<p>Siamo rivenditori ufficiali Veleco.</p>",
             query="veleco rivenditori", pagina="/rivenditori-veleco-italia/", tipo="paragrafo"):
    return {"ident": ident, "data": "2026-12-01", "query": query, "pagina": SITO + pagina,
            "impressioni": 92, "clic": 0, "posizione": 2.8, "mancanti": ["rivenditori"],
            "gruppo": ["quasi-prima-pagina", "non-nominata"], "tipo": tipo, "testo": testo,
            "punto": '<div class="trust-row">', "prima": '<div class="trust-row">',
            "dopo": testo + '\n<div class="trust-row">',
            "impronta": "a" * 64, "scadenza": "2026-12-08", "stato": "proposta", "motivo": ""}


class ProveGettone(unittest.TestCase):

    def prova_gettone_e_impronta(self):
        g, i = M.gettone()
        self.assertEqual(len(i), 64)
        self.assertNotEqual(g, i)
        self.assertEqual(M.impronta_gettone(g), i)

    def prova_due_gettoni_diversi(self):
        self.assertNotEqual(M.gettone()[0], M.gettone()[0])

    def prova_il_collegamento_e_corto_e_porta_il_gettone(self):
        u = M.collegamento("deadbeef")
        self.assertEqual(u, SITO + "/ok/deadbeef")

    def prova_il_collegamento_non_ha_parametri(self):
        """Con una query lunga Gmail ci mette davanti la sua pagina «Redirect Notice»."""
        u = M.collegamento("deadbeef")
        self.assertNotIn("?", u)
        self.assertNotIn("&", u)


class ProveEmail(unittest.TestCase):

    def corpo(self, proposte=None, gettoni=None):
        proposte = proposte if proposte is not None else [proposta()]
        gettoni = gettoni or {p["ident"]: "gett%d" % i for i, p in enumerate(proposte)}
        return M.email_settimanale(proposte, gettoni, esito())[1]

    def prova_c_e_la_ricerca_con_i_suoi_numeri(self):
        c = self.corpo()
        self.assertIn("veleco rivenditori", c)
        self.assertIn("92", c)
        self.assertIn("2,8", c)

    def prova_c_e_la_pagina(self):
        self.assertIn("/rivenditori-veleco-italia/", self.corpo())

    def prova_c_e_il_testo_esatto_scappato(self):
        c = self.corpo([proposta(testo="<p>Rivenditori &amp; concessionari</p>")])
        # il testo va mostrato, non interpretato
        self.assertIn("&lt;p&gt;", c)
        self.assertNotIn("<p>Rivenditori", c)

    def prova_un_testo_con_tag_non_rompe_l_email(self):
        c = self.corpo([proposta(testo='<p onclick="x">ciao</p>')])
        self.assertNotIn('onclick="x"', c)

    def prova_il_pulsante_con_l_indirizzo_giusto(self):
        c = self.corpo([proposta(ident="pippo")])
        self.assertIn(M.collegamento("gett0"), c)

    def prova_un_pulsante_solo_non_due(self):
        """La scelta si'/no sta sulla pagina: due pulsanti qui andrebbero allo stesso posto."""
        c = self.corpo()
        celle = re.findall(r"<td[^>]*bgcolor=\"([^\"]+)\"[^>]*>", c)
        self.assertEqual(celle.count(M.VERDE), 1)
        self.assertNotIn(M.GRIGIO, celle)
        self.assertNotIn("lascia stare", c)

    def prova_nessun_per_cento_doppio_scappato_male(self):
        self.assertNotIn("100%%", self.corpo())

    def prova_il_pulsante_e_cliccabile(self):
        c = self.corpo()
        pulsanti = re.findall(r"<a[^>]+href=\"[^\"]*/ok/gett0\"[^>]*>", c)
        self.assertTrue(pulsanti)

    def prova_il_fondo_del_pulsante_e_un_attributo_html(self):
        """Il fondo va dichiarato con `bgcolor`, non solo in CSS.

        Gmail butta via lo stile `background` dei collegamenti e tiene il `color:#ffffff` del
        testo: con il fondo solo in CSS il pulsante esce bianco su bianco e non si vede
        (succede davvero, 1/12/2026). `bgcolor` e' HTML e nessun client lo tocca.
        """
        c = self.corpo()
        celle = re.findall(r"<td[^>]*bgcolor=\"([^\"]+)\"[^>]*>", c)
        self.assertIn(M.VERDE, celle)

    def prova_c_e_anche_il_link_di_testo(self):
        """La rete di sicurezza: se un client rovina anche il bgcolor, le parole restano."""
        c = self.corpo()
        self.assertIn("Se il pulsante non si vede", c)
        # fuori dalla cella colorata deve restare il collegamento come parole
        senza_celle = re.sub(r"<td[^>]*bgcolor=[^>]*>.*?</td>", "", c, flags=re.S)
        self.assertIn("/ok/gett0", senza_celle)

    def prova_c_e_una_riga_che_spiega_cosa_fa(self):
        c = self.corpo()
        self.assertIn("Cosa fa", c)

    def prova_senza_proposte_non_e_un_email_vuota(self):
        oggetto, c = M.email_settimanale([], {}, esito())
        self.assertIn("niente da proporre", c.lower())
        self.assertIn("niente", oggetto.lower())
        # il resoconto c'e' comunque: e' la parte che non dipende dalle proposte
        self.assertIn("Cosa ho analizzato", c)
        self.assertIn("22 pagine su 24", c)

    def prova_una_proposta_senza_gettone_non_mostra_pulsanti(self):
        c = M.email_settimanale([proposta()], {}, esito())[1]
        self.assertNotIn("/ok/", c)

    def prova_niente_altro_oltre_le_tre_sezioni(self):
        """Maurizio, 1/12/2026: «in cima il resoconto, sotto le proposte. Niente altro.»

        La sera dell'1/12 ha aggiunto la terza sezione: «deve indicizzare anche le pagine».
        Quindi l'email ha resoconto, proposte e i link a Search Console, e nient'altro: niente
        commenti scritti a mano, niente consigli, niente secondo resoconto tecnico.
        """
        c = self.corpo()
        self.assertNotIn("La lettura del luned", c)
        self.assertNotIn("Core Web Vitals", c)
        for sezione in ("Cosa ho analizzato", "da approvare", "Da far indicizzare"):
            self.assertIn(sezione, c)

    def prova_dice_quando_scade(self):
        """Anche la scadenza si legge: «martedì 8 dicembre», non «2026-12-08»."""
        self.assertIn("8 dicembre", self.corpo())

    def prova_l_oggetto_dice_quante_sono(self):
        o = M.email_settimanale([proposta(ident="a"), proposta(ident="b")],
                                {"a": "g1", "b": "g2"}, esito())[0]
        self.assertIn("2", o)

    def prova_nessun_gettone_in_chiaro_nel_registro(self):
        # quello che si annota e' l'impronta, non il gettone
        g, i = M.gettone()
        voce = M.voce_di_registro(proposta(), i)
        self.assertNotIn(g, str(voce))
        self.assertEqual(voce["impronta_gettone"], i)

    def prova_il_corpo_e_html_completo(self):
        c = self.corpo()
        self.assertTrue(c.lstrip().lower().startswith("<"))
        self.assertIn("</html>", c.lower())


class ProveFileDaCaricare(unittest.TestCase):
    """Il file che la sessione carica sul server per tenere aperta una proposta."""

    def prova_il_nome_e_l_impronta_non_il_gettone(self):
        g, i = M.gettone()
        nome, contenuto = M.file_aperta(proposta(), i)
        self.assertIn(i, nome)
        self.assertNotIn(g, nome)
        self.assertNotIn(g, contenuto)

    def prova_il_contenuto_porta_scadenza_e_impronta_della_proposta(self):
        _, contenuto = M.file_aperta(proposta(), "b" * 64)
        self.assertIn("2026-12-08", contenuto)
        self.assertIn("a" * 64, contenuto)

    def prova_il_contenuto_porta_quello_che_la_pagina_deve_rimostrare(self):
        _, contenuto = M.file_aperta(proposta(), "b" * 64)
        self.assertIn("veleco rivenditori", contenuto)


if __name__ == "__main__":
    unittest.main()


class ProveLeggibilita(unittest.TestCase):
    """Maurizio deve leggere la frase, non le entita' HTML."""

    CON_ENTITA = "<p>Non c&rsquo;&egrave; una rete di negozi, c&rsquo;&egrave; noi.</p>"

    def prova_leggibile_scioglie_le_entita(self):
        self.assertEqual(M.leggibile(self.CON_ENTITA),
                         "Non c’è una rete di negozi, c’è noi.")

    def prova_leggibile_toglie_i_tag(self):
        self.assertEqual(M.leggibile("<p>Ciao <strong>mondo</strong></p>"), "Ciao mondo")

    def prova_leggibile_butta_via_la_decorazione(self):
        """Il «+» del pulsantino delle domande frequenti non va in mezzo alla frase."""
        d = ('<summary class="faq-q">Questo &egrave; il sito ufficiale Veleco? '
             '<span class="plus" aria-hidden="true">+</span></summary>'
             '<div class="faq-a">Qui la risposta.</div>')
        self.assertEqual(M.leggibile(d), "Questo è il sito ufficiale Veleco? Qui la risposta.")

    def prova_nell_email_la_frase_si_legge(self):
        c = M.email_settimanale([proposta(testo=self.CON_ENTITA)],
                                {"2026-12-01-abcdef12": "g"}, esito())[1]
        self.assertIn("Non c’è una rete di negozi", c)

    def prova_nell_email_c_e_anche_il_codice_esatto(self):
        c = M.email_settimanale([proposta(testo=self.CON_ENTITA)],
                                {"2026-12-01-abcdef12": "g"}, esito())[1]
        self.assertIn("&amp;rsquo;", c)        # il codice, scappato per mostrarlo

    def prova_una_sostituzione_si_chiama_sostituzione(self):
        p = proposta(tipo="titolo", testo="<title>Nuovo</title>")
        p["prima"] = "<title>Vecchio</title>"
        c = M.email_settimanale([p], {p["ident"]: "g"}, esito())[1]
        self.assertIn("Sostituisce", c)
        self.assertNotIn("Va subito prima di", c)

class ProveResoconto(unittest.TestCase):
    """Il resoconto in cima: una sola email, non due (deciso da Maurizio l'1/12/2026)."""

    def corpo(self, e, proposte=None):
        proposte = proposte if proposte is not None else [proposta()]
        gettoni = {p["ident"]: "gett%d" % i for i, p in enumerate(proposte)}
        return M.email_settimanale(proposte, gettoni, e)[1]

    def prova_il_resoconto_sta_sopra_le_proposte(self):
        c = self.corpo(esito())
        self.assertLess(c.index("Cosa ho analizzato"), c.index("da approvare"))

    def prova_ci_sono_le_righe_del_quadro(self):
        c = self.corpo(esito())
        self.assertIn("22 pagine su 24 sono su Google", c)
        self.assertIn("18 clic", c)

    def prova_tutto_a_posto_quando_non_ci_sono_problemi(self):
        self.assertIn("Tutto a posto", self.corpo(esito()))

    def prova_i_problemi_si_vedono_con_la_loro_gravita(self):
        c = self.corpo(esito(problemi=[["media", "2 pagine non sono indicizzate",
                                        "https://x/contatti/\n    Google non l'ha letta."]]))
        self.assertIn("DA GUARDARE", c)
        self.assertIn("2 pagine non sono indicizzate", c)
        self.assertIn("Google non l&#x27;ha letta.", c)
        self.assertIn("1 cosa da sistemare", c)
        self.assertNotIn("Tutto a posto", c)

    def prova_i_gravi_vengono_prima(self):
        c = self.corpo(esito(problemi=[["bassa", "cosa minore", ""],
                                       ["alta", "cosa grave", ""]]))
        self.assertLess(c.index("cosa grave"), c.index("cosa minore"))
        self.assertIn("di cui 1 grave", c)

    def prova_le_note_dicono_cosa_non_ho_potuto_controllare(self):
        c = self.corpo(esito(note=["PageSpeed per /: codice 429"]))
        self.assertIn("Non ho potuto controllare", c)
        self.assertIn("codice 429", c)

    def prova_senza_controllo_l_email_parte_e_lo_dichiara(self):
        """Un pezzo che manca dichiarato e' meglio di un pezzo che manca in silenzio."""
        c = self.corpo(None)
        self.assertIn("il resoconto", c.lower())
        self.assertIn("non e", c.lower())
        # le proposte ci sono comunque
        self.assertIn("/ok/gett0", c)

    def prova_il_fermo_si_vede_in_cima(self):
        e = esito(fermo=True, righe=["FERMO: c'e' il file agente-indicizzazione/stato/ferma "
                                     "(prova). Non ho toccato niente."])
        c = self.corpo(e, proposte=[])
        self.assertIn("Non ho toccato niente", c)

    def prova_la_data_si_legge(self):
        self.assertIn("martedì 1 dicembre", self.corpo(esito(data="2026-12-01")))
        self.assertEqual(M.data_lunga("2026-11-30"), "lunedì 30 novembre")

    def prova_una_data_storta_non_fa_saltare_niente(self):
        self.assertEqual(M.data_lunga("domani"), "domani")
        self.assertIn("Cosa ho analizzato", self.corpo(esito(data="domani")))


class ProveNumerazione(unittest.TestCase):
    """«Sotto le proposte numerate»: il numero si vede, e segue l'ordine dell'elenco."""

    def prova_le_proposte_sono_numerate(self):
        p = [proposta(ident="a", query="prima"), proposta(ident="b", query="seconda"),
             proposta(ident="c", query="terza")]
        c = M.email_settimanale(p, {x["ident"]: "g" + x["ident"] for x in p}, esito())[1]
        for n in ("1.", "2.", "3."):
            self.assertIn("%s</strong>" % n, c)
        self.assertLess(c.index("prima"), c.index("seconda"))

    def prova_ogni_proposta_dice_perche(self):
        c = M.email_settimanale([proposta()], {"2026-12-01-abcdef12": "g"}, esito())[1]
        self.assertIn("Perch", c)
        self.assertIn("veleco rivenditori", c)


class ProveOggetto(unittest.TestCase):
    """Un oggetto solo per una email sola: prima quello che Maurizio deve fare."""

    def prova_con_le_proposte_l_oggetto_parla_di_quelle(self):
        o = M.oggetto_email([proposta(ident="a"), proposta(ident="b")], esito())
        self.assertIn("2 proposte da approvare", o)

    def prova_una_proposta_sola_porta_la_ricerca_nell_oggetto(self):
        o = M.oggetto_email([proposta()], esito())
        self.assertIn("veleco rivenditori", o)

    def prova_un_problema_grave_si_aggiunge_in_coda(self):
        o = M.oggetto_email([proposta()], esito(problemi=[["alta", "x", ""]]))
        self.assertIn("1 problema grave", o)
        self.assertLess(o.index("approvare"), o.index("grave"))

    def prova_senza_proposte_l_oggetto_parla_del_controllo(self):
        self.assertIn("tutto a posto", M.oggetto_email([], esito()))
        self.assertIn("2 da sistemare",
                      M.oggetto_email([], esito(problemi=[["media", "a", ""],
                                                          ["bassa", "b", ""]])))

    def prova_senza_controllo_l_oggetto_lo_dice(self):
        self.assertIn("non riuscito", M.oggetto_email([], None))


class ProveIndicizzazione(unittest.TestCase):
    """La sezione «Da far indicizzare»: Google non ha un'API per le pagine normali, quindi
    l'email deve portare Maurizio sul posto giusto in un clic.

    Qui si parte da un registro delle richieste vuoto: senza questo, le prove leggerebbero
    `stato/indicizzazione-chieste.json` e passerebbero o no secondo cosa e' stato chiesto
    davvero e quanti giorni sono passati. Il filtro ha le sue prove in `prova_chieste.py`.
    """

    def setUp(self):
        import comune
        self._chieste = comune.chieste
        comune.chieste = lambda: {}

    def tearDown(self):
        import comune
        comune.chieste = self._chieste

    def prova_elenca_le_pagine_che_google_non_ha(self):
        e = esito(non_indicizzate=[{"url": SITO + "/contatti/", "stato": "Discovered - currently not indexed"},
                                   {"url": SITO + "/privacy-policy/", "stato": "URL is unknown to Google"}])
        _, corpo = M.email_settimanale([], {}, e)
        self.assertIn("Da far indicizzare", corpo)
        self.assertIn(SITO + "/contatti/", corpo)
        self.assertIn(SITO + "/privacy-policy/", corpo)
        self.assertIn("search.google.com/search-console", corpo)
        self.assertNotIn("search-console/inspect", corpo)

    def prova_il_link_apre_la_proprieta_su_una_rotta_che_esiste(self):
        """Il link all'ispezione della singola pagina non esiste piu': 404, provato nel browser
        l'1/12/2026. Quindi si apre la proprieta' e l'indirizzo si incolla a mano."""
        link = M.link_search_console()
        self.assertIn("resource_id=sc-domain%3A", link)
        self.assertNotIn("/inspect", link)

    def prova_ci_sono_anche_le_pagine_delle_proposte(self):
        _, corpo = M.email_settimanale([proposta()], {}, esito())
        self.assertIn("Da far indicizzare", corpo)
        self.assertIn("cambia se approvi", corpo)

    def prova_una_pagina_non_compare_due_volte(self):
        p = proposta(pagina="/contatti/")
        e = esito(non_indicizzate=[{"url": SITO + "/contatti/", "stato": "Discovered - currently not indexed"}])
        _, corpo = M.email_settimanale([p], {}, e)
        self.assertEqual(corpo.count(SITO + "/contatti/"), 1)
        self.assertIn("Google non ce l", corpo)

    def prova_senza_niente_da_chiedere_la_sezione_non_compare(self):
        _, corpo = M.email_settimanale([], {}, esito())
        self.assertNotIn("Da far indicizzare", corpo)

    def prova_dice_perche_non_lo_fa_da_se(self):
        e = esito(non_indicizzate=[{"url": SITO + "/contatti/", "stato": "Discovered - currently not indexed"}])
        _, corpo = M.email_settimanale([], {}, e)
        self.assertIn("non ha nessuna API", corpo)
        self.assertIn("Richiedi indicizzazione", corpo)
