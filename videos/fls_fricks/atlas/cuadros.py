# cuadros sueltos de una o varias tomas (SIEMPRE dentro de turno.py):  python cuadros.py T1 0 2.5 6 -- T2 1 3
import os, subprocess, sys, glob
from PIL import Image, ImageDraw
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(A, '../../..'))
grupos, g = [], []
for a in sys.argv[1:] + ['--']:
    if a == '--':
        if g: grupos.append(g)
        g = []
    else: g.append(a)
def auto(n):   # cada ancla (+.15 s) y nada más separado de 2 s: se recalcula solo con los tiempos vigentes
    import json; E = json.load(open(f'{A}/tomas/{n}.json', encoding='utf8')); d = E['a']; P = [.03] + sorted({round(min(t + .15, d - .05), 2) for t in E['capas'][0]['m'].values()}) + [round(d - .05, 2)]; O = [P[0]]
    for p in P[1:]:
        if p - O[-1] < .35: continue
        k = int((p - O[-1]) // 2.01); a = O[-1]; O += [round(a + (p - a) * (i + 1) / (k + 1), 2) for i in range(k)] + [p]
    return [str(x) for x in O]
for n, *ts in grupos:
    if ts == ['auto']: ts = auto(n)
    d = f'{A}/cuadros/{n}'; os.makedirs(d, exist_ok=True)
    r = subprocess.run([sys.executable, f'{R}/nucleo/atlas3d/render.py', f'{A}/tomas/{n}.json', d, '--cuadros', *ts], cwd=R, capture_output=True, text=True, encoding='utf8', errors='replace')
    print(n, r.returncode, (r.stdout + r.stderr)[-900:], flush=True)
    F = [f for t in ts for f in glob.glob(f'{d}/a3d_{n}_{float(t):05.2f}*.jpg')] or sorted(glob.glob(f'{d}/a3d_*.jpg'))
    for k in range(0, len(F), 9):   # hojas de 9 a 640x360
        L = F[k:k + 9]; H = Image.new('RGB', (1920, 360 * ((len(L) + 2) // 3)))
        for i, f in enumerate(L):
            im = Image.open(f).convert('RGB').resize((640, 360), Image.LANCZOS); ImageDraw.Draw(im).text((6, 4), os.path.basename(f)[4:-4], fill='yellow', stroke_width=2, stroke_fill='black'); H.paste(im, (i % 3 * 640, i // 3 * 360))
        H.save(f'{A}/cuadros/{n}_hoja{k // 9 + 1}.jpg', quality=88)
