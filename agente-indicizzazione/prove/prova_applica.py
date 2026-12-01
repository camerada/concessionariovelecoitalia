# -*- coding: utf-8 -*-
"""Prove del controllo delle perdite e dell'applicazione del testo approvato."""
import datetime, hashlib, unittest

import applica as A
import proposte as P

SITO = "https://concessionariovelecoitalia.it"

PAGINA = """<html><head>
<title>Dove comprare Veleco in Italia</title>
<meta name="description" content="Scooter Veleco, concessionaria ufficiale.">
<link rel="canonical" href="https://concessionariovelecoitalia.it/rivenditori-veleco-italia/">
<script type="application/ld+json">{"@type":"Organization","name":"Veleco"}</script>
</head><body>
<h1>Dove comprare Veleco</h1>
<p>Lo showroom e' a Genova Nervi, con 4 ruote da provare.</p>
<img src="faster.jpg" alt="Scooter Faster">
<p><a href="/contatti/">Contatti</a> e <a href="/chi-siamo/">chi siamo</a></p>
<p id="fine">Scrivici per un appuntamento.</p>
</body></html>"""


def proposta(testo="<p>Siamo rivenditori ufficiali Veleco.</p>", punto='<p id="fine">',
             tipo="paragrafo", html=PAGINA, stato="approvata"):
    p = {"ident": "2026-12-01-abcdef12", "data": "2026-12-01", "query": "veleco rivenditori",
         "pagina": SITO + "/rivenditori-veleco-italia/", "tipo": tipo, "testo": testo,
         "punto": punto, "mancanti": ["rivenditori"], "stato": stato,
         "scadenza": "2026-12-08", "impronta_pagina": P.impronta_testo(html)}
    p["impronta"] = P.impronta(p)
    return p


class ProveInventario(unittest.TestCase):

    def prova_conta_quello_che_c_e(self):
        i = A.inventario(PAGINA)
        self.assertEqual(i["titolo"], "Dove comprare Veleco in Italia")
        self.assertEqual(i["h1"], ["Dove comprare Veleco"])
        self.assertEqual(i["link"], 2)
        self.assertEqual(i["immagini"], 1)
        self.assertEqual(i["dati_strutturati"], 1)
        self.assertEqual(i["canonical"], SITO + "/rivenditori-veleco-italia/")
        self.assertFalse(i["noindex"])
        self.assertGreater(i["parole"], 10)

    def prova_vede_il_noindex_nel_meta(self):
        self.assertTrue(A.inventario('<meta name="robots" content="noindex">')["noindex"])


