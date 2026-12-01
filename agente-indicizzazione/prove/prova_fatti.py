# -*- coding: utf-8 -*-
import unittest
import fatti

R = fatti.carica_registro()


class ProvaEstrazione(unittest.TestCase):
    def prova_trova_il_prezzo(self):
        trovati = dict(fatti.dati_nel_testo("Il Faster costa 2.200 €."))
        self.assertIn("2.200 €", trovati)

    def prova_ignora_i_numeri_senza_unita(self):
        # Review Focus 2: se questi contassero, l'agente non potrebbe mai scrivere niente
        for testo in ["Lo scooter a 3 ruote", "La guida ha 10 domande",
                      "Genova Nervi, 16167", "Chiama il 328 975 4412"]:
            self.assertEqual(fatti.dati_nel_testo(testo), [], testo)


class ProvaControllo(unittest.TestCase):
    def prova_passa_il_dato_del_registro(self):
        ok, motivi = fatti.controlla("Il Faster Piombo Gel costa 2.200 €.", R)
        self.assertTrue(ok, motivi)

    def prova_blocca_il_valore_inventato(self):
        ok, motivi = fatti.controlla("Il Faster costa 2.300 €.", R)
        self.assertFalse(ok)
        self.assertTrue(any("2.300 €" in m for m in motivi))

    def prova_blocca_la_forma_diversa(self):
        # Review Focus 1: il valore e' giusto, la forma no
        for forma in ["2200 €", "€ 2.200", "2.200€", "2200 euro"]:
            ok, motivi = fatti.controlla("Costa %s." % forma, R)
            self.assertFalse(ok, forma)
            self.assertTrue(any("forma" in m for m in motivi), (forma, motivi))

    def prova_la_V_di_Veleco_non_e_un_dato(self):
        ok, motivi = fatti.controlla("Il Veleco Faster e' un mezzo per anziani.", R)
        self.assertTrue(ok, motivi)

    def prova_blocca_il_peso_vecchio(self):
        ok, _ = fatti.controlla("Pesa 133 kg.", R)
        self.assertFalse(ok)

    def prova_passa_il_peso_del_manuale(self):
        ok, motivi = fatti.controlla("Pesa 116 kg nella versione a piombo.", R)
        self.assertTrue(ok, motivi)


class ProvaModifica(unittest.TestCase):
    def prova_guarda_solo_le_righe_cambiate(self):
        prima = "Costa 2.200 €.\nConsegna compresa."
        dopo = "Costa 2.200 €.\nConsegna compresa in tutta Italia continentale."
        ok, motivi = fatti.controlla_modifica(prima, dopo, R)
        self.assertTrue(ok, motivi)

    def prova_blocca_una_riga_cambiata_con_un_valore_nuovo(self):
        prima = "Costa 2.200 €."
        dopo = "Costa 1.999 €."
        ok, _ = fatti.controlla_modifica(prima, dopo, R)
        self.assertFalse(ok)


class ProvaOmissioni(unittest.TestCase):
    def prova_delivery_time_e_una_omissione_deliberata(self):
        o = fatti.omissione("deliveryTime", R)
        self.assertIsNotNone(o)
        self.assertEqual(o["quando"], "2026-11-04")


class ProvaServeApprovazione(unittest.TestCase):
    def prova_le_pagine_legali_sempre(self):
        for pagina in ("condizioni-vendita", "privacy-policy", "cookie-policy"):
            serve, motivo = fatti.serve_approvazione("public_html/%s/index.html" % pagina)
            self.assertTrue(serve, pagina)
            self.assertIn("legale", motivo.lower())

    def prova_una_pagina_normale_no(self):
        serve, _ = fatti.serve_approvazione("public_html/chi-siamo/index.html")
        self.assertFalse(serve)

    def prova_una_pagina_nuova_sempre(self):
        serve, motivo = fatti.serve_approvazione("public_html/guida/nuovo-articolo/index.html")
        self.assertTrue(serve)
        self.assertIn("nuova", motivo.lower())

    def prova_i_campi_dei_dati_strutturati_sempre(self):
        for campo in ("price", "availability", "shippingRate", "weight", "offers", "sku", "mpn"):
            serve, _ = fatti.serve_approvazione("public_html/index.html", campo=campo)
            self.assertTrue(serve, campo)

    def prova_un_campo_fra_le_omissioni_non_si_aggiunge(self):
        serve, motivo = fatti.serve_approvazione("public_html/index.html",
                                                 campo="deliveryTime", registro=R)
        self.assertTrue(serve)
        self.assertIn("i tempi si dicono all'ordine", motivo)


