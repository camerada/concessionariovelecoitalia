# -*- coding: utf-8 -*-
"""Prove dell'email delle proposte: i pulsanti, i gettoni, lo scappamento dell'HTML."""
import re, unittest

import posta as M
import proposte as P

SITO = "https://concessionariovelecoitalia.it"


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
        return M.email_proposte(proposte, gettoni)[1]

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
        oggetto, c = M.email_proposte([], {})
        self.assertIn("niente da proporre", c.lower())
        self.assertIn("niente", oggetto.lower())

    def prova_una_proposta_senza_gettone_non_mostra_pulsanti(self):
        c = M.email_proposte([proposta()], {})[1]
        self.assertNotIn("/ok/", c)

    def prova_i_link_per_chiedere_l_indicizzazione(self):
        c = self.corpo()
        self.assertIn("search.google.com/search-console", c)
        self.assertIn("Richiedi indicizzazione", c)

    def prova_un_link_di_indicizzazione_per_pagina_senza_doppioni(self):
        c = self.corpo([proposta(ident="a", pagina="/x/"), proposta(ident="b", pagina="/x/")])
        self.assertEqual(c.count("search.google.com/search-console"), 1)

    def prova_dice_quando_scade(self):
        self.assertIn("2026-12-08", self.corpo())

    def prova_l_oggetto_dice_quante_sono(self):
        o = M.email_proposte([proposta(ident="a"), proposta(ident="b")],
                             {"a": "g1", "b": "g2"})[0]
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

    def prova_nell_email_la_frase_si_legge(self):
        c = M.email_proposte([proposta(testo=self.CON_ENTITA)], {"2026-12-01-abcdef12": "g"})[1]
        self.assertIn("Non c’è una rete di negozi", c)

    def prova_nell_email_c_e_anche_il_codice_esatto(self):
        c = M.email_proposte([proposta(testo=self.CON_ENTITA)], {"2026-12-01-abcdef12": "g"})[1]
        self.assertIn("&amp;rsquo;", c)        # il codice, scappato per mostrarlo

    def prova_una_sostituzione_si_chiama_sostituzione(self):
        p = proposta(tipo="titolo", testo="<title>Nuovo</title>")
        p["prima"] = "<title>Vecchio</title>"
        c = M.email_proposte([p], {p["ident"]: "g"})[1]
        self.assertIn("Sostituisce", c)
        self.assertNotIn("Va subito prima di", c)