class ProvePerdite(unittest.TestCase):

    def prova_aggiunta_pulita_non_perde_niente(self):
        dopo = PAGINA.replace('<p id="fine">', '<p>Siamo rivenditori.</p>\n<p id="fine">')
        self.assertEqual(A.perdite(PAGINA, dopo), [])

    def prova_titolo_perso(self):
        dopo = PAGINA.replace("<title>Dove comprare Veleco in Italia</title>", "")
        self.assertTrue(any("titolo" in p.lower() for p in A.perdite(PAGINA, dopo)))

    def prova_titolo_cambiato_e_una_perdita(self):
        dopo = PAGINA.replace("Dove comprare Veleco in Italia", "Altro titolo")
        self.assertTrue(A.perdite(PAGINA, dopo))

    def prova_h1_perso(self):
        dopo = PAGINA.replace("<h1>Dove comprare Veleco</h1>", "")
        self.assertTrue(any("h1" in p.lower() for p in A.perdite(PAGINA, dopo)))

    def prova_link_perso(self):
        dopo = PAGINA.replace('<a href="/chi-siamo/">chi siamo</a>', "chi siamo")
        self.assertTrue(any("link" in p.lower() for p in A.perdite(PAGINA, dopo)))

    def prova_immagine_persa(self):
        dopo = PAGINA.replace('<img src="faster.jpg" alt="Scooter Faster">', "")
        self.assertTrue(any("immagin" in p.lower() for p in A.perdite(PAGINA, dopo)))

    def prova_dati_strutturati_persi(self):
        dopo = PAGINA.replace('<script type="application/ld+json">'
                              '{"@type":"Organization","name":"Veleco"}</script>', "")
        self.assertTrue(any("strutturat" in p.lower() for p in A.perdite(PAGINA, dopo)))

    def prova_canonical_perso(self):
        dopo = PAGINA.replace('<link rel="canonical" href="'
                              'https://concessionariovelecoitalia.it/'
                              'rivenditori-veleco-italia/">', "")
        self.assertTrue(any("canonical" in p.lower() for p in A.perdite(PAGINA, dopo)))

    def prova_noindex_aggiunto_e_una_perdita(self):
        dopo = PAGINA.replace("</head>", '<meta name="robots" content="noindex"></head>')
        self.assertTrue(any("noindex" in p.lower() for p in A.perdite(PAGINA, dopo)))

    def prova_quattordici_per_cento_di_parole_in_meno_passa(self):
        prima = "<p>" + " ".join("parola%d" % i for i in range(100)) + "</p>"
        dopo = "<p>" + " ".join("parola%d" % i for i in range(86)) + "</p>"
        self.assertEqual(A.perdite(prima, dopo), [])

    def prova_sedici_per_cento_di_parole_in_meno_e_una_perdita(self):
        prima = "<p>" + " ".join("parola%d" % i for i in range(100)) + "</p>"
        dopo = "<p>" + " ".join("parola%d" % i for i in range(84)) + "</p>"
        self.assertTrue(any("parole" in p.lower() for p in A.perdite(prima, dopo)))


class ProveApplicaTesto(unittest.TestCase):

    def prova_inserimento_pulito(self):
        nuovo, motivo = A.applica_testo(PAGINA, proposta())
        self.assertIsNotNone(nuovo, motivo)
        self.assertIn("Siamo rivenditori ufficiali Veleco.", nuovo)
        # il testo va subito prima del punto indicato, e il punto resta
        self.assertIn('<p>Siamo rivenditori ufficiali Veleco.</p>', nuovo)
        self.assertIn('<p id="fine">', nuovo)
        self.assertEqual(A.perdite(PAGINA, nuovo), [])

    def prova_il_testo_va_dentro_byte_per_byte(self):
        testo = "<p>Rivenditori &amp; concessionari — tutto qui.</p>"
        nuovo, _ = A.applica_testo(PAGINA, proposta(testo=testo))
        self.assertIn(testo, nuovo)

    def prova_pagina_cambiata_rifiutata(self):
        p = proposta()
        p["impronta_pagina"] = "0" * 64
        nuovo, motivo = A.applica_testo(PAGINA, p)
        self.assertIsNone(nuovo)
        self.assertIn("cambiata", motivo.lower())

    def prova_punto_che_non_esiste_rifiutato(self):
        nuovo, motivo = A.applica_testo(PAGINA, proposta(punto='<p id="assente">'))
        self.assertIsNone(nuovo)

    def prova_punto_doppio_rifiutato(self):
        html = PAGINA + '\n<p id="fine">di nuovo</p>'
        nuovo, motivo = A.applica_testo(html, proposta(punto='<p id="fine">', html=html))
        self.assertIsNone(nuovo)
        self.assertIn("volte", motivo.lower())

    def prova_riga_con_cifre_rifiutata(self):
        nuovo, motivo = A.applica_testo(PAGINA, proposta(punto="<p>Lo showroom"))
        self.assertIsNone(nuovo)
        self.assertIn("cifr", motivo.lower())

    def prova_testo_con_un_prezzo_rifiutato_anche_qui(self):
        # il controllo sulle cifre si rifa' al momento di applicare, non si fida della proposta
        nuovo, motivo = A.applica_testo(PAGINA, proposta(testo="<p>Costa 2.200 €.</p>"))
        self.assertIsNone(nuovo)

    def prova_sostituzione_del_titolo(self):
        p = proposta(testo="<title>Rivenditori Veleco in Italia | Concessionario</title>",
                     punto="<title>Dove comprare Veleco in Italia</title>", tipo="titolo")
        nuovo, motivo = A.applica_testo(PAGINA, p)
        self.assertIsNotNone(nuovo, motivo)
        self.assertIn("Rivenditori Veleco in Italia", nuovo)
        self.assertNotIn("Dove comprare Veleco in Italia", nuovo)

    def prova_una_modifica_che_perde_roba_viene_rifiutata(self):
        # un testo che chiude il body porterebbe via mezza pagina
        p = proposta(testo="</body></html>")
        nuovo, motivo = A.applica_testo(PAGINA, p)
        self.assertIsNone(nuovo)