class ProvaRegistro(unittest.TestCase):
    def prova_ogni_dato_ha_i_campi_e_la_normale_coerente(self):
        ids = set()
        for d in R["dati"]:
            for campo in ("id", "forme", "normale", "fonte", "nota"):
                self.assertIn(campo, d, d.get("id"))
            self.assertNotIn(d["id"], ids)
            ids.add(d["id"])
            for forma in d["forme"]:
                self.assertEqual(fatti.dati_nel_testo(forma), [(forma, d["normale"])], forma)

    def prova_le_unita_del_registro_sono_quelle_del_codice(self):
        self.assertEqual(R["unita"], fatti.UNITA)

    def prova_copre_i_valori_del_progetto(self):
        da_coprire = ["2.200 €", "2.850 €", "116 kg", "100 kg", "1000 W", "60 V", "20 Ah", "45-60 km",
                      "12 km/h", "17°", "160 kg", "8 h", "4%", "2 anni"]
        for forma in da_coprire:
            ok, motivi = fatti.controlla("Garanzia: %s." % forma if forma == "2 anni" else "Dato: %s." % forma, R)
            self.assertTrue(ok, (forma, motivi))

    def prova_le_liste_del_registro_sono_quelle_attese(self):
        self.assertEqual(R["unita_prosa"], fatti.UNITA_PROSA)
        self.assertEqual(R["pagine_legali"], ["condizioni-vendita", "privacy-policy", "cookie-policy"])
        self.assertEqual(R["campi_strutturati"],
                         ["price", "lowPrice", "highPrice", "minPrice", "maxPrice", "priceCurrency",
                          "priceValidUntil", "priceSpecification", "unitPriceSpecification", "priceRange",
                          "availability", "shippingRate", "shippingDetails", "weight", "offers", "offer",
                          "sku", "mpn", "gtin", "brand", "itemCondition", "inProductGroupWithID",
                          "hasMerchantReturnPolicy", "aggregateRating", "review"])
        self.assertTrue(set(fatti.CAMPI_PREZZO) <= set(R["campi_strutturati"]), fatti.CAMPI_PREZZO)

    def prova_ogni_dato_in_unita_di_prosa_ha_il_contesto(self):
        for d in R["dati"]:
            if any(d["normale"].endswith(u.upper()) for u in R["unita_prosa"]):
                self.assertTrue(d.get("contesto"), d["id"])

    def prova_gli_id_dicono_cio_che_sono(self):
        ids = {d["id"] for d in R["dati"]}
        self.assertIn("risparmio-iva-piombo", ids)
        self.assertIn("reso-tracciato-sopra", ids)
        self.assertIn("soglia-controversie", ids)
        self.assertFalse({"risparmio-piombo", "contanti-limite", "contanti-tetto"} & ids)

    def prova_ha_le_quattro_omissioni_e_le_affermazioni(self):
        campi = {o["campo"] for o in R["omissioni"]}
        self.assertTrue({"deliveryTime", "tempi-di-consegna", "magazzino", "telefono-post-google"} <= campi)
        testo = " ".join(a["testo"] for a in R["affermazioni"])
        for pezzo in ("31/12/2026", "Italia continentale", "Sicilia e Sardegna"):
            self.assertIn(pezzo, testo)


