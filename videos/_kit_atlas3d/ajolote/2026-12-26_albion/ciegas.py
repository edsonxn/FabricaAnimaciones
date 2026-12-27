# python ciegas.py <ronda> <semilla> T1 2 14 -- …  → critica/<ronda>/par_NN.jpg (A izquierda, B derecha, orden al azar) y la clave FUERA de esa carpeta
import sys, os, random, json, prueba as p
from PIL import Image, ImageDraw
r, s, G = sys.argv[1].split(':')[0], int(sys.argv[2]), p.grupos(sys.argv[3:]); random.seed(s); base = (sys.argv[1].split(':') + [''])[1]; d = f'{p.A}/critica/{r}'; os.makedirs(d, exist_ok=True); K = {}; i = 0
for n, *ts in G:
    for t in ts:
        i += 1; f = [f'{p.A}/cuadros/{base}/a3d_{n}_{float(t):05.2f}.jpg' if base else f'{p.A}/cuadros/antes/{n}_{float(t):05.2f}.jpg', f'{p.A}/cuadros/{r}/a3d_{n}_{float(t):05.2f}.jpg']; o = [0, 1]; random.shuffle(o); H = Image.new('RGB', (1940, 500), 'white')
        for j, q in enumerate(o):
            im = Image.open(f[q]).convert('RGB').resize((960, 540), Image.LANCZOS).crop((0, 44, 960, 540)); H.paste(im, (j * 980, 2)); ImageDraw.Draw(H).text((j * 980 + 8, 8), 'AB'[j], fill='yellow', stroke_width=3, stroke_fill='black', font_size=34)
        H.save(f'{d}/par_{i:02d}.jpg', quality=92); K[f'par_{i:02d}'] = dict(toma=n, t=t, nueva='AB'[o.index(1)])
json.dump(K, open(f'{p.A}/cuadros/clave_{r}.json', 'w')); print(i)
