# -*- coding: utf-8 -*-
"""Registra le richieste di indicizzazione fatte a mano in Search Console.

Serve perche' l'agente non puo' premere «Richiedi indicizzazione» da se' (per le pagine
normali Google non ha nessuna API) e quindi non puo' nemmeno accorgersi da se' che una
richiesta e' stata fatta. Senza registro l'email del lunedi' riproporrebbe ogni volta le
stesse pagine, e ripresentarle non serve: Google risponde che «l'invio ripetuto di una
stessa pagina non altera la posizione nella coda o la priorita'».

    python3 -I agente-indicizzazione/chieste.py /contatti/ /privacy-policy/
    python3 -I agente-indicizzazione/chieste.py --data 2026-12-04 /modelli-veleco/
    python3 -I agente-indicizzazione/chieste.py --elenco

Gli indirizzi si danno interi o come percorso: `/contatti/` vale
`https://concessionariovelecoitalia.it/contatti/`. Il registro in prosa, con lo stato di
partenza e cosa ricontrollare, sta in `richieste-a-mano.md`.
"""
import datetime, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comune as C


def intero(indirizzo):
    """Da `/contatti/` a `https://.../contatti/`; un indirizzo gia' intero resta com'e'."""
    i = indirizzo.strip()
    if i.startswith("http://") or i.startswith("https://"):
        return i
    return C.SITO + ("/" if not i.startswith("/") else "") + i


def elenco():
    chieste = C.chieste()
    if not chieste:
        print("Nessuna richiesta registrata.")
        return 0
    oggi = datetime.date.fromisoformat(C.oggi())
    print("%d richieste registrate:" % len(chieste))
    for url in sorted(chieste, key=lambda u: (chieste[u], u), reverse=True):
        data = chieste[url]
        try:
            giorni = (oggi - datetime.date.fromisoformat(data)).days
            quando = "oggi" if giorni == 0 else "%d giorni fa" % giorni
        except ValueError:
            quando = "data illeggibile"
        stato = "in coda" if C.in_coda(url) else "si puo' richiedere"
        print("  %s  %s (%s)  %s" % (data, url, quando, stato))
    return 0


def main(argv):
    if "--elenco" in argv:
        return elenco()
    data = None
    if "--data" in argv:
        i = argv.index("--data")
        if i + 1 >= len(argv):
            print("Manca la data dopo --data.")
            return 1
        data = argv[i + 1]
        try:
            datetime.date.fromisoformat(data)
        except ValueError:
            print("Data non valida: %s (serve AAAA-MM-GG)" % data)
            return 1
        argv = argv[:i] + argv[i + 2:]
    indirizzi = [a for a in argv if not a.startswith("-")]
    if not indirizzi:
        print(__doc__.strip())
        return 1
    for a in indirizzi:
        url = intero(a)
        print("segnata il %s: %s" % (C.segna_chiesta(url, data), url))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