class ProvePronte(unittest.TestCase):

    def esito(self, ident, risposta="si", impronta="x" * 64, quando="2026-12-02"):
        return {"ident": ident, "risposta": risposta, "impronta": impronta, "quando": quando}

    def prova_esito_senza_proposta_ignorato(self):
        pronte, note = A.pronte([], [self.esito("ignoto")], "2026-12-02")
        self.assertEqual(pronte, [])
        self.assertTrue(note)

    def prova_esito_con_impronta_sbagliata_ignorato(self):
        p = proposta()
        pronte, note = A.pronte([p], [self.esito(p["ident"], impronta="0" * 64)], "2026-12-02")
        self.assertEqual(pronte, [])
        self.assertTrue(any("impronta" in n.lower() for n in note))

    def prova_si_dopo_la_scadenza_ignorato(self):
        p = proposta()
        pronte, note = A.pronte([p], [self.esito(p["ident"], impronta=p["impronta"],
                                                 quando="2026-12-20")], "2026-12-20")
        self.assertEqual(pronte, [])
        self.assertTrue(any("scad" in n.lower() for n in note))

    def prova_si_valido_e_pronto(self):
        p = proposta(stato="proposta")
        pronte, note = A.pronte([p], [self.esito(p["ident"], impronta=p["impronta"])],
                                "2026-12-02")
        self.assertEqual([v["ident"] for v in pronte], [p["ident"]])

    def prova_due_si_uguali_valgono_per_uno(self):
        p = proposta(stato="proposta")
        e = self.esito(p["ident"], impronta=p["impronta"])
        pronte, _ = A.pronte([p], [e, dict(e)], "2026-12-02")
        self.assertEqual(len(pronte), 1)

    def prova_proposta_gia_applicata_non_si_riapplica(self):
        p = proposta(stato="applicata")
        pronte, note = A.pronte([p], [self.esito(p["ident"], impronta=p["impronta"])],
                                "2026-12-02")
        self.assertEqual(pronte, [])

    def prova_un_no_non_e_pronto_ma_va_segnato(self):
        p = proposta(stato="proposta")
        pronte, _ = A.pronte([p], [self.esito(p["ident"], risposta="no",
                                              impronta=p["impronta"])], "2026-12-02")
        self.assertEqual(pronte, [])
        self.assertEqual(A.da_scartare([p], [self.esito(p["ident"], risposta="no",
                                                        impronta=p["impronta"])],
                                       "2026-12-02")[0]["ident"], p["ident"])


if __name__ == "__main__":
    unittest.main()


