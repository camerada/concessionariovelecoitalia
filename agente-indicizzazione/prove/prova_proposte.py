# -*- coding: utf-8 -*-
"""Prove delle proposte: la regola sulle cifre, l'impronta, il registro, cosa non si ripropone."""
import datetime, json, os, tempfile, unittest

import proposte as P

SITO = "https://concessionariovelecoitalia.it"

PAGINA = """<html><head><title>Dove comprare Veleco in Italia</title></head><body>
<h1>Dove comprare Veleco</h1>
<p>Lo showroom e' a Genova Nervi, con 4 ruote da provare.</p>
<p id="fine">Scrivici per un appuntamento.</p>
</body></html>"""


def occasione(query="veleco rivenditori", pagina="/rivenditori-veleco-italia/",
              impressioni=92, clic=0, posizione=2.8, mancanti=("rivenditori",)):
    return {"query": query, "pagina": SITO + pagina, "impressioni": impressioni,
            "clic": clic, "posizione": posizione, "gruppo": ["non-nominata"],
            "mancanti": list(mancanti), "punteggio": 138.0}


def proposta(testo="<p>Siamo rivenditori ufficiali Veleco.</p>", tipo="paragrafo",
             punto='<p id="fine">', pagina="/rivenditori-veleco-italia/", query="veleco rivenditori"):
    return {"query": query, "pagina": SITO + pagina, "tipo": tipo,
            "testo": testo, "punto": punto}


class ProveCifre(unittest.TestCase):

    def prova_cifra_nuova_rifiutata(self):
        ok, nuove = P.cifre_ammesse("<p>Costa 2.200 euro.</p>", PAGINA)
        self.assertFalse(ok)
        self.assertIn("2.200", nuove)

    def prova_cifra_gia_sulla_pagina_ammessa(self):
        ok, nuove = P.cifre_ammesse("<p>Ha 4 ruote, come sai.</p>", PAGINA)
        self.assertTrue(ok, nuove)

    def prova_senza_cifre_ammesso(self):
        self.assertTrue(P.cifre_ammesse("<p>Siamo rivenditori ufficiali.</p>", PAGINA)[0])

    def prova_il_numero_non_si_prende_da_un_pezzo_piu_lungo(self):
        # «160 kg» non autorizza «16 kg»: il confronto e' sul numero intero
        ok, nuove = P.cifre_ammesse("<p>Pesa 16 kg.</p>", "<p>Portata 160 kg</p>")
        self.assertFalse(ok)
        self.assertIn("16", nuove)


class ProveImpronta(unittest.TestCase):

    def prova_impronta_stabile(self):
        self.assertEqual(P.impronta(proposta()), P.impronta(proposta()))

    def prova_una_virgola_cambia_l_impronta(self):
        a = P.impronta(proposta("<p>Siamo rivenditori ufficiali Veleco.</p>"))
        b = P.impronta(proposta("<p>Siamo rivenditori ufficiali Veleco,</p>"))
        self.assertNotEqual(a, b)

    def prova_il_punto_cambia_l_impronta(self):
        self.assertNotEqual(P.impronta(proposta(punto='<p id="fine">')),
                            P.impronta(proposta(punto="<h1>")))


