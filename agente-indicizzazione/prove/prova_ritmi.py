# -*- coding: utf-8 -*-
"""Prove dell'innesto nei due ritmi: interruttore di stop, esecuzione, proposte."""
import datetime, json, os, shutil, tempfile, unittest

import comune as C
import esecuzione as E
import proposte as P

SITO = "https://concessionariovelecoitalia.it"

PAGINA = """<html><head><title>Dove comprare Veleco</title>
<link rel="canonical" href="https://concessionariovelecoitalia.it/x/"></head><body>
<h1>Dove comprare Veleco</h1>
<p><a href="/contatti/">Contatti</a></p>
<div class="trust-row">ancora</div>
</body></html>"""


class ProveFermo(unittest.TestCase):

    def setUp(self):
        self.cartella = tempfile.mkdtemp()

    def prova_senza_il_file_non_e_fermo(self):
        self.assertFalse(C.fermo(self.cartella))

    def prova_col_file_e_fermo(self):
        open(os.path.join(self.cartella, "ferma"), "w").write("basta")
        self.assertTrue(C.fermo(self.cartella))

    def prova_il_motivo_si_legge(self):
        open(os.path.join(self.cartella, "ferma"), "w").write("fermato da Maurizio")
        self.assertIn("Maurizio", C.motivo_fermo(self.cartella))

    def prova_un_file_vuoto_ferma_lo_stesso(self):
        open(os.path.join(self.cartella, "ferma"), "w").write("")
        self.assertTrue(C.fermo(self.cartella))


class ProveEsecuzione(unittest.TestCase):

    def setUp(self):
        self.radice = tempfile.mkdtemp()
        self.sito = os.path.join(self.radice, "public_html")
        os.makedirs(os.path.join(self.sito, "x"))
        self.file = os.path.join(self.sito, "x", "index.html")
        with open(self.file, "w", encoding="utf-8") as f:
            f.write(PAGINA)
        self.registro = os.path.join(self.radice, "proposte.jsonl")
        self.p = self.proposta()
        P.annota(self.p, self.registro)

    def proposta(self, testo="<p>Siamo rivenditori ufficiali.</p>"):
        p = {"ident": "2026-12-01-aaaa1111", "data": "2026-12-01", "query": "veleco rivenditori",
             "pagina": SITO + "/x/", "tipo": "paragrafo", "testo": testo,
             "punto": '<div class="trust-row">', "mancanti": ["rivenditori"],
             "prima": '<div class="trust-row">ancora</div>', "dopo": "",
             "impronta_pagina": P.impronta_testo(PAGINA), "scadenza": "2026-12-08",
             "stato": "proposta", "motivo": ""}
        p["impronta"] = P.impronta(p)
        return p

    def esito(self, risposta="si", impronta=None, quando="2026-12-02"):
        return {"ident": self.p["ident"], "risposta": risposta,
                "impronta": impronta or self.p["impronta"], "quando": quando,
                "file": "abc.json"}

    def prova_senza_esiti_non_tocca_niente(self):
        r = E.esegui_approvate([], "2026-12-02", self.sito, self.registro)
        self.assertEqual(r["da_caricare"], [])
        self.assertEqual(open(self.file, encoding="utf-8").read(), PAGINA)

    def prova_un_si_modifica_il_file_e_lo_mette_da_caricare(self):
        r = E.esegui_approvate([self.esito()], "2026-12-02", self.sito, self.registro)
        self.assertEqual(r["da_caricare"], ["x/index.html"])
        self.assertIn("Siamo rivenditori ufficiali.", open(self.file, encoding="utf-8").read())

    def prova_dopo_il_si_lo_stato_e_approvata_non_applicata(self):
        # «applicata» si scrive solo quando chi chiama conferma che e' online
        E.esegui_approvate([self.esito()], "2026-12-02", self.sito, self.registro)
        self.assertEqual(P.stato_corrente(self.p["ident"], P.leggi_registro(self.registro)),
                         "approvata")

    def prova_la_conferma_del_caricamento_mette_applicata(self):
        E.esegui_approvate([self.esito()], "2026-12-02", self.sito, self.registro)
        E.conferma_caricamento([self.p["ident"]], self.registro)
        self.assertEqual(P.stato_corrente(self.p["ident"], P.leggi_registro(self.registro)),
                         "applicata")

    def prova_un_no_scarta_e_non_tocca_il_file(self):
        r = E.esegui_approvate([self.esito(risposta="no")], "2026-12-02", self.sito, self.registro)
        self.assertEqual(r["da_caricare"], [])
        self.assertEqual(open(self.file, encoding="utf-8").read(), PAGINA)
        self.assertEqual(P.stato_corrente(self.p["ident"], P.leggi_registro(self.registro)),
                         "scartata")

    def prova_la_pagina_cambiata_a_mano_non_si_sovrascrive(self):
        with open(self.file, "w", encoding="utf-8") as f:
            f.write(PAGINA.replace("Veleco</h1>", "Veleco (nuovo)</h1>"))
        r = E.esegui_approvate([self.esito()], "2026-12-02", self.sito, self.registro)
        self.assertEqual(r["da_caricare"], [])
        self.assertTrue(any("cambiata" in n.lower() for n in r["note"]))
        self.assertIn("(nuovo)", open(self.file, encoding="utf-8").read())

    def prova_due_giri_nello_stesso_giorno_applicano_una_volta_sola(self):
        E.esegui_approvate([self.esito()], "2026-12-02", self.sito, self.registro)
        E.conferma_caricamento([self.p["ident"]], self.registro)
        prima = open(self.file, encoding="utf-8").read()
        r = E.esegui_approvate([self.esito()], "2026-12-02", self.sito, self.registro)
        self.assertEqual(r["da_caricare"], [])
        self.assertEqual(open(self.file, encoding="utf-8").read(), prima)

    def prova_un_esito_gia_letto_non_si_rilegge(self):
        letti = os.path.join(self.radice, "esiti-letti.json")
        E.esegui_approvate([self.esito()], "2026-12-02", self.sito, self.registro,
                           percorso_letti=letti)
        self.assertIn("abc.json", json.load(open(letti)))
        r = E.esegui_approvate([self.esito()], "2026-12-02", self.sito, self.registro,
                               percorso_letti=letti)
        self.assertEqual(r["da_caricare"], [])

    def prova_la_pagina_che_non_esiste_in_locale_e_una_nota(self):
        p = self.proposta()
        p["pagina"] = SITO + "/sparita/"
        p["impronta"] = P.impronta(p)
        P.annota(p, self.registro)
        r = E.esegui_approvate([{"ident": p["ident"], "risposta": "si",
                                 "impronta": p["impronta"], "quando": "2026-12-02"}],
                               "2026-12-02", self.sito, self.registro)
        self.assertEqual(r["da_caricare"], [])
        self.assertTrue(r["note"])