class ProvePerditeSecondoIlTipo(unittest.TestCase):
    """Il titolo deve poter cambiare quando e' quello che la proposta chiede, e solo allora."""

    def prova_titolo_cambiato_senza_dirlo_e_una_perdita(self):
        dopo = PAGINA.replace("Dove comprare Veleco in Italia", "Altro")
        self.assertTrue(A.perdite(PAGINA, dopo, "paragrafo"))

    def prova_titolo_cambiato_con_tipo_titolo_va_bene(self):
        dopo = PAGINA.replace("Dove comprare Veleco in Italia", "Rivenditori Veleco")
        self.assertEqual(A.perdite(PAGINA, dopo, "titolo"), [])

    def prova_titolo_svuotato_e_una_perdita_anche_col_tipo_titolo(self):
        dopo = PAGINA.replace("<title>Dove comprare Veleco in Italia</title>", "<title></title>")
        self.assertTrue(any("vuoto" in p.lower() for p in A.perdite(PAGINA, dopo, "titolo")))

    def prova_un_titolo_nuovo_non_autorizza_a_perdere_un_link(self):
        dopo = (PAGINA.replace("Dove comprare Veleco in Italia", "Rivenditori Veleco")
                      .replace('<a href="/chi-siamo/">chi siamo</a>', "chi siamo"))
        self.assertTrue(any("link" in p.lower() for p in A.perdite(PAGINA, dopo, "titolo")))


class TitoloEDescrizione(unittest.TestCase):
    """I due tipi che sostituiscono: il titolo di una pagina vive in tre posti."""

    PAGINA = ('<html><head><title>Vecchio titolo</title>'
              '<meta property="og:title" content="Vecchio titolo">'
              '<meta name="twitter:title" content="Vecchio titolo">'
              '<meta name="description" content="Vecchia descrizione.">'
              '<meta property="og:description" content="Vecchia descrizione.">'
              '<link rel="canonical" href="https://x/"></head>'
              '<body><h1>Uno</h1><p>Testo con scooter senza patente.</p></body></html>')

    def _proposta(self, tipo, punto, testo, html=None):
        return {"tipo": tipo, "punto": punto, "testo": testo,
                "impronta_pagina": P.impronta_testo(html if html is not None else self.PAGINA)}

    def prova_titolo_ripetuto_tre_volte_si_sostituisce_in_tutte(self):
        nuovo, motivo = A.applica_testo(
            self.PAGINA, self._proposta("titolo", "Vecchio titolo", "Nuovo titolo"))
        self.assertIsNotNone(nuovo, motivo)
        self.assertNotIn("Vecchio titolo", nuovo)
        self.assertEqual(nuovo.count("Nuovo titolo"), 3)

    def prova_descrizione_ripetuta_si_sostituisce_in_tutte(self):
        nuovo, motivo = A.applica_testo(
            self.PAGINA,
            self._proposta("meta-description", "Vecchia descrizione.", "Nuova descrizione."))
        self.assertIsNotNone(nuovo, motivo)
        self.assertEqual(nuovo.count("Nuova descrizione."), 2)

    def prova_frase_che_vive_anche_nel_corpo_non_si_sostituisce(self):
        pagina = self.PAGINA.replace("<p>Testo con scooter senza patente.</p>",
                                     "<p>Vecchio titolo e scooter senza patente.</p>")
        nuovo, motivo = A.applica_testo(
            pagina, self._proposta("titolo", "Vecchio titolo", "Nuovo titolo", pagina))
        self.assertIsNone(nuovo)
        self.assertIn("corpo della pagina", motivo)

    def prova_titolo_che_non_c_e_piu(self):
        nuovo, motivo = A.applica_testo(
            self.PAGINA, self._proposta("titolo", "Titolo che non esiste", "Nuovo"))
        self.assertIsNone(nuovo)
        self.assertIn("non si trova", motivo)

    def prova_un_tag_nel_testo_resta_rifiutato(self):
        nuovo, motivo = A.applica_testo(
            self.PAGINA,
            self._proposta("meta-description", "Vecchia descrizione.",
                           '<meta name="description" content="Nuova.">'))
        self.assertIsNone(nuovo)
        self.assertIn("meta", motivo)

    def prova_le_occorrenze_si_contano_divise(self):
        self.assertEqual(A.occorrenze(self.PAGINA, "Vecchio titolo"), (3, 3))
        self.assertEqual(A.occorrenze(self.PAGINA, "scooter senza patente"), (1, 0))
