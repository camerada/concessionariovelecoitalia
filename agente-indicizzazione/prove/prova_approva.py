# -*- coding: utf-8 -*-
"""Prove della pagina di conferma.

La pagina si esegue davvero, con il PHP a riga di comando: niente socket e niente rete, si
riempiono `$_GET`, `$_POST` e `$_SERVER` e si include il file. Se il PHP non c'e' (puo'
succedere su un'altra macchina) le prove si saltano invece di dare un falso verde.
"""
import hashlib, io, json, os, re, shutil, subprocess, tempfile, unittest

import posta

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.dirname(os.path.dirname(QUI))
SORGENTE = os.path.join(RADICE, "public_html", "approva", "index.php")
PHP = shutil.which("php")


def esegui(cartella, metodo="GET", parametri=None):
    """Esegue la pagina e torna quello che stampa."""
    parametri = parametri or {}
    prologo = (
        "$_SERVER['REQUEST_METHOD']=%s;"
        "$_SERVER['REMOTE_ADDR']='203.0.113.9';"
        "$_SERVER['HTTP_USER_AGENT']='prova';"
        "$_GET=%s; $_POST=%s; $_REQUEST=array_merge($_GET,$_POST);"
        % (php_valore(metodo),
           php_valore(parametri if metodo == "GET" else {}),
           php_valore(parametri if metodo == "POST" else {}))
    )
    codice = prologo + "include %s;" % php_valore(os.path.join(cartella, "index.php"))
    r = subprocess.run([PHP, "-d", "error_reporting=E_ALL", "-r", codice],
                       capture_output=True, text=True, timeout=30)
    return r.stdout + r.stderr


def php_valore(v):
    if isinstance(v, dict):
        return "array(%s)" % ",".join("%s=>%s" % (php_valore(k), php_valore(x))
                                      for k, x in v.items())
    return "'" + str(v).replace("\\", "\\\\").replace("'", "\\'") + "'"