class ProveComponiProposte(unittest.TestCase):

    def setUp(self):
        self.radice = tempfile.mkdtemp()
        self.sito = os.path.join(self.radice, "public_html")
        os.makedirs(os.path.join(self.sito, "x"))
        with open(os.path.join(self.sito, "x", "index.html"), "w", encoding="utf-8") as f:
            f.write(PAGINA)
        self.registro = os.path.join(self.radice, "proposte.jsonl")

    def candidato(self, testo="<p>Siamo rivenditori ufficiali.</p>"):
        return {"occasione": {"query": "veleco rivenditori", "pagina": SITO + "/x/",
                              "impressioni": 92, "clic": 0, "posizione": 2.8,
                              "gruppo": ["non-nominata"], "mancanti": ["rivenditori"],
                              "punteggio": 138.0},
                "testo": testo, "tipo": "paragrafo", "punto": '<div class="trust-row">'}

    def prova_un_candidato_buono_diventa_proposta_con_gettone(self):
        r = E.componi_proposte([self.candidato()], "2026-12-01", self.sito, self.registro)
        self.assertEqual(len(r["proposte"]), 1)
        ident = r["proposte"][0]["ident"]
        self.assertIn(ident, r["gettoni"])
        # il gettone non finisce nel registro
        righe = open(self.registro, encoding="utf-8").read()
        self.assertNotIn(r["gettoni"][ident], righe)
        self.assertIn("impronta_gettone", json.loads(righe.splitlines()[0]))

    def prova_un_candidato_con_un_prezzo_viene_fermato_e_spiegato(self):
        r = E.componi_proposte([self.candidato("<p>Costa 2.200 €.</p>")], "2026-12-01",
                               self.sito, self.registro)
        self.assertEqual(r["proposte"], [])
        self.assertTrue(any("prezzo" in n.lower() for n in r["note"]))

    def prova_i_file_da_caricare_sono_uno_per_proposta(self):
        r = E.componi_proposte([self.candidato()], "2026-12-01", self.sito, self.registro)
        self.assertEqual(len(r["da_caricare"]), 1)
        nome, contenuto = r["da_caricare"][0]
        self.assertTrue(nome.startswith("approva/aperte/"))
        self.assertIn("2026-12-08", contenuto)


class ProveGuardiano(unittest.TestCase):

    def prova_storico_fresco_nessun_allarme(self):
        storia = [{"tipo": "giornaliero", "data": "2026-12-01"}]
        self.assertEqual(E.guardiano(storia, "2026-12-01"), [])

    def prova_giornaliero_in_ritardo_si_vede(self):
        storia = [{"tipo": "giornaliero", "data": "2026-11-25"}]
        a = E.guardiano(storia, "2026-12-01")
        self.assertTrue(any("giornaliero" in x.lower() for x in a))

    def prova_settimanale_in_ritardo_si_vede(self):
        storia = [{"tipo": "giornaliero", "data": "2026-12-01"},
                  {"tipo": "settimanale", "data": "2026-11-01"}]
        self.assertTrue(any("settimanale" in x.lower() for x in E.guardiano(storia, "2026-12-01")))

    def prova_storico_vuoto_non_esplode(self):
        self.assertIsInstance(E.guardiano([], "2026-12-01"), list)


if __name__ == "__main__":
    unittest.main()