class ProvaCasiLimite(unittest.TestCase):
    def prova_il_valore_giusto_in_maiuscolo_o_con_decimali_e_forma_sbagliata(self):
        for testo in ["Pesa 116 KG.", "Costa 2.200,00 €.", "Costa 2.200 EURO.", "Il 4 % di IVA."]:
            ok, motivi = fatti.controlla(testo, R)
            self.assertFalse(ok, testo)
            self.assertTrue(any("forma" in m for m in motivi), (testo, motivi))

    def prova_i_valori_vicini_non_sono_il_dato(self):
        for testo in ["Pesa 117 kg.", "Autonomia 45-70 km.", "Garanzia 3 anni.", "IVA al 5%.",
                      "Costa 2.200 $.", "La garanzia dura 10 anni."]:
            ok, motivi = fatti.controlla(testo, R)
            self.assertFalse(ok, testo)
        ok, motivi = fatti.controlla("Costa 2.200 $.", R)
        self.assertTrue(any("non risulta dal registro" in m for m in motivi), motivi)

    def prova_la_forma_del_sito_con_il_trattino_lungo_passa(self):
        ok, motivi = fatti.controlla("Autonomia 45–60 km e 1000W di potenza.", R)
        self.assertTrue(ok, motivi)

    def prova_il_codice_della_pagina_non_e_un_dato(self):
        riga = ('<div style="width:100%;height:100%" class="x">1° gennaio</div>'
                '<path d="M10 10h-8.979c-6.4 0-11.5h8"/>'
                '<style>.a{background:linear-gradient(160deg,var(--v) 0%,var(--w) 100%)}</style>'
                '<img src="data:image/png;base64,AAA100kg">')
        self.assertEqual(fatti.dati_nel_testo(riga), [])

    def prova_il_dato_dentro_i_dati_strutturati_si_controlla(self):
        riga = '{"@type":"Answer","text":"Il Faster costa 2.300 € con la batteria al litio."}'
        ok, _ = fatti.controlla(riga, R)
        self.assertFalse(ok)

    def prova_una_modifica_senza_dati_passa_anche_se_il_resto_ne_ha(self):
        prima = "Il Faster costa 2.200 €.\nUna riga."
        dopo = "Il Faster costa 2.200 €.\nUna riga piu' lunga e senza numeri."
        ok, motivi = fatti.controlla_modifica(prima, dopo, R)
        self.assertTrue(ok, motivi)

    def prova_la_riga_cambiata_con_il_dato_nella_forma_sbagliata_si_blocca(self):
        ok, motivi = fatti.controlla_modifica("Costa 2.200 €.", "Costa 2200 €.", R)
        self.assertFalse(ok)
        self.assertTrue(any("forma" in m for m in motivi))

    def prova_un_numero_strano_non_manda_in_errore(self):
        ok, _ = fatti.controlla("Versione 1.2.3 kg e 31.12.2026 h.", R)
        self.assertFalse(ok)

    def prova_l_eta_di_una_persona_non_e_un_dato(self):
        # Review Focus 2, il confine difficile: numero legittimo CON un'unita' della whitelist
        for testo in ["Pensato per chi ha piu' di 70 anni.", "Pensato per chi ha più di 70 anni.",
                      "Dopo i 65 anni la vista cambia.", "Per chi ha 80 anni.", "Dai 60 anni in su.",
                      "Oltre i 75 anni serve un parere.", "Persone di 70 anni di età.", "Over 65 anni."]:
            ok, motivi = fatti.controlla(testo, R)
            self.assertTrue(ok, (testo, motivi))

    def prova_le_forme_d_eta_valgono_solo_per_anni_e_fra_50_e_110(self):
        # un "oltre 10 anni" e' una promessa su ricambi o assistenza, non un'eta'
        for testo in ["Garantiamo i ricambi per oltre 10 anni.", "Garantiamo i ricambi per oltre i 10 anni.",
                      "Per chi ha più di 5 anni di assistenza.", "Per chi ha più di 40 anni.",
                      "Dopo i 6 mesi d'uso.", "Per chi ha più di 70 giorni.", "Dai 60 mesi in poi."]:
            ok, _ = fatti.controlla(testo, R)
            self.assertFalse(ok, testo)
        for testo in ["Per chi ha oltre i 70 anni.", "Per chi ha più di 70 anni.", "Dopo i 65 anni.",
                      "Dai 60 anni in su.", "Over 65 anni.", "Persone di 70 anni di età."]:
            ok, motivi = fatti.controlla(testo, R)
            self.assertTrue(ok, (testo, motivi))

    def prova_i_tempi_in_prosa_sono_dati_da_registrare(self):
        # voluto: sono promesse commerciali (e i tempi di consegna sulle pagine sono vietati):
        # che si fermino e chiedano approvazione e' esattamente quello che devono fare
        for testo in ["In 3 giorni ti diciamo peso e misure.", "Dopo 6 mesi d'uso la batteria va controllata.",
                      "Reso entro 30 giorni.", "Finanziamento a 24 mesi.", "Sono 65 anni di storia."]:
            ok, _ = fatti.controlla(testo, R)
            self.assertFalse(ok, testo)

    def prova_il_contesto_si_cerca_in_una_finestra_senza_spezzare_sul_fine_riga(self):
        for testo in ["<td>Garanzia</td>\n<td>10 anni</td>", "La garanzia\ndura 10 anni.",
                      "Garanzia (art. 5): 10 anni.", "<tr>\n<th>Garanzia</th>\n\n<td>3 anni</td>\n</tr>"]:
            ok, _ = fatti.controlla(testo, R)
            self.assertFalse(ok, testo)
        ok, motivi = fatti.controlla("<td>Garanzia</td>\n<td>2 anni</td>", R)
        self.assertTrue(ok, motivi)

    def prova_la_forma_d_eta_non_salva_un_numero_con_contesto(self):
        ok, _ = fatti.controlla("Garanzia di 2 anni per chi ha più di 70 anni.", R)
        self.assertFalse(ok)

    def prova_le_unita_di_prosa_col_contesto_sono_un_dato(self):
        ok, _ = fatti.controlla("La garanzia dura 2 anni.", R)
        self.assertTrue(ok)
        for testo in ["La garanzia dura 10 anni.", "Hai 30 giorni per il recesso.",
                      "La consegna avviene in 90 giorni.", "Garanzia di 3 anni su tutto, a 70 anni."]:
            ok, _ = fatti.controlla(testo, R)
            self.assertFalse(ok, testo)

    def prova_il_contesto_lega_il_valore_alla_sua_voce(self):
        # 10 anni e' registrato (documentazione contabile), ma non e' la garanzia
        ok, _ = fatti.controlla("Garanzia 10 anni.", R)
        self.assertFalse(ok)
        ok, motivi = fatti.controlla("Conserviamo la documentazione contabile per 10 anni.", R)
        self.assertTrue(ok, motivi)

    def prova_gli_ordinali_restano_bloccanti(self):
        # voluto: l'agente scrive di rado ordinali, e fermarsi a chiedere e' il verso giusto dell'errore
        ok, _ = fatti.controlla("Il 3° posto in classifica.", R)
        self.assertFalse(ok)
        ok, motivi = fatti.controlla("Dal 1° gennaio cambia il link.", R)
        self.assertTrue(ok, motivi)

    def prova_togliere_il_codice_non_avvicina_i_frammenti(self):
        self.assertEqual(fatti.dati_nel_testo("Pesa 100<style>.a{}</style>kg"), [])


