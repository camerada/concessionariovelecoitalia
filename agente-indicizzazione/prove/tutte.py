# -*- coding: utf-8 -*-
"""Lanciatore delle prove dell'agente di indicizzazione.

I metodi di prova si chiamano `prova_*`, non `test_*`: `unittest` da solo non li raccoglie
e le prove risulterebbero verdi senza essere mai girate. Per questo si lanciano cosi':

    python3 -I agente-indicizzazione/prove/tutte.py                 # tutte
    python3 -I agente-indicizzazione/prove/tutte.py prova_fatti     # solo quelle nominate

Torna 0 se tutto passa, 1 se qualcosa fallisce o se non gira nessuna prova.
"""
import os, sys, unittest

QUI = os.path.dirname(os.path.abspath(__file__))
AGENTE = os.path.dirname(QUI)

unittest.TestLoader.testMethodPrefix = "prova_"


def moduli_da_lanciare(nomi):
    """I nomi sulla riga di comando, oppure tutti i prova_*.py della cartella."""
    if nomi:
        return [n[:-3] if n.endswith(".py") else n for n in nomi]
    return sorted(f[:-3] for f in os.listdir(QUI) if f.startswith("prova_") and f.endswith(".py"))


def main(argv):
    sys.path.insert(0, AGENTE)
    sys.path.insert(0, QUI)
    moduli = moduli_da_lanciare(argv)
    if not moduli:
        print("Nessuna prova trovata in %s" % QUI)
        return 1
    suite = unittest.TestSuite()
    for nome in moduli:
        suite.addTests(unittest.defaultTestLoader.loadTestsFromName(nome))
    esito = unittest.TextTestRunner(verbosity=1).run(suite)
    if esito.testsRun == 0:
        print("Nessun metodo prova_* eseguito: qualcosa non va nei nomi.")
        return 1
    return 0 if esito.wasSuccessful() else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
