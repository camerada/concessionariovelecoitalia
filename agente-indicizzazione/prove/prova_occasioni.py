# -*- coding: utf-8 -*-
"""Prove delle occasioni: normalizzazione delle parole, parole non nominate, punteggio.

Nessuna prova chiama la rete: si passano righe finte, come quelle che torna Search Console.
"""
import os, tempfile, unittest

import occasioni as O

SITO = "https://concessionariovelecoitalia.it"


def riga(query, pagina, impressioni, clic=0, posizione=8.0):
    return {"keys": [query, SITO + pagina], "impressions": impressioni,
            "clicks": clic, "position": posizione, "ctr": 0.0}


class ProveNormalizza(unittest.TestCase):

    def prova_plurale_inglese_e_singolare_stessa_forma(self):
        self.assertEqual(O.normalizza("scooters"), O.normalizza("scooter"))

    def prova_genere_italiano_stessa_forma(self):
        self.assertEqual(O.normalizza("elettrica"), O.normalizza("elettrico"))
        self.assertEqual(O.normalizza("elettriche"), O.normalizza("elettrico"))

    def prova_plurale_italiano_stessa_forma(self):
        self.assertEqual(O.normalizza("negozi"), O.normalizza("negozio"))
        self.assertEqual(O.normalizza("anziani"), O.normalizza("anziano"))

    def prova_accenti_via(self):
        self.assertEqual(O.normalizza("mobilità"), O.normalizza("mobilita"))
        self.assertNotIn("à", O.normalizza("mobilità"))

    def prova_parole_diverse_restano_diverse(self):
        # mobilità e mobility sono due parole, non due forme della stessa
        self.assertNotEqual(O.normalizza("mobilita"), O.normalizza("mobility"))
        self.assertNotEqual(O.normalizza("scooter"), O.normalizza("motorino"))

    def prova_parole_toglie_quelle_vuote(self):
        p = O.parole("si puo' andare sul marciapiede")
        self.assertIn(O.normalizza("marciapiede"), p)
        for vuota in ("si", "puo", "sul"):
            self.assertNotIn(O.normalizza(vuota), p)


class ProveNonNominate(unittest.TestCase):

    def prova_parola_presente_al_plurale_non_e_mancante(self):
        testo = O.pulisci("<p>I rivenditori Veleco in Italia</p>")
        self.assertEqual(O.non_nominate("veleco rivenditore", testo), [])

    def prova_mancanti_sono_le_parole_vere_non_i_monconi(self):
        testo = O.pulisci("<p>Scooter elettrici per anziani</p>")
        self.assertEqual(O.non_nominate("negozio motorini", testo), ["negozio", "motorini"])

    def prova_parola_davvero_assente_e_mancante(self):
        testo = O.pulisci("<p>Scooter elettrici per anziani</p>")
        self.assertEqual(O.non_nominate("negozio scooter", testo), ["negozio"])

    def prova_il_titolo_conta_come_nominare(self):
        testo = O.pulisci("<html><head><title>Dove comprare Veleco</title></head>"
                          "<body><p>Scooter</p></body></html>")
        self.assertEqual(O.non_nominate("comprare veleco", testo), [])

    def prova_la_meta_description_conta_come_nominare(self):
        testo = O.pulisci('<meta name="description" content="Il sito ufficiale Veleco">'
                          "<p>Scooter</p>")
        self.assertEqual(O.non_nominate("sito ufficiale", testo), [])

    def prova_l_alt_di_un_immagine_conta_come_nominare(self):
        testo = O.pulisci('<img src="a.jpg" alt="scooter a quattro ruote"><p>Veleco</p>')
        self.assertEqual(O.non_nominate("quattro ruote", testo), [])

    def prova_i_dati_strutturati_non_contano(self):
        # quello che sta solo nel JSON-LD non e' scritto per chi legge
        testo = O.pulisci('<script type="application/ld+json">{"name":"negozio"}</script>'
                          "<p>Scooter</p>")
        self.assertEqual(O.non_nominate("negozio", testo), ["negozio"])