@unittest.skipUnless(PHP, "il php a riga di comando non c'e' su questa macchina")
class ProveApprova(unittest.TestCase):

    def setUp(self):
        self.radice = tempfile.mkdtemp()
        self.approva = os.path.join(self.radice, "public_html", "approva")
        self.aperte = os.path.join(self.approva, "aperte")
        self.esiti = os.path.join(self.approva, "esiti")
        os.makedirs(self.aperte)
        os.makedirs(self.esiti)
        shutil.copy(SORGENTE, os.path.join(self.approva, "index.php"))
        self.verbali = os.path.join(self.radice, "approvazioni")

    def apri(self, gettone="a" * 32, scadenza="2099-01-01", query="veleco rivenditori",
             testo="<p>Siamo <strong>rivenditori</strong> ufficiali.</p>"):
        impronta = hashlib.sha256(gettone.encode()).hexdigest()
        dati = {"ident": "2026-12-01-abcdef12", "impronta": "f" * 64, "scadenza": scadenza,
                "query": query, "pagina": "https://concessionariovelecoitalia.it/x/",
                "tipo": "paragrafo", "cosa_fa": "Aggiunge un paragrafo alla pagina.",
                "testo": testo, "prima": "<div>", "impressioni": 92, "posizione": 2.8}
        with open(os.path.join(self.aperte, impronta + ".json"), "w", encoding="utf-8") as f:
            json.dump(dati, f, ensure_ascii=False)
        return gettone

    def files(self, cartella):
        return [n for n in os.listdir(cartella) if not n.startswith(".")] \
            if os.path.isdir(cartella) else []

    # ---------------------------------------------------------------- primo passo
    def prova_gettone_sconosciuto_non_apre_niente(self):
        fuori = esegui(self.approva, "GET", {"g": "b" * 32, "r": "si"})
        self.assertIn("non", fuori.lower())
        self.assertEqual(self.files(self.esiti), [])
        self.assertEqual(self.files(self.verbali), [])

    def prova_il_primo_passo_non_scrive_niente(self):
        g = self.apri()
        esegui(self.approva, "GET", {"g": g, "r": "si"})
        self.assertEqual(self.files(self.esiti), [])
        self.assertEqual(self.files(self.verbali), [])
        self.assertEqual(len(self.files(self.aperte)), 1)       # la proposta resta aperta

    def prova_il_primo_passo_rimostra_la_frase_e_chiede_conferma(self):
        g = self.apri()
        fuori = esegui(self.approva, "GET", {"g": g, "r": "si"})
        self.assertIn("Siamo rivenditori ufficiali.", fuori)    # la frase, senza i tag
        self.assertIn("<form method=\"post\"", fuori)
        self.assertIn("veleco rivenditori", fuori)

    def prova_il_primo_passo_mostra_tutti_e_due_i_pulsanti(self):
        g = self.apri()
        fuori = esegui(self.approva, "GET", {"g": g, "r": "si"})
        self.assertIn('name="r" value="si"', fuori)
        self.assertIn('name="r" value="no"', fuori)
        # un solo modulo: la scelta la fa il pulsante, non l'indirizzo dell'email
        self.assertEqual(fuori.count("<form method=\"post\""), 1)
        self.assertNotIn('type="hidden" name="r"', fuori)

    def prova_i_due_pulsanti_ci_sono_anche_entrando_dal_no(self):
        g = self.apri()
        fuori = esegui(self.approva, "GET", {"g": g, "r": "no"})
        self.assertIn('name="r" value="si"', fuori)
        self.assertIn('name="r" value="no"', fuori)

    def prova_proposta_scaduta_rifiutata(self):
        g = self.apri(scadenza="2020-01-01")
        fuori = esegui(self.approva, "GET", {"g": g, "r": "si"})
        self.assertIn("scadut", fuori.lower())
        self.assertEqual(self.files(self.esiti), [])

    # ---------------------------------------------------------------- secondo passo
    def prova_il_si_scrive_il_segnale_e_il_verbale(self):
        g = self.apri()
        fuori = esegui(self.approva, "POST", {"g": g, "r": "si"})
        self.assertIn("Approvata", fuori)
        esiti = self.files(self.esiti)
        self.assertEqual(len(esiti), 1)
        with open(os.path.join(self.esiti, esiti[0]), encoding="utf-8") as f:
            segnale = json.load(f)
        self.assertEqual(segnale["risposta"], "si")
        self.assertEqual(segnale["ident"], "2026-12-01-abcdef12")
        self.assertEqual(segnale["impronta"], "f" * 64)
        self.assertEqual(len(self.files(self.verbali)), 1)       # il verbale, fuori dal sito

    def prova_il_verbale_sta_fuori_da_public_html(self):
        g = self.apri()
        esegui(self.approva, "POST", {"g": g, "r": "si"})
        self.assertTrue(os.path.isdir(self.verbali))
        self.assertNotIn("public_html", os.path.relpath(self.verbali, self.radice))

    def prova_il_no_si_registra_come_no(self):
        g = self.apri()
        fuori = esegui(self.approva, "POST", {"g": g, "r": "no"})
        self.assertIn("lascio stare", fuori.lower())
        with open(os.path.join(self.esiti, self.files(self.esiti)[0]), encoding="utf-8") as f:
            self.assertEqual(json.load(f)["risposta"], "no")

    def prova_il_gettone_e_usa_e_getta(self):
        g = self.apri()
        esegui(self.approva, "POST", {"g": g, "r": "si"})
        self.assertEqual(self.files(self.aperte), [])            # il file aperto e' sparito
        fuori = esegui(self.approva, "POST", {"g": g, "r": "si"})
        self.assertIn("non", fuori.lower())
        self.assertEqual(len(self.files(self.esiti)), 1)         # non ne ha scritto un secondo

    def prova_il_nome_del_segnale_non_e_il_gettone(self):
        g = self.apri()
        esegui(self.approva, "POST", {"g": g, "r": "si"})
        nome = self.files(self.esiti)[0]
        self.assertNotIn(g, nome)
        self.assertIn(hashlib.sha256(g.encode()).hexdigest(), nome)

    def prova_un_post_senza_scelta_non_approva(self):
        """Se `r` manca, o non e' ne' si' ne' no, non si scrive niente: approvare per
        difetto, su una pagina che autorizza, sarebbe il difetto sbagliato."""
        for parametri in ({}, {"r": ""}, {"r": "SI"}, {"r": "forse"}, {"r": "si "}):
            g = self.apri()
            fuori = esegui(self.approva, "POST", dict(parametri, g=g))
            self.assertEqual(self.files(self.esiti), [], str(parametri))
            self.assertEqual(self.files(self.verbali), [], str(parametri))
            self.assertEqual(len(self.files(self.aperte)), 1, str(parametri))
            self.assertIn("Confermi?", fuori)                    # rimostra la pagina
            os.remove(os.path.join(self.aperte, self.files(self.aperte)[0]))

    # ---------------------------------------------------------------- cattiverie
    def prova_niente_script_nella_pagina(self):
        g = self.apri(query="<script>alert(1)</script>")
        fuori = esegui(self.approva, "GET", {"g": g, "r": "si"})
        self.assertNotIn("<script>alert", fuori)
        self.assertIn("&lt;script&gt;", fuori)

    def prova_un_testo_con_tag_non_finisce_crudo_nella_pagina(self):
        g = self.apri(testo='<p onmouseover="rubare()">ciao</p>')
        fuori = esegui(self.approva, "GET", {"g": g, "r": "si"})
        self.assertNotIn('onmouseover="rubare()"', fuori)

    def prova_un_gettone_che_prova_a_uscire_dalla_cartella(self):
        for cattivo in ("../../etc/passwd", "a/../../b", "..%2F..%2Fx", "a" * 200):
            fuori = esegui(self.approva, "GET", {"g": cattivo, "r": "si"})
            self.assertIn("non", fuori.lower())
            self.assertEqual(self.files(self.esiti), [], cattivo)

    def prova_nessun_errore_php(self):
        g = self.apri()
        for metodo in ("GET", "POST"):
            fuori = esegui(self.approva, metodo, {"g": self.apri() if metodo == "POST" else g,
                                                  "r": "si"})
            for brutto in ("Warning:", "Fatal error", "Parse error", "Deprecated:"):
                self.assertNotIn(brutto, fuori)