class ProvaSostituzione(unittest.TestCase):
    def prova_lo_scambio_fra_due_valori_registrati_non_passa(self):
        casi = [
            ("Il Faster Piombo Gel pesa 116 kg.", "Il Faster Piombo Gel pesa 100 kg."),
            ("Il Faster Piombo Gel costa 2.200 €.", "Il Faster Piombo Gel costa 1.880 €."),
            ("Autonomia 45-60 km.", "Autonomia 40-60 km."),
            ("Garanzia 2 anni.", "Garanzia 10 anni."),
            ("IVA agevolata al 4%.", "IVA agevolata al 22%."),
        ]
        for prima, dopo in casi:
            ok, motivi = fatti.controlla_modifica(prima, dopo, R)
            self.assertFalse(ok, (prima, dopo))
            self.assertTrue(any("toglie" in m and "mette" in m for m in motivi), (dopo, motivi))

    def prova_il_motivo_nomina_tutti_e_due_i_valori(self):
        _, motivi = fatti.controlla_modifica("Una\nB\nCosta 2.200 €.", "Una\nB\nCosta 1.880 €.", R)
        self.assertIn("riga 3: toglie «2.200 €», mette «1.880 €»", motivi)

    def prova_togliere_un_valore_e_libero(self):
        ok, motivi = fatti.controlla_modifica("Costa 2.200 € con la consegna.", "Costa con la consegna.", R)
        self.assertTrue(ok, motivi)

    def prova_aggiungere_dove_non_c_era_niente_di_quell_unita_passa(self):
        ok, motivi = fatti.controlla_modifica("Il Faster pesa poco.", "Il Faster pesa 116 kg.", R)
        self.assertTrue(ok, motivi)

    def prova_aggiungere_un_secondo_valore_senza_toccare_il_primo_passa(self):
        ok, motivi = fatti.controlla_modifica("Costa 2.200 €.", "Costa 2.200 €, il Litio 2.850 €.", R)
        self.assertTrue(ok, motivi)

    def prova_lo_scambio_sulla_stessa_riga_non_passa(self):
        ok, motivi = fatti.controlla_modifica("Piombo 2.200 €, Litio 2.850 €.", "Piombo 2.850 €, Litio 2.200 €.", R)
        self.assertFalse(ok)
        self.assertTrue(any("toglie" in m and "mette" in m for m in motivi), motivi)

    def prova_lo_scambio_su_due_righe_dello_stesso_blocco_non_passa(self):
        prima = "Piombo 2.200 €.\nLitio 2.850 €."
        dopo = "Piombo 2.850 €.\nLitio 2.200 €."
        ok, _ = fatti.controlla_modifica(prima, dopo, R)
        self.assertFalse(ok)

    def prova_il_prezzo_del_piombo_che_diventa_quello_del_litio_non_passa(self):
        ok, _ = fatti.controlla_modifica("Piombo 2.200 €, Litio 2.850 €.", "Piombo 2.850 €, Litio 2.850 €.", R)
        self.assertFalse(ok)

    def prova_il_cambio_di_unita_non_passa(self):
        ok, motivi = fatti.controlla_modifica("Costa 2.200 €.", "Costa 1000 W.", R)
        self.assertFalse(ok)
        self.assertTrue(any("toglie" in m and "mette" in m for m in motivi), motivi)

    def prova_spostare_i_valori_senza_cambiarne_l_ordine_passa(self):
        ok, motivi = fatti.controlla_modifica("Piombo 2.200 €, Litio 2.850 €.",
                                              "A 2.200 € il Piombo e a 2.850 € il Litio.", R)
        self.assertTrue(ok, motivi)

    def prova_il_tolto_e_il_messo_in_blocchi_diversi_non_passano(self):
        casi = [
            ("<li>Piombo 2.200 €</li>\n<li>Litio 2.850 €</li>\n<p>Note</p>",
             "<li>Litio 2.850 €</li>\n<p>Note</p>\n<li>Piombo 2.850 €</li>"),
            ("<p>Piombo 2.200 €</p>\n<p>x</p>\n<p>y</p>", "<p>x</p>\n<p>Piombo 2.850 €</p>\n<p>y</p>"),
        ]
        for prima, dopo in casi:
            ok, motivi = fatti.controlla_modifica(prima, dopo, R)
            self.assertFalse(ok, dopo)
            self.assertTrue(any("toglie" in m and "mette" in m for m in motivi), motivi)

    def prova_spostare_una_riga_con_un_prezzo_senza_cambiarlo_passa(self):
        prima = "<p>Piombo 2.200 €</p>\n<p>x</p>\n<p>y</p>"
        dopo = "<p>x</p>\n<p>Piombo 2.200 €</p>\n<p>y</p>"
        ok, motivi = fatti.controlla_modifica(prima, dopo, R)
        self.assertTrue(ok, motivi)

    def prova_due_righe_con_due_prezzi_che_si_scambiano_di_posto_si_fermano(self):
        prima = "<p>Piombo 2.200 €</p>\n<p>x</p>\n<p>Litio 2.850 €</p>"
        dopo = "<p>Litio 2.850 €</p>\n<p>x</p>\n<p>Piombo 2.200 €</p>"
        ok, _ = fatti.controlla_modifica(prima, dopo, R)
        self.assertFalse(ok)

    def prova_il_motivo_di_una_forma_con_spazio_nomina_il_numero_intero(self):
        ok, motivi = fatti.controlla("Costa 2 200 €.", R)
        self.assertFalse(ok)
        self.assertTrue(any("«2 200 €»" in m and "forma" in m for m in motivi), motivi)

    def prova_una_modifica_al_price_dei_dati_strutturati_vuole_l_approvazione(self):
        # il riconoscimento dei dati pretende un'unita', ma il campo strutturato lo vede da se'...
        riga = '"price": "%s",'
        ok, _ = fatti.controlla_modifica(riga % "2200", riga % "2850", R)
        self.assertFalse(ok)
        # ...e serve_approvazione resta per chi sa gia' quale campo tocca
        for file in ("public_html/index.html", "public_html/scooter-elettrico-anziani-prezzi/index.html"):
            serve, motivo = fatti.serve_approvazione(file, campo="price", registro=R)
            self.assertTrue(serve, file)
            self.assertIn("strutturato", motivo)

    def prova_una_riga_non_cambiata_non_si_guarda(self):
        prima = "Costa 2.200 €.\nUna riga."
        dopo = "Costa 2.200 €.\nUna riga nuova."
        ok, motivi = fatti.controlla_modifica(prima, dopo, R)
        self.assertTrue(ok, motivi)
        # nemmeno se il prezzo li' sbagliato non e' stato toccato da questa modifica
        ok, motivi = fatti.controlla_modifica("Costa 2.300 €.\nUna riga.", "Costa 2.300 €.\nUna riga nuova.", R)
        self.assertTrue(ok, motivi)

    def prova_una_riga_riscritta_senza_cambiare_i_valori_passa(self):
        ok, motivi = fatti.controlla_modifica("Costa 2.200 € tutto compreso.", "Tutto compreso a 2.200 €.", R)
        self.assertTrue(ok, motivi)


