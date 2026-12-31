#!/usr/bin/env python3
# Controllo delle correzioni GEO sul sito di Concessionario Veleco Italia.
# Si lancia con: python3 -I verifica-geo.py <cartella public_html>
import json, re, sys, html, pathlib

base = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.')
SOCIAL = ['instagram.com/easyscooter_scooterelettrici',
          'youtube.com/@velecoitalia']
problemi, righe = [], []

def blocchi_jsonld(testo):
    for m in re.finditer(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>',
                         testo, re.S):
        yield m.group(1)

def domande(dato, out):
    if isinstance(dato, dict):
        if dato.get('@type') == 'Question' and dato.get('name'):
            out.append(dato['name'])
        for v in dato.values():
            domande(v, out)
    elif isinstance(dato, list):
        for v in dato:
            domande(v, out)
    return out

def ha_sameas_social(dato):
    trovati = set()
    def giro(d):
        if isinstance(d, dict):
            for s in (d.get('sameAs') or []):
                for p in SOCIAL:
                    if p in s:
                        trovati.add(p)
            for v in d.values():
                giro(v)
        elif isinstance(d, list):
            for v in d:
                giro(v)
    giro(dato)
    return trovati

for f in sorted(base.rglob('*.html')):
    rel = f.relative_to(base)
    testo = f.read_text(encoding='utf-8')
    corpo = re.sub(r'<script[^>]*type="application/ld\+json"[^>]*>.*?</script>', '', testo, flags=re.S)

    n_summary = len(re.findall(r'<summary[^>]*class="faq-q"', testo))
    n_head = len(re.findall(r'<h[2-6][^>]*class="faq-h"', testo))
    if n_summary != n_head:
        problemi.append(f'{rel}: {n_summary} summary faq-q ma {n_head} titoli faq-h')
    if n_head and '.faq-h{' not in testo.replace('.faq-h {', '.faq-h{'):
        problemi.append(f'{rel}: usa faq-h ma manca la regola CSS .faq-h')
    if re.search(r'<h[2-6][^>]*>\s*<h[2-6]', testo):
        problemi.append(f'{rel}: titolo annidato dentro un altro titolo')

    tutte_le_domande, social = [], set()
    for b in blocchi_jsonld(testo):
        try:
            dato = json.loads(b)
        except Exception as e:
            problemi.append(f'{rel}: JSON-LD non valido ({e})')
            continue
        domande(dato, tutte_le_domande)
        social |= ha_sameas_social(dato)

    # Confronto con il testo come lo legge una persona: le entita' HTML (&euro;, &#39;, &nbsp;)
    # vanno sciolte, altrimenti una domanda con dentro «2.200 €» risulta mancante anche quando c'e'.
    # (Prima qui si cercava la domanda nel corpo grezzo: dava falsi allarmi su Prezzi e Senza patente.)
    corpo_letto = html.unescape(corpo).replace('\u00a0', ' ')
    domande_a_video = [html.unescape(re.sub(r'<[^>]+>', '', t)).replace('\u00a0', ' ').strip()
                       for t in re.findall(r'<h[2-6][^>]*class="faq-h"[^>]*>(.*?)</h[2-6]>', testo, re.S)]
    mancanti = [d for d in tutte_le_domande
                if d not in domande_a_video and d.replace('\u00a0', ' ') not in corpo_letto]
    if mancanti:
        problemi.append(f'{rel}: {len(mancanti)} domande del FAQPage non si ritrovano nel corpo '
                        f'(prima: «{mancanti[0][:60]}…»)')

    righe.append(f'{str(rel):58} faq {n_summary:>3} → titoli {n_head:>3}   '
                 f'domande JSON-LD {len(tutte_le_domande):>3}   '
                 f'social sameAs {len(social)}/2')

print('\n'.join(righe))
print('\n' + '=' * 72)
if problemi:
    print(f'PROBLEMI: {len(problemi)}')
    for p in problemi:
        print(' -', p)
    sys.exit(1)
print('Nessun problema: titoli, FAQ, JSON-LD e CSS coerenti su tutte le pagine.')
