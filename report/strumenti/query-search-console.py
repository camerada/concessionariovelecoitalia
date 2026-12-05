#!/usr/bin/env python3
"""Scarica TUTTE le ricerche di Search Console di concessionariovelecoitalia.it, coda compresa.

Uso:  python3 -I report/strumenti/query-search-console.py 2026-07-01 2026-12-05 seo/query.tsv
      (senza argomenti: dal 2026-07-01 a oggi, su stdout)

Perché non basta `dati-google.py`: quello chiede 200 righe di query e si ferma lì. Qui si
pagina con startRow (25.000 righe per chiamata) finché Google non ha più niente, con
dataState "all" (dati freschi inclusi), e si scarica anche la coda a 1 impressione.

Due cose da sapere sui numeri che escono:
- La proprietà ha dati dal 21/7/2026 (data di verifica): prima non esiste storico.
- La dimensione «query» mostra meno della metà delle impressioni e un quinto dei clic: le
  ricerche fatte da poche persone Google non le nomina affatto. Per i totali veri usare la
  dimensione «date» o «page» (lo script le stampa in coda).

Autenticazione: account di servizio claude-veleco@veleco-italia, chiave nella variabile
d'ambiente GOOGLE_SERVICE_ACCOUNT_JSON_B64 (JSON in base64; mai nel repo).
"""
import base64, csv, datetime, json, os, subprocess, sys, tempfile, time
import urllib.error, urllib.parse, urllib.request

SITO = "sc-domain:concessionariovelecoitalia.it"
AMBITO = "https://www.googleapis.com/auth/webmasters.readonly"
PER_CHIAMATA = 25000


def token():
    chiave = os.environ.get("GOOGLE_SERVICE_ACCOUNT_JSON_B64")
    if not chiave:
        sys.exit("Manca la variabile d'ambiente GOOGLE_SERVICE_ACCOUNT_JSON_B64.")
    sa = json.loads(base64.b64decode(chiave))
    b64 = lambda b: base64.urlsafe_b64encode(b).rstrip(b"=")
    adesso = int(datetime.datetime.now(datetime.timezone.utc).timestamp())
    msg = (b64(json.dumps({"alg": "RS256", "typ": "JWT"}).encode()) + b"." +
           b64(json.dumps({"iss": sa["client_email"], "scope": AMBITO, "aud": sa["token_uri"],
                           "iat": adesso, "exp": adesso + 3600}).encode()))
    with tempfile.NamedTemporaryFile("w", suffix=".pem", delete=False) as f:
        f.write(sa["private_key"]); percorso = f.name
    try:
        firma = subprocess.run(["openssl", "dgst", "-sha256", "-sign", percorso], input=msg,
                               capture_output=True, check=True).stdout
    finally:
        os.remove(percorso)
    dati = urllib.parse.urlencode({"grant_type": "urn:ietf:params:oauth:grant-type:jwt-bearer",
                                   "assertion": (msg + b"." + b64(firma)).decode()}).encode()
    return json.load(urllib.request.urlopen(urllib.request.Request(sa["token_uri"], data=dati)))["access_token"]


def main():
    inizio = sys.argv[1] if len(sys.argv) > 1 else "2026-07-01"
    fine = sys.argv[2] if len(sys.argv) > 2 else datetime.date.today().isoformat()
    uscita = sys.argv[3] if len(sys.argv) > 3 else None
    testate = {"Authorization": "Bearer " + token(), "Content-Type": "application/json"}
    url = ("https://searchconsole.googleapis.com/webmasters/v3/sites/"
           + urllib.parse.quote(SITO, safe="") + "/searchAnalytics/query")

    def chiedi(dimensioni, tipo="web"):
        righe, prima = [], 0
        while True:
            corpo = {"startDate": inizio, "endDate": fine, "dimensions": dimensioni,
                     "rowLimit": PER_CHIAMATA, "startRow": prima, "dataState": "all", "type": tipo}
            req = urllib.request.Request(url, data=json.dumps(corpo).encode(), headers=testate)
            for tentativo in range(5):
                try:
                    r = json.load(urllib.request.urlopen(req)); break
                except urllib.error.HTTPError as e:
                    if e.code in (429, 500, 503) and tentativo < 4:
                        time.sleep(2 ** tentativo); continue
                    sys.exit(f"{dimensioni} riga {prima}: HTTP {e.code} {e.read()[:300]}")
            blocco = r.get("rows", []); righe += blocco
            if len(blocco) < PER_CHIAMATA:
                return righe
            prima += PER_CHIAMATA

    query = chiedi(["query"])
    pagine = {}
    for x in chiedi(["query", "page"]):
        q, p = x["keys"]
        if x["impressions"] > pagine.get(q, (0, ""))[0]:
            pagine[q] = (x["impressions"], p.replace("https://concessionariovelecoitalia.it", ""))
    paesi = {}
    for x in chiedi(["query", "country"]):
        q, c = x["keys"]
        d = paesi.setdefault(q, {})
        d[c] = d.get(c, 0) + x["impressions"]

    f = open(uscita, "w", newline="") if uscita else sys.stdout
    s = csv.writer(f, delimiter="\t", lineterminator="\n")
    s.writerow(["query", "impressioni", "clic", "posizione", "impr_italia", "impr_estero", "pagina_principale"])
    for x in sorted(query, key=lambda y: (-y["impressions"], y["keys"][0])):
        q = x["keys"][0]; pp = paesi.get(q, {})
        s.writerow([q, x["impressions"], x["clicks"], f"{x['position']:.1f}", pp.get("ita", 0),
                    sum(v for k, v in pp.items() if k != "ita"), pagine.get(q, (0, ""))[1]])
    if uscita:
        f.close()

    giorni = chiedi(["date"])
    print(f"\n# {inizio} → {fine}", file=sys.stderr)
    print(f"# ricerche nominate: {len(query)} | impressioni {sum(x['impressions'] for x in query)}"
          f" | clic {sum(x['clicks'] for x in query)}", file=sys.stderr)
    print(f"# totali veri (per giorno): impressioni {sum(x['impressions'] for x in giorni)}"
          f" | clic {sum(x['clicks'] for x in giorni)}"
          f" | primo giorno con dati {min((x['keys'][0] for x in giorni), default='-')}", file=sys.stderr)
    if uscita:
        print(f"# scritto {uscita}", file=sys.stderr)


main()