class ProvaCampiStrutturati(unittest.TestCase):
    """Contratto: cambiare il valore di un campo strutturato non passa, senza che il chiamante dichiari il campo."""

    def prova_price_json_con_virgolette(self):
        ok, motivi = fatti.controlla_modifica('"price": "2200",', '"price": "2850",', R)
        self.assertFalse(ok)
        self.assertIn('campo strutturato "price": "2200" sostituito da "2850"', motivi)

    def prova_price_json_senza_virgolette_e_senza_spazi(self):
        for prima, dopo in [('"price": 2200,', '"price": 2850,'), ('"price":2200}', '"price":2850}'),
                            ('"Price" : "2200"', '"price":"2850"')]:
            ok, motivi = fatti.controlla_modifica(prima, dopo, R)
            self.assertFalse(ok, (prima, dopo))
            self.assertTrue(any("campo strutturato" in m for m in motivi), motivi)

    def prova_price_in_un_meta(self):
        ok, motivi = fatti.controlla_modifica('<meta itemprop="price" content="2200">',
                                              '<meta itemprop="price" content="2850">', R)
        self.assertFalse(ok)
        self.assertTrue(any('"price"' in m and "2200" in m and "2850" in m for m in motivi), motivi)

    def prova_un_valore_che_non_cambia_dentro_una_modifica_di_testo_passa(self):
        prima = '<p>Ciao</p>\n<script>{"price": "2200", "sku": "FASTER-PB"}</script>'
        dopo = '<p>Ciao a tutti</p>\n<script>{"price":2200,"sku":"FASTER-PB"}</script>'
        ok, motivi = fatti.controlla_modifica(prima, dopo, R)
        self.assertTrue(ok, motivi)

    def prova_un_campo_con_oggetto_che_cambia_si_ferma(self):
        ok, motivi = fatti.controlla_modifica('"weight": {"value": "116"}', '"weight": {"value": "100"}', R)
        self.assertFalse(ok)
        self.assertTrue(any("weight" in m for m in motivi), motivi)

    def prova_un_campo_non_strutturato_non_scatta_per_questo_motivo(self):
        ok, motivi = fatti.controlla_modifica('"description": "Scooter per anziani"',
                                              '"description": "Scooter elettrico a 4 ruote"', R)
        self.assertTrue(ok, motivi)

    def prova_senza_campi_strutturati_si_comporta_come_prima(self):
        ok, motivi = fatti.controlla_modifica("Costa 2.200 €.\nConsegna compresa.",
                                              "Costa 2.200 €.\nConsegna compresa in Italia continentale.", R)
        self.assertTrue(ok, motivi)


class ProvaServeApprovazioneAltri(unittest.TestCase):
    def prova_la_home_e_una_pagina_in_sitemap(self):
        serve, _ = fatti.serve_approvazione("public_html/index.html")
        self.assertFalse(serve)

    def prova_i_file_che_non_sono_pagine_non_sono_pagine_nuove(self):
        for f in ("public_html/404.html", "public_html/assets/promo.js", "public_html/robots.txt"):
            serve, _ = fatti.serve_approvazione(f)
            self.assertFalse(serve, f)

    def prova_le_omissioni_valgono_anche_senza_passare_il_registro(self):
        serve, motivo = fatti.serve_approvazione("public_html/index.html", campo="deliveryTime")
        self.assertTrue(serve)
        self.assertIn("2026-11-04", motivo)

    def prova_percorso_assoluto_di_una_pagina_legale(self):
        serve, motivo = fatti.serve_approvazione("/home/x/repo/public_html/privacy-policy/index.html")
        self.assertTrue(serve)
        self.assertIn("legale", motivo)

    def prova_un_campo_qualunque_su_pagina_normale_no(self):
        serve, _ = fatti.serve_approvazione("public_html/chi-siamo/index.html", campo="title", registro=R)
        self.assertFalse(serve)


