# -*- coding: utf-8 -*-
"""Prova a secco: applica i testi candidati su una copia in memoria. Non scrive niente."""
import json, os, sys
sys.path.insert(0, "/home/user/concessionariovelecoitalia/agente-indicizzazione")
import applica as A

RADICE = "/home/user/concessionariovelecoitalia/public_html"

for c in json.load(open(sys.argv[1], encoding="utf-8")):
    percorso = os.path.join(RADICE, c["pagina"].strip("/"), "index.html")
    html = open(percorso, encoding="utf-8").read()
    nuovo, motivo = A.applica_testo(html, c)
    if nuovo is None:
        print("FERMATA  %-26s %s" % (c["nome"], motivo))
        continue
    cambi = sum(1 for a, b in zip(html.split("\n"), nuovo.split("\n")) if a != b)
    print("PASSA    %-26s %d righe cambiate, %+d byte" % (c["nome"], cambi, len(nuovo) - len(html)))
