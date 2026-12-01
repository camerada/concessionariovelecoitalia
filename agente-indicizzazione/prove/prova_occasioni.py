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


class RicercheCongrue(unittest.TestCase):
    """La regola sulle ricerche, provata sulle ricerche vere dell'1/12/2026."""

    VUOTE = ([], [])

    def prova_le_nostre_passano(self):
        for q in ("veleco rivenditori", "veleco zt15 ricambi", "scooter faster",
                  "mobility scooter", "scooter per la mobilità", "scooter per mobilità ridotta",
                  "scooter elettrico per anziani codice della strada",
                  "agevolazioni scooter elettrico disabili", "negozio scooter per anziani",
                  "scooter 3 ruote per anziani", "scooter handicap", "scooter elettrico coperto",
                  "scooter elettrico per disabili asl", "moto per disabili"):
            self.assertTrue(O.congrua(q, self.VUOTE), q)

    def prova_i_due_ruote_restano_fuori(self):
        for q in ("scooter elettrico", "scooter elettrici", "motorino elettrico",
                  "motorini elettrici", "moto elettrica", "moto elettriche",
                  "scooter elettrici genova", "scooter elettrico genova",
                  "motorino elettrico senza patente"):
            self.assertFalse(O.congrua(q, self.VUOTE), q)

    def prova_accenti_e_maiuscole_non_contano(self):
        self.assertTrue(O.congrua("Scooter per la MOBILITÀ", self.VUOTE))
        self.assertTrue(O.congrua("mobilita ridotta", self.VUOTE))

    def prova_query_vuota_non_e_congrua(self):
        for q in ("", "   ", "???", None):
            self.assertFalse(O.congrua(q, self.VUOTE), repr(q))

    def prova_un_mai_batte_un_sempre(self):
        self.assertFalse(O.congrua("veleco rivenditori", (["veleco"], ["veleco"])))

    def prova_il_file_delle_eccezioni(self):
        with tempfile.TemporaryDirectory() as d:
            f = os.path.join(d, "e.txt")
            with open(f, "w", encoding="utf-8") as g:
                g.write("# commento\n\n  scooter da corsa  \n+scooter senza patente\n"
                        "veleco usato # anche in coda\n")
            mai, sempre = O.leggi_eccezioni(f)
            self.assertEqual(mai, ["scooter da corsa", "veleco usato"])
            self.assertEqual(sempre, ["scooter senza patente"])

    def prova_file_che_non_esiste_non_fa_danni(self):
        self.assertEqual(O.leggi_eccezioni("/non/esiste/mai.txt"), ([], []))

    def prova_il_file_del_repository_si_legge(self):
        mai, sempre = O.leggi_eccezioni()
        self.assertIsInstance(mai, list)
        self.assertIsInstance(sempre, list)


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
        self.assertEqual(O.occasioni([riga("negozio scooter anziani", "/", 2)], self.radice), [])

    def prova_query_di_sole_parole_vuote_scartata(self):
        # forzata congrua a mano, altrimenti la fermerebbe il filtro delle ricerche:
        # cosi' la prova guarda davvero il freno delle parole vuote
        self.assertEqual(O.occasioni([riga("come si fa", "/", 50)], self.radice,
                                     eccezioni=([], ["come si fa"])), [])

    def prova_ricerca_non_congrua_scartata(self):
        """«scooter elettrico» secco porta chi cerca un due ruote: non e' il nostro."""
        self.assertEqual(O.occasioni([riga("scooter elettrico", "/", 900, posizione=4.0)],
                                     self.radice), [])

    def prova_le_eccezioni_a_mano_passano_davanti_alla_regola(self):
        righe = [riga("scooter elettrico", "/", 50, posizione=8.0),
                 riga("scooter per anziani", "/", 50, posizione=8.0)]
        # un «+» tira dentro quella che la regola scarterebbe
        dentro = [v["query"] for v in O.occasioni(righe, self.radice,
                                                  eccezioni=([], ["scooter elettrico"]))]
        self.assertIn("scooter elettrico", dentro)
        # un «mai» butta fuori quella che la regola terrebbe
        dentro = [v["query"] for v in O.occasioni(righe, self.radice,
                                                  eccezioni=(["per anziani"], []))]
        self.assertEqual(dentro, [])

    def prova_pagina_legale_mai_proposta(self):
        self.assertEqual(O.occasioni([riga("consegna scooter anziani", "/condizioni-vendita/", 90)],
                                     self.radice), [])

    def prova_posizione_migliore_vale_piu_a_pari_impressioni(self):
        o = O.occasioni([riga("negozio scooter anziani", "/", 90, posizione=48.0),
                         riga("motorino per anziani", "/", 90, posizione=6.0)], self.radice)
        self.assertEqual(o[0]["query"], "motorino per anziani")

    def prova_parole_non_nominate_alzano_il_punteggio(self):
        # stessa posizione e stesse impressioni: vince quella che la pagina non nomina
        o = O.occasioni([riga("scooter anziani", "/", 50, posizione=8.0),
                         riga("motorino anziani", "/", 50, posizione=8.0)], self.radice)
        self.assertEqual(o[0]["query"], "motorino anziani")
        self.assertEqual(o[0]["gruppo"] and "non-nominata" in o[0]["gruppo"], True)

    def prova_gruppo_quasi_prima_pagina(self):
        o = O.occasioni([riga("motorino per anziani", "/", 20, posizione=9.0)], self.radice)
        self.assertIn("quasi-prima-pagina", o[0]["gruppo"])

    def prova_gruppo_domanda(self):
        o = O.occasioni([riga("quanto dura la batteria di uno scooter per anziani", "/", 20)], self.radice)
        self.assertIn("domanda", o[0]["gruppo"])

    def prova_pagina_senza_file_locale_non_fa_cadere_tutto(self):
        o = O.occasioni([riga("motorino per anziani", "/sparita/", 20),
                         riga("motorino anziani", "/", 20)], self.radice)
        self.assertEqual([v["query"] for v in o], ["motorino anziani"])

    def prova_voce_completa(self):
        o = O.occasioni([riga("motorino anziani", "/", 21, clic=1, posizione=2.5)], self.radice)[0]
        for campo in ("query", "pagina", "impressioni", "clic", "posizione",
                      "gruppo", "mancanti", "punteggio"):
            self.assertIn(campo, o)
        self.assertEqual(o["impressioni"], 21)
        self.assertEqual(o["clic"], 1)
        self.assertEqual(o["mancanti"], ["motorino"])


if __name__ == "__main__":
    unittest.main()
