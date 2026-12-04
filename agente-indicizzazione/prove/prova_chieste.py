# -*- coding: utf-8 -*-
"""Prove del registro delle richieste di indicizzazione.

Il punto delicato e' uno: una pagina gia' chiesta non va riproposta, ma deve tornare fra
quelle da chiedere se e' cambiata dopo la richiesta o se Google non l'ha presa per un mese.
"""
import unittest

import comune as C
import posta as M

SITO = "https://concessionariovelecoitalia.it"


class ProveInCoda(unittest.TestCase):
    def prova_mai_chiesta_non_e_in_coda(self):
        self.assertFalse(C.in_coda(SITO + "/contatti/", elenco={}))

    def prova_chiesta_oggi_e_in_coda(self):
        e = {SITO + "/contatti/": "2026-12-04"}
        self.assertTrue(C.in_coda(SITO + "/contatti/", adesso="2026-12-04", elenco=e))

    def prova_chiesta_ieri_e_ancora_in_coda(self):
        e = {SITO + "/contatti/": "2026-12-04"}
        self.assertTrue(C.in_coda(SITO + "/contatti/", adesso="2026-12-05", elenco=e))

    def prova_dopo_un_mese_si_puo_richiedere(self):
        e = {SITO + "/contatti/": "2026-12-04"}
        self.assertTrue(C.in_coda(SITO + "/contatti/", adesso="2027-01-03", elenco=e))
        self.assertFalse(C.in_coda(SITO + "/contatti/", adesso="2027-01-05", elenco=e))

    def prova_pagina_cambiata_dopo_la_richiesta_torna_da_chiedere(self):
        e = {SITO + "/modelli-veleco/": "2026-12-04"}
        self.assertFalse(C.in_coda(SITO + "/modelli-veleco/", lastmod="2026-12-06",
                                   adesso="2026-12-07", elenco=e))

    def prova_lastmod_vecchio_non_la_fa_tornare(self):
        e = {SITO + "/modelli-veleco/": "2026-12-04"}
        self.assertTrue(C.in_coda(SITO + "/modelli-veleco/", lastmod="2026-11-30",
                                  adesso="2026-12-07", elenco=e))

    def prova_data_illeggibile_non_tiene_la_pagina_fuori(self):
        e = {SITO + "/contatti/": "non una data"}
        self.assertFalse(C.in_coda(SITO + "/contatti/", adesso="2026-12-07", elenco=e))


class ProveIndirizzi(unittest.TestCase):
    def prova_percorso_diventa_indirizzo_intero(self):
        import chieste
        self.assertEqual(chieste.intero("/contatti/"), SITO + "/contatti/")
        self.assertEqual(chieste.intero("contatti/"), SITO + "/contatti/")
        self.assertEqual(chieste.intero(SITO + "/contatti/"), SITO + "/contatti/")


class ProveEmail(unittest.TestCase):
    """La sezione «Da far indicizzare» non deve riproporre cio' che e' gia' in coda."""

    def esito(self, *url):
        return {"data": "2026-12-07", "tipo": "settimanale", "pagine": 24, "problemi": [],
                "note": [], "righe": [],
                "non_indicizzate": [{"url": u, "stato": "Discovered - currently not indexed"}
                                    for u in url]}

    def prova_pagina_in_coda_resta_fuori_dall_elenco(self):
        e = self.esito(SITO + "/contatti/", SITO + "/privacy-policy/")
        c = M.blocco_indicizzazione([], e, gia_chieste={SITO + "/contatti/": "2026-12-04"},
                                    lastmod={})
        self.assertNotIn(SITO + "/contatti/", c)
        self.assertIn(SITO + "/privacy-policy/", c)

    def prova_se_sono_tutte_in_coda_la_sezione_non_compare(self):
        e = self.esito(SITO + "/contatti/")
        c = M.blocco_indicizzazione([], e, gia_chieste={SITO + "/contatti/": "2026-12-04"},
                                    lastmod={})
        self.assertEqual(c, "")

    def prova_senza_registro_l_elenco_e_quello_di_prima(self):
        e = self.esito(SITO + "/contatti/")
        c = M.blocco_indicizzazione([], e, gia_chieste={}, lastmod={})
        self.assertIn(SITO + "/contatti/", c)


if __name__ == "__main__":
    unittest.main()