class ProvaDatiDiAltriModelli(unittest.TestCase):
    """Contratto: un dato che appartiene a un altro modello o a un esempio vale solo accanto
    alle parole che lo identificano (`contesto`), qualunque sia l'unita'."""

    # (dato che non e' del Faster, riga che lo nomina a sproposito, riga che lo nomina bene)
    CASI = [
        ("40-60 km", "Il Faster percorre 40-60 km con una ricarica.",
         "Il Veleco Cristal percorre 40-60 km con una ricarica."),
        ("25-30 km", "Il Faster percorre 25-30 km.", "Il Veleco ZT16 percorre 25-30 km."),
        ("45-50 km", "Il Faster percorre 45-50 km.", "Il Veleco Draco percorre 45-50 km."),
        ("50 km", "Il Faster percorre 50 km.", "Il Veleco Sharpy percorre 50 km."),
        ("15 km", "Il Faster percorre 15 km.", "La carrozzina Cosmo percorre 15 km."),
        ("15 km/h", "Il Faster arriva a 15 km/h.", "Il Veleco Sharpy arriva a 15 km/h."),
        ("6 km/h", "Il Faster arriva a 6 km/h.", "La carrozzina Cosmo arriva a 6 km/h."),
        ("10 km/h", "Il Faster arriva a 10 km/h.", "Il Veleco Jumpy arriva a 10 km/h."),
        ("51 kg", "Il Faster pesa 51 kg.", "Il Veleco ZT16 pesa 51 kg."),
        ("30 kg", "Il Faster pesa 30 kg.", "La carrozzina Cosmo pesa 30 kg."),
        ("120 kg", "Il Faster porta 120 kg.", "Il Veleco ZT16 porta 120 kg."),
        ("180 kg", "Il Faster porta 180 kg.", "Il Veleco Looper porta 180 kg."),
        ("199 kg", "Il Faster porta 199 kg.", "Il Veleco ZT63 porta 199 kg."),
        ("200 kg", "Il Faster porta 200 kg.", "Il Veleco Sharpy porta 200 kg."),
        ("16 kg", "Il Faster pesa 16 kg.",
         "Costa <strong>2.850 €</strong>, e il mezzo pesa 16 kg in meno: 100 invece di 116."),
        ("10-15 km/h", "Il Faster va a 10-15 km/h.",
         "Un mobility scooter ha una velocità bassa, attorno ai 10-15 km/h."),
        ("5 km", "Il Faster percorre 5 km.",
         "<tr><td>5 km (il mercato, la farmacia, il bar)</td><td>Almeno 10 km</td></tr>"),
        ("10 km", "Il Faster percorre 10 km.",
         "<tr><td>10 km (il centro del paese, un parente)</td><td>Almeno 20 km</td></tr>"),
        ("20 km", "Il Faster percorre 20 km.",
         "<tr><td>20 km (la passeggiata lunga sul mare)</td><td>Almeno 40 km</td></tr>"),
        ("40 km", "Il Faster percorre 40 km.", "Il Veleco Jumpy percorre 40 km."),
    ]

    def prova_il_dato_di_un_altro_modello_non_passa_sul_faster(self):
        # il caso grave: 40-60 km e' l'autonomia del Cristal e dello ZT63, il Faster fa 45-60 km
        for forma, sbagliata, giusta in self.CASI:
            ok, motivi = fatti.controlla(sbagliata, R)
            self.assertFalse(ok, sbagliata)
            self.assertTrue(any(forma in m and "non risulta dal registro" in m for m in motivi),
                            (sbagliata, motivi))
            ok, motivi = fatti.controlla(giusta, R)
            self.assertTrue(ok, (giusta, motivi))

    def prova_i_venti_casi_coprono_tutte_le_voci_altro(self):
        # se domani si aggiunge una voce `altro-`, questa prova chiede di metterla fra i casi
        attesi = {d["normale"] for d in R["dati"] if d["id"].startswith("altro-")}
        coperti = set()
        for forma, _, _ in self.CASI:
            coperti.update(n for _, n in fatti.dati_nel_testo(forma))
        self.assertEqual(coperti, attesi)

    def prova_ogni_dato_di_un_altro_modello_ha_il_contesto_e_una_nota_che_lo_spiega(self):
        for d in R["dati"]:
            if not d["id"].startswith("altro-"):
                continue
            self.assertTrue(d.get("contesto"), d["id"])
            # la nota deve dire di chi e' il dato: quella generica di prima non era approvabile
            self.assertNotIn("dato di un altro modello o di un esempio", d["nota"], d["id"])
            self.assertGreater(len(d["nota"]), 80, d["id"])

    def prova_i_dati_del_faster_restano_senza_contesto(self):
        # il Faster e' il soggetto predefinito del sito: vincolarlo bloccherebbe mezzo sito
        for id_ in ("prezzo-piombo", "prezzo-litio", "peso-piombo", "peso-litio", "autonomia",
                    "autonomia-minima", "autonomia-massima", "velocita", "portata", "potenza",
                    "tensione", "capacita-batteria", "pendenza-gradi", "pendenza-percento", "carica"):
            d = next(x for x in R["dati"] if x["id"] == id_)
            self.assertFalse(d.get("contesto"), id_)
        ok, motivi = fatti.controlla("Il Faster percorre 45-60 km e pesa 116 kg.", R)
        self.assertTrue(ok, motivi)

    def prova_il_contesto_vale_per_qualunque_unita_non_solo_per_la_prosa(self):
        # prima di questa correzione il `contesto` era letto solo per anni/mesi/giorni
        for riga in ("<td>Cristal</td>\n<td>40-60 km</td>", "Il Cristal: 40-60 km."):
            ok, motivi = fatti.controlla(riga, R)
            self.assertTrue(ok, (riga, motivi))
        ok, _ = fatti.controlla("<td>Faster</td>\n<td>40-60 km</td>", R)
        self.assertFalse(ok)

    def prova_le_righe_vere_del_sito_coi_modelli_passano(self):
        righe = [
            '<tr><td><a href="/modelli-veleco/#sharpy">Sharpy</a> (4 ruote)</td><td>50 km</td>'
            '<td>200 kg</td><td>15 km/h</td></tr>',
            '<tr><td><a href="/modelli-veleco/#zt16">ZT16</a> (3 ruote, 51 kg)</td><td>25-30 km</td>'
            '<td>120 kg</td><td>12 km/h</td></tr>',
            '<tr><td><a href="/modelli-veleco/#cosmo">Cosmo</a> (carrozzina pieghevole)</td>'
            '<td>15 km</td><td>100 kg</td><td>6 km/h</td></tr>',
            '<tr><td>5 km (il mercato, la farmacia, il bar)</td><td>Almeno 10 km</td></tr>',
            '<tr><td>10 km (il centro del paese, un parente)</td><td>Almeno 20 km</td></tr>',
            '<tr><td>20 km (la passeggiata lunga sul mare)</td><td>Almeno 40 km</td></tr>',
            '<p>Un mobility scooter ha una velocità bassa, attorno ai 10-15 km/h.</p>',
        ]
        for riga in righe:
            ok, motivi = fatti.controlla(riga, R)
            self.assertTrue(ok, (riga, motivi))

    def prova_le_righe_del_sito_che_si_fermano_sono_solo_queste(self):
        """Il prezzo delle parole di prosa togliete dal contesto: tre righe vere del sito si fermano.

        Sono righe in cui il nome del modello sta su un'altra riga del file (le schede di
        modelli-veleco) o fuori dalla finestra del contesto. Restano ferme di proposito: la
        finestra non si allarga e il contesto non torna a essere una parola di prosa.
        """
        for riga in (
            '<p>Sedile girevole con poggiatesta, sospensioni complete e la portata più alta: fino a 200 kg.</p>',
            '<p>Il più leggero, 51 kg, con manubrio pieghevole e cestino: ideale per la spesa e i giri brevi.</p>',
            '<p>Un mobility scooter ha sempre le stesse cose: un <strong>sedile con schienale e braccioli</strong>, '
            'un manubrio o un comando a portata di mano, tre o quattro ruote, una batteria sotto la pedana '
            'e una velocità bassa, attorno ai 10-15 km/h.</p>',
        ):
            ok, _ = fatti.controlla(riga, R)
            self.assertFalse(ok, riga)

    def prova_lo_scambio_fra_il_dato_del_faster_e_quello_di_un_altro_modello_non_passa(self):
        ok, motivi = fatti.controlla_modifica("Il Faster percorre 45-60 km.",
                                              "Il Faster percorre 40-60 km.", R)
        self.assertFalse(ok)
        self.assertTrue(any("toglie" in m and "mette" in m for m in motivi), motivi)
        # e la riga nuova e' fuori registro anche da sola, senza bisogno del confronto
        self.assertTrue(any("40-60 km" in m and "non risulta dal registro" in m for m in motivi), motivi)


