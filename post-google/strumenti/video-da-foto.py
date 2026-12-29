#!/usr/bin/env python3
"""Monta video verticali 1080x1920 partendo dalle foto del sito (nessuna AI: zoom lento, scritte, chiusura).

Uso: python3 -I post-google/strumenti/video-da-foto.py CARTELLA_USCITA [dettagli colori showroom]
Servono ffmpeg e Google Chrome (disegna le scritte con i caratteri del sito).
Due impaginazioni: "foto" (foto in alto, testo sotto su verde) e "prodotto" (fondo bianco, testo in alto).
Il testo sta sopra i 1450 px: sotto, YouTube e Instagram mettono i loro pulsanti.
"""
import base64, html, os, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
RADICE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
ASS = os.path.join(RADICE, 'public_html', 'assets')
FOTO = os.path.join(ASS, 'post-google', 'foto')
CHIUSURA = os.path.join(RADICE, 'bozze', 'video', 'veleco-chiusura-verticale.mp4')
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
FPS, T, X = 30, 2.8, 0.35   # fotogrammi, durata di una scena, dissolvenza

# (impaginazione, foto, movimento, occhiello, titolo, testo)
VIDEO = {
 'dettagli': [
  ('prodotto', FOTO+'/veleco-faster.jpg', 'zoom', 'Veleco Faster', 'Guardiamolo\nda vicino', ''),
  ('foto', ASS+'/veleco-faster-cruscotto-usb.jpg', 'zoom', 'Cruscotto', 'Display digitale\ne presa USB', 'Autonomia residua e chilometri sempre sott’occhio.'),
  ('foto', ASS+'/veleco-faster-freni.jpg', 'zoom', 'Frenata', 'Disco davanti,\ntamburo dietro', 'E un freno automatico quando lasci l’acceleratore.'),
  ('foto', ASS+'/veleco-faster-sospensioni-dettaglio.jpg', 'zoom', 'Sospensioni', 'Una per\nogni ruota', 'Ogni ruota assorbe le buche per conto suo.'),
  ('foto', ASS+'/veleco-faster-luci.jpg', 'zoom', 'Luci', 'Ti vedono\nanche di sera', 'Luci posteriori a LED.'),
  ('foto', ASS+'/veleco-faster-ricarica-cavo.jpg', 'zoom', 'Ricarica', 'Una spina\ne basta', 'Dai 45 ai 60 km con una carica.'),
 ],
 'colori': [
  ('prodotto', ASS+'/veleco-faster-rosso.webp', 'zoom', 'Veleco Faster', 'Di che colore\nlo vuoi?', 'Rosso'),
  ('prodotto', ASS+'/veleco-faster-blu.webp', 'zoom', 'Veleco Faster', 'Di che colore\nlo vuoi?', 'Blu'),
  ('prodotto', ASS+'/veleco-faster-nero.webp', 'zoom', 'Veleco Faster', 'Di che colore\nlo vuoi?', 'Nero'),
  ('prodotto', ASS+'/veleco-faster-antracite.webp', 'zoom', 'Veleco Faster', 'Di che colore\nlo vuoi?', 'Antracite'),
 ],
 'showroom': [
  ('foto', FOTO+'/showroom-insegna-via-pessale.jpg', 'scorri', 'Genova Nervi', 'Vieni a\nprovarlo', 'Via Giuseppe Pessale 20r.'),
  # non usare showroom-genova-nervi.jpg: in vetrina si legge il vecchio numero di telefono
  ('foto', FOTO+'/veleco-faster-showroom.jpg', 'zoom', 'Showroom', 'Da martedì\na sabato', 'Dalle 10 alle 20.'),
  ('foto', FOTO+'/showroom-interno.jpg', 'zoom', 'La prova', 'Sali, guidi,\nfai domande', 'È gratuita e senza impegno.'),
  ('foto', FOTO+'/valentina-colomba-veleco.jpg', 'zoom', 'Con te', 'Ti risponde\nValentina', 'Prima dell’acquisto e anche dopo.'),
 ],
}

def esegui(*a):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *map(str, a)], check=True, stdin=subprocess.DEVNULL)