class ProvePrepara(unittest.TestCase):

    def prova_proposta_buona(self):
        p, motivo = P.prepara(occasione(), PAGINA, "<p>Siamo rivenditori ufficiali Veleco.</p>",
                              "paragrafo", '<p id="fine">', "2026-12-07")
        self.assertIsNotNone(p, motivo)
        for campo in ("ident", "data", "query", "pagina", "tipo", "testo", "punto", "prima",
                      "dopo", "impronta", "impronta_pagina", "scadenza", "stato", "motivo"):
            self.assertIn(campo, p)
        self.assertEqual(p["stato"], "proposta")
        self.assertEqual(p["scadenza"], "2026-12-14")      # 7 giorni

    def prova_cifra_nuova_ferma_la_proposta(self):
        p, _ = P.prepara(occasione(), PAGINA, "<p>Costa 2.200 euro.</p>", "paragrafo",
                         '<p id="fine">', "2026-12-07")
        self.assertIsNone(p)

    def prova_cifra_nuova_dice_perche(self):
        # 7 non e' su quella pagina e non ha unita': e' il ramo «cifra nuova»
        _, motivo = P.prepara(occasione(), PAGINA, "<p>Siamo rivenditori in 7 regioni.</p>",
                              "paragrafo", '<p id="fine">', "2026-12-07")
        self.assertIn("cifra", motivo.lower())

    def prova_pagina_legale_mai_proposta(self):
        p, motivo = P.prepara(occasione(pagina="/condizioni-vendita/"), PAGINA,
                              "<p>Siamo rivenditori.</p>", "paragrafo", '<p id="fine">',
                              "2026-12-07")
        self.assertIsNone(p)
        self.assertIn("legale", motivo.lower())

    def prova_tipo_sconosciuto_rifiutato(self):
        p, _ = P.prepara(occasione(), PAGINA, "<p>x</p>", "riscrittura-totale",
                         '<p id="fine">', "2026-12-07")
        self.assertIsNone(p)

    def prova_punto_che_non_esiste_rifiutato(self):
        p, _ = P.prepara(occasione(), PAGINA, "<p>Siamo rivenditori.</p>", "paragrafo",
                         '<p id="non-c-e">', "2026-12-07")
        self.assertIsNone(p)

    def prova_punto_su_una_riga_con_cifre_rifiutato(self):
        # la riga dello showroom contiene «4 ruote»: non si inserisce li'
        p, motivo = P.prepara(occasione(), PAGINA, "<p>Siamo rivenditori.</p>", "paragrafo",
                              "<p>Lo showroom", "2026-12-07")
        self.assertIsNone(p)
        self.assertIn("cifr", motivo.lower())

    def prova_testo_che_non_nomina_la_parola_cercata_rifiutato(self):
        # una proposta che non aggiunge la parola mancante non serve a niente
        p, motivo = P.prepara(occasione(), PAGINA, "<p>Siamo i migliori.</p>", "paragrafo",
                              '<p id="fine">', "2026-12-07")
        self.assertIsNone(p)


class ProveRegistro(unittest.TestCase):

    def setUp(self):
        self.cartella = tempfile.mkdtemp()
        self.percorso = os.path.join(self.cartella, "proposte.jsonl")

    def voce(self, ident, stato, pagina="/a/", query="veleco rivenditori", data="2026-12-01"):
        return {"ident": ident, "stato": stato, "pagina": SITO + pagina, "query": query,
                "data": data, "scadenza": "2026-12-08", "impronta": "x" * 64}

    def prova_annota_e_rilegge(self):
        P.annota(self.voce("a1", "proposta"), self.percorso)
        self.assertEqual(len(P.leggi_registro(self.percorso)), 1)

    def prova_registro_che_non_esiste_e_vuoto(self):
        self.assertEqual(P.leggi_registro(os.path.join(self.cartella, "niente.jsonl")), [])

    def prova_riga_rotta_non_fa_cadere_tutto(self):
        with open(self.percorso, "w", encoding="utf-8") as f:
            f.write('{"ident":"a1","stato":"proposta"}\n{non json\n')
        self.assertEqual(len(P.leggi_registro(self.percorso)), 1)

    def prova_aggiorna_stato(self):
        P.annota(self.voce("a1", "proposta"), self.percorso)
        P.aggiorna_stato("a1", "scartata", self.percorso, "Maurizio ha detto no")
        voci = P.leggi_registro(self.percorso)
        ultima = [v for v in voci if v["ident"] == "a1"][-1]
        self.assertEqual(ultima["stato"], "scartata")
        self.assertEqual(ultima["motivo"], "Maurizio ha detto no")

    def prova_stato_corrente_e_l_ultimo(self):
        P.annota(self.voce("a1", "proposta"), self.percorso)
        P.aggiorna_stato("a1", "approvata", self.percorso)
        P.aggiorna_stato("a1", "applicata", self.percorso)
        self.assertEqual(P.stato_corrente("a1", P.leggi_registro(self.percorso)), "applicata")