class IndirizzoCorto(unittest.TestCase):
    """La regola del `.htaccess` che serve `/ok/<gettone>` senza redirect.

    Apache qui non c'e', quindi si prova quello che si puo' provare: che la regola esista, che
    sia una riscrittura interna (nessun R=301 o R=302, altrimenti Gmail rimostrerebbe la sua
    pagina di avviso) e che la sua espressione accetti i gettoni veri e rifiuti il resto.
    """

    HTACCESS = os.path.join(RADICE, "public_html", ".htaccess")

    def regola(self):
        for r in io.open(self.HTACCESS, encoding="utf-8").read().splitlines():
            if r.strip().startswith("RewriteRule ^ok/"):
                return r.strip()
        return None

    def prova_la_regola_c_e(self):
        r = self.regola()
        self.assertIsNotNone(r, "manca la regola ^ok/ nel .htaccess")
        self.assertIn("/approva/index.php?g=$1", r)

    def prova_e_una_riscrittura_non_un_redirect(self):
        r = self.regola()
        for brutto in ("R=301", "R=302", "R=303", "[R", "http://", "https://"):
            self.assertNotIn(brutto, r)

    def prova_l_espressione_accetta_i_gettoni_veri_e_basta(self):
        pezzi = self.regola().split()
        espressione = re.compile(pezzi[1] if pezzi[1].startswith("^") else pezzi[1])
        g, _ = posta.gettone()
        # Apache confronta il percorso senza la barra iniziale: «ok/<gettone>»
        for buono in ("ok/" + g, "ok/" + g + "/"):
            self.assertTrue(espressione.match(buono), buono)
        for cattivo in ("ok/", "ok/abc", "ok/../../etc/passwd", "ok/" + g.upper(),
                        "ok/" + g + "-x", "ok", "approva/" + g):
            self.assertIsNone(espressione.match(cattivo), cattivo)

    def prova_l_indirizzo_dell_email_passa_la_regola(self):
        """Il link che posta.py scrive deve essere servito da questa regola, non da altro."""
        pezzi = self.regola().split()
        espressione = re.compile(pezzi[1])
        g, _ = posta.gettone()
        percorso = posta.collegamento(g).split("concessionariovelecoitalia.it/", 1)[1]
        self.assertTrue(espressione.match(percorso), percorso)


if __name__ == "__main__":
    unittest.main()
