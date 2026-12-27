# Ajolote · Albion: arma los JSON vestidos y saca cuadros.  python prueba.py json | cuadros <ronda> T1 2 12 -- T3a 5 | antes T1 2 12 -- T3a 5 | hoja <ronda> T1 2 …
import json, os, subprocess, sys
from PIL import Image, ImageDraw
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(f'{A}/../../../..'); V = f'{R}/videos/fls_fricks/atlas'
sys.path.insert(0, f'{R}/nucleo/atlas3d/albion'); import vestir
TODAS = 'R T1 T2a T2b T3a T3b T4a T4b T5a T5b T6'.split()
def arma(extra=None):
    for n in TODAS:
        E = json.load(open(f'{V}/tomas/{n}.json', encoding='utf8')); E = vestir.viste(E, n)
        if extra: extra(n, E)
        json.dump(E, open(f'{A}/tomas/{n}.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
def grupos(L):
    O, g = [], []
    for a in L + ['--']:
        if a == '--': O += [g] if g else []; g = []
        else: g.append(a)
    return O
def hoja(modo, G):
    F = []
    for n, *ts in G:
        for t in ts: F.append((n, t, f'{A}/cuadros/antes/{n}_{float(t):05.2f}.jpg', f'{A}/cuadros/{modo}/a3d_{n}_{float(t):05.2f}.jpg'))
    H = Image.new('RGB', (1280, 360 * len(F)))
    for i, (n, t, a, b) in enumerate(F):
        for j, f in enumerate((a, b)):
            if os.path.exists(f): im = Image.open(f).convert('RGB').resize((640, 360), Image.LANCZOS); ImageDraw.Draw(im).text((6, 4), f'{n} {t}', fill='yellow', stroke_width=2, stroke_fill='black'); H.paste(im, (j * 640, i * 360))
    H.save(f'{A}/cuadros/hoja_{modo}.jpg', quality=88); print(f'{A}/cuadros/hoja_{modo}.jpg')
if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'json': arma()
    elif c == 'antes':
        os.makedirs(f'{A}/cuadros/antes', exist_ok=True)
        import glob
        for n, *ts in grupos(sys.argv[2:]):
            f = sorted(glob.glob(f'{V}/render/{n}*.mp4') + glob.glob(f'{V}/render/**/{n}*.mp4', recursive=True), key=os.path.getmtime)[-1]
            for t in ts: subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', t, '-i', f, '-frames:v', '1', '-q:v', '2', f'{A}/cuadros/antes/{n}_{float(t):05.2f}.jpg'])
    elif c == 'cuadros':
        d = f'{A}/cuadros/{sys.argv[2]}'; os.makedirs(d, exist_ok=True); G = grupos(sys.argv[3:])
        for n, *ts in G:
            r = subprocess.run([sys.executable, f'{R}/nucleo/atlas3d/render.py', f'{A}/tomas/{n}.json', d, '--cuadros', *ts], cwd=R, capture_output=True, text=True, encoding='utf8', errors='replace'); print(n, r.returncode, (r.stdout + r.stderr)[-500:], flush=True)
        hoja(sys.argv[2], G)
    elif c == 'hoja': hoja(sys.argv[2], grupos(sys.argv[3:]))