class ProveDaProporre(unittest.TestCase):

    def voce(self, ident, stato, pagina="/a/", query="q", data="2026-12-01"):
        # la scadenza segue la data, come la calcola prepara(): 7 giorni
        scadenza = (datetime.date.fromisoformat(data)
                    + datetime.timedelta(days=P.GIORNI_GETTONE)).isoformat()
        return {"ident": ident, "stato": stato, "pagina": SITO + pagina, "query": query,
                "data": data, "quando": data, "scadenza": scadenza, "impronta": "x" * 64}

    def prova_query_scartata_non_torna_mai_piu(self):
        reg = [self.voce("a1", "scartata", "/a/", "veleco rivenditori")]
        o = [occasione(query="veleco rivenditori", pagina="/a/")]
        self.assertEqual(P.da_proporre(o, reg, "2026-12-20"), [])

    def prova_pagina_applicata_non_si_ritocca_per_28_giorni(self):
        reg = [self.voce("a1", "applicata", "/a/", "altra query", data="2026-12-01")]
        o = [occasione(query="veleco rivenditori", pagina="/a/")]
        self.assertEqual(P.da_proporre(o, reg, "2026-12-11"), [])        # 10 giorni
        self.assertEqual(len(P.da_proporre(o, reg, "2026-12-30")), 1)    # 29 giorni

    def prova_proposta_ancora_aperta_non_si_ridoppia(self):
        reg = [self.voce("a1", "proposta", "/a/", "veleco rivenditori")]
        o = [occasione(query="veleco rivenditori", pagina="/a/")]
        self.assertEqual(P.da_proporre(o, reg, "2026-12-03"), [])

    def prova_al_massimo_tre(self):
        o = [occasione(query="q%d" % i, pagina="/p%d/" % i, mancanti=["q%d" % i]) for i in range(8)]
        self.assertEqual(len(P.da_proporre(o, [], "2026-12-07")), 3)

    def prova_una_sola_proposta_per_pagina_per_giro(self):
        o = [occasione(query="q1", pagina="/a/", mancanti=["q1"]),
             occasione(query="q2", pagina="/a/", mancanti=["q2"])]
        self.assertEqual(len(P.da_proporre(o, [], "2026-12-07")), 1)

    def prova_scadute_si_marcano_solo_se_ci_sono_occasioni(self):
        # Search Console muta non deve far scadere niente: lo decide il tempo, non il vuoto
        reg = [self.voce("a1", "proposta", "/a/", "q", data="2026-11-01")]
        self.assertEqual(P.da_scadere(reg, "2026-12-07"), ["a1"])
        self.assertEqual(P.da_scadere(reg, "2026-11-03"), [])


if __name__ == "__main__":
    unittest.main()


class ProveCifreConUnita(unittest.TestCase):
    """Un prezzo o un dato tecnico non passa nemmeno se e' gia' su quella pagina."""

    CON_PREZZO = "<p>Da noi il Faster costa 2.200 € e pesa 116 kg.</p>"

    def prova_prezzo_gia_sulla_pagina_comunque_rifiutato(self):
        ok, numeri = P.cifre_ammesse("<p>Costa 2.200 €.</p>", self.CON_PREZZO)
        self.assertFalse(ok)
        self.assertIn("2.200", numeri)

    def prova_peso_gia_sulla_pagina_comunque_rifiutato(self):
        self.assertFalse(P.cifre_ammesse("<p>Pesa 116 kg.</p>", self.CON_PREZZO)[0])

    def prova_euro_a_parole_rifiutato(self):
        self.assertFalse(P.cifre_ammesse("<p>Costa 2200 euro.</p>", self.CON_PREZZO)[0])

    def prova_tempi_rifiutati(self):
        self.assertFalse(P.cifre_ammesse("<p>Arriva in 90 giorni.</p>",
                                         "<p>90 giorni</p>")[0])

    def prova_quattro_ruote_passa(self):
        ok, numeri = P.cifre_ammesse("<p>Ha 4 ruote.</p>", "<p>Scooter a 4 ruote</p>")
        self.assertTrue(ok, numeri)

    def prova_il_motivo_dice_che_e_un_prezzo(self):
        _, motivo = P.prepara(occasione(), self.CON_PREZZO + PAGINA,
                              "<p>I rivenditori lo vendono a 2.200 €.</p>", "paragrafo",
                              '<p id="fine">', "2026-12-07")
        self.assertIn("prezzo", motivo.lower())


class ProveCifreScritteConLeEntita(unittest.TestCase):
    """Sul sito gli euro si scrivono «&euro;»: un prezzo cosi' non deve sfuggire."""

    def prova_euro_come_entita_e_un_prezzo(self):
        ok, numeri = P.cifre_ammesse("<p>Costa 2.200 &euro;.</p>", "<p>2.200 &euro;</p>")
        self.assertFalse(ok)
        self.assertIn("2.200", numeri)

    def prova_euro_come_entita_numerica_e_un_prezzo(self):
        self.assertFalse(P.cifre_ammesse("<p>Costa 2.200 &#8364;.</p>", "<p>x</p>")[0])

    def prova_una_cifra_dentro_un_tag_non_si_conta(self):
        # il «4» di un nome di classe non e' un dato della pagina
        self.assertEqual(P.cifre('<p class="col4">niente numeri</p>'), [])

    def prova_prepara_ferma_il_prezzo_scritto_con_le_entita(self):
        p, motivo = P.prepara(occasione(), PAGINA, "<p>Un Faster costa 2.200 &euro;.</p>",
                              "paragrafo", '<p id="fine">', "2026-12-07")
        self.assertIsNone(p)
        self.assertIn("prezzo", motivo.lower())