class ProveTestoPagina(unittest.TestCase):

    def prova_trova_la_pagina_locale(self):
        with tempfile.TemporaryDirectory() as radice:
            os.makedirs(os.path.join(radice, "chi-siamo"))
            with open(os.path.join(radice, "chi-siamo", "index.html"), "w", encoding="utf-8") as f:
                f.write("<p>Siamo a Genova Nervi</p>")
            t = O.testo_pagina(SITO + "/chi-siamo/", radice)
            self.assertIn(O.normalizza("genova"), t.split())

    def prova_la_home_e_index_html(self):
        with tempfile.TemporaryDirectory() as radice:
            with open(os.path.join(radice, "index.html"), "w", encoding="utf-8") as f:
                f.write("<p>Veleco Italia</p>")
            self.assertIn(O.normalizza("veleco"),
                          O.testo_pagina(SITO + "/", radice).split())

    def prova_pagina_che_non_esiste_torna_none(self):
        with tempfile.TemporaryDirectory() as radice:
            self.assertIsNone(O.testo_pagina(SITO + "/non-esiste/", radice))

    def prova_non_esce_dalla_radice(self):
        with tempfile.TemporaryDirectory() as radice:
            self.assertIsNone(O.testo_pagina(SITO + "/../../etc/passwd", radice))


class ProveOccasioni(unittest.TestCase):

    def setUp(self):
        self.radice = tempfile.mkdtemp()
        self.scrivi("", "<html><head><title>Veleco Italia</title></head>"
                        "<body><p>Scooter elettrico per anziani</p></body></html>")
        self.scrivi("condizioni-vendita", "<p>Art. 9 consegna</p>")

    def scrivi(self, percorso, html):
        cartella = os.path.join(self.radice, percorso) if percorso else self.radice
        os.makedirs(cartella, exist_ok=True)
        with open(os.path.join(cartella, "index.html"), "w", encoding="utf-8") as f:
            f.write(html)

    def prova_nessuna_riga_nessuna_occasione(self):
        self.assertEqual(O.occasioni([], self.radice), [])

    def prova_sotto_soglia_scartata(self):
        # 2 impressioni: sotto le 3 della soglia del progetto
        self.assertEqual(O.occasioni([riga("negozio scooter", "/", 2)], self.radice), [])

    def prova_query_di_sole_parole_vuote_scartata(self):
        self.assertEqual(O.occasioni([riga("come si fa", "/", 50)], self.radice), [])

    def prova_pagina_legale_mai_proposta(self):
        self.assertEqual(O.occasioni([riga("recesso consegna", "/condizioni-vendita/", 90)],
                                     self.radice), [])

    def prova_posizione_migliore_vale_piu_a_pari_impressioni(self):
        o = O.occasioni([riga("negozio scooter", "/", 90, posizione=48.0),
                         riga("motorino elettrico", "/", 90, posizione=6.0)], self.radice)
        self.assertEqual(o[0]["query"], "motorino elettrico")

    def prova_parole_non_nominate_alzano_il_punteggio(self):
        # stessa posizione e stesse impressioni: vince quella che la pagina non nomina
        o = O.occasioni([riga("scooter anziani", "/", 50, posizione=8.0),
                         riga("motorino anziani", "/", 50, posizione=8.0)], self.radice)
        self.assertEqual(o[0]["query"], "motorino anziani")
        self.assertEqual(o[0]["gruppo"] and "non-nominata" in o[0]["gruppo"], True)

    def prova_gruppo_quasi_prima_pagina(self):
        o = O.occasioni([riga("motorino elettrico", "/", 20, posizione=9.0)], self.radice)
        self.assertIn("quasi-prima-pagina", o[0]["gruppo"])

    def prova_gruppo_domanda(self):
        o = O.occasioni([riga("quanto dura la batteria del motorino", "/", 20)], self.radice)
        self.assertIn("domanda", o[0]["gruppo"])

    def prova_pagina_senza_file_locale_non_fa_cadere_tutto(self):
        o = O.occasioni([riga("motorino elettrico", "/sparita/", 20),
                         riga("motorino anziani", "/", 20)], self.radice)
        self.assertEqual([v["query"] for v in o], ["motorino anziani"])

    def prova_voce_completa(self):
        o = O.occasioni([riga("motorino elettrico", "/", 21, clic=1, posizione=2.5)], self.radice)[0]
        for campo in ("query", "pagina", "impressioni", "clic", "posizione",
                      "gruppo", "mancanti", "punteggio"):
            self.assertIn(campo, o)
        self.assertEqual(o["impressioni"], 21)
        self.assertEqual(o["clic"], 1)
        self.assertEqual(o["mancanti"], ["motorino"])


if __name__ == "__main__":
    unittest.main()