class ProvaMotivoDelloScambio(unittest.TestCase):
    """Contratto: il motivo che arriva a chi approva non nomina due volte lo stesso valore."""

    def prova_lo_scambio_nomina_i_due_valori_accoppiati_bene(self):
        _, motivi = fatti.controlla_modifica("Piombo 2.200 €, Litio 2.850 €.",
                                             "Piombo 2.850 €, Litio 2.200 €.", R)
        self.assertIn("riga 1: toglie «2.200 €», mette «2.850 €»", motivi)
        self.assertIn("riga 1: toglie «2.850 €», mette «2.200 €»", motivi)

    def prova_nessun_motivo_nomina_due_volte_lo_stesso_valore(self):
        casi = [
            ("Piombo 2.200 €, Litio 2.850 €.", "Piombo 2.850 €, Litio 2.200 €."),
            ('"price": "2200", "lowPrice": "2850"', '"price": "2850", "lowPrice": "2200"'),
            # numero di valori diverso: l'allineamento non sa accoppiarli e difflib ne teneva uno
            ("<li>Piombo 2.200 €</li>\n<li>Litio 2.850 €</li>",
             "<li>Litio 2.850 €</li>\n<li>Piombo 2.850 €</li>\n<li>Consegna 0 €</li>"),
        ]
        for prima, dopo in casi:
            ok, motivi = fatti.controlla_modifica(prima, dopo, R)
            self.assertFalse(ok, (prima, dopo))
            for m in motivi:
                for valore in ("2.200 €", "2.850 €", '"2200"', '"2850"'):
                    self.assertLessEqual(m.count(valore), 1, (m, valore))

    def prova_un_valore_che_sta_nei_due_elenchi_e_spostato_non_tolto_e_rimesso(self):
        # i due prezzi si scambiano di riga e ne compare un terzo: il numero di valori e' diverso,
        # l'allineamento non li accoppia, e prima il motivo diceva «toglie «2.850 €», mette «2.850 €»»
        prima = "<li>Piombo 2.200 €</li>\n<li>Litio 2.850 €</li>"
        dopo = "<li>Litio 2.850 €</li>\n<li>Piombo 2.200 €</li>\n<li>Consegna 0 €</li>"
        ok, motivi = fatti.controlla_modifica(prima, dopo, R)
        self.assertFalse(ok, "lo scambio di riga fra i due prezzi va approvato")
        self.assertTrue(any("sposta «2.850 €»" in m for m in motivi), motivi)
        self.assertTrue(any("mette «0 €»" in m for m in motivi), motivi)

    def prova_il_motivo_di_un_campo_strutturato_accoppia_i_valori(self):
        _, motivi = fatti.controlla_modifica('"price": "2200", "price": "2850"',
                                             '"price": "2850", "price": "2200"', R)
        self.assertTrue(any('"2200" sostituito da "2850"' in m for m in motivi), motivi)
        self.assertTrue(any('"2850" sostituito da "2200"' in m for m in motivi), motivi)