def scritte(nome, scene, tmp):
    """Un'unica schermata alta con tutte le scritte, poi ritagliata scena per scena."""
    logo = base64.b64encode(open(FOTO+'/logo-veleco-italia-orizzontale.png', 'rb').read()).decode()
    corpo = ''
    for i, (lay, _, _, occ, tit, sub) in enumerate(scene):
        e = lambda s: html.escape(s).replace('\n', '<br>')
        corpo += (f'<section class="{lay}" style="top:{i*1920}px"><div class="logo"><img src="data:image/png;base64,{logo}"></div>'
                  f'<div class="t"><p class="o">{e(occ)}</p><h1>{e(tit)}</h1><p class="s">{e(sub)}</p></div></section>')
    pagina = f'''<!doctype html><meta charset=utf-8><link rel=stylesheet href="https://fonts.googleapis.com/css2?family=Zilla+Slab:wght@700&family=Public+Sans:wght@500&family=IBM+Plex+Mono:wght@500&display=block">
<style>html,body{{margin:0;background:transparent}}section{{position:absolute;left:0;width:1080px;height:1920px;overflow:hidden}}
.logo{{position:absolute;left:72px;top:96px;background:#FBF8F1;border-radius:22px;padding:12px 22px;line-height:0}}.logo img{{height:72px}}
.t{{position:absolute;left:72px;right:72px}}.foto .t{{top:1120px;color:#fff}}.prodotto .t{{top:280px;color:#0F332D}}
.o{{font:500 34px 'IBM Plex Mono',monospace;letter-spacing:.08em;text-transform:uppercase;color:#DB9200;margin:0 0 20px}}.prodotto .o{{color:#8F5F00}}
h1{{font:700 104px/1.04 'Zilla Slab',serif;margin:0}}.s{{font:500 46px/1.35 'Public Sans',sans-serif;margin:26px 0 0}}.prodotto .s{{font-size:60px}}</style>{corpo}'''
    f = f'{tmp}/{nome}.html'; open(f, 'w', encoding='utf-8').write(pagina)
    subprocess.run([CHROME, '--headless=new', f'--user-data-dir={tmp}/chrome-{nome}', '--disable-gpu', '--hide-scrollbars',
        '--default-background-color=00000000', f'--window-size=1080,{1920*len(scene)}', '--virtual-time-budget=8000',
        f'--screenshot={tmp}/{nome}.png', 'file://'+f], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=50)

def scena(nome, i, dati, tmp):
    lay, foto, mov, *_ = dati
    n = round(T*FPS); out = f'{tmp}/{nome}-{i}.mp4'
    if lay == 'foto':
        W, H, y, fondo = 1080, 1060, 0, '0x0F332D'
        base = f'scale={W*2}:{H*2}:force_original_aspect_ratio=increase:flags=lanczos,crop={W*2}:{H*2}'
    else:
        W, H, y, fondo = 1000, 900, 680, 'white'
        base = f'scale={W*2*0.9:.0f}:{H*2*0.9:.0f}:force_original_aspect_ratio=decrease:flags=lanczos,pad={W*2}:{H*2}:(ow-iw)/2:(oh-ih)/2:white'
    if mov == 'scorri':
        img = f'[0]scale=-2:{H}:flags=lanczos,setsar=1,loop={n}:1,fps={FPS},crop={W}:{H}:x=\'(iw-{W})*(0.5-0.5*cos(PI*min(max(t-0.5,0)/1.8,1)))\':y=0[f]'
    else:
        img = f'[0]{base},setsar=1,zoompan=z=\'1+0.09*on/{n}\':x=\'(iw-iw/zoom)/2\':y=\'(ih-ih/zoom)/2\':d={n}:s={W}x{H}:fps={FPS}[f]'
    # nei colori la scritta resta ferma: cambia solo lo scooter
    ferma = nome == 'colori' and i > 0
    ent = '' if ferma else ',fade=in:st=0.15:d=0.4:alpha=1'
    yy = '0' if ferma else "'46*pow(1-min(max(t-0.15,0)/0.5,1),3)'"
    esegui('-i', foto, '-loop', 1, '-framerate', FPS, '-t', T, '-i', f'{tmp}/{nome}.png',
        '-f', 'lavfi', '-t', T, '-i', f'color={fondo}:s=1080x1920:r={FPS}', '-filter_complex',
        f'{img};[1]crop=1080:1920:0:{i*1920},format=rgba{ent}[s];[2][f]overlay={(1080-W)//2}:{y}:shortest=0[a];[a][s]overlay=0:{yy},format=yuv420p[v]',
        '-map', '[v]', '-frames:v', n, '-r', FPS, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', 16, out)
    return out

def monta(nome, usc, tmp):
    scene = VIDEO[nome]; scritte(nome, scene, tmp)
    with ThreadPoolExecutor(3) as p:
        pezzi = list(p.map(lambda x: scena(nome, x[0], x[1], tmp), enumerate(scene)))
    pezzi.append(CHIUSURA); ingressi = [a for p in pezzi for a in ('-i', p)]
    fil = [f'[{k}:v]settb=AVTB,fps={FPS},format=yuv420p,setsar=1[p{k}]' for k in range(len(pezzi))]; prec = 'p0'
    for k in range(1, len(pezzi)):
        fil.append(f'[{prec}][p{k}]xfade=transition=fade:duration={X}:offset={k*(T-X):.3f}[x{k}]'); prec = f'x{k}'
    dur = len(scene)*(T-X)+4
    esegui(*ingressi, '-f', 'lavfi', '-t', dur, '-i', 'anullsrc=r=44100:cl=stereo', '-filter_complex', ';'.join(fil),
        '-map', f'[{prec}]', '-map', f'{len(pezzi)}:a', '-t', f'{dur:.3f}', '-c:v', 'libx264', '-preset', 'medium', '-crf', 19,
        '-c:a', 'aac', '-movflags', '+faststart', f'{usc}/foto-{nome}.mp4')
    return f'{usc}/foto-{nome}.mp4 {dur:.1f} s'

if __name__ == '__main__':
    if len(sys.argv) < 2: sys.exit(__doc__)
    usc = os.path.abspath(sys.argv[1]); os.makedirs(usc, exist_ok=True)
    nomi = sys.argv[2:] or list(VIDEO)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp, ThreadPoolExecutor(2) as p:
        for r in p.map(lambda n: monta(n, usc, tmp), nomi): print(r)