class ProvaSinonimiDelPrezzo(unittest.TestCase):
    """Contratto: il prezzo non cambia passando da un campo all'altro dei dati strutturati."""

    def prova_da_offer_a_aggregateoffer_con_un_altro_prezzo_non_passa(self):
        ok, motivi = fatti.controlla_modifica('{"@type":"Offer","price":2200}',
                                              '{"@type":"AggregateOffer","lowPrice":2850,"highPrice":2850}', R)
        self.assertFalse(ok)
        self.assertTrue(any("prezzo" in m for m in motivi), motivi)

    def prova_da_offer_a_aggregateoffer_con_lo_stesso_prezzo_passa(self):
        ok, motivi = fatti.controlla_modifica('{"@type":"Offer","price":2200}',
                                              '{"@type":"AggregateOffer","lowPrice":2200,"highPrice":2200}', R)
        self.assertTrue(ok, motivi)

    def prova_i_campi_nuovi_del_prezzo_si_controllano_anche_da_soli(self):
        for campo in ("lowPrice", "highPrice", "minPrice", "maxPrice"):
            ok, motivi = fatti.controlla_modifica('"%s": "2200"' % campo, '"%s": "2850"' % campo, R)
            self.assertFalse(ok, campo)
            self.assertTrue(any(campo in m for m in motivi), (campo, motivi))
        # e un campo del prezzo che cambia non fa scattare due volte lo stesso motivo
        _, motivi = fatti.controlla_modifica('"price": "2200"', '"price": "2850"', R)
        self.assertEqual(len(motivi), 1, motivi)

    def prova_price_specification_e_price_range_vogliono_l_approvazione(self):
        for campo in ("priceSpecification", "unitPriceSpecification", "priceRange"):
            serve, motivo = fatti.serve_approvazione("public_html/index.html", campo=campo, registro=R)
            self.assertTrue(serve, campo)
            self.assertIn("strutturato", motivo)


class ProvaUnitaScritteAParole(unittest.TestCase):
    """Contratto: un'unita' scritta a parole e' un'unita'. Prima «400 chilometri» passava liscio."""

    def prova_i_valori_inventati_a_parole_si_fermano(self):
        for riga in ("Il Faster pesa 300 chili.", "Il Faster percorre 400 chilometri.",
                     "Il Faster arriva a 45 chilometri orari.", "Supera pendenze del 60 percento.",
                     "Supera pendenze del 60 per cento.", "Costa 1.500 EUR.",
                     "Il Faster pesa 2 quintali.", "Si carica in 20 ore.",
                     "Supera pendenze di 45 gradi.", "Il motore fa 2000 watt.", "La batteria e' da 24 volt."):
            ok, motivi = fatti.controlla(riga, R)
            self.assertFalse(ok, riga)

    def prova_le_forme_a_parole_del_sito_passano(self):
        for riga in ("Ma 45 chilometri non dicono niente a nessuno.",
                     "<td><b>circa 8 ore</b></td>",
                     "NOTA shippingRate: 0 EUR perche' la consegna e' compresa nel prezzo",
                     "Sotto i 5 gradi la batteria rende sensibilmente meno."):
            ok, motivi = fatti.controlla(riga, R)
            self.assertTrue(ok, (riga, motivi))

    def prova_il_valore_giusto_nell_unita_a_parole_e_una_forma_non_prevista(self):
        # 2200 euro e' il prezzo giusto, ma il sito scrive «2.200 €»: il motivo lo dice
        ok, motivi = fatti.controlla("Costa 2200 euro.", R)
        self.assertFalse(ok)
        ok, motivi = fatti.controlla("Pesa 116 chilogrammi.", R)
        self.assertFalse(ok)
        self.assertTrue(any("116 kg" in m and "forma" in m for m in motivi), motivi)

    def prova_i_quintali_non_sono_chili(self):
        # 2 quintali sono 200 kg: equipararli ai kg sarebbe peggio del vincolo, quindi non risultano mai
        for riga in ("Porta 160 quintali.", "Porta 1 quintale.", "Porta 2 quintali."):
            ok, motivi = fatti.controlla(riga, R)
            self.assertFalse(ok, riga)
            self.assertTrue(any("non risulta dal registro" in m for m in motivi), motivi)

    def prova_le_parole_comuni_non_diventano_unita_per_sbaglio(self):
        # serve un numero attaccato: «in grado di», «ancora», «un chilo» non sono dati
        for riga in ("Il Faster e' in grado di salire.", "Non ci siamo ancora.",
                     "Pesa meno di un chilo.", "Ci vuole un'ora.", "Tre o quattro chilometri."):
            ok, motivi = fatti.controlla(riga, R)
            self.assertTrue(ok, (riga, motivi))

    def prova_il_freddo_e_un_dato_registrato_e_non_e_una_pendenza(self):
        # la frase vera, nei tre punti della guida sull'autonomia
        ok, motivi = fatti.controlla("Sotto i 5 gradi la batteria rende sensibilmente meno.", R)
        self.assertTrue(ok, motivi)
        # Con il contesto «batteria» (prosa comune) passavano anche queste, che sono false:
        # la pendenza superabile del Faster e' 17°, non 5.
        for falsa in ["Il Faster supera pendenze di 5 gradi.",
                      "Il Veleco Faster supera pendenze di 5 gradi con la batteria carica.",
                      "Pendenza massima 5 gradi, batteria al litio inclusa."]:
            ok, _ = fatti.controlla(falsa, R)
            self.assertFalse(ok, falsa)
        ok, motivi = fatti.controlla("Il Faster supera pendenze di 17°.", R)
        self.assertTrue(ok, motivi)

    def prova_il_cambio_fra_due_scritture_della_stessa_unita_si_vede(self):
        # «45 chilometri» -> «60 chilometri» e' un cambio di valore come «45 km» -> «60 km»
        ok, motivi = fatti.controlla_modifica("Ma 45 chilometri non dicono niente.",
                                              "Ma 60 chilometri non dicono niente.", R)
        self.assertFalse(ok)
        self.assertTrue(any("toglie" in m and "mette" in m for m in motivi), motivi)
        # e riscrivere lo stesso valore nell'altra forma non e' un cambio di valore
        ok, motivi = fatti.controlla_modifica("Autonomia: 45 km.", "Autonomia: 45 chilometri.", R)
        self.assertTrue(ok, motivi)
